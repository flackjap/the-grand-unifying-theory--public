# B4k step 3b — pre-registration (three $h=0.1$, $r_{\max}=60$ settings, N=599; pre-registered exact bracket at $(0.474,0.1,60)$)

> **Written:** 2026-12-10, starting about 10:41 UTC. At that time **no step-3b setting had been exported, assembled, factorized or passed to `dgeev`**, the (0.474, 0.1, 60) re-export had not been made, and `sim/lab/b4k/run_step3b.sh` had not been run. `certify_step3b.py` and `run_step3b.sh` were written before this file (code only; the only thing executed was an import check that printed the frozen step-3a row (0.474, 60.0) and the two bracket end points computed from it, see S5). This file is not edited after its SHA256 is recorded in `run_step3b.sh`. Deviations go to REPORT_STEP3B.md §Deviations.
> **Scope.** Finite real matrices only: the B4s discrete $l=0$ pencil $(K_0,G)$ assembled by the unmodified B4s code at the settings below. Nothing here concerns the continuum, $l\ge1$, nonlinear or orbital stability, other models, or the foundational hypothesis.

## S0. What was known when this was written (disclosure)

1. **Read before writing:** `.lab/TASK.json`; `PREREG_STEP3.md` (all of it); `data/lab/b4k/step3/{results.csv,checks.csv,summary.txt,SHA256SUMS.txt,bracket.csv}`; `data/lab/b4k/audit/dual_tolerance.csv`; `B4S_CONSISTENCY_AUDIT.md` (grep for coverage lines only); `certify_step3.py` (all), `run_step3.sh`, and the parts of `certify_step2.py` defining `peval`, `bracket_jobs`, `bracket_summary`, `dyadic_out`, `half_ulp_printed`, `BRACKET`, `LAM_BITS`, `WORKERS`, `START_CUT_S`, `KILL_AT_S`.
2. **Step-3a results (final, not re-adjudicated):** INDEX-ZERO-PROVEN at all five step-3a settings; **rule (a) FAIL at 4 of 5**, including **(0.474, 0.1, 60)**: exact $n(K_0^{\rm fl})=1$, certified nonsingular, but `dgeev`$(A)$ returned a conjugate pair $6.0194\times10^{-14}\pm1.2239\times10^{-7}i$ (no eigenvalue with `WI`$=0$, `WR`$>0$). The first-order prediction there is REAL, $|\lambda|\approx6.187740\times10^{-8}$. At the three N=399 FAIL settings, the post-hoc exact brackets (factor 1.01) certified a unique positive real eigenvalue within $\pm1\%$ of the prediction, and the `dgeev` magnitude lay outside the interval each time. The step-3a export SHA256 at (0.474,0.1,60) is `8f842b77…5aa5`; its `dgeev` file SHA256 is `fa36d167…e22e`.
3. **Stored B4s rows read** (`data/lab/b4s/spectrum_summary.csv`, $l=0$, $h=0.1$, $r_{\max}=60$; `r2_checks.txt` lines for the same settings):

| # | $\omega$ | max_re | im_at_max_re | zero1_abs | zero2_abs | third_abs | n_neg_K | minK | minK2 | minK3 | stored split type (rule (c)) | $S_{\rm dir}$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.30 | **1.320615e−07** | 0 | 1.320615e−07 | 1.320616e−07 | 5.225773e−02 | 1 | −4.686324e−02 | +1.375984e−13 | 3.676391e−03 | REAL | −1360.186342 |
| 2 | 0.70 | 7.811810e−08 | 0 | 7.811809e−08 | 7.811810e−08 | 5.233201e−02 | 2 | −1.749312e−01 | −6.773710e−14 | 3.112488e−03 | REAL | −101.648833 |
| 3 | 0.90 | 1.148778e−13 | 1.221647e+01 | 4.646556e−08 | 4.646556e−08 | 4.297826e−02 | 1 | −1.010996e−01 | +1.360315e−13 | 3.197629e−03 | IMAG | −75.667710 |

   Row 1 holds the B4S-03 maximum (largest archived $l=0$ real part in the B4s verdict set, 1.32e−7). All three rows are "consistent-with-0" under S4 (max_re $\le10^{-6}$, cluster $\le10^{-5}$, third $>10^{-5}$). Parity remarks (from stored numbers, before computing): row 1 has no stored parity conflict (odd count, real pair); row 2 has the row-4-type conflict of step 3a (even stored count, real pair); row 3 has the rows-1–3-type conflict (odd stored count, imaginary pair). The minK print-resolution tolerances (S3) are $1.5\times10^{-8}$ (row 1, exponent −2) and $6\times10^{-8}$ (rows 2, 3, exponent −1).
