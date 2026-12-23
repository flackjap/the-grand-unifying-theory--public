# D1 r20 (task t1223-6f190a): B2-R3-02 threshold recomputation and controls

Standard library only, Python ≥ 3.9. Run from the repository root. Neither script imports or copies `sim/lab/b2_analyze.py`, and neither writes outside the directories given as arguments.

```sh
D=data/lab/d1_r20_b2r302-t1223-6f190a
# 1. unrounded K_max thresholds plus controls C1, C1b, C2 and C3; exit 0 only if every control passes
python3 -I sim/lab/d1_r20_b2r302-t1223-6f190a/recompute_thresholds.py $D
# C4: a second run into scratch, then a byte comparison
python3 -I sim/lab/d1_r20_b2r302-t1223-6f190a/recompute_thresholds.py data/lab/scratch/r20/run2
cmp $D/thresholds.csv data/lab/scratch/r20/run2/thresholds.csv && cmp $D/controls.log data/lab/scratch/r20/run2/controls.log
# 2. the unchanged D1 checker; on this snapshot it exits 1 with 37 pre-existing failures, none naming B2-19/B2-20
python3 -I sim/lab/d1_register/check_register.py --brief --log $D/check_pass.log
# 3. README negative controls (r1 and r2), seeded controls S1, S2a, S2b and S3, and the literal-threshold scan;
#    full checker logs go to scratch
python3 -I sim/lab/d1_r20_b2r302-t1223-6f190a/run_controls.py $D data/lab/scratch/r20/negctl
```

Because the reference run already exits 1, `run_controls.py` accepts a negative control only if it exits 1 **and** adds at least one `FAIL` line that the reference run does not have.

Outputs in `data/lab/d1_r20_b2r302-t1223-6f190a/`:
- `thresholds.csv`
- `controls.log`
- `run_compare.log` (C4)
- `check_pass.log` (the unchanged checker; its result is FAIL, with 37 pre-existing problems). In its files-read list, six paths under `benchmarks/` were replaced by a placeholder before commit; the hashes are kept.
- `failset_compare.log` (pre-edit and post-edit FAIL sets, identical)
- `controls_checker.log`
- `inputs_sha256.txt`

Report: `research/track-d/D1-r20-b2r302-t1223-6f190a/REPORT.md`.
