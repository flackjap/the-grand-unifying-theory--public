# PREREG — B6d stage 2c pre-registered re-execution (task t1220-a8a32f)

Sealed before the first build. Hash in `PREREG.sha256.txt`; the hash time and the first phase start are recorded in `data/lab/b6d/reexec_stage2c-t1220-a8a32f/runs.json`. Any later change is a dated amendment appended at the end, never an in-place edit.

## P1 Question

Does the unchanged stage-2c driver `sim/lab/b6d/stage2c/run_stage2c.py` (with the unmodified stage-2b solver copy `sim/lab/b6d/stage2b/e7_two_body_b6d_bc2.cpp`, SHA-256 checked by the driver), re-executed from source in a scratch working copy in its recorded r0 phase order and skip pattern, regenerate the committed binding outputs in `data/lab/b6d/stage2c/`? This includes the never-re-executed S125_H20 ladder grid and the G_h16 tolerance control. When the regenerated stage-2c outputs are fed to the unchanged stage-2d `analyze --archive` phase (no solves), do they reproduce the committed B6D-30/B6D-31 lines of `data/lab/b6d/stage2d/summary.txt`?

This is a reproduction audit only (one host, one toolchain, one command sequence). It is not a test of solver accuracy, of the joint $(L,h)$ limit, of the X3 bound, or of anything physical.

## P2 Setup

- Working copy: `$LAB_SCRATCH/reexec2c_t1220/wc` with copies of `sim/`, `data/lab/b6d/` (with `stage2c/` emptied) and `research/track-b/B6d-two-body-solver-control/`. Driver environment: `LAB_SCRATCH=<wc>/data/lab/scratch`, `TMPDIR=<wc>/data/lab/scratch/tmp`, `B6D2C_OUT=<wc>/data/lab/b6d/stage2c`, `B6D2D_OUT=$LAB_SCRATCH/reexec2c_t1220/chain_out`. The driver's `COMMITTED` path (`data/lab/b6d/stage2c`, cwd-relative) therefore resolves to the same emptied directory, so no committed stage-2c file is visible to the driver.
- Tool: `sim/lab/b6d/reexec_stage2c_t1220-a8a32f/reexec.py` (standard library). Each phase is one foreground command, wall cap **900 s** (`subprocess.wait(timeout=900)`, killed at cap and recorded). No phase overlaps another (strictly sequential; the tool refuses out-of-order phases).
- Committed files are never written.

## P3 Phase order (sealed) and `B6D2C_LEFT_MIN`

| # | phase | `B6D2C_LEFT_MIN` |
|---|---|---|
| 1 | build | – |
| 2 | manifest | – |
| 3 | repro | – |
| 4 | pilot | – |
| 5 | tol | 46 |
| 6 | ladder S100_H20 | 40 |
| 7 | ladder S125_H25 | 39 |
| 8 | ladder S125_H20 | 38 |
| 9 | ladder S150_H25 | 35 |
| 10 | ladder S125_H16 | 11 |
| 11 | ladder S150_H20 | 11 |
| 12 | ladder S150_H16 | 11 |
| 13 | repro-summary | – |
| 14 | stage-r1 (harness step, D1) | – |
| 15 | ckrows | – |
| 16 | analyze | – |
| 17 | rerun-check (D2) | – |
| 18 | analyze#2 (= `analyze` again, D2) | – |
| 19 | chain: `run_stage2d.py analyze --archive` (no solves) | – |

**Derivation of LEFT_MIN.** r0 started at 07:26:50Z (driver README). The r0 invocation length is not recorded in the files read; a 60-min invocation is assumed (MODEL_ASSUMPTION of this audit). Minutes left at the r0 `__command__` start times in the committed `timing.csv`, floored: tol 07:40:15Z → 46; S100_H20 07:46:04Z → 40; S125_H25 07:47:06Z → 39; S125_H20 07:48:21Z → 38; S150_H25 07:51:02Z → 35. All are ≥ 12, so the driver's left-time branch passes; any skip of these phases would come from the driver's budget branch and is INCOMPLETE (operational).

