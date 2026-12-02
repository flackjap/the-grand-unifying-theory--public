# B2 — Independent dense-branch check of $\tilde E/\tilde Q$ and $d\tilde Q/d\tilde\omega$ for the M-FLS radial soliton family

> **Track:** B · **Task:** B2 (P0) · **Author:** Claude (Opus 5.5), research-author role · **Revision:** r3, 2026-12-01 (r2 2026-11-30; r1 2026-11-30; first version 2026-11-29)
> **Review status:** All three earlier versions were reviewed cross-provider (reviewer `codex`, verdict *revise* each time): r0 with findings B2-01 to B2-08, r1 with B2-R1-01 to B2-R1-05, and r2 with B2-R2-01 to B2-R2-03. This r3 addresses every r2 finding; see §13.3. r3 itself has **not** been re-reviewed. A cross-provider re-review is still required before any publication use (`requires_cross_provider_review: true`).
> **r3 in one paragraph.** (i) §5.4: the low-$\tilde\omega$ scalar-charge comparison now uses the consistently normalized Levin–Rubakov large-charge estimate, $C/\sqrt{Q_{\rm B2}}\to1/\sqrt2$, instead of the literal LPS formula, which implies 1. The data approach $1/\sqrt2$ and five related estimates monotonically. The exact limit stays open. (ii) §5.8: the between-sample construction now has an explicit position-error premise and an outer pool point on each side. (iii) §2, §6, §8: criterion conclusions now say "every **valid** sampled point" and name the setting that supports the uppermost quoted frequency. No solver change was made. All 12 data files regenerate byte-identically; only `b2_summary.txt` gained S§12–13 and the r3 part of S§4.
> **Nature:** a numerical and analytical check of one model (M-FLS, radial ansatz). No physical axiom is introduced. No historical file is edited. Nothing here bears on the foundational Dynamic-Space Hypothesis beyond this model class (N3).

Statement labels: **[EST]** ESTABLISHED (with citation) · **[MA]** MODEL_ASSUMPTION · **[DER]** DERIVATION (premises given) · **[CC]** CONDITIONAL_CONSTRUCTION · **[NUM]** NUMERICAL_OBSERVATION (with command) · **[HYP]** HYPOTHESIS · **[OQ]** OPEN_QUESTION. Every statement carries its scope. §9 collects them in a single table.

