# REPORT: B6d stage 2c pre-registered re-execution (task t1220-a8a32f, finished in t1220-dcffc0, revision r3)

Revision r3 corrects the r2 record after its cross-provider review, which found F1–F3 (§6a). No solve was re-run. No comparison rule, tolerance, exclusion class or control expectation changed. `verdicts.csv` is byte-identical to r2.

## 1. Governing verdict (stated first)

**NOT-REPRODUCED.** Two things decide it:
- the file `data/lab/b6d/reexec_stage2c-t1220-a8a32f/verdicts.csv`, row `OVERALL`, column `verdict`;
- the single binding difference behind it, in row `pilot.csv`, listed in `cmp_pilot_csv.txt`: field `decision`, committed `PARTIAL-GO`, regenerated `GO`.

This verdict follows from the pre-registered rules, unchanged: PREREG.md P4–P5 together with the governing rule of AMENDMENT-A1.md A1.1, under which `decision` is binding. It is not relabelled. The diagnosis in §4 stands beside it and does not replace it. Under the sealed PREREG.md P4 rule, which excluded `decision`, the overall verdict is REPRODUCED-WITHIN-TOLERANCE (column `verdict_sealed_P4`). It is reported only alongside. [NUMERICAL_OBSERVATION; `sh sim/lab/b6d/reexec_stage2c_t1220-a8a32f/recompare_a2.sh` → `GOVERNING OVERALL VERDICT (verdicts.csv, row OVERALL, column verdict): NOT-REPRODUCED`]

**Scope (N3).** Every statement here concerns one committed command sequence:
- the unchanged stage-2c driver `sim/lab/b6d/stage2c/run_stage2c.py`;
- the unmodified stage-2b solver copy;
- the unchanged stage-2d `analyze --archive`.

It was run on one host and toolchain: macOS arm64, Apple clang 21.0.0, `g++ -O3 -std=c++17`, Python 3.14.8 (`toolchain.txt`). This is a software-reproduction audit. It says nothing about solver accuracy, the $(L,h)$ limit, the X3 bound, the two-body force, gravitational dynamics, other hosts or compilers, or the foundational hypothesis. A timing-gate flip is not a physics finding, for or against anything.

**Seals.**
- `PREREG.md`: `1a4a875e…a727`.
- `AMENDMENT-A1.md`: `325bfba3…35fa`, sealed 2026-12-20T09:45:42Z.
- `AMENDMENT-A2.md`: `a6602b80b3b141e73e02aec9ed7eb18648a1c91bb47f07cd8be82a345171012e`, sealed 2026-12-20T10:04:01Z, before any r2 tool was edited or run.

- `AMENDMENT-A3.md`: `76d1f5538915eee2d98a3cb80cc0b9092a63ae88aa377fe5c95d016f9fbba054`, hashed 2026-12-20T10:27:43Z, before any r3 tool was edited. The patch file-count limit (60) leaves room for only one new file, so the A3 hash is recorded here and checked inline in `recompare_a2.sh` (`AMENDMENT-A3.md: OK`) rather than in a separate seal file.

All four verify (first lines of `recompare_a2.sh`). A2 changes no tolerance, adds no exclusion and keeps the A1.1 governing rule. Its only rule change, A2.1, can only move a verdict towards NOT-REPRODUCED. A3 changes no rule at all: it corrects the information-only audit (`audit_r2.py`) and two wrapper scripts. Its acceptance check (A3.5, `verdicts.csv: OK` against the r2 hash `9371c530…ae25`) passed.

## 2. Per-cell comparison classes (task success criterion 3)

The per-cell data are in `cells.csv` (`audit_r2.py`, 96 rows). Each row is one solver job, identified by the frozen driver's `jobname`.

