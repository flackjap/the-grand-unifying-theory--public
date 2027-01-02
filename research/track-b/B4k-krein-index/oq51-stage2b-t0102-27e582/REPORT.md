# B4k OQ5-1 stage 2b (OD-014 C): a perturbative sufficient criterion for $n^{\le0}(S_0)\le1$ at $\omega=0.474$ — Sturm node-count lower bound on $\lambda_2(L_\omega)$ against a Hilbert–Schmidt bound on $8T_0$

> **Track:** B · **Task:** t0102-27e582 (`repo-m3t`) · **Author:** Claude (Opus 5.5), research-author role · **Date:** 2027-01-02 · **Review status:** unreviewed (same-provider review planned, OD-014 C). **Excluded from the release.**
>
> **Preregistration:** `PREREG.md`, SHA-256 `d4da59202edd2e096228c74d7824ab28ebdf4a67466c03321c98973483fc5995`.
> - The hash was recorded at 2027-01-02T09:05:27Z in `PREREG.sha256.txt`, before any background solve, ODE integration or quadrature.
> - `run_all.sh` re-checks it (`PREREG.md: OK`).
> - There is one dated addendum, `PREREG_ADDENDUM_A1.md`. It changes no preregistered item. It adds one post-hoc, nonbinding diagnostic (§5.4).
>
> **Nature:** four derivation steps plus one preregistered single-$\omega$ computation. No physical axiom, field or coupling is introduced. No earlier B4k file, register, technical report or frozen file is edited.

Labels: **[EST]** ESTABLISHED · **[MA]** MODEL_ASSUMPTION · **[DER]** DERIVATION · **[CC]** CONDITIONAL_CONSTRUCTION · **[NUM]** NUMERICAL_OBSERVATION · **[HYP]** HYPOTHESIS · **[OQ]** OPEN_QUESTION.

**Standing N3 scope.** *Every statement here concerns only the $l=0$ (radial) UW block of the M-FLS linearization about the nodeless radial background, through the comparison operator $S_0=L_\omega-8T_0$ of stage 2a. The numerical part is at the single frequency $\omega=0.474$, on the numerical B4s background. These are linear spectral statements only. Nothing is asserted about (T) being proven or refuted, about linear, orbital or nonlinear stability, about $l\ge1$, about other $\omega$, about other models, or about the foundational Dynamic-Space Hypothesis.*

## Headline
1. **Preregistered verdict: UNCERTIFIED.**
   - Control C(i) (analytic Coulomb node count) failed one of its preregistered clauses at ODE step $h_{\rm ode}=0.02$. The bisection value $E^*=0.750000029$ is within the $10^{-4}$ tolerance of the exact level $3/4$.
   - However, the final bracket $(0.750000029,\,0.750000035]$ does **not** contain $3/4$. The RK4 error near the $-2/r$ singularity, about $3\times10^{-8}$, produced a node count of 1 at an energy that lies above the exact second level.
   - The preregistered rule makes this verdict UNCERTIFIED. The rule is **not** relaxed post hoc. All other controls and checks pass. C(i) passes at $h_{\rm ode}=0.01$.
2. **The inequality outcome, which is not the verdict [NUM, conditional on background accuracy].**
   - On all 8 (background, $h_{\rm ode}$, $R_t$) combinations, $8\,\mathrm{HS}^{\rm up}=0.86092$ against $0.9\,E^*=0.22459$. The ratio is $8\mathrm{HS}^{\rm up}/E^*=3.450$.
   - So the inequality is **not met**, by a factor of about 3.8 relative to the margin. This is seven orders of magnitude larger than the C(i) defect.
   - Had C(i) passed, the preregistered category would have been CRITERION-NOT-MET. That category means only that this route is inconclusive at $\omega=0.474$. It is **not** evidence against (T) or against $n^{\le0}(S_0)\le1$, and it is **not** evidence of any instability.
3. **Where the loss comes from [NUM, nonbinding].**
   - The HS bound is almost tight: $\mathrm{HS}/\|T_0\|_{\rm est}=1.008$, because $T_0$ is nearly rank one.
   - The loss is in discarding the $f^\perp$ compression. $8\|T_0\|_{\rm est}=0.854$, but $8\|P_\perp T_0P_\perp\|_{\rm est}=0.1252$, which is **below** $E^*=0.24954$.
   - A post-hoc, nonbinding compressed-HS evaluation gives $8\|P_\perp T_0P_\perp\|_{HS}\approx0.1345$, or $0.54\,E^*$.
   - **[HYP]** A separately preregistered compressed-HS criterion with rigorous quadrature control could meet the 0.9 margin at this $\omega$. This has not been tested as a certified result.

