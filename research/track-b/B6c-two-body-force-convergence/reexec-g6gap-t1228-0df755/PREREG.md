# PREREG — B6c small-box reproduction gap (task t1228-0df755)

**Written:** 2026-12-28, before any build or sweep of this task. Its SHA-256 and the UTC time of hashing are recorded in `PREREG.sha256.txt`. The driver refuses to run if this file's hash differs from the recorded one.
**Role:** research author (claude). Same-provider review only.

## P0. Question (restated from `.lab/TASK.json`)

On this host and toolchain, do the committed B6c raw outputs of the grids G_r40 (40/80/0.25), G_r52 (52/80/0.25) and G_z60 (64/60/0.25), which were never re-run, reproduce when the committed, unmodified B6c code is re-executed? When all seven grids are regenerated and none of the committed raw stdout files is used as input, does `sim/lab/b6c/analyze.py` reproduce the committed `force_table.csv`, `verdict.csv` and `convergence_h.csv`? In particular, does it reproduce the B6C-12 failure-clause values: test (c) at R0=36 of −3.72% (G_r52) and −2.39% (G_z60), test (b) at R0=36 of +2.504% (G_r52), and the (a3) maximum of 1.993% (G_r52, R0=36)?

**Success:** each governing item gets a mechanical verdict of REPRODUCED-BYTE-IDENTICAL or REPRODUCED-WITHIN-TOLERANCE, all controls behave as listed in P6, and the four failure-clause values are string-identical at full printed precision.
**Failure / not closed:** any governing item is NOT-REPRODUCED or NOT-DETERMINED, or a control misbehaves. In that case every verdict becomes NOT-DETERMINED and the gap stays open. That outcome is reported as it stands.

## P1. Inputs (read-only, by path, unmodified)

- `sim/lab/b6c/e7_two_body_param.cpp`: expected SHA-256 `cc94f4578372706b1a5c175c1dc47dba076a242f6ac0bc3d4dbed08d3a30a868`.
- `sim/lab/b6c/analyze.py`: expected SHA-256 `aa2e95b9e10cebbca2443c62124b3b37d9cdbb2dda9d2663ef55190e40a478fc`.

Both values are taken from `data/lab/b6c/raw/hashes.txt`. The driver checks them before the build. On a mismatch, nothing is run and every item is NOT-DETERMINED.

## P2. Isolation

- The binary is built in `$LAB_SCRATCH/g6gap/build/` with `g++ -O3 -std=c++17 -Wall sim/lab/b6c/e7_two_body_param.cpp -o <scratch>/build/e7_two_body_param`. This is the B6c C1 command with only the output path changed.
- Sweeps run with cwd = `$LAB_SCRATCH/g6gap`. Their stdout goes to `$LAB_SCRATCH/g6gap/raw/<ID>.txt`.
- analyze.py runs in a fresh scratch working copy `$LAB_SCRATCH/g6gap/wc_FT/` containing `sim/lab/b6c/` and `data/lab/b6c/`. This task's own subdirectories are excluded from the copy.
  - In that copy, all analyze outputs (`configs.csv`, `force_table.csv`, `convergence_h.csv`, `verdict.csv`, `timing.csv`, `posthoc_box_extrapolation.csv`) are deleted.
  - All seven committed `raw/G_*.txt` stdout files are deleted and replaced by the regenerated ones.
  - The committed `.time.txt` / `.start.txt` / `.watchdog.txt` files stay in place. They feed only `timing.csv`, which is excluded.
  - Command: `python3 -I sim/lab/b6c/analyze.py`, with cwd = the copy.
- No build product or regenerated file is written into the tree.

## P3. Items, commands, binding fields

The C2b commands of B6c REPORT §10. RLIST = `18,19,20,21,22,23,24,25,26,28,29,30,31,32,34,35,36,37,38`.

| Order | Item | Class | Command `<bin> sweep …` | Reference |
|---|---|---|---|---|
| 1 | G_r40 | governing | `G_r40 40 80 0.25 RLIST 0` | `data/lab/b6c/raw/G_r40.txt` |
| 2 | G_r52 | governing | `G_r52 52 80 0.25 RLIST 0` | `data/lab/b6c/raw/G_r52.txt` |
| 3 | G_z60 | governing | `G_z60 64 60 0.25 RLIST 0` | `data/lab/b6c/raw/G_z60.txt` |
| 4 | G_h32 | secondary | `G_h32 64 80 0.32 RLIST 1` | `data/lab/b6c/raw/G_h32.txt` |
| 5 | G_r80 | secondary | `G_r80 80 80 0.25 22,23,24,25,26,28,29,30,31,32,34,35,36,37,38,18,19,20,21 0` | `data/lab/b6c/raw/G_r80.txt` |
| 6 | G_ref | secondary | `G_ref 64 80 0.25 RLIST 1` | `data/lab/b6c/raw/G_ref.txt` |
| 7 | G_h16 | secondary | `G_h16 64 80 0.16 RLIST 1` | `data/lab/b6c/raw/G_h16.txt` |
| 8 | FT-ALL | governing | `python3 -I sim/lab/b6c/analyze.py` in the copy (P2) | `data/lab/b6c/{force_table,verdict,convergence_h}.csv` |

**Disclosed note on G_r80.** The task text lists RLIST for all grids. B6c REPORT §10 (C2b: "reordered R list", PLAN A3) and the committed G_r80 raw (row order 22…38, then 18…21) show that G_r80 was run with the reordered list. That list is used here, as it was in G6 (`sim/lab/repro_g6_t1220-930aba/run.py`). Using RLIST would change only the row order, which is a binding difference. The choice is fixed before any run.