**(a) Cells completed in both runs: 73 jobs.** These are 24 repro, 1 pilot, 16 tol and 4×8 ladder jobs (S100_H20, S125_H25, S125_H20, S150_H25). In the archived run a job counts as completed if its r0 row or its r1 `rerun_*` row has exit 0 and was not killed.
- **Per-job rows versus aggregates (r3, review F1).** Each job's binding output rows are split in two:
  - **its own per-job rows:** `repro.csv` job rows (a 42-field comparison result against the stage-2b reference), `ck_rows.csv` job rows (all CK fields, `wall_s` excluded per P4), or the pilot fields `pilot`, `pilot_ok`, `iters`;
  - **the 4-solve grid aggregates** that the frozen `cmd_analyze()` computes from it: `ladder.csv[g,bc]` (including the `ALIAS` rows `S100_H25` ← `G_ref` and `S100_H16` ← `G_h16`), and `tolerance.csv[g,bc]` for `G_ref`/`G_h16` at tol 1e-11 and 1e-13.
- **Blank aggregate rows.** An aggregate row that is blank in both files is listed separately and not counted as binding (`ladder.csv[S150_H16,two]`, fed by the pilot job).
- **Per-job coverage of the 73 jobs** (`pilot_gate.txt`, `cells.csv` column `per_job_coverage`):

  | coverage | jobs | what was compared |
  |---|---|---|
  | `PER-JOB-FULL` | **56**: 24 with `repro.csv` rows, 32 with `ck_rows.csv` rows | the job's own row, plus any aggregates it feeds |
  | `PER-JOB-PILOT` | **1**: `S150_H16__two_25__two__tol1e-11` | the pilot fields `pilot_ok=1` and `iters=64074` only (its ladder row is blank in both files) |
  | `AGGREGATE-ONLY` | **16**: 8 × `S125_H20` at tol 1e-11, and 8 × `G_h16` at tol 1e-13 | no own row exists in any committed output, archived or regenerated. These jobs were not re-executed in the archived r1 (`rerun_check.csv`), so no `ck_rows.csv` row was written. They are verified only through the aggregates they feed: `ladder.csv[S125_H20,two/origin]` and `tolerance.csv[G_h16,two/origin]` |

  This matches the count stated in advance in AMENDMENT-A3 A3.1, which is the reviewer's independent count. The r2 statement "0 lack a per-job output row" was **wrong**. It came from a logic error in `audit_r2.py` (§6a F1).
- **Agreement.** All 73 agree in every binding field compared:
  - 0 disagreements in per-job rows;
  - 0 jobs feeding a disagreeing aggregate row.

  For the 16 `AGGREGATE-ONLY` jobs, agreement is shown only for the aggregate fields. These are conv, iters_max, X1, X2, X3, Fcorr, D1 and FN at 10–11 significant digits for the ladder, and the tolerance-proxy fields for `G_h16`. Per-job fields such as `E_tot`, `Q_tot` and `F_ext` of those 16 solves were never committed and so were **not compared**.
- At item level, tolerance, ladder, extrapolation, control, rescore, rerun_check and manifest_check are byte-identical. repro, ck_rows, summary and timing differ only in excluded or information-only fields.
- **No committed binding solver-output field differs for any cell both runs completed.** For 16 of these cells, that field set is the grid aggregate only. [NUMERICAL_OBSERVATION; `python3 -I sim/lab/b6d/reexec_stage2c_t1220-a8a32f/audit_r2.py data/lab/b6d/reexec_stage2c-t1220-a8a32f`, `pilot_gate.txt` lines "class (a) per-job output coverage …", "AGGREGATE-ONLY jobs …", "… disagreement in a per-job output row: 0 []" and "… feeding a binding aggregate row that disagrees: 0 []"]

**(b) Cells completed in only one run: 0.** [NUMERICAL_OBSERVATION; same command] This equality is partly by construction:
- The archived run skipped the S125_H16, S150_H20 and S150_H16 commands through its budget branch (§3).
- The re-execution reproduced that skip pattern through the driver's own left-time branch, `B6D2C_LEFT_MIN=11` (sealed deviation D0).
- **Without D0 (r3, review F2).** Assume `B6D2C_LEFT_MIN ≥ 12` at every command. That is a property of the invocation, not of the solver.
  - The S125_H16 and S150_H20 commands would certainly have been **started** on this host (§3).
  - Whether S150_H16 would have been started is **not determined**.
  - Whether any of these jobs would have **completed** within their caps was not observed.
  - Any of these jobs that had completed would have been class (b).

