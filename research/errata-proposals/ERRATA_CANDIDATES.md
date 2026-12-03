# Errata candidates from the D1 claims-register seeding (2026-12-03)

**Status of every item in this file: proposal only; owner and independent review required.**

No historical or living document was edited. Each item gives:
1. the historical statement, quoted verbatim with `file:line`;
2. the contradicting or qualifying evidence: register entry ID in `publication/2026-12/CLAIMS_REGISTER.md`, plus the artifact line;
3. proposed corrective wording, to be used in an erratum, a register note or a future living-document revision, as the owner decides.

**Limits of the evidence.**
- All register entries cited here are `UNREVIEWED` (see the register's status rule), so each item inherits that status. None of these proposals should be applied before the underlying artifact revision has a committed accepting review.
- Every item is scoped to the classical M-FLS model on flat $\mathbb R^{1,3}$ as implemented in the cited code (N3), unless stated otherwise. None bears on the foundational Dynamic-Space Hypothesis.
- The Antigravity J1.1 submission that the J1R entries review is **not present** in this workspace (`disclosed/` is absent). No statement of that submission can be quoted, so the J1R findings yield no errata candidates here.
- Quotations keep the original Serbian, with a short English gloss in brackets.

---

## A. Frozen historical documents (`docs/Faza_*.md`)

These files are frozen (`AGENTS.md` and the task's binding rules). Any correction must be an erratum or a register note, never an edit.

### E-01 — "real-time dynamic stability" listed as an established result
- **Quote.** `docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md:38`: "1. postojanje i realno-vremenska dinamička stabilnost 3D lokalizovanih pobuđenosti konačne energije;" [existence and real-time dynamical stability of 3D localized finite-energy excitations]
- **Evidence.** B1-14 (`research/track-b/B1-e7-reproduction/REPORT.md:69`): the only direct dynamical evidence is one finite-time, spherically symmetric perturbation of one family member. X4 (symmetry-breaking perturbations) and X5 (formation) are untested. B2-18 and B2-17 (`research/track-b/B2_MFLS_BRANCH_CRITERIA.md:355`, `:366–376`): stability is not determined, and the slope criterion is not a proven sufficient condition for M-FLS.
- **Proposed wording.** "existence of 3D localized finite-energy excitations within the stationary spherically symmetric ansatz (numerical), and finite-time survival of one such excitation under one spherically symmetric +5% perturbation up to $t=160$; dynamical stability is not established."

### E-02 — "69.584" presented as the conserved core charge
- **Quote.** `docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md:212`: "… ostaje trajno lokalizovan sa očuvanim nabojem jezgra $Q(r<20) = 69.584$ …" [remains permanently localized with conserved core charge $Q(r<20)=69.584$]
- **Evidence.** B1-03 (`REPORT.md:28`; `data/lab/b1/original.txt:35–43`; `data/lab/b1/comparison.csv` row 68). The initial perturbed core charge is 69.5861, outside rounding of 69.584 (difference 0.0021, tolerance 0.00055). 69.584 matches the **final** sample (69.5842).
- **Proposed wording.** "core charge $Q(r<20)$ goes from 69.5861 (initial, perturbed) to 69.5842 at $t=160$."
- Also: "trajno" [permanently] is not supported by a run that ends at $t=160$. Proposed: "remains localized up to $t=160$".

### E-03 — "change < 0.003%" holds only at the endpoint
- **Quote.** `docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md:212`: "(promena $< 0.003\%$)" [change < 0.003%]
- **Evidence.** B1-04 and B1-05 (`REPORT.md:28`, `:53`). The endpoint change is 0.00273% (passes). The maximum excursion over the archived samples is 0.00517%, and the regenerated dense series gives 0.005139% at $t=46.25$ (fails). The $t=40$ and $t=60$ samples already exceed 0.003%. B1-19: every perturbed control shows the same pattern.
- **Proposed wording.** "(endpoint change 0.0027%; maximum excursion during the run 0.005%)".

### E-04 — "only 0.14% of the excess energy radiated"
- **Quote.** `docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md:212`: "izračuje samo $0.14\%$ viška energije" [radiates only 0.14% of the excess energy]
- **Evidence.** B1-06 and B1-07 (`REPORT.md:32`). The drop of 0.0663 is 0.14190% of the **total** energy diagnostic, but 2.1623% of the **injected excess** (3.0662). B1-08 (`REPORT.md:51–53`): the drop is boundary-dominated and not a converged radiation measurement. Box doubling changes it by 3.39e-3 and then 1.87e-2, and a fixed boundary removes it (3.0e-6).
- **Proposed wording.** "the energy diagnostic decreases by 0.0663 (0.14% of the total energy, 2.2% of the injected excess) by $t=160$; this box-and-boundary-dependent number is not a radiated-energy measurement."

### E-05 — "stable solitons for all $\tilde\omega\in(0,1)$"
- **Quote.** `docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md:56`: "… rešavanjem nelinearnih PDE nastaju stabilni solitoni za sve $\tilde{\omega}\in(0,1)$." [solving the nonlinear PDEs gives stable solitons for all ω̃∈(0,1)]
- **Evidence.** B2-18 (`B2_MFLS_BRANCH_CRITERIA.md:355`, `:382–389`): **not determined** as a stability statement. B2-02 and B2-04: both criteria hold as computed values at the 880 valid sampled points with $\tilde\omega\in[0.0025364,0.99997]$ only. B2-19 and B2-20: between samples there are conditional constructions only. B2-17: the slope criterion is not a proven sufficient condition.
- **Proposed wording.** B2's suggested restatement (`B2…:389`): "Within the stationary spherically symmetric ansatz, the nodeless M-FLS branch satisfies $E<Q$ and $dQ/d\omega<0$ (computed values) at all valid sampled $\omega\in[0.0025,0.99997]$, with no turning point or cusp detected at the samples; these are energetic/VK-type criteria, not a proof of stability for this coupled system with a massless field."

### E-06 — "[F] energetic and classical stability" (VK and Schrödinger–Newton)
- **Quote.** `docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md:211`: "**[F] Energetska i klasična stabilnost:** Na čitavoj grani važi $\tilde{E}/\tilde{Q} < 1$ … i Vakhitov–Kolokolovljev kriterijum $d\tilde{Q}/d\tilde{\omega} < 0$. U granici slabog polja … sistem se matematički tačno svodi na **Šredinger–Njutnovu jednačinu** …, za koju je orbitalna stabilnost strogo dokazana" [[F] energetic and classical stability: on the whole branch E/Q<1 … and the VK criterion … in the weak-field limit the system reduces mathematically exactly to the SN equation, whose orbital stability is rigorously proven]
- **Evidence.**
  - B2-17 (`B2…:366–376`): VK is not a proven sufficient condition for M-FLS (GSS hypotheses unverified).
  - B2-09 (`B2…:96–103`): the reduction is **formal** at leading order, under the premise of term-by-term differentiability. It is not "mathematically exact". B2-42 (`B2…:378`, `:439`): transferring SN orbital stability to M-FLS is an open question.
  - B2-02 and B2-04: "on the whole branch" holds only at valid sampled points.
- **Proposed wording.** "[Criteria, not a stability proof] At all valid sampled points $E/Q<1$ and the computed $dQ/d\omega<0$; as $\omega\to1$ a formal leading-order reduction gives the Schrödinger–Newton system, whose orbital stability (a theorem for SN) is not established to transfer to M-FLS."

### E-07 — "the whole range" $\tilde\omega\in[0.22,0.95]$ and the slope column
- **Quote (a).** `docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md:200`: "… dobijena su rešenja kroz ceo opseg unutrašnjih frekvencija $\tilde{\omega} \in [0.22, 0.95]$:" [solutions were obtained over the whole range of internal frequencies ω̃∈[0.22,0.95]]
- **Evidence (a).** B2-13 (`B2…:214–216`, `:351`). The branch continues monotonically to $\tilde\omega=0.002636893336$ (archived) and to 0.0025364 (subnormal control). The interval is the sampled range of the historical run, not the range of the branch.
- **Proposed wording (a).** "… solutions were computed for $\tilde\omega\in[0.22,0.95]$ (the branch continues below 0.22; see B2)".
- **Quote (b).** `docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md:202` (column header $d\tilde{Q}/d\tilde{\omega}$), with values at `:205` ("$-882.6$") through `:209` ("$-74.4$").
- **Evidence (b).** B2-12 (`B2…:148–158`): these are first-order backward secants over a ten-member family, off by up to 53.2% as local derivatives; signs agree.
- **Proposed wording (b).** Column header: "backward secant $\Delta\tilde Q/\Delta\tilde\omega$ (sign only; not a local derivative)".

### E-08 — "[F] exact EP ratio to all six decimals"
- **Quote.** `docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md:213`: "**[F] Tačan EP odnos:** Kroz raspon od $16.5\times$ u masi i $43\times$ u naboju, $4\pi \tilde{C}_\sigma / \tilde{E} = 1.000000$ na svih šest decimala." [[F] exact EP ratio: across 16.5× in mass and 43× in charge, 4πC/E = 1.000000 to all six decimals]
- **Evidence.**
  - C1A-01 and C1A-02 (`research/track-c/C1-virial-identity/AUDIT.md:92–114`, `:264–290`): $4\pi C\sigma_\infty=E$ is a theorem under the stated premises.
  - C1A-06 (`AUDIT.md:706–748`): the printed value is an implementation check that cannot fail for a correctly coded decaying solution.
  - C1A-05 (`AUDIT.md:564–570`; `data/lab/c1_virial/nonsolution_controls.csv`): the ratio is not discriminating; non-solutions give $1$ to $10^{-16}$.
- **Proposed wording.** "[DERIVATION + implementation check] For stationary M-FLS solutions with the stated fall-off, $4\pi C\sigma_\infty=E$ holds identically (virial/Laue theorem); the printed 1.000000 confirms the solver's integrals, not the physics."
- **Related lines with the same issue.** `:40` ("tačan slabi princip ekvivalencije u mirovanju ($M_{\rm grav}/M_{\rm inert}=1.000000$ …)"). It should be labelled as a derivation within the model, with the printed number described as a solver check.

### E-09 — bare-mass EP-violation formula and numbers
- **Quote.** `docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md:214`: "… tačan odnos pada na $M_g/M_i = 1/(1 + 2\alpha_b I_{f^2}/\tilde{E})$, što između $\tilde{\omega}=0.376$ ($M_g/M_i = 0.9566$) i $\tilde{\omega}=0.830$ ($M_g/M_i = 0.9873$) daje Eötvösov parametar $\eta = 3.15 \times 10^{-2}$ …" [the exact ratio drops to … giving η = 3.15×10⁻²]
- **Also.** `:262` ("$\eta = 3.15\times 10^{-2}$"); code comment `sim/e7_radial.cpp:460–464`.
- **Evidence.**
  - C1A-08 (`AUDIT.md:384–432`): the correct map scales $I_{f^2}$ by $(1-\alpha_b)^{-3/2}$. The printed formula misses a factor $1/(1-\alpha_b)$ in the correction term.
  - C1A-09 (`AUDIT.md:434–456`; `data/lab/c1_virial/alpha_b_control.csv`, `run_log.txt:55`): direct solution gives 0.9562 and 0.9871, and $\eta=3.181\times10^{-2}$.
  - B6-07: the historical numbers are formula evaluations, never an independent solve.
- **Proposed wording.** "$M_g/M_i=1/(1+2\alpha_b\hat I_{f^2}/((1-\alpha_b)\hat E))$; 0.9562 at $\tilde\omega=0.376$, 0.9871 at $\tilde\omega=0.830$; $\eta=3.18\times10^{-2}$ (direct solution). The qualitative conclusion (ω-dependence at $O(\alpha_b)$) is unchanged."

### E-10 — ψ tail
- **Quote.** `docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md:139`: "Izvan jezgra $f(\tilde{r})$ opada eksponencijalno kao $e^{-\sqrt{1-\tilde{\omega}^2}\,\tilde{r}}/\tilde{r}$ …" [outside the core f decays exponentially as …/r]
- **Evidence.** C1A-11 (`AUDIT.md:662`; `data/lab/c1_virial/psi_tail.csv`): with $\sigma=1-C/r$, $f\propto r^{C/\kappa-1}e^{-\kappa r}$. The prefactor exponent is 5.8 at $\omega=0.3$.
- **Proposed wording.** "… decays as $r^{C/\kappa-1}e^{-\kappa r}$, $\kappa=\sqrt{1-\tilde\omega^2}$ (Coulomb-modified)."

### E-11 — scaling form of the virial identity
- **Quote.** `docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md:55`: "… $4\pi K_\sigma C_\sigma = \sigma_0 \partial E/\partial\sigma_0 = E$ za svaku pobuđenost." [for every excitation]
- **Evidence.** C1A-15 (`AUDIT.md:226`): the general identity is $4\pi K_\sigma C_\sigma\sigma_0=E$. The printed form holds at $\sigma_0=1$.
- **Proposed wording.** "$4\pi K_\sigma C_\sigma\sigma_0=\sigma_0\,\partial E/\partial\sigma_0=E$ (so $4\pi K_\sigma C_\sigma=E$ in the normalization $\sigma_0=1$), for stationary excitations with the stated fall-off."

### E-12 — "nonlinear spin-2 / GR … passes"
- **Quote.** `docs/Faza_C1_Efektivna_Metrika_i_Svetlost.md:212`: "| **(5) Nelinearni spin-2 / GR** (Švarcšild izotr.) | … | **$+1.0017$** | $+1.0000$ | **PROLAZI** (jedino rešenje za LV + WEP + 1PN) |" [passes (only solution for LV + WEP + 1PN)]
- **Also.** `:40` (row "Nivo 3B: Nelinearni spin-2 (GR)").
- **Evidence.** B6-03 (`research/track-b/B6-derived-vs-assumed/AUDIT.md:119`, `:176`): this row is GR's Schwarzschild metric inserted as a prescribed orbit metric (INHERITED). It is not computed from M-FLS fields. B6-01: the tensor sector is imposed.
- **Proposed wording.** "(5) GR Schwarzschild metric (inserted reference, INHERITED; not an M-FLS computation): +1.0017 (quadrature check)".

### E-13 — "replace the scalar σ"
- **Quote.** `docs/Faza_C1_Efektivna_Metrika_i_Svetlost.md:126`: "Zamenimo skalar $\sigma$ bezmasenim simetričnim tenzorom deformacije/krutosti $h_{\mu\nu}$ …" [let us replace the scalar σ by a massless symmetric tensor]
- **Evidence.** B6-09 (`B6 AUDIT.md:152`, `:281`): the code retains σ. It binds the soliton, sources $T_{\mu\nu}$ and serves as the gravitoelectric potential. B6-02 and B6-13: the tensor coupling is set by hand and no tensor Lagrangian is derived from M-FLS.
- **Proposed wording.** "Add a postulated massless symmetric tensor sector $h_{\mu\nu}$ (IMPOSED; coupling matched by definition), while σ is retained in the code …"

### E-14 — light-bending and Shapiro excess attributed to 2PN
- **Quote.** `docs/Faza_C1_Efektivna_Metrika_i_Svetlost.md:200`: "… preostalih $2.6\%\text{–}5\%$ na $b=26$ čine 2PN korekcija reda $O(r_g/b)$ i konačna širina talasnog paketa …" [the remaining 2.6–5% at b=26 are the 2PN correction of order O(r_g/b) and the finite packet width]
- **Evidence.** B6-15 (`B6 AUDIT.md:287`): $r_g/b\le0.013$, so a 2PN term cannot account for a 2.6–5% excess. The candidate causes (packet width, core softening, calibration offset) are not separated. B6-03: all these numbers come from prescribed metrics.
- **Proposed wording.** "the remaining 2.6–5% excess at $b=26$ is unexplained; candidates (packet width, softening, calibration) are not separated; it cannot be a 2PN effect, since $r_g/b\le0.013$."

### E-15 — "zero tangential acceleration" as a computed result
- **Quote.** `docs/Faza_C2_Rotacija_i_Gravitomagnetizam.md:143`: "… $a_{\text{rad}} = -8.585\times 10^{-5}$, **$a_{\text{tang}} = 0.000000$** — nema nikakvog statičkog viskoznog vučenja." [no static viscous drag]
- **Evidence.** B6-04 (`B6 AUDIT.md:132`, `:182`): the printed zero is a hard-coded literal (`c2:448–449`). It is true by construction under the inherited probe law and axisymmetry, not a measurement.
- **Proposed wording.** "$a_{\rm tang}=0$ by construction (inherited probe law $\mathbf v\times\mathbf B_g$ vanishes at $v=0$; value hard-coded in the code)."

### E-16 — GP-B agreement and coupling independence
- **Quote (a).** `docs/Faza_C2_Rotacija_i_Gravitomagnetizam.md:157`: "… polarni prosek … daje $\approx 39.2\ \mathrm{mas/god}$ (mereno GP-B: $37.2 \pm 7.2\ \mathrm{mas/god}$). Isti mehanizam iz našeg tenzorskog $h_{0\varphi}$ sektora tačno reprodukuje GP-B …" [our tensor sector exactly reproduces GP-B]
- **Quote (b).** `docs/Faza_C2_Rotacija_i_Gravitomagnetizam.md:105`: "$T_+ - T_- = \frac{4\pi J}{M c_s^2} \quad (\text{nezavisno od } r \text{ i } G_{\text{eff}}\text{!})$" [independent of r and G_eff]
- **Quote (c).** `docs/Faza_C2_Rotacija_i_Gravitomagnetizam.md:118–119`: $J_z$ = "**+90.000**" / "**$-90.000$**".
- **Evidence.**
  - B6-04 and B6-02 (`B6 AUDIT.md:135`, `:143–161`): 39.2 mas/yr follows from the inherited linearized-GR formula with $G_h=G_{\rm Newton}$ **imposed**.
  - The clock-effect ratio depends on the hand-set convention $G^{(h)}=G^{(\sigma)}$, because Φ comes from the scalar and **A** from the tensor (`B6 AUDIT.md:156`).
  - B6-08: $J_z=m_\varphi Q$ is a Noether identity evaluated in code.
- **Proposed wording.**
  - (a) "With the linearized-GR gyroscope law and $G_h$ set equal to Newton's $G$ (both imposed), the polar average is ≈ 39.2 mas/yr, consistent with GP-B; this is a consistency check of the inserted formula, not a prediction of M-FLS."
  - (b) "independent of $r$; it depends on the convention $G^{(h)}=G^{(\sigma)}$."
  - (c) Annotate "(identity $J=m_\varphi Q$)".

### E-17 — "grid and box convergence" of the two-body force
- **Quote.** `docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md:301`: "… reprodukovani su univerzalno privlačenje, $1/r^2$ zakon ($E_{\text{int}}/E_N = 1.0000$, $F_z/F_N = 1.0030$), … i konvergencija po mreži i kutiji (`TEST 3A`, `TEST 3B`, `TEST 4`)." [… grid and box convergence]
- **Evidence.**
  - B6C-03 and B6C-04 (`research/track-b/B6c-two-body-force-convergence/REPORT.md:235–236`; `data/lab/b6c/verdict.csv`): the pre-registered box/monopole test (b) **fails** at $L_\rho=52$, $R_0=36$; the energy–force test (c) **fails** at $L_\rho=52$ and at $L_z=60$, both at $R_0=36$ (r1 precision; r0 attributed both failure points to both tests).
  - B6C-05 (`REPORT.md:208`): every $\sigma$ solve, including those of the original program, stops at the 5000-iteration cap without reaching tolerance.
  - B6C-06: the $h$-order is undefined for $E_{\rm int}$.
  - B6C-12: "$F/F_N\approx1$" survives only as a box-dependent 1–2% observation.
  - B6-05: the reported $F_z$ includes an analytic exterior tail worth 2.7–19.7%.
- **Proposed wording.** "… $F_z/F_N\approx1$ to 1–2% for boxes $L_\rho\ge64$, $L_z=80$ (capped σ-solver; the box dependence is not converged and fails a 2% criterion at $L_\rho=52$ or $L_z=60$)."

### E-18 — "numerically proven dynamically stable 3D localized excitations"
- **Quote.** `docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md:300`: "… numerički dokazane dinamički stabilne 3D lokalizovane pobuđenosti (`TEST 1`, `TEST 2`)." [numerically proven dynamically stable 3D localized excitations]
- **Evidence.** As E-01 and E-05: B1-14, B2-17 and B2-18.
- **Proposed wording.** "numerically computed 3D localized excitations within the spherical ansatz, with finite-time survival under one spherically symmetric perturbation (`TEST 1`, `TEST 2`); dynamical stability not established."

### E-19 — sign of the charge formula
- **Quote.** `docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md:120`: "$Q = \frac{2 K_\sigma}{c_s^2} \int d^3x\, \mathrm{Im}\left(\psi^* \partial_t\psi\right)$."
- **Evidence.** B2-07 (`B2…:86`; also `B2…:53`) and C1a (`AUDIT.md:88–90`). For $\psi=fe^{-i\omega t}$ this gives $Q<0$, while the report's own table and code (`sim/e7_radial.cpp`, `qd = -2 Im(ψ*∂tψ)`) use $Q>0$.
- **Proposed wording.** "$Q=-\frac{2K_\sigma}{c_s^2}\int d^3x\,\mathrm{Im}(\psi^*\partial_t\psi)$ (positive for $\psi\propto e^{-i\omega t}$, as in the table)".

### E-20 — stale and incorrect comments in the archived solver
- **Quote (a).** `sim/e7_radial.cpp:485`: "// Run dynamical stability test on a representative mid-range soliton (sc_raw = 0.30 -> omega_hat ~ 0.65)". The member actually used has $\tilde\omega=0.47403$ (B1-02).
- **Quote (b).** `sim/e7_radial.cpp:460`: "// and I_f2 = I_f2_tilde / (1-alpha_b), …", leading to the printed ratio at `:464`. This is wrong by C1A-08.
- **Proposed action.** No code change (the archived code is the historical reference and B1 reproduces it unmodified). Record both comments in an erratum note.

### E-21 — "Theorem C1" stated more broadly than its premises (added in r1)
- **Quote.** `docs/Faza_C1_Efektivna_Metrika_i_Svetlost.md:28`: "**Teorema C1 (no-go za skalarnu gravitaciju):** Nijedan Lorenc-invarijantan skalarni model na ravnoj pozadini ne može dati $\gamma_{\text{PPN}} = +1$." [Theorem C1 (no-go for scalar gravity): no Lorentz-invariant scalar model on a flat background can give γ_PPN=+1]
- **Premises in the same document.** `:75–78`: one real scalar field $\sigma$ on flat $\eta_{\mu\nu}$, with static asymptotics $\sigma=1-C_\sigma/r$; the most general Lorentz-covariant symmetric metric built from $\eta_{\mu\nu}$ and $\sigma$ (including the disformal first-derivative term), $g^{\rm eff}_{\mu\nu}=A(\sigma)\eta_{\mu\nu}+B(\sigma)\partial_\mu\sigma\partial_\nu\sigma$.
- **Evidence.** B6-22 (`research/track-b/B6-derived-vs-assumed/AUDIT.md:112`). The result holds for that metric ansatz only (N3). The prose ("nijedan … skalarni model" [no … scalar model]) is broader than the premises. B6 did not re-derive the steps, and neither did D1.
- **Proposed wording.** "**Theorem C1 (conditional):** for a single real scalar on a flat background, with probes coupled to an effective metric of the form $A(\sigma)\eta_{\mu\nu}+B(\sigma)\partial_\mu\sigma\partial_\nu\sigma$, the Newtonian limit at $O(r_g/r)$ cannot give $\gamma_{\rm PPN}=+1$. Scalar models outside this metric ansatz are not covered."

### E-22 — massive-mediator control: non-self-consistent ψ and unreported repulsion (added in r1)
- **Quote.** `docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md:260`: "**Kontrola 1 (`TEST 3C(i)` — masivan medijator $m_\sigma = 0.15$):** Interakcija eksponencijalno opada kao Yukawa potencijal ($E_{\text{int}}(44) = -0.0029$ naspram $-1.1673$ za $m_\sigma = 0$, potiskivanje $400\times$)." [the interaction decays exponentially as a Yukawa potential …, suppression 400×]
- **Evidence.** B6-23 (`research/track-b/B6-derived-vs-assumed/AUDIT.md:99`; `research/track-b/B6-derived-vs-assumed/raw_outputs/e7_two_body.out.txt:26–34`). The control reuses the massless model's ψ profiles without adiabatic rescaling or fixed-Q subtraction, so it is not a solved massive-model soliton pair. The same output shows $E_{\rm int}>0$ (repulsive) at $R=12$ (+1.856) and $R=16$ (+0.086), which the report does not mention. The qualitative suppression at large $R$ is robust.
- **Proposed wording.** "… (trial configuration: massless-model ψ profiles with σ relaxed in the massive model; not a self-consistent massive soliton pair) … $E_{\rm int}(44)=-0.0029$ versus $-1.1673$; at $R=12$ and $16$ the trial interaction energy is positive (repulsive)."

---

## B. Living documents (editable by the owner through reviewed PRs; not edited here)

### L-01 — neutrality standard, excitation-ladder example
- **Quote.** `docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md:100`: "… to $t=160$ (~12 internal periods): 0.14% excess energy radiated, core charge $Q(r<20)$ change $<0.003\%$ — finite-time evidence only …". The same line also states "**X1** existence ESTABLISHED under the ansatz for $\tilde\omega\in[0.22,0.95]$".
- **Evidence.** B1-05 and B1-07 (as E-03 and E-04). B2-13 for the X1 range (existence is supported at valid sampled points down to 0.0025364, and "ESTABLISHED" should read as numerical at sampled points).
- **Proposed wording.** "… energy diagnostic drop 0.14% of total (2.2% of the injected excess; boundary-dominated); core charge change 0.0027% at the endpoint, 0.005% maximum excursion — finite-time evidence only …".

### L-02 — synthesis document
- **Quote.** `docs/Sinteza_Hipoteza_Dinamickog_Prostora.md:33`: "**Dokazano [F]:** Minimalni bezmaseni Friedberg–Lee–Sirlinov (M-FLS) model … daje **stabilne 3D lokalizovane solitone** …, tačan virijalni identitet … ($4\pi K_\sigma C_\sigma / E = 1.000000$ kroz opseg masa od $16.5\times$), statičku $1/r^2$ silu ($E_{\text{int}}/E_N = 1.0000$, $F_z/F_N = 1.0030$) …" [Proven [F]: … stable 3D localized solitons …]
- **Evidence.** E-05 and E-18 (stability not determined: B2-17, B2-18). E-08 (the identity is a derivation, and the printed number is a solver check: C1A-05, C1A-06). E-17 (force is box-dependent with a capped solver: B6C-03, B6C-04, B6C-05).
- **Proposed wording.** Replace "Dokazano [F]" [Proven [F]] with a split list: "[DERIVATION] $4\pi C\sigma_\infty=E$ under stated premises; [NUMERICAL, sampled] 3D localized stationary solutions under the spherical ansatz with energetic/VK criteria satisfied at sampled points (stability not established); [NUMERICAL, box-dependent] static $F/F_N\approx1$ to 1–2%".

### L-03 — research dossier v2
- **Quote (a).** `docs/Hipoteza_dinamickog_prostora_dosije_v2.md:24`: "U uslovnim modelima `[N]`: M-FLS daje $4\pi C_\sigma / E = 1.000000$ (Laue/WEP u mirovanju) …".
- **Quote (b).** `docs/Hipoteza_dinamickog_prostora_dosije_v2.md:35`: "`[N]` Uslovni 2-polni M-FLS model …: 3D solitoni, $E_{\text{int}}/E_N = 1.0000$, WEP $1.000000$, …".
- **Evidence.** C1A-05 and C1A-06 (the printed 1.000000 is a solver check of a theorem, not an `[N]` observation with evidential weight). B6C-12 (the $E_{\rm int}$/force agreement is box-dependent at the 1–2% level).
- **Proposed wording.** "M-FLS satisfies $4\pi C\sigma_\infty=E$ identically for stationary solutions (DERIVATION; numerics confirm the solver) …".

### L-04 — README provenance statement
- **Quote.** `README.md:204`: "Three of those checks have been reviewed and merged so far. Each was written by one AI system and reviewed by a system from a different provider."
- **Evidence.** The committed headers record that the merged revisions of B2 (r3, `B2…:4`) and C1a (r2, `AUDIT.md:8`) were **not** reviewed. No committed review record exists for B1, B6c or the J1.1 review. The daily report records B6c as same-provider only (`docs/research/daily-reports/2026-12-02-lab-20261202-0859-5fff.md:39`). See `PROVENANCE_INCONSISTENCIES.md`.
- **Proposed wording.** "Several checks have been merged. Their review records are listed per revision in `publication/2026-12/CLAIMS_REGISTER.md`; where a committed review of the merged revision is missing, the register marks the entry UNREVIEWED."
