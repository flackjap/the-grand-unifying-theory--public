# C1a — independent check of the M-FLS virial identity $4\pi C/E=1$

Companion code for [`research/track-c/C1-virial-identity/AUDIT.md`](../../../research/track-c/C1-virial-identity/AUDIT.md).

## What it does

`c1_virial.cpp` solves the stationary, spherically reduced M-FLS equations of
`docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md` §3.3. It adds two broken-premise deformations, a bare-mass fraction $\alpha_b$ and a σ mass $m_\sigma$:

$$
f''+\tfrac{2}{r}f'=\big[(1-\alpha_b)\sigma^2+\alpha_b-\omega^2\big]f,\qquad
\sigma''+\tfrac{2}{r}\sigma'-m_\sigma^2(\sigma-1)=2(1-\alpha_b)f^2\sigma .
$$

The M-FLS model of the report is $\alpha_b=m_\sigma=0$.

**Independence from `sim/e7_radial.cpp`.** No code is shared. The historical code uses RK4 shooting at $\omega=1$ with bisection on $f(0)$, then rescales to $\sigma(\infty)=1$. This code instead does the following:

* It solves a **fixed-ω boundary-value problem** directly in $\sigma(\infty)=1$ units. The unknowns are $u=rf$ and $w=r(\sigma-1)$.
* It uses the **4th-order Numerov** discretisation on a uniform grid.
* It solves the discrete system with **damped Newton** iteration and a 2×2 block-tridiagonal solver. Newton is iterated to the round-off floor, and convergence is accepted when the ODE residual is below $10^{-9}$.
* It reaches each target ω by **continuation in ω** from a Gaussian initial guess at $\omega=0.66$.
* It applies the boundary conditions $u(0)=w(0)=0$, $u(R)=0$ and $w'(R)=0$, which is the exact $\sigma=1-C/r$ exterior. For $m_\sigma>0$ the last condition is replaced by the exact Yukawa relation $w_N=e^{-m_\sigma h}w_{N-1}$.
* It computes the integrals with **composite Simpson** quadrature. Gradients come from **4th-order finite differences** of the profile and are not obtained by integrating the equations by parts.
* It extracts the scalar charge $C$ in four independent ways:
  * the flux $r^2\sigma'$ at $R$, $3R/4$ and $R/2$;
  * a one-parameter least-squares fit $\sigma=1-C/r$ on $[R/2,R]$;
  * a two-parameter fit $\sigma=a-C/r$, which tests $a\to1$;
  * the Gauss source integral $\frac{1}{4\pi}\int 2(1-\alpha_b)f^2\sigma\,d^3x$.

`run_all.sh` also compiles the historical `sim/e7_radial.cpp`, exactly as its header says, into a scratch binary and stores its stdout for comparison. The historical file is not modified.

## Build / run (from repository root)

```sh
sh sim/lab/c1_virial/run_all.sh
```

This produces in `data/lab/c1_virial/`:

| file | content |
|---|---|
| `family.csv` | $\omega\in\{0.30,0.45,0.60,0.75,0.90\}$ at $h=0.01$: $E,Q,C$ (all extractions), $4\pi C/E-1$, identity residuals $V_1,V_2$ |
| `convergence.csv` | the same diagnostics for $h\in\{0.08,0.04,0.02,0.01\}$ at default $R$, and $R\in\{0.75,1.5,2\}\times R_0$ at $h=0.02$ |
| `alpha_b_control.csv` | $\alpha_b=0.01$ solved directly vs the derived prediction, the report/code formula and the corrected mapping; ends with $\eta$ |
| `nonsolution_controls.csv` | Gaussian trial profiles (b1, b2), amplitude-perturbed (b3) and dilated (b4) true solutions; (r1) **b5 tuned Gaussians**, the false-positive construction of review F1, where ω is chosen so that $4\pi C_{\rm flux}=E$ exactly |
| `boundary_term.csv` | finite-ball Pohozaev defect vs $-2\pi C^2/R'$ |
| `msigma_control.csv` | $m_\sigma\in\{0,0.02,0.05,0.1,0.3\}$ at $\omega=0.6$ |
| `psi_tail.csv` | local ψ-tail exponent $r(u'/u+\kappa)$ vs the Coulomb-type prediction $C/\kappa$ |
| `trace_local.csv` | (r1) pointwise check of the on-shell local trace-source form $s\nabla^2\sigma=-T^\mu{}_\mu-\tfrac12\nabla^2\phi^2-\nabla^2f^2$ (memo form) vs the sign-flipped form proposed in review F3; all Laplacians by finite differences of $r g$ |
| `compare_report_table.csv` | the solver at the five ω values of the report table §4.1 |
| `trace_deformed.csv` | (r2, review R1) pointwise check of the **deformed** on-shell trace $T^\mu{}_\mu=-\tfrac12\nabla^2\sigma^2-\nabla^2f^2+\text{corr}$. The memo correction is $\text{corr}=-2\alpha_bf^2$ ($\alpha_b=0.01$, $\hat\omega\in\{0.45,0.75\}$) or $-m_\sigma^2\phi(1+\phi)$ ($m_\sigma\in\{0.1,0.3\}$, ω = 0.6). It is compared with the opposite sign proposed in review R1. $T$ is evaluated directly from the profile, and the Laplacians by finite differences of $r g$; no field equations are used |
| `e7_radial_reference_output.txt` | stdout of the historical code (read-only input) |
| `run_log.txt` | stdout of `c1_virial all` |
| `SHA256SUMS.txt` | SHA-256 of the inputs (this source, the script, `sim/e7_radial.cpp`, the report) and of all outputs, plus the toolchain as a `#` comment line (r2), so `shasum -a 256 -c data/lab/c1_virial/SHA256SUMS.txt` runs without warnings |

Single modes: `sim/lab/c1_virial/build/c1_virial <family|convergence|alpha|controls|boundary|msigma|tail|trace|compare|trace_deformed|all> data/lab/c1_virial`.

## Toolchain used for the committed outputs

* Apple clang version 21.0.0 (clang-2100.3.34.2), arm64-apple-darwin25.6.0, `-O2 -std=c++17`. The reference build uses `-O3`.
* `python3` is not needed. NumPy is unavailable in the authoring environment, which is why the code is written in C++.
* Wall time is about 4 s.

## Column notes

* `dev_ratio` $=4\pi C_{\rm flux}(R)/E-1$.
* `V1_ident1` $=(I_Q-I_{\nabla f}-(1-\alpha_b)I_{\rm int}-\alpha_bI_{f^2})/E$.
* `V2_ident2` $=(I_{\nabla\sigma}-2I_{\nabla f})/E$.
* In `nonsolution_controls.csv` the column `predicted_dev` $=V_2-V_1$ is the exact algebraic prediction **only when the σ-equation is solved exactly for the trial $f$** (rows b1, b2, b3). For the b4 rows (dilated profile, σ not re-solved) Gauss's law does not hold, and that column is not a prediction.
* (r1) Additional `nonsolution_controls.csv` columns:
  * `Gauss_resid_RG_over_E` $=4\pi(C_{\rm flux}-C_{\rm src})/E$.
  * `phi_mult_resid_Rphi_over_E` $=(\int2f^2\sigma\phi-2I_{\nabla\sigma})/E$.
  * `bookkeeping_…` $=$ dev $-(R_G+R_\phi)/E-(V_2-V_1)$. This vanishes identically by algebra, so it is a code-consistency check, not a physics test.
  * `psi_eq_L2rel` and `sigma_eq_L2rel` are relative $L^2$ norms over $r$ of the pointwise residuals $u''-(\sigma^2-\omega^2)u$ and $w''-2u^2\sigma/r$. The second derivatives are 4th-order finite differences.
* **The ratio $4\pi C/E$ alone is not a solution certificate.** It equals $1+(R_G+R_\phi)/E+V_2-V_1$, and the b5 rows show it at $1\pm10^{-16}$ for non-solutions. Use the separate residuals.
* The Gaussian σ profiles are solved to the reported numerical tolerance: σ-equation residual $\le1.5\times10^{-10}$, $|R_G/E|\le7.5\times10^{-11}$.
* The pure Yukawa outer boundary condition used for $m_\sigma>0$ is a finite-R approximation. It is exact only if the ψ source vanishes beyond $R$ (AUDIT §3.2).
* The `build/` directory holds only scratch binaries and can be deleted.
* r0 history: a superseded solver version and a temporary edit script were used during r0 development. They no longer exist, so those intermediate runs are not reproducible. Only this source is evidence.
