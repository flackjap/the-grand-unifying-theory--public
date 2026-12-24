<!-- D2-SECTION-2-STANDALONE (task t1222-d60bf4) -->
## 2. Model classes studied, with consolidated model-assumptions registers and a cross-section consistency audit

*Editorial (splice header; not statement units):* This is a standalone draft by lab task t1222-d60bf4 (author: Claude, research-author role; 2026-12-22). It is UNREVIEWED. It is not inserted into `publication/2026-12/TECHNICAL_REPORT.md` because inserting any block there shifts the line locators that the committed checker `sim/lab/d2_report/r23_s7/check_r23.py` verifies: on a scratch copy with a dummy Section 2 and one header line it fails with rules C2-PREFIX and C9-LOCATOR, while it passes on the unmodified report. A later task that owns the report should splice it between the outline and `<!-- D2-SECTION-3-BEGIN -->`, after rerunning `python3 -I sim/lab/d2_report/section2-t1222-d60bf4/audit_section2.py` and `python3 -I sim/lab/d2_report/section2-t1222-d60bf4/check_section2.py`.
*Editorial:* Format as in Sections 3–11. Each statement unit is one bullet line or one table row with one bold classification label. Register citations read `reg: ID; KIND; STATUS`, quoted exactly from `publication/2026-12/CLAIMS_REGISTER.md`. A `[unreg: U2-n]` citation points to a row of §2.8, and such statements are not yet eligible for the article. This section creates no register entry and changes no status, Kind or claim cell. Audit data: `data/lab/d2_report/section2-t1222-d60bf4/` (preregistration `research/track-d/D2-section2-t1222-d60bf4/PREREG.md`).

### 2.1 The classes and the scope rule

- **[MODEL_ASSUMPTION]** The results of Sections 3, 4, 6, 7, 8, 10 and 11 concern five physical and computational model classes and nothing wider, apart from pipeline and synthetic controls and general finite-matrix theorems, which are not models of space or matter (the single-field cubic Klein–Gordon pipeline control of B4s, B4S-36/B4S-38, "not of M-FLS"; Theorem T and its synthetic batch, B4K-01/B4K-02/B4K-22; the J1 review premise J1R-17, §2.7): CL1 the classical two-field M-FLS model; CL2 M-FLS plus the postulated linear tensor sector of the historical effective-metric and rotation reports; CL3 the bare-mass and massive-$\sigma$ deformations; CL4 the finite-difference, shooting and finite-box computational models of B1, B2, B4s, B4k, B6c, B6d and C1a; CL5 the historical E2 causal-set constructions. [unreg: U2-1]
- **[MODEL_ASSUMPTION]** N3 scope: model-specific results and failures say nothing about the foundational Dynamic-Space Hypothesis; every result in this report holds only for the model class, assumptions, discretisation and regime named in its register entry. N3 is a methodological rule of the neutrality standard, not a physical assumption; the label follows the N3 rows of §§3.21, 4.18, 7.10 and 11.9. [unreg: U2-2]
- **[MODEL_ASSUMPTION]** CL4 is a computational representation of CL1 (or, for the deformation controls, of CL3), not a physical lattice (neutrality standard N2); its grid, box, boundary condition and stopping rule are choices whose influence must vanish or be quantified, and none of them is a premise about space. [unreg: U2-3]

