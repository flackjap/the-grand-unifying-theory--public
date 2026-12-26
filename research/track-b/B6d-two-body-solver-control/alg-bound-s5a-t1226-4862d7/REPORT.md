# REPORT — B6d algebraic-error closure, stage 5a (task t1226-4862d7)

**Scope sentence (N3).** Every result here bounds only the **algebraic (incomplete-iteration) plus floating-point evaluation error** of the committed finite-grid discrete σ systems ($\psi$ frozen) behind two draft-cited threshold cells: G_ref R0=36 origin-centred X2 and G_r80 R0=24 two-centre X3. It says nothing about discretisation, box, continuum or joint-(L,h)-limit error. It says nothing about other cells, other models, or the Dynamic-Space Hypothesis.

Preregistration: `PREREG.md`, SHA-256 `7f4df77c…6cac`, sealed 2026-12-26T08:17:33Z. The hash was re-verified after all runs (`PREREG.md: OK`) and again in revision r1. There are no amendments: PREREG.md is unchanged.

**Revision r1 (response to cross-provider review; disclosed deviation D2, §4).** The revision changes no tool, solver, raw output, threshold, margin or verdict rule. No solver or certificate tool was re-run. It changes the stage-5a combiner and regression scripts in two ways, and both can only remove certificates or output, never add them:
- the combiner now suppresses every number derived from the iterate for any cell without a bound verdict (F1);
- the regression now checks against fixed expectations, and gains six mutations and two meta-controls (F2).

It also corrects the reproduction count (F3), the description of the C2 proxy safeguard and the C2 wording proposal (F4), and adds a load caveat to the C3 projection (F5). The committed `bounds.csv`, `repro.csv`, `premise_checks.csv`, `controls.csv` and `combine_stdout.txt` are reproduced byte for byte by the revised combiner from the committed `raw/`. Code: `sim/lab/b6d/alg_bound_s5a_t1226-4862d7/`. Data: `data/lab/b6d/alg_bound_s5a-t1226-4862d7/`.

Classification labels: **E** ESTABLISHED, **MA** MODEL_ASSUMPTION, **D** DERIVATION, **NO** NUMERICAL_OBSERVATION, **H** HYPOTHESIS, **OQ** OPEN_QUESTION.

## 1. Question, success and failure conditions (restated from PREREG §1, fixed before any run)

For each cell: is a rigorous bound $B_{tot}$ on $|X(\hat\sigma)_{\rm fl}-X(\sigma^*)|$ (pp) strictly below the committed margin?

- **Success** means C1 and C2 each get exactly one verdict and all controls behave as expected. It also needs unchanged tool hashes, a C3 projection, and an unchanged PREREG hash.
- **Failure** means any of: a run before the seal, a post-seal edit, any change that could add a certificate, or a bound used without byte reproduction.

## 2. Per-cell verdicts

| cell | grid, R0, exterior | quantity | committed | threshold | margin (pp, rounded down) | $B_{alg}$ (pp, up) | $B_{eval}$ (pp, up) | $B_{tot}$ (pp, up) | $B_{tot}$/margin | enclosure of the quantity at $\sigma^*$ (%) | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C1 | G_ref, 36, origin | $100(X_2-1)$ | 1.08661 (`stage2/verdict.csv:107`) | 1.1 | 1.339003465e-02 | 1.583489e-03 | 4.146e-12 | **1.583489e-03** | **0.118259** | [1.0850459202, 1.0881934535] | **BOUND-BELOW-MARGIN** |
| C2 | G_r80, 24, two-centre | $100\lvert X_3-1\rvert$ | 1.8808 (`stage2b/verdict.csv:37`) | 1.9 | 1.918827833e-02 | 1.833876e-03 | 1.355e-06 | **1.835231e-03** | **0.0956433** | [1.8789837476, 1.8826469521] | **BOUND-BELOW-MARGIN** |
| C3 | G_h16, 36, origin | $100(X_2-1)$ | 1.0881538 (`stage2/verdict.csv:113`) | 1.1 | 0.011846221 (committed) | — | — | — | — | — | **NOT-RUN (operational)**, by design (PREREG §3, §6) |

