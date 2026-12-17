# Independent Cross-Provider Verification Protocol — B6d Stages 2c and 2d (`t1217-ccc35d`)

- **Status:** Frozen when its SHA-256 digest over LF bytes is written to [`PREREG_XVERIFY.sha256.txt`](PREREG_XVERIFY.sha256.txt). That happens **before** any recomputation script is written or executed, and before any solver binary is built or run. This file is not edited after freezing; any subsequent adjustment must be logged as a dated deviation in `VERIFICATION.md`.
- **Role / Provider:** Research author (independent cross-provider verification of Claude-authored B6d stage 2c and stage 2d results).
- **Task:** `.lab/TASK.json` (Track B, `t1217-ccc35d`).
- **Workspace freeze-timing disclosure:** `[MODEL_ASSUMPTION]` The sanitized workspace has no Git history, so freeze-before-compute timing is self-attested through `PREREG_XVERIFY.sha256.txt` and execution timestamps. This limitation is disclosed and is not a reason to withhold any check.

---

## 1. Question Restated

Do the committed B6d stage-2c and stage-2d results cited by the publication drafts—register entries **B6D-21 through B6D-37** (the two-centre re-scoring of the B6c tests and F1 cell, the joint $(L,h)$ limit verdict `UNDECIDED` for $X_3$ at $R_0=24$ with two-centre $1.9194 \pm 0.0303$ pp and origin-centred $1.9234 \pm 0.0951$ pp, the `BC-CONSISTENT-LIMIT` comparison, the inadmissible descriptive $X_1$/$X_2$ extrapolations, the stage-2b manifest line-ending derivation, and the post hoc $O(L^{-5})$/$O(L^{-4})$ derivation B6D-35)—survive an independent re-implementation of their frozen rules from the preregistration text and a premise-by-premise re-derivation from the committed data? Does any draft passage citing these entries (`TECHNICAL_REPORT.md` §4.5, §7.2, §7.3, §8 rows citing B6D-21..37, §11; `POPULAR_SCIENCE_ARTICLE.md` §5) overstate or contradict them?

**Scope (`[MODEL_ASSUMPTION]`, N3):** Every numerical and analytical statement in this verification concerns exclusively the in-phase S1+S1 constrained adiabatic M-FLS superposition with only $\sigma$ relaxed, on the tested finite axisymmetric grids, under the red-black SOR max-update stopping rule, the analytic two-monopole exterior tail in $F_{\rm corr}$, and the two computational Robin exterior conditions (`origin` and `two`, neither designated correct). Nothing is extrapolated to stationary two-body dynamics, gravity, other model classes, or the foundational Dynamic-Space Hypothesis. The verifier certifies or refutes committed claims against frozen rules; it never relabels a verdict of record or alters any frozen threshold, admissibility interval, or artifact of record.

---

## 2. Independence & Non-Mutation Rules

1. **Clean-room re-implementation:** The verification scripts under `sim/lab/b6d/xverify_stage2cd_t1217-ccc35d/` are written strictly from `PREREG_STAGE2.md` §6, `B6c/PLAN.md` §2/§5/A1, `PREREG_STAGE2C.md` §7–§9, and `PREREG_STAGE2D.md` §2/§4/§6–§7. They neither import, execute, nor copy `sim/lab/b6d/stage2c/run_stage2c.py`, `sim/lab/b6d/stage2d/run_stage2d.py`, or any earlier stage driver. The author does not inspect `run_stage2c.py` or `run_stage2d.py`.
2. **Read-only artifacts of record:** No edits are made to the drafts, `CLAIMS_REGISTER.md`, the original stage-2a/2b/2c/2d preregistrations, reports, data, manifests, or drivers, the solver source, or any frozen/historical file.
3. **Write scope:** All durable outputs are written solely under `research/track-b/B6d-two-body-solver-control/xverify-stage2cd-t1217-ccc35d/`, `sim/lab/b6d/xverify_stage2cd_t1217-ccc35d/`, and `data/lab/b6d/xverify_stage2cd_t1217-ccc35d/`. All temporary binaries, build outputs, and `make verify` scratch copies go into `$LAB_SCRATCH` (`data/lab/scratch/`). All Python invocations use `python3 -IB` (or `python3 -I` with bytecode disabled) so no `__pycache__` is created anywhere.

---

## 3. Fixed Verdict Vocabulary & Agreement Rules

