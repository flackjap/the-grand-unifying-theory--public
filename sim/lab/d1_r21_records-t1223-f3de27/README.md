# D1 r21 + D2 r28 scripts (task t1223-f3de27)

Run every command from the repository root. Outputs go to `data/lab/d1_r21_records-t1223-f3de27/`. No script performs a physics computation.

| Script | Purpose | Command |
|---|---|---|
| `classify_records.py` | Reads every record JSON of the 32 unaccounted tasks. Writes `records.csv` and, with `--write-mapping`, `sim/lab/d1_register/review_mapping_r12.json` | `python3 -I sim/lab/d1_r21_records-t1223-f3de27/classify_records.py data/lab/d1_r21_records-t1223-f3de27/unaccounted_tasks_before.txt --write-mapping` |
| `tally_check.py` | Independent second tally of `records.csv` and r12 against the raw records, the mapping files (text scan) and `OWNER_DECISIONS.md` | `python3 -I sim/lab/d1_r21_records-t1223-f3de27/tally_check.py > data/lab/d1_r21_records-t1223-f3de27/tally_check.log` |
| `apply_tr_corrections.py` | The three §7.12 row edits and the D2 r28 editorial line. Each replacement must match exactly once. Applied once, to the pre-task report | `python3 -I sim/lab/d1_r21_records-t1223-f3de27/apply_tr_corrections.py --dry-run` (on the pre-task file) |
| `status_cells.py` | Before/after comparison of every register row's cells, using the checker's own splitter | `python3 -I sim/lab/d1_r21_records-t1223-f3de27/status_cells.py BEFORE.md publication/2026-12/CLAIMS_REGISTER.md data/lab/d1_r21_records-t1223-f3de27/status_cells_before_after.csv` |
| `run_controls.py` | Negative controls (i)–(v) on a scratch copy of the workspace | `python3 -I sim/lab/d1_r21_records-t1223-f3de27/run_controls.py "$LAB_SCRATCH" > data/lab/d1_r21_records-t1223-f3de27/controls.log` |
| `checkers_before_after.sh` | Summary line of each committed draft/register checker, run on before and after copies | `sh sim/lab/d1_r21_records-t1223-f3de27/checkers_before_after.sh BEFORE_WS AFTER_WS` |

`BEFORE.md` is the pre-task register, `publication/2026-12/CLAIMS_REGISTER.md` at the base commit. Its SHA-256 is in `inputs_sha256.txt`. `BEFORE_WS` is a workspace copy holding the pre-task register, technical report and `check_register.py`, without `review_mapping_r12.json`.

`unaccounted_tasks_before.txt` was extracted from the unchanged checker's output on the pre-task snapshot:

```bash
python3 -I sim/lab/d1_register/check_register.py | grep 'not accounted' | awk '{print $6}'
```