### 2.2 CL1 — classical two-field M-FLS model (register)

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Mathematical model | **[MODEL_ASSUMPTION]** Field equations $\sigma_{tt}-\Delta\sigma+2\lvert\psi\rvert^2\sigma=0$, $\psi_{tt}-\Delta\psi+\sigma^2\psi=0$ on flat $\mathbb R^{1,3}$, real massless $\sigma$, $\sigma(\infty)=1$, complex $\psi$ with global $U(1)$; postulated, not derived. | `IMPOSED` | [reg: B4S-42; MODEL_ASSUMPTION; UNREVIEWED] |
| Literature position | **[DERIVATION]** Premises: the B1 stationary equations and the potential-free FLS model of LPS2018 (key `LPS2018` in `REFERENCES.md`); the B1 equations are its massless, $\mu=0$, $m=1$ case with $X=\sigma$, $Y=\sqrt2 f$. | `INHERITED` (model family) | [reg: B1-13; DERIVATION; UNREVIEWED] |
| Ansatz (X0) | **[MODEL_ASSUMPTION]** Imposed stationary spherically symmetric reduction for B1, B2 and B4s. | `IMPOSED` | [reg: B1-14; MODEL_ASSUMPTION; UNREVIEWED] |
| Ansatz (two-body) | **[MODEL_ASSUMPTION]** Constrained configuration with fixed adiabatic $\psi$ and only $\sigma$ relaxed; no static two-body solution exists. | `IMPOSED` | [reg: B6C-14; MODEL_ASSUMPTION; REVIEWED-SAME-PROVIDER] |
| Continuum premises (B4k) | **[MODEL_ASSUMPTION]** Premises (A1)–(A4) of the conditional continuum count are assumed, not shown. | `IMPOSED` (premises) | [reg: B4K-26; MODEL_ASSUMPTION; UNREVIEWED] |
| Virial identity | **[DERIVATION]** Premises P1–P6, P8, P9 of C1A-01 (canonical kinetic terms, coupling $\sigma^2\lvert\psi\rvert^2$, $\alpha_b=0$, $m_\sigma=0$, stationarity, fall-off, $\sigma(\infty)=1$, regularity, three flat spatial dimensions); under them $4\pi C\sigma_\infty=E$. | `DERIVED` | [reg: C1A-01; DERIVATION; REVIEWED-CROSS-PROVIDER] |
| Mass identification | **[MODEL_ASSUMPTION]** $M_g/M_i\equiv4\pi C/E$ is an imposed identification of the scalar charge as gravitational mass, not a derived property. | `IMPOSED` | [reg: C1A-34; MODEL_ASSUMPTION; UNREVIEWED] |
| Geometric facets | **[MODEL_ASSUMPTION]** Dimensionality, flat background and trivial topology are supplied in every CL1 study; no CL1 study computes an effective metric from the fields. | `IMPOSED` + `UNKNOWN / NOT ESTABLISHED` | [unreg: U2-4] |
| Scope (N3) | **[MODEL_ASSUMPTION]** CL1 results hold for this model on flat space under the ansatz and premises named in each entry. | — | [unreg: U2-2] |

### 2.3 CL2 — M-FLS with the postulated linear tensor sector (register)

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Imposed sector | **[MODEL_ASSUMPTION]** The spin-two sector used for the post-Newtonian, light-bending, Shapiro and rotation results is imposed; no tensor kinetic term is derived from M-FLS. | `IMPOSED` | [reg: B6-01; MODEL_ASSUMPTION; UNREVIEWED] |
| Coupling | **[MODEL_ASSUMPTION]** The tensor coupling is set by hand, not fixed by the scalar-sector field equations. | `IMPOSED` | [reg: B6-02; MODEL_ASSUMPTION; REVIEWED-SAME-PROVIDER] |
| Probe laws | **[MODEL_ASSUMPTION]** Probe and gyroscope dynamics use inherited linearized-GR probe laws; the GP-B figure depends on imposing $G_h=G_{\rm Newton}$. | `INHERITED` + `IMPOSED` | [reg: B6-04; MODEL_ASSUMPTION; UNREVIEWED] |
| Literature input | **[ESTABLISHED]** Consistent self-coupling of a free massless spin-two field fixes the Einstein nonlinearities (key `Deser1970` in `REFERENCES.md`); no code path or M-FLS tensor equation produces it. | `INHERITED` | [reg: B6-21; ESTABLISHED; UNREVIEWED] |
| Mass identification | **[MODEL_ASSUMPTION]** In CL2 the printed $M_g/M_i=1.000000$ restates the Laue integral given the imposed sector; this is a different operational definition from the CL1 identification $4\pi C/E$, and the audit records the two as NOT-COMPARABLE (different classes). | `IMPOSED` | [reg: B6-01; MODEL_ASSUMPTION; UNREVIEWED] [unreg: U2-5] |
| Scope (N3) | **[MODEL_ASSUMPTION]** Nothing GR-like in the tensor sector is a result of M-FLS; CL2 statements hold for the historical code named in B6-01 only. | — | [unreg: U2-5] |

