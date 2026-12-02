# B6c — Two-body scalar force in the M-FLS model: grid/box convergence and force vs. energy-derivative consistency

**Date:** 2026-11-30 · **Role:** research author (claude) · **Task:** `.lab/TASK.json` (track B, B6c) · **Pre-registration:** [`PLAN.md`](PLAN.md), frozen 12:56:52Z, with dated amendments A1–A4 · **Code diff:** [`DIFF_vs_original.md`](DIFF_vs_original.md)

> **Scope of this whole report (N3).** Every statement below is about the M-FLS construction as implemented in `sim/e7_two_body.cpp` (SHA-256 `c4cf1997…b5e`). That means: the soliton S1 ($\omega=0.66397$, $E_{1d}=25.3593$, $C_{1d}=2.01803$); the axisymmetric cylindrical finite-difference grid; Robin/monopole exterior boundary conditions for σ; and a fixed adiabatic ψ superposition with only σ relaxed. All runs use in-phase ($\Delta\theta=0$) equal solitons at $R\in[18,38]$. Nothing here is a statement about the foundational Dynamic-Space Hypothesis, about gravity, or about other model classes. No novelty is claimed.

Labels used: **[EST]** ESTABLISHED, **[MA]** MODEL_ASSUMPTION, **[DER]** DERIVATION, **[CC]** CONDITIONAL_CONSTRUCTION, **[NUM]** NUMERICAL_OBSERVATION, **[HYP]** HYPOTHESIS, **[OQ]** OPEN_QUESTION. Commands are referenced by ID (§10).

---

## 0. Short answer

| Test (pre-registered, PLAN §5) | Verdict | Size of discrepancy (scored grids $L_\rho\ge52$, $R_0=24$–36) | Likely source |
|---|---|---|---|
| (a) grid/box independence, $F_{\rm corr}/F_N$ within 2% | **PASS** | $F_{\rm corr}/F_N\in[0.9998,\,1.0199]$; spread across grids ≤ 1.64%; $h$-Richardson 1.0072 / 1.0029 / 1.0088 | — (largest value, at $L_\rho=52$, $R=36$, is 0.007 percentage points under the threshold) |
| (b) $F_{\rm raw}/F_{\rm mono,trunc}$ within 2% | **FAIL** (1 of 21 scored points) | $+2.50\%$ at $L_\rho=52$, $R=36$; all other scored points $\le1.20\%$. Unscored $L_\rho=40$: $+2.1/+3.3/+6.7\%$ | finite radial box; shrinks monotonically with $L_\rho$ (+0.39% at $L_\rho=80$) |
| (c) $-dE^Q_{\rm int}/dR$ vs $F_{\rm corr}$ within $T=\max(2\%,2s)=2\%$ | **FAIL** (2 of 21 scored points) | $-3.72\%$ at $L_\rho=52$, $R=36$; $-2.39\%$ at $L_z=60$, $R=36$; other scored points between $-1.86\%$ and $+1.58\%$. Separate $L_\rho=40$: $-5.0\%$ ($R=30$), $-9.8\%$ ($R=36$) | at $R=36$: finite box (shrinks monotonically with $L_\rho$ and $L_z$; $-0.85\%$ at $L_\rho=80$). At $R=24$: a box-independent $+1.1$ to $+1.6\%$ offset, which this report attributes (HYP) to short-range ψ-overlap effects of the constrained in-phase ansatz |

The energy derivative is computed **without** the analytic exterior tail. It agrees with the tail-corrected force $F_{\rm corr}$ to within 2% on 19 of 21 scored points. It disagrees with the on-grid force $F_{\rm raw}$ by 6–20% (Table 2, column $D_1/F_{\rm raw}$). The **pre-registered** verdicts for (b) and (c) are nevertheless FAIL, because the force estimators are not box-converged at the 2% level at $R=36$ for $L_\rho=52$ or $L_z=60$.

---

## 1. Question, success and failure conditions

The question and criteria are restated verbatim from `.lab/TASK.json` and fixed in [`PLAN.md`](PLAN.md) §1, §5 **before** any variation run (PLAN hash at freeze: `52d6937b…90b0`, `data/lab/b6c/raw/plan_hash_at_freeze.txt`, 12:56:52Z; first variation run started 13:02:28Z).

Amendments (all dated in PLAN §9):
- **A1**: clarification of the (a3) Richardson variant, and budget accounting.
- **A2**: G_z100 dropped (first pre-registered drop item); position-matched singles restricted to the three $h$ grids.
- **A3**: G_r80 run order and watchdog.
- **A4**: declaration of post-hoc analyses.

No threshold, $E_{\rm int}$ definition or scoring domain was changed.

## 2. Reproduction guard (PLAN §6) — PASSED

- **[NUM] G1.** The unmodified original and the parameterized copy in mode `full`, both built with Apple clang 21.0.0, `-O3 -std=c++17`, produce **byte-identical** stdout (`diff` exit 0, empty diff file). Both are byte-identical to B6's archived `raw_outputs/e7_two_body.out.txt` (all three files have SHA-256 `7707ad90…91fc`). This covers every printed digit of TEST 3A, 3B, 3C(i), 3C(ii) and 4. Wall time: 230.51 s (original) and 230.25 s (copy), both exit 0, run concurrently from 12:58:27Z. Command C2. *Scope:* this toolchain and machine.
- **[NUM] G2.** The sweep code path reproduces the original TEST 3A values at the reference grid. At $R=30$: $F=-0.057032$ (printed $-0.05703$) and $E^Q_{\rm int}=-1.704909$ (printed $-1.70491$). At $R=24$: $-0.089473$ / $-2.132526$ (printed $-0.08947$ / $-2.13253$). The on-grid parts also match B6 `NUMERICAL_CHECKS.md` §3: $F_{\rm raw}(24)=-0.083496$ (B6: $-0.08349$) and $F_{\rm mono,trunc}(24)=-0.082870$ (B6: $-0.08287$). Commands C3, C4. *Scope:* G_ref.
- The guard ran at 5× the wall time recorded in B6 (46.91 s); the load average was ≈ 6.7–7.8 on 8 cores. This affected only the budget (PLAN A1/A2), not any numbers.

