# B6d stage 1 + stage 2a — pre-registered same-host re-execution (task t1221-6e3d9b)

Status: **sealed before any solver run.** The SHA-256 of this file is recorded in `PREREG.sha256.txt` and is checked
by `sim/lab/b6d/reexec_stage1_2a_t1221-6e3d9b/reexec.py` before every phase. Any later change is a dated, disclosed
deviation in `REPORT.md`; the verdict rules below are never changed after outputs are seen.

## 1. Question

Using the committed, unchanged solver `sim/lab/b6d/e7_two_body_b6d.cpp` and the committed, unchanged drivers
`sim/lab/b6d/run_b6d.py` (stage 1) and `sim/lab/b6d/stage2/run_stage2.py` (stage 2a), run on this host/toolchain,
do the committed outputs of B6d stage 1 (B6D-01…B6D-03) and B6d stage 2a (B6D-04…B6D-12) regenerate within the
tolerances declared in §5?

Success: every binding item of a family is REPRODUCED-BYTE-IDENTICAL or REPRODUCED-WITHIN-TOLERANCE.
Failure: any binding item NOT-REPRODUCED (reported as such, not reinterpreted). Operational gaps: NOT-EXECUTED.

This is a reproduction test of committed numbers on one host. It is not a test of solver accuracy, continuum or
joint (L, h) limits, other R0, portability, the physical force law, or the Dynamic-Space Hypothesis (N3).

## 2. Reference files (committed, read-only)

Stage 1 (`data/lab/b6d/`): `reguard.csv`, `ladder.csv`, `verdict.csv`, `timing.csv` (descriptive only).
Stage 2a (`data/lab/b6d/stage2/`): `gate.csv`, `pilot.csv`, `ladder.csv`, `verdict.csv`, `horder.csv`,
`diagnostics.csv`, `summary.txt`, `timing.csv` (descriptive only). `controls.txt` is produced by
`sim/lab/b6d/stage2/controls.py`, which is not a stage-2a phase; it is not re-executed and not an item.

## 3. Execution plan (scratch working copies; committed files never written)

Working copies under `$LAB_SCRATCH/reexec12a_t1221/`:

* `wc1` (stage 1): copies of `sim/lab/b6d/{e7_two_body_b6d.cpp,run_b6d.py}` and `data/lab/b6c/` (B6c reference raw
  rows and `configs.csv`, read by `collect`); `data/lab/b6d/` is created **empty**, so every stage-1 output there is
  regenerated. `LAB_SCRATCH`/`TMPDIR` point inside `wc1`.
* `wc2` (stage 2a): copies of `sim/lab/b6d/{e7_two_body_b6d.cpp,stage2/run_stage2.py}`, `data/lab/b6c/`, and the
  **committed** stage-1 `data/lab/b6d/ladder.csv` (the reference that gate G1 and the `stage1_ladder` rows of the
  stage-2a ladder were built against in the archived run). `B6D2_OUT` points to an empty `wc2/out/stage2`.
  Using the committed rather than the regenerated stage-1 ladder keeps the two families independent; a stage-1
  mismatch therefore cannot propagate into stage 2a.

Each phase is one foreground subprocess `python3 -I <driver> <args>` with `cwd` = working copy, a runner wall cap
of 600 s, and a record (command, exit code, wall time, start/end UTC, stdout tail) appended to
`data/lab/b6d/reexec_stage1_2a-t1221-6e3d9b/runs.json`. Phases run in exactly this order, each once:

Stage 1: `build`, `reguard`, `pilot`, `ladder --nref 1000000 --r0 30,36`, `collect`, `analyze`.
* `pilot` is included because the committed `ladder.csv` contains the three pilot rows (`phase=pilot`) and
  `verdict.csv` contains `equiv_pilot_vs_ladder_R30`. Its GO/NO-GO decision and N_ref are wall-clock functions
  (driver lines 158–193) and are descriptive only; a non-zero pilot exit caused by a NO-GO label does not stop the
  plan.
* N_ref and R0 set are **pinned** to the archived values `nref=1000000, r0=[30, 36]` (committed `timing.csv`,
  `pilot_gate` rows). The stage-1 driver's `ladder` phase accepts them as arguments and does not consult the pilot,
  so no wrapper around the driver is needed.

Stage 2a: `build`, `gate`, `collect`, `pilot`, `ladder h32`, `ladder h16_24`, `ladder h16_30`, `ladder h16_36`,
`ladder r80`, `ladder ref_24`, `ladder r52`, `ladder z60`, `collect`, `analyze`, `diag`.
* For `ladder r52`/`ladder z60` the runner sets `B6D2_INVOCATION_LEFT_MIN` truthfully to the whole minutes left
  until the end of this agent invocation (start 2026-12-21T08:26:26Z, 60 min, end 09:26:26Z). If the driver skips
  them, their items are NOT-EXECUTED.
