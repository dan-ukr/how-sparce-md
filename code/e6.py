"""E6: quality vs metadata density, at constant popularity. Self-contained. Protocol section 9 (+ amendment A5)."""
import hashlib
import time
import warnings
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression, LogisticRegression

warnings.filterwarnings("ignore")
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "results" / "E6"
B = 2000
CASES = ["Amapiano (control)", "Neoperreo", "Kyiv techno/rave (Ukrainian artists only)", "Asian Underground", "Mahraganat"]
DENSITY = ["n_mb_tags", "n_mb_genres", "n_mb_relations", "n_wd_statements", "n_wiki_langs"]


def load():
    F = pd.read_parquet(ROOT / "data" / "features.parquet")
    F = F[F.gold_a].set_index("artist_id")
    E2 = pd.read_csv(ROOT / "results" / "E2" / "artist_outcomes.csv").set_index("artist_id")
    lab = E2.status == "labelled"
    Y = pd.DataFrame(index=F.index)
    Y["E2_relevant_label"] = E2.has_relevant_label.where(lab).astype(float)
    p = ROOT / "results" / "E3" / "artist_hits.csv"
    if p.exists():
        E3 = pd.read_csv(p).set_index("artist_id")
        Y["E3_hit5_any"] = E3.hit5_any.where(E3.labelled).astype(float)
        Y["E3_hit5_relevant"] = E3.hit5_relevant.where(E3.labelled).astype(float)
    p = ROOT / "results" / "E4" / "artist_outcomes.csv"
    if p.exists():
        E4 = pd.read_csv(p)
        for (m, mode), d in E4.groupby(["model", "mode"]):
            d = d.set_index("artist_id")
            Y[f"E4_{m.split('/')[1]}_{mode}"] = d.anyk.where(d.labelled).astype(float)
    p = ROOT / "results" / "E5" / "artist_precision.csv"
    if p.exists():
        E5 = pd.read_csv(p)
        for (meth, model, src), d in E5.groupby(["method", "model", "source"]):
            d = d.set_index("artist_id")
            Y[f"E5_{meth}_{model}_{src}_p10"] = d["p@10"].where(d.has_vector)
    return F, Y


def design(F, ind, pop):
    x = np.log1p(F[ind].fillna(0)).to_numpy()
    cols = [x, F[ind].isna().astype(float).to_numpy()]
    if pop:
        cols += [np.log10(F.deezer_fans.fillna(0) + 1).to_numpy(), F.popularity_missing.astype(float).to_numpy()]
    D = pd.get_dummies(F.case).reindex(columns=CASES, fill_value=0).iloc[:, 1:].astype(float).to_numpy()
    return np.column_stack(cols + [D])


def fit_slope(X, y, binary):
    if binary:
        if len(np.unique(y)) < 2:
            return np.nan
        return LogisticRegression(C=100, max_iter=5000).fit(X, y).coef_[0][0]
    return LinearRegression().fit(X, y).coef_[0]


def boot_slope(F, y, ind, pop, binary, seed=0):
    m = y.notna()
    Fm, ym = F[m], y[m].to_numpy()
    X = design(Fm, ind, pop)
    est = fit_slope(X, ym, binary)
    rng = np.random.default_rng(seed)
    groups = [np.where(Fm.case.to_numpy() == c)[0] for c in CASES]
    bs = []
    for _ in range(B):
        idx = np.concatenate([rng.choice(g, len(g)) for g in groups if len(g)])
        try:
            bs.append(fit_slope(X[idx], ym[idx], binary))
        except Exception:
            continue
    bs = np.array([b for b in bs if np.isfinite(b)])
    lo, hi = (np.percentile(bs, [2.5, 97.5]) if len(bs) > 100 else (np.nan, np.nan))
    return est, lo, hi, int(m.sum()), len(bs)