## 3. Model-assumptions register (neutrality standard §3)

### Model assumptions register — M-FLS two-body static force check (`sim/lab/b6c/e7_two_body_param.cpp`, this report)
| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Two coupled continuous fields $(\sigma,\psi)$, complex ψ with $U(1)$, massless σ with $\sigma(\infty)=1$ | `IMPOSED` | standard §4.1; `tb:538–541` |
| Mathematical model | $E=\int[\lvert\psi_t\rvert^2+\lvert\nabla\psi\rvert^2+\sigma^2\lvert\psi\rvert^2+\tfrac12\lvert\nabla\sigma\rvert^2]$; σ part evaluated through the Green identity $\int(1-\sigma)\sigma\lvert\psi\rvert^2$ | `IMPOSED` (model) + `COMPUTATIONAL` (Green-identity evaluation) | `tb:372–378`, `tb:410` |
| Two-body configuration | ψ = fixed adiabatic superposition $s f(s r)$, $s=1-C/R$, in phase; only σ relaxed (SOR) | `IMPOSED` (constrained ansatz, **not** a stationary two-body solution) | `tb:321–357` |
| Discretization | Axisymmetric cylindrical FD grid, cell-centred in ρ, nodal in z; $h\in\{0.16,0.25,0.32\}$ | `COMPUTATIONAL` | `tb:241–252` |
| Regulator / cutoff | Finite box $L_\rho\in\{40,52,64,80\}$, $L_z\in\{60,80\}$; analytic exterior tail added to the midplane stress | `COMPUTATIONAL` (+ the tail assumes an exact two-monopole exterior, `IMPOSED` in the estimator) | `tb:404–408` |
| Boundary conditions | Robin, $\partial_n\sigma=(1-\sigma)/r$ with $r$ measured from the **origin** (monopole at the centre) | `COMPUTATIONAL` | `tb:286–297` |
| Other numerical choices | Red-black SOR, $\omega_{\rm SOR}\le1.95$, `tol=1e-11` on the max update, `max_iter=5000`. **Observed: the cap is hit in all 140 solves** (§6.4). Double precision. $dR\in\{1,2\}$ central differences | `COMPUTATIONAL` | `tb:254–300` |
| Excitation ladder X0–X5 | X0: radial ansatz for S1, axisymmetric reduction and adiabatic superposition for the pair · X1: S1 existence under the radial ansatz (standard §4.1; here its 2D energy reproduces $E_{1d}$ to 0.001%) · X2: the pair is **not** a solution of the unrestricted equations (constrained) · X3–X5: not tested here | mixed | standard §4.1; §5 |
| Geometric facets | dimensionality, flat background, coordinates: `IMPOSED`; axisymmetry: `IMPOSED` (computational reduction); effective $1/R^2$ interaction: `DERIVED` within the construction, numerically | mixed | — |
| Result type | **Conditional construction / numerical-consistency check** of two force estimators on a constrained configuration | | |
| Scope sentence (N3) | "These results hold for the in-phase S1+S1 adiabatic-superposition configuration of the M-FLS model on axisymmetric FD grids with origin-centred Robin BCs and capped SOR, for $R\in[20,36]$, $h\in[0.16,0.32]$, $L_\rho\in[40,80]$, $L_z\in\{60,80\}$." | | |

## 4. Premises fixed before results (PLAN §3)

- **[MA] P1.** $E_{\rm int}(R)$ is the energy of a constrained configuration: ψ is a fixed adiabatic superposition and only σ is relaxed. No static two-body solution exists, since the bodies attract. Exact equality $F=-dE_{\rm int}/dR$ is therefore **not** expected. *Scope:* this construction.
- **[DER] P2.** *Premises:* the energy functional of `tb:372–378`; σ an exact minimiser at fixed ψ; continuum; infinite domain; overlap terms $O(e^{-\kappa R/2})$ neglected.
  *Statement:* the code's $T_{zz}$ (`tb:397–399`) is the static stress of $\Omega=E-\omega Q$. Through the translation Noether identity, which holds for **non-stationary** configurations too, the full-plane midplane integral equals minus the derivative of Ω under a **rigid** translation of the upper body's ψ. Along the code's family, $-dE^Q_{\rm int}/dR$ differs from that only by $-\partial_s\Omega\cdot ds/dR$. This term vanishes at first order, because the adiabatic profile is stationary in a *uniform* background $s$; it survives only through the non-uniformity of the true background and through short-range overlap.
  *Consequence:* $-dE^Q_{\rm int}/dR\approx F_{\rm corr}$ is expected up to (i) box and grid error, (ii) finite-difference error in $R$, (iii) a small constrained-ansatz term, and (iv) overlap effects. The sketch is not machine-checked, and the size of the constrained-ansatz term was not computed in advance. *Scope:* this functional and family.
- **[DER] P3.** *Premise:* Taylor expansion of $E\propto-1/R$. The central-difference error is $D_{\Delta R}/E'-1\approx\Delta R^2/R^2$, i.e. 0.17% ($\Delta R=1$) and 0.69% ($\Delta R=2$) at $R=24$. $D_{\rm Rich}=(4D_1-D_2)/3$ cancels this term.

## 5. Results

Definitions are in PLAN §2: $F_{\rm corr}=F_{\rm raw}+F_{\rm tail}$; $F_{\rm mono,trunc}=\texttt{tail}(R,0)-\texttt{tail}(R,L_r)$; $F_N=-E_1^2/(4\pi R^2)$ with on-grid $E_1$; $D_{\Delta R}=-[E^Q_{\rm int}(R+\Delta R)-E^Q_{\rm int}(R-\Delta R)]/(2\Delta R)$. Superscript "raw" means the uncorrected TEST 3B form $E_{\rm tot}-2E_1$; superscript "pm" means the position-matched diagnostic.

