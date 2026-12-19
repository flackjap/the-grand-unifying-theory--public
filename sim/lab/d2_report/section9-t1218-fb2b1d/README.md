# Section 9 provenance tally, checker and controls (task t1218-fb2b1d)

These scripts use only the Python standard library. Run them from the repository root with `python3 -I`. The definitions are in `research/track-d/D2-section9-t1218-fb2b1d/PREREG.md`.

| Script | What it does | Outputs |
|---|---|---|
| `tally_provenance.py [--out DIR]` | T1: register status by family. T2: committed review records by provider pair and verdict. T3: status-rule hash. T4: owner-decision open/resolved markers. T5: draft-header consistency. r1 addition: per-unit section-editorial conventions and MISMATCH direction. r2 additions: post-review edit units per K1 MISMATCH unit (`post_review*` rows) and PREREG input-hash drift (`input_drift*` rows) | `register_status_tally.csv`, `review_records_tally.csv`, `header_consistency.csv`, `header_interpretation.csv` (r1; also holds the input hashes) in `data/lab/d2_report/section9-t1218-fb2b1d/` (default) |
| `check_section9.py [--draft PATH] [--log PATH]` | Rules S1–S12 (pre-registered), S8b and S13–S18 (r1 additions), and S7b, S8c, S9b, S16b, S19–S22 (r2 additions; tightening only) on the Section 9 draft against the tally CSVs | exit 0 means PASS |
| `run_negative_controls_section9.py [--log PATH]` | NC01–NC16 (pre-registered), NC17–NC28 (r1 additions) and NC29–NC41 (r2 additions). Each mutated copy is written to a temporary directory under `$TMPDIR`, and the checker must reject it | exit 0 means all rejected and the baseline passes |

Sequence:

```bash
python3 -I sim/lab/d2_report/section9-t1218-fb2b1d/tally_provenance.py
python3 -I sim/lab/d2_report/section9-t1218-fb2b1d/check_section9.py --log data/lab/d2_report/section9-t1218-fb2b1d/check_pass.log
python3 -I sim/lab/d2_report/section9-t1218-fb2b1d/run_negative_controls_section9.py --log data/lab/d2_report/section9-t1218-fb2b1d/negative_controls.log
```

At splice time, rerun the tally first. If the register or the records have changed, the checker fails on the stale draft tables. That failure is intended: regenerate the tables from the new tally. Do not edit the checker.
