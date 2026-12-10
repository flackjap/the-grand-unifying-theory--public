# B6d stage 2a: converged σ-solves on the B6C-12 grid set

- Pre-registration (frozen): [`PREREG_STAGE2.md`](../../../../research/track-b/B6d-two-body-solver-control/PREREG_STAGE2.md), with its hash in `PREREG_STAGE2.sha256.txt`.
- Report: [`REPORT_STAGE2.md`](../../../../research/track-b/B6d-two-body-solver-control/REPORT_STAGE2.md).
- Driver: `run_stage2.py`. It uses only the Python standard library and must be run from the repository root with `python3 -I`.
- Solver: the **unchanged** stage-1 source `sim/lab/b6d/e7_two_body_b6d.cpp`, `one` mode. Stage 2 makes no C++ change.

## Reproduction (exact commands, in order)

```bash
export LAB_SCRATCH=${LAB_SCRATCH:-$PWD/data/lab/scratch}
python3 -I sim/lab/b6d/stage2/run_stage2.py build      # g++ -O3 -std=c++17 -Wall -> $LAB_SCRATCH/b6d2/bin
python3 -I sim/lab/b6d/stage2/run_stage2.py gate       # G1: G_ref R0=30 converged rows; G2: G_h16 R=30 cap 5000; exit 8 if a gate process fails
python3 -I sim/lab/b6d/stage2/run_stage2.py collect    # writes gate.csv; prints GATE PASS/FAIL
python3 -I sim/lab/b6d/stage2/run_stage2.py pilot      # G_h16 single0 converged; projection; GO rule -> pilot.csv
for c in h32 h16_24 h16_30 h16_36 r80 ref_24; do       # binding ladder, one foreground command each (<= 520 s)
  python3 -I sim/lab/b6d/stage2/run_stage2.py ladder $c
done
for c in r52 z60; do                                   # secondary grids (PREREG sec. 5 rule is checked inside)
  # r2: REQUIRED operator input = minutes left in the agent invocation; skipped unless >= 15
  B6D2_INVOCATION_LEFT_MIN=<minutes left> python3 -I sim/lab/b6d/stage2/run_stage2.py ladder $c
done
python3 -I sim/lab/b6d/stage2/run_stage2.py collect    # gate.csv, ladder.csv, timing.csv; cap-5000 vs B6c raw check
python3 -I sim/lab/b6d/stage2/run_stage2.py analyze    # verdict.csv, horder.csv, summary.txt
python3 -I sim/lab/b6d/stage2/run_stage2.py diag       # diagnostics.csv
```

The verdicts can be recomputed from the committed CSVs alone, without the solver:

```bash
python3 -I sim/lab/b6d/stage2/run_stage2.py analyze   # reads data/lab/b6d/stage2/{ladder,gate}.csv
```

Revision r2 semantics:
- Every solver phase (gate, pilot, ladder) runs under a monotonic deadline of min(520 s, 1800 s - compute used - 2 s). A phase with no positive deadline is skipped.
- `analyze` first validates the gate receipt: the 9 expected comparisons, all identical, a consistent summary row, and 5 clean gate process records in `timing.csv`. If the receipt is invalid it writes only UNCERTIFIED and exits 9.
- `analyze` reads per-job process records from `timing.csv`. That file is therefore a required input, and a killed, crashed or unrecorded job makes its cells operationally NOT-DETERMINED.

Revision r3 semantics:
- Every `gate` run is a new attempt with its own id. Before anything else it deletes the earlier gate raw logs and `gate.csv`, then records the attempt in `$LAB_SCRATCH/b6d2/gate_attempt.json` and `timing.jsonl`, with status started / skipped-budget / ran-ok / ran-failed. Raw logs, process records, `gate.csv` and `timing.csv` all carry the id.
- `collect` certifies only the current attempt with status `ran-ok`. `analyze` requires the receipt id to be the latest gate attempt in `timing.csv`.
- A receipt without ids is accepted only if it is byte-identical to the pinned r0 receipt (SHA-256 `cb04f52c…29b0`) and no id-carrying attempt follows it.
- `pilot` exits 4 with `decision = NO-GO (pilot failed)` unless the pilot succeeded. `ladder` launches nothing unless `pilot.csv` has `pilot_ok=1` and decision GO or PARTIAL-GO.
- (a2) is `max|F|/min|F| - 1` over magnitudes; `min|F| = 0` is an infinite spread.
- In zsh, do not put the driver command in a variable (`$D gate`), because zsh does not word-split it. Use a function or type the command.