- **[NUM] R0.** $(4\pi C_{1d}/E_{1d})^2=1.000000$ for S1, so the full-plane exact-monopole force equals $F_N$ to six digits. Command C3 (`analyze_stdout.txt`, line 2). *Scope:* S1.
- **[NUM] R1.** Tables 1–3 below are produced by C3+C5 from `data/lab/b6c/force_table.csv`. Per-configuration data, including energy components, $Q_{\rm tot}$, $\Delta Q$, solver residuals and timings, are in `data/lab/b6c/configs.csv`. *Scope:* the grids listed.

### Table 1 — forces (code units)

| grid | $L_\rho/L_z/h$ | $R_0$ | $F_{\rm raw}$ | $F_{\rm tail}$ | $F_{\rm corr}$ | $F_{\rm mono,trunc}$ | $F_N$ | $D_1$ | $D_2$ | $D_{\rm Rich}$ |
|---|---|---|---|---|---|---|---|---|---|---|
| G_ref | 64/80/0.25 | 20 | -0.126843 | -0.006071 | -0.132914 | -0.121868 | -0.127943 | -0.145299 | -0.148070 | -0.144376 |
| G_ref | 64/80/0.25 | 24 | -0.083496 | -0.005977 | -0.089473 | -0.082870 | -0.088849 | -0.090795 | -0.091589 | -0.090531 |
| G_ref | 64/80/0.25 | 30 | -0.051223 | -0.005809 | -0.057032 | -0.051053 | -0.056864 | -0.056624 | -0.056826 | -0.056557 |
| G_ref | 64/80/0.25 | 36 | -0.034236 | -0.005616 | -0.039852 | -0.033872 | -0.039489 | -0.039174 | -0.039264 | -0.039144 |
| G_h32 | 64/80/0.32 | 20 | -0.126816 | -0.006084 | -0.132900 | -0.121856 | -0.127947 | -0.145571 | -0.148363 | -0.144641 |
| G_h32 | 64/80/0.32 | 24 | -0.083482 | -0.005989 | -0.089471 | -0.082858 | -0.088852 | -0.090793 | -0.091594 | -0.090527 |
| G_h32 | 64/80/0.32 | 30 | -0.051213 | -0.005821 | -0.057034 | -0.051041 | -0.056866 | -0.056565 | -0.056768 | -0.056498 |
| G_h32 | 64/80/0.32 | 36 | -0.034228 | -0.005627 | -0.039855 | -0.033861 | -0.039490 | -0.039113 | -0.039204 | -0.039083 |
| G_h16 | 64/80/0.16 | 20 | -0.126891 | -0.006055 | -0.132946 | -0.121885 | -0.127941 | -0.144088 | -0.146767 | -0.143195 |
| G_h16 | 64/80/0.16 | 24 | -0.083516 | -0.005961 | -0.089477 | -0.082886 | -0.088848 | -0.090693 | -0.091464 | -0.090437 |
| G_h16 | 64/80/0.16 | 30 | -0.051233 | -0.005794 | -0.057028 | -0.051068 | -0.056863 | -0.056770 | -0.056970 | -0.056703 |
| G_h16 | 64/80/0.16 | 36 | -0.034240 | -0.005602 | -0.039841 | -0.033886 | -0.039488 | -0.039348 | -0.039438 | -0.039318 |
| G_r40 | 40/80/0.25 | 20 | -0.118795 | -0.014777 | -0.133572 | -0.113162 | -0.127930 | -0.145234 | -0.148025 | -0.144303 |
| G_r40 | 40/80/0.25 | 24 | -0.076209 | -0.014222 | -0.090431 | -0.074625 | -0.088840 | -0.090174 | -0.090972 | -0.089908 |
| G_r40 | 40/80/0.25 | 30 | -0.044991 | -0.013292 | -0.058284 | -0.043570 | -0.056858 | -0.055389 | -0.055589 | -0.055322 |
| G_r40 | 40/80/0.25 | 36 | -0.029004 | -0.012295 | -0.041300 | -0.027192 | -0.039485 | -0.037233 | -0.037322 | -0.037203 |
| G_r52 | 52/80/0.25 | 20 | -0.124024 | -0.009045 | -0.133069 | -0.118895 | -0.127939 | -0.145428 | -0.148211 | -0.144500 |
| G_r52 | 52/80/0.25 | 24 | -0.080886 | -0.008836 | -0.089722 | -0.080011 | -0.088846 | -0.090705 | -0.091502 | -0.090439 |
| G_r52 | 52/80/0.25 | 30 | -0.048905 | -0.008473 | -0.057378 | -0.048389 | -0.056862 | -0.056384 | -0.056586 | -0.056317 |
| G_r52 | 52/80/0.25 | 36 | -0.032211 | -0.008063 | -0.040274 | -0.031424 | -0.039487 | -0.038778 | -0.038868 | -0.038748 |
| G_r80 | 80/80/0.25 | 20 | -0.128924 | -0.003930 | -0.132854 | -0.124009 | -0.127946 | -0.145031 | -0.147783 | -0.144114 |
| G_r80 | 80/80/0.25 | 24 | -0.085464 | -0.003891 | -0.089355 | -0.084956 | -0.088852 | -0.090769 | -0.091559 | -0.090506 |
| G_r80 | 80/80/0.25 | 30 | -0.053037 | -0.003819 | -0.056856 | -0.053043 | -0.056865 | -0.056683 | -0.056885 | -0.056616 |
| G_r80 | 80/80/0.25 | 36 | -0.035891 | -0.003735 | -0.039626 | -0.035752 | -0.039490 | -0.039290 | -0.039380 | -0.039259 |
| G_z60 | 64/60/0.25 | 20 | -0.126856 | -0.006071 | -0.132927 | -0.121868 | -0.127941 | -0.145382 | -0.148161 | -0.144455 |
| G_z60 | 64/60/0.25 | 24 | -0.083519 | -0.005977 | -0.089496 | -0.082870 | -0.088848 | -0.090740 | -0.091536 | -0.090474 |
| G_z60 | 64/60/0.25 | 30 | -0.051255 | -0.005809 | -0.057065 | -0.051053 | -0.056863 | -0.056486 | -0.056688 | -0.056419 |
| G_z60 | 64/60/0.25 | 36 | -0.034277 | -0.005616 | -0.039893 | -0.033872 | -0.039488 | -0.038939 | -0.039029 | -0.038909 |

