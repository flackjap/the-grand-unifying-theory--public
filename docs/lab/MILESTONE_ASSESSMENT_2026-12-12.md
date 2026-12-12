# Internal scientific assessment, milestone 2026-12-12

Provisional and internal. Not peer-reviewed and not for release. Prepared on 2026-12-12 from the claims register (r4, 248 entries), the technical report draft, the popular-science article draft, the lab reports D1 r3, D1 r4 and D3 r1, the 2026-12-08 operations assessment, the daily reports of 2026-12-01 to 2026-12-11, the owner decisions register, the lab backlog, and the artifacts under `research/track-b/`, Track C and the errata proposals.

Conventions used here.
- Every entry is quoted with its register kind and status as they stand in the claims register. Nothing is promoted. Abbreviations are CROSS for REVIEWED-CROSS-PROVIDER, SAME for REVIEWED-SAME-PROVIDER and UNREV for UNREVIEWED.
- Unless a line says otherwise, every statement concerns the classical two-field M-FLS model on flat Minkowski space as implemented in the cited code (the register-wide N3 sentence). None bears on the foundational Dynamic-Space Hypothesis. The J1R entries concern the lattice classes of one benchmark submission, not M-FLS.
- Daily reports are used only for provenance and status of work in progress. Under the register's status rule they are never evidence for a claim status.
- No command was re-run for this assessment. Every statement that something "reproduces" or "passes" is quoted from the cited artifact and is marked accordingly.

---

## 1. Summary

The science for the 12-31 target is a small, carefully scoped body of results about one classical model, plus a much larger record of corrections, limits and open questions. The register holds 248 entries, of which 43 are cross-provider reviewed, 24 same-provider reviewed, 156 unreviewed, 2 unreviewed and contested, and 23 retracted (claims register, D1 r4 outcome table). The strongest reviewed mathematical results are the M-FLS virial identity under stated sufficient premises (C1A-01, CROSS) and a finite-matrix eigenvalue counting rule, Theorem T (B4K-01, CROSS), and neither is new as a theorem (C1A-02, CROSS; B4K-22, SAME). The pre-registered linear spectral test of the soliton returned no binding verdict in any cell (B4S-01, CROSS), the continuum radial count is conditional on assumed premises (B4K-25, SAME; B4K-26, UNREV), and nothing about nonlinear stability is established (B4S-13, CROSS). On gravity the result is negative within the registered work, since the spin-2 sector, the tensor coupling and the optical tests were imposed or prescribed rather than derived (B6-01, UNREV; B6-02, B6-03, SAME), and the two-body scalar-force bounds depend on the computational exterior boundary condition (B6C-12, SAME; B6D-16, B6D-17, UNREV). The technical report draft has Sections 3 and 4 drafted and nine of eleven outline sections still missing, and the article draft is complete in shape but carries 44 unreviewed citations, 12 unsourced textbook statements and 3 placeholders (D3 r1 report). A cautious, narrowly scoped provisional release on 12-31 is possible only if review capacity before 12-21 goes to the few consequential unreviewed results and the missing report sections. If that does not happen, the scope of the release or its date should change, because scientific integrity takes precedence over the deadline.

---

## 2. Current mathematical results

### 2.1 Established mathematical statements (proved, with scope)

The register contains exactly one entry of kind ESTABLISHED, and it is an inherited literature statement, not a project result.
- B6-21 (ESTABLISHED, UNREV). Consistent self-coupling of a free massless spin-two field fixes the nonlinear self-interactions of Einstein gravity (Deser 1970). It is classified as INHERITED literature on which the historical effective-metric report relied. The reference is verified at abstract level only (`publication/2026-12/REFERENCES.md`, Deser1970).

Project mathematics is registered as DERIVATION (stated premises, derived consequence). The derivations below have explicit premises and no open step recorded in the claim. They are listed by review status.

Reviewed derivations.
- C1A-01 (DERIVATION, CROSS). Under P1 (canonical kinetic terms, coupling exactly σ²|ψ|²), P2 (no bare mass), P3 (massless σ), P4 (stationarity), P5a and P5b (exponential fall-off of ψ and its gradient, σ = σ∞ − C/r + ρ with ρ = O(r⁻²), ∇ρ = O(r⁻³)), P6 (normalization), P8 (regularity) and P9 (three flat spatial dimensions), 4πCσ∞ = E. Spherical symmetry is not needed. The premises are sufficient only, and necessity is open (C1A-23).
- C1A-02 (DERIVATION, CROSS). The same identity follows from the on-shell trace identity and the Laue theorem as stated by Giulini. Classified as a model-specific reformulation of established results.
- C1A-13 (DERIVATION, CROSS). The deformed local traces for the bare-mass and massive-σ deformations.
- B4K-01 (DERIVATION, CROSS). Theorem T. For a finite real gyroscopic pencil with K symmetric, G skew, a one-dimensional kernel spanned by Φ and S = ⟨Φ, Φ + GX₁⟩ ≠ 0, k_r + 2k_c + 2k_i⁻ = n(K) − [S < 0]. Scope is finite real matrices only. It is not new as a theorem (B4K-22, SAME).
- B4S-07 (DERIVATION, CROSS). For finite symmetric K with one-dimensional kernel and skew G, the l = 0 phase-mode Jordan chain has length exactly two if and only if S ≠ 0. Finite matrices only.
- B4K-22 (DERIVATION, SAME). Theorem T is the finite-dimensional, real-coefficient case of the Bronski–Johnson–Kapitula index theorem (arXiv:1207.3764v1, Theorem 3.1). Same-provider review only.
- B4K-23 (DERIVATION, SAME). For the l = 0 M-FLS pencil in (L²_rad)³, the essential spectrum of K is [0, ∞), so the L² compactness premise of that theorem fails.
- B4K-24 (DERIVATION, SAME). In the energy space X (H¹ × H¹ × Ḣ¹ positions, L² velocities), the structural hypotheses (H1)–(H3) of Lin–Zeng Theorem 2.3 are derived to hold. The compactness step is written only as a sketch of a standard argument.
- B2-17 (DERIVATION, CROSS). For M-FLS with massless σ, the slope criterion dQ/dω < 0 is not a proven sufficient condition for stability, because no theorem with verified hypotheses is available.
- B4S-13 (DERIVATION, CROSS). Absence of resolved growing modes does not establish nonlinear, orbital or asymptotic stability.
- B6-06 (DERIVATION, SAME). The form G_eff = c_s⁴/(4πK_σ) is derived from the scalar sector, and its SI value is a calibration.
- B6-08 (DERIVATION, SAME). The rotation report's J_z is the Noether identity J = m_φQ evaluated in code, not an independent measurement.
- J1R-03 and J1R-14 (DERIVATION, CROSS). Scope is the J1.1 lattice classes only. A narrower rank bound holds on one closed quadrupolar sector, and the trace-only two-hop splitting cannot match a cubic Cotton stiffness.

