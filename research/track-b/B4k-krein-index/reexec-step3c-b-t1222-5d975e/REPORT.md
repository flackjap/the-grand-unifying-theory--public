# B4k step-3c re-execution, bracket #B only (t1222-5d975e): report

**Governing verdict (PREREG Q5, rule 5): REPRODUCED-WITHIN-TOLERANCE.** All 10 binding items are IDENTICAL, with 0 DIFFERS and 0 NOT-DETERMINED. On this host I ran the committed step-3c evaluation code with only `KILL_S` overridden to 1500 s, and it re-certified the #B bracket. It gives `n_neg` 600/599, `sign detQ` −1/+1, `CERTIFIED`, the unique positive real eigenvalue in $[5.323091,5.432230]\times10^{-8}$, and `OUTSIDE` for the frozen `dgeev` modulus `1.320616e-07` (`REAL`). Each of these is string-identical to the archive. The only differences are in the sealed timing fields T1, T2 and T6: `seconds` was 390.4/395.3 in the archive and is 714.7/721.9 here. There is no numerical tolerance. "Tolerance" means only that T1–T6 are excluded.

Preregistration: `PREREG.md`, SHA-256 `dad14a1198d1b160e715e8b8e23c553087d04148648210983d2cd061ef44bcfd` (`PREREG.sha256.txt`). It was sealed at 11:07:20 UTC, before the first phase (`check before`, 11:07:57 UTC). The driver re-checked the hash at the start and end of all five phases, and every check matched (`runs.json`). Record: `data/lab/b4k/reexec_step3c_b-t1222-5d975e/`. Code: `sim/lab/b4k/reexec_step3c_b_t1222-5d975e/{run_phase.py,compare.py,controls_compare.py,README.md}`. Revision 1 responds to the cross-provider review. It fixes a latent gate-failure branch in `compare.py` (F2), which did not trigger in this record. It adds the controls script and records the repository checks (§9, F1). It clarifies how the proposed G3 wording attributes each verdict (§6, F3). Phase B was not re-run, and no binding result changed.

Labels used: ESTABLISHED, MODEL_ASSUMPTION, DERIVATION, NUMERICAL_OBSERVATION (with command), OPEN_QUESTION. **Scope (N3)**, unless a statement says otherwise: the committed step-3c evaluation code with only the certifier constant `KILL_S` overridden (570 → 1500 s), run on this host and toolchain, on one exported finite rational matrix pair $(K_0,G)$ of the discrete $l=0$ M-FLS linearization at $(\omega,h,r_{\max})=(0.30,0.1,60)$, $N=599$.

## 1. Question and pre-stated conditions

The predecessor record t1221-0eef92 left the #B binding fields NOT-DETERMINED (operational). Its phase B was killed at the sealed 540 s cap. The committed certifier's own 570 s hard kill was also below the #B run time on this host. The question here is whether the unchanged evaluation code, given a kill limit sized to this host, reproduces the archived #B binding fields:

- `n_neg` 600/599 and `sign detQ` −1/+1;
- the outcome `CERTIFIED`;
- the location $[5.323091,5.432230]\times10^{-8}$;
- `OUTSIDE` for the frozen `dgeev` modulus `1.320616e-07` (`REAL`);
- the non-T1 cells of `bracket.csv` row B, and `summary.txt` line 6 after the T2 mask.

The binding items, the timing exclusions T1–T6 and the ordered verdict rule are those of the t1221-0eef92 PREREG (R2, R3, R5), restricted to #B. They were sealed in PREREG Q3 and Q5 before any run. Only these execution parameters changed (PREREG Q1):

- `KILL_S = 1500 s`, set by runtime rebinding of the module constant;
- an outer cap of 1620 s on the single background command;
- 300 s caps on `prep` and `finish`.

Bracket #A is not run, by design.

## 2. Execution (NUMERICAL_OBSERVATION; commands `python3 -I sim/lab/b4k/reexec_step3c_b_t1222-5d975e/run_phase.py check before|prep|B|finish|check after`)

| Phase | UTC start → end | Wall s | Exit | Timed out | Cap s | Load avg (1/5/15 min) before → after |
|---|---|---|---|---|---|---|
| check before | 11:07:57 → 11:07:57 | 0.0 | 0 | no | — | 7.27 6.35 5.55 |
| prep (`sh sim/lab/b4k/run_step3c.sh prep`) | 11:07:57 → 11:08:01 | 4.6 | 0 | no | 300 | 7.27 6.35 5.55 → 6.85 6.28 5.53 |
| B (committed `certify_step3c.bracket(scr,'B')`, `KILL_S`=1500) | 11:08:04 → 11:20:07 | 722.4 | 0 | no | 1620 | 6.54 6.23 5.51 → 5.10 5.88 5.90 |
| finish (`sh sim/lab/b4k/run_step3c.sh finish`) | 11:20:11 → 11:20:11 | 0.4 | 0 | no | 300 | 4.77 5.80 5.87 |
| check after | 11:20:11 → 11:20:11 | 0.1 | 0 | no | — | 4.77 5.80 5.87 |

