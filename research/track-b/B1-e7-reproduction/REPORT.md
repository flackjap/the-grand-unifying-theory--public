# B1. Radial M-FLS reproduction

## Protocol applied to the retained reproduction run

**OPEN_QUESTION.** Do the historical TEST 1 and TEST 2 figures reproduce and how do the TEST 2 diagnostics respond to the grid and boundary?

Map the six rows to zero-based family indices 0, 2, 3, 5, 7, 9 (shooting inputs 0.01, 0.15, 0.30, 0.60, 0.82, 0.95). Use normalized central sigma and backward slopes on the full family. Tolerance per number is half a last-place unit in the report plus half a last-place unit of the displayed output where applicable. Apply the strict 0.003% bound to endpoint and maximum sampled charge excursions relative to the perturbed initial value. Compare 69.584 to initial perturbed core charge.

Success requires an unmodified executable run, every table cell and TEST 2 figure compared, three spacings and radii, and a boundary control. Build/run errors, out-of-tolerance values, and original or historical edits are failures. Use successive differences as empirical error estimates, hold CFL fixed for refinement, separately halve it, and use a zero-amplitude control. Runs are deterministic.

## Reproduction

Run from the snapshot root. The compiler was Apple clang 21.0.0 (arm64) and Python was 3.9.6.

~~~sh
export TMPDIR="$PWD/sim/lab/b1"
c++ -std=c++17 -O3 sim/e7_radial.cpp -o sim/lab/b1/original
sim/lab/b1/original > data/lab/b1/original.txt
python3 sim/lab/b1/run.py
python3 sim/lab/b1/compare.py
rm sim/lab/b1/original
~~~

**NUMERICAL_OBSERVATION.** TEST 1 reproduced all 59 numeric table cells at the prespecified precision. The first row's dash is appropriate because it has no predecessor. The executable's first slope value is the initialized zero sentinel. All six $4\pi C/E$ and $I_{\nabla\sigma}/(2I_{\nabla f})$ values print as 1.000000. The extreme energy and charge ratios are 16.492 and 43.290, consistent with the reported $16.5\times$ and $43\times$. TEST 1B also reproduces the two quoted model ratios and the model's $\eta=0.0315$. See [cell-by-cell comparisons](../../../data/lab/b1/comparison.csv) and [unmodified output](../../../data/lab/b1/original.txt). These are fixed-solver reproduction checks. The empirical comparison for the historical bare-mass model is outside B1.

**DERIVATION.** The archived code estimates the table slopes as $(Q_i-Q_{i-1})/(\omega_i-\omega_{i-1})$ before selecting the displayed historical rows. For a smooth localized continuum stationary solution, integrating the $f$ equation against $f$ gives $I_Q=I_{\nabla f}+I_{\rm int}$. Stationarity of the fixed-frequency functional under spatial dilation in three dimensions gives $I_{\nabla f}+I_{\nabla\sigma}=3(I_Q-I_{\rm int})$. With $\sigma\to1$ and the decaying $f$, integrating the $\sigma$ equation and then testing it against $1-\sigma$ gives $4\pi C=2 I_{\rm int}+2I_{\nabla\sigma}=E$. These are analytic checks of the stationary solver under the premises in Phase A–B §3.3.

**NUMERICAL_OBSERVATION.** TEST 2 selects index 3 with $\tilde\omega=0.47403$, so the source comment estimating $\tilde\omega\sim0.65$ is stale. The printed period is 13.255, consistent with 13.26 at the joint rounding tolerance. The run applies +5.0% and reaches $t=160$, or 12.07 nominal periods. Initial perturbed core charge is 69.5861, which differs from 69.584 by 0.0021 against a rounding tolerance of 0.00055. At the final sample it is 69.5842 and agrees with 69.584 within rounding. Endpoint loss is 0.00273% from archived rounded output. The maximum absolute excursion on the nine historical samples is 0.00517%, with the $t=40$ and $60$ samples already over the strict bound. The denser copied run gives 0.005139% at $t=46.25$. The two estimates use different output precision.

**DERIVATION.** At the initial snapshot $\psi$ and $\psi_t$ are both multiplied by $1.05$, so $-2\operatorname{Im}(\psi^*\psi_t)$ and its integral at any fixed cutoff scale by $1.05^2$. The core charge need not be conserved even under exact radial evolution because the surface at $r=20$ can carry charge flux. In the infinite-domain continuum the exact stationary orbit has time-independent charge density and energy density.

