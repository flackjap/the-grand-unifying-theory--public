# B6d stage 2b: two-centre exterior boundary condition for σ

- Pre-registration (frozen before any two-centre solve): [`PREREG_STAGE2B.md`](../../../../research/track-b/B6d-two-body-solver-control/PREREG_STAGE2B.md). Its hash is in `PREREG_STAGE2B.sha256.txt`.
- Report: [`REPORT_STAGE2B.md`](../../../../research/track-b/B6d-two-body-solver-control/REPORT_STAGE2B.md).
- Solver copy: `e7_two_body_b6d_bc2.cpp`, with the runtime option `bc=two` as an 11th argument of `one`, plus a `bccheck` mode. See [`DIFF_NOTE.md`](DIFF_NOTE.md). The stage-1/2a source `sim/lab/b6d/e7_two_body_b6d.cpp` is unchanged.
- Driver: `run_stage2b.py`. It uses only the Python standard library. Run it from the repository root with `python3 -I`.
- Post-hoc diagnostics (not pre-registered, no verdict use): `posthoc.py`, which writes `data/lab/b6d/stage2b/posthoc.txt`.

## Reproduction (exact order used)

```bash
export LAB_SCRATCH=${LAB_SCRATCH:-$PWD/data/lab/scratch}
python3 -I sim/lab/b6d/stage2b/run_stage2b.py build     # g++ -O3 -std=c++17 -Wall -> $LAB_SCRATCH/b6d2b/bin/e7bc2; checks original-source SHA
python3 -I sim/lab/b6d/stage2b/run_stage2b.py gate      # GA: option off reproduces stage-2a G_ref rows; GB: single0 bc=two == bc=origin
python3 -I sim/lab/b6d/stage2b/run_stage2b.py control   # K1 (truncation order) and K2 (discrimination) -> control.csv
python3 -I sim/lab/b6d/stage2b/run_stage2b.py pilot     # G_h16 two R=37 bc=two, timed; GO rule -> pilot.csv
for g in G_ref G_h32 G_r80 G_r52 G_z60 G_h16; do        # one foreground command per grid (<= 520 s each)
  B6D2B_INVOCATION_LEFT_MIN=<minutes left in the invocation> python3 -I sim/lab/b6d/stage2b/run_stage2b.py ladder $g
done
python3 -I sim/lab/b6d/stage2b/run_stage2b.py collect   # ladder.csv (cap 5000 and final rows) from raw logs
python3 -I sim/lab/b6d/stage2b/run_stage2b.py analyze   # verdict.csv, drift.csv, summary.txt
python3 -I sim/lab/b6d/stage2b/posthoc.py               # posthoc.txt (descriptive)
python3 -I sim/lab/b6d/stage2b/run_stage2b.py sums      # SHA256SUMS.txt
```

`analyze` and `posthoc.py` need no solver. They read `data/lab/b6d/stage2b/{gate,control,ladder,timing}.csv` and the stage-2a reference `data/lab/b6d/stage2/ladder.csv`. If the gate or control receipt is not PASS, `analyze` writes only UNCERTIFIED.

`B6D2B_INVOCATION_LEFT_MIN` is an operator input. A grid command is skipped (NOT-RUN) if it is below 10. In the recorded run it was computed from the invocation start time.

To re-run without touching the committed data, set `B6D2B_OUT` to a scratch directory and create it first. All solver outputs except `wall_s` are deterministic for this source, compiler and flags.

Raw per-solve logs are in `$LAB_SCRATCH/b6d2b/raw` and are not committed. In `SHA256SUMS.txt`, the first 9 lines are relative to `data/lab/b6d/stage2b/`. Check them with `cd data/lab/b6d/stage2b && head -9 SHA256SUMS.txt | shasum -a 256 -c`. The last 5 lines are relative to the repository root. Check them with `tail -5 data/lab/b6d/stage2b/SHA256SUMS.txt | shasum -a 256 -c`.
