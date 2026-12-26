# REPORT — B6d algebraic-error closure, stage 5b (task t1226-994c1b): C3 = G_h16 R0=36 origin X2

**Scope sentence (N3).** This result concerns only the **algebraic (incomplete-iteration) plus floating-point evaluation error** of one committed finite-grid discrete σ system (ψ frozen): G_h16 (Lrho=64, Lz=80, h=0.16), R0=36, origin-centred exterior rows, behind `data/lab/b6d/stage2/verdict.csv:113`. It says nothing about discretisation, box, continuum or joint-limit error, about other cells or grids, about other models, or about the Dynamic-Space Hypothesis.

**Outcome in one line.** C3 is **NOT-CERTIFIED**. The fail-closed reproduction rule rejected it because one committed stopped-iterate string, `E_tot`, was regenerated with a different last digit. No bound is reported for C3. This is not evidence that the committed HOLDS verdict is wrong. It means only that the verdict is still not certified against algebraic error.

Preregistration: `PREREG.md`, SHA-256 `5f384ea0…210d`, sealed 2026-12-26T09:14:08Z, before any certificate process started (gate evaluated and processes started at 09:14:15Z). The hash was re-verified after all runs (`shasum -c`: `PREREG.md: OK`). There are no amendments. Code: `sim/lab/b6d/alg_bound_s5b_t1226-994c1b/`. Data: `data/lab/b6d/alg_bound_s5b-t1226-994c1b/`.

**Revision 1 (2026-12-26, response to cross-provider review findings R1–R4; §12).** No certificate process was started in revision 1. The raw evidence, the verdict, the PREREG and its seal are unchanged. Revision 1 changes only output masking (D4, which can only remove output), the regression's leak detector, a new supplementary meta-control script, the disclosure of a preregistered expectation that failed (D5), wording (R3) and the README checksum command (R4).

Classification labels: **E** ESTABLISHED, **MA** MODEL_ASSUMPTION, **D** DERIVATION, **CC** CONDITIONAL_CONSTRUCTION, **NO** NUMERICAL_OBSERVATION, **H** HYPOTHESIS, **OQ** OPEN_QUESTION.

## 1. Question, success and failure conditions (restated from PREREG §1, fixed before any run)

Is the rigorous bound $B_{tot}$ on $|100(X_2(\hat\sigma)_{\rm fl}-1)-100(X_2(\sigma^*)-1)|$ (pp) strictly below the committed margin 0.011846221 pp, so that solver algebraic error cannot change the cited HOLDS verdict at `verdict.csv:113`?

- **Success** means C3 gets exactly one verdict from the committed scripts and the raw outputs of one batch, with unchanged tool hashes, an unchanged PREREG hash, and a regression with 0 failures whose meta-controls fail as designed.
- **Failure** means any of: a run before the seal; any change to a tool, rule or premise; a bound without byte reproduction; iterate-derived numbers emitted for a non-bound verdict; more than one batch; or NOT-RUN or BOUND-EXCEEDS-MARGIN read as evidence about the truth of the verdict.

## 2. Verdict

| cell | grid, R0, exterior | quantity | committed | threshold | committed margin (pp) | $B_{alg}$ | $B_{eval}$ | $B_{tot}$ | $B_{tot}$/margin | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| C3 | G_h16, 36, origin | $100(X_2-1)$ | 1.0881538 (`stage2/verdict.csv:113`) | 1.1 | 0.011846221 | suppressed | suppressed | suppressed | — | **NOT-CERTIFIED** |

