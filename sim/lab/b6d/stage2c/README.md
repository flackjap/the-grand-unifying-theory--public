# B6d stage 2c: joint (L,h) ladder, tolerance proxy, reproduction check, B6c re-scoring

- Pre-registration (frozen before any build or solve): [`PREREG_STAGE2C.md`](../../../../research/track-b/B6d-two-body-solver-control/PREREG_STAGE2C.md), hash in `PREREG_STAGE2C.sha256.txt`.
- Report: [`REPORT_STAGE2C.md`](../../../../research/track-b/B6d-two-body-solver-control/REPORT_STAGE2C.md).
- Solver: the unmodified stage-2b copy `sim/lab/b6d/stage2b/e7_two_body_b6d_bc2.cpp`, with 11th argument `bc=origin` or `bc=two`. The driver checks its SHA-256 before building.
- Driver: `run_stage2c.py`, standard library only. Run it from the repository root as `python3 -I`.

## Reproduction (exact order used, 2026-12-12)

```bash
export LAB_SCRATCH=${LAB_SCRATCH:-$PWD/data/lab/scratch}
python3 -I sim/lab/b6d/stage2c/run_stage2c.py build      # g++ -O3 -std=c++17 -Wall -> $LAB_SCRATCH/b6d2c/bin/e7bc2
python3 -I sim/lab/b6d/stage2c/run_stage2c.py manifest   # read-only digest check of the 9 stage-2b data files
python3 -I sim/lab/b6d/stage2c/run_stage2c.py repro      # 16 tc + 8 origin solves, string comparison -> repro.csv
python3 -I sim/lab/b6d/stage2c/run_stage2c.py pilot      # S150_H16 two R=25 bc=two, timed -> pilot.csv (GO rule)
B6D2C_LEFT_MIN=<min left> python3 -I sim/lab/b6d/stage2c/run_stage2c.py tol            # tol 1e-13 control
for g in S100_H20 S125_H25 S125_H20 S150_H25 S125_H16 S150_H20 S150_H16; do           # pre-registered order
  B6D2C_LEFT_MIN=<min left> python3 -I sim/lab/b6d/stage2c/run_stage2c.py ladder $g   # skipped if over budget
done
python3 -I sim/lab/b6d/stage2c/run_stage2c.py repro-summary   # deviation D1: recompute SUMMARY row of repro.csv
python3 -I sim/lab/b6d/stage2c/run_stage2c.py analyze    # tolerance, ladder, extrapolation, control, rescore, summary
python3 -I sim/lab/b6d/stage2c/run_stage2c.py sums       # SHA256SUMS.txt (LF)
```

## Revision r1 (exact order used, 2026-12-12, after review B6D2C-R0)

```bash
python3 -I sim/lab/b6d/stage2c/run_stage2c.py manifest   # now also LF->CRLF digests (finding F1)
python3 -I sim/lab/b6d/stage2c/run_stage2c.py build
for n in tol_G_ref S150_H25 S100_H20 S125_H25 S125_H20 tol_G_h16; do   # re-execution of r0 jobs, gated by the
  B6D2C_LEFT_MIN=<min left> python3 -I sim/lab/b6d/stage2c/run_stage2c.py rerun $n   # remaining 1500 s budget
done                                                     # (S125_H20 and tol_G_h16 were skipped by the gate)
python3 -I sim/lab/b6d/stage2c/run_stage2c.py ckrows      # per-solve final-checkpoint rows -> ck_rows.csv
python3 -I sim/lab/b6d/stage2c/run_stage2c.py rerun-check # recomputed aggregates vs committed r0 strings
python3 -I sim/lab/b6d/stage2c/run_stage2c.py analyze
python3 -I sim/lab/b6d/stage2c/run_stage2c.py sums
```

`analyze` uses the r0 raw solver logs in `$LAB_SCRATCH/b6d2c/raw` if they exist. They do not exist on a clean tree, so it then reads the committed `tolerance.csv` and `ladder.csv` from `data/lab/b6d/stage2c/` and recomputes `extrapolation.csv`, `control.csv`, `rescore.csv` and `summary.txt` from them. A clean-tree check that writes nothing into the repository:

```bash
mkdir -p "$LAB_SCRATCH/clean_out" && B6D2C_OUT="$LAB_SCRATCH/clean_out" python3 -I sim/lab/b6d/stage2c/run_stage2c.py analyze
for f in tolerance.csv ladder.csv extrapolation.csv rescore.csv control.csv summary.txt; do
  cmp "$LAB_SCRATCH/clean_out/$f" "data/lab/b6d/stage2c/$f" && echo "$f identical"; done
```

For the re-scoring, `analyze` reads the committed `data/lab/b6d/stage2b/ladder.csv` and `data/lab/b6d/stage2/ladder.csv`. The discriminating control (`control.csv`) needs no solver. All solver outputs except `wall_s` are deterministic for this source, compiler and flags (`repro.csv`: 48/48 comparison rows identical; `rerun_check.csv`: 64/64 fields identical between r0 and r1).

Check the manifest with `cd data/lab/b6d/stage2c && shasum -a 256 -c SHA256SUMS.txt`.

In the recorded r0 run, `B6D2C_LEFT_MIN` was computed from the invocation start time (07:26:50Z). In r1 it was set conservatively (50–55 min).
