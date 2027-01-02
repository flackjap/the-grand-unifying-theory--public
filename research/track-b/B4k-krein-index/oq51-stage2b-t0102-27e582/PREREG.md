# PREREG — B4k OQ5-1 stage 2b (t0102-27e582): perturbative sufficient criterion for $n^{\le0}(S_0)\le1$ at $\omega=0.474$

Sealed before any background solve, ODE integration or quadrature of this task. Date 2027-01-02. Any later change is
made only by a dated addendum appended below the seal line, never by editing the items above it.

## Q. Question
At $\omega=0.474$ on the stage-2a numerical background, does
$$8\,\|P_\perp T_0P_\perp\|<\mu_2:=\inf\sigma(L_\omega|_{f^\perp})=\min(\lambda_2(L_\omega),1-\omega^2)$$
hold, certified through $8\|T_0\|_{HS}^{\rm up}\le 0.9\,E^*$ with $E^*\le\lambda_2$ from a Sturm node count?
Here $L_\omega=-\Delta+\sigma_0^2-\omega^2$ on $L^2_{\rm rad}$, $T_0=M(-\Delta)^{-1}M$, $m=\sigma_0f$, radial kernel $\min(1/r,1/s)$.

## K. Criterion (binding)
- K1. The **criterion inequality** is the compressed one: $8\|P_\perp T_0P_\perp\|<\mu_2$ ($P_\perp$ = orthogonal projection onto $f^\perp$ in $L^2_{\rm rad}$). It is **certified** through the chain $\|P_\perp T_0P_\perp\|\le\|T_0\|_{op}\le\|T_0\|_{HS}$ (radial block), i.e. the *full* HS norm is what is bounded; the compression is used only in the min–max lemma D2.
- K2. Radial HS formula (on $L^2(r^2dr)$, equivalently on $L^2(dr)$ via $\rho=r\,u$): $\|T_0\|_{HS}^2=2\int_0^\infty m(r)^2A(r)\,dr$, $A(r)=\int_0^r s^2m(s)^2ds$.
- K3. **CRITERION-MET margin:** $8\,\mathrm{HS}^{\rm up}(B,R_t)\le0.9\,E^*(B,h_{\rm ode})$ for **every** background $B$, ODE step $h_{\rm ode}$ and truncation radius $R_t$ listed in §P (HS$^{\rm up}$ combines both quadrature resolutions, §P4).

## P. Fixed parameters
- P1. $\omega=0.474$ only. No other frequency is computed.
- P2. Backgrounds: unmodified B4s `make_background` via the stage-2a exporter `sim/lab/b4k/oq51_stage2a-t0102-eb990f/export_bg.cpp` (built in scratch, source hash recorded). $B_1=(h_{bg},r_{\max})=(0.05,60)$ (primary), $B_2=(0.1,80)$ (check). Interpolation: 4-point Lagrange in $a=rf$, $s=r\sigma$ with odd extension, as stage 2a. For $r>r_{\max}-3h_{bg}$: $\sigma_0=1-C/r$ (the B4s linear exterior rule $s=r-C$), $f=0$.
- P3. ODE: $\rho''=(\sigma_0^2-\omega^2-E)\rho$, $\rho(0)=0,\rho'(0)=1$, classical RK4, steps $h_{\rm ode}\in\{0.02,0.01\}$; zeros = strict sign changes of $\rho$ on the grid (a grid value exactly 0 counts as a zero). Log-rescaling of $(\rho,\rho')$ when $|\rho|+|\rho'|>10^{100}$.
- P3a. Non-oscillation radius $r_{\rm no}(E)=\max\big(r_+(E),\ r_q(E)\big)$, $r_+(E)=C\big(1+\sqrt{1-\kappa^2}\big)/\kappa^2$ with $\kappa^2=1-\omega^2-E\in(0,1)$ (positivity of $q=(1-C/r)^2-\omega^2-E$ for $r>r_+$); $r_q(E)$ = largest ODE sample point in $[0,r_{\max}]$ with numerical $q\le0$. A count at $E$ is **certified** when the integration reaches some $r\ge r_{\rm no}(E)$ with $\rho\rho'>0$; the integration cap is $r=2000$; otherwise the count at $E$ is UNCERTIFIED.
- P3b. Ground check (D1 consistency): certified counts $N(-0.01)=0$ and $N(0.01)=1$ required.
- P3c. Bisection: $E_L=0.01$, $E_U=0.70$. If $N(E_U)=1$, then $E^*:=E_U$ (no bisection). Otherwise 30 bisection steps (stop early at width $<10^{-8}$) keeping $N(E_L)=1$, $N(E_U)\ge2$. $E^*:=E_L$, and $\lambda_2\in(E_L,E_U]$ is reported.
- P4. HS quadrature: trapezoid for $A$ (cumulative) and for the outer integral on $[0,R_t]$, steps $h_q\in\{0.02,0.01\}$, $R_t\in\{20,30\}$. $I^{\rm up}=\max(I_{0.02},I_{0.01})+|I_{0.02}-I_{0.01}|$. Tail bound (D4): $\mathrm{HS}^2\le I_{R_t}+2\big(A(R_t)+\tau_1\big)\tau_0$, $\tau_1=\bar\sigma^2\rho_f(R_t)^2/(2\kappa_1)$, $\tau_0=\tau_1/R_t^2$, $\rho_f=rf$, $\bar\sigma=\max(1,\sup_{[R_t,r_{\max}]}\sigma_0)$, $\kappa_1^2=\min_{r\ge R_t}(\sigma_0^2-\omega^2)$ (numerical grid on $[R_t,r_{\max}]$ and $(1-C/r_{\max})^2-\omega^2$ beyond). $\mathrm{HS}^{\rm up}=\sqrt{I^{\rm up}+\text{tail}}$.
- P5. Nonbinding op-norm estimates: symmetric Nyström (trapezoid, $h=0.02$, $[0,30]$) of the $\rho$-kernel $k(r,s)=rs\,m(r)m(s)/\max(r,s)$; power iteration 400 steps for $\|T_0\|$ and for $\|P_\perp T_0P_\perp\|$ (projection against the discretized $\rho_f$). Reported with the ratio $\mathrm{HS}^{\rm up}/\|T_0\|_{\rm est}$ and the diagnostic comparison $8\|P_\perp T_0P_\perp\|_{\rm est}$ vs. $E_U$. **Nonbinding**; no verdict depends on it.

