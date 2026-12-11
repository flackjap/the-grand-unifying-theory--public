# D1 r4 report: claims-register update for B4k step 3b/audit/step 4, B6d stage 2a/2b and the C1 novelty matrix

**Author:** Claude (research-author role), task D1 r4, revision 1, 2026-12-11. **Status of this report:** UNREVIEWED.
Labels: [EST] ESTABLISHED · [MA] MODEL_ASSUMPTION · [DER] DERIVATION · [CC] CONDITIONAL_CONSTRUCTION · [NUM] NUMERICAL_OBSERVATION · [HYP] HYPOTHESIS · [OQ] OPEN_QUESTION. Factual statements about this patch's own files carry [NUM] with the command that shows them, or [DER] with the premise.

## 1. Question and conditions (fixed before editing)

**Question.** Which register entries must change, be qualified or be added, given the committed review records t1210-a1312b, t1210-cbd0bf, t1210-ec4131, t1210-829561, t1210-96c6cf and t1210-6c36f2, and the integrated results B4k step 4, B6d stage 2b and the C1 novelty matrix? Does any entry state more than the evidence supports?

**Success conditions.** At most 30 new entries; every pre-registered verdict and negative result of step 4 and stage 2b covered, the $D_1/F_{\rm corr}$ failure stated with values from `data/lab/b6d/stage2b/verdict.csv`; B6C-12, B6D-04 and B6D-10 carry stage-2b pointers; B4K-20 and the continuum entries say that Theorem T is not new and that the continuum count is conditional; every status change backed by a committed accepting record; checker exit 0 with the R10 hash unchanged; at least three negative controls exit 1; `make verify` passes.

**Failure conditions.** A promotion without an accepting record, or cross-provider status from a same-provider record; any text presenting a B6C-12 bound as holding regardless of the exterior condition; Theorem T presented as new, or the continuum count as proven; a novelty claim beyond the C1 rule outputs; any change to `OD-005`, to the status-rule block, to existing observation text, or to an existing check or tolerance; any write outside scope.

## 2. What changed

- [NUM] 19 new entries: B4K-22 … B4K-28 (step 4), B6D-13 … B6D-20 (stage 2b), C1N-01 … C1N-04 (C1 matrix rows R1, R4, R5, R2b). Command: `python3 -I sim/lab/d1_register/check_register.py --brief --log data/lab/d1_register/check_pass_r4.log` (exit 0; 248 entries; status-rule hash `2bf92c72b003ecd1` matches).
- [DER] B6C-12 is qualified in its Reviews/PRs cell, in its r3 note (whose "open (B6D-10)" clause is now annotated as answered) and in a new r4 note: the bounds hold **only with the origin-centred Robin condition**. Premises: B6D-15 … B6D-17, read from the committed stage-2b CSVs.
- [NUM] Under the two-centre condition the $|D_1/F_{\rm corr}-1|\le1.9\%$ bound fails: G_h16 1.9263% and G_ref 1.9015% at $R_0=24$ (`verdict.csv`, section `Q1-cell`, item `X3`). The other two bounds hold (maxima 0.4340% and 0.4581%). All 36 of 36 cell × quantity changes exceed the pre-registered comparison margins (BOUNDARY-SENSITIVE). Command: as above (R3 data checks and R13 verdict checks).
- [MA] Both exterior conditions are computational choices; neither is selected (B6D-19).
- [DER] Theorem T is not new as a theorem; it is a special case of the BJK index theorem (B4K-22, rule P3 output of `REPORT_STEP4.md`). B4K-20 now points to this. The continuum $l=0$ count is conditional on the assumed (A1)–(A4) and is not proven (B4K-25, B4K-26). Nothing about nonlinear, orbital or $l\ge1$ stability is registered. Premises: `REPORT_STEP4.md` §4.6–4.7.
- [DER] C1 rows are restated as rule outputs of the operative matrix (`NOVELTY_MATRIX.md` §12.1 as edited in r4; §13 governs, `:471`), with nothing re-adjudicated: R1 REFORMULATED (exact identity outside the large-$Q$ estimate unknown whether novel); R4 REFORMULATED; R5 POTENTIAL-EXTENSION, unknown whether novel; R2b UNRESOLVED by rule gap I3, with the scoped negative result that the penalties do not remove the longitudinal modes in C3's unprojected penalised dynamics (constraint removal is construction-dependent, §12.3).
- [NUM] `OD-005` is untouched, and B4K-09 and B4K-12 keep both tolerance readings: the checker passes with the status-rule hash unchanged, and the strings "`OD-005` not resolved" and both readings remain in those entries (`grep -n "OD-005" publication/2026-12/CLAIMS_REGISTER.md`).

