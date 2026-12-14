# Independent verification of B6d stage 2b

**[MODEL_ASSUMPTION] Scope (N3).** The numerical conclusions concern the in-phase S1+S1 constrained adiabatic superposition of classical M-FLS with only σ relaxed, on the tested finite axisymmetric grids, with the stage-2b SOR solver and max-update stopping rule. The analytic check concerns the stated massless point-pair tail. No result is extrapolated to stationary two-body dynamics, gravity, other candidate models, or the foundational hypothesis.

The protocol was written and hashed before scoring. The snapshot lacks Git metadata, so the required protocol commit and final commit could not be created. V3 and the optional fresh gate comparison were withheld because the pre-execution commit is required. The wrapper was checked only at its command-line help entry point. The archived scoring and analytic checks were completed independently of the original driver. The invocation rule limits local repository checks to those affected by the changes. The new standalone scripts and files have no dependency path into the two requested repository checks, and no clean final commit is available. Both checks remain for integration.

## V1 — Outward normal and boundary update

**[DERIVATION]** For centres $x_i=(0,z_i)$, put $r_i=|x-x_i|$ and $s_i=n\cdot(x-x_i)$. The chain rule gives $\partial_n r_i^{-1}=-s_i/r_i^3$. With the equal-charge premise $u=1-\sigma=C\sum_i r_i^{-1}$, $\partial_n\sigma=-\partial_n u=\kappa u$ for

$$\kappa=\frac{\sum_i s_i/r_i^3}{\sum_i 1/r_i}.$$

| Face | $n$ | $s_i$ |
|---|---|---|
| Lateral | $+\hat\rho$ | $\rho_b$ |
| Top | $+\hat z$ | $z_t-z_i$ |
| Bottom | $-\hat z$ | $z_i-z_b$ |

**[DERIVATION]** The identity holds for any common $C$, including the trivial constant field at $C=0$. The coefficient reduces to $s/r^2$ when the centres coincide at the origin. For unequal charges $C_A,C_B$, the numerator and denominator instead carry the individual $C_i$. Where the unequal-charge denominator is nonzero, subtracting the equal-charge coefficient gives
$$
\kappa_{\rm unequal}-\kappa_{\rm equal}
=\frac{(C_A-C_B)(s_A/r_A^2-s_B/r_B^2)}
{r_A r_B(C_A/r_A+C_B/r_B)(1/r_A+1/r_B)}.
$$
Thus the unit-charge weighting generally fail for unequal charges. Points with matching single-centre coefficients are exceptions, including the lateral midplane for centres symmetric about it.

**[DERIVATION]** The stage-2b source at lines 266–289 weights $h s_i/r_i^2$ by $r_i^{-1}/\sum_j r_j^{-1}$ when $m_\sigma=0$. Lines 326–335 use the inward adjacent node to set $\sigma_b=(\sigma_{b-1}+h\kappa_b)/(1+h\kappa_b)$. The axial updates follow the lateral updates and set the final corner values. This is a one-sided stencil on actual nodes. Expanding $\sigma_{b-1}=\sigma_b-h\partial_n\sigma_b+h^2\partial_n^2\sigma_b/2+O(h^3)$ gives first-order accuracy for the normal derivative and an $O(h^2)$ residual in σ units when the continuum Robin identity holds. This local truncation argument gives no global solver error estimate.

**[NUMERICAL_OBSERVATION]** `python3 -I sim/lab/b6d/xverify_stage2b/audit.py` evaluated $-[u(x+\epsilon n)-u(x-\epsilon n)]/(2\epsilon u(x))$ at nine face points for charge ratios 1:1 and 1:2. All 54 evaluations passed the preregistered refinement checks. The largest finest-step error was $3.44\times10^{-10}$. The signed equal-coefficient bias for each point is in `kappa_check.csv`. The samples include an unequal-charge midplane control with zero bias.

