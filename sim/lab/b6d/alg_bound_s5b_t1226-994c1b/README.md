# B6d algebraic-error certificate, stage 5b (task t1226-994c1b): C3 = G_h16 R0=36 origin X2

- Preregistration: `research/track-b/B6d-two-body-solver-control/alg-bound-s5b-t1226-994c1b/PREREG.md` (SHA-256 and seal time in `PREREG.sha256.txt`). Report: `REPORT.md` in the same directory.
- **No tool source is copied or changed.** Tools used in place; SHA-256 checked before and after the batch (`data/lab/b6d/alg_bound_s5b-t1226-994c1b/tool_hashes.txt`) against the values in the stage-5a README: `algb2.cpp` de89d8f0…2924, `qdiag.cpp` ad84d2f7…0cfb, `e7_two_body_b6d.cpp` 2f876b86…b4a4, `run_algb2.py` 41872d25…12f0, stage-3 `combine.py` 084828f4…a0b3.
- `run_s5b.sh`: the stage-5a foreground runner with the C3 job list (3 processes in parallel), `perl alarm 2400`, gate ≥ 45 min to `T_END_UTC`.
- `combine5b.py`: loads the committed `run_algb2.py` and stage-3 `combine.py` unmodified and specialises them by the exact counted substitutions of PREREG §3 (a)–(p); reuses the stage-5a r1 `suppress()` rule.
- `regress5b.py`: fail-closed regression, 19 mutations + baseline, suppression invariant on every case, independent re-check of the baseline bound verdict, byte comparison with the committed CSVs.

## Exact commands (repository root; bash; build products only in scratch)

```bash
export LAB_SCRATCH=${LAB_SCRATCH:-$PWD/data/lab/scratch}; S=$LAB_SCRATCH/s5b; mkdir -p $S/bin
g++ -O3 -std=c++17 -Wall -DSOLVER_SRC="\"$PWD/sim/lab/b6d/e7_two_body_b6d.cpp\"" sim/lab/b6d/alg_bound_s2_t1225-03ddfb/algb2.cpp -o $S/bin/algb2
g++ -O3 -std=c++17 -Wall -DSOLVER_SRC="\"$PWD/sim/lab/b6d/e7_two_body_b6d.cpp\"" sim/lab/b6d/alg_bound_s2_t1225-03ddfb/qdiag.cpp -o $S/bin/qdiag
T_END_UTC=2026-12-26T10:11:00Z bash sim/lab/b6d/alg_bound_s5b_t1226-994c1b/run_s5b.sh $S/bin $S/raw
D=data/lab/b6d/alg_bound_s5b-t1226-994c1b; mkdir -p $D/raw; cp $S/raw/* $D/raw/
python3 -I sim/lab/b6d/alg_bound_s5b_t1226-994c1b/combine5b.py $D/raw $D > $D/combine_stdout.txt
python3 -I sim/lab/b6d/alg_bound_s5b_t1226-994c1b/regress5b.py $D/raw $LAB_SCRATCH/regress5b > $D/combiner_regression.txt   # exit 0
(cd "$D" && shasum -a 256 -c SHA256SUMS.txt)      # manifest paths are relative to $D (review R4)
```

Revision-0 meta-controls (log preserved unchanged; produced with the r0 scripts; MC-D = PREREG (A) exited 0, i.e. the preregistered expectation FAILED, REPORT D5). Replaying with the r1 scripts may change the leak-list text:

```bash
bash sim/lab/b6d/alg_bound_s5b_t1226-994c1b/meta5b.sh > $LAB_SCRATCH/meta5b_r0_replay.txt   # r0 wrote $D/regression_meta_controls.txt; do not overwrite it
```

Revision-1 meta-controls (review R2): Part P = the two PREREG §5 meta-controls as sealed (P-A on the real raw, P-B on the forced-certificate synthetic case); Part S = supplementary S-0..S-F. The synthetic case (`regress5b.make_synth`, scratch only) is a software control; its bound category and numbers are never printed.

```bash
bash sim/lab/b6d/alg_bound_s5b_t1226-994c1b/meta5b_r1.sh > $D/regression_meta_controls_r1.txt
```

`combine5b.py` adds `suppress_more()` (r0, REPORT D3) and `suppress_iter()` (r1, REPORT D4) after the stage-5a `suppress()`: for a cell without a bound verdict they mask the (iv) proxy and `info DWR` rows and the value column of every iterate-derived `premise_checks.csv` / `controls.csv` row (fixed allowlist `KEEP_PRE`/`KEEP_CTL` for matrix-only, status and Q_tot-reproduction rows). They can only remove output. The regression's leak detector uses its own allowlist `ALLOW_PRE`/`ALLOW_CTL`.

The combiner checks the status records against the PREREG seal time; point it at the complete committed `raw/` (with its `stamps_s1.txt`).

Toolchain: Apple clang 21.0.0 (arm64-apple-darwin25.6.0), `-O3 -std=c++17 -Wall`, default `-ffp-contract`; Python 3 standard library (`/opt/homebrew/bin/python3`).
