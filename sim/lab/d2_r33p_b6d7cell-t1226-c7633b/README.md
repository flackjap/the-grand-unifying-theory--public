# D2 r33-prep (task t1226-c7633b): scripts

Python 3 standard library only. Run from the repository root with `python3 -I`. No script runs a solver, a certificate or a bound computation. No script writes a draft in the working tree. `proposals.py --apply` and `run_controls.py` refuse any target outside `$LAB_SCRATCH`.

| Script | Purpose | Output (`D=data/lab/d2_r33p_b6d7cell-t1226-c7633b`) |
|---|---|---|
| `search.py --root R --out $D/search_hits.csv` | The one recorded fresh search, PREREG §2: patterns F1–F8 over six documents | `search_hits.csv`, `search.log` |
| `proposals.py --pre R --emit $D` | The proposals as data. The seven-cell block is taken verbatim from `TECHNICAL_REPORT.md:378` of the pre-task copy. Also classifies the search hits | `proposals.json`, `dispositions.csv`, `targets.csv` |
| `proposals.py --pre R --apply A` | Applies all 14 RESTATED proposals to the scratch copy `A`, checking each pre-line SHA-256 first | — |
| `check_r33p.py --pre R --root A --log P` | Successor check, rules Q1–Q10; Q11 (the r31 `G_r80` constraint) is informational | `checker.log` (two runs, byte-identical) |
| `check_r33p.py --ratios $D/ratio_recheck.csv` | PREREG §7 as amended by A1: exact rational B_tot/margin from the committed strings | `ratio_recheck.csv` (`ratio_recheck_first_run_FAIL.csv` = first run, before A1) |
| `run_controls.py --pre R --applied A --work W --log $D/controls.log` | 19 negative controls (each must be rejected with its intended rule firing) and 3 benign controls | `controls.log` (`controls_first_run_FAIL.log` = first run, before deviation D1) |
| `existing_checkers.py --before R --after A --log $D/existing_checkers_before_after.log` | Runs the r30 `line_diff.py`, `check_r31.py` (default and `--pretask`) and `check_r32.py`, all unmodified, with cwd set to each copy | `existing_checkers_before_after.log` (the r32 30-invocation suite is appended, informational) |

Sequence used (S=`$LAB_SCRATCH`, M=`sim/lab/d2_r33p_b6d7cell-t1226-c7633b`):

```sh
rsync -a --exclude data/lab/scratch --exclude .lab ./ $S/before/          # pre-task copy, before the PREREG seal
shasum -a 256 <7 drafts> > $S/drafts_start.txt; shasum -a 256 <sources> > $D/sources_sha256.txt
# PREREG.md sealed (PREREG.sha256.txt), then:
python3 -I $M/search.py --root $S/before --out $D/search_hits.csv > $D/search.log
python3 -I $M/proposals.py --pre $S/before --emit $D
rsync -a $S/before/ $S/after/ && python3 -I $M/proposals.py --pre $S/before --apply $S/after
python3 -I $M/check_r33p.py --pre $S/before --root $S/after --log $S/chk_run1.log    # and again into chk_run2.log
python3 -I $M/check_r33p.py --ratios $D/ratio_recheck.csv                            # first run FAIL; PREREG_A1; rerun PASS
python3 -I $M/run_controls.py --pre $S/before --applied $S/after --work $S/ctl --log $D/controls.log
python3 -I $M/existing_checkers.py --before $S/before --after $S/after --log $D/existing_checkers_before_after.log
rsync -a --delete $S/before/ $S/b32/; rsync -a --delete $S/after/ $S/a32/
python3 -I sim/lab/d2_r32_b6ds5-t1226-dac83d/existing_checkers.py $S/b32 --dump $S/dump_b32 --log $S/chk_b32.log
python3 -I sim/lab/d2_r32_b6ds5-t1226-dac83d/existing_checkers.py $S/a32 --dump $S/dump_a32 --log $S/chk_a32.log
python3 -I sim/lab/d2_r32_b6ds5-t1226-dac83d/compare_checkers.py $S/chk_b32.log $S/chk_a32.log $S/dump_b32 $S/dump_a32 --out $S/r32suite_compare.log
rsync -a --exclude data/lab/scratch --exclude .lab ./ $S/repo/ && (cd $S/repo && make verify && make replay-check && make stage0-verify)
```

The later application task should run `proposals.py --pre <tree> --apply <tree>` only after the owner decision on the r30 line-diff checker (OD-016). The `$LAB_SCRATCH` guard means that step needs an explicit, reviewed change of target; this package does not provide one.