Unreviewed derivations (registered, not yet independently reviewed at the cited revision).
- Radial branch and identities: B1-11, B1-12, B1-13, B2-06 (E/Q > ω follows from the §3.3 identities, E/Q < 1 does not), B2-07, B2-10 (at most one nodeless decaying solution per central value p, no existence claim), B2-11 (spatial L² statement only).
- Virial identity family: C1A-06, C1A-08 (corrected bare-mass scaling), C1A-11 (ψ tail carries a power prefactor), C1A-12 (massive σ breaks the identity), C1A-15, C1A-16, C1A-17 (a sketch only), C1A-32 (assumes existence in d > 2).
- Effective geometry: B6-19 (the analytic exterior tails are exact for the exterior σ equation), B6-22 (scope of the historical "Theorem C1").
- Linear spectral limits: B4S-16 (Jordan-block linear growth is not excluded), B4S-36, B4S-41, B4K-15 (index zero still allows linear growth in time).
- J1.1 lattice classes: J1R-02, J1R-05, and the gap findings J1R-01, J1R-04, J1R-06, J1R-07, J1R-08, J1R-10, J1R-11.
- Contested: C1A-14 (DERIVATION, UNREV · CONTESTED), the undeformed local σ-source form, whose signs are re-derived only in disposition notes.

### 2.2 Conditional derivations (conditions stated)

- B4K-25 (CONDITIONAL_CONSTRUCTION, SAME). Pre-registered verdict CONTINUUM-COUNT-CONDITIONAL. Under (A1)–(A3), in X, k_r + 2k_c + 2k_i^≤0 = n⁻(K|X_pos) − [dQ/dω|σ(∞)=1 < 0]. With (A4) in addition, the l = 0 linearization has no eigenvalue off the imaginary axis and no purely imaginary eigenvalue of nonpositive Krein signature. Eigenvalues only, l = 0 only, nothing about nonlinear stability or l ≥ 1.
- B4K-26 (MODEL_ASSUMPTION, UNREV) gives the conditions. (A1) the background family is C¹ into H¹ × Ḣ¹, assumed as a background model assumption. (A2) the radial kernel of K in X_pos is span Φ, assumed. (A3) dQ/dω|σ(∞)=1 ≠ 0, assumed. (A4) n⁻ = 1 and dQ/dω < 0, assumed. The finite-box facts do not transfer to (A2)–(A4) by any argument given.
- B4S-09 (CONDITIONAL_CONSTRUCTION, CROSS). Under P1–P2, at the four sampled ω and for l = 1, 2, there are no off-axis eigenvalues with finite-quadratic-form eigenvectors. P2 (domains, vanishing boundary terms for the C/r tails) is unverified.
- B4S-08 (DERIVATION, CROSS). In the continuum the identity ⟨Φ, Φ + GX₁^∞⟩ = dQ/dω is only a formal projection, and no continuum Jordan-chain statement follows.
- B6C-12 (CONDITIONAL_CONSTRUCTION, SAME). Conditional on L_ρ ≥ 64, L_z = 80 (grids G_ref, G_h32, G_h16, G_r80), the capped solver and the constrained in-phase ansatz, at R₀ from 24 to 36, the corrected midplane force is attractive and within 1% of F_N, its on-grid part is within 1.1% of the truncated monopole control, and the energy derivative is within 1.9% of the corrected force. Since r4 the register qualifies this as holding only with the origin-centred Robin exterior condition (claims register, D1 r4 note). Under the two-centre condition the 1.9% bound fails (B6D-16, UNREV).
- B6C-13 (CONDITIONAL_CONSTRUCTION, SAME). Conditional on the first-order Legendre correction being the right fixed-charge comparison, the uncorrected historical interaction energy is not a fixed-charge interaction energy at short range.
- B2-19 (CONDITIONAL_CONSTRUCTION, UNREV). Between samples on [0.22, 0.95], under P-reg, P-err, P-pos and P-Lip(K), a sign change of dQ/dω is excluded if K < 1.727 (global) or K < 183.8 (local), a turning point if K < 67.80, and a crossing of E/Q = 1 if K < 34.36. None of the premises is established, and a record finding shows the literal 183.8 is slightly too permissive against 183.799361 (claims register, D1 r2 note).
- C1A-18 (CONDITIONAL_CONSTRUCTION, UNREV). If stationary spinning massless-hair FLS solutions exist and satisfy P5a/P5b, they obey 4πCσ∞ = E.
- B2-08 (DERIVATION, UNREV). If σ ≥ 1 implies E_ψ ≥ |Q|, E and Q are conserved, and a dispersed state has σ ≃ 1 where ψ ≠ 0, then a soliton with E < |Q| cannot decay completely into free quanta. Partial decay and dynamical instability are not excluded.
- B2-09 (DERIVATION, UNREV). Formal weak-field limit under Schrödinger–Newton scaling. The expansion is formal, not proven.
- B2-43 (DERIVATION, CROSS). Within the Levin–Rubakov large-charge approximation mapped to B2 units, C/√Q → 1/√2. Large-charge approximation only.

Model assumptions that carry these results (all kind MODEL_ASSUMPTION): B1-14 (UNREV, imposed spherical stationary reduction), B6-01 (UNREV, imposed tensor sector), B6-02 (SAME, tensor coupling set by hand), B6-04 (UNREV, inherited linearized-GR probe laws), B6C-14 (SAME, constrained configuration, no static two-body solution), B4S-15 (UNREV, a Dirichlet box cannot represent the continuum), B6D-09 (UNREV, "converged" is a stopping rule only), B6D-19 (UNREV, both exterior conditions are computational and neither is selected), J1R-17 (UNREV, review premise).

### 2.3 Numerical observations (grids, settings, reproducibility)

Radial branch, B1 (all UNREV; archived solver `sim/e7_radial.cpp`, one toolchain).
- B1-01. TEST 1 reproduces all 59 table cells within half a last place. A fixed-solver reproduction of printed output, not an independent solution.
- B1-03 to B1-07, B1-19. Core-charge and energy figures of one spherically symmetric perturbation of one family member. The endpoint charge change is below 0.003% (B1-04), but the maximum excursion is 0.00517% and fails that bound (B1-05). The "0.14%" holds with the total-energy denominator (B1-06) and fails with the injected-excess denominator (B1-07, 2.1623%).
- B1-08 to B1-10. Box doubling (r_max 40, 80, 160) shows no shrinking difference, so the energy drop is not a converged radiated-energy measurement. Spacing refinement dr 0.1, 0.05, 0.025 at fixed CFL gives sensitivities over the last refinement only.
- Reproduction command in `research/track-b/B1-e7-reproduction/REPORT.md` (Reproduction section). Not verified in this assessment.