Every register entry B6D-21 to B6D-37 and derivation item W3 receives exactly one verdict from the fixed 5-value vocabulary:

- `CONFIRMED`: Independent recomputation / re-derivation matches all stated numbers, categories, and premises within the agreement rules below, with no substantive error or missing premise.
- `CONFIRMED-WITH-CORRECTION`: Core verdict/claim holds, but a minor numerical rounding discrepancy, wording imprecision, or non-fatal qualification error is identified and documented.
- `MISSING-PREMISE`: A derivation or claim relies on one or more unstated or unverified premises required for the stated conclusion to follow.
- `ERROR-FOUND`: A substantive mathematical, algorithmic, numerical, or verdict disagreement beyond the agreement rules is demonstrated.
- `NOT_CHECKED`: An item could not be independently checked for an operational reason (e.g., missing raw input, build failure, timeout). An operational failure is never recorded as `ERROR-FOUND`.

**Agreement rules:**

1. **Derived quantities (W1, W2):**
   - Categorical strings (verdicts, admissibility flags `0`/`1`, pass/fail flags, `changed` flags, notes on step type) must match **exactly**.
   - Numerical quantities must agree to the **printed precision** of the committed CSVs (`data/lab/b6d/stage2d/extrapolation.csv`, `data/lab/b6d/stage2c/rescore.csv`, and their `summary.txt` files): formatting the independently recomputed double-precision value with the committed column's format specifier must match the committed string (or differ by at most 1 ULP of the last printed digit at exact half-way rounding boundaries, with any 1-ULP rounding difference explicitly reported). Any discrepancy exceeding 1 ULP of the printed precision is flagged as a disagreement.
2. **Re-executed solver outputs (W5):**
   - Compared against `data/lab/b6d/stage2d/ck_rows.csv` (and `data/lab/b6d/stage2c/ck_rows.csv`) across all 44 solver output fields (`cap` through `S1_C_1d` excluding `wall_s`, i.e., all 42 `CK` fields other than `wall_s` plus `S1_omega` and `S1_C_1d`).
   - Agreement criterion: **exact string equality** OR **relative difference $\le 10^{-9}$** (absolute difference $\le 10^{-12}$ for zero-valued fields such as `z_mid`, `F_tail` on `single0`). Every string difference is disclosed even when within relative $10^{-9}$.
   - Operational failure (build error, non-zero exit, timeout $>120$ s) is recorded as `NOT_CHECKED`.

---

## 4. Verification Work Items (W1–W6)

### W1 — Independent Extrapolation Re-implementation & Synthetic Controls
- **Scripts:** `sim/lab/b6d/xverify_stage2cd_t1217-ccc35d/xverify_extrapolate.py` and `sim/lab/b6d/xverify_stage2cd_t1217-ccc35d/xverify_controls.py` (runnable via `python3 -I`).
- **Inputs:** Committed final-checkpoint rows in `data/lab/b6d/stage2d/ck_rows.csv` (for the 3 stage-2d grids S125_H16, S150_H20, S150_H16), committed stage-2c aggregate rows in `data/lab/b6d/stage2c/ladder.csv` (for the 6 stage-2c grids, cross-checked against `data/lab/b6d/stage2c/ck_rows.csv` and `stage2`/`stage2b` `ladder.csv` where per-solve rows exist), `data/lab/b6d/stage2d/ladder.csv` (cross-checked against recomputed cells), and `u_alg = 1.702e-08` from `data/lab/b6d/stage2c/tolerance.csv` (`SUMMARY` row; treated strictly as a tolerance proxy, not an algebraic-error bound).
- **Rules implemented from `PREREG_STAGE2C.md` §7 and `PREREG_STAGE2D.md` §2/§6:**
  - $h$-step at each $s\in\{1, 1.25, 1.5\}$ on $h=(0.25, 0.20, 0.16)$: $d_1 = x_{0.25}-x_{0.20}$, $d_2 = x_{0.20}-x_{0.16}$. Flat exception: if $|d_1|<10^{-5}$ and $|d_2|<10^{-5}$, admissible with $x_h^\infty = x_{0.16}$ and $u_h = \max(|d_1|, |d_2|)$. Otherwise require $d_1 d_2 > 0$ and bisection solution $p\in(10^{-6}, 8)$ of $(0.25^p-0.20^p)/(0.20^p-0.16^p) = d_1/d_2$ satisfying $p\in[0.5, 4]$. If admissible, $x_h^\infty = x_{0.16} + (x_{0.16}-x_{0.20})/((0.20/0.16)^p - 1)$ and $u_h(s) = |x_h^\infty - x_{0.16}|$.
  - $L$-step on $1/s = (1, 0.8, 2/3)$: same three-point rule with $q\in(10^{-6}, 8)$ and admissibility $q\in[0.5, 6]$, same flat exception ($<10^{-5}$), $x^\infty = x_h^\infty(1.5) + (x_h^\infty(1.5)-x_h^\infty(1.25))/((0.8/(2/3))^q - 1)$, $u_L = |x^\infty - x_h^\infty(1.5)|$.
  - Uncertainty: $U_c = \max_s u_h(s) + u_L + u_{\rm alg}$ (linear sum; $u_{\rm alg}=0$ for descriptive $X_1, X_2$).
  - Verdicts (in pp, $v_c = 100|x_c^\infty - 1|$, $U_c^{\rm pp} = 100 U_c$, bound $1.9$ pp): `BOUND-HOLDS-IN-LIMIT`, `BOUND-FAILS-IN-LIMIT`, `NOT-EXTRAPOLABLE`, `UNDECIDED`; BC comparison: `BC-CONSISTENT-LIMIT` iff $|x_{\rm tc}^\infty - x_{\rm or}^\infty| \le U_{\rm tc} + U_{\rm or}$, else `BC-INCONSISTENT-LIMIT`, or `BC-NOT-DETERMINED`; ratio $|\Delta|/(U_{\rm tc}+U_{\rm or})$.
  - Descriptive fallback for inadmissible $X_1, X_2$: S150_H16 value and full span $\max-\min$ of all 9 values.
