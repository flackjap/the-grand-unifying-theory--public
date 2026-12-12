# B6d stage 2d: completed joint (L,h) ladder of X3 at R0=24 under both exterior conditions, and the finite-box error order

**Status:** revision r2 (task t1212-999423, continue_from t1212-65899e) after the cross-provider review of r1 (reviewer: codex, verdict "reject", findings F1–F5 listed in §0). r1 was itself a revision after an earlier review whose findings were also numbered F1–F5. In this report, "F*n*" without a qualifier means the r1-review finding. **Date:** 2026-12-12.
**Revision r2 changes (no new solve; no change to any data row, threshold, extrapolation form, uncertainty definition U, verdict category, grid set or imported scoring function):** a dated second correction of the derivation (§6.3) that supersedes the O(L⁻³) part of §6.1 and §6.2; an unconverged ladder cell is now reported as OPERATIONAL with exit 4; the gate is certified only from all eight comparison rows; 11 committed fail-closed controls (`fresh_controls.csv`); a quadrature check of the weighted flux identity (`flux_check.csv`); `summary.txt` wording for the order comparison (three descriptive lines; verdict lines byte-unchanged); a repository-root manifest; and repository checks run in a scratch copy (§12).
**Revision r1 changes (2026-12-12; no new solve; no change to any data row, threshold, estimator or verdict):** a dated correction of the §8 derivation (§6.2, findings F1, F2); explicit archive and fresh-run modes in `analyze` (§7 DV5, finding F3); producing commands and the Python version for numerical statements (F5); wording of the BC result as consistency under the frozen rule (F5); re-run repository checks on the final tree (§12, F4). `PREREG_STAGE2D.md` is unchanged, and its hash still verifies. Its §8 predictions remain the historical pre-registered record.
**Pre-registration:** [`PREREG_STAGE2D.md`](PREREG_STAGE2D.md), SHA-256 `436de593e0f3e2b9d902c3147ea43d5158a3688508c754c702e34a0e979a0643`. It was frozen at 08:48:29Z, before the build (08:48:33Z, first row of `timing.csv`, which also records the hash) and before the first solve (gate, 08:48:34Z).
**Code and data:** `sim/lab/b6d/stage2d/run_stage2d.py`, `sim/lab/b6d/stage2d/README.md`, `data/lab/b6d/stage2d/`.

**Scope (N3), applies to every statement below unless it says otherwise:** the in-phase S1+S1 constrained adiabatic superposition of M-FLS with only σ relaxed (not a stationary two-body solution, not gravitational dynamics), at $R_0=24$, on the nine axisymmetric finite-difference grids $(L_\rho,L_z)=s(64,80)$, $s\in\{1,1.25,1.5\}$, $h\in\{0.25,0.20,0.16\}$, with the unmodified red-black SOR solver `sim/lab/b6d/stage2b/e7_two_body_b6d_bc2.cpp`, the analytic two-monopole tail in $F_{\rm corr}$, and two **computational** exterior conditions for σ: origin-centred Robin (`or`) and two-centre Robin (`tc`). Neither condition is the correct one (B6D-19). Nothing here concerns gravity, a continuum force law, other configurations, other model classes or the foundational Dynamic-Space Hypothesis.

Labels: [EST] ESTABLISHED, [MA] MODEL_ASSUMPTION, [DER] DERIVATION, [CC] CONDITIONAL_CONSTRUCTION, [NUM] NUMERICAL_OBSERVATION, [HYP] HYPOTHESIS, [OQ] OPEN_QUESTION.

## 0. Response to the review of r1 (t1212-65899e; reviewer codex, verdict reject)

| ID | Sev. | Finding (short) | Disposition | Where |
|---|---|---|---|---|
| F1 | major | The quadrupolar Robin residual cannot produce the O(L⁻³) uniform response used in §6.1–6.2. With the weighted flux identity, δE = O(L⁻⁵). | **Fixed (accepted).** The finding is correct. §6.3 is a dated correction: it uses the weighted identity $2\delta E=\oint(\varphi-e)G\,dS$ and the exterior cancellation $\oint\Phi G\,dS=0$, which give δE = O(L⁻⁵) and a vanishing O(L⁻³) central response for both conditions. It separates the boundary-scale error from the response near the sources and carries the total origin quadrupole, including induced moments. The leading integrated-stress coefficient is left **open** (premise N4). The r1 uniform-mode table (§6.2) is relabelled as a diagnostic of the superseded approximation. The register text (§11) is updated. The identity is checked by quadrature (`flux`). `PREREG_STAGE2D.md` is unchanged. | §6.2 (relabelled), §6.3, §11, `flux_check.csv` |
| F2 | major | Fresh analysis gave an unconverged cell a bare NOT-EXTRAPOLABLE and exited 0. | **Fixed.** An unconverged ladder cell (new or reused) is added to the `OPERATIONAL:` line as `NOT-CONVERGED`, and `analyze` exits 4. The frozen `Xcell`/`extrapolate`/`verdicts` are unchanged. The reviewer's single-field mutation (`converged` 1→0 on `S150_H16__two_25__two__tol1e-11`) is control case 5 in `fresh_controls.csv` (exit 4, marker found). | `run_stage2d.py` `cmd_analyze`; `fresh_controls.py` |
| F3 | major | The r1 author run created transient files outside scope and outside scratch (`sim/lab/b6d/stage2c/__pycache__/`, `sim/verify_regressions`, `sim/replay_f1_h1_i1_fixed_tqli`). | **Fixed for r2; the r1 violation is recorded (DV7, DV8).** It must be recorded in the integration decision, and this report cannot undo it. In r2 the repository checks were built and run in a scratch copy (`$LAB_SCRATCH/repo_copy`). All Python ran with `-IB` and the driver sets `sys.dont_write_bytecode`. After the r2 run, `sim/lab/b6d/stage2c/` holds only `README.md` and `run_stage2c.py`, and neither `sim/verify_regressions` nor `sim/replay_f1_h1_i1_fixed_tqli` exists in the workspace. | §7 DV8, §12 |
| F4 | minor | Fresh analysis accepted a gate file that held only `SUMMARY,,PASS`. `gate` did not exit non-zero on FAIL. | **Fixed.** `gate_valid` requires the header, exactly the 8 expected job rows in order (each `IDENTICAL` against `data/lab/b6d/stage2c/ck_rows.csv` with 43 fields and no differing field) and exactly one `SUMMARY` PASS row. It is used by `analyze`, `pilot` and `ladder`, and `gate` now returns 1 when this fails. Four gate mutations are in `fresh_controls.csv`: summary-only, header plus summary, one row DIFF, one row dropped. All give exit 1. | `run_stage2d.py`; `fresh_controls.py` |
| F5 | minor | The signed tail integral was given as a positive value. The summary printed "asymptotic leading order 2" without the charge-mismatch condition. | **Fixed.** §6.2 now gives the signed tail ($-2\pi C'^2/L_r^2$, solver $-2\pi C^2/L_r^2$, force bias $+2\pi(C'^2-C^2)/L_r^2$). The `summary.txt` order lines now say "historical pre-registered prediction … leading order 2 only if the limiting charge mismatch is nonzero (premise N2, open)". Only these three descriptive lines changed; the verdict lines are byte-identical. | §6.2, `summary.txt` |

## 1. Verdict table