**NUMERICAL_OBSERVATION.** The archived energy diagnostic falls from 46.7245 to 46.6582. The drop of 0.0663 is 0.14190% of the initial reported energy diagnostic (box sum plus analytic tail) and 2.1623% of the 3.0662 initial excess above the stationary energy. Thus the quoted 0.14% agrees at the total-energy denominator and fails at the excess-energy denominator. The boundary sensitivity below limits the interpretation of this number.

## Sensitivity controls

**MODEL_ASSUMPTION.** The generated copy uses the same stationary profile solver throughout. The original spacing, radius and CFL are used for the baseline. The reflective control holds the three transformed fields at their initial outer values. Diagnostic sampling is every 0.25 time units. For the zero-amplitude control the perturbation is set to zero while retaining the original integrator and boundary parameters.

**NUMERICAL_OBSERVATION.** All nine baseline charge and energy samples match the unmodified output at archive precision. The following are rounded from [summary.csv](../../../data/lab/b1/summary.csv), generated alongside [timeseries.csv](../../../data/lab/b1/timeseries.csv).

| Case | $dr$ | $r_{\max}$ | $dt/dr$ | Boundary | Endpoint $\Delta Q/Q_0$ (%) | Max $\lvert\Delta Q\rvert/Q_0$ (%) | $E_0-E_{160}$ | % total | % excess |
|---|---:|---:|---:|---|---:|---:|---:|---:|---:|
| Coarse | .100 | 80 | .25 | outgoing | −.002692 | .005170 | .0664432 | .142205 | 2.16772 |
| Baseline | .050 | 80 | .25 | outgoing | −.002679 | .005139 | .0663661 | .142037 | 2.16444 |
| Fine | .025 | 80 | .25 | outgoing | −.002674 | .005127 | .0663329 | .141965 | 2.16311 |
| Small | .050 | 40 | .25 | outgoing | −.002604 | .005139 | .0697545 | .149292 | 2.27560 |
| Large | .050 | 160 | .25 | outgoing | −.002674 | .005139 | .0476186 | .101913 | 1.55290 |
| Fixed | .050 | 80 | .25 | fixed | −.002643 | .005139 | .00000304 | .00000651 | .0000992 |
| Zero amplitude | .050 | 80 | .25 | outgoing | $+1.84\times10^{-8}$ | $1.33\times10^{-7}$ | $-1.77\times10^{-7}$ | $-4.06\times10^{-7}$ | — |
| Half step | .050 | 80 | .125 | outgoing | −.002676 | .005139 | .0674254 | .144304 | 2.19898 |

**DERIVATION.** For the outward-moving massless component in the far field, where the complex-field source is negligible, $W=r(\sigma-1)$ obeys $W_{tt}=W_{rr}$. A disturbance emitted near the center reaches the outer boundary on a timescale of order $r_{\max}$ in these units. Consequently comparing box losses at the same endpoint across radii compares different portions of the outgoing signal. The diagnostic also uses $2\pi C_{\rm est}(t)^2/r_{\max}$, the exterior gradient energy for a static $\sigma=1-C_{\rm est}/r$ profile, with $C_{\rm est}(t)=-W_{N-1}(t)$. During radiation, this prescription excludes energy in the exterior propagating wave. A fixed-radius flux integral with a controlled exterior would be a separate radiation measurement.

**NUMERICAL_OBSERVATION.** The two successive spacing refinements change endpoint charge by $1.29\times10^{-5}$ and $4.77\times10^{-6}$ percentage points, and maximum excursion by $3.09\times10^{-5}$ and $1.18\times10^{-5}$ percentage points. Energy loss changes by $7.71\times10^{-5}$ and $3.33\times10^{-5}$ energy units. The final differences estimate sensitivity over the last refinement only, with the profile interpolant and boundary algorithm retained. Halving $dt$ alone changes energy loss by $1.06\times10^{-3}$, showing that the fixed-CFL differences omit a larger isolated timestep effect in this diagnostic. Successive box doublings change energy loss by $3.39\times10^{-3}$ and $1.87\times10^{-2}$, with no shrinking difference. The fixed boundary almost eliminates the measured energy drop. Across perturbed controls, even the largest endpoint charge change is below 0.003% and all sampled maxima exceed 0.003%. In the zero-amplitude check, the initial diagnostic is lower than the stationary solver's energy by $4.58\times10^{-4}$ and changes by only $1.77\times10^{-7}$ by the endpoint. The finite-radius charge and diagnostic energy are repeatable for the specified setup, with different sensitivity to outer conditions.

## Literature