**(n) Cells run in neither: 23.** These are the 3 skipped grids × 8 jobs, minus the pilot cell S150_H16 two R=25 bc=two, which ran in both. They are NOT-RUN (operational) in both runs. Their `ladder.csv` rows are empty (no X3) in both files, and those rows are identical.

**(c) Timing, excluded and information-only fields.** These never decide a verdict under the governing rule, except `decision`, which A1.1 made binding:
- pilot.csv `utc`, `t_p_s` (237.782→76.576), `T_proj_s` (2529.7→814.7), `used_s` (512.1→149.5);
- the repro.csv SUMMARY `wall` (274.1 s→72.8 s);
- 32 ck_rows `wall_s`;
- the summary.txt `Mode:` and `Compute used` lines;
- 163 timing.csv `start_utc`/`wall_s` cells.

Information-only entries in timing.csv number 44:
- the 38 committed r1 `rerun_*` rows (D3);
- 6 within-phase order positions, now listed individually (F3). These are 1-based non-rerun positions 2↔3 (repro, `G_ref__two_25/24__two`), 23↔24 (repro, `G_h16__two_25/24__origin`) and 29↔30 (tol, `G_ref__two_25/24__two__tol1e-13`). They are completion-order swaps of near-simultaneous jobs.

## 3. Derivation: the pilot GO/PARTIAL-GO decision depends on the host (task success criterion 4)

**DERIVATION.**
- Premises:
  - PREREG_STAGE2C.md §4 (GO rule $T_{\rm proj}+t_{\rm used}\le 1500$ s, cost model, command order, per-command budget gate);
  - its implementation in `run_stage2c.py` (`cmd_pilot`, `proj_cmd`, `gate`, `extrapolate`, `verdicts`), imported read-only;
  - the recorded `pilot.csv` and `timing.csv` of both runs.
- Every step is evaluated mechanically in `pilot_gate.txt`, which reports 19/19 consistency checks OK. These are the 17 checks from r2 plus 2 from the r3 counterfactual section.

1. By §4, $T_{\rm proj}=c\,t_p$. Here $c=4\kappa(N_{h16}/N_p)^{3/2}+\sum_g\kappa\lceil n_g/4\rceil(N_g/N_p)^{3/2}=10.638733$, which depends only on frozen grid sizes and $\kappa=1.5$. The recorded $T_{\rm proj}$ equals $c\,t_p$ to print rounding in both runs: 2529.70 vs 2529.7, and 814.67 vs 814.7.
2. $t_{\rm used}$ at the pilot is the sum of the repro and pilot command wall times: archived 274.093+237.983, recorded 512.1; regenerated 72.816+76.664, recorded 149.5.
3. The only solver-derived inputs to the decision are `pilot_ok` and the convergence of the pilot. They are identical in both runs: `pilot_ok=1`, `iters=64074`. The remaining inputs, $t_p$ and $t_{\rm used}$, are wall-clock times.
4. Archived: $3041.8>1500$, so PARTIAL-GO. Regenerated: $964.2\le1500$, so GO. Both match the recorded labels.
   - At the archived $t_{\rm used}$, GO would need $t_p\le92.859$ s; the archived $t_p$ was 237.782 s.
   - Under a uniform speed-up, the label flips when the factor is ≤ 0.4931. The observed factor is 0.3170 (ratios: $t_p$ 0.3220, $t_{\rm used}$ 0.2919).

**Conclusion.** The flip follows from the timing difference alone. No solver output enters it. [DERIVATION, scope: these two recorded runs]

**Which archived stage-2c summary verdicts follow from timing rather than solver output.** [DERIVATION; premises as above, plus `pilot_gate.txt`]