---

## 1. Question, success and failure conditions (fixed before computation; `PREREG.md` §§Q, K, V)
**Question.** At $\omega=0.474$, does $8\|P_\perp T_0P_\perp\|<\mu_2=\min(\lambda_2(L_\omega),1-\omega^2)$ hold? It is certified through $8\|T_0\|_{HS}^{\rm up}\le0.9E^*$, with $E^*\le\lambda_2$ obtained from a Sturm node count.

Verdict categories:
- **CRITERION-MET:** every control passes and the margin holds on every combination.
- **CRITERION-NOT-MET:** every control passes and the margin fails on every combination. This means the route is inconclusive. It is not a negative finding about (T).
- **UNCERTIFIED:** any control or check fails, the outcome is mixed, or the stop rule is exceeded.

Failure of this *task* would be any of the following: computing before the seal; a post-hoc change of a preregistered item; a DER label on a gapped step; reading NOT-MET as evidence against (T); a control failure that is not reflected in the verdict.

## 2. Setting [MA; stage 2a `REPORT.md` §2, §3.2 and §4.1, read and not re-derived]
- $L_\omega=-\Delta+\sigma_0^2-\omega^2$ on $L^2_{\rm rad}(\mathbb R^3)$, with $L_\omega f=0$ and $f>0$ nodeless. These are premises (P1)–(P3) of stage 2a.
- $S_0=L_\omega-8T_0$, with $T_0=M(-\Delta)^{-1}M$ and $m=\sigma_0f$. The radial kernel is $((-\Delta)^{-1}g)(r)=\int_0^\infty\min(1/r,1/s)g(s)s^2ds$.
- Stage 2a C4 and C6 are taken at their recorded status: $n^{\le0}(S_0)\le1\Rightarrow n^-(K_{UW})=1$ and $\ker K_{UW}=0$ in the $l=0$ UW block.
- Stage 2a C5 is taken likewise: $\sigma_{\rm ess}(S_0)=[1-\omega^2,\infty)$, $T_0$ is HS, and $n^{\le0}(S_0)=\dim\mathrm{Ran}E_{(-\infty,0]}(S_0)<\infty$.
- Unitary map: $u\mapsto\rho=ru$ takes $L^2(r^2dr)$ to $L^2(dr)$. It takes $L_\omega$ to $-d^2/dr^2+V$ with the Dirichlet condition $\rho(0)=0$, where $V=\sigma_0^2-\omega^2$. It takes $T_0$ to the integral operator with kernel $k(r,s)=rs\,m(r)m(s)\min(1/r,1/s)=m(r)m(s)\min(r,s)$.

Background tail. The B4s background is $\sigma_0=1-C/r$ exactly beyond $r_{\max}$ (the linear exterior rule $s=r\sigma=r-C$, `b4s_spectral.cpp`, with $C=r_{N-1}-s_{N-1}$), and $f=0$ there. The continuum background has $\sigma_0=1-C/r+O(e^{-cr})$ (S3, stage 2a (P2)). Here $C=3.4744893$ (B1) and $3.4744891$ (B2).

## 3. Derivation

### D1. $L_\omega\ge0$ on $L^2_{\rm rad}$, with $\ker L_\omega=\mathrm{span}\{f\}$ [DER relative to (O1); premises (P1)–(P3)]
- **(O1) [EST, reference not verified this session]** Oscillation theorem for half-line Schrödinger operators. Let $V$ be continuous and bounded on $[0,\infty)$ (so the problem is limit point at $\infty$), with the Dirichlet condition at $0$, and let $E<\inf\sigma_{\rm ess}$. Then the number of eigenvalues of $-d^2/dr^2+V$ that are $<E$ equals the number of zeros in $(0,\infty)$ of the solution $\rho(\cdot,E)$ with $\rho(0)=0,\rho'(0)=1$. In particular, the $n$-th eigenfunction has exactly $n-1$ zeros.
  - References: B. Simon, *Sturm oscillation and comparison theorems*, arXiv:math/0311049 (2003), §3 "Sturm theory of the real line". Only the abstract page was retrieved this session, so the theorem text was not checked. Also G. Teschl, *Mathematical Methods in Quantum Mechanics*, 2nd ed., AMS GSM 157 (2014), Ch. 9 (oscillation theory for one-dimensional Schrödinger operators), not retrieved. Both carry `verified: false`.
