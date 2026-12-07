"""Full data appendix of the experiments report, rendered from the result files (no computation of new results)."""
import json
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
R = ROOT / "results"
SHORT = {"Amapiano (control)": "Amapiano", "Neoperreo": "Neoperreo", "Kyiv techno/rave (Ukrainian artists only)": "Kyiv",
         "Kyiv techno/rave": "Kyiv", "Asian Underground": "Asian Underground", "Mahraganat": "Mahraganat", "ALL": "ALL"}
ORDER = ["Amapiano", "Neoperreo", "Kyiv", "Asian Underground", "Mahraganat"]
DROP = {"run_date", "input_hash", "muzeeglot"}
out = []


def h(text, level=2):
    out.append("\n" + "#" * level + " " + text + "\n")


def p(text):
    out.append(text + "\n")


def fmt(v):
    if v is None:
        return ""
    if isinstance(v, (float, np.floating)):
        if np.isnan(v):
            return ""
        if float(v).is_integer() and abs(v) < 1e9:
            return str(int(v))
        return f"{v:.3f}"
    if isinstance(v, (list, tuple)):
        return "(" + ", ".join(fmt(x) for x in v) + ")"
    s = str(v).replace("|", "/").replace("\n", " ")
    return s


def table(df, note=None):
    df = df[[c for c in df.columns if c not in DROP]]
    if "case" in df.columns:
        df = df.assign(case=df["case"].map(lambda c: SHORT.get(c, c)))
    cols = list(df.columns)
    lines = ["| " + " | ".join(map(str, cols)) + " |", "|" + "---|" * len(cols)]
    for _, r in df.iterrows():
        lines.append("| " + " | ".join(fmt(r[c]) for c in cols) + " |")
    out.append("\n".join(lines) + "\n")
    if note:
        p(f"*{note}*")


def stamp(path):
    try:
        d = pd.read_csv(path, nrows=1)
        return f"`{path.relative_to(ROOT).as_posix()}` (run_date {d.run_date.iloc[0]}, input_hash {d.input_hash.iloc[0]})" \
            if "input_hash" in d else f"`{path.relative_to(ROOT).as_posix()}`"
    except Exception:
        return f"`{path.relative_to(ROOT).as_posix()}`"


def csv(rel):
    return pd.read_csv(R / rel)