- **NO.** Command: `python3 -I sim/lab/b6d/alg_bound_s5b_t1226-994c1b/combine5b.py data/lab/b6d/alg_bound_s5b-t1226-994c1b/raw data/lab/b6d/alg_bound_s5b-t1226-994c1b`. Output is `bounds.csv` and `combine_stdout.txt`. The reason field reads: `repro mismatch or incomplete evidence in h16_two36; repro mismatch h16_two36 E_tot`.
- **NO** (`repro.csv`). 12 of 13 reproduction rows match exactly: F_ext, F_raw, n=40892, max_update, res_max, Lr, S1_omega, S1_C_1d, the signed estimator vs `:43`, the estimator vs `:113` (`1.0881538`), the margin `0.011846221`, and Q_tot from the qdiag CK field 17. The one mismatch is `E_tot`: committed `4.929375182285298e+01` (`stage2/ladder.csv:19`), regenerated `4.929375182285297e+01`. The two differ in the 16th significant digit.
- **D** (premises: the inherited completeness rule of `run_algb2.py`, the literal-equality re-check of the stage-3 `combine.py`, and the stage-5a `suppress()` rule, PREREG §3). Each of these alone forces NOT-CERTIFIED for any reproduction mismatch, whichever field is involved. $X_2$ uses only $F_{raw}$. But the preregistered rule requires all six stopped-iterate strings, and changing that rule after the run could add a certificate. That is forbidden (TASK failure criteria). So the verdict stands as NOT-CERTIFIED.
- **Suppression (corrected in revision 1).** No $B_{alg}$, $B_{eval}$, $B_{tot}$, enclosure, $\hat X$, proxy result or DWR quantity of the C3 iterate appears in `bounds.csv`, `combine_stdout.txt`, `controls.csv` or in this report. Since revision 1 (D4), the value column of every iterate-dependent row of `premise_checks.csv` and `controls.csv` is also masked. These rows are the σ̂ range, the error-barrier slack_min/v_min/v_max, the assembly residuals, MMS and MMS-DWR, the negative-control values, the GRADCHECK deviations and the (iv) v_max comparison. Their ok/PASS/FAIL flags are kept. **The revision-0 statement that the suppression invariant held was wrong.** The r0 `premise_checks.csv` and `controls.csv` carried those iterate-derived numbers, because the barrier is built from the stopped-iterate residual (`algb2.cpp:336–357`), and the r0 leak detector did not inspect them (review R1). Only three kinds of row keep their numbers, through a fixed allowlist written independently in the combiner and in the regression. The first is matrix-only rows: A is assembled from the frozen ψ² (`algb2.cpp:325`, `assemble(g, Fd.psi2)`), and the norm barrier solves $Aw\ge 1$. The second is the process-status row. The third is the committed-string Q_tot reproduction row, which is evidence of the same type as `repro.csv`. `repro.csv` keeps its regenerated strings as the required reproduction evidence. The tool's raw text output in `raw/h16_two36.txt` is evidence, kept as written and not cited here.
- **Not claimed.** The verdict is **not** evidence for or against the committed HOLDS verdict.

## 3. Route and the exact differences from the committed combiners

The route is the stage-5a C1 route (t1226-4862d7 PREREG §3). It loads `run_algb2.py` and the stage-3 `combine.py` from their unmodified files and applies the counted substitutions of PREREG §3 (a)–(p). Every count matched; a mismatch aborts. Items (a)–(o) relabel solve, cell, line and grid. Item (p) raises the gate threshold from 35 to 45 min, which is stricter only. Stage-3 rule 1 for `Q_tot` is unchanged. `combine.s1()` is not called.

**Disclosed deviations**

