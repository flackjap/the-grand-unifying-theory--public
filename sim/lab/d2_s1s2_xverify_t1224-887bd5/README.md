# Reproduction Scripts — Blind Cross-Provider Audit of TR Sections 1 & 2 (`t1224-887bd5`)

These scripts reproduce the deterministic unit segmentation, automated primary-source checks, per-unit verdict CSV generation, independent verdict tally, pre-registered negative controls (`NC1`–`NC6`), and committed-checker re-runs for `research/track-d/D2-s1s2-xverify-t1224-887bd5/VERIFICATION.md`.

All scripts run under isolated Python (`python3 -I`) using the standard library only and make no edits to any draft, register, report, or committed checker.

## Scripts

- `segment_units.py` — Implements the sealed fail-closed unit segmentation rule (`PREREG.md` §2) on `SECTION1_DRAFT.md` (60 units) and `SECTION2_DRAFT.md` (54 units), total 114 units.
- `run_checks.py` — Runs automated checks `C1-QUOTE-LOC` (all 45 `⟦...⟧[loc: ...]` quotes plus inline `path:line` quote/ID checks), `C3-REG-TAG` (all 45 `[reg: ...]` tags against all 297 live `CLAIMS_REGISTER.md` rows, all 68 `[unreg: ...]` tags, inline register IDs, and bold classification labels), `C4-ROLE` (all 27 §2.2–§2.6 role cells), `C5-N3-SCOPE` (automated N3 overreach screening), and `C6-XREF` (`REFERENCES.md` keys and section/file cross-references).
- `build_units_csv.py` — Combines deterministic segmentation, automated check metadata, and the auditor's sealed per-unit adjudications to write `data/lab/d2_s1s2_xverify_t1224-887bd5/units.csv`.
- `tally_verdicts.py` — Independently re-segments both drafts, validates 100% 1-to-1 correspondence (IDs, lines, subsections, SHA-256 hashes, verdict vocabulary, conflicting locators) with `units.csv`, and writes `data/lab/d2_s1s2_xverify_t1224-887bd5/tally_check.log`.
- `run_controls.py` — Executes the six pre-registered negative controls (`NC1`–`NC6`, `PREREG.md` §6) on scratch copies under `data/lab/scratch/` and writes `data/lab/d2_s1s2_xverify_t1224-887bd5/controls.log`.
- `run_committed_checkers.py` — Re-runs `check_section1.py`, `audit_section2.py`, and `check_section2.py` (pre- and post-audit) unmodified, guarding and byte-identically restoring `data/lab/d2_report/section2-t1222-d60bf4/` (which `audit_section2.py` otherwise overwrites outside `scope_paths`), and writes `data/lab/d2_s1s2_xverify_t1224-887bd5/checkers.log`.

## Exact Reproduction Commands

```bash
# 1. Verify pre-registration seal
shasum -a 256 -c research/track-d/D2-s1s2-xverify-t1224-887bd5/PREREG.sha256.txt

# 2. Deterministic segmentation (114 units: 60 S1 + 54 S2)
python3 -I sim/lab/d2_s1s2_xverify_t1224-887bd5/segment_units.py

# 3. Automated primary-source checks on unmodified drafts
python3 -I sim/lab/d2_s1s2_xverify_t1224-887bd5/run_checks.py

# 4. Generate units.csv and run independent tally + completeness validator
python3 -I sim/lab/d2_s1s2_xverify_t1224-887bd5/build_units_csv.py
python3 -I sim/lab/d2_s1s2_xverify_t1224-887bd5/tally_verdicts.py

# 5. Run pre-registered negative controls NC1-NC6 on scratch copies
python3 -I sim/lab/d2_s1s2_xverify_t1224-887bd5/run_controls.py

# 6. Re-run committed Section 1 and Section 2 checkers (scope-guarded)
python3 -I sim/lab/d2_s1s2_xverify_t1224-887bd5/run_committed_checkers.py
```