**DERIVATION.** At $\mu=0$, $m=1$ in Loiko, Perapechka and Shnir, set $X=\sigma$, $Y=\sqrt{2}f$ in their Eq. (8). This gives the two stationary equations of Phase A–B §3.3. Their Eqs. (6)–(7) then give twice the B1 energy and positive charge magnitudes, and Eq. (10) gives the same scalar tail coefficient. The descending sampled energy and charge across the B1 family agree qualitatively with their Fig. 2 (right). This compares stationary solutions and normalizations. B1's time-series conclusion uses its own initial perturbation and boundary. [V. Loiko, I. Perapechka and Ya. Shnir, “Q-balls without a potential,” Phys. Rev. D 98, 045018 (2018), arXiv:1805.11929, Eqs. (6)–(8), (10) and Fig. 2](https://arxiv.org/pdf/1805.11929).

### Model assumptions register — radial M-FLS

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | MODEL_ASSUMPTION. Continuous real massless scalar and complex scalar with a global $U(1)$ symmetry. Identifying fields with dynamical space is a candidate interpretation. | IMPOSED | Phase A–B §§1.2, 3.3 |
| Mathematical model | MODEL_ASSUMPTION. Coupled wave equations with interaction $\sigma^2|\psi|^2$ on flat spacetime. The stationary tests use $\psi=f(r)e^{-i\omega t}$. | IMPOSED | Phase A–B §3.3 |
| Discretization | MODEL_ASSUMPTION. Radial RK4 shooting and trapezoidal profile integrals. The dynamics apply centered spatial differences to $r\operatorname{Re}\psi$, $r\operatorname{Im}\psi$, and $r(\sigma-1)$ with Velocity Verlet in the interior. | COMPUTATIONAL | `sim/e7_radial.cpp` |
| Regulator / cutoff | MODEL_ASSUMPTION. Finite shooting domain with asymptotic normalization and analytic scalar tail. Finite evolution radius. The fixed core diagnostic cutoff is $r<20$. | COMPUTATIONAL | `sim/e7_radial.cpp`, `sim/lab/b1/run.py` |
| Boundary conditions | MODEL_ASSUMPTION. Regular origin and vacuum $(\sigma,\psi)\to(1,0)$ at infinity. First-order outgoing update or fixed boundary at the simulated outer radius. | IMPOSED + COMPUTATIONAL | Phase A–B §3.3, `sim/lab/b1/run.py` |
| Other numerical choices | MODEL_ASSUMPTION. Double precision, deterministic profile interpolation, CFL as tabulated, single uniform perturbation with a zero-amplitude control. No random seeds. | COMPUTATIONAL | `sim/lab/b1/run.py` |
| Excitation ladder X0–X5 | X0 imposed spherical reduction. X1 numerical radial branch reproduced. X2 independent unrestricted numerical validation untested. X3 direct finite-time evidence for one +5% amplitude perturbation. X4 symmetry-breaking perturbations untested. X5 formation untested. | IMPOSED + DERIVED + UNKNOWN / NOT ESTABLISHED | TEST 1, TEST 2 and controls |
| Geometric facets | MODEL_ASSUMPTION. Dimensionality 3+1, flat topology $\mathbb R^{1,3}$, local continuum neighbourhoods, spherical spatial coordinates, Minkowski metric and causal structure supplied. Grid adjacency is computational. Effective metric, operational distances, curvature and clock/proper-time behavior were outside these tests. | IMPOSED + COMPUTATIONAL + UNKNOWN / NOT ESTABLISHED | Phase A–B §3.3 and B1 protocol |
| Result type | NUMERICAL_OBSERVATION. Reproduction of stationary profiles within the ansatz and finite-time behavior under a symmetry-preserving perturbation. | DERIVED | Results above |
| Scope sentence (N3) | Results hold for the archived radial M-FLS solver, the listed stationary profiles, and the tested +5% perturbation and numerical regimes through $t=160$. The discrepancies concern this solver's reported diagnostics. | | Results above |

**OPEN_QUESTION.** The continuum outward radiated-energy fraction, long-time radial stability, stability against nonspherical perturbations, and independent convergence of the stationary shooting branch remain open in B1.

## Execution record

The first shell invocation returned zero after its protocol heredoc failed to write, because the subsequent build and run still proceeded. The comparison rules had been specified in that invocation. A direct file write persisted them before the successful rerun whose output is retained here. The first control harness attempt failed because the replacement for the timestep matched both TEST 0 and TEST 2. Scoping the replacements to TEST 2 fixed it. Command Line Tools launchers emitted cache-permission messages, and the successful builds and runs still returned zero. This sanitized snapshot has no Git metadata, so commit-based verification for a merge was unavailable. B1 verification here uses the archived source and the pinned reproduction commands above.