### Table 2 — ratios

| grid | $R_0$ | $F_{\rm raw}/F_{\rm mono}$ | $F_{\rm corr}/F_N$ | $F_{\rm raw}/F_N$ | $D_1/F_N$ | $D_2/F_N$ | $D_{\rm Rich}/F_N$ | $D_1/F_{\rm corr}$ | $D_{\rm Rich}/F_{\rm corr}$ | $D_1^{\rm raw}/F_{\rm corr}$ | $D_2^{\rm raw}/F_{\rm corr}$ | $D_1^{\rm pm}/F_{\rm corr}$ | $D_1/F_{\rm raw}$ | $E^Q_{\rm int}/E_N$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| G_ref | 20 | 1.0408 | 1.0389 | 0.9914 | 1.1357 | 1.1573 | 1.1284 | 1.0932 | 1.0862 | 0.3376 | 0.2891 | 1.0990 | 1.1455 | 1.0108 |
| G_ref | 24 | 1.0076 | 1.0070 | 0.9397 | 1.0219 | 1.0308 | 1.0189 | 1.0148 | 1.0118 | 0.8468 | 0.8353 | 1.0251 | 1.0874 | 1.0001 |
| G_ref | 30 | 1.0033 | 1.0030 | 0.9008 | 0.9958 | 0.9993 | 0.9946 | 0.9928 | 0.9917 | 0.9828 | 0.9846 | 1.0131 | 1.1054 | 0.9994 |
| G_ref | 36 | 1.0108 | 1.0092 | 0.8670 | 0.9920 | 0.9943 | 0.9913 | 0.9830 | 0.9822 | 0.9836 | 0.9858 | 1.0178 | 1.1442 | 1.0007 |
| G_h32 | 20 | 1.0407 | 1.0387 | 0.9912 | 1.1377 | 1.1596 | 1.1305 | 1.0953 | 1.0883 | 0.3402 | 0.2919 | 1.1013 | 1.1479 | 1.0108 |
| G_h32 | 24 | 1.0075 | 1.0070 | 0.9396 | 1.0218 | 1.0309 | 1.0188 | 1.0148 | 1.0118 | 0.8475 | 0.8360 | 1.0254 | 1.0876 | 1.0000 |
| G_h32 | 30 | 1.0034 | 1.0030 | 0.9006 | 0.9947 | 0.9983 | 0.9935 | 0.9918 | 0.9906 | 0.9824 | 0.9843 | 1.0125 | 1.1045 | 0.9995 |
| G_h32 | 36 | 1.0109 | 1.0093 | 0.8668 | 0.9905 | 0.9928 | 0.9897 | 0.9814 | 0.9806 | 0.9827 | 0.9849 | 1.0170 | 1.1427 | 1.0010 |
| G_h16 | 20 | 1.0411 | 1.0391 | 0.9918 | 1.1262 | 1.1471 | 1.1192 | 1.0838 | 1.0771 | 0.3280 | 0.2788 | 1.0883 | 1.1355 | 1.0093 |
| G_h16 | 24 | 1.0076 | 1.0071 | 0.9400 | 1.0208 | 1.0294 | 1.0179 | 1.0136 | 1.0107 | 0.8451 | 0.8333 | 1.0216 | 1.0859 | 0.9993 |
| G_h16 | 30 | 1.0032 | 1.0029 | 0.9010 | 0.9984 | 1.0019 | 0.9972 | 0.9955 | 0.9943 | 0.9847 | 0.9866 | 1.0114 | 1.1081 | 0.9981 |
| G_h16 | 36 | 1.0104 | 1.0090 | 0.8671 | 0.9964 | 0.9987 | 0.9957 | 0.9876 | 0.9868 | 0.9875 | 0.9897 | 1.0152 | 1.1492 | 0.9985 |
| G_r40 | 20 | 1.0498 | 1.0441 | 0.9286 | 1.1353 | 1.1571 | 1.1280 | 1.0873 | 1.0803 | 0.3355 | 0.2874 | NA | 1.2226 | 1.0129 |
| G_r40 | 24 | 1.0212 | 1.0179 | 0.8578 | 1.0150 | 1.0240 | 1.0120 | 0.9972 | 0.9942 | 0.8310 | 0.8196 | NA | 1.1832 | 1.0033 |
| G_r40 | 30 | 1.0326 | 1.0251 | 0.7913 | 0.9742 | 0.9777 | 0.9730 | 0.9503 | 0.9492 | 0.9405 | 0.9423 | NA | 1.2311 | 1.0067 |
| G_r40 | 36 | 1.0666 | 1.0460 | 0.7346 | 0.9430 | 0.9452 | 0.9422 | 0.9015 | 0.9008 | 0.9021 | 0.9042 | NA | 1.2837 | 1.0161 |
| G_r52 | 20 | 1.0431 | 1.0401 | 0.9694 | 1.1367 | 1.1585 | 1.1294 | 1.0929 | 1.0859 | 0.3382 | 0.2899 | NA | 1.1726 | 1.0114 |
| G_r52 | 24 | 1.0109 | 1.0099 | 0.9104 | 1.0209 | 1.0299 | 1.0179 | 1.0110 | 1.0080 | 0.8435 | 0.8320 | NA | 1.1214 | 1.0009 |
| G_r52 | 30 | 1.0107 | 1.0091 | 0.8601 | 0.9916 | 0.9952 | 0.9904 | 0.9827 | 0.9815 | 0.9727 | 0.9745 | NA | 1.1529 | 1.0010 |
| G_r52 | 36 | 1.0250 | 1.0199 | 0.8157 | 0.9820 | 0.9843 | 0.9813 | 0.9628 | 0.9621 | 0.9634 | 0.9656 | NA | 1.2039 | 1.0039 |
| G_r80 | 20 | 1.0396 | 1.0384 | 1.0076 | 1.1335 | 1.1550 | 1.1264 | 1.0917 | 1.0848 | 0.3358 | 0.2871 | NA | 1.1249 | 1.0103 |
| G_r80 | 24 | 1.0060 | 1.0057 | 0.9619 | 1.0216 | 1.0305 | 1.0186 | 1.0158 | 1.0129 | 0.8477 | 0.8361 | NA | 1.0621 | 0.9997 |
| G_r80 | 30 | 0.9999 | 0.9998 | 0.9327 | 0.9968 | 1.0003 | 0.9956 | 0.9969 | 0.9958 | 0.9868 | 0.9887 | NA | 1.0687 | 0.9989 |
| G_r80 | 36 | 1.0039 | 1.0035 | 0.9089 | 0.9949 | 0.9972 | 0.9942 | 0.9915 | 0.9907 | 0.9921 | 0.9944 | NA | 1.0947 | 0.9997 |
| G_z60 | 20 | 1.0409 | 1.0390 | 0.9915 | 1.1363 | 1.1580 | 1.1291 | 1.0937 | 1.0867 | 0.3382 | 0.2898 | NA | 1.1460 | 1.0112 |
| G_z60 | 24 | 1.0078 | 1.0073 | 0.9400 | 1.0213 | 1.0302 | 1.0183 | 1.0139 | 1.0109 | 0.8460 | 0.8345 | NA | 1.0865 | 1.0006 |
| G_z60 | 30 | 1.0040 | 1.0036 | 0.9014 | 0.9934 | 0.9969 | 0.9922 | 0.9899 | 0.9887 | 0.9798 | 0.9816 | NA | 1.1020 | 1.0004 |
| G_z60 | 36 | 1.0120 | 1.0102 | 0.8680 | 0.9861 | 0.9884 | 0.9853 | 0.9761 | 0.9753 | 0.9767 | 0.9789 | NA | 1.1360 | 1.0027 |

