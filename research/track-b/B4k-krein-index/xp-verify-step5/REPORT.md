# B4k Step 5 Independent Cross-Provider Verification — Remaining Entries (W1–W5)

> **Track:** B · **Task:** B4k step 5 cross-provider verification (`repo-m3t`) · **Protocol:** `research/track-b/B4k-krein-index/xp-verify-step5/PROTOCOL.md` (SHA-256 `463e98e2f880d837f3377d4bf439dfa8025c4e695f593f3abfa9d79e413b2ce5`, frozen in `PROTOCOL.sha256.txt` before reading `REPORT_STEP5.md` or inspecting any W1–W5 target).
> **Independence:** Prior review records of step 5 remained unread. Context for previously verified premises (V3, V6, V7, V8) is taken from the merged verification `research/track-b/B4k-krein-index/xp-verify/REPORT.md`.
> **Status governance:** This report changes no claims-register status and edits no pinned or committed file outside `scope_paths`. All proposed wording repairs are proposals only. Neither $(C_{\mathrm{Rob}})$ nor any numerical value of $R_*$, $R_{\mathrm{ext}}$, or $\theta$ is evaluated or quantified.

Labels: **[EST]** `ESTABLISHED` · **[MA]** `MODEL_ASSUMPTION` · **[DER]** `DERIVATION` · **[CC]** `CONDITIONAL_CONSTRUCTION` · **[NUM]** `NUMERICAL_OBSERVATION` · **[HYP]** `HYPOTHESIS` · **[OQ]** `OPEN_QUESTION`.

**Standing N3 scope sentence.** *[MA] Every conclusion in this verification report is restricted to the $\ell=0$ (radial) linearized spectral statements and quadratic forms of the classical two-field M-FLS model (real massless $\sigma$ with $\sigma(\infty)=1$, complex $\psi$ with global $U(1)$, flat $\mathbb{R}^{1,3}$) about the nodeless radial stationary background $\psi=f(r)e^{-i\omega t}$, $0<\omega<1$, in $\mathbf{X}_{\mathrm{pos,rad}} = H^1_{\mathrm{rad}}(\mathbb{R}^3)\times H^1_{\mathrm{rad}}(\mathbb{R}^3)\times\dot{H}^1_{\mathrm{rad}}(\mathbb{R}^3)$, and to the named exported B4s finite-difference matrices at $\omega=0.474$, $h=0.2$, $r_{\max}\in\{40,60,80\}$. Nothing here asserts or excludes any property of $\ell\ge 1$, nonlinear, orbital, or asymptotic stability, other model classes, or the foundational Dynamic-Space Hypothesis.*

---

## 1. Verdict Summary (W1–W5)

Assigned once per item using the frozen first-applicable verdict order in `PROTOCOL.md` (`NOT-CHECKED`, `ERROR-FOUND`, `MISSING-PREMISE`, `CONFIRMED-WITH-CORRECTION`, `CONFIRMED`).

| Item | Register / Target | Verdict | Classification and Concise Basis |
|---|---|---|---|
| **W1** | `B4K-39` (`REPORT_STEP5.md` §3.4, C5, C6; `TECHNICAL_REPORT.md` §3.17:264) | **CONFIRMED-WITH-CORRECTION** | **[DER]** G1–G3 are confirmed line-by-line in `sim/lab/b4s/b4s_spectral.cpp`, and no-direction transfer (C5) holds. Exposition correction required in C6 (`REPORT_STEP5.md:15,106,196`; `TECHNICAL_REPORT.md:264`): $n^-\le 1$ is the irreducible assumed content of **the index half ($n^-=1$) of (A4)** relative to any **finite** set of finite Dirichlet-ball counts (not of all of (A4), which also includes $dQ/d\omega|_{\sigma(\infty)=1}<0$). |
| **W2** | `B4K-40` (`REPORT_STEP5.md` §3.6, C7; `TECHNICAL_REPORT.md` §3.17:265) | **CONFIRMED** | **[DER]** $\lambda_1(K_R^V) > 0$ holds for every $R > 0$ (proved both directly via ground-state substitution plus radial Poincaré and via zero-extension plus attainment), giving $\dim\ker K_R^V = 0$ for all $R$ while $\dim\ker K^V = 1$, and kernel counts transfer in neither direction. |
| **W3** | `B4K-41` (`REPORT_STEP5.md` §3.5, C8; `TECHNICAL_REPORT.md` §3.17:263) | **CONFIRMED-WITH-CORRECTION** | **[DER]** (implication) / **[CC]** (corollary). Exact UW density, AM–GM bound, $V_-(r)$, both 1-D inequalities, the counting inequality $n^-(K_{UW})+\dim\ker K_{UW}\le n^{\le 0}(q^{UW}_{\mathrm{Rob},\theta,R})$, and the corollary $(C_{\mathrm{Rob}})\Rightarrow n^-=1$ and (A2) all hold under the stated premises. Notation and exposition corrections required: specify radial domain $H^1_{\mathrm{rad}}(B_R)^2$ (`REPORT_STEP5.md:119`) and $\theta\in(0,1]$ (`:122`, `TECHNICAL_REPORT.md:263`); retain $|\nabla u|^2$ and the completed square in `:112` so nonzero exterior $u$ (including zero-interior data) is controlled; note that **non-strict** (E) already yields strict exterior positivity via the exact exterior Hardy identity with boundary term; state the radial restriction bound and trace matching $w(R^-)=w(R^+)$. |
| **W4** | `B4K-43`, `B4K-44` (`REPORT_STEP5.md` §§3.5, 7, 8; `TECHNICAL_REPORT.md` §§3.17:267, 3.19:283) | **CONFIRMED** | **[HYP] / [OQ]** B4K-43 is consistently labelled `HYP`/`HYPOTHESIS`, explicitly marked heuristic and not derived, and never used in any derivation in §3.5 or §3.17. B4K-44 is labelled `OQ`/`OPEN_QUESTION` and stated without overstatement. |
| **W5** | `B4K-42` (`REPORT_STEP5.md` §5, C11; `TECHNICAL_REPORT.md` §3.17:266; `data/lab/b4k/step5/results.csv`) | **CONFIRMED** | **[NUM]** Re-running unmodified `sim/lab/b4k/run_step5.sh` into `$LAB_SCRATCH` reproduces `results.csv` and `summary.txt` (excluding `RUNTIME`) byte-for-byte. Independent verification (`dsyevr_` MRRR, `dsytrf_` pivoted Bunch–Kaufman, and zero-LAPACK pure-Python banded $LDL^\top$, shifted inverse iteration, and direct $V$-block Rayleigh quotient) agrees within $1.64\times 10^{-13}$ at $r_{\max}=40$ (and $2.23\times 10^{-13}$ across $r_{\max}\in\{40,60,80\}$) with exact integer inertia match (`6` below stated shift, `1` below $-10^{-6}$, `2` below $+10^{-6}$). Committed step-5 outputs remain byte-unchanged. |

---

## 2. Standing Setting and Shared Premises

**[MA] (M-FLS $\ell=0$ background and linearized operator; B4s §2.1–2.3, `REPORT_STEP5.md` §2).** On flat $\mathbb{R}^{1,3}$, the smooth nodeless radial stationary background $(f(r), \sigma_0(r))$ with $0<\omega<1$, $f>0$, $f\to 0$, and $\sigma_0\to 1$ satisfies
$$L_\omega f = (-\Delta + \sigma_0^2 - \omega^2)f = 0, \qquad (-\Delta + 2f^2)\sigma_0 = 0.$$
In the rescaled co-rotating perturbation variables $X = (u,v,w)$ (denoted $(U,V,W) = (\sqrt{2}\,u_{\mathrm{raw}}, \sqrt{2}\,v_{\mathrm{raw}}, w_{\mathrm{raw}})$ in B4s §2.3), the symmetric $\ell=0$ Hessian operator is
$$K = \begin{pmatrix} L_\omega & 0 & 2\sqrt{2}\,\sigma_0 f \\ 0 & L_\omega & 0 \\ 2\sqrt{2}\,\sigma_0 f & 0 & -\Delta + 2f^2 \end{pmatrix} = K_{UW} \oplus K_V, \qquad K_V = L_\omega,$$
with phase-symmetry vector $\Phi = (0, \sqrt{2}\,f, 0)$. The position energy space is $\mathbf{X}_{\mathrm{pos,rad}} = H^1_{\mathrm{rad}}(\mathbb{R}^3) \times H^1_{\mathrm{rad}}(\mathbb{R}^3) \times \dot{H}^1_{\mathrm{rad}}(\mathbb{R}^3)$, where $\dot{H}^1_{\mathrm{rad}}(\mathbb{R}^3)$ is the completion of $C_{c,\mathrm{rad}}^\infty(\mathbb{R}^3)$ under $\|w\|_{\dot{H}^1} = \|\nabla w\|_{L^2(\mathbb{R}^3)}$. The quadratic form $q(X) = \langle KX, X\rangle$ splits as $q(u,v,w) = q^{UW}(u,w) + q_V(v)$ with
$$q^{UW}(u,w) = \int_{\mathbb{R}^3} \Big(|\nabla u|^2 + (\sigma_0^2 - \omega^2)u^2 + |\nabla w|^2 + 2f^2 w^2 + 4\sqrt{2}\,\sigma_0 f u w\Big)\,d^3x, \qquad q_V(v) = \int_{\mathbb{R}^3} \Big(|\nabla v|^2 + (\sigma_0^2 - \omega^2)v^2\Big)\,d^3x.$$

