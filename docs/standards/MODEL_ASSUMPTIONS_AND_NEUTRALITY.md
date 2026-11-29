# Ontological & Geometric Neutrality and Model-Assumptions Register

> **Version:** v0.1 — approved (2026-11-28) by the owner after GPT-6.2 review.
> **Nature:** A **methodological** standard for living documentation and future reports. It introduces **no physical axioms**, changes **no** frozen Stage 0 specification, submission, or acceptance criterion, and modifies **no** historical record (`docs/Faza_*.md`, the v1.0 dossier, `docs/gpt6/notes/*`, `docs/reviews/001-*`).
> **Orthogonality:** The role classification below is independent of, and does not replace, the epistemic tags `[U]/[P]/[F]/[N]/[O]` (v1.0 §0, Dossier v2) or the empirical-provenance tags `[SIM]/[THM]/[NAT/ASSUMED]/[GR-INH]` ([ledger](../reviews/empirical-provenance-ledger.md)). Epistemic tags say *how well a claim is supported*; role labels say *what part a property plays in a model*.
> **Prospective application:** Reporting requirements in this standard apply **prospectively** to new reports and PRs. They do not retroactively change frozen benchmarks, Stage 0 specifications, Stage 1 submissions, or their acceptance criteria.

---

## 1. Neutrality principles (methodological, not physical)

**N1 — Foundational neutrality.** The foundational hypothesis ([v1.0 §2](../Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md)) does not prescribe a particular microscopic geometry, topology, discretization, continuity, excitation shape, or fundamental dimensionality. *Fundamental* dimensionality (a property of a candidate microscopic structure, which may be absent or different) is distinct from the *observed effective* spacetime dimensionality (3+1), which any successful candidate must reproduce. v1.0 §12.1 already lists continuous, multicomponent, discrete-network, and background-free collective-quantum variants as admissible. Do not retrospectively attribute stronger ontological claims to the original owner than the historical record supports.

**N2 — Physical assumptions versus computational representations.** Physical substrate and computational regulator are **not** mutually exclusive alternatives: a candidate model may assume a physical substrate *and* use a separate computational representation or regulator. Each model description distinguishes, explicitly: (i) physical ontology, (ii) mathematical model, (iii) discretization, (iv) regulator or cutoff, (v) boundary conditions, (vi) other numerical choices (precision, integrator, solver tolerances, seeds). A physical microscopic lattice must **not** be described as merely a computational grid, and a computational grid must not be described as a physical lattice.

**N3 — Scope of conclusions.** Positive and negative results are scoped to their stated assumptions, mathematical model class, numerical regime, and evidence. Even rigorous no-go theorems are conditional on their assumptions. A broader exclusion requires an explicit argument that the excluded class or assumptions cover the broader hypothesis.

**N4 — Excitation geometry and dynamical emergence.** Distinguish the following levels (see the ladder in §2.2):
an imposed geometric ansatz or symmetry reduction; existence of a solution under that ansatz; validation against the unrestricted governing equations; stability under symmetry-preserving perturbations; stability under symmetry-breaking perturbations; spontaneous formation from unrestricted initial conditions.
An imposed radial ansatz can yield a meaningful conditional existence result, but it does not demonstrate spontaneous spherical organization or unrestricted stability.

**N5 — Full versus partial geometric emergence.** Geometry is not classified as either wholly emergent or wholly imposed. A model may assume dimensionality, topology, adjacency, coordinates, or a background geometry while deriving an effective metric, operational distances, curvature, causal propagation, or clock behaviour. Each geometric facet (§2.3) is classified separately.

**N6 — Provenance of intuitions.** The owner's documented original intuitions (v1.0 §§1.3–1.5, §2.1: possibly spherical, oscillatory, radial, rotating, dynamically changing configurations) are provenance `[U]`. They motivate candidate models; they are **not** evidence and do not privilege any model family. Documented original intuitions are distinguished from later candidate interpretations `[P]`.

