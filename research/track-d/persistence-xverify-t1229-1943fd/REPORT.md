# Read-Only Cross-Provider Persistence and Faithfulness Check (`t1229-1943fd`)

- **Task ID:** `t1229-1943fd` (Track D, Revision 1)
- **Author:** Antigravity (independent of Claude-authored manuscripts and audits)
- **Date:** 2026-12-29
- **Preregistration:** `research/track-d/persistence-xverify-t1229-1943fd/PREREG.md` (`SHA-256: 0d8f725feb5e614dab562caf06e622865e6427f8ab547291478c115fc4377996`, verified against `PREREG.sha256.txt`). **Procedural attestation note (F4):** The author self-attests that `PREREG.md` and the original 7 target/audit input hashes were recorded at `2026-12-29T09:17Z` before reading any target manuscript text or prior audit prose; because this snapshot carries no git history or external timestamp authority, that temporal ordering cannot be verified mechanically from the snapshot alone. What is mechanically verified is that `PREREG.md` matches `PREREG.sha256.txt` and that all 43 read-only input/evidence files are byte-identical between `inputs_sha256_start.txt`, `inputs_sha256_end.txt`, and disk.
- **Disclosed post-inspection semantic redefinition (F2):** `research/track-d/persistence-xverify-t1229-1943fd/PREREG_ADDENDUM_1.md` (`SHA-256: 6ce48f1008e6b7cc7b39d50b2a59e7d8deab4d96bfafb5f1f5dad8232dbf2477`, originally dated `2026-12-29T09:26Z`, wording corrected in Revision 1). No sealed persistence token literally fit the Group C case *"passage present, defective wording never propagated"*; rather than adding a fifth token, the addendum explicitly **redefines `TEXT-ABSENT` for Group C** to mean *"target passage present, defective C1A-08 scaling-integral wording absent (never propagated)"*, with non-empty byte-verified `quoted_text`. The token names, faithfulness vocabulary, 19-unit target set, and checker thresholds remain unchanged.
- **Read-only guarantee & input manifest (F5):** Zero edits to `publication/2026-12/*`, any register, any committed checker, or any frozen/historical file. `inputs_sha256_start.txt` and `inputs_sha256_end.txt` hash all **43** read-only files read by this task (the 7 core target/audit files hashed at Revision 0 start plus 36 cited primary-evidence and blocker-context files added in Revision 1 so every `primary_evidence_locator` file is hash-pinned and bounds-checked).
- **Non-blind disclosure:** Evaluating persistence requires reading earlier audit findings (`data/lab/d2_foundation_xverify-t1224-7274e3/units.csv`, `research/track-d/D3-r6-c1n04fix-t1228-9fb17b/REPORT.md`, `research/track-d/readiness-matrix-t1229-1678d3/REPORT.md`). This check is therefore **non-blind to prior findings**. Faithfulness verdicts were formed independently from primary evidence (primary reports, data CSVs, source C++ code, and an independent first-principles derivation and numerical solver for `C1A-08` completed before reading `research/track-c/C1A-B1-B4K15-xverify-t1229-41a940/REPORT.md`).
- **Reproduction command:** `sh sim/lab/persistence_xverify-t1229-1943fd/run_all.sh` (strictly read-only on committed files; exits nonzero on any failure). `verdicts.csv` is generated deterministically with pure LF (`\n`) line endings by `sim/lab/persistence_xverify-t1229-1943fd/build_verdicts.py` (F1).
- **Out of scope (deferred):** Standalone S1 and S2 draft units (`N6-*`).

---

## 1. Question, Success Criteria, and Executive Summary

This read-only audit (scope and rules fixed in `PREREG.md` §§1–5, with post-inspection Group C `TEXT-ABSENT` redefinition in `PREREG_ADDENDUM_1.md`) answers three questions over 19 pre-registered target units:
1. **Group A (12 units):** For `N4-U023`, `U042`, `U043`, `U055`, `U081`–`U085`, `U090`–`U092` (whose prior foundation-audit findings recorded no text hashes), do the earlier defects persist in current `publication/2026-12/TECHNICAL_REPORT.md`, and is the current text faithful to primary sources?
2. **Group B (1 unit):** For the applied replacement of `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md:71` sentence 2 (`ART-L71-S2`), does it resolve the prior `C1N-04` error and stand as faithful on its own against `sim/c3_emergent_spin2.cpp` and the `t1228-9656a5` evidence?
3. **Group C (6 units):** Based on an independent derivation and scratch numerical cross-check of the bare-mass scaling map for $\sigma^2|\psi|^2 \to [(1-\alpha_b)\sigma^2+\alpha_b]|\psi|^2$, which of the six target units (`CLAIMS_REGISTER.md:511` `C1A-08`, `TECHNICAL_REPORT.md` §4.14 L518, `U4C-24` L583, §7.5 L715, `U7-28` L801, and `POPULAR_SCIENCE_ARTICLE.md:91` sentence 4) carry the defective `"interaction integrals scale by (1-alpha_b)^{-1/2}"` wording, and what readiness classes are implied under the governing rubric?

**Headline findings (`data/lab/persistence_xverify-t1229-1943fd/verdicts.csv`):**
- **Persistence:** `DEFECT-ADDRESSED = 13` (all 12 Group A units + Group B `ART-L71-S2`), `DEFECT-PERSISTS = 1` (`C1A08-REG` at `CLAIMS_REGISTER.md:511`), `TEXT-ABSENT = 5` (all 5 downstream Group C manuscript passages — under the `PREREG_ADDENDUM_1.md` redefinition meaning *passage present, defective scaling-integral phrasing never propagated*), `UNDETERMINABLE = 0`.
- **Faithfulness:** `FAITHFUL = 18`, `NEEDS-REWORDING = 1` (`C1A08-REG`), `MISSING-PREMISE = 0`, `ERROR-FOUND = 0`, `STALE-OR-SUPERSEDED = 0`.
- **Live defects:** Exactly **1 of 19** units (`C1A08-REG`, `publication/2026-12/CLAIMS_REGISTER.md:511`) carries a live defect; editing it is blocked by open owner decision **`OD-017`** and `sim/lab/d1_register/check_register.py` (R14/R17/R19/R23/R32 row-snapshot checks).
- **Implied readiness resolution:** Under the governing citation-attached rubric, every `NOT-DETERMINED` technical-report row (`§§3.11, 4.8` $\to$ `READY-WITH-DISCLOSED-LIMITATION`; `§§4.14, 4.20, 7.5` $\to$ `BLOCKED-BY-OWNER-DECISION` via `OD-017`) and both unresolved `TR:378/379` items (`N4-U084`, `N4-U085` $\to$ cleared as text/premise blockers) are now determined (§5).

---

## 2. Model-Assumptions Register (Neutrality Standard §3)