## C. Controls (binding)
- C(i) Analytic node count: $-\rho''+(1-2/r)\rho=E\rho$ (s-wave of $-\Delta+1-2/r$, exact levels $1-1/n^2$: $0,\tfrac34,\tfrac89,\dots$). Same node-count/bisection code with $r_{\rm no}=2/(1-E)$, both $h_{\rm ode}$, bracket $[0.01,0.80]$. PASS iff $|E^*-0.75|\le10^{-4}$, the bracket contains $0.75$, and $N(-0.01)=0$, $N(0.01)=1$ certified.
- C(ii) Analytic HS: $m=e^{-r}$: $\|T\|_{HS}^2=1/32$ exactly; the tail beyond $R$ in closed form. Same quadrature code, both $h_q$, $R\in\{2,4,20,30\}$ with the D4 tail bound ($\bar\sigma=1$, $\rho=re^{-r}$, $\kappa_1=1-1/R$). PASS iff $\mathrm{HS}^{\rm up}\ge$ exact and $\le$ exact$\cdot(1+10^{-3})$ for $R\in\{20,30\}$, and tail bound $\ge$ exact tail for all four $R$.
- C(iii) Discrimination: $T_0\to\lambda^2T_0$, $\lambda=2$: the criterion must come out NOT MET on every combination. If MET: method flawed, verdict UNCERTIFIED.
- Background check (binding): Newton residual $\le10^{-9}$, nodeless, $\max|\Delta f|,\max|\Delta\sigma_0|\le10^{-5}$ on $[0,40]$ between $B_1,B_2$.

## V. Verdict categories
- **CRITERION-MET**: all controls and checks PASS and K3 holds on every combination. Meaning: $n^{\le0}(S_0)\le1$, hence (stage 2a C4, C6) $n^-(K_{UW})=1$, $\ker K_{UW}=0$ in the $l=0$ UW block at $\omega=0.474$, **conditional on background accuracy** (and on the non-rigorous quadrature/ODE error control).
- **CRITERION-NOT-MET**: all controls and checks PASS and $8\mathrm{HS}^{\rm up}>0.9E^*$ on every combination. Meaning: this route is inconclusive at this $\omega$; explicitly **not** evidence against (T) or against $n^{\le0}(S_0)\le1$, and not any instability.
- **UNCERTIFIED**: any control/check fails, mixed outcome across combinations, any needed count uncertified, C(iii) MET, or stop rule exceeded.

## S. Stop rule
`run_all.sh` wall clock $\le$ 20 min (else UNCERTIFIED); $\omega=0.474$ only; no parameter change after the first computation except by a dated addendum below.

---- seal ----
