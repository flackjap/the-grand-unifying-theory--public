# Independent findings on B6D-04 through B6D-12

**DERIVATION — verdicts.** Applying the adjacent preregistration to the observations below gives six CONFIRMED and three NEEDS-REWORDING. The origin-boundary maxima and the secondary flip survive. The three qualifications concern standalone wording in light of later evidence. These are findings only. No status, draft, or scientific specification changes.

**Provenance.** The snapshot lacks Git metadata. The requested pre-run commit could not be made. An initial shell heredoc failed and produced an empty file. The corrected PREREG.md was frozen before arithmetic or solves with SHA-256
`cc63cdce96caf546c047f4bc3de9a3950fbdc9e59e94c08eac6a10d5a6b240c1`.
Archived maximum rows had been visible during setup, as disclosed in the freeze. The hash records content, without independently establishing chronology. The procedural result is partial. No missing scientific comparison was inferred from that limitation.

**NUMERICAL_OBSERVATION — reproduction for every numerical statement below.** From the snapshot root with the supplied scratch environment run
`bash sim/lab/b6d/xreview_stage2a_t1231-97a785/reproduce.sh`.
Outputs are in `data/lab/b6d/xreview_stage2a-t1231-97a785/`. The original same-directory repeat missed four absolute script paths. Its portability claim is withdrawn. Revision 1 builds repository-relative paths and rejects absolute paths and parent traversal. In revision 1, a fresh copy of only the manifest and its listed files under `$LAB_SCRATCH/relocated` passed the full reproduction command, including manifest comparison and all 37 hash checks. The program compares the new manifest to the saved one when present. SHA256SUMS.txt covers scientific inputs, scripts and generated tables. This narrative and the frozen preregistration are authored documents. Apple clang 21.0.0 arm64 via g++ issued cache permission diagnostics through the system launcher. Compilation and execution succeeded. In scratch with unchanged copies of Makefile and sim/verify_regressions.cpp, `make verify` gave **SUMMARY: 30 passed, 0 failed**.

### Model assumptions register — archived M-FLS stage 2a

MODEL_ASSUMPTION applies to premises and computational settings. DERIVATION applies to the result type and scope from those premises.

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Candidate continuous coupled fields, no inference about microscopic space | IMPOSED | neutrality standard §4.1 |
| Mathematical model | Constrained in-phase S1+S1 adiabatic superposition, only σ relaxed | IMPOSED | REPORT_STAGE2.md:28,283 |
| Discretization | Axisymmetric finite differences, three spacings at one reference box and finite box variants | COMPUTATIONAL | PREREG_STAGE2.md §2 |
| Regulator / cutoff | Finite mesh and domain, iteration cap and stopping tolerance | COMPUTATIONAL | ibid. |
| Boundary conditions | Origin-centred Robin σ and analytic exterior monopole tail | IMPOSED | REPORT_STAGE2.md:28,307 |
| Other numerical choices | Double SOR, 5000 versus final checkpoint up to a million, max-update below 1e-11, deterministic, no seed | COMPUTATIONAL | solver one mode, PREREG_STAGE2 §§2–3 |
| Excitation ladder | X0 imposed axial pair. X1 stationary pair unknown. X2 unrestricted validation unknown. X3 symmetry-preserving stability unknown. X4 symmetry-breaking stability unknown. X5 formation unknown | IMPOSED / UNKNOWN | REPORT_STAGE2:28,283 |
| Geometric facets | Three spatial dimensions with axial reduction, ordinary spatial topology, cylindrical coordinates and flat background inherited. Mesh adjacency computational. Causal structure, effective metric, operational distances, curvature and clock behaviour untested | INHERITED / COMPUTATIONAL / UNKNOWN | solver grid and REPORT_STAGE2:28 |
| Result type | Conditional construction and numerical audit | DERIVED | comparison below |
| Scope sentence | Only this configuration, solver, finite grids, boundary and tail. No stationary pair, continuum, gravity, model-family or foundational conclusion follows | DERIVED | premises above |

### Revision addendum, 2026-12-31

**DERIVATION (F2–F3).** Apply the frozen stale-framing rule to each Claim as quoted on its own. Separately evaluate the register with its notes. The first review used the r4 note to rescue 10 alone. I withdraw that exception. With their notes, 09–11 all accurately record historical findings or questions. The suggested edits apply only to standalone reuse. The register already supplies the qualifications. This revision leaves the original freeze unchanged. Commit order cannot be established.