### Model assumptions register — Deformed classical M-FLS radial model (C1A-08 derivation) & read-only text audit (`t1229-1943fd`)

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Classical two-field M-FLS system: real massless scalar $\sigma$ ($\sigma(\infty)=1$) and complex scalar $\psi$ with global $U(1)$; no physical ontology is introduced by the read-only text audit itself | `IMPOSED` (for C1A-08 model equations); `NOT APPLICABLE` (for text audit) | `docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md:51-55`; `docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md` §4.1 |
| Mathematical model | Dimensionless M-FLS with bare-mass deformation $\sigma^2|\psi|^2 \to [(1-\alpha_b)\sigma^2+\alpha_b]|\psi|^2$ ($0\le\alpha_b<1$); stationary ansatz $\psi=f(\mathbf x)e^{-i\omega t}$. For Group B, C3's unprojected penalised 1D velocity-Verlet rule (`sim/c3_emergent_spin2.cpp:188-235`, $\lambda_{tr}=4$, $\lambda_G=10$) | `IMPOSED` (model equations, deformation, ansatz, C3 update rule) | `docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md:107-138`; `sim/e7_radial.cpp:455-464`; `sim/c3_emergent_spin2.cpp:188-235` |
| Discretization | For the C1A-08 cross-check (`verify_c1a08_scaling.py`): cell-centered radial finite-volume grid $r_i=(i+0.5)h$ with conservative radial Laplacian, $N\in\{800,1600,1850,3200\}$, 2×2 block-tridiagonal Newton-Raphson, double precision (Python stdlib) | `COMPUTATIONAL` | `sim/lab/persistence_xverify-t1229-1943fd/verify_c1a08_scaling.py` |
| Regulator / cutoff | Finite radial domain $r_{\max} = 80/s$ (scaled discrete-covariance check) and unscaled non-commensurate $r_{\max}=80, N=1600$ vs $r_{\max}=90, N=1850$ (continuum check), with analytic $2\pi C_\sigma^2/r_{\max}$ exterior tail in $I_{\nabla\sigma}$; algebraic derivation itself has no regulator | `COMPUTATIONAL` | `sim/lab/persistence_xverify-t1229-1943fd/verify_c1a08_scaling.py` |
| Boundary conditions | Regularity at $r=0$ ($f'(0)=\sigma'(0)=0$); decaying Yukawa Robin condition for $f$ and exact $1/r$ Robin condition for $\sigma$ at $r_{\max}$ | `IMPOSED` (asymptotics) + `COMPUTATIONAL` (finite-box Robin BC) | `sim/lab/persistence_xverify-t1229-1943fd/verify_c1a08_scaling.py` |
| Other numerical choices | Deterministic Newton tolerance $10^{-12}$, zero random seeds, Simpson quadrature ($N=4000$) for analytic profile check; deterministic LF-only CSV builder (`build_verdicts.py`); exact UTF-8 substring, line-range, SHA-256, and `REPORT.md` §4 table checks in `check.py` | `COMPUTATIONAL` | `sim/lab/persistence_xverify-t1229-1943fd/{verify_c1a08_scaling.py,build_verdicts.py,check.py}` |
| Excitation ladder X0–X5 | **X0:** stationary ansatz (general 3D in algebraic scaling derivation; radial nodeless in numeric cross-check) · **X1:** numerical radial profiles solved at 5 $(\hat\omega,\alpha_b)$ pairs plus 3 unscaled non-commensurate pairs (`verify_c1a08_scaling.py`) · **X2–X5:** `NOT APPLICABLE` / `UNKNOWN / NOT ESTABLISHED` here (not tested by this task) | `IMPOSED` (X0) + `DERIVED` numerically (X1) + `NOT APPLICABLE` (X2–X5) | §3 below |
| Geometric facets | Dimensionality (3+1), flat $\mathbb R^{1,3}$ background, Euclidean spatial topology and coordinates: `IMPOSED` / `INHERITED`; effective metric, curvature, clocks: `NOT APPLICABLE` ($M_g/M_i\equiv 4\pi C_\sigma/E$ is an imposed model identification, `C1A-34`) | mixed | `MODEL_ASSUMPTIONS_AND_NEUTRALITY.md` §2.3, §4.1 |
| Result type | Read-only persistence & faithfulness audit + exact algebraic scaling derivation (`DERIVATION`) with numerical cross-check (`NUMERICAL_OBSERVATION`); not an existence, stability, or formation claim | | |
| Scope sentence (N3) | "These verdicts hold only for the 19 pre-registered passages in the hashed 2026-12-29 snapshot under the sealed vocabularies (with `PREREG_ADDENDUM_1.md` redefining `TEXT-ABSENT` for Group C), and the C1A-08 scaling derivation holds only for stationary localized solutions of the classical bare-mass-deformed M-FLS model on flat $\mathbb R^{1,3}$ with $0\le\alpha_b<1$; no finding here generalizes to other model classes or to the foundational Dynamic-Space Hypothesis." | `IMPOSED` (N3) | `PREREG.md` §3.3 |

---

## 3. Independent Derivation of the C1A-08 Scaling Map

This derivation was executed and numerically cross-checked before consulting `research/track-c/C1A-B1-B4K15-xverify-t1229-41a940/REPORT.md`.

### Step 1 — Premises, Deformed Lagrangian, and Coupling Convention <a id="c1a08-step-1"></a>

**[MODEL_ASSUMPTION]** Take the dimensionless classical two-field M-FLS model (`docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md:107-138`, units $K_\sigma = k_0 = c_s = 1$) deformed by replacing $\sigma^2|\psi|^2 \to [(1-\alpha_b)\sigma^2 + \alpha_b]|\psi|^2$ with bare-mass fraction $\alpha_b \in [0, 1)$. Define:
$$\kappa \equiv 1 - \alpha_b \in (0, 1], \qquad s \equiv \sqrt{\kappa} = \sqrt{1 - \alpha_b} \in (0, 1].$$
For a stationary configuration $\psi(\mathbf x, t) = f(\mathbf x) e^{-i\omega t}$ (real $f$ without loss of generality for nodeless/real-profile solutions, or $|f|$ for general complex stationary $\hat\psi(\mathbf x) e^{-i\omega t}$), $\sigma = \sigma(\mathbf x)$ with $\sigma(\mathbf x)\to 1$ and $f(\mathbf x)\to 0$ as $|\mathbf x|\to\infty$, the stationary Lagrangian density is:
$$\mathcal L_{\alpha_b} = -\frac{1}{2}|\nabla\sigma|^2 + \omega^2 f^2 - |\nabla f|^2 - \big[\kappa \sigma^2 + \alpha_b\big] f^2.$$
*(Explicit coupling convention:* If an explicit bare coupling $g^2$ multiplies $[(1-\alpha_b)\sigma^2+\alpha_b]|\psi|^2$, then $g_{\rm eff}^2 = \kappa g^2 = (1-\alpha_b)g^2$; setting $g=1$ reproduces the dimensionless M-FLS units used throughout `Faza_A_B`, `sim/e7_radial.cpp`, and `AUDIT.md`. Below we keep $\kappa$ explicit so that **raw** uncoupled integrals and **$\kappa$-coupled** energy/source terms are never conflated.)*

