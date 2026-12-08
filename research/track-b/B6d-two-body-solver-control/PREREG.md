# B6d stage 1 — Pre-registration: σ-SOR iteration-cap control on G_ref (B6c OQ1)

**Status:** frozen at the UTC timestamp and SHA-256 recorded in [`PREREG.sha256.txt`](PREREG.sha256.txt). It was written before **any** run of the b6d binary, including the cap-5000 re-guard. Nothing in this file may be changed after freezing. If a fact turns out to differ from what is assumed here, the deviation is reported in `REPORT.md` as a deviation; this file is not edited. The end-of-run verification re-hashes this file.
**Author:** claude (research-author role). **Task:** `.lab/TASK.json` (track B, B6d stage 1).
**Baseline (byte-identical, not modified):** `sim/lab/b6c/e7_two_body_param.cpp` (SHA-256 `cc94f457…a868`), `data/lab/b6c/configs.csv`, `data/lab/b6c/raw/G_ref.txt`.

---

## 1. Question

On the B6c reference grid G_ref ($h=0.25$, $L_\rho=64$, $L_z=80$), how much do the following quantities change when the σ-SOR is run past its 5000-iteration cap toward its tolerance?

- $X_1=F_{\rm corr}/F_N$
- $X_2=F_{\rm raw}/F_{\rm mono,trunc}$
- $X_3=D_1/F_{\rm corr}$ (tail-free energy derivative)
- $E^Q_{\rm int}$

These are evaluated at $R_0=30$ and $R_0=36$. Does any B6c test outcome at G_ref change as a result?

**Scope (N3).** This is a statement about one solver setting (the SOR cap) for the in-phase S1+S1 constrained adiabatic-superposition configuration of the M-FLS model, on G_ref only, at $R_0\in\{30,36\}$. Physics, ansatz, boundary conditions, estimators and grid are unchanged from B6c. Nothing here bears on the foundational Dynamic-Space Hypothesis, on gravity, or on other model classes.

## 2. Definitions (unchanged from B6c PLAN §2, restated)

These definitions are taken from `research/track-b/B6c-two-body-force-convergence/PLAN.md` §2 and `sim/lab/b6c/analyze.py`.

- $E_1,Q_1$: single soliton at $z=0$ on G_ref, solved **at the same cap** as the pair solves it is combined with.
- $F_N(R_0)=-E_1^2/(4\pi R_0^2)$.
- $F_{\rm corr}$: printed `F_ext`. $F_{\rm raw}$: on-grid midplane integral.
- $F_{\rm mono,trunc}=\texttt{tail}(R_0,0)-\texttt{tail}(R_0,L_r)$, with $C=$ S1 `C_1d` at full precision.
- $E^Q_{\rm int}(R)=[E_{\rm tot}-2E_1]-\omega_{\rm ad}(R)[Q_{\rm tot}-2Q_1]$, with $\omega_{\rm ad}=(1-C/R)\,\omega$.
- $D_1(R_0)=-[E^Q_{\rm int}(R_0+1)-E^Q_{\rm int}(R_0-1)]/2$.

Every quantity "at cap $c$" uses the single-soliton and pair solves stopped at cap $c$, i.e. after $c$ SOR iterations, or earlier if the tolerance is reached.

**Differences** in percentage points (pp): $\Delta_k(c)=100\,[X_k(c)-X_k({\rm ref})]$ for $k=1,2,3$. For $E^Q_{\rm int}$, the relative change $100\,[E^Q_{\rm int}(c)/E^Q_{\rm int}({\rm ref})-1]$ in % is reported, but it does not enter the verdict.

**B6c test outcomes at G_ref.** Only the G_ref-evaluable parts of B6c PLAN §5 are evaluated, at each cap:

| Test | Condition |
|---|---|
| (a1) | $F_{\rm corr}<0$ and $D_1<0$ |
| (a3) | $\lvert X_1-1\rvert\le2\%$ |
| (b) | $\lvert X_2-1\rvert\le2\%$ |
| (c) | $\lvert X_3-1\rvert\le T(R_0)$, with $T(R_0)=2\%$. B6c `verdict.csv` gives $T=2\%$ at $R_0=30,36$. $T$ is not recomputed, because the $h$-spread needs other grids |

(a2) and the $h$-Richardson part of (a3) need other grids, so they are **not evaluated** here and are reported as such.

A test **flips** if its outcome at cap 5000 differs from its outcome at the reference.

## 3. Verdict categories (per $R_0$ and overall)

The B6c baseline is cap 5000; the reference solve is defined in §4. These categories are the task's, made no looser.

