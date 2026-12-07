"""Figures for the 30 Nov report (sources, E3 decomposition, gold-B audit, E6 forest). Reads results only.
Writes results/report2_figs/*.png and copies the per-experiment figures there too."""
import shutil
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
R = ROOT / "results"
OUT = R / "report2_figs"
CASES = ["Amapiano (control)", "Neoperreo", "Kyiv techno/rave (Ukrainian artists only)", "Asian Underground", "Mahraganat"]
SHORT = ["Amapiano", "Neoperreo", "Kyiv", "Asian Underground", "Mahraganat"]
INK, MUTED, GRID, SURFACE = "#1f1f1e", "#6b6b68", "#e4e4e0", "#fcfcfb"
PAL = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4", "#008300"]


def style(ax, grid="x"):
    ax.set_facecolor(SURFACE)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(GRID)
    ax.tick_params(colors=MUTED, labelsize=8, length=0)
    ax.grid(axis=grid, color=GRID, lw=0.8)
    ax.set_axisbelow(True)


def fig_e5_sources():
    P = pd.read_csv(R / "E5" / "precision_at_k.csv")
    P = P[(P.k == 10) & (P.method.isin(["audio", "tag"]))]
    series = [("audio", "CLAP", "itunes_preview", "CLAP · iTunes (music ckpt)"), ("audio", "CLAP", "deezer_preview", "CLAP · Deezer (general ckpt)"),
              ("audio", "MERT", "itunes_preview", "MERT · iTunes"), ("audio", "MERT", "deezer_preview", "MERT · Deezer"),
              ("audio", "MERT", "pooled_preview", "MERT · pooled"), ("tag", "binary", "E2_inventory", "tag-kNN")]
    fig, ax = plt.subplots(figsize=(11, 4.6), facecolor=SURFACE)
    for i, (m, mod, src, lab) in enumerate(series):
        d = P[(P.method == m) & (P.model == mod) & (P.source == src)].set_index("case").reindex(CASES)
        y = np.arange(5) + (i - 2.5) * 0.12
        ax.hlines(y, d.lift_ci_low, d.lift_ci_high, color=PAL[i], alpha=.35, lw=2)
        ax.plot(d.lift, y, "o", color=PAL[i], ms=6, mec=SURFACE, mew=1.2, label=lab)
    ax.axvline(2, color=MUTED, ls="--", lw=1)
    ax.axvline(1, color=MUTED, ls=":", lw=1)
    ax.set_yticks(range(5), SHORT, color=INK, fontsize=9)
    ax.invert_yaxis()
    ax.set_xlabel("precision@10 lift over chance (all 187 gold-A; no vector = failure); bars = 95% bootstrap CI", color=INK, fontsize=8)
    ax.legend(fontsize=7, frameon=False, ncol=3, loc="lower center", bbox_to_anchor=(0.5, 1.0))
    ax.text(2.02, 4.45, "'compensates' ≥ 2", fontsize=7, color=MUTED)
    ax.text(1.02, 4.45, "chance", fontsize=7, color=MUTED)
    style(ax)
    fig.tight_layout()
    fig.savefig(OUT / "fig_e5_lift_sources.png", dpi=200)
    plt.close(fig)


def fig_e3_decomp():
    D = pd.read_csv(R / "E3" / "decomposition_summary.csv")
    cats = ["A no labels", "B source OOV", "C gold not in target vocabulary", "D mapping miss", "E hit"]
    cols = ["#c9c9c4", PAL[3], PAL[1], PAL[4], PAL[0]]
    fig, axes = plt.subplots(1, 2, figsize=(13, 3.6), sharey=True, facecolor=SURFACE)
    for ax, kind in zip(axes, ("any", "relevant")):
        d = D[(D.gold == kind) & (D.k == 5)].set_index("case").reindex(CASES)
        tot = d[cats].sum(1)
        left = np.zeros(5)
        for c, col in zip(cats, cols):
            v = (d[c] / tot).to_numpy()
            ax.barh(range(5), v, left=left, color=col, height=.6, edgecolor=SURFACE, lw=2, label=c)
            for yi, (l0, vv, n) in enumerate(zip(left, v, d[c])):
                if vv > 0.06:
                    ax.text(l0 + vv / 2, yi, str(int(n)), ha="center", va="center", fontsize=7, color="white" if c != "A no labels" else INK)
            left += v
        ax.set_yticks(range(5), SHORT, color=INK, fontsize=9)
        ax.set_xlim(0, 1)
        ax.set_title(f"gold = {kind} gold-B labels (k = 5)", fontsize=9, color=INK, loc="left")
        style(ax)
    axes[0].invert_yaxis()   # shared y: invert once
    axes[0].legend(fontsize=7, frameon=False, ncol=5, loc="lower left", bbox_to_anchor=(0, 1.08))
    fig.suptitle("E3: where cross-lingual mapping fails (labelled gold-A artists; counts in bars)", fontsize=10, color=INK, x=0.01, ha="left", y=1.02)
    fig.tight_layout()
    fig.savefig(OUT / "fig_e3_decomposition.png", dpi=200, bbox_inches="tight")
    plt.close(fig)


