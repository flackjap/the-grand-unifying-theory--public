# D1 r20 + D2 r27 — closure of review finding B2-R3-02 on B2-19, in wording only (task t1223-6f190a)

Author: Claude (research-author role), 2026-12-23. **UNREVIEWED.** A cross-provider review (Antigravity) is required.
Pre-registration: `PREREG.md`, SHA-256 `e62d6598…f257`, recorded in `PREREG.sha256.txt` before the first publication edit. §0 of the PREREG lists what was already known when it was sealed.

## 1. Question, and success and failure conditions (restated before the work)

Finding B2-R3-02 (`docs/research/review-records/t1129-d71986/r3-codex-inv52.json`) says the B2-19 thresholds are shown rounded to nearest, so the literal "$K<183.8$" allows slightly more than the unrounded 183.799361….
- (1) Recompute the unrounded value behind every threshold token of B2-19 (1.727, 183.8, 67.80, 34.36) and B2-20 (0.210, 1.42), and say for each whether the display is above or below it.
- (2) Do P-reg, P-err, P-pos and P-Lip($K$) imply the claimed exclusion on all of $[0.22,0.95]$ for $K<K_{\max}$?
- (3) Find the smallest wording correction, with no change to any Kind, Status, Reviews or scope cell.

**Success** means four things:
- the recomputation passes controls C1, C1b, C2, C3 and C4 (PREREG §2);
- each token gets a disposition under rules R-1 and R-2;
- the derivation is written out with its premises;
- the corrected wording contains no permissive literal, and the unchanged checker shows no new failure.

**Failure** would be any of: a control failure followed by a correction anyway, an edit to a protected file, or a status change.

## 2. (1) Unrounded thresholds — NUMERICAL_OBSERVATION

Command: `python3 -I sim/lab/d1_r20_b2r302-t1223-6f190a/recompute_thresholds.py data/lab/d1_r20_b2r302-t1223-6f190a`. Output: `thresholds.csv` and `controls.log` in that directory. The script is written from the B2 §5.8 definitions and does not import or copy `sim/lab/b2_analyze.py`.

**Controls** (`controls.log`, `run_compare.log`):
- **C1.** Lines 155, 174, 175 and 176 of `data/lab/b2_summary.txt` all match string for string.
- **C1b.** All 32 r3 $K_{\max}$ rows (lines 142–157 and 161–176) match.
- **C2.** The refine local form at $\varepsilon_\omega=10^{-6}$, $\eta=10^{-2}$ gives `183.799361468816`, equal to the finding's value to its 12 printed decimals.
- **C3, negative control.** Scaling one input slope by 1.001 changes one of lines 174–176, so the match is not vacuous.
- **C4.** Two runs into different directories are byte-identical (`cmp`).

All pass.

| Entry | Token | Test (pool; $\varepsilon_\omega=10^{-6}$; $\eta=10^{-2}$ or $\eta_m=10^{-4}$) | Unrounded | Display − unrounded | Direction | Disposition (PREREG rule) |
|---|---|---|---|---:|---|---|
| B2-19 | 1.727 | $Q'$ sign change, global, refine | 1.7271031683351912 | −1.03e-4 | below | NOT-A-DEFECT (R-1: $K<1.727$ implies $K<U$) |
| B2-19 | 183.8 | $Q'$ sign change, local, refine | 183.79936146881573 | +6.39e-4 | **above** | **CORRECTED** to 183.7 (R-1: floor at 1 decimal) |
| B2-19 | 67.80 | $\omega(p)$ turning, global, refine | 67.80305045663857 | −3.05e-3 | below | NOT-A-DEFECT (R-1) |
| B2-19 | 34.36 | $E/Q=1$ crossing, global, refine | 34.364521107106775 | −4.52e-3 | below | NOT-A-DEFECT (R-1) |
| B2-20 | 0.210 | $Q'$ sign change, global, coarse branch | 0.21004819884439382 | −4.82e-5 | below | NOT-A-DEFECT (R-2: a reported $K_{\max}$, and $U<1$ holds) |
| B2-20 | 1.42 | $\omega(p)$ turning, global, coarse branch | 1.415058012278868 | +4.94e-3 | above | NOT-A-DEFECT (R-2: a nearest rounding of a reported value in a failure statement, not an upper bound on $K$) |

The r2 mapping-row note said the other three B2-19 thresholds "are rounded table values with the same issue". That is wrong for 1.727, 67.80 and 34.36: each is displayed below its unrounded value. The note is corrected by a dated addition.