**Skip pattern.** In r0 the three gated calls (S125_H16, S150_H20, S150_H16) were skipped by the driver's *budget* branch (r0 used 1256.8 s; the projections exceeded the remaining 243.2 s). On a faster host the budget branch alone would not necessarily skip them, and running them would not be the r0 sequence. The r0 skip pattern is therefore reproduced through the driver's own left-time branch by setting `B6D2C_LEFT_MIN=11` (< 12) for the three gated calls. This writes the same `timing.csv` row (`ladder_<g>,__skipped__,<utc>,0.000,skipped,False`) as the budget branch; only the printed SKIP reason (information only) can differ. Disclosed deviation **D0**. The harness records, information only, what the budget branch would have decided on this host (`info_*` keys in `runs.json`).

**Disclosed procedural deviations (decided now, before any run).**
- **D1** The committed `ck_rows.csv` was written in r1 from re-executions of four job groups (tol_G_ref at tol 1e-13; S150_H25, S100_H20, S125_H25 at 1e-11; 32 solves). No `rerun` phase is run here. Instead the harness copies the 32 raw logs of the identically named jobs from this run's raw directory into the driver's `raw_r1` directory, and the unchanged `ckrows` phase is run on it. The argv of each job is identical (`jobname`/`argv` are shared by `cmd_rerun`, `cmd_ladder`, `cmd_tol`, `cmd_repro`).
- **D2** In r1, `rerun-check` ran before `analyze` and compared against the committed r0 `ladder.csv`/`tolerance.csv`. In the working copy those files exist only after `analyze`. Order used: `ckrows`, `analyze`, `rerun-check`, `analyze` again. The second `analyze` is needed because `summary.txt` contains the rerun-check line only if `rerun_check.csv` exists. `analyze` recomputes from raw logs and is deterministic in everything except timing lines. The outputs compared are those after phase 18.
- **D3** The regenerated `timing.csv` has no `rerun_*` rows (r1). Committed `rerun_*` rows are information only.

## P4 Items, binding / excluded / information-only fields

One item per reference file in `data/lab/b6d/stage2c/`, plus the chain item C.

| item | binding | excluded (timing) | information only |
|---|---|---|---|
| tolerance.csv | every cell | – | – |
| ladder.csv | every cell | – | – |
| extrapolation.csv | every cell | – | – |
| control.csv | every cell | – | – |
| rescore.csv | every cell | – | – |
| repro.csv | every cell except the excluded one | SUMMARY row, last column (`wall …s`) | – |
| pilot.csv | header, `pilot`, `pilot_ok`, `iters` | `utc`, `t_p_s`, `T_proj_s`, `used_s`, `decision` (GO/PARTIAL-GO is a function of the wall-time projection; timing-derived) | – |
| ck_rows.csv | every cell except `wall_s` | `wall_s` | – |
| summary.txt | every line after removing excluded lines from both files; line sequences compared as strings | the committed `Mode: clean tree …` line (clean-tree versus raw-log mode; absent by construction in a raw-log run); `Compute used …` lines | – |
| timing.csv | header; for rows whose phase does not start with `rerun_`: the per-phase multiset of `(phase, job, exit, killed)` and the sequence of distinct phases | `start_utc`, `wall_s` | row order within a phase (completion order in `run_jobs` depends on timing); committed `rerun_*` rows (D3) |
| rerun_check.csv | every cell | – | – |
| manifest_check.csv | every cell | – | – |
| C (chain) | the four lines of `data/lab/b6d/stage2d/summary.txt` starting `X3 limit tc:`, `X3 limit or:`, `VERDICT X3 limit:`, `VERDICT BC comparison:`, string equality | – | all other lines of the chain summary |

No numerical tolerance is used anywhere. "Within tolerance" means only that excluded or information-only fields differ.

## P5 Verdict categories (per item)

