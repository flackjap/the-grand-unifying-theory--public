# Verification Scripts — `t1224-7274e3` (Technical Report Foundation Units Audit)

Standard-library-only Python 3 scripts run in isolated mode (`python3 -I`) to reproduce the mechanical extraction, negative controls (R0 historical template pool and R1 supplementary subtle-control pool), fail-closed coverage and live `[reg: ...]` tag verification, fail-closed programmatic locator verification, independent verdict tally, and two-run byte-identity check for the audit of `publication/2026-12/TECHNICAL_REPORT.md` §§3.1–3.3, 3.7, 3.8, 3.10, 3.11, §§4.1, 4.2, 4.8, and §7.7.

## Scripts

- `extract_units.py` — locates the 11 in-scope subsections dynamically by exact `### ` heading line, applies the sealed mechanical extraction rule (literal `- ` bullets and Markdown table data rows excluding headers/separators), logs any non-matching lines separately, and extracts all `[reg: ...]` tags.
- `build_controls.py` — historical R0 generator producing 14 template-based semi-blind negative controls (`seed=20261224`), `controls_key.csv`, `controls_key.sha256.txt`, and a scratch blind deck (retained unmodified as the R0 historical record; see `VERIFICATION.md` §3.2 for its template-weakness disclosure).
- `unblind_controls.py` — verifies `controls_key.csv` against `controls_key.sha256.txt` (fail-closed), projects R0 originals into `units.csv`/`primary_trace.csv`, and scores R0 controls into `controls.log`.
- `build_subtle_controls_r1.py` — R1 supplementary generator constructing 14 non-template subtle defect variants (genuine clause deletions, realistic superseded-verdict reversions including `§3.6` L131, valid-but-wrong live Status/Kind labels, subtle digit transpositions, subtle sign/inequality flips, and natural-prose N3/N4 overreaches) shuffled with 14 distinct unmodified `FAITHFUL` originals (`seed=202612241`), writing `controls_r1_key.csv`, `controls_r1_key.sha256.txt`, and `controls_r1_deck.tsv`.
- `score_subtle_controls_r1.py` — verifies both `controls_r1_key.sha256.txt` and `controls_r1_blind_grades.sha256.txt` (fail-closed) and scores both sensitivity (14 subtle controls) and specificity (14 unmodified originals) into `controls_r1.log`.
- `check_coverage.py` — independently re-extracts units, verifies 1-to-1 coverage against `units.csv` and `primary_trace.csv`, validates the closed 8-label verdict set, and verifies every `[reg: ...]` tag in scope against live `publication/2026-12/CLAIMS_REGISTER.md` **fail-closed**: any ID, Kind, or Status mismatch causes `COVERAGE_CHECK=FAIL` (exit 1) unless the unit carries a `TAG-MISMATCH` verdict (primary or secondary). Writes `coverage.log`.
- `check_locators.py` — fail-closed programmatic locator checker verifying every `file:line` and ID-bound `CLAIMS_REGISTER.md` / `B4S_CONSISTENCY_AUDIT.md` locator across `primary_trace.csv`, `units.csv`, and `VERIFICATION.md` (file existence, line bounds, non-blank lines, ID/range-on-line match, and dated-note section match). Exits 1 on any mismatch. Writes `locators.log`.
- `tally_verdicts.py` — independent verdict tally reading only `units.csv` and writing `tally_check.log`.
- `run_compare.py` — runs `extract_units.py` and `tally_verdicts.py` twice into `$LAB_SCRATCH/determinism/{run1,run2}`, checks byte-for-byte SHA-256 identity across both runs and against the committed `tally_check.log`, and writes `run_compare.log`.

## Exact Reproduction Commands (from repository root)

1. Verify preregistration seal and starting input hashes:
```bash
shasum -a 256 -c research/track-d/D2-foundation-xverify-t1224-7274e3/PREREG.sha256.txt
shasum -a 256 publication/2026-12/TECHNICAL_REPORT.md publication/2026-12/CLAIMS_REGISTER.md publication/2026-12/REFERENCES.md
```

2. Run mechanical unit extraction (into `$LAB_SCRATCH`):
```bash
python3 -I sim/lab/d2_foundation_xverify-t1224-7274e3/extract_units.py \
  --report publication/2026-12/TECHNICAL_REPORT.md \
  --out-dir data/lab/scratch/repro_extract
```

