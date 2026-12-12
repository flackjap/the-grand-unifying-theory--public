# B6d stage 2c: report (size-bounded)

**Pre-registration:** [`PREREG_STAGE2C.md`](PREREG_STAGE2C.md), SHA-256 `bcbb283f…d770` in [`PREREG_STAGE2C.sha256.txt`](PREREG_STAGE2C.sha256.txt), written at 2026-12-12T07:29:18Z. The first build started at 07:31:17Z and the first solve at 07:31:21Z (`data/lab/b6d/stage2c/timing.csv`, phase `repro`). **Driver:** `sim/lab/b6d/stage2c/run_stage2c.py`. **Data:** `data/lab/b6d/stage2c/`. **Reproduction:** `sim/lab/b6d/stage2c/README.md`.
**Labels:** [EST] established, [MA] model assumption, [DER] derivation, [CC] conditional construction, [NUM] numerical observation (with command), [HYP] hypothesis, [OQ] open question.
**Scope (N3), applies to every statement below unless it says otherwise:** the in-phase S1+S1 constrained adiabatic superposition of M-FLS with only σ relaxed (not a stationary two-body solution, not gravitational dynamics), on the axisymmetric finite-difference grids named here, with the red-black SOR σ solver of `sim/lab/b6d/stage2b/e7_two_body_b6d_bc2.cpp` (unmodified), the analytic two-monopole exterior tail in $F_{\rm corr}$, and the two **computational** exterior conditions for σ: origin-centred ("or") and two-centre ("tc") Robin (B6D-19). Neither condition is treated as correct. Nothing here concerns gravity, a continuum force law, other configurations or model classes, or the foundational Dynamic-Space Hypothesis.

**Revision r1** (response to review B6D2C-R0, findings F1–F6; see §13). Changes: the manifest check now also tests LF→CRLF, which retracts the r0 conclusion "not a line-ending effect" (§2). 32 r0 solves were re-executed inside the remaining pre-registered budget, and their per-solve final-checkpoint rows are now committed (`ck_rows.csv`, `rerun_check.csv`; deviations D5–D7). `analyze` now runs on a clean tree. `control.csv` records both true values. Text slips are corrected and the repository checks were re-run unpiped.

Command keys used below: **[A]** `python3 -I sim/lab/b6d/stage2c/run_stage2c.py analyze`. In r0 it read the raw logs produced by the `repro`, `pilot`, `tol` and `ladder` phases. In r1, on a tree without those logs, it reads the committed `tolerance.csv` and `ladder.csv` and recomputes the rest. **[R]** the `repro` and `repro-summary` phases. **[M]** the `manifest` phase (r1 version). **[P]** the `pilot` phase. **[RR]** the r1 phases `rerun <name>` (for `tol_G_ref`, `S150_H25`, `S100_H20`, `S125_H25`, `S125_H20`, `tol_G_h16`, in that order), then `ckrows` and `rerun-check`.

## 1. Verdict table