- **CAP-NEGLIGIBLE:** every $\lvert\Delta_k(5000)\rvert\le0.1$ pp ($k=1,2,3$), no G_ref test flips, **and** the discriminating control (§6) is discriminating.
- **CAP-MATERIAL:** any $\lvert\Delta_k(5000)\rvert\ge0.5$ pp, or any G_ref test outcome flips.
- **CAP-SMALL:** every other case. This includes the case where the CAP-NEGLIGIBLE thresholds hold but the control is non-discriminating; that downgrade is stated explicitly.
- **REFERENCE-UNCONVERGED:** at least one reference solve entering that $R_0$ (single0, $R_0-1$, $R_0$, $R_0+1$) does not reach max-update $<10^{-11}$ within its cap, **and** the geometric-contraction estimate does not bound the remaining change below 0.1 pp. The estimate is:
  - Let $\rho$ be the largest contraction estimate `rho1` (§7) at the reference checkpoint among the unconverged reference solves.
  - Let $n_{\rm ref}$ be their iteration count, and $q=\rho^{\,n_{\rm ref}-20000}$.
  - For each $k$, the remaining change is $r_k=\lvert\Delta_k(20000)\rvert\cdot q/(1-q)$ pp. This is the geometric tail, assuming $X_k(n)=X_\infty+A\rho^n$.
  - REFERENCE-UNCONVERGED holds if $\max_k r_k\ge0.1$ pp, or if $\rho\ge1$ or $\rho$ is undefined.

**Precedence (exactly one label per $R_0$):**
1. If CAP-MATERIAL and REFERENCE-UNCONVERGED both hold, the label is **"CAP-MATERIAL (REFERENCE-UNCONVERGED)"**. The unconverged reference is never hidden.
2. Otherwise CAP-MATERIAL.
3. Otherwise REFERENCE-UNCONVERGED.
4. Otherwise CAP-NEGLIGIBLE or CAP-SMALL as above.

**Override labels:**
- If the re-guard (§5) fails, every verdict is **UNCERTIFIED**. The would-be label is shown, but is not used.
- If a reference solve is missing because of a timeout, crash or kill, that $R_0$ is **NOT-DETERMINED (operational failure)**. This is an operational failure, not evidence for or against anything.

**Overall verdict:** the most severe $R_0$ label in the order
UNCERTIFIED > NOT-DETERMINED > CAP-MATERIAL (REFERENCE-UNCONVERGED) > CAP-MATERIAL > REFERENCE-UNCONVERGED > CAP-SMALL > CAP-NEGLIGIBLE.
If $R_0=36$ was dropped by the pilot gate, the overall verdict covers $R_0=30$ only and says so.

**Implications for B6c claims** (stated in the report; the register is not edited):
- CAP-NEGLIGIBLE → B6C-05 is quantified as immaterial on G_ref. B6C-07's hypothesis is not supported as the explanation at G_ref, although the other grids are untested. B6C-12 is kept on this point.
- CAP-SMALL → qualify: the B6C-12 basis carries a stated solver uncertainty of $\max\lvert\Delta\rvert$.
- CAP-MATERIAL → B6C-12 must be qualified or withdrawn pending stage 2.
- REFERENCE-UNCONVERGED → not addressed: no conclusion.

## 4. Cap ladder, pilot gate and runtime budget

**Ladder.** The caps are 500 (control), 5000 (B6c baseline), 20000 and the reference $N_{\rm ref}$. All use tolerance $10^{-11}$ on the SOR max-update, with the B6c exit condition (max-update $<10^{-11}$ and iteration $>21$).

**Design.** The SOR is deterministic and the b6d hook is read-only on σ. So each configuration is solved **once**, to $N_{\rm ref}$ or to tolerance, whichever comes first. All observables are evaluated at checkpoint iterations 500, 5000, 20000 and at the end. The state at checkpoint $n$ is, by construction, the final state of a separate run with `max_iter = n`. This equivalence is **verified**, not assumed:
- (i) The ladder's 5000-checkpoint rows must equal the separate cap-5000 re-guard runs in every printed field except wall time.
- (ii) The ladder's $R=30$ rows at 500, 5000 and 20000 must equal the separate pilot run (cap 20000) in every printed field except wall time.

If either check fails, this is reported, and the ladder values at the affected caps are flagged as not equivalent to separate runs.

**Configurations.** The ladder solves single0, then pairs at $R\in\{29,30,31\}$ ($R_0=30$) and $R\in\{35,36,37\}$ ($R_0=36$). That is 7 solves. $R_0\pm2$ ($D_2$, $D_{\rm Rich}$) are **not** run at new caps.

**Pilot (before the ladder).** One pair solve at $R=30$ with `max_iter = 20000` and checkpoints 500, 5000, 20000. Its wall time $t_p$ gives $\tau=t_p/20000$ s per iteration, which conservatively includes start-up and checkpoint evaluation.

**GO/NO-GO rule** (applied mechanically by `run_b6d.py pilot`):
- Constants: $W=4$ workers; contention factor $\kappa=1.5$; projected-makespan budget $B=1200$ s; $J$ = number of ladder solves; rounds $=\lceil J/W\rceil$.
- $N_{\rm ref}=\min\big(10^6,\ \lfloor B/(\text{rounds}\cdot\kappa\cdot\tau)/10^4\rfloor\cdot10^4\big)$.
- With $J=7$: **GO** if $N_{\rm ref}\ge60000$.
- Otherwise **drop $R_0=36$** ($J=4$, one round), recompute, and **GO-DROP-R0-36** if $N_{\rm ref}\ge60000$.
- Otherwise **NO-GO**: no ladder is run, and the task is reported as failed (operational).
- The decision and $N_{\rm ref}$ are recorded in `data/lab/b6d/timing.csv` (rows `pilot_gate`). No other choice of $N_{\rm ref}$ is allowed.

