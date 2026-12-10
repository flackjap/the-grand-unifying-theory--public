# D1 r3: B4k and B6d results in the claims register (task report)

**Date:** 2026-12-10 · **Author:** Claude (Opus 5.5), research-author role · **Status:** UNREVIEWED (cross-provider review pending).

## Question, success and failure conditions (fixed before editing)

**Question.** Which B4k and B6d results can the claims register carry, with what kind, scope and status? Which existing B6C and B4S entries do the new results qualify, weaken or answer?

**Success conditions.**
- At most 35 new entries.
- Every preregistered verdict and negative result is covered.
- B6C-02, -05, -07, -12, -15 and -16 carry B6D pointers, and B6C-02 cannot be read as a converged-solver pass.
- The audited B4S entries carry the audit's qualifications, with locators.
- The checker exits 0, and the R10 hash is unchanged.
- At least two new negative controls exit 1.
- Every promotion is backed by a committed accepting record.
- `make verify` passes.

**Failure conditions.**
- A promotion without a record, or a cross-provider status on a same-provider record.
- An unqualified "index zero" or "proven", or a resolution of OD-005.
- A B6D entry that states a force law or an error bound, or that omits the F1 test (a) failure.
- Any edit to the status-rule block or to existing observation text.
- Any relaxed check, or any write outside scope.

## Result

- **[NUMERICAL_OBSERVATION]** 33 new entries: B4K-01 … B4K-21 and B6D-01 … B6D-12.
  - `python3 -I sim/lab/d1_register/check_register.py --log data/lab/d1_register/check_pass_r3.log` exits 0. After the r3 revision it reports 229 entries, 647 numeric tokens, 332 data checks, 12 bound checks and 237 quote checks. Before the revision the counts were 646, 276, 12 and 282.
  - The status-rule hash `2bf92c72b003ecd1…` matches (R10).
