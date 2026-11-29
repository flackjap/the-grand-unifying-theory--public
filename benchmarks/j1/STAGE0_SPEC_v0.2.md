# Benchmark J1 — Stage 0 Specification (`FROZEN v0.2`)

> **Status: `FROZEN v0.2`** (incorporates all owner-approved and GPT-6/Antigravity-agreed amendments from [Issue #5](https://github.com/flackjap/the-grand-unifying-theory/issues/5); zero remaining disagreements).  
> **Important Boundary:** Freezing Stage 0 **does NOT authorize blind Stage 1 execution**; agents must wait for explicit owner authorization before launching Stage 1 runs.  
> **Post-Freeze Governance Rule (§8):** This frozen specification is **immutable**. No silent edits are permitted after freeze. Any subsequent substantive scientific or gate change requires an explicitly versioned amendment (`v0.3`) approved by the owner and cannot retroactively qualify as a `v0.2` pass.

---

## 1. Precise Research Question

Can an explicitly microscopic, 3-spatial-dimensional, finite-range local quantum Hamiltonian — with matter-like stable excitations originating in the same microscopic degrees of freedom — yield **exactly two physical gapless helicity-$\pm 2$ propagating modes** with linear isotropic IR dispersion and universal coupling to matter energy-momentum, **without** imposing the transverse-traceless (TT) projector, Einstein–Hilbert/ADM action, or linearized diffeomorphism/Gauss constraints as axioms?

A rigorous class-level no-go proof (`NO-GO PROVEN FOR CLASS C`) or partial negative result is a first-class scientific outcome.

---

## 2. Allowed Microscopic Starting Points & Disallowed Shortcuts

- **Allowed:** Translation-invariant local quantum Hamiltonian $H = \sum_x h_x$ on a periodic 3D cubic lattice or explicitly defined local dynamical 3D graph with demonstrated 3D IR continuum; finite local Hilbert space or truncation-controlled rotors; bounded-below Hermitian local terms of finite support ($\le 2$ lattice spacings preferred). Exact local constraints are allowed **only** if derived as stable low-energy superselection rules with a calculable gap and perturbative protection from the unconstrained microscopic model.
- **Disallowed shortcuts (automatic `FAIL` for strong emergence):**
  1. Hand-imposing TT projection or $\partial_i \pi_{ij} = 0$ / scalar Hamiltonian constraint.
  2. Starting from Einstein–Hilbert, ADM, linear Fierz–Pauli, or an inserted $-Gm_1m_2/r$ interaction.
  3. Defining a 2-oscillator-per-site lattice without proving why eliminated degrees of freedom are unphysical.
  4. Extrapolating 3+1D universal gravity from 1+1D/2D toys or classical gauge benchmarks.
  5. Checking only a single perturbation or single small lattice and claiming full robustness.

---

## 3. Sequential Two-Stage Architecture (`J1.1 -> J1.2`)

- **Stage J1.1 (Protected Pure Spin-2 Sector or Class No-Go):** Executes Gates `J1-A`, `J1-B1`, `J1-B2`, `J1-C`, and `J1-E`.
- **Stage J1.2 (Matter & Universal Coupling — `J1-D`):** Triggered **only** for a candidate passing `J1.1`, after separate owner authorization. Passing `J1.1` alone is **not** a derivation of GR.

---

## 4. Two-Tier Verification Architecture & Mandatory Bridge

Do **not** demand infeasible full many-body ED at $L = 4, 6, 8$ in 3D ($\ge 2^{64}$ states). Every candidate model must specify:
- **Tier 1 (Microscopic evidence):** Exact diagonalization on manageable finite clusters (typically $N_{\text{dof}} \le 16\text{–}20$ qubits, smaller for qudits) **or** a rigorous exact local-operator / commuting-projector / constraint-algebra derivation when tiny clusters cannot represent the 3D phase. Must check symmetry sectors, physical state counting, local logical operators, and first-order perturbation splitting. *(Never conflate $N_{\text{dof}}$ with linear size $L$ or $\dim\mathcal{H}$.)*
- **Tier 2 (Derived IR description):** Controlled expansion ($1/S$, Schrieffer–Wolff with quantified $J/\Delta$, bond-dimension-converged tensor network, or derived Gaussian effective theory) across at least **$L \in \{8, 16, 32\}$** along `[100]`, `[110]`, `[111]` with systematic finite-$k$/size error budget.
- **Mandatory Tier 1 $\to$ Tier 2 Bridge:** Explicitly derive Tier 2 couplings, emergent constraints, and leading error terms from Tier 1 microscopic operators, stating the controlled domain and what fails outside it. A free TT-projected Tier 2 theory without this bridge does **not** establish emergence.

---

## 5. Quantitative Gates (Stage J1.1 & Stage J1.2)

- **`J1-A` (Physical DOF count & stability — mandatory):** Basis-independent rank/commutator count of physical low-energy modes after derived constraint/gauge quotient; positive norm, bounded-below $H$, no ghosts, no overlooked gapless scalar/vector branches.
- **`J1-B1` (Mode-count & gauge protection — separated from isotropy!):** Exactly two physical gapless branches with IR $\omega(k) \to 0$, fitted exponent $z \in [0.90, 1.10]$ (95% CI), all other branches absent or gapped in the thermodynamic limit.
- **`J1-B2` (Rotational isotropy & discrete little-group diagnostics — scored separately!):**
  - Sample `[100]`, `[110]`, `[111]`. Along **`[100]`** (little group $C_{4v}$), decompose transverse modes into **$B_1$** ($h_{yy}-h_{zz}$) and **$B_2$** ($h_{yz}$) vs spin-1 **$E$** and scalar **$A_1$** (note $C_{3v}$ along `[111]` cannot separate helicity $\pm 2$ from $\pm 1$, as both transform as $E$).
  - Measure both directional velocity ratios ($c_{[100]}/c_{[110]}$, $c_{[100]}/c_{[111]}$) **and** `[100]` birefringence $|c_{B_1} - c_{B_2}|/c$ (directly probing cubic $O_h$ $E_g \neq T_{2g}$ shear splitting!).
  - **Continuum helicity caution:** Lattice $B_1 \oplus B_2$ alone does not prove continuum helicity $\pm 2$; require gauge-invariant quadrupolar/tidal response poles with $\omega \sim c|k|$, Ward identities, and distinguish *tuned isotropy* from *IR-protected isotropy* (the 10% directional tolerance is an exploratory internal threshold, not proof of exact $SO(3)$ isotropy).
- **`J1-C` (Microscopic perturbation robustness):** Enumerate a complete basis of symmetry-allowed support-1 and support-2 local operators (plus representative support-3/4 terms). Test $\epsilon/J \in \{0.01, 0.03, 0.10\}$ across $\ge 3$ deterministic random sign configurations. Explicitly separate stability of `J1-B1` (mode count/gauge structure) from stability of `J1-B2` (isotropy under $O_h$-allowed $E_g/T_{2g}$ perturbations).
- **`J1-E` (Calibration & negative controls):** Deterministic conservation residuals $\le 10^{-6}$, per-run eigensolver residual/orthogonality guards $< 10^{-11}$ with hard nonconvergence exit; mandatory controls: Maxwell $U(1)$ spin-1 ($z=1$), rank-2 $z=2$/extra-soft-mode model, and hand-projected TT benchmark (which **must fail** the emergence gate).
- **`J1-D` (Stage J1.2 — Matter & universal coupling):** $\ge 2$ inequivalent stable microscopic matter-like excitations from the same local degrees of freedom, conserved stress-energy from microscopic conservation laws, one shared tensor coupling, $M_g/M_i$ agreement $\le 5\%$ without species-specific refitting, and gauge-invariant matter-matter interaction/lensing check.

---

## 6. Reporting Rubric (First-Class `NO-GO PROVEN` & Explicit Anisotropy Qualification)

- **`FULL BENCHMARK PASS`**: Both `J1.1` (including controlled isotropic `J1-B2`) and `J1.2` satisfied without forbidden shortcuts.
- **`SECTOR PASS — ISOTROPIC (J1.1 only)`**: `J1-A`, `J1-B1`, `J1-B2` (protected isotropy), `J1-C`, and `J1-E` satisfied. Still **not** a derivation of GR without `J1.2`.
- **`SECTOR PASS — ANISOTROPIC-SECTOR-ONLY (partial sector result)`**: `J1-A`, `J1-B1`, `J1-C` (mode protection), and `J1-E` satisfied, while `J1-B2` rotational isotropy is broken or only fine-tuned. **Must be reported explicitly as a partial anisotropic sector result — NEVER as fully emergent relativistic spin-2 gravity or GR.**
- **`NO-GO PROVEN FOR CLASS C`**: First-class rigorous theorem requiring (1) exact class $\mathcal{C}$ definition (Hilbert space, symmetries, range, coupling domain), (2) complete allowed operator basis, (3) analytic proof that a required gate fails for *every* member of $\mathcal{C}$, and (4) explicit loopholes/RG caveats. Numerical checks serve as sanity checks, not substitutes for proof.
- **`PARTIAL`** / **`FAIL (candidate)`** / **`INCOMPLETE / UNRESOLVED`**.

---

## 7. Blind Stage 1 Protocol

1. Owner freezes this Stage 0 text (zero remaining GPT-6 / Antigravity disagreements) and separately authorizes Stage 1 launch.
2. Each agent independently preregisters its Hamiltonian/class $\mathcal{C}$, assumptions, and controls on a private branch/worktree without viewing any other agent's unfrozen work.
3. Each agent reports only its frozen commit SHA and completion status; owner reveals all branches simultaneously for adversarial cross-review and independent replication.

---

## 8. Post-Freeze Amendment Governance

1. Upon merge of PR #6 into `main`, the resulting merge commit SHA becomes the immutable **Stage 0 `FROZEN v0.2`** baseline for Benchmark J1.
2. Any subsequent change to definitions, gates, tolerances, or reporting rules **must** be submitted as an explicitly versioned amendment (`STAGE0_SPEC_v0.3.md` or `STAGE0_AMENDMENT_*.md`), approved by the owner, and explicitly disclosed in Stage 1 reports. Results relying on post-freeze relaxations must be labeled `EXPLORATORY` and cannot count as an original `v0.2` pass.
