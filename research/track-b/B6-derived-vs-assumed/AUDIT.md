# B6 — Derived-vs-assumed interactions audit: M-FLS solitons, effective-metric (C1) and rotation (C2) extensions

**Track:** B · **Task:** B6 · **Author:** Claude (research author, fresh session) · **Date:** 2026-11-29
**Nature of this document:** a static, line-cited *role and statement-type classification* of reported interaction claims (neutrality standard §2.1). It introduces **no physical axioms**. It makes no scientific judgement beyond role and statement-type labels, apart from arithmetic on numbers the code prints, which is labelled as such. It edits no historical report, simulation source or standards document.

**Sources (read-only; SHA-256 in [`NUMERICAL_CHECKS.md`](NUMERICAL_CHECKS.md) §1):**

| Short name | Path |
|---|---|
| `AB` | `docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md` |
| `C1` | `docs/Faza_C1_Efektivna_Metrika_i_Svetlost.md` |
| `C2` | `docs/Faza_C2_Rotacija_i_Gravitomagnetizam.md` |
| `rad` | `sim/e7_radial.cpp` |
| `tb` | `sim/e7_two_body.cpp` |
| `c1` | `sim/c1_light_metric.cpp` |
| `c2` | `sim/c2_rotation_fd.cpp` |
| `NS` | `docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md` (§2.1 roles, §4.1–4.2 register) |

Line references have the form `name:line` or `name:a–b` and refer to the files in this snapshot. All four programs were compiled and run unmodified. Every reported number used below was reproduced exactly (see [`NUMERICAL_CHECKS.md`](NUMERICAL_CHECKS.md)).

---

## 0. Question, success and failure conditions (written before the work)

**Question.** Take each interaction reported in `AB`, `C1` and `C2`, whether between two localized excitations or between an excitation and a probe (test particle, light, gyroscope). Does it follow from the model's stated field equations? Or does it rest on an imposed sector, a hand-set or matched coupling, or an analytic formula placed in the code instead of computed from the dynamics?

**Success (audit-level) conditions.**
- (S1) One inventory row per required claim. Each row has report lines, code lines (or "no code path found"), a §2.1 role with premises, and a statement type.
- (S2) An explicit answer to the coupling-constant question, with code lines.
- (S3) An explicit list of numbers produced by inserted analytic expressions, with whether the distinction matters.
- (S4) A comparison with `NS` §4.1–4.2.
- (S5) Every conclusion scoped per N3.

**Failure conditions.** Any of the following counts as failure:
- a row without line references;
- a DERIVED row without premises;
- a role taken from prose when the code contradicts it, without a flag;
- any generalization beyond the M-FLS model class and its stated tensor-sector extension;
- an unverifiable reference;
- an unreported failed run.

**Falsifiable sub-questions fixed in advance.**
- (Q1) Is the tensor-sector coupling ($G_{\rm eff}$, $K_h$, the $G_{\rm eff}=1/(4\pi)$ convention, the `eps` rescaling) fixed by the scalar-sector equations? Possible outcomes: *fixed / hand-set or matched / UNKNOWN*.
- (Q2) Which reported interaction numbers come from inserted analytic expressions? Possible outcomes: *a list / none (with line evidence)*.

---

## 1. Premise sets used in the role column

The role column refers to these premise sets by label. Each label is spelled out here and in `CLAIMS_TABLE.csv`.

**Scalar M-FLS premises (P).** Source: `AB:49–57`, the "Uvedena premisa" rows.
- **P1** Flat $\mathbb R^{1,3}$ background with Lorentz-invariant Lagrangian (`AB:51`).
- **P2** Two fields: real $\sigma$ and complex $\psi$ with global $U(1)$ (`AB:52`). Lagrangian at `AB:70–76`, field equations at `AB:96–101`.
- **P3** Massless modulus $V(\sigma)\equiv0$, with $\sigma(\infty)=1$ (`AB:53`).
- **P4** Spin-0, positive-kinetic $\sigma$ (`AB:54`).
- **P5** Scale-invariant coupling $-k_0^2\sigma^2|\psi|^2$ with no bare mass, $\alpha_b=0$ (`AB:55`).
- **P6** Stationary spherically symmetric ansatz $\psi=f(r)e^{-i\omega t}$ for single solitons (`AB:125`).
- **P7** Adiabatic point-particle limit $S_{\rm eff}=-\int M_0c_s^2\sigma\sqrt{1-v^2/c_s^2}\,dt$ for slow solitons in slowly varying $\sigma$ (`AB:174–178`). This is a modelling step, not solved from the PDE.

**Tensor-sector extension premises (T).** Source: `C1:39–40`, `C1:126–133`, `C2:39–43`, `C2:92`.
- **T1** A symmetric $h_{\mu\nu}$ on the flat background: linear Fierz–Pauli, harmonic gauge, $\square\bar h_{\mu\nu}=-T_{\mu\nu}/K_h$ (`C1:39`, `C1:126–133`). Postulated, as `C1:39` states explicitly.
- **T2** $h_{\mu\nu}$ couples to the **full** M-FLS $T_{\mu\nu}$, including the $\sigma$-field stress (`C1:39`; code `c1:277–284`, `c2:202`).
- **T3** Coupling strength $K_h\equiv c_s^4/(16\pi G_{\rm eff})$ (`C1:126`). In code, $G_{\rm eff}=1/(4\pi)$ (`c2:225`). See §3.
- **T4** Probes follow the metric $\eta+h$:
  - light obeys a minimally coupled wave equation in a *prescribed* metric (`c1:336–375`);
  - test particles use the slow-motion Lagrangian $L=\tfrac12mv^2-m\Phi+m\mathbf A_g\cdot\mathbf v$ (`C2:92`; `c2:468–469`);
  - gyroscopes use $\boldsymbol\Omega_{\rm LT}=-\tfrac12\mathbf B_g$ (`C2:98`; `c2:531`).
  These laws are taken over from linearized GR, not derived from M-FLS probe dynamics.
- **T5** Vortex ansatz $\psi=f(\rho,z)e^{i(m_\varphi\varphi-\omega t)}$ with an axisymmetric quarter-plane reduction (`C2:39`, `C2:111`; `c2:17–30`).

**Computational choices (K).**
- **K1** Robin outer boundary conditions that presuppose the far-field form: monopole $1/R$ for $\sigma$ (`tb:286–297`, `tb:546–560`, `c2:90–100`), Yukawa $1/R+m_\sigma$ (`tb:288`), dipole $\rho/r^3$ for $A_\varphi$ (`c2:278–294`).
- **K2** Finite boxes and grids. Two-body runs: `tb:724`, `tb:775–778`, `tb:810–819`. C2: `c2:322`. C1 light runs: `c1:560`.
- **K3** Analytic $1/r$ exterior tails in radial integrals: `rad:298–301`, `tb:163`, `c1:155`, `c1:255`, `c1:289–293`.
- **K4** Estimators:
  - fixed-$Q$ Legendre subtraction (`tb:736–739`);
  - energy-weighted core centre of mass for $r<11$ (`tb:586–587`);
  - quadratic fit for $t\ge2$ (`tb:632–651`);
  - wave-packet energy centroid and momentum (`c1:439–458`);
  - flat-space calibration (`c1:562–563`, `c1:576`).

---

## 2. Inventory of reported interaction claims

The "Inserted?" column points to §4 entries (I-n). **Bold flags** mark rows where the derived-vs-inserted distinction changes how the reported number should be read.

### 2.1 Soliton report (`AB`, `rad`, `tb`)