Radial branch, B2 (independent adaptive solver; 880 valid rows, ω̃ in [0.0025364, 0.99997]).
- B2-01 (UNREV). Six historical rows reproduced to 4.005e-4 relative. Three entries differ by more than half a printed unit, cause unidentified.
- B2-02, B2-03, B2-04 (UNREV). E/Q < 1, E/Q > ω̃ and dQ/dω̃ < 0 at every valid sampled point. Smallest margin on [0.22, 0.95] is 1 − E/Q = 0.017433 at 0.95. Slope sensitivities to the four precision settings are about 1.2e-7 for ω̃ ≥ 0.21 and up to 1.1e-4 below 0.2. These are empirical sensitivities, not error bounds.
- B2-05 (UNREV). Negative control. Loose shooting gives a spurious positive slope that the validity flag catches.
- B2-13 (UNREV). There is no lower endpoint near 0.22. The branch continues to ω̃ = 0.002636893336, and the subnormal control to 0.0025364.
- B2-15 (NUMERICAL_OBSERVATION, CROSS). At the lowest archived row C/√Q = 0.689382, 2.51% below the consistently normalized Levin–Rubakov value 1/√2. A finite sample, not a limit.
- Reproducibility. `research/track-b/B2_MFLS_BRANCH_CRITERIA.md` §11 reports a full regeneration with `sh sim/lab/b2_run_all.sh` reproducing all 12 data files byte-identically to the previous revision. Not verified in this assessment.

Virial identity, C1a (spherical ground-state branch, ω = 0.30, 0.45, 0.60, 0.75, 0.90).
- C1A-03 (UNREV). |4πC/E − 1| < 5e-12 at the finest grid (largest 4.937e-12). Separate virial residuals below 4e-12.
- C1A-04 (NUMERICAL_OBSERVATION, CROSS). Error ratios 15.21 to 16.71 over h = 0.08, 0.04, 0.02. The last refinement to 0.01 is not fourth order, consistent with an undiagnosed floor of a few 1e-12.
- C1A-05, C1A-07 (UNREV). The printed ratio is not a discriminating test (non-solutions give |4πC/E − 1| ≤ 1.1e-16). The separate residuals discriminate.
- C1A-09 (UNREV). Direct α_b = 0.01 solve agrees with the corrected formula to 3.3e-12 and differs from the historical formula by 1.138e-4 to 6.015e-4.
- C1A-10 (UNREV). The audit's "five extractions agree to 3e-12" does not hold for every extraction (2.51e-10 at ω = 0.45 per `docs/research/daily-reports/2026-12-11-lab-20261211-1253-0f79.md`).
- C1A-33 (UNREV). Massive-σ control at ω = 0.6, h = 0.01, R = 56 agrees with the predicted source ratio to 1.17e-11.

Linear spectral, B4s (ω ∈ {0.30, 0.474, 0.70, 0.90}, l = 0, 1, 2, four grid/box settings, Dirichlet box).
- B4S-01 (CROSS). All 12 binding cells INCONCLUSIVE under the pre-registered rule.
- B4S-02 (CROSS). Under the tolerance reading alone, all 12 meet NO RESOLVED GROWING MODE. Non-binding.
- B4S-03 (CROSS). Largest Re λ over 48 verdict settings is 1.320615e-7, against a GROWING threshold of 1e-3.
- B4S-04, B4S-05 (UNREV). Supplementary runs (largest Re λ 3.621616e-7) and discrete Hessian positivity for l = 1, 2. Both need the qualifications of the B4k audit (B4K-14, B4K-21).
- B4S-10, B4S-11 (CROSS). Time-domain check at one setting with three seeds, slopes 6.82e-4, 6.72e-4, 6.79e-4. The masking control shows that such a fit cannot exclude small growing components.
- B4S-12 (CROSS). Fixed-wall continuation slope matches S_dir to 2.343e-8 over 20 settings.
- B4S-06 (CROSS). Analyzer regression checks, a software check rather than a physics result.
- B4S-37, B4S-38, B4S-39, B4S-40 (UNREV). Spectral symmetry control, Klein–Gordon positive control, sign agreement with B2, and the box energy sign of the ω = 0.90 mode.
- B4S-14 (UNREV). The binding verdicts are not bit-reproducible across execution contexts.

Finite-matrix index, B4k (exported B4s l = 0 matrices; exact rational arithmetic).
- B4K-02 (CROSS). Synthetic control batch 240/240 MATCH, discriminating.
- B4K-03 (CROSS). At (0.474, 0.2, 40) the binding verdict is UNCERTIFIED (re-assembly Δ = 1.01e-8 against 1e-8).
- B4K-04, B4K-06, B4K-09, B4K-12 (CROSS). 15 of 16 settings INDEX-ZERO-PROVEN, 1 UNCERTIFIED. Under the step-1 minK rule 4 of 15 hold, under the prospective rule 15 of 15. OD-005 is not resolved. "INDEX-ZERO-PROVEN" means only a zero finite-matrix count for the prepared target pairs.
- B4K-05, B4K-07, B4K-10 (CROSS). Floating-pair rule (a) gives 5 FAIL and 3 PASS on the 8 h = 0.1 settings.
- B4K-08, B4K-11, B4K-16 (CROSS). Exact sign brackets certify positive real eigenvalues of the floating companion matrices at several settings, and the floating pair at (0.474, 0.2, 40) has count 2.
- B4K-13, B4K-14 (CROSS). Dual-tolerance audit table and the B4k→B4s consistency audit (0 CONTRADICTED, 10 NEEDS-QUALIFICATION).
- B4K-21 (UNREV). Archived B4s split types and dsyev counts are outputs on unstored matrices.

