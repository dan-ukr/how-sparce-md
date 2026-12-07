"""Tag-kNN baseline and E5 audio-kNN. Self-contained. Protocol section 8."""
import hashlib
import re
import time
import unicodedata
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "results" / "E5"
KS = (5, 10)
CASES = ["Amapiano (control)", "Neoperreo", "Kyiv techno/rave (Ukrainian artists only)", "Asian Underground", "Mahraganat"]
import os
# Deezer delivery is confidential and stays outside the repo (DEEZER_EMB_DIR)
DEEZER_DIR = Path(os.environ.get("DEEZER_EMB_DIR", r"D:\capstone_deezer_delivery\embeddings"))
SOURCES = ["itunes_preview", "deezer_preview"]


def norm(s):
    s = unicodedata.normalize("NFKC", str(s)).casefold()
    s = re.sub(r"[‐-―_\-/]", " ", s)
    s = re.sub(r"[^\w\s&]", "", s)
    s = re.sub(r"\bmusic\b$", "", s.strip())
    return " ".join(s.split())


def l2(X):
    n = np.linalg.norm(X, axis=1, keepdims=True)
    return X / np.where(n == 0, 1, n)


def track_vectors(source):
    """track_id -> (artist_id, mert[13,768] float32, clap[512] float32). Deezer rows sharing a Deezer ID are deduped."""
    out = {}
    if source == "itunes_preview":
        d = ROOT / "embeddings_itunes" / "tracks"
        M = pd.read_csv(ROOT / "itunes_tracks_manifest.csv").set_index("track_id")
        for f in sorted(d.glob("*.npz")):
            z = np.load(f)
            tid = str(z["track_id"])
            out[tid] = (M.loc[tid, "artist_id"], z["mert"].astype(np.float32).mean(axis=0), z["clap"].astype(np.float32).mean(axis=0))
    elif source == "deezer_preview" and (DEEZER_DIR / "index.csv").exists():
        M = pd.read_csv(ROOT / "deezer_tracks_manifest.csv").set_index("track_id")
        I = pd.read_csv(DEEZER_DIR / "index.csv")
        I = I[I.status == "ok"].drop_duplicates("deezer_track_id")
        for tid in I.track_id:
            mert = np.load(DEEZER_DIR / f"{tid}_mert.npy", allow_pickle=False).astype(np.float32)
            clap = np.load(DEEZER_DIR / f"{tid}_clap.npy", allow_pickle=False).astype(np.float32)
            out[tid] = (M.loc[tid, "artist_id"], mert, clap)
    return out


def artist_matrix(tracks, model, layer=None):
    """Artist vectors: track vector (MERT: mean of 13 layers, or one layer) L2 -> artist mean -> L2."""
    by = {}
    for tid, (aid, mert, clap) in tracks.items():
        v = clap if model == "CLAP" else (mert.mean(axis=0) if layer is None else mert[layer])
        by.setdefault(aid, []).append(v)
    ids = sorted(by)
    X = l2(np.stack([l2(np.stack(by[a])).mean(axis=0) for a in ids]))
    return ids, X, {a: len(by[a]) for a in ids}


def audio_vectors(source, tracks=None):
    tracks = track_vectors(source) if tracks is None else tracks
    if not tracks:
        return {}
    out = {}
    for model in ("MERT", "CLAP"):
        ids, X, n = artist_matrix(tracks, model)
        out[model] = (ids, X, n)
        np.savez_compressed(OUT / f"artist_vectors_{source}_{model}.npz", artist_id=np.array(ids), X=X)
    return out


def tag_vectors(gold_ids):
    L = pd.read_csv(ROOT / "results" / "E2" / "labels.csv")
    L = L[L.artist_id.isin(gold_ids)]
    L["unit"] = np.where(L.source == "wikidata_genre", "Q:" + L.label_id.astype(str), "S:" + L.label.map(norm))
    units = sorted(L.unit.unique())
    ui = {u: i for i, u in enumerate(units)}
    ids = sorted(gold_ids)
    X = np.zeros((len(ids), len(units)))
    pos = {a: i for i, a in enumerate(ids)}
    for a, u in zip(L.artist_id, L.unit):
        X[pos[a], ui[u]] = 1
    return ids, l2(X), X.sum(1) > 0


def loo_precision(ids, X, case_of, valid=None):
    """Returns DataFrame per query artist with precision@k. valid: bool mask of artists usable as neighbours/queries."""
    ids = np.array(ids)
    valid = np.ones(len(ids), bool) if valid is None else np.asarray(valid)
    S = X @ X.T
    np.fill_diagonal(S, -np.inf)
    S[:, ~valid] = -np.inf
    cases = np.array([case_of[a] for a in ids])
    pool_cases = cases[valid]
    N = valid.sum()
    rows = []
    for i, a in enumerate(ids):
        r = dict(artist_id=a, case=cases[i], has_vector=bool(valid[i]))
        chance = ((pool_cases == cases[i]).sum() - (1 if valid[i] else 0)) / (N - 1)
        r["chance"] = chance
        if valid[i]:
            order = np.argsort(-S[i])
            for k in KS:
                r[f"p@{k}"] = (cases[order[:k]] == cases[i]).mean()
        else:
            for k in KS:
                r[f"p@{k}"] = 0.0
        rows.append(r)
    return pd.DataFrame(rows)