- **NO** (C1 and C2 rows). Command: `python3 -I sim/lab/b6d/alg_bound_s5a_t1226-4862d7/combine5a.py data/lab/b6d/alg_bound_s5a-t1226-4862d7/raw data/lab/b6d/alg_bound_s5a-t1226-4862d7`. Output: `bounds.csv` and `combine_stdout.txt`. The ratio column is the exact quotient of the two printed strings.
- **D.** Premises: Lemma 1, Corollary 2 and Proposition 3 of the stage-1 REPORT (t1224-4a0c60 §3), re-checked per matrix (§4). Under these, each enclosure lies strictly on the committed side of its threshold: $hi<1.1$ for C1 and $hi<1.9$ for C2. So the committed HOLDS verdicts of these two rows are not changed by algebraic plus evaluation error of these discrete systems. Scope: those two rows only.
- **NO.** C1's margin from the reproduced double estimator, 0.013390035 (`%.8g`), equals the committed margin string. C2's exact margin, 0.019188278 pp, is within half a unit of the committed `1.9 − 1.8808 = 0.0192`. Its 4-dp round-down is `0.0191`. That is a display difference, and the gate is the preregistered half-unit test (`repro.csv`, last row).
- **NO.** In absolute size both bounds (≈1.6e-3 and ≈1.8e-3 pp) are below the largest earlier certified $B_{tot}$ (S1, 8.464364e-3 pp). As ratios to margin, C1 (0.118) and C2 (0.096) lie between S3 (≈0.04) and S1 (0.32). **No transfer to other cells is implied** (synthesis L9).

## 3. Routes, and the exact differences from the committed combiners

**NO.** The tool sources are byte-identical to the committed versions, checked before the seal and again after the runs (`tool_hashes.txt`). The files are `algb2.cpp` `de89d8f0…2924`, `qdiag.cpp` `ad84d2f7…0cfb`, `algb.cpp` `74c4f5d1…f04d`, solvers `2f876b86…b4a4` and `6e55f910…72f5`, and combiners `run_algb2.py` `41872d25…12f0` and `combine.py` `084828f4…a0b3`. No tool source was copied or changed.

**C1 (stage-2 route, MA inherited).** `combine.s3()` from stage 3 wraps the stage-2 S2 logic, so stage-3 rule 1 applies: $Q_{tot}$ is compared via the qdiag `CK` field 17. $X_2$ does not use $Q_{tot}$ at all, so this is an extra reproduction check. Only cell and solve tables were substituted (`combine5a.py`, `SUB_S2`, `SUB_S3`), and every substitution's count is asserted.

**C2 (stage-1 route, exact-rational stage-3 implementation, MA inherited).** This uses `combine.s1()`. Beyond relabelling (grid id, ladder lines 65/67/69/63, dims 320×641, verdict row :37), four substitutions are not pure relabelling. All four were disclosed in the sealed PREREG §3 and §5 before any evaluation. Substitutions 1–3 change no premise and no gating check of the bound itself. Substitution 4 is weaker than that, as stated there:

1. The margin orientation is $1.9-100(X_3-1)$ for a HOLDS cell. The enclosure-side assertion becomes `hi < 1.9`, and $X_3>1$ is still required.
2. The committed-margin string test `== "0.0263"` (an S1-specific string) is replaced by the half-unit test against `1.9 − 1.8808`.
3. `stage2c/tolerance.csv` has no G_r80 row. The `X3_1e-11` derived-string check is therefore replaced by two checks: the `%.4f` verdict-string check (`1.8808` reproduced), and equality of $X_3$ computed from the committed strings and from the regenerated strings (`1.0188081172166361` both).
4. For the same reason, the stage-3 proxy-falsification test (iv) has **no input**. It is reported as `NOT AVAILABLE`, which is not a pass. **It is an unavailable inherited safeguard, not a removed premise.** In stage 3 the test was gating (stage-3 PREREG §4, "Controls (gating)", item (iv)). There, the committed `combine.py` (lines 902–905) rejects a bound smaller than the observed 1e-11→1e-13 change as falsified. For C2 that rejection mechanism is absent, so C2 has one fewer independent empirical check than stage-3 S1 had. In that sense the substitution removes a way a certificate could have been *refused*.
   - **D** (premises: the stage-1 Lemma 1, Corollary 2 and Proposition 3). The proxy is not among the premises of the barrier or the DWR bound. Its absence leaves the mathematical validity of $B_{tot}$, given those premises, unchanged.
   - What is lost is a falsification check on the implementation. It is not part of the proof.
   - This limitation was preregistered: PREREG §3 states the replacement, and §5 lists (iv) for C2 as non-gating and NOT AVAILABLE.
   - It is recorded as a limitation of C2 in §10, and it qualifies the C2 wording proposals in §8.

**MA (inherited from stage-3 PREREG §4).** The stage-1 tool prints no `EVAL` record, so the F evaluation-rounding allowance for C2 is the uncertified constant `F_EVAL_UNCERT = 1e-10` (absolute, on $F_{ext}\approx-0.089$). Its effect on C2 is part of the 1.355e-06 pp $B_{eval}$. That is about 7e-5 of the margin. The C2 certificate is therefore conditional on this allowance, exactly as stage-3 S1 was.

## 4. Premises, reproduction, controls

- **NO (reproduction).** All 34 reproduction checks in `repro.csv` succeeded (`match=1`). There are 34 data rows plus a header: 13 for C1 and 21 for C2.
  - 33 checks are exact string-equality comparisons, and every committed stopped-iterate string is among them.
  - The one remaining check, the last C2 row, is the preregistered half-unit margin-consistency check. It compares the committed displayed margin `0.0192` with the 4-dp round-down `0.0191` of the exact estimator margin 0.019188278 pp, using $|{\rm margin}-(1.9-1.8808)|\le5\times10^{-5}$ (§2). It is not a byte comparison.
  - (Revision r1 correction. The original text said "35 rows, all byte for byte"; that counted the header and treated the half-unit check as a byte match.)
  - C1: `E_tot, F_ext, F_raw, n=19138, max_update, res_max, Lr, S1_omega, S1_C_1d`, the signed and |·| estimator strings `1.08661`, the margin `0.013390035`, and `Q_tot` from qdiag.
  - C2: for R=23, 24, 25, `E_tot, F_ext, F_raw, n (22145/21690/21353), max_update, res_max`, plus the `1.8808` verdict string.
- **NO (premises, `premise_checks.csv`).** All four matrices have 0 unassigned rows, 0 positive off-diagonals and 0 non-positive diagonals (Z-matrix with positive diagonal). Both barriers are certified, the norm barrier is certified, and σ̂ lies in [0,1].
  - C1: barrier `slack_min=8.115558e-14>0`, `v_min=8.0488e-07`, `v_max=1.810158e-06`; $\|A^{-1}\|_\infty\in[3.805826\times10^4, 5.092962\times10^4]$.
  - C2: `v_max≈2.457e-06`; $\|A^{-1}\|_\infty\in[5.23\times10^4, 6.72\times10^4]$.
- **NO (controls, `controls.csv`).** These all pass:
  - (i) assembly against the solver residual;
  - (ii) three manufactured-solution (MMS) componentwise cases per solve, and MMS-DWR for every functional;
  - (iii) the shifted-barrier, understated-norm and half-barrier negative controls, all rejected;
  - the DWR sign flip, rejected wherever discriminating (E_tot case 0 for both cells);
  - GRADCHECK of E/F identities at amplitudes 1e-4 and 1e-6, with the linear-only negative control rejected (C1 `GC_ref_two36`, C2 `GC_S1_R24`);
  - ratio monotonicity over 300 random box points;
  - raw-record validation, status-record enforcement and the literal-equality re-check.