def main():
    A = pd.read_csv(ROOT / "data" / "artists.csv")
    A["case_s"] = A.case.map(SHORT)
    F = pd.read_parquet(ROOT / "data" / "features.parquet").set_index("artist_id")
    GB = pd.read_csv(ROOT / "data" / "gold_b.csv")
    ST = csv("gold_b/status.csv").set_index("artist_id")
    name = A.set_index("artist_id")["name"]

    p("# Appendix: full data tables\n")
    p("Rendered by `code/report_appendix.py` from the result files. Case names shortened (Kyiv = Kyiv techno/rave, "
      "Ukrainian artists only; Amapiano = control). Empty cell = not applicable / no record. Proportions as fractions.")

    h("A. Artists, identities and features")
    h("A.1 Identity status by case and population", 3)
    t = A.groupby(["gold_a", "case_s", "id_status"]).size().unstack(fill_value=0).reset_index()
    table(t.rename(columns={"case_s": "case"}))
    h("A.2 Duplicate Deezer pages replaced (data/deezer_fixes.csv)", 3)
    table(pd.read_csv(ROOT / "data" / "deezer_fixes.csv"))
    h("A.3 Low-fan Deezer pages checked (results/E1/deezer_low_fans_check.csv)", 3)
    table(csv("E1/deezer_low_fans_check.csv"))
    h("A.4 Feature table, all 278 artists (data/features.parquet)", 3)
    cols = ["name", "case", "gold_a", "id_status", "has_mbid", "has_mb_candidate", "has_deezer", "has_wikidata", "has_itunes",
            "n_mb_tags", "n_mb_genres", "n_mb_relations", "n_mb_aliases", "n_wd_statements", "n_wiki_langs", "lb_n_similar",
            "deezer_fans", "lb_listeners", "lb_listens", "n_tracks", "n_itunes_previews", "n_dz_previews"]
    t = F.reset_index().sort_values(["gold_a", "case", "artist_id"], ascending=[False, True, True])
    table(t[["artist_id"] + cols].replace({True: "Y", False: ""}))

    h("B. Gold-B (LLM panel)")
    h("B.1 Evidence fetch log: every evidence URL (results/gold_b/evidence_fetch_log.csv)", 3)
    E = csv("gold_b/evidence_fetch_log.csv")
    p(f"HTTP status counts: {E.status.value_counts().to_dict()} of {len(E)} URLs.")
    table(E.sort_values(["status", "url"]))
    h("B.2 Status per artist group", 3)
    s = ST.reset_index()
    t = s.groupby(["gold_a", "case"]).agg(n=("artist_id", "size"), with_evidence_page=("has_evidence_page", "sum"),
                                          uncertain=("status", lambda x: (x == "uncertain").sum()),
                                          labelled=("status", lambda x: (x == "labelled").sum()),
                                          with_scene_label=("has_scene_label", "sum"),
                                          gold_labels_total=("n_gold_labels", "sum"),
                                          gold_labels_mean=("n_gold_labels", "mean")).reset_index()
    table(t)
    h("B.3 Agreement and stability", 3)
    table(csv("gold_b/agreement.csv"))
    table(csv("gold_b/stability.csv"))
    h("B.4 Panel cost and usage per model", 3)
    use = defaultdict(lambda: Counter())
    raw = [json.loads(l) for l in open(R / "gold_b" / "raw_outputs.jsonl", encoding="utf-8")]
    for d in raw:
        u = d.get("usage") or {}
        use[d["model"]].update(calls=1, prompt_tokens=u.get("prompt_tokens") or 0,
                               completion_tokens=u.get("completion_tokens") or 0,
                               reasoning_tokens=(u.get("completion_tokens_details") or {}).get("reasoning_tokens") or 0)
        use[d["model"]]["cost_usd"] += float(u.get("cost") or 0)
        use[d["model"]]["empty_labels"] += int(not (d.get("parsed") or {}).get("labels"))
    table(pd.DataFrame(use).T.reset_index().rename(columns={"index": "model"}))
    h("B.5 Labels proposed per model (majority-of-runs sets) and run-level label counts", 3)
    rl = []
    for d in raw:
        labs = (d.get("parsed") or {}).get("labels") or []
        rl.append(dict(model=d["model"], run=d["run"], n_labels=len(labs),
                       n_scene=sum(1 for x in labs if isinstance(x, dict) and x.get("level") == "scene")))
    rl = pd.DataFrame(rl)
    table(rl.groupby(["model", "run"]).agg(responses=("n_labels", "size"), mean_labels=("n_labels", "mean"),
                                            mean_scene_labels=("n_scene", "mean"),
                                            no_label_share=("n_labels", lambda x: (x == 0).mean())).reset_index())
    h("B.6 Gold-B label frequency by case (gold-A)", 3)
    g = GB.merge(A[["artist_id", "case_s", "gold_a"]], on="artist_id")
    t = g[g.gold_a].assign(label_l=g.label.str.lower()).groupby(["case_s", "label_l"]).agg(
        artists=("artist_id", "nunique"), qid=("ontology_id", "first"),
        scene_level=("level", lambda x: (x == "scene").sum())).reset_index().sort_values(["case_s", "artists"], ascending=[True, False])
    table(t.rename(columns={"case_s": "case", "label_l": "label"}))
    h("B.7 Complete gold-B (all artists, all labels)", 3)
    t = g.assign(name=g.artist_id.map(name)).sort_values(["gold_a", "case_s", "artist_id"], ascending=[False, True, True])
    t["n_urls"] = t.evidence_urls.str.split().str.len()
    table(t[["artist_id", "name", "case_s", "label", "ontology_id", "level", "n_models", "annotator", "n_urls"]].rename(columns={"case_s": "case"}))
    h("B.8 Uncertain artists (no gold-B label)", 3)
    u = s[s.status == "uncertain"].assign(name=lambda d: d.artist_id.map(name))
    table(u[["artist_id", "name", "case", "gold_a", "has_evidence_page"]].sort_values(["gold_a", "case"], ascending=[False, True]))
    h("B.9 Rejected labels (disagreement log), frequency", 3)
    D = csv("gold_b/disagreements.csv").merge(A[["artist_id", "case_s"]], on="artist_id")
    t = D.assign(label_l=D.label.str.lower()).groupby(["case_s", "label_l", "reason"]).size().rename("artists").reset_index() \
        .sort_values(["case_s", "artists"], ascending=[True, False])
    table(t.rename(columns={"case_s": "case", "label_l": "label"}))
    h("B.10 Label → Wikidata QID mapping used by gold-B", 3)
    table(csv("gold_b/label_map.csv").sort_values("label"))

    h("C. E1: metadata density")
    C = csv("E1/coverage.csv")
    for pop in ["goldA", "confirmed", "excluded"]:
        h(f"C.1 Coverage, population = {pop} (k, n, share, 95% Wilson CI)", 3)
        table(C[C.population == pop].drop(columns="population"))
    Dp = csv("E1/depth.csv")
    for pop in ["goldA", "confirmed", "excluded"]:
        h(f"C.2 Depth given presence, population = {pop}", 3)
        table(Dp[Dp.population == pop].drop(columns="population"))

    h("D. E2: labels and failure taxonomy")
    L = csv("E2/labels_judged.csv")
    h("D.1 Inventory size by source, language group and case (gold-A)", 3)
    gL = L[L.gold_a]
    t = gL.groupby(["case", "source"]).agg(labels=("label", "size"), artists=("artist_id", "nunique"),
                                            broad_share=("broad", "mean"), in_gold_b=("in_gold_b", "sum"),
                                            relevant=("relevant", "sum"), languages=("language", "nunique")).reset_index()
    table(t)
    h("D.2 Inventory coverage (artists with >= 1 label per source)", 3)
    table(csv("E2/inventory_coverage.csv").rename(columns={"Unnamed: 0": "case"}))
    h("D.3 Distinct labels per source, gold-A (all languages collapsed to the label string; top 60 per source)", 3)
    for src, d in gL.groupby("source"):
        if src == "wikidata_genre":
            d = d[d.language == "en"]
        t = d.assign(label_l=d.label.str.lower()).groupby("label_l").agg(
            artists=("artist_id", "nunique"), broad=("broad", "first"), relevant_for=("relevant", "sum"),
            cases=("case", lambda x: ", ".join(sorted({SHORT[c] for c in x})))).reset_index() \
            .sort_values("artists", ascending=False).head(60)
        p(f"**{src}**" + (" (English labels)" if src == "wikidata_genre" else ""))
        table(t.rename(columns={"label_l": "label"}))
    h("D.4 Outcome A, all populations", 3)
    table(csv("E2/outcomes.csv"))
    h("D.5 Failure shares, all populations", 3)
    table(csv("E2/failure_shares.csv"))
    h("D.6 Every relevant label found (gold-A)", 3)
    t = gL[gL.relevant].assign(name=lambda d: d.artist_id.map(name))
    table(t[["artist_id", "name", "case", "source", "language", "label", "qid"]].sort_values(["case", "artist_id"]))
    h("D.7 Colliding labels (readable, non-broad, not in gold-B), per artist", 3)
    AO = csv("E2/artist_outcomes.csv")
    col = AO[AO.failure_class == "colliding"].artist_id
    t = L[L.artist_id.isin(col) & ~L.broad & L.readable & ~L.in_gold_b]
    t = t.groupby("artist_id").label.apply(lambda x: "; ".join(sorted(set(x.str.lower()))[:12])).rename("colliding_labels").reset_index()
    t["gold_b"] = t.artist_id.map(GB.groupby("artist_id").label.apply("; ".join))
    t["name"] = t.artist_id.map(name)
    t["case"] = t.artist_id.map(A.set_index("artist_id").case)
    table(t[["artist_id", "name", "case", "colliding_labels", "gold_b"]])
    h("D.8 Per-artist E2 outcomes, all 278 artists", 3)
    t = AO.assign(name=AO.artist_id.map(name)).sort_values(["gold_a", "case", "artist_id"], ascending=[False, True, True])
    table(t[["artist_id", "name", "case", "gold_a", "id_status", "status", "n_labels", "n_specific", "has_relevant_label",
             "failure_class", "relevant_sources", "n_labels_oov"]].replace({True: "Y", False: ""}))
    h("D.9 Dilution of broad labels (MusicBrainz)", 3)
    table(csv("E2/dilution.csv").sort_values("mb_artists_with_tag", ascending=False))

    h("E. E3: Muzeeglot")
    h("E.1 Validity", 3)
    table(csv("E3/validity.csv"))
    h("E.2 Languages of corpus labels (all) vs Muzeeglot coverage", 3)
    table(csv("E3/languages.csv"))
    O = csv("E3/oov.csv")
    h("E.3 OOV by source and language", 3)
    table(O[O.level == "source_language"][["source", "language", "n_labels", "n_in_vocab", "oov_rate"]].sort_values(["source", "n_labels"], ascending=[True, False]))
    h("E.4 Artists whose labels are all OOV", 3)
    table(O[O.level == "case_artists"][["case", "n_artists_with_labels", "n_all_oov", "share_all_oov"]])
    h("E.5 In-vocabulary source labels used (gold-A)", 3)
    OL = csv("E3/oov_labels.csv")
    t = OL[OL.gold_a & OL.in_vocab].groupby(["vocab_key"]).agg(artists=("artist_id", "nunique"),
                                                                cases=("case", lambda x: ", ".join(sorted({SHORT[c] for c in x})))).reset_index().sort_values("artists", ascending=False)
    table(t)
    h("E.6 hit@k, all denominators", 3)
    table(csv("E3/hit_at_k.csv"))
    h("E.7 Per-artist hits (gold-A, labelled)", 3)
    AH = csv("E3/artist_hits.csv")
    AH = AH[AH.labelled].assign(name=lambda d: d.artist_id.map(name))
    table(AH[["artist_id", "name", "case", "n_in_vocab", "n_gold", "n_gold_relevant", "hit1_any", "hit5_any", "hit10_any",
              "hit1_relevant", "hit5_relevant", "hit10_relevant"]].replace({True: "Y", False: ""}))
    h("E.8 Nearest neighbours (top-10) for every in-vocabulary source label, target English", 3)
    N = csv("E3/neighbours.csv")
    t = N[N.target == "en"].drop_duplicates("source_key")[["source_key", "neighbours"]].sort_values("source_key")
    table(t)

    h("F. E4: LLM annotator")
    AC = csv("E4/accuracy.csv")
    for subset in ["all", "with_mbid", "no_mbid"]:
        h(f"F.1 Accuracy, subset = {subset} (top-1, any-of-k with 95% Wilson CI, abstention)", 3)
        table(AC[AC.subset == subset].drop(columns="subset"))
    h("F.2 Accuracy by repetition", 3)
    table(csv("E4/accuracy_by_rep.csv"))
    h("F.3 Hallucination (corrected rule), all", 3)
    table(csv("E4/hallucination.csv"))
    h("F.4 Case gap vs control, both modes", 3)
    table(csv("E4/case_gap.csv"))
    h("F.5 Usage and cost per model", 3)
    use = defaultdict(lambda: Counter())
    unparsed = Counter()
    scenes = defaultdict(Counter)
    for l in open(R / "E4" / "raw_outputs.jsonl", encoding="utf-8"):
        d = json.loads(l)
        u = d.get("usage") or {}
        use[d["model"]].update(calls=1, prompt_tokens=u.get("prompt_tokens") or 0, completion_tokens=u.get("completion_tokens") or 0,
                               reasoning_tokens=(u.get("completion_tokens_details") or {}).get("reasoning_tokens") or 0)
        use[d["model"]]["cost_usd"] += float(u.get("cost") or 0)
        if not isinstance(d.get("parsed"), dict):
            use[d["model"]]["unparsed"] += 1
        elif d["rep"] == 1:
            sc = d["parsed"].get("scene")
            scenes[(d["model"], d["mode"], A.set_index("artist_id").case_s.get(d["artist_id"]))][str(sc).lower() if sc else "(null)"] += 1
    table(pd.DataFrame(use).T.reset_index().rename(columns={"index": "model"}))
    h("F.6 Most frequent `scene` answers per model, mode and case (repetition 1, top 6)", 3)
    rows = []
    for (m, mode, case), c in sorted(scenes.items(), key=lambda x: (x[0][0], x[0][1], ORDER.index(x[0][2]) if x[0][2] in ORDER else 9)):
        rows.append(dict(model=m.split("/")[1], mode=mode, case=case,
                         answers="; ".join(f"{k} ({v})" for k, v in c.most_common(6))))
    table(pd.DataFrame(rows))
    h("F.7 Per-artist E4 outcomes (any-of-k, majority of 3; A = abstained)", 3)
    AO4 = csv("E4/artist_outcomes.csv")
    AO4["cell"] = np.where(AO4.anyk, "1", np.where(AO4.abstain, "A", "0"))
    AO4["col"] = AO4.model.str.split("/").str[1].str.split("-").str[0] + "_" + AO4["mode"]
    t = AO4.pivot_table(index="artist_id", columns="col", values="cell", aggfunc="first").reset_index()
    t.insert(1, "name", t.artist_id.map(name))
    t.insert(2, "case", t.artist_id.map(A.set_index("artist_id").case))
    t.insert(3, "gold_b", t.artist_id.map(ST.status))
    table(t.sort_values(["case", "artist_id"]))
    h("F.8 Dev set (prompt development, 20 non-test artists), parsed answers", 3)
    dv = [json.loads(l) for l in open(R / "E4" / "dev_outputs.jsonl", encoding="utf-8")]
    table(pd.DataFrame([dict(model=d["model"].split("/")[1], artist=d["artist"], valid=d["valid"],
                             scene=(d["parsed"] or {}).get("scene") if isinstance(d["parsed"], dict) else None,
                             genres=", ".join((d["parsed"] or {}).get("genres") or []) if isinstance(d["parsed"], dict) else None,
                             known=(d["parsed"] or {}).get("known") if isinstance(d["parsed"], dict) else None) for d in dv]))

    h("G. E5: tag-kNN and audio-kNN")
    h("G.1 Precision and lift, all methods, k = 5 and 10", 3)
    table(csv("E5/precision_at_k.csv"))
    h("G.2 Sonic and tag coherence", 3)
    table(csv("E5/coherence.csv"))
    h("G.3 Embedded tracks per artist (iTunes)", 3)
    aud = csv("E5/artist_audio.csv")
    t = aud.merge(A[["artist_id", "case_s"]], on="artist_id").groupby(["audio_source", "case_s"]).n_tracks_embedded.describe().reset_index()
    table(t.rename(columns={"case_s": "case"}))
    h("G.4 Per-artist precision@5 / @10 (all 187 gold-A; 0 = no vector or no tags)", 3)
    AP = csv("E5/artist_precision.csv")
    AP["col"] = AP.method + "_" + AP.model + "_" + AP.source.str.replace("_preview", "").str.replace("E2_inventory", "tags")
    t = AP.pivot_table(index="artist_id", columns="col", values="p@10", aggfunc="first").reset_index()
    t5 = AP.pivot_table(index="artist_id", columns="col", values="p@5", aggfunc="first").add_suffix("@5").reset_index()
    t = t.merge(t5, on="artist_id")
    t.insert(1, "name", t.artist_id.map(name))
    t.insert(2, "case", t.artist_id.map(A.set_index("artist_id").case))
    for i, src in enumerate(sorted(aud.audio_source.unique())):
        t.insert(3 + i, f"tracks_{src}", t.artist_id.map(aud[aud.audio_source == src].set_index("artist_id").n_tracks_embedded))
    table(t.sort_values(["case", "artist_id"]))

    h("H. E6: quality vs density")
    h("H.1 Decision H1", 3)
    table(csv("E6/decision_h1.csv"))
    h("H.2 All regression slopes (every outcome x indicator x popularity control x model)", 3)
    M = csv("E6/models.csv")
    M["ci_excludes_0"] = ((M.ci_low > 0) | (M.ci_high < 0)).map({True: "*", False: ""})
    table(M.sort_values(["outcome", "model", "popularity_control", "indicator"]))
    h("H.3 Sensitivities S3 and S6", 3)
    table(csv("E6/sensitivity.csv"))
    h("H.4 Between-case association (Spearman over 5 case means)", 3)
    table(csv("E6/between.csv"))
    h("H.5 Binned curves, every outcome x indicator x bin (case-stratified bootstrap CI)", 3)
    table(csv("E6/curves.csv"))

    h("I. S4: Arabic-name matching (Mahraganat)")
    h("I.1 Arabic names proposed by each panel model and accepted (>= 2 of 3)", 3)
    table(csv("S4/arabic_names.csv"))
    h("I.2 Matches found", 3)
    table(csv("S4/matches.csv"))
    h("I.3 New MusicBrainz records", 3)
    table(csv("S4/new_mb_records.csv"))
    h("I.4 Coverage before / after", 3)
    table(csv("S4/coverage_before_after.csv"))

    h("J. Master per-artist table (gold-A, 187)")
    p("One row per gold-A artist: identity, density, popularity, gold-B, E2, E3, E4 (mode b any-of-k: 1 / 0 / A = abstained), E5 precision@10.")
    J = F[F.gold_a].reset_index()[["artist_id", "name", "case", "id_status", "n_mb_tags", "n_mb_genres", "n_mb_relations",
                                   "n_wd_statements", "n_wiki_langs", "deezer_fans", "lb_listeners"]]
    J["gold_b"] = J.artist_id.map(ST.status)
    J["gold_b_labels"] = J.artist_id.map(GB.groupby("artist_id").label.apply(lambda x: "; ".join(x)))
    ao = AO.set_index("artist_id")
    J["E2_relevant"] = J.artist_id.map(ao.has_relevant_label).map({True: "Y", False: ""})
    J["E2_failure"] = J.artist_id.map(ao.failure_class)
    J["E3_hit5"] = J.artist_id.map(csv("E3/artist_hits.csv").set_index("artist_id").hit5_any).map({True: "Y", False: ""})
    b = AO4[AO4["mode"] == "b"].pivot_table(index="artist_id", columns="col", values="cell", aggfunc="first")
    for c in b.columns:
        J["E4_" + c] = J.artist_id.map(b[c])
    for col in sorted(AP.col.unique()):
        J["E5_" + col] = J.artist_id.map(AP[AP.col == col].set_index("artist_id")["p@10"])
    table(J.sort_values(["case", "artist_id"]))

    h("K. Protocol amendments and post-hoc log (verbatim)")
    prot = (ROOT / "protocol.md").read_text(encoding="utf-8")
    p(prot[prot.index("## Amendment log"):].replace("## Amendment log", "### K.1 Amendment log (protocol.md)"))
    p((ROOT / "posthoc.md").read_text(encoding="utf-8").replace("# Post-hoc decisions", "### K.2 posthoc.md"))

    (R / "report_appendix.md").write_text("\n".join(out), encoding="utf-8")
    print("lines:", sum(x.count("\n") + 1 for x in out))


if __name__ == "__main__":
    main()