def mixed(F, y, ind):
    import statsmodels.formula.api as smf
    m = y.notna()
    d = pd.DataFrame(dict(y=y[m].astype(float), x=np.log1p(F.loc[m, ind].fillna(0)), nr=F.loc[m, ind].isna().astype(float),
                          pop=np.log10(F.loc[m, "deezer_fans"].fillna(0) + 1), pm=F.loc[m, "popularity_missing"].astype(float),
                          case=F.loc[m, "case"]))
    try:
        r = smf.mixedlm("y ~ x + nr + pop + pm", d, groups=d["case"]).fit(reml=True)
        ci = r.conf_int().loc["x"]
        return r.params["x"], ci[0], ci[1]
    except Exception:
        return np.nan, np.nan, np.nan


def bins_of(v):
    out = pd.Series("no record", index=v.index, dtype=object)
    out[v == 0] = "0"
    pos = v[v > 0]
    if len(pos):
        q = pd.qcut(pos.rank(method="first"), 3, labels=["T1 (low)", "T2", "T3 (high)"])
        out[pos.index] = q.astype(str)
    return out


def curves(F, Y, seed=0):
    rng = np.random.default_rng(seed)
    rows = []
    for ind in DENSITY:
        b = bins_of(F[ind])
        for out in Y.columns:
            y = Y[out]
            for lev in ["no record", "0", "T1 (low)", "T2", "T3 (high)"]:
                m = (b == lev) & y.notna()
                v = y[m].to_numpy(float)
                if not len(v):
                    continue
                cs = F.case[m].to_numpy()
                grp = [v[cs == c] for c in CASES if (cs == c).any()]
                bs = [np.concatenate([rng.choice(g, len(g)) for g in grp]).mean() for _ in range(B)]
                rows.append(dict(indicator=ind, outcome=out, bin=lev, n=len(v), rate=v.mean(),
                                 ci_low=np.percentile(bs, 2.5), ci_high=np.percentile(bs, 97.5),
                                 bin_min=F.loc[m, ind].min(), bin_max=F.loc[m, ind].max(),
                                 cases=";".join(f"{c.split()[0]}:{(cs == c).sum()}" for c in CASES if (cs == c).any())))
    return pd.DataFrame(rows)