- **Premises.** $V=\sigma_0^2-\omega^2$ is continuous and bounded, with $\lim_{r\to\infty}V=1-\omega^2$ (P2). $\sigma_{\rm ess}=[1-\omega^2,\infty)$ (stage 2a C5). $0<1-\omega^2$ (P3).
- **Step.** $\rho_f=rf$ solves the equation at $E=0$, with $\rho_f(0)=0$ and $\rho_f\in L^2$. It has no zero on $(0,\infty)$ (P1). So $0$ is an eigenvalue. By (O1) applied at $E=0$, no eigenvalue lies below $0$, so $L_\omega\ge0$.
- **Simplicity.** Every eigenfunction at $E=0$ is a multiple of the unique (up to scale) solution regular at $0$. Hence $\ker L_\omega=\mathrm{span}\{f\}$ and $\lambda_1=0$.
- **Numerical consistency [NUM].** The certified counts are $N(-0.01)=0$ and $N(+0.01)=1$ on both backgrounds and both steps (`node_count.csv`).

### D2. Min–max lemma [DER; premises D1 and stage 2a C5]
**Claim.** If $8\|P_\perp T_0P_\perp\|<\mu_2:=\inf\sigma(L_\omega|_{f^\perp})$, then $n^{\le0}(S_0)\le1$.

**Proof.**
1. Suppose $n^{\le0}(S_0)\ge2$. By C5, $N:=\mathrm{Ran}\,E_{(-\infty,0]}(S_0)$ is finite-dimensional and spanned by eigenvectors in $D(S_0)=H^2_{\rm rad}$, so $\dim N\ge2$.
2. The functional $x\mapsto\langle x,f\rangle$ has a kernel of codimension at most 1 in any 2-dimensional subspace of $N$. So there is an $x\in N\setminus\{0\}$ with $x\perp f$.
3. $f^\perp$ reduces $L_\omega$ because $f$ is an eigenvector. By D1 and the spectral theorem, $\langle L_\omega x,x\rangle\ge\mu_2\|x\|^2$. Also $\langle T_0x,x\rangle=\langle P_\perp T_0P_\perp x,x\rangle\le\|P_\perp T_0P_\perp\|\|x\|^2$.
4. Then $\langle S_0x,x\rangle\ge(\mu_2-8\|P_\perp T_0P_\perp\|)\|x\|^2>0$. This contradicts $x\in N$. ∎

- **The compression to $f^\perp$ is what the lemma uses.** The preregistered certification then bounds the *full* operator norm, using $\|P_\perp T_0P_\perp\|\le\|T_0\|_{op}\le\|T_0\|_{HS}$ (D4).
- $\mu_2=\min(\lambda_2,1-\omega^2)$. Here $\lambda_2<1-\omega^2$ is found numerically: $N(0.70)\ge2$ (§5.1).

### D3. Sturm lower bound $E^*\le\lambda_2$ with an explicit non-oscillation radius [DER for the logic relative to (O1); CC for the numbers]
1. By (O1), for $0<E<1-\omega^2$ the certified count gives $N(E)=\#\{\lambda_j<E\}$. If $N(E)=1$, the only eigenvalue below $E$ is $\lambda_1=0$, so $\lambda_2\ge E$. If $N(E)\ge2$, then $\lambda_2<E$. Bisection therefore gives $E^*=E_L\le\lambda_2<E_U$.
2. **Non-oscillation lemma [DER, elementary].** Let $q:=V-E>0$ on $[r_0,\infty)$, and suppose $\rho(r_0)\rho'(r_0)>0$. Then $\rho$ has no zero on $[r_0,\infty)$.
   - Proof: without loss of generality $\rho,\rho'>0$ at $r_0$. While $\rho>0$, $\rho''=q\rho>0$, so $\rho'$ increases and stays positive, and $\rho$ increases. ∎
   - The zero count is therefore final once the integration passes $r_{\rm no}$ with $\rho\rho'>0$.
3. **Explicit radius.** In the exterior $\sigma_0=1-C/r$. Set $\kappa^2:=1-\omega^2-E\in(0,1)$. Then
   $$q(r)=(1-C/r)^2-\omega^2-E=\frac{\kappa^2r^2-2Cr+C^2}{r^2}>0\iff r>r_+(E)=\frac{C\big(1+\sqrt{1-\kappa^2}\big)}{\kappa^2}.$$
   This accounts for the attractive $-2C/r$ tail of $\sigma_0^2-1$. Inside the table, positivity is checked on the ODE samples: $r_q(E)$ is the largest sample with $q\le0$. The radius used is $r_{\rm no}=\max(r_+,r_q)$.
   - At $E^*=0.24954$, $\kappa^2=0.52580$ and $r_+=11.159$. The integration ended at $r\approx31$, where $\rho\rho'>0$.
