# C1A-08 bare-mass scaling: independent derivation (task t1231-8241d4)

**Verdict: CONFIRMED.** The claim in t1229-41a940 (`claim_verdicts.csv` C1A-08) and the backlog statement (item 2) both hold.
The raw interaction integral scales as $(1-\alpha_b)^{-3/2}$. Only the integral multiplied by its coupling factor $(1-\alpha_b)$
scales as $(1-\alpha_b)^{-1/2}$. The formula for $M_g/M_i$ is unaffected. The current register cell (`CLAIMS_REGISTER.md:511`)
says "the gradient and interaction integrals by $(1-\alpha_b)^{-1/2}$". That is correct only if "interaction integral" means
the coupled term $(1-\alpha_b)I_{\rm int}$. `AUDIT.md:81` defines $I_{\rm int}$ without the coupling factor, so the cell's wording
is inaccurate for the integral the audit defines. Kind: **DERIVATION**, scope (N3): the spherical M-FLS branch with this
bare-mass deformation only.

## Premises (taken from the record; no new assumption)

- P1 (`research/track-c/C1-virial-identity/AUDIT.md:60–82`, IMPOSED model): $\mathcal L=-\tfrac12(\partial\sigma)^2-|\partial\psi|^2-U$, stationary $\psi=e^{-i\omega t}f$, $f$ real, $\sigma_\infty=1$. Integrals: $I_{f^2}=\int f^2$, $I_{\nabla f}=\int|\nabla f|^2$, $I_{\nabla\sigma}=\tfrac12\int|\nabla\sigma|^2$, $I_{\rm int}=\int\sigma^2f^2$. Energy $E=\omega^2I_{f^2}+I_{\nabla f}+I_{\nabla\sigma}+\int U$.
- P2 (`AUDIT.md:386`, `sim/e7_radial.cpp:457`, MODEL_ASSUMPTION): $U=[(1-\alpha_b)\sigma^2+\alpha_b]f^2$, $0\le\alpha_b<1$. So $\int U=(1-\alpha_b)I_{\rm int}+\alpha_bI_{f^2}$, and the radial equations are $\Delta f=((1-\alpha_b)\sigma^2+\alpha_b-\omega^2)f$ and $\Delta\sigma=2(1-\alpha_b)f^2\sigma$.
- P3 (`AUDIT.md` §2, DERIVATION in the record): on the $\alpha_b=0$ branch, $\hat E=4\pi\hat C$ at $\sigma_\infty=1$, and Gauss gives $4\pi C=\int 2(1-\alpha_b)f^2\sigma$.

## Derivation

Let $s=\sqrt{1-\alpha_b}$ and let $(\hat f,\hat\sigma)$ solve the $\alpha_b=0$ equations at $\hat\omega$.

1. *Exact map.* Put $f(r)=\hat f(sr)$, $\sigma(r)=\hat\sigma(sr)$ and $\omega^2=\alpha_b+s^2\hat\omega^2$. Then $\Delta f=s^2(\hat\sigma^2-\hat\omega^2)\hat f=(s^2\sigma^2+\alpha_b-\omega^2)f$, which is P2's $f$ equation. Likewise $\Delta\sigma=s^2\cdot2\hat f^2\hat\sigma=2(1-\alpha_b)f^2\sigma$. The map also preserves $\sigma_\infty=1$, and $\sigma=1-C/r$ gives $C=\hat C/s$. The amplitude-only map of the code comment (`e7_radial.cpp:457–458`) has no length rescaling and does not satisfy P2. This is the control in `c1a08_check.txt`.
2. *Integrals.* $\int g(sx)\,d^3x=s^{-3}\int\hat g$, and each gradient contributes a factor $s^2$. The exponents of $(1-\alpha_b)$ are therefore:

| Quantity | $s$-power | exponent of $(1-\alpha_b)$ | Backlog / t1229-41a940 claim |
|---|---|---|---|
| $I_{f^2}=\int f^2$ | $s^{-3}$ | $-3/2$ | $-3/2$ ✓ |
| $I_{\nabla f}$, $I_{\nabla\sigma}$ (gradient integrals) | $s^{-1}$ | $-1/2$ | $-1/2$ ✓ |
| raw $I_{\rm int}=\int\sigma^2f^2$ (also $J_1=\int\sigma f^2$) | $s^{-3}$ | $-3/2$ | $-3/2$ ✓ (the cell's "$-1/2$" does not hold for this integral) |
| coupled $(1-\alpha_b)I_{\rm int}$ (also $4\pi C=2(1-\alpha_b)J_1$) | $s^{2}\cdot s^{-3}$ | $-1/2$ | $-1/2$ ✓ |

3. *Energy and ratio.* $E=(\alpha_b+s^2\hat\omega^2)\hat I_{f^2}s^{-3}+(\hat I_{\nabla f}+\hat I_{\nabla\sigma}+\hat I_{\rm int})s^{-1}+\alpha_b\hat I_{f^2}s^{-3}=\hat E/s+2\alpha_b\hat I_{f^2}/s^3$. With $4\pi C=4\pi\hat C/s=\hat E/s$ (P3):
$$\frac{M_g}{M_i}=\frac{4\pi C}{E}=\frac{1}{1+2\alpha_b\hat I_{f^2}/\big((1-\alpha_b)\hat E\big)} ,$$
which is the formula of the register cell and of `AUDIT.md:425`. The historical $1/(1+2\alpha_b\hat I_{f^2}/\hat E)$ lacks the factor $1/(1-\alpha_b)$.

## Checks (NUMERICAL_OBSERVATION; `sh sim/lab/register_corrections_prep-t1231-8241d4/run_all.sh` → `data/lab/register_corrections_prep-t1231-8241d4/c1a08_check.txt`, or `python3 -I sim/lab/register_corrections_prep-t1231-8241d4/c1a08_scaling.py --root .`)

sympy and numpy are not installed here (PREREG_ADDENDUM_2), so the checks use exact rational arithmetic and pure-Python quadrature.

- The exact map gives residual 0 at 200 random exact rational points, for both equations. The amplitude-only control gives a nonzero residual ($-0.0253$).
- $E=\hat E/s+2\alpha_b\hat I_{f^2}/s^3$ and the ratio formula hold exactly at 50 random rational points.
- Quadrature on a smooth test profile pair, for $\alpha_b=0.01$ and $0.3$: measured exponents $-1.500000000$ and $-0.500000000$, as in the table, for all seven quantities. The exponent table in the script is the same bookkeeping as step 2, so on its own it is not independent. The map residual and the quadrature are the independent checks.
- **Committed C1a data** (`data/lab/c1a_b1_xverify-t1229-41a940/`). The script recomputes `corrected` and `historical` in `alpha_b_direct.csv` from `radial_family.csv` `I_over_E` at $\hat\omega=0.6$ and $\alpha_b=0.01$. Both agree to all printed digits (e.g. $h=0.025$, $R=80$: corrected 0.97936161751, historical 0.97956378363). The $\alpha_b$ inferred from the two columns is $0.0100000000$, which is $1-x_{\rm hist}/x_{\rm corr}$ and tests the factor $(1-\alpha_b)$ directly. The direct solve's distance to the corrected formula falls with order 2.002 and then 2.001 as $h$ is halved, and the extrapolated distance is $8.2\times10^{-10}$. The distance to the historical formula stays at $-2.02\times10^{-4}$.

## What this does not establish

The check covers only the stated functional and this deformation. It says nothing about other deformations, other model classes or the foundational hypothesis. It does not review either recorded C1A-08 wording for style. Two different recorded wordings exist (REPORT.md §2). Both are consistent with this derivation, and the choice between them is left to the reviewed application step. No wording has been typed by this task.