Fixed-Q, uncorrected and position-matched $E_{\rm int}$ values for every grid and $R$ are in `data/lab/b6c/configs.csv` (columns `E_int_Q`, `E_int_raw`, `E_int_Q_pm`) and in `data/lab/b6c/report_tables.md` (Table 3). G_z100 was dropped (PLAN A2); no other configuration of the matrix is missing.

### 5.1 Convergence in $h$ at $(L_\rho,L_z)=(64,80)$

- **[NUM] H1.** The observed order $p$ is **undefined** (non-monotone, or a ratio below the $p\to0$ limit 0.553) for $E^Q_{\rm int}$, $D_1$, $D_1/F_{\rm corr}$ and $F_{\rm corr}$ at every $R_0$. Where it is defined, it is: $F_{\rm raw}$: $p=0.59/1.45/3.73$ at $R_0=24/30/36$; $F_{\rm corr}/F_N$: $p=1.00$ at $R_0=24$; single-soliton $E_1$: $p=4.57$. Command C3, `convergence_h.csv`. *Scope:* three $h$ values at one box.
- **[NUM] H2.** **Richardson estimates with an assumed $p=2$** (labeled as such; the $h$ sequence is not in the asymptotic regime) are:

  | $R_0$ | $F_{\rm corr}/F_N$ | $D_1/F_N$ | $D_1/F_{\rm corr}$ |
  |---|---|---|---|
  | 24 | 1.0071 | 1.0200 | 1.0128 |
  | 30 | 1.0029 | 1.0002 | 0.9973 |
  | 36 | 1.0088 | 0.9995 | 0.9908 |

  The $h$-spread of $F_{\rm corr}$ is tiny (≤ 0.026%). The $h$-spread of $D_1$ is up to 0.83% ($R_0=20$) and 0.44% ($R_0=36$), driven by the $h=0.16$ grid. Command C3. *Scope:* as H1.
- **[HYP] H3.** The non-asymptotic $h$-behaviour of $E^Q_{\rm int}$ and $D_1$ is likely dominated by the **capped σ-SOR** (§6.4), not by truncation error, because:
  - $\lvert E^Q_{\rm int}(0.16)-E^Q_{\rm int}(0.25)\rvert$ is 6–17× larger (at $R_0=20$–36) than $\lvert E^Q_{\rm int}(0.25)-E^Q_{\rm int}(0.32)\rvert$;
  - the finest grid has the most unknowns and the slowest SOR convergence;
  - the harmonic box potential of a displaced single soliton (§6.3) is 22% weaker at $h=0.16$ than at $h=0.25$/0.32 (which agree to 2.4%), whereas a boundary effect should be nearly $h$-independent.

  Not tested; see OQ1. *Scope:* this solver configuration.

## 6. Analysis of discrepancies

### 6.1 Box dependence (main source of the (b) and (c) failures)

- **[NUM] B1.** At $R_0=36$ and $L_\rho=40/52/64/80$ (with $L_z=80$, $h=0.25$):
  - $F_{\rm raw}/F_{\rm mono}-1$ = +6.66 / +2.50 / +1.08 / +0.39%;
  - $D_1/F_{\rm corr}-1$ = −9.85 / −3.72 / −1.70 / −0.85%;
  - $F_{\rm corr}/F_N$ = 1.0460 / 1.0199 / 1.0092 / 1.0035;
  - $D_1/F_N$ = 0.9430 / 0.9820 / 0.9920 / 0.9949.

  All four sequences are monotone in $L_\rho$. $F_{\rm corr}$ and $D_1$ approach each other **from opposite sides**. At $R_0=36$, going from $L_z=80$ to 60 changes $D_1/F_{\rm corr}-1$ from −1.70% to −2.39%. Command C3. *Scope:* these boxes.
- **[NUM] B2 (post-hoc, PLAN A4; not used in any verdict).** An exact three-point fit $X=a+bL^{-p}$ over $L_\rho\in\{52,64,80\}$ gives:

  | Quantity | $R_0$ | $p_L$ | $L\to\infty$ limit |
  |---|---|---|---|
  | $D_1/F_{\rm corr}$ | 30 / 36 | 4.6 / 4.3 | 0.9993 / 0.9967 |
  | $F_{\rm raw}/F_{\rm mono}$ | 30 / 36 | 3.9 / 3.7 | 0.9974 / 0.9986 |
  | $F_{\rm corr}/F_N$ | 30 / 36 | 3.5 / 3.2 | 0.9972 / 0.9981 |

  These fits have zero residual degrees of freedom and hold $L_z=80$ fixed, so they are indicative only. Command C3, `posthoc_box_extrapolation.csv`. *Scope:* $h=0.25$, $L_z=80$.