- **D1 (launch mode).** A harness foreground call is capped at 600 s. That is below the projected wall. The runner `run_s5b.sh` is itself a foreground script that `wait`s on its three children. It was therefore started once through the harness's run-to-completion mode, which notifies on exit. The author then waited with a blocking loop on the runner's status file (`until grep -q "^S1 end" …; do sleep 15; done`). The child processes were not polled or touched, and no second batch was started.
- **D2 (regression baseline value).** The regression script was written during the batch, before the outcome was known. It carried the placeholder `EXPECTED_BASELINE = BOUND-BELOW-MARGIN`. The PREREG fixes the expected baseline as the observed verdict plus an independent re-check, because the outcome is the question. After the batch the constant was set to `NOT-CERTIFIED`. The first run, with the placeholder, failed with BASELINE FAIL, 1 failure, exit 1. That run is kept as meta-control MC-A.
- **D3 (extra suppression; output-removing only).** The stage-5a r1 `suppress()` masks only `B_tot=` strings in `controls.csv`. On this cell, two inherited row types still carried content derived from the iterate: the (iv) proxy row (its truth value and its CONSISTENT/INCONSISTENT result are functions of $B_{tot}$) and the `info DWR` rows (η, ρ, q̄, e_η, crude bound). `suppress_more()` masks both for any cell without a bound verdict, and the regression's leak check was extended to match. This change can only remove output, and it changes no verdict. The PREREG said "`suppress()` reused verbatim in logic". D3 is an addition after it, disclosed here, and it serves the TASK success criterion ("suppresses every iterate-derived number"). D3 was **incomplete** (see D4).
- **D4 (revision 1; extra suppression; output-removing only).** `suppress_iter()` in `combine5b.py` masks the value column of every non-allowlisted `premise_checks.csv`/`controls.csv` row that contains a digit, for any cell without a bound verdict. The allowlist is `KEEP_PRE`/`KEEP_CTL` in the combiner and, written independently, `ALLOW_PRE`/`ALLOW_CTL` in the regression. The regression's leak detector now flags any digit in a non-allowlisted value column of either file. `bounds.csv`, `repro.csv` and `combine_stdout.txt` are byte-identical to revision 0. Only `premise_checks.csv` and `controls.csv` changed, by masking. No verdict, rule or threshold changed.
- **D5 (revision 1; meta-controls differ from PREREG §5, and a preregistered expectation failed).** PREREG §5 fixes two meta-controls. (A) Inflate the decisive DWR ρ on a scratch copy, after which the regression **must fail**. (B) Disable `suppress`, after which the regression must fail; "if baseline not a bound verdict, (B) is applied to a forced-certificate scratch case". Revision 0 deviated from this plan in two ways:
  - (A) was run as MC-D and **exited 0**. **The preregistered expectation of (A) therefore failed.** It cannot discriminate, because the baseline is already NOT-CERTIFIED. Revision 0 described this as "expected", which was wrong.
  - (B) was run on the original non-bound baseline (MC-B, MC-C). The prescribed forced-certificate case was **omitted** and the omission was not disclosed. Revision 0 also added MC-A (a wrong expected baseline), which the PREREG does not specify.
  
  Revision 1 preserves the r0 log (`regression_meta_controls.txt`, from `meta5b.sh` with the r0 scripts) unchanged. It adds `meta5b_r1.sh` → `regression_meta_controls_r1.txt`, which separates **Part P** (the two PREREG §5 meta-controls as sealed) from **Part S** (supplementary, not preregistered). The forced-certificate case is synthetic and stays in scratch: `regress5b.make_synth()` writes the committed E_tot string into the REPRO record (and a consistent EVAL value) of both tool files. It is a **software control only**. It supplies no certificate. Its bound category and every number are withheld from all printed output, because they would be uncertified iterate-derived numbers.

## 4. Premises, controls, regression

**Premise checks** (`premise_checks.csv`, NO). 0 unassigned rows, 0 positive off-diagonals and 0 non-positive diagonals (n=400400). The barrier is certified (ok=1, slack_min > 0, v_min > 0) and so is the norm barrier (ok=1). σ̂ lies in [0,1] (`in_0_1=1`). All checks pass. They are recorded but cannot certify, because reproduction failed. Since revision 1 the iterate-dependent values (σ̂ range, slack_min, v_min, v_max) are masked and only their ok flags are kept (D4).

**Controls** (`controls.csv`, NO). All gating controls PASS:
- (i) assembly against the solver residual;
- (ii) MMS componentwise (3 cases) and MMS-DWR (E_tot, F_ext, F_raw × 3 cases);
- (iii-a/b/c) shifted barrier, understated norm and half barrier, all rejected;
- (iii-d) the DWR sign flip is discriminating for E_tot case 0 only. The other 8 functional/case combinations are NOT DISCRIMINATING. That is a limitation, not a pass;
- GRADCHECK `GC_h16_two36` at amplitudes 1e-4 and 1e-6: the E_tot affine and F_ext/F_raw quadratic identities pass, and the linear-only negative control is rejected;
- ratio monotonicity at 300 random box points;
- raw-record validation, `validate_cert(…, (400, 1001))` and `validate_qdiag`;
- exit-status and status-record consistency.