- NUMERICAL_OBSERVATION (`run_phase.py prep`, `stdout_prep.txt`):
  - `PREREG_STEP3C` SHA-256 `99ec6860…28d1` is UNCHANGED.
  - End points are OK for #A and #B.
  - Pencil self-test PASS: 4/4 premise violations rejected, 30/30 real and 30/30 imaginary agreements, seed 20261208.
  - MATRIX GATE #B: re-export SHA-256 `cf2ca27fe3f14e3a9916aab3bd66d2f42e3b4df5946081b136b98e5de27cdb01` → MATCH. The driver's own gate check before `B` also passed (`runs.json`, `export_gate_B`).
  - The #A export also matched (`1b14b1d4…181c`). This is information only.
- NUMERICAL_OBSERVATION (`run_phase.py B`, `stdout_B.txt`):
  - The log line reads `KILL_S committed 570.0 -> runtime override 1500.0`.
  - The lo worker at `0x1.c940000000000p-25` returned `n_neg=600 sign_detQ=-1` after 714.7 s.
  - The hi worker at `0x1.d2a0000000000p-25` returned `n_neg=599 sign_detQ=1` after 721.9 s.
  - Both exited 0, and neither limit fired.
  - This was the task's only background command. I waited for it with a kernel process-exit event (`kqueue` `NOTE_EXIT`, two bounded waits with a 570 s timeout each), not a polling loop. The tool's completion notification arrived as well.
- DERIVATION (premises: the two wall times above and the committed `KILL_S = 570.0`). The committed hard kill would have fired about 145–152 s before either worker finished on this host. This fits the t1221-0eef92 diagnosis that the earlier NOT-DETERMINED was operational. It says nothing about a host-independent run time.
- NUMERICAL_OBSERVATION (`run_phase.py check before|after`; `archive_check_before.txt`, `archive_check_after.txt`, `code_check_before.txt`, `code_check_after.txt`):
  - The archive check gave `bracket.csv: OK`, `checks.csv: OK`, `summary.txt: OK` and exit 0, both times.
  - The SHA-256 of every top-level `sim/lab/b4k/*.py|*.cpp|*.sh` file was identical before and after, and no `__pycache__` appeared.
  - So the committed archive and code are byte-unchanged. All runner output went to `$LAB_SCRATCH/reexec_t1222/` through `B4K3C_OUT`, `B4K3C_SCRATCH` and `TMPDIR`.
- Toolchain (`toolchain.txt`): Apple M2 with 8 cores, macOS 26.6.2, Apple clang 21.0.0, Python 3.14.8 and Accelerate LAPACK. This is the same host class as t1221-0eef92. The host-load record is the `load_before` and `load_after` fields in `runs.json`.

## 3. Per-item results (NUMERICAL_OBSERVATION; command `python3 -I sim/lab/b4k/reexec_step3c_b_t1222-5d975e/compare.py` → `verdicts.csv`, `cmp_*.txt`)

| Item | Reference (archive) | Re-execution | Result |
|---|---|---|---|
| I1 pencil self-test (prerequisite) | OK + `PENCIL SELF-TEST: PASS` | same | IDENTICAL |
| I2 end points #B (checks row + hex/decimal cells) | `0x1.c940000000000p-25`/`0x1.d2a0000000000p-25`, OK, $5.323091/5.432230\times10^{-8}$ | same | IDENTICAL |
| I3 matrix gate #B | `cf2ca27f…db01` vs `cf2ca27f…db01`, MATCH | same | IDENTICAL |
| I4 export SHA-256 #B | `cf2ca27f…db01` | `cf2ca27f…db01` | IDENTICAL |
| I5 `n_neg` lo/hi, `sign detQ` lo/hi | 600/599, −1/1 | 600/599, −1/1 | IDENTICAL |
| I6 outcome | CERTIFIED | CERTIFIED | IDENTICAL |
| I7 location statement | "unique positive real eigenvalue in [5.323091e-08, 5.432230e-08]; dgeev(A) \|lambda\| = 1.320616e-07 is OUTSIDE (dgeev magnitude off by factor 2.456)" | same string | IDENTICAL |
| I8 `dgeev_vs_location` / `dgeev_mag` / `dgeev_type` | OUTSIDE / 1.320616e-07 / REAL | same | IDENTICAL |
| C2 `bracket.csv` row B, all non-T1 cells (header equal) | — | 0 cells differ | IDENTICAL |
| C3 `summary.txt` line 6 after T2 mask | — | equal | IDENTICAL |