### 2.4 CL3 — bare-mass and massive-$\sigma$ deformations (register)

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Bare mass | **[DERIVATION]** Premises: the deformation $\sigma^2\lvert\psi\rvert^2\to[(1-\alpha_b)\sigma^2+\alpha_b]\lvert\psi\rvert^2$ and the exact map to the $\alpha_b=0$ family; conclusion: $M_g/M_i=1/(1+2\alpha_b\hat I_{f^2}/((1-\alpha_b)\hat E))$, i.e. the historical formula lacks a factor $1/(1-\alpha_b)$ in the correction term. | `IMPOSED` (deformation) + `DERIVED` | [reg: C1A-08; DERIVATION; UNREVIEWED] |
| Massive $\sigma$ | **[DERIVATION]** Premises: $m_\sigma\ne0$ with the C1A-01 premises otherwise; conclusion: no $1/r$ exterior, $C_\infty=0$. | `IMPOSED` (deformation) + `DERIVED` | [reg: C1A-12; DERIVATION; UNREVIEWED] |
| Deformed traces | **[DERIVATION]** Premises: the two deformed Lagrangians with $\phi\equiv1-\sigma$; conclusion: the extra trace terms with the memo's signs. | `DERIVED` | [reg: C1A-13; DERIVATION; REVIEWED-CROSS-PROVIDER] |
| Register gap | **[NUMERICAL_OBSERVATION]** (register inventory, `audit_section2.py` → `assumption_attribution.csv`) No `MODEL_ASSUMPTION` register entry states the CL3 deformations themselves; they enter as premises of DERIVATION entries (C1A-08, C1A-12, C1A-13) and as tested variants of NUMERICAL_OBSERVATION entries (C1A-09, C1A-33, B6-07, B6-23). | — | [unreg: U2-6] |
| Scope (N3) | **[MODEL_ASSUMPTION]** CL3 statements hold for the spherical M-FLS branch under the stated $\alpha_b$ or $m_\sigma$ deformation and the C1A-01 premises otherwise; they say nothing about other deformations or the foundational hypothesis. | — | [unreg: U2-2] |

### 2.5 CL4 — finite-difference and finite-box computational models (register)

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| B4s/B4k boxes | **[MODEL_ASSUMPTION]** A Dirichlet box cannot represent the continuous spectrum; every B4s (and B4k finite-matrix) spectral result is bounded by this. | `COMPUTATIONAL` | [reg: B4S-15; MODEL_ASSUMPTION; UNREVIEWED] |
| B6d stopping rule | **[MODEL_ASSUMPTION]** "Converged" means only that the SOR max-update fell below the tolerance; algebraic, discretisation and box errors are not controlled. | `COMPUTATIONAL` | [reg: B6D-09; MODEL_ASSUMPTION; UNREVIEWED] |
| B6c/B6d exterior | **[MODEL_ASSUMPTION]** Origin-centred and two-centre Robin conditions are both computational exterior conditions; neither is designated as the correct one, and neither is selected. | `COMPUTATIONAL` | [reg: B6D-19; MODEL_ASSUMPTION; UNREVIEWED] |
| Grids | **[MODEL_ASSUMPTION]** Discretisations, boxes and solvers per study are those of §3.2 (B1, B2, B4s), §3.20 (B4k), §4.2 (B6c, B6d) and §4.17 (C1a); for B6d stage 2d see conflict P153/P161 in §2.7, and for stage 2c the post-hoc note there. | `COMPUTATIONAL` | [unreg: U2-7] |
| Scope (N3) | **[MODEL_ASSUMPTION]** CL4 statements hold for the grids, boxes, boundary conditions, solvers and tolerances actually run; a finite-box or finite-grid result is not a continuum result unless a limit is shown. | — | [unreg: U2-3] |

### 2.6 CL5 — historical E2 causal-set constructions (register)

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Supplied ingredients | **[MODEL_ASSUMPTION]** Flat Minkowski embedding and volume measure, fixed point counts rather than Poisson counts, the finite windows, $\epsilon=0.08$, the target dimensions, longest chain as proper time, and the E2-1 coordinate-time statistic are supplied, not recovered. | `IMPOSED` + `INHERITED` + `COMPUTATIONAL` (finite windows, fixed point counts) | [reg: E2S-09; MODEL_ASSUMPTION; UNREVIEWED] |
| Scope (N3) | **[MODEL_ASSUMPTION]** CL5 results hold for fixed-count uniform sprinklings of the stated flat windows at the historical parameters; E2 models no matter. | — | [unreg: U2-8] |

### 2.7 Cross-section audit (pre-registered) and its conflicts