| ID | Reported claim | Report lines | Code that produces the number | Role (§2.1) and premises | Statement type | Inserted? / flag |
|---|---|---|---|---|---|---|
| AB-01 | Long-range attraction $E_{\rm int}=-G_{\rm eff}M_AM_B/R$. Fit $\lvert E_{\rm int}\rvert=50.20R^{-0.9942}$ for $R\in[24,44]$. Unequal masses at $R=36$: ratio 1.0040 | `AB:39`, `AB:155–165`, `AB:220–233` | Analytic: `AB:155–165`. Numeric: `tb:310–415`. ψ is the superposition of two rescaled 1D profiles (`tb:328–355`); only σ is relaxed (elliptic SOR, `tb:357`, `tb:254–300`). $E_{\rm tot}$ uses the Green identity for the σ energy (`tb:375`). Estimator `tb:736–738`; fit `tb:748–763`; unequal-mass check `tb:765–770` | **DERIVED** (premises P1–P5, plus the trial ψ ansatz, which is IMPOSED). **COMPUTATIONAL** (K1 monopole Robin BC, K2 box, K4 fixed-Q subtraction) | DERIVATION (analytic, P1–P5, $R\gg R_{\rm core}$) + NUMERICAL_OBSERVATION (`tb` run) | I-2, I-3, I-17. Not a solved two-body stationary state: it is the energy functional on a trial ψ with σ relaxed. The $E_{\rm int}$ number itself needs no exterior tail term (Green identity) |
| AB-02 | Force law $1/R^2$ from the stress tensor. $\lvert F_z\rvert=47.75R^{-1.9773}$; $F_z/F_N=1.0030$ at $R=30$; box/resolution convergence (TEST 3B) | `AB:220–232`, `AB:235–239`, `AB:301` | Midplane integral of $T_{zz}$ on the grid (`tb:381–401`), **plus the analytic exterior tail** `tb:403–408` added to every reported $F_z$. TEST 3B: `tb:773–788` | **DERIVED** on-grid part (P1–P5 + trial ψ). **COMPUTATIONAL** analytic truncation correction for $\rho>L_r$, derived from the model's exterior solution under the premise that exterior σ is the exact superposition of two monopoles $1-C_A/r_A-C_B/r_B$ with 1D $C$ values. **COMPUTATIONAL** (K1, K2) | NUMERICAL_OBSERVATION + DERIVATION (exterior term) | I-1 (revised in r1). The tail is 2.7–19.7% of the reported $F_z$. **Control:** an exact $1/R^2$ monopole-pair force truncated at the same $L_r=63.75$ fits $R^{-2.2548}$ on-grid. The observed on-grid part fits $R^{-2.2246}$ and matches that baseline to 1.0076/1.0033/1.0107 at $R=24/30/36$ (1.0259 at $R=44$). In TEST 3B the observed/baseline ratio is 1.0332→1.0108→1.0033. So the on-grid data support $1/R^2$ inside the box, and the tail is a correct truncation correction. **Remaining caveat:** the reported $F_z$, like the Robin BCs (K1), assumes the monopole exterior beyond the box. *(r0 called the on-grid $R^{-2.225}$ a flag against $1/R^2$. That reading compared against the wrong baseline and is withdrawn.)* |
| AB-03 | Emergent $G_{\rm eff}=c_s^4/(4\pi K_\sigma)$. $K_\sigma=c^4/(4\pi G)\approx9.63\times10^{42}$ N matched to the measured $G$ | `AB:40`, `AB:57`, `AB:150`, `AB:155–171` | No code computes $G_{\rm eff}$ separately. In code units ($K_\sigma=c_s=k_0=1$) it appears as the factor $E/(4\pi)$ in comparators (`tb:664`, `tb:741–742`, `tb:760`) and in $C=E/4\pi$ checks (`rad:451`) | Functional form: **DERIVED** (P1–P6, Gauss law `AB:138–145`, virial identities `AB:134–137`). Numerical value in SI: **IMPOSED** (calibration by choosing $K_\sigma$; `AB:167–171`) | DERIVATION + MODEL_ASSUMPTION (calibration) | No inserted formula in the derivation. The SI value is matched, not predicted |
| AB-04 | Phase independence at large $R$. $\Delta\theta=0$ and $\pi$ agree to 5 significant figures for $R\ge36$ | `AB:39`, `AB:234` | `tb:733–734` ($\Delta\theta$ enters only through the ψ superposition, `tb:328–348`); output columns `tb:744–745` | **DERIVED** (structure): σ is sourced by $\lvert\psi\rvert^2$ (P2, `AB:96`). When the two ψ supports do not overlap, $\lvert\psi\rvert^2$ does not depend on $\Delta\theta$. The numerical value is a COMPUTATIONAL confirmation of that | DERIVATION (premises: P2; exponential ψ tails `AB:139`) + NUMERICAL_OBSERVATION | I-17. In TEST 4 the dynamical phase spread is larger: aRel/1PN is 0.9981 ($\Delta\theta=0$) vs 0.9837 ($\pi$), a 1.4% spread (`AB:247–249`), against a 0.1% resolution spread. Source not identified in the cited source (OQ-2) |
| AB-05 | Short-range phase-dependent correction at $R\le16$ (e.g. $-5.19$ vs $-3.52$ at $R=12$) | `AB:222–223`, `AB:234` | Same as AB-04, at $R=12,16$ (`tb:729`) | **IMPOSED** trial configuration: an unrelaxed linear superposition of ψ (`tb:345–348`) with σ relaxed. **DERIVED** only in the sense of evaluating the model functional on that trial state | NUMERICAL_OBSERVATION (of the trial-state energy) | **Flag (I-17):** the magnitude of the overlap correction depends on the ansatz. ψ is not re-solved for the overlapping pair. The sign/phase structure is a generic overlap effect |
| AB-06 | Matter–antimatter symmetry: $+Q/-Q$ attracts like $+Q/+Q$ (0.1% static; TEST 4 aRel/1PN 0.9902) | `AB:39`, `AB:220–228`, `AB:234`, `AB:250` | Static: `tb:735` with `signB=-1` (`tb:347–348`). **The anti-Q column uses a different estimator**: no fixed-Q subtraction (`tb:740` vs `tb:738`). Dynamic: `tb:812` | **DERIVED** (structure): the σ source $\lvert\psi\rvert^2$ and the Lagrangian are invariant under $\psi\to\psi^*$ (P2). **COMPUTATIONAL** (K4) | DERIVATION + NUMERICAL_OBSERVATION | The 0.1% static ±Q offset (e.g. −2.13513 vs −2.13253 at $R=24$) is unattributed. It could be the estimator difference rather than physics (OQ-6) |
| AB-07 | Massive-mediator (Yukawa) control: $E_{\rm int}(44)=-0.0029$ vs $-1.1673$ | `AB:53`, `AB:260` | `tb:790–802`. Massive σ in SOR (`tb:278–279`). Yukawa Robin BC (`tb:288`). **ψ profiles are those of the massless model** (S1 from `tb:715`). No adiabatic rescaling and no fixed-Q subtraction (`tb:797–798`) | **IMPOSED** variant Lagrangian ($m_\sigma=0.15$). **DERIVED** σ response for a **non-self-consistent** ψ. **COMPUTATIONAL** (K1 Yukawa-form BC) | NUMERICAL_OBSERVATION | I-3, I-16. The output also shows $E_{\rm int}>0$ (repulsive) at $R=12,16$ (+1.856, +0.086), which `AB` does not report. Qualitative suppression is robust. The control is not a solved massive-model soliton pair |
| AB-08 | Single-field Q-ball control: exponential decay; sign flip to repulsion at $\Delta\theta=\pi$ ($-9.32\to-0.0014$; $+4.02$ at $R=6$) | `AB:25–27`, `AB:261` | `tb:170–239` (radial Q-ball with **potential $U=f^2-f^4+f^6/3$ hard-coded** at `tb:172`, `tb:231`, `tb:449`). Pair energy from $\Omega=E-\omega Q$ on an **unrelaxed superposition** (`tb:423–454`) | **IMPOSED** control model; its potential is specified only in code, not in `AB`. Then the model functional is evaluated on a trial superposition (no relaxation, no dynamics) | NUMERICAL_OBSERVATION | I-17. Phase sign structure is generic for overlapping tails. Magnitudes depend on the ansatz |
| AB-09 | TEST 4 free fall from rest at $R_0=28$ in the full hyperbolic PDE. aRel/Newton = 1.0824; aRel/1PN = 0.9981 ($h=0.25$), 0.9972 ($h=0.16$) | `AB:241–255`, `AB:301` | Evolution of the stated PDEs (`tb:528–544`, exactly `AB:243`). Velocity–Verlet (`tb:602–621`). Initial data: ψ superposition with **adiabatic rescaling $s_{\rm bg}=1-C_{\rm other}/R_0$** (`tb:489–514`), then σ relaxed (`tb:516`). Tracking: K4 (`tb:563–592`, `tb:632–657`). Comparators: Newton and "1PN" ODEs with $g=E/4\pi$ (`tb:659–695`) | **DERIVED** dynamics (P1–P5; no gravitational equation inserted into the evolution, as confirmed at `tb:528–544`). **IMPOSED** initial-data construction (I-2). **COMPUTATIONAL** (K1, K2, K4) | NUMERICAL_OBSERVATION (`tb` run) | I-2, I-15. The comparator ODEs do not drive the PDE. How sensitive the result is to the adiabatic initial data is not reported (OQ-3). Measured accelerations come from an energy-weighted CoM fit, which is an estimator choice |
| AB-10 | 1PN Nordström-type signature: $\mathbf a=-c_s^2\nabla\ln\sigma$, i.e. $+r_g/R$ vs GR $-4r_g/R$. Conformal metric $\sigma^2\eta$ gives $\gamma=-1$, zero light bending, and $-\tfrac16$ perihelion | `AB:174–190`, `AB:254–255`, `AB:275–276`, `AB:288–289` | Analytic: `AB:174–190`. Numerical check only via TEST 4 against the "1PN" ODE (`tb:677–693`). The perihelion $-\tfrac16$ comes from `c1:487–490` with the prescribed $F=G=(1-x)^2$ (see C1-09) | **DERIVED** (premises P1, P5, **P7**). P7 (adiabatic point-particle action) is a modelling step. The PDE test compares with its consequence at 0.3–1.6% | DERIVATION (P1, P5, P7) + NUMERICAL_OBSERVATION (TEST 4) | γ and perihelion use a prescribed metric (I-6). The conformal metric $\sigma^2\eta$ felt by probes follows from P7 for soliton probes. For light, the coupling to $\sigma$ is a premise (`AB:275` itself says EM does not couple at all) |
| AB-11 | $M_g=M_i$ at rest: $4\pi\tilde C_\sigma/\tilde E=1.000000$ across the family | `AB:40`, `AB:55`, `AB:138–151`, `AB:213` | `rad:196–312`: C from $r^2\sigma'$ at $r_{\rm end}$ (`rad:259–260`). E from trapezoid integrals **plus the analytic exterior tail** $2\pi C^2/R$ (`rad:301`). Ratio at `rad:451` | **DERIVED** (P1–P6; virial identities). The numerical check uses the K3 analytic exterior tail, which is exact for the model's σ equation when ψ≈0 (enforced at $f<10^{-11}f_0$, `rad:250`) | DERIVATION + NUMERICAL_OBSERVATION | I-4. "$M_g$" here is the **active scalar charge** $4\pi K_\sigma C_\sigma$. Passive universality of free fall is tested only dynamically (AB-12) |
| AB-12 | Unequal-mass free fall: $\lvert a_B/a_A\rvert=1.8248$ vs 1PN 1.8283 (0.19%) | `AB:251`, `AB:255` | `tb:813–818`; comparator `tb:659–695` | **DERIVED** dynamics (as AB-09), with comparator P7 | NUMERICAL_OBSERVATION | Individual ratios $a_A/a_A^{1PN}=1.0111$ and $a_B/a_B^{1PN}=1.0092$. So dynamical universality is shown at the ~0.2% level at this resolution. The "1.000000" in `AB:40` refers to the static identity (AB-11) |
| AB-13 | EP violation if a bare mass is added: $\alpha_b=0.01$ gives $M_g/M_i=0.9566\ldots0.9873$ and $\eta=3.15\times10^{-2}$ | `AB:55`, `AB:214`, `AB:262` | **Analytic mapping formula** `rad:456–471`, evaluated on the $\alpha_b=0$ family. The modified ($\alpha_b\neq0$) equations are **not solved** | **DERIVED** (exact rescaling map, premises P1–P4 + modified mass term). The numbers are formula evaluations | DERIVATION (implemented as a formula). *DERIVATION as stated in source (derivation sketch in the code comment `rad:456–463`); steps not independently re-derived in B6* (review F3) | I-8. Correct only if the mapping is correct. There is no independent numerical solve of the $\alpha_b$ model in `rad` |
| AB-14 | Scalar frame-dragging $\Omega_{\rm FD}=0$ | `AB:277`, `AB:291` | No `AB` code path. Confirmed structurally in C2 (`c2:346–358`) | **DERIVED** (structure): the static σ equation is sourced by $\lvert\psi\rvert^2$ only (P2) | DERIVATION | — |