Two-body scalar force, B6, B6c, B6d (in-phase S1+S1 constrained adiabatic superposition, axisymmetric grids, only σ relaxed).
- B6-03, B6-05 (SAME). The optical numbers come from prescribed metrics. The scalar force contains no inserted force law, but its initial data and boundary are constructed.
- B6-07, B6-20, B6-23 (UNREV). Bare-mass and massive-mediator historical controls are evaluations of inserted formulas or non-self-consistent profiles.
- B6C-01 (SAME). Byte-identical reproduction guard on one toolchain.
- B6C-02 (SAME). Test (a) passes marginally with the capped solver (largest deviation 1.993% at G_r52, R₀ = 36, threshold 2%).
- B6C-05 (SAME). All 140 σ solves stopped at the iteration cap.
- B6C-09 (SAME). Post hoc three-point box fits, zero residual degrees of freedom, indicative only.
- B6C-03, B6C-04, B6C-06, B6C-10 (UNREV). Tests (b) and (c) fail, the h-order is undefined, and a box-independent offset of +1.10% to +1.58% appears at R₀ = 24.
- B6D-01, B6D-02, B6D-03 (SAME). Stage 1 at G_ref. The cap effect is small, and with converged solves test (c) moves away from agreement but stays within the B6C-12 bounds.
- B6D-04 to B6D-08 (UNREV). Stage 2a with converged solves. The three B6C-12 bounds hold in 12 of 12 cells with margins 0.065, 0.011 and 0.008 pp. Test (a) fails on the six-grid retest set (G_r52, R₀ = 36, 2.0065%). Tests (b) and (c) fail at the same points as before. The B6C-07 four-quantity criterion is NOT-SUPPORTED.
- B6D-13 to B6D-18 (UNREV). Stage 2b with the two-centre condition. Gate and discriminating control pass. X1 and X2 bounds hold (maxima 0.4340%, 0.4581%). The X3 bound fails at R₀ = 24 on G_h16 (1.9263%) and G_ref (1.9015%). All 36 of 36 changes exceed the stage-2a margins. Box drift is reduced, not removed.

J1.1 review replay (J1.1 lattice classes only).
- J1R-09 (CROSS), J1R-13, J1R-15, J1R-16 (UNREV). Replay of 17 artifacts matches. The first fixture-gate run failed under Python 3.9.6 and passed under Python 3.14.8.

### 2.4 Hypotheses

- B2-14 (UNREV). ω̃ → 0 as σ(0) → 0, roughly like c/ln(1/σ₀), with c still drifting.
- B2-16 (HYPOTHESIS, CROSS). The leading correction to the large-charge estimate scales like ω̃^½. Logarithmic corrections not excluded.
- B2-21 (UNREV). The three source-table differences come from the source's discretization. Untested.
- B6C-07 (HYPOTHESIS, SAME). The non-asymptotic h-behaviour is dominated by the capped SOR. Its pre-registered four-quantity test came out NOT-SUPPORTED (B6D-07, UNREV), and the daily report of 12-10 says the narrower registered sentence is only consistent with the data, not tested.
- B6C-08 (HYPOTHESIS, SAME). The box error comes from the origin-centred Robin condition and finite L_z. Stage 2b supports the drift part (B6D-18, UNREV).
- B6C-11 (HYPOTHESIS, SAME). The short-range offset comes from overlap effects of the constrained ansatz.
- B4S-17 (UNREV). The lift of the l = 1 translation pair is a box effect. Only two box sizes were run.
- B4S-18 (UNREV). The ω = 0.90, l = 0 mode near 0.043i is a quasinormal resonance. No width computed.

### 2.5 Open questions

- Continuum and nonlinear stability: B2-22, B2-23 (GSS framework with a massless partner), B2-30 (full-space kernel), B2-42 (transfer of Schrödinger–Newton stability), B4S-19 (other frequencies, l ≥ 3), B4S-20 (nonlinear and orbital stability), B4S-21 (threshold resonances), B4S-22 (rigorous D7), B4S-23 (rigorous l = 0 count), B4S-24 (CROSS, continuum Jordan structure), B4S-25 (the 0.043i mode), B4K-17 (CROSS, continuum l = 0 count), B4K-27 (SAME, box convergence, truth of (A2), sign of dQ/dω on the whole branch), B4K-28 (requirements of GSS, KKS and Pelinovsky; Lin–Zeng trichotomy).
- Branch and between-sample control: B2-24, B2-25 (exact ω → 0 asymptotics and normalization), B2-27, B2-28, B2-29, B2-31, B4S-29.
- Dynamics: B1-15 to B1-18, B2-26 (X3 beyond one test, X4, long time), B4S-27, B4S-28 (a time-domain check that actually bounds growth).
- Finite-matrix index: B4K-18 (OD-005 wording), B4K-19 (cause of the rule (a) FAIL at (0.90, 0.1, 60)), B4K-20 (answered by B4K-22, status still UNREV).
- Virial identity: C1A-19 (CROSS, non-spherical solutions), C1A-20, C1A-21 (CROSS, whether the relation is published), C1A-22, C1A-23 (CROSS, necessity of P4/P5), C1A-24 (CROSS, review state).
- Two-body force and geometry: B6-09 (SAME, combined σ and tensor exchange), B6-10 to B6-16, B6C-15 to B6C-19, B6D-10 (answered by stage 2b), B6D-11 (algebraic error bound), B6D-12, B6D-20 (two-centre algebraic error, joint (L, h) extrapolation).
- Method and literature: B4S-26 (future pre-registrations), B4S-30 (bit-level reproducibility under Apple Accelerate), B4S-31 (novelty of D7 and B4s), J1R-18.
- Spontaneous formation (ladder X5) has no register entry. The technical report lists it only as unregistered statement U-7, and the article carries a placeholder for it.

---

## 3. Numerical results and reproducibility

Reproducible by command, as stated in the artifacts (not re-run for this assessment).
- Claims register machine check, `python3 -I sim/lab/d1_register/check_register.py`, reported to exit 0 on r4 with the status-rule hash unchanged and negative controls exiting 1 (the D1 r4 lab report §2).
- Technical report checkers for Section 3, the Section 4 force part and the Section 4 C1a part, and the strongest-claims audit scripts (commands quoted in the technical report draft editorial lines). The Section 3 and force checkers fail rule S0 by design on any file with later blocks, which relies on a reconstructed-copy convention the owner has not ratified (`docs/research/daily-reports/2026-12-11-lab-20261211-1253-0f79.md`, unresolved obstacles).
- Article checker `check_article.py` reported PASS with 52 corrupted copies all failing (`docs/lab/D3_R1_REPORT.md`).
- Per-artifact pipelines: B1 (`research/track-b/B1-e7-reproduction/REPORT.md`), B2 (`research/track-b/B2_MFLS_BRANCH_CRITERIA.md` §11), B4s (`research/track-b/B4s-linear-spectral/REPORT.md` §10), B4k (Reproduction sections of `research/track-b/B4k-krein-index/REPORT*.md`), B6c (`research/track-b/B6c-two-body-force-convergence/REPORT.md` §10), B6d (`research/track-b/B6d-two-body-solver-control/REPORT_STAGE2B.md` §11 and the stage 1 and 2 command sections).
- Repository checks `make verify`, `make replay-check` and `make stage0-verify` reported exit 0 in the C1 novelty matrix r4 workspace (the C1 novelty matrix §13.2). That snapshot had no Git metadata, so exact-head verification remained an integration obligation.