4. **Gaps, hence CC and not DER, for the numbers.**
   - (a) The background is numerical (step 5 G2). For the continuum $\sigma_0=1-C/r+O(e^{-cr})$, $r_+$ acquires an unbounded but exponentially small correction.
   - (b) RK4 with $h\in\{0.02,0.01\}$ has no rigorous error bound. Control C(i) shows a miscount at the $3\times10^{-8}$ level near a singular potential. The main potential is smooth, and $E^*$ agrees to $<10^{-10}$ between the two steps. Still, $E^*\le\lambda_2$ is a numerical statement, not an interval-arithmetic certificate.
   - (c) The "attractive tail gives infinitely many levels below $1-\omega^2$" fact is not used. $\lambda_2<1-\omega^2$ is read off the count $N(0.70)\ge2$.

### D4. Explicit radial HS formula and truncation tail [DER for the formula and tail inequality; CC for the numbers]
1. **HS ≥ op [DER].** By Cauchy–Schwarz on the kernel, $|(Kx)(r)|^2\le\int|k(r,s)|^2ds\,\|x\|^2$. Integrating in $r$ gives $\|K\|_{op}\le\|k\|_{L^2}=\|K\|_{HS}$. The compression satisfies $\|P_\perp KP_\perp\|\le\|K\|$.
2. **Radial formula [DER].** $\min(r,s)^2$ equals $s^2$ for $s<r$. By symmetry,
   $$\|T_0\|_{HS}^2=\iint m(r)^2m(s)^2\min(r,s)^2\,dr\,ds=2\int_0^\infty m(r)^2A(r)\,dr,\qquad A(r)=\int_0^rs^2m(s)^2ds .$$
   This is the HS norm on the radial block, which is the space on which $S_0$ acts.
3. **Decay of $\rho_f$ [DER; premise $q_0:=\sigma_0^2-\omega^2\ge\kappa_1^2>0$ on $[R,\infty)$].**
   - $\rho_f>0$ solves $\rho''=q_0\rho$, is in $L^2$, and is convex where $q_0>0$. So $\rho_f\downarrow0$ and $\rho_f'\to0$.
   - Set $g=\rho_f'+\kappa_1\rho_f$. Then $g'=q_0\rho_f+\kappa_1\rho_f'\ge\kappa_1g$, so $g e^{-\kappa_1r}$ is nondecreasing and tends to $0$. Hence $g\le0$.
   - This gives $\rho_f(r)\le\rho_f(R)e^{-\kappa_1(r-R)}$.
4. **Tail [DER from step 3, with $\bar\sigma\ge\sup_{r\ge R}\sigma_0$].** Using $m^2\le\bar\sigma^2\rho_f^2/r^2$:
   $$\int_R^\infty s^2m^2\le\tau_1:=\frac{\bar\sigma^2\rho_f(R)^2}{2\kappa_1},\qquad\int_R^\infty m^2\le\tau_0:=\frac{\tau_1}{R^2},\qquad \|T_0\|_{HS}^2\le 2\!\int_0^R\!m^2A\,dr+2\big(A(R)+\tau_1\big)\tau_0 .$$
   The last inequality uses $A\le A(\infty)\le A(R)+\tau_1$ on $[R,\infty)$.
5. **Gaps, hence CC for the numbers.**
   - $\kappa_1$, $\bar\sigma$ and $\rho_f(R)$ are read from the numerical background, with the exterior $\sigma_0=1-C/r$.
   - The quadrature upper bound $I^{\rm up}=\max(I_{0.02},I_{0.01})+|I_{0.02}-I_{0.01}|$ is a preregistered safety rule, not a rigorous error bound.

