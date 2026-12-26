# PREREG — B6d algebraic-error closure, stage 5b (task t1226-994c1b): certificate decision for C3

Sealed before any certificate process starts. Seal: `PREREG.sha256.txt` (SHA-256 of this file and UTC seal time). Changes after the seal only as a dated, disclosed amendment that can only remove certificates.

## 1. Question, success and failure

**Question.** For the committed finite-grid discrete σ system behind `data/lab/b6d/stage2/verdict.csv:113` (G_h16: Lrho=64, Lz=80, h=0.16, 400×1001 nodes; R0=36; origin-centred exterior rows; quantity $100(X_2-1)$ = 1.0881538 %, threshold 1.1 %, committed margin 0.011846221 pp), is the rigorous algebraic + floating-point evaluation bound $B_{tot}$ strictly below the committed margin, so that solver algebraic error cannot flip this cited HOLDS verdict?

**Success (this stage):** C3 receives exactly one verdict (§4) from the committed scripts and raw outputs of one foreground batch; tool sources hash-identical to the committed values before and after; PREREG hash unchanged at the end; regression 0 failures with its meta-control failing as designed.

**Failure:** any certificate process before the seal; any tool/threshold/margin/rule/premise change; a bound verdict without byte reproduction of the committed strings; iterate-derived numbers emitted for a non-bound verdict; more than one batch; NOT-RUN or BOUND-EXCEEDS-MARGIN reported as evidence about the truth of the HOLDS verdict.

## 2. Cell and committed strings (copied from the stage-5a PREREG §2 table, t1226-4862d7)

| cell | grid | R0 | rows | quantity | committed | threshold | committed margin | source |
|---|---|---|---|---|---|---|---|---|
| C3 | G_h16 (64, 80, 0.16, 400×1001) | 36 | origin-centred | $100(X_2-1)$ | 1.0881538 % | 1.1 % | 0.011846221 pp | `data/lab/b6d/stage2/verdict.csv:113`; signed cap-5000 row `:43` |

Solve `h16_two36` ← `data/lab/b6d/stage2/ladder.csv:19`: E_tot 4.929375182285298e+01, F_ext -3.985623945528858e-02, F_raw -3.425436320628967e-02, n 40892, max_update 9.998447e-12, res_max 1.561774e-09. These (and the 1.0881538 verdict string and margin) must be reproduced by exact string equality by the inherited combiner; σ-dependent input of $X_2$ is $F_{raw}$ only.

## 3. Tools, route and counted substitutions

Tools in place and unmodified; SHA-256 must equal (before and after, `tool_hashes.txt`): `algb2.cpp` de89d8f0…2924, `qdiag.cpp` ad84d2f7…0cfb, solver `e7_two_body_b6d.cpp` 2f876b86…b4a4, `run_algb2.py` 41872d25…12f0, stage-3 `combine.py` 084828f4…a0b3 (full values in stage-5a README). Build `g++ -O3 -std=c++17 -Wall`, default contraction, binaries in `$LAB_SCRATCH/s5b/bin` (built before the seal, not executed before it).

Route = the stage-5a C1 route specialised to C3. New combiner `combine5b.py` loads `run_algb2.py` and `combine.py` from their unmodified files and applies exact counted substitutions (count mismatch aborts):

On `run_algb2.py` (SUB_S2; the stage-5a C1 list with `ref_two36`→`h16_two36`, line 99→19, G_ref→G_h16, vline 107→113, dline 13→43, mline 107→113): (a) SOLVES → `{"h16_two36": (19, "G_h16", "two", 36.0)}` ×1; (b) CELLS → single `S2` cell, q X2, grid G_h16, solves [h16_two36], gc {h16_two36: (F,)}, thr 1.1, vline 113, dline 43, mline 113 ×1; (c) GRADCHECK loop `for s in ("h16_two36",):` ×1; (d) `om_s, C_s` from `com["h16_two36"]` ×1; (e) `box("h16_two36", "F_raw")` ×1; (f) `Lr` from `com["h16_two36"]` ×1; (g) `for cell in ("S2",):` ×1. Plus stage-3 rule 2: `Q_tot` removed from `FIELDS`.

On `combine.py` (SUB_S3): (h) `S3_SOLVES = ("h16_two36",)` ×1; (i) `S3_LINES = {"h16_two36": (19, 36)}` ×1; (j) `"GC_h32_two36"`→`"GC_h16_two36"` ×2; (k) `DIMS_S3, DIMS_S1 = (400, 1001), (400, 1001)` ×1; (l) `r[0] in ("S3", "scalar")`→`("S2", "scalar")` ×1; (m) `r[0] == "S3"`→`"S2"` ×5; (n) `r[0] in ("S3", "S3-sens")`→`("S2",)` ×1; (o) `out.append(["S3", "X3", "G_h32", `→`["S2", "X2", "G_h16", ` ×1; (p) gate threshold 35→45 in the three gate checks (`Fr(g.group(4)) >= 35`, `g.group(4) != "35"` with its message, `(rem - Fr(2, 60) >= 35) != passed and (rem >= 35) != passed`) — stricter only. `SEAL` → this stage's `PREREG.sha256.txt`. The stamps wrapper of stage 5a is kept (status file `stamps_s1.txt`, names `h16_two36`, `GC_h16_two36`, `qdiag_h16_two36`; cert name `h16_two36`). `combine.s1()` is not called. The stage-5a `suppress()` (revision r1) is reused verbatim in logic.

