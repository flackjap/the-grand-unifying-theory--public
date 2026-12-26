# D2 r32 + D1 r23 (task t1226-dac83d): scripts

Python 3 standard library only. Run from the repository root with `python3 -I`. No script runs a solver, a certificate tool or a bound computation. Only `edits.py` writes the drafts, and it refuses unless both drafts are at their pre-edit SHA-256.

| Script | Purpose | Output (D = `data/lab/d2_r32_b6ds5-t1226-dac83d/`) |
|---|---|---|
| `search.py --root R --out $D/targets.csv` | Recorded target search, patterns P1–P7, with the classification rule (PREREG §2) | `targets.csv`, `search.log` |
| `ratio_recheck.py --out $D/ratio_recheck.csv` | Exact-rational C1/C2 B_tot/margin from the committed stage-5a strings, plus a C3 no-number check | `RATIO_RECHECK: PASS` |
| `edits.py --root R --tr378 APPLIED` | The wording, held as data (NEW378, Q23, 13 rows, closing paragraph), and its application | — |
| `existing_checkers.py WS --dump DIR --log P` | Copy of the r31 runner. Adds `check_r31.py`, `check_r31.py --pretask` and the r31 `evidence.py` (output into the copy) | — |
| `compare_checkers.py BL AL BD AD --out $D/existing_checkers_before_after.log` | Before/after comparison: exit code and byte-identical normalised problem list | `SUMMARY: 28 of 28 executed checkers SAME …` |
| `check_r32.py [--controls] --log $D/checker.log` | PREREG §6 rules R1–R9; on scratch copies, negative controls K1–K18 (each must be rejected and fire its intended rule) and benign controls B1–B2 (must pass). Revised in r1 (REPORT.md §3 item 5) | `RESULT: PASS`, `CONTROLS: 19/19 … intended rule fired in 19/19; benign … 2/2 -> PASS` |
| `evidence.py --out $D` | `dispositions.csv`, `line_diff.txt`, `register_prefix_check.txt`, `status_cells_before_after.csv` | `LINE_DIFF_R32: PASS; REGISTER_PREFIX: PASS` |

Sequence used (S=`$LAB_SCRATCH`, M=`sim/lab/d2_r32_b6ds5-t1226-dac83d`):

```sh
rsync -a --exclude data/lab/scratch --exclude .lab ./ $S/before/
python3 -I $M/existing_checkers.py $S/before --dump $S/dump_before --log $S/checkers_before.log
python3 -I $M/search.py --root $S/before --out $D/targets.csv > $D/search.log
python3 -I $M/ratio_recheck.py --out $D/ratio_recheck.csv > $D/ratio_recheck.log
# pre-seal screening on $S/trialA (edits.py --root $S/trialA --tr378 APPLIED; runner; compare), then PREREG sealed
python3 -I $M/edits.py --root . --tr378 APPLIED
rsync -a --exclude data/lab/scratch --exclude .lab ./ $S/after/
python3 -I $M/existing_checkers.py $S/after --dump $S/dump_after --log $S/checkers_after.log
python3 -I $M/compare_checkers.py $S/checkers_before.log $S/checkers_after.log $S/dump_before $S/dump_after --out $D/existing_checkers_before_after.log
python3 -I sim/lab/release_inventory-t1222-61f333/inventory.py --root $S/before --out $S/ri_before   # and $S/after -> $D/tag_audit.log
(cd $S/before && shasum -a 256 <frozen list>) > $D/frozen_sha256.txt
python3 -I $M/check_r32.py --controls --log $D/checker.log
python3 -I $M/evidence.py --out $D
# repository checks on rsync copy $S/repo: make verify; make replay-check; make stage0-verify -> $D/repo_checks.txt (summary lines)
```