- **[HYP] B3.** The box error comes from the origin-centred Robin BC (`tb:286–297`). It imposes a single monopole at $r=0$, while the true exterior field of the pair carries higher multipoles ($\propto C(R/2)^2/r^3$). It also comes from the finite $L_z$. The error affects both the on-grid stress near $\rho\approx L_r$ and the core values of σ that enter the Green-identity energy. This is consistent with B1 and B2 (monotone, power-law-like decay with $L$, and the $L_z$ sensitivity), but it was not derived quantitatively. *Scope:* this BC and estimator.

### 6.2 Short range ($R_0\le24$): a box-independent offset in $D_1/F_{\rm corr}$

- **[NUM] S1.** At $R_0=24$, $D_1/F_{\rm corr}-1$ is +1.10 to +1.58% on all six scored grids. It is essentially $h$-independent (+1.48 / +1.48 / +1.36% at $h=0.32/0.25/0.16$) and not removed by $\Delta R$-Richardson ($D_{\rm Rich}/F_{\rm corr}=1.008$–1.013). It grows to +8.4 to +9.5% at $R_0=20$ (unscored). Command C3. *Scope:* in-phase configuration.
- **[NUM] S2.** The in-phase superposition carries an **overlap charge** $\Delta Q=Q_{\rm tot}-2Q_1$ (G_ref):

  | $R$ | 18 | 20 | 24 | 28 | 30 | 36 |
  |---|---|---|---|---|---|---|
  | $\Delta Q$ | +0.871 | +0.339 | +0.0418 | +0.0016 | −0.0017 | −0.0029 |

  For $R\gtrsim30$ it is a small $h$-dependent discretization offset (−0.0029 at $h=0.25$, −0.0047 at $h=0.32$). The fixed-Q correction term $-\omega_{\rm ad}\Delta Q$ contributes **16.8% of $F_{\rm corr}$ to $D_1$ at $R=24$**, 1.0% at $R=30$ and −0.06% at $R=36$. Command C3, `configs.csv` (`dQ`, `w_ad`); arithmetic from those columns. *Scope:* $\Delta\theta=0$, adiabatic IC.
- **[NUM] S3.** From the original program's TEST 3A columns, the phase-dependent ("exchange") part of the in-phase interaction is $E_x=[E^Q_{\rm int}(0)-E^Q_{\rm int}(\pi)]/2$:

  | $R$ | 20 | 24 | 30 | 36 |
  |---|---|---|---|---|
  | $E_x$ | −0.0376 | −0.0048 | −0.00017 | −0.000005 |

  Its local decay rate is 0.51–0.56. The implied force $-dE_x/dR$ is about 14.5% / 2.9% / 0.16% of $F_{\rm stress}$ at $R=20$/24/30. Command C6 (post-hoc). *Scope:* original TEST 3A grid.
- **[HYP] S4.** The $R_0\le24$ offset (S1) comes from short-range ψ-overlap physics of the **constrained in-phase ansatz** (premise P1). It has the decay and the order of magnitude of $E_x$ (S3) and of the overlap charge (S2). Three effects contribute, and they enter $F_{\rm corr}$ (midplane ψ stress of a non-stationary ψ) and $-dE^Q_{\rm int}/dR$ (first-order Legendre correction $\omega\Delta Q$ only) differently: the unrelaxed ψ in the overlap region, the phase-dependent exchange term, and the first-order-only fixed-Q correction. These are not separated here. *Scope:* this ansatz; not a statement about relaxed two-body states.

### 6.3 Fixed-Q (TEST 3A) vs uncorrected (TEST 3B) $E_{\rm int}$

- **[NUM] Q1.** The uncorrected form gives $D_1^{\rm raw}/F_{\rm corr}=0.34$ ($R_0=20$), 0.83–0.85 ($R_0=24$) and 0.97–0.99 ($R_0=30$) on scored grids. That is up to 67% / 16% / 2.7% away from the force. It coincides with the fixed-Q form to ≤ 0.2% only at $R_0=36$. Command C3. *Scope:* in-phase.
- **[CC] Q2.** *Conditional on* the first-order Legendre correction being the appropriate fixed-charge comparison (premise P2), the TEST 3B-form $E_{\rm int}$ (`tb:782`) is not a fixed-charge interaction energy for $R\lesssim30$. The two forms differ by only ≈ 0.06% in $E_{\rm int}$ at $R=30$ (original TEST 3A $-1.70491$ vs TEST 3B $-1.70598$, same grid), but materially in $dE/dR$. This makes the 3A/3B inconsistency flagged in the task rationale concrete. It does not affect the original TEST 3B $F_z$ column, which is a stress force.

### 6.4 σ-solver never reaches its tolerance

- **[NUM] V1.** In **all 140** σ solves (7 grids × 20 configurations), SOR stops at `max_iter=5000` without reaching `tol=1e-11`. The final max update is 0.9–2.0e-9 for singles. For pairs it is up to 8.5e-9 ($h=0.32$), 2.6e-8 (the $h=0.25$ grids) and 4.0e-8 ($h=0.16$). The numerics are identical to the original (guard G1), so the original TEST 3A/3B values were also produced with a capped solver. Command C3 (`Solver:` block; `configs.csv` columns `solver_iters`, `solver_res`, `solver_conv`). *Scope:* this SOR implementation.
- **[OQ] V2.** The true σ error is not known. A max update of $10^{-8}$ with an asymptotic contraction factor $\rho_{\rm SOR}$ very close to 1 (Robin BCs that are nearly Neumann, $\omega$ capped at 1.95) can correspond to a much larger error in the slowest, box-scale mode. A solver-cap control was not run (budget; PLAN A4). See OQ1.