**[DERIVATION]** Varying $S_{\rm eff} = \int_{\mathbb R^3} \mathcal L_{\alpha_b}\, d^3\mathbf x$ yields the deformed Euler–Lagrange equations:
$$-\nabla^2 f + \big(\kappa\sigma^2 + \alpha_b - \omega^2\big) f = 0, \qquad -\nabla^2 \sigma + 2\kappa f^2 \sigma = 0, \qquad \sigma(\infty) = 1.$$
As $|\mathbf x|\to\infty$, $\kappa\sigma^2 + \alpha_b \to (1-\alpha_b)\cdot 1 + \alpha_b = 1$, so exponential decay requires $\omega^2 < 1$. Multiplying the $f$-equation by $f$ and integrating over $\mathbb R^3$ gives $\int (|\nabla f|^2 + \kappa\sigma^2 f^2)\,d^3\mathbf x = (\omega^2 - \alpha_b)\int f^2\,d^3\mathbf x$, so nontrivial finite-energy solutions require $\alpha_b < \omega^2 < 1$.

### Step 2 — Exact Scaling Map to the $\alpha_b = 0$ Family (Unique Within the Rescaling Ansatz) <a id="c1a08-step-2"></a>

**[DERIVATION]** Let $(\hat f(\mathbf y), \hat\sigma(\mathbf y))$ be a finite-energy stationary solution of the undeformed ($\alpha_b = 0$) system at frequency $\hat\omega \in (0, 1)$:
$$-\nabla_{\mathbf y}^2 \hat f + (\hat\sigma^2 - \hat\omega^2)\hat f = 0, \qquad -\nabla_{\mathbf y}^2 \hat\sigma + 2\hat f^2 \hat\sigma = 0, \qquad \hat\sigma(\infty) = 1.$$
Seek a rescaled solution within the ansatz $\sigma(\mathbf x) = B\,\hat\sigma(s\mathbf x)$, $f(\mathbf x) = A\,\hat f(s\mathbf x)$ with $\mathbf y = s\mathbf x$ ($s>0$, $\nabla_{\mathbf x} = s\nabla_{\mathbf y}$, $\nabla_{\mathbf x}^2 = s^2\nabla_{\mathbf y}^2$, $d^3\mathbf x = s^{-3} d^3\mathbf y$).
1. Preserving $\sigma(\infty) = 1 = \hat\sigma(\infty)$ forces $B = 1$.
2. Substituting into the deformed $\sigma$-equation gives $-s^2 \nabla_{\mathbf y}^2 \hat\sigma + 2\kappa A^2 \hat f^2 \hat\sigma = 0$, which matches $-\nabla_{\mathbf y}^2\hat\sigma + 2\hat f^2\hat\sigma = 0$ iff $s^2 = \kappa A^2$.
3. Substituting into the deformed $f$-equation (dividing by $A\neq 0$) gives $-s^2 \nabla_{\mathbf y}^2\hat f + \kappa\hat\sigma^2\hat f - (\omega^2 - \alpha_b)\hat f = 0$, which matches $-\nabla_{\mathbf y}^2\hat f + (\hat\sigma^2 - \hat\omega^2)\hat f = 0$ iff:
$$s^2 = \kappa = 1 - \alpha_b \implies \boxed{s = \sqrt{1 - \alpha_b}}, \qquad A^2 = \frac{s^2}{\kappa} = 1 \implies \boxed{A = 1}, \qquad \boxed{\omega^2 = \alpha_b + (1 - \alpha_b)\hat\omega^2}.$$
Hence the scaling map $f(\mathbf x) = \hat f(s\mathbf x)$, $\sigma(\mathbf x) = \hat\sigma(s\mathbf x)$ with $s = \sqrt{1-\alpha_b}$ and $\omega = \sqrt{\alpha_b + (1-\alpha_b)\hat\omega^2}$ is **exact and unique within the rescaling ansatz** (up to global $U(1)$ phase on $f$) in 3D (and in particular on the spherical M-FLS branch; general PDE uniqueness of deformed solutions outside this rescaling ansatz is not claimed here). Notice that neither field amplitude rescales ($A=B=1$); this directly exposes the error in the historical code comment (`sim/e7_radial.cpp:457-460`), which attempted to rescale the field amplitudes by $\sqrt{1-\alpha_b}$ without preserving $\sigma(\infty)=1$.

### Step 3 — Exact Scaling Powers of Every Integral (Coupling Convention Explicit) <a id="c1a08-step-3"></a>

**[DERIVATION]** Under $\mathbf y = s\mathbf x$ ($d^3\mathbf x = s^{-3} d^3\mathbf y$, $\nabla_{\mathbf x} = s\nabla_{\mathbf y}$, $f(\mathbf x)=\hat f(\mathbf y)$, $\sigma(\mathbf x)=\hat\sigma(\mathbf y)$, $\kappa = s^2 = 1-\alpha_b$), every volume and gradient integral transforms strictly by the Jacobian $s^{-3}$ times any gradient ($s^2$) or explicit coupling ($\kappa = s^2$) prefactor:

