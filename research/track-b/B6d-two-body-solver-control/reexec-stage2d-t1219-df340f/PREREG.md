# Pre-registration: re-execution of the committed B6d stage-2d command (task t1219-df340f)

Sealed by `shasum -a 256 PREREG.md > PREREG.sha256.txt` **before** the `setup` and `build` steps. After sealing, nothing in this file, the tools in `sim/lab/b6d/reexec_stage2d_t1219-df340f/` or the rules below is changed. Any later observation goes into `REPORT.md` as a dated note.

## P0. Question, scope, success and failure

**Question.** When the committed driver `sim/lab/b6d/stage2d/run_stage2d.py` is re-executed unchanged from source on this host, in a scratch working copy, against the committed stage-2c inputs, in fresh-run mode with phases build, derive, gate, pilot, ladder S125_H16, ladder S150_H20, ladder S150_H16, ckrows, analyze, does it regenerate the committed binding outputs in `data/lab/b6d/stage2d/`?

**Scope (N3).** The answer is a statement about whether one committed command regenerates its committed output on this host and toolchain. It is not a solver-accuracy, joint-limit, continuum, gravitational-dynamics or review-status statement. It says nothing about the foundational Dynamic-Space Hypothesis. An operational outcome is never evidence for or against B6D-30/B6D-31.

**Success.** One verdict out of P3, produced mechanically by `compare.py`; controls (P7) behave as listed; manifests (P8) identical before and after.
**Failure (of this task, not of the claim).** A run started before the seal; any rule changed after re-run output was seen; any committed file changed; two phases concurrently.

## P1. Working copy and environment