- **[NUMERICAL_OBSERVATION]** The pre-registered audit (command `python3 -I sim/lab/d2_report/section2-t1222-d60bf4/audit_section2.py`) compares 61 frozen statements from §3.2, §3.20, §4.2, §4.17, §6.1, §7.10, the register and, as a secondary source, the neutrality standard §4, on eight keys: 224 pairs; primary 47 AGREE, 3 CONFLICT, 154 NOT-COMPARABLE; secondary 5 AGREE, 3 CONFLICT, 12 NOT-COMPARABLE. [unreg: U2-9]
- **[NUMERICAL_OBSERVATION]** Attribution: all 13 register rows of Kind `MODEL_ASSUMPTION` are listed; 12 are attributed to exactly one class (CL1: B1-14, C1A-34, B6C-14, B4S-42, B4K-26; CL2: B6-01, B6-02, B6-04; CL4: B4S-15, B6D-09, B6D-19; CL5: E2S-09) and J1R-17 is UNATTRIBUTED because it is a review premise of the J1.1 Stage 3 review, not a physical model assumption. B4S-42 is cited nowhere in the report or the article; §3.1 and §3.2 cite the same field equations as `[unreg: U-1]`. [unreg: U2-10]
- **[NUMERICAL_OBSERVATION]** CONFLICT P103 (boundary/exterior, rule R3): §4.2 (`publication/2026-12/TECHNICAL_REPORT.md:377`) says "Exterior Robin condition for $\sigma$: origin-centred (B6c, B6d stages 1 and 2a) or two-centre (B6d stage 2b)", while the register (`publication/2026-12/CLAIMS_REGISTER.md:713`, B6D-30) records both conditions in stage 2d: "two-centre $x^\infty-1$ = 1.9194 pp with $U$ = 0.0303 pp, **UNDECIDED**; origin-centred $x^\infty-1$ = 1.9234 pp". [reg: B6D-30; NUMERICAL_OBSERVATION; UNREVIEWED] [unreg: U2-11]
- **[NUMERICAL_OBSERVATION]** CONFLICT P153 (discretisation, rule R3): §4.2 (`publication/2026-12/TECHNICAL_REPORT.md:375`) says "$h\in\{0.32,0.25,0.16\}$", while the register (`publication/2026-12/CLAIMS_REGISTER.md:712`, B6D-29) records stage 2d "on the nine grids $(L_\rho,L_z)=s(64,80)$, $s\in\{1,1.25,1.5\}$, $h\in\{0.25,0.20,0.16\}$"; $h=0.20$ is outside the §4.2 set. [reg: B6D-29; NUMERICAL_OBSERVATION; UNREVIEWED] [unreg: U2-11]
- **[NUMERICAL_OBSERVATION]** CONFLICT P161 (box, rule R3): §4.2 (`publication/2026-12/TECHNICAL_REPORT.md:376`) says "Finite box $L_\rho\in\{52,64,80\}$, $L_z\in\{60,80\}$", while the same B6D-29 scope cell (`publication/2026-12/CLAIMS_REGISTER.md:712`), "on the nine grids $(L_\rho,L_z)=s(64,80)$, $s\in\{1,1.25,1.5\}$", gives $L_\rho=96$ (at $s=1.5$) and $L_z\in\{100,120\}$ (at $s=1.25$ and $1.5$), both outside the §4.2 sets. [reg: B6D-29; NUMERICAL_OBSERVATION; UNREVIEWED] [unreg: U2-11]
- **[DERIVATION]** Premises: the three conflicts above and §7.10's statement that the §4.2 register applies unchanged to the B6d negative results it covers. Consequence: the §4.2 register does not describe the stage-2d grids and conditions, so the stage-2d results cited in §4.5 and §7.2 (B6D-29 … B6D-37) must be read with their own register scope cells, not with §4.2; no verdict, status or number changes, and §4.2 and §7.10 are not edited here. The same reading applies to stage 2c (next unit), which the frozen inventory did not contain. [unreg: U2-12]
- **[NUMERICAL_OBSERVATION]** Post-hoc, not pre-registered (revision r1, review finding F2; outside the 61-statement inventory, so not part of the tally): §4.2 (`publication/2026-12/TECHNICAL_REPORT.md:369`, :377) stops at stage 2b, but stage 2c also re-scores under both exterior conditions (`publication/2026-12/CLAIMS_REGISTER.md:705`, B6D-22: "B6c tests re-scored under the two-centre condition on the committed stage `2b` data") and ran a partial joint $(L,h)$ ladder (`publication/2026-12/CLAIMS_REGISTER.md:708`, B6D-25: "3 of 9 pre-registered grids not run under the budget rule"; :710, B6D-27: "the S125_H20 ladder solves"). By its name, `S125_H20` is the $s=1.25$, $h=0.20$ grid, outside the §4.2 sets. B6c also has an unscored grid `G_r40` (`publication/2026-12/CLAIMS_REGISTER.md:563`, B6C-03). The register does not state its $L_\rho$, which by its name would be 40, outside $\{52,64,80\}$. So B6D-21 … B6D-28 are, like stage 2d, to be read with their own scope cells. [reg: B6D-22; NUMERICAL_OBSERVATION; UNREVIEWED] [reg: B6D-25; NUMERICAL_OBSERVATION; UNREVIEWED] [unreg: U2-14]
- **[NUMERICAL_OBSERVATION]** Secondary CONFLICT P064: the neutrality standard (`docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md:100`) says "**X1** existence ESTABLISHED under the ansatz for $\tilde\omega\in[0.22,0.95]$", while §3.2 (`publication/2026-12/TECHNICAL_REPORT.md:66`) says "X1 numerical at sampled points". [unreg: U2-13]
- **[NUMERICAL_OBSERVATION]** Secondary CONFLICTs P195 and P196: the neutrality standard (`docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md:132`) says "The Minkowski embedding and the Poisson sprinkling procedure are **supplied**", while §6.1 (`publication/2026-12/TECHNICAL_REPORT.md:601`) says "fixed point counts, not Poisson counts, in all three tests" and E2S-09 (`publication/2026-12/CLAIMS_REGISTER.md:737`) says "fixed point counts rather than Poisson counts (all tests)". [reg: E2S-09; MODEL_ASSUMPTION; UNREVIEWED] [unreg: U2-13]
- **[NUMERICAL_OBSERVATION]** No conflict was found on field content, $\sigma(\infty)=1$, imposed sectors and couplings, the mass identification, or the flat background; the $\omega$ statements of different studies are NOT-COMPARABLE because they describe different sample sets, not one range. Limit (review finding F5): the four CL1 registers (§3.2, §3.20, §4.2, §4.17) carry disjoint study scopes in the frozen inventory, so rule R1 makes every direct pair among them NOT-COMPARABLE (for example P001–P003, P044–P045). They were compared on field content, $\sigma(\infty)=1$ and the flat background only indirectly, each against the union-scoped statements REG:B4S-42 and §7.10. "No conflict" on these keys means no conflict with those two hub statements; NOT-COMPARABLE is not agreement. [unreg: U2-9]