**[DER] (Previously verified premises inherited from `xp-verify/REPORT.md`).** From `xp-verify/REPORT.md` (lines 22, 53, 84, 86–92):
- **(S3)** $f$ decays exponentially ($f \in H^1 \cap L^\infty \cap L^3$) and $\sigma_0(r) = 1 - C/r + O(e^{-br})$ ($b>0$), with $\sigma_0(r) > 0$ everywhere.
- **(S1)–(S2) (V3):** $q$ is bounded on $\mathbf{X}_{\mathrm{pos,rad}}$, and its Riesz representative is (coercive) + (compact), so $n^-(K|\mathbf{X}_{\mathrm{pos,rad}}) < \infty$, $\dim\ker K < \infty$, and $n^{\le 0}(q|\mathbf{X}_{\mathrm{pos,rad}}) = n^-(K|\mathbf{X}_{\mathrm{pos,rad}}) + \dim\ker K$ (and identically for $K_{UW}$ on $P_{UW} := H^1_{\mathrm{rad}}(\mathbb{R}^3)\times\dot{H}^1_{\mathrm{rad}}(\mathbb{R}^3)$).
- **(V6):** For continuum Dirichlet-ball forms $K_R$ on $\mathbf{X}_R = H^1_{0,\mathrm{rad}}(B_R)^3$, $R \mapsto n^-(K_R)$ is nondecreasing, $n^-(K_R) \le n^-(K|\mathbf{X}_{\mathrm{pos,rad}})$, $n^{\le 0}(K_R) \le n^- + \dim\ker K$, and $\exists R_*$ (unquantified) such that $n^-(K_R) = n^-(K|\mathbf{X}_{\mathrm{pos,rad}})$ for all $R \ge R_*$.
- **(V7):** $n^-(K_{UW}) \ge 1$ unconditionally via $(f, 0, -\varepsilon f)$.
- **(V8):** $K_V = L_\omega \ge 0$ on $H^1_{\mathrm{rad}}(\mathbb{R}^3)$ and $\ker K_V = \operatorname{span}\{f\}$, so $n^-(K|\mathbf{X}_{\mathrm{pos,rad}}) = n^-(K_{UW})$ and $\ker K = \ker K_{UW} \oplus \operatorname{span}\,\Phi$.

---

## 3. Item-by-Item Independent Verification

### W1 (`B4K-39` — `REPORT_STEP5.md` §3.4, C5, C6; `TECHNICAL_REPORT.md` §3.17:264) — Verdict: `CONFIRMED-WITH-CORRECTION`

#### 3.1 Code inspection of `sim/lab/b4s/b4s_spectral.cpp` for G1–G3

**[DER] (Premises: source text of `sim/lab/b4s/b4s_spectral.cpp` and `sim/lab/b4k/export_k0.cpp`, read directly).**

1. **Gap G1 (non-variational 4th-order nodal FD with odd-reflection ghost) — CONFIRMED.**
   - `Grid` (`sim/lab/b4s/b4s_spectral.cpp:40–48`) sets $N = \operatorname{lround}(R/h)-1$ and $r_i = (i+1)h$ for $i=0,\dots,N-1$, so $r_{\max} = (N+1)h$.
   - `buildD` (`:51–64`) assembles the symmetric 4th-order centred stencil $(1,-16,30,-16,1)/(12h^2)$ (`c = 1.0/(12.0*g.h*g.h)` at `:53`, interior offsets `:56–60`) for $-\partial_r^2$ acting on $\rho = r\cdot\text{field}$ (comments `:7–13, 49–50`). At the origin $i=0$, `:61` adds `parity * c` (with `par = (l % 2 == 0) ? -1 : 1`, hence `-1` for $\ell=0$ at `:240`, implementing $\rho_0=0, \rho_{-1}=-\rho_1$). At the outer boundary $i=N-1$, `:62` adds `-1.0 * c` (implementing odd reflection $\rho_{N+1}=0, \rho_{N+2}=-\rho_N$).
   - `build_mfls` (`:237–254`) places `buildD(g, par, L.K, n, b*N)` into each diagonal block $b\in\{0,1,2\}$ (`:241`) and adds node-sampled potentials directly to the block diagonals (`:245–247`: `sg*sg - w*w` on $U,V$ and `2*f*f` on $W$, with `cen=0` for $\ell=0$ at `:244`) and node-sampled coupling `2*SQ2*sg*f` on the $UW, WU$ diagonals (`:248–249`).
   - **Explicit proof of non-variationality (no one-sided bound):** For $\ell=0$ (`parity = -1`), the exact eigenvectors of the $N\times N$ block $D_N = \text{buildD}(g, -1)$ are $v^{(k)}_i = \sin\big(k\pi (i+1)/(N+1)\big)$ ($k=1,\dots,N$), because the odd reflections at both ends match $\sin(-k\theta) = -\sin(k\theta)$ and $\sin((N+2)k\theta) = -\sin(Nk\theta)$ where $\theta_k = k\pi/(N+1)$. Its exact eigenvalues are
     $$\lambda_k^{\mathrm{FD4}} = \frac{30 - 32\cos\theta_k + 2\cos 2\theta_k}{12h^2} = \frac{4}{h^2}\sin^2\!\left(\frac{\theta_k}{2}\right)\left(1 + \frac{1}{3}\sin^2\!\left(\frac{\theta_k}{2}\right)\right).$$
     Since $\sin^2(\theta/2) = \frac{\theta^2}{4} - \frac{\theta^4}{48} + \frac{\theta^6}{1440} - \cdots$, one has $\lambda_k^{\mathrm{FD4}} = \frac{\theta_k^2}{h^2} - \frac{\theta_k^6}{90 h^2} + O(\theta_k^8) < \left(\frac{k\pi}{R}\right)^2 = \lambda_k^{\mathrm{cont}}$ (indeed, for every $t = \theta_k/2 \in (0,\pi/2)$, letting $\phi(t) = \sin^2 t + \frac{1}{3}\sin^4 t - t^2$, we have $\phi(0)=0$, $\phi'(t) = 2\sin t\cos t(1+\frac{2}{3}\sin^2 t) - 2t = \sin 2t(1+\frac{2}{3}\sin^2 t) - 2t$, and $\phi''(t) = 2\cos 2t(1+\frac{2}{3}\sin^2 t) + \frac{2}{3}\sin^2 2t - 2 = -\frac{8}{3}\sin^4 t < 0$ for $t\in(0,\pi/2)$, so $\phi'(t)<0$ and $\phi(t)<0$ strictly!). Thus every eigenvalue of $D_N$ lies **strictly below** the corresponding continuum Dirichlet eigenvalue $(k\pi/R)^2$. Consequently, shifting the free operator by a constant $V_0 \in (-(\pi/R)^2, -\lambda_1^{\mathrm{FD4}})$ gives $n^-(-\Delta + V_0|_{H^1_{0,\mathrm{rad}}(B_R)}) = 0$ while $n^-(D_N + V_0 I) = 1$, proving directly that the FD4 discretization can **overcount** $n^-(K_R)$ and is not a conforming Rayleigh–Ritz/Galerkin upper bound on eigenvalues (nor a lower bound on $n^-$). Conversely, on a coarse grid high-frequency negative modes are unresolved, so FD4 can also undercount $n^-(K_R)$.

2. **Gap G2 (box-solved background with linear exterior ghost for $r\sigma$) — CONFIRMED.**
   - `bg_residual` (`sim/lab/b4s/b4s_spectral.cpp:145–159`) evaluates $D a$ via `applyD(g, -1, a.data(), Da.data())` (`:148`, imposing $a(r_{\max})=0$, i.e. $f(r_{\max})=0$, and odd outer reflection at `:70–71`), while for $s = r\sigma$ (`:150–153`) it uses the linear exterior ghost `S(j) = s[N-1] + (j - (N-1)) * g.h` for $j \ge N$ (slope $1$, matching $s(r) = r - C$).
   - `make_background` (`:161–229`) solves `bg_residual = 0` on the box grid `g` by Newton's method (`:187–221`), explicitly removing the odd outer ghost `-1.0 * c` in the $s$-block Jacobian and substituting the linear-exterior ghost dependencies (`:199–203`).
   - `export_k0.cpp` (`:16–18`) passes this box-solved `Background B` directly into `build_mfls(B, 0)`. Thus the matrix potentials differ from the restricted continuum background in $K_R$ by unquantified $O(h^4)$ truncation and box-wall errors. (As an aside confirming `REPORT_STEP5.md:100`, because `bg_residual` `:156` drives $K_{VV}^{\mathrm{FD}} a = F_a \approx O(10^{-13})$, the discrete phase eigenvalue sits within rounding/Newton noise of $0$, whereas on the continuum ball $\lambda_1(K_R^V) > 0$ is exponentially small in $R$.)

3. **Gap G3 (non-nested boxes: last-diagonal ghost and re-solved background) — CONFIRMED.**
   - In `buildD` (`:62`), the outer ghost adds `-1.0 * c` **only** at `i == N - 1`. For $N_1 < N_2$ (e.g., $R=40 \Rightarrow N_1=199$ vs $R=80 \Rightarrow N_2=399$), entry $(N_1-1, N_1-1)$ of each diagonal block carries `29*c` in the $N_1$-grid matrix but `30*c` in the $N_2$-grid matrix.
   - Moreover, `make_background` re-solves $(B.f, B.sg)$ on each grid `Grid(h, R)`, changing all potential and coupling entries (`:245–249`).
   - Therefore, even after node-interleaving, the smaller-box matrix is not a principal submatrix of the larger-box matrix, and Cauchy's interlacing theorem does not apply.

#### 3.2 Logical check of C5 and C6