Convergence evidence.
- C1a shows near fourth-order convergence over three refinements and a floor at the last (C1A-04, CROSS).
- B2 reports byte-identical regeneration and precision-setting sensitivities that are region-dependent (B2-04, UNREV). B2-37 (RETRACTED) withdrew a blanket precision claim.
- B4s verdicts rest on two grid spacings and two boxes per frequency. The strict refinement reading is at rounding level and drives every INCONCLUSIVE verdict (B4S-01, CROSS; B4S-14, UNREV).
- B6c has an undefined h-order for every force quantity (B6C-06, UNREV). After convergence the h-order of F_corr is still inadmissible (B6D-07, B6D-12, UNREV).
- B1 energy loss shows no shrinking difference under box doubling (B1-08, UNREV).

Known numerical caveats.
- B4s binding verdicts are not bit-reproducible, and thread pinning alone does not fix it (B4S-14, B4S-30, UNREV).
- LAPACK dgeev misclassifies near-zero real pairs as complex at several exported matrices (B4K-08, B4K-11, CROSS). The (0.90, 0.1, 60) FAIL is unassigned (B4K-19). The 12-10 daily report also records a wrong dsyev near-kernel sign at (0.474, 0.1, 60) and a stored n_neg_K = 2 against an exact count of 1 at (0.70, 0.1, 60). Those two items are not verified in this assessment.
- The prospective minK tolerance sits above the 1e-8 step-1 rule because the stored field is printed at 5e-8 resolution (B4K-03, B4K-13, CROSS; OD-005).
- Every original two-body σ solve was capped (B6C-05, SAME). "Converged" in later stages means only a max-update below 1e-11 (B6D-09), and the algebraic error is unbounded (B6D-11, B6D-20). The X3 excess at G_ref is 0.0015 pp, which an unbounded algebraic error could matter for.
- The stage-2b SHA-256 manifest fails for 7 of 9 data files (CRLF at hashing time, as reported), which blocks promotion of B6D-13 to B6D-20 under rule (h) (claims register, D1 r4 note).
- Pre-registration-before-data ordering for B4k steps 3b and 4 and B6d stage 2b is self-attested, because the lab workspace had no Git history (`docs/research/daily-reports/2026-12-10-lab-20261210-1500-3482.md`).
- The B6d stage-2a report prose prints −3.890% where the data give −3.8894815% (B6D-06).
- B1 was run under Python 3.9.6, which failed the J1.1 fixture gate in another context (J1R-16). Toolchain dependence of B1 is not verified in this assessment.

---

## 4. Negative and inconclusive findings

Inconclusive.
- All 12 binding B4s cells are INCONCLUSIVE (B4S-01, CROSS). The verdicts carry no information beyond "no resolved growth at rounding-level precision" (B4S-14, UNREV).
- B4k at (0.474, 0.2, 40) is UNCERTIFIED (B4K-03, CROSS). 11 of 15 INDEX-ZERO-PROVEN verdicts hold only under the prospective tolerance (B4K-12, CROSS).
- The continuum l = 0 count is conditional, not proven (B4K-25, SAME; B4K-26, UNREV).
- Whether the X3 excess under the two-centre condition survives a joint (L, h) limit and a bounded algebraic error is unresolved (B6D-20, UNREV).
- The time-domain check is consistent with linear-in-time growth and supplies no bound on exponential rates (B4S-10, B4S-11, CROSS; B4S-41, UNREV).

Negative, mathematics and criteria.
- The slope criterion is not a proven sufficient condition for M-FLS (B2-17, CROSS).
- E/Q < 1 does not follow from the historical identities (B2-06, UNREV).
- The BJK compactness premise fails in L² for the l = 0 problem (B4K-23, SAME).
- Theorem T is not new as a theorem (B4K-22, SAME), and the C1 matrix finds no novelty in any row (C1N-01 to C1N-04, UNREV).
- Index zero does not exclude linear growth (B4K-15, B4S-16, UNREV).
- A massive σ breaks the virial identity (C1A-12, UNREV).
- The historical bare-mass formula is wrong at first order (C1A-08, C1A-09, UNREV; B6-07, UNREV).
- The historical ψ tail is wrong (C1A-11, UNREV).
- The printed ratio 4πC/E is not a discriminating test (C1A-05, UNREV).

Negative, numerics and historical claims.
- The historical "core charge change below 0.003%" fails for the maximum excursion (B1-05, UNREV).
- "0.14% of the excess energy" fails with the excess denominator (B1-07, UNREV).
- The TEST 2 energy drop is not a converged radiated-energy measurement (B1-08, UNREV).
- The historical core charge 69.584 is not the initial value (B1-03, UNREV).
- Three B2 source-table entries exceed rounding, cause unknown (B2-01, UNREV).
- The historical dQ/dω̃ column is a backward secant, off by up to 53.2% as a local derivative (B2-12, UNREV).
- There is no lower branch endpoint near 0.22 (B2-13, UNREV).
- "Stable for all ω̃ in (0, 1)" is not determined (B2-18, UNREV).
- The coarse-pool global slope test fails (B2-20, UNREV).

Negative, gravity and two-body force.
- The spin-2 sector is imposed, the tensor coupling is set by hand, the optical numbers come from prescribed metrics, and the probe laws are inherited (B6-01, B6-04, UNREV; B6-02, B6-03, SAME). Within the registered work the model does not produce relativistic gravity or a spin-2 field.
- B6c tests (b) and (c) fail (B6C-03, B6C-04, UNREV). The h-order is undefined (B6C-06, UNREV). A short-range offset of +1.10% to +1.58% persists (B6C-10, UNREV).
- The capped-solver pass of test (a) does not survive convergence on the six-grid retest set (B6D-05, UNREV).
- The B6C-07 solver-artifact hypothesis fails its pre-registered criterion (B6D-07, UNREV).
- The B6C-12 X3 bound fails under the two-centre condition, and all three bound quantities are boundary-sensitive beyond their margins (B6D-16, B6D-17, UNREV).
- C3's unprojected penalised spin-2 dynamics leave the constraint surface, so the penalties do not remove the longitudinal modes there (C1N-04, UNREV). Scope is C3's construction only.

Negative, J1.1 review (lattice classes only).
- Verdict PARTIAL with critical and major gate findings (J1R-01, J1R-04, J1R-06, J1R-08, J1R-10, J1R-11, UNREV; J1R-14, CROSS). J1R-12 is UNREV · CONTESTED.