No certificate formula, rounding rule, completeness rule, premise check, control or verdict rule is substituted. **Q_tot (stage-3 rule 1):** byte-compared with field 17 of the single `CK,` line of the qdiag output, header fields checked as inherited; raw files validated by `validate_cert(…, "algb2", (400, 1001))` and `validate_qdiag`.

## 4. Verdict categories (stage 1, unchanged)

BOUND-BELOW-MARGIN ($B_{tot}$ < margin, all premises/controls/reproductions pass); BOUND-EXCEEDS-MARGIN; NOT-CERTIFIED (premise/control/reproduction/evidence failure); NOT-RUN (operational: gate fail, alarm, crash). The 80 000-sweep adjoint cap is kept; hitting it is reported, not tuned. Exactly one verdict.

## 5. Controls (gating unless marked)

(i) assembly vs solver residual; (ii) MMS componentwise (3 cases) and MMS-DWR; (iii) negative controls shifted barrier, understated norm, half barrier rejected; DWR sign flip where discriminating (non-discriminating listed as limitation); GRADCHECK (`GC_h16_two36`, F) with linear-only negative control rejected; ratio monotonicity; premise checks per matrix (0 unassigned rows, 0 positive off-diagonals, 0 non-positive diagonals, certified barrier, certified norm barrier, σ̂∈[0,1]). (iv, non-gating) $B_{tot}$ vs committed cap-5000→converged `delta_pp` (`verdict.csv:43`, 0.043590001) and certified $v_{max}$ vs `sigma_err_est` (ladder.csv:19, 9.291095e-08).

**Regression** `regress5b.py` (fail-closed, expectations fixed in the script, run on scratch copies of the raw evidence). Mutations: m01 REPRO F_raw last digit; m02 REPRO E_tot last digit; m03 REPRO F_ext last digit; m04 qdiag CK field 17 last digit; m05 BARRIER_E ok=0; m06 PREMISE offdiag_positive=1; m07 WALL removed; m08 GRADCHECK file removed; m09 GRADCHECK passF=0; m10 MMS case 0 pass=0; m11 NEG_a rejected=0; m12 NEG_c rejected=0; m13 DWR:F_ext rho → 1e-2; m14 status exit=142 h16_two36; m15 status exit=1 h16_two36; m16 status exit=1 qdiag; m17 status file missing; m18 gate START→NOT-RUN; m19 main output removed. Expectations: if the baseline verdict is a bound verdict, every mutation leaves C3 not BOUND-BELOW-MARGIN; exit/gate mutations (m14–m16, m18) give NOT-RUN; m13 gives BOUND-EXCEEDS-MARGIN or NOT-CERTIFIED. Suppression invariant on every case: no iterate-derived number for a non-bound verdict. The baseline expectation is the observed combiner verdict **cross-checked independently** in the regression (bound verdict only if every repro row matches and the bound/margin strings in bounds.csv give the stated inequality); this is disclosed as not preregistered-in-value since the outcome is the question. Meta-control: (A) inflate decisive DWR rho on a scratch copy → regression must fail; (B) `suppress` disabled → regression must fail (if baseline not a bound verdict, (B) is applied to a forced-certificate scratch case and its applicability is reported).

## 6. Gate, alarm, drop rule

Invocation end estimate T_END_UTC = 2026-12-26T10:11:00Z. One foreground batch `run_s5b.sh` (3 processes in parallel: `algb2 64 80 0.16 two 36`, `ALGB_GRADCHECK=1 algb2 64 80 0.16 two 36`, `qdiag G_h16 64 80 0.16 36`), each under `perl alarm 2400`. Gate: starts only if ≥ 45 min remain to T_END_UTC; else NOT-RUN. Drop rule: any non-zero exit (alarm 142, crash) or gate failure → C3 NOT-RUN (operational); no re-run. The harness's foreground call is limited to 600 s, so the runner (itself a foreground script that `wait`s on its children) is launched through the harness's run-to-completion mode with exit notification; no second batch, no polling of child processes beyond waiting for the single runner's end. No repository checks run during the batch. Throughput HYPOTHESIS (stage 5a §6): single-process wall ≈ 1100–1500 s unloaded, ≈ 2157 s under contention.

## 7. Coverage rule

Coverage consequence is stated under the synthesis's sealed rule (t1225-35a8c1 PREREG §3.4) for `verdict.csv:113` and the 12-constituent origin X2 aggregate `:117`; wording proposals are recorded, not applied. No generalisation beyond this discrete system.