| Item | Result | Label |
|---|---|---|
| Reproduction gate (S125_H25, 8 solves, string identity) | **PASS** (8/8 IDENTICAL, 43 fields each) | [NUM] |
| Discriminating control C1–C4 (imported stage-2c code) | **PASS**. `control.csv` is byte-identical to the committed stage-2c `control.csv` | [NUM] |
| Ladder completeness | 9/9 cells converged per condition (operational shortfall: none) | [NUM] |
| Sub-verdict tc | **UNDECIDED**: $x^\infty-1=+1.9194$ pp, $U=0.0303$ pp, interval [1.8891, 1.9497] pp straddles 1.9 | [NUM] |
| Sub-verdict or | **UNDECIDED**: $x^\infty-1=+1.9234$ pp, $U=0.0951$ pp, interval [1.8283, 2.0185] pp straddles 1.9 | [NUM] |
| **X3 limit verdict** | **UNDECIDED** (scientific: both conditions extrapolable, both intervals straddle 1.9%) | [NUM] |
| **BC comparison** | **BC-CONSISTENT-LIMIT**: $\lvert\Delta\rvert=0.0040$ pp, $U_{\rm tc}+U_{\rm or}=0.1254$ pp, ratio **0.032** | [NUM] |
| q vs derived order (descriptive, non-binding) | tc: $q=1.949$ vs pre-registered 2.000, within 0.5. or: $q=3.992$ vs pre-registered 2.931, **not** within 0.5. r2 (§6.3, post hoc): the O(L⁻³) origin term was wrong; corrected BC-specific order 4 under premise N4 (coefficient not derived) | [NUM] + [DER] |
| Solve budget | 964.0 s of 1800 s; largest command 475.8 s (< 720 s) | [NUM] |

Every [NUM] in this table comes from `python3 -I sim/lab/b6d/stage2d/run_stage2d.py analyze --archive` (→ `summary.txt`, `extrapolation.csv`, `ladder.csv`, `control.csv`). In r0 the same outputs were produced by fresh-run `analyze` with `B6D2D_OUT` at its default, and the bytes are identical. Its inputs are the committed stage-2d `ck_rows.csv`, `gate.csv`, `timing.csv` and `derivation.csv`, the committed stage-2c `ladder.csv` (six grids) and `tolerance.csv` ($u_{\rm alg}$). The gate and budget rows come from `gate.csv` and `timing.csv`. These were written by the `gate`, `pilot` and `ladder` commands (README, "Exact order used"). The committed outputs were produced with Python 3.14.8. Under Python 3.9.6 all outputs are byte-identical except the `quad_check` round-off diagnostic in `derivation.csv` (README).

## 2. Reproduction gate

- **[NUM]** `run_stage2d.py gate` re-ran the 8 S125_H25 solves (both conditions). All 42 CK fields other than `wall_s`, plus the S1 fields, are string-identical to the stage-2c `ck_rows.csv` rows of the same job (`gate.csv`, SUMMARY PASS, wall 21.6 s). The build (same flags as stage 2c) therefore reproduces the committed stage-2c solves on this machine, and the six reused stage-2c grids and $u_{\rm alg}$ are used as committed (task assumption).

## 3. Pilot and budget

- **[NUM]** Pilot S150_H16 `two` $R=25$ `bc=two`: $t_p=76.38$ s, converged, 64074 iterations. Projected $T_{\rm proj}=479.1$ s with 98.2 s used, so **GO** (`pilot.csv`, written by `run_stage2d.py pilot`; read back with `cat data/lab/b6d/stage2d/pilot.csv`).
- **[NUM]** Command wall times (`timing.csv`, written by the `gate`, `pilot` and `ladder` commands; listed by `awk -F, '$2=="__command__"{print $1,$4}' data/lab/b6d/stage2d/timing.csv`): gate 21.6 s, pilot 76.6 s, S125_H16 156.0 s, S150_H20 234.0 s, S150_H16 475.8 s. Total **964.0 s** ≤ 1800 s (last line of `summary.txt`, from `analyze --archive`). No command was killed and none was skipped (no `killed=True` or `__skipped__` row in `timing.csv`). At most 4 concurrent solves. All commands ran in the foreground. Wall times are machine-dependent. The reviewer's independent rerun took 1113.0 s in total.
- **[NUM]** The cost model underestimated S150_H16 by about 2× (projected 229 s from the §5 formula with $t_p$ above, actual 475.8 s). This is a sizing observation only. The pre-registered budget was not exceeded.

## 4. Completed 9-cell ladder: $100(X_3-1)$ in pp, tc | or

The three new grids are marked *; the rest are the committed stage-2c rows. Source: `ladder.csv` / `summary.txt`.

| s \ h | 0.25 | 0.20 | 0.16 |
|---|---|---|---|
| 1 | +1.9015 \| +1.5175 | +1.9174 \| +1.5340 | +1.9263 \| +1.5433 |
| 1.25 | +1.8814 \| +1.7221 | +1.9012 \| +1.7420 | *+1.9131 \| +1.7540 |
| 1.5 | +1.8703 \| +1.7929 | *+1.8921 \| +1.8148 | *+1.9056 \| +1.8283 |

**[NUM]** (`analyze --archive` → `summary.txt`, "Per-grid" lines) Per-grid $100(X_3^{\rm tc}-X_3^{\rm or})$: at $h=0.16$ it is +0.3830, +0.1590, +0.0773 pp for $s=1,1.25,1.5$. It is almost independent of $h$ (h=0.25: +0.3841, +0.1593, +0.0774).

## 5. Extrapolation (frozen stage-2c §7 rule, imported unchanged)

| | tc | or |
|---|---|---|
| $p$ (h-step) at s=1, 1.25, 1.5 | 2.617, 2.270, 2.142 | 2.545, 2.256, 2.138 |
| $x_h^\infty(s)-1$ (pp) | 1.9375, 1.9311, 1.9276 | 1.5556, 1.7724, 1.8505 |
| $q$ (L-step) | 1.949 | 3.992 |
| $x_c^\infty$ | 1.0191936851 | 1.0192336007 |
| $\max_s u_h$, $u_L$, $u_{\rm alg}$ (pp) | 0.0220, 0.0082, $1.7\times10^{-6}$ | 0.0222, 0.0729, $1.7\times10^{-6}$ |
| $U_c$ (pp) | 0.0303 | 0.0951 |
| sub-verdict | UNDECIDED | UNDECIDED |

All numbers in this section come from `python3 -I sim/lab/b6d/stage2d/run_stage2d.py analyze --archive` (→ `extrapolation.csv`, `summary.txt`).

- **[NUM]** All six h-steps and both L-steps are admissible (same-sign differences; $p\in[0.5,4]$, $q\in[0.5,6]$). Neither condition is NOT-EXTRAPOLABLE.
- **[NUM]** Both point estimates exceed 1.9% by about 0.02 pp. Both uncertainty intervals include 1.9%, so the frozen rule returns UNDECIDED, not BOUND-FAILS-IN-LIMIT. That the point estimates sit above the bound is **not** a failure verdict.
- **[NUM]** The limits differ by 0.0040 pp against a combined $U$ of 0.1254 pp (ratio 0.032), so **BC-CONSISTENT-LIMIT**. The consistency does not rest only on a large $U$: $|\Delta|$ is also 0.13× the smaller $U$ ($U_{\rm tc}$). The origin $U$ is dominated by $u_L$ (0.073 pp), because its box dependence is about 10× larger.
- **[NUM] (descriptive, no verdict)** $X_1$ and $X_2$ are not extrapolable by the §7 rule under either condition. $X_1$: the h-step at $s=1.25$ has $p\approx0.30$ (tc) or 0.23 (or), outside [0.5,4]. $X_2$: the h-steps at $s=1$ (no order in range) and $s=1.5$ ($p\approx4.6$/4.4) are inadmissible. Fallback S150_H16 values (descriptive): $X_1-1=+0.443\%$ (tc, span 0.024 pp), +0.506% (or, span 0.205 pp); $X_2-1=+0.459\%$ (tc, span 0.010 pp), +0.524% (or, span 0.236 pp). All are far inside the 2% B6c thresholds on every cell. Their h-dependence is at the $10^{-5}$ level, near the flat threshold, where the three-point order is ill-conditioned.
- **[DER]** (premises: the frozen §7 rule; the power-law model in $h$ and $1/s$; the 9 cells above; the reused $u_{\rm alg}$, which is a proxy and not a rigorous algebraic-error bound). *Wording corrected in r1 (F5).* For the tested configuration and ladder, the two frozen-rule limit estimates of $X_3$ at $R_0=24$ are **consistent under the frozen interval comparison**, $|\Delta|\le U_{\rm tc}+U_{\rm or}$. The point estimates are not identical: they differ by 0.0040 pp. Consistency in this sense does not establish that the infinite-domain value is independent of the exterior condition beyond the tested ladder. The rule cannot decide whether $|X_3-1|\le1.9\%$ holds in that limit.