**(iv, non-gating).** The committed cap-5000→converged change exists (`verdict.csv:43`, `delta_pp` −0.043590001), and so does `sigma_err_est` (`ladder.csv:19`, 9.291095e-08). The comparison with $B_{tot}$ is **suppressed** because there is no bound verdict (D3). **Correction (revision 1).** Revision 0 stated that the certified $v_{max}$ "is a property of the matrix barrier, not of the iterate", and it printed the value. That was wrong. The error barrier solves $Av\ge\bar r$, and $\bar r$ is built from the stopped-iterate residual $|A\hat\sigma-b|$ (`algb2.cpp:336–357`). So $v_{max}$ is iterate-derived. Its value is now masked in `premise_checks.csv` and in the (iv) INFO row of `controls.csv` (D4), and it is not repeated here.

**Adjoint sweep cap.** **NO** (`raw/h16_two36.txt`, records `ADJOINT,E_tot,sweeps=80000` and `ADJOINT,F_ext,sweeps=80000`). Both adjoint solves stopped at the kept 80 000-sweep cap. This is an operational fact, and it does not invalidate a certificate (any z is admissible). Its effect on the size of the bound is not reported, because the bound is suppressed.

**Regression** (`combiner_regression.txt`, NO). Command: `python3 -I sim/lab/b6d/alg_bound_s5b_t1226-994c1b/regress5b.py data/lab/b6d/alg_bound_s5b-t1226-994c1b/raw $LAB_SCRATCH/regress5b`. Result: 19 mutations + baseline, **0 failures**, exit 0.
- The baseline is NOT-CERTIFIED. It is byte-identical to the committed bounds/repro/premise CSVs, and it has no leaks.
- m01–m06 and m09–m12 give NOT-CERTIFIED, and m17 (status file missing) gives NOT-CERTIFIED.
- m14–m16 and m18 (exit 142/1, gate) give NOT-RUN.
- m07, m08 and m19 are not bound verdicts.
- m13 is NOT-CERTIFIED.
- The suppression invariant, with the revision-1 leak detector covering `premise_checks.csv` and every `controls.csv` value, holds in every case of the revision-1 run. (The revision-0 run reported the same 0 failures, but its detector was incomplete; see §2 and R1.)
- **Limitation.** The baseline is already NOT-CERTIFIED, so on the real evidence the mutations show only that no mutation can *create* a bound verdict and that each category is right. They cannot show that a certificate is *removed*. Part S below exercises that path on the synthetic case only.

**Meta-controls, revision 0** (`regression_meta_controls.txt`, preserved unchanged; produced by `meta5b.sh` with the r0 scripts, NO). MC-A (expected baseline BOUND-BELOW-MARGIN): exit 1. MC-B (both r0 suppression steps disabled): exit 1. MC-C (only `suppress_more` disabled): exit 1. MC-D (PREREG (A), DWR ρ inflation on the real raw): **exit 0, so the preregistered expectation failed** (D5). If `meta5b.sh` is replayed with the r1 scripts, it may produce different leak-list text from the preserved log.

**Meta-controls, revision 1** (`regression_meta_controls_r1.txt`, command `bash sim/lab/b6d/alg_bound_s5b_t1226-994c1b/meta5b_r1.sh`, NO). Each case runs the full regression (19 mutations plus baseline).