**DERIVATION from PREREG_STAGE2 §§6–7.** At centers 24, 30 and 36 require all contributing solves to stop for a final comparison. On G_ref, G_h32, G_h16 and G_r80 compare absolute percentage deviations before rounding against inclusive limits 1, 1.1 and 1.9 respectively for X1, X2 and X3. A single exceedance defeats that bound. Missing coverage cannot establish passage. For each checkpoint require negative corrected force and derivative, force magnitude spread (maximum/minimum minus one) at most 2%, and X1 deviations at most 2% both directly and after Richardson extrapolation for (a). Add G_r52 and G_z60 for the secondary comparison. Test (b) limits X2 deviation to 2%. Test (c) limits X3 deviation to the larger of 2% and twice the quadrature sum of maximum h-grid fractional shifts from reference in force and derivative, in consistent units. A flip requires opposite decisions. Order support requires all four quantities at every center with admissible fits and stopped solves.

### How to read the evidence

**DERIVATION.** I implemented the arithmetic independently from PREREG_STAGE2 §§1–3,6–7 and the solver tail expression (e7_two_body_b6d.cpp:600–606). Neither stage-2 analysis program was imported or copied. The archived stage manifest authenticates the preregistration, gate, ladder, diagnostics and verdict inputs. Gate acceptance is inherited from gate.csv. The re-solve set is restricted to the requested decision cells.

In numbers.csv keys are ladder.csv (id, R, cap), with single0 at zero, pairs at the center and its two neighbours. The following column map applies to every shorthand in that table. For single0 use E_tot, Q_tot, S1_C_1d and S1_omega as \(E_1,Q_1,C,\omega\). For pairs use E_tot, Q_tot, F_ext, F_raw and Lr. With \(a=R^2/4,w=a+t^2\),
\[
 A(t)=\pi C^2(a/w^2-2/w),\quad U(R)=E-2E_1-(1-C/R)\omega(Q-2Q_1),\quad
 D_1=[U(R-1)-U(R+1)]/2.
\]
X1 divides F_ext by \(-E_1^2/(4\pi R^2)\), X2 divides F_raw by \(A(0)-A(L_r)\), and X3 divides D1 by F_ext. Signed table percentages are \(100(X_i-1)\), with absolute deviations for bounds. Fit indices 3–6 denote U, D1, X3 and F_ext respectively. For the imposed fit \(y_h=b+c h^p\), dividing consecutive differences cancels both constants. The resulting ratio \(((.32/.25)^p-1)/(1-(.16/.25)^p)\) increases for positive p since the numerator divided by p increases and the denominator divided by p decreases (integrate the corresponding exponentials). Bracket and bisect on the prescribed interval. Richardson uses the last two spacings and falls back to p=2. Recompute the c threshold from both relative spreads per checkpoint. The six-grid a2 extension is secondary. Each aggregate is a conjunction. The quoted column includes archived verdict fields and logical consequences of the claims alongside literal register numbers. verdicts.csv preserves exact Claim, Kind and Scope texts.

**NUMERICAL_OBSERVATION.** All 24 checkpoint records from single0 and pairs 35–37 on G_r52, G_h16 and G_h32 matched including S1 constants, 1,056 string comparisons, with 24 wall times explicitly excluded (resolve_compare.csv). This tests the same solver. controls.log shows loss of the flip after force replacement, passage at equality, reversal under exchange, and indeterminacy after deleting the X1 maximizer. The deletion tests completeness only. The equality control tests the inclusive endpoint using the same computed deviation. **Supplemental control (F4, 2026-12-31)** on a copy adds 0.00001 to final G_h32 pair E_tot at 35. All 12 cells remain. Only X3 at 36 exceeds its limit, reaching 1.90437573% and changing BOUND-HOLDS to BOUND-EXCEEDED. The residual-drop and 0.01 pp discrimination condition passed on at least one binding cell. No inference about independent solver accuracy follows.

### Entry findings

**NUMERICAL_OBSERVATION** for 04–08, **DERIVATION** for interpretation from these counts, the cited lines of REPORT_STAGE2.md and the register's stated scope. The common scope at line 28 applies to 04–09. The update stop describes final solves only.