## V2–V5 — Archived evidence

**[NUMERICAL_OBSERVATION] V2.** `python3 -I sim/lab/b6d/xverify_stage2b/rescore.py` reconstructed the estimators from the final checkpoints of both archived ladders, using the frozen energy correction, centred separation difference and truncated monopole integral. It reproduced 79 verdict rows and 18 drift rows, including the six descriptive $X_1$ drift rows, with zero field mismatches at published precision. The first two bounds hold in all 12 binding cells. $X_3$ exceeds the bound at $R_0=24$ on G_h16 (1.9263%) and G_ref (1.9015%). The origin-centred $X_3$ maximum is 1.8918%. All 36 margin comparisons are SENSITIVE and all 12 binding drift classifications are REDUCED. Every comparison field is in `rescore.csv`.

**V3.** The operational receipt in `reexec.csv` records the missing commit prerequisite. The command for a Git-enabled checkout is `python3 -I sim/lab/b6d/xverify_stage2b/reexec.py <prereg_commit>`. It writes the build log, raw runs and comparison CSV under `LAB_SCRATCH/xverify-stage2b`. No solver output from that wrapper is available here.

**[NUMERICAL_OBSERVATION] V4.** The audit command independently reduced the four archived face-maxima rows. K1 is 2.006003878 and K2 is 23.852137487. Both reproduce the archived summary at its printed precision and pass the frozen thresholds. The archived gate receipt has 10 IDENTICAL rows and a PASS summary. It contains comparison statuses, so it cannot independently establish option-off reproduction from raw output.

**[NUMERICAL_OBSERVATION] V5.** The audit command found two raw text digest matches and seven CRLF-only CSV matches. None of the nine inputs contains CRLF in this snapshot. The byte comparison supports the line-ending conclusion of B6D-26. Its writer attribution needs the qualification already recorded in the register review mapping. The separate `posthoc.py:55` writes `posthoc.txt`. The conversion point remains open.

## V6 — Claim and draft comparison

| Claim | Kind | Verdict | Evidence and scope |
|---|---|---|---|
| B6D-13 | NUMERICAL_OBSERVATION | NOT_CHECKED | The archival PASS receipt is consistent. A fresh gate comparison requires the missing preregistration commit. |
| B6D-14 | NUMERICAL_OBSERVATION | CONFIRMED | V4 matches both frozen control scores and PASS verdicts for the analytic tail. |
| B6D-15 | NUMERICAL_OBSERVATION | CONFIRMED | V2 matches 12/12 for both bounds and maxima 0.4340% and 0.4581% at G_r80, $R_0=24$. V4 confirms 60/60 final archived stopping flags. |
| B6D-16 | NUMERICAL_OBSERVATION | CONFIRMED_WITH_CAVEATS | V2 recovers every bound result and both exceedances. V3 remains NOT_CHECKED. The smaller excess is 0.0015 pp on the archived grid and the stopping rule supplies no algebraic error bound. |
| B6D-17 | NUMERICAL_OBSERVATION | CONFIRMED | V2 reproduces all thresholds and all 36 sensitivity statuses, with ranges 0.1320–1.1608, 0.1380–1.3537 and 0.1751–1.8478 pp. |
| B6D-18 | NUMERICAL_OBSERVATION | CONFIRMED | V2 reproduces 12/12 REDUCED, ratios 0.018–0.081, and nonzero residual spans of 0.0145–0.0696 pp radially and 0.0011–0.0174 pp axially. |
| B6D-19 | MODEL_ASSUMPTION | CONFIRMED | The preregistration and implementation supply two computational boundary operators. V1 establishes exactness for the assumed point-pair field. Neither operator is selected by the study. |
| B6D-20 | OPEN_QUESTION | CONFIRMED_WITH_CAVEATS | The claim correctly records stage-2b open points. The later register rows B6D-21–24 record finite-grid re-scoring, and B6D-30–31 record an attempted joint-limit determination at $R_0=24$ with an UNDECIDED verdict. |

