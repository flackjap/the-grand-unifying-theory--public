# D1 r25 (task t1227-9152cc): scripts

Standard library only. Run from the repository root with `python3 -I`. Pre-registration: `research/track-d/D1-r25-records-c2r3-t1227-9152cc/PREREG.md` (+ `PREREG_AMENDMENT_1.md`).

| Script | Purpose | Output |
|---|---|---|
| `classify_records.py data/lab/d1_r25-t1227-9152cc/unaccounted_tasks_before.txt [--write-mapping]` | PREREG P1 classification of the 24 tasks. Writes `records.csv` (one row per record file) and, with `--write-mapping`, `sim/lab/d1_register/review_mapping_r13.json` | `records.csv: 24 tasks, 43 record files`; `DRAFT-OR-AUDIT-REVIEW-NO-ENTRY=24` |
| `tally_check.py` | Independent tally (no shared code with the classifier), using the raw record JSON, a text scan of the mapping files and the open owner decisions | `TALLY: AGREE (0 problems)` |
| `apply_corrections.py --root ROOT [--dry-run] [--table CSV] [--ids …]` | Applies PC-02a, 02b, 03a, 06, 04c, with old/new parsed from the C2 r3 file. Requires occurrence count 1. `--ids` (scratch only) applies deferred ones for control iv-a | `RESULT: 5 proposals applied` |
| `check_applied.py --root ROOT` | Post-condition. Applied proposals: new ×1, old ×0. Deferred: old ×1, new ×0. Technical report SHA-256 equals the pre-task value | `RESULT: PASS` |
| `run_controls.py --scratch DIR [--log FILE]` | 10 negative controls plus 1 diagnostic, each on a fresh scratch copy of the tree | `CONTROLS: 9 of 10 discriminate` (i-flag does not; see amendment A1) |
| `divergence.py OUT.csv` | Applied/deferred table with the current old/new counts and line numbers in the register, report and article | `proposals_applied_deferred.csv` |

Status cells before/after: the committed D1 r21 script is reused unchanged:
`python3 -I sim/lab/d1_r21_records-t1223-f3de27/status_cells.py BEFORE_REGISTER.md publication/2026-12/CLAIMS_REGISTER.md data/lab/d1_r25-t1227-9152cc/status_cells_before_after.csv`. BEFORE_REGISTER.md is the pre-task register, SHA-256 `ed82b8e3…7184` in `inputs_sha256.txt`.