4. **Pre-stated outcome classes** (each certified setting is placed in exactly one): (P1) exact $n(K_0^{\rm fl})$ odd, certified nonsingular, `dgeev`$(A)$ has ≥1 eigenvalue with `WI`$=0$, `WR`$>0$ → rule (a) PASS; (P2) $n$ odd, none → **rule (a) FAIL** (counted as FAIL, in the headline, never re-attributed away); (P3) $n$ even → rule (a) N/A, (a′) evaluated; (P4) not certified nonsingular → (a)/(a′) not applicable. Each row also records whether the exact $n$ equals the stored `n_neg_K`.
5. **Timing basis.** Step-3a N=599 certification: 340 s wall under 4-way load; step-3a bracket end-point evaluations at N=399: 118.6–164.6 s; step-3a whole command 643 s. At the time of writing the machine load average was ≈4.8 (other jobs), so timings may be longer than in step 3a.

## S1. Settings

Verdict settings (each receives exactly one of INDEX-ZERO-PROVEN / INDEX-MISMATCH / UNCERTIFIED): #1 $(0.30,0.1,60)$, #2 $(0.70,0.1,60)$, #3 $(0.90,0.1,60)$; $l=0$, N=599, dim $K_0=1797$. The bracket setting $(0.474,0.1,60)$ is **not** re-certified and gets no new verdict; its step-3a verdict stands. Regression setting for gate G2: $(0.70,0.2,40)$ (step 2), unchanged.

## S2–S4. Certification, consistency checks, verdict mapping

**Copied unchanged from PREREG_STEP3 §S2, §S3, §S4**, and implemented by calling `certify_step3.py one` (unchanged) per setting: exporter checks; block structure $K_0=K_{UW}\oplus K_{VV}$; Bareiss inertias at $s\in\{-\tau,0,+\tau\}$, $\tau=10^{-8}$; bordered-Bareiss exact $S$; $\eta\le\tau/2$; $P=n(K_{UW})-[S<0]$; S3 consistency checks (bg_Q, bg_C $\le10^{-7}$; $S_{\rm dir}$ relative $\le10^{-6}$; minK, minK3 within half a printed unit plus $10^{-8}$, binding; step-1 rule $10^{-8}$ reported as secondary); S4 verdict mapping with zero cluster $10^{-5}$, ambiguity $(10^{-5},10^{-3})$, stored tolerance $10^{-6}$, resolved $10^{-3}$. Binding gate inputs, as in step 3a: synthetic control batch A PASS, G1 PASS, G2 PASS (same code, same seeds). **Dual-tolerance reporting:** each verdict row is also reported in `dual_tolerance.csv` (columns as `data/lab/b4k/audit/dual_tolerance.csv`) under the step-1 rule ($|\Delta{\rm minK}|\le10^{-8}$) and the prospective rule (half a printed unit $+10^{-8}$), side by side, without choosing between them (owner decision OD-005 governs the wording). The binding check in the verdict computation is unchanged from step 3a.

## S5. Floating-pair test and the pre-registered bracket

**Rules (a), (a′), (b), (c)**: copied unchanged from PREREG_STEP3 §S5 (= PREREG_STEP2 §S5); evaluated on each step-3b setting's own exported pair. They never change a verdict.