## 3. (2) Gap-exclusion implication — DERIVATION

**Premises.** All are quoted from `research/track-b/B2_MFLS_BRANCH_CRITERIA.md:324–339`, and none is established.
- **P-reg.** A nodeless solution exists for every $p$ in the analysed range, and $p\mapsto(\omega,Q,E)$ is $C^1$.
- **P-err($\eta,\eta_m$).** At each pool point, the true $Q'$ and $d\omega/d\ln p$ lie within relative $\eta$ of the computed values, and the true $1-E/Q$ lies within absolute $\eta_m$.
- **P-pos($\varepsilon_\omega,\varepsilon_{\ln p}$).** Positions are known to within these margins.
- **P-Lip($K$).** On each analysed gap, the true quantity is Lipschitz with constant $\le K\,L_{\rm obs}$, with $L_{\rm obs}$ taken in the global or the local form.

Notation: the pool points are $p_a<\dots<p_b$ (the chain); $h_i$ and $h^{\ln p}_i$ are the archived widths; $\hat s$, $\hat g$ and $\hat m$ are the computed slope, $d\omega/d\ln p$ and $1-E/Q$.

**L (lemma, elementary).** Let $f$ be Lipschitz with constant $L$ on an interval of length $w$, with $f\ge\ell_x$ and $f\ge\ell_y$ at its ends. Then $\min f\ge\tfrac12(\ell_x+\ell_y-Lw)$, because $f(z)\ge\max\{f(x)-L(z-x),\,f(y)-L(y-z)\}\ge$ the average of the two. So $f>0$ on the interval if $\ell_x+\ell_y>Lw$. B2 states the sign-reversed form. This version needs only lower bounds at the ends, which is what P-err supplies.

**D1 (turning point, in $u=\ln p$).**
1. Take $f=d\omega/du$. By P-err, $\ell_i=(1-\eta)\hat g_i>0$. By P-pos, the true width is at most $h^{\ln p}_i+2\varepsilon_{\ln p}$. The order of the true $u_i$ is that of the solver inputs, since the smallest archived $\Delta\ln p$ in the refine pool is $2.1\times10^{-3}\gg2\varepsilon_{\ln p}$.
2. By P-Lip, $L\le K\max_jL^{(g)}_{{\rm obs},j}$. Lemma L gives $f>0$ on every gap if $K<K_t:=\min_i(1-\eta)(\hat g_i+\hat g_{i+1})/[(h^{\ln p}_i+2\varepsilon_{\ln p})\max_jL^{(g)}_{{\rm obs},j}]$.
3. The recomputed value is $K_t=67.80305045663857$.
4. **Conclusion:** if $K<K_t$, then $\omega(p)$ is strictly increasing on $[p_a,p_b]$. **The implication holds as B2 states it.**

**D2 (coverage).** Under P-pos with $\varepsilon_\omega<3.044\times10^{-4}$, the smaller archived margin of the outer refine points, the true values satisfy $\omega(p_a)<0.22$ and $\omega(p_b)>0.95$. Continuity (P-reg) and the intermediate value theorem then give $\omega([p_a,p_b])\supseteq[0.22,0.95]$. This step does not need monotonicity. With D1, every $\omega\in[0.22,0.95]$ corresponds to exactly one branch point in the analysed range. **Holds** for every tested $\varepsilon_\omega\le10^{-6}$.

**D3 (slope sign change, in $\omega$).**
1. The lemma is applied to $f=-Q'$ as a function of $\omega$ on the true gap $J_i=[\omega(p_i),\omega(p_{i+1})]$, with $\ell_i=(1-\eta)|\hat s_i|$ and $|J_i|\le h_i+2\varepsilon_\omega$.
2. This use needs (i) $Q'$ to be a single-valued function of $\omega$ on $J_i$, and (ii) $J_i$ to be the $\omega$-image of the branch segment $[p_i,p_{i+1}]$. Both hold if $\omega(p)$ is monotone on the segment. Without monotonicity, a turning point inside the segment makes $dQ/d\omega=(dQ/du)/(d\omega/du)$ undefined there, and the segment's $\omega$-image can extend beyond $J_i$.
3. B2's P-reg says "$Q(\omega)$ … Lipschitz on each gap", which presupposes single-valuedness without stating it. B2's coverage paragraph states the monotonicity assumption explicitly and attributes it to the turning-point test.
4. Given monotonicity, the global form holds for $K<K_g=1.7271031683351912$ and the local form for $K<K_l=183.79936146881573$.
5. **Finding F2 (missing premise in B2-19).**
   - With one $K$ for all quantities, monotonicity comes from D1 only for $K<K_t=67.803$.
   - The global slope conclusion is unaffected, since $K_g<K_t$.
   - The local-form conclusion on all of $[0.22,0.95]$ holds for $K<\min(K_l,K_t)=67.803…$, not for $K<183.799…$.
   - The local bound applies only if monotonicity is supplied separately. One way is a separate constant $K'$ for $d\omega/d\ln p$ with $K'<K_t$; another is an explicit monotonicity premise.
   - The B2-19 cell carries neither.
   - This is the second part of the reviewer's requested action ("state the monotonicity premise wherever the frequency-domain bounds are invoked"). It is recorded here, and no axiom is added.