- **Limitation (not a pass).** The DWR sign flip is non-discriminating in 8 of 9 C1 cases and 15 of 18 C2 case-functional pairs, as in earlier stages.
- **NO (iv, non-gating).** C1: $B_{tot}=1.584\times10^{-3}$ pp is below the committed cap-5000→converged change of 0.011492236 pp (`stage2/verdict.csv:13`), which is CONSISTENT. Certified `v_max=1.81e-6` against the solver's `sigma_err_est=3.89e-8`. The barrier is about 46× more conservative than the heuristic, as in earlier stages. C2: not available (§3).
- **NO (fail-closed regression, revision r1, `combiner_regression.txt`).** 30 mutations plus the baseline, 0 failures, exit 0. Command: `python3 -I sim/lab/b6d/alg_bound_s5a_t1226-4862d7/regress5a.py data/lab/b6d/alg_bound_s5a-t1226-4862d7/raw $LAB_SCRATCH/r1/reg`.
  - **Baseline.** The baseline is checked against expectations *fixed in the script*, not read from the observed baseline: C1 = C2 = BOUND-BELOW-MARGIN and C3 = NOT-RUN. The baseline `bounds.csv`, `repro.csv` and `premise_checks.csv` must also be byte-identical to the committed files. Both conditions hold.
  - **Suppression invariant (every case).** A cell whose verdict is not BOUND-BELOW-MARGIN or BOUND-EXCEEDS-MARGIN has all numerical fields (Xhat, margin, B_alg, B_eval, B_tot, enclosure, proxy) empty in `bounds.csv` and in stdout, and no numeric `B_tot` in its `controls.csv` rows. No case leaks.
  - **NOT-CERTIFIED (exactly) for the targeted cell:**
    - REPRO digits: one per main file (C1 `ref_two36` F_raw and E_tot; C2 R23 E_tot, R24 F_ext and E_tot, and R25 E_tot, the last added in r1);
    - a qdiag Q_tot digit;
    - barrier `ok=0` or a positive off-diagonal;
    - GRADCHECK `passF=0` or `q_le_qbar=0`;
    - MMS `pass=0` or NEG `rejected=0`;
    - a missing status file.
  - **NOT-RUN (exactly):** alarm exit 142, literal `exit=1` (r1: `S1_R23`, `ref_two36`, `qdiag_ref_two36`), and a failed gate (m23, which now requires NOT-RUN).
  - **BOUND-EXCEEDS-MARGIN (exactly):** an inflated DWR ρ. This shows the margin comparison is live.
  - **Not certified, either category accepted:** a missing WALL record, a missing GRADCHECK file or a missing output (D1).
  - **Untouched cells** keep their fixed baseline verdict wherever stated.
- **NO (meta-controls on the regression, `regression_meta_controls.txt`).** These show that the regression itself can fail.
  - **(A)** The reviewer's corruption: on a scratch copy of `raw/`, set both decisive `DWR:F_ext` ρ values (`ref_two36`, `S1_R24`) to 1e-2. Result: `BASELINE,FAIL` (verdicts BOUND-EXCEEDS-MARGIN, `bounds.csv` byte mismatch), `SUMMARY,30 mutations + baseline,25 failures`, exit 1.
  - **(B)** Replace `combine5a.suppress` by the identity, which reproduces the pre-r1 combiner. Result: 19 leak failures, among them m01, m02, m11, m25 and m29, and exit 1. Commands are in the sim README.

**Deviation D1 (disclosed; it cannot add a certificate).** The first regression run reported 4 failures (`combiner_regression_first_run.txt`), for m05, m06, m15 and m19. In each, the targeted cell was correctly not certified, but the *untouched* cell also lost its certificate. The cause is that the combiner's status wrapper deliberately attributes status-evidence errors to both cells ("exit=0 but output missing/empty or without WALL"). That is fail-closed. The expectation "untouched cell unchanged" was a non-preregistered addition in the new regression script. PREREG §5 requires only that the affected cell is not certified. I removed that expectation for those four mutations only. The combiner was not changed by D1. The original failed-run receipt is kept unchanged. The zero-failure 24-mutation run that followed D1 is kept as `combiner_regression_r0.txt`. It is superseded by the r1 run, because the review showed that its baseline check was not independent of the observed baseline.

