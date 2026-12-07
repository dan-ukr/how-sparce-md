# Post-hoc decisions

Every decision taken after seeing the corpus or a result. Each is reported as post-hoc in the write-up.

## From corpus building (stage 2, before the experiments)

- Representativeness rule: expand beyond stage-1 artists only with ≥3 keys, artist-level evidence, or an own Wikipedia article naming the scene (`Run_meta.representative_rule`).
- Period limits for added tracks per case (`Run_meta.period_for_added_tracks`).
- Arca accepted into gold-A for Neoperreo (Wikipedia + Hypebot) although it was the stage-1 example of label collision.
- Wegz / Rozzma: boundary decisions for Mahraganat vs Egyptian hip-hop (see ENRICHMENT_PROCESS).
- Ma3azef NTS show counted as DJ evidence, not press; its non-mahraganat acts (The Synaptik, Muqata'a, Liqid) not included.
- Gold-A web verification read LLM-written search summaries (ENRICHMENT_PROCESS §8.2).

## 22 Nov 2026 (experiments day)

1. **No human annotator anywhere** (author's decision): gold-B is built by an LLM panel and adjudicated by rule. The runbook's E4 "manual audit of a random 20%" of hallucinations cannot be done; only the automatic MusicBrainz contradiction check is run.
2. **MusicBrainz data exists only for `confirmed` artists.** Enrichment pulled MB records (and, through the MB url relation, Wikidata/Wikipedia/ListenBrainz) only for the 113 confirmed MBIDs. The 61 `candidate` gold-A artists all have an MB candidate (`has_mb_candidate`) whose record was not pulled. In E1 they count as "no MB record"; this pushes MB coverage down, most in Amapiano (30 candidates) and Mahraganat (9). Reported next to every MB-based coverage figure.
3. **Deezer genre names are Italian.** The Deezer API localises genre names by client IP and the cache was filled from Italy (e.g. "Musica Africana", "Classica", "Colonne sonore"). Each genre id has exactly one name in the cache. In the E2 inventory, Deezer labels carry language `it`, and the genre id is kept. All Deezer genres are treated as broad (protocol §4).
4. **Wikipedia categories not in the inventory:** the cache holds article extracts only, and the runbook allows categories "where cheap".
5. **Truncated evidence URLs:** stage-2 stored some evidence URLs cut at about 80 characters (e.g. `https://www`, the donttakefake and hypebot article URLs), so they 404. 112/134 evidence URLs fetched with HTTP 200 (`results/gold_b/evidence_fetch_log.csv`). Not repaired, because repairing would mean new searches after seeing the data.
6. **Wikipedia evidence keys without a URL** (124 keys) are made citable from the cached article extract, with the URL rebuilt as `https://<lang>.wikipedia.org/wiki/<Title>`.
7. **Panel "level" (scene vs genre) is unstable** in the smoke test (Cyfred: amapiano tagged "genre" by 2 models, "scene" by 1). Relevance therefore uses the frozen broad-label list (protocol §4), not the panel's level; the level is only reported.
8. **Muzeeglot covers fr, en, es, nl, cs, ja.** It has no Ukrainian, Arabic, Zulu, Bengali, Hindi, Urdu or Italian, so native-language labels for Kyiv and Mahraganat are OOV by construction. This was known before E3 ran.
9. **Embedder bug fixed:** `embed_tracks_for_eleonora.py` called `laion_clap.CLAP_module` (no such attribute); fixed to `CLAP_Module`. No effect on outputs, since the script could not run before.
10. **iTunes previews are ~29.93–29.98 s,** so the window rule gives exactly one window per track. Preview audio was stored temporarily on disk to run the embedder and is deleted after embedding (runbook I6/I7: no audio kept).
12. **Duplicate Deezer pages replaced (author's decision after the E1 check).** Rule in `code/artists.py`: when a gold-A artist's matched page has < 100 fans and an identically named page has ≥ 10× the fans, the larger page becomes `deezer_id` (fans covariate) and the old page is kept as `deezer_alt_id`. Deezer genres are taken from both pages' albums. Applied to 2 artists (`data/deezer_fixes.csv`): Young Stunna (AMA-067) 82 → 35,339 fans; Mohamed Ramadan (MAH-012) 35 → 516,649 fans. Features, E1 and the E2 inventory were rebuilt; gold-B, E4 and E5 do not use Deezer pages.
13. **E4 hallucination rule corrected after seeing the rates.** The frozen rule (protocol §7) also flagged `active_from` more than 2 years from the MB begin year. For a Person, MB "begin" is the **birth** date: the difference is a median of 22 years and 98% of person checks "failed", giving 30–74% contradiction rates driven by the definition. The year check now applies to Groups only (MB begin = formation; 22% off by > 2 years); the country check is unchanged. Country mismatches (13% of checkable answers) include real ambiguity between country of origin and base (e.g. Venezuelan-born artists MB lists as Spain-based).
14. **S4 Deezer matches by Arabic name are partly stub pages:** 7 of the 13 Deezer pages found have < 15 fans. Real gains: Hassan Shakosh (9,210 fans), Hamo Bika (1,358), Omar Kamal (1,330), Abyusif (97), 3enba (182). The MB records found (5) have no tags and no genres.
15. **Mistral Large 4: 103 of 1,122 E4 responses unparseable** (reasoning still consumed the 3,000-token budget, or no JSON). They count as abstentions, not as wrong answers.
11. **E1 was computed before `protocol.md` was frozen.** It is descriptive and protocol-independent. The a priori "sparse cases" definition (the four non-control cases) was not changed after seeing E1, although E1 shows Amapiano is sparse in MusicBrainz too.

## 30 Nov 2026 (Deezer delivery, reviewer checks)

16. **E3 correction (reproducibility bug).** `e3.py` merged each gold concept's Wikidata labels from all cached copies with "last one wins". E4's alias lookups (23 Nov) added newer copies, so the 22 Nov run used different label strings for a few concepts. Labels are now the union of all cached copies (order-independent). Corrected relevant hit@5: Kyiv 0 → 0.067 (1/15), Neoperreo 0 → 0.028 (1/36); Asian Underground unchanged (0.038). 5 artists changed at k = 1/5/10, all in the "relevant" variant. H2 verdict unchanged. The 22 Nov artist hits are kept as `results/E3/artist_hits_2026-11-22.csv`.
17. **Deezer embeddings are 30-s previews, not full tracks** (delivery README). The runbook's "deezer_full" source does not exist; the comparison is preview vs preview. MERT pipelines match (time-mean per layer, one pass). CLAP differs: ours is the LAION music checkpoint on **one random 10-s crop** of each preview (`laion_clap` `rand_trunc`, seed 0); Deezer's is `laion/clap-htsat-unfused` averaged over three 10-s windows.
18. **Mean-centred vectors and per-layer MERT results are exploratory**, not in the frozen protocol (protocol §8 fixes the mean of all 13 layers, uncentred).
19. **Deezer delivery is confidential** (README): kept in `D:\capstone_deezer_delivery\`, read through `DEEZER_EMB_DIR`, never copied into the repo.
20. **Full re-run from the final cache (30 Nov 2026, `code/run_all.py`).** 60 of 77 result tables were identical; the rest differed only in row order (E4(c) retrieval/evidence) or because the cache had grown since the first run:
    - **E3** now sees more cached Wikidata translations: 752 validity pairs (top-1 0.944, top-5 1.00) instead of 374; "any" hit@5 for Asian Underground 0.269 (was 0.192); mapping accuracy over 780 testable pairs, hit@5 0.367 (identity pairs 1.00, others 0.317). Relevant (scene-specific) results are unchanged, and so is H2. E3 is now stable: two consecutive runs give identical tables.
    - **S4** re-made MusicBrainz searches that had failed in the first run: MBIDs 4 → **8** of 19 (was 7); one new record has 1 tag and 1 genre.
    - **E6** follows from the E3 change; H1 remains 3/5.
    - Paid LLM calls are now made only with `CAPSTONE_LIVE=1`; the re-run made none (one gold-B call was re-requested before this switch existed).