### 2.2 Effective-metric / light report (`C1`, `c1`)

| ID | Reported claim | Report lines | Code that produces the number | Role (§2.1) and premises | Statement type | Inserted? / flag |
|---|---|---|---|---|---|---|
| C1-01 | "Theorem C1": no Lorentz-invariant scalar metric on a flat background gives $\gamma_{\rm PPN}=+1$ | `C1:28`, `C1:37`, `C1:73–88` | No code path; analytic | **DERIVED** under its stated premises: one real scalar; metric built only from $\eta_{\mu\nu}$, $\sigma$ and $\partial\sigma\partial\sigma$ (`C1:78`); Newtonian limit; $O(r_g/r)$ | DERIVATION (premises as stated). *DERIVATION as stated in source; steps not independently re-derived in B6* (review F3) | N3: holds for that metric ansatz only. The prose at `C1:28` ("nijedan … skalarni model") is broader than the premises at `C1:75–78` |
| C1-02 | Optical-scalar EP violation $M_g/M_i=1+4I_{\nabla f}/E$; $\eta=0.2603$ | `C1:28`, `C1:38`, `C1:90–122`, `C1:156–168` | Radial ODE for the **optical-scalar variant Lagrangian** (`c1:47–63`, `c1:92–167`). C from the tail (`c1:135`, `c1:140`); E with the analytic tail (`c1:155`). Numerical vs "theorem" ratio at `c1:157–158`; η at `c1:164` | **IMPOSED** variant model (`C1:95–99`, diagonal metric in a preferred frame). Within it, the ratio is **DERIVED** (identity) and the numbers are COMPUTATIONAL | DERIVATION + NUMERICAL_OBSERVATION | I-4. "$M_g$" is the active scalar charge. η compares active-charge/energy ratios. No free fall is simulated in the optical model |
| C1-03 | Laue integral $\int T_{ii}/E\sim10^{-8}$–$10^{-10}$ for M-FLS solitons | `C1:135–137`, `C1:170–179` | `c1:260–308`. $T_{ii}$ is a **hand-derived closed form** (`c1:281–284`; it checks against $T_{ij}=2\partial_i\psi^*\partial_j\psi+\partial_i\sigma\partial_j\sigma+\delta_{ij}\mathcal L$). **Analytic exterior tail** $-2\pi C^2/R$ at `c1:289–293` | **DERIVED** (P1–P6; static, localized, $\partial_iT^{ij}=0$. Equivalent to the Derrick virial identity, comment `c1:273`). **COMPUTATIONAL** (K3) | DERIVATION + NUMERICAL_OBSERVATION | I-4. **The $10^{-8}$ level depends on the analytic tail.** That tail is the exact exterior σ solution of the model, so it is derivable, not an assumption about the result. Independent of $G$ |
| C1-04 | Spin-2: $M_g/M_i=1.000000$ and $\gamma_{\rm PPN}=h_{rr}/h_{00}=+1.000000$ | `C1:29`, `C1:126–147`, `C1:172–179` | `c1:295–303`: $h$ is **not solved**. Monopole coefficients come from analytic far-field algebra on $\int T_{00}$ and $\int T_{ii}$ "with $4G=1$" (`c1:295`). By construction $M_g/M_i=1+\int T_{ii}/\int T_{00}$ and $\gamma=(\int T_{00}-\tfrac13\int T_{ii})/(\int T_{00}+\int T_{ii})$ | **IMPOSED** sector (T1, T2). Given T1–T2, **DERIVED** (Laue identity). $G$ cancels | DERIVATION (T1, T2 + C1-03) | I-7. Both numbers restate C1-03; they carry no information beyond the Laue integral. Coupling strength is irrelevant here |
| C1-05 | Light bending: wave-packet PDE gives $\Delta\theta/\Delta\theta_{\rm GR}$ of 0.000 (scalar), 1.108–1.057 (optical), 1.094–1.051 (spin-2) | `C1:181–200` | `c1:327–469`. **Metrics are prescribed analytically**: $\phi=r_g/\sqrt{r^2+r_{\rm core}^2}$, $r_{\rm core}=2$ (`c1:350–357`). Mode 0: $s=1-\phi$. Mode 2: $g_{00}=-(1-2\phi)$, $g_{ij}=(1+2\phi)\delta_{ij}$ (`c1:359–369`). **$r_g=0.18$ hand-set** (`c1:559`). Comparator `c1:463–464` | **IMPOSED** metrics (T4 for light; the form of mode 2 is taken from C1-04). **COMPUTATIONAL** wave propagation (K2, K4). Not computed from any soliton or from a solved $h_{\mu\nu}$ | NUMERICAL_OBSERVATION (geometric/wave optics of a prescribed metric) | **I-5: every light-bending number comes from a prescribed metric.** It tests wave propagation in a given metric, not that the model produces that metric. For comparison, $r_g=0.18$ is about 11× smaller than S1's $C=2.018$. The residual 5–9% is attributed to "2PN" at `C1:200`, but $r_g/b\le0.013$ (OQ-7) |
| C1-06 | Shapiro delay $\Delta t/\Delta t_{\rm GR}$ = 0.001–0.002 / 1.073–1.029 / 1.067–1.026 | `C1:185–200` | Same as C1-05. Delay = centroid lag (`c1:468`) **minus a flat-space calibration offset of 0.9252** (measured at one $b=18$; `c1:562–563`, `c1:576`). The offset is comparable to the signal (0.59–1.0) | **IMPOSED** metric; **COMPUTATIONAL** (K4 calibration) | NUMERICAL_OBSERVATION | I-5. **Flag:** the delay is the difference of two numbers of similar size. Calibration sensitivity is not reported |
| C1-07 | Perihelion, linear spin-2 (no self-coupling): $+1.3366\,\Delta\phi_{\rm GR}$ (analytic $\tfrac43$) | `C1:29`, `C1:39`, `C1:210`, `C1:222–223` | `c1:482–548`: orbit quadrature in the **prescribed** $F=1-2x$, $G=1+2x$ (`c1:496–499`), with **$r_g=1$** (`c1:611`) | **IMPOSED** metric (T1 + T4: test bodies follow geodesics of $\eta+h$ with $h$ exactly linear). **COMPUTATIONAL** quadrature. PPN formula `C1:68–71` is **INHERITED** | NUMERICAL_OBSERVATION (of the prescribed metric) + CONDITIONAL_CONSTRUCTION | I-6. No soliton orbit and no tensor-field solve. The $\tfrac43$ depends on the convention that probes see $\eta+h$ with no $O(h^2)$ terms. That convention is IMPOSED |
| C1-08 | Perihelion, nonlinear spin-2 / GR: $+1.0017$, "passes" | `C1:29`, `C1:40`, `C1:212`, `C1:223` | `c1:505–513`: the **exact Schwarzschild isotropic metric** is inserted. No nonlinear tensor-sector field equation exists in any of the four codes | **INHERITED** (GR) | NUMERICAL_OBSERVATION of the GR metric + ESTABLISHED (Deser 1970, see REFERENCES) | **I-6: the "nonlinear spin-2" result is GR's metric inserted, not a model computation.** That $\beta=1$ follows from consistent self-coupling is literature (Deser 1970), not shown within M-FLS |
| C1-09 | Perihelion of the other candidates: M-FLS $-\tfrac16$, linear optical $+\tfrac76$, exponential optical $+1$ | `C1:208–211`, `AB:276` | `c1:486–503` (prescribed $F$, $G$); `c1:611` | M-FLS row: exterior form $\sigma=1-r_g/r$ is **DERIVED** (Gauss law), and the probe metric $\sigma^2\eta$ follows from P7. Optical rows: **IMPOSED** variants | NUMERICAL_OBSERVATION + DERIVATION (PPN, INHERITED) | I-6 |
| C1-10 | Tensor coupling $K_h=c_s^4/(16\pi G_{\rm eff})$ | `C1:39`, `C1:126–133`, `C1:233` | Used numerically only as "$4G=1$" (cancels) in `c1:295–303`, and as hand-set $r_g$ in `c1:559` and `c1:611` | **IMPOSED** (definition/matching; see §3) | MODEL_ASSUMPTION | §3 |
| C1-11 | Exact $\beta_{\rm PPN}=1$ needs self-coupling (Deser 1970; Feynman) | `C1:29`, `C1:40`, `C1:223` | No code path found | **INHERITED** (literature) | ESTABLISHED (Deser 1970, verified in-session; Feynman not cited exactly, so not used) | — |