| Item | Verdict | Value / threshold | Data rows |
|---|---|---|---|
| Reproduction R-tc (4 cells, 16 solves) | **PASS** | 32/32 rows IDENTICAL as strings (42 CK fields, `wall_s` excluded) | `repro.csv` rows `two,*` |
| Reproduction R-or (2 cells, 8 solves) | **PASS** | 16/16 rows IDENTICAL vs `data/lab/b6d/stage2/ladder.csv` | `repro.csv` rows `origin,*` |
| Manifest comparison (read-only, r1) | **9/9 files match** the stage-2b manifest once line endings are accounted for. The 7 CSVs match **only** after LF→CRLF; `summary.txt` and `posthoc.txt` match raw | raw match 2/9; CRLF→LF match 2/9; LF→CRLF match 7/9 | `manifest_check.csv` |
| Tolerance proxy ($10^{-11}\to10^{-13}$) | $\max\lvert\Delta X_3\rvert=1.70\times10^{-6}$ pp, **below** the 0.0015 pp G_ref excess | all 16 tight solves converged | `tolerance.csv` |
| Discriminating control C1–C4 | **PASS** (4/4 expected categories) | — | `control.csv` |
| r1 re-execution of 32 r0 solves vs committed r0 strings | **PASS**: 64/64 fields IDENTICAL; S125_H20 and the G_h16 tolerance cells NOT-RUN (operational, r1 budget gate) | string equality | `rerun_check.csv`, `ck_rows.csv` |
| **X3 limit (R0=24)** | **NOT-EXTRAPOLABLE**, for an **operational** reason: 3 of 9 ladder grids NOT-RUN (budget) | bound 1.9% | `extrapolation.csv`, `ladder.csv`, `timing.csv` |
| **BC comparison** | **BC-NOT-DETERMINED** (operational, same reason) | — | `extrapolation.csv` |
| Re-scoring control (origin F1 value) | **PASS** | origin $\lvert X_1-1\rvert$ = 2.0065% = registered value | `rescore.csv` `origin,a3,G_r52,36` |
| (a1) under tc | PASS (origin: PASS) | $F_{\rm corr}<0$, $D_1<0$, 18 cells | `rescore.csv` `two,a1,*` |
| (a2) under tc | PASS (origin: PASS) | spread 0.0384 / 0.0314 / 0.0298% at $R_0$=24/30/36, ≤ 2% | `two,a2r,set,*` |
| (a3) under tc | **PASS** (origin: FAIL), **changed** | worst cell G_r80 $R_0$=24 +0.4340%; h-Richardson +0.4508 / −0.2725 / −0.1710% (p = 0.73 / 0.37 / 0.32); ≤ 2% | `two,a3,*`, `two,a3R,*` |
| test (a) = a1∧a2∧a3 under tc | **PASS** (origin: FAIL), **changed** | — | `VERDICT,a` |
| (b) under tc | **PASS** (origin: FAIL), **changed** | worst G_r80 $R_0$=24 +0.4581%, ≤ 2% | `two,b,*` |
| (c) under tc | **PASS** (origin: FAIL), **changed** | worst G_r52 $R_0$=24 +1.9312%; $T(R_0)$ = 2% at all $R_0$ | `two,c,*`, `two,T(R0),*` |
| (c) strict 2% under tc | PASS (origin: FAIL), changed | same | `two,c2,*` |
| **F1 cell** (a3 at G_r52, $R_0$=36) under tc | **PASS** (origin: FAIL), **changed** | $X_1-1=-0.2402\%$, threshold 2% | `two,a3,G_r52,36` |

Compute used: 1366.4 s of the 1500 s budget (`timing.csv`, rows `__command__`). r0 used 1256.8 s and the r1 re-execution used 109.6 s (phases `rerun_*`). The largest single command was 344.4 s (`tol`, r0), below the 540 s cap. There were at most 4 concurrent solves and no background batches.

## 2. Reproduction and manifest