## 4. Numerics: method (`PREREG.md` §P; `sim/lab/b4k/oq51_stage2b-t0102-27e582/stage2b.py`)
- **Backgrounds.** The unmodified B4s `make_background`, built through the unmodified stage-2a exporter (sha256 `733add15…`; B4s source `d92a7d09…`, both listed in `SHA256SUMS.txt`). $B_1=(h_{bg},r_{\max})=(0.05,60)$ and $B_2=(0.1,80)$. Interpolation is 4-point Lagrange, as in stage 2a.
- **Node count.** RK4 on $\rho''=(V-E)\rho$ with $h_{\rm ode}\in\{0.02,0.01\}$. The certificate is §D3, and the integration cap is $r=2000$. Bisection runs on $[0.01,0.70]$ for 30 steps, stopping early at width $<10^{-8}$.
- **HS.** Cumulative trapezoid, $h_q\in\{0.02,0.01\}$, $R_t\in\{20,30\}$, with the D4 tail.
- **Nonbinding.** A symmetric Nyström discretization (trapezoid, $h=0.02$, $[0,30]$) with 400 power iterations, for $\|T_0\|$ and for $\|P_\perp T_0P_\perp\|$.
- **Stop rule.** The wall clock was 7–8 s, against a cap of 1200 s.

## 5. Results [NUM; command `sh sim/lab/b4k/oq51_stage2b-t0102-27e582/run_all.sh`; all conditional on background accuracy]
### 5.1 Background check and $E^*$ (`background_check.txt`, `node_count.csv`)
**Background check: PASS.**
- Newton residuals are $9.9\times10^{-12}$ (B1) and $5.3\times10^{-12}$ (B2). Both profiles are nodeless.
- On $(0,40]$, $\max|\Delta f|=5.17\times10^{-8}$ and $\max|\Delta\sigma_0|=2.30\times10^{-8}$.
- $\sigma_0\in[0.1422,0.957]$ on $(0,r_{\max})$.

| background | $h_{\rm ode}$ | $N(-0.01)$ | $N(0.01)$ | $E^*=\lambda_2^{\rm lo}$ | $\lambda_2^{\rm hi}$ | certified | $r_{\rm no}(E^*)$ |
|---|---|---|---|---|---|---|---|
| B1 (0.05, 60) | 0.02 | 0 | 1 | 0.2495444024 | 0.2495444076 | yes | 11.159 |
| B1 (0.05, 60) | 0.01 | 0 | 1 | 0.2495444024 | 0.2495444076 | yes | 11.159 |
| B2 (0.1, 80) | 0.02 | 0 | 1 | 0.2495444179 | 0.2495444230 | yes | 11.159 |
| B2 (0.1, 80) | 0.01 | 0 | 1 | 0.2495444179 | 0.2495444230 | yes | 11.159 |

- $\lambda_2(L_\omega)\approx0.249544$, well below $1-\omega^2=0.775324$. So $\mu_2=\lambda_2$.
- The difference between backgrounds is $1.6\times10^{-8}$. The difference between steps is below $10^{-10}$.

### 5.2 HS bound (`hs_bound.csv`)
| background | $R_t$ | $I_{0.02}$ | $I_{0.01}$ | tail | $\mathrm{HS}^{\rm up}$ | $8\mathrm{HS}^{\rm up}$ |
|---|---|---|---|---|---|---|
| B1 | 20 | 1.1580945e−2 | 1.1580913e−2 | 3.5e−10 | 0.10761495 | 0.86091959 |
| B1 | 30 | 1.1580945e−2 | 1.1580914e−2 | 7.7e−17 | 0.10761495 | 0.86091959 |
| B2 | 20 | 1.1580945e−2 | 1.1580914e−2 | 3.5e−10 | 0.10761495 | 0.86091959 |
| B2 | 30 | 1.1580945e−2 | 1.1580914e−2 | 7.7e−17 | 0.10761495 | 0.86091959 |

Tail inputs: $\kappa_1=0.6768$ ($R_t=20$) and $0.7464$ ($R_t=30$); $\bar\sigma=1$; $\rho_f(20)=3.83\times10^{-4}$ and $\rho_f(30)=2.83\times10^{-7}$.

### 5.3 Criterion, all 8 combinations (`controls_and_verdict.txt`)
| | value |
|---|---|
| $8\mathrm{HS}^{\rm up}$ | 0.86092 (every combination) |
| $0.9E^*$ | 0.224590 (B1), 0.224590 (B2) |
| ratio $8\mathrm{HS}^{\rm up}/E^*$ | **3.450** |
| outcome per combination | NOT-MET (8/8) |
| $\lambda=2$: $32\mathrm{HS}^{\rm up}$ | 3.4437, NOT-MET (8/8) |