* **B6D-04 CONFIRMED** (28,114–126). All 12 cells pass each bound. At 36 the maxima are 0.93462967% (h16), 1.08918614% and 1.89183067% (both h32). The respective margins are 0.06537033, 0.01081386 and 0.00816933 pp. Read “not conservative” in line 126's descriptive sense of less than 0.07 pp headroom. This gloss derives from measured margins and supplies no safety factor.
* **B6D-05 CONFIRMED** (28,148–151). G_r52 at 36 moves from 1.9932041% to 2.0064900%. Only a3 flips. Both a1 and a2 and the Richardson component pass at both checkpoints. Four-grid (a) passes twice, six-grid (a) changes from pass to fail. Neither G_r40 nor center 20 occurs.
* **B6D-06 CONFIRMED** (28,133–151). At both checkpoints only r52/36 fails b and only r52/36 and z60/36 fail c. Compare B6c-two-body-force-convergence/REPORT.md:235–236. The parenthetical values identify final observations. The r52 c value −3.8894815% rounds directly to −3.889% at three decimals. Going through −3.8895% explains −3.890% at line 149 under half-away rounding. No binding flip.
* **B6D-07 CONFIRMED** (46,276,292–294,368). The four-quantity rule gives NOT-SUPPORTED, 0/12 then 9/12. U and D1 give 0/6 then 6/6. The latter agrees with line 368 and the first count at 294. **Citation defect** at 294, “For the energy and its derivative, the cap is sufficient to make the fitted order inadmissible in this test: 0/9 admissible capped, 9/9 converged.” Nine requires including X3. Suggested correction for that sentence alone is “For U, D1 and D1/F_corr together the counts are 0/9 capped and 9/9 converged.” The register already distinguishes the two subsets. Admissibility cannot apportion causes.
* **B6D-08 CONFIRMED** (166,292). All 60 meet the stop. The extrema are 2.1784 and 8.216 times the cap. Maximum absolute changes for X1–X3 are 0.03951223, 0.04359000 and 0.54854494 pp, below the stated ceilings.
* **B6D-09 NEEDS-REWORDING** (282–283). CLAIMS_REGISTER.md r22:1493 and r23:1518 already qualify the isolated statement. **MODEL_ASSUMPTION** fits the stopping convention (also stage-1 REPORT.md:129) and configuration. **DERIVATION** from the certificates below qualifies “The algebraic error is not bounded, and discretization and box errors are not controlled.” Suggested wording “Convergence denotes the update stop alone. Later conditional finite-grid certificates cover stage-2a observables S2, S3, S4 and C1. No uniform bound or discretization or box control follows.”
* **B6D-10 NEEDS-REWORDING** (281,307). “Open: do the B6C-12 bounds, whose margins are near 0.01 pp, survive a two-centre exterior boundary condition (B6d stage 2b)?” **OPEN_QUESTION** fits the historical stage only. The r4 note at register line 670 records the answer. Suggested wording “Stage 2a left the two-centre boundary test open. For the later finite-grid answer see B6D-15 through B6D-17.” The two closest margins round to 0.01 pp. The changed boundary lies outside this run. B6D-15–16 record the subsequent answer. No independent two-centre verdict here.
* **B6D-11 NEEDS-REWORDING** (170,282). Register r22:1494 and r23:1519 already mark the question partly answered. **OPEN_QUESTION** remains appropriate for incomplete coverage. “Open: a bound on the algebraic error of the converged σ-solves.” Suggested wording “Which remaining stopped solves and observables admit algebraic-error bounds beyond the conditional S2, S3, S4 and C1 stage-2a results?” The two tolerance comparisons at 170 are proxies. The later enclosures below change the scope of the question.
* **B6D-12 CONFIRMED** (294). **OPEN_QUESTION** confined to this configuration. All three final force triples lack an admissible p. This identifies no mechanism.

### Later certificates

**DERIVATION** conditional on the certificate authors' matrix sign and barrier checks, functional identities, frozen input strings and floating-point model (alg-bound-s2-t1225-03ddfb/REPORT.md:45–76, alg-bound-s3-t1225-91c627/REPORT.md:36, alg-bound-s5a-t1226-4862d7/REPORT.md:26–31). I checked applicability and arithmetic, without independently proving their enclosures. If the total algebraic plus evaluation bound is strictly less than the absolute threshold distance, the triangle inequality preserves the side. cert_crosscheck.csv gives exact bounds.csv paths under data/lab/b6d and verdict.csv line numbers. At origin R0=36 the comparisons in pp are

| Certificate | Target | Total upper bound | Distance | Consequence |
|---|---|---:|---:|---|
| S2 | 04 h32 X2 | 0.000363608 | 0.01081386 | stays below |
| S3 | 04 h32 absolute X3 deviation | 0.0003203089 | 0.00816933 | stays below |
| C1 | 04 ref X2 | 0.001583489 | 0.01339003 | stays below |
| S4 | 05 r52 X1 | 0.0004494302 | 0.00649003 | stays above |

**DERIVATION.** alg_bound_synthesis-t1225-35a8c1/recheck.csv includes S2–S4. Its coverage_summary.txt lists the separate secondary a3 row with the same key as S4. Both use identical final X1 and threshold, so the enclosure applies to that comparison too. Register r22:1492 and r23:1517 already carry S4 over to the final comparison. The test row itself remains uncertified. Across both boundaries r23 updates the five r22 certificates to seven by adding C1 and C2. Stage 3 supersedes the unsuccessful stage-2 S3 attempt. Stage 5a adds C1 after the synthesis. P1, S1 and C2 concern another boundary, including the P1 smoke check. Stage 5b C3 lacks certification following an E_tot mismatch. Reproducing the original ladder here cannot validate a different certificate workflow. No corresponding certificate was found for h16 X1, the capped endpoint or the entire conjunction. No covered decision can flip under its stated bound. **OPEN_QUESTION** for the uncovered algebraic errors and any extension beyond these finite systems.