- **[DERIVATION]** Technical report §4.5, §7.2 and article §5 agree with the checked stage-2b scores and finite-grid scope. The stage-2b gate wording agrees with the receipt. The gate itself remains operationally unchecked in this invocation.
- **[DERIVATION]** Technical report §4.5 and §7.2 say $X_1$ and $X_2$ have “no admissible limit.” The registered B6D-36 finding is narrower: neither condition yielded an admissible extrapolation under the frozen rule. Article §5 uses the narrower wording for $X_1$.
- **[OPEN_QUESTION]** Technical report §7.2 says that whether the 1.9% bound holds in the joint limit “needs a new pre-registered stage.” Its preceding bullets already report the later preregistered stage and the UNDECIDED outcome. The question remains open after that attempt. The finite-grid re-scoring item in B6D-20 is historical because §4.5 itself records its stage-2c answer.
- **[MODEL_ASSUMPTION]** Article §5 calls the two-centre option “equally admissible.” This agrees with B6D-19 as a description of the computational comparison. Its point-pair premise and unknown omissions preclude reading this wording as a claim of equal approximation error. The article also explicitly states that the comparison selects neither condition.

## Model assumptions register — constrained M-FLS boundary comparison

| Layer | Content | Role | Source |
|---|---|---|---|
| Physical ontology | [MODEL_ASSUMPTION] Candidate classical continuum fields. A physical interpretation of the substrate lies outside these checks. | IMPOSED | Stage-2b report §2 and repository neutrality standard §4.1 |
| Mathematical model | [MODEL_ASSUMPTION] In-phase constrained S1+S1 profiles, adiabatic rescaling, massless σ alone relaxed with the elliptic field equation. | IMPOSED | Stage-2b preregistration §§1–3 and report §2 |
| Discretization | [MODEL_ASSUMPTION] Axisymmetric cylindrical finite differences and one-sided Robin updates. | COMPUTATIONAL | Solver lines 266–335 |
| Regulator / cutoff | [MODEL_ASSUMPTION] Finite radial and axial box and specified spacings. | COMPUTATIONAL | Stage-2b preregistration §3 |
| Boundary conditions | [MODEL_ASSUMPTION] Origin monopole and equal point pair; axial updates set corner values. | COMPUTATIONAL | V1 |
| Other numerical choices | [MODEL_ASSUMPTION] Double precision, red-black SOR, update tolerance $10^{-11}$, iteration cap $10^6$, deterministic inputs without random seeds. | COMPUTATIONAL | Solver and stage-2b preregistration §§3–4 |
| Excitation ladder X0–X5 | [MODEL_ASSUMPTION] X0 imposed constrained in-phase axisymmetric profile. X1–X5 unassessed for the two-body configuration by this verification. | IMPOSED for X0, UNKNOWN / NOT ESTABLISHED here for X1–X5 | Stage-2b scope |
| Geometric facets | [MODEL_ASSUMPTION] Flat background metric, spatial dimension three, continuum spatial topology, cylindrical coordinates and axisymmetry imposed. Stencil adjacency computational. Causal/Lorentz structure inherited from the underlying model and untested in this elliptic problem. Effective metric, operational distances, curvature and clock/proper-time behaviour unassessed. | IMPOSED, INHERITED, COMPUTATIONAL, UNKNOWN / NOT ESTABLISHED as specified | Stage-2b report §2, solver and repository neutrality standard §4.1 |
| Result type | [CONDITIONAL_CONSTRUCTION] Robin condition exact for the analytic equal point-pair model, accompanied by finite-grid scoring observations. | DERIVED | V1–V2 |
| Scope sentence (N3) | [MODEL_ASSUMPTION] Applies to the analytic tail and the tested constrained finite-grid SOR configuration described above. | — | V1–V2 |
