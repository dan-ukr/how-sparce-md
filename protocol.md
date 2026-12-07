# Analysis protocol (frozen)

Frozen 22 Nov 2026, before gold-B, E2 relevance, E3, E4, E5 and E6 were run. E1 (descriptive) and the E2 label inventory had already been computed when this was written; nothing below depends on their values. Every later change goes into the amendment log at the end, with date and reason; decisions made after seeing data also go into `posthoc.md`.

Runbook: `D:\Capstone_experiments_runbook_EN (1).md` (supersedes the earlier version).

## 1. Step 0.2 decisions (accepted 22 Nov 2026)

1. **Asian Underground:** historical only (1993–2003). The modern sub-scene pool was never collected; no internal contrast.
2. **Mahraganat:** kept, flagged as the case with the weakest identity resolution (4/19 confirmed MBIDs). Sensitivity S4 after Arabic-name matching.
3. **Relaxed gold-A (≥1 key):** run as sensitivity S1.
4. **Audio source:** iTunes previews are the primary source for all cases (artist-level coverage 153/187 vs 134/187 for Deezer previews). Deezer full tracks (computed by Eleonora) enter as a second source when available.
5. **Unconfirmed identities:** main analysis uses all 187 gold-A artists with `id_status` as a flag; S3 = the 113 `confirmed` only.

## 2. No human annotator (decision of 22 Nov 2026)

No person annotates or adjudicates anything, the author included. Gold-A stays rule-based (≥2 independent keys). Gold-B is built by an LLM panel with a fixed adjudication rule (section 3). All accuracy figures are *agreement with a model-built, evidence-grounded reference*, never accuracy against expert truth. κ between panel models is called *panel agreement*.

## 3. Gold-B (step 0.3)

- **Panel:** `deepseek/deepseek-v4-pro`, `qwen/qwen4-max`, `x-ai/grok-4.7` via OpenRouter. Three families, disjoint from all E4 test models. Temperature 0, `seed` = run number, 3 runs per model, `response_format = json_object`.
- **Input:** only gold-A evidence. Passages (±700 characters, at most 3 per page) around the artist's name or its variants on every fetched evidence page (`code/evidence_fetch.py`, HTTP 200 only). Cached Wikipedia extracts are used for Wikipedia keys. Key descriptions without a URL are shown as non-citable context. If the name is not on the page, the first 800 characters are shown with a marker. **Platform labels (MB tags/genres, Wikidata genres, Deezer genres) are not shown,** because E2 grades exactly those labels against gold-B.
- **Prompt:** the `SYSTEM` text in `code/gold_b.py` (verbatim, frozen).
- **Ontology:** Wikidata. Each proposed label string is mapped by `wbsearchentities` (en) to the first hit that is an instance or subclass of music genre (Q188451) or of the genre classes listed in `GENRE_CLASSES`. Unmapped labels keep their normalised string (lower case, NFKC, punctuation stripped, trailing "music" removed). The unit of agreement is the QID, else the normalised string.
- **Adjudication rule:** a model's label set = labels present in ≥2 of its 3 runs. A label enters gold-B if it is in the label sets of ≥2 of 3 models **and** at least one agreeing model cites a fetched evidence URL for it. An artist with no gold-B label is `uncertain`; uncertain artists are excluded from accuracy denominators and their count per case is reported.
- **Agreement:** Fleiss κ over all (artist, proposed label) items, pairwise Cohen κ, and Fleiss κ on "artist has ≥1 scene-level label". Each model's stability is its mean pairwise Jaccard across its 3 runs. κ < 0.6 triggers one guideline revision and re-run (logged as an amendment).

## 4. Relevant label (E2, E3, E4)

A label is **relevant** for an artist if it matches a gold-B label of that artist that is **not broad**. A match means the same Wikidata QID, or the same normalised string as the gold-B label or as its Wikidata English label.