**[DER] (Premises: V6, V7, G1–G3, Sylvester's law of inertia).**
- **C5 (no-direction transfer) — CONFIRMED.** Because of G1 (explicitly able to overcount or undercount $n^-(K_R)$) and G2 (unbounded potential perturbation relative to the spectral gap from $0$, which closes as $(\pi/R)^2$ in $W$ and exponentially in $V$), the certified FD4 inertia transfers to $n^-(K_R)$ in neither direction by a derived argument. By V6 (§3.1–3.2), even exact continuum Dirichlet counts $n^-(K_R)$ give only lower bounds $n^-(K_R) \le n^-(K|\mathbf{X}_{\mathrm{pos,rad}})$ at fixed $R$ because $R_*$ is unquantified, and G3 blocks discrete monotonicity in $R$. For the conditional Galerkin clause (`REPORT_STEP5.md:96`): if $A_{ij} = q(\phi_i,\phi_j)$ were the exact continuum-background Gram matrix on a linearly independent conforming basis $\{\phi_1,\dots,\phi_m\}\subset\mathbf{X}_R$, then $q(\sum c_i\phi_i) = c^\top A c$, so Sylvester's law of inertia gives $n^-(A) = n^-(q|\operatorname{span}\{\phi_i\}) \le n^-(K_R) \le n^-(K|\mathbf{X}_{\mathrm{pos,rad}})$ independently of any positive-definite mass matrix — yielding only the lower bound, which is already superseded by V7 ($n^-\ge 1$).
- **C6 (exposition correction needed) — CONFIRMED-WITH-CORRECTION.** Given V6 (§3.1–3.2) and V7 ($n^-\ge 1$), no finite set of continuum Dirichlet-ball counts $\{n^-(K_{R_1}),\dots,n^-(K_{R_m})\}$ bounds $n^-(K|\mathbf{X}_{\mathrm{pos,rad}})$ from above, because $R_*$ is unquantified (note that the full infinite limit $\lim_{R\to\infty} n^-(K_R) = n^-$ *does* determine $n^-$ by §3.2, so "Dirichlet-box evidence" must mean finite-box counts at finite radii). Furthermore, assumption **(A4)** has **two** parts (`TECHNICAL_REPORT.md:259`, `REPORT_STEP5.md:146`): (i) the index count $n^-(K|\mathbf{X}_{\mathrm{pos,rad}})=1$, and (ii) the slope sign $dQ/d\omega|_{\sigma(\infty)=1} < 0$. Calling $n^-\le 1$ "*the* irreducible assumed content of (A4)" (`REPORT_STEP5.md:15, 106, 196`; `TECHNICAL_REPORT.md:264`) omits the second half $dQ/d\omega|_{\sigma(\infty)=1} < 0$ (which `REPORT_STEP5.md:89, 146, 194` and `TECHNICAL_REPORT.md:261` explicitly keep separate) and omits "finite" before Dirichlet-box evidence. Correcting C6 to state that $n^-\le 1$ is the irreducible assumed content of **the index half ($n^-=1$) of (A4)** relative to any **finite** collection of finite Dirichlet-ball counts resolves this cleanly without changing the underlying mathematical conclusion.

---

### W2 (`B4K-40` — `REPORT_STEP5.md` §3.6, C7; `TECHNICAL_REPORT.md` §3.17:265) — Verdict: `CONFIRMED`

#### 3.3 Self-contained derivation of $\lambda_1(K_R^V) > 0$ for every $R > 0$

**[DER] (Premises: smooth radial background $f > 0$ on $[0,\infty)$ with $L_\omega f = 0$, bounded continuous $\sigma_0$, and V8: $K_V = L_\omega \ge 0$ with $\ker K_V = \operatorname{span}\{f\}$).**

On the open ball $B_R = \{x\in\mathbb{R}^3 : |x|<R\}$ ($R>0$), the continuum-background Dirichlet form in the $v$ channel is
$$q_R^V(v) = \int_{B_R} \big(|\nabla v|^2 + (\sigma_0^2 - \omega^2)v^2\big)\,d^3x, \qquad v \in H^1_{0,\mathrm{rad}}(B_R),$$
and its bottom of spectrum is $\lambda_1(K_R^V) := \inf\{q_R^V(v) : v\in H^1_{0,\mathrm{rad}}(B_R),\ \|v\|_{L^2(B_R)} = 1\}$.

**Proof 1 (Direct elementary positive lower bound — requires no compactness theorem).**
Since $f$ is continuous and strictly positive on the compact interval $[0, R]$, set
$$0 < m_R := \min_{r\in[0,R]} f(r) \le f(r) \le M_R := \max_{r\in[0,R]} f(r) < \infty.$$
Take any $v \in C_{c,\mathrm{rad}}^\infty(B_R)$ and define $g := v/f \in C_{c,\mathrm{rad}}^\infty(B_R)$. Expanding $\nabla(fg) = f\nabla g + g\nabla f$ and integrating by parts against $L_\omega f = 0$ (all boundary terms vanish because $\operatorname{supp}(g)\subset B_R$):
$$q_R^V(v) = \int_{B_R} \Big(f^2|\nabla g|^2 + g^2|\nabla f|^2 + 2fg\,\nabla f\cdot\nabla g + (\sigma_0^2 - \omega^2)f^2 g^2\Big)\,d^3x = \int_{B_R} f^2|\nabla g|^2\,d^3x + \int_{B_R} g^2 f\,(-\Delta f + (\sigma_0^2-\omega^2)f)\,d^3x = \int_{B_R} f^2|\nabla g|^2\,d^3x.$$
Writing $\rho(r) := r g(r)$, we have $\rho(0) = \rho(R) = 0$ and
$$\int_0^R r^2 g'(r)^2\,dr = \int_0^R (\rho'(r) - g(r))^2\,dr = \int_0^R \rho'(r)^2\,dr - \int_0^R \frac{d}{dr}\big(r g(r)^2\big)\,dr = \int_0^R \rho'(r)^2\,dr.$$
By Cauchy–Schwarz on $\rho(r) = \int_0^r \rho'(s)\,ds$, we get $\rho(r)^2 \le r\int_0^R \rho'(s)^2\,ds$, and integrating over $r\in[0,R]$ yields the radial Poincaré inequality
$$\int_0^R r^2 g(r)^2\,dr = \int_0^R \rho(r)^2\,dr \le \frac{R^2}{2}\int_0^R \rho'(r)^2\,dr = \frac{R^2}{2}\int_0^R r^2 g'(r)^2\,dr.$$
(Using the sharp Dirichlet constant on $(0,R)$, the factor $R^2/2$ improves to $R^2/\pi^2$.) Therefore, for all $v \in C_{c,\mathrm{rad}}^\infty(B_R)$,
$$q_R^V(v) = \int_{B_R} f^2|\nabla g|^2\,d^3x \ge m_R^2\int_{B_R} |\nabla g|^2\,d^3x \ge \frac{2 m_R^2}{R^2}\int_{B_R} \frac{v^2}{f^2}\,d^3x \ge \frac{2 m_R^2}{R^2 M_R^2}\int_{B_R} v^2\,d^3x.$$
Since $C_{c,\mathrm{rad}}^\infty(B_R)$ is dense in $H^1_{0,\mathrm{rad}}(B_R)$ (by definition of $H^1_0(B_R)$ restricted to radial functions) and both $q_R^V$ and $\|\cdot\|_{L^2(B_R)}^2$ are continuous on $H^1_{0,\mathrm{rad}}(B_R)$, this inequality extends to all $v \in H^1_{0,\mathrm{rad}}(B_R)$. Hence
$$\lambda_1(K_R^V) \ge \frac{2 m_R^2}{R^2 M_R^2} > 0 \qquad \forall R > 0.$$

**Proof 2 (Zero-extension / contradiction route matching `REPORT_STEP5.md:133`).**
The zero-extension map $E_R : H^1_{0,\mathrm{rad}}(B_R) \to H^1_{\mathrm{rad}}(\mathbb{R}^3)$ is isometric on $H^1$ (verified on $C_{c,\mathrm{rad}}^\infty(B_R)$ and extended by density) and satisfies $q_R^V(v) = q_V(E_R v) \ge 0$ by V8. By boundedness of $\sigma_0^2 - \omega^2$ on $\overline{B_R}$, any minimizing sequence $\{v_n\}$ with $\|v_n\|_{L^2(B_R)}=1$ and $q_R^V(v_n)\to\lambda_1(K_R^V)$ is bounded in $H^1_{0,\mathrm{rad}}(B_R)$. By the inline radial Rellich compactness Lemma proved in §3.4 below, a subsequence converges weakly in $H^1_{0,\mathrm{rad}}(B_R)$ and strongly in $L^2_{\mathrm{rad}}(B_R)$ to a minimizer $v \in H^1_{0,\mathrm{rad}}(B_R)$ with $\|v\|_{L^2(B_R)}=1$ and $q_R^V(v) = \lambda_1(K_R^V)$ (by weak lower semicontinuity of $\|\nabla\cdot\|_{L^2}^2$). If $\lambda_1(K_R^V) = 0$, then $q_V(E_R v) = 0$, so V8 ($\ker K_V = \operatorname{span}\{f\}$) forces $E_R v = c f$ a.e. on $\mathbb{R}^3$ with $c \ne 0$ (since $\|v\|_{L^2}=1$). This contradicts $E_R v = 0$ on $\mathbb{R}^3 \setminus B_R$ (equivalently $v|_{\partial B_R}=0$) because $f > 0$ everywhere on $\mathbb{R}^3$, in particular on $\partial B_R$. Thus $\lambda_1(K_R^V) > 0$.

#### 3.4 Consequences for kernel counts

**[DER] (Premises: §3.3, V6, V7, V8).**
- Since $\lambda_1(K_R^V) > 0$ for every $R>0$, $q_R^V(v) > 0$ for every nonzero $v \in H^1_{0,\mathrm{rad}}(B_R)$, hence $\dim\ker K_R^V = 0$ for all $R > 0$, whereas $\dim\ker K^V = 1$ by V8. Thus $\lim_{R\to\infty}\dim\ker K_R^V = 0 \ne 1 = \dim\ker K^V$.
- **Both directions of box-kernel transfer fail:**
  1. $\dim\ker K_R \not\ge \dim\ker K$ in general (witnessed for all $R>0$ by the $v$ channel: $0 < 1$).
  2. $\dim\ker K_R \not\le \dim\ker K$ in general: for $K_R^{UW}$, radial Poincaré gives $K_R^{UW} > 0$ for sufficiently small $R$ (since $f,\sigma_0$ are bounded on $B_1$), while V6 + V7 give $\lambda_1(K_R^{UW}) < 0$ for all sufficiently large $R$. By scaling $r = R\tilde{r}$, the rescaled eigenvalues $R^2 \lambda_1(K_R^{UW})$ depend continuously on $R$, so by the intermediate value theorem there exists a crossing radius $R_0 > 0$ with $\lambda_1(K_{R_0}^{UW}) = 0$, giving $\dim\ker K_{R_0}^{UW} \ge 1$ even when $\dim\ker K_{UW} = 0$.