**Binding fields (raw items).** Every stdout line. On `ROW` lines, every comma field except the `wall_s` column, which is located by name from the `HEADER` line.
**Excluded.** `wall_s`, and the `.time.txt`, `.start.txt` and `.watchdog.txt` files, which are not regenerated or compared. These are the G6 rules.

**Binding fields (FT-ALL).** Every line and every comma field of all three files `force_table.csv`, `verdict.csv` and `convergence_h.csv`. There are no exclusions, and the whole files are compared (all seven grids).

**Secondary information for FT-ALL (no verdict weight).**
- `configs.csv`: binding except the `wall_s` column.
- `posthoc_box_extrapolation.csv`: byte comparison.
- `timing.csv`: excluded.
- analyze stdout: byte comparison against `data/lab/b6c/analyze_stdout.txt`, recorded as information only, because it prints timing.

No numerical tolerance is used anywhere: comparison is by string identity.

## P4. Verdict rules (mechanical)

- **REPRODUCED-BYTE-IDENTICAL**: the regenerated file(s) are byte-identical to the reference.
- **REPRODUCED-WITHIN-TOLERANCE**: not byte-identical, but the same number of lines, the same number of fields per line, and every binding field string-identical.
- **NOT-REPRODUCED**: any binding field or line differs, or the line or field counts differ.
- **NOT-DETERMINED**: the command was not run, was dropped, timed out, was killed or exited non-zero. For FT-ALL, NOT-DETERMINED also applies if not all seven raws were regenerated; an information-only comparison is still logged in that case. All verdicts also become NOT-DETERMINED if a P6 control misbehaves or the P1 hashes mismatch.

For each raw file, the comparison log lists the number of differing lines and the names of the differing fields.

**Failure-clause table (`failure_clause.csv`).** The table shows the committed value beside the regenerated value for:
- test (c) `D1/Fcorr-1` at (G_r52, 36) and (G_z60, 36);
- test (b) `Fraw/Fmono-1` at (G_r52, 36);
- test (a3) `Fcorr/FN-1` at (G_r52, 36), together with the location of the a3 maximum over all a3 rows.

Each value is taken at full printed precision from `verdict.csv` and from the corresponding `force_table.csv` ratio column (`D1_Q_over_Fcorr`, `Fraw_over_Fmono`, `Fcorr_over_FN`, 10 significant digits), with a per-value string-identity flag. These values are a subset of FT-ALL and add no separate verdict.

## P5. Caps and drop rule

- Per-command cap: 540 s (subprocess timeout; a timeout gives NOT-DETERMINED).
- Total simulation cap: 1500 s, summed sweep wall time.
- Projection: after G_r40, projected(g) = measured(G_r40) × archived(g) / 113.9. Archived real times (`timing.csv`): G_r52 163.5, G_z60 142.9, G_h32 230.0, G_r80 212.0, G_ref 351.6, G_h16 823.0 s.
- Drop rule: a grid is dropped (NOT-DETERMINED) if projected(g) > 540 s, or if the measured sum so far + projected(g) > 1500 s.
- Operational limit of this invocation (60 min in total): G_h16 is also dropped if it would start after 2026-12-28T13:55Z.
- Wall time is a host observation. It is never evidence for or against any verdict.

## P6. Discriminating controls (`controls.py`, on scratch copies, using the same comparator functions)

1. An unaltered copy of the regenerated G_r52 raw → the same verdict as item G_r52, which must be a REPRODUCED-* verdict if G_r52 reproduced.
2. One binding digit changed: the 16th significant digit of `F_raw` on the G_r52 `ROW,two` line with R=36, in a copy of the committed reference → NOT-REPRODUCED expected.
3. Timing-only change: the `wall_s` field of that same line → REPRODUCED-WITHIN-TOLERANCE expected.
4. The committed `data/lab/b6c/raw/G_r52.txt` compared with itself → REPRODUCED-BYTE-IDENTICAL expected.
5. FT comparator: one digit changed in the `value` cell of verdict.csv row `c,G_r52,36` → NOT-REPRODUCED expected.
6. FT comparator: the committed tables compared with themselves → REPRODUCED-BYTE-IDENTICAL expected.

If any control gives an unexpected verdict, the comparator is declared non-discriminating and every verdict of this task becomes NOT-DETERMINED.

## P7. Integrity

`manifest.sh` hashes every file under `data/lab/b6c/` and `sim/lab/b6c/`. It excludes this task's own subdirectories `data/lab/b6c/reexec_g6gap-t1228-0df755/` and `sim/lab/b6c/reexec_g6gap_t1228-0df755/`, which are written during the task. It is run before the build and after the last analysis step. The two manifests must be identical.

## P8. Scope (N3)

Verdicts concern only whether the committed finite outputs of the capped-solver, origin-centred, constrained in-phase adiabatic M-FLS superposition, as implemented in `e7_two_body_param.cpp`, are regenerated on this host and toolchain. They say nothing about solver accuracy, converged solves, other boundary conditions (for example a two-centre exterior BC), continuum or joint box/grid limits, other hosts, gravity, the foundational hypothesis, or any register status. A reproduction does not make B6C-12 physically true. A non-reproduction would not refute the M-FLS model or the hypothesis; it would only undercut the evidential basis of the cited failure clause.

## P9. Amendments

Any change after a sweep starts is made only by a dated amendment file. It may not move a verdict toward "reproduced".
