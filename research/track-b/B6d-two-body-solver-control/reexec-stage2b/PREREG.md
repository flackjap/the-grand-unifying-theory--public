# B6d stage 2b: fresh re-execution audit — preregistration

Frozen before any re-run output exists. SHA-256 in `PREREG.sha256.txt` (same directory). The driver
`sim/lab/b6d/reexec_stage2b/reexec.py` checks this hash at the start of every phase and logs it with UTC timestamps in
`data/lab/b6d/reexec_stage2b/runs.json`. Any later change to this file is a deviation and is disclosed in `REPORT.md`;
the rule frozen here remains the rule of record.

## P1. Scope (N3)

[MODEL_ASSUMPTION] Everything re-run concerns only the classical M-FLS two-body scalar (σ) model as implemented by the
committed stage-2b source `sim/lab/b6d/stage2b/e7_two_body_b6d_bc2.cpp`, on the six stated grids, boxes and exterior
boundary conditions. A reproduction or non-reproduction is a statement about one committed command, one toolchain and
one host. It says nothing about the foundational Dynamic-Space Hypothesis, about gravitational dynamics, about solver
accuracy or about any continuum limit.

## P2. Reference

- Reference files: the committed `data/lab/b6d/stage2b/{gate,control,pilot,ladder,verdict,drift,summary.txt,timing}.csv`
  at this snapshot (`summary.txt` is not a CSV) and the stage-2a reference `data/lab/b6d/stage2/ladder.csv` (read by the
  pipeline itself).
- Before the build, the SHA-256 of the five source/prereg files in the last 5 lines of `data/lab/b6d/stage2b/SHA256SUMS.txt`
  (including `sim/lab/b6d/stage2b/e7_two_body_b6d_bc2.cpp`) is checked. A mismatch stops the audit: every item is then
  NOT-DETERMINED (operational).
- Comparisons are against the committed files themselves. The hash comparison of regenerated files with the first 9
  manifest lines is information only (the manifest line-ending question is open under an owner decision and is not
  resolved here).
- The README statement "All solver outputs except `wall_s` are deterministic for this source, compiler and flags" is the
  rule tested here, not a premise.

## P3. Commands (exactly as `sim/lab/b6d/stage2b/README.md` documents, output redirected)

Environment for every phase: `LAB_SCRATCH=$S/b6d2b_reexec` and `B6D2B_OUT=$S/b6d2b_reexec/out`, where
`$S` = `data/lab/scratch` (absolute path). The driver creates `B6D2B_OUT` and requires that `$S/b6d2b_reexec` does not
already contain a `b6d2b/raw` directory or an `out` directory with files before the build phase (fresh state).

| Phase | Command (run from repository root) |
|---|---|
| build | `python3 -I sim/lab/b6d/stage2b/run_stage2b.py build` |
| gate | `python3 -I sim/lab/b6d/stage2b/run_stage2b.py gate` |
| control | `python3 -I sim/lab/b6d/stage2b/run_stage2b.py control` |
| pilot | `python3 -I sim/lab/b6d/stage2b/run_stage2b.py pilot` |
| ladder_G_ref … ladder_G_h16 | `B6D2B_INVOCATION_LEFT_MIN=<m> python3 -I sim/lab/b6d/stage2b/run_stage2b.py ladder <g>` for `g` in `G_ref G_h32 G_r80 G_r52 G_z60 G_h16`, in this order |
| collect | `python3 -I sim/lab/b6d/stage2b/run_stage2b.py collect` |
| analyze | `python3 -I sim/lab/b6d/stage2b/run_stage2b.py analyze` |

`<m>` is computed honestly by the audit driver as 60 minus the minutes elapsed since the invocation start, passed to the
driver as `REEXEC_INVOCATION_START_UTC` (set to 2026-12-14T11:10:00Z, earlier than the first command of this
invocation, so `<m>` is conservative).

Not run: `posthoc.py` (it writes the committed path `data/lab/b6d/stage2b/posthoc.txt` and has no `B6D2B_OUT`
override; running it would write committed data) and `sums` (writes a manifest; not needed: the audit computes hashes
itself).

Each phase is one foreground subprocess of the audit driver: `python3 -I sim/lab/b6d/reexec_stage2b/reexec.py run <phase>`.
A non-zero exit of the stage-2b driver for `gate` (exit 8 = gate FAIL) or `control` (exit 9) is not operational; it is a
result and is compared. Every other non-zero exit, timeout or missing output is operational.

## P4. Wall-clock caps