| id | status | control | expected | observed |
|---|---|---|---|---|
| P-A | PREREG §5 (A) as sealed | DWR:F_ext ρ → 1e-2 on a copy of the real raw | exit 1 | **exit 0: preregistered expectation FAILED** (non-discriminating on a NOT-CERTIFIED baseline) |
| P-B | PREREG §5 (B), forced-certificate fallback as sealed | `suppress` disabled, synthetic case | exit 1 | exit 1 (15 failures: mutated cases leak into `bounds.csv`/stdout) |
| S-0 | supplementary | synthetic case, unmodified scripts | bound path reached (category withheld); exit 0 | exit 0 (baseline bound verdict passes the independent re-check; 0 failures) |
| S-A | supplementary ((A) on a bound baseline) | ρ inflation on the synthetic case | exit 1 | exit 1 (`bounds.csv` byte mismatch) |
| S-B | supplementary | all three suppression steps disabled, synthetic case | exit 1 | exit 1 (18 failures) |
| S-C | supplementary (R1) | only `suppress_iter` disabled, real raw | exit 1 | exit 1 (baseline: `premise_checks.csv` byte mismatch plus value leaks; 20 failures) |
| S-D | supplementary (R1) | only `suppress_iter` disabled, synthetic case | exit 1 | exit 1 (18 failures) |
| S-E | supplementary | only `suppress_more` disabled, real raw | exit 1 | exit 1 (18 failures) |
| S-F | supplementary | leak-detector allowlist emptied, real raw | exit 1 | exit 1 (the allowlisted rows carry digits, so the allowlist is explicit, not vacuous) |

- **D** (premises: S-0 and P-B/S-B/S-D). On the synthetic case the combiner reaches the bound path. Every mutation then removes the bound verdict (S-0, 0 failures), and suppression is load-bearing (P-B, S-B, S-D fail when it is disabled). This is a property of the software only. It is not a bound for C3.
- **Limitation.** The real evidence still cannot discriminate PREREG (A). The supplementary S-A shows the ρ-inflation control does discriminate once a bound baseline exists, but it is not the preregistered control.

## 5. Runtime and the stage-5a throughput hypothesis

- **NO** (`raw/stamps_s1.txt`, `runs.json`). Gate at 09:14:15Z: 56.75 min remaining against 45 required, so START. All three processes ran in parallel under `alarm 2400` and all exited 0. The batch ran 09:14:15Z–09:32:25Z (1090 s), and the tool's own `WALL` was 1089.96 s.
- **NO.** `uptime` load average was 4.42 before the batch (other host activity, not controlled by this task) and 2.50 after it.
- **D/NO.** The measured single-process wall (1090 s) lies at the lower edge of the stage-5a projection of 1100–1500 s unloaded. It is below the 1141–1488 s range from the per-node-iteration constants and well below the 2157 s contention estimate. The unloaded-throughput hypothesis is therefore **not refuted**, and the wall is consistent with its low end. No checkpoint port of `algb2` was needed. Scope: this host, this build, this load. Because the host load was not controlled, one observation cannot validate the unloaded-throughput hypothesis in general.

## 6. Hypothesis on the cause of the E_tot mismatch (not tested)

- **H.** The regenerated iterate is very likely the committed one: the iteration count, max_update, res_max, F_ext and F_raw all match exactly. Matching diagnostics do not prove that the arrays are identical. The 16th-significant-digit difference in `E_tot` and the INFO-only last-printed-digit difference in the tool's own `Q_tot` (`6.016798427072993e+01` against `…992e+01`) are **last-printed-digit discrepancies**. (Correction, revision 1, R3: revision 0 called the Q_tot difference "1-ulp". Parsed with Python `float.hex()`, both the E_tot pair, `0x1.8a599a8e425a0p+5` against `0x1.8a599a8e4259ep+5`, and the Q_tot pair, `0x1.e158082328384p+5` against `0x1.e158082328382p+5`, are two binary64 spacings apart. Printed 16-digit decimals alone do not establish the original binary values, so no ulp distance is claimed.) **Hypothetically**, they may come from a different floating-point evaluation order or contraction in the certificate tool's energy functionals compared with the build that wrote `stage2/ladder.csv`. The same difference was not seen on G_ref in stage 5a, where E_tot reproduced exactly. This was not tested here.
- **OQ.** A later stage could preregister, **before any run**, an E_tot route analogous to stage-3 rule 1. One option is an independent byte check of E_tot from a solver-side evaluation. Another is a justified rule that E_tot is not gating for an $F_{raw}$-only quantity. Such a rule would need its own soundness argument and cross-provider review. This stage does not propose it as a fix, and it does not re-run anything.