def fig(C):
    INK, MUTED, GRID, MARK, SURFACE = "#1f1f1e", "#6b6b68", "#e4e4e0", "#2a78d6", "#fcfcfb"
    c = C[C.outcome == "E2_relevant_label"]
    fig, axes = plt.subplots(1, 5, figsize=(15, 3.4), sharey=True, facecolor=SURFACE)
    order = ["no record", "0", "T1 (low)", "T2", "T3 (high)"]
    for ax, ind in zip(axes, DENSITY):
        d = c[c.indicator == ind].set_index("bin").reindex(order).dropna(subset=["rate"])
        x = np.arange(len(d))
        ax.vlines(x, d.ci_low, d.ci_high, color=MARK, alpha=.35, lw=2)
        ax.plot(x, d.rate, "o", color=MARK, ms=6, mec=SURFACE, mew=1.5)
        ax.set_xticks(x, [f"{b}\nn={int(n)}" for b, n in zip(d.index, d.n)], fontsize=7, color=INK)
        ax.set_ylim(-0.02, 1.02)
        ax.set_title(ind, fontsize=9, color=INK, loc="left")
        ax.set_facecolor(SURFACE)
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
        ax.grid(axis="y", color=GRID, lw=.8)
        ax.tick_params(colors=MUTED, labelsize=8, length=0)
    axes[0].set_ylabel("share with a relevant label", color=INK, fontsize=8)
    fig.suptitle("E6: E2 outcome by metadata-density bin (gold-A, labelled artists; 95% case-stratified bootstrap CI)",
                 fontsize=10, color=INK, x=0.01, ha="left")
    fig.tight_layout()
    fig.savefig(OUT / "fig_curves_E2.png", dpi=200)
    plt.close(fig)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    F, Y = load()
    F["composite"] = F[DENSITY].apply(lambda s: np.log1p(s.fillna(0)).rank(pct=True)).mean(axis=1)
    st = dict(run_date=time.strftime("%Y-%m-%d"),
              input_hash=hashlib.sha256(Y.to_csv().encode() + (ROOT / "data" / "features.parquet").read_bytes()).hexdigest()[:12])
    Y.join(F[["case"]]).to_csv(OUT / "outcomes_joined.csv")

    C = curves(F, Y)
    C.assign(**st).to_csv(OUT / "curves.csv", index=False)
    fig(C)

    from joblib import Parallel, delayed

    def one(kind, out, ind, pop, sname=None):
        y = Y[out]
        binary = set(y.dropna().unique()) <= {0.0, 1.0}
        if kind == "fe":
            e, lo, hi, n, nb = boot_slope(F, y, ind, pop, binary)
            return "rows", dict(outcome=out, indicator=ind, popularity_control=pop, model="logit_FE" if binary else "ols_FE",
                                slope=e, ci_low=lo, ci_high=hi, n=n, n_boot_ok=nb)
        if kind == "mixed":
            me, mlo, mhi = mixed(F, y, ind)
            return "rows", dict(outcome=out, indicator=ind, popularity_control=True, model="mixed_LPM_sensitivity",
                                slope=me, ci_low=mlo, ci_high=mhi, n=int(y.notna().sum()), n_boot_ok=np.nan)
        mask = (F.id_status == "confirmed") if sname == "S3_confirmed_only" else ~F.popularity_missing
        e, lo, hi, n, nb = boot_slope(F[mask], y[mask], ind, True, binary)
        return "sens", dict(sensitivity=sname, outcome=out, indicator=ind, slope=e, ci_low=lo, ci_high=hi, n=n)

    tasks = []
    for out in Y.columns:
        for ind in DENSITY + ["composite"]:
            tasks += [("fe", out, ind, False), ("fe", out, ind, True), ("mixed", out, ind, True)]
        if out == "E2_relevant_label" or out.startswith("E5_audio_"):
            tasks += [("sens", out, ind, True, sn) for sn in ("S3_confirmed_only", "S6_no_popularity_missing") for ind in DENSITY]
    print(f"{len(tasks)} fits x {B} bootstrap resamples", flush=True)
    res = Parallel(n_jobs=15, verbose=5)(delayed(one)(*t) for t in tasks)
    rows = [r for k, r in res if k == "rows"]
    sens = [r for k, r in res if k == "sens"]
    M = pd.DataFrame(rows).assign(**st)
    M.to_csv(OUT / "models.csv", index=False)
    pd.DataFrame(sens).assign(**st).to_csv(OUT / "sensitivity.csv", index=False)

    bt = []
    for out in Y.columns:
        for ind in DENSITY:
            g = pd.DataFrame(dict(x=np.log1p(F[ind].fillna(0)), y=Y[out], case=F.case)).dropna().groupby("case").mean()
            if len(g) >= 3:
                bt.append(dict(outcome=out, indicator=ind, n_cases=len(g), spearman=g.x.corr(g.y, method="spearman")))
    pd.DataFrame(bt).assign(**st).to_csv(OUT / "between.csv", index=False)

    h = M[(M.outcome == "E2_relevant_label") & M.popularity_control & (M.model == "logit_FE") & M.indicator.isin(DENSITY)]
    n_pos = int(((h.slope > 0) & (h.ci_low > 0)).sum())
    pd.DataFrame([dict(rule="H1: >=2 of 5 indicators with positive within-case slope, 95% CI > 0 (popularity-controlled)",
                       n_indicators_meeting=n_pos, verdict="failure depends on density" if n_pos >= 2 else "failure does not depend on density")]
                 ).assign(**st).to_csv(OUT / "decision_h1.csv", index=False)
    print(h[["indicator", "slope", "ci_low", "ci_high", "n"]].round(3).to_string(index=False))
    print("H1 indicators meeting rule:", n_pos)


if __name__ == "__main__":
    main()
