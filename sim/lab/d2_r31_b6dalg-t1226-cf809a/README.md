# D2 r31 + D1 r22 (task t1226-cf809a): scripts

Python 3 standard library only. Run from the repository root with `python3 -I`. No script runs a solver or a certificate computation. Only `edits.py` writes the drafts, and only when they are at their recorded pre-edit SHA-256. The others are read-only on the drafts, or work on copies in `$LAB_SCRATCH`.

| Script | Purpose | Output (data dir `data/lab/d2_r31_b6dalg-t1226-cf809a/`) |
|---|---|---|
| `ratio_recheck.py --out $D/ratio_recheck.csv` | Exact-rational B_tot/margin for P1 and S1–S4, read from the committed `bounds.csv` and verdict rows (csv + fractions; it imports neither `synth.py` nor `check.py`). Compared with the synthesis `recheck.csv` | `RATIO_RECHECK: PASS (5/5 cells)` |
| `edits.py --root .` | The corrected texts, held as data, and their one-line-for-one-line application. Revision 1: only line 378 is applied; the other twelve report edits and the line-20 header note are held as data and are DEFERRED-CHECKER-CONFLICT. The r22 block is appended to the end of the register. Refuses unless both drafts are at their pre-edit SHA-256 | — |
| `check_r31.py` | PREREG §5/§7 rules C1–C8 on the after-text | `RESULT: PASS` |
| `check_r31.py --pretask` | Rebuilds the pre-edit text from `pretask_lines.json` and reports each of the 24 targets | `PRETASK_REPRODUCTION: PASS (24/24 targets)` |
| `run_controls.py` | Negative controls K1–K15, each run on a scratch copy (K13–K15 and the re-targeting of K1, K2, K3, K7, K9 are revision 1) | `CONTROLS: 15/15 rejected -> PASS` |
| `existing_checkers.py WS [--dump DIR] [--log P]` | Runs 27 committed draft/register checkers, unmodified, inside a full workspace copy WS. Records exit code, raw and normalised problem-list hashes | — |
| `compare_checkers.py BL AL BD AD --out $D/existing_checkers_before_after.log` | Before/after comparison: exit code and byte-identical normalised problem list | `SUMMARY: 25 of 25 executed checkers SAME (normalised); 22 of 25 with byte-identical raw problem lists; 2 invocations NOT-EXECUTED` (raw differences listed) |
| `isolate_edits.py BEFORE TRIAL --log P` | Applies each edit on its own to a scratch copy and runs every checker. Used to design wording that adds no checker problem (not pre-registered; see REPORT deviations) | per-edit CONFLICT / NO-CONFLICT; revision 1 output kept as `$D/isolate_edits.log` |
| `historical_checks.sh BEFORE AFTER TRIAL > $D/historical_checks.txt` | r30 `line_diff.py` on before, after and a deferred-line-only trial; attempts to rebuild the r24/r25 base inputs (revision 1) | `LINE_DIFF: PASS` / `PASS` / `FAIL`; bases not rebuildable |
| `evidence.py --out $D` | `line_diff.txt`, `register_prefix_check.txt`, `status_cells_before_after.csv`, `drafts_sha256_before_after.txt`, `dispositions.csv` | `LINE_DIFF_R31: PASS`, `REGISTER_PREFIX: PASS` |

Exact sequence used (S=`$LAB_SCRATCH`, D=`data/lab/d2_r31_b6dalg-t1226-cf809a`, M=`sim/lab/d2_r31_b6dalg-t1226-cf809a`):

```sh
rsync -a --exclude data/lab/scratch --exclude .lab ./ $S/before/              # pre-edit copy (before the PREREG seal)
python3 -I $M/existing_checkers.py $S/before --dump $S/dump_before --log $S/checkers_before.log
python3 -I sim/lab/release_inventory-t1222-61f333/inventory.py --root $S/before --out $S/ri_before
python3 -I $M/ratio_recheck.py --out $D/ratio_recheck.csv
# PREREG sealed (research/track-d/D2-r31-b6dalg-t1226-cf809a/PREREG.sha256.txt), then:
python3 -I $M/edits.py --root .
python3 -I $M/check_r31.py; python3 -I $M/check_r31.py --pretask; python3 -I $M/run_controls.py   # -> $D/checker.log
rsync -a --exclude data/lab/scratch --exclude .lab ./ $S/after/
python3 -I $M/existing_checkers.py $S/after --dump $S/dump_after --log $S/checkers_after.log
python3 -I $M/compare_checkers.py $S/checkers_before.log $S/checkers_after.log $S/dump_before $S/dump_after --out $D/existing_checkers_before_after.log
python3 -I sim/lab/release_inventory-t1222-61f333/inventory.py --root $S/after --out $S/ri_after          # -> $D/tag_audit.log
python3 -I $M/evidence.py --out $D
# chain verification of the r30 line diff (unmodified script, documented --report option):
#   rebuild the pre-r31 report from the after-text and $D/pretask_lines.json into $S/pre_r31_rebuilt_TR.md, then
python3 -I sim/lab/d2_report/foundfix-t1224-90a972/line_diff.py --report $S/pre_r31_rebuilt_TR.md      # LINE_DIFF: PASS
```

Normalisation in `existing_checkers.py`: before two problem lists are compared, three things are masked. They are embedded hex digests of 16 or more characters, "N vs M lines" totals, and the list of register IDs that an NT6 message names for a unit. Derived count lines (`RESULT …`, `N failures`) are dropped. The rule, the location and the offending token are kept. Raw hashes are logged as well.

## Revision 1 sequence (review F1–F3; PREREG_R1_ADDENDUM sealed first)

```sh
# S=$LAB_SCRATCH/r1; rebuild the pre-edit copy $S/before from an rsync of the tree plus pretask_lines.json (SHA-256 a0c90edd…, 7ad4e899…)
cp $S/before/publication/2026-12/TECHNICAL_REPORT.md $S/before/publication/2026-12/CLAIMS_REGISTER.md publication/2026-12/
python3 -I $M/edits.py --root .                       # applies 378 + the r22 block only
python3 -I $M/check_r31.py; python3 -I $M/check_r31.py --pretask; python3 -I $M/run_controls.py   # -> $D/checker.log
rsync -a --exclude data/lab/scratch --exclude .lab ./ $S/after/
python3 -I $M/existing_checkers.py $S/before --dump $S/dump_before --log $S/checkers_before.log
python3 -I $M/existing_checkers.py $S/after --dump $S/dump_after --log $S/checkers_after.log
python3 -I $M/compare_checkers.py $S/checkers_before.log $S/checkers_after.log $S/dump_before $S/dump_after --out $D/existing_checkers_before_after.log
rsync -a $S/before/ $S/trial/; python3 -I $M/isolate_edits.py $S/before $S/trial --log $D/isolate_edits.log
rsync -a $S/before/ $S/trial/; sh $M/historical_checks.sh $S/before $S/after $S/trial > $D/historical_checks.txt
python3 -I $M/evidence.py --out $D; python3 -I $M/ratio_recheck.py --out $D/ratio_recheck.csv
python3 -I sim/lab/release_inventory-t1222-61f333/inventory.py --root $S/after --out $S/ri_after   # 0 tag findings
```
The round-0 chain-verification command (line_diff on a rebuilt pre-r31 text) is no longer needed: the r30 line diff passes on the after-text itself.
