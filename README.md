# How sparse are genre metadata for niche music scenes?

MSc capstone (Computing for Data Science, unibz). This repository holds the corpus, the enrichment pipeline and every experiment (E1–E6, E4(c)) behind the question:

> *How sparse are genre metadata for niche music scenes, and does that sparsity hinder music recommendation?*

Five cases are compared: **Amapiano** (control), **Neoperreo**, **Kyiv techno/rave** (Ukrainian artists only), **Asian Underground** (historical, 1993–2003) and **Mahraganat**. The corpus has 1,750 tracks (350 per case), 187 gold-A artists and 91 excluded artists. Three hypotheses are tested:

- **H1:** label quality falls with metadata density, at constant popularity;
- **H2:** cross-lingual label mapping does not repair the sparsity;
- **H3:** audio compensates for sonically coherent scenes but not for socially constituted ones.

Everything is designed to be re-run. Rules were frozen before results were seen (`protocol.md`), every later decision is logged (`posthoc.md`), and every API response is cached. With the cache, the whole analysis reproduces offline, deterministically and at no cost.

---

## What you need

| | Needed for | Notes |
|---|---|---|
| **Python 3.10** + `requirements.txt` | everything except audio embedding | `pip install -r requirements.txt` |
| **`enrichment/cache.sqlite`** (≈ 380 MB) | an exact, offline, free re-run | Not in git (too large). It holds every API response used: MusicBrainz, Deezer, iTunes, Wikidata, Wikipedia, ListenBrainz, Discogs, evidence pages, and all LLM answers. Ask the author for a copy. Without it, scripts fetch live and results will drift as the sources change |
| A second venv + `requirements-embed.txt` | recomputing audio embeddings only | `laion_clap` needs `numpy<2`, so keep it apart (install steps are in the file). CPU is enough (~2 h for 1,441 previews) |
| LAION-CLAP checkpoint `music_audioset_epoch_15_esc_90.14.pt` | recomputing CLAP embeddings | from `huggingface.co/lukewys/laion_clap`. MERT-v1-95M is downloaded automatically from Hugging Face |
| `OPENROUTER_API_KEY` | new LLM calls only | Not needed for a re-run from the cache. Paid calls happen **only** when `CAPSTONE_LIVE=1` is set; otherwise uncached calls are skipped and counted |
| Your own contact in the MusicBrainz User-Agent (`enrich.py`) | new MusicBrainz calls only | MusicBrainz asks for a meaningful User-Agent with contact, at 1 request/s |
| Muzeeglot embeddings (E3) | E3 | `github.com/deezer/muzeeglot`, commit `f29786a`, files `api/data/embeddings.csv` and `languages.csv` into `data/muzeeglot/`. No licence is published, so they are not redistributed here |
| Deezer delivery (25 Nov 2026) | the Deezer side of E5 and `e5_sources.py` | **Confidential**, not part of this repository. Point `DEEZER_EMB_DIR` to its `embeddings/` folder. Without it, E5 runs on iTunes only and `e5_sources.py` is skipped |

---

## Quick start (re-run everything from the cache)

```bash
pip install -r requirements.txt
python code/run_all.py                 # all steps in order, offline, ≈ 15 min, $0
python code/run_all.py --from e5       # resume from a step
python code/run_all.py --only e4c_score
```

`run_all.py` lists the steps in their dependency order. Each script can also be run on its own, e.g. `python code/e1.py`.

---

## Repository map

| Path | Content |
|---|---|
| `capstone_corpus_stage2.xlsx`, `capstone_corpus_stage2_tracks.csv` | the corpus: tracks, gold-A artists, excluded artists, run metadata |
| `enrich.py`, `tracks.py`, `review.py`, `dz_retry.py`, `deezer_manifest.py`, `describe.py` | corpus building and enrichment (stages 1–2); see `ENRICHMENT_PROCESS.md` |
| `itunes_manifest.py`, `embed_tracks_for_eleonora.py` | preview manifest + download, and the MERT/CLAP embedder |
| `code/` | one script per experiment step (below) |
| `data/` | derived inputs: `artists.csv`, `features.parquet`, `gold_b.csv`, `deezer_fixes.csv` |
| `embeddings_itunes/` | per-track MERT (13 × 768) and CLAP (512) vectors of the iTunes previews; no audio |
| `results/` | one folder per experiment; CSVs carry `run_date` and `input_hash` |
| `protocol.md` | frozen analysis rules and the amendment log (A1–A7) |
| `posthoc.md` | every decision taken after seeing data or results |

---

## The pipeline