**Bracket at (0.474, 0.1, 60)** (pre-registered here; in step 3a this kind of bracket was post hoc):
- **Matrix gate.** The setting is re-exported with the unchanged `export_k0` into scratch. The bracket runs **only if** the re-export's SHA256 equals `8f842b77c3b486d5976c9ba6e047e3a664e6c1bd341d8c26897b88f5f99b5aa5`. Otherwise it is **NOT RUN** and the mismatch is reported. The `dgeev` file SHA256 is compared with `fa36d167…e22e` (secondary).
- **Inputs taken from the frozen step-3a row** (valid because the matrix is bit-identical): $n(K_0^{\rm fl})=1$, $K_0^{\rm fl}$ certified nonsingular, predicted magnitude $m=6.187740\times10^{-8}$ (printed value). End points: $\lambda_{\rm lo}=$`dyadic_out`$(m/1.01,\downarrow)=6.126356311142445\times10^{-8}$, $\lambda_{\rm hi}=$`dyadic_out`$(m\cdot1.01,\uparrow)=6.2515027821064\times10^{-8}$ (factor 1.01, 12-bit outward dyadic rounding, as in step 2/3a; these two numbers were printed by the import check before this file was written). **No retries** with other factors or points.
- **Method:** two evaluations `certify_step2.py peval <export> <lam> real` (unchanged), each the exact inertia of $Q(\lambda)$ by Bareiss, giving ${\rm sign}\det Q(\lambda)$.
- **Certified statement** (Corollary T0 with $n=1$, nonsingular $\Rightarrow k_r=1$; `bracket_summary` unchanged): if sign det $Q(\lambda_{\rm lo})=-1$ and sign det $Q(\lambda_{\rm hi})=+1$, the exact companion matrix has a **unique positive real eigenvalue in $[\lambda_{\rm lo},\lambda_{\rm hi}]$**; it is then reported whether `dgeev`'s $|\lambda|$ lies inside. Any other sign pattern: "NOT certified" (no conclusion about location; T0 still forces $k_r=1$).
- **Pencil self-test** (`certify_step2.pencil_selftest`, unchanged) must PASS, else NOT RUN.
- The bracket changes no verdict and no rule tally. A rule (a) FAIL stays counted as FAIL whatever the bracket shows; the bracket only states whether the FAIL is attributable to floating-point split-type error of `dgeev` on the exact exported matrix.

## S6. Runtime, workers, order

- **One foreground command:** `sh sim/lab/b4k/run_step3b.sh`. Hard cap 1200 s; ≤4 concurrent worker processes (exports, `dgeev`, certifications, bracket evaluations); no new start at elapsed ≥1080 s; termination of any running job at 1170 s. Affected settings: "UNCERTIFIED (NOT RUN, operational)"; affected bracket end points: NOT RUN.
- **Order:** build → SHA256 check of this file → synthetic control → G1 and pencil self-test (in process) → G2 regression (sequential) → export + `dgeev` of (0.474,60) reproduction, then #1, #2, #3 → bracket decision as soon as the reproduction is done → job priority: cert #1 (0.30), bracket lo, bracket hi, cert #2 (0.70), cert #3 (0.90).
- **Bracket projection (binding for starting the bracket):** $T_{\rm br}=1.25\times164.6\ {\rm s}\times(599/399)^{3.5}\approx853$ s per end point; GO iff (elapsed at decision) $+T_{\rm br}\le1080$ s. Otherwise NOT RUN (operational).
- **Rationale for the order (stated, not a rule):** with 4 workers the two end points must run concurrently to fit; cert #3 then starts when the first certification ends (projected ≈ 1.25·340 s after it started), leaving margin to 1170 s. This puts cert #3 at more operational risk than the alternative order; that risk is accepted and disclosed.
- Because the command is longer than the agent tool's 600 s foreground limit, it may be launched with the tool's "run in background" option and awaited **without polling** (one completion notification). This is not a background batch; it is the single command.

## S7. Outputs

`data/lab/b4k/step3b/results.csv` (one row per setting), `checks.csv` (all binding checks, gate rows, export-reproduction row), `dual_tolerance.csv`, `bracket.csv` (result or NOT RUN row with reason), `summary.txt` (VERDICT TALLY, RULE (a)/(a′)/(b)/(c), GATE, BRACKET, RUNTIME lines), `SHA256SUMS.txt` (including uncommitted scratch export and `dgeev` hashes).

## S8. Expectations (HYPOTHESIS; not rules)

- Verdicts: INDEX-ZERO-PROVEN at all three is plausible (all 12 earlier exact targets gave $P=0$). An INDEX-MISMATCH at #1 would contradict the B4s reading at its strongest data point and goes in the headline.
- Exact $n(K_0^{\rm fl})=1$ at all three (all 6 $h=0.1$ exports so far gave 1). Then: #1 and #2 likely (P1) (stored real pair), #3 possibly (P2) (stored imaginary pair) — a rule (a) FAIL.
- Bracket: certified, with `dgeev`'s $1.2239\times10^{-7}$ outside the interval near $6.19\times10^{-8}$, as at the three N=399 settings. If it is NOT certified, the step-3a FAIL at (0.474,0.1,60) stays unattributed.
- Timing: the whole command 800–1100 s; at the current machine load, cert #3 or the bracket may be cut by the cap.