Retracted statements (23, never to be reused). B2-32 to B2-41, C1A-25 to C1A-31, B6-17, B6-18, B4S-32 to B4S-35. The most consequential are B4S-33 (continuum multiplicity change), B2-32 (GSS Assumption 3 fails), B2-33 (unconditional subadditivity) and C1A-27 (every premise necessary).

Withdrawn outside the register. The C1 matrix withdrew its r3 sentence crediting reflection for the factors of two in Theorem T, its r1 ESTABLISHED label for R2a and its r1 POTENTIAL-EXTENSION label for R2b (the C1 novelty matrix §13.3; daily report of 12-11).

Errata candidates. the errata-candidates list lists 22 corrections to frozen historical documents (E-01 to E-22) and 4 to living documents (L-01 to L-04). All are proposals awaiting owner and independent review, and all inherit the UNREV status of their register entries.

Operational failures (not evidence for or against any claim). The 12-06 B4k timeouts, the B6b scope rejection, the 12-10 audit rejection on revision budget, and the 12-11 C1 rejection for writing outside scope (lab backlog; daily reports of 12-10 and 12-11).

---

## 5. Scientific review provenance

Cross-provider review (43 entries), each mapped to a committed accepting record of the cited revision under the D1 r2 status rule.
- B2-15, B2-16, B2-17, B2-43. Record `t1129-d71986/r3-codex-inv52.json`.
- C1A-01, C1A-02, C1A-04, C1A-13, C1A-19, C1A-21, C1A-23, C1A-24. Record `t1129-f80d09/r2-antigravity-inv62.json`.
- J1R-03, J1R-09, J1R-14. Record `t1129-e273f6/r0-claude-inv39.json` (Claude reviewing a Codex-authored review).
- B4S-01, -02, -03, -06 to -13, B4S-24. Record `t1203-57304c/r3-antigravity-inv95.json`.
- B4K-01, -02, -03, -16 (`t1208-776601/r0-antigravity-inv143.json`); B4K-04, -05 (`t1208-9b10a8/r1-antigravity-inv148.json`); B4K-06, -07, -08 (`t1208-147b11/r0-antigravity-inv151.json`); B4K-09 to -12 (`t1210-a1312b/r0-antigravity-inv181.json`); B4K-13, -14, -17 (`t1210-cbd0bf/r1-antigravity-inv169.json`).

Same-provider fresh-session review (24 entries). Not sufficient for a headline claim.
- B6-02, -03, -05, -06, -08, -09. Record `t1129-cd4330/r1-claude-inv28.json`.
- B6C-01, -02, -05, -07, -08, -09, -11, -12, -13, -14. Record `t1130-15b529/r0-claude-inv48.json`.
- B6D-01, -02, -03. Record `t1208-2a9e35/r0-claude-inv156.json`.
- B4K-22, -23, -24, -25, -27. Record `t1210-96c6cf/r0-claude-inv189.json`.

No accepted review at the register level (156 UNREV, 2 UNREV · CONTESTED), with recorded reasons.
- B1 (19 entries). An accepting record exists but its review text is withheld (rule e).
- B6D-04 to B6D-12. Accepting record t1210-ec4131 r3 exists, review text withheld (rule e).
- B6D-13 to B6D-20. Same-provider record exists, but the rule (h) unchanged-since-review check fails on 7 of 9 data files.
- C1N-01 to C1N-04. No record of t1211-7405d0 in the register snapshot.
- B4K-18, -19, -21, -26 (partial mapping), B4K-15, B4K-20, B4K-28 (no covering disposition).
- 28 earlier entries mapped only partially, including B2-02, B2-04, B2-19 and the contested C1A-14 and J1R-12 (claims register, D1 r2 note).