### 2.3 Rotation / gravitomagnetism report (`C2`, `c2`)

| ID | Reported claim | Report lines | Code that produces the number | Role (§2.1) and premises | Statement type | Inserted? / flag |
|---|---|---|---|---|---|---|
| C2-01 | Spinning toroidal solitons with $J_z=m_\varphi Q=\pm90.000$; EP $4\pi C/E=0.99941$; Laue $7.8\times10^{-4}$ for the rotating soliton | `C2:10`, `C2:22`, `C2:40`, `C2:59–67`, `C2:113–121` | Constrained fixed-$Q$ relaxation for f with SOR for σ (`c2:42–171`). $E$ via the Green identity (`c2:199`); $C$ via Gauss (`c2:200`); $\int T_{ii}$ via identity (`c2:216`). **$J$ is set by the formula `J = m_phi * Q`** (`c2:213`), not integrated | **IMPOSED** ansatz (T5). **DERIVED** profile (P1–P5 + T5). $J=m_\varphi Q$ is an analytic identity (DERIVED) | NUMERICAL_OBSERVATION (profile, $E$, $C$) + DERIVATION ($J$) | I-9. **The "$J_z=+90.000$" table entry is formula output, not independent numerical evidence** |
| C2-02 | $\sigma_{\rm odd}\equiv0$: max = $0.000\times10^0$ | `C2:24`, `C2:41`, `C2:127` | The solver depends on $m_\varphi$ only through $m_\varphi^2$ (`c2:45`, `c2:121`, `c2:147`), so the $\pm1$ solutions are bitwise identical. Parity check at `c2:346–358` | **DERIVED** (structure: P2, σ sourced by $\lvert\psi\rvert^2=f^2$) | DERIVATION. The numeric zero is a determinism check | The zero is guaranteed by construction. It is not a physics measurement |
| C2-03 | $h_{0\varphi}$ purely odd in $J$ (max $\lvert A_{\rm even}\rvert=0$). Dipole $A_\varphi\propto r^{-2.0009}$; ratios 1.0222→1.0021 | `C2:25`, `C2:42–43`, `C2:74–90`, `C2:128–137` | Vector-Poisson SOR (`c2:231–298`). Source $8m_\varphi\omega f^2/\rho$, i.e. $16\pi G_{\rm eff}=4$ (`c2:266–268`). **Initial guess = analytic dipole** (`c2:237–245`). **Dipole Robin BC** (`c2:278–294`). Comparator $-J/(2\pi r^2)$ at `c2:374` | **IMPOSED** sector (T1–T3; `C2:42` says so). Given T1–T3, the field shape is **DERIVED** from the soliton's $\mathcal P_\varphi$. **COMPUTATIONAL** (K1 dipole BC, K2) | NUMERICAL_OBSERVATION | I-3, I-10. Exact oddness follows from linearity of the source in $m_\varphi$. The ratios are independent of $G$ because the comparator uses the same $G$. Convergence/residual of the SOR is not printed (OQ-4). The solved field differs from the initial guess by 1.3–15% (§4, I-10), so the solve was not stuck at the guess |
| C2-04 | Lense–Thirring: pole $+2GJ/r^3$, equator $-GJ/r^3$, ratio −2; $\lvert\Omega\rvert\propto r^{-2.955}$ | `C2:30`, `C2:98–103`, `C2:130–137` | Finite differences of the numerical $A_\varphi$ (`c2:376–391`), using $\Omega=-\tfrac12B$ (`c2:379`, `c2:389`). Comparators `c2:380`, `c2:390` | Field: as C2-03. Precession law: **INHERITED** (linearized-GR gyroscope law, T4) | NUMERICAL_OBSERVATION + MODEL_ASSUMPTION (probe law) | I-13 |
| C2-05 | A stationary particle has **zero tangential acceleration** ("no viscous drag") | `C2:28`, `C2:143` | **`a_tangential` is printed as the literal `0.0`** (`c2:448–449`); it is not computed. $a_{\rm rad}$ is computed (`c2:446`) | **INHERITED** force law (T4: $\mathbf v\times\mathbf B$ vanishes for $v=0$) + axisymmetry (T5). The zero is true by construction | DERIVATION (trivial, from T4 + T5) | **I-12: the reported "0.000000" is a hard-coded constant, not an output of the dynamics** |
| C2-06 | Radial infall: prograde deflection $\dot\varphi=+2.715\times10^{-5}$ (ratio 1.0396); antisymmetric in $J$; $\Delta E/E=4.4\times10^{-11}$, $\Delta p_\varphi=7.9\times10^{-8}$ | `C2:29`, `C2:96–97`, `C2:144–147`, `C2:172` | RK4 of the **inserted force law** $\mathbf a=-\nabla\Phi+\mathbf v\times\mathbf B_g$ (`c2:463–482`). $\Phi=\epsilon(\sigma-1)$ from the **scalar** field and $A=\epsilon A_\varphi$ from the tensor field (`c2:427–433`); $\epsilon=10^{-2}$ hand-set (`c2:418`). Comparator `c2:485` | **INHERITED** probe law (T4). **IMPOSED** $\epsilon$ (T3). Fields as C2-03, plus σ from P1–P5. **COMPUTATIONAL** (RK4, `dt=0.05`) | NUMERICAL_OBSERVATION | I-13, I-14. Energy conservation is a property of the inserted law ($\mathbf v\cdot(\mathbf v\times\mathbf B)=0$), checked numerically for the integrator. $\dot\varphi$ at given $r$ depends only on $A$ (canonical $p_\varphi$), so the ratio is independent of $\epsilon$ and $G$ |
| C2-07 | Mashhoon clock effect $T_+-T_-=17.165$ vs $4\pi J/E=17.441$ (ratio 0.9842) | `C2:104–105`, `C2:148–149`, `C2:173` | Circular-orbit force balance **formula** (`c2:496–508`) evaluated on the numerical $\Phi$, $B_z$. Comparator `c2:511` | **INHERITED** formula and probe law (T4). **Depends on $G_A=G_\Phi$**: $\Phi$ comes from scalar σ, $A$ from tensor $h_{0\varphi}$, both scaled by the same $\epsilon$ (T3) | NUMERICAL_OBSERVATION + CONDITIONAL_CONSTRUCTION | I-13, I-14. **Flag (§3):** the claimed "independent of $G_{\rm eff}$" (`C2:105`) holds only under the convention that the tensor coupling equals the scalar-derived one |
| C2-08 | GP-B polar average $+2.0060\times10^{-6}$ (ratio 0.9846); physical $\approx39.2$ mas/yr vs measured $37.2\pm7.2$ | `C2:30`, `C2:150–151`, `C2:157`, `C2:170` | Quadrature of $-\tfrac12B_z$ over a polar orbit on the numerical field (`c2:517–537`). The physical value in `C2:157` comes from the GR formula with the measured $G$; no code path | Ratio: NUMERICAL_OBSERVATION (T1–T5). Physical number: **INHERITED** formula + **IMPOSED** $G_h=G_{\rm Newton}$ | NUMERICAL_OBSERVATION + CONDITIONAL_CONSTRUCTION | I-13. **Flag:** agreement with GP-B follows from inheriting the linearized-GR structure and matching $G_h$ by hand |
| C2-09 | Coupling conventions $G_{\rm eff}=1/(4\pi)$ and weak-field $\epsilon_g=10^{-2}$ | `C2:111`, `C2:141` | `c2:225`, `c2:237`, `c2:268`, `c2:362`, `c2:374`, `c2:380`, `c2:390`, `c2:418–420`, `c2:428`, `c2:432` | **IMPOSED** (convention / hand-set) | MODEL_ASSUMPTION | §3 |
| C2-10 | Transient gravitomagnetic induction $-\partial_t\mathbf A_g=2G\dot J/(c^2r^2)$ when the rotor spins up | `C2:31`, `C2:158` | **No code path found.** $\dot J=0$ everywhere in `c2` | **INHERITED** (linearized-GR GEM), analytic only | CONDITIONAL_CONSTRUCTION | Not computed |