## 7. Coverage consequences under the synthesis's sealed rule (t1225-35a8c1 PREREG §3, item 4 = "§3.4")

| verdict row / aggregate | before this stage (after s5a) | after this stage (derived, not promoted) |
|---|---|---|
| `stage2/verdict.csv:113` (G_h16, 36, origin, X2, HOLDS) | UNCERTIFIED, MODERATE | **unchanged: UNCERTIFIED, MODERATE**. There is no BOUND-BELOW-MARGIN certificate, so the CERTIFIED-BELOW-MARGIN condition (§3 item 1) is not met |
| `stage2/verdict.csv:117` origin X2 **BOUND-HOLDS** aggregate (12 constituents) | not covered (2/12: S2, s5a C1) | **still not covered**: 2/12. A HOLDS aggregate needs all constituents certified (§3 item 4) |

- **D** (premises: the sealed rule and the verdict above). No coverage status changes. No committed coverage file, draft, register entry or earlier-stage artifact is edited.

## 8. Wording proposals (NOT applied; for a later correction-only task)

- **P-a.** Wherever drafts or the synthesis say G_h16 R0=36 origin X2 is "awaiting stage 5b", they could read: "G_h16 R0=36 origin X2 (`verdict.csv:113`) remains uncertified against algebraic error. The stage-5b certificate attempt (t1226-994c1b) was NOT-CERTIFIED by its fail-closed reproduction rule: one stopped-iterate string, E_tot, did not reproduce byte for byte. No bound was obtained, and the committed HOLDS verdict is neither confirmed nor contradicted by it."
- **P-b.** B6D-11, B6D-20, B6D-28: **keep "partly answered"**, unchanged from the stage-5a proposal.
- **P-c.** Synthesis L8: "Of the three MODERATE cells, two are certified BOUND-BELOW-MARGIN (t1226-4862d7). The third, G_h16 R0=36 origin X2, is NOT-CERTIFIED (t1226-994c1b; reproduction failure, no bound)." Keep the N3 scope and every per-cell condition.

## 9. Model-assumptions register (neutrality standard §3)

### Model assumptions register — B6d σ-system algebraic-error certificate, stage 5b (this report)
| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Not assessed; A–B M-FLS two-field solitons taken as given | NOT APPLICABLE (certificate of a numerical system) | v1.0 / `Faza_A_B…` (register §4.1) |
| Mathematical model | Discrete linear σ system $A\sigma=b$ with ψ frozen, from the committed solver | `IMPOSED` (inherited committed model) | stage-1 PREREG §1 |
| Discretization | Axisymmetric FV grid G_h16, 400×1001, h=0.16 | `COMPUTATIONAL` | `stage2/ladder.csv:19` |
| Regulator / cutoff | Finite box Lrho=64, Lz=80 | `COMPUTATIONAL` (not bounded here) | same |
| Boundary conditions | Origin-centred exterior rows | `COMPUTATIONAL` | solver `2f876b86…b4a4` |
| Other numerical choices | SOR, cap 1e6, stopping 1e-11; double precision; clang -O3, default contraction; certificate: M-matrix barrier + DWR (adjoint cap 80 000) with exact-rational combination | `COMPUTATIONAL` | PREREG §3–§4 |
| Excitation ladder X0–X5 | Not assessed: the certificate concerns linear-solver error only | NOT APPLICABLE | — |
| Geometric facets | dimensionality and background `IMPOSED` (inherited); none assessed here | NOT APPLICABLE | — |
| Result type | Conditional construction attempted; outcome NOT-CERTIFIED (no enclosure stated) | | |
| Scope sentence (N3) | "This result holds for the committed discrete σ system of G_h16 R0=36 origin X2 only, and concerns only algebraic plus floating-point evaluation error; it is a failure to certify, not a finding about the verdict." | | |