Reviews recorded in daily reports but not yet reflected in the register or the drafts. These are provenance claims only and are not verified in this assessment.
- C1 novelty matrix r4 accepted cross-provider (PR #71). The matrix header still reads UNREVIEWED.
- D1 r4 register update accepted cross-provider (PR #72). The register still states that r4 is UNREVIEWED until a record of that task accepts it.
- Technical report Section 4 C1a part accepted cross-provider with minor findings (PR #73). The draft header still says it is UNREVIEWED and needs a cross-provider read.
- Technical report Section 4 force part reviewed same-provider only (PR #70), with five minor findings open.
- Article D3 r1 accepted cross-provider as a draft (PR #74). The D3 r1 report header still says UNREVIEWED.
- Stage 2b and B4k step 4, the two most consequential results of 12-10, have same-provider review only (`docs/research/daily-reports/2026-12-10-lab-20261210-1500-3482.md`).

---

## 6. Literature and novelty findings (C1 novelty matrix)

Source is the operative matrix, §12.1 as amended in §13 (the C1 novelty matrix). Every category is a mechanical rule output. No row meets the pre-registered novelty step, and no novelty is claimed.

Likely known prior art (ESTABLISHED or REFORMULATED).
- R1, the virial identity 4πCσ∞ = E. REFORMULATED through the trace identity and Laue's theorem (C1N-01, UNREV; C1A-02, CROSS). Closest prior work is Giulini 2018 (Theorem 1) and the Levin–Rubakov large-charge estimate E = 4πφ₁C, exact only in the large-Q limit. Nugaev–Smolyakov 2017 was checked and is not prior art. Reading the identity as M_g = M_i adds a model identification (technical report draft §4.19, U4C-1, unregistered).
- R4, Theorem T. REFORMULATED, the finite-dimensional case of Bronski–Johnson–Kapitula Theorem 3.1, and it also follows from Lin–Zeng Theorem 2.3 (C1N-02, UNREV; B4K-22, SAME). The project's self-contained proof, synthetic control and certified evaluations are not claimed as new.
- R3a, R3c, R3d (causal-set Myrheim–Meyer dimension, Sorkin's d'Alembertian, Lorentz invariance of sprinkling). ESTABLISHED within their cited regimes. R3b (longest chain) is REFORMULATED from Baik–Deift–Johansson and Bornemann. These rows have no register entries.

Possibly new, status unknown.
- R1, the exact all-Q identity for massless-hair FLS Q-balls outside the large-Q estimate. Unknown whether novel (C1N-01, UNREV; C1A-21, CROSS). The search was two queries and is inconclusive, not negative. A forward-citation search on arXiv:1010.0030 and arXiv:1805.11929 is the next step.
- R5, E/Q < 1 together with strict dQ/dω < 0 at the sampled frequencies. POTENTIAL-EXTENSION, unknown whether novel (C1N-03, UNREV). The energetic sub-claim and the non-strict trend are REFORMULATED from Loiko–Perapechka–Shnir 2018. The strict slope is a numerical observation (B2-04), not a stability theorem (B2-17).
- The application of Lin–Zeng to M-FLS l = 0 is described in the 12-10 daily report as a routine use of a published framework, with novelty unknown. It has no C1 row.
- The novelty of D7 and of the B4s spectral computation is an open question (B4S-31, UNREV).

Unresolved.
- R2a, the Weinberg–Witten theorem as used in C3. UNRESOLVED, because the author retrieved only the abstract and the substitute allowance is exhausted. Resolution needs a dated pre-registration amendment approved by the owner.
- R2b, the C3 lattice spin-2 operator. UNRESOLVED by rule gap I3, with the scoped negative result C1N-04.

Reference verification. Only LPS2018 is "content checked (partial)" in `publication/2026-12/REFERENCES.md`. Giulini2018 and LevinRubakov2011 are record and abstract only for D1, although the matrix author reports retrieving their locators. Deser1970 is abstract level. Task C2 (verify every reference cited in the drafts) has not started, and the article has 12 "ref needed" items (lab backlog; `docs/lab/D3_R1_REPORT.md`). GSS, KKS, Pelinovsky, Kollár–Miller and Kapitula–Promislow were not retrieved, so the relation of the conditional count to those theorems is unchecked (B4K-28; daily report of 12-10).

---

## 7. Remaining scientific questions before 12-21

The 12-21 cutoff allows new research only to resolve a review finding or a reproduction gap in a claim the drafts already make (lab backlog, timeline). Within that rule, the questions that would most change what the drafts may say are these.

1. Cross-provider review of B4k step 4 (B4K-22 to B4K-27) and B6d stage 2b (B6D-13 to B6D-20). These carry the non-novelty of Theorem T and the boundary dependence of B6C-12, and both are same-provider only.
2. The stage-2b manifest. Show that the present file bytes are the analysed bytes, then regenerate the manifest under a pre-registered, hash-diff-recorded task, so that rule (h) can pass.
3. The withheld t1210-ec4131 and B1 review texts. Release them, or commission fresh cross-provider reviews of B6D-04 to B6D-12 and of B1.
4. OD-005, so that the B4k verdict wording can be fixed.
5. Whether the X3 excess persists under a joint (L, h) extrapolation with a bounded algebraic error, and whether tests (a) to (c) and B6D-05/06 change under the two-centre condition (B6D-11, B6D-20). The stage-2b data at G_r52, R₀ = 36 give X1 = −0.2402%, so the test (a) failure of B6D-05 may itself be boundary-dependent (technical report draft §4.5). This is not verified in this assessment.
6. An exact bracket for the rule (a) FAIL at (0.90, 0.1, 60) (B4K-19). Cheap and decisive.
7. Forward-citation search for R1's exact identity and R5's strict slope, and an author-side retrieval of Weinberg–Witten under an approved amendment (C1A-21, C1N-01, C1N-03).
8. Register the M_g/M_i ≡ 4πC/E identification as a MODEL_ASSUMPTION (U4C-1) and decide on U4C-4.
9. Spontaneous formation (X5) and unrestricted 3D validation (X2) have no registered evidence. The B3, B4 and B7 backlog items have not produced registered results. The release text must say these are untested rather than imply otherwise.
10. Whether (A2) to (A4) can be proven or tested, and whether the box counts converge (B4K-27). The 12-10 daily report deferred the continuum derivation as too large for the drafts. It is unlikely to close before 12-21, and the drafts should keep it as an open question.

---

## 8. Technical report readiness

The draft header states that Sections 3 and 4 are drafted and UNREVIEWED as sections, and the other sections are still the outline (technical report draft, header and outline).

| Section | State | Blocking issues |
|---|---|---|
| 1. Foundational hypothesis and neutrality standard | Missing (outline only) | Must be written. The article's §1 and §2 rely on documents outside the register (provenance tags only). |
| 2. Model classes and assumptions registers | Missing | Partly covered inside §3.2, §4.2 and §4.17. No consolidated section. |
| 3. M-FLS solitons (B1, B2, B4s) | Drafted (D2 r2), UNREVIEWED as a section; checker reported passing | No B4k content at all. The draft contains no B4K entry, no OD-005 reading and no INDEX-ZERO verdict, although the article cites them. The B4k audit's six NEEDS-QUALIFICATION report lines (B4K-14) are not applied, and applying wording W1–W6 needs an authorized change to the Section 3 checker vocabulary (daily report of 12-10). |
| 4, force part (B6, B6c, B6d) | Drafted (D2 r3, revised r1), same-provider review only | §4.5 says stage 2b is "not in the register", which is stale since r4 registered B6D-13 to B6D-20. Five minor findings R1-F1 to R1-F5 are open. The §4.6 wording "not a coarse-grid artefact" conflicts with the POSSIBLE-ARTEFACT verdict of the unmerged Section 7 draft (daily report of 12-11). A cross-provider read is still required. A leftover "Placeholder" line for the C1a part remains and is superseded by the next block. |
| 4, C1a part | Drafted (D2 r4) | The header says UNREVIEWED, while the 12-11 daily report records a cross-provider accept with minor findings. Reconciliation not verified in this assessment. The audit marks the M_g = M_i shorthand as needing qualification and one C1a audit sentence as unsupported (§4.20). |
| 5. Relativistic gravity and spin-2, J1.1 and Stage 3 review | Missing | Must stay within disclosed J1.1 material. Only three J1R entries are CROSS. R2a is unresolved. |
| 6. Causal-set and relational models | Missing | The C1 rows R3a to R3d have no register entries, and the article keeps a placeholder for these families. |
| 7. Negative results and their scope | Drafted as D2 r5 r1, not merged, awaiting re-review | Deferred on 12-11 when the Claude cap was reached. 11 r0 findings. |
| 8. Numerical methods, controls, error budgets | Missing | Partly scattered in §3 and §4. No error-budget table. |
| 9. Contribution provenance and review methodology | Missing | Section 5 of this assessment can seed it. |
| 10. Reproducibility instructions | Missing | Commands exist per artifact (Section 3 above). Exact-head verification and toolchains must be recorded. |
| 11. Open problems | Missing | Partly in §3.8 and §4.7/§4.18. |

Every `[unreg: …]` statement in the draft (U-1 to U-7, U-A1 to U-A8, U4-1 to U4-27, U4C-1 to U4C-25) is marked not yet eligible for the article. The model's own field equations (U-1) are among them, which means the basic model definition is not yet a registered entry.

---

## 9. Popular-science article readiness

State. First full draft (D3 r1, revision 3), 4,566 body words, within the 3,000 to 5,000 target. Its checker reports PASS and 52 discriminating controls (`docs/lab/D3_R1_REPORT.md`). It is not release-ready, and its own editorial line says so.

Open items before release text (`docs/lab/D3_R1_REPORT.md`).
- 44 citations to UNREVIEWED entries (23 IDs) must be reviewed or removed. The most consequential are B6-01, B6D-15, B6D-16, B6D-17, B6D-19 and B4K-26.
- 12 "ESTABLISHED: ref needed" textbook statements need verified references (task C2).
- 3 placeholders (spontaneous formation X5, discrete and relational families as a whole, repository URL with licence and contact).
- The approved-heading list and the untagged-sentence allowlist have been audited only by the author.

Scope discipline. Good on the whole.
- The headline zones cite only CROSS entries (B4S-01, B4S-13, B4K-01, B4K-17, B4K-03, C1A-02) and are deliberately weak.
- The N3 sentence appears in §9 and the Conclusions.
- σ read as "space" is labelled a hypothesis.
- Theorem T non-novelty, both OD-005 readings, the conditional radial count and the origin-centred qualification of B6C-12 are carried.
- The negative gravity result is stated plainly.

Risks of overstatement.
- §5 says the lumps attract "[reg: B6C-02]" without mentioning that test (a) of B6C-02 does not survive convergence on the six-grid retest set (B6D-05, UNREV). Attraction itself holds on all grids, but a reader may take B6C-02 as a clean pass.
- §5 and §7 depend on unreviewed stage-2b entries for the boundary sensitivity. If those entries are removed rather than reviewed, the B6C-12 sentences lose their most important caveat. Review is preferable to deletion here.
- §6 cites B4K-22 (SAME) for the non-novelty of Theorem T. That is correct for the body, but the article's "What this draft does not yet support" section correctly keeps it out of the headline. This must survive editing.
- §3 cites LPS2018 with an "ESTABLISHED" tag, and the identification of the project's model as a special case rests on B1-13 (UNREV) and on a mapping D1 did not re-derive (`publication/2026-12/REFERENCES.md`).
- §8 describes the J1.1 review findings. It must keep to disclosed J1.1 material and cite only the J1R entries.
- The checker cannot judge whether a sentence says more than its entry, so a careful cross-provider read remains necessary (`docs/lab/D3_R1_REPORT.md`, limitations).

---

## 10. Outstanding owner decisions

Formally open in the owner decisions register.
- OD-005. May the B4k INDEX-ZERO-PROVEN verdicts that depend on the prospective minK tolerance be reported as proven with the step-1 result shown beside them? Options A (accept with both readings), B (publish only the step-1 passes as proven) and C (pre-registered redo). The lab recommends A. It blocks the final B4k wording in the technical report and the article. Its text says "9 of the 12", which predates step 3b. The register now has 11 of 15 verdicts that hold only under the prospective rule (B4K-12).

Raised in the 12-11 daily report but not yet entered as OD items.
- Authorize the stage-2b manifest correction, or direct regeneration of the data.
- Release the withheld t1210-ec4131 review text, or commission a fresh cross-provider review of B6D-04 to B6D-12.
- Ratify the reconstructed-copy convention for the checkers' S0 rule, or authorize an additive checker revision.
- Approve a dated pre-registration amendment for the C1 matrix (Weinberg–Witten retrieval, element-by-element classification of bundled rows) and rule on deviation D10.
- Decide whether D2 sections require cross-provider review by default.
- Sign off on the article's approved-heading list and untagged-sentence allowlist, or assign a cross-provider sign-off.
- Consider a higher Claude daily cap or moving some authoring to other providers.

Other pending owner items.
- The errata and provenance proposals (the errata-candidates list; the provenance-inconsistencies list §5 and §6.5). These cover stale review headers in B2, C1a and B4s, withheld B1, D1 and A1 review texts, the B2-19 threshold wording, and the C1a F3 sign dispute (C1A-14).
- Authorization to change the Section 3 checker vocabulary so that the B4k audit wording can be applied (daily report of 12-10).
- The 12-31 release itself remains an owner decision (lab backlog, timeline).

---

## 11. Operational blockers and resource availability

- On 12-10 and 12-11 the Claude daily cap of 24 invocations was the binding constraint. Each research window ended early in BLOCKER, and one D2 section was deferred unreviewed each day (daily reports of 12-10 and 12-11). Codex and Antigravity ran 6 invocations each on both days, the ceiling raised under OD-004 until 12-31.
- The daily handoffs of 12-10 and 12-11 were not marked ready for review because of a readiness-rule defect, fixed on 12-12, and their evidence is recovered through a catch-up handoff.
- Earlier losses (12-05 to 12-07) came from the Claude 5-hour usage limit, an oversized task and an unretried network failure (`docs/lab/OPERATIONS_ASSESSMENT_2026-12-08.md`). These are operational and not scientific findings.
- Patch-size and write-scope rules have rejected completed work several times. Each rejection is recorded as operational (lab backlog; daily reports).
- The OD-004 entry in the owner decisions register renders its "Blocks" and "Can continue meanwhile" fields as character-split lists. This is a display defect only.

---

## 12. Overall readiness verdict for 12-31

Verdict. Not ready today, and achievable on 12-31 only as a narrowly scoped provisional release whose headline claims are few and deliberately modest. The reviewed core is real but small. It consists of the virial identity under sufficient premises with no novelty claimed (C1A-01, C1A-02), Theorem T as a finite-matrix statement that is not new (B4K-01, B4K-22), an inconclusive linear spectral test (B4S-01), finite-matrix index counts whose wording awaits OD-005 (B4K-12), and a clear negative result on gravity in the registered work (B6-02, B6-03). Everything else must either be reviewed in time or appear only as clearly marked open or unreviewed material, or be left out.

Main risks.
1. Review capacity. The two most consequential recent results (stage 2b, B4k step 4) are same-provider only, and Claude's daily cap has ended the last two research windows early.
2. Technical report coverage. Nine of eleven sections are missing, Section 7 is unmerged, and Section 3 omits B4k entirely even though the article relies on it.
3. Data provenance. The stage-2b manifest failure and the withheld review texts keep key entries UNREV regardless of their content.
4. Document staleness. Several headers and texts lag behind the register and the review records (technical report §4.5, C1a and article headers, OD-005 counts). A reader could take an outdated status as current.
5. References. Task C2 has not started, and twelve article statements lack verified sources.
6. Pressure to promote. The deadline creates pressure to soften the INCONCLUSIVE verdicts, to state the conditional continuum count as proven, or to drop the boundary-condition caveat of B6C-12. None of these is acceptable under the register's rules.

Scientific integrity takes precedence over the deadline. The lab backlog and the publication README both state that the deadline never changes how a claim is classified. If the review, reference and report work above cannot be completed by 12-21, the right response is to narrow the release scope or move the date, never to raise a claim above its register status, remove a negative result or soften a failure.