3. Reproduce R0 and R1 negative-control keys and verify seals + R1 scoring:
```bash
python3 -I sim/lab/d2_foundation_xverify-t1224-7274e3/build_controls.py \
  --extracted data/lab/scratch/repro_extract/extracted_units.tsv \
  --key-out data/lab/scratch/repro_controls_key.csv \
  --key-sha-out data/lab/scratch/repro_controls_key.sha256.txt \
  --deck-out data/lab/scratch/repro_blind_deck.tsv
cmp data/lab/scratch/repro_controls_key.csv data/lab/d2_foundation_xverify-t1224-7274e3/controls_key.csv
shasum -a 256 -c data/lab/d2_foundation_xverify-t1224-7274e3/controls_key.sha256.txt

python3 -I sim/lab/d2_foundation_xverify-t1224-7274e3/build_subtle_controls_r1.py \
  --report publication/2026-12/TECHNICAL_REPORT.md \
  --units data/lab/d2_foundation_xverify-t1224-7274e3/units.csv \
  --key-out data/lab/scratch/repro_controls_r1_key.csv \
  --key-sha-out data/lab/scratch/repro_controls_r1_key.sha256.txt \
  --deck-out data/lab/scratch/repro_controls_r1_deck.tsv
cmp data/lab/scratch/repro_controls_r1_key.csv data/lab/d2_foundation_xverify-t1224-7274e3/controls_r1_key.csv
cmp data/lab/scratch/repro_controls_r1_deck.tsv data/lab/d2_foundation_xverify-t1224-7274e3/controls_r1_deck.tsv
python3 -I sim/lab/d2_foundation_xverify-t1224-7274e3/score_subtle_controls_r1.py \
  --key data/lab/d2_foundation_xverify-t1224-7274e3/controls_r1_key.csv \
  --key-sha data/lab/d2_foundation_xverify-t1224-7274e3/controls_r1_key.sha256.txt \
  --grades data/lab/d2_foundation_xverify-t1224-7274e3/controls_r1_blind_grades.tsv \
  --grades-sha data/lab/d2_foundation_xverify-t1224-7274e3/controls_r1_blind_grades.sha256.txt \
  --log-out data/lab/d2_foundation_xverify-t1224-7274e3/controls_r1.log
```

4. Verify 1-to-1 coverage, closed verdicts, primary-source trace completeness, and fail-closed live `[reg: ...]` tags:
```bash
python3 -I sim/lab/d2_foundation_xverify-t1224-7274e3/check_coverage.py \
  --report publication/2026-12/TECHNICAL_REPORT.md \
  --register publication/2026-12/CLAIMS_REGISTER.md \
  --units data/lab/d2_foundation_xverify-t1224-7274e3/units.csv \
  --trace data/lab/d2_foundation_xverify-t1224-7274e3/primary_trace.csv \
  --log-out data/lab/d2_foundation_xverify-t1224-7274e3/coverage.log
```

5. Verify all register, dated-note, and primary-source locators fail-closed:
```bash
python3 -I sim/lab/d2_foundation_xverify-t1224-7274e3/check_locators.py \
  --trace data/lab/d2_foundation_xverify-t1224-7274e3/primary_trace.csv \
  --units data/lab/d2_foundation_xverify-t1224-7274e3/units.csv \
  --verification research/track-d/D2-foundation-xverify-t1224-7274e3/VERIFICATION.md \
  --log-out data/lab/d2_foundation_xverify-t1224-7274e3/locators.log
```

6. Independently reproduce verdict tally from `units.csv`:
```bash
python3 -I sim/lab/d2_foundation_xverify-t1224-7274e3/tally_verdicts.py \
  --units data/lab/d2_foundation_xverify-t1224-7274e3/units.csv \
  --out data/lab/d2_foundation_xverify-t1224-7274e3/tally_check.log
```

7. Verify two-run byte-for-byte determinism of extraction and tally:
```bash
python3 -I sim/lab/d2_foundation_xverify-t1224-7274e3/run_compare.py \
  --report publication/2026-12/TECHNICAL_REPORT.md \
  --units data/lab/d2_foundation_xverify-t1224-7274e3/units.csv \
  --scratch-dir data/lab/scratch/determinism \
  --log-out data/lab/d2_foundation_xverify-t1224-7274e3/run_compare.log
```