**Deviation D2 (revision r1, after the review; disclosed; it can only remove certificates or output).** The cross-provider review found two problems (F1, F2).
- **F1.** The combiner still printed $B_{alg}$, $B_{eval}$, $B_{tot}$ and the enclosure for cells that were NOT-CERTIFIED because reproduction had failed.
- **F2.** The regression took its baseline expectation from the observed baseline, and lacked the R25 REPRO and literal `exit=1` mutations required by PREREG §5.

Changes:
1. `combine5a.py` gains `suppress()`.
   - (a) It independently re-checks that each certified cell has at least one reproduction row and that all its rows have `match=1`. If not, the verdict is forced to NOT-CERTIFIED.
   - (b) For every cell without a bound verdict, it blanks all fields derived from the iterate and masks `B_tot` values in that cell's controls.
   - It never changes a NOT-CERTIFIED or NOT-RUN verdict into a bound verdict. In the baseline it is a no-op: all five committed outputs are byte-identical.
2. `regress5a.py` gains:
   - fixed baseline expectations and byte comparison;
   - mutations m25–m30;
   - exact categories for m10, m18 and m23;
   - the suppression invariant.

PREREG §5 is unchanged. These changes implement it more completely; they do not amend it.

## 5. Runtime

**NO.**
- The gate was evaluated at 08:17:37Z with 52.38 min remaining (≥ 35 required): START.
- One batch of seven parallel processes ran from 08:17:37Z to 08:26:11Z. All exited 0, and none came close to the 1200 s alarm.
- Tool WALL: C1 285.34 s; C2 513.04, 508.02 and 496.99 s.
- Total certificate compute was about 8.6 min, against the 25 min cap.
- Source: `runs.json`, `raw/stamps_s1.txt`.

## 6. C3 (G_h16 R0=36 origin X2): measured-throughput projection and stage-5b plan

- **H (projection).** The model is wall ≈ $k\,N\,n$, with $N$ nodes and $n$ the committed solver iterations. $N_{h16}=400\,400$ and $n_{h16}=40\,892$ (`stage2/ladder.csv:19`). The measured $k$ for `algb2` on this host is:
  - 9.09e-8 s (C1, G_ref, 7 processes in parallel), projecting about 1490 s;
  - 6.97e-8 s (stage-2 G_r52, 2 in parallel), projecting about 1140 s;
  - 7.41e-8 s (stage-2 G_h32, 3 in parallel), projecting about 1210 s.

  The projected single-process wall is therefore **≈1100–1500 s**. This is a hypothesis: it assumes that the barrier and adjoint sweep counts grow like the solver's $n$. The adjoint is capped at 80 000 sweeps (`algb2.cpp:379`). On G_ref the E_tot adjoint already needed 60 000. On G_h16 it may hit the cap. That would not invalidate the certificate ("any z is admissible"), but it would enlarge the DWR remainder and hence $B$. Whether $B<0.011846$ pp on G_h16 is **OQ**.
- **H (stage-5b plan).** Under the preregistered criterion (port needed if projected wall > 1800 s), stage 5b does **not** need a checkpoint-capable port of `algb2`. It can run G_h16 R0=36 (`algb2 64 80 0.16 two 36`, plus GRADCHECK and qdiag) as one foreground batch under an alarm of about 2400 s. That fits a 60-min invocation if the gate requires ≥ 45 min. The margin of the projection is thin: the upper estimate is 1490 s against a 1800 s criterion. A 5b preregistration should therefore keep a drop rule to NOT-RUN, or decide on the port if the gate cannot be met. The stage-3 attempt at G_h16 with the *other* tool (`algb`, two-centre, three processes) exceeded 1200 s, and stage 4b measured about 1580 s per process. That is a different tool and a different system, so it is context only.
- **H (load-sensitivity caveat, revision r1, review F5).** The projection depends on concurrent load. The reviewer's independent re-run of the same batch, with the repository checks running at the same time, measured C1 WALL = 413.63 s. Under the same sealed scaling that gives $413.63\times\frac{400400\times40892}{164096\times19138}\approx2156.5$ s, which is **above** the 1800 s criterion. This is a DERIVATION from the reviewer's reported number; I did not re-measure it. The stage-5a criterion stays as sealed. Its outcome (no port needed) is therefore conditional on an unloaded host.
  - **Planning recommendation for 5b:** run G_h16 with no competing jobs, and run the repository checks only after the batch ends.
  - Alternatively, preregister the checkpoint port if comparable contention cannot be excluded.
  - Either way, keep a per-process alarm with a drop rule to NOT-RUN.

