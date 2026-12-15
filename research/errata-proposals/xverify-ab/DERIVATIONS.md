# Premises and independent calculations

**MODEL_ASSUMPTION.** Throughout, H denotes docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md. Use H:125–132 in dimensionless variables, regular radial data, harmonic $\psi=f e^{-i\omega t}$, real $f$, positive vacuum $v$, and no scalar self-potential. For whole-space identities take localized smooth stationary solutions with exponentially decaying $f,f'$ (polynomial factors allowed), $\sigma=v-C/r+o(1/r)$ and $r^2\sigma'\to C$. No claim about arbitrary dynamical configurations follows.

## D1 — B1-11 and the finite box (DERIVATION)

At initialization the interpolated amplitude and its phase velocity component both acquire the factor $a=1.05$ (sim/e7_radial.cpp:350–358). Thus $q=-2\operatorname{Im}(\bar\psi\psi_t)$ and any fixed weighted sum of it acquire $a^2=1.1025$ relative to the same unperturbed grid. The angular frequency itself stays fixed. With $\psi_{tt}=\Delta\psi-\sigma^2\psi$, real potential implies
$\partial_t q=-\nabla\cdot[2\operatorname{Im}(\bar\psi\nabla\psi)]$.
Consequently $\dot Q_R=-8\pi R^2\operatorname{Im}(\bar\psi\partial_r\psi)_R$. Radial symmetry permits this term. Neither total conservation nor the initial scaling fixes $Q_{20}(t)$.

At :385–400 the energy diagnostic adds $2\pi C_{\rm est}^2/R$, the integral of $(C_{\rm est}/r^2)^2/2$ outside the grid. This static continuation omits exterior wave kinetic energy. At fixed observation time varying $R$ also varies travel time. Changes in this diagnostic alone cannot separate escaping flux, reflected waves and discretization error.

## D2 — C1A-06 and C1A-15 (DERIVATION)

Write $A=\int|\nabla f|^2$, $B=\int|\nabla\sigma|^2/2$, $U=\int\sigma^2 f^2$, $T=\omega^2\int f^2$ on a ball. Multiplication by $f$ and $\sigma$ and integration by parts give
$$ A+U-T=4\pi R^2ff',\qquad 2B+2U=4\pi R^2\sigma\sigma'.$$
Integrating the scalar equation alone gives $4\pi R^2\sigma'=\int 2\sigma f^2$. Multiply the radial equations by $2r f'$ and $r\sigma'$ respectively, add and integrate with $4\pi r^2dr$. The potential derivative is $r[(\sigma^2-\omega^2)f^2]'$, giving
$$ A+B+3(U-T)=4\pi R^3[(\sigma^2-\omega^2)f^2-f'^2-\sigma'^2/2]_R.$$
In the stated limit $T=A+U$, $B=2A$, hence $E=T+A+B+U=4A+2U=4\pi v C$. In the code (:246–311,444–452), flux at the stopping point and an analytic scalar tail approximate this limit. Shooting, surface and quadrature errors must collectively fit the rounding window to guarantee six decimals. The identity tests consistency. Even off shell, at fixed profiles one can tune $\omega^2=(4\pi C-A-B-U)/\int f^2$ when positive at $v=1$, enforcing the ratio without imposing the differential equations (C1a source :568–579).

By H:125, $E_{\rm SI}=K_\sigma E/k_0$ and $C=k_0 C_\sigma$, so $E_{\rm SI}=4\pi K_\sigma v C_\sigma$. From a unit-vacuum solution take $(f_v,\sigma_v)=v(f,\sigma)(vr)$ and $\omega_v=v\omega$. Substitution supplies three powers of $v$ on each side of both ODEs. The volume factor $v^{-3}$ leaves $Q=2\omega\int f^2$ invariant and energy proportional to $v$. Along this fixed-charge family at fixed couplings, $v(\partial_v E_{\rm SI})_Q=E_{\rm SI}$. Thus H:55 is valid in its stated normalization $v=\sigma_0=1$. Distinguish the vacuum from the central value $\sigma(0)$.

## D3 — C1A-08 (DERIVATION)

Set $v=1$, $a=\alpha_b$, $b=1-a>0$. The deformed equations are
$\Delta f=(b\sigma^2+a-\omega^2)f$ and $\Delta\sigma=2b f^2\sigma$.
Given a hatted undeformed solution, use
$$ (f,\sigma)(r)=(\hat f,\hat\sigma)(\sqrt b\,r),\qquad \omega^2=a+b\hat\omega^2.$$
Both Laplacians acquire $b$, giving exactly the required equations for real $\omega$. The vacuum stays fixed. Thus $C=\hat C/\sqrt b$, $I=\int f^2=b^{-3/2}\hat I$, gradients and the **weighted** interaction $b\int\sigma^2f^2$ scale by $b^{-1/2}$. The time term becomes $b^{-1/2}\hat T+aI$ and the bare potential contributes another $aI$. By D2,
$$ \frac{4\pi C}{E}=\frac{\hat E/\sqrt b}{\hat E/\sqrt b+2a b^{-3/2}\hat I}
=\left(1+\frac{2a\hat I}{(1-a)\hat E}\right)^{-1}.$$
The common integral scaling in sim/e7_radial.cpp:460–464 misses the volume change. Its ratio agrees through first order, $1-2a\hat I/\hat E+O(a^2)$, with a family-dependent coefficient. The actual loop :467–483 uses the undeformed family. The frequency label for comparisons must be $\hat\omega$, distinct from the physical deformed frequency.