def summarise(P, label, rng_seed=0):
    rng = np.random.default_rng(rng_seed)
    rows = []
    for case in CASES:
        c = P[P.case == case]
        for k in KS:
            v = c[f"p@{k}"].to_numpy()
            ch = c.chance.mean()
            boots = [rng.choice(v, len(v)).mean() for _ in range(2000)] if len(v) else [np.nan]
            rows.append(dict(**label, case=case, k=k, n=len(c), n_with_vector=int(c.has_vector.sum()),
                             precision=v.mean() if len(v) else np.nan, chance=ch,
                             lift=v.mean() / ch if ch else np.nan,
                             lift_ci_low=np.percentile(boots, 2.5) / ch if ch else np.nan,
                             lift_ci_high=np.percentile(boots, 97.5) / ch if ch else np.nan,
                             precision_with_vector_only=c[c.has_vector][f"p@{k}"].mean() if c.has_vector.any() else np.nan))
    return rows


def coherence(ids, X, case_of, label):
    cases = np.array([case_of[a] for a in ids])
    S = X @ X.T
    rows = []
    for case in CASES:
        m = cases == case
        if m.sum() < 2:
            continue
        w = S[np.ix_(m, m)][~np.eye(m.sum(), dtype=bool)].mean()
        b = S[np.ix_(m, ~m)].mean()
        rows.append(dict(**label, case=case, n=int(m.sum()), within=w, between=b, coherence=w - b))
    return rows


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    A = pd.read_csv(ROOT / "data" / "artists.csv")
    A = A[A.gold_a]
    case_of = dict(zip(A.artist_id, A.case))
    gold_ids = A.artist_id.tolist()
    prec, coh, per_artist = [], [], []

    ids, X, has = tag_vectors(gold_ids)
    P = loo_precision(ids, X, case_of, has)
    prec += summarise(P, dict(method="tag", model="binary", source="E2_inventory"))
    coh += coherence([i for i, h in zip(ids, has) if h], X[has], case_of, dict(method="tag", model="binary", source="E2_inventory"))
    per_artist.append(P.assign(method="tag", model="binary", source="E2_inventory"))

    sources_used = {}
    tracks = {src: track_vectors(src) for src in SOURCES}
    vecs = {src: audio_vectors(src, tracks[src]) for src in SOURCES if tracks[src]}
    if len(vecs) == 2:
        pooled = {f"{s_}:{t}": v for s_ in SOURCES for t, v in tracks[s_].items()}
        ids, X, n = artist_matrix(pooled, "MERT")
        vecs["pooled_preview"] = {"MERT": (ids, X, n)}
    common = set.intersection(*[set(v["MERT"][0]) for k, v in vecs.items() if k in SOURCES]) if len(vecs) >= 2 else set()

    def run_pool(vids, VX, lab, pool_ids):
        full = np.zeros((len(pool_ids), VX.shape[1]))
        pos = {a: i for i, a in enumerate(vids)}
        valid = np.array([a in pos for a in pool_ids])
        for j, a in enumerate(pool_ids):
            if a in pos:
                full[j] = VX[pos[a]]
        return loo_precision(pool_ids, full, case_of, valid)

    for source, vec in vecs.items():
        for model, (vids, VX, ntr) in vec.items():
            sources_used.setdefault(source, ntr)
            lab = dict(method="audio", model=model, source=source)
            P = run_pool(vids, VX, lab, gold_ids)
            prec += summarise(P, lab)
            coh += coherence(vids, VX, case_of, lab)
            per_artist.append(P.assign(**lab))
            Pv = loo_precision(vids, VX, case_of)
            prec += summarise(Pv, dict(method="audio_vector_pool", model=model, source=source))
            if common and source in SOURCES:
                ci = [a for a in vids if a in common]
                sel = [vids.index(a) for a in ci]
                Pc = loo_precision(ci, VX[sel], case_of)
                prec += summarise(Pc, dict(method="audio_common_pool", model=model, source=source))
                coh += coherence(ci, VX[sel], case_of, dict(method="audio_common_pool", model=model, source=source))

    st = dict(run_date=time.strftime("%Y-%m-%d"),
              input_hash=hashlib.sha256((ROOT / "results" / "E2" / "labels.csv").read_bytes()).hexdigest()[:12])
    PR = pd.DataFrame(prec).assign(**st)
    PR.to_csv(OUT / "precision_at_k.csv", index=False)
    pd.DataFrame(coh).assign(**st).to_csv(OUT / "coherence.csv", index=False)
    pd.concat(per_artist).to_csv(OUT / "artist_precision.csv", index=False)
    aud = pd.DataFrame([dict(artist_id=a, audio_source=s, n_tracks_embedded=n) for s, d in sources_used.items() for a, n in d.items()])
    print("artists with vectors:", {s_: len(d) for s_, d in sources_used.items()}, "| common:", len(common))
    aud.to_csv(OUT / "artist_audio.csv", index=False)
    print(PR[PR.k == 10].pivot_table(index=["method", "model", "source"], columns="case", values="lift").round(2).to_string())
    print(pd.DataFrame(coh).pivot_table(index=["method", "model", "source"], columns="case", values="coherence").round(3).to_string())


if __name__ == "__main__":
    main()