DERIVATION (premises: PREREG Q5 as sealed, and the table above). I applied the rules in order:

1. Rule 1 does not apply. Every integrity check passed: the PREREG hash at the start and end of all 5 phases, the archive check before and after, and the code check before and after.
2. Rule 2 does not apply, because no item is DIFFERS.
3. Rule 3 does not apply, because no item is NOT-DETERMINED.
4. Rule 4 does not apply. Row B and line 6 are not byte-identical, because the T1/T2 seconds differ.
5. Rule 5 applies, so the governing verdict is **REPRODUCED-WITHIN-TOLERANCE**. `verdicts.csv` records the same verdict, produced mechanically.

DERIVATION (premises: `certify_step3c.decide` and `certify_step2.bracket_summary`, unchanged; I5 above). The committed decision rule maps the sign pattern $(\operatorname{sign}\det Q(\lambda_{lo}),\operatorname{sign}\det Q(\lambda_{hi}))=(-1,+1)$ to CERTIFIED. The location and OUTSIDE strings then follow deterministically from the frozen end points and the frozen `dgeev` modulus. So I5 is the only item that carries new exact-arithmetic content. I6–I8 are its deterministic consequences under the committed code.

## 4. Timing diagnostics, beside the verdict and not folded into it (PREREG Q4; `cmp_scratch_hashes.txt`, `cmp_bracket.txt`, `cmp_summary.txt`, `runs.json`)

- T1/T2: `seconds_lo/hi` was 390.4/395.3 in the archive and is 714.7/721.9 here, a ratio of about 1.83. For #A in t1221-0eef92 the ratio was about 1.6. During phase B the 1-minute load average went from 6.5 to 5.1 on 8 cores.
- T3/T4/T6: as the sealed exclusion list predicts, these hashes differ from the recorded ones:
  - `gate.json`, `peval_w300_*.json` and `eval_w300_*.json`, because they carry `seconds`;
  - the regenerated `bracket.csv` and `summary.txt`, because they carry `seconds` and the #A NOT RUN row.

  The `*_w900_*` JSON files are absent because #A was not run, by design. Three hashes equal the recorded ones: `k0_export_w300_r60_h01.txt` (binding, I4), `k0_export_w900_r60_h01.txt` and `checks.csv`. The last two are information only and are not re-adjudicated.
- Not binding, by design (PREREG Q1/Q4): `bracket.csv` row A and `summary.txt` line 4 read `NOT RUN (operational): no evaluation output`, because phase A was not executed. This bears on nothing about #A, which stands as reproduced in t1221-0eef92. `summary.txt` lines 1, 2, 3 and 5 are equal after the T2 mask.
- No field outside T1–T6 was reclassified.

## 5. Bearing on B4K-29 … B4K-31 (restricted to binding fields)

The mapping is by binding field only. I did not re-read the full text of each register entry in this task. This record is not a review of those entries, and it changes no register status.

- **#B binding fields:** `n_neg` 600/599, `sign detQ` −1/+1, CERTIFIED, the interval $[5.323091,5.432230]\times10^{-8}$, OUTSIDE for the frozen `1.320616e-07` (`REAL`), the gate, the export hash and the end points. On this host they were re-executed and reproduced, string-identical outside T1–T6 (NUMERICAL_OBSERVATION, §3). This bears on whichever of B4K-29 … B4K-31 rest on the #B bracket, as cited in technical report §10.4.
- **B4K-31, and any entry resting on the OUTSIDE classification:** the step-3b `dgeev` value is a frozen input hard-coded in `certify_step3c.py` and was not re-run. "Reproduced" means only this: compared against that frozen number, the newly re-certified exact bracket again classifies it as OUTSIDE. Whether the `dgeev` value itself reproduces is outside this task.
- **B4K-32 and B4K-33:** the cluster-correspondence premise is not addressed (OPEN_QUESTION, unchanged).
- **Combined coverage:** together with t1221-0eef92, every binding field of the step-3c record now has a pre-registered re-execution on this host class. #A and C1 come from t1221-0eef92, and #B comes from this record. These are two records with separate PREREGs, not one combined run.

## 6. Proposed §10.4 row G3 wording (for a later report task; no publication file edited)