**D4 ($E/Q=1$ crossing).** Take $f=1-E/Q$ on $J_i$, with $\ell_i=\hat m_i-\eta_m$. This also needs monotonicity, as in D3. Then $K<K_e=34.364521107106775$ excludes a crossing on every gap. Since $K_e<K_t$, a single $K$ is enough. **The implication holds**, given D1.

**Local form at the chain ends.** "The gap and its two neighbours" becomes the gap and its one neighbour at the first and last gaps. The B2 output, reproduced by C1b, uses this reading. It is not a defect.

**Summary for (2).** Read with one common $K$ for all quantities:
- the turning-point, global-slope and $E/Q$ implications hold exactly as stated;
- the local-form slope implication holds only up to $K_t$;
- separately from that, the displayed 183.8 is above its unrounded value (finding F1).

## 4. (3) Corrections applied (before → after)

**Finding F3, structural.** The unchanged checker freezes the Claim, Kind, Scope and Source cells of B2-19 and B2-20 byte for byte (R14, R17, R19, R23, R32). Its value map pins 183.8 to the half-unit rounding of `b2_summary.txt:174`, so 183.7 would also fail the data comparison (0.1 > 0.05). An in-memory test of a cell edit added five rule failures. **So the cells cannot be corrected under the task's own constraints, which forbid changes to `sim/lab/d1_register/**`.** Following the D1 r11–r19 precedent, the correction is carried as notes (PREREG §4):

| Place | Before | After |
|---|---|---|
| Register: new section "D1 r20 revision note" | — | The corrected reading of B2-19 is: turning point excluded for $K<67.80$; given the monotonicity this supplies, slope sign change excluded for $K<1.727$ (global form) or, in the local form, $K<67.80$ with one common $K$ ($K<183.7$ with monotonicity supplied separately); $E/Q=1$ crossing excluded for $K<34.36$. The note also records the unrounded values, why the cells are not edited, and that there is no status change. |
| Register: B2-19 row of "Per-entry notes, r2: review mapping" | "…The other displayed thresholds (1.727, 67.80, 34.36) are rounded table values with the same issue. Rule (c) blocks promotion until the wording is corrected." | Unchanged, plus an appended dated addition "[D1 r20, 2026-12-23: … previous sentence is superseded for 1.727, 67.80 and 34.36 … safe local display is 183.7 … needs the monotonicity of ω(p) … coverage stays partial: finding and the status stays UNREVIEWED.]" |
| Register: new table "Per-entry notes, r20" | — | rows r20/B2-19 (correction) and r20/B2-20 (no correction needed) |
| TR §3 B2-19 bullet (line 119 before the edit, 120 after) | "…excludes … a sign change of $dQ/d\omega$, a turning point and a crossing of $E/Q=1$ for the stated $K$ thresholds; the register's mapping row records review finding B2-R3-02 that the literal "K < 183.8" is slightly too permissive…" | "…excludes on $[0.22,0.95]$ a turning point of $\omega(p)$ for $K<67.80$. Given the monotonicity … a sign change of $dQ/d\omega$ for $K<1.727$ (global form) and a crossing of $E/Q=1$ for $K<34.36$. In the local form … for $K<67.80$ when one $K$ governs all quantities, or for $K<183.7$ when the monotonicity of $\omega(p)$ is supplied separately. D1 r20 correction …" The tag `[reg: B2-19; CONDITIONAL_CONSTRUCTION; UNREVIEWED]` is unchanged. |
| TR header | — | a dated D2 r27 / D1 r20 blockquote line (new line 20) |
| TR B2-20 lines (120, 747 before the edit) and row U7-44 | — | unchanged; no defect (§2) |