* The stage-2a `ladder` phase requires a pilot receipt with `pilot_ok=1` and decision GO/PARTIAL-GO; these labels
  depend on wall time. If this host's pilot gives a non-authorizing label, the affected ladder phases are
  NOT-EXECUTED (operational), and no wrapper is used to bypass them.

## 4. Per-field classification (from the source code, before any run)

Classes: **S** = solver output (printed by the C++ solver, copied by the driver); **D** = verdict or number derived
from S by the driver; **T** = timing/wall-clock-dependent; **K** = configuration constant/label.

Stage 1 (`run_b6d.py`):
* `ladder.csv`: columns `phase, job_done, max_iter` K/S (DONE marker); all `CK_FIELDS` S except `wall_s` = **T**;
  `S1_omega, S1_C_1d` S. Row set and order D (sorted by driver).
* `reguard.csv`: `wall_s` = **T**; `solver_iters, solver_res, res_max, res_l2` S; `b6c_*` reference copies; `present,
  raw_identical, n_raw_fields, raw_mismatch, cfg_identical, n_cfg_fields, cfg_mismatch` D.
* `verdict.csv`: all columns D (no wall-clock input: `cmd_analyze` reads only `ladder.csv` and `reguard.csv`).
* `timing.csv`: entirely **T** (including the `pilot_gate` decision, `N_ref_7jobs`, projections, `tau_s_per_iter`)
  except `pilot_gate` rows `u_20000`, `rho1_20000`, `n_tol_estimate` (S/D from the pilot solve) — these three are
  reported descriptively only.

Stage 2a (`run_stage2.py`):
* `gate.csv`: `check, kind, R, cap, n_fields, identical, mismatch, n, converged` D/S. The column `attempt` (added in
  driver revision r3; absent in the committed r0 receipt) contains a UTC timestamp, a PID and a monotonic clock =
  **T**; it is removed by normalisation.
* `pilot.csv`: `pilot_final_n, pilot_final_converged` S; `pilot_killed, pilot_exit, pilot_done_marker, pilot_ok`
  operational; `pilot_start_utc, pilot_wall_s_tp, proj_*, T_proj_s, decision, decision_utc,
  compute_used_s_after_pilot` **T**; `formula, budget_s` K. Rows `pilot_exit, pilot_done_marker, pilot_ok` exist only
  in r3 output (committed receipt is r0 format). Binding comparison: `pilot_final_n`, `pilot_final_converged` only.
* `ladder.csv`: `source, job_done, max_iter` K/S; `CK_FIELDS` S except `wall_s` = **T**; `S1_*` S.
* `verdict.csv`, `horder.csv`, `summary.txt`: D. `cmd_analyze` uses timing.csv only for per-job `exit`/`killed`
  status (operational), not wall times; with clean exits these files are functions of S only.
* `diagnostics.csv`: D except `wall_s_max` = **T** (removed by normalisation).
* `timing.csv`: entirely **T** / operational; descriptive only.

## 5. Items, normalisation and tolerances

Normalisation N0 for CSV items: parse with Python `csv`; drop the columns declared **T** above; compare header,
row count, row order and every remaining cell. "Byte-identical after normalisation" = every remaining cell string
equal and identical header/row order. For `summary.txt`: raw bytes.

If not byte-identical, an item is REPRODUCED-WITHIN-TOLERANCE iff header, row count and row order are identical and
every differing cell satisfies its column tolerance; otherwise NOT-REPRODUCED. A cell that does not parse as a float
on both sides must match exactly (this covers every verdict word, flag, label and note).

Column tolerance classes (|a−b| ≤ abs + rel·max(|a|,|b|)):
* **P** (solver physics floats): `E_tot, Q_tot, Omega_tot, F_ext, C_tot, F_raw, F_tail, E_psi_kin, E_psi_grad,
  E_int_pot, E_sig_exact, sbgA, sbgB, w_ref, S1_omega, S1_C_1d`, and any numeric CK column not listed elsewhere:
  rel 1e-9, abs 1e-15.
* **R** (residual / contraction diagnostics): `solver_res, max_update, rho1, rho2, res_max, res_l2, res_jac_max,
  sigma_err_est, b6c_solver_res` and `diagnostics.csv` numeric columns: rel 1e-3, abs 0.
* **I** (iteration counts): `n, solver_iters, iters_min, iters_max, pilot_final_n`: |Δ| ≤ max(2, 1e-3·ref).
* **E** (exact): `phase, source, job_done, max_iter, cap, kind, id, Lrho, Lz_req, h, Nr, Nz, Lz_eff, Lr, z_mid, R,
  zA, zB, converged, solver_conv, present, raw_identical, cfg_identical, n_*` and all non-numeric cells.