Revision 1 (review finding F3). Each verdict is now attributed to its own record, the predecessor's governing verdict is kept as it stands, and the restriction of audit t1221-9da2ce is carried over in the form the current row G3 uses (`publication/2026-12/TECHNICAL_REPORT.md:1002`, read only, not edited). The wording assumes that this record gets an accepting cross-provider review. Until then the row should say UNREVIEWED.

> **G3 (B4k step 3c): binding fields covered by two separate pre-registered records, within the stated scope.** These are two records with separate PREREGs and separate governing verdicts, not one combined run. Both ran the committed pipeline on the same Apple M2 host class.
>
> **t1221-0eef92** (PREREG SHA-256 `ab6d36f8…`; accepting cross-provider review record `docs/research/review-records/t1221-0eef92/`). Its governing verdict stays **NOT-DETERMINED (operational)**: 12 items IDENTICAL, 0 DIFFERS, 6 NOT-DETERMINED. It reproduced identically the pencil self-test PASS, both end-point pairs, both matrix gates (MATCH), both export SHA-256 values, `checks.csv` byte for byte, and the #A binding fields at (0.90, 0.1, 60). Its (0.30, 0.1, 60) evaluations were killed at the sealed 540 s cap. That timeout is not evidence for or against the #B bracket.
>
> **t1222-5d975e** (PREREG SHA-256 `dad14a11…`). Its governing verdict for bracket #B only is **REPRODUCED-WITHIN-TOLERANCE**: 10 items IDENTICAL, 0 DIFFERS, 0 NOT-DETERMINED, with differences confined to the sealed timing fields T1, T2 and T6. It ran the committed evaluation code unchanged except for the certifier's hard-kill constant `KILL_S`, raised from 570 to 1500 s because the #B workers needed 715 and 722 s on that host. On the SHA-256-gated export (`cf2ca27f…db01`, MATCH) it gave `n_neg` 600/599, `sign detQ` −1/+1, CERTIFIED, the unique positive real eigenvalue in $[5.323091, 5.432230]\times10^{-8}$, and OUTSIDE for the frozen step-3b `dgeev` modulus `1.320616e-07` (REAL).
>
> Scope: one finite $N=599$ matrix pair per setting, on one host and toolchain. The `dgeev` values are frozen step-3b inputs and were not re-run. The cluster-correspondence premise of B4K-32/B4K-33 is not addressed. This is not a reproduction of the full entries B4K-29, B4K-30 or B4K-31; that restriction comes from audit t1221-9da2ce, a cross-provider audit of reproduction records, not a review of register entries. Agreement is cited only for the binding fields named above. This row leaves the status of B4K-29 … B4K-34 unchanged.

## 7. What this record does not claim

- It makes no statement about the continuum, other $(\omega,h,r_{\max})$ or $N$, nonlinear or dynamical stability, other model classes, or the foundational Dynamic-Space Hypothesis.
- Only #B binding fields bear on B4K-29 … B4K-31. The frozen step-3b `dgeev` magnitude and type (`1.320616e-07`, `REAL`) are inputs hard-coded in `certify_step3c.py`, and I did not re-run them. The `OUTSIDE` item is therefore a comparison of a re-certified exact bracket against frozen numbers.
- It does not address the cluster-correspondence premise of B4K-32 and B4K-33, and it does not re-adjudicate the cross-provider re-implementation of step 3c. Bracket #A and `checks.csv` byte identity (C1) are not re-adjudicated either; t1221-0eef92 reproduced them.
- A reproduction verdict is not a review of register entries. No register status is changed, and no technical report, claims register, article or publication file is edited. Corollary T0 and the pencil construction are not re-derived. Their premises are inherited, unchanged, from the committed step-2 and step-3c code.