- By V6 (§3.1), Dirichlet nesting yields only $n^{\le 0}(K_R) \le n^-(K|\mathbf{X}_{\mathrm{pos,rad}}) + \dim\ker K$.

Both `REPORT_STEP5.md` §3.6 (lines 133–134, C7 line 197) and `TECHNICAL_REPORT.md:265` follow as written.

---

### W3 (`B4K-41` — `REPORT_STEP5.md` §3.5, C8; `TECHNICAL_REPORT.md` §3.17:263) — Verdict: `CONFIRMED-WITH-CORRECTION`

#### 3.5 Exact UW quadratic form, pointwise completing-the-square / AM–GM bound, and condition (E)

**[DER] (Premises: B4s §2.3 operator $K_{UW}$ in §2 above, (S1)–(S3), condition (E)).**

From the B4s $\ell=0$ operator definition (§2), the exact $UW$ quadratic form on $P_{UW} = H^1_{\mathrm{rad}}(\mathbb{R}^3)\times\dot{H}^1_{\mathrm{rad}}(\mathbb{R}^3)$ is $q^{UW}(u,w) = \int_{\mathbb{R}^3}\mathcal{E}_{UW}(u,w)\,d^3x$ with pointwise density
$$\mathcal{E}_{UW}(u,w) = |\nabla u|^2 + (\sigma_0^2 - \omega^2)u^2 + 4\sqrt{2}\,\sigma_0 f u w + |\nabla w|^2 + 2f^2 w^2.$$
Suppose condition **(E)** holds at radius $R > 0$ with parameter $\theta \in (0, 1]$: for all $r \ge R$,
$$\sigma_0(r)^2 > \omega^2 \qquad \text{and} \qquad V_-(r) := \frac{f(r)^2\big(6\sigma_0(r)^2 + 2\omega^2\big)}{\sigma_0(r)^2 - \omega^2} \le \frac{\theta}{4r^2}.$$
By (S3), $\sigma_0(r) \to 1 > \omega > 0$ and $f(r)$ decays exponentially as $r\to\infty$, so $r^2 V_-(r) \to 0$ exponentially; hence for every $\theta\in(0,1]$ there exists $R_{\mathrm{ext}}(\theta) < \infty$ (unquantified here) such that (E) holds on $[R,\infty)$ for every $R \ge R_{\mathrm{ext}}(\theta)$.

On $\{|x| > R\}$ where $\sigma_0^2 - \omega^2 > 0$, pointwise AM–GM with $a = \sqrt{\sigma_0^2-\omega^2}\,|u|$ and $b = \frac{2\sqrt{2}\,\sigma_0 f}{\sqrt{\sigma_0^2-\omega^2}}\,|w|$ gives the exact bound
$$4\sqrt{2}\,\sigma_0 f |uw| = 2ab \le (\sigma_0^2 - \omega^2)u^2 + \frac{8\sigma_0^2 f^2}{\sigma_0^2 - \omega^2}w^2.$$
Equivalently, completing the square without discarding the $u$-terms gives the **exact identity** on $\{|x| > R\}$:
$$\mathcal{E}_{UW}(u,w) = |\nabla u|^2 + (\sigma_0^2 - \omega^2)\!\left(u + \frac{2\sqrt{2}\,\sigma_0 f}{\sigma_0^2 - \omega^2}w\right)^2 + |\nabla w|^2 + \left(2f^2 - \frac{8\sigma_0^2 f^2}{\sigma_0^2 - \omega^2}\right)w^2.$$
Simplifying the $w^2$ coefficient:
$$2f^2 - \frac{8\sigma_0^2 f^2}{\sigma_0^2 - \omega^2} = \frac{2f^2(\sigma_0^2 - \omega^2) - 8\sigma_0^2 f^2}{\sigma_0^2 - \omega^2} = -\frac{f^2(6\sigma_0^2 + 2\omega^2)}{\sigma_0^2 - \omega^2} = -V_-(r).$$
Thus all AM–GM coefficients and the expression for $V_-(r)$ in `REPORT_STEP5.md:110, 112` are exact, while retaining $|\nabla u|^2$ and the completed square in $u$ is essential below to handle nonzero exterior $u$ when $w|_{\mathrm{ext}} = 0$.

#### 3.6 Complete proofs of both 1-D inequalities, radial restriction, and trace matching

**[DER] (Premises: definition of $\dot{H}^1_{\mathrm{rad}}(\mathbb{R}^3)$ as the completion of $C_{c,\mathrm{rad}}^\infty(\mathbb{R}^3)$ under $\|\nabla w\|_{L^2(\mathbb{R}^3)}$; $R > 0$).**

Let $w \in C_{c,\mathrm{rad}}^\infty(\mathbb{R}^3)$. Since $w$ has compact support, $w(r) = -\int_r^\infty w'(s)\,ds$ for all $r > 0$.

