# B6d algebraic-error certificate, stage 5a (task t1226-4862d7)

- Preregistration: `research/track-b/B6d-two-body-solver-control/alg-bound-s5a-t1226-4862d7/PREREG.md` (SHA-256 and seal time in `PREREG.sha256.txt`). Report: `REPORT.md` in the same directory.
- **No tool source is copied or changed.** The certificate tools are used in place, unmodified. Their SHA-256 were checked against the committed `SHA256SUMS.txt` files before and after the runs (`data/lab/b6d/alg_bound_s5a-t1226-4862d7/tool_hashes.txt`):

| file | SHA-256 | committed in |
|---|---|---|
| `sim/lab/b6d/alg_bound_s2_t1225-03ddfb/algb2.cpp` | `de89d8f03651403a650340b39ffd46c043c03fcce70217da6eea89b79f602924` | `data/lab/b6d/alg_bound_s2-t1225-03ddfb/SHA256SUMS.txt:18` |
| `sim/lab/b6d/alg_bound_s2_t1225-03ddfb/qdiag.cpp` | `ad84d2f7e81472bf9ba49e3d3adde48f4b93c3610d7a8aace97285f93d9c0cfb` | same file, line 19 |
| `sim/lab/b6d/alg_bound_t1224-4a0c60/algb.cpp` | `74c4f5d1287a989d487b2e0081089f25a1879ff0a0034d1851a7762b7cd3f04d` | `data/lab/b6d/alg_bound-t1224-4a0c60/SHA256SUMS.txt:11` |
| `sim/lab/b6d/e7_two_body_b6d.cpp` (solver, origin rows) | `2f876b865049b993cee92ae9d850b0e8b1166885ff6dd5d979a71a28b558b4a4` | `data/lab/b6d/SHA256SUMS.txt:4` |
| `sim/lab/b6d/stage2b/e7_two_body_b6d_bc2.cpp` (solver, two-centre rows) | `6e55f910612c57df760b8f38812a2cd655e3d535ba852d752f883a68392f72f5` | `data/lab/b6d/alg_bound-t1224-4a0c60/SHA256SUMS.txt:15` |
| `sim/lab/b6d/alg_bound_s2_t1225-03ddfb/run_algb2.py` (combiner, loaded) | `41872d25855444fdf11acc300c8af607b98b4b40a3c7b44b5cc0de2d740112f0` | stage-2 SHA256SUMS |
| `sim/lab/b6d/alg_bound_s3_t1225-91c627/combine.py` (combiner, loaded) | `084828f411cd085d2fac58e0fbcad760c25428da7076c062040aa121de61a0b3` | stage-3 SHA256SUMS |

- `run_s5a.sh` is the foreground batch runner (PREREG §6). It is the stage-3 `run.sh` with the job list of this stage: all seven processes in parallel, each under `perl alarm 1200`, one `GATE` line (≥ 35 min to `T_END_UTC`), per-process `exit/start/end` records in `stamps_s1.txt`.
- `combine5a.py` is the combiner. It loads the committed stage-3 `combine.py` and stage-2 `run_algb2.py` **from their unmodified files** and specialises them by exact textual substitutions of cell, solve, grid and verdict-row tables, each asserted to occur the stated number of times (lists `SUB_S2`, `SUB_S3`). C1 goes through `combine.s3()` (stage-3 Q_tot rule with qdiag, raw-record validation, status enforcement) around the stage-2 S2 logic; C2 goes through `combine.s1()` (exact-rational stage-1 bound). The substitutions that are not pure relabelling are listed in PREREG §3 and REPORT §3: margin orientation for a HOLDS cell, committed-margin check against `1.9 − 1.8808` within half a unit, and the missing stage-2c tolerance row for G_r80 (derived-string check and proxy test (iv) replaced as disclosed).
- `regress5a.py` is the fail-closed regression control. Revision r1 (REPORT deviation D2) gives it 30 mutations plus the baseline. The baseline verdicts are fixed in the script and the baseline CSVs are byte-compared with the committed files. Every case must also satisfy a suppression invariant: no numerical bound is shown for a non-certified cell.
- Revision r1 also adds `suppress()` to `combine5a.py`. It forces NOT-CERTIFIED if reproduction rows are missing or mismatched, and it blanks all fields derived from the iterate (and masks `B_tot` in controls) for every cell without a bound verdict. It can only remove certificates or output, never add them.