## 8. Model assumptions register (neutrality §3; no model introduced, the existing one re-executed)

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Two-field M-FLS $(\sigma,\psi)$ continuum model, as in Phases A–B | `IMPOSED` | neutrality standard §4.1 |
| Mathematical model | $l=0$ linearization about the stationary soliton; quadratic pencil $Q(\lambda)=\lambda^2 I+\lambda G+K_0$ | `IMPOSED` (linearization) + `DERIVED` (pencil from the committed export) | `sim/lab/b4k/certify_step2.py` (unchanged) |
| Discretization | Radial finite differences, $h=0.1$, $N=599$ | `COMPUTATIONAL` | `sim/lab/b4k/export_k0.cpp`, `PREREG_STEP3C.md` |
| Regulator / cutoff | Finite box $r_{\max}=60$ | `COMPUTATIONAL` | idem |
| Boundary conditions | Dirichlet box, as in the committed export | `COMPUTATIONAL` | idem |
| Other numerical choices | Exact rational (Fraction) Bareiss band inertia at two dyadic $\lambda$; `BRACKET=1.01`, `LAM_BITS=12`; frozen step-3b `dgeev` values as inputs; Accelerate LAPACK in the export (gated by SHA-256); `KILL_S` 1500 s and outer cap 1620 s (this task, execution only) | `COMPUTATIONAL` | `certify_step2.py`, `certify_step3c.py`, PREREG Q1 |
| Excitation ladder X0–X5 | X0 spherical $l=0$ ansatz · X1 existence under the ansatz from prior B4s/B4k work (not re-assessed) · X2–X5 not addressed | | |
| Geometric facets | dimensionality and background metric `IMPOSED`; no geometric claim | | |
| Result type | Reproduction check of a committed finite-matrix computation (no existence, stability or formation result) | | |
| Scope sentence (N3) | "This result holds for the committed step-3c evaluation code (with `KILL_S` overridden to 1500 s) on the single finite $N=599$ matrix pair at (0.30,0.1,60), on this host and toolchain." | | |

## 9. Repository checks (summary lines only)

Revision 1 (review finding F1). The first version skipped these checks. I accept the finding: the reason given then, that building the two check binaries writes outside scope, does not hold, because the binaries can be removed afterwards. I ran all three in revision 1 (2026-12-22, about 11:39–11:45 UTC), in this workspace, with `TMPDIR` in the scratch area. The working tree was the revision-1 state of this record. The snapshot has no git metadata, so no head SHA can be given.

Toolchain: Apple clang 21.0.0 (clang-2100.3.34.2) as `g++`, Python 3.14.8, Darwin 25.6.0 arm64.

- `make verify`: exit 0. `SUMMARY: 30 passed, 0 failed`.
- `make replay-check`: exit 0.
  - `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`
  - `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed`
  - `[PASS] --self-test-fail exited with status 1 on single-field boundary corruption (1/82 failed) as required.`
- `make stage0-verify`: exit 0. VERIFIED OK, both optimization levels. The corruption controls also passed at both optimization levels.

Afterwards I deleted the two transient binaries `sim/verify_regressions` and `sim/replay_f1_h1_i1_fixed_tqli`, and I confirmed that no `__pycache__` and no other new file exists outside the scope paths and the scratch area. Full logs stay in the scratch area and are not committed. The reviewer ran the same three checks independently, and their summary lines match these.

Revision 1 also fixed `compare.py` (review finding F2). It added the guard `not gate_fail` to the operational-`NOT RUN` override, so that when phase B does not start because the export gate failed, the dependent items come out DIFFERS, as PREREG Q1/Q3 require. Before the fix, the note that the committed `finish` writes made them NOT-DETERMINED. The gate passed in this record, so the fix does not change the record. Re-running `compare.py` rewrote `verdicts.csv` and `cmp_*.txt` byte-identically: all 17 entries of `SHA256SUMS.txt` still verify OK. The PREREG hash is unchanged (`PREREG.md: OK`). The archive check gave 3/3 OK, and all 15 committed `sim/lab/b4k/*.py|*.cpp|*.sh` files still match `code_check_before.txt`.

NUMERICAL_OBSERVATION (command `python3 -I -B sim/lab/b4k/reexec_step3c_b_t1222-5d975e/controls_compare.py`). The fixed `compare.py` passes `CONTROLS: 6/6 passed`. Each case runs on a mutated scratch copy of the record:

- c0, unmodified: outputs are byte-identical to the committed record.
- c1, `n_neg_lo` corrupted: DIFFERS → NOT-REPRODUCED.
- c2, outer-cap timeout: NOT-DETERMINED.
- c3, exit 0 with the certifier's `NOT RUN (operational)` note: NOT-DETERMINED.
- c4, export-gate MISMATCH: I3, I5–I8, C2 and C3 are DIFFERS → NOT-REPRODUCED.
- c5, PREREG-hash `not_started`: NOT-DETERMINED.

The pre-fix code, supplied through `CONTROLS_COMPARE_PY`, passes 5/6 and fails exactly c4. This shows that the control discriminates.

These controls test the comparison code only. They add no evidence about the bracket.

## 10. Reproduce

See `sim/lab/b4k/reexec_step3c_b_t1222-5d975e/README.md`. In short, from the repository root: remove `runs.json`, run `run_phase.py check before`, `prep`, `B`, `finish` and `check after` in that order, then run `compare.py`. The comparison controls need no evaluation run: `python3 -I -B sim/lab/b4k/reexec_step3c_b_t1222-5d975e/controls_compare.py [WORKDIR]`.