---

## 3. Coupling-constant question (Q1)

**Finding.** In the cited sources, the tensor-sector coupling is **not** fixed by the scalar-sector field equations. It is **set by definition and convention** equal to the scalar-derived value, or replaced by hand-set numbers.

Evidence, layer by layer:

1. **Scalar sector (derived form, matched value).** $G_{\rm eff}=c_s^4/(4\pi K_\sigma)$ is DERIVED from P1–P6 (`AB:150`, `AB:155–165`). In code units $K_\sigma=c_s=k_0=1$, so $G_{\rm eff}^{(\sigma)}=1/(4\pi)$. It enters the code only implicitly, through $C=E/4\pi$ (`tb:664`, `tb:741`). The SI value is matched by choosing $K_\sigma=c^4/(4\pi G)$ (`AB:167–171`). That is a calibration (IMPOSED), not a prediction.
2. **Tensor sector, report level.** `C1` *defines* $K_h\equiv c_s^4/(16\pi G_{\rm eff})$ (`C1:39`, `C1:126`). No tensor-sector kinetic term is derived from the M-FLS Lagrangian (`AB:70–76` contains no $h_{\mu\nu}$). No equation in `AB`, `C1` or `C2` relates $K_h$ to $K_\sigma$. If both $G_{\rm eff}$ symbols mean the same number, $K_h=K_\sigma/4$ follows. That identification is never stated as derived.
3. **Tensor sector, C1 code.** $G$ either **cancels** ("with $4G=1$", `c1:295–303`; all C1-1B outputs are ratios) or is **replaced by a hand-set gravitational radius**: $r_g=0.18$ for light (`c1:559`) and $r_g=1.0$ for orbits (`c1:611`). Neither value is computed from a soliton's energy.
4. **Tensor sector, C2 code.** The source normalization is hard-coded as $16\pi G_{\rm eff}=4$ with $G_{\rm eff}=1/(4\pi)$ (`c2:225`, `c2:266–268`). The same value appears in every comparator (`c2:237`, `c2:362–366`, `c2:374`, `c2:380`, `c2:390`). This is the scalar-sector value carried over by convention.
5. **Weak-field rescaling.** `eps = 1e-2` (`c2:418`) multiplies both $\Phi=\epsilon(\sigma-1)$ (`c2:428`) and $A_g=\epsilon A_\varphi$ (`c2:432`). It is a hand-set reduction of the effective coupling, $G_{\rm scaled}=\epsilon/(4\pi)$ (`c2:418` comment), chosen to make $r_g/r\ll1$. It does not come from the model.
6. **Prose vs code conflict (flag).** `C1:126` says the scalar is *replaced* ("Zamenimo skalar σ"). The code **retains σ**: it binds the soliton in both C1-1B and C2. It contributes to the $T_{\mu\nu}$ that sources $h$ (`c1:278–283`, `c2:202`). In C2-3 it serves as the **gravitoelectric potential** $\Phi$ (`c2:428`). So probes in C2-3 feel a scalar-sector $\Phi$ and a tensor-sector $\mathbf A_g$, tied together only by the convention $G^{(h)}=G^{(\sigma)}=1/(4\pi)$. No cited source computes the combined interaction when σ-exchange and $h$-exchange both act (OQ-1).

**Which results depend on the distinction.**
- *Independent of the coupling* (ratios against comparators built with the same $G$, or $G$ cancels): C1-03, C1-04, C1-05/06/07/08/09 ratios, C2-03, C2-04, C2-06 ($\dot\varphi$ depends only on $A$), C2-08 ratio.
- *Depends on $G^{(h)}=G^{(\sigma)}$*: C2-07, the clock-effect ratio, because $\Phi$ is scalar and $A$ is tensor. Also the claim at `C2:105` that $T_+-T_-$ is "independent of $G_{\rm eff}$".
- *Depends on hand-matching $G^{(h)}=G_{\rm Newton}$*: every physical-unit comparison with observation (`C2:157` GP-B 39.2 mas/yr, the `C1:233` and `C2:169–173` falsification tables).

**N3 conclusion (one sentence).** Within the M-FLS two-field model plus its postulated linear tensor sector, as implemented in `sim/c1_light_metric.cpp` and `sim/c2_rotation_fd.cpp`, the tensor coupling $K_h$ / $G_{\rm eff}^{(h)}$ is set by hand: defined as equal to the scalar-derived value, and in code either cancelled, hard-coded as $1/(4\pi)$ or replaced by hand-set $r_g$ and `eps`. It is not fixed by the scalar-sector field equations. This says nothing about whether some other microscopic model, or the foundational hypothesis, could fix it.

