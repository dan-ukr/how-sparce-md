"""Number tables for report 3 (reviewer questions on annotation and LLMs + E4(c)). Reads results only.
Writes results/report3_tables.md and results/report3_figs/fig_e4abc.png."""
import json
from collections import Counter
from pathlib import Path
from urllib.parse import urlparse

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
R = ROOT / "results"
SHORT = {"Amapiano (control)": "Amapiano", "Neoperreo": "Neoperreo", "Kyiv techno/rave (Ukrainian artists only)": "Kyiv",
         "Asian Underground": "Asian Underground", "Mahraganat": "Mahraganat", "ALL": "ALL", "dev": "dev"}
ORDER = ["Amapiano", "Neoperreo", "Kyiv", "Asian Underground", "Mahraganat", "ALL"]
out = []


def h(t, l=2):
    out.append("\n" + "#" * l + " " + t + "\n")


def p(t):
    out.append(t + "\n")


def fmt(v):
    if v is None or (isinstance(v, float) and np.isnan(v)):
        return ""
    if isinstance(v, (bool, np.bool_)):
        return "Y" if v else ""
    if isinstance(v, (float, np.floating)):
        return str(int(v)) if float(v).is_integer() and abs(v) < 1e9 else f"{v:.3f}"
    return str(v).replace("|", "/").replace("\n", " ")


def table(df):
    df = df.copy()
    for c in ("case",):
        if c in df:
            df[c] = df[c].map(lambda x: SHORT.get(x, x))
    df = df[[c for c in df.columns if c not in ("run_date", "input_hash")]]
    out.append("| " + " | ".join(map(str, df.columns)) + " |\n|" + "---|" * len(df.columns))
    for _, r in df.iterrows():
        out.append("| " + " | ".join(fmt(r[c]) for c in df.columns) + " |")
    out.append("")