| Quantity | Definition | Scaling in $s=\sqrt{1-\alpha_b}$ | Scaling in $(1-\alpha_b)$ | Category |
|---|---|---|---|---|
| $L^2$ norm squared | $I_{f^2} \equiv \int f^2\,d^3\mathbf x$ | $s^{-3}\,\hat I_{f^2}$ | $(1-\alpha_b)^{-3/2}\,\hat I_{f^2}$ | **Raw volume integral ($s^{-3}$)** |
| **Raw interaction integral** | $J \equiv \int \sigma^2 f^2\,d^3\mathbf x$ | **$s^{-3}\,\hat J$** | **$(1-\alpha_b)^{-3/2}\,\hat J$** | **Raw volume integral ($s^{-3}$)** |
| **Raw monopole-source integral** | $J_1 \equiv \int \sigma f^2\,d^3\mathbf x$ | **$s^{-3}\,\hat J_1$** | **$(1-\alpha_b)^{-3/2}\,\hat J_1$** | **Raw volume integral ($s^{-3}$)** |
| Bare-mass energy term | $E_{\rm bare} \equiv \alpha_b I_{f^2}$ | $\alpha_b s^{-3}\,\hat I_{f^2}$ | $\alpha_b (1-\alpha_b)^{-3/2}\,\hat I_{f^2}$ | Volume $\times\alpha_b$ |
| $\psi$ gradient integral | $I_{\nabla f} \equiv \int |\nabla f|^2\,d^3\mathbf x$ | $s^{-1}\,\hat I_{\nabla f}$ | $(1-\alpha_b)^{-1/2}\,\hat I_{\nabla f}$ | **Gradient integral ($s^{-1}$)** |
| $\sigma$ gradient integral | $I_{\nabla\sigma} \equiv \frac{1}{2}\int |\nabla\sigma|^2\,d^3\mathbf x$ | $s^{-1}\,\hat I_{\nabla\sigma}$ | $(1-\alpha_b)^{-1/2}\,\hat I_{\nabla\sigma}$ | **Gradient integral ($s^{-1}$)** |
| **Coupled interaction energy term** | $E_{\rm int}^{(\kappa)} \equiv \kappa J = (1-\alpha_b)\int\sigma^2 f^2\,d^3\mathbf x$ | $s^2\cdot s^{-3}\hat J = \mathbf{s^{-1}\,\hat J}$ | **$(1-\alpha_b)^{-1/2}\,\hat J$** | **$\kappa$-coupled term ($s^{-1}$)** |
| **Coupled monopole source** | $4\pi C_\sigma = 2\kappa J_1 = 2(1-\alpha_b)\int\sigma f^2\,d^3\mathbf x$ | $s^2\cdot s^{-3}(2\hat J_1) = \mathbf{s^{-1}\,(4\pi\hat C_\sigma)}$ | **$(1-\alpha_b)^{-1/2}\,(4\pi\hat C_\sigma)$** | **$\kappa$-coupled term ($s^{-1}$)** |

**Why the `C1A-08` register wording is defective:** In `research/track-c/C1-virial-identity/AUDIT.md:409-411`, the symbol $I_{\rm int}$ is defined as the **raw** (uncoupled) integral $\int\sigma^2 f^2\,d^3\mathbf x$ (displayed explicitly multiplied by $(1-\alpha_b)$ in Id. 1 and Gauss). Yet `AUDIT.md:430` and `CLAIMS_REGISTER.md:511` state that the map *"scales $I_{f^2}$ by $(1-\alpha_b)^{-3/2}$ and the gradient and interaction integrals by $(1-\alpha_b)^{-1/2}$"*. Under the raw definition $J = I_{\rm int} = \int\sigma^2 f^2\,d^3\mathbf x$ (and raw $J_1 = \int\sigma f^2\,d^3\mathbf x$), that statement is **false** ($J/\hat J = s^{-3}$, which differs from $s^{-1}$ by a relative factor $\alpha_b/(1-\alpha_b)$, e.g. 100% at $\alpha_b=0.5$); the factor $s^{-1}=(1-\alpha_b)^{-1/2}$ holds **only** for the $\kappa$-coupled interaction energy term $\kappa J = (1-\alpha_b)J$ and the $\kappa$-coupled source $4\pi C_\sigma = 2\kappa J_1$.

### Step 4 — Total Energy, Virial Identities, and $M_g/M_i$ <a id="c1a08-step-4"></a>