- **[NUM]** [R] The rebuilt, unmodified stage-2b solver reproduces, as strings in every CK field except `wall_s`, at both checkpoints, the committed stage-2b rows of the cells (G_ref, 24), (G_h16, 24), (G_r80, 24) and (G_r52, 36) under `bc=two`, and the stage-2a rows of (G_ref, 24) and (G_h16, 24) under `bc=origin`. That is 48/48 comparison rows. By the pre-registered reuse rule (§5), the committed stage-2b solves are used for the re-scoring. Scope: this compiler (Apple clang via `g++`), these flags, this machine.
- **[NUM]** [M] None of the 9 stage-2b data files contains CRLF, so the raw and CRLF→LF digests coincide. For `summary.txt` and `posthoc.txt` the raw digest equals the digest in `data/lab/b6d/stage2b/SHA256SUMS.txt`. For the 7 CSVs (`gate.csv`, `control.csv`, `pilot.csv`, `ladder.csv`, `verdict.csv`, `drift.csv`, `timing.csv`), the raw digest does not match. The digest of the LF→CRLF-converted bytes does match, for all 7 (`manifest_check.csv`, column `crlf_match`).
- **[DER]** (premises: the [NUM] item above; `sim/lab/b6d/stage2b/run_stage2b.py` writes these CSVs with `csv.writer(f)` and no `lineterminator` argument, at lines 62, 182, 208, 252, 299, 480 and 482, and Python's `csv` writer then terminates rows with `\r\n`; it writes the two `.txt` files with `\n`): the stage-2b manifest was computed over the files as written, with CRLF in the CSVs. The copies in this repository snapshot have LF. The mismatch is therefore **entirely a line-ending effect**: the CSV contents are byte-identical to the manifested ones up to the row terminator. **Retraction:** r0 stated that the mismatch was "not a line-ending effect". That was wrong, because r0 tested only CRLF→LF, which is the identity on LF-only files (review finding F1). Where the conversion to LF happened (checkout, sanitisation or integration) is not determined here. The manifest is not edited (owner matter). The reuse decision rests on the content comparison in `repro.csv`, which is unaffected.

## 3. Tolerance control (algebraic-error proxy)

- **[NUM]** [A] Re-solving the $R_0=24$ cells of G_ref and G_h16 at tol $10^{-13}$ (all 16 solves converged, ≤ 61,584 iterations) changes $X_1$ by ≤ $1.05\times10^{-5}$ pp, $X_2$ by ≤ $5.8\times10^{-7}$ pp and $X_3$ by ≤ $1.70\times10^{-6}$ pp under both conditions (`tolerance.csv`).
- **[NUM]** [A] $\lvert\Delta X_3\rvert$ is about 900× smaller than the 0.0015 pp by which G_ref (tc, $R_0$=24) exceeds 1.9% ($X_3-1$ = +1.9015065% at $10^{-11}$ and +1.9015062% at $10^{-13}$; `tolerance.csv` values 1.0190150645 and 1.0190150622).
- **[NUM]** [RR] r1 re-executed the eight G_ref $10^{-13}$ solves. Their committed final-checkpoint rows (`ck_rows.csv`), combined with the committed stage-2a/2b $10^{-11}$ rows, reproduce every G_ref field of `tolerance.csv` (convergence flags, iterations, $X_3$ at both tolerances, $\Delta X_{1,2,3}$) as identical strings under both conditions (`rerun_check.csv`). The G_h16 $10^{-13}$ solves were not re-executed. The r1 budget gate projected 395.4 s against 133.6 s remaining (NOT-RUN, operational), so those rows remain backed only by the r0 run.
- **Label:** this is a **proxy**, i.e. the change between two stopping tolerances. It is not a rigorous bound on the algebraic error, because SOR stagnation or slow modes could hide a larger error. Within that caveat, the G_ref excess of stage 2b is not an artefact of the $10^{-11}$ stopping rule.

## 4. Joint (L,h) ladder at R0 = 24

Values of $100(X_3-1)$ in %, converged cells only (`ladder.csv`, [A]):

| s ($L_\rho$, $L_z$) | h=0.25 tc / or | h=0.20 tc / or | h=0.16 tc / or |
|---|---|---|---|
| 1 (64, 80) | +1.9015 / +1.5175 | +1.9174 / +1.5340 | +1.9263 / +1.5433 |
| 1.25 (80, 100) | +1.8814 / +1.7221 | +1.9012 / +1.7420 | NOT-RUN (operational) |
| 1.5 (96, 120) | +1.8703 / +1.7929 | NOT-RUN (operational) | NOT-RUN (operational) |

- **[NUM]** [P] The pilot (S150_H16, tc, $R=25$) took $t_p$ = 237.8 s alone, about 4× the per-solve time implied by stage 2b on the same grid class. The machine load average was 10–14 on 8 cores at the start. The pre-registered projection was 2529.7 s against the 988 s remaining, which gives **PARTIAL-GO**. In the pre-registered order, the tolerance control and S100_H20, S125_H25, S125_H20, S150_H25 ran. S125_H16, S150_H20 and S150_H16 were skipped by the budget rule ($t_{\rm used}+\tau_{\rm next}>1500$ s). Their cells are **NOT-RUN (operational)**.
- **Verdict:** both conditions are **NOT-EXTRAPOLABLE**, because 3 of 9 cells are missing (§7 item 4). So the X3 limit verdict is **NOT-EXTRAPOLABLE** and the BC comparison is **BC-NOT-DETERMINED**. **This is an operational shortfall, not a scientific result.** It says nothing about whether a limit exists. The fallback value is not reported because the 9-cell set is incomplete.
- **[NUM] [A] descriptive, no verdict.** At fixed $h$, the tc−or difference of $100X_3$ shrinks with box size: at h=0.25, +0.3841 → +0.1593 → +0.0774 pp for s = 1 → 1.25 → 1.5; at h=0.20, +0.3835 → +0.1591 pp (s = 1 → 1.25). In the tested range it is almost independent of $h$ (≤ 0.0011 pp change between h=0.25 and 0.16 at s=1).
- **[NUM] [A] descriptive.** Under tc, $X_3-1$ **decreases** with s (h=0.25: 1.9015 → 1.8814 → 1.8703%) and **increases** with refinement (s=1: 1.9015 → 1.9174 → 1.9263%; s=1.25: 1.8814 → 1.9012%). Under or, it increases in both directions. The two trends partly cancel for tc near the 1.9% line. Among the run tc cells, the values range from 1.8703% to 1.9263%, straddling the bound.
- **[HYP]** (from the descriptive trend only, not tested by a pre-registered rule): the boundary dependence of $X_3$ at $R_0=24$ is mainly a finite-box effect that decays roughly like a power of $1/L$ (the ratios 0.415 and 0.486 per step in s are consistent with an order of about 3.5–4 in $1/s$). The available cells do not bracket a common limit. The h-refinement raises both conditions by ≈ +0.025 pp from h=0.25 to 0.16 at s=1, and the s-trends go in opposite directions (tc down, or up). Whether the limit is inside or outside 1.9% remains **open**.
- **[NUM]** [RR] r1 re-executed the full S150_H25, S100_H20 and S125_H25 cells under both conditions (24 solves). Every `ladder.csv` field of those six grid/condition rows (conv, iters_max, $X_1$, $X_2$, $X_3$, $F_{\rm corr}$, $D_1$, $F_N$) is reproduced as an identical string (`rerun_check.csv`), and the per-solve final-checkpoint rows are in `ck_rows.csv`. The S125_H20 cells were not re-executed (budget gate: projection 223.6 s against 133.6 s remaining), so their `ladder.csv` rows remain backed only by the r0 run.
- **[OQ]** Running the 3 missing grids (S125_H16, S150_H20, S150_H16) would let the frozen §7 rule return a verdict without any change to it. At the r0 pilot speed the projection was 1491 s. The r1 re-executions ran 2.5–2.7× faster than the same r0 commands (`timing.csv`: S150_H25 43.5 s vs 107.3 s, S100_H20 25.1 s vs 62.2 s, S125_H25 26.0 s vs 70.5 s), which is consistent with the r0 machine load. That run needs a new pre-registered budget, because the stage-2c budget (1500 s) is nearly spent (1366.4 s).

## 5. Discriminating control

- **[NUM]** [A] On synthetic ladders $x=x^\infty+0.005h^2+0.001s^{-2}$ the frozen §7 machinery recovers $x^\infty$ to $10^{-6}$ and returns the expected categories: C1 (1.0200 vs 1.0170) UNDECIDED and **BC-INCONSISTENT-LIMIT**; C2 BOUND-FAILS-IN-LIMIT and BC-CONSISTENT; C3 BOUND-HOLDS-IN-LIMIT and BC-CONSISTENT; C4 (non-monotone in s) NOT-EXTRAPOLABLE (`control.csv`). The machinery can therefore return failing and inconsistent verdicts. $U$ = 0.0572 pp in C1–C3. Scope: synthetic power-law ladders only. It does not test model misspecification beyond C4.

## 6. Re-scoring of the B6c tests under the two-centre condition

- **[NUM]** [A] Re-run on the stage-2a origin data, the verbatim test code reproduces the registered stage-2 secondary (six-grid) outcomes: (a1) PASS, (a2) PASS, (a3) FAIL, (a) FAIL, (b) FAIL, (c) FAIL, F1 = 2.0065% FAIL (`data/lab/b6d/stage2/verdict.csv`, rows `secondary,full-set`, and the `F1` row). The re-scoring is therefore certified.
- **[NUM]** [A] On the committed stage-2b two-centre data (all 72 solves converged), every test **passes** on the six-grid set at $R_0\in\{24,30,36\}$: (a1), (a2), (a3), (a), (b), (c) (with $T(R_0)$ = 2% at all three $R_0$, since $2s(R_0)\le0.11\%$) and strict-2% (c). Compared with the origin condition, (a3), (a), (b), (c) and F1 **change verdict** from FAIL to PASS.
- **[NUM]** [A] F1 cell (G_r52, $R_0=36$): $X_1-1$ = +2.0065% (or) → **−0.2402%** (tc).
- **[NUM]** [A] The smallest margin under tc is test (c) at G_r52, $R_0=24$: $X_3-1$ = +1.9312% against 2%, a margin of 0.069 pp. The h-Richardson orders in (a3) are low (p = 0.32–0.73), so the Richardson values are poorly constrained. They still pass by > 1.5 pp.
- **[DER]** (premises: the two [NUM] items above, the frozen B6c definitions, and the stage-2b result that both exterior conditions are computational with neither preferred, B6D-19): the registered failure of test (a)/F1 (B6D-05) and the six-grid (b)/(c) failures depend on the exterior condition. They are present under the origin-centred condition and absent under the two-centre condition, on the same grids and solver. So the B6D-05 failure cannot be stated as condition-independent. Nor can the tc passes be stated as the "true" outcome. Which condition is closer to the infinite-domain value is decided neither here nor by §4, which is incomplete. The descriptive §4 trend, where the tc−or gap at $R_0=24$ shrinks with L, is consistent with boundary sensitivity being a finite-box effect. It was measured only at $R_0=24$ and not at the F1 cell.

## 7. Negative results and operational shortfalls

- **Operational (not scientific):** the joint-limit question is unanswered. 3 of 9 pre-registered grids were NOT-RUN under the budget rule, because the measured solve speed was ~4× slower than in stage 2b. Both limit verdicts are NOT-EXTRAPOLABLE / BC-NOT-DETERMINED for that reason only.
- **[NUM] [M] (bookkeeping, r1 correction):** the stage-2b manifest does not verify on the raw bytes for 7 of 9 data files. The cause is a line-ending difference: all 7 verify after LF→CRLF (§2). The r0 statement that it was "not a line-ending effect" is retracted.
- **[NUM] [RR] negative (record-keeping, r0):** r0 did not commit the per-solve final-checkpoint rows that PREREG_STAGE2C §10 asks for (D5). r1 recovers them for 32 of the 73 new r0 solves. Still without committed per-solve rows: the pilot solve, the 24 reproduction solves (their fields were string-compared in `repro.csv`, and all are identical to committed stage-2a/2b rows), the 8 G_h16 tolerance solves and the 8 S125_H20 ladder solves.
- **[NUM] [A] negative for the B6D-05 failure as a general statement:** under the two-centre condition the F1 cell passes by a wide margin (−0.24% vs 2%).
- **[NUM]** [R][P][A][RR] None of the 73 new r0 solves (24 reproduction, 1 pilot, 16 tolerance, 32 ladder) and none of the 32 r1 re-executions failed or was killed (`timing.csv`, no `killed=True` rows). Every run cell is converged (`ladder.csv`, `tolerance.csv`). The 72 reused stage-2b solves are all converged (`rescore.csv`).

## 8. Deviations from the pre-registration

- **D0 (procedure, before any build or solve).** The hash file was first written at 07:29:13Z. A one-line correction of the §9 control parameters ($a,b$ from 0.02/0.003 to 0.005/0.001, with $u_{\rm alg}=0$ stated) was made, and the file was re-hashed at 07:29:18Z. No binary existed and no solve had run (first build 07:31:17Z). The committed hash is the second one. The correction was made because the first parameters would have made C1 come out BC-CONSISTENT through a large $U$, i.e. the control would not have been discriminating. It was made before any data existed.
- **D1 (driver bug, no data effect).** The `repro` summary row expected 26/14 comparison rows instead of 32/16 (16 tc and 8 origin solves × 2 checkpoints) and printed FAIL, although every row was IDENTICAL. Without any new solve, the summary row was recomputed from the unchanged comparison rows by the added `repro-summary` phase. The comparison rule (all rows IDENTICAL) is unchanged.
- **D2 (driver bug, no data effect).** `analyze` first stopped with a KeyError (wrong indexing of the origin re-score result) before writing any verdict. The indexing was fixed. No rule changed.
- **D3 (ordering vs task wording).** The task asks that "a timed pilot is run first". The pre-registration (§4, §5) put the reproduction command before the pilot, so that the s=1 ladder points could be reused. The pilot was the first solve on a new grid, but not the first solve overall.
- **D4 (record, resolved in r1).** In r0 the exit status of `make replay-check` was not captured, because the output was piped through `tail`. In r1 it was re-run unpiped and exited 0 (§10).
- **D5 (output schema, found in review, finding F2).** PREREG_STAGE2C §10 specifies `ladder.csv` as "final-checkpoint rows of all new solves". r0 committed only grid-level aggregates in `ladder.csv` (18 rows) and `tolerance.csv`. The raw logs were left in `$LAB_SCRATCH/b6d2c/raw` and are no longer available. `ladder.csv` keeps its r0 aggregate form, so its bytes remain those the r0 verdicts were computed from. The per-solve rows that §10 asks for are supplied in the new file `ck_rows.csv`, as far as the budget allowed (D6). No verdict rule or threshold changed.
- **D6 (r1 re-execution, not pre-registered).** To recover per-solve rows, r1 re-executed unchanged r0 jobs (same solver source and SHA-256, flags, arguments and tolerances) in the order `tol_G_ref`, `S150_H25`, `S100_H20`, `S125_H25`, `S125_H20`, `tol_G_h16`. The pre-registered budget gated each command. The projection was 1.3 × ⌈8/4⌉ × the largest r0 wall time of the same jobs. A command ran only if `t_used` + projection ≤ 1500 s, with its cap at min(540 s, 1500 s − `t_used`). The first four ran (32 solves, 109.6 s). The last two were skipped by the gate (NOT-RUN, operational). The total stays at 1366.4 s ≤ 1500 s. The re-execution only checks and records existing results. It adds no ladder cell and changes no verdict input. The three missing ladder grids were **not** run, because the remaining 133.6 s does not cover them under the frozen rule.
- **D7 (driver changes in r1, no rule change).** `manifest` gains LF→CRLF digest and match columns (F1). `control` records both true values in `control.csv` (F5); the verdict logic is unchanged and all four cases still PASS. `analyze` reads the committed `tolerance.csv` and `ladder.csv` when the raw logs are absent (F2). With `B6D2C_OUT` pointing to an empty scratch directory it reproduces the committed `tolerance.csv`, `ladder.csv`, `extrapolation.csv`, `rescore.csv`, `control.csv` and `summary.txt` byte for byte. It added `rerun`, `ckrows` and `rerun-check` phases.

## 9. Proposed register text (text only; the register is not edited)

- **B6C-12 / B6D-16 (qualification):** "Under the two-centre exterior condition, the G_ref $R_0=24$ excess of $X_3$ over 1.9% (0.0015 pp) changes by $<2\times10^{-6}$ pp when the σ tolerance tightens from $10^{-11}$ to $10^{-13}$ (proxy, not a rigorous bound; B6d stage 2c). A joint $(L,h)$ limit at $R_0=24$ was not obtained (3 of 9 grids not run, operational). The in-limit status of the bound is **undetermined**. On the run cells, tc values span 1.870–1.926%, straddling 1.9%. The tc−or gap at fixed h shrinks from 0.384 to 0.077 pp as the box grows by 1.5× (descriptive)."
- **B6D-05 / B6C-02 (note):** "Re-scored under the two-centre exterior condition on the stage-2b data, B6c tests (a1)–(a3), (b), (c) and the F1 cell all pass on the six-grid retest set (F1: −0.24% vs 2%). Under the origin-centred condition they fail as registered. The test-(a)/F1 failure therefore depends on the computational exterior condition. Neither condition is selected as correct (B6d stage 2c)."
- **B6D-11 (partial update):** "Tolerance proxy at the $R_0=24$ cells of G_ref and G_h16: $\lvert\Delta X_{1,2,3}\rvert\le1.1\times10^{-5}$ pp. The algebraic error remains formally unbounded."
- **B6D-20 (status):** "Stage 2c: limit verdict NOT-EXTRAPOLABLE (operational). Remaining: S125_H16, S150_H20, S150_H16 under both conditions."

## 10. Repository checks

r1, on the final data tree, both commands unpiped (output kept in `$LAB_SCRATCH`):
- `make verify`: exit 0, `SUMMARY: 30 passed, 0 failed`.
- `make replay-check`: exit 0. `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`; `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed`. The deliberate negative-control run gave `REPLAY REGRESSION CHECKS: 81 passed, 1 failed`, then `[PASS] --self-test-fail exited with status 1 on single-field boundary corruption (1/82 failed) as required.`
- The gitignored binaries built by `make` (`sim/verify_regressions`, `sim/replay_f1_h1_i1_fixed_tqli`) were deleted afterwards.
- The integrity check of the frozen benchmark manifest was not run inside this invocation. The change touches no file it covers. It is run by the integration runner.

## 11. Model assumptions register — B6d stage 2c (this report; `sim/lab/b6d/stage2b/e7_two_body_b6d_bc2.cpp`, `sim/lab/b6d/stage2c/run_stage2c.py`)

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Two coupled fields $(\sigma,\psi)$ of M-FLS; massless σ with $\sigma(\infty)=1$ | `IMPOSED` (inherited model premise) | B6c PLAN §2; neutrality §4.1 |
| Mathematical model | Static σ equation with ψ fixed to the in-phase constrained adiabatic S1+S1 superposition; only σ relaxed; not a stationary two-body solution | `IMPOSED` (ansatz) | PREREG_STAGE2 §6 |
| Discretization | Axisymmetric FD; $h\in\{0.25,0.20,0.16\}$ (ladder), $\{0.32,0.25,0.16\}$ (re-scoring) | `COMPUTATIONAL` | PREREG_STAGE2C §3 |
| Regulator / cutoff | Finite box $s(64,80)$, $s\in\{1,1.25,1.5\}$ (ladder); $L_\rho\in\{52,64,80\}$, $L_z\in\{60,80\}$ (re-scoring); analytic two-monopole tail in $F_{\rm corr}$ | `COMPUTATIONAL` | as above |
| Boundary conditions | Origin-centred and two-centre Robin conditions for σ; neither preferred | `COMPUTATIONAL` | B6D-19; PREREG_STAGE2B §2 |
| Other numerical choices | Red-black SOR; stopping max-update $<10^{-11}$ (tolerance proxy at $10^{-13}$); algebraic error not rigorously bounded; power-law extrapolation model and linear uncertainty sum pre-registered | `COMPUTATIONAL` | PREREG_STAGE2C §6–7 |
| Excitation ladder X0–X5 | X0: superposed spherical S1 profiles, axisymmetric · X1: S1 existence ESTABLISHED under ansatz (neutrality §4.1) · X2: NOT ESTABLISHED (ψ not relaxed) · X3–X5: NOT ESTABLISHED here | mixed | neutrality §4.1 |
| Geometric facets | dimensionality 3 (axisymmetric) · topology trivial · background flat · effective metric not addressed | `IMPOSED` | — |
| Result type | Numerical sensitivity and convergence control of a conditional construction (B6C-12, B6c tests) | | |
| Scope sentence (N3) | "These results hold for the constrained adiabatic in-phase S1+S1 configuration of M-FLS with only σ relaxed, on the listed grids, with this SOR solver and these two computational exterior conditions." | | |

## 12. Open questions

- **[OQ]** The joint $(L,h)$ limit of $X_3$ at $R_0=24$ under each condition, and whether the two limits coincide. This needs the 3 missing grids under the frozen §7 rule.
- **[OQ]** Whether the tc−or gap also shrinks with L at the F1 cell ($R_0=36$, $L_\rho=52$ family). It was not measured.
- **[OQ]** Where the CRLF→LF conversion of the stage-2b CSVs happened. Whether the stage-2b manifest should be re-issued over the LF bytes, or annotated, is an owner matter. The cause of the mismatch itself is identified (§2).
- **[OQ]** A rigorous algebraic-error bound (residual-based), as opposed to the tolerance proxy.

## 13. Revision r1: response to review B6D2C-R0

| Finding | Severity | Disposition in r1 |
|---|---|---|
| F1: the "not a line-ending effect" conclusion is false | major | **Accepted and fixed.** `manifest` now tests LF→CRLF. 7/7 CSVs match after LF→CRLF (`manifest_check.csv`). The conclusion is retracted (§1, §2, §7, §12), and the cause (the `csv.writer` default terminator in `run_stage2b.py`) is recorded as a [DER] with its premises. The stage-2b manifest is not edited. |
| F2: §10 schema deviation; `analyze` crashes on a clean tree | major | **Accepted.** The deviation is recorded as D5. Per-solve final-checkpoint rows are committed for the 32 r0 solves that could be re-executed inside the remaining pre-registered budget (D6, `ck_rows.csv`). They reproduce the committed r0 aggregates as identical strings (64/64 fields, `rerun_check.csv`). `analyze` now runs on a clean tree and reproduces all committed outputs (D7). Not recovered: per-solve rows for the pilot, the G_h16 tolerance solves and S125_H20 (budget gate, operational). |
| F3: replay-check exit status and baseline line missing | minor | **Fixed.** Re-run unpiped, exit 0, `82 passed, 0 failed` recorded (§10). |
| F4: "8 tight solves" and the +1.90150% rounding | minor | **Fixed** (§1: 16 solves; §3: +1.9015065% / +1.9015062%). |
| F5: blank `xinf_or_true` column | minor | **Fixed.** Both true values are recorded; the verdicts are unchanged (`control.csv`). |
| F6: missing command keys; self-reported freeze times | suggestion | Command keys added to every [NUM] item in §3, §4, §6 and §7. The timestamps of the pre-registration freeze (07:29:13Z/07:29:18Z) are self-reported. A gitless snapshot cannot verify them beyond the hash and the ordering of the solve timestamps in `timing.csv` (first solve 07:31:21Z). This limitation is acknowledged, not resolved. |

The r1 changes leave every pre-registered verdict unchanged: NOT-EXTRAPOLABLE and BC-NOT-DETERMINED (operational), and the re-scoring outcomes of §6.

## References

No external literature is cited. All comparisons are with repository records: `research/track-b/B6c-two-body-force-convergence/PLAN.md` §5 and A1, `PREREG_STAGE2.md` §6, `PREREG_STAGE2B.md`, `REPORT_STAGE2.md` §6, `REPORT_STAGE2B.md`, `data/lab/b6d/stage2/{ladder,verdict}.csv`, `data/lab/b6d/stage2b/{ladder.csv,SHA256SUMS.txt}`.