## D4 — C1A-11 (DERIVATION)

For $v=1$, $0<\omega<1$, let $u=rf$, $\kappa=\sqrt{1-\omega^2}$. With the exterior field in H:139,
$u''/u=\kappa^2-2C/r+C^2/r^2$ up to exponentially small terms. A decaying expansion $u=e^{-\kappa r}r^p(1+O(r^{-1}))$ with termwise derivatives has $u''/u=\kappa^2-2\kappa p/r+O(r^{-2})$. Therefore $p=C/\kappa$, and the exponent for $f$ is $p-1$. The historical prefactor is recovered for $C=0$. This leading balance leaves exponential localization intact. For the scalar remainder, allow powers multiplying $e^{-2\kappa r}$ since the source contains $f^2$.

## D5 — E-01, E-05, E-06 (DERIVATION unless labelled)

For free final fields with vacuum mass one, $E_\psi\ge\int(|\psi_t|^2+|\psi|^2)\ge2\int|\psi_t||\psi|\ge |Q|$. Given conservation, nonnegative scalar energy and asymptotically vanishing interaction corrections, $E<|Q|$ excludes complete dispersal into those fields. Partial loss and other bound configurations remain possible. A branch slope tests only a derivative along a curve. For example, adding a transverse quadratic term of either sign to a constrained functional leaves its values and first derivatives on that curve unchanged. A stability inference needs control of transverse variations, including the phase-space Hessian index, symmetry directions and evolution estimates. H:211 and B2:366–376 supply no such verification for this massless coupled system. This is a gap in those premises, not a proof that any particular spectral hypothesis fails.

**CONDITIONAL_CONSTRUCTION.** Put $\epsilon^2=1-\omega^2$, $\rho=\epsilon r$, $f=\epsilon^2u$, $\sigma=1-\epsilon^2s$. Direct substitution gives
$$\Delta_\rho u=(1-2s+\epsilon^2s^2)u,\qquad
\Delta_\rho s=-2u^2(1-\epsilon^2s).$$
Dropping the displayed corrections yields the formal stationary Schrödinger–Newton equations. Assume convergence strong enough for the following integrals and a nonzero decaying limiting profile. Write $N=\int u^2$, $L=\int|\nabla u|^2$, $V=\int su^2$. Pairing with $u$ gives $L+N=2V$. The potential scales as $\lambda^2s(\rho/\lambda)$ under $u(\rho/\lambda)$ by the Poisson equation. Stationarity of $(L+N-V)/2$ (variation of $V$ gives $4su$ by symmetry of the inverse Laplacian) yields $L+3N=5V$, hence $L=N/3$. By D2, $E=\omega Q+2A$, so $E/Q=1-\epsilon^2/6+o(\epsilon^2)$ and $Q=2N\epsilon+o(\epsilon)$. Only with differentiable asymptotics and derivative remainder $o(1)$ in the latter does $dQ/d\omega\sim-2N\omega/\epsilon$ follow. Sample signs alone do not control gaps. Interval extensions would need additional error and regularity bounds.

**ESTABLISHED.** Jürg Fröhlich and Enno Lenzmann, [Mean-Field Limit of Quantum Bose Gases and Nonlinear Hartree Equation](https://arxiv.org/pdf/math-ph/0409019), arXiv:math-ph/0409019 (2004), Eq. (2.16), Eqs. (4.17)–(4.20), Theorem 3 under Theorem 2 hypotheses, give orbital stability of the Hartree ground-state set in the energy space for the stated masses. The comparison is to the attractive Coulomb Hartree problem after eliminating $s$ with decaying boundary conditions.

**ESTABLISHED (R7, same source, PDF pp. 8 and 17).** Equation (2.16) specifies attractive Coulomb evolution. For $N>N_*$ under Theorem 2's hypotheses, Theorem 3 controls distance to the entire set of fixed-mass energy minimizers. In the confining case it additionally requires Theorem 1(b). Equations (4.17)–(4.20) define the set and distance and require that sufficiently small initial distance keeps the solution within any prescribed positive tolerance for all forward times. The phase and translation representation in (4.19) assumes uniqueness modulo those symmetries.

**OPEN_QUESTION.** Whether the M-FLS dynamics inherit such stability would require a dynamical comparison controlling perturbations for all relevant times or an independent stability argument. A stationary leading-order equation supplies neither.