Classification: **IMPOSED (matched/conventional)**. Statement type: MODEL_ASSUMPTION, with evidence by line. Confidence: high, because these are direct code reads.

---

## 4. Numbers produced by inserted analytic expressions (Q2)

"Inserted" means the number, or a part of it, is computed from a closed-form expression written into the code rather than from solving the model's equations. "Matters" means the reading of the reported number changes.

| # | Inserted expression | Lines | Reported numbers affected | Derivable from the model? | Matters? |
|---|---|---|---|---|---|
| I-1 | Exterior stress tail $\tfrac{\pi}{2}[(C_A^2+C_B^2)a/w_0^2-(C_A+C_B)^2/w_0]$ added to $F_z$ (COMPUTATIONAL truncation correction) | `tb:403–408` | All $F_z$ in TEST 3A/3B (`AB:220–239`), fit $R^{-1.9773}$ (`AB:232`) | Yes, if exterior σ is the exact superposition of two monopole tails with the 1D $C$ (leading order). Its $L_r\to0$ limit gives the full-plane monopole force $-4\pi C^2/R^2$, which equals $F_N$ to 0.999995 | **Only as a stated premise; it does not manufacture the $1/R^2$ law.** The tail is 2.7% ($R=12$) to 19.7% ($R=44$) of the reported $F_z$. Without it, the on-grid part is $F_{\rm raw}/F_N=0.628,1.033,0.991,0.940,0.901,0.867,0.819$ (fit $R^{-2.2246}$). The correct baseline is an exact $1/R^2$ monopole force truncated at the same $L_r$. That baseline fits $R^{-2.2548}$ and gives on-grid ratios $F_{\rm raw}/F_{\rm mono,grid}=1.0076,1.0033,1.0107$ at $R=24,30,36$ (1.0259 at 44). In TEST 3B the ratio is 1.0332, 1.0108, 1.0033 for $L_\rho=40,52,64$, so the reported $F/F_N-1$ is the on-grid deviation from the monopole baseline, and it shrinks with the box. Residual dependence: the reported $F_z$ assumes the monopole exterior for $\rho>L_r$, as the K1 Robin BCs do. Command: `python3 -I tail_correction.py` (NUMERICAL_CHECKS §3, CONTROL section; review finding F1) |
| I-2 | Adiabatic background $s_{\rm bg}=1-C_{\rm other}/R$ in ψ initial data; $w_{\rm ad}=(1-C/R)\omega$ in the fixed-Q subtraction | `tb:321–326`, `tb:333–344`, `tb:489–509`, `tb:737` | TEST 3A $E_{\rm int}|_Q$; TEST 4 initial state | Partly. It uses the derived $1/r$ tail and the scale invariance P5 | **UNKNOWN.** Sensitivity is not reported. The comment `tb:2–4` refers to a "v1 diagnostic" without numbers. Since $\Omega=E-\omega Q$ is stationary for exact solitons, the leading $1/R$ term is expected to be insensitive at first order. That is a HYPOTHESIS, not checked here (OQ-3) |
| I-3 | Robin BCs presupposing monopole / Yukawa / dipole decay | `tb:286–297`, `tb:546–560`, `c2:90–100`, `c2:278–294` | All grid-based σ and $A_\varphi$ results | COMPUTATIONAL choice | Partly quantified: box tests in TEST 3B for $E_{\rm int}$ ($1.0086\to1.0021\to1.0000$). No box test in C2 |
| I-4 | Analytic exterior tails $\pm2\pi C^2/R$ in radial integrals | `rad:301`, `tb:163`, `c1:155`, `c1:255`, `c1:291–293` | $4\pi C/E=1.000000$ (`AB:213`); optical-scalar ratios (`C1:160–168`); Laue $10^{-8}$ (`C1:174–179`) | **Yes, exactly.** Beyond $r_{\rm end}$, ψ is below $10^{-11}$–$10^{-12}f_0$ and σ solves Laplace's equation, so $\sigma=s_\infty-C/r$ is the model's exterior solution | Numerically essential (the identities would fail at the percent level without it). Conceptually it is not an assumption about the result. Size not printed by the code (OQ-8) |
| **I-5** | Prescribed metrics $\phi=r_g/\sqrt{r^2+4}$, $r_g=0.18$, modes 0/1/2 | `c1:350–375`, `c1:559` | All light-bending and Shapiro numbers (`C1:183–200`) | Mode 0: exterior form DERIVED, probe coupling IMPOSED. Mode 2: form copied from C1-04; $r_g$ and softening hand-set | **Yes.** No light-bending number is computed from the model's fields |
| **I-6** | Prescribed orbit metrics $F(u)$, $G(u)$, $r_g=1$; metric 5 = Schwarzschild isotropic | `c1:484–514`, `c1:611` | All perihelion numbers (`C1:204–214`, `AB:276`) | Metric 1 (M-FLS exterior): yes, given P7. Metric 3: IMPOSED. Metric 5: INHERITED from GR | **Yes.** In particular, the "nonlinear spin-2 passes" row is GR's metric |
| I-7 | Monopole far-field algebra for $h_{00}$, $h_{rr}$ (no $h$ solve) | `c1:295–303` | $M_g/M_i$ and $\gamma$ in C1-1B (`C1:172–179`) | Yes (exact monopole solution of the Poisson equation, given T1–T2) | No (exact). But it adds no content beyond the Laue integral |
| I-8 | $\alpha_b$ rescaling map $M_g/M_i=1/(1+2\alpha_bI_{f^2}/E)$ | `rad:456–471` | TEST 1B numbers and $\eta=3.15\times10^{-2}$ (`AB:214`, `AB:262`) | Yes, if the map is correct (derivation at `rad:457–464`) | Yes: the $\alpha_b$ model is never solved independently |
| I-9 | `J = m_phi * Q` | `c2:213` | $J_z=\pm90.000$ (`C2:118–119`); every $J$ used downstream | Yes (exact Noether identity, `C2:62–64`) | Only as evidence. The table value is not an independent measurement |
| I-10 | Analytic dipole as the SOR initial guess for $A_\varphi$ | `c2:237–245` | C2-2 ratios | N/A (initial guess) | Probably not. The solved/guess ratio is 1.148, 1.050, 1.020, 1.013 at $r=14.1$, 24.1, 38.1, 46.1 (NUMERICAL_CHECKS §4), so the iteration moved off the guess. Final residual not printed (OQ-4) |
| I-11 | Analytic σ / dipole fallback outside the grid (`interp_field`) | `c2:306–308` | **None.** All probes are at $r\le28$ (`c2:446`, `c2:457`, `c2:501`, `c2:522–528`); the fallback triggers only when $\rho/h-0.5\ge N-2$, i.e. $\rho$ or $\lvert z\rvert\ge59.625$ for $N=240$, $h=0.25$ (`c2:304–306`) | — | No (line evidence: not reached) |
| **I-12** | Literal `0.0` for the tangential acceleration | `c2:448–449` | "$a_{\rm tang}=0.000000$" (`C2:143`) | True by construction (T4 + T5) | **Yes as evidence.** It is not a computed number |
| I-13 | Probe laws: $\mathbf a=-\nabla\Phi+\mathbf v\times\mathbf B_g$; $\Omega=-\tfrac12\mathbf B$; circular-orbit balance | `c2:468–469`, `c2:531`, `c2:496–505`, `c2:379`, `c2:389` | All C2-3 numbers and $\Omega_{\rm LT}$ in C2-2 | INHERITED (linearized GR), not derived from M-FLS probe solitons | Yes. Probe dynamics are not computed from the model's own equations |
| I-14 | $\Phi=\epsilon(\sigma-1)$ (scalar sector as gravitoelectric potential); $\epsilon=10^{-2}$ | `c2:418`, `c2:428`, `c2:432` | C2-3 trajectories, clock effect, $a_{\rm rad}$ | No (convention) | Yes for C2-07 (§3) |
| I-15 | Comparator formulas (Newton/1PN ODEs, dipole/LT formulas, GR finite-path formulas, 1PN ratios) | `tb:659–695`, `tb:741–742`, `c2:374`, `c2:380`, `c2:390`, `c2:485`, `c2:511`, `c2:533`, `c1:463–465`, `c1:608` | Denominators of every "ratio" column | Reference only | They **do not** produce the numerators. The ratio columns measure agreement with an inserted reference, which is the intended use |
| I-16 | Massless-model ψ profiles reused in the massive-σ control | `tb:793`, `tb:797` | TEST 3C(i) (`AB:260`) | No (not a solution of the massive model) | Qualitatively no; quantitatively yes (short-range sign) |
| I-17 | Trial superposition of ψ (unrelaxed) | `tb:328–355`, `tb:423–438` | TEST 3A/3B $E_{\rm int}$, $F_z$; TEST 3C(ii) | Trial state (IMPOSED) | At large $R$, plausibly second-order (HYPOTHESIS). At short range ($R\le16$) the magnitudes depend on the ansatz |