**Literal-threshold scan** (`data/lab/d1_r20_b2r302-t1223-6f190a/controls_checker.log`):
- **S0.** Every literal "K < x" in the corrected TR line, the r20 note and the r20 table is at or below its unrounded threshold.
- **Frozen cell.** One permissive literal remains, $K<183.8$ in the frozen B2-19 cell. It is superseded by the r20 note but still present.
- **S1, seeded.** Restoring $K<183.8$ in the corrected TR line, in memory, is flagged PERMISSIVE.

## 5. Checker and repository checks

- **Unchanged checker, before and after.** `python3 -I sim/lab/d1_register/check_register.py --brief --log data/lab/d1_r20_b2r302-t1223-6f190a/check_pass.log` exits **1** both before and after the edits, with the same 37 pre-existing `FAIL` lines (`failset_compare.log`). The only differences are two TR line numbers shifted by the inserted header line. None of the 37 names B2-19 or B2-20. They are 32 unmapped review-record tasks and 5 R31/R31a/R31d lines on TR row U7-37 and lines 795/810. R14, R17, R19 and R23 all report every row unchanged.
- **The "checker passes" criterion is therefore not met.** It was not met by the unedited snapshot either, and fixing it is outside this task's scope.
- **Negative controls.** `python3 -I sim/lab/d1_r20_b2r302-t1223-6f190a/run_controls.py data/lab/d1_r20_b2r302-t1223-6f190a data/lab/scratch/r20/negctl` runs 16 README controls (r1 and r2), seeded controls S2a (an unrounded 183.7993 injected into the B2-19 cell) and S2b (`--inject B2-19`), and S3 (promoting B2-20). Because the baseline already exits 1, each control is accepted only if it exits 1 **and** adds at least one new FAIL line. All 19 do. The full logs stay in scratch; the combined summary is committed.
- `make verify`, run on a scratch copy of `Makefile` and `sim/verify_regressions.cpp`: `SUMMARY: 30 passed, 0 failed`.
- **Input hashes.** All 54 are unchanged from start to end (`inputs_sha256.txt`).

## 6. Statement classification and scope (N3)

- NUMERICAL_OBSERVATION: the §2 table. Command as in §2.
- DERIVATION: D1–D4, with the premises listed in §3.
- CONDITIONAL_CONSTRUCTION: B2-19 itself, which stays one, with unchanged Kind and Status.
- OPEN_QUESTION:
  - (i) A reviewed revision of the checker's row snapshots and value map would be needed to correct the B2-19 cell itself. Without it, B2-19 cannot be promoted under rule (c).
  - (ii) Should P-Lip be read with one $K$ for all quantities, or with a separate constant for each? B2 does not say.
- **Scope sentence.** These results hold for the B2 r3 gap construction on the refine and coarse branch pools of the nodeless radial M-FLS branch, under the unestablished premises P-reg, P-err, P-pos and P-Lip, for the archived finite samples. They concern the arithmetic and logic of that construction only. They say nothing about orbital stability (B2-17), about the true branch between samples, or about the foundational hypothesis.

### Model-assumptions register (neutrality standard §3) — B2 r3 gap construction, as assessed here

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Two-field M-FLS $(\sigma,\psi)$; not assessed here | `IMPOSED` | `docs/Faza_A_B…` via B2 |
| Mathematical model | Nodeless radial stationary branch $p\mapsto(\omega,Q,E)$ | `IMPOSED` (ansatz) | B2 §§2–4 |
| Discretization | Archived finite samples (refine 600, branch 145 rows) plus two exact-end solves | `COMPUTATIONAL` | `data/lab/b2_*.csv` |
| Regulator / cutoff | $r_{\rm cut}$, shooting thresholds of the B2 solver; not re-run | `COMPUTATIONAL` | B2 §5.7 |
| Boundary conditions | Decay at the outer cut; not assessed | `COMPUTATIONAL` | B2 |
| Other numerical choices | Printing precision (%.12f / %.6e), giving $\varepsilon_{\ln p}=5.1\times10^{-7}$; the between-sample premises P-reg, P-err, P-pos and P-Lip | `COMPUTATIONAL` + `IMPOSED` (premises, not established) | B2 §5.8 |
| Excitation ladder X0–X5 | X0 radial ansatz · X1 under the ansatz (B2) · X2–X5 not addressed here | | B2-17, B2-18 |
| Geometric facets | Dimensionality and background `IMPOSED`; nothing derived here | | |
| Result type | Conditional construction (between-sample exclusion), corrected in wording | | |
| Scope sentence (N3) | as above | | |

No references beyond repository files are cited. No novelty is claimed.