def fig_goldb():
    T = pd.read_csv(R / "gold_b_audit" / "rejection_kinds_by_type.csv").set_index("type")
    kinds = [c for c in T.columns]
    cols = [PAL[1], PAL[0], PAL[3]]
    fig, axes = plt.subplots(1, 2, figsize=(13, 3.4), facecolor=SURFACE)
    ax = axes[0]
    left = np.zeros(len(T))
    for c, col in zip(kinds, cols):
        ax.barh(range(len(T)), T[c], left=left, color=col, height=.6, edgecolor=SURFACE, lw=2, label=c)
        left += T[c].to_numpy()
    ax.set_yticks(range(len(T)), T.index, color=INK, fontsize=8)
    ax.invert_yaxis()
    ax.set_title("Rejected panel labels (gold-A): concept type × kind of disagreement", fontsize=9, color=INK, loc="left")
    ax.legend(fontsize=7, frameon=False, loc="lower right")
    style(ax)
    U = pd.read_csv(R / "gold_b_audit" / "types_by_case.csv")
    ax = axes[1]
    types = ["genre", "genre (unmapped)", "scene/movement", "collective/label/org"]
    w = 0.2
    for i, t in enumerate(types):
        d = U[U.type == t].set_index("case").reindex(CASES).fillna(0)
        share = d.accepted / (d.accepted + d.rejected).replace(0, np.nan)
        ax.bar(np.arange(5) + (i - 1.5) * w, share, width=w, color=PAL[i], label=t, edgecolor=SURFACE, lw=1)
    ax.set_xticks(range(5), SHORT, color=INK, fontsize=8)
    ax.set_ylim(0, 1)
    ax.set_ylabel("share of proposed labels accepted", color=INK, fontsize=8)
    ax.set_title("Acceptance by concept type and case", fontsize=9, color=INK, loc="left")
    ax.legend(fontsize=7, frameon=False)
    style(ax, "y")
    fig.tight_layout()
    fig.savefig(OUT / "fig_goldb_audit.png", dpi=200)
    plt.close(fig)


def fig_e6_forest():
    M = pd.read_csv(R / "E6" / "models.csv")
    M = M[M.popularity_control & M.model.isin(["logit_FE", "ols_FE"]) & (M.indicator == "n_mb_relations")]
    M = M.sort_values("outcome")
    fig, axes = plt.subplots(1, 2, figsize=(13, 5), facecolor=SURFACE, gridspec_kw=dict(width_ratios=[1.4, 1]))
    for ax, mod, title in ((axes[0], "logit_FE", "binary outcomes: logit slope (log-odds per log1p relation)"),
                           (axes[1], "ols_FE", "E5 precision@10: OLS slope")):
        d = M[M.model == mod].reset_index(drop=True)
        y = np.arange(len(d))
        sig = (d.ci_low > 0) | (d.ci_high < 0)
        ax.hlines(y, d.ci_low.clip(-3, 10), d.ci_high.clip(-3, 10), color=np.where(sig, PAL[0], "#b8b8b3"), lw=2)
        ax.plot(d.slope.clip(-3, 10), y, "o", color=INK, ms=4)
        ax.axvline(0, color=MUTED, lw=1)
        ax.set_yticks(y, d.outcome.str.replace("_preview_p10", "").str.replace("_relevant_label", ""), fontsize=7, color=INK)
        ax.invert_yaxis()
        ax.set_title(title, fontsize=9, color=INK, loc="left")
        style(ax)
    fig.suptitle("E6: within-case slope of MusicBrainz relations density, popularity-controlled, 95% case-stratified bootstrap CI (blue = excludes 0)",
                 fontsize=10, color=INK, x=0.01, ha="left")
    fig.tight_layout()
    fig.savefig(OUT / "fig_e6_forest_relations.png", dpi=200)
    plt.close(fig)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    fig_e5_sources()
    fig_e3_decomp()
    fig_goldb()
    fig_e6_forest()
    for f in ["E5_sources/fig_track_agreement.png", "E5_sources/fig_layer_lift.png", "E5_sources/fig_coverage_sources.png",
              "E5_sources/fig_similarity_matrices.png", "E4/fig_consistent.png", "E6/fig_curves_E2.png", "E1/fig_coverage.png"]:
        if (R / f).exists():
            shutil.copy(R / f, OUT / Path(f).name)
    print(sorted(p.name for p in OUT.glob("*.png")))


if __name__ == "__main__":
    main()