**[DERIVATION]** Summing all energy contributions of the deformed solution:
$$E = \omega^2 I_{f^2} + I_{\nabla f} + I_{\nabla\sigma} + \kappa J + \alpha_b I_{f^2}.$$
Using $\omega^2 = \alpha_b + s^2\hat\omega^2$ and Step 3:
$$E = (\alpha_b + s^2\hat\omega^2) s^{-3}\hat I_{f^2} + s^{-1}\hat I_{\nabla f} + s^{-1}\hat I_{\nabla\sigma} + s^{-1}\hat J + \alpha_b s^{-3}\hat I_{f^2} = s^{-1}\hat E + 2\alpha_b s^{-3}\hat I_{f^2},$$
where $\hat E = \hat\omega^2\hat I_{f^2} + \hat I_{\nabla f} + \hat I_{\nabla\sigma} + \hat J = 4\pi\hat C_\sigma$ (undeformed virial identity, `Faza_A_B:145-151`).
Meanwhile, from the asymptotic tail $\sigma(\mathbf x) = \hat\sigma(s\mathbf x) = 1 - \hat C_\sigma/(sr) + \dots$ (equivalently from $4\pi C_\sigma = 2\kappa J_1 = s^{-1}(4\pi\hat C_\sigma) = s^{-1}\hat E$):
$$C_\sigma = s^{-1}\hat C_\sigma, \qquad 4\pi C_\sigma = s^{-1}\hat E = E - 2\alpha_b I_{f^2}.$$
*(Direct virial cross-check independent of the scaling map:* $f$-identity gives $(\omega^2-\alpha_b)I_{f^2} = I_{\nabla f} + \kappa J$; Derrick spatial dilation $\mathbf x\to\lambda\mathbf x$ gives $I_{\nabla\sigma} = 2I_{\nabla f}$; Gauss's law gives $4\pi C_\sigma = 2\kappa J + 2I_{\nabla\sigma} = 2\kappa J + 4I_{\nabla f} = E - 2\alpha_b I_{f^2}$.)*
Under the model identification $M_g/M_i \equiv 4\pi C_\sigma / E$ (`C1A-34`, `MODEL_ASSUMPTION`):
$$\boxed{\frac{M_g}{M_i} = \frac{4\pi C_\sigma}{E} = 1 - \frac{2\alpha_b I_{f^2}}{E} = \frac{s^{-1}\hat E}{s^{-1}\hat E + 2\alpha_b s^{-3}\hat I_{f^2}} = \frac{1}{1 + \dfrac{2\alpha_b \hat I_{f^2}}{(1-\alpha_b)\hat E}} = \frac{1}{1 + \dfrac{\alpha_b \hat Q}{(1-\alpha_b)\hat\omega\hat E}}.}$$
Comparing against `sim/e7_radial.cpp:464` and `docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md:214` (which printed $1/(1 + 2\alpha_b\hat I_{f^2}/\hat E)$ because the code comment scaled every integral including $I_{f^2}$ by $(1-\alpha_b)^{-1}$): the historical formula omits the factor $1/(1-\alpha_b)$ in the correction term (relative $O(\alpha_b)$ error in $1-M_g/M_i$, $O(\alpha_b^2)$ error in $M_g/M_i$).

### Step 5 — Numerical Cross-Check and Post-Derivation Comparison <a id="c1a08-step-5"></a>

**[NUMERICAL_OBSERVATION]** Command: `python3 -I -B sim/lab/persistence_xverify-t1229-1943fd/verify_c1a08_scaling.py` (exit 0; scratch output `$LAB_SCRATCH/c1a08_scaling_check.json`).
1. **Analytic test-profile quadrature** ($\alpha_b \in \{0.10, 0.25, 0.50\}$, Simpson $N=4000$): all seven scaling ratios ($I_{f^2}, J_{\rm raw}, J_{1,\rm raw} \propto s^{-3}$; $I_{\nabla f}, I_{\nabla\sigma}, \kappa J_{\rm raw}, 2\kappa J_{1,\rm raw} \propto s^{-1}$) match to $< 10^{-12}$.
2. **Scaled-grid discrete-covariance BVP check** ($N=1600$, $r_{\max}=80/s$, undeformed and deformed ODEs solved independently by 2×2 block-tridiagonal Newton-Raphson to residual $<10^{-12}$ without applying the scaling map). *Methodological note (F7):* because the deformed box $r_{\max}=80/s$ with identical $N=1600$ is the scaled image of the undeformed grid, the $\le 9.05\times 10^{-13}$ agreement primarily verifies **discrete covariance** of the finite-volume equations under the exact map; the continuum claim is carried by items 1, 3, and 4 below.

| $\hat\omega$ | $\alpha_b$ | $\omega$ | $s^{-1}$ | $s^{-3}$ | $J_{\rm raw}/\hat J$ | $(\kappa J)/\hat J$ | $M_g/M_i$ | max scaling err | raw $J$ vs $s^{-1}$ disc. |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.50 | 0.10 | 0.570088 | 1.054093 | 1.171214 | 1.171214 | 1.054093 | 0.76321039 | $2.37\times 10^{-13}$ | 11.11% |
| 0.50 | 0.25 | 0.661438 | 1.154701 | 1.539601 | 1.539601 | 1.154701 | 0.51792436 | $8.63\times 10^{-14}$ | 33.33% |
| 0.50 | 0.50 | 0.790569 | 1.414214 | 2.828427 | 2.828427 | 1.414214 | 0.26368725 | $1.30\times 10^{-13}$ | 100.00% |
| 0.70 | 0.20 | 0.769415 | 1.118034 | 1.397542 | 1.397542 | 1.118034 | 0.70788289 | $1.67\times 10^{-13}$ | 25.00% |
| 0.80 | 0.36 | 0.877268 | 1.250000 | 1.953125 | 1.953125 | 1.250000 | 0.56663720 | $9.05\times 10^{-13}$ | 56.25% |

3. **Unscaled, non-commensurate grid continuum cross-check** (undeformed $r_{\max}=80, N=1600$ vs deformed $r_{\max}=90, N=1850$, breaking discrete grid covariance): across $\hat\omega=0.50$ and $\alpha_b\in\{0.10, 0.25, 0.50\}$, all seven integral scaling ratios and $M_g/M_i$ agree with the continuum formulas to $\le 1.37\times 10^{-5}$ ($6.91\times 10^{-6}$, $7.55\times 10^{-6}$, and $1.37\times 10^{-5}$ respectively; $M_g/M_i = 0.76320975, 0.51792480, 0.26368845$).
4. **Grid convergence** at $(\hat\omega=0.50, \alpha_b=0.25)$: $N=800 \to 1600 \to 3200$ reduces continuum $M_g/M_i$ discrepancy from $1.397\times 10^{-5} \to 5.119\times 10^{-6} \to 2.092\times 10^{-6}$ and Derrick residual from $6.584\times 10^{-5} \to 2.684\times 10^{-5} \to 1.191\times 10^{-5}$.
5. **Post-derivation comparison (non-binding):** After completing Steps 1–5, comparison with `research/track-c/C1A-B1-B4K15-xverify-t1229-41a940/REPORT.md:54` confirms full agreement on every scaling exponent, on the coupling-convention diagnosis for `CLAIMS_REGISTER.md:511` (`NEEDS-REWORDING`), and on `POPULAR_SCIENCE_ARTICLE.md:91` sentence 4 (`FAITHFUL`).

---

## 4. Verdict Table (All 19 Pre-Registered Targets)

> **Important vocabulary note (Group C `TEXT-ABSENT`, F2):** For Groups A and B, `TEXT-ABSENT` keeps its sealed `PREREG.md` §3.1 meaning (*neither the prior quoted passage nor a replacement exists in the file*). For the five Group C rows marked `TEXT-ABSENT` below (`C1A08-TR-S414`, `C1A08-TR-U4C24`, `C1A08-TR-S75`, `C1A08-TR-U728`, `C1A08-ART-L91S4`), `PREREG_ADDENDUM_1.md` **redefines `TEXT-ABSENT` post-inspection** to mean: **the target passage is present (quoted and byte-verified), and the defective C1A-08 scaling-integral wording never propagated into it**.

Full verbatim `quoted_text`, full 64-hex `quoted_text_sha256`, `proposed_wording`, and detailed `rationale` are stored in `data/lab/persistence_xverify-t1229-1943fd/verdicts.csv` (generated deterministically by `build_verdicts.py` with LF-only line endings) and cross-checked against this table row-for-row by `sim/lab/persistence_xverify-t1229-1943fd/check.py`.

| Target ID | Grp | File & Line | Quote SHA-256 (8) | Persistence | Faithfulness | Primary Evidence (summary) |
|---|---|---|---|---|---|---|
| `N4-U023` | A | `TECHNICAL_REPORT.md:L79` | `8ee9a575` | `DEFECT-ADDRESSED` | `FAITHFUL` | `B4S_CONSISTENCY_AUDIT.md:143,166`; `REPORT_STEP3B.md:16-17`; `dual_tolerance.csv:1-4`; `REPORT_STEP5.md:92-106` |
| `N4-U042` | A | `TECHNICAL_REPORT.md:L166` | `885bac06` | `DEFECT-ADDRESSED` | `FAITHFUL` | `B4S_CONSISTENCY_AUDIT.md:167`; `REPORT_STEP3B.md:16-17`; `REPORT_STEP4.md:185-193`; `REPORT_STEP5.md:92-106` |
| `N4-U043` | A | `TECHNICAL_REPORT.md:L167` | `c16561b7` | `DEFECT-ADDRESSED` | `FAITHFUL` | `REPORT_STEP4.md:169-177,270-274`; `CLAIMS_REGISTER.md:621,676,679,1021` |
| `N4-U055` | A | `TECHNICAL_REPORT.md:L195` | `fda37bbc` | `DEFECT-ADDRESSED` | `FAITHFUL` | `CLAIMS_REGISTER.md:420,639`; `B4s-linear-spectral/REPORT.md:77-79`; `B1-e7-reproduction/REPORT.md:63-64` |
| `N4-U081` | A | `TECHNICAL_REPORT.md:L375` | `3cc3f040` | `DEFECT-ADDRESSED` | `FAITHFUL` | `B6c/REPORT.md:49`; `B6d/REPORT.md:67`; `REPORT_STAGE2.md:305`; `REPORT_STAGE2B.md:265`; `REPORT_STAGE2D.md:9` |
| `N4-U082` | A | `TECHNICAL_REPORT.md:L376` | `4b4a7680` | `DEFECT-ADDRESSED` | `FAITHFUL` | `B6c/REPORT.md:50`; `B6d/REPORT.md:68`; `REPORT_STAGE2B.md:266`; `REPORT_STAGE2D.md:9`; `B6/AUDIT.md:171` |
| `N4-U083` | A | `TECHNICAL_REPORT.md:L377` | `e10dd25a` | `DEFECT-ADDRESSED` | `FAITHFUL` | `B6c/REPORT.md:51`; `REPORT_STAGE2B.md:7,267`; `REPORT_STAGE2C.md:5`; `REPORT_STAGE2D.md:9`; `REG:702` |
| `N4-U084` | A | `TECHNICAL_REPORT.md:L378` | `841d0e99` | `DEFECT-ADDRESSED` | `FAITHFUL` | `B6c/REPORT.md:52`; `REPORT_STAGE2C.md:18`; `recheck.csv:1-6`; `s5a/bounds.csv:1-4`; `s5b/{bounds,repro}.csv`; `stage2/verdict.csv:117` |
| `N4-U085` | A | `TECHNICAL_REPORT.md:L379` | `9525a63f` | `DEFECT-ADDRESSED` | `FAITHFUL` | `B6c/REPORT.md:53`; `REPORT_STAGE2B.md:269`; `CLAIMS_REGISTER.md:574` |
| `N4-U090` | A | `TECHNICAL_REPORT.md:L461` | `3e272bfe` | `DEFECT-ADDRESSED` | `FAITHFUL` | `B6c/REPORT.md:46-56`; `B6d/REPORT.md:67-70`; `STAGE2:305-308`; `STAGE2B:259-271`; `STAGE2C:5`; `STAGE2D:9` |
| `N4-U091` | A | `TECHNICAL_REPORT.md:L462` | `47bb46b3` | `DEFECT-ADDRESSED` | `FAITHFUL` | `TECHNICAL_REPORT.md:453,460`; `B6c/REPORT.md:56`; `STAGE2B:10,272`; `STAGE2C:5`; `STAGE2D:9` |
| `N4-U092` | A | `TECHNICAL_REPORT.md:L463` | `f62ca1ae` | `DEFECT-ADDRESSED` | `FAITHFUL` | `data/lab/b6d/stage2b/summary.txt:17,19`; `REPORT_STAGE2B.md:202-203`; `CLAIMS_REGISTER.md:705-706` |
| `ART-L71-S2` | B | `POPULAR_SCIENCE_ARTICLE.md:L71` | `f7a0e39a` | `DEFECT-ADDRESSED` | `FAITHFUL` | `sim/c3_emergent_spin2.cpp:188-235`; `c1n04_xverify/verdicts.csv:2,4`; `D3-r6/REPORT.md:45-64,102`; `REG:724,1532` |
| `C1A08-REG` | C | `CLAIMS_REGISTER.md:L511` | `3581a4f2` | **`DEFECT-PERSISTS`** | **`NEEDS-REWORDING`** | `REPORT.md#c1a08-step-3`; `verify_c1a08_scaling.py`; `C1-virial-identity/AUDIT.md:409-431`; `sim/e7_radial.cpp:455-464` |
| `C1A08-TR-S414` | C | `TECHNICAL_REPORT.md:L518` | `1ba20ce2` | `TEXT-ABSENT` | `FAITHFUL` | `REPORT.md#c1a08-step-4`; `verify_c1a08_scaling.py`; `sim/e7_radial.cpp:455-464`; `Faza_A_B:214` |
| `C1A08-TR-U4C24` | C | `TECHNICAL_REPORT.md:L583` | `5a994ab4` | `TEXT-ABSENT` | `FAITHFUL` | `REPORT.md#c1a08-step-4`; `alpha_b_control.csv:1-16`; `AUDIT.md:425,446-454`; `Faza_A_B:214` |
| `C1A08-TR-S75` | C | `TECHNICAL_REPORT.md:L715` | `91dcebdd` | `TEXT-ABSENT` | `FAITHFUL` | `REPORT.md#c1a08-step-4`; `verify_c1a08_scaling.py`; `sim/e7_radial.cpp:455-464`; `Faza_A_B:214` |
| `C1A08-TR-U728` | C | `TECHNICAL_REPORT.md:L801` | `95f442e8` | `TEXT-ABSENT` | `FAITHFUL` | `REPORT.md#c1a08-step-4`; `alpha_b_control.csv:1-16`; `verify_c1a08_scaling.py` |
| `C1A08-ART-L91S4` | C | `POPULAR_SCIENCE_ARTICLE.md:L91` | `f1598c20` | `TEXT-ABSENT` | `FAITHFUL` | `REPORT.md#c1a08-step-4`; `sim/e7_radial.cpp:455-464`; `Faza_A_B:214` |

**Specific audit notes:**
- **`N4-U091` (`TR:462`, row `U4-3`):** The prior foundation audit (`units.csv:92`) suggested adding `B6-derived-vs-assumed/AUDIT.md:273-274` to `U4-3`. Direct inspection of `TR:453` (`[unreg: U4-3]`) shows that `§4.7`'s `U4-3` sentence scopes the B6c/B6d constrained two-body superposition only, while `B6-derived-vs-assumed/AUDIT.md:274` is already cited immediately above on `U4-1` (`TR:460`) for §4.1. Omitting `AUDIT.md` from `U4-3` is therefore faithful.
- **`ART-L71-S2` (`POPULAR_SCIENCE_ARTICLE.md:71`, sentence 2):** Direct verification of `sim/c3_emergent_spin2.cpp:188-235` confirms both clauses: (i) `compute_acc` with $\lambda_{tr}=4$ produces `acc[n][2] = -lam_tr * tr`, so $h=\mathrm{diag}(f,f,0), E=0$ (existential counterexample, e.g. $f_n=n^2/3-n/2$) leaves $\Delta_z E_{zz}=0$ on step 1; the wording *"does not keep every state on the constraint surface"* accurately avoids any false universal claim; (ii) `TEST C3-2` initializes strictly in $V_{TT} = \{v_0=-v_1, v_2=v_4=v_5=0\}$, where $\mathrm{tr}=0$ and $V_{TT}\times V_{TT}$ is exactly preserved by `compute_acc` + velocity-Verlet. The sentence keeps N3 scope ("one construction", "cubic lattice of tensor links") and the `UNREVIEWED` marker.
- **Exhaustive Group C propagation scan:** Across all three publication files (`CLAIMS_REGISTER.md`, `TECHNICAL_REPORT.md`, `POPULAR_SCIENCE_ARTICLE.md`), `CLAIMS_REGISTER.md:511` (`C1A-08`) is the **only** line containing the `"interaction integrals by (1-alpha_b)^{-1/2}"` wording. None of the five downstream passages propagated it.

---

## 5. Implied Readiness Matrix Classifications and Unresolved-Blocker Resolution

**[DERIVATION]** Premises: the 19 verdicts above (`verdicts.csv`), the governing Addendum-4 citation-attached rubric of `readiness-matrix-t1229-1678d3/REPORT.md` (§§2.2–2.4, OQ-3 at line 166) and `data/lab/readiness_matrix-t1229-1678d3/{matrix,blockers}.csv` (precedent: `REG` items 2 and 18–19 carrying `OD-017` classify as `BLOCKED-BY-OWNER-DECISION`), and `docs/research/owner-decisions.json`. This report changes no committed readiness-matrix CSV or review status; it states the single class implied by our verdicts under the governing rubric (F3).

| Readiness Row / Item | Prior Status (`t1229-1678d3`) | Units Audited Here | Implied Governing Class | Basis |
|---|---|---|---|---|
| `TR:191:3.11` (§3.11) | `NOT-DETERMINED` | `N4-U055` (`DEFECT-ADDRESSED`, `FAITHFUL`) | **`READY-WITH-DISCLOSED-LIMITATION`** | Sole unresolved defect (`N4-U055`) cleared; 0 live defects, 0 open ODs, `SECTION` cross-provider read (`t1224-7274e3`), 1 `UNREVIEWED` entry (`B4S-42`). |
| `TR:456:4.8` (§4.8) | `NOT-DETERMINED` | `N4-U090`, `U091`, `U092` (all `DEFECT-ADDRESSED`, `FAITHFUL`) | **`READY-WITH-DISCLOSED-LIMITATION`** | All 3 unresolved defects cleared; 0 live defects, 0 open ODs, `SECTION` cross-provider read (`t1224-7274e3`), 3 `UNREVIEWED` + 4 `REVIEWED-SAME-PROVIDER` entries. |
| `TR:516:4.14` (§4.14) | `NOT-DETERMINED` | `C1A08-REG` (`DEFECT-PERSISTS`, `NEEDS-REWORDING`); `C1A08-TR-S414` (`TEXT-ABSENT`, `FAITHFUL`) | **`BLOCKED-BY-OWNER-DECISION` (`OD-017`)** | Under the governing citation-attached rubric (`readiness-matrix-t1229-1678d3/REPORT.md:166`, OQ-3), the live `NEEDS-REWORDING` defect on cited `CLAIMS_REGISTER.md:511` (`C1A-08`) attaches to this row, and editing it is blocked by open `OD-017` + `check_register.py` R14/R17/R19/R23/R32. *(Non-governing prose-only note: `TR:518` itself carries no propagated defect, so resolving `C1A-08` under `OD-017` would leave §4.14 `READY-WITH-DISCLOSED-LIMITATION`.)* |
| `TR:574:4.20` (§4.20) | `NOT-DETERMINED` | `C1A08-REG`; `C1A08-TR-U4C24` (`TEXT-ABSENT`, `FAITHFUL`) | **`BLOCKED-BY-OWNER-DECISION` (`OD-017`)** | Same governing citation-attached rubric as §4.14: cited `CLAIMS_REGISTER.md:511` carries the live `OD-017`-blocked defect. *(Non-governing prose-only note: `U4C-24` at `TR:583` carries no propagated defect.)* |
| `TR:711:7.5` (§7.5) | `NOT-DETERMINED` | `C1A08-REG`; `C1A08-TR-S75` (`TEXT-ABSENT`, `FAITHFUL`) | **`BLOCKED-BY-OWNER-DECISION` (`OD-017`)** | Same governing citation-attached rubric as §4.14: cited `CLAIMS_REGISTER.md:511` carries the live `OD-017`-blocked defect. *(Non-governing prose-only note: `TR:715` carries no propagated defect.)* |
| Blocker `U1` (`N4-U084`, `TR:378`) | `UNRESOLVED-PERSISTENCE` (`MISSING-PREMISE`) | `N4-U084` (`DEFECT-ADDRESSED`, `FAITHFUL`) | **CLEARED as text/premise blocker** (`OD-007` remains a review-status dependency on `B6D-09` only) | All prior omissions plus the Q23 seven-cell certificate state are faithfully present on `TR:378`. Row `TR:367:4.2` stays `BLOCKED-BY-OWNER-DECISION` (`OD-006`, `OD-007`, `OD-010`, `R30-L369`/`OD-016`). |
| Blocker `U2` (`N4-U085`, `TR:379`) | `UNRESOLVED-PERSISTENCE` (`MISSING-PREMISE`) | `N4-U085` (`DEFECT-ADDRESSED`, `FAITHFUL`) | **CLEARED** (0 remaining defects or dependencies) | `X1` single-soliton numerical existence and non-existence of a static two-body solution are faithfully present on `TR:379`. |
| `ART:71` S2 (`ART-L71-S2`, OQ-2) | Unverdicted replacement (`ART-S2` `ABSENT`) | `ART-L71-S2` (`DEFECT-ADDRESSED`, `FAITHFUL`) | **Standalone `FAITHFUL`** (resolves readiness-matrix OQ-2) | `ART:59:5` stays `BLOCKED-BY-OWNER-DECISION` (`OD-006`, `OD-007`, `OD-010`) and retains `C1N-04-CELL` (`REG:724`, qualified by additive note `REG:1532`). |
| `TR:71:3.3`, `TR:164:3.8`, `TR:787:7.12`, `ART:85:7` | Blocked by unrelated items | `N4-U023`, `U042`, `U043`, `C1A08-TR-U728`, `C1A08-ART-L91S4` (all `FAITHFUL`) | **Unchanged** (`BLOCKED-BY-LIVE-ERROR` / `BLOCKED-BY-OWNER-DECISION` from unrelated items) | Audited units add zero live manuscript defects; unrelated blockers (`L2V-CR:446`, `PC-08`/`DIV-4`, `OD-016`/`OD-017`, `L2V-ART:91`) still govern those rows. |

---

## 6. Live Defects, Proposed Replacement Wording, and Blockers

Exactly **1** of the 19 audited units has a live defect:

### Live Defect 1 — `C1A08-REG` (`publication/2026-12/CLAIMS_REGISTER.md:511`, `C1A-08` Claim cell)
- **Verdicts:** `DEFECT-PERSISTS` · `NEEDS-REWORDING`
- **Defective clause:** `"The exact map to the $\alpha_b=0$ family scales $I_{f^2}$ by $(1-\alpha_b)^{-3/2}$ and the gradient and interaction integrals by $(1-\alpha_b)^{-1/2}$."`
- **Proposed corrected Claim cell (data only — NOT applied):**
  > Bare-mass scaling. Premise: the deformation $\sigma^2\lvert\psi\rvert^2\to[(1-\alpha_b)\sigma^2+\alpha_b]\lvert\psi\rvert^2$ ($0\le\alpha_b<1$, $\kappa=1-\alpha_b$, $s=\sqrt{1-\alpha_b}$). The exact map $f(\mathbf x)=\hat f(s\mathbf x)$, $\sigma(\mathbf x)=\hat\sigma(s\mathbf x)$ at $\omega^2=\alpha_b+(1-\alpha_b)\hat\omega^2$ scales the raw volume integrals $I_{f^2}=\int f^2\,d^3x$, $J=\int\sigma^2 f^2\,d^3x$ and $J_1=\int\sigma f^2\,d^3x$ by $s^{-3}=(1-\alpha_b)^{-3/2}$, while the gradient integrals $I_{\nabla f}$, $I_{\nabla\sigma}$ and the $\kappa$-coupled terms $(1-\alpha_b)J$ and $4\pi C=2(1-\alpha_b)J_1$ scale by $s^{-1}=(1-\alpha_b)^{-1/2}$. It gives $M_g/M_i=1/(1+2\alpha_b\hat I_{f^2}/((1-\alpha_b)\hat E))$. The historical code comment and printed formula $1/(1+2\alpha_b\hat I_{f^2}/\hat E)$ miss a factor $1/(1-\alpha_b)$ in the correction term.
- **Blocking owner decision & checker:** **`OD-017` (OPEN)** (`docs/research/owner-decisions.json:411-451`: *"Any future correction-only edit to a register Claim cell frozen by the r4–r10 snapshots"*) and **`sim/lab/d1_register/check_register.py`** (row-snapshot checks R14/R17/R19/R23/R32 pinning `C1A-08` in `sim/lab/d1_register/{r4,r5,r6,r7}_rows_sha256.json` and `r10_status_baseline.json:238`). *(Note: an additive per-entry qualification note appended to `CLAIMS_REGISTER.md` would not modify line 511, analogous to the `C1N-04` note at line 1532, but editing the Claim cell itself requires `OD-017`.)*

---

## 7. Mechanical Verification, Negative Controls, Limitations, and Open Questions

**[NUMERICAL_OBSERVATION]** Command: `sh sim/lab/persistence_xverify-t1229-1943fd/run_all.sh` (exit 0).
- **Deterministic LF-only `verdicts.csv` rebuild (`build_verdicts.py`):** Rebuilding `verdicts.csv` into `$LAB_SCRATCH` matches the committed `data/lab/persistence_xverify-t1229-1943fd/verdicts.csv` byte-for-byte with zero CR (`\r`) bytes (F1).
- **Quote, locator, hash, and `REPORT.md` §4 verification (`check.py`):** 19/19 targets covered, 19/19 quotes verbatim-matched against current file bytes and SHA-256 verified, 19/19 `REPORT.md` §4 table rows verified against `verdicts.csv` across group, file:line, quote prefix, persistence token, and faithfulness token (F6), every cited primary-evidence file hash-pinned and every cited line range in bounds (F5), 0 errors.
- **Input & primary-evidence integrity:** `inputs_sha256_start.txt` and `inputs_sha256_end.txt` are byte-identical and match all **43** hashed read-only files on disk.
- **Reproducibility (`run_compare.log`):** Two independent invocations of `check.py` produce byte-identical output (`diff -u` exit 0).
- **Negative controls (`controls.log`):** **9 of 9 rejected** (exit 1 each):
  - `NC1_corrupted_quote`: 1-byte mutation in `quoted_text` rejected;
  - `NC2_corrupted_qhash`: 1-char mutation in `quoted_text_sha256` rejected;
  - `NC3_missing_target`: dropping `N4-U023` (18/19 rows) rejected;
  - `NC4_changed_input_hash`: mutating `inputs_sha256_end.txt` rejected;
  - `NC5_undeterminable_no_reason`: `UNDETERMINABLE` with empty `undeterminable_reason` rejected;
  - `NC6_invalid_verdict_vocab`: non-sealed token `CONFIRMED` rejected;
  - `NC7_corrupted_prereg_sha`: mutating `PREREG.sha256.txt` rejected;
  - `NC8_flipped_verdict_vs_report`: flipping `C1A08-REG` faithfulness to `FAITHFUL` (disagreeing with `REPORT.md` §4) rejected (F6);
  - `NC9_crlf_verdicts_csv`: writing `verdicts.csv` with CRLF line endings rejected (F1).
- **Manifest check (`SHA256SUMS.txt`):** All **57** hashed entries (43 read-only input/evidence files + 14 task output files) pass `shasum -a 256 -c` with exit 0.
- **Repository integration checks:** Per `.lab/TASK.json` rationale and task limits, no in-tree build or repository-wide check was run during this invocation (leaving `make verify`, `make replay-check`, and `make stage0-verify` to the runner at integration; no files outside `scope_paths` were touched).

**Limitations and negative results:**
- **Self-attested preregistration ordering (F4):** While `PREREG.md` matches `PREREG.sha256.txt` mechanically, the claim that it was sealed before target inspection rests on self-attestation because this snapshot lacks git history or external timestamps.
- **Non-blindness to prior findings:** Necessary to evaluate persistence; faithfulness verdicts were formed independently against primary sources.
- **Post-inspection semantic redefinition (F2):** `PREREG_ADDENDUM_1.md` redefines `TEXT-ABSENT` for Group C after inspection because no sealed persistence token literally fit *"passage present, defective wording never propagated"*.
- **Negative result (`C1A08-REG`):** `CLAIMS_REGISTER.md:511` (`C1A-08`) still contains the ambiguous/erroneous phrasing attributing $(1-\alpha_b)^{-1/2}$ scaling to "interaction integrals" without distinguishing raw $J\propto s^{-3}$ from coupled $\kappa J\propto s^{-1}$.
- **Negative result (scope of C1A-08 fix):** The defect cannot be corrected in place without owner authorization (`OD-017`) because `C1A-08` is frozen by the register row-snapshot checkers.
- **Deferred scope:** S1/S2 standalone-draft units (`N6-*`) remain out of scope and unresolved in the readiness matrix (`S1: NOT-DETERMINED`).

**Open questions:**
- **[OPEN_QUESTION] OQ-P1:** Should the owner include `C1A-08` (`CLAIMS_REGISTER.md:511`) alongside `B4K-22/24/25/28` under `OD-017` Option A for a Claim-cell correction, or qualify it with an additive per-entry note?
- **[OPEN_QUESTION] OQ-P2:** Should a follow-up read-only persistence check evaluate the deferred `N6-*` standalone S1/S2 units to resolve the remaining `S1` `NOT-DETERMINED` row?