- **The mechanism is the per-command budget gate, not the label.** The `decision` label itself is read by no code: `pilot_tp()` reads only `pilot_ok` and `t_p_s`. The operative mechanism is the per-command gate: skip iff `used + projection > 1500`, with projection $=c_g t_p$. This is the PARTIAL-GO clause of §4, and its inputs are the same wall-clock times.
- **Archived run.**
  - The gate reproduces every recorded outcome: tol and the four early ladder commands run; S125_H16 (1669.7 s), S150_H20 (1622.1 s) and S150_H16 (1970.1 s) exceed 1500 and are skipped.
  - Those three grids are exactly the grids with empty X3 in the committed `ladder.csv`.
  - The frozen `extrapolate()` returns ok=False ("missing/unconverged cell") whenever any (s,h) cell is missing. The frozen `verdicts()` maps that to `NOT-EXTRAPOLABLE` / `BC-NOT-DETERMINED`.
  - **Therefore the archived stage-2c summary lines `VERDICT X3 limit: NOT-EXTRAPOLABLE` and `VERDICT BC comparison: BC-NOT-DETERMINED` are consequences of the wall-clock budget gate. They do not come from solver output.**
- **Regenerated run (corrected in r3, review F2).** The r2 report cited the sums 745.3, 730.0 and 842.1 s ≤ 1500 as showing that the budget branch would have run all three grids. Only the first of these is a valid counterfactual. The last two hold `used` = 612.4 s fixed, which is true only because D0 skipped the command(s) before them. The sequential counterfactual without D0 is as follows. It assumes `B6D2C_LEFT_MIN ≥ 12`. [DERIVATION from `gate()`, `run_jobs()` and the recorded walls; `pilot_gate.txt` section "Counterfactual budget gate … WITHOUT D0"]
  - **S125_H16: passes.** 612.4 + 133.0 = 745.3 ≤ 1500, so its start is guaranteed. Its cap is min(`HARD_CAP_S` = 540, 1500 − 612.4) = 540 s.
  - **S150_H20: passes, whatever S125_H16 takes.**
    - `run_jobs()` kills the command at its cap, so w(S125_H16) ≤ 540 s plus a polling and kill slack (0.05 s sleep, then `kill`/`wait`).
    - Hence used + projection ≤ 612.4 + 540 + 117.7 = 1270.0 ≤ 1500.
    - Its start is therefore guaranteed, provided that slack is under 230 s.
  - **S150_H16: not determined.** It passes iff w(S125_H16) + w(S150_H20) ≤ 1500 − 612.4 − 229.7 = 657.9 s. Neither wall was measured.
    - *Estimate only, not a result.* Scaling the projections by the actual/projection ratios observed for the gated commands on this host (0.96–1.83) gives w(S125_H16) + w(S150_H20) ≈ 251–459 s. Under that estimate the S150_H16 gate passes.
    - At ratio 1.83, the estimated S150_H16 command wall (420.9 s) is only 7.6 s below its cap (428.5 s). Even if it were started, completion within the cap is **not assured**.
  - **Started is not completed.** A command that passes the gate is started. Completion of its jobs within the cap was not observed for any of the three grids.
  - **Consequence.** The archived stage-2c skip pattern, and with it the archived `NOT-EXTRAPOLABLE` / `BC-NOT-DETERMINED` lines, was reproduced only because D0 forced it. On this host, at least S125_H16 and S150_H20 would not have been skipped by the budget branch. Which stage-2c verdicts a full table would give on this host was not computed (no solve was re-run).
- **Solver-output-dependent lines.** The per-grid X3 values, the tolerance proxy, the control, the re-scoring and the reproduction lines depend on solver output, and they reproduced.
- **Stage-2d lines.** The stage-2d lines cited as B6D-30/B6D-31 (`X3 limit … UNDECIDED`, `BC-CONSISTENT-LIMIT`) do not come from the stage-2c gate outcome. Stage 2d supplied the missing cells itself. The stage-2d `analyze --archive` reads stage-2c `tolerance.csv`, `ladder.csv` and `control.csv` (`run_stage2d.py:405,416,448`), all byte-identical here. Its whole summary reproduced byte for byte (item C). The archived stage-2d gate and checkpoint inputs were reused, not re-derived (r1 wording correction, unchanged).

## 4. Diagnosis beside the verdict

