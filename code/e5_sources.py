"""E5 source comparison: iTunes previews (ours) vs Deezer previews (delivery of 25 Nov 2026). Self-contained."""
import os
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import spearmanr

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "results" / "E5_sources"
DEEZER = Path(os.environ.get("DEEZER_EMB_DIR", r"D:\capstone_deezer_delivery\embeddings"))
CASES = ["Amapiano (control)", "Neoperreo", "Kyiv techno/rave (Ukrainian artists only)", "Asian Underground", "Mahraganat"]
SHORT = dict(zip(CASES, ["Amapiano", "Neoperreo", "Kyiv", "Asian Underground", "Mahraganat"]))
INK, MUTED, GRID, SURFACE = "#1f1f1e", "#6b6b68", "#e4e4e0", "#fcfcfb"
PAL = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4"]
SRC_COL = {"itunes_preview": "#2a78d6", "deezer_preview": "#eb6834"}
SEED = 0


def l2(X):
    n = np.linalg.norm(X, axis=-1, keepdims=True)
    return X / np.where(n == 0, 1, n)


def load():
    man = pd.read_csv(ROOT / "deezer_tracks_manifest.csv").set_index("track_id")
    it = {}
    for f in sorted((ROOT / "embeddings_itunes" / "tracks").glob("*.npz")):
        z = np.load(f)
        it[str(z["track_id"])] = (z["mert"].astype(np.float32).mean(axis=0), z["clap"].astype(np.float32).mean(axis=0))
    I = pd.read_csv(DEEZER / "index.csv")
    I = I[I.status == "ok"].drop_duplicates("deezer_track_id")
    dz = {t: (np.load(DEEZER / f"{t}_mert.npy", allow_pickle=False).astype(np.float32),
              np.load(DEEZER / f"{t}_clap.npy", allow_pickle=False).astype(np.float32)) for t in I.track_id}
    meta = pd.read_csv(DEEZER.parent / "daniil_tracks_FR.csv").set_index("track_id")
    return man, it, dz, I.set_index("track_id"), meta


def style(ax):
    ax.set_facecolor(SURFACE)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(GRID)
    ax.tick_params(colors=MUTED, labelsize=8, length=0)
    ax.grid(color=GRID, lw=0.8)
    ax.set_axisbelow(True)


def coverage(man, it, dz):
    rows = []
    for case in CASES:
        tids = man[man.case == case].index
        a_it = set(man.loc[[t for t in tids if t in it], "artist_id"])
        a_dz = set(man.loc[[t for t in tids if t in dz], "artist_id"])
        a_all = set(man.loc[tids, "artist_id"])
        rows.append(dict(case=SHORT[case], tracks_itunes=sum(t in it for t in tids), tracks_deezer=sum(t in dz for t in tids),
                         tracks_both=sum(t in it and t in dz for t in tids),
                         tracks_either=sum(t in it or t in dz for t in tids), tracks_total=len(tids),
                         artists_itunes=len(a_it), artists_deezer=len(a_dz), artists_both=len(a_it & a_dz),
                         artists_itunes_only=len(a_it - a_dz), artists_deezer_only=len(a_dz - a_it),
                         artists_none=len(a_all - a_it - a_dz), artists_total=len(a_all)))
    return pd.DataFrame(rows)


def track_agreement(man, it, dz):
    both = sorted(t for t in it if t in dz)
    aid = man.loc[both, "artist_id"].to_numpy()
    case = man.loc[both, "case"].to_numpy()
    rng = np.random.default_rng(SEED)
    rows = []
    for layer in range(13):
        A = np.stack([it[t][0][layer] for t in both])
        B = np.stack([dz[t][0][layer] for t in both])
        for centred in (False, True):
            a, b = (A - A.mean(0), B - B.mean(0)) if centred else (A, B)
            a, b = l2(a), l2(b)
            S = a @ b.T
            same = np.diag(S)
            same_artist = (aid[:, None] == aid[None, :]) & ~np.eye(len(both), dtype=bool)
            same_case = (case[:, None] == case[None, :]) & (aid[:, None] != aid[None, :])
            other = case[:, None] != case[None, :]
            rank = (S > same[:, None]).sum(1)
            rows.append(dict(layer=layer, centred=centred, n_tracks=len(both),
                             cos_same_track=same.mean(), cos_same_track_p10=np.percentile(same, 10),
                             cos_same_artist_other_track=S[same_artist].mean(),
                             cos_same_case_other_artist=S[same_case].mean(), cos_other_case=S[other].mean(),
                             identification_top1=(rank == 0).mean(), identification_top5=(rank < 5).mean()))
    return pd.DataFrame(rows), both