### 5.4 Nonbinding op-norm estimates and post-hoc compressed HS
| quantity | B1 | B2 |
|---|---|---|
| $\|T_0\|_{\rm est}$ (power iteration) | 0.10673108 | 0.10673108 |
| $\mathrm{HS}^{\rm up}/\|T_0\|_{\rm est}$ | 1.0083 | 1.0083 |
| $\|P_\perp T_0P_\perp\|_{\rm est}$ | 0.01564693 | 0.01564693 |
| $8\|P_\perp T_0P_\perp\|_{\rm est}$ | **0.12518** | **0.12518** |
| post-hoc (addendum A1): $8\|P_\perp T_0P_\perp\|_{HS}$, $h=0.02$ / $0.01$ | 0.134537 / 0.134535 | 0.134537 / 0.134535 |
| $\langle T_0\varphi,\varphi\rangle$, $\varphi=\rho_f/\|\rho_f\|$ | 0.103183 | 0.103183 |

- $T_0$ is nearly rank one. Its top direction is almost $f$: $\langle T_0\varphi,\varphi\rangle/\|T_0\|\approx0.967$.
- **[NUM, nonbinding]** The HS step loses under 1%. Replacing the compression by the full norm loses a factor of about 6.8.
- **[NUM, nonbinding, post hoc]** $8\|P_\perp T_0P_\perp\|_{HS}\approx0.1345=0.539\,E^*$. This quantity is **not** a certified upper bound: it applies quadrature to a subtracted term, and it was not preregistered.

### 5.5 Controls
- **C(i) analytic node count: FAIL (one clause at one step).** The test operator is $-\rho''+(1-2/r)\rho$, with exact levels $0,\tfrac34,\tfrac89,\dots$.

  | $h_{\rm ode}$ | $N(-0.01)$, $N(0.01)$ | $E^*$ | bracket | $|E^*-\tfrac34|$ | bracket ∋ 3/4 | clause result |
  |---|---|---|---|---|---|---|
  | 0.02 | 0, 1 | 0.750000029 | (0.750000029, 0.750000035] | 2.9e−8 | **no** | **FAIL** |
  | 0.01 | 0, 1 | 0.749999999 | (0.749999999, 0.750000005] | 5.2e−10 | yes | PASS |

  - The preregistered PASS condition requires bracket containment. At $h=0.02$ the integrator reported one zero at $E=0.750000029>\tfrac34$, where the exact count is 2. This is an RK4 miscount of about $3\times10^{-8}$ in energy, probably caused by the $-2/r$ singularity at $r=0$ (the first RK4 stage uses the limit value).
  - **[DER, arithmetic]** The defect is $\sim10^{-7}$ of the gap $|8\mathrm{HS}^{\rm up}-0.9E^*|=0.636$, so it could not change any per-combination outcome. The preregistered verdict is nevertheless UNCERTIFIED. The rule is kept.
  - Lesson for later stages [HYP]: a control on a singular potential needs either a preregistered containment tolerance matched to the integrator order, or a subtracted safety margin $E^*-\delta_{\rm ode}$.
- **C(ii) analytic HS: PASS.** The test profile is $m=e^{-r}$, with $\|T\|_{HS}^2=1/32$.
  - For $R\in\{20,30\}$, $\mathrm{HS}^{\rm up}=0.17679729\ge0.17677670$, a relative excess of $1.2\times10^{-4}<10^{-3}$.
  - The tail bound holds at every $R$: $9.66\times10^{-3}\ge3.92\times10^{-3}$ ($R=2$), $1.12\times10^{-4}\ge8.32\times10^{-5}$ ($R=4$), $1.12\times10^{-18}\ge1.06\times10^{-18}$ ($R=20$) and $2.27\times10^{-27}\ge2.19\times10^{-27}$ ($R=30$).
  - Nonbinding: power iteration gives $\|T\|_{\rm est}\le\mathrm{HS}$, as it must.
- **C(iii) discrimination: PASS, but uninformative here.** At $\lambda=2$ the criterion is NOT MET on 8/8 combinations, as required. Because the $\lambda=1$ criterion is already not met, and the left side is monotone in $\lambda$, this control cannot discriminate in the present outcome. It would have been informative only under a MET outcome.
- **Background check: PASS** (§5.1).

### 5.6 Verdict
**UNCERTIFIED** (preregistered; C(i) failed its containment clause at $h_{\rm ode}=0.02$).
- No conclusion about $n^{\le0}(S_0)$ is drawn.
- Under the per-combination outcome (NOT-MET on 8/8), the HS route would in any case be inconclusive at $\omega=0.474$.
- This is **not** evidence against (T), against $n^{\le0}(S_0)\le1$, or for any instability.