The governing NOT-REPRODUCED rests only on `pilot.csv decision`. That is a planning label computed from wall-clock times (§3), and on this host it differs from the archived label. It is not a difference in any solver output. Whether `decision` should be reclassified as a timing field is an **owner decision**. This audit does not make it, and the governing verdict stays NOT-REPRODUCED.

## 5. Scoped statement for the G7 row (stage-2c part)

> **Stage 2c (B6d), host macOS arm64 / Apple clang 21.0.0 / Python 3.14.8, one command sequence.**
>
> - **Closed:** every committed binding solver-output field of every cell that both runs completed (73 jobs) regenerates string-identically. This includes all three stage-2c inputs of the stage-2d archive analysis (tolerance, ladder, control). The B6D-30/B6D-31 lines of the stage-2d summary reproduce byte for byte.
>   - 56 of the 73 jobs are compared through their own per-job rows, and the pilot job through `pilot_ok`/`iters`.
>   - The 16 jobs of the never-before-re-executed S125_H20 grid and of the G_h16 tol-1e-13 control have no per-job row in any committed file. They are closed **only at the level of the grid aggregates** they feed: `ladder.csv` S125_H20 and `tolerance.csv` G_h16, both rows per bc.
> - **NOT-REPRODUCED:** under the pre-registered governing rule (A1.1), the stage-2c re-execution is NOT-REPRODUCED. The pilot planning label `decision` is PARTIAL-GO in the archive and GO here. That label is a function of wall-clock time alone (derivation in §3).
>   - The same wall-clock budget gate, not solver output, caused the archived stage-2c lines `X3 limit: NOT-EXTRAPOLABLE` and `BC comparison: BC-NOT-DETERMINED` (three grids NOT-RUN).
>   - Without deviation D0, the gate on this host would certainly have started S125_H16 and S150_H20 (given `LEFT_MIN ≥ 12`). Whether it would have started S150_H16 is not determined, and completion within the caps was not observed. The archived skip pattern was reproduced only through D0.
> - **Not claimed:** reproduction on other hosts, compilers or flags; per-job agreement of the 16 aggregate-only solves; what a full stage-2c table would give on this host; any physics conclusion from the label difference; a re-derivation of the archived stage-2d gate.

[DERIVATION; premises: §2–§3, `verdicts.csv`, `cells.csv`, `pilot_gate.txt`; scope: this host and toolchain]

## 6. Review findings of t1220-a8a32f r1 and their resolution