- **Outputs:** `data/lab/b6d/xverify_stage2cd_t1217-ccc35d/extrapolation_recomputed.csv` (every recomputed field alongside committed `stage2d/extrapolation.csv` values and diffs), plus comparison against `stage2d/summary.txt`.
- **W1 Controls (`xverify_controls.py` → `data/lab/b6d/xverify_stage2cd_t1217-ccc35d/controls.csv`):**
  - Pre-registered synthetic ladders **C1–C4** (`PREREG_STAGE2C.md` §9): $x(h,s)=x^\infty+0.005h^2+0.001s^{-2}$, $u_{\rm alg}=0$.
  - Verifier-specific negative controls:
    - **V-N1a (synthetic shifted failure):** $x^\infty_{\rm tc} = x^\infty_{\rm or} = 1.0210$, $a=0.005, b=0.001$, $u_{\rm alg}=0$ ($v_c - U_c = 2.1000 - 0.0572 = 2.0428 > 1.9$ for both) $\Rightarrow$ must yield `BOUND-FAILS-IN-LIMIT` and `BC-CONSISTENT-LIMIT`.
    - **V-N1b (empirical shifted failure):** committed stage-2d $X_3$ ladder uniformly shifted by $+0.0015$ ($+0.15$ pp) for both conditions (so $v_{\rm tc}-U_{\rm tc} \approx 2.0391 > 1.9$ and $v_{\rm or}-U_{\rm or} \approx 1.9783 > 1.9$) $\Rightarrow$ must yield `BOUND-FAILS-IN-LIMIT` and `BC-CONSISTENT-LIMIT`.
    - **V-N2 (straddling borderline):** $x^\infty_{\rm tc} = x^\infty_{\rm or} = 1.0192$, $a=0.005, b=0.001$, $u_{\rm alg}=0$ $\Rightarrow$ must yield `UNDECIDED` and `BC-CONSISTENT-LIMIT`.
    - **V-N3 (flat-exception trigger):** $x^\infty = 1.0150$, $a=10^{-5}$, $b=10^{-5}$ (so $|d_1|,|d_2|<10^{-5}$ on all steps) $\Rightarrow$ must trigger flat exception and yield `BOUND-HOLDS-IN-LIMIT`.
    - **V-N4 (out-of-range order):** $x(h,s) = 1.0150 + 0.5 h^5 + 0.001 s^{-2}$ ($p=5.0 \notin [0.5, 4]$) $\Rightarrow$ must yield `NOT-EXTRAPOLABLE` and `BC-NOT-DETERMINED`.

