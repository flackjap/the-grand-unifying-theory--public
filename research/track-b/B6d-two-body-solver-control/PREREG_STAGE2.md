# B6d stage 2a — Pre-registration: converged σ-solves on the B6C-12 grid set

**Status:** frozen. The UTC timestamp and SHA-256 are recorded in [`PREREG_STAGE2.sha256.txt`](PREREG_STAGE2.sha256.txt). This file was written before **any** stage-2 run of any binary. Nothing in it may be changed after freezing. If a fact differs from what is assumed here, `REPORT_STAGE2.md` reports it as a deviation; this file is not edited. The end-of-run step re-hashes this file.
**Author:** claude (research-author role). **Task:** `.lab/TASK.json` (track B, B6d stage 2a).
**Unchanged inputs (not modified):** `sim/lab/b6d/e7_two_body_b6d.cpp` (stage-1 binary source, SHA-256 `2f876b86…b4a4`), `data/lab/b6d/ladder.csv`, `data/lab/b6c/raw/*.txt`, `sim/lab/b6c/analyze.py`.
**Driver:** `sim/lab/b6d/stage2/run_stage2.py`, written after this file and implementing it. Where the two differ, this file governs, and the difference is a reported deviation.

---

## 1. Questions

Q1. Do the three quantitative B6C-12 bounds hold with converged σ-solves on G_ref, G_h32, G_h16 and G_r80 at $R_0\in\{24,30,36\}$? The bounds are
$\lvert F_{\rm corr}/F_N-1\rvert\le1\%$, $\lvert F_{\rm raw}/F_{\rm mono,trunc}-1\rvert\le1.1\%$ and $\lvert D_1/F_{\rm corr}-1\rvert\le1.9\%$.

Q2. Does any B6c test outcome flip between cap 5000 and converged on this grid set? The tests are (a1), (a3) including the $h$-Richardson estimate, (b), (c) with $T(R_0)$ recomputed, and (a2) restricted to the grids run. How is review finding F1 classified?

Q3. Does the observed $h$-order $p$ of $E^Q_{\rm int}$, $D_1$, $D_1/F_{\rm corr}$ and $F_{\rm corr}$ become defined once the solver is converged (HYPOTHESIS B6C-07)?

**Scope (N3).** All answers concern one configuration only: the in-phase S1+S1 constrained adiabatic superposition of the M-FLS model, with only σ relaxed. They hold on these axisymmetric finite-difference grids, with the origin-centred Robin σ boundary and the analytic exterior tail, and with this SOR solver. Nothing here concerns gravity, a continuum force law, other configurations or model classes, or the foundational Dynamic-Space Hypothesis.

## 2. Grids, solves and caps

The grids are taken verbatim from B6c (raw `GRID` lines). They are passed to the stage-1 binary in `one` mode as `ID Lrho Lz h`, formatted with `%g`.

| Grid | $L_\rho$ | $L_z$ | $h$ | $N_r\times N_z$ | Role |
|---|---|---|---|---|---|
| G_ref | 64 | 80 | 0.25 | 256×641 | binding |
| G_h32 | 64 | 80 | 0.32 | 200×501 | binding |
| G_h16 | 64 | 80 | 0.16 | 400×1001 | binding |
| G_r80 | 80 | 80 | 0.25 | 320×641 | binding |
| G_r52 | 52 | 80 | 0.25 | 208×641 | secondary |
| G_z60 | 64 | 60 | 0.25 | 256×481 | secondary |

**Solve set per grid.** `single0` plus `two` at $R\in\{R_0-1,R_0,R_0+1\}$ for $R_0\in\{24,30,36\}$. That is 10 solves per grid. For G_ref, the single0 solve and the pairs at $R\in\{29,30,31,35,36,37\}$ are the stage-1 converged rows in `data/lab/b6d/ladder.csv` (phase `ladder`, cap 1000000). They are reused because the regression gate (§3) re-derives the $R_0=30$ part bit-for-bit. Only $R\in\{23,24,25\}$ is newly run on G_ref.

**Caps.** Each ladder solve uses `max_iter` $=10^6$, tol $=10^{-11}$ and checkpoints `5000,1000000`. The cap-5000 checkpoint is the "capped" value, and the final checkpoint is the "converged" value. "Converged" means `converged=1`, i.e. max-update $<10^{-11}$ in the stage-1 sense. Discretization and box errors are not addressed.

**Pilot reuse.** The pilot (§4) is the G_h16 single0 solve with exactly the ladder arguments. Its output **is** the G_h16 single0 ladder cell and is not rerun.

## 3. Regression gate (before the pilot)

The binary is built from the unchanged source with `g++ -O3 -std=c++17 -Wall` into `$LAB_SCRATCH`.