## Exact commands (repository root; bash; build products only in scratch)

```bash
export LAB_SCRATCH=${LAB_SCRATCH:-$PWD/data/lab/scratch}; S=$LAB_SCRATCH/s5a; mkdir -p $S/bin
g++ -O3 -std=c++17 -Wall -DSOLVER_SRC="\"$PWD/sim/lab/b6d/e7_two_body_b6d.cpp\"" sim/lab/b6d/alg_bound_s2_t1225-03ddfb/algb2.cpp -o $S/bin/algb2
g++ -O3 -std=c++17 -Wall -DSOLVER_SRC="\"$PWD/sim/lab/b6d/e7_two_body_b6d.cpp\"" sim/lab/b6d/alg_bound_s2_t1225-03ddfb/qdiag.cpp -o $S/bin/qdiag
g++ -O3 -std=c++17 -Wall -DSOLVER_SRC="\"$PWD/sim/lab/b6d/stage2b/e7_two_body_b6d_bc2.cpp\"" sim/lab/b6d/alg_bound_t1224-4a0c60/algb.cpp -o $S/bin/algb
T_END_UTC=<invocation end, e.g. 2026-12-26T09:10:00Z> bash sim/lab/b6d/alg_bound_s5a_t1226-4862d7/run_s5a.sh $S/bin $S/raw
python3 -I sim/lab/b6d/alg_bound_s5a_t1226-4862d7/combine5a.py $S/raw $S/out
python3 -I sim/lab/b6d/alg_bound_s5a_t1226-4862d7/regress5a.py $S/raw $S/regress      # exit 0; last line SUMMARY,...,0 failures
```

Regenerate the committed CSVs from the committed raw outputs (no solver run):

```bash
D=data/lab/b6d/alg_bound_s5a-t1226-4862d7
python3 -I sim/lab/b6d/alg_bound_s5a_t1226-4862d7/combine5a.py $D/raw $D
python3 -I sim/lab/b6d/alg_bound_s5a_t1226-4862d7/regress5a.py $D/raw $LAB_SCRATCH/regress5a
shasum -a 256 -c $D/SHA256SUMS.txt
```

Meta-controls on the regression (revision r1; both must exit 1). Output: `$D/regression_meta_controls.txt`.

```bash
T=sim/lab/b6d/alg_bound_s5a_t1226-4862d7; S=$LAB_SCRATCH/r1
# A: inflate both decisive DWR:F_ext rho to 1e-2 on a scratch copy -> BASELINE FAIL
rm -rf $S/infl && cp -R $D/raw $S/infl
python3 -I -B -c "import sys; sys.path.insert(0,'$T'); import regress5a as r
r.kvmut('$S/infl/ref_two36.txt','DWR','rho',lambda v:'1.000000e-02',nth=1)
r.kvmut('$S/infl/S1_R24.txt','DWR','rho',lambda v:'1.000000e-02',nth=1)"
python3 -I $T/regress5a.py $S/infl $S/ireg; echo exit=$?            # exit=1
# B: pre-r1 combiner behaviour (suppression disabled) -> leak failures
python3 -I -B -c "import sys; sys.path.insert(0,'$T'); import combine5a; combine5a.suppress=lambda b,rep,ctl:(b,ctl)
import regress5a; sys.exit(1 if regress5a.main('$D/raw','$S/nosupp') else 0)"; echo exit=$?   # exit=1
```

The combiner checks the status records against the PREREG seal time, so it must be pointed at the complete committed `raw/` directory (with its own `stamps_s1.txt`), not at a mixture of fresh and committed files.

Toolchain: Apple clang 21.0.0 (arm64-apple-darwin25.6.0), `-O3 -std=c++17 -Wall`, default `-ffp-contract` (stage-1 deviation D4); Python 3.14.8 (`/opt/homebrew/bin/python3`, standard library).