### 2.1 Revision 1: response to the cross-provider review of revision 0 (verdict revise)

| Finding | Severity | Response |
|---|---|---|
| D1-R4-01 | major | Fixed. C1N-01 … C1N-04 Source cells now cite §12.1 rows (`:377`, `:384`, `:385`, `:379`), §12.3 (`:409–416`), K34 (`:460`), §13 (`:471`, `:534`, `:544`, `:557`). C1N-04 is reworded to the governing I3 basis (rule gap; I2 withdrawn) and states that removal is construction-dependent (fails for C3's unprojected penalised dynamics, holds by construction in projected dynamics, which C3 does not implement). The r4 notes for C1N, C1A-02 and B2-04 and the coverage-table C1n row no longer cite §1. |
| D1-R4-02 | major | Fixed by downgrade. B4K-26 coverage is `partial`; status `UNREVIEWED`. Its claim text is not changed. |
| D1-R4-03 | minor | Fixed. Rule (h) for B4k-s3b checks manifest lines 1–5 and `PREREG_STEP3B.md`. The record quotes that hash only as `f735b136...3344`, so a new additive check type `quoted_abbrev_hash` verifies that the abbreviation is quoted verbatim, abbreviates the stored full digest, and matches the file. Prose says "five". |
| D1-R4-04 | minor | Fixed. B6D-19 cites `REPORT_STAGE2B.md:10`, `:45`, `:69–75`, `:201`. |
| D1-R4-05 | minor | Fixed. B4K-14 carries F-R1-02 and F-R1-03. B4K-19 is downgraded to `partial` / `UNREVIEWED`, matching B4K-18; its F2 caveat is still carried (the checker requires it). |
| D1-R4-06 | minor | Fixed in this report: labels corrected, coverage table added (§3). |
| D1-R4-07 | minor | Fixed. The r3 note for B6C-12 now reads "(r4: answered by B6D-15 … B6D-17 …)". |
| D1-R4-08 | suggestion | Done. (a) The rule (h) summary prints `FAILED (...)` when a hash check fails (log wording only, enforcement unchanged; B6d-s2b now logs `FAILED`). (b) R13 covers B6D-17 X1/X2 and B6D-18 (`B3 SUPPORTED`); B6D-18's Source cell now names `verdict.csv`. |

## 3. Coverage of the registered results

[DER, premise: the entries' Claim and Source cells, checked by the checker command of §2]

| Result | Pre-registered item | Register ID |
|---|---|---|
| B4k step 4 | Q1 verdict SPECIAL-CASE-OF-PUBLISHED (rule P3), BJK `arXiv:1207.3764v1` §3 `thm:index` | B4K-22 |
| B4k step 4 | Derived failure of the $L^2$ compactness premise (negative result) | B4K-23 |
| B4k step 4 | (H1)–(H3) of Lin–Zeng Thm 2.3 derived to hold in $\mathbf X$ | B4K-24 |
| B4k step 4 | Q2 verdict CONTINUUM-COUNT-CONDITIONAL (rule P5) | B4K-25 |
| B4k step 4 | Premises (A1)–(A4) with DERIVED/ASSUMED statuses | B4K-26 |
| B4k step 4 | Open questions OQ-1 … OQ-3 | B4K-27 |
| B4k step 4 | Open questions OQ-4 … OQ-6 | B4K-28 |
| B6d stage 2b | Regression gate PASS | B6D-13 |
| B6d stage 2b | Discriminating control PASS | B6D-14 |
| B6d stage 2b | Q1: $F_{\rm corr}/F_N$ and $F_{\rm raw}/F_{\rm mono,trunc}$ bounds HOLD | B6D-15 |
| B6d stage 2b | Q1: $D_1/F_{\rm corr}$ bound FAILS in 2 of 12 cells at $R_0=24$ (negative result) | B6D-16 |
| B6d stage 2b | Q3: BOUNDARY-SENSITIVE for all three (negative result for B6C-12 robustness) | B6D-17 |
| B6d stage 2b | Q2: B3 SUPPORTED, box drift REDUCED, not removed | B6D-18 |
| B6d stage 2b | Both exterior conditions computational; modelling premise of the two-centre condition | B6D-19 |
| B6d stage 2b | Open questions | B6D-20 |
| C1 matrix | R1 REFORMULATED; exact all-$Q$ identity unknown whether novel (context for C1A-02) | C1N-01 |
| C1 matrix | R4 REFORMULATED (update to B4K-20) | C1N-02 |
| C1 matrix | R5 POTENTIAL-EXTENSION, unknown whether novel | C1N-03 |
| C1 matrix | R2b UNRESOLVED (I3); penalties do not remove longitudinal modes in C3's unprojected dynamics (negative result) | C1N-04 |

Cross-references in per-entry notes: B6C-12, B6D-04, B6D-10 (stage-2b pointers; B6D-10 answered); B4K-20 (answered: not new, B4K-22, C1N-02); B4K-17, B4S-08, B4S-23, B4S-24 (continuum count conditional on assumed premises).

## 4. Status changes and counts

[NUM] From `check_pass_r4.log` (before = r1 baseline; after = this register): ALL `133 → 156` UNREVIEWED, `0 → 24` REVIEWED-SAME-PROVIDER, `0 → 43` REVIEWED-CROSS-PROVIDER, `19 → 23` RETRACTED, `3 → 2` UNREVIEWED · CONTESTED; 155 → 248 entries. Command: as in §2. [NUM] In revision 0 the same line read `133 → 154`, `0 → 25`, `0 → 44`; the difference is B4K-19 and B4K-26 (§2.1).

| Entries | r3 → r4 | Record (path, rev, commit, PR, verdict, provider) | Justification |
|---|---|---|---|
| B4K-09, -10, -11, -12 | UNREVIEWED → REVIEWED-CROSS-PROVIDER | `t1210-a1312b/r0-antigravity-inv181.json`, r0, `7f79bbf605de`, PR #66, accept, cross-provider | Full coverage by dispositions [0], [2], [4], [5], [6]; verbatim quotes in the register r4 mapping table. Rule (h): five step-3b outputs and `PREREG_STEP3B.md` verified. |
| B4K-13, -14, -17 | UNREVIEWED → REVIEWED-CROSS-PROVIDER | `t1210-cbd0bf/r1-antigravity-inv169.json`, r1, `b2b77ff817e8`, PR #64, accept, cross-provider | Dispositions [0], [2] (caveats F-R1-02 and F-R1-03 carried), [9]. Rule (h): unverified (nothing checkable). |
| B4K-22 … B4K-25, B4K-27 (new) | — → REVIEWED-SAME-PROVIDER | `t1210-96c6cf/r0-claude-inv189.json`, r0, `37cfd0e3a935`, PR #68, accept, **same-provider** | Dispositions [0]–[9]; the [4] caveats (R1, R6) are carried. Same-provider, so never cross-provider. Rule (h): PREREG_STEP4 verified. |

[NUM] Each identity check matched: the record's PR and commit prefix agree with `docs/research/daily-reports/2026-12-10-lab-20261210-1500-3482.md:207–217` (checker command of §2). That is an identity check only, not evidence.

**Left UNREVIEWED, with reasons.** [DER, from the unchanged D1 r2 rule applied by the checker]
- B4K-18, B4K-19, B4K-21, B4K-26: partial mapping (rule d). B4K-19 and B4K-26 were downgraded in revision 1.
- B4K-20: no step-3b disposition states it.
- B4K-28: no disposition covers it.
- B6D-04 … B6D-12: the accepting record t1210-ec4131 r3 (`f49cd124238b`, PR #65) has its review **withheld**, so rule (e) applies.
- B6D-13 … B6D-20: the record is same-provider, and **rule (h) fails**. 7 of the 9 stage-2b data files differ from `data/lab/b6d/stage2b/SHA256SUMS.txt` (record finding F1: CRLF at hashing time).
- C1N-01 … C1N-04: no record of t1211-7405d0 is in the snapshot.

[NUM] t1210-6c36f2 is an OPS record with withheld review text; the checker accounts for it under `other_records` and no entry maps to it. No r1 or r2 entry changed status (the r1 baseline column is unchanged). Command: as in §2.

## 5. Negative controls (each exits 1; logs in `data/lab/d1_register/`)

| Control | Command flag | Caught by |
|---|---|---|
| corrupted stage-2b bound value | `--corrupt B6D-16:1.9263` | R3 data mismatch (1.9266 vs 1.9263) |
| $D_1/F_{\rm corr}$ verdict flipped to HOLDS | `--flip-text B6D-16 '**FAILS** (BOUND-FAILS)' '**HOLDS** (BOUND-HOLDS)'` | R13 verdict-word check |
| cross-provider status from same-provider record t1210-96c6cf | `--promote B4K-22 REVIEWED-CROSS-PROVIDER` | R11 (exceeds SAME-PROVIDER) |
| cross-provider status from same-provider record t1210-829561 | `--promote B6D-16 REVIEWED-CROSS-PROVIDER` | R11 (rule h already blocks; exceeds UNREVIEWED) |
| promotion despite withheld review | `--promote B6D-04 REVIEWED-CROSS-PROVIDER` | R11, rule (e) |
| (rev. 1) B3 verdict flipped | `--flip-text B6D-18 '**B3 SUPPORTED**' '**B3 NOT-SUPPORTED**'` | R13 (exited 0 in revision 0) |
| (rev. 1) promotion of partial B4K-26 | `--promote B4K-26 REVIEWED-SAME-PROVIDER` | R11, rule (d) |
| (rev. 1) promotion of partial B4K-19 | `--promote B4K-19 REVIEWED-CROSS-PROVIDER` | R11, rule (d) |

[NUM] The pass log and all eight control logs were produced by the commands in `sim/lab/d1_register/README.md` §r4; exit codes 0 (pass) and 1 (each control).

## 6. Repository checks

- [NUM] `make verify`, run on an `rsync` copy of the workspace in the scratch area: `SUMMARY: 30 passed, 0 failed`. No file under `sim/` in the workspace was created or modified by it.
- [DER, premise: this patch changes only the register, `sim/lab/d1_register/`, `data/lab/d1_register/` and this report, none of which `make replay-check` or `make stage0-verify` reads] `make replay-check` and `make stage0-verify` were **not run**.

## 7. Open points

- [OQ] Promoting B6D-04 … B6D-12 needs the withheld t1210-ec4131 review text, or a new review.
- [OQ] Promoting B6D-13 … B6D-20 needs a corrected stage-2b manifest, through the stage-2b task, not this one.
- [OQ] Promoting B4K-19 and B4K-26 needs a disposition that poses the B4K-19 question, and one that asserts B4K-26's premise statuses (or a narrower B4K-26 claim in a later revision).
- [OQ] The mappings are the author's coverage judgement and are open to review.
- [OQ] Some Source line ranges locate a passage rather than a single sentence. The checker checks only that each range exists and that the quoted numbers are in it.
