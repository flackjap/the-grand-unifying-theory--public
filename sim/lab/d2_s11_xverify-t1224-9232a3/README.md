# Reproducibility README — Technical Report Section 11 Cross-Provider Audit (`t1224-9232a3`)

All scripts in `sim/lab/d2_s11_xverify-t1224-9232a3/` use the Python 3 standard library only, never edit `publication/2026-12/**` or any file outside `scope_paths`, and run cleanly with `python3 -IB` (isolated mode, no bytecode caches).

## 1. Mechanical Extraction of Section 11 Units

Extracts all statement units from `### 11.1` through `### 11.9` dynamically by heading delimiter (no hard-coded line numbers) per sealed `PREREG.md` §3–§4:

```sh
python3 -IB sim/lab/d2_s11_xverify-t1224-9232a3/extract_units.py \
  --report publication/2026-12/TECHNICAL_REPORT.md \
  --out-tsv data/lab/scratch/extracted_units.tsv \
  --coverage-log data/lab/d2_s11_xverify-t1224-9232a3/coverage.log
```

## 2. Exhaustive Register Tag and Locator Check (Fail-Closed)

Verifies every `[reg: ID; KIND; STATUS]` tag (114 tags), 61/61 target-family `OPEN_QUESTION` coverage, `[unreg: U11-n]` table matching, file paths, `§x.y` cross-references, and `OD-xxx` mentions. Exits non-zero (`1`) if any tag mismatch, missing `OPEN_QUESTION`, `[unreg:]` mismatch, or missing/out-of-range file path occurs:

```sh
python3 -IB sim/lab/d2_s11_xverify-t1224-9232a3/check_tags_locators.py \
  --report publication/2026-12/TECHNICAL_REPORT.md \
  --register publication/2026-12/CLAIMS_REGISTER.md \
  --out-log data/lab/d2_s11_xverify-t1224-9232a3/locators.log
```

## 3. Independent Verdict Validation and Tally

Re-extracts all units from `publication/2026-12/TECHNICAL_REPORT.md`, verifies 1-to-1 `(unit_id, subsection, unit_type, start_line, end_line, unit_text_sha256)` correspondence with `units.csv` and `primary_trace.csv`, validates closed verdict/severity vocabularies and locator rules, and recomputes all verdict and severity totals:

```sh
python3 -IB sim/lab/d2_s11_xverify-t1224-9232a3/tally_verdicts.py \
  --report publication/2026-12/TECHNICAL_REPORT.md \
  --units-csv data/lab/d2_s11_xverify-t1224-9232a3/units.csv \
  --trace-csv data/lab/d2_s11_xverify-t1224-9232a3/primary_trace.csv \
  --out-log data/lab/d2_s11_xverify-t1224-9232a3/tally_check.log
```

## 4. Two-Run Byte-Identity Reproducibility Check

Runs `extract_units.py` and `tally_verdicts.py` twice independently into `$LAB_SCRATCH/run_compare/` and verifies byte-for-byte equality across both runs:

```sh
python3 -IB sim/lab/d2_s11_xverify-t1224-9232a3/run_compare.py \
  --report publication/2026-12/TECHNICAL_REPORT.md \
  --units-csv data/lab/d2_s11_xverify-t1224-9232a3/units.csv \
  --trace-csv data/lab/d2_s11_xverify-t1224-9232a3/primary_trace.csv \
  --out-log data/lab/d2_s11_xverify-t1224-9232a3/run_compare.log
```

## 5. Planted Controls Deck Generation, Blind Grading, and Unblinding

1. Generate the 16-item shuffled controls deck (12 negative controls across all 6 defect classes from mutated copies in `$LAB_SCRATCH/controls_scratch/` + 4 unmodified positive controls, fixed seed `20261224`) and seal `controls_key.csv` into `controls_key.sha256.txt` without printing key contents:

```sh
python3 -IB sim/lab/d2_s11_xverify-t1224-9232a3/build_controls.py \
  --report publication/2026-12/TECHNICAL_REPORT.md \
  --out-dir data/lab/d2_s11_xverify-t1224-9232a3 \
  --seed 20261224
```

2. Blind-grade `data/lab/d2_s11_xverify-t1224-9232a3/controls_deck.tsv` in an isolated fresh-context session (forbidden from reading `controls_key.csv`, `build_controls.py`, `units.csv`, or Section 11 of `TECHNICAL_REPORT.md`), write `controls_blind_grades.tsv`, and seal its SHA-256 into `controls_blind_grades.sha256.txt`.

3. Verify both seals (`controls_key.sha256.txt` and `controls_blind_grades.sha256.txt`), unblind, and score into `controls.log`:

```sh
python3 -IB sim/lab/d2_s11_xverify-t1224-9232a3/unblind_controls.py \
  --dir data/lab/d2_s11_xverify-t1224-9232a3
```