def main():
    A = pd.read_csv(ROOT / "data" / "artists.csv").set_index("artist_id")
    h("T1. Gold-B panel: per model and run")
    raw = [json.loads(l) for l in open(R / "gold_b" / "raw_outputs.jsonl", encoding="utf-8")]
    rows = []
    for d in raw:
        labs = (d.get("parsed") or {}).get("labels") or [] if isinstance(d.get("parsed"), dict) else []
        u = d.get("usage") or {}
        rows.append(dict(model=d["model"].split("/")[1], run=d["run"], case=A.case.get(d["artist_id"]), gold_a=A.gold_a.get(d["artist_id"]),
                         n=len(labs), scene=sum(isinstance(x, dict) and x.get("level") == "scene" for x in labs),
                         cited=sum(isinstance(x, dict) and bool(x.get("evidence")) for x in labs),
                         reasoning=(u.get("completion_tokens_details") or {}).get("reasoning_tokens") or 0, cost=float(u.get("cost") or 0)))
    P = pd.DataFrame(rows)
    t = P.groupby(["model", "run"]).agg(responses=("n", "size"), labels_mean=("n", "mean"), empty_share=("n", lambda x: (x == 0).mean()),
                                        scene_labels_mean=("scene", "mean"), labels_with_citation_share=("cited", "sum"),
                                        reasoning_tokens_mean=("reasoning", "mean"), cost_usd=("cost", "sum")).reset_index()
    t["labels_with_citation_share"] = t.labels_with_citation_share / P.groupby(["model", "run"]).n.sum().values
    table(t)
    h("T2. Gold-B panel: empty answers by case (gold-A, all runs)")
    table(P[P.gold_a == True].groupby(["case", "model"]).n.apply(lambda x: (x == 0).mean()).unstack().reset_index())
    h("T3. Agreement and stability")
    table(pd.read_csv(R / "gold_b" / "agreement.csv")[["measure", "raters", "items", "value"]])
    table(pd.read_csv(R / "gold_b" / "stability.csv"))
    table(pd.read_csv(R / "gold_b_audit" / "kappa_merged_sensitivity.csv"))
    h("T4. Gold-B coverage by case")
    S = pd.read_csv(R / "gold_b" / "status.csv")
    G = pd.read_csv(ROOT / "data" / "gold_b.csv")
    G["case"] = G.artist_id.map(A.case)
    G["gold_a"] = G.artist_id.map(A.gold_a)
    t = S.groupby(["gold_a", "case"]).agg(n=("artist_id", "size"), with_evidence_page=("has_evidence_page", "sum"),
                                          labelled=("status", lambda x: (x == "labelled").sum()), uncertain=("status", lambda x: (x == "uncertain").sum()),
                                          with_scene_label=("has_scene_label", "sum"), gold_labels=("n_gold_labels", "sum"),
                                          labels_per_labelled=("n_gold_labels", lambda x: x[x > 0].mean())).reset_index()
    table(t)
    h("T5. Accepted gold-B labels: number of agreeing models, QID coverage")
    table(G[G.gold_a == True].groupby("case").agg(labels=("label", "size"), three_models=("n_models", lambda x: (x == 3).sum()),
                                                  two_models=("n_models", lambda x: (x == 2).sum()), with_qid=("ontology_id", lambda x: x.notna().sum()),
                                                  scene_level=("level", lambda x: (x == "scene").sum())).reset_index())
    h("T6. Concept types of proposed labels (gold-A): accepted / rejected")
    table(pd.read_csv(R / "gold_b_audit" / "types_by_case.csv"))
    h("T7. Kind of disagreement for rejected labels")
    table(pd.read_csv(R / "gold_b_audit" / "rejection_kinds_by_case.csv"))
    table(pd.read_csv(R / "gold_b_audit" / "rejection_kinds_by_type.csv"))
    h("T8. Kyiv uncertain artists: what each model proposed (majority of runs)")
    K = pd.read_csv(R / "gold_b_audit" / "kyiv_uncertain_detail.csv")
    table(K.groupby("model").agg(artists=("artist_id", "nunique"), no_majority_label=("labels_majority", lambda x: (x == "(none)").sum()),
                                 no_label_in_any_run=("labels_any_run", lambda x: (x == "(none)").sum())).reset_index())
    h("T9. E3 decomposition, all k (labelled gold-A artists)")
    table(pd.read_csv(R / "E3" / "decomposition_summary.csv"))
    h("T10. E3 mapping accuracy where testable")
    table(pd.read_csv(R / "E3" / "mapping_accuracy.csv"))
    MP = pd.read_csv(R / "E3" / "mapping_pairs.csv")
    MP["src_lang"] = MP.source_key.str.split(":").str[0]
    h("T11. E3 mapping accuracy by language pair (gold = any)")
    table(MP[MP.gold == "any"].groupby(["src_lang", "target"]).agg(pairs=("hit@1", "size"), hit1=("hit@1", "mean"), hit5=("hit@5", "mean"),
                                                                   hit10=("hit@10", "mean")).reset_index())
    h("T12. E4 consistent comparison, modes a/b, all K, all cases (149 common artists)")
    C = pd.read_csv(R / "E4" / "consistent_metrics.csv")
    cols = ["model", "mode", "K", "case", "n", "coverage", "abstention", "precision", "recall_all", "recall_answered", "f1_answered",
            "precision_relevant", "recall_relevant_all", "any_k_relevant", "mean_predictions"]
    C["case"] = pd.Categorical(C.case, ORDER, ordered=True)
    table(C.sort_values(["K", "mode", "model", "case"])[cols])
    h("T13. E4 consistent comparison, overall with bootstrap CIs")
    table(C[C.case == "ALL"][["model", "mode", "K", "coverage", "coverage_ci", "precision", "precision_ci", "recall_all", "recall_all_ci"]])
    if (R / "E4c" / "retrieved.csv").exists():
        h("T14. E4(c) retrieval")
        RT = pd.read_csv(R / "E4c" / "retrieved.csv")
        RT["domain"] = RT.url.map(lambda u: urlparse(u).netloc.lower().removeprefix("www."))
        RT["case"] = RT.artist_id.map(lambda a: A.case.get(a, "dev"))
        table(RT.groupby("case").agg(results=("url", "size"), artists=("artist_id", "nunique"), distinct_urls=("url", "nunique"),
                                     distinct_domains=("domain", "nunique"), mean_content_chars=("content", lambda x: x.fillna("").str.len().mean())).reset_index())
        p("Most frequent domains (all retrieved results):")
        table(RT.domain.value_counts().head(25).rename_axis("domain").reset_index(name="results"))
        h("T15. E4(c) evidence and separation from the gold-B evidence")
        EV = pd.read_csv(R / "E4c" / "evidence.csv")
        OV = pd.read_csv(R / "E4c" / "overlap.csv")
        EV["case"] = EV.artist_id.map(lambda a: A.case.get(a, "dev"))
        OV["case"] = OV.artist_id.map(lambda a: A.case.get(a, "dev"))
        t = EV.groupby("case").agg(artists=("artist_id", "nunique"), passages=("pid", "size"), name_found_share=("name_found", "mean"),
                                   flagged_passages=("flagged", "sum"), artists_with_flag=("flagged", lambda x: 0)).reset_index()
        t["artists_with_flag"] = t.case.map(EV[EV.flagged].groupby("case").artist_id.nunique()).fillna(0)
        t["dropped_exact_gold_urls"] = t.case.map(OV[OV.decision.str.startswith("dropped")].groupby("case").size()).fillna(0)
        table(t)
        table(OV.groupby("decision").size().rename("n").reset_index())
    if (R / "E4c" / "consistent_metrics_abc.csv").exists():
        h("T16. Modes a / b / c on the same artists (K = 3)")
        M = pd.read_csv(R / "E4c" / "consistent_metrics_abc.csv")
        M["case"] = pd.Categorical(M.case.map(lambda x: SHORT.get(x, x)), ORDER, ordered=True)
        for sub in M.subset.unique():
            p(f"**{sub}**")
            table(M[(M.subset == sub) & (M.K == 3)].sort_values(["model", "mode", "case"])[
                ["model", "mode", "case", "n", "coverage", "precision", "recall_all", "recall_answered", "f1_answered", "any_k_relevant"]])
        h("T17. Modes a / b / c overall, all K, with bootstrap CIs")
        table(M[(M.case == "ALL")].sort_values(["subset", "K", "model", "mode"])[
            ["subset", "model", "mode", "K", "n", "coverage", "coverage_ci", "precision", "precision_ci", "recall_all", "recall_all_ci",
             "any_k_relevant", "any_k_relevant_ci"]])
        h("T18. E4(c) citation validity (answers with known = true)")
        table(pd.read_csv(R / "E4c" / "citation_validity.csv"))
        f = M[(M.subset == "all common artists") & (M.K == 3) & (M.case != "ALL")]
        figs = R / "report3_figs"
        figs.mkdir(exist_ok=True)
        fig, axes = plt.subplots(1, 4, figsize=(16, 3.8), sharey=True, facecolor="#fcfcfb")
        cols = {"a": "#c9c9c4", "b": "#2a78d6", "c": "#eb6834"}
        cases = ORDER[:-1]
        for ax, m in zip(axes, sorted(f.model.unique())):
            for i, mode in enumerate("abc"):
                d = f[(f.model == m) & (f["mode"] == mode)].set_index("case").reindex(cases)
                ax.barh(np.arange(5) + (i - 1) * 0.27, d.any_k_relevant, height=0.26, color=cols[mode], label=f"mode {mode}")
            ax.set_yticks(range(5), cases, fontsize=8)
            ax.set_xlim(0, 1)
            ax.set_title(m, fontsize=9, loc="left")
            ax.grid(axis="x", color="#e4e4e0")
            for s in ("top", "right"):
                ax.spines[s].set_visible(False)
        axes[0].invert_yaxis()
        axes[0].legend(fontsize=7, frameon=False, loc="lower right")
        fig.suptitle("E4 any-of-3 relevant: (a) name only, (b) + MusicBrainz record, (c) + retrieved web evidence; same artists, same reference",
                     fontsize=10, x=0.01, ha="left")
        fig.tight_layout()
        fig.savefig(figs / "fig_e4abc.png", dpi=200)
        plt.close(fig)
    (R / "report3_tables.md").write_text("\n".join(out), encoding="utf-8")
    print("lines", len(out))


if __name__ == "__main__":
    main()
