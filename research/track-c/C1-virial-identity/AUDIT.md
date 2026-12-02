# C1a — Derivation audit, counterexample search and literature positioning of the M-FLS virial identity $4\pi C/E=1$ ($M_g=M_i$)

| | |
|---|---|
| Task | `.lab/TASK.json` (track C, C1a; beads `repo-7fe`) |
| Audited claim | boxed identity $C_\sigma=E/(4\pi K_\sigma)$, `docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md` §3.3, lines 123–151, and its numerical support (report table §4.1 lines 202–213, `sim/e7_radial.cpp:255–311`, TEST 1B lines 456–483, report line 214) |
| Author | Claude (Opus 5.5), research-author role. r0: 2026-11-29. r1: 2026-12-01. **r2 (this revision): 2026-12-01** |
| Review status | r0 and r1 were each reviewed **cross-provider by Codex** (both verdicts *revise*). r0 findings F1–F6 are answered in §12.2; r1 findings R1–R4 are answered in §12.4. **r2 itself has not been reviewed.** Two items remain **outstanding**: the fresh-Claude same-provider review named in the task, and the project gates (`make verify`, `make replay-check`, `make stage0-verify`) on an exact PR head. |
| Code / data | `sim/lab/c1_virial/` (independent solver), `data/lab/c1_virial/` (outputs + `SHA256SUMS.txt`) |
| Historical inputs | read-only, not modified; SHA-256 recorded in `data/lab/c1_virial/SHA256SUMS.txt` |

**Labels used.**

* **[EST]** ESTABLISHED, with citation.
* **[MA]** MODEL_ASSUMPTION.
* **[DER]** DERIVATION, with its premises stated.
* **[CC]** CONDITIONAL_CONSTRUCTION.
* **[NUM]** NUMERICAL_OBSERVATION, with its command.
* **[HYP]** HYPOTHESIS.
* **[OQ]** OPEN_QUESTION.

Each result is followed by a *Scope (N3)* sentence.

**Global scope sentence (N3).** Everything in this memo is about the **classical two-field M-FLS model** of report §3.2–3.3, on flat $\mathbb R^{1,3}$, with the stated premises. It does not test or bear on the foundational Dynamic-Space Hypothesis. A failure or success of an identity here is a property of this model class only. Per N3, *a failed model excludes the tested construction or justified model class; broader implications depend on the assumptions and evidence.*

**Command for every [NUM] statement.** Unless a statement says otherwise, every [NUM] statement comes from the single command `sh sim/lab/c1_virial/run_all.sh`, run from the repository root. Each statement names the output file it reads.

---

## 0. Question, success and failure conditions (fixed before the numerical runs)

**Question.** Does $4\pi\tilde C_\sigma=\tilde E$ (dimensionless form of the boxed equation) hold as stated? The memo also asks:

* which premises carry it;
* whether it is an instance of Derrick / von Laue / Nordström trace-sourcing;
* whether the code's printed `4pi*C/E = 1.000000` is a discriminating test.

**Success** requires all of the following:

* Every step is re-derived with boundary terms at $r\to\infty$ treated explicitly.
* An independent solver reproduces $|4\pi C/E-1|\to0$ with demonstrated convergence ($\ge3$ step sizes, $\ge3$ truncation radii, $\ge4$ ω values in $[0.3,0.9]$).
* Broken-premise controls ($\alpha_b\neq0$; a non-solution profile) produce the *predicted* non-zero deviation.
* The positioning section uses only exactly identified references.

**Failure** occurs if any of the following happens and is not reported:

* A derivation step cannot be reproduced.
* The numerics fail to converge or disagree beyond the discretisation error.
* A control does not discriminate.

**Outcome.**

* No failure condition was triggered for the identity itself.
* One control-related **negative result** is reported in §3.3. It was raised by the reviewer (F1) and is reproduced here. The single ratio $4\pi C/E$ has **false positives**: a tuned non-solution gives $4\pi C/E-1=O(10^{-16})$. The ratio is therefore not a certificate of solution status. The individual residuals do discriminate.
* Two discrepancies with the historical record were found (§3.1 and §4). Neither affects the boxed identity.

---

## 1. Setting and notation

**[MA]** The model is the report §3.1 Lagrangian in dimensionless units ($k_0=c_s=K_\sigma=1$). It is the M-FLS model *exactly as written in the report* and is IMPOSED. With mostly-plus metric $\eta=\mathrm{diag}(-1,1,1,1)$,

$$
\mathcal L=-\tfrac12\partial_\mu\sigma\,\partial^\mu\sigma-\partial_\mu\psi^*\partial^\mu\psi-\sigma^2|\psi|^2
\quad\Big(=\tfrac12(\dot\sigma^2-|\nabla\sigma|^2)+|\dot\psi|^2-|\nabla\psi|^2-\sigma^2|\psi|^2\Big),
$$

and the equations of motion are $\Box\sigma=2|\psi|^2\sigma$ and $\Box\psi=\sigma^2\psi$, with $\Box=-\partial_t^2+\nabla^2$. These match report lines 96–100.

**[MA]** The stationary sector is $\psi=e^{-i\omega t}\hat\psi(\mathbf x)$ with $\sigma=\sigma(\mathbf x)$, so that

$$\nabla^2\hat\psi=(\sigma^2-\omega^2)\hat\psi,\qquad \nabla^2\sigma=2|\hat\psi|^2\sigma .$$

The report additionally imposes spherical symmetry with $\hat\psi=f(r)$ real (lines 125–130). Below, $\hat\psi$ is allowed to be a general complex function, and spherical symmetry is *not* assumed unless stated.

**Integrals.** These are the report's line 132, generalised to complex $\hat\psi$:

* $I_Q=\omega^2\!\int|\hat\psi|^2$
* $I_{\nabla f}=\int|\nabla\hat\psi|^2$
* $I_{\nabla\sigma}=\tfrac12\int|\nabla\sigma|^2$
* $I_{\rm int}=\int\sigma^2|\hat\psi|^2$
* $I_{f^2}=\int|\hat\psi|^2$

The energy is $E=I_Q+I_{\nabla f}+I_{\nabla\sigma}+I_{\rm int}$ (report lines 107–111 with $\dot\sigma=0$).

**Charge sign convention (declared; review F4).** This memo uses $Q\equiv2\omega I_{f^2}=\partial_\omega L_\omega>0$ for $\omega>0$.

* The report's §3.2 formula $Q=\frac{2K_\sigma}{c_s^2}\int\mathrm{Im}(\psi^*\partial_t\psi)$, evaluated on $\psi=e^{-i\omega t}\hat\psi$, gives $\mathrm{Im}(\psi^*\partial_t\psi)=-\omega|\hat\psi|^2$. That is the **negative** of the $Q$ used here.
* The report's own table §4.1 lists positive $\tilde Q$ equal to $2\omega I_{f^2}$ (reproduced in §4), so the table effectively uses this memo's convention.
* No result of this memo depends on the sign of $Q$.

**Premises** referred to below:

| id | premise |
|---|---|
| P1 | Lagrangian form above: canonical kinetic terms; coupling exactly $\sigma^2|\psi|^2$ |
| P2 | $\alpha_b=0$: no σ-independent ψ mass |
| P3 | $m_\sigma=0$: $V(\sigma)\equiv0$ |
| P4 | stationarity: $\psi\propto e^{-i\omega t}$, $\sigma$ static |
| P5 | **sufficient** fall-off (r1 wording, review F2); see P5a, P5b below |
| P6 | normalisation $\sigma_\infty\equiv\sigma(\infty)=1$ |
| P7 | spherical symmetry, $\hat\psi=f(r)$ real |
| P8 | regularity: $C^2$ fields, regular at the origin |
| P9 | three spatial dimensions (and flat background) |

**P5 (r1).** These are **sufficient** conditions. They are not claimed to be necessary.

* **P5a (ψ):** there is a $\kappa'>0$ with $|\hat\psi|+|\nabla\hat\psi|=O(e^{-\kappa' r})$.
  * On the spherical branch the actual tail is $f\propto r^{C/\kappa-1}e^{-\kappa r}$ with $\kappa=\sqrt{\sigma_\infty^2-\omega^2}$ (§4). For example, at ω = 0.3 the prefactor is $r^{5.8}$.
  * P5a therefore holds for **every $\kappa'<\kappa$**, but not with $\kappa'=\kappa$ itself. The r0 wording "$\hat\psi=O(e^{-\kappa r})$" was too strong and is withdrawn.
* **P5b (σ, with derivatives):** $\sigma=\sigma_\infty-C/r+\rho(\mathbf x)$ with $\rho=O(r^{-2})$ and $\nabla\rho=O(r^{-3})$, so that $\nabla\sigma=C\mathbf x/r^3+O(r^{-3})$.
  * The r0 wording "$\nabla\sigma=O(r^{-2})$" alone does not fix the leading flux or the leading boundary coefficient, and is withdrawn.

**What the proofs actually use.** Only two things:

1. the surface integrals listed in §§2.1–2.3 vanish as $R\to\infty$;
2. the flux $\oint_{\partial B_R}\partial_n\sigma\,dS\to4\pi C$.

P5a and P5b together are one convenient sufficient condition for both.

**[DER, sketch] P5b follows from P5a.** Premises: P1, P3, P4, P8, $d=3$, $\sigma$ bounded with $\sigma\to\sigma_\infty$.

