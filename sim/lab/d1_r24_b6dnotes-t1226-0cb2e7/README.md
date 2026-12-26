# D1 r24 (task t1226-0cb2e7): scripts

Python 3 standard library only, plus `sh`/`rsync`/`shasum`. Run from the repository root with `python3 -I`. No script runs a solver, a certificate or a bound computation. `notes.py --apply` refuses any register whose SHA-256 is not the pre-task one. In this task it was used only on scratch copies, because the PREREG §6 application rule deferred the notes. `run_controls.py` refuses a work directory outside `$LAB_SCRATCH`.

| Script | Purpose | Output (`D=data/lab/d1_r24_b6dnotes-t1226-0cb2e7`) |
|---|---|---|
| `search.py --root R --out F` | PREREG §3 register-wide search, patterns F1–F10 | `search_hits.csv` |
| `notes.py --pre R --hits F --emit DIR` | PREREG §1–§2 classification (structural rule plus fixed per-line table) and the exact r24 block of §3 | `classification.csv`, `r24_block_proposed.md` |
| `notes.py --pre R --hits F --apply A` | Appends the block to the register of copy `A` | — |
| `check_r24.py --pre R --baseline $D/status_baseline.csv` | Writes the K2 status-cell baseline (297 rows) and its SHA-256, from the pre-task copy, before any edit | `status_baseline.csv`, `status_baseline.sha256` |
| `check_r24.py --pre R --root A [--log P]` | Task checker, rules K1–K9 (PREREG §4) plus K4b, K10–K14 (PREREG_AMENDMENT_1 A3) | two runs byte-identical (see REPORT) |
| `run_controls.py --pre R --applied A --work W --log P` | 22 negative and 5 benign controls (N11–N18, B3–B4 added by amendment 1) | `controls.log` |
| `existing_checkers.sh` | PREREG §6: r32 `check_r32.py`, r33-prep `check_r33p.py` (documented use), the release inventory, and the r32 30-invocation suite, all unmodified, on BEFORE and AFTER copies; since r1 it also writes the two logs deterministically, including the one-newline Q10 diagnostic | `existing_checkers_before_after.log`, `inventory_before_after.log` |

**Revision r1.** `PREREG_AMENDMENT_1.md` (sealed before any r1 re-run) changed the BORDERLINE note template in `notes.py` (review F1), its line-710 scope fill (F5), and added checker rules and controls (F2). The r1 pre-task copy was rebuilt from the workspace with the task's own four paths excluded (`rsync -a --exclude data/lab/scratch --exclude .lab --exclude research/track-d/D1-r24-b6dnotes-t1226-0cb2e7 --exclude $D --exclude $M --exclude docs/lab/D1_R24_REPORT.md ./ $S/before/`); its register SHA-256 equals the pre-task value. Runs 1 and 2 were emitted to `$S/run1` and `$S/run2` and run 1 was copied to `$D`.

Sequence used (`S=$LAB_SCRATCH`, `M=sim/lab/d1_r24_b6dnotes-t1226-0cb2e7`):

```sh
rsync -a --exclude data/lab/scratch --exclude .lab ./ $S/before/                       # pre-task copy, before the seal
# PREREG.md sealed (PREREG.sha256.txt), then:
python3 -I $M/search.py --root $S/before --out $D/search_hits.csv
python3 -I $M/notes.py --pre $S/before --hits $D/search_hits.csv --emit $D
python3 -I $M/search.py --root $S/before --out $S/run2/search_hits.csv                 # run 2
python3 -I $M/notes.py --pre $S/before --hits $S/run2/search_hits.csv --emit $S/run2
cmp $D/search_hits.csv $S/run2/search_hits.csv; cmp $D/classification.csv $S/run2/classification.csv; cmp $D/r24_block_proposed.md $S/run2/r24_block_proposed.md   # -> run_compare.log
python3 -I $M/check_r24.py --pre $S/before --baseline $D/status_baseline.csv
rsync -a --delete $S/before/ $S/after/ && python3 -I $M/notes.py --pre $S/before --hits $D/search_hits.csv --apply $S/after
python3 -I $M/check_r24.py --pre $S/before --root $S/after --log $S/chk1.log; python3 -I $M/check_r24.py --pre $S/before --root $S/after --log $S/chk2.log; cmp $S/chk1.log $S/chk2.log
python3 -I $M/run_controls.py --pre $S/before --applied $S/after --work $S/ctl --log $D/controls.log
sh $M/existing_checkers.sh                                                               # copies in $S/ec
rsync -a --exclude data/lab/scratch --exclude .lab ./ $S/repo/ && (cd $S/repo && make verify && make replay-check && make stage0-verify)   # -> repo_checks.txt
```

A later application, once the r33-prep Q10 conflict has been resolved by the owner, would be `python3 -I $M/notes.py --pre <tree> --hits $D/search_hits.csv --apply <tree>`, followed by `check_r24.py` and the §6 comparison. This package does not perform that step.