def artist_mats(man, tracks, ids_keep, model, layer=None, centre=None):
    by = {}
    for t, (mert, clap) in tracks.items():
        v = clap if model == "CLAP" else (mert.mean(0) if layer is None else mert[layer])
        by.setdefault(man.loc[t, "artist_id"], []).append(v)
    ids = [a for a in sorted(by) if a in ids_keep]
    X = np.stack([l2(np.stack(by[a])).mean(0) for a in ids])
    if centre:
        X = X - X.mean(0)
    return ids, l2(X)


def loo_lift(ids, X, case_of, k=10):
    cases = np.array([case_of[a] for a in ids])
    S = X @ X.T
    np.fill_diagonal(S, -np.inf)
    nn = np.argsort(-S, axis=1)[:, :k]
    p = (cases[nn] == cases[:, None]).mean(1)
    N = len(ids)
    rows = []
    for c in CASES:
        m = cases == c
        if m.sum() < 2:
            continue
        chance = (m.sum() - 1) / (N - 1)
        rows.append(dict(case=SHORT[c], n=int(m.sum()), precision=p[m].mean(), chance=chance, lift=p[m].mean() / chance))
    return pd.DataFrame(rows), p


def main():
    if not (DEEZER / "index.csv").exists():
        print(f"Deezer delivery not found at {DEEZER} (set DEEZER_EMB_DIR); source comparison skipped")
        return
    OUT.mkdir(parents=True, exist_ok=True)
    man, it, dz, I, meta = load()
    A = pd.read_csv(ROOT / "data" / "artists.csv")
    case_of = dict(zip(A.artist_id, A.case))

    cov = coverage(man, it, dz)
    cov.to_csv(OUT / "coverage.csv", index=False)
    print(cov.to_string(index=False))

    ta, both = track_agreement(man, it, dz)
    ta.to_csv(OUT / "track_agreement.csv", index=False)
    print(ta[ta.centred].round(3).to_string(index=False))

    a_it = set(man.loc[list(it), "artist_id"])
    a_dz = set(man.loc[list(dz), "artist_id"])
    common = a_it & a_dz

    rows = []
    for layer in list(range(13)) + [None]:
        for centred in (False, True):
            for src, tr in (("itunes_preview", it), ("deezer_preview", dz)):
                ids, X = artist_mats(man, tr, common, "MERT", layer, centred)
                L, _ = loo_lift(ids, X, case_of)
                rows += [dict(source=src, layer="mean" if layer is None else layer, centred=centred, **r) for r in L.to_dict("records")]
    for centred in (False, True):
        for src, tr in (("itunes_preview", it), ("deezer_preview", dz)):
            ids, X = artist_mats(man, tr, common, "CLAP", None, centred)
            L, _ = loo_lift(ids, X, case_of)
            rows += [dict(source=src, layer="CLAP", centred=centred, **r) for r in L.to_dict("records")]
    LL = pd.DataFrame(rows)
    LL.to_csv(OUT / "layer_lift.csv", index=False)

    mats = {}
    for src, tr in (("itunes", it), ("deezer", dz)):
        for model in ("MERT", "CLAP"):
            for centred in (False, True):
                mats[(src, model, centred)] = artist_mats(man, tr, common, model, None, centred)
    rsa, ov = [], []
    keys = list(mats)
    iu = None
    for i in range(len(keys)):
        for j in range(i + 1, len(keys)):
            (ida, Xa), (idb, Xb) = mats[keys[i]], mats[keys[j]]
            assert ida == idb
            Sa, Sb = Xa @ Xa.T, Xb @ Xb.T
            iu = np.triu_indices(len(ida), 1)
            r = spearmanr(Sa[iu], Sb[iu]).correlation
            na = np.argsort(-(Sa - np.eye(len(ida)) * 9), 1)[:, :10]
            nb = np.argsort(-(Sb - np.eye(len(ida)) * 9), 1)[:, :10]
            jac = np.mean([len(set(x) & set(y)) / len(set(x) | set(y)) for x, y in zip(na, nb)])
            rsa.append(dict(a="/".join(map(str, keys[i])), b="/".join(map(str, keys[j])), n_artists=len(ida),
                            spearman_rsa=r, knn10_jaccard=jac))
    RSA = pd.DataFrame(rsa)
    RSA.to_csv(OUT / "rsa.csv", index=False)
    print(RSA.round(3).to_string(index=False))

    rng = np.random.default_rng(SEED)
    eff = []
    for model in ("MERT", "CLAP"):
        ps = {}
        for src, tr in (("itunes_preview", it), ("deezer_preview", dz)):
            ids, X = artist_mats(man, tr, common, model)
            _, p = loo_lift(ids, X, case_of)
            ps[src] = pd.Series(p, index=ids)
        d = (ps["deezer_preview"] - ps["itunes_preview"])
        cs = np.array([case_of[a] for a in d.index])
        for c in CASES + ["ALL"]:
            v = d.to_numpy() if c == "ALL" else d.to_numpy()[cs == c]
            if c == "ALL":
                grp = [d.to_numpy()[cs == x] for x in CASES]
                bs = [np.concatenate([rng.choice(g, len(g)) for g in grp]).mean() for _ in range(2000)]
            else:
                bs = [rng.choice(v, len(v)).mean() for _ in range(2000)]
            eff.append(dict(model=model, case=SHORT.get(c, c), n=len(v), mean_diff_deezer_minus_itunes=v.mean(),
                            ci_low=np.percentile(bs, 2.5), ci_high=np.percentile(bs, 97.5),
                            share_deezer_better=(v > 0).mean(), share_equal=(v == 0).mean()))
    EF = pd.DataFrame(eff)
    EF.to_csv(OUT / "source_effect.csv", index=False)
    print(EF.round(3).to_string(index=False))

    unsure = set(meta[meta.deezer_match.isin(["other version", "same title, length differs", "unverified (no length)"])].index)
    short = set(I[I.seconds < 25].index)
    sens = []
    for name, drop in (("all", set()), ("no_uncertain_match", unsure), ("no_short_preview", short), ("neither", unsure | short)):
        tr = {t: v for t, v in dz.items() if t not in drop}
        for model in ("MERT", "CLAP"):
            ids, X = artist_mats(man, tr, set(A.artist_id), model)
            L, _ = loo_lift(ids, X, case_of)
            sens += [dict(variant=name, tracks=len(tr), model=model, **r) for r in L.to_dict("records")]
    pd.DataFrame(sens).to_csv(OUT / "sensitivity.csv", index=False)

    figures(ta, LL, cov, man, it, dz, common, case_of)