- `python3 -I sim/lab/b6d/reexec_stage2d_t1219-df340f/reexec.py setup` creates `WC = $LAB_SCRATCH/reexec2d_t1219/wc` holding copies of `sim/`, `data/lab/b6d/` (with `data/lab/b6d/stage2d/` emptied: the committed stage-2d outputs are *not* present in the copy) and `research/track-b/B6d-two-body-solver-control/`. It records the toolchain in `toolchain.txt`.
- Each phase runs with `cwd = WC`, `B6D2D_OUT = WC/data/lab/b6d/stage2d` (the driver's default location inside the copy), `LAB_SCRATCH = WC/data/lab/scratch`, `TMPDIR = WC/data/lab/scratch/tmp`. The driver, solver, stage-2c module and `PREREG_STAGE2D.md` are the unmodified copies (the driver itself asserts the prereg and solver hashes in `build`).
- Interpreter: the `python3` on PATH, invoked as `python3 -I`. Compiler: whatever `g++` resolves to (the driver calls `g++ -O3 -std=c++17 -Wall`). The original run (2026-12-12) used Python 3.14.8; its compiler version is not recorded in the committed outputs. Any difference is reported, not hidden.

## P2. Commands, order, caps, B6D2D_LEFT_MIN

Each phase is ONE command `python3 -I sim/lab/b6d/reexec_stage2d_t1219-df340f/reexec.py phase <phase>`, which runs `python3 -I sim/lab/b6d/stage2d/run_stage2d.py <phase>` in the working copy, strictly sequentially, in this order; `reexec.py` refuses an out-of-order or repeated phase. Hard wall cap per phase: **900 s** (process killed at the cap → `killed-at-cap`).

| # | phase | B6D2D_LEFT_MIN |
|---|---|---|
| 1 | build | – |
| 2 | derive | – |
| 3 | gate | 52 |
| 4 | pilot | 52 |
| 5 | ladder S125_H16 | 51 |
| 6 | ladder S150_H20 | 48 |
| 7 | ladder S150_H16 | 44 |
| 8 | ckrows | – |
| 9 | analyze (fresh-run mode, no `--archive`) | – |

The LEFT_MIN values equal those of the original run. The driver only compares them with its `MIN_LEFT = 15`; its own internal 1800 s budget and 720 s per-command cap are unchanged. The phases `sums`, `correct`, `flux` are not part of the binding re-run. A phase may be run as a single background command whose completion is awaited (no polling loop, no batch, never two phases at once). Each phase record (start/end UTC, wall, exit, killed) is appended to `runs.json`.

## P3. Verdict categories (same as `data/lab/d2_repro/PREREG.md` P3)

- **REPRODUCED-BYTE-IDENTICAL**: every compared file byte-identical to the committed reference.
- **REPRODUCED-WITHIN-TOLERANCE**: not every compared file byte-identical, but every *binding* field (P4) string-identical. The tolerance here is zero on binding fields; only excluded (timing) and information-only fields may differ.
- **NOT-REPRODUCED**: every phase completed (exit 0, within cap) and at least one binding field differs; or the P5 gate exception.
- **NOT-DETERMINED (operational)**: any phase killed at the cap or with nonzero exit, a `__skipped__` or killed job in the regenerated `timing.csv`, a wall-time NO-GO/skip, or a missing compared output file. Never evidence against a claim.

## P4. Compared files and fields (fixed after reading the committed headers, before any re-run output exists)

Committed reference: `data/lab/b6d/stage2d/`. Regenerated: `WC/data/lab/b6d/stage2d/`.

| file | binding | excluded (timing) | information only |
|---|---|---|---|
| `ck_rows.csv` (32 rows, 49 columns) | string identity of every cell, row order and count | column `wall_s` | – |
| `gate.csv` | every cell (8 rows IDENTICAL, 43 fields, SUMMARY `PASS`) | SUMMARY row column `differing_fields` (`wall 21.6s`) | – |
| `ladder.csv` | every cell | – | – |
| `extrapolation.csv` | every cell (incl. `x_inf`, `u`, `order`, notes) | – | – |
| `control.csv` | every cell | – | – |
| `derivation.csv` | every cell except the `quad_check` row | – | the `quad_check` row (round-off diagnostic) |
| `pilot.csv` | header, `pilot`, `pilot_ok`, `iters` | `utc`, `t_p_s`, `T_proj_s`, `used_s`, `decision` (projection/GO text) | – |
| `summary.txt` | every line starting with `Reproduction gate`, `Discriminating control`, `X3 limit tc:`, `X3 limit or:`, `VERDICT X3 limit:`, `VERDICT BC comparison:`, `Per-grid `, two spaces (per-grid value lines), `OPERATIONAL`; line count | the line `Solve wall time used ...` | all other lines (u_alg, descriptive X1/X2, q comparison, h-extrapolated diagnostic) |
| `timing.csv` | – | whole file | job list/exit (operational check of P3) |

String identity is exact Python string equality of CSV cells (csv module) or of summary lines. For information, each differing numeric cell is also tagged with a half-printed-unit check (HPU, as in d2_repro P3); the tag never changes a verdict.

## P5. Verdict rule (implemented in `compare.py`, applied in this order)

1. If the regenerated `gate.csv` exists with 8 comparison rows, none `JOB-FAILED`/`MISSING`, and at least one `DIFF` → **NOT-REPRODUCED** (the gate is itself a string-identity comparison against the committed stage-2c rows, on completed solves; the driver then exits 1 and later phases refuse to run).
2. Else, if any operational condition of P3 holds → **NOT-DETERMINED (operational)**.
3. Else, if every compared file is byte-identical → **REPRODUCED-BYTE-IDENTICAL**.
4. Else, if no binding field differs → **REPRODUCED-WITHIN-TOLERANCE**.
5. Else → **NOT-REPRODUCED**.

Every differing binding and information-only cell is listed with both values in `cmp_<file>.txt`; `verdicts.csv` gives the per-file result and the verdict.

## P6. Explicit report items

The report states whether the regenerated summary contains `VERDICT X3 limit: UNDECIDED` and `VERDICT BC comparison: BC-CONSISTENT-LIMIT (|d|/(U_tc+U_or) = 0.032)`, and whether `x_inf-1 = +1.9194 pp, U = 0.0303 pp` (tc) and `x_inf-1 = +1.9234 pp, U = 0.0951 pp` (or) are string-identical.

## P7. Discriminating controls (`controls.py`, on scratch copies of the committed references, synthetic all-exit-0 `runs.json`)

| id | mutation | expected |
|---|---|---|
| K0 | none (each committed file vs its copy) | REPRODUCED-BYTE-IDENTICAL, each file sha-identical |
| K1 | one `ck_rows.csv` `E_tot` mantissa digit | NOT-REPRODUCED |
| K2 | one `extrapolation.csv` `x_inf` last digit | NOT-REPRODUCED |
| K3 | `VERDICT X3 limit: UNDECIDED` changed | NOT-REPRODUCED |
| K4 | gate SUMMARY `PASS` → `FAIL` | NOT-REPRODUCED |
| K5 | `extrapolation.csv` removed | NOT-DETERMINED (operational) |
| K6 | timing-only (timing.csv walls, ck_rows `wall_s`, gate wall text, pilot timing columns, summary wall line) | REPRODUCED-WITHIN-TOLERANCE |
| K7 | `runs.json` phase ladder S150_H16 killed at cap | NOT-DETERMINED (operational) |

A tooling dry run of `controls.py` on committed references only (no re-run output existed) was made before sealing, to test the scripts; it is not evidence. The binding controls run is part of `finalize.sh` after the re-run. If a control misbehaves, the re-run verdict is reported as not certified.

## P8. Integrity manifest

`sh sim/lab/b6d/reexec_stage2d_t1219-df340f/manifest.sh <file>`: SHA-256 of every file in `data/lab/b6d/stage2c/`, `data/lab/b6d/stage2d/`, `sim/lab/b6d/**` (this task's tool directory excluded) and `research/track-b/B6d-two-body-solver-control/PREREG*`. Taken after sealing and before `setup` (`manifest_before.txt`) and after the last run (`manifest_after.txt`); they must be identical (`manifest_check.txt`).

## P9. After the runs

`sh sim/lab/b6d/reexec_stage2d_t1219-df340f/finalize.sh` (collect regenerated text outputs into `data/lab/b6d/reexec_stage2d-t1219-df340f/`, compare, controls, manifest after/check, SHA256SUMS). Then `make verify`, `make replay-check`, `make stage0-verify`, recorded by summary lines only.

If the invocation runs out of time before all phases complete, the completed phases are recorded and the verdict is NOT-DETERMINED (operational) for this attempt; a continuation re-runs from `setup` in a fresh working copy under this same preregistration.