### W2 — Independent Stage-2c B6c & F1 Re-scoring
- **Script:** `sim/lab/b6d/xverify_stage2cd_t1217-ccc35d/xverify_rescore.py` (runnable via `python3 -I`).
- **Inputs:** Final-checkpoint (`cap=1000000`) converged rows of `data/lab/b6d/stage2/ladder.csv` (origin-centred) and `data/lab/b6d/stage2b/ladder.csv` (two-centre) on the six-grid retest set `{G_ref, G_h32, G_h16, G_r80, G_r52, G_z60}` at $R_0 \in \{24, 30, 36\}$.
- **Rules implemented from `PREREG_STAGE2.md` §6, `B6c/PLAN.md` §2/§5/A1, and `PREREG_STAGE2C.md` §8:**
  - Exact estimators $F_N$, $F_{\rm corr}$, $F_{\rm raw}$, $F_{\rm mono,trunc}$, $E^Q_{\rm int}$, $D_1$, $X_1$, $X_2$, $X_3$.
  - Tests (a1), (a2) (magnitude spread $\max|F_{\rm corr}|/\min|F_{\rm corr}|-1 \le 2\%$ across all 6 grids per $R_0$), (a3) (all cells + $h$-Richardson of the ratio $X_1$ on $h=(0.32, 0.25, 0.16)$ using observed $p\in(0,8)$ else $p=2$), test (a) = (a1)$\wedge$(a2)$\wedge$(a3), (b), (c) (with $T(R_0)=\max(2\%, 2s(R_0))$ recomputed from G_h32, G_ref, G_h16), strict-2% (c), and F1 cell (`G_r52`, $R_0=36$).
  - Origin control check: must reproduce registered F1 $|X_1-1| = 2.0065\%$.
- **Output:** `data/lab/b6d/xverify_stage2cd_t1217-ccc35d/rescore_recomputed.csv` comparing every recomputed row and aggregate verdict with `data/lab/b6d/stage2c/rescore.csv` and `summary.txt` (covering B6D-21 to B6D-24, including F1 $X_1-1 = -0.2402\%$).