### 2.8 Unregistered statements (not yet eligible for the article)

| Row | Statement | Basis |
|---|---|---|
| U2-1 | The five-class list of §2.1 | PREREG §2; attribution CSV |
| U2-2 | The N3 scope sentence and the per-class N3 rows (N3 is a methodological rule, labelled as in §§3.21, 4.18, 7.10, 11.9) | neutrality standard N3; §7.10 row U7-14 |
| U2-3 | CL4 is a computational representation | neutrality standard N2; §3.2, §4.2 roles |
| U2-4 | CL1 geometric facets | §3.2, §3.20, §4.2, §4.17 facet rows |
| U2-5 | CL2 mass-identification contrast and scope | B6-01 claim cell; §4.1 unit U4-1 |
| U2-6 | CL3 has no MODEL_ASSUMPTION entry | attribution CSV |
| U2-7 | CL4 grids per study | §3.2, §3.20, §4.2, §4.17 |
| U2-8 | CL5 scope | §6.1 N3 row (E2S-08) |
| U2-9 | Audit tally | `pairwise_comparison.csv`, `audit_run.log` |
| U2-10 | Attribution result | `assumption_attribution.csv` |
| U2-11 | Primary conflicts P103, P153, P161 | `pairwise_comparison.csv` |
| U2-12 | Reading consequence of the primary conflicts | §7.10; B6D-29 scope cell |
| U2-13 | Secondary conflicts P064, P195, P196 | `pairwise_comparison.csv` |
| U2-14 | Post-hoc stage-2c and `G_r40` coverage note (revision r1; not in the audit tally) | B6D-22, B6D-25, B6D-27, B6C-03 rows; review finding F2 |

*Editorial (revision r29, task t1224-14e4f8, 2026-12-24; author: Claude, research-author role; correction only, UNREVIEWED):* applies the 9 Section 2 findings of the cross-provider audit t1224-887bd5 after an independent re-check (6 TR/register locator updates for the +1/+35 shifts, the S2-L62 `COMPUTATIONAL` role, and the S2-L09 and S2-L54 wording); no label, register tag, status, attribution or other Role(s) cell changes. Dispositions: `research/track-d/D2-s1s2fix-t1224-14e4f8/REPORT.md`.