**Broad labels** (parent genres; a label on this list alone never counts). The list is matched by normalised name and by the QID that the same mapping resolves:
electronic, electronic dance music, electronica, dance, dance pop, house, deep house, tech house, techno, minimal techno, acid techno, industrial techno, hard techno, trance, ambient, experimental, IDM, breakbeat, drum and bass, dubstep, bass music, dub, trip hop, downtempo, hip hop, rap, trap, latin trap, pop, pop music, world, world music, african, african music, arabic, arabic music, arabic pop, latin, latin music, latin pop, reggaeton, urban, R&B, contemporary R&B, soul, funk, jazz, rock, indie, alternative, folk, club, afrobeats, afro house, kwaito, shaabi, chaabi, bhangra, asian music, indian music, Bollywood, plus all Deezer genre names (Deezer's taxonomy is a fixed list of broad categories).

Labels that name the case's scene or a sub-style of it (e.g. amapiano, private school piano, bacardi, neoperreo, perreo, mahraganat, electro chaabi, Asian Underground, Asian breakbeat, Kyiv/Ukrainian techno scene names) are not broad, but they count only when they are in the artist's gold-B.

## 5. E2 failure classes (priority order)

For artists in gold-B (`labelled`) with no relevant label, exactly one class each, in this priority order:
1. `colliding`: the artist has an inventory label that names a non-broad genre or scene which is **not** in its gold-B labels, while gold-B has a non-broad label. The label exists but points to another concept.
2. `untranslated`: the artist's only non-broad labels are in a language outside the Muzeeglot vocabulary (finalised after E3 OOV), or its Wikidata genre has no label in any Muzeeglot language.
3. `coarse`: the artist has inventory labels, all of them broad.
4. `absent`: no inventory label at all.

**Non-English source labels:** a scene-named label that appears only in a non-English source still counts as relevant if it matches a gold-B label (by QID or string). Its language is recorded and reported.

**Dilution:** for every broad label used by ≥1 scene artist (MB tag/genre sources), query MusicBrainz artist search `tag:"<label>"` with `limit=1`, read `count`, and report scene artists carrying the label / total MB artists with it. Live, at 1 request/s, cached, with a User-Agent carrying contact (via `enrich.Http`).

## 6. E3 (Muzeeglot)

- **Artefact:** `api/data/embeddings.csv` from `github.com/deezer/muzeeglot`, commit hash recorded. Languages: those in `languages.csv` (fr, en, es, nl, cs, ja).
- **Source labels:** E2 inventory labels with a known language that is in the vocabulary language set. MB tags (language `und`) are tried as English. Deezer genres are Italian (locale of the cache; see posthoc), and Italian is not covered.
- **Mapping:** for each source label in the vocabulary, take the cosine top-k labels in each target language ≠ source language (en, es, fr, nl, cs, ja); k ∈ {1, 5, 10}.
- **hit@k:** at least one of the artist's gold-B labels (normalised, matched against the target-language label strings and, where the gold-B label has a QID, its Wikidata labels in the target language) is among the top-k neighbours of at least one of the artist's source labels. Reported over artists-with-in-vocabulary-labels and over all labelled artists. Relevant-only variant: gold-B non-broad labels only.
- **Validity check first:** on known translation pairs (Wikidata genres with labels in ≥2 Muzeeglot languages), the share whose translation is in the top-1 / top-5. If top-5 < 0.5, the space is not cross-lingual in practice; report this and treat E3 as uninformative.
- **OOV:** share of source labels not in the vocabulary, per source and language; share of artists all of whose labels are OOV.

## 7. E4 (LLM annotator)

- **Test models:** `openai/gpt-5.4-mini`, `anthropic/claude-sonnet-5.5`, `google/gemini-3.8-flash`, `mistralai/mistral-large-4-0`. Temperature 0, 3 repetitions (seed = 1, 2, 3), `response_format = json_object`, max 800 output tokens, model ID and date recorded. Claude took part in gold-A verification (ENRICHMENT_PROCESS §8.2); its results are reported with that disclosure.
- **Population:** 187 gold-A artists, randomised order (seed 0). Mode (a): name only. Mode (b): name + MusicBrainz record (tags with counts, genres, type, country, area, begin date, relation counts by target type); artists without an MBID get "MusicBrainz record: none".
- **Prompt:** the `SYSTEM` text in `code/e4.py`. Development on 20 artists from other scenes (`DEV_ARTISTS` in `code/e4.py`), not from the test sets. Frozen after the dev run; any change is logged below.
- **Schema:** `{"genres": [...], "scene": "<string or null>", "known": true|false, "facts": {"country": ..., "active_from": ..., "associated_acts": [...]}}`.
- **Accuracy (vs gold-B; uncertain artists excluded):** top-1 = `scene` matches a relevant (non-broad) gold-B label; any-of-k = any of `scene` ∪ `genres` matches a relevant gold-B label. A label matches by mapping to a Wikidata QID (the same mapping as gold-B) or by normalised string. Abstention (`known: false`, or `scene` null with no genres) is reported separately and counted as not correct.
- **Hallucination (automatic, where an MBID exists):** `known: true` plus a contradiction with MusicBrainz: country ≠ MB country/area country (ISO or name match), or `active_from` more than 2 years from MB begin year. Rate = contradicting answers / answers with `known: true` and a checkable fact. There is no human audit; the runbook's 20% manual audit is replaced by an automatic check only (see posthoc).
- **Repetition aggregation:** majority over the 3 repetitions (correct if ≥2 of 3 are correct); per-repetition values also reported.
- **Case gap:** difference in accuracy (any-of-k) and hallucination rate between each case and the control (Amapiano), with artist-level bootstrap 95% CI (2000 resamples, seed 0).

## 8. Tag-kNN and E5 (audio-kNN)

- **Audio artist vectors:** iTunes preview embeddings (1 window per 30 s preview). MERT primary = mean of the 13 hidden-state layers; CLAP = the 512-d audio embedding. Windows → track mean → artist mean, then L2-normalised.
- **Tag vectors:** binary artist × label matrix from the E2 inventory. Wikidata labels are collapsed to QIDs; other sources use the normalised string. Cosine similarity. Artists with no tags = failure (precision 0), also reported separately.
- **Protocol:** pool all gold-A artists with a vector; leave-one-out; k ∈ {5, 10}; precision@k = share of neighbours from the query's case. **Lift** = precision@k / chance, chance = (n_case − 1)/(N − 1) within the pool used. Mean per case, with artist-level bootstrap 95% CI.
- **Sonic coherence (H3):** per case, mean within-case cosine minus mean cosine to artists of other cases.
- **Source sensitivity (S5):** iTunes only (main); Deezer only and pooled when Deezer vectors exist, with `audio_source` as a covariate.

## 9. E6 (quality vs density)

- **Outcomes:** `has_relevant_label` (E2), `hit@5` (E3), E4 `correct` any-of-k (each model, modes a and b), E5 precision@10 (audio MERT, audio CLAP, tag).
- **Density indicators** (separately, `log1p`): n_mb_tags, n_mb_genres, n_mb_relations, n_wd_statements, n_wiki_langs. No record → indicator coded 0 plus a `no_record` flag in regressions; in binned curves, "no record" is its own bin.
- **Bins:** "no record", "0" (record exists, empty), then tertiles of the positive values (pooled over cases).
- **Popularity covariate:** primary log10(deezer_fans + 1), with missing coded 0 and `popularity_missing` = 1. Secondary: log10(lb_listeners + 1).
- **Models:** logistic (binary) / OLS (precision) with case fixed effects; report the within-case slope of the density indicator with and without the popularity covariate. Mixed model with random case intercept as a sensitivity only. Artist-level bootstrap CIs stratified by case, 2000 resamples, seed 0.
- **With and without popularity-missing artists:** both reported.

## 10. Decision thresholds (section 10 of the runbook)

Per case. "Sparse cases" = the four non-control cases (a priori design of the plan).

- **Labels recover the scene:** Outcome A (share of labelled artists with ≥1 relevant label) ≥ 0.70. **Labels fail:** Outcome A ≤ 0.30. In between: partial.
- **Mapping repairs (H2 rejected):** E3 hit@5 over all labelled artists ≥ 0.50 in a sparse case. Otherwise H2 is supported for that case.
- **Audio compensates:** audio precision@10 lift ≥ 2.0, with the lower 95% CI of the lift > 1.0 (best of MERT/CLAP, reported for both). **Audio fails:** lift < 1.5 or CI includes 1.
- **Failure depends on density (H1):** for ≥2 of the 5 density indicators, the within-case logistic slope on `has_relevant_label` (with popularity control) is positive and its 95% bootstrap CI excludes 0. If no indicator meets this, "failure does not depend on density".
- **H3:** supported if audio compensates in at least one case whose sonic coherence is above the median of the five and fails in at least one below it.

## 11. Sensitivity analyses

S1 relaxed gold-A (≥1 key: adds the excluded artists whose `n_keys` ≥ 1) for E1/E2. S2 E1/E2 on `Artists_excluded`. S3 confirmed identities only (113). S4 Mahraganat after Arabic-name matching (if MB/Deezer matches change). S5 single audio source. S6 E6 without popularity-missing artists.

## Amendment log

| Date | Section | Change | Reason |
|---|---|---|---|
| 22 Nov 2026 (A1) | §5 | Operational failure classes: **colliding** = a non-broad inventory label that is *readable* (mapped to a Wikidata QID, or language in the Muzeeglot set or Latin-script MB tag) is not in the artist's gold-B, while gold-B has a non-broad label; **untranslated** = non-broad labels exist but none is readable; then coarse, absent. A labelled artist whose readable non-broad labels miss gold-B while gold-B itself has only broad labels counts as colliding. | With "colliding" first, any non-broad label that misses gold-B would always be colliding, so "untranslated" could never fire. Made before gold-B or E2 classification results existed. |
| 22 Nov 2026 (A2) | §7 | E4 matching: after stripping parentheses, a relevant (non-broad) gold-B label also matches when it occurs as whole words inside the model's label (e.g. "Durban gqom scene" ⊃ "gqom"). | Dev set (20 non-test artists): models routinely add a city or "scene" to the name. Decided on dev outputs only, before any test call. |
| 22 Nov 2026 (A3) | §7 | `max_tokens` 3000 for all E4 models; `mistralai/mistral-large-4-0` runs with `reasoning.effort = low`, the lowest it accepts, since it cannot switch reasoning off. JSON parsing takes the last complete JSON object in the reply. | Dev set: Mistral spent all 800 tokens reasoning (19/20 empty answers); Claude sometimes wrote prose or a corrected second object. After the fix: 20/20/20/19 valid. E4 prompt frozen after this dev run. |
| 22 Nov 2026 (A4) | §3 | Gold-B panel `max_tokens` raised from 1200 to 4000, with 24 parallel calls. Responses cut off by the old limit before any answer (empty content, `finish_reason = length`: DeepSeek 55/159, Qwen 5/162 at that point) were re-requested; complete responses were kept. JSON parsing takes the last complete object. | DeepSeek-V4-Pro reasons before answering and used the whole budget. Detected from response metadata during the run, before any adjudication or result was computed. |
| 22 Nov 2026 (A6) | §3 | Panel agreement Fleiss κ = 0.527 (items) is below the 0.6 threshold; the "revise guidelines and re-run" step was **not** carried out (author's decision, cost). The first-round gold-B is used as is; κ is reported as below threshold. Responses that still hit the 4000-token limit (8) are accepted as final (no answer = no labels). | Re-running the panel would cost ~$16. A stricter label normalisation was tested on the cached output and did not raise κ (0.521), so the disagreement is substantive (granularity, run-to-run noise), not spelling. |
| 23 Nov 2026 (A7) | §7 | E4 matching: instead of mapping every model label to a QID by Wikidata search, each relevant gold-B concept is expanded to its Wikidata labels and aliases in all languages; a model label matches if its normalised form equals one of these names, or (A2) contains one of ≥4 characters as whole words. | Wikidata rate-limited the per-label search to ~5 labels/min (1,955 labels ≈ 6 h). Same question (does the model name the gold concept?), more spelling variants covered. Decided before any E4 accuracy was computed. |
| 22 Nov 2026 (A5) | §9 | E6 implementation details: logistic fits use a light ridge (C = 100) because some cases have all-0 or all-1 outcomes (separation); the mixed-model sensitivity is a linear probability model with a random case intercept (statsmodels MixedLM); E3 outcome = hit@5 against any gold-B label (primary) and relevant gold-B labels (secondary); sensitivities S3/S6 run on the E2 outcome and the audio E5 outcomes. | Implementation choices not fixed in §9, written before E6 ran. |