### W3 — Premise-by-Premise Audit of B6D-35 (`REPORT_STAGE2D.md` §6.3)
- Independent mathematical audit of every step and premise in `REPORT_STAGE2D.md` §6.3 and register entry B6D-35:
  1. Solver continuum Robin form $B=\partial_n+\kappa$ vs discrete stencil in `sim/lab/b6d/stage2b/e7_two_body_b6d_bc2.cpp` (`bc_alpha_lat`, `bc_alpha_ax`, lines 266–336).
  2. Energy identity D1 (`E_int_pot + E_sig_exact`) directly from solver lines 421–422 / 590–591.
  3. Weighted flux identity $2\delta E = \oint_{\partial\Omega} (\varphi - e) G \, dS$ and exterior cancellation $\oint_{\partial\Omega} \Phi G \, dS = 0$ (checked both analytically via Green's second identity—noting regularity/corner behavior on the finite cylinder—and via an independent numerical quadrature check in `xverify_controls.py` or a dedicated check).
  4. Monopole subtraction and $O(L^{-5})$ upper-order scaling for $\delta E$ and $\delta D_1$.
  5. Central (near-source) response $E(0)=0$ / $E(z_A)=E(z_B)=0$ and $O(L^{-5})$ uniform-mode force response.
  6. Boundary-scale midplane stress $\delta F_{\rm raw} = -4\pi C' Q L^{-4} k + O(L^{-5})$ under P8 and N4, checking all explicit and implicit premises (including asymptotic matching between inner $O(R)$ and outer $O(L)$ regions, cylindrical corner regularity of $\hat e$, linearity/homogeneity of the scaled Robin problem, and continuum-vs-discrete $h\to 0$ commute assumption P5).
  7. Tail-charge $O(L^{-2})$ term under N2.
- Assign one fixed-vocabulary verdict to B6D-35 and name every missing or unstated premise explicitly.

### W4 — Read-Only Manifest Verification
- **Script:** `sim/lab/b6d/xverify_stage2cd_t1217-ccc35d/xverify_manifests.py` (runnable via `python3 -I`).
- **Scope:** Verify every entry in `data/lab/b6d/stage2c/SHA256SUMS.txt` (12 files) and `data/lab/b6d/stage2d/SHA256SUMS.txt` (16 files) against delivered bytes, both raw and LF-normalised (plus CRLF-normalised diagnostic). Also verify the 9 data files in `data/lab/b6d/stage2b/SHA256SUMS.txt` (raw, LF-normalised, CRLF-normalised) to independently verify B6D-26.
- **Output:** `data/lab/b6d/xverify_stage2cd_t1217-ccc35d/manifest_check.csv`. Original manifests are not modified.

### W5 — Bounded Confirmatory Re-Execution (Optional, Foreground, Capped)
- **Script:** `sim/lab/b6d/xverify_stage2cd_t1217-ccc35d/xverify_reexec.py` (runnable via `python3 -I`).
- **Solver:** Verify SHA-256 of unmodified `sim/lab/b6d/stage2b/e7_two_body_b6d_bc2.cpp` against `6e55f910…72f5`. Compile with `g++ -O3 -std=c++17 -Wall` into `$LAB_SCRATCH/xverify_stage2cd/bin/e7_two_body_b6d_bc2`.
- **Selected solves (4 of 8 stage-2d gate solves, S125_H25, $L_\rho=80, L_z=100, h=0.25$, `max_iter=1000000`, `tol=1e-11`, checkpoints `5000,1000000`):**
  1. `S125_H25__single0_0__two__tol1e-11` (`bc=two`)
  2. `S125_H25__two_24__two__tol1e-11` (`bc=two`)
  3. `S125_H25__single0_0__origin__tol1e-11` (`bc=origin`)
  4. `S125_H25__two_24__origin__tol1e-11` (`bc=origin`)
- **Caps:** Each solve runs sequentially in the foreground with a hard timeout of **120 s**, and aggregate re-execution wall time is capped at **300 s**.
- **Comparison:** All 44 final-checkpoint solver output fields (`cap` through `S1_C_1d` excluding `wall_s`) compared against `data/lab/b6d/stage2d/ck_rows.csv` (and `stage2c/ck_rows.csv`) as exact strings and by relative difference ($\le 10^{-9}$).
- **Output:** `data/lab/b6d/xverify_stage2cd_t1217-ccc35d/reexec.csv`.

### W6 — Per-Claim Verdicts (B6D-21..37), Draft Mismatch Audit & Post Hoc Margin Analysis
- **Per-claim table (`verdicts.csv` and `VERIFICATION.md`):** 17 rows covering B6D-21 through B6D-37, each with fixed-vocabulary verdict, exact register citation, independent verification evidence lines, and any correction/missing premise.
- **Draft mismatch audit:** Line-by-line check of `TECHNICAL_REPORT.md` §4.5, §7.2, §7.3, §8 (all rows citing B6D-21..37), and §11, and `POPULAR_SCIENCE_ARTICLE.md` §5, listing every overstatement, stale statement, or contradiction against B6D-21..37. Drafts and register are not edited.
- **Post hoc, non-binding descriptive margin & order self-consistency analysis:**
  - Compute the minimum change in $U_c$ (at fixed $x_c^\infty$) and in $x_c^\infty$ (at fixed $U_c$) required to flip each condition's X3 sub-verdict (`UNDECIDED` $\to$ `BOUND-FAILS-IN-LIMIT` or `BOUND-HOLDS-IN-LIMIT`) and the joint verdict.
  - Examine whether the fitted orders $p(s)$ (2.617, 2.270, 2.142 for `tc`; 2.545, 2.256, 2.138 for `or`) and $q$ (1.949 for `tc`; 3.992 for `or`) are self-consistent with a single-power asymptotic regime (including Richardson sensitivity to fixed canonical orders $p=2$ and $q\in\{2,3,4\}$ as a purely descriptive diagnostic). Explicitly labelled **post hoc and non-binding**; no verdict of record is changed.

---

## 5. Final Integrity Checks & Deliverables

- Generate `data/lab/b6d/xverify_stage2cd_t1217-ccc35d/SHA256SUMS.txt` (LF line endings, repository-root relative paths) covering all committed data files in that directory, and verify with `shasum -a 256 -c`.
- Run `make verify` in a clean scratch copy of the workspace (`$LAB_SCRATCH/repo_copy`) so no build artifacts are written outside `scope_paths`, and record its exact summary line in `VERIFICATION.md`.
- Confirm every substantive statement in `VERIFICATION.md` carries one of the seven epistemic classification labels and N3 scope, and include a filled model-assumptions register per `docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md` §3.
