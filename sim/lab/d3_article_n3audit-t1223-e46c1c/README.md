# Scripts for Blind Cross-Provider Semantic N3-Overreach & Superseding-Note Audit (`t1223-e46c1c`)

Stdlib-only Python 3 scripts (no imports from `sim/lab/d3_article/*` or `t1217`/`t1222` scripts).

## Files

- `extract_sentences.py`: Deterministic Markdown body-sentence extractor implementing `PREREG.md` §4. Asserts exact tag-span conservation for `[reg: ...]` and `[reg-unrev: ...]` against a raw regex scan of `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md`.
- `check_coverage.py`: Verifies 1:1 coverage between `sentences.csv` and `verdicts.csv` (no missing or orphan IDs), closed 6-category rubric compliance, one-sentence reasons and minimal-rewording word-count bounds on non-OK rows, exact `(sentence_id, entry_id)` coverage and consistency in `superseding_check.csv`, tag-span conservation, and SHA-256 verification of `PREREG.sha256.txt`, `inputs_sha256.txt`, and `SHA256SUMS.txt`.
- `run_controls.py`: Runs all 6 pre-registered integrity controls (`I0`–`I5`) and all 11 pre-registered semantic mutation controls (`M01`–`M11`, non-blind, disclosed per `PREREG.md` §6.2) exclusively inside `data/lab/scratch/controls/` and writes `data/lab/d3_article_n3audit-t1223-e46c1c/controls.csv`.

## Exact Reproduction Commands

Run from the repository root:

```bash
# 1. Verify sealed PREREG hash
shasum -a 256 -c research/track-d/D3-article-n3audit-t1223-e46c1c/PREREG.sha256.txt

# 2. Extract body sentences and verify determinism (byte-identical across two runs)
python3 sim/lab/d3_article_n3audit-t1223-e46c1c/extract_sentences.py \
  --article publication/2026-12/POPULAR_SCIENCE_ARTICLE.md \
  --out data/lab/scratch/repro_sentences_1.csv
python3 sim/lab/d3_article_n3audit-t1223-e46c1c/extract_sentences.py \
  --article publication/2026-12/POPULAR_SCIENCE_ARTICLE.md \
  --out data/lab/scratch/repro_sentences_2.csv
cmp -s data/lab/scratch/repro_sentences_1.csv data/lab/scratch/repro_sentences_2.csv
cmp -s data/lab/scratch/repro_sentences_1.csv data/lab/d3_article_n3audit-t1223-e46c1c/sentences.csv

# 3. Verify coverage, superseding-note consistency, pinned input hashes, and SHA256SUMS
python3 sim/lab/d3_article_n3audit-t1223-e46c1c/check_coverage.py \
  --inputs-sha data/lab/d3_article_n3audit-t1223-e46c1c/inputs_sha256.txt \
  --sha256sums data/lab/d3_article_n3audit-t1223-e46c1c/SHA256SUMS.txt \
  --totals-out data/lab/scratch/repro_totals.csv
cmp -s data/lab/scratch/repro_totals.csv data/lab/d3_article_n3audit-t1223-e46c1c/totals.csv

# 4. Verify frozen verdicts hash and SHA256SUMS manifest
shasum -a 256 -c data/lab/d3_article_n3audit-t1223-e46c1c/verdicts_freeze.sha256.txt
shasum -a 256 -c data/lab/d3_article_n3audit-t1223-e46c1c/SHA256SUMS.txt

# 5. Re-run all 6 integrity controls and 11 semantic mutation controls in scratch
python3 sim/lab/d3_article_n3audit-t1223-e46c1c/run_controls.py \
  --out data/lab/scratch/repro_controls.csv
cmp -s data/lab/scratch/repro_controls.csv data/lab/d3_article_n3audit-t1223-e46c1c/controls.csv
```