**Answer to Q2.** Analytic expressions are inserted. The numbers where it matters are:
- every light-bending, Shapiro and perihelion number in C1 (I-5, I-6);
- the C2 tangential-acceleration zero (I-12);
- all C2 probe and gyroscope dynamics (I-13, I-14);
- the TEST 1B EP-violation numbers (I-8).

The TEST 3A/3B stress-tensor force (I-1) does contain an inserted analytic term: 2.7–19.7% of each reported $F_z$. *Revised in r1 (review F1):* this term is a truncation correction derived from the model's own exterior monopole solution. The on-grid part matches an exactly truncated $1/R^2$ monopole force to about 1% for $R=24$–36. So the distinction affects only the premise that σ is monopolar beyond the box (shared with the K1 Robin BCs). It does not affect whether the on-grid data show $1/R^2$.

The **energy** interaction $E_{\rm int}(R)$ (AB-01) and the **TEST 4 free fall** (AB-09) have no inserted interaction formula in the dynamics. Their inserted elements are the initial-data and boundary constructions (I-2, I-3, I-17).

---

## 5. Comparison with the neutrality-standard register (`NS` §4.1–4.2)

`docs/standards/**` is **not** edited. The entries below are **proposed** corrections or additions only.

### 5.1 Agreements
- **§4.1 "Physical ontology / model … IMPOSED" and "Background … IMPOSED".** Agree: P1–P5 (`AB:51–55`).
- **§4.1 "scalar (Nordström-type) effective gravity and $G_{\rm eff}$ DERIVED from premises".** Agree for the functional form and the far-field energy interaction (AB-01, AB-03, AB-09, AB-10, AB-11).
- **§4.2 "Gravitomagnetic sector: $h_{0i}$ equation from C1 linear spin-2 — IMPOSED (from C1)".** Agree (`C2:42`; `c2:225–268`).
- **§4.2 "Result type: conditional existence + derived far-field gravitomagnetism given imposed spin-2 sector".** Agree for the *field shape* (C2-03).
- **§4.2 discretization and X0–X5 entries.** Consistent with `c2:17–30`, `c2:322`.

### 5.2 Proposed corrections and additions (for owner or authorized review)
1. **§4.1, Geometric facets.** Proposed addition: "$G_{\rm eff}$: functional form DERIVED; SI value IMPOSED by calibration $K_\sigma=c^4/4\pi G$ (`AB:167–171`)."
2. **§4.1, new row "Two-body interaction (TEST 3A/3B)".** Proposed content: "Energy of a trial superposition of ψ with σ relaxed (`tb:328–357`), DERIVED given that IMPOSED trial state. The stress-tensor force includes a COMPUTATIONAL analytic truncation correction (`tb:403–408`), 3–20% of the reported $F_z$, derived from the exterior monopole solution. The on-grid part agrees with an exactly truncated $1/R^2$ monopole force to about 1% ($R=24$–36). The truncation correction and the COMPUTATIONAL Robin BCs both assume the monopole form beyond the box." *(Revised in r1 after review F1.)*
3. **§4.1, new row "Free fall (TEST 4)".** Proposed content: "DERIVED dynamics of the stated PDE (`tb:528–544`). IMPOSED adiabatic initial data (`tb:489–516`). Dynamical universality at the ~0.2% level (`AB:255`; $a/a_{1PN}=1.0111$ vs $1.0092$). The six-decimal $M_g/M_i$ refers to the static active-charge identity (`rad:451`)."
4. **§4.2, Gravitomagnetic sector.** Proposed addition: "Coupling strength IMPOSED by convention $G_{\rm eff}=1/(4\pi)$, equal to the scalar-sector value (`c2:225`, `c2:268`). Weak-field factor `eps=1e-2` hand-set (`c2:418`)."
5. **§4.2, new row "Probe dynamics".** Proposed content: "Test-particle force law, gyroscope law and circular-orbit balance are INHERITED from linearized GR (`c2:468–469`, `c2:531`, `c2:504–505`). The gravitoelectric potential is taken from the scalar σ (`c2:428`). The tangential-acceleration zero is a hard-coded literal (`c2:449`)."
6. **§4.2, X1 entry "$J_z=m_\varphi Q$ ESTABLISHED within reduction".** Proposed refinement: "$J_z=m_\varphi Q$ is an analytic identity, and the code assigns it by formula (`c2:213`). The numerical evidence is the profile, $E$ and $C$, not $J$."
7. **Proposed new §4.x entry for C1** (`NS` lists C1 as "not yet registered", `NS:§4.7` footer). See §6.2 below.

---

## 6. Model-assumptions registers (`NS` §3 template)

### 6.1 M-FLS two-field model as used for interactions (`AB`, `rad`, `tb`)

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Two continuous fields $(\sigma,\psi)$ on a given flat spacetime; σ read as a "structural modulus" | IMPOSED | `AB:31–34`, `AB:51–52` |
| Mathematical model | $\mathcal L$ (`AB:70–76`); EOM (`AB:96–101`); $m_\sigma=0$, $\alpha_b=0$, spin-0 σ | IMPOSED | `AB:53–55` |
| Discretization | Radial RK4 shooting (`rad:133–313`); axisymmetric cell-centred finite volume + red-black SOR (`tb:241–300`); Velocity–Verlet (`tb:602–621`) | COMPUTATIONAL | `tb:482`, `tb:724`, `tb:775–778` |
| Regulator / cutoff | Grid spacing $h=0.25,0.16$; σ clamp $[0.02,1]$ in initial data (`tb:353`, `tb:513`) | COMPUTATIONAL | — |
| Boundary conditions | Monopole/Yukawa Robin for σ; Dirichlet $\psi=0$ (`tb:546–560`); radial Sommerfeld (`rad:419–422`) | COMPUTATIONAL (presupposes far-field form) | §4 I-3 |
| Other numerical choices | Trial ψ superposition; adiabatic $s_{\rm bg}$; fixed-Q subtraction; CoM radius 11; fit window $t\ge2$; exterior tail terms | IMPOSED (trial state) + COMPUTATIONAL | §4 I-1, I-2, I-4, I-17 |
| Excitation ladder X0–X5 | Unchanged from `NS` §4.1. Two-body states are trial superpositions (no X1 for the pair) | — | `NS` §4.1 |
| Geometric facets | Dimensionality, background, causal structure: IMPOSED. Effective metric for soliton probes ($\sigma^2\eta$): DERIVED given P7 | mixed | `AB:174–190` |
| Result type | Conditional construction (interaction energy of trial states) + finite-time dynamical observation (TEST 4) | — | — |
| Scope sentence (N3) | "The $1/R$ energy interaction, phase/charge independence and free fall hold for the massless-σ, scale-invariant two-field M-FLS model on flat $\mathbb R^{1,3}$, evaluated for adiabatically rescaled superpositions of radial solitons in a finite axisymmetric box with $1/R$ Robin conditions, at $R\in[12,44]$ and $T\le28$." | | |