**MA (inherited, unchanged).** Stage-1 Lemma 1, Corollary 2 and Proposition 3 (t1224-4a0c60 REPORT §3) are the premises of any bound. This stage adds no formula, rounding rule, premise, control or verdict rule.

## 10. Negative results, limitations, open questions

- **NO (negative).** C3 is NOT-CERTIFIED because of an E_tot reproduction mismatch in the 16th significant digit. This is the only uncertified MODERATE draft-cited cell, and it stays uncertified.
- **Limitations.** The DWR sign flip is non-discriminating for 8 of 9 functional/case combinations. Because the baseline is NOT-CERTIFIED, the mutation regression on the real evidence cannot show that a certificate is removed. The preregistered meta-control (A) (MC-D / P-A) **failed its preregistered expectation** (exit 0, D5). The bound and removal paths are exercised only on a synthetic software case (Part S). The revision-0 suppression invariant claim was wrong for `premise_checks.csv` and `controls.csv` (R1, corrected by D4). The host was not fully idle (load ≈ 4 before the batch).
- **OQ.** Whether a preregistered, sound E_tot rule for $F_{raw}$-only quantities, or a solver-side E_tot byte route, would allow a certificate for C3 (§6).
- **OQ.** The 10 uncertified constituents of the origin X2 HOLDS aggregate.
- **Not claimed.** Nothing here bears on discretisation, box or continuum error, on the joint-limit verdicts, on other cells, or on the physical hypothesis. The NOT-CERTIFIED outcome is not evidence against the committed HOLDS verdict.

## 11. Repository checks (scratch copy of the tree, after the batch; summary lines only)

See `data/lab/b6d/alg_bound_s5b-t1226-994c1b/repo_checks.txt`. They ran 09:35Z–09:39Z, after the batch ended. `make verify` exit 0, SUMMARY 30 passed, 0 failed. `make replay-check` exit 0, 82 passed, 0 failed, boundary self-test 11/11, `--self-test-fail` exit 1 as required. `make stage0-verify` exit 0, VERIFIED OK at both optimization levels, negative corruption control passed. Revision 1 changed files only under the three task scope paths. None of them is read by the three repository checks, so the checks were not re-run in revision 1. The reviewer re-ran all three independently on a scratch copy (exit 0).

## 12. Revision 1: response to review findings

| finding | disposition | change |
|---|---|---|
| R1 (major): suppression invariant fails, because `premise_checks.csv` and `controls.csv` carry iterate-derived numbers | **accepted, fixed** | D4: `suppress_iter()` masks them, and the leak detector covers both files against an independently written allowlist. Regenerated `premise_checks.csv` and `controls.csv`, with `bounds.csv`, `repro.csv` and `combine_stdout.txt` byte-identical to r0. Regression: 0 failures. New negative controls S-C, S-D and S-F fail as required. The wrong r0 claims are corrected in §2 and §4, including the claim that v_max is not iterate-derived. |
| R2 (major): the meta-controls differ from PREREG §5; (A) failed; the forced-certificate case was omitted | **accepted, disclosed and supplemented** | D5 discloses both deviations and the failed preregistered expectation. The r0 log is preserved. `meta5b_r1.sh` runs Part P (PREREG (A) and (B) as sealed: P-A exit 0 = FAILED, P-B exit 1) and Part S (supplementary synthetic forced-certificate controls S-0 to S-F, all as expected). The bound category of the synthetic case is never printed. |
| R3 (minor): the "1-ulp" wording is unsupported | **accepted, fixed** | §6 now says "last-printed-digit discrepancies". The parsed pairs are two binary64 spacings apart, no ulp distance is claimed, and the cause stays HYPOTHESIS. |
| R4 (minor): README checksum command fails from the repository root | **accepted, fixed** | README now uses `(cd "$D" && shasum -a 256 -c SHA256SUMS.txt)`. |

The scientific verdict (C3 NOT-CERTIFIED) and the coverage consequence (§7) are unchanged by revision 1. They do not depend on any of the corrected outputs.