def figures(ta, LL, cov, man, it, dz, common, case_of):
    t = ta[ta.centred]
    fig, axes = plt.subplots(1, 2, figsize=(11, 3.6), facecolor=SURFACE)
    ax = axes[0]
    for col, lab, c in (("cos_same_track", "same track, other source", PAL[0]),
                        ("cos_same_artist_other_track", "same artist, other track", PAL[1]),
                        ("cos_same_case_other_artist", "same case, other artist", PAL[2]),
                        ("cos_other_case", "other case", PAL[3])):
        ax.plot(t.layer, t[col], "-o", color=c, lw=2, ms=4, label=lab)
    ax.set_xlabel("MERT layer", color=INK, fontsize=8)
    ax.set_ylabel("mean cosine (mean-centred)", color=INK, fontsize=8)
    ax.set_title("iTunes vs Deezer preview, same tracks", fontsize=9, color=INK, loc="left")
    ax.legend(fontsize=7, frameon=False)
    style(ax)
    ax = axes[1]
    ax.plot(t.layer, t.identification_top1, "-o", color=PAL[0], lw=2, ms=4, label="top-1")
    ax.plot(t.layer, t.identification_top5, "-o", color=PAL[1], lw=2, ms=4, label="top-5")
    ax.set_ylim(0, 1)
    ax.set_xlabel("MERT layer", color=INK, fontsize=8)
    ax.set_ylabel(f"share of {int(t.n_tracks.iloc[0])} tracks", color=INK, fontsize=8)
    ax.set_title("Cross-source identification of the same track", fontsize=9, color=INK, loc="left")
    ax.legend(fontsize=7, frameon=False)
    style(ax)
    fig.tight_layout()
    fig.savefig(OUT / "fig_track_agreement.png", dpi=200)
    plt.close(fig)

    l = LL[LL.centred & LL.layer.apply(lambda x: isinstance(x, (int, np.integer)))]
    fig, axes = plt.subplots(1, 5, figsize=(15, 3.2), sharey=True, facecolor=SURFACE)
    for ax, case in zip(axes, SHORT.values()):
        for src, c in SRC_COL.items():
            d = l[(l.case == case) & (l.source == src)]
            ax.plot(d.layer.astype(int), d.lift, "-o", color=c, lw=2, ms=3, label=src.replace("_preview", ""))
        ax.axhline(2, color=MUTED, lw=1, ls="--")
        ax.set_title(case, fontsize=9, color=INK, loc="left")
        ax.set_xlabel("MERT layer", color=INK, fontsize=8)
        style(ax)
    axes[0].set_ylabel("precision@10 lift (common artists)", color=INK, fontsize=8)
    axes[0].legend(fontsize=7, frameon=False)
    fig.suptitle("E5 by MERT layer (mean-centred vectors); dashed = 'compensates' threshold 2.0", fontsize=10, color=INK, x=0.01, ha="left")
    fig.tight_layout()
    fig.savefig(OUT / "fig_layer_lift.png", dpi=200)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(8, 3.2), facecolor=SURFACE)
    y = np.arange(len(cov))
    left = np.zeros(len(cov))
    for col, lab, c in (("artists_both", "both sources", PAL[0]), ("artists_itunes_only", "iTunes only", PAL[2]),
                        ("artists_deezer_only", "Deezer only", PAL[1]), ("artists_none", "no audio", "#c9c9c4")):
        ax.barh(y, cov[col], left=left, color=c, height=0.6, label=lab, edgecolor=SURFACE, linewidth=2)
        for yi, (lv, v) in enumerate(zip(left, cov[col])):
            if v >= 3:
                ax.text(lv + v / 2, yi, str(int(v)), ha="center", va="center", fontsize=7, color="white" if c != "#c9c9c4" else INK)
        left += cov[col].to_numpy()
    ax.set_yticks(y, cov.case, color=INK, fontsize=8)
    ax.invert_yaxis()
    ax.set_xlabel("gold-A artists", color=INK, fontsize=8)
    ax.legend(fontsize=7, frameon=False, ncol=4, loc="lower center", bbox_to_anchor=(0.5, 1.0))
    style(ax)
    ax.grid(axis="y", visible=False)
    fig.tight_layout()
    fig.savefig(OUT / "fig_coverage_sources.png", dpi=200)
    plt.close(fig)

    order = sorted(common, key=lambda a: (CASES.index(case_of[a]), a))
    fig, axes = plt.subplots(1, 4, figsize=(15, 4), facecolor=SURFACE)
    for ax, (src, tr, model) in zip(axes, (("iTunes", it, "CLAP"), ("Deezer", dz, "CLAP"), ("iTunes", it, "MERT"), ("Deezer", dz, "MERT"))):
        ids, X = artist_mats(man, tr, set(order), model, None, True)
        pos = [ids.index(a) for a in order]
        S = (X @ X.T)[np.ix_(pos, pos)]
        ax.imshow(S, cmap="Blues", vmin=np.percentile(S, 5), vmax=np.percentile(S, 99))
        b = np.cumsum([sum(case_of[a] == c for a in order) for c in CASES])[:-1]
        for x in b:
            ax.axhline(x - .5, color=PAL[1], lw=.8)
            ax.axvline(x - .5, color=PAL[1], lw=.8)
        ax.set_title(f"{model}, {src} (centred)", fontsize=9, color=INK, loc="left")
        ax.set_xticks([])
        ax.set_yticks([])
    fig.suptitle(f"Artist-artist cosine, {len(order)} common artists ordered Amapiano | Neoperreo | Kyiv | Asian Underground | Mahraganat",
                 fontsize=10, color=INK, x=0.01, ha="left")
    fig.tight_layout()
    fig.savefig(OUT / "fig_similarity_matrices.png", dpi=170)
    plt.close(fig)


if __name__ == "__main__":
    main()