### 6.5 Position-matched diagnostic and the box potential of a displaced soliton

- **[NUM] P1n (post-hoc).** A single soliton displaced to $z_0$ has $E_1(z_0)-E_1(0)=k z_0^2$ for $z_0\in[9,19]$:

  | grid | $k$ | max residual |
  |---|---|---|
  | G_ref | −3.851e-5 | 2.7e-6 |
  | G_h32 | −3.945e-5 | 3.3e-6 |
  | G_h16 | −2.996e-5 | 4.8e-5 |

  $Q_1$ is position-independent to ≤ 3.1e-6. The equivalent outward box force on one soliton at $z_0=R_0/2$ is 1.0% / 2.0% / 3.5% of $\lvert F_N\rvert$ at $R_0=24/30/36$ (G_ref). Command C7. *Scope:* these grids.
- **[NUM] P2n.** The sub-cell pinning energy (residual from the quadratic) is ≤ 4.8e-5, i.e. ≤ 0.06% of $\lvert E_{\rm int}(R+1)-E_{\rm int}(R-1)\rvert$ at $R=36$. It is negligible for $D_1$. Command C7. *Scope:* $h\in\{0.16,0.25,0.32\}$.
- **[HYP] P3n.** The pm variant $E_{\rm two}-2E_1(R/2)$ subtracts a dipole-type box artifact that the symmetric pair (whose dipole moment is zero) need not carry. $D_1^{\rm pm}$ (1.011–1.025 × $F_{\rm corr}$) is therefore **not** a cleaner estimator than $D_1$ on these grids, and was rightly kept out of the verdicts. *Scope:* origin-centred Robin BC.

## 7. Verdicts against the pre-registered thresholds (PLAN §5 + A1)

Computed by `analyze.py` (C3) into `data/lab/b6c/verdict.csv`.

- **[NUM] Test (a) — PASS.**
  - (a1) $F_{\rm corr}<0$ and $D_1<0$ on all 7 grids and at all 4 $R_0$.
  - (a2) Spread of $F_{\rm corr}$ across the 6 scored grids: 0.41% / 0.92% / 1.64% at $R_0=24/30/36$ (≤ 2%).
  - (a3) $\lvert F_{\rm corr}/F_N-1\rvert\le$ 1.99% on every scored grid. The maximum, 1.993%, is at G_r52, $R_0=36$, 0.007 percentage points below the threshold.
  - $h$-Richardson: +0.72% ($p_{\rm obs}=1.00$) / +0.29% ($p=2$) / +0.88% ($p=2$).
  - *Scope:* $R_0=24$–36, the scored grids.
- **[NUM] Test (b) — FAIL.** 20 of 21 scored points pass (max otherwise 1.20%, G_z60 $R_0=36$). Failing point: G_r52, $R_0=36$, $F_{\rm raw}/F_{\rm mono,trunc}-1=+2.504\%$. Unscored G_r40: +2.12 / +3.26 / +6.66%. Candidate cause: finite $L_\rho$ (B1, B3). At $L_\rho\ge64$ all scored points are ≤ 1.2%. *Scope:* as above.
- **[NUM] Test (c) — FAIL** (also under the strict 2%; $T(R_0)=2\%$ at every $R_0$, because the combined $h$-spread is $s=0.11/0.26/0.44\%$ at $R_0=24/30/36$). 19 of 21 scored points pass. Failing points: G_r52 $R_0=36$ (−3.72%) and G_z60 $R_0=36$ (−2.39%). Closest passing points: G_h32 $R_0=36$ (−1.86%) and G_r52 $R_0=30$ (−1.73%). Separate G_r40 line: fails at $R_0=30$ (−4.97%) and $R_0=36$ (−9.85%), passes at $R_0=24$ (−0.28%). Candidate causes, in order of evidence:
  1. finite box $L_\rho$, $L_z$ (B1–B3; dominant at $R_0=36$);
  2. capped σ-solver (V1, H3; magnitude unknown);
  3. short-range overlap and the constrained ansatz (S1–S4; dominant at $R_0\le24$, ≤ 1.6% at $R_0=24$);
  4. fixed-Q correction (S2, Q1; large at $R\le24$, negligible at 36);
  5. finite-difference error in $R$ (≤ 0.3%, P3, $D_2$ vs $D_1$);
  6. grid spacing (≤ 0.5%, H2).

  *Scope:* as above.

**Interpretation (what survives).**
- **[CC] I1.** *Conditional on* boxes with $L_\rho\ge64$ and $L_z=80$, on the capped σ-solver as implemented, and on the constrained in-phase ansatz: at $R=24$–36, the tail-corrected midplane force $F_{\rm corr}$ is attractive and within 1% of $F_N$; it matches the matched truncated monopole control within 1.1%; and it matches the tail-free energy derivative $-dE^Q_{\rm int}/dR$ within 1.9%. At $L_\rho=80$ these become 0.6%, 0.6% and 1.6%, the last at $R=24$, where it is attributed to short-range overlap (S4).
  - The energy derivative independently supports the size of the analytic exterior-tail correction: $D_1/F_{\rm raw}=1.06$–1.15, whereas $D_1/F_{\rm corr}=0.98$–1.016 for $L_\rho\ge64$.
  - The claimed "$F/F_N\approx1$" therefore survives as a box-dependent numerical observation at the ~1–2% level. It does **not** survive as a statement that holds at the 2% level for every pre-registered box: it fails for $L_\rho=52$ and $L_z=60$ at $R=36$.

  *Scope:* the M-FLS construction only (§3 register).

## 8. Limitations

1. **Box.** The $L_z$ variation has only two values (G_z100 dropped, PLAN A2). Box extrapolations are post-hoc three-point fits (B2).
2. **Solver.** The σ-SOR never converges to its tolerance (V1). This applies to the original program as well. The $h$-convergence order of $E_{\rm int}$ and $D_1$ is undefined (H1), and the finest grid may be the least converged (H3).
3. **Ansatz.** ψ is unrelaxed. $E_{\rm int}$ is the energy of a constrained configuration (P1). Agreement or disagreement between $F$ and $-dE/dR$ is a consistency check of two estimators on that configuration. It is not a test of a dynamical two-body solution.
4. **Configurations.** Only the in-phase, equal-soliton case was varied. Out-of-phase and anti-Q pairs, unequal masses and the dynamical TEST 4 were not re-examined.
5. **Derivation.** The derivation sketch P2 is not machine-checked, and the size of the constrained-ansatz term was not computed.
6. **Single platform.** One machine and toolchain. Bit-for-bit reproduction was shown only for the original output (G1).