### 6.2 Proposed register entry: C1 tensor-sector extension and prescribed metrics (`C1`, `c1`)

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | M-FLS matter (σ retained in code) plus a postulated symmetric tensor $h_{\mu\nu}$ on the flat background | IMPOSED | `C1:25`, `C1:39`, `C1:126`; `c1:278–283` |
| Mathematical model | Linear Fierz–Pauli, harmonic gauge, $\square\bar h=-T/K_h$; $K_h\equiv c_s^4/16\pi G_{\rm eff}$; optical-scalar variant $\mathcal L_{\rm opt}$ | IMPOSED | `C1:95–99`, `C1:126–133` |
| Discretization | Radial RK4 (C1-1A/1B); 2D finite-volume wave equation, $h=0.12$ (C1-2); orbit quadrature, 4000 points (C1-3) | COMPUTATIONAL | `c1:327–436`, `c1:536–546` |
| Regulator / cutoff | Metric softening $r_{\rm core}=2$; clamps $s\ge0.2$, $1-2\phi\ge0.1$ | COMPUTATIONAL | `c1:350–366` |
| Boundary conditions | Fixed (unchanged) edge values in the 2D light grid; no absorbing layer | COMPUTATIONAL | `c1:403–414`, `c1:424–434` |
| Other numerical choices | **Prescribed metrics with hand-set $r_g=0.18$ (light) and $r_g=1$ (orbits)**; flat calibration offset 0.9252 at $b=18$ | IMPOSED + COMPUTATIONAL | `c1:559`, `c1:562–563`, `c1:611` |
| Excitation ladder | Same solitons as `NS` §4.1 (C1-1B); optical-scalar solitons X1 under the radial ansatz only | — | `c1:92–167` |
| Geometric facets | Effective metric for light and orbits: **IMPOSED (prescribed)** in C1-2/C1-3. Monopole ratio $h_{rr}/h_{00}$: DERIVED from Laue given T1–T2. Nonlinear metric: INHERITED (Schwarzschild) | mixed | §2.2 |
| Result type | Conditional construction (given T1–T4) + wave/orbit computations in prescribed metrics | — | — |
| Scope sentence (N3) | "γ=+1 and EP-exactness hold for the linear tensor sector coupled to the full $T_{\mu\nu}$ of radial M-FLS solitons. The light-bending, Shapiro and perihelion values are properties of the prescribed metrics in `c1:350–375` and `c1:484–514`, not outputs of the model's field equations." | | |

### 6.3 C2 rotation sector (`C2`, `c2`)

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology / model | M-FLS with vortex winding; $h_{0\varphi}$ from the C1 linear tensor sector | IMPOSED (T1–T3, T5) | `C2:39`, `C2:42` |
| Coupling | $G_{\rm eff}=1/(4\pi)$ hard-coded; `eps = 1e-2` | IMPOSED (convention / hand-set) | `c2:225`, `c2:418` |
| Probe dynamics | GEM Lorentz-force law, $\Omega=-\tfrac12B$, circular-orbit balance; $\Phi$ from scalar σ | INHERITED + IMPOSED | `c2:428`, `c2:468–469`, `c2:504–505`, `c2:531` |
| Discretization | Quarter-plane, $L=60$, $h=0.25$; red-black SOR ($\omega_{\rm SOR}=1.85$, 1.90); fixed-$Q$ eigen-relaxation | COMPUTATIONAL | `c2:17–30`, `c2:72–171`, `c2:254–296` |
| Boundary conditions | Monopole Robin (σ), dipole-ratio Robin ($A_\varphi$), Dirichlet $f=0$ | COMPUTATIONAL (presupposes far-field form) | `c2:90–100`, `c2:161–163`, `c2:278–294` |
| Other numerical choices | Dipole initial guess; convergence tolerances 1e-8 / 1e-12 (not reported as met) | COMPUTATIONAL | `c2:168`, `c2:237–245`, `c2:295` |
| Excitation ladder | As `NS` §4.2 | — | — |
| Result type | Conditional construction: field shape DERIVED given IMPOSED sector; probe responses from INHERITED laws | — | — |
| Scope sentence (N3) | "The odd-in-$J$ dipole $h_{0\varphi}$ field holds for axisymmetric M-FLS vortex solitons sourcing a postulated linear tensor sector with $G_{\rm eff}$ fixed by convention, on a $60\times60$ quarter-plane with dipole Robin conditions. Probe results are those of linearized-GR probe laws applied to these fields." | | |

---

## 7. N3 scope statements

- Every conclusion in this audit applies to **the M-FLS two-field model class** (`AB:70–76`, P1–P5) **and its stated tensor-sector extension** (T1–T5), **as implemented in the four cited source files in this snapshot**.
- A finding that a number here comes from a prescribed metric, a hand-set coupling or an inherited probe law says only that **this implementation** does not derive it. It does **not** say the number cannot be derived in another model, and it says nothing for or against the foundational dynamic-space hypothesis (N1, N3, N7).
- Classifications marked UNKNOWN mean only that the cited source does not establish the point. That is not a negative finding (`NS` §2.1).

---

## 8. Open questions

- **OQ-1.** σ is retained in the code (binding, $T_{\mu\nu}$ source, and $\Phi$ in C2-3). What is the combined long-range interaction and probe metric when both σ-exchange and $h$-exchange act? No cited source computes it. The prose at `C1:126` ("replace σ") conflicts with the code.
- **OQ-2.** What produces the 1.4% spread in TEST 4 aRel/1PN between $\Delta\theta=0$ (0.9981) and $\pi$ (0.9837), and the 0.8% for ±Q (0.9902) (`AB:247–250`)? Static TEST 3A shows only 0.02% at $R=30$.
- **OQ-3.** How sensitive are $E_{\rm int}$ (TEST 3A) and TEST 4 accelerations to the adiabatic initial-data construction $s_{\rm bg}$ (I-2)? Not reported.
- **OQ-4.** Final SOR residuals and iteration counts for σ (`tb:298`, `c2:72–101`) and $A_\varphi$ (`c2:295`) are not printed. Not established in the cited source.
- **OQ-5.** No tensor-sector Lagrangian is derived from M-FLS microdynamics. Could $K_h$ be fixed by any equation in this model class? UNKNOWN / not addressed (C3 is out of scope).
- **OQ-6.** Is the 0.1% static $+Q/-Q$ offset (`AB:234`) physical, or an artifact of the different estimator at `tb:740`?
- **OQ-7.** What is the origin of the 5–9% excess in C1-2 light bending and the 2.6–6.7% in Shapiro delay? `C1:200` attributes it to "2PN $O(r_g/b)$", but $r_g/b\le0.013$. Candidates (finite packet width, $r_{\rm core}$ softening, calibration offset 0.9252) are not separated in the cited source. *(r1, review F2: the earlier comparison of the fitted prefactor 0.9367 with GR's 0.72 was withdrawn. The fit is $0.9367\,b^{-1.0661}$ and the GR line is $0.72\,b^{-1}$, so the prefactors are not comparable. At a common $b$ the excess is the printed ratio, 1.094–1.051 for $b=14$–26; the fit gives about 1.068 at $b=20$.)*
- **OQ-8.** How large are the analytic exterior tails I-4 relative to $E$? The code does not print them. Only an order-of-magnitude estimate is possible from this audit, so none is asserted.

---

## 9. Revision log

**r1 (2026-11-29), responding to review `.lab/REVIEW.json` findings F1–F5:**
- **F1 (major, accepted).** The r0 reading of the TEST 3A/3B exterior tail was wrong. r0 compared the on-grid force with $R^{-2}$; the right baseline is an exact $1/R^2$ monopole-pair force truncated at the same $L_r$. That baseline is now computed in the CONTROL section of `tail_correction.py` (NUMERICAL_CHECKS §3). It fits $R^{-2.2548}$, against the observed on-grid $R^{-2.2246}$. The ratio is 1.0076/1.0033/1.0107 at $R=24/30/36$. AB-02, I-1, the Q2 answer (§4) and §5.2 item 2 were rewritten, and the r0 negative result is withdrawn. Unchanged: the tail's share of $F_z$ (2.7–19.7%), and the caveat that the reported $F_z$ assumes the monopole exterior beyond the box.
- **F2 (minor, accepted).** The prefactor comparison 0.9367 vs 0.72 was dropped from OQ-7 and NUMERICAL_CHECKS §2. The comparison is now made at a common $b$.
- **F3 (minor, accepted).** C1-01 and AB-13 are annotated "DERIVATION as stated in source; steps not independently re-derived in B6".
- **F4 (suggestion, accepted).** Friedberg–Lee–Sirlin 1976: the APS abstract page was retrieved in this session. REFERENCES.md entry 2 now has verified: true for title, authors, volume, issue, start page and date. The end page is marked unconfirmed.
- **F5 (suggestion, accepted).** `make_claims_csv.py` now writes LF line endings, so the CSV regenerates byte for byte.