## 6. What this changes
- **[DER]** (D1–D2) The sufficient criterion is now written with every premise. It has the form $8\|P_\perp T_0P_\perp\|<\lambda_2(L_\omega)$, because $\lambda_2<1-\omega^2$ here.
- **[NUM, conditional]** $\lambda_2(L_\omega)\approx0.24954$ at $\omega=0.474$, with two steps and two backgrounds agreeing to $2\times10^{-8}$. This is a new number for the B4k thread. It is a numerical value, not a rigorous bound.
- **[NUM, nonbinding]** The full-norm HS route misses by a factor of about 3.8 relative to the margin. The loss is in the compression step, not in HS versus op.
- **[HYP]** A criterion built on the **compressed** HS norm, $\|T_0\|_{HS}^2-2\|T_0\varphi\|^2+\langle T_0\varphi,\varphi\rangle^2$, with a rigorous quadrature bound and a safety-margined Sturm count, may meet the 0.9 margin at this $\omega$: the post-hoc value is $0.54E^*$. Whether it does is **[OQ]**. It needs its own preregistration.

## 7. Limitations and disclosures
1. Every number depends on the numerical background. Step 5 G2 is open.
2. The ODE and quadrature errors are controlled only by resolution pairs and analytic controls. No interval arithmetic is used.
3. **Disclosure.** `run_all.sh` was run several times:
   - Run 1 (09:07Z) produced the verdict.
   - Run 2 was an aborted attempt to add the post-hoc step. A failed shell edit meant it ran the unchanged pipeline, with identical outputs.
   - Run 3 included the post-hoc step of addendum A1.
   - Later runs only refreshed `SHA256SUMS.txt`: after this report was written, after a one-line fix that stops the post-hoc script writing a `__pycache__` directory, and after this disclosure was updated.
   - All binding numbers were identical across runs.
   - The committed outputs come from the last run.
4. The references for (O1) were not retrieved as full text (the Simon abstract page only), so they carry `verified: false`. No novelty claim is made.

## 8. Model-assumptions register (neutrality standard §3)
| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Two continuous fields $(\sigma,\psi)$: massless real $\sigma$ with $\sigma(\infty)=1$, complex $\psi$ with $U(1)$ | `IMPOSED` | stage 2a §7; step 5 §2 |
| Mathematical model | M-FLS; nodeless radial background; $l=0$ UW block; comparison operator $S_0=L_\omega-8T_0$ on $L^2_{\rm rad}$ | `IMPOSED` (ansatz) + `DERIVED` (stage 2a C4–C6) | stage 2a §3.2 |
| Sufficient criterion | $8\|P_\perp T_0P_\perp\|<\mu_2$, certified through $8\|T_0\|_{HS}\le0.9E^*$: an analytic device, not physics | `COMPUTATIONAL` (analytic) + `DERIVED` (D2) | §3 |
| Discretization | RK4, $h_{\rm ode}\in\{0.02,0.01\}$; trapezoid HS, $h_q\in\{0.02,0.01\}$; Nyström (nonbinding) | `COMPUTATIONAL` | `stage2b.py` |
| Regulator / cutoff | HS truncation $R_t\in\{20,30\}$ with analytic tail; ODE cap $r=2000$ | `COMPUTATIONAL` | PREREG P3a, P4 |
| Boundary conditions | ODE: $\rho(0)=0,\rho'(0)=1$. Background: B4s box at $r_{\max}\in\{60,80\}$, exterior $\sigma_0=1-C/r$, $f=0$ | `COMPUTATIONAL` | §2 |
| Other numerical choices | B4s Newton in double precision; 4-pt Lagrange interpolation; log rescaling; single-threaded | `COMPUTATIONAL` | `run_all.sh` |
| Excitation ladder | **X0** radial ansatz, $l=0$ perturbations · **X1** assumed (B4s numerics) · **X2** NOT ESTABLISHED · **X3** spectral criterion tested at one $\omega$, UNCERTIFIED (route inconclusive per combination) · **X4, X5** NOT ESTABLISHED | mixed | §5 |
| Geometric facets | dimensionality 3+1, flat background, Lorentz structure `IMPOSED`; no effective-metric statement | `IMPOSED` | stage 2a §7 |
| Result type | derivation (D1–D4) + conditional numerical test of a sufficient criterion (verdict UNCERTIFIED) | | |
| Scope sentence (N3) | "This result holds for the $l=0$ UW block of the M-FLS linearization about the nodeless radial background, through the comparison operator $S_0$, at $\omega=0.474$ on the numerical B4s background; it is a linear spectral statement only." | | |