| id | finding | resolution |
|---|---|---|
| F1 (critical) | r1 ran `make` at the workspace root, creating `sim/replay_f1_h1_i1_fixed_tqli` and `sim/verify_regressions` outside scope and outside scratch (deleted afterwards) | **Disclosed for owner disposition** (AMENDMENT-A2.md A2.7, this report, task result). The historical write cannot be undone. In r2, all three `make` targets ran only in a copy of the repository at `$LAB_SCRATCH/mkwc`. A `find -newer .lab/TASK.json` over the workspace, excluding scratch and `.lab`, lists no file outside the three scope directories. Both binaries are absent. |
| F2 (major) | `cmp_timing` silently dropped regenerated `rerun_*` rows | **Fixed** (A2.1, `compare.py` comment `fix F2`). The exemption is now reference-side only, and every regenerated `rerun_*` row is a binding difference under both rules. Controls K17 and K18 (the reviewer's counterexample, and an exit-0 variant) give NOT-REPRODUCED/NOT-REPRODUCED, with the fake row as the single binding entry (K17-listing). K19 (the reference-side exemption kept) gives REPRODUCED-WITHIN-TOLERANCE under both rules. The real data contain 0 such rows, so no real verdict changed (A2.5 check: `YES`). |
| F3 (minor) | order discrepancy reported as one aggregate line | **Fixed** (A2.2, `fix F3`). One information-only entry per position, with both identifiers. Real data: 6 positions (§2(c)), which agrees with the reviewer's count of 6. The reviewer's "positions 1 and 2" are 0-based and correspond to 1-based 2 and 3 here. The K20-listing check verifies that the identifiers are named. |
| F4 (minor) | the wrapper could succeed after a failed control suite or integrity mismatch | **Fixed** (A2.3). `recompare_a2.sh` records every failure and exits 1. `recompare_a1.sh` and `finalize.sh` are corrected likewise (`RC`, no `|| true` on a mismatch). The fix triggered on real data: the first r2 run exited 1 with `RECOMPARE A2: FAILED: controls` (item 4 below). |

## 6a. Review findings of t1220-a8a32f r2 (cross-provider review, verdict "revise") and their resolution in r3

| id | finding | resolution |
|---|---|---|
| F1 (major) | `audit_r2.py` counted aggregate rows as per-job rows, so it reported "0 lack a per-job output row". In fact 16 class-(a) jobs have no per-job row, and the pilot job has only `pilot_ok`/`iters`. | **Fixed** (AMENDMENT-A3 A3.1; `audit_r2.py` `fed()` and the per-cell loop, comment "Revision r3").<br>• `fed()` now returns per-job rows (FULL / PILOT) and aggregate rows separately.<br>• `cells.csv` gains the columns `per_job_coverage`, `per_job_rows`, `per_job_agreement`, `aggregate_rows_fed`, `aggregate_agreement` and `blank_aggregate_rows`.<br>• The true breakdown, 56 FULL (24 repro + 32 ck_rows) / 1 PILOT / 16 AGGREGATE-ONLY, matches the count stated in advance in A3.<br>• `cells.csv`, `pilot_gate.txt` and `SHA256SUMS.txt` were regenerated through `recompare_a2.sh`.<br>• §2(a), §5 and the task result are corrected. The G7 statement now scopes S125_H20 and the G_h16 tol-1e-13 control to aggregate-level agreement. |
| F2 (major) | The sums 745.3, 730.0 and 842.1 s were presented as an unconditional counterfactual, although the last two are conditioned on D0. | **Fixed** (A3.3; new section in `pilot_gate.txt` plus 2 new checks; §2(b), §3, §5).<br>• S125_H16 and S150_H20 pass the gate without D0. For S150_H20 this holds through the 540 s cap: worst case 1270.0 ≤ 1500.<br>• S150_H16 passes iff w(S125_H16) + w(S150_H20) ≤ 657.9 s. This is NOT DETERMINED; the estimate of 251–459 s is labelled as an estimate.<br>• Added: passing the gate means started, not completed. At ratio 1.83, S150_H16 would fall only 7.6 s inside its cap. |
| F3 (minor) | (a) Wrong section references "(§4)" in §2(b). (b) An unguarded `diff` under `set -eu` in `finalize.sh` and `recompare_a1.sh`. (c) A blank `ladder.csv[S150_H16,two]` was listed as binding, and the ALIAS mappings were missing. | (a) **Fixed**: both references now point to §3.<br>(b) **Fixed** (A3.4): `diff … \|\| true; RC=1`.<br>• Both files pass `sh -n`.<br>• A behavioural test of the construct under `set -eu` in scratch prints the diff, runs the trailing step and exits 1.<br>• The two scripts were not re-run on real data, because they would rewrite r1 outputs.<br>(c) **Fixed** (A3.2). Blank-in-both rows go to `blank_aggregate_rows`. `G_ref`/`G_h16` tol 1e-11 jobs now map to `ladder.csv[S100_H25/S100_H16,bc]` and `tolerance.csv[g,bc]`. |

## 7. Post-seal tool corrections (all disclosed)

1. r0, F-K7/F-K12 (`controls_first_run.log`). Unchanged from r1.
2. r1, header cells always binding (K13, K14).
3. r1, second verdict column (A1.1).
4. **r2, control-harness baseline (new).**
   - **What failed.** The first r2 control run (`controls_first_run_r2.log`) gave K4, K6 and K20 **WRONG**: NOT-REPRODUCED instead of REPRODUCED-WITHIN-TOLERANCE. Their candidate was a copy of the committed `timing.csv`, which carries the 38 reference-side r1 `rerun_*` rows. Under A2.1 those rows were flagged on the candidate side. In the same run, K7, K17 and K18 passed only non-discriminatingly, for the same reason.
   - **Why the rule is not at fault.** A real regenerated sequence has no such rows (D3).
   - **Correction.** `controls.py` `tedit()` builds every timing control (K4, K6, K7, K17, K18, K20) from the D3-shaped baseline, which is the committed rows minus the `rerun_*` rows. K19 shows that this baseline alone does not flag.
   - **What did not change.** No expectation, rule, comparator line or tolerance was changed. The real-data comparison is unaffected: the verdict table printed by both r2 runs is identical, the controls run on scratch copies only, and the A2.5 check gave `YES` both times.
   - **Result.** `CONTROLS: ALL AS PRE-REGISTERED`: K0–K20 plus K17-listing and K20-listing.
5. **r3 (after the A3 hash).** All r3 changes are listed in §6a. None touches `compare.py` or `controls.py`. The r3 `controls.log` is byte-identical to the r2 log.

## 8. Integrity and repository checks

- **Candidate inputs.** The 13 candidate files match `r0_regenerated_sha256.txt`. The pinned r1 table `verdicts_a1.csv` matches its A2.5 hash `5c8b5bc6…b138`. The A2.5 acceptance check gives `YES`: `verdicts.csv` equals the r1 table except timing.csv `n_info_diff`, 39→44.
- **Integrity manifest.** `manifest_before == manifest_after_r2: IDENTICAL (66 files)`. Frozen stage-2c/2d data, the B6d code and the PREREG files are untouched.
- **SHA256SUMS.txt.** Written by `recompare_a2.sh` over every file in the data directory (43 entries).
- **r3 re-comparison.** `sh sim/lab/b6d/reexec_stage2c_t1220-a8a32f/recompare_a2.sh` exited 0 with `RECOMPARE A2: ALL CHECKS PASSED`. Along the way it reported:
  - `AMENDMENT-A3.md: OK`;
  - A3.5 `verdicts.csv: OK`;
  - A2.5 `YES`;
  - `CONTROLS: ALL AS PRE-REGISTERED`;
  - `AUDIT CHECKS: ALL OK`;
  - manifest IDENTICAL (66 files).
- **Repository checks (r3).** Run in a fresh scratch copy `$LAB_SCRATCH/mkwc`, built from this workspace after the r3 edits with scratch and `.lab` excluded. Toolchain: Apple clang 21.0.0, Python 3.14.8.
  - `make verify`: `SUMMARY: 30 passed, 0 failed` (exit 0).
  - `make replay-check`: exit 0. `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`; `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed`; `--self-test-fail exited with status 1 … as required`.
  - `make stage0-verify` (with `/opt/homebrew/bin` first on PATH): exit 0. stage0-verify: VERIFIED OK, both optimization levels, and both negative controls pass.

## 9. Classified statements

- **ESTABLISHED:** none needed. No external physics or mathematics result is used.
- **MODEL_ASSUMPTION:**
  - The committed stage-2c and stage-2d files are the reference.
  - The r0 invocation was 60 min (this affects only the LEFT_MIN values).
  - The A1.1 governing rule.
- **NUMERICAL_OBSERVATION:**
  - verdict table;
  - per-cell classes 73/0/23 and 0 disagreements;
  - per-job coverage 56 FULL / 1 PILOT / 16 AGGREGATE-ONLY (r3);
  - pilot and gate numbers;
  - controls K0–K20;
  - manifest;
  - repository checks.
- **DERIVATION:**
  - §3: the pilot flip follows from timing alone; the archived stage-2c NOT-EXTRAPOLABLE and BC-NOT-DETERMINED lines follow from the budget gate.
  - §3 (r3): without D0 and with `LEFT_MIN ≥ 12`, S125_H16 and S150_H20 would be started on this host; the S150_H16 gate is undetermined.
- **HYPOTHESIS (estimate, not a result):** with projections scaled by the observed actual/projection ratios of 0.96–1.83, the S150_H16 gate would also pass, but its completion within the cap is marginal (7.6 s at ratio 1.83).
  - §5: the G7 scoping.
- **OPEN_QUESTION:**
  - Do the outputs reproduce on other compilers, flags or CPUs?
  - What were the toolchain versions of the original 2026-12-12 run?
  - Should `decision` be reclassified as timing? This is an owner decision.
  - What would stage 2c give on this host without D0 (all grids run)? This was not computed, and no solve was re-run.
  - Do the 16 aggregate-only solves (S125_H20 at tol 1e-11, G_h16 at tol 1e-13) agree per job? Their per-job fields were never committed in either run.

### Model assumptions register (audit; no physical model is introduced or assessed)

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | not assessed | NOT APPLICABLE | – |
| Mathematical model | unchanged B6d stage-2b solver and stage-2c estimators, used as a black box | INHERITED | `sim/lab/b6d/stage2b/e7_two_body_b6d_bc2.cpp`, `run_stage2c.py` |
| Discretization | S∈{1,1.25,1.5}, h∈{0.25,0.20,0.16} | COMPUTATIONAL | driver `LADDER` |
| Regulator / cutoff | finite box | COMPUTATIONAL | driver |
| Boundary conditions | bc=two / bc=origin | COMPUTATIONAL | driver |
| Other numerical choices | tol 1e-11 / 1e-13, 4 workers, -O3, budget 1500 s, κ=1.5 (these set the pilot label and the gate) | COMPUTATIONAL | driver, PREREG_STAGE2C §4 |
| Excitation ladder X0–X5 | not assessed | NOT APPLICABLE | – |
| Geometric facets | not assessed | NOT APPLICABLE | – |
| Result type | software-reproduction audit | – | – |
| Scope sentence (N3) | "On this one host and toolchain, every committed binding solver-output field of the 73 cells both runs completed reproduces (for 16 of them only the grid aggregates they feed are committed); the governing verdict is NOT-REPRODUCED solely because the wall-clock-derived pilot label differs, and the archived stage-2c X3/BC verdicts were set by the same wall-clock budget gate." | | |

## 10. Commands (repository root)

- **r0 and r1 commands.** The r0 run and r1 re-comparison commands are unchanged: `manifest.sh`, `reexec.py seal|setup|phase …|stage-r1|chain`, `finalize.sh`, `recompare_a1.sh`. They are listed in the r1 record, and their outputs are retained (`runs.json`, `manifest_before.txt`, `manifest_after*.txt`, `controls_r0.log`, `verdicts_r0.csv`, `verdicts_a1.csv`).
- **r2 commands.**
  1. `(cd research/track-b/B6d-two-body-solver-control/reexec-stage2c-t1220-a8a32f && shasum -a 256 AMENDMENT-A2.md > AMENDMENT-A2.sha256.txt)`
  2. `sh sim/lab/b6d/reexec_stage2c_t1220-a8a32f/recompare_a2.sh`. This runs the seals, the pins, `compare.py`, the A2.5 check, `controls.py` (K0–K20), `audit_r2.py` (writing `cells.csv` and `pilot_gate.txt`), the manifest and SHA256SUMS. The first run exited 1 (control harness, §7 item 4); the second exited 0.
  3. In `$LAB_SCRATCH/mkwc`: `make verify`; `make replay-check`; `PATH=/opt/homebrew/bin:$PATH make stage0-verify`.
- **r3 commands.**
  1. `shasum -a 256 research/track-b/B6d-two-body-solver-control/reexec-stage2c-t1220-a8a32f/AMENDMENT-A3.md` → `76d1f553…a054`, before any tool edit.
  2. Edits to `audit_r2.py`, `finalize.sh`, `recompare_a1.sh` and `recompare_a2.sh`. `sh -n` passes on all three shell scripts.
  3. `python3 -I sim/lab/b6d/reexec_stage2c_t1220-a8a32f/audit_r2.py $LAB_SCRATCH/aud` as a dry run. Its output is byte-identical to the committed `cells.csv` and `pilot_gate.txt`.
  4. `sh sim/lab/b6d/reexec_stage2c_t1220-a8a32f/recompare_a2.sh`, which exited 0.
  5. In a fresh `$LAB_SCRATCH/mkwc`: the three `make` targets, as in §8.
