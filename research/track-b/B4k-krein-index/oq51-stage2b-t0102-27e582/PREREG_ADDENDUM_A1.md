# PREREG addendum A1 — stage 2b (t0102-27e582), dated 2027-01-02T09:08Z

Written **after** the first full run of `run_all.sh` (09:07Z). It is a separate file so that the sealed `PREREG.md` and its hash in `PREREG.sha256.txt` stay verifiable byte for byte.

1. **No preregistered item is changed.**
   - The parameters, margins, controls, tolerances, verdict categories and stop rule of `PREREG.md` are untouched.
   - The verdict is computed exactly as preregistered.
   - The first run gave UNCERTIFIED. Control C(i) failed its bracket-containment clause at $h_{\rm ode}=0.02$. That verdict stands. The C(i) rule is **not** relaxed.
2. **One post-hoc, nonbinding diagnostic is added.**
   - It is the HS norm of the compression, $\|P_\perp T_0P_\perp\|_{HS}^2=\|T_0\|_{HS}^2-2\|T_0\varphi\|^2+\langle T_0\varphi,\varphi\rangle^2$, with $\varphi=\rho_f/\|\rho_f\|$.
   - It is computed by trapezoid quadrature ($h\in\{0.02,0.01\}$, on $[0,30]$) on both backgrounds, by `posthoc_compressed_hs.py`, with output in `posthoc_compressed_hs.txt`.
   - The first run's nonbinding power-iteration estimates motivated it.
   - It is exploratory. It is not an upper bound, because quadrature is applied to a subtracted term.
   - No verdict depends on it. It only informs the design of a possible later stage, which would need its own preregistration.