- **REPRODUCED-BYTE-IDENTICAL**: the regenerated file has the same SHA-256 as the committed one (for C: the four lines are identical and the whole chain summary is byte-identical).
- **REPRODUCED-WITHIN-TOLERANCE**: not byte-identical, but every binding field is string-identical; only excluded or information-only fields differ.
- **NOT-REPRODUCED**: at least one binding field differs, and every phase producing the item completed (exit 0, not killed at the 900 s cap, no driver-killed job, no skip other than the sealed D0 skips).
- **INCOMPLETE**: the item's output is missing, or a phase exceeded the cap, exited non-zero, or the driver killed or skipped (other than D0) a job. INCOMPLETE is operational, not scientific. If a binding difference exists only in rows produced by complete phases, it is still NOT-REPRODUCED.

**Overall verdict:** NOT-REPRODUCED if any item is NOT-REPRODUCED. Otherwise INCOMPLETE if any item is INCOMPLETE. Otherwise REPRODUCED-WITHIN-TOLERANCE if any item is within tolerance. Otherwise REPRODUCED-BYTE-IDENTICAL. Deviations D0–D3 are reported with the verdict.

## P6 Comparison procedure

`compare.py` (written after sealing, implementing exactly P4–P5) writes `cmp_<file>.txt` per reference file, listing every differing cell or line with both values and its classification (B/E/I), `cmp_chain.txt` for C, and `verdicts.csv` with one verdict per item plus the overall verdict.

## P7 Discriminating controls (on scratch copies of the committed references; expected results sealed)

| id | manipulation of a copy | expected |
|---|---|---|
| K0 | none (committed vs. itself, every item, chain summary vs. itself) | every item REPRODUCED-BYTE-IDENTICAL |
| K1 | one digit of `X3` in a `ladder.csv` data row | ladder.csv NOT-REPRODUCED |
| K2 | one row dropped from `tolerance.csv` | tolerance.csv NOT-REPRODUCED |
| K3 | the `VERDICT X3 limit:` line of stage-2c `summary.txt` altered | summary.txt NOT-REPRODUCED |
| K4 | `wall_s` and `start_utc` of one `timing.csv` row altered | timing.csv REPRODUCED-WITHIN-TOLERANCE (must NOT flag) |
| K5 | `t_p_s` of `pilot.csv` altered | pilot.csv REPRODUCED-WITHIN-TOLERANCE (must NOT flag) |
| K6 | two job rows within one `timing.csv` phase swapped | timing.csv REPRODUCED-WITHIN-TOLERANCE |
| K7 | `exit` of one non-rerun `timing.csv` job row altered | timing.csv NOT-REPRODUCED |
| K8 | one digit of `E_tot` in `ck_rows.csv` altered | ck_rows.csv NOT-REPRODUCED |
| K9 | `wall_s` of one `ck_rows.csv` row altered | ck_rows.csv REPRODUCED-WITHIN-TOLERANCE |
| K10 | `VERDICT BC comparison:` line of a copy of the stage-2d summary altered (chain) | C NOT-REPRODUCED |
| K11 | committed `Mode:` line removed and `Compute used` line altered in the stage-2c summary | summary.txt REPRODUCED-WITHIN-TOLERANCE |
| K12 | `runs.json` copy with phase `ladder S125_H20` exit 1 (all files unmodified) | ladder.csv INCOMPLETE |

## P8 Analytic expectation (not a premise)

The driver README states that all solver outputs except `wall_s` are deterministic for this source, compiler and flags. If that holds on this host and toolchain, every item should be at least REPRODUCED-WITHIN-TOLERANCE. A different compiler version, `-O3` floating-point contraction or a different libm could change trailing digits. Any such difference is recorded, not explained away.

## P9 Integrity

`manifest.sh` hashes `data/lab/b6d/stage2c/`, `data/lab/b6d/stage2d/`, `sim/lab/b6d/**` (this task's tool directory excluded) and the B6d `PREREG*` files. It is run before setup (`manifest_before.txt`) and after all phases (`manifest_after.txt`). The two must be identical (`manifest_check.txt`).

## P10 Scope (N3)

Any verdict holds for one committed command sequence, on one host and toolchain (recorded in `toolchain.txt`). It says nothing about solver accuracy, the joint limit, the X3 bound, gravitational dynamics, other hosts or compilers, register or review status, or the foundational hypothesis.