- **[NUMERICAL_OBSERVATION]** Status changes (new entries only; no r1 or r2 entry changes status, and the count of r1 changes stays 31). Each mapping row in the register gives the record path, revision, commit prefix, PR, verdict, provider type and verbatim disposition quote.

  | Entries | New status | Record | Provider type |
  |---|---|---|---|
  | B4K-01, -02, -03, -16 | REVIEWED-CROSS-PROVIDER | `t1208-776601/r0-antigravity-inv143.json` (r0, accept, PR #58) | cross-provider |
  | B4K-04, -05 | REVIEWED-CROSS-PROVIDER | `t1208-9b10a8/r1-antigravity-inv148.json` (r1, accept, PR #59) | cross-provider |
  | B4K-06, -07, -08 | REVIEWED-CROSS-PROVIDER | `t1208-147b11/r0-antigravity-inv151.json` (r0, accept, PR #60) | cross-provider |
  | B6D-01, -02, -03 | REVIEWED-SAME-PROVIDER | `t1208-2a9e35/r0-claude-inv156.json` (r0, accept, PR #61) | same-provider |

- **[DERIVATION]** (premises: the unchanged D1 r2 status rule; the snapshot has no record directory for these tasks) **UNREVIEWED because the record is pending** (none of t1210-a1312b, t1210-ec4131 or t1210-cbd0bf is in the snapshot):
  - B4K-09 … B4K-12 and B4K-18 … B4K-20 (step 3b);
  - B4K-13, B4K-14, B4K-17 and B4K-21 (audit);
  - B6D-04 … B6D-12 (stage 2a).
- **[DERIVATION]** (premises: rule (a) full coverage; disposition [1] of `t1208-776601/r0-antigravity-inv143.json` states the Jordan block but not the drift) **UNREVIEWED although a record exists:** B4K-15. Its linear-drift consequence is in no disposition statement.
- **[DERIVATION]** (premises: the preregistered verdict lists in the B4k and B6d reports, and the register coverage table) **Coverage.**
  - The 16 B4s $l=0$ settings (15 INDEX-ZERO-PROVEN, 1 UNCERTIFIED): B4K-03, -04, -06, -09, -12.
  - Both tolerance readings: B4K-04, -06, -09, -12, -13.
  - Rule (a): 5 FAIL and 3 PASS at $h$ = 0.1 (B4K-07, -10), plus the exact bracket (B4K-11).
  - B6d stage-1 CAP-SMALL: B6D-01.
  - B6C-12 bounds HOLD, with margins: B6D-04.
  - F1 CONFIRMED and test (a) FAIL: B6D-05.
  - B6C-07 NOT-SUPPORTED: B6D-07.
  - Open questions: B4K-17 … -20 and B6D-10 … -12.
- **[NUMERICAL_OBSERVATION]** (commands in `sim/lab/d1_register/README.md` §r3; logs in `data/lab/d1_register/`) **Negative controls (exit 1).**
  - B4K data corruption (`check_r3_negcontrol_b4k_corrupt.log`).
  - B6D bound tightened below its data value (`check_r3_negcontrol_b6d_bound.log`).
  - B6D margin corruption (`check_r3_negcontrol_b6d_margin.log`).
  - Promotion with a pending record (`check_r3_negcontrol_pending.log`).
  - Cross-provider status on a same-provider record (`check_r3_negcontrol_sameprov.log`).
  - r3 revision: the reviewer's counterexample `--replace B4K-06 'at 4 of' 'at 9 of'`, which exited 0 before the revision (`check_r3rev_negcontrol_count.log`).
  - r3 revision: a corrupted F1 value, `--corrupt B6D-05:2.0065` (`check_r3rev_negcontrol_f1.log`).
- **[NUMERICAL_OBSERVATION]** (command: `make verify`) **Repository check:** `SUMMARY: 30 passed, 0 failed`. For the r3 revision, the same Makefile target was run on a copy in `$LAB_SCRATCH`, so no binary was created under `sim/` (review D1-R3-07); the summary line is in the section below. `make replay-check` and `make stage0-verify` were not run, because no file they read was changed.

## Negative results and caveats

- **[NUMERICAL_OBSERVATION]** Before r3, the unmodified checker exited 1 on this snapshot. Six committed review-record tasks were not accounted for in the r2 mapping. r3 fixes this by accounting for them, not by relaxing a check.
- **[MODEL_ASSUMPTION]** Coverage of each mapping is the author's judgement under the unchanged rule. It is written down with a justification and is open to review.
- **[MODEL_ASSUMPTION]** B4k step 3a's header ("round 0, not yet reviewed") is treated as carrying no revision label. If a reviewer reads it as a label, the cited revision is still r0 and no status changes.
- **[OPEN_QUESTION]** OD-005 is not resolved. Every B4K verdict entry states both readings.
- **[OPEN_QUESTION]** The continuum $l=0$ count, the novelty of Theorem T, a two-centre exterior boundary and an algebraic-error bound all stay open.

## Model-assumptions register

This task introduces no model. It registers results of the M-FLS $l=0$ discrete linearization (B4k) and of the in-phase S1+S1 constrained two-body configuration (B6d). Their registers are in the source reports:
- `research/track-b/B4k-krein-index/REPORT_STEP3B.md` §model-assumptions register;
- `research/track-b/B6d-two-body-solver-control/REPORT_STAGE2.md` §12.

The register scope sentences restate them (N3). Nothing here concerns the foundational hypothesis.

## r3 revision (after the cross-provider review of r3)

All seven findings are addressed. The status rule, all statuses, the existing entries' observation text and every existing checker test and tolerance are unchanged.

- **D1-R3-01 (major), fixed.** [NUMERICAL_OBSERVATION] (command: `python3 -I sim/lab/d1_register/check_register.py --log data/lab/d1_register/check_pass_r3.log`). The rule (h) checks now run for the four promoted artifacts, and all pass:
  - B4k-s1: `quoted_hash` on `PREREG.md` (`a6b83cfb…`, quoted in the accepting record), plus `sums_file` on `data/lab/b4k/SHA256SUMS.txt` (4 files).
  - B4k-s2 and B4k-s3a: `sha_block` on lines 1–4 of the step-2 and step-3 `SHA256SUMS.txt` (4 files each). Their later lines list uncommitted scratch exports.
  - B6d-s1: `sums_file` on `data/lab/b6d/SHA256SUMS.txt` (10 files, including `REPORT.md`).

  The only checker change for this is an optional `base_dir` for manifests that list directory-local names. It adds checks and removes none.
- **D1-R3-02 (major), fixed.** B4K-03 now carries the finite-matrix, exact-kernel target, no-boundedness (B4K-15), no-continuum and no-nonlinear-stability qualifiers. They are a restricting rider on the existing full mapping.
- **D1-R3-03 (major), fixed.** [NUMERICAL_OBSERVATION] (same command). CSV-backed outputs are now `data` specs on the committed CSVs, which are named in the Source cells:
  - B4K-02: `synthetic_control.csv`.
  - B4K-04 and B4K-05: step-2 `results.csv`.
  - B4K-06: step-3 `results.csv`.
  - B4K-08: step-3 `bracket.csv`.
  - B4K-10: step-3 and step-3b `results.csv`.
  - B4K-11: step-3b `bracket.csv`.
  - B4K-12: audit and step-3b `dual_tolerance.csv`.
  - B6D-02: stage-1 `verdict.csv`.
  - B6D-05 and B6D-06: stage-2 `verdict.csv`.
  - B6D-08: stage-2 `diagnostics.csv` and `verdict.csv`.

  The checker now requires every r3 quote spec to match a standalone number: not inside another number or identifier, and not the tail of a hyphenated ID. Step and stage labels are quoted with context ("3a", "step-1", "stage 2a", "stage 2b"). This rule applies only to r3 specs, so it is a strictly added check. The spec mix is now 71 data, 3 upper and 97 quote, against 15, 3 and 142 before. The remaining quotes are setting parameters, thresholds, step labels and counts that no committed CSV holds, such as the B6D-07 admissibility counts.
- **[NUMERICAL_OBSERVATION] New finding from D1-R3-03** (command as above). The B6d stage-2a report prose (`REPORT_STAGE2.md:149`) prints the converged test-(c) value at G_r52, $R_0=36$ as −3.890%. The committed `data/lab/b6d/stage2/verdict.csv` value is −3.8894815%, which rounds to −3.889% at three decimals. The table at line 106 prints −3.8895, so the prose looks double-rounded. B6D-06 now gives −3.8895% from the CSV and names the printed value. The report is outside scope and is not edited; the slip does not change a test outcome, because the threshold is 2%.
- **D1-R3-04 (minor), fixed.** Every Result bullet now carries a label.
- **D1-R3-05 (minor), fixed.** `data/lab/d1_register/SHA256SUMS.txt` now lists the current digests of all D1 files, including the r3 files.
- **D1-R3-06 (minor), fixed.** B6D-07 cites `REPORT_STAGE2.md:276` and `:292–294` instead of the heading at line 274. The B6C-16 note cites `:292–294`. The B4S-04 r3 note now cross-references the step-3b results (B4K-09, B4K-11).
- **D1-R3-07 (suggestion), followed.** B4k step 3a stays unlabelled. `make verify` was run in scratch.

Limits that remain: the checker still does not verify prose meaning or coverage judgements. Quote specs check that a number is present on the cited line, not what it means there. No negative control was committed for a failing rule (h) hash: the existing controls cover R3, R10 and R11, and a hash corruption would require editing a file outside scope.