- **G1:** `one G_ref 64 80 0.25 {single0 0 | two 29 | two 30 | two 31} 1000000 1e-11 5000,1000000`. Every CK field except `wall_s`, at both checkpoints, must equal, as a string, the stage-1 `ladder` rows with the same (kind, R, cap) in `data/lab/b6d/ladder.csv`.
- **G2:** `one G_h16 64 80 0.16 two 30 5000 1e-11 5000`. Its cap-5000 payload (the 30 B6c `ROW` fields `kind`…`solver_conv`, i.e. all except `wall_s`) must equal, as strings, the `ROW,two,…,R=30` line in `data/lab/b6c/raw/G_h16.txt`.
- If G1 or G2 fails, the outcome is **UNCERTIFIED**. No converged verdict is interpreted, and the verdict script prints UNCERTIFIED in place of every verdict.

An additional, non-gating consistency check: every ladder cap-5000 checkpoint on every grid is compared with the corresponding B6c raw `ROW` (30 fields). Mismatches are reported.

## 4. Pilot, projection and GO rule

The pilot is the G_h16 single0 solve (§2), timed as wall time $t_p$ in seconds.

Projected binding makespan:
$$T_{\rm proj}=S\,\kappa\,t_p\sum_{c}\Big\lceil \tfrac{n_c}{4}\Big\rceil\,\frac{N_c}{N_{h16}},$$
with $S=1.5$ (safety factor) and $\kappa=1.5$ (contention factor for 4 concurrent processes). The sum runs over the binding commands $c$. $n_c$ is the number of solves in command $c$, $N_c$ is the cell count of its grid, and $N_{h16}=400\cdot1001$. The binding commands are:

1. G_h32: 10 solves.
2. G_h16, $R_0=24$: 3 solves.
3. G_h16, $R_0=30$: 3 solves.
4. G_h16, $R_0=36$: 3 solves.
5. G_r80: 10 solves.
6. G_ref, $R_0=24$: 3 solves.

The cell-linear scaling assumes that no solve on another grid needs more iterations than the G_h16 single0. The safety factor covers violations of that assumption. The pilot's own time is counted in the compute total, not in $T_{\rm proj}$.

**GO** if $T_{\rm proj}\le1500$ s: run all six commands in the order above.
**Otherwise (PARTIAL-GO):** run commands in the priority order G_h32, then G_h16 ($R_0$=24, 30, 36), then G_r80, then G_ref $R_0=24$. Before each command, re-project its own cost with the same formula. Run it only if the compute already used plus its projection stays $\le1800$ s. Every unrun cell is **NOT-RUN (operational)**.

The decision, $t_p$, $T_{\rm proj}$ and a UTC timestamp are written to `data/lab/b6d/stage2/pilot.csv` before the first ladder command.

## 5. Time rules

- Each command is a foreground process with a hard wall cap of **520 s**, below the 540 s limit. On expiry, running solves are killed. Their cells are **NOT-DETERMINED (operational: timed out)** unless the final checkpoint was printed.
- At most 4 concurrent solver processes. No background batches, no polling across turns.
- **Compute total:** the sum of the wall times of all commands that run the binary (gate, pilot, ladder, secondary) must be $\le1800$ s.
- **Secondary grids** G_r52, then G_z60 (10 solves each, one command each) run only if two conditions hold. First, the compute used after the binding ladder is $\le1200$ s, i.e. at least 600 s remain. Second, the projection of the secondary command (same formula) fits in the remainder. A third, operational condition applies: at least 15 min of the 60-min agent invocation must remain at the decision. Secondary results are labelled **secondary** and do not enter any binding verdict (§6–§8), except the F1 classification, which concerns G_r52 by definition (§7).

## 6. Definitions (verbatim from B6c PLAN §2/§5 and `sim/lab/b6c/analyze.py`; restated, not changed)

- $E_1,Q_1$: the single0 solve on the same grid at the same checkpoint.
- $F_N(R_0)=-E_1^2/(4\pi R_0^2)$.
- $F_{\rm corr}$: the printed `F_ext`. $F_{\rm raw}$: the printed `F_raw`.
- $F_{\rm mono,trunc}=\texttt{tail}(R_0,0)-\texttt{tail}(R_0,L_r)$, with $C$ the S1 `C_1d` value.
- $E^Q_{\rm int}(R)=[E_{\rm tot}-2E_1]-(1-C/R)\,\omega\,[Q_{\rm tot}-2Q_1]$.
- $D_1(R_0)=-[E^Q_{\rm int}(R_0+1)-E^Q_{\rm int}(R_0-1)]/2$.
- $X_1=F_{\rm corr}/F_N$, $X_2=F_{\rm raw}/F_{\rm mono,trunc}$, $X_3=D_1/F_{\rm corr}$.

**Tests**, evaluated separately at cap 5000 and at converged, on the grids run:

| Test | Cell condition |
|---|---|
| (a1) | $F_{\rm corr}<0$ and $D_1<0$, per grid × $R_0$ |
| (a2, restricted) | per $R_0$, over the binding grids run: $\max\lvert F_{\rm corr}\rvert/\min\lvert F_{\rm corr}\rvert-1\le2\%$ |
| (a3) | per grid × $R_0$: $\lvert X_1-1\rvert\le2\%$; per $R_0$, the $h$-Richardson value from (G_h32, G_ref, G_h16). It uses `order_p` if that is defined and $0<p<8$, else $p=2$. Pass if $\lvert X_1^{\rm Rich}-1\rvert\le2\%$ |
| (b) | per grid × $R_0$: $\lvert X_2-1\rvert\le2\%$ |
| (c) | per grid × $R_0$: $\lvert X_3-1\rvert\le T(R_0)$, with $T(R_0)=\max(2\%,2s)$ and $s=\mathrm{hypot}(\delta_F,\delta_D)$. Here $\delta_F=\max_{g\in\{h32,h16\}}\lvert F_{\rm corr}^g/F_{\rm corr}^{\rm ref}-1\rvert$, and $\delta_D$ is the same for $D_1$. $T$ is recomputed **at each checkpoint** from that checkpoint's values |

A cell **flips** if its pass/fail differs between cap 5000 and converged. A test **flips at aggregate level** if the conjunction over its cells on the grids run differs.

## 7. Verdicts

**Cell status.** A grid × $R_0$ cell is *converged* if all four solves entering it are `converged=1` at the final checkpoint. These are single0 and the pairs at $R_0\pm1$ and $R_0$; for $h$-Richardson and (c), all grids involved. If a solve is unconverged but has a final checkpoint, the geometric-tail bound on the remaining change of $X_k$ is
$r_k=\lvert\Delta_k(5000)\rvert\,q/(1-q)$ pp, with $q=\rho^{\,n_{\rm ref}-5000}$. Here $\rho$ is the maximum `rho1` and $n_{\rm ref}$ the minimum `n` over the unconverged solves of the cell. $r_k=\infty$ if $\rho\notin(0,1)$. Missing solves make the cell **NOT-RUN (operational)**.

**(i) B6C-12 bounds** ($B_1=1\%$, $B_2=1.1\%$, $B_3=1.9\%$; value $v=100\lvert X_k-1\rvert$, converged):
- Cell: **HOLDS** if $v+r_k\le B_k$; **EXCEEDED** if $v-r_k>B_k$; else **NOT-DETERMINED**. For converged cells $r_k=0$. NOT-RUN cells are NOT-DETERMINED (operational).
- Per bound: **BOUND-HOLDS** if all 12 binding cells HOLD; **BOUND-EXCEEDED** if any cell is EXCEEDED; else **NOT-DETERMINED**.
- Report the maximum $v$ over cells, its location and the margin $B_k-v$ (pp).

**(ii) Flip table.** Per test, per cell and per aggregate: capped outcome, converged outcome, flip yes/no. A converged outcome counts only for converged cells. Otherwise it is "NOT-DETERMINED" and no flip is asserted.

**F1** (review record t1130-15b529, r0-claude-inv48: "with a converged sigma solver (a3) at G_r52, R0 = 36 becomes 2.0065% and fails"):
- **CONFIRMED** if the secondary G_r52 cell at $R_0=36$ is converged and $\lvert X_1-1\rvert>2\%$.
- **REFUTED** if it is converged and $\le2\%$.
- **NOT-DETERMINED** if G_r52 was not run or the cell is not converged.

Also reported, and not used for the F1 classification: test (a) at $R_0=36$ over the binding grids, capped vs converged.

**(iii) B6C-07.** $p$ = `order_p` from `sim/lab/b6c/analyze.py` (unequal spacing 0.32, 0.25, 0.16, bisection on $(10^{-6},8)$, None if undefined). It is computed for $E^Q_{\rm int}(R_0)$, $D_1$, $D_1/F_{\rm corr}$ and $F_{\rm corr}$ at each $R_0$, both capped and converged.
- **SUPPORTED:** $p$ is defined for all four quantities at every $R_0$, and every (G_h32, G_ref, G_h16) cell is converged.
- **NOT-SUPPORTED:** $p$ is still undefined for at least one quantity at an $R_0$ whose three $h$-cells are all converged.
- **PARTIAL:** any other case, e.g. some $R_0$ not converged or not run while all converged ones are defined.

**Discriminating control.** The ladder is *discriminating* if two conditions hold on at least one binding grid × $R_0$ cell. First, $\max_k\lvert\Delta_k(5000)\rvert\ge0.01$ pp. Second, every solve of that cell has `res_max` at cap 5000 strictly larger than at the final checkpoint. Otherwise the ladder is declared **non-discriminating**, and every "no flip" is reported with that qualifier.

## 8. Outputs

`data/lab/b6d/stage2/`:
- `gate.csv`, `pilot.csv`, `ladder.csv` (cap-5000 and final rows only), `verdict.csv`, `horder.csv`, `timing.csv`, `summary.txt`, `SHA256SUMS.txt`.

Raw logs stay in `$LAB_SCRATCH/b6d2/raw`.

## 9. What would count as failure of this stage

- The gate fails (UNCERTIFIED).
- A command exceeds 540 s.
- The compute total exceeds 1800 s.
- This file changes after freezing.
- Any threshold or definition here is altered after a stage-2 number is seen.