**Reading rule for all sign statements (r1).** A [NUM] sign statement holds **at the sampled points listed**, and at nothing in between. A finite sample cannot exclude a sign change between samples: a smooth bump confined to one gap can change $dQ/d\omega$ there without changing any sampled value (reviewer's B2-01 counterexample; it is correct). Between samples B2 offers only conditional statements ([CC], §5.8).

**Reading rule for derivative statements (r2; B2-R1-01).** Every slope in this note ($dQ/d\omega$, $dE/d\omega$, $d\omega/d\ln p$) is a **computed finite-difference estimate** of the exact derivative. Its error is assessed empirically (§5.7) and is **not** certified. The analytic statements D3a–b concern the *exact* derivative. Applying them at a sampled point therefore needs the premise P-err: the exact value lies within a stated relative margin $\eta<1$ of the computed one. Without that premise, "no cusp" and "local concavity" at sampled points are numerical observations, not derivations.

---

## 1. Question, and success/failure conditions (restated before computing)

**Question.** Take the stationary, spherically symmetric M-FLS family of `docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md` §3.3 (lines 125–131):

$$
f''+\tfrac{2}{r}f'=(\sigma^2-\tilde\omega^2)f,\qquad \sigma''+\tfrac{2}{r}\sigma'=2f^2\sigma,\qquad f'(0)=\sigma'(0)=0,\ f(\infty)=0,\ \sigma(\infty)=1 .
$$

Do $\tilde E/\tilde Q<1$ and $d\tilde Q/d\tilde\omega<0$ hold everywhere on $\tilde\omega\in[0.22,0.95]$? Is there a turning point, a cusp in $E(Q)$, or a second branch, especially as $\sigma(0)\to0$? What does each criterion establish for this two-field system with massless $\sigma$, and what does it leave unestablished?

**Success conditions** (from `.lab/TASK.json`):
- the 6 source rows are reproduced to ≤0.5%, or the discrepancy is explained;
- at least 3 convergence settings are run;
- the virial identities and $dE/d\omega=\omega\,dQ/d\omega$ are reported with residuals;
- CSVs and commands are provided;
- each sub-claim gets a definite CONFIRMED / REFUTED / NOT DETERMINED;
- theorem versus extrapolation is separated;
- "stable for all $\tilde\omega\in(0,1)$" is assessed.

**Failure conditions:**
- unexplained non-reproduction;
- sign claims drawn from under-sampled or unconverged data;
- stability claims beyond the criterion level or beyond the sampled range;
- copied code;
- unverified references marked verified;
- generalization to the foundational hypothesis;
- writes outside the scope paths.

---

## 2. Model assumptions register (neutrality standard §3)

### Model assumptions register — M-FLS radial family, B2 re-check (`sim/lab/b2_mfls_branch.cpp`)
| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Two coupled continuous fields: real $\sigma$ (massless, $\sigma(\infty)=1$) and complex $\psi$ with $U(1)$. Taken over unchanged from the source; B2 adds nothing. | `IMPOSED` (by the source model) | `Faza_A_B…:52–55`, register §4.1 |
| Mathematical model | Dimensionless stationary radial ODEs above, with $\psi=f(r)e^{-i\tilde\omega t}$ | `IMPOSED` (ansatz X0) | `Faza_A_B…:125–131` |
| Observables | $Q=2\omega\!\int\! f^2>0$, $E=I_Q+I_{\nabla f}+I_{\nabla\sigma}+I_{\rm int}$, with $I_{\nabla\sigma}=\tfrac12\!\int\!|\nabla\sigma|^2$ including the analytic $1/r$ tail; $R_{\rm rms}^2=\int r^2f^2/\int f^2$; $\sigma\simeq1-C/r$. **Charge sign convention (r2; B2-R1-04):** B2 adopts the *positive* charge $Q=-2\!\int\!\mathrm{Im}(\psi^*\partial_t\psi)=+2\omega\!\int\!f^2$ for $\psi=fe^{-i\omega t}$, as in the task and in `sim/e7_radial.cpp:304` and `:389` (`qd = -2 Im(ψ*∂tψ)`). The source prose (line 120) prints $Q\propto+2\!\int\!\mathrm{Im}(\psi^*\partial_t\psi)$, which gives $Q=-2\omega\!\int\!f^2<0$ for this ansatz. That is the opposite sign. Under the printed convention every "$dQ/d\omega<0$" in this note reads "$d|Q|/d\omega<0$" | `IMPOSED` (definitions follow the task and the source code; the sign discrepancy with source prose line 120 is recorded, not resolved) | `Faza_A_B…:120`, `:131`; `sim/e7_radial.cpp:280–310`, `:389` (read for definitions only) |
| Discretization | Adaptive embedded Dormand–Prince 5(4) (own code); a fixed-step variant for step-size controls; integrals carried as ODE components | `COMPUTATIONAL` | `sim/lab/b2_mfls_branch.cpp` |
| Regulator / cutoff | Inner start radius $r_0$ with a regular Taylor series. Outer cut $r_c$ where $f/f(0)<\mathrm{thr}$. Leading-order analytic tails beyond $r_c$ (§3) | `COMPUTATIONAL` | idem |
| Boundary conditions | Regularity at 0. Decay of $f$ imposed by bisection shooting on $\hat\omega$. $\sigma(\infty)=1$ imposed through the exact scaling symmetry (§3) | `IMPOSED` (model) + `COMPUTATIONAL` (shooting) | idem |
| Other numerical choices | IEEE double. rtol $10^{-11}$, thr $10^{-6}$, $r_0=10^{-4}/\max(1,\hat\omega,p)$, bisection to machine precision, derivative step $\delta=10^{-3}$ in $\ln p$. Validity flag per point (§3). Deterministic (no seeds) | `COMPUTATIONAL` | idem |
| Excitation ladder X0–X5 | **X0:** stationary spherically symmetric ansatz, nodeless ground-state branch only · **X1:** existence under the ansatz is re-confirmed numerically at the **valid** sampled points with $\tilde\omega\in[0.0025364,\,0.99997]$ (§5). The lower end comes from the subnormal control and `prec` rows at $p=10^{-312}$. The upper end, $\tilde\omega=0.999967369952$, is supported **only** by the `prec` row at $p=3\times10^4$ with rtol $10^{-12}$; the base-settings solve there missed its cut and is a raw output (S§13) · **X2:** NOT ADDRESSED (no unrestricted 3D check) · **X3:** only *criteria* evaluated (energetic $E/Q<1$; VK-type sign). No dynamical test in B2 · **X4, X5:** NOT ADDRESSED | mixed | this note |
| Geometric facets | Dimensionality 3 and the flat background: `IMPOSED`. Spherical symmetry: `IMPOSED` (ansatz). Effective metric: not examined | `IMPOSED` | |
| Result type | Conditional existence under the ansatz, plus criterion evaluation at sampled branch points. **Not** a stability result | | |
| Scope sentence (N3) | "These results hold for the nodeless, stationary, spherically symmetric solutions of the dimensionless M-FLS ODE system with $\sigma(\infty)=1$, at the valid sampled points with $\tilde\omega\in[0.0025364,\,0.99997]$ (archived main sweeps, valid rows: $[0.002636893336,\,0.999952107]$; the upper end 0.99997 rests on one rtol-$10^{-12}$ `prec` row), in IEEE double precision with the stated tolerances." | | |

---

## 3. Method (independent implementation)

- **[DER] Scaling reduction.** Premise: the ODE system above. If $(f,\sigma,\omega)$ is a solution, then so is $(\lambda f(\lambda r),\lambda\sigma(\lambda r),\lambda\omega)$; both equations pick up an overall factor $\lambda^3$. One therefore solves an auxiliary ("hat") problem with $\hat f(0)=1$, $\hat\sigma(0)=p$, finds $\hat\omega$ by shooting, reads off $A=\hat\sigma(\infty)$, and rescales with $\lambda=1/A$. The family parameter is $p=\sigma(0)/f(0)\in(0,\infty)$. Under this map: $\tilde\omega=\hat\omega/A$, $\tilde\sigma(0)=p/A$, $\tilde f(0)=1/A$, $\tilde r=A\hat r$. $\tilde Q=2\hat\omega\!\int\!\hat f^2$ is invariant, energy integrals scale as $1/A$, and $\tilde C=\hat C$.
- **Shooting.** For fixed $p$, bisect on $\hat\omega$. If $f\le0$ is reached first, $\hat\omega$ is too large (OVER); if $f'>0$ with $f>0$, it is too small (UNDER). **r1:** an integration that reaches $r_{\max}$ (RMAX), or whose step size collapses or exceeds the step limit (FAIL), is an *integration failure*. It is no longer silently grouped with UNDER: every such event is counted (`n_unclassified`), and any point with a nonzero count is invalid. Bisection runs to machine precision (≈53–61 halvings).
- **Integration.** Own adaptive Dormand–Prince 5(4) with per-component relative error scales. The integrals $\int r^2f^2,\ \int r^4f^2,\ \int r^2f'^2,\ \int r^2\sigma'^2,\ \int r^2\sigma^2f^2,\ \int r^2\sigma f^2$ are carried as extra ODE components. The start is at $r_0$ from the Taylor series. Integration stops at $r_c$, where $f<\mathrm{thr}$ with $f'<0$.
- **Tail quadrature beyond $r_c$ (r1: stated precisely; B2-08).** This is a **leading-order** quadrature:
  - $\sigma$: *source-free approximation* $\sigma=A-C/r$ for $r>r_c$, with $A=\sigma+r\sigma'$ and $C=r^2\sigma'$ read off at $r_c$. The neglected source $2f^2\sigma$ beyond $r_c$ is $O(f_c^2)$. Then $\tfrac12\!\int_{r_c}^\infty\!|\nabla\sigma|^2=2\pi C^2/r_c$.
  - $f$: model profile $f=f_c\,(r_c/r)\,e^{-\kappa(r-r_c)}$, $\kappa^2=A^2-\omega^2$. With $b\equiv f_c^2r_c^2/(2\kappa)$, the moments are **exact for that profile**: $\int_{r_c}^\infty r^2f^2\,dr=b$ and $\int_{r_c}^\infty r^4f^2\,dr=b\,(r_c^2+r_c/\kappa+1/(2\kappa^2))$. (r0 added only $b\,r_c^2$ for the latter, as the reviewer noted; r1 uses the exact profile moment.) For $\int r^2f'^2$, only the $\kappa^2 b$ term is kept. The omitted part $f_c^2r_c^2\!\int(2\kappa/r+1/r^2)e^{-2\kappa(r-r_c)}dr$ is at most $b\,(2\kappa/r_c+1/r_c^2)$. In $\int r^2\sigma^2f^2$ and $\int r^2\sigma f^2$ the tail uses $\sigma\simeq A$.
  - Size (r2: qualified by cut status; B2-R1-05): at thr $=10^{-6}$, the whole $f$-tail is a fraction between $9.4\times10^{-15}$ and $4.3\times10^{-11}$ of $\int r^2f^2$ at the 15 archived grid values of $p$ ($10^{-312}$ to $300$) whose central solve **reached** its cut. At $p=3\times10^4$ ($\tilde\omega=0.99997$) the central solve **missed** the requested cut ($f_c/f(0)=1.119\times10^{-6}>10^{-6}$, `cut_ok=0`), with tail fraction $5.9\times10^{-11}$. r1 had quoted $5.9\times10^{-11}$ as the upper end of the range without this qualification. Source: column `tail_frac_f2` of `data/lab/b2_prec.csv`, base rows (S§11). The cut controls in §5.7 bound the total cut-plus-tail error empirically.
- **Derivatives.** *Local:* solve again at $p\,e^{\pm\delta}$; then $dQ/d\omega=\Delta Q/\Delta\omega$, $dE/d\omega=\Delta E/\Delta\omega$, and the identity residual is $(dE/d\ln p-\omega\,dQ/d\ln p)/|dE/d\ln p|$. *Grid:* a nonuniform 3-point Lagrange derivative on the sample, used as an independent cross-check.
- **Validity flag (r1; B2-04).** A point is `valid` only if (i) the central solve reached its cut, (ii) **both** stencil solves at $p\,e^{\pm\delta}$ reached their cuts (`cut_ok_plus`, `cut_ok_minus`; r0 discarded these flags), and (iii) no shooting integration in the three solves was unclassified. All precision statistics use valid points only; invalid points are counted and listed.
- **Samples.** `branch`: 148 points over the whole branch, log-spaced in $p$. `refine`: 600 points log-uniform in $p\in[3\times10^{-3},20]$, i.e. $\tilde\omega\in[0.2134,0.9550]$ (r1). `lowp`: $p=10^{-k}$, $k=2\ldots300$, now with derivatives (r1; B2-03). `subn`: $p=10^{-300}\ldots10^{-312}$ (subnormal) at three rtol values (r1; B2-06). `prec` (r2; B2-R1-01/-02/-05): the exact interval ends $\tilde\omega=0.22$ and $0.95$ ($p$ found by 90-step bisection in $\ln p$, $|\tilde\omega-\text{target}|\le6\times10^{-15}$), plus 16 grid values $p=10^{-312}\ldots3\times10^4$. Each is solved at base settings and at four variations: rtol $10^{-12}$; thr $3\times10^{-7}$; $\delta=3\times10^{-4}$; and all three together ("tight"), all at equal $p$.
- **Second-solution scan.** At 17 values of $p$, scan $\hat\omega\in(0,\max(5\hat\omega^*,2A)]$ on 20 000 equally spaced points and count UNDER→OVER transitions. The spacing is $1/20\,000=5\times10^{-5}$ of the window (r2 correction; r1 wrote $2.5\times10^{-4}$, B2-R1-05). Unclassified integrations are skipped and counted.
- **Analytic controls.** (i) `selftest`: $\sigma\equiv0$ gives the exact $f=\sin r/r$. (ii) `sn`: an independent Schrödinger–Newton ground-state solve for the weak-field limit (D5).
- **Independence statement.** From `sim/e7_radial.cpp` I read only lines 280–312 (integral definitions, including the $2\pi C^2/R$ tail) and lines 425–480 (the family list and the backward-difference $dQ/d\omega$). I needed these to match definitions and to interpret the source table. No code was copied. The source uses RK4 shooting with trapezoidal quadrature. B2 uses adaptive DP5(4), quadrature-as-ODE, a different family parameterization and analytic $f$-tails.

---

## 4. Analytic statements used (with premises)

- **D1 [DER] $E/Q=\omega\,(1+I_{\nabla f}/I_Q)$, hence $E/Q>\omega$.** Premises: the three identities of the source §3.3 ($I_Q=I_{\nabla f}+I_{\rm int}$, $I_{\nabla\sigma}=2I_{\nabla f}$, $4\pi C=E$), which hold for smooth finite-energy solutions with vanishing boundary terms. They are re-checked numerically in §5.3. Then $E=2(I_Q+I_{\nabla f})$ and $Q=2I_Q/\omega$. The identities do **not** imply $E/Q<1$; that is a separate, numerical question. *Scope:* M-FLS radial solutions.
- **D2 [DER] $dE/d\omega=\omega\,dQ/d\omega$ along a differentiable branch.** Premise: solutions are critical points of $L_\omega=E-\omega Q=\int[|\nabla f|^2+\tfrac12|\nabla\sigma|^2+(\sigma^2-\omega^2)f^2]$ at fixed vacuum $\sigma(\infty)=1$. Along a $C^1$ branch, $dL_\omega/d\omega=\partial_\omega L_\omega=-Q$. The boundary term from varying the $1/r$ tail, $4\pi R^2\sigma'\delta\sigma\sim C\,\delta C/R$, vanishes as $R\to\infty$. Charge convention: $Q=+2\omega\!\int\!f^2$ (§2). With the source's printed sign (line 120), $Q\to-Q$ and the identity reads $dE/d\omega=-\omega\,dQ/d\omega$. *Scope:* any $C^1$ branch of such critical points.
- **D3 (r1, narrowed; B2-01; r2: exact-derivative premises explicit, B2-R1-01) — concavity and subadditivity are conditional.**
  - **D3a [DER].** Premises: D2, and the **exact** derivative $Q'(\omega)\neq0$ at $\omega$. Then $dE/dQ=\omega$ and $d^2E/dQ^2=1/Q'(\omega)$. A cusp in $E(Q)$ requires $Q'=E'=0$, so there is no cusp at a point where the exact $Q'\ne0$.
  - **D3b [DER, local].** If, in addition, the branch is $C^2$ (so $Q'$ is continuous) and the exact $Q'(\omega_0)<0$, then $E(Q)$ is strictly concave in *some* neighbourhood of $Q(\omega_0)$, of unknown size.
  - **Application at sampled points [CC] (r2).** B2 computes finite-difference estimates $\hat s_i$, not the exact $Q'(\omega_i)$. D3a–b apply at sample $i$ only under **P-err($\eta$)**: $|Q'(\omega_i)-\hat s_i|\le\eta|\hat s_i|$ with $\eta<1$. Then $Q'(\omega_i)<0$, and D3a–b follow. The empirical changes of $\hat s_i$ under tighter settings are $\le1.1\times10^{-7}$ relative in $[0.2134,0.9550]$ and $\le1.1\times10^{-4}$ at $\tilde\omega<0.2$ (§5.7). These are consistent with P-err at $\eta\ll1$ but do not certify it. Without P-err, "no cusp" and "local concavity" at the samples are **[NUM] observations about the computed slopes**.
  - **D3c [CC].** **Hypothesis H-mono:** $Q'<0$ on a whole interval $[\omega_a,\omega_b]$. Under H-mono, $E(Q)$ is strictly concave with no cusp on $[Q(\omega_b),Q(\omega_a)]$. H-mono is **not established** between samples (§5.8).
  - **D3d [CC].** **Hypotheses H-conc and H-ext.** H-conc: $E(Q)$ is strictly concave on the whole charge interval $(0,Q_1+Q_2]$, which corresponds to $\omega\in[\omega(Q_1+Q_2),1)$. H-ext: $E$ extends continuously to $E(0)=0$; D5 supports this formally. Under both, $E(Q)/Q$ is strictly decreasing, so $E(Q_1+Q_2)<E(Q_1)+E(Q_2)$. Then splitting into two infinitely separated *branch members* costs energy. This is an energetic statement about one family, not a stability theorem. r0 called it "unconditional"; that was an overstatement.
- **D4 [DER] Free-quantum bound (the premise behind "$E/Q<1$").** Premise: on any configuration with $\sigma\ge1$ everywhere (in particular $\sigma\equiv1$, the free vacuum mass $\sigma(\infty)=1$):
  $$E_\psi=\int\big(|\partial_t\psi|^2+|\nabla\psi|^2+\sigma^2|\psi|^2\big)\ \ge\ \int\big(|\partial_t\psi|^2+|\psi|^2\big)\ \ge\ 2\!\int\!|\psi||\partial_t\psi|\ \ge\ |Q| ,$$
  and $\sigma$-radiation carries $E_\sigma\ge0$. Further premises: $E$ and $Q$ are conserved, and a fully dispersed final state has $\sigma\simeq1$ wherever $\psi\ne0$, so cross terms vanish asymptotically. Under these premises a soliton with $E<|Q|$ cannot decay *completely* into free $\psi$ quanta plus $\sigma$ radiation. This does not exclude partial decay, other bound configurations (e.g. non-spherical), or dynamical instability. *Scope:* M-FLS; the premises listed.
- **D5 [DER, formal] Weak-field (Schrödinger–Newton) limit, leading order (r1: premises made explicit; B2-08).** Premises:
  1. $\varepsilon=\sqrt{1-\omega^2}\to0$ with $f=\varepsilon^2u(\varepsilon r)$, $1-\sigma=\varepsilon^2 s(\varepsilon r)$, truncated at leading order. This gives $\nabla^2u=(1-2s)u$ and $\nabla^2s=-2u^2$, which agrees with source line 211.
  2. The SN ground state $u$ exists with finite $T=\int|\nabla u|^2$, $N=\int u^2$, $V=\int s\,u^2$ (all in $d^3\rho$).
  3. The asymptotic expansions $Q(\varepsilon)=2N\varepsilon+o(\varepsilon)$ and $E/Q=1-\varepsilon^2/6+o(\varepsilon^2)$ are **differentiable term by term** in $\varepsilon$. This is needed for the slope.

  Derivation. Pairing the $u$-equation with $u$ gives $T+N-2V=0$. The action $S=\tfrac12T+\tfrac12N-\tfrac12V$ has the $u$-equation as its Euler–Lagrange equation, with $s=(2\pi)^{-1}\!\int u^2(y)|x-y|^{-1}dy$. Under $u(x)\to u(x/\lambda)$, $T,N,V$ scale as $\lambda,\lambda^3,\lambda^5$. Stationarity at $\lambda=1$ gives $T+3N-5V=0$, hence $T=N/3$. With D1, $E/Q=\omega+\varepsilon^2T/(\omega N)+\dots$ and $\omega=1-\varepsilon^2/2+\dots$:
  $$\tilde Q\simeq2N\varepsilon,\qquad 1-\tilde E/\tilde Q\simeq\varepsilon^2\Big(\tfrac12-\tfrac{T}{N}\Big)=\tfrac{\varepsilon^2}{6},\qquad \frac{d\tilde Q}{d\tilde\omega}\simeq-\frac{2N\omega}{\varepsilon}\to-\infty\ \ (\text{premise 3}).$$
  **[NUM]** The SN solve gives $N=11.0123180$, $T/N=0.3333333333$ (`b2_mfls_branch sn`). The expansion is formal. It is checked numerically in §5.5, not proven.
- **D6 (r1, re-scoped; B2-02; r2: normalization and kernel scope fixed, B2-R1-03) [DER] — a spatial L² statement only.**
  - *Normalization.* Write $\psi=f+u+iv$ in the co-rotating frame, with real $u,v$ and $\delta\sigma$ real. Use ordinary real $L^2$ coordinates $(u,v,\delta\sigma)$ with the pairing $\int(u_1u_2+v_1v_2+\delta\sigma_1\delta\sigma_2)$. The second variation of $L_\omega=\int[|\nabla\psi|^2+\tfrac12|\nabla\sigma|^2+(\sigma^2-\omega^2)|\psi|^2]$ at the soliton is then the formal operator
  $$\mathcal H_\omega=\begin{pmatrix}2L_\omega&0&4\sigma f\\0&2L_\omega&0\\4\sigma f&0&-\Delta+2f^2\end{pmatrix},\qquad L_\omega=-\Delta+\sigma^2-\omega^2 .$$
  The factors come from $\partial_u^2(|\nabla\psi|^2+(\sigma^2-\omega^2)|\psi|^2)\to2L_\omega$, $\partial_{\delta\sigma}^2(\tfrac12|\nabla\sigma|^2+\sigma^2|\psi|^2)\to-\Delta+2f^2$ and $\partial_u\partial_{\delta\sigma}(\sigma^2|\psi|^2)\to4\sigma f$; the $v\,\delta\sigma$ entry vanishes at $v=0$. r1 omitted the factor 2 in the $\psi$ blocks and wrote the coupling only as "$\propto\sigma f$". The reviewer's correction is accepted; I re-derived it as above. Realize $\mathcal H_\omega$ as a self-adjoint operator on $L^2(\mathbb R^3)^3$. The coupling $4\sigma f$ decays exponentially.
  - *Claim:* $[0,\infty)\subset\mathrm{spec}(\mathcal H_\omega)$ in this $L^2$ realization. The normalization does not affect the argument.
  - *Proof (self-contained):* for $\lambda=k^2\ge0$, take $\phi_n=n^{-3/2}\chi((x-x_n)/n)\,e^{ik\cdot x}$ in the $\delta\sigma$ slot, with $\chi\in C_c^\infty$, $\|\chi\|=1$, and $|x_n|\to\infty$ fast enough that the supports leave every ball. Then $\|(\mathcal H_\omega-\lambda)\phi_n\|=O(1/n)+o(1)\to0$: the envelope derivatives give $O(1/n)$, and the terms $2f^2\phi_n$ (third slot) and $4\sigma f\phi_n$ (first slot) vanish on the receding supports. If $\lambda$ were in the resolvent set, $1=\|\phi_n\|\le\|(\mathcal H_\omega-\lambda)^{-1}\|\,\|(\mathcal H_\omega-\lambda)\phi_n\|\to0$, a contradiction. (Weyl's criterion in Reed–Simon, *Methods of Modern Mathematical Physics I*, Thm VII.12, is the general form. That source was **not retrieved** in my session, and the proof above does not rely on it.)
  - *What D6 does **not** show (r0 error withdrawn):* r0 inferred from this that GSS Assumption 3 "fails". That inference is invalid. As stated in the retrieved secondary source (Agostinho–Correia–Tavares, arXiv:2506.23166, §2), the GSS operator $H$ is defined from the Hessian *form* on the phase space $X$ through the duality $\langle Hv,w\rangle:=\langle S''v,w\rangle$; it is not the spatial $L^2$ operator. For a massless field the energy space naturally contains $\dot H^1$, and in the $\dot H^1$ Riesz representation the free form $\int|\nabla\delta\sigma|^2$ is the identity, whose spectrum is $\{1\}$; this is the reviewer's counterexample. M-FLS is also second order in time (the source's Lagrangian and $Q\propto\mathrm{Im}\,\psi^*\partial_t\psi$), so the phase-space Hessian includes the momentum variables. B2 constructs neither the phase-space Hessian nor its negative index nor its symmetry kernel. **Whether the GSS assumptions hold for M-FLS is an [OQ]:** they are neither verified nor refuted.
  - *Kernel candidates and their scope (r2; B2-R1-03) [DER].* Premise: a nontrivial localized smooth profile $(f,\sigma)$ solving the stationary equations. (i) The **phase direction** $(0,f,0)$ satisfies $\mathcal H_\omega(0,f,0)=(0,2L_\omega f,0)=0$, because $L_\omega f=0$ is the $f$-equation. (ii) In **full space**, differentiate the translated family $(f,\sigma)(x-a)$ of critical points in $a_j$. This gives $\mathcal H_\omega(\partial_jf,0,\partial_j\sigma)=0$ for $j=1,2,3$, **assuming these derivatives lie in the operator domain**. ($\partial_j\sigma\sim Cx_j/r^3$ is square-integrable at infinity; domain membership is the stated premise and is not checked here.) These are $\ell=1$ (non-radial) directions. So the full-space kernel contains at least four directions, phase plus three translations. Any GSS-type full-space analysis must account for the translations, for example by a symmetry group that includes them or by restricting to a symmetry-reduced space. In the **radial ($\ell=0$) sector**, translations are absent and the phase direction is the only symmetry-generated kernel candidate. Whether it spans the radial kernel is not checked. These statements concern the spatial $L^2$ Hessian above; the phase-space question (with momenta) stays an [OQ]. *Scope:* the radial-versus-full-space distinction is kept explicit in §7 and §10.
- **D7 (r1, new) [DER] At most one nodeless decaying solution per $p$.** The argument was proposed by the reviewer in the claim dispositions. I re-derived it independently, as follows.
  - *Premises:* two solutions of the hat problem with the same $p$ and $\hat\omega_2>\hat\omega_1$. Both have $f_i>0$ on $[0,\infty)$, and $f_i,f_i'$ decay exponentially.
  - *Origin:* $f_i(r)=1+(p^2-\hat\omega_i^2)r^2/6+O(r^4)$, so $f_2<f_1$ near 0. Since $\sigma_i=p+pr^2/3+c_ir^4+\dots$ with $c_2<c_1$, also $\sigma_2<\sigma_1$ near 0.
  - *Comparison:* let $r^*$ be the supremum of radii up to which $f_2<f_1$ and $\sigma_2\le\sigma_1$. On $(0,r^*)$:
    - from $(r^2\sigma_i')'=2r^2f_i^2\sigma_i$ and $\sigma_i\ge p>0$, $r^2(\sigma_2'-\sigma_1')<0$, so $\sigma_2<\sigma_1$ strictly;
    - the Wronskian $W=r^2(f_1f_2'-f_2f_1')$ satisfies $W'=r^2f_1f_2[(\sigma_2^2-\hat\omega_2^2)-(\sigma_1^2-\hat\omega_1^2)]<0$, $W(0)=0$, so $(f_2/f_1)'=W/(r^2f_1^2)<0$ and $f_2<f_1$ strictly.
  - *Conclusion:* by continuity, $r^*=\infty$. Then $W(r)\le W(1)<0$ for all $r\ge1$, which contradicts $W\to0$ (exponential decay). So at fixed $p$ there is at most one nodeless exponentially decaying solution.
  - *Scope:* this excludes a second nodeless solution **with the same $p$**. It does **not** exclude a fold of $\tilde\omega(p)$ (two different $p$ with the same $\tilde\omega$, i.e. a turning point), and it does not prove existence for every $p$ or continuity of $p\mapsto$ solution. Both of those remain premises.

---

## 5. Numerical results

All numbers below are reproduced by `sh sim/lab/b2_run_all.sh` (§11). The summary checks are in `data/lab/b2_summary.txt`; section numbers "S§k" refer to that file.

### 5.1 Reproduction of the source table (source lines 202–209; `data/lab/b2_source_match.csv`)
Here $p$ is found by bisection so that $\tilde\omega$ equals the source value exactly. All six rows are valid.

| $\tilde\omega$ | $\sigma(0)$ B2 (src) | $f(0)$ B2 (src) | $R_{\rm rms}$ B2 (src) | $\tilde Q$ B2 (src) | $\tilde E$ B2 (src) | $E/Q$ B2 (src) | max rel. dev. $Q,E,E/Q$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.21853 | 0.002186 (0.0022) | 0.600697 (0.6007) | 8.21093 (8.211) | 324.36397 (324.38) | 121.36394 (121.37) | 0.374160 (0.3742) | $1.1\times10^{-4}$ |
| 0.37612 | 0.056418 (0.0564) | 0.529168 (0.5292) | 5.33486 (5.335) | 102.78274 (102.78) | 60.28831 (60.29) | 0.586561 (0.5866) | $6.7\times10^{-5}$ |
| 0.47403 | 0.142212 (0.1422) | 0.469424 (0.4694) | 4.67554 (4.676) | 63.11520 (63.12) | 43.65772 (43.66) | 0.691715 (0.6917) | $7.6\times10^{-5}$ |
| 0.66397 | 0.398384 (0.3984) | 0.321598 (0.3216) | 4.38002 (4.380) | 30.07887 (30.08) | 25.35918 (25.36) | 0.843089 (0.8431) | $3.8\times10^{-5}$ |
| 0.82982 | 0.680448 (0.6805) | 0.169263 (0.1693) | 5.18081 (5.181) | 15.96777 (15.97) | 14.90470 (14.90) | 0.933424 (0.9334) | $3.2\times10^{-4}$ |
| 0.94858 | 0.901156 (0.9011) | 0.052156 (0.0522) | 8.55688 (8.557) | 7.49300 (7.49) | 7.35849 (7.36) | 0.982049 (0.9821) | $4.0\times10^{-4}$ |

- **[NUM]** The maximum relative deviation over $Q$, $E$ and $E/Q$ is $4.005\times10^{-4}$, inside the 0.5% target. **Verdict: reproduced within the stated tolerance.**
- **r1 correction (B2-05).** r0 said every deviation lies within the rounding of the printed digits. That is false. Three entries differ from the source by more than half a unit of the last printed digit (S§6):
  - $Q$ at 0.21853: $|\Delta|=0.01603$ vs 0.005;
  - $E$ at 0.21853: $0.00606$ vs 0.005;
  - $E/Q$ at 0.94858: $0.000051$ vs 0.00005.

  B2 does not identify the cause of these sub-0.05% differences. Plausibly it is the source's RK4/trapezoid discretization ([HYP], untested). Tuning toward the source values was not attempted.
- The virial ratios are $1.000000000$ at all six rows.

**The source's $dQ/d\tilde\omega$ column.** **[NUM]/[DER]** `sim/e7_radial.cpp:474–477` computes $dQ/d\omega$ as a first-order *backward secant* between consecutive members of a 10-member family. Only 6 of those members are tabulated, so the column is not a local derivative at the listed $\tilde\omega$. The reviewer independently reproduced the legacy secants.

| $\tilde\omega$ | local $dQ/d\tilde\omega$ (B2) | source | sampled range of local $dQ/d\omega$ on [previous row, this row] | source value inside range |
|---:|---:|---:|---:|:-:|
| 0.37612 | −576.27 | −882.6 | [−3141.7, −576.3] | yes |
| 0.47403 | −281.43 | −405.2 | [−576.3, −281.4] | yes |
| 0.66397 | −108.24 | −133.7 | [−281.4, −108.2] | yes |
| 0.82982 | −70.58 | −75.6 | [−108.2, −70.6] | yes |
| 0.94858 | −81.84 | −74.4 | [−81.8, −68.8] | yes |

As local derivatives, the source values are off by up to 53%. Each lies inside the *sampled* range of B2 local slopes over the corresponding interval, which is what the mean-value theorem requires of a secant. The range is a sampled range, not a rigorous enclosure. All signs agree.

### 5.2 Dense branch and refinement (`b2_mfls_branch.csv`, `b2_refine.csv`)
- **[NUM] Sampling.**
  - `branch`: 148 points, $\tilde\omega\in[0.003937,\,0.999967]$, 145 valid. The 3 invalid points are at $\tilde\omega\in[0.999942,0.999967]$; each failed one stencil cut, and r0 had not detected this. There are 74 points in $[0.22,0.95]$, all valid, with max spacing 0.0227; 22 points lie below 0.22, 52 above 0.95, and 29 have $\sigma(0)<0.01$.
  - `refine`: 600 points, $\tilde\omega\in[0.213363,\,0.955015]$, all valid, 575 in $[0.22,0.95]$, max spacing 0.00222.
- **[NUM] Order.** In both samples $\tilde\omega$ is strictly increasing and $Q$ strictly decreasing in sample order. The local $d\tilde\omega/d\ln p>0$ at every sample: minimum $8.4\times10^{-6}$ (branch, deep low end) and $0.0261$ (refine). **No turning point is detected at the sampled points.**
- **[NUM] Slope at the sampled points.**
  - The local $dQ/d\tilde\omega<0$ at all 145 valid branch points and all 600 refine points. In $[0.22,0.95]$ the least negative value is $-68.806$ at $\tilde\omega=0.87305$ (branch) and $-68.801$ at $0.87053$ (refine).
  - $dQ/d\omega$ is **non-monotone** in $\omega$ at the samples: $-3142$ at 0.2185, shallowest near 0.87, then $-81.8$ at 0.9486 and $-2251$ at 0.999952 (the last valid point).
  - The grid 3-point derivative is negative at all interior samples. It agrees with the local derivative within 2.3% inside $[0.22,0.95]$ on the coarse branch, and within $2.7\times10^{-5}$ on the refinement.
- **[NUM] $E/Q$ at the sampled points.** $E/Q<1$ and $E/Q>\omega$ (D1) at every valid sampled point. (Both inequalities also hold in the raw output of the 3 flag-invalid top-end branch rows.) Inside $[0.22,0.95]$, $1-E/Q\ge0.018508$ (branch, up to $\tilde\omega=0.947$) and $\ge0.017467$ (refine, up to $\tilde\omega=0.9500$). At the exact interval end $\tilde\omega=0.95$ (r2, `prec`), $1-E/Q=0.017433$, the smallest computed margin on the closed interval. Over the whole branch, $E/Q$ rises to $0.9999891$ at $\tilde\omega=0.99997$. In `branch` that is a **raw output**: the central cut there is reached, but one stencil cut is not, so the row is flag-invalid. The same value, $E/Q=0.999989123004$ at $\tilde\omega=0.999967369952$, is supported by the valid rtol-$10^{-12}$ `prec` row at $p=3\times10^4$ (r3; B2-R2-03; S§11, S§13). The highest valid `branch` point is $\tilde\omega=0.999952107$.

Representative rows (branch):

| $\tilde\omega$ | $\sigma(0)$ | $\tilde Q$ | $\tilde E$ | $E/Q$ | $R_{\rm rms}$ | $dQ/d\tilde\omega$ | identity resid. (rel.) | valid |
|---:|---:|---:|---:|---:|---:|---:|---:|:-:|
| 0.003937 | $7.0\times10^{-201}$ | 1 234 418 | 9 569.97 | 0.007753 | 424.3 | $-6.32\times10^{8}$ | $-4.3\times10^{-7}$ | 1 |
| 0.045083 | $6.7\times10^{-17}$ | 8 716.51 | 742.63 | 0.085198 | 37.28 | $-3.97\times10^{5}$ | $-3.3\times10^{-9}$ | 1 |
| 0.150670 | $6.3\times10^{-5}$ | 710.815 | 190.222 | 0.267611 | 11.53 | −9918.0 | $-1.6\times10^{-10}$ | 1 |
| 0.270222 | $9.7\times10^{-3}$ | 206.863 | 92.983 | 0.449488 | 6.846 | −1622.4 | $1.5\times10^{-9}$ | 1 |
| 0.496783 | 0.1674 | 57.1496 | 40.7636 | 0.713278 | 4.582 | −244.19 | $2.1\times10^{-8}$ | 1 |
| 0.900924 | 0.8112 | 11.0385 | 10.6393 | 0.963839 | 6.395 | −70.06 | $2.6\times10^{-8}$ | 1 |
| 0.947059 | 0.8983 | 7.61694 | 7.47596 | 0.981492 | 8.443 | −81.09 | $1.6\times10^{-8}$ | 1 |
| 0.996406 | 0.9930 | 1.87474 | 1.87249 | 0.998798 | 31.27 | −262.89 | $1.2\times10^{-9}$ | 1 |
| 0.999952 | 0.99991 | 0.215567 | 0.215564 | 0.999984 | 270.2 | −2250.7 | $1.5\times10^{-11}$ | 1 |

### 5.3 Virial identities and the $dE/d\omega$ identity (valid points; S§5)
- **[NUM] Virials.**

  | file | $\max\lvert4\pi C/E-1\rvert$ | $\max\lvert I_{\nabla\sigma}/(2I_{\nabla f})-1\rvert$ | $\max\lvert I_Q/(I_{\nabla f}+I_{\rm int})-1\rvert$ |
  |---|---:|---:|---:|
  | branch (145) | $9.0\times10^{-10}$ | $1.7\times10^{-9}$ | $1.7\times10^{-9}$ |
  | refine (600) | $5.4\times10^{-11}$ | $5.2\times10^{-11}$ | $3.8\times10^{-11}$ |
  | lowp (31) | $1.3\times10^{-9}$ | $2.4\times10^{-9}$ | $2.4\times10^{-9}$ |
  | subnormal (18) | $1.4\times10^{-9}$ | $2.6\times10^{-9}$ | $2.6\times10^{-9}$ |
  | branch, thr $10^{-7}$ (123 valid) | $3.0\times10^{-12}$ | $1.7\times10^{-11}$ | $1.7\times10^{-11}$ |
- **[NUM] Identity $dE/d\omega=\omega\,dQ/d\omega$ (D2).** Relative residual $|dE/d\ln p-\omega\,dQ/d\ln p|/|dE/d\ln p|$:

  | sample | max | median | max inside $[0.22,0.95]$ |
  |---|---:|---:|---:|
  | branch (145 valid) | $4.31\times10^{-7}$ (at $\sigma(0)=7\times10^{-201}$) | $5.5\times10^{-9}$ | $4.20\times10^{-8}$ |
  | refine | $4.20\times10^{-8}$ | | |
  | lowp | $6.59\times10^{-7}$ | | |
  | subnormal | $1.98\times10^{-5}$ (rtol $10^{-10}$, $p=10^{-300}$); ≤ $1.75\times10^{-6}$ at rtol ≤ $10^{-11}$ | | |
- **r1 correction (B2-04).** r0 said the residual "shrinks to ≤ $4\times10^{-10}$ at thr $=10^{-7}$". That number came from one convergence row at $p=10^{-40}$ and is wrong as a bound. On the qualifying (valid) rows of the tighter-cut branch run, the maximum residual is $4.20\times10^{-8}$. The floor is set not by the cut but by the **derivative step**: the convergence suite gives max residual $4.2\times10^{-6}$ at $\delta=10^{-2}$, $4.2\times10^{-8}$ at $\delta=10^{-3}$ (∝ $\delta^2$, the centered-difference truncation error) and $1.7\times10^{-8}$ at $\delta=10^{-4}$ (roundoff-limited). D2 is consistent with the numerics to this precision.

### 5.4 The low-$\tilde\omega$ end, $\sigma(0)\to0$ (`b2_lowp.csv`, `b2_subnormal.csv`)
| $\sigma(0)$ | $\tilde\omega$ | $\tilde\omega\ln(1/\sigma_0)$ | $\tilde Q\tilde\omega^2$ | $\tilde E\tilde\omega$ | $(E/Q)/\tilde\omega$ | $R_{\rm rms}\tilde\omega$ | $C/\sqrt{\tilde Q}$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| $5.9\times10^{-3}$ | 0.250267 | 1.285 | 15.24 | 25.65 | 1.682 | 1.827 | 0.523 |
| $6.5\times10^{-9}$ | 0.084282 | 1.589 | 17.00 | 31.33 | 1.843 | 1.697 | 0.605 |
| $6.7\times10^{-21}$ | 0.036627 | 1.701 | 17.91 | 34.06 | 1.902 | 1.678 | 0.640 |
| $6.9\times10^{-81}$ | 0.009684 | 1.788 | 18.79 | 36.67 | 1.951 | 1.671 | 0.673 |
| $6.98\times10^{-301}$ | 0.002636893336 | 1.822 | 19.25 | 38.00 | 1.975 | 1.670 | 0.689 |

- **[NUM] Monotone continuation.** Nothing special happens near $\tilde\omega\approx0.22$. Over the 31 archived `lowp` points ($\sigma(0)$ from $5.9\times10^{-3}$ to $6.98\times10^{-301}$), $\tilde\omega$ decreases monotonically to **0.002636893336**, the actual archived minimum (r1; B2-06), and $Q$ increases monotonically to $2.77\times10^6$. All 31 points are valid. $E/Q<1$ at each point, and $E/Q$ tends towards about $2\tilde\omega$.
- **[NUM] Low-end slopes (r1; B2-03).** `lowp` now archives the centered slope, the identity residual and both stencil flags. At all 31 points $dQ/d\omega<0$ and both stencil cuts pass. The maximum relative identity residual is $6.59\times10^{-7}$; the reviewer's independent rerun gave the same value. The slope matches $dQ/d\omega\approx-2Q/\omega$, i.e. $d\ln Q/d\ln\omega\approx-2$, to within 0.64% at the lowest point (ratio 1.0064; S§3).
- **[NUM] Subnormal control (r1; B2-06).** At $p=10^{-304}\ldots10^{-312}$ (initial $\hat\sigma(0)$ below or near the smallest normal double), all 18 runs at rtol $10^{-10},10^{-11},10^{-12}$ reach their cuts and are valid. The branch continues to $\tilde\omega=0.0025364469$ ($\sigma(0)=6.98\times10^{-313}$, rtol $10^{-11}$), with rtol spreads ≤ $3.1\times10^{-7}$ in $\omega$ and ≤ $6.3\times10^{-7}$ in $Q$. This reproduces the reviewer's control ($\omega\approx0.00253645$). $10^{-300}$ was therefore **the limit of the archived sweep, not a hard double-precision floor**, as r0 had claimed. Precision near the origin is reduced for subnormal data, so this is a finite test only.
- **[HYP]** $\tilde\omega\to0$ as $\sigma(0)\to0$, roughly like $c/\ln(1/\sigma_0)$ with $c$ still drifting (1.822 at the lowest archived point).
  - Loiko–Perapechka–Shnir (2018) state that there is no lower frequency bound for this model (§8). Not proven here.
  - The behaviour of $Q\tilde\omega^2$, $E\tilde\omega$ and $(E/Q)/\tilde\omega$ is compared with a large-charge estimate in the next item (r3).

- **Scalar charge and the large-charge estimate (r3 rewrite; B2-R2-01).** r2 compared the data with the literal LPS formula, which implies $C/\sqrt{Q_{\rm B2}}\to1$, and concluded that B2 "does not confirm" it. **That target was wrong by a factor $\sqrt2$.** The reviewer's finding is accepted; I re-derived it as follows.
  - **[DER] Normalization of the estimate.** *Source of the argument:* Levin and Rubakov (arXiv:1010.0030, PDF retrieved in the r3 session), Lagrangian on p. 1, $L=\tfrac12(\partial\phi)^2-V(\phi)+|\partial\chi|^2-h\phi^2|\chi|^2$, with Eqs. (4)–(10) for $V=0$. *Map to B2:* set $h=1$, $\phi_1=1$, $\phi=\sigma$, $\chi=\psi$. Then their energy density is B2's, $\omega^2f^2+|\nabla f|^2+\tfrac12|\nabla\sigma|^2+\sigma^2f^2$. Their $U(1)$ charge for $\chi=fe^{-i\omega t}$ is $2\omega\!\int\!f^2=Q_{\rm B2}$, and the energy of the confined quanta is $\omega Q$ (in a box, $\int|\nabla f|^2=\omega^2\!\int f^2$). Their hair is $\phi=\phi_1-C/r$, the same sign and definition as B2's $\sigma\simeq1-C/r$. *Premises of the estimate (theirs):* $\sigma=0$ for $r<R$, the $\psi$ quanta confined to $r<R$ in the ground state $\sin(\pi r/R)/r$, and $\sigma$ free for $r>R$. *Result:* minimizing $E(R)=\pi Q/R+2\pi R$ (their Eq. (7)) gives $R=C=\sqrt{Q/2}$ (their Eqs. (8), (10)), $E=2\sqrt2\pi\sqrt Q$ (Eq. (9)) and $\omega=\pi/R$. Hence, **in B2 units**,
    $$\frac{C}{\sqrt{Q}}\to\frac1{\sqrt2},\quad Q\omega^2\to2\pi^2,\quad E\omega\to4\pi^2,\quad \frac{E/Q}{\omega}\to2,\quad C\omega\to\pi,\quad R_{\rm rms}\,\omega\to\pi\sqrt{\tfrac13-\tfrac1{2\pi^2}}=1.67029 .$$
    The last value is my addition: the rms radius of the box ground state, under their confinement premise. *Internal consistency:* the estimate satisfies two exact B2 identities. $4\pi C=4\pi\sqrt{Q/2}=E$ is the virial of the source §3.3. $E/Q=2\omega$ is D1 with $I_{\nabla f}=I_Q$ and $I_{\rm int}\to0$. So $E\omega$ and $C\omega$ carry the same information, and their deviations in the table below are identical.
  - **[DER] Where the literal LPS formula comes from.** LPS Eq. (1) (HTML re-retrieved in r3) has $(\partial_\mu\xi)^2$ with **no** factor $\tfrac12$. With the r1 map ($\mu=0$, $m=1$, $X=\sigma$, $Y=\sqrt2f$; $Q_{\rm LPS}=2Q_{\rm B2}$, $E_{\rm LPS}=2E_{\rm B2}$, $C$ unchanged), the same estimate in LPS units reads $E=\pi Q_{\rm LPS}/R+4\pi R$. That gives $C=R=\sqrt{Q_{\rm LPS}}/2$, which is again $\sqrt{Q_{\rm B2}/2}$. LPS §II instead prints $C=\sqrt{Q/2}$ and attributes it to "qualitative arguments" in Levin–Rubakov. That is the Levin–Rubakov coefficient carried over without converting their charge and kinetic normalization. Read literally, it implies $C/\sqrt{Q_{\rm B2}}\to1$. I do not know whether LPS intended a different definition; on the definitions printed in their Eqs. (1), (4) and (10), the two statements differ by $\sqrt2$.
  - **[NUM] Data vs the consistently normalized estimate** (S§12; valid `lowp` rows; relative deviation = value/target − 1):

    | $\tilde\omega$ | $C/\sqrt{Q}$ | dev. vs $1/\sqrt2$ | $Q\omega^2$ | $E\omega$ (= $C\omega$) | $(E/Q)/\omega$ | $R_{\rm rms}\omega$ | dev. vs literal-LPS 1 |
    |---:|---:|---:|---:|---:|---:|---:|---:|
    | 0.250267 | 0.522699 | −0.2608 | −0.2277 | −0.3504 | −0.1588 | +0.0939 | −0.4773 |
    | 0.084282 | 0.604702 | −0.1448 | −0.1388 | −0.2064 | −0.0785 | +0.0162 | −0.3953 |
    | 0.036627 | 0.640442 | −0.0943 | −0.0926 | −0.1372 | −0.0492 | +0.0046 | −0.3596 |
    | 0.009684 | 0.673074 | −0.0481 | −0.0479 | −0.0712 | −0.0245 | +0.0006 | −0.3269 |
    | 0.005228 | 0.682131 | −0.0353 | −0.0352 | −0.0525 | −0.0179 | +0.0003 | −0.3179 |
    | 0.002637 | 0.689382 | **−0.0251** | −0.0250 | −0.0373 | −0.0126 | +0.00009 | **−0.3106** |

    - Over all 31 valid `lowp` rows, the magnitude of every deviation from the consistently normalized estimate decreases **strictly monotonically** as $\tilde\omega$ decreases. At the lowest archived row ($\tilde\omega=0.002636893336$), $C/\sqrt{Q_{\rm B2}}=0.689382$, which is 2.51% below $1/\sqrt2$ and 31.06% below the literal-LPS value 1. These match the reviewer's numbers.
    - $Q\omega^2=19.2451$ and $E\omega=38.0041$ there, against $2\pi^2=19.7392$ and $4\pi^2=39.4784$.
    - The subnormal control continues the trend: at $\tilde\omega=0.0025364$ (all three rtol values), the $C/\sqrt Q$ deviation is $-0.02458$.
    - The local effective power $d\ln|{\rm dev}|/d\ln\tilde\omega$ of the $C/\sqrt Q$ deviation falls from 0.548 to **0.501** between successive printed rows (S§12).
  - **[HYP]** The leading correction to the estimate scales like $\tilde\omega^{1/2}$. A natural reading is Levin–Rubakov's own wall-thickness estimate (p. 4): $\psi$ penetrates a distance $\Delta r\sim\sqrt{R/m_\chi}$ beyond $R$, and with $m_\chi=1$ and $R=\pi/\omega$ this gives $\Delta r/R\sim(\omega/\pi)^{1/2}$. This is an interpretation of an effective exponent over a finite sample. It is not derived, and logarithmic corrections (cf. the $c/\ln(1/\sigma_0)$ behaviour above) are not excluded.
  - **Status.** The archived data are **finite-sample evidence consistent with** the consistently normalized large-charge estimate. They are inconsistent with the literal-LPS target at every sampled point (the deviation shrinks, but slowly, and toward $1/\sqrt2$). Whether $C/\sqrt{Q_{\rm B2}}\to1/\sqrt2$, $Q\omega^2\to2\pi^2$ and $E\omega\to4\pi^2$ **exactly** is an [OQ] (§10, OQ 4). The estimate is a variational approximation with stated premises, not a theorem. Its authors argue (p. 4), from a WKB estimate of the penetration depth, that Eqs. (8)–(10) "are exact in the large-$Q$ limit" for $Q\gg Q_c\sim8\pi^2/h$; that argument is an estimate, not a proof. (B2's lowest rows have $Q\approx2.8\times10^6\gg8\pi^2\approx79$.) r2's statement "at the observed drift rate this is not indicated" referred to the wrong target and is **withdrawn**.

### 5.5 The high-$\tilde\omega$ end, $\omega\to1$ (analytic control, D5)
- **[NUM]** At the last *valid* branch point, $\varepsilon=0.00979$ ($\tilde\omega=0.9999521$):

  | quantity | B2 | D5 prediction |
  |---|---:|---:|
  | $Q/\varepsilon$ | 22.02606 | $2N=22.02464$ |
  | $(1-E/Q)/\varepsilon^2$ | 0.166677 | $1/6$ |
  | $(dQ/d\omega)\,\varepsilon/\omega$ | $-22.0289$ | $-22.0246$ |

  The deviations shrink like $\varepsilon^2$: $(Q/\varepsilon-2N)/\varepsilon^2$ stays within 14.90–15.18 over all valid branch points with $\varepsilon\in[0.0098,0.141]$ (S§8). This checks the solver against D5 and is consistent with D5 premise 3. It does not prove that premise.

### 5.6 Second solutions (`b2_scan.csv`)
- **[NUM] (r1: stated as an observation; B2-01).** At each of 17 values of $p$ ($10^{-200}$ to $10^4$, $\tilde\omega$ from 0.0039 to 0.9999), the scan of $\hat\omega\in(0,\max(5\hat\omega^*,2A)]$ on 20 000 points **detects** one UNDER→OVER transition, no OVER→UNDER transition, and no unclassified integration.
  - *Not detectable by the scan:* transitions closer together than the scan step ($1/20\,000=5\times10^{-5}$ of the window; r1 wrongly wrote $2.5\times10^{-4}$, B2-R1-05), solutions outside the window, and noded (excited) states.
  - r0 turned the detected count into "exactly one solution". The analytic statement is instead D7 (at most one nodeless decaying solution per $p$), which is independent of the scan's resolution.
- Two different $p$ with the same $\tilde\omega$ (a fold) are a turning point; see §5.2 and §5.8.

### 5.7 Convergence controls (`b2_convergence.csv`; 8 values of $p$, $\tilde\omega=0.019$–$0.997$; valid rows only, S§9)
| Setting (vs base) | valid | max $\lvert\Delta Q/Q\rvert$ | max $\lvert\Delta E/E\rvert$ | max $\lvert\Delta(dQ/d\omega)/(dQ/d\omega)\rvert$ | sign kept |
|---|:-:|---:|---:|---:|:-:|
| rtol $10^{-8}$ / $10^{-9}$ / $10^{-10}$ / $10^{-12}$ | 8/8 each | $6.0\times10^{-9}$ / $6.1\times10^{-10}$ / $5.6\times10^{-11}$ / $5.6\times10^{-12}$ | ≤ $3.7\times10^{-9}$ | ≤ $8.6\times10^{-8}$ | yes |
| thr $10^{-3}$ / $10^{-4}$ / $10^{-5}$ | 8/8 each | $3.0\times10^{-6}$ / $3.6\times10^{-8}$ / $4.1\times10^{-10}$ | $8.3\times10^{-5}$ / $8.6\times10^{-7}$ / $8.9\times10^{-9}$ | $1.8\times10^{-2}$ / $1.8\times10^{-4}$ / $1.9\times10^{-6}$ | yes |
| thr $10^{-7}$ | **7/8** (excluded: $p=300$, central cut failed) | $4.4\times10^{-12}$ | $9.3\times10^{-11}$ | $2.0\times10^{-8}$ | yes |
| fixed step $h=r_c/400,\,/800,\,/1600,\,/3200$ | 8/8 each | $2.8\times10^{-6}$ / $1.4\times10^{-7}$ / $5.2\times10^{-9}$ / $1.7\times10^{-10}$ | $1.5\times10^{-6}$ … $9\times10^{-11}$ | $4.2\times10^{-6}$ … $2.4\times10^{-9}$ | yes |
| start radius $r_0\times10$, $\times10^{-2}$ | 8/8 each | 0 | ≤ $2.7\times10^{-12}$ | ≤ $2.5\times10^{-8}$ | yes |
| derivative step $\delta=10^{-2}$, $10^{-4}$ | 8/8 each | — | — | $1.2\times10^{-5}$, $1.3\times10^{-7}$ | yes |
| bisection tolerance $10^{-10}$ | **0/8** (cuts fail) | excluded | | | |
| **bisection tolerance $10^{-6}$ (negative control)** | **0/8** | excluded; raw $dQ/d\omega=+1.5\times10^6$ at $p=10^{-40}$ | | | **no** (raw) |

- **[NUM] Convergence orders.** Fixed-step errors fall by about 20–30× per halving of $h$, consistent with a 5th-order scheme. The cut-threshold error falls by about 100× per decade of thr, consistent with tail errors ∝ thr².
- **[NUM] Precision of base settings: `conv` suite.** Scope: the 8 values of $p$ in `conv` ($\tilde\omega=0.019$–$0.997$; valid rows only) and the settings in the table. Base $dQ/d\omega$ changes by ≤ $8.6\times10^{-8}$ (rtol), ≤ $2.0\times10^{-8}$ (thr $10^{-7}$, 7 rows), ≤ $2.5\times10^{-8}$ ($r_0$) and ≤ $2.4\times10^{-9}$ (finest fixed step) relative. The derivative step contributes $O(\delta^2)$: $1.2\times10^{-5}$ at $\delta=10^{-2}$ implies ≈ $1\times10^{-7}$ at the base $\delta=10^{-3}$. r1 extended "≲ $10^{-7}$" to "valid points" generally. That was broader than this evidence (B2-R1-02) and is replaced by the region-specific statements below.
- **[NUM] Per-region precision control (r2; `b2_prec.csv`, S§11; B2-R1-02).** Maximum relative change of base values under each variation, at equal $p$, over valid (base, variant) pairs:

  | region (base $\tilde\omega$) | $p$ values | variation | $\tilde\omega$ | $Q$ | $E$ | $E/Q$ (abs.) | $dQ/d\omega$ | $d\omega/d\ln p$ |
  |---|:-:|---|---:|---:|---:|---:|---:|---:|
  | interval: $[0.2134,0.9550]$, incl. the exact ends 0.22 and 0.95 | 7/7 | rtol $10^{-12}$ | $4\times10^{-13}$ | $9\times10^{-13}$ | $1.0\times10^{-12}$ | $2\times10^{-13}$ | $1.9\times10^{-10}$ | $3.4\times10^{-10}$ |
  | | | thr $3\times10^{-7}$ | $1.1\times10^{-11}$ | $4\times10^{-12}$ | $9\times10^{-12}$ | $4\times10^{-12}$ | $1.6\times10^{-10}$ | $3.4\times10^{-10}$ |
  | | | $\delta=3\times10^{-4}$ | — | — | — | — | $1.0\times10^{-7}$ | $8.6\times10^{-8}$ |
  | | | all three (tight) | $1.1\times10^{-11}$ | $3.5\times10^{-12}$ | $8.9\times10^{-12}$ | $4\times10^{-12}$ | $1.0\times10^{-7}$ | $8.5\times10^{-8}$ |
  | low: $[0.0025364,0.1881]$ ($p=10^{-312}\ldots10^{-3}$) | 8/8 | rtol $10^{-12}$ | $1.7\times10^{-7}$ | $3.5\times10^{-7}$ | $1.8\times10^{-7}$ | $9\times10^{-10}$ | $1.6\times10^{-5}$ | $7.4\times10^{-6}$ |
  | | | thr $3\times10^{-7}$ | $6\times10^{-10}$ | $1\times10^{-12}$ | $6\times10^{-10}$ | $4\times10^{-12}$ | $1.3\times10^{-6}$ | $1.3\times10^{-6}$ |
  | | | $\delta=3\times10^{-4}$ | — | — | — | — | $3.8\times10^{-5}$ | $3.8\times10^{-5}$ |
  | | | all three (tight) | $1.7\times10^{-7}$ | $3.5\times10^{-7}$ | $1.7\times10^{-7}$ | $9\times10^{-10}$ | $1.1\times10^{-4}$ | $9.9\times10^{-5}$ |
  | high: $[0.9692,0.99997]$ | 2/3 | tight | $2\times10^{-13}$ | $9\times10^{-12}$ | $1.0\times10^{-11}$ | $2\times10^{-13}$ | $1.1\times10^{-7}$ | $1.5\times10^{-7}$ |

  - *Interval $[0.22,0.95]$ (the target):* the computed slopes are stable to ≈ $10^{-7}$ relative under these variations. The variation is dominated by the derivative step. At the exact ends, $dQ/d\omega=-3076.9499$ at $\tilde\omega=0.22$ and $-82.58143$ at $0.95$, with $E/Q=0.3763735$ and $0.9825674$. These agree with the reviewer's independent endpoint runs ($-3076.95$, $-82.5814$, $0.376374$, $0.982567$).
  - *Deep low end, sign and precision reported separately (B2-R1-02):* **sign** — the computed $dQ/d\omega$ is negative in all 40 low-region rows (8 values of $p$ × 5 settings), and all 40 rows are valid. **Precision** — the slope changes by up to $1.1\times10^{-4}$ relative (tight vs base, at $p=10^{-312}$; $2.2\times10^{-5}$ at $p=10^{-300}$), and $\tilde\omega$ and $Q$ by up to $3.5\times10^{-7}$. So the deep-low-end slopes carry roughly 4 significant digits, not 7. The reviewer's independent stencil control found $1.3\times10^{-4}$ and $1.0\times10^{-4}$ at $p=10^{-300}$ and $10^{-312}$ with slightly different settings. That is the same order; my $p=10^{-300}$ value is smaller, and the difference is not investigated.
  - *Top end:* $p=3\times10^4$ is excluded because its base central solve missed the cut (`cut_ok=0`). Its raw slopes are negative in all 5 settings.
  - These are empirical sensitivities to the listed settings, **not certified error bounds**.
- **[NUM] Tighter-cut branch (r1; B2-04).** `branch --thr 1e-7` has 25 invalid points (21 failed central cuts, 24 with a failed stencil cut), **all at $\tilde\omega\ge0.99559$**; inside $[0.22,0.95]$ all 74 are valid. On the 123 common valid points, the maximum relative change against base is: $Q$ $3.0\times10^{-11}$, $E$ $4.2\times10^{-10}$, $dQ/d\omega$ $4.2\times10^{-7}$. Inside $[0.22,0.95]$ it is $1.3\times10^{-11}$, $1.0\times10^{-11}$ and $1.5\times10^{-10}$; the reviewer's value for the slope is the same.
  - *Mechanism of the failures:* with machine-precision $\hat\omega$, the residual growing mode overtakes the decaying solution when $f/f(0)$ is around $10^{-7}$–$10^{-8}$ for the most diffuse solutions, so a cut at $10^{-7}$ is not always reached. No alternate matching criterion is used; failed-cut points are excluded.
- **[NUM] Negative control.** Loosely converged shooting (relative bisection tolerance $10^{-6}$) gives a **spurious positive** $dQ/d\omega=+1.5\times10^6$ at $p=10^{-40}$, and its cuts fail. The validity flag now catches this. Sign claims about $dQ/d\omega$ require shooting converged far below the $\omega$ spacing used for differencing.
- **[NUM] Integrator self-test** ($\sigma\equiv0$, exact $\sin r/r$): relative error in $f$ of $3.0\times10^{-8}$, $1.7\times10^{-10}$ and $1.5\times10^{-12}$ at rtol $10^{-8}$, $10^{-10}$, $10^{-12}$ (`b2_selftest.txt`).
- **[NUM] Integration failures.** No RMAX, step collapse or step-limit event occurred in any archived run (`b2_diag.txt`). No shooting integration was unclassified.

### 5.8 Between samples: conditional statements (r1; B2-01; r2 rewrite, B2-R1-01)
**What r1 got wrong (accepted).** r1 filtered the samples to $[0.22,0.95]$ *before* pairing neighbours. The analysed gaps therefore ran only from the first retained refine point, $\tilde\omega=0.2201038$, to the last, $0.9499045$. The two end strips $[0.22,0.2201038]$ and $[0.9499045,0.95]$ were not covered: a smooth bump confined to either strip leaves every analysed gap unchanged. r1 also treated the computed (centered-secant) slopes as if they were the exact derivative values at the gap ends.

**r2 construction.**
- *Coverage.* The pool is the valid sampled rows plus the two exact interval-end solves ($\tilde\omega=0.22$ and $0.95$, base settings, `b2_prec.csv`). Every pool gap $[\omega_i,\omega_{i+1}]$ that *intersects* $[0.22,0.95]$ is analysed, including the gaps that contain the interval ends.
  - Refine pool: 577 gaps covering $[0.219999999999999,\,0.950570879298]\supset[0.22,0.95]$, max gap $0.00222$.
  - Coarse branch pool: 76 gaps covering $[0.219999999999999,\,0.951797227026]$, max gap $0.0227$ (S§4).
  - Every analysed gap end has computed slope $<0$, computed $d\omega/d\ln p>0$ and computed $1-E/Q>0$. The least negative slope is $-68.801$ and the smallest $1-E/Q$ is $0.017225$; that end point is the refine sample at $\tilde\omega=0.95057$, just outside the interval. At the exact end $\tilde\omega=0.95$, $1-E/Q=0.017433$.
- *Premises (all explicit; none established):*
  - **P-reg** (regular branch). For every $p$ in the analysed range a nodeless solution exists, and $p\mapsto(\omega,Q,E)$ is $C^1$, with $Q(\omega)$ and $E/Q$ Lipschitz on each gap. Between samples, the branch is the continuation of the sampled solutions. Existence for every $p$ and continuity are *not* proven here; D7 gives only uniqueness at fixed $p$.
  - **P-err($\eta$)** (true values at the gap ends). At each pool point, the exact $Q'(\omega_i)$ and $d\omega/d\ln p$ lie within relative $\eta$ of the computed values, and the exact $1-E/Q$ lies within absolute $\eta_m$. The empirical sensitivities in this interval are ≲ $10^{-7}$ relative for slopes and ≲ $10^{-11}$ for $\omega$, $Q$, $E$ (§5.7). These are consistent with P-err at small $\eta$ but **do not certify it**.
  - **P-pos($\varepsilon_\omega,\varepsilon_{\ln p}$)** (r3; B2-R2-02: sample positions). The true $\tilde\omega$ at each pool point lies within $\varepsilon_\omega$ of the archived value, and the true $\ln p$ within $\varepsilon_{\ln p}$ of $\ln$ of the archived $p$. r2 phrased this only as "exact to the same order", which left the gap-width error and the end coverage unspecified; the reviewer is right. Two of these margins are fixed by printing alone:
    - The solver's $p$ is an exact double input, but `branch` and `refine` print it with `%.6e`. So $\varepsilon_{\ln p}\ge|\ln(p_{\rm printed}/p)|$, which is at most $5\times10^{-7}/(1-5\times10^{-7})<5.1\times10^{-7}$ ([DER]). This value is used.
    - $\tilde\omega$ is printed with 12 decimals (`%.12f`; 15 in `prec`), so $\varepsilon_\omega\ge5\times10^{-13}$ from printing alone. The solver error on top of that is the premise. $\varepsilon_\omega=0$, the r2 exact-abscissa premise, is shown only for comparison.
  - **P-Lip($K$)** (no fast variation inside gaps). On each analysed gap, the exact quantity is Lipschitz with constant $\le K\,L_{\rm obs}$. Here $L_{\rm obs}$ is the largest finite-difference variation of the computed quantity over all analysed gaps ("global") or over the gap and its two neighbours ("local").
- *Elementary lemma [DER].* If $g$ is Lipschitz with constant $L$ on $[a,b]$ with $g(a),g(b)<0$ and $|g(a)|+|g(b)|>L(b-a)$, then $g<0$ on $[a,b]$. Proof: $g(x)\le\min\{g(a)+L(x-a),\,g(b)+L(b-x)\}\le\tfrac12[g(a)+g(b)+L(b-a)]<0$. Apply it to $g=Q'$ (sign change), to $g=-d\omega/d\ln p$ on gaps in $\ln p$ (turning point), and to $g=E/Q-1$ (crossing). **The lemma needs an upper bound on the true gap width** (r3; B2-R2-02). Under P-pos, the true width of gap $i$ is at most $h_i+2\varepsilon_\omega$ in $\omega$, where $h_i$ is the archived width, and at most $h^{\ln p}_i+2\varepsilon_{\ln p}$ in $\ln p$. Under P-err and P-pos, the required Lipschitz constant on gap $i$ is therefore at least
$$L_{\rm req}(\eta,\varepsilon_\omega)=\frac{(1-\eta)\,(|\hat s_i|+|\hat s_{i+1}|)}{h_i+2\varepsilon_\omega},$$
with $\eta_m$ subtracted analogously for $1-E/Q$. The conclusion holds on every analysed gap whenever $K<K_{\max}=\min_iL_{\rm req}/L_{\rm obs}$. $L_{\rm obs}$ is a reference scale computed from the archived values; it is a definition, not an estimate.

**Coverage (r3; B2-R2-02).** In r2 the pool's lower end was the exact-end solve itself, at archived $\tilde\omega=0.219999999999999$. That is a bracketing margin of about $10^{-15}$, so coverage of $\tilde\omega=0.22$ held only under exact abscissas. r3 instead extends the analysed chain to the nearest pool point on each side whose archived $\tilde\omega$ lies outside $[0.22,0.95]$ by at least $10^{-5}$. The exact-end solves become interior pool points.
- Refine pool: 578 gaps, outer points $\tilde\omega_{\rm lo}=0.219695569767$ (margin $3.04\times10^{-4}$) and $\tilde\omega_{\rm hi}=0.950570879298$ (margin $5.71\times10^{-4}$).
- Coarse branch pool: 77 gaps, margins $1.67\times10^{-2}$ and $1.80\times10^{-3}$.

**[DER]** Suppose P-pos holds with $\varepsilon_\omega$ below the smaller margin, and $\omega(p)$ is increasing on the analysed range of $p$. Then the true outer frequencies lie outside $[0.22,0.95]$. The chain of true gaps is connected, so it covers the closed interval. Monotonicity is itself a conclusion of the turning-point test, which is done in $\ln p$, where positions are known to $\varepsilon_{\ln p}$. All tested $\varepsilon_\omega\le10^{-6}$ satisfy the margin condition.

**[CC] Result (S§4, r3 construction).** $K_{\max}$ by pool, $\eta$ and $\varepsilon_\omega$. For $\varepsilon_\omega>0$ the turning test uses $\varepsilon_{\ln p}=5.1\times10^{-7}$:

| pool (gaps) | $\varepsilon_\omega$ | $\eta$ | $Q'$ sign change, global | $Q'$ sign change, local | $\omega(p)$ turning, global | $\eta_m$ | $E/Q=1$ crossing, global |
|---|---:|---:|---:|---:|---:|---:|---:|
| refine + exact ends (578) | 0 (exact abscissas) | 0 / $10^{-2}$ | 1.746 / 1.729 | 185.9 / 184.0 | 68.49 / 67.81 | 0 / $10^{-4}$ | 34.66 / 34.47 |
| | $10^{-12}$ and $10^{-9}$ | 0 / $10^{-2}$ | 1.746 / 1.729 | 185.9 / 184.0 | 68.49 / 67.80 | 0 / $10^{-4}$ | 34.66 / 34.47 |
| | $10^{-6}$ | 0 / $10^{-2}$ | 1.745 / **1.727** | 185.7 / **183.8** | 68.49 / **67.80** | 0 / $10^{-4}$ | 34.56 / **34.36** |
| branch + exact ends (77) | 0 … $10^{-6}$ | 0 / $10^{-2}$ | 0.212 / 0.210 | 5.3 / 5.2 | 1.43 / 1.42 | 0 / $10^{-4}$ | 4.97 / 4.94 |

- *Reading.* Assume P-reg, P-err($\eta\le10^{-2}$, $\eta_m\le10^{-4}$), P-pos($\varepsilon_\omega\le10^{-6}$, $\varepsilon_{\ln p}=5.1\times10^{-7}$) and P-Lip($K$). Then the refined pool excludes, on **all of** $[0.22,0.95]$ including both end strips:
  - a sign change of $dQ/d\omega$, if $K<1.72$ (global form) or $K<183$ (local form);
  - a turning point of $\omega(p)$, if $K<67.8$;
  - a crossing of $E/Q=1$, if $K<34.3$.
- The thresholds displayed in r2 assumed exact abscissas and a lower bracketing margin of about $10^{-15}$. They remain correct as statements **under that premise**, but they are superseded by the table above. Compared with r2, adding the outer gap on each side moves the refine values only in the third or fourth digit (1.753 → 1.746 at $\eta=0$). The position margins up to $\varepsilon_\omega=10^{-6}$ change them by ≤ 0.3%. The r2 construction is still printed in S§4 for comparison.
- On the coarse 77-gap branch pool the *global* form fails for the slope ($K_{\max}=0.21<1$). With the low-side outer gap included, the turning-test threshold also falls to $K_{\max}=1.42$ (r2: 1.71). This is why the refinement is needed.
- **Status.** P-reg, P-err, P-pos (beyond its printing part) and P-Lip are **not established**; a bump confined to a gap violates P-Lip. These are conditional constructions, not results. A rigorous between-sample exclusion would need validated numerics (interval or a-posteriori error bounds for $Q'$ and $\omega'$) or an analytic monotonicity argument. B2 provides neither.

---

## 6. Answers to the sub-claims

| # | Sub-claim | Verdict | Scope |
|---|---|---|---|
| A1 | $E/Q<1$ on $\tilde\omega\in[0.22,0.95]$ | **CONFIRMED at all 74 + 575 sampled valid points and at the two exact interval ends** (computed values; min computed margin $1-E/Q=0.017433$, at $\tilde\omega=0.95$). **Between samples: NOT DETERMINED**; conditional exclusion only, covering the whole closed interval under P-reg, P-err, P-pos and P-Lip (§5.8, r3: $K_{\max}=34.36$ at $\eta_m=10^{-4}$, $\varepsilon_\omega=10^{-6}$) | nodeless spherical M-FLS branch |
| A2 | $E/Q<1$ on the whole sampled branch | **CONFIRMED at every valid sampled point** (880 valid rows, S§13) with $\tilde\omega\in[0.0025364,\,0.99997]$. The upper end, $\tilde\omega=0.999967369952$, is supported only by the rtol-$10^{-12}$ `prec` row at $p=3\times10^4$; the base-settings and 3 flag-invalid `branch` rows near it are raw outputs, which also show $E/Q<1$ (r3; B2-R2-03). Asymptotically $1-E/Q\simeq\varepsilon^2/6\to0^+$ as $\omega\to1$ (D5, formal) | idem; the $\omega\to1$ statement is a formal leading-order derivation |
| A3 | $dQ/d\tilde\omega<0$ on $[0.22,0.95]$ | **CONFIRMED for the computed slopes at all 74 + 575 sampled valid points and at the two exact ends** ($-3076.95$ at 0.22, $-82.58$ at 0.95; $\lvert dQ/d\omega\rvert\ge68.80$). The slopes are stable to ≲ $10^{-7}$ relative under the variations of §5.7 in this interval, with two independent derivative estimates; this is not a certified bound. **Between samples: NOT DETERMINED**; conditional exclusion only, covering the closed interval under P-reg, P-err, P-pos and P-Lip (§5.8, r3: $K_{\max}=1.727$ global, 183.8 local) | idem |
| A4 | $dQ/d\tilde\omega<0$ on the whole sampled branch | **CONFIRMED for the computed slopes at all valid sampled points** (145 branch, 600 refine, 31 lowp, 18 subnormal, 86 of 90 prec rows). The 3 invalid top-end branch points and the 4 invalid prec rows at $p=3\times10^4$ are excluded; their raw slopes are also negative. Precision is region-dependent (§5.7): ≲ $10^{-7}$ relative for $\tilde\omega\ge0.21$, but only ≈ $10^{-4}$ at the deep low end ($\sigma(0)\lesssim10^{-300}$), where the sign is robust and the value is good to about 4 digits. Ends: divergence to $-\infty$ as $\omega\to1$ is formal under D5 (premise 3). Divergence as $\omega\to0$ is a [HYP], consistent with $dQ/d\omega\approx-2Q/\omega$ | idem |
| A5 | A lower endpoint $\tilde\omega_{\min}\approx0.22$ as $\sigma(0)\to0$ | **REFUTED as an endpoint.** The archived branch continues monotonically to $\tilde\omega=0.002636893336$ ($\sigma(0)=6.98\times10^{-301}$), and the subnormal control reaches $0.0025364$ ($\sigma(0)=6.98\times10^{-313}$). The true limiting behaviour (whether $\tilde\omega\to0$) is **NOT DETERMINED** ([HYP]; LPS 2018 state that there is no lower bound) | sampled $p\in[10^{-312},3\times10^4]$ |
| A6 | Turning point / cusp in $E(Q)$ / second branch | (i) **Second nodeless solution with the same $p$: excluded analytically (D7)**, given the decay premises. (ii) Scan: one transition detected per window at 17 values of $p$ ([NUM]). (iii) **Turning point of $\tilde\omega(p)$ / cusp: none detected at sampled points** [NUM]: the computed $d\omega/d\ln p>0$ and the computed slope $\ne0$ at every sample. "No cusp at the samples" follows from D3a only under P-err (§4, D3). **Between samples: NOT DETERMINED**; conditional exclusion only on $[0.22,0.95]$ (§5.8, r3: $K_{\max}=67.80$) | sampled range; excited states not examined |
| A7 | Source's 6 rows ($\tilde\omega,Q,E,E/Q$) | **CONFIRMED within tolerance** (max rel. dev. $4.0\times10^{-4}$ ≤ 0.5%). Three entries differ by more than the printed rounding; cause not identified | the six rows |
| A8 | Source's $dQ/d\tilde\omega$ values as derivatives at the listed $\tilde\omega$ | **REFUTED as local derivatives** (they are backward secants, off by up to 53%). **Sign: CONFIRMED** | the five listed values |
| A9 | "Stable for all $\tilde\omega\in(0,1)$" (source line 56; line 211, "[F] Energetska i klasična stabilnost") | **NOT DETERMINED** as a stability statement. B2 supports something narrower: both *criteria* hold, as computed values, at every **valid** sampled point with $\tilde\omega\in[0.0025364,0.99997]$ (upper end: one rtol-$10^{-12}$ `prec` row; r3, B2-R2-03), and asymptotically (formally) as $\omega\to1$ | see §7–8 |

---

## 7. What each criterion establishes for this system, and what it does not

**$E/Q<1$** (energetic criterion against dispersal).
- *Establishes* (D4, conditional on its premises): the soliton cannot decay **completely** into free $\psi$ quanta plus $\sigma$ radiation, because any such final state with $\sigma\simeq1$ wherever $\psi$ lives has $E\ge|Q|$.
- *Does not establish:* stability against small perturbations, partial radiation, deformation to non-spherical configurations, or decay into other bound states. It is a global energy comparison, not a dynamical statement.
- *Massless-$\sigma$ caveat:* because the $\sigma$ field is long-range, "free quanta" must be defined with $\sigma\to1$. D4 also needs the cross term $\int(\sigma^2-1)|\psi|^2$ to vanish asymptotically, which is an assumption about the late-time state.

**$dQ/d\tilde\omega<0$** (the slope criterion).
- *Observed here [NUM]:* at each sampled point the **computed** slope is negative, with the empirical precision of §5.7. *Conditional [CC]:* if the exact slope at a sample is within relative $\eta<1$ of the computed one (P-err), then $E(Q)$ has no cusp there (D3a) and is strictly concave in some neighbourhood (D3b). r1 stated this without the P-err premise (B2-R1-01). Concavity over whole intervals and intra-family subadditivity are **conditional** on H-mono, H-conc and H-ext (D3c–d), which are not established between samples.
- *Origins of the criterion, distinguished (r1; B2-07):*
  - **Vakhitov–Kolokolov (1973)** introduced the slope criterion for stationary solutions of a single-field NLS-type equation with saturating nonlinearity. By the standard attribution it is a criterion of *linear* (spectral) stability. I could not retrieve the paper or its abstract in my session. The reviewer reports that the journal abstract scopes it to linear perturbation theory. **Not verified by me.**
  - **Grillakis–Shatah–Strauss (1987)** give a *conditional orbital-stability theorem* for abstract Hamiltonian systems with symmetry. Under their assumptions (well-posedness, a $C^1$ curve of bound states, and spectral conditions on the Hessian operator defined on the phase space: one simple negative eigenvalue, kernel spanned by the symmetry generator, rest of the spectrum positive and bounded away from zero), stability or instability is decided by the convexity of $d(\omega)$, i.e. by the sign of the slope in the nondegenerate case. I could not retrieve the primary text. The assumption wording above is from the retrieved secondary source arXiv:2506.23166, §2, Theorem 2.1. Shatah (1983) treats single-field Klein–Gordon standing waves; bibliographic data only.
- *Not established for this coupled massless-$\sigma$ system:*
  1. none of the GSS assumptions has been verified for M-FLS. r1 **withdraws** the r0 claim that Assumption 3 "fails": D6 is an $L^2$ statement and says nothing about the phase-space operator.
  2. the negative index of the phase-space Hessian was not computed.
  3. everything is restricted to the X0 spherical ansatz. Two spectral questions must be kept apart (r2; B2-R1-03). The **radial ($\ell=0$) question** has the phase direction as the only symmetry-generated kernel candidate. The **full-space question** has at least three additional translation kernel directions, given the domain premise of D6. A GSS-type statement for the full space must account for them. B2 addresses neither question beyond D6.

**Verdict on VK for M-FLS.** For this coupled system with massless $\sigma$, the slope criterion is **not a proven sufficient condition** for stability: no theorem whose hypotheses have been verified for M-FLS is available to the author. The reason is *unverified hypotheses*, not *refuted* ones. At present the criterion is a **heuristic/energetic indicator**: a negative sampled slope, absence of a cusp at sampled points, and local concavity of $E(Q)$. Labelling it "[F]" (established) stability in the source overstates its status. Whether GSS, or a variant (for example via a $\sigma$-reduced variational problem), applies to M-FLS is an **[OQ]**. I can cite no exact reference for such an application.

**Schrödinger–Newton limit.** The leading-order reduction of D5 is formal. SN ground-state orbital stability is a theorem *for the SN/Choquard equation*. The source cites Lieb 1977 and Cazenave–Lions 1982. The reviewer reports retrieving Cazenave–Lions §IV (Theorems IV.1–IV.2); my retrieval attempt was refused by the proxy, so this is **not verified by me**. Transferring that stability to the full relativistic two-field M-FLS system near $\omega\to1$ is an **[OQ]**, not a theorem.

---

## 8. Assessment of "stable for all $\tilde\omega\in(0,1)$"

- **What the evidence supports [NUM + DER]:** solutions exist under the spherical ansatz, and both criteria ($E/Q<1$, $dQ/d\omega<0$) hold at every **valid** sampled point with $\tilde\omega\in[0.0025364,0.99997]$. That is 880 valid rows: 145 branch, 600 refine, 31 lowp, 18 subnormal and 86 `prec`, the last including the two exact ends $\tilde\omega=0.22$ and $0.95$. The uppermost valid point, $\tilde\omega=0.999967369952$, is the rtol-$10^{-12}$ `prec` row at $p=3\times10^4$. The base-settings `prec` row there and the 3 flag-invalid top-end `branch` rows are raw outputs; they also satisfy both inequalities, but they are not counted (r3; B2-R2-03). These are statements about computed values, with the region-dependent precision of §5.7. At leading order and formally, they also hold asymptotically as $\omega\to1$ (D5). The sampled range is wider than the source's $[0.22,0.95]$ in both directions.
- **What it does not support:**
  1. "Stable" in any dynamical sense. The criteria are not proven sufficient here (§7). The only dynamical evidence in the source is one finite-time, spherically symmetric +5% amplitude test at $\tilde\omega=0.474$ (register §4.1). B2 adds none.
  2. The gaps between samples, including the end strips of $[0.22,0.95]$ (§5.8, conditional on P-reg, P-err, P-pos and P-Lip only), and the intervals $(0,0.0025364)$ and $(0.99997,1)$. At the ends the statements rest on extrapolation ([HYP], low end) or a formal expansion ([DER] under premise 3, high end).
  3. Any non-spherical perturbation (X4) or formation (X5).
- **Suggested restatement** (for the owner or a future living-document update; historical files are not edited): *"Within the stationary spherically symmetric ansatz, the nodeless M-FLS branch satisfies $E<Q$ and $dQ/d\omega<0$ (computed values) at all valid sampled $\omega\in[0.0025,0.99997]$, with no turning point or cusp detected at the samples; these are energetic/VK-type criteria, not a proof of stability for this coupled system with a massless field."*
- **Literature consistency.** Loiko, Perapechka and Shnir (PRD 98, 045018 (2018), arXiv:1805.11929, HTML retrieved in session) study the same potential-free FLS system (their Eq. (8) with $\mu=0$, $m=1$, $X=\sigma$, $Y=\sqrt2 f$).
  - They state that there is no lower bound on the frequency, and they call the hairy Q-balls classically stable over the whole frequency range on the basis of the $E$–$Q$ diagram (their Fig. 3, line $E=mQ$).
  - B2 agrees on the absence of an $\omega_{\min}$ in the sampled range and on $E<Q$ at the samples.
  - B2's classification of the stability claim is more conservative: a criterion, not a theorem.
  - Large-$Q$ scalar charge (r3 correction; B2-R2-01): their printed $C=\sqrt{Q/2}$ implies $C/\sqrt{Q_{\rm B2}}\to1$ on their own definitions. The Levin–Rubakov argument it cites gives $1/\sqrt2$ in B2 units once the normalization is converted (§5.4). B2's data are inconsistent with the former in the sampled range. They are consistent with the latter as finite-sample evidence (2.5% below at the lowest point, with a shrinking deviation); the exact limit is open. r2 said B2 "does not confirm" the relation without making this distinction.
  - B2 appears to be the same model class and makes **no novelty claim**.

---

## 9. Classified-statement table

| ID | Statement | Class | Evidence | Scope |
|---|---|---|---|---|
| S1 | Model equations, units, $\sigma(\infty)=1$, definitions of $Q$ and $E$ | MA | source §3.3 lines 125–131; `e7_radial.cpp:280–310` | M-FLS only |
| S2 | Stationary spherically symmetric ansatz $\psi=fe^{-i\omega t}$ (X0) | MA | task assumptions | all results below |
| S3 | Scaling symmetry $(f,\sigma,\omega)\to(\lambda f(\lambda r),\lambda\sigma(\lambda r),\lambda\omega)$ | DER | direct substitution | M-FLS ODEs |
| S4 | $E/Q=\omega(1+I_{\nabla f}/I_Q)>\omega$ | DER (premises: source identities) | D1; §5.3 | smooth finite-energy radial solutions |
| S5 | $dE/d\omega=\omega\,dQ/d\omega$ | DER (critical-point premise, $C^1$ branch) | D2; residual ≤ $4.3\times10^{-7}$ (branch), ≤ $4.2\times10^{-8}$ in $[0.22,0.95]$ | $C^1$ branch |
| S6a | Exact $Q'\ne0$ at a point ⇒ no cusp there; with a $C^2$ branch and exact $Q'<0$, local strict concavity | DER | D3a–b | any point where the exact premise holds |
| S6a′ | No cusp and local concavity **at the sampled points** | CC (premise P-err: exact slope within relative $\eta<1$ of the computed slope); without P-err, NUM about computed slopes only | D3 application; §5.7 | sampled points (r2; B2-R1-01) |
| S6b | Interval concavity, no cusp on intervals, intra-family subadditivity | CC (hypotheses H-mono, H-conc, H-ext) | D3c–d | spherical branch |
| S7 | Configurations with $\sigma\ge1$ have $E\ge\lvert Q\rvert$; complete dispersal is impossible if $E<Q$ | DER (premises in D4) | D4 | M-FLS, stated premises |
| S8 | SN limit: $Q\simeq2N\varepsilon$, $1-E/Q\simeq\varepsilon^2/6$, $dQ/d\omega\simeq-2N\omega/\varepsilon$; $T=N/3$ | DER (formal; premise 3 for the slope) | D5; `sn`; §5.5 | $\omega\to1$ |
| S9 | Spatial Hessian in real $L^2$ coordinates has blocks $2L_\omega,2L_\omega,-\Delta+2f^2$ and coupling $4\sigma f$; $[0,\infty)\subset\mathrm{spec}(\mathcal H_\omega)$ | DER (direct second variation; self-contained Weyl sequence) | D6 (r2 normalization) | spatial $L^2$ realization only; says nothing about GSS Assumption 3 |
| S9′ | Kernel contains the phase direction; in full space also three translation directions (domain premise) | DER (premise: localized smooth profile; translation derivatives in the domain) | D6 (r2) | spatial $L^2$ Hessian; radial sector: phase direction only symmetry-generated candidate |
| S10 | At most one nodeless exponentially decaying hat solution per $p$ | DER (comparison/Wronskian; reviewer's argument, re-derived) | D7 | fixed $p$; not folds in $\omega(p)$ |
| S11 | 6 source rows reproduced, max dev $4.0\times10^{-4}$; 3 entries exceed printed rounding | NUM | `match`; S§6 | six $\tilde\omega$ |
| S12 | Source $dQ/d\omega$ are backward secants; inside sampled local-slope ranges; signs correct | NUM + DER | `e7_radial.cpp:474–477`; S§7 | five values |
| S13 | $E/Q<1$ at all valid sampled points (880 rows) | NUM | `branch`, `refine`, `lowp`, `subn`, `prec`; S§13 | valid samples with $\tilde\omega\in[0.0025364,0.99997]$; upper end from the rtol-$10^{-12}$ `prec` row only (r3) |
| S14 | $dQ/d\omega<0$ at all sampled valid points; least negative $-68.80$ near 0.87; non-monotone | NUM | idem | sampled points |
| S15 | $\omega$ increasing and $d\omega/d\ln p>0$ at all samples; no turning point detected at samples | NUM | `branch`, `refine` | sampled points |
| S16 | Between-sample exclusion of sign change / turning / $E/Q=1$ crossing on the whole closed interval (end strips included) | CC (premises P-reg, P-err($\eta\le10^{-2}$, $\eta_m\le10^{-4}$), P-pos($\varepsilon_\omega\le10^{-6}$, $\varepsilon_{\ln p}=5.1\times10^{-7}$), P-Lip($K$) with $K<1.72$ / $67.8$ / $34.3$; outer pool point on each side with margin $\ge3.0\times10^{-4}$) | §5.8 (r3) | $[0.22,0.95]$ |
| S16′ | Under P-pos with $\varepsilon_\omega$ below the outer margins and $\omega(p)$ increasing, the true gap chain covers $[0.22,0.95]$; the lemma's width input is $h_i+2\varepsilon$ | DER | §5.8 (r3; B2-R2-02) | the analysed pools |
| S17 | One UNDER→OVER transition detected per window at 17 values of $p$ | NUM | `scan` ×17 | windows/resolution of §5.6 |
| S18 | Virial ratios equal 1 within $2.6\times10^{-9}$ at all valid points | NUM | §5.3 | sampled points |
| S19 | Converged: rtol, thr (outer radius), $h$, $r_0$, $\delta$ (valid rows; one thr $10^{-7}$ row excluded) | NUM | `conv` | 8 values of $p$, $\tilde\omega=0.019$–$0.997$ |
| S19′ | Computed slopes stable to ≲ $1.1\times10^{-7}$ relative in $[0.2134,0.9550]$ (exact ends included) and the high region; ≈ $1.1\times10^{-4}$ at the deep low end, where all 40 computed signs are negative | NUM | `prec`; S§11 | the 18 `prec` values of $p$ and the 4 variations listed; not certified |
| S30 | Exact-end values: $dQ/d\omega=-3076.95$, $E/Q=0.376374$ at $\tilde\omega=0.22$; $-82.5814$, $0.982567$ at $0.95$ | NUM | `prec` | two points |
| S31 | Charge convention: B2 (task, legacy code) $Q=+2\omega\!\int\!f^2$; source line 120 prints the opposite sign | MA (adopted convention) + DER (sign of $\mathrm{Im}\,\psi^*\partial_t\psi=-\omega f^2$) | §2; `Faza_A_B…:120`; `e7_radial.cpp:304`, `:389` | definitions only |
| S20 | Loose shooting can flip the sign of $dQ/d\omega$ (and fails the cut) | NUM (negative control) | `conv`, btol1e-6 | this solver |
| S21 | Branch continues monotonically to $\tilde\omega=0.002636893336$ (archived) and $0.0025364$ (subnormal control) | NUM | `lowp`, `subn` | those samples |
| S22 | $\omega\to0$ as $\sigma(0)\to0$ ($\sim c/\ln(1/\sigma_0)$); $dQ/d\omega\to-\infty$ there | HYP | §5.4; LPS 2018 | M-FLS radial |
| S23 | (r3 rewrite) $C/\sqrt{Q_{\rm B2}}=0.689382$ at the lowest archived point: 2.51% below the consistently normalized Levin–Rubakov value $1/\sqrt2$, and 31.06% below the literal-LPS value 1. Over the 31 valid `lowp` rows, the deviations of $C/\sqrt Q$, $Q\omega^2$, $E\omega$, $(E/Q)/\omega$, $C\omega$ and $R_{\rm rms}\omega$ from the estimate all shrink strictly monotonically as $\omega$ decreases. The effective exponent of the $C/\sqrt Q$ deviation tends to 0.501 | NUM | `lowp`, `subn`; S§12 | sampled range $\tilde\omega\ge0.0025364$; finite-sample evidence, not a limit |
| S32 | Levin–Rubakov's large-charge estimate in B2 units gives $C/\sqrt Q\to1/\sqrt2$, $Q\omega^2\to2\pi^2$, $E\omega\to4\pi^2$, $(E/Q)/\omega\to2$; it satisfies $4\pi C=E$ and D1 exactly | DER (premises: theirs, i.e. $\sigma=0$ inside $R$, confined box ground state, free $\sigma$ outside; map $h=\phi_1=1$, $\phi=\sigma$, $\chi=\psi$) | Levin–Rubakov Eqs. (4)–(10), retrieved r3; §5.4 | large-$Q$ approximation only |
| S33 | LPS's printed $C=\sqrt{Q/2}$ equals the Levin–Rubakov coefficient without conversion to LPS's normalization; converted, it is $C=\sqrt{Q_{\rm LPS}}/2$ | DER (equation comparison: LPS Eqs. (1), (4), (10) vs Levin–Rubakov) | §5.4 | the two printed formulas |
| S34 | The leading correction to the estimate scales as $\tilde\omega^{1/2}$, consistent with the Levin–Rubakov penetration depth $\sqrt{R/m_\chi}$ | HYP | S§12 effective exponents; Levin–Rubakov p. 4 | low-$\omega$ end; logarithmic corrections not excluded |
| S24 | GSS: under Assumptions 1–3, convexity of $d(\omega)$ decides orbital stability; VK: linear slope criterion for single-field NLS | EST (primary texts **not** retrieved by me; GSS wording via retrieved secondary source) | GSS 1987; VK 1973; arXiv:2506.23166 §2 | those settings only |
| S25 | For M-FLS, the slope criterion is not a proven sufficient condition (hypotheses unverified); it is a heuristic/energetic indicator | DER (from S9's limited scope, S24, absence of verified hypotheses) | §7 | M-FLS, X0 |
| S26 | GSS assumptions hold or fail for M-FLS on its phase space | OQ | — | — |
| S27 | SN orbital stability transfers to M-FLS as $\omega\to1$ | OQ | — | — |
| S28 | "Stable for all $\omega\in(0,1)$" is supported only at the criterion level and only at sampled points | DER (assessment) | §8 | M-FLS radial |
| S29 | The model is the potential-free FLS model of LPS 2018 (up to $Y=\sqrt2f$) | DER (equation comparison) | LPS Eq. (8), retrieved | equations only |
| — | Scope (N3): nothing here constrains the foundational Dynamic-Space Hypothesis beyond the M-FLS radial model class | scope statement (methodological) | neutrality standard N1, N3 | — |

---

## 10. Open questions

1. **[OQ]** Construct the phase-space Hessian of M-FLS (fields and momenta; massless $\sigma$ in an $\dot H^1$-type energy space) and determine its negative index and kernel, in the radial ($\ell=0$) and $\ell\ge1$ sectors. Do the GSS assumptions hold?
2. **[OQ]** If they do not hold as stated, is there an orbital-stability theorem covering a massless partner field, for example via a $\sigma$-reduced variational problem? No exact reference is known to the author.
3. **[OQ]** Rigorous between-sample control: validated numerics (interval arithmetic or a-posteriori error bounds) for $Q'(\omega)$ and $\omega'(p)$ on $[0.22,0.95]$, or an analytic monotonicity argument.
4. **[OQ] (r3 rewrite; B2-R2-01)** The true $\omega\to0$ asymptotics. Does $c=\lim\omega\ln(1/\sigma_0)$ exist? Do the consistently normalized Levin–Rubakov limits hold **exactly**: $C/\sqrt{Q_{\rm B2}}\to1/\sqrt2$, $Q\omega^2\to2\pi^2$, $E\omega\to4\pi^2$? (The literal LPS formula would give $C/\sqrt{Q_{\rm B2}}\to1$; see §5.4.) The data approach the former monotonically, with deviation $\approx2.5\%$ at $\tilde\omega=0.0026$ and effective exponent $\approx\tfrac12$. A matched-asymptotics derivation of the correction term, or a log-variable solver reaching far below $\sigma(0)\sim10^{-312}$, would settle this.
5. **[OQ]** Direct dynamical tests (X3 beyond the one source test; X4 non-spherical; long-time behaviour), especially at the extreme ends of the branch.
6. **[OQ]** Excited (noded) radial states and their criteria. Not examined here.
7. **[OQ]** The origin of the three sub-0.05% source-table differences that exceed the printed rounding.
8. **[OQ] (r2)** Can the between-sample premises be discharged? P-reg needs existence for every $p$ and continuity of the branch; D7 gives only uniqueness at fixed $p$. P-err needs certified error bounds on the computed $Q'$, $\omega'$ and $E/Q$ at the samples. P-pos (r3) needs a certified bound on the computed $\tilde\omega$ beyond its printing rounding. P-Lip needs a bound on $Q''$, $\omega''$ and $(E/Q)'$ inside gaps.
9. **[OQ] (r2)** Radial versus full-space spectral problem: in the $\ell=0$ sector, is the kernel of the (phase-space) Hessian exactly the phase direction? In full space, do the translation derivatives lie in the operator domain, and are phase plus translations the whole kernel?
10. **[OQ] (r2)** Why the deep-low-end slope sensitivity is about $10^{-4}$, three orders above the interval value. The rtol and $\delta$ variations dominate (§5.7); subnormal or near-underflow arithmetic near the origin is a plausible cause ([HYP], untested). A log-variable formulation would test this.

---

## 11. Reproducibility

**Toolchain:**
- Apple clang version 21.0.0 (clang-2100.3.34.2), target arm64-apple-darwin25.6.0;
- Python 3.14.8 (standard library only);
- Darwin 25.6.0.

**Runtime.**
- r3 run (2026-12-01): 64 s wall in total. Per step: branch 3 s, branch thr $10^{-7}$ 4 s, refine 9 s, match 3 s, conv 2 s, lowp 3 s, subn 9 s, sn <1 s, prec 11 s, scan 18 s, analyzer <1 s.
- r2 run: about 4.6 min (276 s). The r1 runs took about 3 min without `prec`.
- The difference is host load or hardware; the solver code is unchanged since r2.

**Determinism (r3).** The solver was not changed in r3. Only `b2_analyze.py` changed: it adds the r3 part of S§4, the uppermost-valid line in S§11, and new S§12–13. A full `b2_run_all.sh` regeneration reproduced **all 12 data files byte-identically to r2** (`shasum -a 256 -c` against hashes recorded before the run). Only `b2_summary.txt` changed, and it equals the standalone analyzer output byte for byte (`cmp`).

**Determinism (r1–r2).** r1: two consecutive full runs produced byte-identical outputs for all 12 files. r2: the r2 solver (with the added `prec` mode) regenerated all 10 r1 data products byte-identically to r1 (`shasum -a 256 -c` against the r1 hashes). Only `b2_diag.txt` (new `prec` section) and `b2_summary.txt` (new S§4/§10/§11 content) changed. `b2_prec.csv` was byte-identical between a standalone run and the full pipeline run, and a second full r2 pipeline run reproduced all 13 output files byte for byte (`shasum -a 256 -c`; second-run wall time about 4.3 min). In this sandbox, `TMPDIR` had to point to a writable directory for clang.

```sh
# from the repository root
sh sim/lab/b2_run_all.sh                       # builds sim/lab/build/b2_mfls_branch and regenerates everything
# equivalently, step by step:
clang++ -O2 -std=c++17 -Wall sim/lab/b2_mfls_branch.cpp -o sim/lab/build/b2_mfls_branch
B=sim/lab/build/b2_mfls_branch
for r in 1e-8 1e-10 1e-12; do $B selftest --rtol $r; done > data/lab/b2_selftest.txt
$B branch            > data/lab/b2_mfls_branch.csv     # 148 points, local + grid derivatives, validity flags
$B branch --thr 1e-7 > data/lab/b2_branch_thr1e-7.csv  # tighter-cut control on the same grid
$B refine 600        > data/lab/b2_refine.csv          # 600 points, omega ~ [0.2134, 0.9550]
$B match             > data/lab/b2_source_match.csv    # p tuned so omega equals each source omega exactly
$B conv              > data/lab/b2_convergence.csv     # rtol / thr / r0 / bisection tol / delta / fixed step (+ flags)
$B lowp              > data/lab/b2_lowp.csv            # sigma(0) = 1e-2 ... 1e-300, with derivatives and flags
$B subn              > data/lab/b2_subnormal.csv       # p = 1e-300 ... 1e-312 x rtol 1e-10, 1e-11, 1e-12
$B sn                > data/lab/b2_sn_limit.txt        # Schroedinger-Newton ground state (D5 control)
$B prec              > data/lab/b2_prec.csv            # r2: exact ends omega=0.22/0.95 + 16 p values x 5 settings
for p in 1e-200 1e-40 1e-10 1e-4 1e-3 3.7e-3 1e-2 0.03 0.1 0.3 1 3 10 30 100 1000 1e4; do $B scan $p 20000 5; done  # (+header) > data/lab/b2_scan.csv
python3 -I sim/lab/b2_analyze.py data/lab > data/lab/b2_summary.txt
```
`b2_run_all.sh` also writes the stderr integration-failure diagnostics of every run to `data/lab/b2_diag.txt`.

**Files.**
- Code: `sim/lab/b2_mfls_branch.cpp` (solver), `sim/lab/b2_analyze.py` (checks), `sim/lab/b2_run_all.sh`, `sim/lab/.gitignore` (ignores `build/`).
- Data: `data/lab/b2_mfls_branch.csv`, `b2_branch_thr1e-7.csv`, `b2_refine.csv`, `b2_convergence.csv`, `b2_source_match.csv`, `b2_lowp.csv`, `b2_subnormal.csv`, `b2_scan.csv`, `b2_sn_limit.txt`, `b2_selftest.txt`, `b2_prec.csv` (r2), `b2_diag.txt`, `b2_summary.txt`.

**Repository checks (AGENTS.md), r3 (2026-12-01; same results as r2).** These were run on an `rsync` copy of the r3 workspace (excluding `sim/lab/build` and `.lab`) under `sim/lab/build/scratch/repo`, deleted afterwards. `make verify` and `make replay-check` used `python3` = 3.14.8 (Homebrew); `make stage0-verify` was run with `/opt/homebrew/bin` first on PATH. `g++` resolves to the Apple clang above; Python is 3.14.8. The snapshot has no Git metadata, so there is **no exact-head attestation**. The reviewer reports that `make stage0-verify` fails with the system Python 3.9.6, because the unchanged generator uses a `Path | None` annotation; it passes with Python ≥ 3.10 first on PATH.
- `make verify`: exit 0, "SUMMARY: 30 passed, 0 failed".
- `make replay-check`: exit 0. "REPLAY REGRESSION CHECKS: 82 passed, 0 failed" for `--check`, and "BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed". `--self-test-fail` returned the required status 1 with exactly 1/82 failed (the visible "81 passed, 1 failed" line is this negative control).
- `make stage0-verify`: exit 0. "VERIFIED OK" for optimize=0 and 1 (203 manifest entries, 18 CSVs, manifest sha256 `41af16aa…a29991`), and both corruption controls rejected the altered copy.

These must be re-run on the exact PR head before merge.

---

## 12. References

"Retrieved" means retrieved **by the author in the r3 session** (2026-12-01). r3 retried GSS (academia.edu), VK (radiophysics.unn.ru abstract) and Cazenave–Lions (scispace PDF), the URLs the reviewer used. All three were refused by the proxy, as in r1 and r2. Items the reviewer reports retrieving, but I could not, are marked as such and are not counted as verified. (r3 also repairs this table: in r2 several inline formulas had lost their opening `$C`, `$Q_`, `$E_` and `$H_` tokens.)

| Reference | Identifier | Used for | Retrieved by author in session? |
|---|---|---|---|
| A. Levin, V. Rubakov, "Q-balls with scalar charges", *Mod. Phys. Lett. A* **26**, 409–413 (2011) (arXiv v1 PDF title: "Q-balls with scalar charge."), Lagrangian on p. 1, Eqs. (4)–(10), penetration estimate p. 4 | arXiv:1010.0030 | large-charge estimate $E(R)=\pi Q/R+2\pi R$, $C=R=\sqrt{Q/2}$ in their normalization; normalization map to B2 (§5.4) | **yes** (r3: arXiv abstract page with journal reference, and the full v1 PDF; Lagrangian, Eqs. (1)–(12) and the p. 4 WKB estimate read) |
| V. Loiko, I. Perapechka, Ya. Shnir, "Q-balls without a potential", *Phys. Rev. D* **98**, 045018 (2018) | arXiv:1805.11929; doi:10.1103/PhysRevD.98.045018 | same model class (Eqs. (1), (6)–(8), (10)); no $\omega_{\min}$; printed $C=\sqrt{Q/2}$ attributed to Levin–Rubakov (§5.4: normalization not converted); $E$–$Q$ stability heuristic (Fig. 3) | **yes** (r3: HTML §II re-retrieved. Read: Eq. (1) $(\partial_\mu\xi)^2+|\partial_\mu\phi|^2-m^2\xi^2|\phi|^2-U$ with no factor $\tfrac12$; charge Eq. (4); energy Eq. (6); $Q=8\pi\omega\!\int\!r^2Y^2$ Eq. (7); field equations Eq. (8); $X\sim1-C/r$ Eq. (10); the sentence giving $C=\sqrt{Q/2}$ "from some qualitative arguments [15]", where [15] is Levin–Rubakov. The map $Q_{\rm LPS}=2Q_{\rm B2}$, $E_{\rm LPS}=2E_{\rm B2}$ was re-derived from these. The no-$\omega_{\min}$ statement and Fig. 3 were read in r1/r2 and not re-read in r3) |
| F. Agostinho, S. Correia, H. Tavares, "Stability transitions of NLS action ground-states on metric graphs", arXiv:2506.23166 (2025), §2, (A1)–(A3), Theorem 2.1 | arXiv:2506.23166 | secondary statement of the GSS assumptions and the slope criterion; $H_\lambda$ defined from the Hessian form on $X$ | **yes** (r3: HTML §2 re-retrieved; (A1)–(A3), the duality definition $\langle H_\lambda v,w\rangle=\langle S_\lambda''v,w\rangle$ and Theorem 2.1 re-read) |
| R. Friedberg, T. D. Lee, A. Sirlin, "Class of scalar-field soliton solutions in three space dimensions", *Phys. Rev. D* **13** (10), 2739 (1976), published 15 May 1976 (end page not shown on the retrieved page) | doi:10.1103/PhysRevD.13.2739 | origin of the FLS model (historical context only) | **yes, abstract page only** (APS, r3 re-retrieval: title, authors, volume, issue, start page, date); full text not retrieved |
| M. Grillakis, J. Shatah, W. Strauss, "Stability theory of solitary waves in the presence of symmetry, I", *J. Funct. Anal.* **74**, 160–197 (1987) | doi:10.1016/0022-1236(87)90044-9 | conditional orbital-stability theorem | **no** (proxy refusal / HTTP 403); reviewer reports retrieving the primary text |
| N. G. Vakhitov, A. A. Kolokolov, "Stationary solutions of the wave equation in a medium with nonlinearity saturation", *Radiophys. Quantum Electron.* **16**(7), 783–789 (1973) | doi:10.1007/BF01031343 | linear slope criterion (attribution) | **no** (proxy refusal; Springer login redirect); reviewer reports the journal abstract scopes it to linear perturbation theory |
| T. Cazenave, P.-L. Lions, "Orbital stability of standing waves for some nonlinear Schrödinger equations", *Commun. Math. Phys.* **85**, 549–561 (1982), §IV, Thms IV.1–IV.2 | doi:10.1007/BF01403504 | SN/Choquard orbital stability cited by the source | **no** (proxy refusal); reviewer reports retrieving §IV |
| J. Shatah, "Stable standing waves of nonlinear Klein-Gordon equations", *Commun. Math. Phys.* **91**, 313–327 (1983) | doi:10.1007/BF01208779 | context only | **no** |
| T. D. Lee, Y. Pang, "Nontopological solitons", *Phys. Rep.* **221**, 251–350 (1992) | doi:10.1016/0370-1573(92)90064-7 | Q-ball background (context only) | **no** |
| E. H. Lieb, "Existence and uniqueness of the minimizing solution of Choquard's nonlinear equation", *Stud. Appl. Math.* **57**, 93–105 (1977) | doi:10.1002/sapm197757293 (as given by the reviewer) | cited by the source; not relied on | **no** |
| M. Reed, B. Simon, *Methods of Modern Mathematical Physics I: Functional Analysis* (1980), Thm VII.12 | book | general Weyl criterion (D6 is self-contained and does not rely on it) | **no** |

---

## 13. Responses to review

### 13.1 r0 → r1 (findings B2-01 to B2-08)

| Finding | Response |
|---|---|
| **B2-01** (major) | Accepted. Sign and criterion statements are now made at sampled points only (reading rule; §6 A1, A3, A4, A6). Between-sample behaviour is "NOT DETERMINED", with explicit conditional constructions (§5.8). D3 is split into a local DER and two CCs with named hypotheses (H-mono, H-conc, H-ext); "unconditional" is removed. Scan counts are NUM (§5.6). The fixed-$p$ uniqueness is added as D7, re-derived. A 600-point refinement was added; it does not change the logical status. |
| **B2-02** (major) | Accepted. D6 is re-scoped to the spatial $L^2$ realization, with a self-contained Weyl-sequence proof. The inference "GSS Assumption 3 fails" is withdrawn. GSS applicability is an OQ (§7, S26). VK (linear criterion) and GSS (conditional orbital theorem) are distinguished. |
| **B2-03** (major) | Accepted. `lowp` now archives the centered slope, the identity residual and both stencil flags for all 31 points (§5.4). Low-end divergence remains a HYP. |
| **B2-04** (major) | Accepted. Both stencil cut flags are exposed. RMAX/FAIL are separated from UNDER and counted. A `valid` flag exists, and precision summaries use valid rows only, with exclusions listed (§5.7). The false "≤ $4\times10^{-10}$" bound is replaced by the actual qualifying-row maxima, and the $\delta^2$ floor is explained (§5.3). The tighter-cut branch run is archived. This also exposed 3 previously undetected invalid stencils at $\tilde\omega\ge0.99994$. |
| **B2-05** (minor) | Accepted. The rounding-only explanation is removed, and the three exceeding entries are listed (§5.1). |
| **B2-06** (minor) | Accepted. The archived minimum 0.002636893336 is used, and the subnormal control is archived (reaching 0.0025364). The "hard floor" wording is removed (§5.4). |
| **B2-07** (major) | Accepted. Verification flags now reflect only my own r1 retrievals. My attempts on the GSS, VK and Cazenave–Lions primary sources failed (proxy refusal / 403 / login), so those are marked unverified even though the reviewer retrieved them. VK is kept at the linearized level. |
| **B2-08** (minor) | Accepted. The tail quadrature is documented as leading order, with the profile-exact $r^4$ moment now implemented and the omitted gradient term bounded. The source-free $\sigma$-tail approximation is stated. In D5, $V$ is defined and the term-wise differentiability premise for the slope is explicit (§3, D5). |

### 13.2 r1 → r2 (findings B2-R1-01 to B2-R1-05)
All five findings are accepted. None is disputed.

| Finding | Response |
|---|---|
| **B2-R1-01** (major) | Accepted. (i) **Coverage:** the gap construction now pools the valid samples with two new exact interval-end solves ($\tilde\omega=0.22$, $0.95$; new `prec` mode). It analyses every gap that intersects $[0.22,0.95]$, so the end strips $[0.22,0.2201038]$ and $[0.9499045,0.95]$ are covered (§5.8; `b2_analyze.py` §4 rewritten). (ii) **Premises explicit:** P-reg (regular branch: existence for every $p$, $C^1$, continuation of the samples), P-err($\eta$) (true gap-end values within stated margins of the computed ones; $\eta$ scanned over 0 to $10^{-2}$, $\eta_m$ over 0 to $10^{-4}$) and P-Lip($K$), with the elementary lemma stated and proved. Results: $K_{\max}=1.735$ / 67.8 / 34.5 (refine, worst $\eta$), nearly unchanged from r1. (iii) **Cusp and concavity:** D3a–b are now stated for the exact derivative. Their application at sampled points is a CC under P-err, and otherwise a NUM observation about computed slopes (reading rule, D3, §6 A6, §7, S6a′). The reviewer's endpoint numbers are reproduced (§5.7). |
| **B2-R1-02** (minor) | Accepted. The blanket "≲ $10^{-7}$ at valid points" is withdrawn. Precision is now tied to the tested range and settings: the `conv` suite (8 values of $p$), and a new per-region `prec` control (rtol $10^{-12}$, thr $3\times10^{-7}$, $\delta=3\times10^{-4}$, and all three). Interval and high region: ≲ $1.1\times10^{-7}$. Deep low end: ≈ $1.1\times10^{-4}$. The deep-low-end **sign** (negative in all 40 rows) is reported separately from its **precision** (§5.7, S19′; OQ 10). |
| **B2-R1-03** (minor) | Accepted. D6 now gives the Hessian in ordinary real $L^2$ coordinates, with blocks $2L_\omega$, $2L_\omega$, $-\Delta+2f^2$ and coupling $4\sigma f$, re-derived. The phase-direction kernel is derived. The three full-space translation directions are derived under the stated domain premise. The radial ($\ell=0$) and full-space questions are separated in D6, §7, S9′ and OQ 9. |
| **B2-R1-04** (minor) | Accepted. The adopted convention $Q=+2\omega\!\int\!f^2$ is stated in the register (§2), in D2 and as S31. The sign discrepancy with source prose line 120 is recorded and not resolved, since historical files are not edited. Legacy code lines `e7_radial.cpp:304` and `:389` were checked directly; the reviewer cited `:390`, but the charge-density definition is at `:389`, accumulated at `:393`. |
| **B2-R1-05** (minor) | Accepted. The scan spacing is corrected to $5\times10^{-5}$ of the window (§3, §5.6; S§10 now prints it). The tail-fraction range is now qualified by central-cut status from archived data (`b2_prec.csv`): $[9.4\times10^{-15},4.3\times10^{-11}]$ over the 15 cut-reaching grid values, with $p=3\times10^4$ (cut missed, $f_c/f(0)=1.119\times10^{-6}$) listed separately (§3). |

**Unchanged by r2:** every r1 data product. The r2 solver regenerates all 10 r1 data files byte-identically, so all r1 numerical observations stand as stated. Verdicts A1–A9 are unchanged in direction. Their wording now distinguishes computed from exact values and covers the interval ends.

### 13.3 r2 → r3 (findings B2-R2-01 to B2-R2-03)
All three findings are accepted, and none is disputed. Each was checked independently before acceptance, as described below.

| Finding | Response |
|---|---|
| **B2-R2-01** (major) | **Accepted.** I retrieved Levin–Rubakov (arXiv:1010.0030, full PDF) and re-retrieved LPS §II in this session, then re-derived both normalizations. Levin–Rubakov's Lagrangian has $\tfrac12(\partial\phi)^2$. With $h=\phi_1=1$, $\phi=\sigma$, $\chi=\psi$, their energy and charge are exactly B2's, so their Eq. (10), $C=\sqrt{Q/2}$, gives $C/\sqrt{Q_{\rm B2}}\to1/\sqrt2$. LPS Eq. (1) has $(\partial\xi)^2$ without $\tfrac12$. Converting the same argument to LPS units gives $C=\sqrt{Q_{\rm LPS}}/2$, not the printed $\sqrt{Q_{\rm LPS}/2}$. r2 had translated the *printed* LPS formula correctly ($\to1$) but had not checked it against the cited argument. Changes: §5.4 is rewritten. It separates the literal LPS formula from the consistently normalized prediction (S33) and derives the B2-unit targets $1/\sqrt2$, $2\pi^2$, $4\pi^2$, $2$, $\pi$ and $R_{\rm rms}\omega=1.67029$ (S32), with two exact B2 identities as consistency checks. The data are compared in a new analyzer section S§12, which reproduces the reviewer's 0.689382, 2.51% and 31.06%. All six deviations shrink strictly monotonically, and the effective exponent tends to 0.50 (S23, S34 [HYP]). The result is described as finite-sample evidence; the exact limit stays open (OQ 4). r2's "not indicated" is withdrawn. §8 and the reference table are updated. |
| **B2-R2-02** (minor) | **Accepted.** r2's "exact to the same order" left the gap-width and coverage error unspecified, and the lower pool end had a bracketing margin of only about $10^{-15}$. Changes (§5.8; S§4): a new premise P-pos($\varepsilon_\omega,\varepsilon_{\ln p}$). Its printing part is derived ($\varepsilon_{\ln p}\ge5.1\times10^{-7}$ for `%.6e` $p$; $\varepsilon_\omega\ge5\times10^{-13}$). Thresholds now use the upper bound $h_i+2\varepsilon$ on the true width. The analysed chain is extended to an outer pool point on each side, with margins $3.04\times10^{-4}$ and $5.71\times10^{-4}$ (refine), and a coverage DER is stated (S16′). Displayed thresholds are scanned over $\varepsilon_\omega\in\{0,10^{-12},10^{-9},10^{-6}\}$. At the most conservative tested setting ($\eta=10^{-2}$, $\eta_m=10^{-4}$, $\varepsilon_\omega=10^{-6}$), the refine thresholds are $K_{\max}=1.727$ (global), 183.8 (local), 67.80 (turning) and 34.36 ($E/Q$). The r2 values are kept, labelled "under the exact-abscissa premise". Exact interval coverage stays **conditional** on all premises. |
| **B2-R2-03** (minor) | **Accepted.** A2, A9, §2 (X1 and the scope sentence), §5.2, §8, the suggested restatement and S13 now say "every **valid** sampled point". The uppermost quoted frequency, $\tilde\omega=0.999967369952$, is identified as supported only by the rtol-$10^{-12}$ `prec` row at $p=3\times10^4$; the base row there missed its cut ($f_c/f(0)=1.119\times10^{-6}$). The base row and the 3 flag-invalid top-end `branch` rows are labelled raw outputs and are not counted. A new S§13 lists the extent of the valid samples (880 rows; lowest 0.002536446484 from `prec`/tight at $p=10^{-312}$) and the invalid branch rows. |

**Unchanged by r3:** the solver and every data file (byte-identical regeneration, §11). All r2 numerical observations other than those revised above stand. Verdicts A1–A9 are unchanged in direction.
