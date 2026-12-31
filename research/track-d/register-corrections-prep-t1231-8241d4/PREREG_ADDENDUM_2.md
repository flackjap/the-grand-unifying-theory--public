# PREREG addendum 2 — t1231-8241d4 (sealed BEFORE the C1A-08 derivation script was first run; disclosed)

**Timing.** Written after the parser runs (addendum 1) and before `c1a08_scaling.py` existed or was run.

**Reason.** PREREG §4 named sympy as the symbolic tool. In this environment neither `sympy` nor `numpy` is installed
(`python3 -c "import sympy"` → `ModuleNotFoundError`; same for numpy), and installing packages is outside the permitted
network. This is an operational limitation, not a finding.

**Substitute method (fixed now).**
1. *Exact map check.* The deformed radial equations $f''+\tfrac2rf'=((1-\alpha_b)\sigma^2+\alpha_b-\omega^2)f$,
   $\sigma''+\tfrac2r\sigma'=2(1-\alpha_b)f^2\sigma$, with $f(r)=\hat f(sr)$, $\sigma(r)=\hat\sigma(sr)$, $s^2=1-\alpha_b$,
   $\omega^2=\alpha_b+s^2\hat\omega^2$, and the $\alpha_b=0$ equations used to eliminate $\hat f''$, $\hat\sigma''$, are
   evaluated in exact rational arithmetic (`fractions.Fraction`) at 200 pseudo-random rational points of
   $(s,u,\hat f,\hat f',\hat\sigma,\hat\sigma',\hat\omega)$; the residual must be exactly 0 at every point
   (polynomial identity testing).
2. *Exponent algebra.* Each integral's $s$-exponent is computed exactly (Fraction) as volume $-3$ + 2 per gradient factor +
   2 per explicit $(1-\alpha_b)$ coupling factor, and converted to the exponent of $(1-\alpha_b)$ (divide by 2).
3. *Quadrature check.* Pure-Python composite Simpson quadrature of each integral for a smooth test profile pair at
   $\alpha_b\in\{0.01,0.3\}$; the measured exponent $\ln(I/\hat I)/\ln(1-\alpha_b)$ must match item 2 to $<10^{-6}$.
4. *Committed-data spot check* as in PREREG §4 (radial_family.csv `I_over_E` at $\hat\omega=0.6$ and
   alpha_b_direct.csv `corrected`/`historical`/`direct`).
The verdict rule (CONFIRMED / REFUTED / PARTIAL) is unchanged.