* **V** (derived numbers in `verdict.csv` (both stages) and `horder.csv`): rel 1e-6, abs 1e-9.

Items (binding unless marked descriptive):

| id | family | item | rule |
|---|---|---|---|
| S1-reguard | 1 | `reguard.csv` | N0 minus `wall_s`; classes above |
| S1-ladder | 1 | `ladder.csv` | N0 minus `wall_s` |
| S1-verdict | 1 | `verdict.csv` | N0; numeric `value` class V; `note`, verdict words E |
| S1-timing | 1 | `timing.csv` | **descriptive** (never enters a verdict) |
| S2-gate | 2a | `gate.csv` | N0 minus `attempt` |
| S2-pilot | 2a | `pilot.csv` rows `pilot_final_n`, `pilot_final_converged` | I / E |
| S2-ladder | 2a | `ladder.csv` | N0 minus `wall_s` |
| S2-verdict | 2a | `verdict.csv` | N0; numeric class V |
| S2-horder | 2a | `horder.csv` | N0; numeric class V |
| S2-diagnostics | 2a | `diagnostics.csv` | N0 minus `wall_s_max`; numeric class R/I |
| S2-summary | 2a | `summary.txt` | bytes; else line-by-line: non-numeric skeleton exact, each numeric token within one unit of its last printed decimal |
| S2-Xbounds | 2a | X1/X2/X3 bound verdict, maximising cell, margin | recomputed by `compare.py` from the regenerated `ladder.csv` (formulas of `run_stage2.py` `Q()`, binding grids G_ref/G_h32/G_h16/G_r80, R0∈{24,30,36}, cap 1000000); verdict words and maximising cell E; margin vs the same recomputation on the committed ladder: abs 1e-6 pp; and the regenerated margin rounded to 4 decimals must equal the committed printed margin (0.0654 / 0.0108 / 0.0082) |
| S2-noflip | 2a | capped→converged no-flip table | lines of `summary.txt` section (ii) and the "Secondary" block: labels (`no-flip`/`FLIP`, P/F) E; numbers within one unit of last printed decimal |
| S2-secondary | 2a | G_r52 and G_z60 rows of `ladder.csv` | NOT-EXECUTED if either secondary ladder phase did not run; otherwise follows S2-ladder restricted to these rows |
| S2-timing | 2a | `timing.csv`, pilot decision | **descriptive** |

An item whose producing phase did not run, exited abnormally before writing the file, or whose regenerated file is
missing, is NOT-EXECUTED.

## 6. Verdict vocabulary and governing rule

Item verdicts: REPRODUCED-BYTE-IDENTICAL, REPRODUCED-WITHIN-TOLERANCE, NOT-REPRODUCED, NOT-EXECUTED.

Governing verdict per family, over its binding items, in this order:
1. any NOT-REPRODUCED → **NOT-REPRODUCED**;
2. else any NOT-EXECUTED → **NOT-EXECUTED** (family not closed; reported with the executed subset);
3. else any REPRODUCED-WITHIN-TOLERANCE → **REPRODUCED-WITHIN-TOLERANCE**;
4. else **REPRODUCED-BYTE-IDENTICAL**.

Descriptive items never enter the governing verdict.

## 7. Discriminating controls (scratch copies only; results committed in `controls.txt`)

`controls.py` runs the same comparison functions as `compare.py` on perturbed copies of the regenerated files:
* C1 (stage 1): regenerated `ladder.csv`, row `ladder/two/R=30/cap=1000000`, `F_ext` × (1+1e-6) → S1-ladder must be
  NOT-REPRODUCED.
* C2 (stage 2a): regenerated `ladder.csv`, row `G_h32/two/R=36/cap=1000000` (the X2/X3 maximising cell),
  `F_ext` × (1+1e-5) → S2-ladder must be NOT-REPRODUCED **and** S2-Xbounds must be NOT-REPRODUCED (the X3 margin
  0.0082 pp moves by ≈1e-3 pp).
* C3 (insensitivity check): same cell, `F_ext` × (1+1e-13) → S2-ladder must be REPRODUCED-WITHIN-TOLERANCE.
* C4 (stage 2a verdict file): regenerated `summary.txt` with `margin 0.0082 pp` replaced by `margin 0.0092 pp` →
  S2-summary must be NOT-REPRODUCED.
A control that does not behave as stated is reported as a failed control; it does not change any item verdict.

## 8. Scope

A positive outcome establishes only that the committed files are regenerated by the committed code on this host
and toolchain (recorded in `runs.json`/`toolchain.txt`). It establishes nothing about solver accuracy, continuum or
joint limits, the X3 bound in any limit, other hosts, the physical force law, or the foundational hypothesis.