## 7. Coverage consequences under the synthesis's sealed rule (t1225-35a8c1 PREREG §3.4)

| verdict row / aggregate | before (synthesis) | after this stage (derived, not promoted) |
|---|---|---|
| `stage2/verdict.csv:107` (G_ref, 36, origin, X2, HOLDS) | UNCERTIFIED, MODERATE | the row is the committed source of a BOUND-BELOW-MARGIN certificate (s5a C1); it meets the rule's CERTIFIED-BELOW-MARGIN condition |
| `stage2b/verdict.csv:37` (G_r80, 24, two-centre, X3, HOLDS) | UNCERTIFIED, MODERATE | same, via s5a C2 |
| `stage2/verdict.csv:113` (G_h16, 36, origin, X2, HOLDS) | UNCERTIFIED, MODERATE | unchanged (C3 NOT-RUN); still the only uncertified MODERATE L8 cell |
| `stage2/verdict.csv:117` origin X2 **BOUND-HOLDS** aggregate (12 constituents) | not covered (1/12: S2) | **still not covered**: 2/12 certified (S2, C1). A HOLDS aggregate needs all 12 |
| `stage2b/verdict.csv:40` two-centre X3 **BOUND-FAILS** aggregate | covered (P1, S1 exceeding cells) | unchanged. C2 is a certified HOLDS constituent, which a FAILS aggregate does not need |

- **D** (premises: the sealed rule and these verdicts). Each certificate covers only its own verdict row. No coverage status is changed in any committed coverage file. This task edits no draft and no register.
- **NO.** In the synthesis `coverage.csv`, no other row shares the (grid, R0, exterior, quantity) key of C1 or C2.

## 8. Wording proposals (NOT applied; for a later correction-only task)

- **P-a** (synthesis inventory proposals that list "five certified cells: P1, S1–S4"): replace the list with "seven certified cells: P1, S1–S4 (t1224-4a0c60, t1225-03ddfb, t1225-91c627, t1225-a6a97b), and G_ref R0=36 origin X2 and G_r80 R0=24 two-centre X3 (t1226-4862d7)". Keep "solver algebraic plus evaluation error of these finite-grid discrete systems does not change these cited verdicts", and keep "not bounded" for all other solves. Add the per-cell condition that already applies to S1: "for the two-centre stage-1-route cells (S1 and G_r80 R0=24 X3), conditional on the inherited, uncertified force-evaluation allowance `F_EVAL_UNCERT = 1e-10` (stage-3 PREREG §4)".
- **P-b** (B6D-11, B6D-20, B6D-28 status): **keep "partly answered"**. G_h16 R0=36 origin X2 is still uncertified, the origin X2 and X3 HOLDS aggregates are not covered, and the joint-limit inputs are not propagated.
- **P-c** (synthesis L8 and the §7 OPEN_QUESTION): a later edit could read: "Of the three MODERATE cells, G_ref R0=36 origin X2 and G_r80 R0=24 two-centre X3 are certified BOUND-BELOW-MARGIN (t1226-4862d7: $B_{tot}$/margin = 0.118 and 0.096). The G_r80 certificate is conditional on the inherited, uncertified force-evaluation allowance of 1e-10 (stage 3), and the stage-3 tolerance-proxy check was not available for it. G_h16 R0=36 origin X2 remains uncertified." Any such sentence must keep the N3 scope, algebraic plus evaluation error only, and must keep the per-cell conditions.