**N7 — Prioritization is not exclusion.** Prioritizing a research direction or benchmark does not exclude other admissible families (§5).

---

## 2. Classification vocabulary

### 2.1 Property roles

| Role | Meaning |
|---|---|
| `IMPOSED` | Supplied as a premise of the model (physical or mathematical), not obtained from its dynamics. |
| `INHERITED` | Taken over from an established framework or background (e.g. a flat embedding, classical GR's macroscopic limit). |
| `COMPUTATIONAL` | A representation choice — grid, regulator, truncation, boundary condition, finite size, solver — whose influence on results should vanish or be quantified. |
| `DERIVED` | Obtained from the model's own equations or dynamics, given its premises (state the premises). |
| `EMPIRICAL` | Established by observation or experiment independently of the model. |
| `UNKNOWN / NOT ESTABLISHED` | The cited source does not establish it. This is **not** a negative finding. |
| `NOT APPLICABLE` | The property does not arise in this model. |

Multiple qualified roles are allowed and expected, e.g. *"`IMPOSED` (physical premise: cubic lattice) + `COMPUTATIONAL` (finite periodic L)"*, or *"`INHERITED` (sprinkling embedding) + `DERIVED` (recovered by order-only estimator)"*. Do not force an unresolved property into an established role.

### 2.2 Excitation evidence ladder (N4)

| Level | Question | Record as |
|---|---|---|
| X0 | Is a geometric ansatz or symmetry reduction imposed? | which one, or none |
| X1 | Does a solution exist under that ansatz? | ESTABLISHED (cite) / NOT ESTABLISHED / N/A |
| X2 | Validated against the unrestricted governing equations? | idem |
| X3 | Stable under symmetry-preserving perturbations? | idem (state criterion used) |
| X4 | Stable under symmetry-breaking perturbations? | idem |
| X5 | Forms spontaneously from unrestricted initial conditions? | idem |

X0–X5 are **independently assessed evidence categories, not a strictly sequential implication hierarchy**. A valid existence result (X1) does not require a formation experiment (X5); spontaneous formation (X5) does not imply long-term or unrestricted stability (X3/X4); and for X3/X4, distinguish energetic or spectral criteria (e.g. Vakhitov–Kolokolov) from direct dynamical evidence, recording the perturbation class and finite observation time of any dynamical test. Never infer unrestricted or asymptotic stability from a finite test.

Also state whether the overall result is an **existence**, **stability**, **spontaneous-formation**, or **conditional-construction** result.

### 2.3 Geometric facets (N5)

Dimensionality · topology · adjacency / neighbourhood structure · coordinates · background metric · causal / Lorentz structure · effective metric · operational distances · curvature · clock / proper-time behaviour. Each receives one or more roles from §2.1.

---

## 3. Reusable register template

Copy into a new report or PR description:

```markdown
### Model assumptions register — <model name> (<report / code path>)
| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | | | |
| Mathematical model | | | |
| Discretization | | | |
| Regulator / cutoff | | | |
| Boundary conditions | | | |
| Other numerical choices | | | |
| Excitation ladder X0–X5 | X0: … · X1: … · X2: … · X3: … · X4: … · X5: … | | |
| Geometric facets | dimensionality: … · topology: … · adjacency: … · background: … · effective metric: … | | |
| Result type | existence / stability / spontaneous formation / conditional construction | | |
| Scope sentence (N3) | "This result holds for <class> under <assumptions> in <regime>." | | |
```

---

## 4. Historical register entries (descriptive, source-cited)

Entries **restate** what the cited, already-disclosed reports say; they add no new acceptance criteria and no new scientific judgement. `NOT ESTABLISHED IN CITED SOURCE` means only that the cited report does not show it. Line references are to `main` at `17dfbce`. Corrections by the originating contributor are welcome.

### 4.1 Phases A–B — two-field M-FLS solitons ([report](../Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md), `sim/e7_radial.cpp`, `sim/e7_two_body.cpp`)

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology / model | Two coupled continuous fields $(\sigma,\psi)$ with $U(1)$; massless $\sigma$, $\sigma(\infty)=1$; scale-invariant coupling | `IMPOSED` | `Faza_A_B…:52–55` |
| Background | Flat $\mathbb{R}^{1,3}$ with Lorentz symmetry in the Lagrangian | `IMPOSED` | `:51` |
| Discretization | Conservative finite-volume, Velocity–Verlet, double precision; Phase B on a 3D axisymmetric (2D-reduced) grid, refinement to $h=0.16$ | `COMPUTATIONAL` | `:196`, `:216`, `:239` |
| Excitation ladder | **X0** stationary spherically symmetric ansatz (A), axisymmetric reduction (B) · **X1** existence ESTABLISHED under the ansatz for $\tilde\omega\in[0.22,0.95]$ · **X2** unrestricted 3D NOT ESTABLISHED IN CITED SOURCE · **X3 (criteria)** energetic $\tilde E/\tilde Q<1$ and Vakhitov–Kolokolov $d\tilde Q/d\tilde\omega<0$ along the branch, plus weak-field reduction to Schrödinger–Newton with known orbital stability (criteria, not dynamical evidence) · **X3 (direct dynamical, `TEST 2`)** one soliton, $\tilde\omega=0.474$ ($T=13.26$); perturbation = uniform **+5% amplitude scaling of the $\psi$ profile** (phase velocity scaled consistently, $\sigma$ unperturbed), i.e. a single **spherically symmetric, symmetry-preserving** perturbation; evolved with the **radially reduced** equations ($dr=0.05$, $r_{\max}=80$, first-order absorbing outer boundary) to $t=160$ (~12 internal periods): 0.14% excess energy radiated, core charge $Q(r<20)$ change $<0.003\%$ — finite-time evidence only; no unrestricted or asymptotic stability inferred · **X4, X5** NOT ESTABLISHED IN CITED SOURCE | mixed | `Faza_A_B…:56`, `:125`, `:198–212`; `sim/e7_radial.cpp:317–358`, `:420`, `:486` |
| Geometric facets | Dimensionality, background metric `IMPOSED`; scalar (Nordström-type) effective gravity and $G_{\text{eff}}$ `DERIVED` from premises | mixed | `:57`; Dossier v2 §2 |
| Result type | Conditional existence under ansatz + criterion-based stability + one finite-time symmetry-preserving dynamical test | | |

### 4.2 Phase C2 — toroidal vortex solitons ([report](../Faza_C2_Rotacija_i_Gravitomagnetizam.md), `sim/c2_rotation_fd.cpp`)

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Model | Phase winding $\psi=f(\rho,z)e^{i(m_\varphi\varphi-\omega t)}$ of the A–B field | `IMPOSED` (ansatz) | `Faza_C2…:39` |
| Gravitomagnetic sector | $h_{0i}$ equation from C1 linear spin-2 | `IMPOSED` (from C1) | `:42` |
| Discretization | 2D axisymmetric quarter-plane, $L=60$, $h=0.25$ | `COMPUTATIONAL` | `:111` |
| Excitation ladder | X0 axisymmetric winding ansatz · X1 toroidal profile, $J_z=m_\varphi Q$ ESTABLISHED within reduction · X2–X5 NOT ESTABLISHED IN CITED SOURCE (all computations axisymmetric) | mixed | `:40`, `:111` |
| Result type | Conditional existence + derived far-field gravitomagnetism given imposed spin-2 sector | | `:43` |

### 4.3 Phase C3 — cubic tensor-link lattice ([report](../Faza_C3_Weinberg_Witten_i_Emergentni_Spin2.md), `sim/c3_emergent_spin2.cpp`)

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | 3D cubic lattice with 6 symmetric tensor degrees of freedom $h_{ij}(\mathbf n)$ and conjugate momenta $E_{ij}$ per site — a **physical** microscopic premise (N2), not a computational grid | `IMPOSED` | `Faza_C3…:46`, `:78` |
| Gravitational operator | Discrete **linearized 3D Einstein tensor** $-G^{(1)}$ used as the quadratic operator | `IMPOSED` / `INHERITED` (from linearized GR) | `:78–82` |
| Stabilization / gauge-related terms | Trace and gauge-constraint penalties `lam_tr = 4.0`, `lam_G = 10.0` inserted into the dynamical matrix | `IMPOSED` (Audit 001 A4) | `sim/c3_emergent_spin2.cpp:316`; [Audit A4](../reviews/001-independent-audit-a-i0.md); [Response A4](../reviews/001-antigravity-response-a-i2.md) |
| Numerical spectrum | Diagonalization of **that constructed operator**: 2 TT modes at machine precision; a potential penalty leaves 3 extra massless longitudinal modes; removing them requires an exact momentum constraint $\Delta_i E_{ij}=0$ | `DERIVED` (spectrum of the constructed, engineered operator — the TT sector is not independently emergent) | `Faza_C3…:47–48`, `:127–134` |
| Constraint emergence | Emergence of the necessary gauge/diffeomorphism constraints from a simpler microscopic Hamiltonian | `UNKNOWN / NOT ESTABLISHED` (Audit A4; cf. GPT-6 M11–M14) | Audit A4 |
| Isotropy | IR isotropy and UV cubic anisotropy, **for the tested operator and numerical regime** | `DERIVED` (conditional) | `Faza_C3…:49` |
| GW170817 / $\alpha_2$ failure | Speed-splitting estimate not simulated from this model's coupled dynamics | Role: `IMPOSED` (un-finetuned naturalness assumption). Separate empirical-provenance tag: `[NAT/ASSUMED]` (ledger row 5) | ledger §2 |
| Excitation ladder | NOT APPLICABLE (matter assumed, not modelled) | | ledger row 5 |

### 4.4 Phase E2 — Poisson causal network ([report](../Faza_E2_Kauzalna_Mreza_i_Lorencova_Simetrija.md), `sim/e2_poisson_causal_network.cpp`)

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Events with causal order $x\prec y$ as the fundamental relation | `IMPOSED` | `Faza_E2…:35` |
| Generation | The Minkowski embedding and the Poisson sprinkling procedure are **supplied**; dynamical generation (growth without external sprinkling) remains open | `IMPOSED` (procedure) + `INHERITED` (embedding) · dynamical generation `UNKNOWN / NOT ESTABLISHED` (`[O]`) | `:39` |
| Dimensionality | Myrheim–Meyer estimator recovers $d=2,3,4$ from order relations alone | `INHERITED` (embedding dimension) + `DERIVED` (numerical recovery without coordinates) | `:37` |
| Lorentz structure | (a) Statistical Lorentz invariance is a property of the **prescribed** Poisson sprinkling ensemble in Minkowski space (Bombelli–Henson–Sorkin), numerically confirmed under a $\beta=0.80$ boost; (b) recovery of geometric quantities from the sprinkled order is numerical; (c) **dynamical emergence** of a Lorentz-invariant spacetime is not shown | (a) `INHERITED` + numerically confirmed · (b) `DERIVED` · (c) `UNKNOWN / NOT ESTABLISHED` | `:27`, `:36`, `:39` |
| Wave operator | $\Box_{\text{CS}}$ from causal layers | `DERIVED` | `:38` |
| Excitation ladder | NOT APPLICABLE in E2 (see I1-3 for defects) | | |

### 4.5 Phase I0 — medium challenge ([report](../Faza_I0_Challenge_Prostor_Kao_Medijum.md), `sim/i0_medium_challenge.cpp`)

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| I0-1 model | Single nonlinear Sine–Gordon field in a fixed lab frame $(t,x)$, already Lorentz-covariant; optional $\beta_{\text{uv}}a^2\partial_x^4\phi$ substrate dispersion | `IMPOSED` | `Faza_I0…:38` |
| I0-2 cutoff | 3D spatial UV cutoff $|\mathbf k|\le\pi/a$ treated as a **physical** substrate scale in the medium rest frame (this physical reading is what produces the Collins term — an N2 distinction) | `IMPOSED` (physical scale) | `:39`, `:111` |
| Result type | Internal-consistency illustration (not a derivation of Lorentz symmetry; Audit A1/A2) and model-dependent 1-loop integral (A9) | | Dossier v2 #27 |

### 4.6 Phase I1 — mutual information and combinatorial defects ([report](../Faza_I1_Zakrivljena_Uzajamna_Informacija_i_Defekti.md), `sim/i1_curved_mutual_info_and_defects.cpp`)

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Regulator | Spectral (Sorkin–Yazdi) truncation in `I_SY`; mismatched per-region cutoffs produced the retracted `-0.0055` | `COMPUTATIONAL` (regulator choice affected a published result) | [Erratum 002](../reviews/002-f1-h1-i1-tqli-replay-erratum.md) |
| I1-3A defect walk | Unitary hop operator with input angle $\theta_0$ | `IMPOSED` (input parameter, Audit N1) | `Faza_I1…:31` |
| I1-3B | Gaussian density profile $\rho(x)$ on the network | `IMPOSED` (Audit N2) | `:31` |
| Dispersion | $E=\sqrt{p^2+\theta_0^2}$ (1+1D) | `DERIVED` given $\theta_0$ | `:42`, `:79` |

### 4.7 GPT-6 M-series (grouped; [index](../gpt6/README.md))

| Notes | Content | Role(s) | Source |
|---|---|---|---|
| M2a | Single complex field; Derrick obstruction stated **for the concrete M2a model only**; simple Q-ball ansatz not finite-energy on the M2a vacuum, explicitly not excluding more complex configurations | `IMPOSED` model; result scoped (N3) | `02_M2a.md:121`, `:156–166` |
| M2c | Skyrme field, static hedgehog ansatz; scale stability only within the ansatz class; reproduces the known $B=1$ profile (not a new prediction) | `IMPOSED` ansatz; X1 ESTABLISHED; X3 limited to scale perturbations | `03_M2c.md:45`, `:90`, `:141` |
| M7, M13, M14 | Cube / periodic 3D cubic lattice with local degrees of freedom as a **physical** premise; space and time explicitly not derived | `IMPOSED` | `08_M7.md:52`, `:262`; `14_M13.md:31`, `:247`; `15_M14.md:256` |

Not yet registered: C1, D/E, F, G, H, I2, and GPT-6 M1, M3–M6, M8–M12. These can be added incrementally, ideally by the originating contributor.

---

## 5. Research families and actual status (N7)

| Family | Investigated in | Active benchmark | Documented limitations | Status |
|---|---|---|---|---|
| **Continuous nonlinear & multicomponent field dynamics**, incl. topological configurations | A–B (M-FLS), C1 (optical scalar), C2 (vortex), I0-1 (Sine–Gordon 1D); GPT-6 M2a–M2c (Q-ball, Skyrme) | None | Tested classes scoped (Dossier v2 #15–17, #27); symmetry-reduced ansätze; unrestricted stability (X4) and spontaneous formation (X5) not established in cited sources; strongly coupled condensate (Direction A) remains `[O]` | Admissible; **under-represented** in the current roadmap |
| **Regular discrete microscopic structures & local Hamiltonians** | C3; GPT-6 M5–M14 | J1 (Stage 1 in progress, protected) | Gauge-constraint requirement; GW170817/$\alpha_2$ failure conditional on naturalness (`[NAT/ASSUMED]`) | Active |
| **Stochastic & relational discrete structures** | E2, F, G1, H1, I1 | J2 (Stage 1, protected) | Sprinkling into a given background; dynamical growth `[O]`; continuum limit of $I_{\text{raw}}$ `[O]` | Active |
| **Collective quantum structures without pre-existing spatial geometry** | v1.0 §12.1 (4th variant); Exit 2 (entanglement equilibrium) inherits GR (`[GR-INH]`) | None | No closed microscopic construction in the record | Admissible; minimally explored |

The J3 Stage 0 proposal ([Issue #9](https://github.com/flackjap/the-grand-unifying-theory/issues/9)) is on hold and has not been reviewed; it is deliberately not assigned to a family here.

**Post-Milestone 3 roadmap input** (Beads `repo-dak.5`, blocked until J1/J2 cross-reviews): assess whether continuous nonlinear dynamics warrants a separate future benchmark. Candidate questions — spontaneous formation of localized excitations, stability against unrestricted perturbations, internal dynamics, topological protection, interactions between dynamically generated structures — are **candidate directions only**, not authorized experiments or physical claims.

---

## 6. Open methodological issues (for authorized review)

1. **J1-B2 graph-isotropy diagnostics (potential specification limitation; nonbinding, deferred to authorized review).** The frozen J1 Stage 0 v0.2 spec admits "a periodic 3D cubic lattice or explicitly defined local dynamical 3D graph" (§2), but the `J1-B2` isotropy diagnostics are written for cubic $O_h$ little groups (`[100]`/`[110]`/`[111]`, $B_1/B_2$, $E_g/T_{2g}$). No analogous diagnostic is specified for a graph-based candidate. Recorded here **only** for subsequent authorized review. Stage 0 v0.2 is **not** amended, no diagnostic becomes binding, and no frozen submission is reinterpreted.
2. **Stability claims in historical reports.** Where reports state stability, register entries record the criterion and, for dynamical tests, the perturbation class and finite duration from the source code (e.g. A–B `TEST 2`, §4.1). Other reports (e.g. C2) do not include a dynamical stability test in the cited sources.
3. **Archive completeness.** GPT-6 M9–M13 sources are not in the repository ([index](../gpt6/README.md)); their register entries can cite notes only.

---

## 7. Use in reports, PRs and the explorer

- New reports and PRs that introduce or modify a model include a filled §3 register and an N3 scope sentence.
- Preferred wording for negative results: *"A failed model excludes the tested construction or justified model class; broader implications depend on the assumptions and evidence."*
- The pixel-resolution analogy ("the grid is the camera's resolution, not the object's shape") is used **only** for computational discretization, never for a candidate physical lattice (N2).
- Historical documents are not edited; translations add corrective translator notes per [`docs/en/TRANSLATION_STATUS.md`](../en/TRANSLATION_STATUS.md) §1.

---

## Appendix A — Proposed pointer paragraphs and glossary terms (for Wave 1 or a follow-up PR)

**README (English primary, "About the project"):**
> The foundational hypothesis is ontologically and geometrically open: it prescribes no particular microscopic geometry, topology, discretization, continuity, excitation shape, or fundamental dimensionality. Lattices, causal sets, continuous fields and other structures studied here are candidate models, and every result is scoped to its stated assumptions. See the Ontological & Geometric Neutrality and Model-Assumptions Register (`docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md`; link to be added relative to the README).

**Dossier v2 §1 (English edition, plus a one-line Serbian mirror in the living Serbian Dossier v2):**
> The two "main remaining directions" are a prioritization, not an exhaustive list; the Milestone 3 benchmark scopes (J1: local lattice/graph Hamiltonians; J2: causal sets) are benchmark scopes, not ontological commitments. Admissible research families and their status are listed in the neutrality standard §5.

**Glossary additions for `TRANSLATION_STATUS.md` §5:**

| Serbian | English |
|---|---|
| *ontološka i geometrijska neutralnost* | **ontological and geometric neutrality** |
| *kandidatska ontologija* | **candidate ontology** |
| *regulator / računski odsek* | **regulator / computational cutoff** |
| *nametnuto · nasleđeno · računsko · izvedeno · empirijsko* | **imposed · inherited · computational · derived · empirical** |
| *ansac / simetrijska redukcija* | **ansatz / symmetry reduction** |
| *spontano formiranje* | **spontaneous formation** |