- Per phase: 540 s (subprocess timeout; the phase is killed at the cap).
- Total: the sum of the audit driver's measured phase wall times may not exceed 1200 s. Each phase runs with timeout
  min(540, 1200 − used) s; a phase is not started if that value is below 5 s or if the invocation has less than
  10 minutes left.
- A phase that is skipped, killed or fails operationally, and every item that depends on it, is NOT-DETERMINED
  (operational). Such an outcome is never evidence against any claim.

## P5. Items, compared files and rules

Line endings: the committed snapshot stores these files with LF line endings, while Python's `csv.writer` writes CRLF
(register B6D-26). Every comparison below is made after replacing each `\r\n` by `\n` in the regenerated file. Raw
(unnormalized) byte equality and the raw SHA-256 are recorded for information only.

CSV comparison = parse both files with Python's `csv.reader`; same number of rows, same row order, same number of
cells per row, and each compared cell string-identical. No numeric tolerance is used anywhere.

| Item | File | Fields excluded from string identity |
|---|---|---|
| I1 (V4, fresh gate) | `gate.csv` | none |
| I2 | `control.csv` | none |
| I3 | `pilot.csv` | timing fields `utc`, `t_p_s`, `T_proj_s` |
| I4 (V3, fresh solver re-execution) | `ladder.csv` | `wall_s` only |
| I5 | `verdict.csv` | none |
| I6 | `drift.csv` | none |
| I7 | `summary.txt` | none; every line identical. No line of the committed `summary.txt` carries a wall-clock time, so no line is exempt. |
| I8 (binding draft-cited results) | derived from regenerated `verdict.csv`, `drift.csv`, `summary.txt` | none |
| I9 (information only, no verdict) | `timing.csv` | all; job set and exit/killed columns listed for information |

I8 consists of: the three Q1 rows of `verdict.csv` (X1, X2, X3: verdict and printed maximum), the three Q1 lines of
`summary.txt` (verdict, maximum, location, margin, cell counts), the two X3 `EXCEEDED` Q1-cell rows (G_h16 R0=24 value
1.9263, G_ref R0=24 value 1.9015), all 36 `Q3-cell` statuses and values, the three Q3 verdict rows, and the 12 binding
drift statuses (`drift.csv` rows with `in_verdict` = 1) plus the Q2 verdict row. Every one must be string-identical to
the committed file.

Additional gate requirement for I1: the regenerated `gate.csv` must itself be PASS (its SUMMARY row). Because the GA rows
compare fresh raw solver output with `data/lab/b6d/stage2/ladder.csv` and the GB rows compare fresh `bc=two` single0
output with fresh `bc=origin` single0 output, an identical PASS receipt regenerated from fresh raw output is the fresh
gate comparison that the cross-provider verification left NOT_CHECKED.

Information only (no verdict use): where a numeric field is not string-identical, the largest relative difference is
logged; SHA-256 of each regenerated file (raw and LF-normalized) against the first 9 lines of the committed manifest.

## P6. Verdict categories (one per item I1–I8)

- **REPRODUCED-BYTE-IDENTICAL**: the LF-normalized regenerated file is byte-identical to the committed file (I1–I7);
  for I8, every listed binding string is identical.
- **REPRODUCED-WITHIN-TOLERANCE**: not byte-identical, but every compared field (all fields except the exclusions of P5)
  is string-identical and the row/column structure is identical. The only "tolerance" is the exclusion of the named
  timing fields.
- **NOT-REPRODUCED**: the file exists after a phase that completed without operational failure, and some compared field,
  row count, row order or line differs. For I8, any binding string differs. If any I8 string differs, I8 is
  NOT-REPRODUCED regardless of other items.
- **NOT-DETERMINED (operational)**: the producing phase or a phase it depends on was skipped, timed out, exceeded a cap,
  failed to build, or exited non-zero for an operational reason, or the file is missing.

Mapping for the report: V4 (fresh gate comparison) ← I1. V3 (fresh solver re-execution) ← I4 together with I8.
Gap G4 of technical report §10.4 ← I1–I8 together (closed only if all eight are REPRODUCED-*).

## P7. What this audit cannot establish (fixed in advance)

Determinism and reproducibility of a committed pipeline on one host and toolchain only. Not: solver accuracy, the
algebraic error of the converged solves (B6D-20), any continuum or joint-limit behaviour (B6D-30/31 stay UNDECIDED),
selection of an exterior condition (B6D-19), validation of the X3 bound or the force law, or any register promotion.