## 9. Model-assumptions register (neutrality standard §3)

### Model assumptions register — B6d σ-system algebraic-error certificate, stage 5a (this report)
| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Not assessed here. These are A–B M-FLS two-field solitons taken as given. | NOT APPLICABLE (certificate of a numerical system) | v1.0 / `Faza_A_B…` (register §4.1) |
| Mathematical model | Discrete linear σ system $A\sigma=b$ with ψ frozen, from the committed solvers | `IMPOSED` (inherited committed model) | stage-1 PREREG §1 |
| Discretization | Axisymmetric FV grids G_ref (256×641, h=0.25), G_r80 (320×641, h=0.25) | `COMPUTATIONAL` | `stage2/ladder.csv:99`, `stage2b/ladder.csv:63-69` |
| Regulator / cutoff | Finite box Lrho=64 or 80, Lz=80 | `COMPUTATIONAL` (not bounded here) | same |
| Boundary conditions | Origin-centred (C1) or two-centre Robin (C2) exterior rows | `COMPUTATIONAL` | solvers `2f876b86…`, `6e55f910…` |
| Other numerical choices | SOR, cap 1e6, stopping 1e-11; double precision; clang -O3, default contraction; certificate: M-matrix barrier + DWR with certified remainder, exact-rational combination; `F_EVAL_UNCERT=1e-10` (C2, MA) | `COMPUTATIONAL` | PREREG §3 |
| Excitation ladder X0–X5 | Not assessed: the certificate concerns linear-solver error only | NOT APPLICABLE | — |
| Geometric facets | dimensionality, background: `IMPOSED` (inherited); none assessed here | NOT APPLICABLE | — |
| Result type | Conditional construction: a rigorous error enclosure, conditional on the premises of §4 and on the inherited MA | | |
| Scope sentence (N3) | "This result holds for the committed discrete σ systems of G_ref R0=36 origin X2 and G_r80 R0=24 two-centre X3, and bounds only algebraic plus floating-point evaluation error." | | |

## 10. Negative results, limitations, open questions

- **NO (negative or limiting).** Proxy test (iv) for C2 is not available, because there is no stage-2c 1e-13 re-solve for G_r80. This inherited, stage-3-gating falsification safeguard is therefore absent for C2 (§3 item 4). The revision-r1 review found that the original combiner leaked numerical bounds for non-certified cells, and that the original regression could pass with wrong baseline verdicts. Both are fixed (D2), and the baseline results are unchanged. The DWR sign-flip negative control is non-discriminating in most cases. C2's F evaluation allowance is the uncertified constant inherited from stage 3.
- **OQ.** The algebraic error of G_h16 R0=36 origin X2 relative to its 0.011846 pp margin: stage 5b.
- **OQ.** The 10 uncertified constituents of the origin X2 HOLDS aggregate, and 11 of the origin X3 one.
- **Not claimed.** Nothing here bears on discretisation, box or continuum error, on the joint-limit verdicts, or on the physical hypothesis. A BOUND-EXCEEDS-MARGIN or NOT-RUN result would not have been evidence against a verdict, and none occurred for C1 or C2.

## 11. Repository checks (scratch copy of the tree; summary lines only)

See `data/lab/b6d/alg_bound_s5a-t1226-4862d7/repo_checks.txt`: `make verify` SUMMARY 30 passed, 0 failed; `make replay-check` exit 0, 82 passed, 0 failed, boundary self-test 11/11, --self-test-fail exit 1 as required; `make stage0-verify` VERIFIED OK, both optimization levels, negative corruption control passed.

Revision r1: the three checks were not re-run. None of the files changed in r1 is read by them: `grep` for `data/lab`, `sim/lab` and `alg_bound_s5a` finds 0 matches in `sim/verify_regressions.cpp`, `sim/replay_f1_h1_i1_fixed_tqli.cpp` and `benchmarks/j2/generate_fixtures.py`. The runner re-runs all three at integration.