```mermaid
flowchart LR
  C[corpus + cache] --> A[artists.py] --> F[features.py] --> E1[e1.py]
  A --> I[e2.py inventory]
  EV[evidence_fetch.py] --> GB[gold_b.py]
  I --> E3[e3.py] --> CL[e2.py classify / dilution]
  GB --> E3 & CL & E4[e4.py] & E4C[e4c.py]
  EMB[embeddings] --> E5[e5.py] & E5S[e5_sources.py]
  CL & E3 & E4 & E5 & F --> E6[e6.py]
  GB --> AUD[goldb_audit.py]
  E3 --> DEC[e3_decompose.py]
  E4 --> CON[e4_consistent.py]
```

| Step | Script | What it does | Paid calls (from scratch) |
|---|---|---|---|
| 0.1 | `code/artists.py` | artist table (IDs, identity status), duplicate-Deezer-page rule | – |
| 0.5 | `code/features.py` | density and popularity features; NaN = no record, 0 = empty record | – |
| E1 | `code/e1.py` | coverage and depth of metadata per case; figures | – |
| E2 | `code/e2.py inventory · classify · dilution` | label inventory (MB, Wikidata, Deezer), relevance against gold-B, failure classes, MusicBrainz dilution | – |
| 0.3 | `code/evidence_fetch.py`, `code/gold_b.py` | evidence pages; gold-B by a 3-model LLM panel with rule-based adjudication and κ | ≈ $16 |
| E3 | `code/e3.py`, `code/e3_decompose.py` | Muzeeglot cross-lingual mapping; vocabulary vs mapping failures | – |
| E4 | `code/e4.py dev · run`, `code/e4_consistent.py` | LLM annotator, name only (a) and with the MusicBrainz record (b); precision/recall/coverage at fixed K | ≈ $10 |
| E4(c) | `code/e4c.py retrieve · evidence · dev · run · score` | name + retrieved web evidence, kept separate from the gold-B evidence; citation check | ≈ $15 |
| E5 | `code/e5.py`, `code/e5_sources.py` | tag-kNN and audio-kNN (MERT, CLAP), iTunes vs Deezer previews | – |
| E6 | `code/e6.py` | outcome vs density, within-case slopes, popularity control, bootstrap CIs | – |
| S4 | `code/s4_arabic.py` | Arabic-script re-matching for Mahraganat | < $0.10 |
| reports | `code/report_appendix.py`, `report2_figures.py`, `report3_numbers.py` | full tables and figures for the written reports | – |

The amounts are what the original run cost on OpenRouter (22–30 Nov 2026). A re-run from the cache costs nothing.

### Audio embeddings (optional, slow)

The preview audio itself is not kept (store terms; runbook rule "no audio stored"). To recompute:

```bash
python itunes_manifest.py              # builds itunes_tracks_manifest.csv and downloads previews to itunes_previews/
# in the embedding venv:
python embed_tracks_for_eleonora.py --input itunes_tracks_manifest.csv --audio-dir . \
       --out embeddings_itunes --clap-ckpt <path>/music_audioset_epoch_15_esc_90.14.pt
# then delete itunes_previews/
```

Two details matter for comparability. Previews are about 30 s, so each track gives **one** window. And `laion_clap` embeds a **random 10-s crop** of it (seed 0). Apple may change or retire preview URLs, so new downloads can differ from the originals.

---

## How reproducible is it?

- **From the cache: exactly.** All scripts read the cache first, every live response is written back, seeds are fixed (bootstrap, sampling, LLM `seed` = repetition) and LLM temperature is 0. Verified on 30 Nov 2026: a full `run_all.py` from the final cache took about 15 minutes, made no paid call, and two consecutive runs give identical tables. The numbers that moved relative to the first run (because the cache had grown in between) are listed in `posthoc.md`, item 20.
- **From scratch: approximately.** MusicBrainz, Deezer, Wikidata and the web change over time; Deezer genre names depend on the client's country (the cache was filled from Italy); and LLM providers are not bit-deterministic even at temperature 0 (run-to-run Jaccard 0.80–0.94 for the gold-B panel). Expect the same conclusions, not identical numbers.
- **What is model-built.** There is **no human annotator** anywhere (author's decision). Gold-A is rule-based (≥ 2 independent evidence keys); gold-B is built by an LLM panel (DeepSeek V4 Pro, Qwen 4 Max, Grok 4.7) and adjudicated by a fixed rule. "Accuracy" therefore means agreement with a model-built, evidence-grounded reference, and κ is panel agreement, not agreement between people.

---

## Data and licences

- Only identifiers, MBIDs, annotations and aggregate statistics are released. No audio, no evidence-page text, no Reddit text.
- The Deezer delivery is confidential and must not be redistributed or published without Deezer's review.
- MERT-v1-95M is CC BY-NC 4.0 (non-commercial use).
- The Muzeeglot embeddings carry no published licence.

## Further reading

`ENRICHMENT_PROCESS.md` (how the corpus and gold-A were built) · `Capstone_corpus_stage2_UA.md` (corpus description) · `protocol.md` · `posthoc.md`.