1. **Second 1-D inequality ($\int_R^\infty r^2 w'^2\,dr \ge R\,w(R)^2$).** By Cauchy–Schwarz for any $r > 0$:
   $$|w(r)| = \left|\int_r^\infty s w'(s)\,\frac{1}{s}\,ds\right| \le \left(\int_r^\infty s^2 w'(s)^2\,ds\right)^{1/2}\left(\int_r^\infty \frac{ds}{s^2}\right)^{1/2} = \frac{1}{\sqrt{r}}\left(\int_r^\infty s^2 w'(s)^2\,ds\right)^{1/2}.$$
   Squaring and setting $r = R$ gives
   $$\int_R^\infty r^2 w'(r)^2\,dr \ge R\,w(R)^2, \qquad \text{with no boundary condition at } R.$$

2. **First 1-D inequality ($\int_R^\infty r^2 w'^2\,dr \ge \frac{1}{4}\int_R^\infty w^2\,dr$) — two inline proofs.**
   - *Cauchy–Schwarz / Tonelli proof (confirming `REPORT_STEP5.md:113`):*
     $$|w(r)|^2 = \left|\int_r^\infty s^{3/4}w'(s)\,s^{-3/4}\,ds\right|^2 \le \left(\int_r^\infty s^{3/2}w'(s)^2\,ds\right)\left(\int_r^\infty s^{-3/2}\,ds\right) = 2 r^{-1/2}\int_r^\infty s^{3/2}w'(s)^2\,ds.$$
     Integrating over $r\in[R,\infty)$ via Tonelli's theorem:
     $$\int_R^\infty w(r)^2\,dr \le 2\int_R^\infty s^{3/2}w'(s)^2\left(\int_R^s r^{-1/2}\,dr\right)ds = 4\int_R^\infty s^{3/2}w'(s)^2\big(s^{1/2} - R^{1/2}\big)\,ds \le 4\int_R^\infty s^2 w'(s)^2\,ds.$$
   - *Exact exterior Hardy identity with boundary term (sharper):* Expanding $0 \le \int_R^\infty\big(rw'(r) + \frac{1}{2}w(r)\big)^2 dr$ and integrating $\int_R^\infty r w w'\,dr = \big[\frac{1}{2}r w^2\big]_R^\infty - \frac{1}{2}\int_R^\infty w^2\,dr = -\frac{1}{2}Rw(R)^2 - \frac{1}{2}\int_R^\infty w^2\,dr$ yields the **exact identity**
     $$\int_R^\infty r^2 w'(r)^2\,dr = \frac{1}{4}\int_R^\infty w(r)^2\,dr + \frac{1}{2}R\,w(R)^2 + \int_R^\infty \left(r w'(r) + \frac{1}{2}w(r)\right)^2 dr.$$

3. **Extension to all $w \in \dot{H}^1_{\mathrm{rad}}(\mathbb{R}^3)$, radial restriction into $H^1_{\mathrm{rad}}(B_R)$, and trace matching $w(R^-)=w(R^+)$.**
   For $w \in C_{c,\mathrm{rad}}^\infty(\mathbb{R}^3)$, the pointwise bound $r w(r)^2 \le \int_r^\infty s^2 w'(s)^2\,ds \le \frac{1}{4\pi}\|w\|_{\dot{H}^1}^2$ holds for **every** $r > 0$. Integrating $4\pi r^2 w(r)^2$ over $r\in(0,R)$ gives
   $$\|w\|_{L^2(B_R)}^2 = 4\pi\int_0^R r^2 w(r)^2\,dr \le \left(\int_0^R r\,dr\right)\|w\|_{\dot{H}^1}^2 = \frac{R^2}{2}\|w\|_{\dot{H}^1}^2,$$
   and hence $\|w|_{B_R}\|_{H^1(B_R)} \le \sqrt{1 + R^2/2}\,\|w\|_{\dot{H}^1}$. Also $\sup_{r\ge R}|w(r)| \le (4\pi R)^{-1/2}\|w\|_{\dot{H}^1}$ and $\frac{1}{4}\int_R^\infty w^2\,dr \le \frac{1}{4\pi}\|w\|_{\dot{H}^1}^2$. Taking a Cauchy sequence $w_n \in C_{c,\mathrm{rad}}^\infty(\mathbb{R}^3)$ converging to any $w \in \dot{H}^1_{\mathrm{rad}}(\mathbb{R}^3)$:
   - $w_n|_{B_R} \to w|_{B_R}$ in $H^1_{\mathrm{rad}}(B_R)$, so restriction $\rho_R : (u,w) \mapsto (u|_{B_R}, w|_{B_R})$ is a bounded linear map $P_{UW} \to H^1_{\mathrm{rad}}(B_R)^2$.
   - $w_n \to w$ uniformly on every compact subinterval of $(0,\infty)$ (in fact uniformly on $[R,\infty)$ with $w(r)\to 0$ as $r\to\infty$), in $H^1_{\mathrm{loc}}((0,\infty))$, and in $L^2([R,\infty),dr)$.
   - Both the interior trace $w|_{B_R}(R^-)$ (continuous on $H^1_{\mathrm{rad}}(B_R)$ by §3.8 below) and the exterior evaluation $w|_{\mathrm{ext}}(R^+)$ are continuous linear functionals on $\dot{H}^1_{\mathrm{rad}}(\mathbb{R}^3)$ that agree on the dense subspace $C_{c,\mathrm{rad}}^\infty(\mathbb{R}^3)$; hence $w(R^-) = w(R^+) =: w(R)$ for all $w \in \dot{H}^1_{\mathrm{rad}}(\mathbb{R}^3)$.
   - Passing to the limit $n\to\infty$, both 1-D inequalities and the exact exterior Hardy identity hold for every $w \in \dot{H}^1_{\mathrm{rad}}(\mathbb{R}^3)$.

#### 3.7 The $\theta$-split and strict positivity of the exterior remainder (non-strict (E), zero-interior case, and $u$ component)

**[DER] (Premises: §3.5–3.6, condition (E) with $\theta\in(0,1]$ and non-strict $V_-(r) \le \theta/(4r^2)$ on $[R,\infty)$).**

Because $\partial B_R$ has 3-D Lebesgue measure zero and $\mathcal{E}_{UW}(u,w) \in L^1(\mathbb{R}^3)$ by (S1), the quadratic form splits additively with no boundary terms:
$$q^{UW}(u,w) = \int_{B_R}\mathcal{E}_{UW}(u,w)\,d^3x + \int_{|x|>R}\mathcal{E}_{UW}(u,w)\,d^3x = q^{UW}_{\mathrm{Rob},\theta,R}\big((u,w)|_{B_R}\big) + \mathcal{R}_{\mathrm{ext}}\big((u,w)|_{\mathrm{ext}}\big),$$
where
$$q^{UW}_{\mathrm{Rob},\theta,R}(u,w) := \int_{B_R}\mathcal{E}_{UW}(u,w)\,d^3x + 4\pi(1-\theta)R\,w(R)^2, \qquad (u,w) \in H^1_{\mathrm{rad}}(B_R)^2,$$
and $\mathcal{R}_{\mathrm{ext}}(u,w) := \int_{|x|>R}\mathcal{E}_{UW}(u,w)\,d^3x - 4\pi(1-\theta)R\,w(R)^2$.

Splitting $4\pi\int_R^\infty r^2 w'^2\,dr = 4\pi(1-\theta)\int_R^\infty r^2 w'^2\,dr + 4\pi\theta\int_R^\infty r^2 w'^2\,dr$ (with $1-\theta \ge 0$ and $\theta > 0$) and inserting the exact UW identity (§3.5) and the exact exterior Hardy identity (§3.6) gives:
$$\begin{aligned}
\mathcal{R}_{\mathrm{ext}}(u,w) &= \int_{|x|>R}|\nabla u|^2\,d^3x + \int_{|x|>R}(\sigma_0^2-\omega^2)\!\left(u + \frac{2\sqrt{2}\,\sigma_0 f}{\sigma_0^2-\omega^2}w\right)^2 d^3x \\
&\quad + 4\pi(1-\theta)\left(\int_R^\infty r^2 w'^2\,dr - R\,w(R)^2\right) + 4\pi\int_R^\infty\left(\frac{\theta}{4} - r^2 V_-(r)\right)w(r)^2\,dr \\
&\quad + 2\pi\theta R\,w(R)^2 + 4\pi\theta\int_R^\infty\left(r w'(r) + \frac{1}{2}w(r)\right)^2 dr.
\end{aligned}$$
Under **non-strict (E)** ($\sigma_0^2 > \omega^2$ and $r^2 V_-(r) \le \theta/4$ on $[R,\infty)$) and $\theta\in(0,1]$, every one of the six terms is nonnegative, so $\mathcal{R}_{\mathrm{ext}}(u,w) \ge 0$. Now suppose $\mathcal{R}_{\mathrm{ext}}(u,w) = 0$. Then all six terms vanish simultaneously:
1. **$w$-component (no strict inequality in (E) needed):** Because $\theta > 0$, the fifth and sixth terms give $w(R) = 0$ and $r w'(r) + \frac{1}{2}w(r) = 0$ a.e. on $(R,\infty)$. Since $w \in H^1_{\mathrm{loc}}((0,\infty))$ is locally absolutely continuous on $[R,\infty)$, $\frac{d}{dr}(r^{1/2}w(r)) = r^{-1/2}(rw'+\frac{1}{2}w) = 0$ a.e. on $(R,\infty)$, hence $r^{1/2}w(r) = R^{1/2}w(R) = 0$ for all $r \ge R$, i.e. $w|_{\mathrm{ext}} \equiv 0$. (Independently, $c r^{-1/2}$ has infinite exterior $\dot{H}^1$ norm unless $c=0$.)
2. **$u$-component:** Substituting $w|_{\mathrm{ext}} \equiv 0$ into the second term gives $\int_{|x|>R}(\sigma_0^2-\omega^2)u^2\,d^3x = 0$. Because $\sigma_0(r)^2 - \omega^2 > 0$ for all $r \ge R$, this forces $u = 0$ a.e. on $\{|x| > R\}$. (Independently, the first term $\int_{|x|>R}|\nabla u|^2\,d^3x = 0$ forces $u$ to be constant on $\{|x|>R\}$, hence $0$ since $u \in L^2(\mathbb{R}^3)$.)

Therefore:
- **Does strict exterior positivity require strict inequality in (E)?** **No.** Non-strict $V_-(r) \le \theta/(4r^2)$ with $\theta \in (0,1]$ and $\sigma_0^2 > \omega^2$ already guarantees $\mathcal{R}_{\mathrm{ext}}(u,w) > 0$ for every $(u,w)\in P_{UW}$ with $(u,w)|_{\mathrm{ext}} \ne 0$. (This resolves the mismatch between non-strict (E) in `REPORT_STEP5.md:110` and the strictness caveat in `:116`.)
- **How is the $u$-component handled?** By retaining $|\nabla u|^2$ and the completed square $(\sigma_0^2-\omega^2)(u+\frac{2\sqrt{2}\sigma_0 f}{\sigma_0^2-\omega^2}w)^2$ from the exact UW density. Dropping them (as in `REPORT_STEP5.md:112`, which bounds the density below only by $|\nabla w|^2 - V_- w^2$) loses control of nonzero exterior $u$ when $w|_{\mathrm{ext}} = 0$.
- **How is the zero-interior case handled?** If $X = (u,w) \in P_{UW}$ satisfies $q^{UW}(X) \le 0$ and $\rho_R X = X|_{B_R} = 0$, then $w(R) = w(R^-) = 0$, so $q^{UW}_{\mathrm{Rob},\theta,R}(\rho_R X) = 0$. Hence $0 \ge q^{UW}(X) = \mathcal{R}_{\mathrm{ext}}(X|_{\mathrm{ext}}) \ge 0$, forcing $\mathcal{R}_{\mathrm{ext}}(X|_{\mathrm{ext}}) = 0$, hence $X|_{\mathrm{ext}} = 0$ a.e., and therefore $X = 0$ in $P_{UW}$.

#### 3.8 Well-posedness of $q^{UW}_{\mathrm{Rob},\theta,R}$ on $H^1_{\mathrm{rad}}(B_R)^2$, counting inequality, and corollary

**[DER] (Premises: §3.5–3.7, (S1)–(S2), V7, V8).**

1. **Trace bound and well-posedness on $H^1_{\mathrm{rad}}(B_R)^2$ (inline):**
   For any $w \in H^1_{\mathrm{rad}}(B_R)$, on $(R/2, R)$ we have $\int_{R/2}^R (w^2 + w'^2)\,dr \le \frac{4}{R^2}\int_{R/2}^R r^2(w^2+w'^2)\,dr \le \frac{1}{\pi R^2}\|w\|_{H^1(B_R)}^2$, so $w \in H^1(R/2, R)$ is absolutely continuous on $[R/2, R]$. Integrating $2w w' = (w^2)'$ from any $r_0 \in [R/2, R]$ to $R$ and averaging $r_0$ over $[R/2, R]$ gives
   $$w(R)^2 \le \frac{2}{R}\int_{R/2}^R w(s)^2\,ds + \int_{R/2}^R \big(w(s)^2 + w'(s)^2\big)\,ds \le \left(1 + \frac{2}{R}\right)\frac{1}{\pi R^2}\|w\|_{H^1(B_R)}^2 =: C_R\|w\|_{H^1(B_R)}^2.$$
   Thus $w \mapsto w(R)$ is a continuous linear functional on $H^1_{\mathrm{rad}}(B_R)$. Letting $M_V := \max_{\overline{B_R}}(|\sigma_0^2-\omega^2| + 2f^2 + 2\sqrt{2}\,|\sigma_0 f|) < \infty$ and using $4\pi(1-\theta)R\,w(R)^2 \ge 0$ for $\theta\in(0,1]$:
   - *Boundedness:* $|q^{UW}_{\mathrm{Rob},\theta,R}(u,w)| \le \big(1 + M_V + 4\pi(1-\theta)R C_R\big)\big(\|u\|_{H^1(B_R)}^2 + \|w\|_{H^1(B_R)}^2\big)$.
   - *Coercivity / closedness:* $q^{UW}_{\mathrm{Rob},\theta,R}(u,w) + (M_V + 1)\big(\|u\|_{L^2(B_R)}^2 + \|w\|_{L^2(B_R)}^2\big) \ge \|u\|_{H^1(B_R)}^2 + \|w\|_{H^1(B_R)}^2$.
   Hence $q^{UW}_{\mathrm{Rob},\theta,R}$ is a symmetric, bounded, lower-semibounded, closed quadratic form on $L^2_{\mathrm{rad}}(B_R)^2$ with form domain $H^1_{\mathrm{rad}}(B_R)^2$.
   *(Inline radial Rellich compactness Lemma used in W2 and for discreteness of the Robin spectrum:)* For any bounded sequence $\{w_n\}$ in $H^1_{\mathrm{rad}}(B_R)$ (with $\|w_n\|_{H^1(B_R)}\le B$) and any $\delta \in (0, R/2)$, on $[\delta, R]$ the sequence is bounded in $H^1(\delta, R)$, hence equicontinuous and uniformly bounded, so by Arzelà–Ascoli a diagonal subsequence converges uniformly on every $[\delta, R]$. Near the origin, for $r\in(0,\delta]$, $|w_n(r) - w_n(R)| \le \int_r^R |w_n'(s)|\,ds \le r^{-1/2}(\int_0^R s^2 w_n'^2\,ds)^{1/2}$, so $\int_{B_\delta} w_n^2\,d^3x \le 8\pi\int_0^\delta r^2(w_n(R)^2 + r^{-1}\|w_n\|_{H^1}^2/(4\pi))\,dr \le C B^2(\delta^3 + \delta^2) \to 0$ uniformly in $n$ as $\delta\to 0$. Thus $w_n$ is Cauchy in $L^2_{\mathrm{rad}}(B_R)$, proving compact embedding $H^1_{\mathrm{rad}}(B_R) \hookrightarrow L^2_{\mathrm{rad}}(B_R)$. Consequently, the associated self-adjoint Robin operator on $L^2_{\mathrm{rad}}(B_R)^2$ has compact resolvent and purely discrete spectrum bounded below, with $n^{\le 0}(q^{UW}_{\mathrm{Rob},\theta,R}) < \infty$.

   *Notation check on `REPORT_STEP5.md:119`:* Line 119 writes the domain as $H^1(B_R)^2$ (omitting `rad`) while writing the radial scalar term $4\pi(1-\theta)R\,w(R)^2$. On non-radial $H^1(B_R)^2$, $w(R)^2$ is ill-defined (requiring $\frac{1-\theta}{R}\int_{\partial B_R}w^2\,dS$), and non-radial $H^1(B_R)^2$ admits $\ell\ge 1$ modes outside the $\ell=0$ scope. The domain must be written $H^1_{\mathrm{rad}}(B_R)^2$.

2. **Counting inequality (direct from subspace dimension — no external min–max needed):**
   By (S2) (V3), the spectral subspace $M_{\le 0} := \operatorname{Ran}\mathbf{1}_{(-\infty,0]}(R_{UW}) \subset P_{UW}$ of the Riesz representative $R_{UW}$ of $q^{UW}$ splits orthogonally as $M_{\le 0} = M_- \oplus \ker K_{UW}$, with $\dim M_{\le 0} = n^-(K_{UW}) + \dim\ker K_{UW} < \infty$ and $q^{UW}(X) \le 0$ for all $X \in M_{\le 0}$.
   - *Injectivity of $\rho_R|_{M_{\le 0}}$:* As shown in the zero-interior case (§3.7), $X \in M_{\le 0}$ and $\rho_R X = 0$ imply $X = 0$. Hence $\dim(\rho_R(M_{\le 0})) = \dim M_{\le 0} = n^-(K_{UW}) + \dim\ker K_{UW}$.
   - *Nonpositivity on $\rho_R(M_{\le 0})$:* For every $X \in M_{\le 0}$, $q^{UW}_{\mathrm{Rob},\theta,R}(\rho_R X) = q^{UW}(X) - \mathcal{R}_{\mathrm{ext}}(X|_{\mathrm{ext}}) \le q^{UW}(X) \le 0$.
   - *Conclusion:* Since $\rho_R(M_{\le 0}) \subset H^1_{\mathrm{rad}}(B_R)^2$ is a subspace on which $q^{UW}_{\mathrm{Rob},\theta,R} \le 0$,
     $$n^-(K_{UW}) + \dim\ker K_{UW} \le n^{\le 0}\big(q^{UW}_{\mathrm{Rob},\theta,R}\big) \qquad \big(\theta\in(0,1],\ R \ge R_{\mathrm{ext}}(\theta)\big).$$

3. **Corollary $(C_{\mathrm{Rob}}) \Rightarrow n^- = 1$ and (A2) [CC]:**
   Assume that for some $\theta\in(0,1]$ and some $R \ge R_{\mathrm{ext}}(\theta)$, $(C_{\mathrm{Rob}})$ holds: $n^{\le 0}(q^{UW}_{\mathrm{Rob},\theta,R}) \le 1$ on $H^1_{\mathrm{rad}}(B_R)^2$. Then $n^-(K_{UW}) + \dim\ker K_{UW} \le 1$. By V7 (§3.3a), $n^-(K_{UW}) \ge 1$ unconditionally, and $\dim\ker K_{UW} \ge 0$, forcing $n^-(K_{UW}) = 1$ and $\dim\ker K_{UW} = 0$ (i.e., $\ker K_{UW} = \{0\}$). Combining with V8 (§3.0 and the block split $K = K_{UW}\oplus K_V$, where $n^-(K_V)=0$ and $\ker K_V = \operatorname{span}\{f\}$) gives
   $$n^-(K|\mathbf{X}_{\mathrm{pos,rad}}) = n^-(K_{UW}) + n^-(K_V) = 1, \qquad \ker(K|\mathbf{X}_{\mathrm{pos,rad}}) = \ker K_{UW}\oplus\ker K_V = \operatorname{span}\,\Phi \quad \text{(A2)}.$$

---

### W4 (`B4K-43` and `B4K-44`) — Verdict: `CONFIRMED`

**[HYP] / [OQ] (Audit of `REPORT_STEP5.md` and `publication/2026-12/TECHNICAL_REPORT.md` §§3.17, 3.19).**

1. **B4K-43 (plain Neumann bracketing heuristic):**
   - In `REPORT_STEP5.md`, the heuristic appears exclusively in a separate subsection paragraph at lines `128–130` explicitly headed `**Why Robin and not Neumann [HYP].**`, placed *after* the derivation, corollary, and unevaluated status (`:109–127`), and in claim `C10` (`:200`, labelled `HYP`, confidence `low-medium`, hedged as "may be lossy by one"). It is echoed as an open question in `OQ5-3` (`:206`).
   - Nowhere in §3.5 does any derivation rely on the heuristic: the bracketing theorem (`:109–121`) holds for all $\theta\in(0,1]$ including $\theta=1$, and the corollary (`:122–124`) requires only that $(C_{\mathrm{Rob}})$ hold for *some* $\theta\in(0,1]$ and $R\ge R_{\mathrm{ext}}(\theta)$.
   - In `TECHNICAL_REPORT.md`, `B4K-43` appears only at line `267` (`- **[HYPOTHESIS]** Heuristic, not derived: plain Neumann bracketing, in place of the Robin form, may be lossy by one.`) and as an open question in line `283`. It is never cited in any derivation line of §3.17 or §3.18.
   - *(Expository note, non-adverse):* `REPORT_STEP5.md:130` informally describes "$(1-\theta)Rw(R)^2$" as "the exterior energy of the matched $c/r$ tail"; strictly, the 3-D exterior gradient energy of $w(r) = w(R)R/r$ is $4\pi R w(R)^2$, so the Robin boundary term $4\pi(1-\theta)Rw(R)^2$ is $(1-\theta)$ times that exterior energy. Because `:130` sits inside the `[HYP]` paragraph and immediately ends with "Whether $(C_{\mathrm{Rob}})$ actually holds is **OPEN**", there is no overstatement or mislabelling.

2. **B4K-44 (open questions C9 and OQ5-1–OQ5-5):**
   - In `REPORT_STEP5.md`, `C9` (`:199`) is labelled `OQ` with evidence `not evaluated`, and §8 (`:203–208`) lists `OQ5-1` through `OQ5-5` neutrally without claiming any resolution.
   - In `TECHNICAL_REPORT.md`, line `283` (`§3.19`) is labelled `**[OPEN_QUESTION]**`, poses `OQ5-1`–`OQ5-5` accurately, and concludes cautiously that $R_*$, $R_{\mathrm{ext}}$, and $(C_{\mathrm{Rob}})$ remain unquantified/unevaluated. No overstatement is present.

---

### W5 (`B4K-42` — Independent Numerical Re-Check) — Verdict: `CONFIRMED`

#### 3.9 Re-run of unmodified step-5 pipeline (committed files untouched)

**[NUM]** Exact command (run from repository root, directing all outputs to `$LAB_SCRATCH` so `data/lab/b4k/step5/*` remain untouched):
```sh
B4K5_OUT="$LAB_SCRATCH/xp_verify_step5/rerun_out" \
B4K5_SCRATCH="$LAB_SCRATCH/xp_verify_step5/rerun_scr" \
  sh sim/lab/b4k/run_step5.sh
```
Exit code `0`, wall-clock `4s` (cap `600s`). Diff verification:
- `results.csv`: **byte-identical** to `data/lab/b4k/step5/results.csv` (SHA-256 `b49cf5de7a39b410f0b096d2fe2a97a949732d00913cd36b259e8dadbb34d1b0`).
- `summary.txt` (excluding the wall-clock `RUNTIME` line): **byte-identical** to `data/lab/b4k/step5/summary.txt`.
- Exported matrix SHA-256 hashes match `data/lab/b4k/step5/SHA256SUMS.txt` bit-for-bit across all three boxes:
  - `r_max=40`: `202aab184726aeec4f7893e71448beb2d4ad29705b4f74da585c1ace58d38a9b` (also byte-identical to committed `data/lab/b4k/k0_export_w0474_h02_r40.txt`),
  - `r_max=60`: `4c1aecd396feed36dc2a6b65eac291e9d44d8733062b7c3236262096b624c1e2`,
  - `r_max=80`: `9ae057d4505098bf40941df9d8efe68bfae7c513b1634b9595632a5ed2dca354`.

#### 3.10 Independent recomputation (`sim/lab/b4k/xp_verify_step5/verify_w5.py`)

**[NUM]** Because `numpy`/`scipy` are not installed in this Python 3.14.8 environment, `sim/lab/b4k/xp_verify_step5/verify_w5.py` implements **three independent algorithms** (all distinct from `sim/lab/b4k/step5_eigs.py`'s LAPACK `dsyev_` QR eigensolver):
1. **LAPACK `dsyevr_` (MRRR)** via `ctypes` (Accelerate) for the lowest 7 eigenpairs, 2-norm residuals $\|K_0 x - \lambda x\|_2$, and channel weights $(w_U, w_V, w_W)$.
2. **LAPACK `dsytrf_` (Bunch–Kaufman pivoted $UDU^\top$)** via `ctypes` for exact-pivoted inertia counts of $K_0 - sI$ at the stated midpoint shift $s = (\lambda_6 + \lambda_7)/2$ as well as $s = -10^{-6}$ and $s = +10^{-6}$.
3. **Zero-LAPACK pure-Python routines:** interleaved banded $LDL^\top$ (half-bandwidth `bw = 6`) inertia count with minimum pivot monitoring; banded shifted inverse iteration for $\lambda_1$ and $\lambda_3$; and direct Rayleigh quotient and residual of the exported discrete background vector $a$ placed in the $V$ block for the phase mode $\lambda_2$.

**Exact durable-artifact command ($r_{\max}=40$, committed export only, writes `data/lab/b4k/xp_verify_step5/{comparison.csv,summary.txt,SHA256SUMS.txt}`):**
```sh
python3 -I sim/lab/b4k/xp_verify_step5/verify_w5.py
```
**Supplementary 3-box command ($r_{\max}\in\{40,60,80\}$ from scratch exports):**
```sh
python3 -I sim/lab/b4k/xp_verify_step5/verify_w5.py \
  --exports "$LAB_SCRATCH/xp_verify_step5/rerun_scr/k0_export_w0474_h02_r40.txt" \
            "$LAB_SCRATCH/xp_verify_step5/rerun_scr/k0_export_w0474_h02_r60.txt" \
            "$LAB_SCRATCH/xp_verify_step5/rerun_scr/k0_export_w0474_h02_r80.txt" \
  --outdir "$LAB_SCRATCH/xp_verify_step5/test_all"
```

**Pre-registered tolerances (`PROTOCOL.md`):** $|\Delta\lambda| \le 10^{-10}$, residual $\le 10^{-9}$, exact integer inertia match ($\Delta\text{count} = 0$).

**Comparison table — primary committed matrix $r_{\max}=40$ ($N=199, n=597$; from `data/lab/b4k/xp_verify_step5/comparison.csv`):**

| $k$ | Channel | Committed `results.csv` (`dsyev_`) | Independent `dsyevr_` (MRRR) | $|\Delta\lambda|$ (`dsyevr` vs CSV) | `dsyevr_` resid | Zero-LAPACK pure-Python | $|\Delta\lambda|$ (Py vs CSV) |
|---|---|---|---|---|---|---|---|
| 1 | `U` (U 0.7139, W 0.2861) | `-1.156455100594493e-01` | `-1.156455100595481e-01` | `9.88e-14` | `7.45e-14` | `-1.156455100595359e-01` (inv. iter., res `9.35e-15`) | `8.66e-14` |
| 2 | `V` (V 1.0000, phase) | `-4.003517928860731e-13` | `-2.363975142716836e-13` | `1.64e-13` | `9.51e-14` | `-2.371203833029475e-13` (direct $a^\top K_{VV} a / a^\top a$, res `3.89e-13`) | `1.63e-13` |
| 3 | `W` (W 0.9929) | `+8.014359494627109e-03` | `+8.014359494599829e-03` | `2.73e-14` | `7.50e-14` | `+8.014359494600120e-03` (inv. iter., res `9.44e-15`) | `2.70e-14` |
| 4 | `W` (W 0.9741) | `+3.145109287745282e-02` | `+3.145109287737766e-02` | `7.52e-14` | `8.41e-14` | — | — |
| 5 | `W` (W 0.9469) | `+6.892519423309498e-02` | `+6.892519423306828e-02` | `2.67e-14` | `7.10e-14` | — | — |
| 6 | `W` (W 0.9079) | `+1.189071014516086e-01` | `+1.189071014516301e-01` | `2.15e-14` | `7.74e-14` | — | — |

**Inertia cross-checks (all exact matches; $\Delta\text{count} = 0$):**

| $r_{\max}$ | Stated shift $s = (\lambda_6+\lambda_7)/2$ | `dsytrf_` neg at $s$ (min $|d|$) | Pure-Py banded $LDL^\top$ neg at $s$ (min $|d|$) | Neg at $s=-10^{-6}$ | Neg at $s=+10^{-6}$ | Max $|\Delta\lambda|$ (`dsyevr` vs CSV) |
|---|---|---|---|---|---|---|
| **40** | `1.491370168586e-01` | **6** (`2.10e+00`) | **6** (`3.35e-01`) | **1** / **1** | **2** / **2** | `1.64e-13` |
| 60 | `6.479089152658e-02` | **6** (`1.77e+00`) | **6** (`3.55e-01`) | **1** / **1** | **2** / **2** | `2.11e-13` |
| 80 | `3.549061022937e-02` | **6** (`1.94e+00`) | **6** (`1.12e+00`) | **1** / **1** | **2** / **2** | `2.23e-13` |

Notably, at $r_{\max}=80$, the direct zero-LAPACK Rayleigh quotient on the exported $a$ vector yields `+1.519711555609930e-15` (residual `7.84e-15`), while `dsyev_` and `dsyevr_` give `-5.19e-14` and `-2.27e-14`, illustrating directly that the floating sign of the phase-mode eigenvalue is rounding noise. All derived quantities reported in `REPORT_STEP5.md` §5 and `TECHNICAL_REPORT.md:266` ($\lambda_{W1}(40)/\lambda_{W1}(80)=4.567$, $a_{\mathrm{eff}}=4.907, 4.981, 5.005$, $\lambda_{W1}R^2/\pi^2=1.299, 1.189, 1.138$, $\lambda_{W2}/\lambda_{W1}=3.979, 3.991$) match `results.csv`. These numbers concern the exported finite-difference matrices only and supply no continuum evidence for $n^-\le 1$, (A2), or $(C_{\mathrm{Rob}})$.

---

## 4. Adverse-Verdict Locators and Minimal Proposed Repairs (Proposals Only — No Files Edited)

| Item | File and Exact Line(s) | Issue Identified | Minimal Proposed Wording Repair (Proposal Only) |
|---|---|---|---|
| **W1 (`B4K-39`)** | `research/track-b/B4k-krein-index/REPORT_STEP5.md:15, 106, 196` | C6 describes $n^-\le 1$ as "*the* irreducible assumed content of (A4) relative to Dirichlet-box evidence", omitting the second half of (A4) ($dQ/d\omega|_{\sigma(\infty)=1}<0$) and "finite" before Dirichlet-box evidence (since $\lim_{R\to\infty} n^-(K_R)=n^-$ by §3.2). | Replace with: *"The upper bound $n^-\le 1$ is the irreducible assumed content of the index half ($n^-=1$) of (A4) relative to any finite collection of finite Dirichlet-ball counts (the slope half $dQ/d\omega|_{\sigma(\infty)=1}<0$ remains separately assumed)."* |
| **W1 (`B4K-39`)** | `publication/2026-12/TECHNICAL_REPORT.md:264` | Final sentence says: *"Relative to Dirichlet counts of $K_R$ itself, the upper bound $n^-\le 1$ is the irreducible assumed content of (A4)."* (same two omissions). | Replace final sentence with: *"Relative to any finite set of finite-radius Dirichlet counts of $K_R$ itself, the upper bound $n^-\le 1$ is the irreducible assumed content of the index half ($n^-=1$) of (A4) (the slope half $dQ/d\omega|_{\sigma(\infty)=1}<0$ stays separately assumed)."* |
| **W3 (`B4K-41`)** | `research/track-b/B4k-krein-index/REPORT_STEP5.md:112, 116, 118–122` | (i) `:112` drops $|\nabla u|^2$ and the completed square in $u$, losing control of nonzero exterior $u$ when $w|_{\mathrm{ext}}=0$; (ii) `:116` invokes strict inequality in (E), whereas `:110` states non-strict (E) and `:120` uses strict positivity — in fact non-strict (E) already gives strict exterior positivity via the exact exterior Hardy identity with boundary term; (iii) `:119` writes $H^1(B_R)^2$ instead of $H^1_{\mathrm{rad}}(B_R)^2$ while using scalar $w(R)^2$; (iv) `:118–120` omit the radial restriction bound $\|w|_{B_R}\|_{H^1(B_R)}\le\sqrt{1+R^2/2}\|w\|_{\dot{H}^1}$ and trace matching $w(R^-)=w(R^+)$; `:122` omits $\theta\in(0,1]$. | At `:112`, write the exact completed square keeping $|\nabla u|^2 + (\sigma_0^2-\omega^2)(u + \frac{2\sqrt{2}\sigma_0 f}{\sigma_0^2-\omega^2}w)^2 + |\nabla w|^2 - V_- w^2$. At `:116`, note that by the exact exterior Hardy identity $\int_R^\infty r^2 w'^2\,dr = \frac{1}{4}\int_R^\infty w^2\,dr + \frac{1}{2}Rw(R)^2 + \int_R^\infty (rw'+\frac{1}{2}w)^2\,dr$ (for $\theta\in(0,1]$) together with the retained $u$-terms and $\sigma_0^2>\omega^2$, the exterior remainder is strictly positive for all nonzero exterior $(u,w)$ under **non-strict** (E). At `:119`, replace $H^1(B_R)^2$ with $H^1_{\mathrm{rad}}(B_R)^2$, state radial restriction and trace matching $w(R^-)=w(R^+)$, and at `:122` write *"for some $\theta\in(0,1]$ and some $R\ge R_{\mathrm{ext}}(\theta)$"*. |
| **W3 (`B4K-41`)** | `publication/2026-12/TECHNICAL_REPORT.md:263` | Does not state $\theta\in(0,1]$ or that $q^{UW}_{\mathrm{Rob},\theta,R}$ acts on the radial space $H^1_{\mathrm{rad}}(B_R)^2$. | Amend to: *"...under the exterior positivity condition (E) for $\theta\in(0,1]$ at $R\ge R_{\mathrm{ext}}(\theta)$, $n^-(K_{UW})+\dim\ker K_{UW}\le n^{\le 0}(q^{UW}_{\mathrm{Rob},\theta,R})$ on $H^1_{\mathrm{rad}}(B_R)^2$, so $(C_{\mathrm{Rob}})$, that $n^{\le 0}(q^{UW}_{\mathrm{Rob},\theta,R})\le 1$ for some $\theta\in(0,1]$ and some $R\ge R_{\mathrm{ext}}(\theta)$, would give $n^-=1$ and (A2) together."* |

---

## 5. Sources and Retrieval Audit

Every functional-analysis fact required by W1–W3 (FD4 exact spectrum, radial Poincaré inequality, both 1-D inequalities and exact exterior Hardy identity, radial restriction bound, trace continuity and matching $w(R^-)=w(R^+)$, radial Rellich compactness on $B_R$, form boundedness/coercivity, and subspace-dimension counting) is proved inline in §3 above or inherited from `xp-verify/REPORT.md` (read directly in this session). No unretrieved external theorem is relied upon.

| Source | Identifier / Path | Used For | Verified (Retrieved in Session) |
|---|---|---|---|
| B4k Step 5 Report | `research/track-b/B4k-krein-index/REPORT_STEP5.md` (sha256 `e7901103...`) | Pinned target for W1–W5 | `true` (repository, read directly) |
| B4k Step 5 Preregistration | `research/track-b/B4k-krein-index/PREREG_STEP5.md` (sha256 `2404ca47...`) | Pinned predictions and settings for W5 | `true` (repository, read directly) |
| B4k Step 5 Results CSV & Summary | `data/lab/b4k/step5/results.csv` (sha256 `b49cf5de...`), `summary.txt`, `SHA256SUMS.txt` | Pinned numerical reference for W5 | `true` (repository, read directly) |
| B4k Exported $r_{\max}=40$ Matrix | `data/lab/b4k/k0_export_w0474_h02_r40.txt` (sha256 `202aab18...`) | Committed matrix input for W5 | `true` (repository, read directly) |
| B4s Linear Spectral Code & Report | `sim/lab/b4s/b4s_spectral.cpp`, `sim/lab/b4k/export_k0.cpp`, `research/track-b/B4s-linear-spectral/REPORT.md` §2 | Exact source lines for G1–G3 (W1) and $K_{UW}$ definition (W3) | `true` (repository, read directly) |
| B4k Step 5 Pipeline Scripts | `sim/lab/b4k/run_step5.sh`, `sim/lab/b4k/step5_eigs.py` | Unmodified rerun and method-independence check (W5) | `true` (repository, read directly) |
| Merged B4k Steps 4–5 Verification | `research/track-b/B4k-krein-index/xp-verify/PROTOCOL.md`, `REPORT.md` | Verdict rule definitions; verified premises V3, V6, V7, V8 | `true` (repository, read directly) |
| Technical Report §3.17–§3.23 | `publication/2026-12/TECHNICAL_REPORT.md` (lines 254–335) | Audit of §3.17/§3.19 draft wording and proposed repair locators | `true` (repository, read directly) |
| G. Teschl, *Mathematical Methods in Quantum Mechanics*, 2nd ed., AMS GSM 157 (2014) | §2.3 (quadratic forms/Friedrichs), §4.3 (min–max) | Standard background context only (not relied upon; primary PDF not retrieved in this session, search summary only) | `false` |

---

## 6. Model-Assumptions Register (Neutrality Standard §3)

### Model assumptions register — B4k step-5 cross-provider verification (`research/track-b/B4k-krein-index/xp-verify-step5/`)

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | **[MA]** Two classical continuous fields: massless real $\sigma$ ($\sigma(\infty)=1$) and complex $\psi$ with global $U(1)$; no new physical axiom introduced. | `IMPOSED` | B4s §2.1; `REPORT_STEP5.md` §2 |
| Mathematical model | **[MA]** Stationary nodeless radial background $(f,\sigma_0)$, $0<\omega<1$; $\ell=0$ linearized symmetric Hessian $K = K_{UW}\oplus K_V$ and quadratic form $q$ on $\mathbf{X}_{\mathrm{pos,rad}} = H^1_{\mathrm{rad}}\times H^1_{\mathrm{rad}}\times\dot{H}^1_{\mathrm{rad}}$. **[DER]** W1–W3 derivations on this fixed form. | `IMPOSED` (model, ansatz, space) + `DERIVED` (inequalities, kernel blindness, gaps G1–G3) | §2–§3 above |
| Discretization | **[MA]** Audited B4s 4th-order nodal FD in $\rho=r\cdot\text{field}$, $h=0.2$, node-sampled potentials (`sim/lab/b4s/b4s_spectral.cpp`, unmodified). | `COMPUTATIONAL` | W1 (§3.1), W5 (§3.9–3.10) |
| Regulator / cutoff | **[MA]** Continuum Dirichlet balls $B_R$ (W2) and Robin-bracketing balls $H^1_{\mathrm{rad}}(B_R)^2$ (W3) as analytic comparison forms; finite FD boxes $r_{\max}\in\{40,60,80\}$ (W1, W5). | `COMPUTATIONAL` / analytic comparison | W1–W3, W5 |
| Boundary conditions | **[MA]** Continuum: $\sigma_0\to 1$, $f\to 0$; Dirichlet on $K_R$; Robin term $4\pi(1-\theta)Rw(R)^2$ on $q^{UW}_{\mathrm{Rob},\theta,R}$. FD matrices: odd reflection at $r_{\max}$ for $U,V,W$ and $a=rf$; linear exterior ghost for $s=r\sigma$. | `IMPOSED` (asymptotics) + `COMPUTATIONAL` (box/comparison BCs) | W1 (§3.1), W2 (§3.3), W3 (§3.7–3.8) |
| Other numerical choices | **[NUM]** IEEE-754 double precision; single-threaded Accelerate LAPACK (`dsyevr_` MRRR, `dsytrf_` Bunch–Kaufman) and zero-LAPACK pure-Python banded $LDL^\top$, shifted inverse iteration, and direct Rayleigh quotient; tolerances $|\Delta\lambda|\le 10^{-10}$, residual $\le 10^{-9}$, exact inertia match. | `COMPUTATIONAL` | `sim/lab/b4k/xp_verify_step5/verify_w5.py` |
| Excitation ladder X0–X5 | **[MA]** X0: radial background and $\ell=0$ perturbations imposed · X1: smooth nodeless background assumed · X2: NOT ESTABLISHED · X3: linear spectral $\ell=0$ reductions verified only; (A2) and (A4) remain unproved (reduced to unevaluated $(C_{\mathrm{Rob}})$) · X4, X5: NOT ESTABLISHED. | mixed (`IMPOSED`, `DERIVED` conditionally, `UNKNOWN / NOT ESTABLISHED`) | §1, §3 |
| Geometric facets | **[MA]** 3+1 dimensionality, flat $\mathbb{R}^{1,3}$ topology, coordinates, background metric, and Lorentz structure imposed/inherited; radial reduction imposed; effective metric, operational distances, curvature, and clocks NOT APPLICABLE / UNKNOWN here. | `IMPOSED` + `INHERITED` + `UNKNOWN / NOT ESTABLISHED` | B4s §2.1 |
| Result type | Independent verification of derivations (W1–W3), wording/classification audit (W4), and numerical reproduction/cross-check (W5); conditional construction for $(C_{\mathrm{Rob}})$. | — | §1 |
| Scope sentence (N3) | "This verification holds for the $\ell=0$ radial linear spectral quadratic forms of the classical M-FLS model about the nodeless radial background ($0<\omega<1$) in $\mathbf{X}_{\mathrm{pos,rad}}$ and for the named exported B4s finite-difference matrices at $\omega=0.474$, $h=0.2$, $r_{\max}\in\{40,60,80\}$; it establishes neither $(C_{\mathrm{Rob}})$ nor stability, and says nothing about $\ell\ge 1$, nonlinear dynamics, other models, or the foundational Dynamic-Space Hypothesis." | — | Standing scope |

---

## 7. Pinned-Hash Integrity and Repository Checks

- **Pinned hashes (verified at start and end — UNCHANGED):**
  - `e79011038501aff323ee508df35f5043025f082e3906abee74bf1f0769becadb  research/track-b/B4k-krein-index/REPORT_STEP5.md`
  - `2404ca47c6c7ae1b8c2190000e3ec4a0988d91892fce2b5550a7cd258926de88  research/track-b/B4k-krein-index/PREREG_STEP5.md`
  - `b49cf5de7a39b410f0b096d2fe2a97a949732d00913cd36b259e8dadbb34d1b0  data/lab/b4k/step5/results.csv`
- **Protocol hash (frozen before checking — UNCHANGED):**
  - `463e98e2f880d837f3377d4bf439dfa8025c4e695f593f3abfa9d79e413b2ce5  PROTOCOL.md` (`PROTOCOL.sha256.txt`)
- **Repository check (`make verify`, summary line only):** `SUMMARY: 30 passed, 0 failed` (exit 0; compiled binary subsequently removed by `make clean`).
- **Toolchain:** `g++` Apple clang version 21.0.0 (`arm64-apple-darwin25.6.0`), `python3` Python 3.14.8.