## 6. Derivation of the leading finite-box error order, and the descriptive q comparison

### 6.1 Pre-registered derivation and comparison (historical record, unchanged from r0 except for labels)

The derivation is pre-registered in `PREREG_STAGE2D.md` §8, with premises P1–P6 and steps D1–D5. It is summarized here and not repeated. **Disclosure:** it was written after the six committed stage-2c grids had been seen (PREREG §0). It is not blind to them. **r1 note:** the review (F1, F2) showed that D3 omits a force response of the same order as its numerator term, and that D4–D5 establish only conditional orders. The statements in this subsection that are marked *superseded* are kept as the record of what was pre-registered. §6.2 gives the corrected derivation. The comparison below is therefore a **test of the pre-registered approximation** (the numerator-only uniform-mode estimate plus the linearized tail term). It is not a test of the corrected derivation.

- **[DER] D1** (premise: the solver source, lines computing `E_int_pot` and `E_sig_exact`): `E_int_pot + E_sig_exact` $=\int\sigma\psi^2\,dV$. With ψ frozen, $\delta E=\int\psi^2\,\delta\sigma$ exactly. The σ energy is evaluated as an all-space source integral, so the box truncates no field energy directly.
- **[DER] D3, origin-centred** (premises P1–P6, plus non-degeneracy $\hat e(0)\ne0$): the condition is exact for a monopole about the origin. On the point-pair field it leaves a residual $\propto C'R^2L^{-4}$, the $l=2$ moment. This induces a uniform σ shift $a_0\propto R^2L^{-3}$ at the solitons, so $\delta X_3^{\rm or}=O(L^{-3})$ through $D_1$. *Superseded (F1):* "The $F_{\rm corr}$ side is $O(L^{-4})$." This omits the uniform-mode response of $F_{\rm corr}$, which is $O(L^{-3})$ (§6.2). The uniform-mode coefficient $a_0\simeq I/K$ is an estimate with an unquantified $O(1)$ error.
- **[DER] D4, two-centre** (premises P1–P6): the condition is exact for the point pair with any common $C'$. *Superseded in part (F2):* "Only induced moments leave a residual, $O(L^{-3})$". The BC residual is $O(L^{-4})$ and the observable error is $O(L^{-3})$ only conditionally (§6.2). The amplitude is not derived.
- **[DER] D5, both conditions** (premise: monopole far field of charge $C'=C_{\rm tot}/2$): the analytic tail uses $C_{\rm 1d}$, which gives $\delta X_3=+4\pi C\,\delta C/(L_r^2|F_{\rm corr}|)=O(L^{-2})$. This is an estimator term, independent of the boundary condition. *Superseded in part (F2):* this is the linearized form with $X_3^\infty\to1$, and its order is conditional on a nonzero limiting charge mismatch (§6.2).
- **Pre-registered claims (historical):** tc leading order 2 (D5); or asymptotic leading order 2 (D5), with a BC-specific order-3 term (D3) dominating the tested range. Predicted effective three-point orders: **tc 2.000, or 2.931** (`run_stage2d.py derive` → `derivation.csv`; quadrature control $|B(n{=}4000)-B(n{=}8000)|=3.9\times10^{-15}$ pp under Python 3.14.8, $7.8\times10^{-16}$ pp under 3.9.6).

**Descriptive comparison (non-binding, no verdict):**

| | fitted $q$ | predicted $q_{\rm eff}$ | label |
|---|---|---|---|
| tc | 1.949 | 2.000 | within 0.5 |
| or | 3.992 | 2.931 | not within 0.5 |

| s | observed h-extrapolated $100(X_3^{\rm or}-X_3^{\rm tc})$ (pp) | predicted $B_{\rm or}$ (pp) |
|---|---|---|
| 1 | −0.3820 | −0.3331 |
| 1.25 | −0.1587 | −0.1731 |
| 1.5 | −0.0771 | −0.1010 |

- **[NUM]** (`analyze --archive` → `summary.txt`; `correct` → `derivation_correction.csv`, row `q_obs`) The pre-registered approximation gets the sign of the origin-vs-two-centre gap right, and its magnitude to within 9–31%. That is a magnitude comparison only. The observed gap falls off faster than $L^{-3}$: its own three-point order on these values is 3.92 (the stage-2c `order_p` applied to the three gap values). The pre-registered approximation's order prediction for the origin condition is **not supported in the tested range**. This does not touch any verdict.
- **[NUM]** (`derive` → `derivation.csv`; `analyze --archive` → `extrapolation.csv`) The tc fitted order (1.95) is close to the D5 order 2. The linearized D5 magnitude (0.0113, 0.0072, 0.0050 pp at $s=1,1.25,1.5$) is about 60% of the fitted tc excess over $x^\infty_{\rm tc}$ (0.0181, 0.0117, 0.0082 pp, from §5). This is a magnitude comparison between an estimated term and a fitted drift. It is not an attribution (§6.2).
- **[HYP]** Candidate reasons for the origin mismatch, none tested: (i) the neglected coupling of interior $l\ge2$ modes into the Robin flux balance changes the effective coefficient; (ii) the next term $O(R^4L^{-5})$ is not small at $R/(2L_\rho)\approx0.19$ and partly cancels the $L^{-3}$ term; (iii) $\hat e(0)$ is smaller than the uniform-mode estimate. The derivation fixes the order only under the non-degeneracy premise and does not fix the pre-asymptotic mixture.
- **[DER]** (premises: D3–D5): if the power-law premise of the §7 L-step is read as one dominant power, the derivation predicts that this premise is only approximate for the origin condition. Two terms of different order and opposite sign (D3 negative, D5 positive; r1: each conditional on N1 and N2 respectively, §6.2) contribute, so the fitted $q$ is an effective order, not the asymptotic one. For tc a single dominant order 2 is consistent with the data.

### 6.2 Dated correction (2026-12-12, revision r1; written after the review and after all data were seen; NOT pre-registered)

> **r2 notice.** The O(L⁻³) uniform-mode parts of this subsection (P7, the δD₁ and δF_corr responses, the combined $c_3$, N1, and the uniform-mode table) are **superseded by §6.3**. The uniform mode $a_0=I/K$ is built on the *unweighted* boundary residual. The weighted flux that controls the central response vanishes (§6.3, `flux_check.csv`). The table is kept only as a **diagnostic of the superseded approximation**, and its 8.5% force-term ratio and $q_{\rm eff}=2.930$ say nothing about the Robin problem. The tail-charge paragraph (F5: now with signs) and the two-centre symmetry paragraph remain valid.

This subsection answers review findings F1 and F2. It does not change any verdict. The numbers come from `python3 -I sim/lab/b6d/stage2d/run_stage2d.py correct` → `data/lab/b6d/stage2d/derivation_correction.csv`. That command reads the committed stage-2c S125_H25 rows at $R=23,24,25$ ($C_{\rm tot}$, $F_{\rm ext}=F_{\rm corr}$, $F_{\rm raw}$), the frozen `a0_origin` quadrature and `extrapolation.csv`. Under Python 3.9.6 and 3.14.8 its output is byte-identical.

**Added premises.**
- (P7) *Uniform-mode response.* Under P1–P6 the boundary-induced error is $e=a_0(R)\,\sigma_\infty+e_{\rm nu}$. $a_0(R)$ is the uniform mode. Since ψ is frozen and the σ equation is linear and homogeneous, the response to a shifted asymptote is $a_0\sigma_\infty$ exactly. $e_{\rm nu}$ is the non-uniform remainder. With $e=C'R^2L^{-3}\hat e(x/L)$ and $\hat e$ even and axisymmetric, $e_{\rm nu}$ varies across the source region only at relative order $(R/L)^2$.
- (P8) *σ-dominance of the midplane stress.* The σ-independent ψ terms of $T_{zz}$ in `e7_two_body_b6d_bc2.cpp` (`Tzz_psi` without the $-\sigma^2\psi^2$ part) are negligible at $R_0=24$ against the σ-dependent terms, because ψ is exponentially small at the midplane. A descriptive check: the point-pair midplane force $4\pi C'^2/R^2$ equals 0.9972 (tc) and 0.9960 (or) of $|F_{\rm corr}|$ at S125_H25, $R=24$ [NUM, `correct`, rows `point_pair_force_over_Fcorr`]. This is consistency only. It does not bound the ψ terms.
- (N1) *Non-cancellation, origin condition.* The combined $L^{-3}$ coefficient $c_3$ defined below is nonzero.
- (N2) *Nonzero limiting charge mismatch.* $C'_\infty\ne C_{\rm 1d}$, where $C'_\infty$ is the far-field charge per centre of the continuum, infinite-box problem.
- (N3q) *Two-centre residual.* The leading even non-monopole moment $Q_{\rm ind}$ of $\varphi_{\rm ind}$ is nonzero. It is **OPEN**: neither its size nor its sign is derived.

**[DER] Boundary-residual order versus observable-error order** (premises P1–P7). Three distinct orders must be kept apart:
1. *Boundary residual:* $G_{\rm or}=(\partial_n+\kappa_{\rm or})\varphi_\infty=C'R^2L^{-4}\hat g(x/L)+O(R^4L^{-6})$ (D3, exact scaling at fixed shape). $G_{\rm tc}=(\partial_n+\kappa_{\rm tc})\varphi_{\rm ind}=O(Q_{\rm ind}L^{-4})$ if N3q holds.
2. *Interior error field:* $e=O(L^{-3})$, one power lower, because the Robin operator scales as $L^{-1}$.
3. *Observable error in $X_3$:* the first-order responses of numerator and denominator, given next. They are $O(L^{-3})$ with a combined coefficient whose non-vanishing is a premise (N1), not a result.

**[DER] First-order response of $D_1$** (premises P1, P2, P6, P7; the `Xcell` estimator $D_1=-[E_Q(R_0{+}1)-E_Q(R_0{-}1)]/2$, whose $Q$-correction is σ-independent because $Q_{\rm tot}$ depends only on the frozen ψ). By D1, $\delta E(R)=\int\psi^2e\,dV=4\pi C'(R)\,a_0(R)+O(L^{-5})$. With the finite difference this gives
$$\delta D_1=-\tfrac12\big[4\pi C'(R_0{+}1)a_0(R_0{+}1)-4\pi C'(R_0{-}1)a_0(R_0{-}1)\big],$$
so the response is the difference of $C'(R)a_0(R)$, not $C'\,\partial_Ra_0$ alone. Because $a_0\propto C'$ (the boundary data are linear in $C'$), $\delta D_1\propto-\partial_R\big(C'^2(R)\,\hat a(R,L)\big)$. The $\partial_RC'$ part is small here. With $\hat a\propto R^2$ at leading order, the relative $R$-slope of $C'^2\hat a$ is $2\partial_RC'/C'+2/R$. Here $2\partial_RC'/C'=-7.0\times10^{-4}$ per unit $R$, against $2/R=0.083$ [NUM: committed stage-2c S125_H25 origin rows, `C_tot` $=4.041016$ at $R=23$ and $4.038188$ at $R=25$; the command is in the structured result].

**[DER] First-order response of $F_{\rm corr}$** (premises P1, P6, P7, P8; $m_\sigma=0$). $F_{\rm corr}=F_{\rm raw}+F_{\rm tail}(C_{\rm 1d},L_r)$. The analytic tail is fixed by $C_{\rm 1d}$ and does not respond to $e$. The σ-dependent midplane stress terms $\tfrac12(\partial_z\sigma)^2-\tfrac12(\partial_\rho\sigma)^2-\sigma^2\psi^2$ are quadratic in σ. Under $e=a_0\sigma_\infty$ each changes by the factor $(1+a_0)^2$. Hence
$$\delta F_{\rm corr}=2a_0(R_0)\,F_{\rm raw}^{(\sigma)}+O(L^{-4}),\qquad F^{(\sigma)}_{\rm raw}\simeq F_{\rm raw}\ \text{(P8)} .$$
The $O(L^{-4})$ remainder is the $e_{\rm nu}$ term $-\int\partial_\rho\sigma_\infty\,\partial_\rho e_{\rm nu}\,dS$. Its outer region $\rho\sim L$ gives $O(C'^2R^2L^{-4})$ by power counting; a possible logarithm is not resolved here. This is the term that r0 D3 retained. r0 D3 omitted the uniform term $2a_0F_{\rm raw}$, which is $O(L^{-3})$, the same order as $\delta D_1$. This confirms review F1: rescaling the field gradient by $1+a_0$ changes the integrated σ stress by $(2a_0+a_0^2)F^{(\sigma)}_{\rm raw}$.

**[DER] Combined first-order origin-BC term** (premises above):
$$\delta X_3^{\rm or,BC}=\frac{\delta D_1}{F_{\rm corr}}-X_3\,\frac{\delta F_{\rm corr}}{F_{\rm corr}}=\frac{\delta D_1-2a_0X_3F_{\rm raw}}{F_{\rm corr}}+O(L^{-4})\equiv c_3L^{-3}+O(L^{-4}).$$
The leading order is 3 **only if** $c_3\neq0$ (N1). The nonzero central response $\hat e(0)\ne0$ alone does not imply N1, because the two terms can in principle cancel.

**[NUM] Uniform-mode evaluation** (`correct`; uses the frozen `a0_origin` with $C'(R)=C_{\rm tot}(R)/2$ from S125_H25, $X_3\to X_3^\infty$ of the frozen rule, $F_{\rm raw}/F_{\rm corr}$ at S125_H25, $R=24$):

| s | numerator term (pp) | force-response term (pp) | corrected $B_{\rm or}$ (pp) | pre-registered $B_{\rm or}$ (pp) | observed h-extrapolated gap or−tc (pp) |
|---|---|---|---|---|---|
| 1 | −0.3308 | +0.0280 | −0.3028 | −0.3331 | −0.3820 |
| 1.25 | −0.1719 | +0.0145 | −0.1574 | −0.1731 | −0.1587 |
| 1.5 | −0.1003 | +0.0084 | −0.0919 | −0.1010 | −0.0771 |

- **[NUM]** Within the uniform-mode model the force response has the opposite sign to the numerator term, with magnitude about 8.5% of it. So that model gives no cancellation. Because the model's coefficient carries an unquantified $O(1)$ error (neglected $l\ge2$ coupling, D3), N1 remains a **premise**, not a derived fact.
- **[NUM]** Including the force response does not change the effective order. Corrected total (BC term plus full tail term) three-point $q_{\rm eff}=2.930$, against the pre-registered 2.931 and the fitted 3.992 (`correct`, row `q_eff`). The order mismatch for the origin condition therefore persists and is **not** explained by the omitted force term. Magnitude comparison only: the corrected $B_{\rm or}$ is 21% below, 1% below and 19% above the observed gap at $s=1,1.25,1.5$. The observed gap also contains the unknown tc BC-specific term, so it is not a clean measurement of $B_{\rm or}$.

**[DER] Tail-charge term, full first-order coefficient (F2)** (premises: monopole far field of charge $C'$ per centre outside $\rho=L_r$ on the midplane; first order in the force bias $\delta F/F$). *(Signs corrected in r2, F5.)* The signed midplane-stress contribution of a point pair beyond $\rho=L_r$ is $-2\pi C'^2/L_r^2+O(C'^2R^2L_r^{-4})$. The solver's analytic tail adds $-2\pi C^2/L_r^2$ with $C=C_{\rm 1d}$. Using $C$ in place of $C'$ therefore biases $F_{\rm corr}$ by $+2\pi(C'^2-C^2)/L_r^2$. For $C'>C$ and $F_\infty<0$ this is a positive bias in $X_3$:
$$\delta X_3^{\rm tail}=X_3^\infty\,\frac{2\pi\,(C'^2-C^2)}{L_r^2\,|F_\infty|}+O(L_r^{-4})+O\big((\delta F/F)^2\big).$$
The pre-registered D5 is its linearization $C'^2-C^2\to2C\,\delta C$ with $X_3^\infty\to1$. The exact ratio is $X_3^\infty(1+\delta C/2C)\approx1.0196$. **This term is $O(L^{-2})$ only if N2 holds.** If $C'_\infty=C_{\rm 1d}$ in the continuum, the term vanishes at this order. This stage does not determine $C'_\infty$, because $C_{\rm tot}$ was not extrapolated in $h$ or $L$.

**[NUM] Numerical estimate of the tail term and its approximations** (`correct`, rows `T_tail_full_first_order`): 0.01154, 0.00739, 0.00513 pp (tc) at $s=1,1.25,1.5$. The approximations are: (A1) $C'=C_{\rm tot}/2$ from the finite grid S125_H25 at $R=24$ ($\delta C=1.63\times10^{-3}$), a finite-$h$, finite-$L$ value, not $C'_\infty$; (A2) $X_3^\infty$ from the frozen rule for each condition; (A3) $|F_\infty|\approx|F_{\rm corr}|$ at S125_H25, $R=24$; (A4) $L_r=64s$ instead of the cell value $(N_r-1)h$, which differs by less than 0.4%; (A5) first order in $\delta F/F\sim10^{-4}$. As a **magnitude comparison** (not an attribution), the full term is 0.637, 0.630 and 0.624 of the fitted tc excess $x_h^\infty(s)-x_c^\infty$ (rows `magnitude_ratio_T_full_over_excess`). The fitted excess itself depends on the §7 power-law fit.

**[DER] Two-centre residual (F2)** (premises P1–P4, N3q). Reflection symmetry (P2) cancels the total dipole and **allows** an even $l=2$ residual. It does not identify that residual with the translated induced dipoles ($\sim pR$) alone. Local quadrupoles of each deformed source and the cross-term structure of $\psi^2$ in the source are also allowed contributions. None is computed here. Conditional on N3q and on non-cancellation of the analogous numerator/force combination, the tc BC-specific observable term is $O(L^{-3})$. If $Q_{\rm ind}=0$, the next allowed order is higher. **OPEN.**

**[DER] Corrected claimed orders** (post-review, conditional, not pre-registered):
- **tc:** leading observable order 2 **if N2**. BC-specific order 3 **if N3q** and non-cancellation hold. Its amplitude is OPEN.
- **or:** boundary residual $O(L^{-4})$; interior error $O(L^{-3})$; BC-specific observable order 3 **if N1**; tail order 2 **if N2**. Asymptotically, order 2 if N2 holds, otherwise order 3 if N1 holds.
- **Comparison with the fits (descriptive, non-binding):** tc $q=1.949$ is close to 2. or $q=3.992$ matches neither the pre-registered nor the corrected effective order (2.93). The pre-registered approximation therefore fails its order test for the origin condition in the tested range, and the r1 force-response correction does not repair it. None of this affects the frozen-rule verdicts, which do not use the derivation.

### 6.3 Second dated correction (2026-12-12, revision r2; written after the r1 review and after all data were seen; NOT pre-registered)

This subsection answers r1-review finding F1. It does not change any verdict, because the frozen §7 rule does not use the derivation. The derivation follows the reviewer's argument, which I re-derived step by step. The new element here is the stress-coupling order count and its premise N4.

**Premises.** P1 (field equation $\Delta\sigma=V\sigma$, $V=2\psi^2$, ψ frozen; PREREG §8), P2 (z-reflection symmetry), P4 (exterior field decomposition), P6 (first order in $e$), P8 (§6.2). In addition: (B) both computational conditions have the form $B\sigma$-data $=0$ with $B=\partial_n+\kappa$ and $B\Phi=0$, where $\Phi=1/r$ (`or`) or $\Phi=1/r_A+1/r_B$ (`tc`). For $m_\sigma=0$ this is read from `bc_alpha_lat`/`bc_alpha_ax` in `e7_two_body_b6d_bc2.cpp`: `or` has $\kappa=\hat r\cdot n/r$; `tc` has $\kappa=-\partial_n\Phi/\Phi$ as the $1/r_X$-weighted mean. This is the continuum form; the discrete boundary stencil is not analysed. (T) Source tails of ψ outside the box are neglected; they are exponentially small at these $L$.

**[DER] Weighted flux identity.** Let $\varphi=1-\sigma_\infty$, $e=\sigma_{\rm box}-\sigma_\infty$ and $G=B\varphi$. The box condition $B(1-\sigma_{\rm box})=0$ gives $Be=G$. From $\Delta e=Ve$ and $\Delta\varphi=-V\sigma_\infty$, Green's second identity on the box gives $\int V e\,(\varphi+\sigma_\infty)\,dV=\int Ve\,dV=\oint(\varphi\,\partial_ne-e\,\partial_n\varphi)\,dS=\oint(\varphi-e)\,G\,dS$. By D1, $\delta E=\int\psi^2e\,dV$, so
$$2\,\delta E=\oint_{\partial\Omega}(\varphi-e)\,G\,dS .$$
Since $\varphi$ and $\Phi$ are both harmonic and decaying outside the box (T), Green's identity on the exterior gives $\oint\Phi G\,dS=\oint(\Phi\partial_n\varphi-\varphi\partial_n\Phi)\,dS=0$. Hence, for any constant $A$, $2\delta E=\oint(\varphi-A\Phi-e)\,G\,dS$. Choose $A$ to match the monopole content of $\Phi$: $A=2C'$ for `or`, $A=C'$ for `tc`. Then $\varphi-A\Phi=O(QL^{-3})$ on the boundary, where:
- for `or`, $Q=Q_{\rm tot}=C'R^2/2+Q_{\rm ind}$ is the **total** axial quadrupole about the origin, including induced moments (P4). The dipole vanishes by P2.
- for `tc`, $Q=Q_{\rm res}$ is the even residual not represented by $C'\Phi$ (induced or local moments; N3q, open).

Also $G=O(QL^{-4})$, $e=O(QL^{-3})$ on the boundary, and the area is $O(L^2)$. Therefore $\delta E=O(Q^2L^{-5})$ and $\delta D_1=O(L^{-5})$ under both conditions. **The O(L⁻³) numerator term of r0 D3 and r1 §6.2 does not exist.**

**[DER] Central (near-source) response.** At leading order the error field in the box is the harmonic $E=QL^{-3}\hat e(x/L)$ with $BE=G$. Green's identity with the singular $\Phi$ gives $4\pi E(0)=\oint\Phi G\,dS=0$ for `or`, and $4\pi[E(z_A)+E(z_B)]=0$ for `tc`, hence $E(z_A)=E(z_B)=0$ by P2. The uniform mode at the sources therefore vanishes at $O(L^{-3})$. With $\nabla E(0)=0$ by symmetry, the leading variation across the source region is $O(QR^2L^{-5})$ under both conditions. The force response $2a_0F_{\rm raw}$ of r1 is therefore $O(L^{-5})$ as well. The unweighted integral $\oint G\,dS$, which r0/r1 used through $a_0=I/K$, is nonzero. This is why that approximation gave a spurious $L^{-3}$ term.

**[NUM] Quadrature check of the identity** (`python3 -IB sim/lab/b6d/stage2d/run_stage2d.py flux` → `flux_check.csv`; box $(64,80)$, $R=24$, composite midpoint rule with 250, 1000 and 4000 panels per face). For each Robin condition and an exterior-harmonic test field (`or`: $P_2/r^3$ and the point pair; `tc`: $1/r$ and $P_2/r^3$), the weighted integral $\oint\Phi G\,dS$ falls as $n^{-2}$, to $|W/U|\le3.3\times10^{-9}$ at 4000 panels. The unweighted integral $U=\oint G\,dS$ stays fixed to six digits, for example $-6.9047\times10^{-2}$ for the point pair under `or`. This agrees with the reviewer's independent cylinder check. It is a check of a continuum identity, not of the solver.

**[DER] Leading BC-specific observable term: the boundary-scale stress** (premises above plus P8). On the midplane $\partial_z\sigma=0$ (P2), and the ψ terms are negligible (P8), so $\delta F_{\rm raw}=-2\pi\int_0^{L_r}\partial_\rho\sigma_\infty\,\partial_\rho e\,\rho\,d\rho+O(L^{-5})$. For $\rho\gg R$, $\partial_\rho\sigma_\infty\to2C'/\rho^2$. With $u=\rho/L$ and $\partial_u\hat e(u,0)=O(u)$ as $u\to0$ (regular, even field),
$$\delta F_{\rm raw}=-4\pi\,C'Q\,L^{-4}\,k,\qquad k=\int_0^{L_r/L}\frac{\partial_u\hat e(u,0)}{u}\,du ,$$
which is finite, with no logarithm. The near-source region $\rho\lesssim R$ contributes $O(L^{-5})$. The analytic tail does not respond to $e$. Hence $\delta X_3^{\rm BC}=-X_3\,\delta F_{\rm raw}/F_{\rm corr}+O(L^{-5})$. With $F\propto C'^2/R^2$, this is $O(Q\,R^2L^{-4}/C')$, which is $O((R/L)^4)$ for `or`.
- (N4) *Non-vanishing stress coefficient:* $k\ne0$ for the scaled `or` problem on the $(64,80)$ box shape. It is **OPEN**: $\hat e$ was not solved here. Nothing in the symmetry forces $k=0$, but this is not a proof.

**[DER] Corrected claimed orders** (post hoc, conditional; they supersede §6.1 D3/D4 and §6.2 "Corrected claimed orders" on the BC-specific part):
- **or:** δE, δD₁ and the uniform-mode force response are O(L⁻⁵). The BC-specific observable term is O(L⁻⁴) **if N4**. The tail term is O(L⁻²) **if N2**.
- **tc:** the tail term is O(L⁻²) **if N2**. The BC-specific term is O(L⁻⁴) **if** $Q_{\rm res}\ne0$ (N3q) and the analogous coefficient is nonzero. Its amplitude is OPEN.
- **Gap or − tc:** the tail term is common to both conditions at leading order, because the BC dependence of $C'$ enters at O(L⁻⁵) through δE. The gap is therefore O(L⁻⁴) if N4 holds and the `or` coefficient dominates.

**[NUM] Descriptive comparison (post hoc, not a test; no verdict).** The fitted origin L-order is $q=3.992$ (`analyze --archive` → `extrapolation.csv`). The three-point order of the observed h-extrapolated gap is 3.92 (`correct` → `derivation_correction.csv`, row `q_obs`). Both are **consistent** with the corrected BC-specific order 4. Because §6.3 was written after these numbers were seen and its coefficient $k$ is not derived, this agreement is **not** a confirmed prediction. The pre-registered prediction (2.931) failed its own descriptive test, and that record stands.
- **[OQ]** If N2 holds, the `or` L-step should approach order 2 at larger $L$, where the L⁻² tail would dominate the L⁻⁴ term. In the tested range the tail is ≲3% of the `or` gap at $s=1$ (0.0115 pp against 0.38 pp). Whether the frozen §7 single-power L-step is then biased is not assessed here. The verdicts are computed with the frozen rule as written.

## 7. Deviations

- **DV1 (none on rules).** No threshold, estimator, admissibility condition, uncertainty term or verdict category was changed. The §7 code was imported from the unedited stage-2c driver (SHA-256 `c082d2e6…5004`, recorded in `timing.csv`).
- **DV2 (output list).** `derivation.csv` is an added output, named in PREREG §8 and §10. It is not in the task's expected file list.
- **DV4 (2026-12-12, after all solves and analysis; no effect on any output).** Importing the stage-2c module had created `sim/lab/b6d/stage2c/__pycache__/` (bytecode cache, outside scope). It was deleted, and `run_stage2d.py` now sets `sys.dont_write_bytecode = True` before the import. The clean-tree check was re-run with the edited driver: all five outputs are still byte-identical, and no cache is created. `run_stage2c.py` itself is unchanged (SHA-256 `c082d2e6…5004`).
- **DV3 (checks ordering, r0).** In r0, `make verify` and `make replay-check` were run after all data and code were final and before this report and `README.md` were written. Those two files are Markdown outside every check's inputs. In r1 both checks were re-run on the final tree after every edit (§12).
- **DV5 (2026-12-12, revision r1, review F3; affects no committed output).** The r0 `analyze` fell back silently to the committed `ck_rows.csv` when the fresh one was absent, and likewise to `gate.csv`, `derivation.csv` and `timing.csv`. A fresh run with missing solves could therefore have been scored on archived rows. That did not happen in r0: `B6D2D_OUT` was the default `data/lab/b6d/stage2d`, so the inputs were the current run's files. Both fallbacks are removed. `analyze` (fresh-run mode) now reads all four inputs only from `B6D2D_OUT`. It aborts with exit 3 when one is missing, lists missing cells as `OPERATIONAL: … NOT-RUN` with exit 4, and exits 1 when the gate or the control fails (UNCERTIFIED). `analyze --archive` reads the committed CSVs explicitly. The imported scoring functions are unchanged and are called identically. Archive mode and fresh-run mode on complete inputs both reproduce the committed `ladder.csv`, `extrapolation.csv`, `control.csv` and `summary.txt` byte for byte. The negative controls are in the README.
- **DV6 (2026-12-12, revision r1, review F1/F2).** Added `correct` → `derivation_correction.csv`, a post-review correction that is **not** pre-registered (§6.2). `PREREG_STAGE2D.md` and `derivation.csv` are unchanged, so the pre-registered prediction stays on record. `SHA256SUMS.txt` was regenerated to include the new file. The hashes of all previously listed files are unchanged.
- **DV7 (r1, out-of-scope transient files).** `make verify` and `make replay-check` build `sim/verify_regressions` and `sim/replay_f1_h1_i1_fixed_tqli` inside the repository, as the Makefile fixes their paths. The Makefile was not changed. Both binaries were deleted immediately after the checks and are not in the patch. All other intermediate output of r1 went to `$LAB_SCRATCH`. **r2 note (r1-review F3):** these r1 writes, and the DV4 cache, were writes outside `scope_paths` and outside the sanctioned scratch area. They were transient and are not in any patch, but they violated the binding write rule and must be recorded in the integration decision.
- **DV8 (2026-12-12, revision r2, r1-review F2–F5; affects no verdict).** (i) `analyze` treats an unconverged ladder cell as OPERATIONAL (exit 4). (ii) `gate_valid` requires all 8 comparison rows plus the SUMMARY row, and `gate` exits 1 on FAIL. (iii) Three descriptive lines of `summary.txt` were reworded (order comparison labelled as the historical prediction with the N2 condition; B_or labelled as a diagnostic of the superseded approximation). Every other line, including all verdict, value and U lines, is byte-identical to r1, and `ladder.csv`, `extrapolation.csv`, `control.csv`, `derivation.csv` and `derivation_correction.csv` are byte-identical. (iv) New `flux` phase → `flux_check.csv` and new `fresh_controls.py` → `fresh_controls.csv` (11 cases). (v) `SHA256SUMS.txt` now uses repository-root paths and also covers `PREREG_STAGE2D.md`, its hash file, `run_stage2d.py` and `fresh_controls.py`. (vi) No r2 write outside `scope_paths` except `$LAB_SCRATCH`: the checks ran in `$LAB_SCRATCH/repo_copy`, and Python ran with `-IB`.

## 8. Model assumptions register — B6d stage 2d (this report; `sim/lab/b6d/stage2b/e7_two_body_b6d_bc2.cpp`, `sim/lab/b6d/stage2d/run_stage2d.py`)

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Two coupled fields $(\sigma,\psi)$ of M-FLS; massless σ with $\sigma(\infty)=1$ | `IMPOSED` (inherited model premise) | B6c PLAN §2; neutrality §4.1 |
| Mathematical model | Static σ equation with ψ fixed to the in-phase constrained adiabatic S1+S1 superposition; only σ relaxed; not a stationary two-body solution | `IMPOSED` (ansatz) | PREREG_STAGE2 §6 |
| Discretization | Axisymmetric FD, $h\in\{0.25,0.20,0.16\}$ | `COMPUTATIONAL` | PREREG_STAGE2D §3 |
| Regulator / cutoff | Finite box $s(64,80)$, $s\in\{1,1.25,1.5\}$; analytic two-monopole tail with $C_{\rm 1d}$ in $F_{\rm corr}$ (D5 identifies an $O(L^{-2})$ term from it) | `COMPUTATIONAL` | PREREG_STAGE2D §8 |
| Boundary conditions | Origin-centred and two-centre Robin for σ; neither preferred | `COMPUTATIONAL` | B6D-19 |
| Other numerical choices | Red-black SOR, max-update $<10^{-11}$ (not a rigorous algebraic bound; $u_{\rm alg}$ proxy reused); power-law extrapolation, linear uncertainty sum (frozen) | `COMPUTATIONAL` | PREREG_STAGE2C §6–7 |
| Derivation premises | P1–P6 of PREREG_STAGE2D §8; r1 additions P7 (uniform-mode response), P8 (σ-dominance of the midplane stress), N1 (non-cancellation of the or $L^{-3}$ coefficient), N2 ($C'_\infty\ne C_{\rm 1d}$), N3q (nonzero tc residual quadrupole); induced-moment size not derived ; r2 (§6.3): premise (B) $B\Phi=0$ for both conditions (read from the solver), (T) neglected source tails, N4 (nonzero boundary-scale stress coefficient $k$); P7 and N1 superseded | `IMPOSED` (premises P1–P6, P8, B, T) / `UNKNOWN` (N2, N3q, N4, induced moments) / superseded (P7, N1) | PREREG_STAGE2D §8; this report §6.2–6.3 |
| Excitation ladder X0–X5 | X0: superposed spherical S1 profiles, axisymmetric · X1: S1 existence ESTABLISHED under ansatz (neutrality §4.1) · X2: NOT ESTABLISHED (ψ not relaxed) · X3–X5: NOT ESTABLISHED here | mixed | neutrality §4.1 |
| Geometric facets | dimensionality 3 (axisymmetric) · topology trivial · background flat · effective metric not addressed | `IMPOSED` | — |
| Result type | Numerical convergence control of a conditional construction (B6C-12) | | |
| Scope sentence (N3) | "These results hold for the constrained adiabatic in-phase S1+S1 configuration of M-FLS with only σ relaxed, at $R_0=24$, on the nine listed grids, with this SOR solver and these two computational exterior conditions, under the frozen stage-2c extrapolation rule." | | |

## 9. Negative results

- **[NUM]** (`analyze --archive` → `summary.txt`, `extrapolation.csv`) The frozen rule does **not** decide the B6C-12 bound at $R_0=24$ in the $(L,h)$ limit (UNDECIDED under both conditions). Completing the ladder removed the operational obstacle but did not settle the question.
- **[NUM]** (`derive` → `derivation.csv`; `analyze --archive` → `summary.txt`) The pre-registered effective order for the origin condition (2.93) misses the fitted 3.99 by more than 0.5.
- **[NUM]** (`correct` → `derivation_correction.csv`) Adding the omitted force response (r1) leaves the predicted effective order at 2.93. The origin-condition order mismatch is not explained by it.
- **[DER]** (§6.2) The pre-registered origin prediction rested on an incomplete first-order response (r0 D3 omitted the $O(L^{-3})$ force term). The two-centre and tail orders hold only conditionally (N2, N3q).
- **[NUM]** (`analyze --archive` → `extrapolation.csv`) $X_1$ and $X_2$ have no admissible §7 extrapolation (descriptive quantities).
- **[NUM]** (r1 scratch controls, README) The r0 `analyze` could score archived rows when fresh inputs were missing. This is fixed in r1 (DV5). The committed outputs were not affected.
- **[DER]** (r2, §6.3) The O(L⁻³) origin-BC term of r0 D3 and of the r1 correction does not exist: the weighted flux identity gives δE = O(L⁻⁵) and a vanishing O(L⁻³) central response. Both earlier derivations of the origin order were wrong.
- **[NUM]** (r2, `python3 -IB sim/lab/b6d/stage2d/fresh_controls.py` → `fresh_controls.csv`) The r1 `analyze` exited 0 on an unconverged cell and accepted a summary-only gate (both reviewer-reproduced). Both are fixed; 11/11 controls PASS.
- **[NUM]** (r1 process) The r1 run wrote transient files outside scope and outside scratch (DV4, DV7; F3).

## 10. Open questions

- **[OQ]** Whether $|X_3-1|\le1.9\%$ holds in the limit at $R_0=24$. Both limits sit within about 0.02 pp of the bound. Under the frozen rule, resolving it would require a smaller $U$ (finer $h$ or larger $s$), which is a new stage needing new pre-registration.
- **[OQ]** The size of the induced moments $\varphi_{\rm ind}$ (D4), in particular the even $l=2$ residual $Q_{\rm ind}$ under the two-centre condition (N3q). Its possible sources are translated induced dipoles, local quadrupoles of the deformed sources, and the $\psi^2$ cross-term structure.
- **[OQ]** (r2) Whether N4 holds, that is, whether the boundary-scale stress coefficient $k$ of the scaled `or` problem is nonzero, and its value. It needs one harmonic Robin solve on the scaled box. The post hoc order agreement (§6.3) is not evidence for N4. N1 is superseded.
- **[OQ]** Whether the limiting charge mismatch $C'_\infty-C_{\rm 1d}$ is nonzero (N2). It would need an $(h,L)$ extrapolation of $C_{\rm tot}$, which was not done.
- **[OQ]** Whether the BC consistency also holds at $R_0=30, 36$ and at the F1 cell. Not tested.
- **[OQ]** What sets the part of the tc box dependence that the estimated tail term does not match in magnitude (the full tail term is about 63% of the fitted excess; this is a magnitude comparison, not an attribution).

## 11. Proposed register text (text only; the register is not edited)

- **B6C-12 (qualification):** "B6d stage 2d: on the completed 3×3 $(L,h)$ ladder at $R_0=24$ ($s\in\{1,1.25,1.5\}$, $h\in\{0.25,0.20,0.16\}$), the frozen stage-2c §7 rule gives $|X_3-1|$ limits of $1.9194\pm0.0303$ pp (two-centre) and $1.9234\pm0.0951$ pp (origin-centred). Bound $|X_3-1|\le1.9\%$ in the limit: **UNDECIDED** (both intervals straddle 1.9%; point estimates exceed it by ≈0.02 pp, not a failure verdict). Scope: constrained in-phase configuration, this solver, these grids and two computational exterior conditions."
- **B6D-16 (addition):** "B6d stage 2d: at $R_0=24$, on the tested 3×3 ladder and under the frozen stage-2c interval comparison, the two computational exterior conditions give consistent $(L,h)$ limit estimates of $X_3$ (BC-CONSISTENT-LIMIT, $|\Delta|=0.004$ pp, ratio 0.032). Neither condition is the correct one. The two-centre Robin coefficient is exact for the analytic point-pair exterior field (derivation). The origin-centred condition leaves an $O(L^{-4})$ boundary residual set by the total quadrupole, including induced moments. A weighted flux identity makes its energy response $O(L^{-5})$ and its O(L⁻³) central response zero, so its leading observable $X_3$ error is a boundary-scale stress term, $O(L^{-4})$, if a coefficient that has not been computed is nonzero (stage 2d r2 correction, post hoc, not pre-registered). The fitted effective order is ≈4 in the tested range. That is consistent with this, but it is not a test, and the pre-registered order-3 prediction failed."

**Proposed publication wording for B6C-12's X3 bound** (for the technical report §4 and article §5 sentences that cite the B6C-12 X3 bound as holding; per this task's rationale and `docs/lab/D3_R1_REPORT.md` line 37 (audit row 4). The exact sentences are to be located by D1/D3; this task does not edit them): "For the constrained in-phase S1+S1 configuration at $R_0=24$, with only σ relaxed, the energy–force consistency measure $X_3$ satisfies $|X_3-1|\le1.9\%$ on every tested finite grid with the origin-centred exterior condition, but not on every grid with the two-centre condition. In the joint $(L,h)$ limit, estimated by a pre-registered extrapolation rule, the bound is **undecided**: $1.919\pm0.030$ pp (two-centre) and $1.923\pm0.095$ pp (origin-centred). Both intervals contain 1.9%, and the two conditions give consistent limits. This is a numerical consistency check of a constrained construction, not a two-body solution or a force law."
- **B6D-17 (partial update):** "Residual box drift under the two-centre condition at $R_0=24$ has fitted order 1.95. An $O(L^{-2})$ estimator term from the analytic tail, $X_3^\infty\,2\pi(C'^2-C_{\rm 1d}^2)/(L_r^2|F|)$, exists if the limiting charge mismatch $C'_\infty-C_{\rm 1d}$ is nonzero. That premise is not established. Estimated with finite-grid S125_H25 charges, the term is about 63% of the fitted drift (a magnitude comparison, not an attribution). The two-centre residual quadrupole (induced moments) remains open."
- **B6D-20 (proposed status line; sets no status, status changes are D1's job):** "Stage 2d (r2): ladder complete (9/9 cells, both conditions, gate PASS, control PASS). X3 limit verdict UNDECIDED; BC comparison BC-CONSISTENT-LIMIT. The operational NOT-EXTRAPOLABLE of stage 2c is superseded."

## 12. Repository checks

**Revision r2 (this task).** The tree was copied to `$LAB_SCRATCH/repo_copy` (rsync, excluding `data/lab/scratch` and `.lab`) after all code and data edits. The three targets were run there, so no build product touched the workspace. Python 3.14.8 (`/opt/homebrew/bin/python3`, first on PATH); Apple clang version 21.0.0 (clang-2100.3.34.2).
- `make verify`: exit 0, "SUMMARY: 30 passed, 0 failed".
- `make replay-check`: exit 0, "REPLAY REGRESSION CHECKS: 82 passed, 0 failed"; "BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed"; the `--self-test-fail` corruption control exited 1 as required.
- `make stage0-verify`: exit 0, VERIFIED OK at both optimization levels, and both corruption negative controls passed.
- Only Markdown (this report, README) was edited after the copy. Markdown is not an input of any check.
- Clean-tree reproduction (r2): `B6D2D_OUT=$LAB_SCRATCH/work/clean` with `analyze --archive`, `derive`, `correct` and `flux` reproduces `ladder.csv`, `extrapolation.csv`, `control.csv`, `derivation.csv` and `derivation_correction.csv` byte for byte. `summary.txt` differs from r1 only in the three DV8(iii) lines, and the committed r2 `summary.txt` is the fresh-run output (`fresh_controls` case 0 is byte-identical to the archive-mode output). `control.csv` is byte-identical to the stage-2c `control.csv`. From the repository root, `shasum -a 256 -c data/lab/b6d/stage2d/SHA256SUMS.txt` gives 16/16 OK.

Revision r1 (historical), run on the final tree after all code, data and documentation edits except this §12 text (Markdown, not an input of any check). Output went to `$LAB_SCRATCH`; the commands were not piped.
- `make verify`: exit 0, "SUMMARY: 30 passed, 0 failed".
- `make replay-check`: exit 0, "REPLAY REGRESSION CHECKS: 82 passed, 0 failed"; "BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed"; "--self-test-fail exited with status 1 … as required". The expected negative-control line "81 passed, 1 failed" belongs to that deliberate corruption self-test.
- `make stage0-verify` was not run inside this invocation, because this change does not touch its inputs. The runner runs it at integration. The reviewer reports that the target needs Python ≥ 3.10; it fails on a union type annotation under the default `/usr/bin/python3` 3.9.6.
- Toolchain: system `g++` (Apple clang), `python3` = Python 3.14.8 (standard library only). The build products `sim/verify_regressions` and `sim/replay_f1_h1_i1_fixed_tqli`, which the Makefile places in `sim/`, were deleted right after the checks (DV7). The sanitized workspace has no Git metadata, so the final-head attestation is the file list in the structured result.
- Clean-tree reproduction (r1): with `B6D2D_OUT` set to an empty scratch directory, `analyze --archive`, `derive` and `correct` reproduce `ladder.csv`, `extrapolation.csv`, `control.csv`, `summary.txt`, `derivation.csv` and `derivation_correction.csv` byte for byte. `control.csv` is byte-identical to the stage-2c `control.csv`. `data/lab/b6d/stage2d/SHA256SUMS.txt` verifies with `shasum -a 256 -c`. `PREREG_STAGE2D.md` still matches `PREREG_STAGE2D.sha256.txt`. `run_stage2c.py` (`c082d2e6…5004`) and the solver (`6e55f910…72f5`) match their recorded hashes.
