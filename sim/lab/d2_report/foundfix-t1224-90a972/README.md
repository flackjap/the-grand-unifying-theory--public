# D2 r30 (task t1224-90a972): line diff, additive checker, controls

These scripts use the Python standard library only. They are read-only on the report and the register. Run them from the repository root with `python3 -I`.

| Script | Purpose | Output |
|---|---|---|
| `line_diff.py --log data/lab/d2_report/foundfix-t1224-90a972/line_diff.log` | Rebuilds the pre-task report from `data/lab/d2_report/foundfix-t1224-90a972/pretask_lines.json` and checks it against SHA-256 `679336d0…2e1a`. Checks that only the 16 listed lines changed and that exactly [empty, D2 r30 editorial] was appended. Logs the full before and after text | `LINE_DIFF: PASS` |
| `check_foundation_current.py --log …/check.log` | Rules R1–R10 of PREREG §7 on the revised report, including the live-register tag match (R6) and the OD-005 both-readings rule (R7) | `RESULT: PASS` |
| `check_foundation_current.py --pretask --log …/check_pretask.log` | Same rules on the rebuilt pre-task text; reports each of the 16 findings as REPRODUCED or not | `PRETASK_REPRODUCTION: PASS (16/16 findings)` |
| `run_controls.py --scratch data/lab/scratch/controls --log …/controls.log` | 13 mutations (K1–K13) of scratch copies; each must give `RESULT: FAIL` | `CONTROLS: 13/13 rejected -> PASS` |
| `build_additive_adjudications.py` | Re-keys the committed t1222-d40302 overreach adjudications by byte-identical sentence. The committed files are untouched | `…/adjudications_additive.json` |

Overreach re-run (committed detector, unmodified):
`python3 -I sim/lab/d2_report/section1-t1222-d40302/audit_overreach.py --out data/lab/d2_report/foundfix-t1224-90a972/overreach --adjudications data/lab/d2_report/foundfix-t1224-90a972/adjudications_additive.json`

`line_diff.py` and the `--pretask` mode work only while lines 1–1152 of the report are unchanged apart from the 16 listed lines. A later edit to the report makes them fail closed. This is intended.