## Revisions r1–r3: failure-path controls and scratch re-run

```bash
python3 -I sim/lab/b6d/stage2/controls.py   # writes data/lab/b6d/stage2/controls.txt; exit 1 if any control fails
```

`controls.py` never runs the solver. It feeds perturbed copies of the committed `ladder.csv` and `gate.csv` to `analyze` through `B6D2_OUT`. The perturbations are: single-only, no R0=36, one unconverged final row, identical checkpoints, gate FAIL, gate missing; and (r2) a contradictory receipt, an incomplete receipt, a failed gate process, a missing timing.csv, a job killed before or after its final checkpoint, a crashed job, and an unconverged h-set. It also runs `pilot`, `ladder`, `gate` and `collect` with `B6D2_BIN` pointing to shell stand-ins. These test the launch guards, the budget deadline, the secondary invocation-time condition, and the gate-process checks: G1 is a stand-in that replays matching checkpoint lines and exits 1; G0 is the positive control that exits 0. r3 adds G4–G6, a PASS followed by a budget-skipped or failed new attempt and a restored stale receipt; C16–C17, legacy-receipt checks; P5–P6, a failed or successful pilot followed by `ladder h32`; and C15, mixed-sign (a2). 37 controls in total. All writes go to `$LAB_SCRATCH/b6d2_controls`, except `controls.txt`.

A full re-run of the revised driver that leaves the committed data untouched:

```bash
export LAB_SCRATCH=$PWD/data/lab/scratch/rerun2 B6D2_OUT=$PWD/data/lab/scratch/rerun2/out; mkdir -p $B6D2_OUT
# then the same phase sequence as above (build ... diag); compare $B6D2_OUT/* with data/lab/b6d/stage2/*
```

Run the repository checks in a scratch copy, so that `make` builds no executable in the working tree:

```bash
rsync -a --exclude data/lab/scratch --exclude .lab ./ $LAB_SCRATCH/mk/repo/ && (cd $LAB_SCRATCH/mk/repo && make verify && make replay-check)
```

Raw per-solve logs stay in `$LAB_SCRATCH/b6d2/raw` and are never committed. `ladder.csv` keeps only the cap-5000 and final (`cap=1000000`) checkpoint rows.

The G_ref single0 row and the G_ref pairs at R ∈ {29, 30, 31, 35, 36, 37} are copied from `data/lab/b6d/ladder.csv` (stage 1, `source=stage1_ladder`). They are reused rather than rerun, as fixed in PREREG §2. The gate re-derives the R0=30 part of them bit for bit.

`data/lab/b6d/stage2/SHA256SUMS.txt` uses two kinds of path. The first 9 lines are relative to `data/lab/b6d/stage2/`; check them with `cd data/lab/b6d/stage2 && head -9 SHA256SUMS.txt | shasum -a 256 -c`. The last 3 lines (driver, controls script and PREREG_STAGE2) are relative to the repository root; check them with `tail -3 data/lab/b6d/stage2/SHA256SUMS.txt | shasum -a 256 -c`. `pilot.csv`, `ladder.csv`, `timing.csv`, `gate.csv` and `diagnostics.csv` are the r0 run outputs (r0 driver SHA-256 `f988b35a…d9b5`). `verdict.csv` and `summary.txt` were regenerated by the r1 analyzer from those CSVs. The r2 analyzer reproduces them, and `horder.csv`, byte for byte. The r3 analyzer also reproduces them byte for byte. `controls.txt` is the r3 output. The README and the report are not hashed, because they were finalised after the sums were written.

The wall time of a solve depends on the machine. Every other printed field is deterministic for this source, this compiler and these flags.