**Runtime limits.** The whole ladder is **one** command:

`python3 -I sim/lab/b6d/run_b6d.py ladder --nref N_ref [--r0 30]`

- It runs at most 4 concurrent worker processes.
- It has an internal hard wall cap of 1440 s (< 25 min). At the cap, all running solves are killed and recorded as killed.
- It is launched once, as a single tool invocation: in the foreground if the projected makespan is below about 540 s, otherwise as one background command whose completion notification is awaited without polling. No other simulation job runs concurrently.

Checkpoint rows printed before a kill are kept, but a missing reference row makes that $R_0$ NOT-DETERMINED.

The re-guard (11 solves at cap 5000) and the pilot are separate, earlier commands. Their wall times are recorded too.

## 5. Re-guard (before any new-cap result is used)

The b6d binary, built with `g++ -O3 -std=c++17` (the same toolchain as B6c), is run with `max_iter = 5000` and a single checkpoint at 5000 for single0 and pairs $R\in\{28,29,30,31,32,34,35,36,37,38\}$ on G_ref. These are all stencil $R$ of B6c for $R_0=30,36$.

**PASS** requires both of the following for every configuration:
- (i) Every field of the B6c raw `ROW` payload in `data/lab/b6c/raw/G_ref.txt`, except `wall_s`, is string-identical to the b6d output. These fields are kind … `solver_iters`, `solver_res` and `solver_conv`, 30 fields at `%.15e` precision.
- (ii) For pairs, every derived `configs.csv` column recomputed with the B6c formulas is string-identical to `data/lab/b6c/configs.csv` (`%.12g`). The columns are E_tot, Q_tot, E1, Q1, the energy components, C_tot, dQ, w_ad, E_int_Q, E_int_raw, F_raw, F_tail, F_corr, F_mono_trunc, F_N, Nr, Nz, Lr, solver_iters, solver_res and solver_conv.

Any mismatch means **FAIL**. Then every verdict is UNCERTIFIED, and the report says so.

## 6. Discriminating control (verdict rule)

The control is evaluated at $R_0=30$, using the cap-500 checkpoint of the same four solves (single0, 29, 30, 31). It is **discriminating** iff both of the following hold:
- (R) The true residual `res_max` (§7) at cap 500 is strictly larger than at cap 5000, **for each of the four solves**.
- (Q) For $X_1$ or $X_3$: $\lvert\Delta_k(500)\rvert\ge5\,\lvert\Delta_k(5000)\rvert$, **or** $\lvert\Delta_k(500)\rvert\ge0.1$ pp.

If the control is not discriminating, neither $R_0$ nor the overall verdict can be CAP-NEGLIGIBLE. This is reported explicitly.

## 7. Per-solve diagnostics (recorded at every checkpoint)

Each checkpoint records:
- the iteration count $n$;
- the SOR max-update $u_n$ (B6c `solver_res`);
- the converged flag;
- two contraction estimates, $\rho_1=(u_n/u_{n-M})^{1/M}$ and $\rho_2=(u_{n-M}/u_{n-2M})^{1/M}$, with $M=\min(1000,\lfloor n/4\rfloor)$;
- the true discrete σ-equation residual at the SOR-updated nodes ($0\le i\le N_r-2$, $1\le j\le N_z-2$):
  $$r_{ij}=\frac{c^+_i\sigma_{i+1,j}+c^-_i\sigma_{i-1,j}+\sigma_{i,j+1}+\sigma_{i,j-1}-d_{ij}\sigma_{ij}}{h^2},\qquad d_{ij}=c^+_i+c^-_i+2+2h^2\lvert\psi\rvert^2_{ij}$$
  ($m_\sigma=0$). From it: `res_max` $=\max\lvert r\rvert$, `res_l2` $=\big(\sum r^2\,2\pi\rho_i h^2\big)^{1/2}$ and `res_jac_max` $=\max\lvert h^2 r/d\rvert$;
- a σ-tail estimate $\omega_{\rm SOR}\,u_n\,\rho_1/(1-\rho_1)$;
- the cumulative wall time.

The report tabulates these against the cap.

## 8. What is not done here

- The other grids (G_h16 and the rest), the two-centre exterior boundary condition (B6c OQ2) and box extrapolation (OQ4) are not run. They appear in the report only as a stage-2 proposal, with runtimes projected from the measured pilot.
- The claims register, B6c files and frozen files are not edited.
- $D_2$ and $D_{\rm Rich}$ at new caps are not computed.

## 9. Outputs

- `data/lab/b6d/ladder.csv` (one row per solve and checkpoint, all phases)
- `reguard.csv`, `verdict.csv`, `timing.csv`, `SHA256SUMS.txt`
- `sim/lab/b6d/{e7_two_body_b6d.cpp, run_b6d.py, DIFF_NOTE.md}`
- `REPORT.md`

Raw stdout logs stay in `$LAB_SCRATCH/b6d/raw` and are not committed.