## 9. Claims table
| # | Statement | Label | Premises / evidence / command | Confidence |
|---|---|---|---|---|
| C1 | $L_\omega\ge0$ on $L^2_{\rm rad}$, $\ker L_\omega=\mathrm{span}\{f\}$ | DER | D1; (O1) unverified ref; (P1)–(P3) | medium-high |
| C2 | $8\|P_\perp T_0P_\perp\|<\mu_2\Rightarrow n^{\le0}(S_0)\le1$ (compression used) | DER | D2; C1; stage 2a C5 | high |
| C3 | Certified count $N(E)=1\Rightarrow\lambda_2\ge E$; non-oscillation radius $r_+=C(1+\sqrt{1-\kappa^2})/\kappa^2$ for the exterior $\sigma_0=1-C/r$ | DER (logic) | D3 steps 1–3; (O1) | medium-high |
| C4 | Applied to the numerical background and RK4, $E^*\le\lambda_2$ | CC | D3 step 4: background, ODE error (C(i) shows a $3\times10^{-8}$ miscount) | medium |
| C5 | $\|T_0\|_{HS}^2=2\int m^2A$; tail bound $2(A(R)+\tau_1)\tau_0$; $\|P_\perp T_0P_\perp\|\le\|T_0\|\le\|T_0\|_{HS}$ | DER | D4 steps 1–4 | high |
| C6 | Applied numbers: $\mathrm{HS}^{\rm up}=0.1076150$ | CC / NUM | D4 step 5; `run_all.sh` → `hs_bound.csv` | medium-high |
| C7 | $E^*=0.2495444$ (B1), $0.2495444$ (B2), $\lambda_2\in(E^*,E^*+5.2\times10^{-9}]$; ground checks $N(\mp0.01)=0,1$ | NUM | `run_all.sh` → `node_count.csv` | high (for the numerics) |
| C8 | $8\mathrm{HS}^{\rm up}/E^*=3.450$; NOT-MET on 8/8 combinations; $\lambda=2$ NOT-MET on 8/8 | NUM | `run_all.sh` → `controls_and_verdict.txt` | high |
| C9 | Control C(i) FAIL at $h_{\rm ode}=0.02$ (bracket excludes 3/4); PASS at 0.01. C(ii) PASS. C(iii) PASS (uninformative). Background PASS | NUM | same | high |
| C10 | **Preregistered verdict: UNCERTIFIED** | NUM (rule application) | PREREG V; C9 | high |
| C11 | HS is nearly tight ($\mathrm{HS}/\|T_0\|_{\rm est}=1.008$); the compression gives $8\|P_\perp T_0P_\perp\|_{\rm est}=0.1252<E^*$ | NUM (nonbinding) | `run_all.sh` → `hs_bound.csv` | medium |
| C12 | Post-hoc $8\|P_\perp T_0P_\perp\|_{HS}\approx0.1345=0.54E^*$ | NUM (post hoc, nonbinding) | addendum A1; `run_all.sh` → `posthoc_compressed_hs.txt` | medium |
| C13 | A preregistered compressed-HS criterion with rigorous quadrature could certify $n^{\le0}(S_0)\le1$ at $\omega=0.474$ | HYP | C11, C12 | low-medium |
| C14 | $n^{\le0}(S_0)\le1$ at $\omega=0.474$ | OQ | not established here | — |
| C15 | The route's failure per combination says nothing against (T) or $n^{\le0}(S_0)\le1$ | DER (logic: sufficient, not necessary) | D2 | high |

## 10. Repository checks
- `make verify`: **SUMMARY: 30 passed, 0 failed** (run in this workspace, 2027-01-02).
- The other mandatory checks are not affected by this change (new files only, in new directories). They are left to the runner at integration.
- Toolchain: Apple clang 21.0.0, Python 3.14.8.

## 11. Reproduction
Run `sh sim/lab/b4k/oq51_stage2b-t0102-27e582/run_all.sh` from the repository root. It takes about 8 s.

It writes these files to `data/lab/b4k/oq51_stage2b-t0102-27e582/`:
- `background_check.txt`
- `node_count.csv`
- `hs_bound.csv`
- `controls_and_verdict.txt`
- `posthoc_compressed_hs.txt`
- `run_log.txt`
- `SHA256SUMS.txt`

Backgrounds stay in scratch. Their hashes are listed in `SHA256SUMS.txt`. The `t_s` column, the `python_runtime_s` line and the RUNTIME line vary between runs. Nothing else does.