## 9. Open questions

- **[OQ] OQ1.** How large is the σ error from the 5000-iteration cap, and how much of the $h$-non-monotonicity (H1, H3), the $h=0.16$ box potential (P1n) and the $R_0=36$ residual does it explain? Suggested control: a re-run of the $R_0=30,36$ stencils on G_ref and G_h16 with `max_iter` ≥ 4× and a true PDE-residual printout (requires a re-guard).
- **[OQ] OQ2.** Does an exterior BC that uses the two-centre monopole field $1-C/r_A-C/r_B$ (instead of the origin-centred monopole) remove the box drift of both $F_{\rm raw}/F_{\rm mono}$ and $D_1$? This is a code change beyond this task's scope.
- **[OQ] OQ3.** How do the overlap charge, the exchange term and the unrelaxed ψ separately contribute to the $R_0\le24$ offset (S4)? This could be tested by relaxing ψ at fixed $Q$, or by repeating with $\Delta\theta=\pi$ (where $\Delta Q<0$).
- **[OQ] OQ4.** Does $F_{\rm corr}/F_N\to0.997$–0.998 (post-hoc B2) at $R=30$–36 in the box limit hold up under a proper $L_\rho$, $L_z$ and $h$ extrapolation with a converged solver?

## 10. Commands (all from the repository root; exit codes recorded)

| ID | Command | Exit | Notes |
|---|---|---|---|
| C1 | `g++ -O3 -std=c++17 sim/e7_two_body.cpp -o sim/lab/b6c/build/e7_two_body_orig` and `g++ -O3 -std=c++17 -Wall sim/lab/b6c/e7_two_body_param.cpp -o sim/lab/b6c/build/e7_two_body_param` | 0, 0 | binaries deleted afterwards (not committed) |
| C2 | `/usr/bin/time -p sim/lab/b6c/build/e7_two_body_orig > data/lab/b6c/raw/guard_original.txt` · `/usr/bin/time -p sim/lab/b6c/build/e7_two_body_param full > data/lab/b6c/raw/guard_param_full.txt` · `diff` of the two, and against `research/track-b/B6-derived-vs-assumed/raw_outputs/e7_two_body.out.txt` | 0, 0, 0, 0 | 230.51 s / 230.25 s; both diffs empty |
| C2b | `sim/lab/b6c/build/e7_two_body_param sweep <ID> <Lrho> <Lz> <h> <Rlist> <PM>` for G_ref (64 80 0.25, PM 1), G_h32 (64 80 0.32, PM 1), G_h16 (64 80 0.16, PM 1), G_r52 (52 80 0.25, PM 0), G_r40 (40 80 0.25, PM 0), G_z60 (64 60 0.25, PM 0), G_r80 (80 80 0.25, PM 0, reordered R list, 330 s watchdog), each wrapped in `/usr/bin/time -p` | all 0 | Rlist = 18,19,20,21,22,23,24,25,26,28,29,30,31,32,34,35,36,37,38; stdout in `data/lab/b6c/raw/<ID>.txt`, time and exit in `<ID>.time.txt` |
| C3 | `python3 -I sim/lab/b6c/analyze.py > data/lab/b6c/analyze_stdout.txt` | 0 | writes `configs.csv`, `force_table.csv`, `convergence_h.csv`, `verdict.csv`, `timing.csv`, `posthoc_box_extrapolation.csv` |
| C4 | `diff -u sim/e7_two_body.cpp sim/lab/b6c/e7_two_body_param.cpp > data/lab/b6c/raw/source_diff.patch` | 1 (differences present, expected) | |
| C5 | `python3 -I sim/lab/b6c/report_tables.py > data/lab/b6c/report_tables.md` | 0 | |
| C6 | `python3 -I sim/lab/b6c/exchange_estimate.py > data/lab/b6c/exchange_estimate_stdout.txt` | 0 | post-hoc |
| C7 | `python3 -I sim/lab/b6c/pinning_check.py > data/lab/b6c/pinning_check_stdout.txt` | 0 | post-hoc |

**Budget.**
- **[NUM]** Summed simulation wall time was 2497.7 s (41.6 min) of the 45-min budget, including both guard runs (`timing.csv`). Elapsed wall-clock time was about 19 min (12:58:27Z to ≈ 13:17:31Z), with up to 4 concurrent runs.
- Per-run wall times: G_ref 351.6 s, G_h32 230.0 s, G_h16 823.0 s, G_r40 113.9 s, G_r52 163.5 s, G_r80 212.0 s, G_z60 142.9 s. All exited 0, and the watchdog did not fire.
- Dropped: G_z100 (PLAN A2). Not run: the solver-cap control (PLAN A4).

**Hashes and toolchain.** See `data/lab/b6c/raw/hashes.txt`. Original `sim/e7_two_body.cpp` `c4cf1997…b5e` (unchanged); copy `cc94f457…a868`; Apple clang 21.0.0 (clang-2100.3.34.2), `-O3 -std=c++17`; Python 3.14.8 (standard library only); Darwin arm64.

## 11. References

Repository documents only, all read in this session. No external literature is cited, and no novelty is claimed.
- `sim/e7_two_body.cpp` (SHA-256 `c4cf1997…b5e`), cited as `tb:<line>`.
- `research/track-b/B6-derived-vs-assumed/NUMERICAL_CHECKS.md` §3: tail formula, matched monopole control, prior TEST 3A/3B arithmetic.
- `docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md` lines 218–239 and 301: the reported TEST 3A/3B values and the Phase B pass claim that this task scrutinises.
- `docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md` §3 and §4.1: register template and the historical A–B register.