* Set $\phi=\sigma_\infty-\sigma$. It solves $\nabla^2\phi=-S$ with $S=2|\hat\psi|^2\sigma=O(e^{-2\kappa' r})$.
* $\phi$ minus the Newtonian potential $\frac1{4\pi}\int S(\mathbf y)/|\mathbf x-\mathbf y|\,d^3y$ is harmonic and tends to 0. By Liouville's theorem it vanishes, so $\phi$ *is* that Newtonian potential.
* The multipole expansion of the Newtonian potential of an exponentially decaying source gives $\phi=C/r+O(r^{-2})$ and $\nabla\phi=-C\mathbf x/r^3+O(r^{-3})$, with $4\pi C=\int S$.

This is standard potential theory; no source was retrieved for it this session.

*Scope (N3): stationary M-FLS configurations in $\mathbb R^3$.*

---

## 2. Step-by-step re-derivation

### 2.1 Identity 1 (multiply the ψ-equation by $\hat\psi^*$)

**[DER]** Premises P1, P4, P5a, P8. Multiply by $\hat\psi^*$, take the real part, and integrate over a ball $B_R$:

$$
-\!\int_{B_R}\!|\nabla\hat\psi|^2+\oint_{\partial B_R}\!\mathrm{Re}(\hat\psi^*\partial_n\hat\psi)\,dS=\int_{B_R}(\sigma^2-\omega^2)|\hat\psi|^2 .
$$

The surface term is $O(R^2e^{-2\kappa' R})\to0$ by P5a. This gives

$$I_Q=I_{\nabla f}+I_{\rm int}\qquad\text{(report line 135: reproduced).}$$

Not used: P3, P6, P7. P2 changes only the form of the identity (§3.1). *Scope (N3): any stationary finite-energy solution of the M-FLS ψ-equation in $\mathbb R^3$ satisfying P5a.*

### 2.2 Identity 2 (Pohozaev / Derrick at fixed ω), with the boundary term

**[DER]** Premises P1, P4, P5a, P5b, P8, P9.

Use the vector identity, valid in $d=3$ for each real field component $\varphi$:

$$\nabla\!\cdot\!\big[(x\!\cdot\!\nabla\varphi)\nabla\varphi-\tfrac12 x|\nabla\varphi|^2\big]=(x\!\cdot\!\nabla\varphi)\nabla^2\varphi-\tfrac12|\nabla\varphi|^2 .$$

Apply it to $2\,\mathrm{Re}[(x\cdot\nabla\hat\psi^*)\times(\psi\text{-eq})]+(x\cdot\nabla\sigma)\times(\sigma\text{-eq})$. The weights 2 and 1 are the Euler–Lagrange weights of $\mathcal L$. With these weights the cross terms $\mp|\hat\psi|^2x\cdot\nabla\sigma^2$ cancel exactly, and the right-hand side becomes $\nabla\cdot[x(\sigma^2-\omega^2)|\hat\psi|^2]-3(\sigma^2-\omega^2)|\hat\psi|^2$. Integrating over $B_R$ gives

$$
I_{\nabla f}(R)+I_{\nabla\sigma}(R)-3\big(I_Q(R)-I_{\rm int}(R)\big)=\mathcal B(R),
$$

$$
\mathcal B(R)=\oint_{\partial B_R}\!\Big[x(\sigma^2-\omega^2)|\hat\psi|^2-2\mathrm{Re}\big((x\!\cdot\!\nabla\hat\psi^*)\nabla\hat\psi\big)+x|\nabla\hat\psi|^2-(x\!\cdot\!\nabla\sigma)\nabla\sigma+\tfrac12x|\nabla\sigma|^2\Big]\!\cdot n\,dS .
$$

**Bounding the surface terms.**

* By P5a (which bounds both $\hat\psi$ and $\nabla\hat\psi$), the ψ-terms are $O(R^3e^{-2\kappa'R})$.
* By P5b, $x\cdot\nabla\sigma=C/R+O(R^{-2})$ and $\partial_n\sigma=C/R^2+O(R^{-3})$ on $\partial B_R$. The σ-integrand is therefore $-C^2/R^3+\tfrac12C^2/R^3+O(R^{-4})$.

Hence

$$\mathcal B(R)=-\frac{2\pi C^2}{R}+O(R^{-2})\;\xrightarrow{R\to\infty}\;0 .$$

The leading coefficient requires the *differentiated* fall-off in P5b, as the reviewer noted (F2). Without spherical symmetry, a bound $\nabla\sigma=O(r^{-2})$ alone would give only $\mathcal B=O(R^{-1})$. That still suffices for the limit, but not for the coefficient.

Taking $R\to\infty$:

$$I_{\nabla f}+I_{\nabla\sigma}=3(I_Q-I_{\rm int})\overset{(2.1)}{=}3I_{\nabla f}\;\Rightarrow\;I_{\nabla\sigma}=2I_{\nabla f}\qquad\text{(report line 137: reproduced).}$$

The factor 3 and the coefficient 1 of the gradient terms are $d$ and $d-2$ for $d=3$, so P9 is used here.

**Relation to Derrick scaling.** **[DER]**

* At fixed ω, stationary solutions are critical points of $L_\omega=I_Q-I_{\nabla f}-I_{\rm int}-I_{\nabla\sigma}$.
* The dilation $\hat\psi_\lambda(x)=\hat\psi(x/\lambda)$, $\sigma_\lambda(x)=\sigma(x/\lambda)$ preserves $\sigma_\infty$ and gives $L_\omega(\lambda)=\lambda^3(I_Q-I_{\rm int})-\lambda(I_{\nabla f}+I_{\nabla\sigma})$.
* Its generator $\delta\sigma=-x\cdot\nabla\sigma\simeq -C/r$ does **not** have compact support. The first variation therefore carries the surface flux $-\oint\partial_n\sigma\,\delta\sigma\,dS=+4\pi C^2/R$, which vanishes as $R\to\infty$.
* Hence $dL_\omega/d\lambda|_1=0$, the same identity.

**Boundary-term coefficient (minor, immaterial).** The report says the boundary term vanishes as "$-4\pi\tilde C_\sigma^2/R$" (line 136).

* That magnitude matches the **first-variation flux** $4\pi C^2/R$, whose sign depends on whether $L$ or $-L$ is varied.
* The **defect of the integrated identity on a finite ball** is $-2\pi C^2/R$. The two differ because the dilation also moves the domain boundary.
* Both vanish, so the boxed result is unaffected.

**[NUM]** The finite-ball defect equals $-2\pi C^2/R'$ to $\le2.4\times10^{-10}$ (absolute) once $R'$ lies outside the core:

* ω = 0.45: $R'=36$ gives $-2.44559882$ for both the defect and the prediction.
* ω = 0.75: $R'=32,48,64$ give agreement to $\sim9\times10^{-11}$.

Inside the core the ψ-terms of $\mathcal B$ are visible: ω = 0.45, $R'=12$ gives a difference of $-9.7\times10^{-2}$. Command: `sh sim/lab/c1_virial/run_all.sh` → `data/lab/c1_virial/boundary_term.csv`.

*Scope (N3): stationary finite-energy M-FLS solutions satisfying P5a/P5b in $\mathbb R^3$; numerics for the spherical branch at ω ∈ {0.45, 0.75}.*

### 2.3 Identity 3 (Gauss on the σ-equation) and the $\phi$-multiplication

**[DER]** Premises P1, P3, P4, P5a, P5b, P8, P9.

**Gauss.** $\int_{B_R}\nabla^2\sigma=\oint\partial_n\sigma\,dS=4\pi C+O(R^{-1})$ (P5b), so

$$4\pi C=\int 2|\hat\psi|^2\sigma\,d^3x .$$

Without P7, $C$ is the **monopole** coefficient; higher multipoles contribute $O(R^{-1})$ flux. The $1/r$ exterior requires P3: with $m_\sigma>0$ there is no $1/r$ term and $C_\infty=0$ (§3.2).

**φ-multiplication.** With $\phi=\sigma_\infty-\sigma$, multiply $\nabla^2\phi=-2|\hat\psi|^2\sigma$ by $\phi$. The surface term $\oint\phi\,\partial_n\phi\,dS=-4\pi C^2/R+O(R^{-2})\to0$, so $\int|\nabla\phi|^2=2I_{\nabla\sigma}=\int2|\hat\psi|^2\sigma\phi$ (report line 139: reproduced).

**Final algebra (lines 141–144).**

$$4\pi C\,\sigma_\infty=\int2|\hat\psi|^2\sigma(\sigma+\phi)=2I_{\rm int}+2I_{\nabla\sigma}.$$

Using 2.1 and 2.2, $E=2I_{\nabla f}+2I_{\rm int}+I_{\nabla\sigma}=2I_{\rm int}+2I_{\nabla\sigma}$. Hence

$$\boxed{\,4\pi C\,\sigma_\infty=E\,}\qquad(\sigma_\infty=1:\ \text{report line 150 reproduced}).$$

**How P6 enters.** The report writes $\int2f^2\sigma(\sigma+\phi)$ and equates it to $4\pi C$. This uses $\sigma+\phi=\sigma_\infty=1$, so **P6 enters only as a normalisation**. For general $\sigma_\infty$ the identity reads $4\pi C\sigma_\infty=E$. In physical units, with $\sigma=\sigma_0-C_\sigma/r$, it reads $4\pi K_\sigma C_\sigma\sigma_0=E$. The comparison with report line 55 is corrected in §2.6 (review F3).

*Scope (N3): as in 2.2.* **Every step of report §3.3 was reproduced; no gap was found.**

### 2.4 Premise × step table (r1: "necessary" replaced by what the evidence shows)

Key: ✔ = used; ✗ = not used; "form" = the step survives with a modified formula. The last column reports only what this memo shows: a used premise is *sufficient within the proof*; "fails when dropped" means an explicit deformation in §3 violates the identity. No general necessity theorem is claimed for any premise.

| premise | Id. 1 | Id. 2 (Pohozaev) | Id. 3 (Gauss + φ) | final equality | what dropping it does (evidence) |
|---|---|---|---|---|---|
| P1 Lagrangian form | ✔ | ✔ | ✔ | ✔ | defines the model |
| P2 $\alpha_b=0$ | form | form ($I_{\nabla\sigma}=2I_{\nabla f}$ survives) | form (source $\times(1-\alpha_b)$) | ✔ | **fails when dropped** for the TEST 1B deformation: $E-4\pi C=2\alpha_bI_{f^2}$ (§3.1, [DER]+[NUM]) |
| P3 $m_\sigma=0$ | ✗ | form ($I_{\nabla\sigma}=2I_{\nabla f}-3I_m$) | ✔ (1/r tail) | ✔ | **fails when dropped** for the Yukawa deformation: $C_\infty=0$; $\Sigma=E-2I_m$ (§3.2, [DER]+[NUM]) |
| P4 stationarity | ✔ | ✔ | ✔ | ✔ | **sufficient** (used by Laue / the virial step). No necessity theorem; the time-dependent case is [OQ] (§3.4) |
| P5 fall-off | ψ | ψ, σ (boundary $-2\pi C^2/R$) | σ | ✔ | **sufficient**; the specific rates are not needed, only vanishing surface terms and the flux limit (§1). Without decay the surface terms are the defect (§2.2, §5) |
| P6 $\sigma_\infty=1$ | ✗ | ✗ | normalisation | normalisation | **not needed**: general form $4\pi C\sigma_\infty=E$ |
| P7 spherical symmetry | ✗ | ✗ | ✗ | ✗ | **not needed** (§2.5, [DER]); non-spherical numerics [OQ] |
| P8 regularity | ✔ | ✔ | ✔ | — | technical |
| P9 $d=3$ | ✗ | ✔ (factors 3, 1) | ✔ (Green's fn.) | ✔ | for $d>2$, **fails when $d\neq3$**, conditional on solutions existing: $\Sigma-E=2I_{\nabla f}(3-d)/(d-2)$ (§3.5, [DER] only). $d\le2$ is not covered |

### 2.5 Is spherical symmetry needed? — No (DERIVATION)

**[DER]** §§2.1–2.3 were written for a general complex $\hat\psi(\mathbf x)$ and a general static $\sigma(\mathbf x)$ satisfying P5a/P5b. Spherical symmetry was used nowhere, and P5b allows $O(r^{-2})$ multipoles. The trace route of §2.6 makes this manifest.

The identity therefore also holds, under P1–P5, P8, P9, for:

* any stationary non-spherical solution with $\psi=e^{-i\omega t}\hat\psi(\mathbf x)$;
* spinning configurations $\hat\psi=F(\rho,z)e^{in\varphi}$. These are stationary but not static. $T^{0i}\neq0$ does not matter, because only $\partial_tT^{\mu\nu}=0$ is used.

*Scope (N3): existence of such solutions is **not** established here.*

**[CC] Application to spinning solutions (r1: relabelled from [HYP], review F5).** Loiko–Perapechka–Shnir report spinning massless-hair FLS Q-balls numerically ([R5], §III). They are outside our solver.

* **If** such solutions exist and satisfy P5a/P5b, then by §§2.1–2.3/§2.6 they obey $4\pi C\sigma_\infty=E$ in the normalisation of §1.
* In the [R5] normalisation, where the kinetic term $(\partial\xi)^2$ has no factor ½, the identity is $E=8\pi C_\xi\,\xi_\infty$; see §2.6.

**[OQ]** Numerical confirmation on axisymmetric solutions is open.

### 2.6 Does it follow from a general trace + Laue argument? — Yes (DERIVATION)

**[DER]** Premises P1–P5, P8, P9 (P7 not needed).

**Canonical stress tensor.** For $\mathcal L$ above,

$$T^{\mu\nu}=\partial^\mu\sigma\partial^\nu\sigma+\partial^\mu\psi^*\partial^\nu\psi+\partial^\nu\psi^*\partial^\mu\psi+\eta^{\mu\nu}\mathcal L .$$

It is symmetric, and its $T^{00}$ reproduces the report's energy density (lines 107–111).

**(a) Trace is a pure divergence on shell.** The trace is $T^\mu{}_\mu=-\partial\sigma\!\cdot\!\partial\sigma-2\partial\psi^*\!\cdot\!\partial\psi-4\sigma^2|\psi|^2$. Use $\partial\sigma\cdot\partial\sigma=\tfrac12\Box\sigma^2-\sigma\Box\sigma$ and $2\partial\psi^*\cdot\partial\psi=\Box|\psi|^2-2\,\mathrm{Re}(\psi^*\Box\psi)$ together with the EOM:

$$
\boxed{T^\mu{}_\mu\;\overset{\text{on shell}}{=}\;-\tfrac12\Box\sigma^2-\Box|\psi|^2 }.
$$

**General form with a potential (r2, needed for §3).** For $\mathcal L=-\tfrac12\partial\sigma\cdot\partial\sigma-\partial\psi^*\cdot\partial\psi-U(\sigma,\psi,\psi^*)$, again with mostly-plus metric, the Euler–Lagrange equations are $\Box\sigma=\partial_\sigma U$ and $\Box\psi=\partial_{\psi^*}U$. The trace is $T^\mu{}_\mu=-\partial\sigma\cdot\partial\sigma-2\partial\psi^*\cdot\partial\psi-4U$. Substituting the same two product rules gives

$$
T^\mu{}_\mu\overset{\text{on shell}}{=}-\tfrac12\Box\sigma^2-\Box|\psi|^2+\sigma\,\partial_\sigma U+2\,\mathrm{Re}\big(\psi^*\partial_{\psi^*}U\big)-4U .
\tag{2.6.1}
$$

For M-FLS, $U=\sigma^2|\psi|^2$. Then $\sigma\partial_\sigma U=2\sigma^2|\psi|^2$ and $2\mathrm{Re}(\psi^*\partial_{\psi^*}U)=2\sigma^2|\psi|^2$, so the last three terms are $4\sigma^2|\psi|^2-4\sigma^2|\psi|^2=0$, which gives the boxed form above. The deformed cases (§§3.1–3.2) are substitutions into (2.6.1).

The $\sigma^2|\psi|^2$ terms cancel identically. This reflects the **classical scale (indeed conformal) invariance** of the M-FLS action in $3+1$ dimensions: there is no dimensionful parameter once $k_0$ is absorbed, and $\sigma$ carries the only scale. Equivalently, the improved tensor $\Theta^{\mu\nu}=T^{\mu\nu}-\frac16(\partial^\mu\partial^\nu-\eta^{\mu\nu}\Box)(\sigma^2+2|\psi|^2)$ is traceless on shell. That last statement is checked here only by the one-line computation; no citation was retrieved.

**(a′) Local σ-source form (r1 correction, review F3).** Write $s\equiv\sigma_\infty$ and $\phi=s-\sigma$.

* Then $\sigma^2=s^2-2s\phi+\phi^2$, and since $\Box\phi=-\Box\sigma$, we get $\Box\sigma^2=2s\,\Box\sigma+\Box\phi^2$.
* Substituting into (a) gives $T^\mu{}_\mu=-s\Box\sigma-\tfrac12\Box\phi^2-\Box|\psi|^2$, i.e.

$$
s\,\Box\sigma\;=\;-T^\mu{}_\mu-\tfrac12\Box\phi^2-\Box|\psi|^2\qquad(\text{on shell}).
$$

**Changes from r0:**

* r0 wrote this relation for $\Box\sigma$ without the factor $s$. That form is correct only at $s=1$ (P6). **This part of F3 is accepted and corrected.**
* F3 also states that the correct form is $s\Box\sigma=-T^\mu{}_\mu+\Box|\psi|^2+\tfrac12\Box\phi^2$, i.e. that r0 had two sign errors. **This part is not accepted.** The algebra above is elementary, and both forms integrate to the same charge (the derivative terms carry no flux), so the integrated Laue argument cannot distinguish them.

**[NUM] Pointwise check of the local form.** The two candidate forms were evaluated pointwise on the solved spherical profile.

* All Laplacians were obtained by 4th-order finite differences of $r g$, not from the field equations. $T^\mu{}_\mu$ was evaluated from the profile as $2\omega^2f^2-2f'^2-\sigma'^2-4\sigma^2f^2$.
* Configuration: ω ∈ {0.45, 0.75}, $r\in\{0.5,1,2,4,8,12\}$, $h\in\{0.02,0.01\}$.
* The **memo form** residual $\nabla^2\sigma-(-T-\tfrac12\nabla^2\phi^2-\nabla^2 f^2)$ is $\le5.7\times10^{-11}$ at $h=0.02$ and $\le4.1\times10^{-12}$ at $h=0.01$. It decreases under refinement.
* The **F3 form** residual is $h$-independent and of the size of the terms themselves, e.g.:
  * $+0.271$ at ω = 0.45, $r=0.5$, where $\nabla^2\sigma=0.0556$;
  * $+0.120$ at ω = 0.75, $r=0.5$.

Command: `sh sim/lab/c1_virial/run_all.sh` → `data/lab/c1_virial/trace_local.csv`. *Scope (N3): the static spherical M-FLS branch at $s=1$. The factor $s$ is checked algebraically only: every term scales as $s^4$ under the map of the "third route" below.*

**(b) Laue.** For a stationary configuration $\partial_tT^{\mu\nu}=0$, so $\partial_iT^{ij}=0$ and $\int_{B_R}T^{ii}=\oint x_iT^{ki}n_k\,dS$. With P5a/P5b this surface term is $2\pi C^2/R+O(R^{-2})\to0$, the same term as in §2.2. Hence $\int T^{ii}d^3x=0$, which is von Laue's theorem for this system.

* **[EST]** Giulini ([R6], §1.5, Eqs. (17)–(20), Theorem 1) states and proves the classical theorem, with these hypotheses (r2 wording, review R3):
  * $T$ is a **symmetric** second-rank tensor on Minkowski space. Symmetry is assumed throughout that paper (§1.1).
  * There is a global affine chart in which $\partial T^{\alpha\beta}/\partial x^0=0$ (stationarity).
  * $\Sigma$ is the spacelike hyperplane $x^0=0$, or a bounded subdomain of it.
  * A sufficient condition for the nine integrals $\int_\Sigma T^{\mu m}d^3x$ to vanish is that $T$ is conserved and either $T|_{\partial\Sigma}=0$ or $T$ falls off like $r^{-(3+\varepsilon)}$, $\varepsilon>0$, at each end of $\Sigma$.
* The canonical M-FLS tensor of §2.6 is symmetric, conserved on shell, and $x^0$-independent for $\psi=e^{-i\omega t}\hat\psi$, static σ. This holds because $T^{\mu\nu}$ is bilinear in $\psi^*$ and $\psi$, so the phase cancels.
* The M-FLS stress tail is $T^{ij}\sim C^2/r^4$ from the static $1/r$ σ-tail, so it meets this sufficient condition.

Therefore

$$-\!\int T^\mu{}_\mu\,d^3x=\int T^{00}-\int T^{ii}=E .$$

**(c) Boundary flux.** Statically, $-\int T^\mu{}_\mu=\oint\big(\tfrac12\partial_n\sigma^2+\partial_n|\hat\psi|^2\big)dS=\tfrac12\cdot4\pi R^2\cdot2\sigma_\infty C/R^2+o(1)=4\pi C\sigma_\infty$.

Combining (b) and (c):

$$E=4\pi C\,\sigma_\infty .$$

This is a two-line proof, independent of the report's route. It shows that the identity is **"integrated trace = energy" (Laue) + "trace = total divergence whose only surviving flux is the scalar's Coulomb tail" (scale invariance)**. Per §2.2, the Derrick/Pohozaev identity *is* $\int T^{ii}=0$:

$$\textstyle\int T^{ii}=2I_{\nabla\sigma}+2I_{\nabla f}+3(I_Q-I_{\nabla f}-I_{\rm int}-I_{\nabla\sigma})=-[I_{\nabla f}+I_{\nabla\sigma}-3(I_Q-I_{\rm int})].$$

So the report's "Derrick scaling" step and Laue's theorem are the same statement here.

**Normalisation check ([CC]).** Take the Loiko–Perapechka–Shnir Lagrangian ([R5] Eq. (1), retrieved) with $\mu=0$, $U\equiv0$: $\mathcal L=(\partial\xi)^2+|\partial\phi|^2-m^2\xi^2|\phi|^2$ (mostly-minus). The same computation gives $T^\mu{}_\mu=-\Box\xi^2-\Box|\phi|^2$ on shell. With $\xi=\xi_\infty-C_\xi/r$ ([R5] Eq. (10)) this gives $E=8\pi C_\xi\,\xi_\infty$, conditional on P4, P5 and existence.

**Connection to Nordström-type gravity.**

* **[EST, attribution narrowed in r1, review F5]** Nordström's scalar theory, in Einstein & Fokker's formulation, has the curvature scalar sourced by the trace of the matter energy tensor ([R3]). *Not retrieved by the author this session* (proxy refused). The Codex reviewer reports having retrieved it, with the relation at Eq. (5a).
* Deruelle ([R7], retrieved this session via the ar5iv rendering) has the following content:
  * the trace field equation (his Eq. (8.4));
  * an exact strong-equivalence-principle check $M_g=M_{\rm in}$ for a constant-density star (§VI, Eqs. (6.10)–(6.12));
  * a general inertial-mass expression (Eqs. (9.17)–(9.19)), in which the constant $\alpha=-2$ is fixed **by matching to the §VI example**, not by a Laue/trace argument. Deruelle calls this inference "a bit weak". His footnote 5 discusses $\int T^{ij}$ only in passing.
* r1 therefore does **not** attribute a general "trace + Laue ⇒ $M_g=M_i$" theorem to [R7]. That combination is this memo's own derivation, (a)+(b)+(c).

**[DER]** By (a′), the σ-source satisfies $s\cdot2|\psi|^2\sigma=s\Box\sigma=-T^\mu{}_\mu-\tfrac12\Box\phi^2-\Box|\psi|^2$. Here $T^\mu{}_\mu$ is the *total* trace: matter plus the σ-field's own stresses. Integrated over a stationary configuration, the derivative terms carry no flux, giving $4\pi Cs=-\int T^\mu{}_\mu=E$.

The M-FLS coupling is therefore a Nordström-type trace coupling **at the level of the integrated monopole charge**. This holds not by assumption but because σ carries the only scale. *Scope (N3): classical M-FLS; integrated (monopole) charge only. Local equivalence of the field equations with Nordström theory, and the report's 1PN claim, are not audited here.*

**A third route (homogeneity / "first law").** **[DER]** Premises P1–P5, P8, P9, plus a branch of solutions differentiable in $(\omega,s)$.

* Let $\mathcal L(\omega,s)$ be the on-shell $L_\omega$ on the branch with $\sigma_\infty=s$.
* The map $(\hat\psi,\sigma,\mathbf x,\omega)\mapsto(s\hat\psi(s\mathbf x),s\sigma(s\mathbf x),\mathbf x,s\omega)$ sends solutions with $\sigma_\infty=1$ to solutions with $\sigma_\infty=s$, and $\mathcal L(s\omega,s)=s\,\mathcal L(\omega,1)$. So $\mathcal L$ is homogeneous of degree 1.
* Euler's relation gives $\mathcal L=\omega Q+s\,\partial_s\mathcal L$, with $Q=\partial_\omega\mathcal L$.
* The on-shell variation w.r.t. the asymptotic value is a pure boundary term, $\partial_s\mathcal L|_\omega=-\oint\partial_n\sigma\,dS=-4\pi C$.
* Hence $E=\omega Q-\mathcal L=4\pi Cs$.

The same boundary argument gives $\partial E/\partial s|_Q=4\pi C$ **without homogeneity**. That makes it valid also for the massless-σ bare-mass deformation $\alpha_b\neq0$, where $s$ can still be varied freely. Scale invariance (P2, P3) is what makes $s\,\partial E/\partial s=E$.

**Scope restriction (r1, F3).** This needs an admissible branch on which $s$ varies with finite energy. A massive potential $\tfrac12m_\sigma^2(\sigma-1)^2$ pins $\sigma_\infty=1$ and does **not** supply such a branch, so the first-law statement does not apply to the $m_\sigma>0$ control. Not tested numerically.

**Comparison with report line 55 (corrected in r1, F3).** The report writes "$4\pi K_\sigma C_\sigma=\sigma_0\partial E/\partial\sigma_0=E$". With $\sigma=\sigma_0-C_\sigma/r$ and $\sigma$ dimensionless, the conjugate is $\partial E/\partial\sigma_0|_Q=4\pi K_\sigma C_\sigma$, and homogeneity gives $\sigma_0\,\partial E/\partial\sigma_0=E$. Hence:

* $4\pi K_\sigma C_\sigma\sigma_0=E$ in general;
* the first equality in line 55 holds **only at the report's normalisation $\sigma_0=1$**, which the report does impose. At $\sigma_0=1$, line 55 is correct.

r0's phrase "consistent with the report's own line 55" omitted this qualification.

The scalar charge appearing as the conjugate of the asymptotic value parallels the scalar-charge term in the first law of black-hole mechanics ([R8]; only its abstract was retrieved). This is an analogy only; the settings differ.

*Scope (N3): classical M-FLS (and its massless-σ $\alpha_b$ deformation for the fixed-Q derivative); differentiable branches in $(\omega,s)$.*

---

## 3. Broken-premise counterexamples and controls

### 3.1 $\alpha_b\neq0$ (bare mass; TEST 1B) — derivation, reproduction and a discrepancy

**[MA]** The deformation is the one of the code comment at `sim/e7_radial.cpp:457`: $\sigma^2|\psi|^2\to[(1-\alpha_b)\sigma^2+\alpha_b]|\psi|^2$. The σ-source becomes $2(1-\alpha_b)|\hat\psi|^2\sigma$.

**[DER] Local trace (r2: substitution shown; review R1 not accepted).** Here $U=[(1-\alpha_b)\sigma^2+\alpha_b]|\psi|^2$. Substituting into (2.6.1):

* $\sigma\partial_\sigma U=2(1-\alpha_b)\sigma^2|\psi|^2$;
* $2\mathrm{Re}(\psi^*\partial_{\psi^*}U)=2(1-\alpha_b)\sigma^2|\psi|^2+2\alpha_b|\psi|^2$;
* $-4U=-4(1-\alpha_b)\sigma^2|\psi|^2-4\alpha_b|\psi|^2$.

The sum is $-2\alpha_b|\psi|^2$, so

$$T^\mu{}_\mu\overset{\text{on shell}}{=}-\tfrac12\Box\sigma^2-\Box|\psi|^2-2\alpha_b|\psi|^2 .$$

*Integrated consistency (stationary, $\sigma_\infty=1$).* The $\Box|\psi|^2=\nabla^2|\hat\psi|^2$ term has no flux, and $-\tfrac12\int\nabla^2\sigma^2=-4\pi C$ (§2.6(c)). This gives $\int T^\mu{}_\mu=-4\pi C-2\alpha_bI_{f^2}$. Laue gives $\int T^\mu{}_\mu=-E$ (§2.6(b), which does not use $U$). Hence $E-4\pi C=+2\alpha_bI_{f^2}$, the integrated result derived below from §2 and confirmed numerically. The opposite sign proposed in review R1, $+2\alpha_b|\psi|^2$, would give $E-4\pi C=-2\alpha_bI_{f^2}$, i.e. $4\pi C/E>1$ for $\alpha_b>0$. That contradicts the direct solve below ($4\pi C/E<1$). R1's own general formula, which is (2.6.1), also yields $-2\alpha_b|\psi|^2$.

**[NUM] Pointwise check (r2).** $T^\mu{}_\mu$ was evaluated directly from the solved $\alpha_b=0.01$ profile as $2\omega^2f^2-2f'^2-\sigma'^2-4U$. Both Laplacians were taken by 4th-order finite differences of $r\,g$, without using the field equations. Configuration: $\hat\omega\in\{0.45,0.75\}$, physical $\omega=\sqrt{\alpha_b+(1-\alpha_b)\hat\omega^2}$, $r\in\{0.5,1,2,4,8,12\}$, $h\in\{0.02,0.01\}$.

* **Memo form** residual: $\le5.6\times10^{-11}$ at $h=0.02$ and $\le4.0\times10^{-12}$ at $h=0.01$. In the core ($r\le2$) it falls by a factor of 10–19 per halving of $h$; at larger $r$ it is near round-off.
* **R1 form** residual: twice the memo correction, i.e. $-4\alpha_bf^2$ (ratio residual/correction 1.9995–2.0006 over all rows of the file), independent of $h$. For example $-9.27\times10^{-3}$ at $\hat\omega=0.45$, $r=0.5$, where $T^\mu{}_\mu=7.46\times10^{-2}$.

Command: `sh sim/lab/c1_virial/run_all.sh` → `data/lab/c1_virial/trace_deformed.csv` (rows `alpha_b`). *Scope (N3): spherical M-FLS branch with this bare-mass deformation, $\alpha_b=0.01$, two frequencies.*

**[DER]** Repeating §2 directly gives:

* Id. 1 becomes $I_Q=I_{\nabla f}+(1-\alpha_b)I_{\rm int}+\alpha_bI_{f^2}$.
* Id. 2 still gives $I_{\nabla\sigma}=2I_{\nabla f}$.
* Gauss gives $4\pi C=2(1-\alpha_b)I_{\rm int}+2I_{\nabla\sigma}$.

Hence, exactly, in **physical** (solution-at-$\alpha_b$) quantities with $\sigma_\infty=1$:

$$
E-4\pi C=2\alpha_b I_{f^2},\qquad \frac{M_g}{M_i}\equiv\frac{4\pi C}{E}=1-\frac{2\alpha_bI_{f^2}}{E}=\frac{1}{1+2\alpha_bI_{f^2}/(4\pi C)} .
$$

**[DER] Mapping to the $\alpha_b=0$ family.** Set $s=\sqrt{1-\alpha_b}$. Let $(\hat f,\hat\sigma)$ be the $\alpha_b=0$ solution at $\hat\omega$. The $\alpha_b$-solution at $\omega=\sqrt{\alpha_b+(1-\alpha_b)\hat\omega^2}$ is then $f(x)=\hat f(sx)$, $\sigma(x)=\hat\sigma(sx)$. Then

$$I_{f^2}=\hat I_{f^2}/s^{3},\qquad I_{\nabla f}=\hat I_{\nabla f}/s,\qquad C=\hat C/s,\qquad E=\hat E/s+2\alpha_b\hat I_{f^2}/s^3 ,$$

so

$$\frac{M_g}{M_i}=\frac{1}{1+2\alpha_b\hat I_{f^2}/\big((1-\alpha_b)\hat E\big)} .$$

**Discrepancy found.**

* The code comment at `sim/e7_radial.cpp:460–461` states $I_{f^2}=\hat I_{f^2}/(1-\alpha_b)$, and likewise for the other integrals.
* It then prints $1/(1+2\alpha_b\hat I_{f^2}/\hat E)$, which is the formula of report line 214.
* The correct scaling is $(1-\alpha_b)^{-3/2}$ for $I_{f^2}$ and $(1-\alpha_b)^{-1/2}$ for the gradient and interaction integrals.
* The printed formula therefore misses a factor $1/(1-\alpha_b)$ in the correction term. This is a relative $O(\alpha_b)$ error in the deviation and an $O(\alpha_b^2)$ error in the ratio.

**[NUM]** The $\alpha_b=0.01$ system was solved **directly** at the physical ω. Command: `sh sim/lab/c1_virial/run_all.sh` → `data/lab/c1_virial/alpha_b_control.csv`, $h=0.01$.

| $\hat\omega$ | direct $4\pi C/E$ | derived $1-2\alpha_bI_{f^2}/E$ | corrected mapping | report/code formula | historical code output |
|---:|---:|---:|---:|---:|---:|
| 0.30000 | 0.9357581337 | 0.9357581337 | 0.9357581337 | 0.9363596686 | — |
| 0.37612 | 0.9562192792 | 0.9562192792 | 0.9562192792 | 0.9566381023 | 0.956638 |
| 0.45000 | 0.9674799843 | 0.9674799843 | 0.9674799843 | 0.9677947113 | — |
| 0.60000 | 0.9793616812 | 0.9793616812 | 0.9793616812 | 0.9795638468 | — |
| 0.75000 | 0.9851552219 | 0.9851552219 | 0.9851552219 | 0.9853014877 | — |
| 0.82982 | 0.9871271397 | 0.9871271397 | 0.9871271397 | 0.9872542275 | 0.987254 |
| 0.90000 | 0.9884852557 | 0.9884852557 | 0.9884852557 | 0.9885990904 | — |

* The direct solution agrees with the derived formula to $\le3.3\times10^{-12}$.
* It disagrees with the report/code formula by $1.1$–$6.0\times10^{-4}$.
* The mapping checks in the CSV confirm $I_{f^2}^{(\alpha_b)}/(\hat I_{f^2}s^{-3})-1\sim10^{-14}$, versus $5.038\times10^{-3}=(1-\alpha_b)^{-1/2}-1$ for the code's scaling.

**Consequences.**

* The report's $M_g/M_i=0.9566$ at $\hat\omega=0.376$ should read **0.9562**. The value 0.9873 at $\hat\omega=0.830$ should read **0.9871**.
* $\eta=3.15\times10^{-2}$ should read $\eta=$ **$3.181\times10^{-2}$** (direct), versus $3.150\times10^{-2}$ (formula). This is a 1% change.
* The qualitative conclusion is **not** affected: for $\alpha_b\neq0$, $M_g/M_i$ is ω-dependent at $O(\alpha_b)$.

The historical file is not edited; this is recorded here only. For this deformation the control **discriminates**: a 1% scale-breaking produces a 1–6% deviation, $10^{9}$ times the converged discretisation error. *Scope (N3): the spherical M-FLS branch with this particular bare-mass deformation, $\hat\omega\in[0.3,0.9]$. The MICROSCOPE comparison of report line 214 is outside this audit; no MICROSCOPE source was retrieved.*

### 3.2 $m_\sigma\neq0$ (massive σ)

**[DER]** Add $-\tfrac12m_\sigma^2(\sigma-1)^2$ and set $I_m=\tfrac12m_\sigma^2\int\phi^2$.

* Id. 2 becomes $I_{\nabla\sigma}=2I_{\nabla f}-3I_m$.
* There is no $1/r$ exterior, so $C_\infty\equiv\lim r^2\sigma'=0$.
* The source integral $\Sigma\equiv\int2f^2\sigma$ satisfies $\Sigma=E-2I_m$ (by φ-multiplication and Pohozaev).

**[DER] Local trace (r2: substitution shown; review R1 not accepted).** Here $U=\sigma^2|\psi|^2+\tfrac12m_\sigma^2\phi^2$ with $\phi=1-\sigma$, so $\Box\sigma=\partial_\sigma U=2|\psi|^2\sigma+m_\sigma^2(\sigma-1)$. This matches the solver (`c1_virial.cpp`, `gterms`). Substituting into (2.6.1), the $\sigma^2|\psi|^2$ part cancels as in §2.6. The potential part contributes:

* $\sigma\partial_\sigma(\tfrac12m_\sigma^2\phi^2)=-m_\sigma^2\sigma\phi=-m_\sigma^2(1-\phi)\phi$;
* $-4\cdot\tfrac12m_\sigma^2\phi^2=-2m_\sigma^2\phi^2$.

The sum is $-m_\sigma^2\phi-m_\sigma^2\phi^2$, so

$$T^\mu{}_\mu\overset{\text{on shell}}{=}-\tfrac12\Box\sigma^2-\Box|\psi|^2-m_\sigma^2\phi(1+\phi).$$

*Integrated consistency.* For $m_\sigma>0$ there is no flux at infinity, so $E=-\int T^\mu{}_\mu=m_\sigma^2\int\phi+m_\sigma^2\int\phi^2$. Integrating the σ-equation gives $m_\sigma^2\int\phi=\Sigma$, hence $E=\Sigma+2I_m$, as stated above. The R1 sign $+m_\sigma^2\phi(1+\phi)$ would give $E=-\Sigma-2I_m<0$, which is impossible for a positive energy density.

**[NUM] Pointwise check (r2)**, same method as §3.1, $\omega=0.6$, $m_\sigma\in\{0.1,0.3\}$:

* **Memo form** residual: $\le7.7\times10^{-10}$ at $h=0.02$ and $\le4.8\times10^{-11}$ at $h=0.01$. It shrinks about 16× under refinement in the core ($r\le2$); at larger $r$ both values are near round-off.
* **R1 form** residual: twice the memo correction, $-2m_\sigma^2\phi(1+\phi)$, $h$-independent. For example $-3.02\times10^{-1}$ at $m_\sigma=0.3$, $r=0.5$.

Command: `sh sim/lab/c1_virial/run_all.sh` → `data/lab/c1_virial/trace_deformed.csv` (rows `m_sigma`). *Scope (N3): spherical branch, ω = 0.6, Yukawa deformation, pure-Yukawa outer BC.*

The long-range identity fails maximally (no $1/r$ charge at all). The short-range source integral $\Sigma$ is a volume integral, **not an asymptotic charge**, and it is not equal to $E$.

**Exterior-matching qualification (r1, review F4).**

* The solver imposes the pure Yukawa relation $w_N=e^{-m_\sigma h}w_{N-1}$ at the outer boundary. That is exact only if the source vanishes beyond $R$.
* Here the source $2f^2\sigma$ decays like $e^{-2\kappa r}$ (times a power). The asymptotic σ-tail is the slower of $e^{-m_\sigma r}/r$ and the source-driven $e^{-2\kappa r}$ part.
* At ω = 0.6, $2\kappa=1.6>m_\sigma\le0.3$, so the Yukawa mode dominates. The source at $R=56$ is $O(e^{-90})$, and the matching error is far below the reported digits.
* The conclusion "no Coulomb flux" does not depend on this detail.

**[NUM]** At ω = 0.6, $h=0.01$, $R=56$ (`data/lab/c1_virial/msigma_control.csv`):

| $m_\sigma$ | $\Sigma/E$ | predicted $1-2I_m/E$ | $4\pi r^2\sigma'(R)/E$ |
|---:|---:|---:|---:|
| 0 | 1.000000000003 | 1 | 1.000000 |
| 0.02 | 0.977301163379 | 0.977301163375 | 0.677 |
| 0.05 | 0.947570008280 | 0.947570008276 | 0.221 |
| 0.10 | 0.906138851654 | 0.906138851648 | 0.0228 |
| 0.30 | 0.798987019770 | 0.798987019758 | $9.2\times10^{-7}$ |

*Scope (N3): spherical branch, ω = 0.6, Yukawa deformation only.*

### 3.3 Non-solution trial profiles: what the ratio can and cannot detect (r1: rewritten, review F1)

**[DER] Bookkeeping identity.** For *any* radial triple $(f,\sigma,\omega)$ with $\alpha_b=0$ and the exterior $\sigma=1-C/r$ beyond $R$, define four residuals:

* the Gauss residual $R_G=4\pi C_{\rm flux}-\int2f^2\sigma$;
* the φ-multiplication residual $R_\phi=\int2f^2\sigma\phi-2I_{\nabla\sigma}$;
* $V_1=(I_Q-I_{\nabla f}-I_{\rm int})/E$;
* $V_2=(I_{\nabla\sigma}-2I_{\nabla f})/E$.

Then, identically,

$$\frac{4\pi C_{\rm flux}}{E}-1=\frac{R_G+R_\phi}{E}+V_2-V_1 .$$

This is algebra with the definitions, **not a test**. The code verifies it to $\le6\times10^{-15}$ in every row (column `bookkeeping_…`).

**Consequence.** The ratio tests a *single linear combination* of independent residuals. It has false positives whenever the residuals cancel. It cannot certify that a profile solves the field equations.

**[NUM]** All results in this section come from `sh sim/lab/c1_virial/run_all.sh` → `data/lab/c1_virial/nonsolution_controls.csv`, $h=0.01$. Pointwise field-equation residuals are reported as relative $L^2$ norms over $r$: `psi_eq_L2rel`, `sigma_eq_L2rel`. For the true solutions these are $1.7$–$2.0\times10^{-11}$ (ψ) and $7$–$8\times10^{-11}$ (σ).

**b1.** A Gaussian $f=Ae^{-r^2/2s^2}$, with σ solved from its own linear equation, so Gauss holds to the reported numerical tolerance: $|R_G/E|\le7.5\times10^{-11}$, σ-residual $\le1.5\times10^{-10}$. ω is set by the Rayleigh quotient, so $V_1\sim10^{-16}$.

* $4\pi C/E-1$ ranges over $-0.182\ldots+0.0089$ across six $(A,s)$.
* In every case it equals $V_2$ to all printed digits.
* The ψ-equation residual is $0.09$–$0.59$.

**b2.** The same Gaussians at an arbitrary $\omega=0.66$ give deviations between $-0.20$ and $+0.14$, equal to $V_2-V_1$.

**b5 — false positive (new in r1; reproduces the reviewer's construction).** Same Gaussians and σ, but ω is tuned so that $4\pi C_{\rm flux}=E$ exactly. Since $E(\omega)=\omega^2I_{f^2}+\text{rest}$, the tuning is $\omega^2=(4\pi C_{\rm flux}-\text{rest})/I_{f^2}$. Then $V_1=V_2\neq0$:

| $A$ | $s$ | tuned ω | $4\pi C/E-1$ | $V_1=V_2$ | ψ-eq residual (rel. $L^2$) |
|---:|---:|---:|---:|---:|---:|
| 0.20 | 2.5 | 0.7815457051 | $-1.1\times10^{-16}$ | $-0.2081$ | 3.03 |
| 0.20 | 3.6 | 0.7869116634 | $-1.1\times10^{-16}$ | $-0.0270$ | 0.44 |
| 0.32 | 2.5 | 0.6728465992 | $-1.1\times10^{-16}$ | $-0.1957$ | 3.12 |
| 0.32 | 3.6 | 0.6402067722 | $-1.1\times10^{-16}$ | $+0.0089$ | 0.15 |
| 0.45 | 2.5 | 0.5449941266 | $0$ | $-0.2231$ | 2.58 |
| 0.45 | 3.6 | 0.5003219822 | $0$ | $-0.0167$ | 0.13 |

* The first row matches the reviewer's value $\omega=0.781546$, $V_{1,2}\approx-0.208$.
* The ratio is satisfied at machine precision by profiles that violate **both** virial identities and the ψ-equation at $O(10^{-2}$–$1)$.
* **[DER]** A Gaussian also fails the ψ-equation asymptotically: $\nabla^2f/f=r^2/s^4-3/s^2$ grows without bound, while $\sigma^2-\omega^2\to1-\omega^2$. So no choice of ω can make it a solution.

**b3.** The true solution with $f\to(1+\varepsilon)f$, σ re-solved and ω re-fitted, gives a deviation that is linear in ε:

| ω | ε = 0.1 | ε = 0.01 | ε = 0.001 |
|---:|---:|---:|---:|
| 0.45 | $-2.91\times10^{-2}$ | $-2.70\times10^{-3}$ | $-2.68\times10^{-4}$ |
| 0.75 | $+9.10\times10^{-3}$ | $+9.93\times10^{-4}$ | $+1.00\times10^{-4}$ |

The ψ-equation residuals are $6.0\times10^{-4}$ (ω = 0.45) and $4.2\times10^{-4}$ (ω = 0.75) at ε = 0.001.

**b4.** The true solution dilated by λ = 1.01 or 1.1, with σ not re-solved, gives $-1.0\times10^{-2}$ to $-1.4\times10^{-1}$.

* Here Gauss fails: $R_G/E\approx-0.02$ (λ = 1.01) to $-0.19$ (λ = 1.1).
* $R_\phi\neq0$ as well, and $V_2\approx0$ because both gradient integrals scale like λ.
* The $V_2-V_1$ column is therefore not a prediction for b4.

**b0.** The unperturbed solutions give $2.7\times10^{-12}$ and $4.9\times10^{-12}$.

**Conclusion (r1, scoped).**

* For the listed perturbation families b1–b4, the ratio deviates by $10^{-4}$–$10^{-1}$, against $\sim10^{-12}$ for solutions. In those cases it is *sensitive*.
* It is **not** a discriminator in general: the b5 family is a constructive counterexample with ratio $=1$ to machine precision.
* The quantities that do discriminate, in every case tested here, are the separate residuals $V_1$, $V_2$, $R_G$, $R_\phi$ and the pointwise field-equation residuals.

*Scope (N3): the spherical M-FLS functional; the specific trial families listed.*

### 3.4 Stationarity (P4) — r1: finite-radius formulation (review F2)

**[DER]** Premises P1, P8, conservation $\partial_\mu T^{\mu\nu}=0$, symmetric $T^{\mu\nu}$; no stationarity. For a fixed ball $B_R$ and $M_2^{(R)}(t)\equiv\int_{B_R}r^2T^{00}\,d^3x$:

$$
\int_{B_R}T^{ii}\,d^3x=\tfrac12\frac{d^2M_2^{(R)}}{dt^2}+\oint_{\partial B_R}\Big[x_jT^{ij}n_i+\tfrac12R^2\,\partial_tT^{0i}n_i\Big]dS .
$$

* **Static check:** the right-hand side reduces to $R\,T^{rr}\cdot4\pi R^2=2\pi C^2/R$, as in §2.6(b).
* **The cutoff is required.** The unregularised moment $\int_{\mathbb R^3}r^2T^{00}$ **diverges** linearly in $R$ for $C\neq0$, because $T^{00}\simeq C^2/(2r^4)$. The r0 statement "$\int T^{ii}=\tfrac12\frac{d^2}{dt^2}\int T^{00}r^2$" without the cutoff was therefore ill-defined and is withdrawn.

**[OQ]** For time-dependent configurations (breathers, radiating perturbations, collisions), several things remain open:

* A time-averaged identity at fixed $R$ follows if $dM_2^{(R)}/dt$ stays bounded. The surface terms then contain radiative fluxes, and the order of the limits $\tau\to\infty$, $R\to\infty$ matters.
* $C$ itself becomes time-dependent and is not defined by a static tail.
* Stationarity is therefore a **sufficient** premise of the proof. Whether a time-averaged version holds for periodic, non-radiating states is not derived here.

**[DER, sketch] Uniform motion.** For a uniformly moving soliton the source $2|\psi|^2\sigma$ is a Lorentz scalar, so $\int 2|\psi|^2\sigma\,d^3x=E_0/\gamma$, where $E_0$ is the rest energy. This is consistent with the report's $S_{\rm eff}\propto M_0\sqrt{1-v^2}$ (line 177). The identity must therefore be stated with the **rest** energy. A careful definition of the "monopole charge" of a moving source (conditionally convergent flux integrals) is not carried out here.

*Scope: classical M-FLS.*

### 3.5 Dimension (P9) — r1: restricted to $d>2$

**[DER]** Take $d>2$ spatial dimensions, where a massless σ has a decaying exterior $\sigma-\sigma_\infty\propto r^{2-d}$ and all surface terms vanish. The same steps give:

* Id. 1 is unchanged.
* Pohozaev gives $(d-2)(I_{\nabla f}+I_{\nabla\sigma})=d(I_Q-I_{\rm int})$, so $I_{\nabla\sigma}=\frac{2}{d-2}I_{\nabla f}$.
* With $\Sigma\equiv\int2|\hat\psi|^2\sigma$ (the flux charge), $\Sigma\sigma_\infty-E=I_{\nabla\sigma}-2I_{\nabla f}=2I_{\nabla f}\frac{3-d}{d-2}$.

This vanishes only for $d=3$, where $\sigma^2|\psi|^2$ is classically marginal. That is consistent with the trace route, where the scale invariance is specific to $3+1$ dimensions.

For $d\le2$ the massless exterior does not decay (logarithmic or linear), the formula's division by $d-2$ is meaningless, and nothing is claimed. Not checked numerically. *Scope: the M-FLS Lagrangian continued to $d>2$ spatial dimensions, assuming localized solutions exist (not established).*

---

## 4. Independent numerical check (spherical branch, $\alpha_b=m_\sigma=0$)

**Method** (details in `sim/lab/c1_virial/README.md`):

* fixed-ω BVP in $u=rf$, $w=r(\sigma-1)$;
* 4th-order Numerov discretisation with Newton iteration;
* Simpson quadrature with 4th-order finite-difference gradients;
* no code shared with `sim/e7_radial.cpp`.

**Development history (r0).**

* An initial version used $v=r\sigma$. It showed a round-off floor of about $2\times10^{-10}$, caused by cancellation in $r v'-v$ at large $r$.
* A loose Newton stopping rule left an h-independent floor.
* Both were fixed before the r0 runs.
* **Reproducibility note (r1):** that superseded source and the temporary edit script used to convert it no longer exist. Those intermediate r0 runs are **not reproducible**, as the reviewer confirmed. Only the final source is evidence for any number in this memo.

The r1 code adds diagnostics (separate residuals, the b5 control, the pointwise trace check). The previously committed outputs `family.csv`, `convergence.csv`, `alpha_b_control.csv`, `boundary_term.csv`, `msigma_control.csv`, `psi_tail.csv` and `compare_report_table.csv` are **byte-identical** to r0; their hashes are unchanged in `SHA256SUMS.txt`.

**[NUM] Same problem as the report.** At the five ω values printed in report table §4.1, the solver reproduces $f(0)$, $\sigma(0)$, $R_{\rm rms}$, $\tilde Q$, $\tilde E$ and $\tilde E/\tilde Q$ to all printed digits. There are two exceptions:

* $\sigma(0)=0.6804$ vs 0.6805 at ω = 0.82982;
* $E/Q=0.9820$ vs 0.9821 at ω = 0.94858.

Both are attributable to the 5-decimal rounding of ω; the historical code itself prints 0.98205. $C_1=2.0180$ and $C_2=3.4742$ match report line 218 (2.018, 3.474). Command: `sh sim/lab/c1_virial/run_all.sh` → `compare_report_table.csv`.

**[NUM] Family at $h=0.01$** (`family.csv`):

| ω | $R$ | $\tilde E$ | $\tilde Q$ | $C$ (flux at $R$) | $4\pi C/E-1$ | $V_1$ | $V_2$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.30 | 48 | 81.29836254 | 165.76498020 | 6.469518131705 | $9.4\times10^{-13}$ | $1.1\times10^{-12}$ | $1.3\times10^{-12}$ |
| 0.45 | 48 | 47.03961818 | 70.44014704 | 3.743293877317 | $2.7\times10^{-12}$ | $2.9\times10^{-12}$ | $3.4\times10^{-12}$ |
| 0.60 | 56 | 30.34067757 | 37.97894778 | 2.414434405815 | $4.4\times10^{-12}$ | $3.6\times10^{-12}$ | $3.9\times10^{-12}$ |
| 0.75 | 64 | 19.66388289 | 22.00061310 | 1.564802080776 | $4.9\times10^{-12}$ | $2.1\times10^{-12}$ | $2.1\times10^{-12}$ |
| 0.90 | 96 | 10.69758264 | 11.10318194 | 0.851286578042 | $7.6\times10^{-13}$ | $2.6\times10^{-13}$ | $2.4\times10^{-13}$ |

Here $V_1$ and $V_2$ are reported **separately**, because the ratio alone is not a certificate (§3.3).

**[NUM] C-extraction consistency.** For ω ≥ 0.45 the following agree with $C_{\rm flux}(R)$ to $\le3\times10^{-12}$ relative:

* the flux at $R/2$ and at $3R/4$;
* the one-parameter fit $\sigma=1-C/r$ on $[R/2,R]$;
* the free-$a$ fit $\sigma=a-C/r$;
* the Gauss source integral $\frac1{4\pi}\int2f^2\sigma$.

For ω = 0.30 the flux at $3R/4$ and the source integral also agree to $10^{-12}$. The tail-sensitive extractions do worse, because the ψ-tail is still not negligible at $r\approx24$ (see the tail remark below):

* the one-parameter fit differs by $6\times10^{-11}$;
* the free-$a$ fit differs by $4\times10^{-10}$, with $|a-1|=7.2\times10^{-11}$;
* the flux at $R/2=24$ differs by $3.6\times10^{-8}$.

**Two caveats on independence (r1).**

* All extractions use the same solved profile and the same imposed exterior normalisation.
* $\sigma_\infty=1$ is imposed by the boundary condition $w'(R)=0$ (COMPUTATIONAL), so $a\approx1$ is a consistency check only.

**Minor correction to the stated ψ-asymptotics (report line 139).** **[DER]** With $\sigma=1-C/r$ in the exterior, $u=rf$ obeys $u''=(\kappa^2-2C/r+C^2/r^2)u$ with $\kappa=\sqrt{1-\omega^2}$.

* This is a Coulomb-type equation, so $f\propto r^{C/\kappa-1}e^{-\kappa r}$ rather than $e^{-\kappa r}/r$. For ω = 0.3 the power-law prefactor is $\approx r^{5.8}$.
* The decay is still exponential at any rate $\kappa'<\kappa$, so P5a (r1 wording) holds and no identity is affected.
* The exterior corrections to $\sigma=1-C/r$ are $O(r^{2C/\kappa-2}e^{-2\kappa r})$ rather than $O(e^{-2\kappa r})$.

**[NUM]** The local exponent $p(r)=r(u'/u+\kappa)$ approaches $C/\kappa$:

* ω = 0.30: $p=6.706$ at $r=24$, vs $C/\kappa=6.782$;
* ω = 0.60: $3.024$ at $r=28$, vs $3.018$;
* ω = 0.90: $1.981$ at $r=48$, vs $1.953$.

Each shows an $O(1/r)$ drift. Command: `sh sim/lab/c1_virial/run_all.sh` → `data/lab/c1_virial/psi_tail.csv`. *Scope (N3): spherical branch.*

**[NUM] Step-size convergence** (`convergence.csv`; $|4\pi C/E-1|$ at default $R$):

| ω | $h=0.08$ | $0.04$ | $0.02$ | $0.01$ | ratio 0.08/0.04 | 0.04/0.02 | 0.02/0.01 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.30 | $3.850\times10^{-9}$ | $2.408\times10^{-10}$ | $1.441\times10^{-11}$ | $9.41\times10^{-13}$ | 16.0 | 16.7 | 15.3 |
| 0.45 | $9.593\times10^{-9}$ | $6.001\times10^{-10}$ | $3.721\times10^{-11}$ | $2.69\times10^{-12}$ | 16.0 | 16.1 | 13.8 |
| 0.60 | $1.238\times10^{-8}$ | $7.734\times10^{-10}$ | $4.813\times10^{-11}$ | $4.42\times10^{-12}$ | 16.0 | 16.1 | 10.9 |
| 0.75 | $7.500\times10^{-9}$ | $4.682\times10^{-10}$ | $2.825\times10^{-11}$ | $4.94\times10^{-12}$ | 16.0 | 16.6 | 5.7 |
| 0.90 | $9.663\times10^{-10}$ | $6.064\times10^{-11}$ | $3.986\times10^{-12}$ | $7.62\times10^{-13}$ | 15.9 | 15.2 | 5.2 |

**r2 wording (review R2).**

* Over the first three resolutions ($h=0.08\to0.04\to0.02$) the convergence is clean 4th order: successive ratios 15.2–16.7, against $2^4=16$.
* The last refinement ($0.02\to0.01$) does **not** consistently show a factor of 16. The ratios are 15.3, 13.8, 10.9, 5.7 and 5.2.
* At $h=0.01$ the deviations ($0.8$–$4.9\times10^{-12}$) are reported separately. They are consistent with a floor of a few $\times10^{-12}$ from round-off and quadrature. That floor is plausible but was not separately diagnosed, so it is not claimed as established.
* The r1 phrase "clean $h^4$ over $h=0.08\to0.01$" overstated this and is withdrawn.

The deviation tracks $V_1$ and $V_2$, i.e. it is the discretisation error of the virial identities until the floor is reached.

**[NUM] Truncation radius** ($h=0.02$, $R\in\{0.75,1,1.5,2\}R_0$): $|4\pi C/E-1|$ changes by $\le5\times10^{-12}$ across R at fixed $h$. Examples:

* ω = 0.45: $3.72$–$3.87\times10^{-11}$;
* ω = 0.90: $2.97$–$7.2\times10^{-12}$.

**Result.** **[NUM]** $4\pi C/E=1$ holds on the spherical branch for ω ∈ {0.30, 0.45, 0.60, 0.75, 0.90} to $<5\times10^{-12}$. $V_1$ and $V_2$ are individually $<4\times10^{-12}$. The residual converges as $h^4$ over $h=0.08\to0.02$, reaches a floor of a few $\times10^{-12}$ at $h=0.01$, and is R-independent to $\le5\times10^{-12}$. There is **no disagreement beyond the converged discretisation error.**

This is a **computational demonstration** of the theorem of §2 on an accurately solved branch. It is not independent physical evidence. *Scope (N3): spherical stationary M-FLS ground-state branch (nodeless f), ω ∈ [0.3, 0.9], double precision.*

---

## 5. Is the historical `4pi*C/E = 1.000000` a discriminating test?

**What the historical code computes** (`sim/e7_radial.cpp:255–311`):

* $C$ is the **flux** $r_{\rm end}^2\sigma'(r_{\rm end})$, taken from the RK4 state.
* $E$ is a trapezoidal sum of the four integrands, using the RK4 derivatives, plus the analytic σ-gradient tail $2\pi C^2/R$.
* The integration stops at the first of three exits (lines 246–253): $f<10^{-11}f(0)$, $f$ changing sign, or $f$ turning up ($f'>0$).
* $\sigma_\infty$ is read off and the profile is rescaled to $\sigma_\infty=1$.

**[DER] Assessment.** Gauss ($4\pi C=\int2f^2\sigma$), Id. 1 and the Pohozaev identity are all exact integral consequences of the ODEs **for any ODE trajectory**, once the explicit surface terms at $r_{\rm end}$ are included (§§2.1–2.3). Of those surface terms:

* the σ-term $-2\pi C^2/r_{\rm end}$ is cancelled **exactly** by the analytic tail the code adds to $I_{\nabla\sigma}$ (line 301);
* the f-terms are $\propto r_{\rm end}^3\,(f'^2,\ \omega^2f^2,\ \sigma^2f^2)$ and $r_{\rm end}^2ff'$ at $r_{\rm end}$.

**Qualification of the stopping rule (r1, review F4).** The stopping rule does **not** bound $f'$, and on an arbitrary trajectory it does not make the f-terms negligible:

* A sign-crossing exit has $f\approx0$ but $f'\neq0$, leaving an $r_{\rm end}^3f'^2$ term.
* A turn-up exit has $f'\approx0$ but $f$ possibly not small.
* The f-terms are negligible only for trajectories close to the bisected solution, where both $f$ and $f'$ are exponentially small at $r_{\rm end}$. The historical code's bisection on $f(0)$ is designed to produce such trajectories.

Hence, for a **well-tuned** decaying trajectory, the printed ratio equals 1 up to:

1. RK4 and trapezoid discretisation error;
2. the residual f-surface terms at $r_{\rm end}$;
3. coding errors in the integrands (e.g. a missing ½ in $I_{\nabla\sigma}$, a wrong factor in $E$).

**What this means:**

* The printed `1.000000` (six decimals, i.e. $|{\rm dev}|<5\times10^{-7}$) is a **numerical-consistency and implementation check**. It is not independent empirical confirmation of $M_g=M_i$ beyond the analytic theorem.
* It **cannot** fail for a correctly coded, accurately integrated, decaying solution, because the identity is a theorem for such solutions.
* The same holds for the printed `I_ds/(2I_df)` and `I_Q/(I_df+I_int)` columns.

**Refinement of the task premise.** The task says that "only the scaling identity is actually tested". This audit refines it: **neither** the Gauss step **nor** the scaling step is tested as physics, since both are automatic for ODE solutions. What *is* tested is the code's energy functional and quadrature.

**How good is that test? (r1, F1)**

* For the perturbation families of §3.3 (b1–b4), the same ratio is sensitive at $10^{-4}$–$10^{-1}$.
* The ratio is a single combination $(R_G+R_\phi)/E+V_2-V_1$. It has demonstrated **false positives** (b5), so a value of 1 does not certify that a profile is a solution.
* The historical code also prints `I_ds/(2I_df)` and `I_Q/(I_df+I_int)`. These separate $V_2$ and $V_1$, so taken together its printed columns are more informative than the ratio alone. For ODE trajectories, however, all of them are automatic up to the items listed above.

The report's wording "**[F]** Tačan EP odnos … na svih šest decimala" (line 213) should therefore be read as "numerical confirmation that the computed profiles satisfy the analytic identity". The six decimals across a 16.5× mass range carry no evidential weight beyond §2.

*Scope (N3): the historical spherical shooting code and its printed diagnostics.*

---

## 6. Literature positioning and classification

| component | status |
|---|---|
| Derrick scaling / Pohozaev identity for stationary finite-energy fields | **[EST]** standard, attributed to [R1] (metadata only; content **not** retrieved); re-derived in §2.2 with its boundary term, so no claim here rests on [R1]'s content |
| $\int T^{ij}d^3x=0$ for stationary localized systems (Laue) | **[EST]** [R6] §1.5, Eqs. (17)–(20), Theorem 1 (retrieved): symmetric $T$ on Minkowski space, $\partial_0T=0$ in a global affine chart, Σ the hyperplane $x^0=0$; sufficient condition: conservation plus $T|_{\partial\Sigma}=0$ or fall-off like $r^{-(3+\varepsilon)}$. Original [R2] not retrieved. Re-derived for M-FLS in §2.6(b) |
| Trace-sourced scalar gravity | **[EST]** Nordström theory in Einstein–Fokker form, with the curvature scalar sourced by the matter trace: [R3] (not retrieved by the author; the reviewer reports its Eq. (5a)). Trace field equation and an exact $M_g=M_{\rm in}$ check for a constant-density star: [R7] Eq. (8.4), §VI Eqs. (6.10)–(6.12) (retrieved). The general $M_{\rm in}$ normalisation in [R7] Eqs. (9.17)–(9.19) is fixed by matching to §VI, not by a Laue argument |
| Massless-hair FLS Q-balls with $\xi\simeq1-C/r$ | **[EST]** model and Coulomb tail: [R5] Eq. (1) (Lagrangian), Eq. (6) (energy $E$), Eq. (7) (charge $Q$), Eq. (8) (radial equations), Eq. (10) (tail) (retrieved); spinning solutions with massless hair, [R5] §III. Original FLS model: [R4] (metadata only) |
| Explicit identity $4\pi C\sigma_\infty=E$ (or $8\pi C_\xi\xi_\infty=E$) for massless FLS Q-balls | **not found in [R5]**, which states no virial identity and no $C$–$E$ relation; it gives only the heuristic $C=\sqrt{Q/2}$ for large Q-balls. Other literature was not searched exhaustively. **Unknown whether novel.** |
| On-shell $T^\mu{}_\mu=-\tfrac12\Box\sigma^2-\Box|\psi|^2$ (scale invariance gives a boundary-flux charge) | **[DER]** here, and checked pointwise numerically (§2.6(a′)). The general mechanism (classically scale-invariant theories have a total-derivative trace) is textbook-standard, but no source was retrieved this session, so no citation is given |

**[DER] Classification: reformulation of established results.** This classification is a judgement supported by the derivations in §2.6, not a literature fact.

* The boxed M-FLS identity is a model-specific instance of von Laue's theorem ([R6], Theorem 1) combined with the classical scale invariance of the M-FLS action. Together these make the integrated trace equal to a boundary flux of the scalar's Coulomb tail.
* This is a Nordström-type trace-sourcing mechanism realised at the level of the integrated scalar charge.
* The numerics in this audit and in the historical code are a **computational demonstration** of that theorem, not independent evidence.
* Whether the explicit statement $4\pi C\sigma_\infty=E$ for massless FLS Q-balls has appeared before is **unknown**. **No novelty is claimed.**

*Scope (N3): classical M-FLS model; this classification says nothing about other candidate models or the foundational hypothesis.*

---

## 7. Model-assumptions register (neutrality standard §3)

### Model assumptions register — M-FLS stationary solitons (report §3.2–3.3; `sim/lab/c1_virial/c1_virial.cpp`)

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Two continuous classical fields $(\sigma,\psi)$, U(1) on ψ; σ massless with $\sigma(\infty)=1$; coupling $\sigma^2|\psi|^2$ | `IMPOSED` | report lines 31–34, 52–55 |
| Mathematical model | Lagrangian of §1; stationary sector $\psi=e^{-i\omega t}\hat\psi$; charge convention $Q=2\omega I_{f^2}$ (§1); deformations $\alpha_b$, $m_\sigma$ used only as broken-premise controls | `IMPOSED` (controls: `IMPOSED`, test-only) | report §3.1–3.3; this memo §1, §3 |
| Discretization | Uniform radial grid, Numerov (4th order), Simpson, 4th-order FD gradients and second derivatives; $h\in\{0.08,\ldots,0.01\}$ | `COMPUTATIONAL` (influence quantified: $h^4$, §4) | `c1_virial.cpp` |
| Regulator / cutoff | Truncation radius $R$ with analytic $1/r$ σ-tail beyond $R$ | `COMPUTATIONAL` (R-sensitivity $\le5\times10^{-12}$) | §4 |
| Boundary conditions | $u(0)=w(0)=0$; $u(R)=0$; $w'(R)=0$ (σ = 1 − C/r exterior; enforces $\sigma_\infty=1$); pure Yukawa BC for $m_\sigma>0$ (finite-R approximation, §3.2) | `COMPUTATIONAL` + `IMPOSED` ($\sigma_\infty=1$ normalisation) | `c1_virial.cpp` |
| Other numerical choices | IEEE double; Newton to round-off floor, accept at ODE residual $<10^{-9}$; ω-continuation from a Gaussian guess at ω = 0.66; nodeless check; deterministic (no seeds) | `COMPUTATIONAL` | `c1_virial.cpp` |
| Excitation ladder X0–X5 | X0: spherical stationary ansatz for numerics (identity derived without it) · X1: existence of the spherical branch for ω ∈ [0.3, 0.9], numerically constructed here (consistent with report table) · X2: not addressed · X3/X4/X5: not addressed (not part of this audit) | mixed | §§2.5, 4 |
| Geometric facets | dimensionality 3+1: `IMPOSED` (the identity fails for $d>2$, $d\neq3$, conditional on existence, §3.5) · topology $\mathbb R^3$: `IMPOSED` · background flat Minkowski: `IMPOSED` · effective metric: not addressed | mixed | §1, §3.5 |
| Result type | Derivation under sufficient premises P1–P5, P8, P9 + computational demonstration on the spherical branch + broken-premise counterexamples + one negative result on the ratio diagnostic (false positives) | | |
| Scope sentence (N3) | "The identity $4\pi C\sigma_\infty=E$ holds for stationary solutions of the classical M-FLS model on flat $\mathbb R^{1,3}$ with $\alpha_b=m_\sigma=0$ that satisfy the sufficient fall-off P5a/P5b; it was verified numerically on the spherical branch for ω ∈ [0.3, 0.9] to $<5\times10^{-12}$." | | |

---

## 8. Claims register

Unless stated otherwise, every NUM entry's command is `sh sim/lab/c1_virial/run_all.sh`.

| # | Statement | Label | Evidence | Scope (N3) |
|---|---|---|---|---|
| 1 | Report §3.3 identities 1–3 and the boxed equality are reproduced step by step; no gap. | DER | §§2.1–2.3 | classical M-FLS, sufficient premises P1–P5, P8, P9 |
| 2 | Finite-ball Pohozaev defect is $-2\pi C^2/R$; the report's "$-4\pi C^2/R$" matches the first-variation flux magnitude; immaterial. | DER + NUM | §2.2; `boundary_term.csv` | spherical branch, ω = 0.45, 0.75 |
| 3 | Spherical symmetry is not needed. | DER | §2.5 | stationary M-FLS solutions with P5a/P5b; existence of non-spherical ones not established |
| 4 | $T^\mu{}_\mu=-\tfrac12\Box\sigma^2-\Box|\psi|^2$ and $s\Box\sigma=-T^\mu{}_\mu-\tfrac12\Box\phi^2-\Box|\psi|^2$ on shell; with Laue this gives $E=4\pi C\sigma_\infty$. | DER + NUM (pointwise local form) | §2.6; `trace_local.csv` | classical M-FLS in 3+1D, stationary; pointwise check spherical, $s=1$ |
| 5 | The Derrick step equals Laue's $\int T^{ii}=0$ for this system. | DER | §2.6 | as 4 |
| 6 | $\alpha_b\neq0$: $E-4\pi C=2\alpha_bI_{f^2}$ exactly; confirmed to $3\times10^{-12}$. | DER + NUM | §3.1; `alpha_b_control.csv` | spherical branch, $\alpha_b=0.01$, $\hat\omega\in[0.3,0.9]$ |
| 7 | The report/code TEST 1B mapping uses a wrong $I_{f^2}$ scaling; correct values are 0.9562, 0.9871 and η = 3.181e-2 (not 0.9566, 0.9873, 3.15e-2); qualitative conclusion unchanged. | DER + NUM | §3.1 | TEST 1B only |
| 8 | $m_\sigma\neq0$: $C_\infty=0$; source integral $\Sigma=E-2I_m$; confirmed to $10^{-11}$. | DER + NUM | §3.2; `msigma_control.csv` | ω = 0.6, spherical; pure-Yukawa outer BC |
| 9 | For perturbation families b1–b4 the ratio deviates by $10^{-4}$–$10^{-1}$; the bookkeeping identity dev $=(R_G+R_\phi)/E+V_2-V_1$ holds. | NUM (+ DER for the identity) | §3.3; `nonsolution_controls.csv` | listed trial families only |
| 9b | **Negative result:** the ratio has false positives. Tuned Gaussians (b5) give $|4\pi C/E-1|\le1.1\times10^{-16}$ while $V_1=V_2\in[-0.22,+0.009]$ and the ψ-equation residual is $0.13$–$3.1$. The ratio is not a solution certificate. | NUM + DER | §3.3; `nonsolution_controls.csv` | spherical M-FLS functional, six Gaussian trials |
| 8b | (r2) Deformed on-shell traces: $T^\mu{}_\mu=-\tfrac12\Box\sigma^2-\Box|\psi|^2-2\alpha_b|\psi|^2$ (bare mass) and $\ldots-m_\sigma^2\phi(1+\phi)$ (massive σ). Pointwise residual $\le4.8\times10^{-11}$ at $h=0.01$, shrinking under refinement in the core. The opposite signs proposed in review R1 leave an $h$-independent residual equal to twice the correction. | DER + NUM | §3.1, §3.2; `trace_deformed.csv` | spherical branch; $\alpha_b=0.01$ at $\hat\omega\in\{0.45,0.75\}$; $m_\sigma\in\{0.1,0.3\}$ at ω = 0.6 |
| 10 | Independent solver: $|4\pi C/E-1|<5\times10^{-12}$, $V_1,V_2<4\times10^{-12}$ individually, ω ∈ {0.3, …, 0.9}. Convergence is $h^4$ over $h=0.08\to0.02$ (ratios 15.2–16.7). The last step $0.02\to0.01$ gives ratios 5.2–15.3, consistent with a few-$10^{-12}$ floor. R-independent to $\le5\times10^{-12}$. | NUM | §4; `family.csv`, `convergence.csv` | spherical ground-state branch |
| 11 | The historical 1.000000 is an implementation-consistency check for well-tuned decaying trajectories, not independent evidence; the stopping rule does not by itself bound the f surface terms. | DER | §5 | `sim/e7_radial.cpp` TEST 1 |
| 12 | For $d>2$, $\Sigma\sigma_\infty-E=2I_{\nabla f}(3-d)/(d-2)$, so the identity requires $d=3$ in that range. | DER | §3.5 | M-FLS continued to $d>2$; existence not established; not checked numerically |
| 13 | Classification: reformulation of established results (Laue + scale invariance / Nordström-type trace coupling at the integrated-charge level); unknown whether novel. | DER (positioning judgement) | §6 | classical M-FLS only |
| 14 | Laue's theorem: for a symmetric $T$ on Minkowski space, stationary in a global affine chart, the integrals $\int_\Sigma T^{\mu m}$ over the hyperplane $x^0=0$ vanish if $T$ is conserved and falls off like $r^{-(3+\varepsilon)}$ (or vanishes on $\partial\Sigma$). | EST | [R6] §1.5, Eqs. (17)–(20), Thm 1 | as cited |
| 14b | Nordström theory is sourced by the matter trace; $M_g=M_{\rm in}$ holds exactly for a constant-density star. | EST | [R3] (not retrieved by author), [R7] Eq. (8.4), §VI | as cited |
| 15 | Spinning massless-hair FLS Q-balls satisfy $4\pi C\sigma_\infty=E$ (§1 normalisation), or $E=8\pi C_\xi\xi_\infty$ ([R5] normalisation). | CC | §2.5, §2.6 | conditional on existence, P4, P5a/P5b; numerical confirmation is OQ |
| 16 | The ψ-tail is $f\propto r^{C/\kappa-1}e^{-\kappa r}$ (Coulomb-type), not $e^{-\kappa r}/r$ as in report line 139; no identity is affected. | DER + NUM | §4; `psi_tail.csv` | spherical branch, ω ∈ {0.3, 0.6, 0.9} |
| 17 | $\partial E/\partial s|_Q=4\pi C$ on differentiable massless-σ branches (including $\alpha_b\neq0$); report line 55's first equality holds at $\sigma_0=1$. | DER | §2.6 third route | classical M-FLS; not tested numerically; not applicable to $m_\sigma>0$ |
| 18 | Finite-radius tensor virial identity; the unregularised second moment diverges for $C\neq0$. | DER | §3.4 | conserved symmetric $T$; time-dependent consequences OQ |

---

## 9. Open questions

1. **[OQ]** Numerical check of $4\pi C\sigma_\infty=E$ on non-spherical (axisymmetric, spinning) stationary solutions, e.g. those of [R5]. This needs a 2D solver.
2. **[OQ]** Time-dependent configurations. Is there a time-averaged identity for periodic non-radiating states, using the finite-R identity of §3.4? How should the scalar monopole of a moving or radiating source be defined?
3. **[OQ]** Literature: has the explicit relation (scalar charge × asymptotic value = energy) for massless-hair FLS Q-balls, or for dilaton-coupled solitons in general, been published? The search was limited to [R5].
4. **[OQ]** Whether local (not just integrated) Nordström equivalence of the σ-sector holds, and its relation to the report's 1PN claim (lines 174–190). This is out of scope here.
5. **[OQ]** A rigorous necessity statement for P4/P5 (e.g. explicit stationary-but-slowly-decaying or non-stationary counterexamples). This memo establishes sufficiency only.
6. **[OQ]** Review state. Two Codex cross-provider reviews (of r0 and r1) are recorded in §12. Still outstanding: review of this r2 revision, in particular of the R1 rebuttal; the fresh-Claude same-provider review specified by the task; and the project gates on an exact PR head.

---

## 10. References

**Column meanings (r2, review R3).**

* `verified (author)` means the author retrieved the source, or the stated part of it, in an author session of this task. *r2* marks retrieval in the r2 session (2026-12-01); *r1* marks retrieval in the r1 session.
* `reviewer retrieval` records what the Codex r1 review (§12.3) reports having retrieved **independently**. It is the reviewer's evidence, not the author's, and it does not change the author's flag.

| id | citation | identifier | verified (author) | reviewer retrieval (Codex, r1 review) | what was checked by the author |
|---|---|---|---|---|---|
| R1 | G. H. Derrick, "Comments on Nonlinear Wave Equations as Models for Elementary Particles", J. Math. Phys. **5**(9), 1252–1254 (1964) | doi:10.1063/1.1704233 | **false** | full text did not resolve | DOI redirect to AIP seen (r0); the AIP page was refused by the proxy again in r2; no content checked |
| R2 | M. Laue, "Zur Dynamik der Relativitätstheorie", Ann. Phys. **340**(8), 524–542 (1911) | doi:10.1002/andp.19113400808 | **false** | full text did not resolve | not retrieved (Wiley refused by proxy); content claims rest on [R6] |
| R3 | A. Einstein, A. D. Fokker, "Die Nordströmsche Gravitationstheorie vom Standpunkt des absoluten Differentialkalküls", Ann. Phys. **349**(10), 321–328 (1914) | doi:10.1002/andp.19143491009 | **false** | retrieved (Augsburg scan); Eq. (5a) reported as the trace-sourced field equation | not retrieved by the author; the Augsburg scan was refused by the proxy again in r2 |
| R4 | R. Friedberg, T. D. Lee, A. Sirlin, "Class of scalar-field soliton solutions in three space dimensions", Phys. Rev. D **13**(10), 2739 (1976) | doi:10.1103/PhysRevD.13.2739 | **true** (metadata only, r2) | APS abstract and metadata | r2: APS abstract page retrieved; title, authors, volume 13, issue 10, first page 2739 and date 15 May 1976 confirmed. The end page (2761 in r0/r1) is not shown on that page and was dropped. No content used |
| R5 | V. Loiko, I. Perapechka, Ya. Shnir, "Q-balls without a potential", Phys. Rev. D **98**, 045018 (2018), doi:10.1103/PhysRevD.98.045018 | arXiv:1805.11929 | **true** (r1, r2) | Eqs. (1), (6)–(8), (10), §III | ar5iv HTML: Lagrangian Eq. (1); **energy $E$ Eq. (6)**; **Noether charge $Q=8\pi\omega\int r^2Y^2dr$ Eq. (7)**; radial eqs. Eq. (8); tail $X\sim1-C/r+O(r^{-2})$ Eq. (10). No virial or $C$–$E$ relation; heuristic $C=\sqrt{Q/2}$ for large Q-balls only; spinning solutions with massless hair, §III. Journal reference and DOI re-checked on the arXiv abstract page in r2. *Note on R3's request "list R5 Eq. (7) for energy":* in the retrieved rendering Eq. (7) is the charge and Eq. (6) the energy, so both are listed |
| R6 | D. Giulini, "Laue's Theorem Revisited: Energy-Momentum Tensors, Symmetries, and the Habitat of Globally Conserved Quantities", Int. J. Geom. Methods Mod. Phys. **15**, 1850182 (2018) | arXiv:1808.09320 | **true** (r1, r2) | Theorem 1, Eqs. (17)–(20) | ar5iv HTML (r2): §1.5 Theorem 1. Hypotheses: symmetric $T$ on Minkowski space (symmetry assumed throughout, §1.1); a global affine chart with $\partial T^{\alpha\beta}/\partial x^0=0$; Σ the hyperplane $x^0=0$ or a bounded subdomain. Sufficient condition: conservation plus $T|_{\partial\Sigma}=0$ or fall-off like $r^{-(3+\varepsilon)}$. Eqs. (17)–(20). The journal reference comes from the r0 session's metadata and was not re-checked (the r2 PDF fetch returned undecodable binary) |
| R7 | N. Deruelle, "Nordström's scalar theory of gravity and the equivalence principle", arXiv:1104.4608 (2011); DOI listed on arXiv 10.1007/s10714-011-1247-x | arXiv:1104.4608 | **true** (r1) | §§VI, VIII, IX.C | ar5iv HTML: trace field equation Eq. (8.4); §VI constant-density star, Eqs. (6.10)–(6.12), exact $M_g=M_{\rm in}$; §IX.C Eqs. (9.17)–(9.19), with $\alpha=-2$ fixed by matching to §VI; no Laue argument. Equation numbers are as rendered by ar5iv. Not re-fetched in r2 |
| R8 | G. W. Gibbons, R. Kallosh, B. Kol, "Moduli, Scalar Charges, and the First Law of Black Hole Thermodynamics", Phys. Rev. Lett. **77**, 4992–4995 (1996) | arXiv:hep-th/9607108 | **true** (abstract only, r1) | abstract and Eq. (2) | abstract: scalar-charge terms in the first law when moduli vary; used only as a structural analogy (§2.6). Not re-fetched in r2 |

---

## 11. Reproduction

```sh
sh sim/lab/c1_virial/run_all.sh     # ~5 s; writes data/lab/c1_virial/* and SHA256SUMS.txt
```

* Toolchain: Apple clang 21.0.0 (arm64-apple-darwin25.6.0).
* Verify with `shasum -a 256 -c data/lab/c1_virial/SHA256SUMS.txt`. Since r2 the toolchain line in that file is a `#` comment, so the check no longer emits a malformed-line warning.
* r2 added `trace_deformed.csv`. All r1 outputs except `run_log.txt` are byte-identical (same hashes), and two consecutive r2 runs gave identical outputs.
* All [NUM] statements above come from this single command; the per-file mapping is given in each statement.
* The historical code is compiled to a scratch binary (`sim/lab/c1_virial/build/`, not committed) and run unmodified. Its output is `data/lab/c1_virial/e7_radial_reference_output.txt`; its hash is unchanged from r0.

---

## 12. Review record

### 12.1 Review r0 → verdict *revise* (Codex, cross-provider)

* **Reviewer:** Codex (`_reviewer: codex`, `_independence: cross-provider`). This is cross-provider evidence on the r0 memo. It is **not** the fresh-Claude same-provider review named in the task.
* **What the reviewer reproduced:**
  * `sh sim/lab/c1_virial/run_all.sh`, with byte-identical hashes;
  * the historical code's output digest;
  * the `debug` run at ω = 0.66;
  * a tuned Gaussian false positive, run from a scratch copy.
* **What the reviewer could not reproduce:** the superseded r0 intermediates.
* **Dispositions:**
  * identities 1–3, spherical-symmetry independence and the α_b control: supported or supported with caveats;
  * "every premise is necessary": **unsupported**;
  * "the diagnostic separates solutions from non-solutions" in general: **false**.

### 12.2 Author response (r1)

| finding | response |
|---|---|
| F1 (ratio has false positives) | **Accepted.** b5 control added and reproduced (§3.3), matching the reviewer's numbers. Separate residuals $V_1,V_2,R_G,R_\phi$ and pointwise field-equation residuals added. Bookkeeping identity stated. Discrimination claim scoped to b1–b4. §5 and claim 9/9b rewritten. |
| F2 (premises: sufficiency vs necessity; decay; d; time dependence) | **Accepted.** P5 restated as sufficient, with differentiated fall-off (P5a/P5b) and $\kappa'<\kappa$. The derivation of P5b from P5a is sketched. Premise table reworded (no necessity claims). Stationarity stated as sufficient. Dimension formula restricted to $d>2$. Time-dependent virial identity rewritten with a finite-R cutoff, and the divergence of the bare second moment noted (§3.4). |
| F3 (local trace-source form; normalisation; first-law scope) | **Partly accepted.** Accepted: the missing factor $s$ (now $s\Box\sigma=\ldots$); the line-55 comparison corrected (holds at $\sigma_0=1$); first-law scope restricted to admissible differentiable massless-σ branches; Nordström comparison restricted to the integrated charge. **Not accepted: the two sign changes.** The algebra $\Box\sigma^2=2s\Box\sigma+\Box\phi^2$ gives $s\Box\sigma=-T-\tfrac12\Box\phi^2-\Box|\psi|^2$. A pointwise finite-difference check (`trace_local.csv`) gives residual $\le4\times10^{-12}$ for this form and $O(0.1)$, $h$-independent, for the reviewer's form. Integrated quantities cannot distinguish the two, which is why the Laue result was unaffected either way. |
| F4 (conventions, stopping rule, Yukawa matching, tolerance wording) | **Accepted.** Charge convention declared (§1). Historical stopping-rule caveat added (§5). Yukawa matching qualified (§3.2). "To the reported numerical tolerance" used for the Gaussian σ solve, with the numbers given. |
| F5 (reference locators, attribution, labels) | **Accepted with modification.** Re-retrieved [R5], [R6], [R7], [R8] this session with locators. [R3] could not be retrieved by the author (proxy refused) and stays `verified: false`, with the reviewer's Eq. (5a) report recorded as the reviewer's evidence. The [R7] attribution is narrowed: Deruelle fixes the $M_{\rm in}$ normalisation by matching to a star example, not by a Laue argument. Spinning identity relabelled CC. Positioning labelled DER (judgement). Every NUM carries its command. |
| F6 (review record; gates) | **Accepted.** Recorded here. The fresh-Claude review, re-review of r1, and `make verify` / replay / stage0 gates on an exact PR head remain outstanding. They were not run, because no PR head exists in this sanitized snapshot. |

### 12.3 Review r1 → verdict *revise* (Codex, cross-provider)

* **Reviewer:** Codex (`_reviewer: codex`, `_independence: cross-provider`). This is **cross-provider evidence on the r1 memo** (review R4). It is not the fresh-Claude same-provider review named in the task.
* **What the reviewer reproduced:**
  * `sh sim/lab/c1_virial/run_all.sh`, exit 0, with all regenerated artifacts matching the applied patch;
  * `shasum -a 256 -c data/lab/c1_virial/SHA256SUMS.txt`: 15 hashes passed, plus one malformed-line warning from the plain-text toolchain line;
  * `git apply --reverse --check .lab/PATCH.diff`: exit 0, with all patch entries inside the three scope paths and no frozen files touched.
* **What the reviewer did not run:** `make verify`, `make replay-check` and `make stage0-verify`. The snapshot has no Git head (`git rev-parse HEAD` exited 128).
* **Independent re-derivations by the reviewer:** identities 1–3; the dilation and Pohozaev fluxes; Gauss; the undeformed trace; the bare-mass mapping; the finite-R tensor virial identity; the dimensional coefficient.
* **Additional control from the reviewer:** a nonstationary initial datum ($\psi=0$, $\partial_t\psi=e^{-r^2}$, σ = 1) with $E=(\pi/2)^{3/2}$ and zero σ flux. This shows the instantaneous identity cannot hold for arbitrary nonstationary data. **[DER], recorded as the reviewer's; consistent with §3.4.** The time-averaged question stays [OQ].
* **Dispositions:** the undeformed identity, the trace + Laue route, and spherical-symmetry independence are *supported*. The deformation formulas, the convergence claim, the finite-radius / $d>2$ / first-law items and the positioning are *supported with caveats*. The caveats are findings R1–R3.

### 12.4 Author response (r2)

| finding | response |
|---|---|
| R1 (major: sign of the deformed local traces) | **Not accepted, with evidence. The memo's signs are kept.** The substitutions are now written out (§2.6 Eq. (2.6.1), §3.1, §3.2). (i) R1's own general formula $T=-\tfrac12\Box\sigma^2-\Box|\psi|^2+\sigma\partial_\sigma U+2\mathrm{Re}(\psi^*\partial_{\psi^*}U)-4U$ gives $-2\alpha_b|\psi|^2$ and $-m_\sigma^2\phi(1+\phi)$. R1's evidence text itself states these corrections before reversing them. R1's alternative, "counting both complex field components", does not change the sign: for real $U$, $\psi\,\partial_\psi U+\psi^*\partial_{\psi^*}U=2\mathrm{Re}(\psi^*\partial_{\psi^*}U)$, which is the term already in the formula. The EOM signs used are those of the memo and solver, $\Box\sigma=\partial_\sigma U$ and $\Box\psi=\partial_{\psi^*}U$. (ii) With Laue ($\int T=-E$, independent of $U$) and the σ flux, only the memo's signs reproduce the integrated relations that the reviewer confirmed, $E-4\pi C=2\alpha_bI_{f^2}$ and $E=\Sigma+2I_m$. R1's signs would give $E-4\pi C=-2\alpha_bI_{f^2}$ and $E=-\Sigma-2I_m<0$. (iii) **[NUM]** A new pointwise check (`trace_deformed.csv`) evaluates $T$ directly from the solved deformed profiles, with finite-difference Laplacians and no field equations. The memo form has residual $\le4.8\times10^{-11}$ at $h=0.01$, shrinking with $h$. R1's form leaves an $h$-independent residual equal to twice the correction (ratio 1.9995–2.0006). This is the same pattern as for the undeformed F3 dispute (`trace_local.csv`). The reviewer is asked to re-check (ii) and (iii). |
| R2 (minor: last refinement not ×16) | **Accepted.** §4 table now includes the $0.02/0.01$ ratios (15.3, 13.8, 10.9, 5.7, 5.2). The 4th-order claim is scoped to $h=0.08\to0.02$, the finest-grid deviations are reported separately, and the r1 phrase "clean $h^4$ over 0.08→0.01" is withdrawn (§4, claims 10, run summary). |
| R3 (minor: Giulini hypotheses; R5 Eq. (7); provenance of source checks) | **Accepted, with one correction.** The Giulini theorem summary now includes symmetry of $T$, the global affine chart with $\partial_0T=0$, and the hyperplane Σ (§2.6(b), §6, claim 14), re-retrieved in r2. **R5:** in the retrieved rendering, Eq. (7) is the charge $Q$ and Eq. (6) is the energy $E$, so both are listed with their correct roles rather than "Eq. (7) for energy". The reference table now separates author `verified` flags from the reviewer's independent retrievals (§10). R4 (FLS) is upgraded to `verified: true (metadata only)` after the APS abstract page was retrieved in r2. Einstein–Fokker, Derrick and Laue remain `false` for the author (proxy refused). |
| R4 (minor: provenance; gates outstanding) | **Accepted.** The r1 review is recorded as Codex cross-provider evidence (§12.3, header). The fresh-Claude same-provider review and the exact-head `make verify` / `make replay-check` / `make stage0-verify` gates remain **outstanding** and were not run in r2: the snapshot has no Git head, and the author cannot review their own work. |

**Additional r2 change.** The toolchain line in `SHA256SUMS.txt` is now a `#` comment, so `shasum -c` runs without the malformed-line warning. No acceptance criterion, threshold or verification code was changed. The historical files `sim/e7_radial.cpp` and the report keep their r0 hashes.
