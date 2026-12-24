# PREREG — D2 r30: correction-only closure of the 16 non-FAITHFUL foundation-unit findings of audit t1224-7274e3 (task t1224-90a972)

**Status:** sealed before the first edit to `publication/2026-12/TECHNICAL_REPORT.md`. Its SHA-256 is in `PREREG.sha256.txt`. **Author:** Claude (research-author role). **Date:** 2026-12-24.

Every statement below is `[MODEL_ASSUMPTION]` (protocol premise of this text-correction task). None is a physical assumption. N3 scope: this is a text and provenance correction of one draft. It bears on no physics, on no model's validity, and not on the foundational Dynamic-Space Hypothesis.

## 1. Question

Is each of the 16 non-FAITHFUL findings of the merged audit t1224-7274e3 (units U001, U009, U010, U023, U042, U043, U055, U060, U081–U085, U090–U092; `research/track-d/D2-foundation-xverify-t1224-7274e3/VERIFICATION.md` §2, `data/lab/d2_foundation_xverify-t1224-7274e3/units.csv`) correct when re-checked against the live register and the primary records at this snapshot? If so, can the report lines be corrected by in-place one-line-for-one-line replacements, with no register change and no pre-emption of OD-005, OD-010 or OD-014?

## 2. Input digests (recorded before any edit)

| File | SHA-256 |
|---|---|
| `publication/2026-12/TECHNICAL_REPORT.md` (1152 lines) | `679336d0c230702eb00f433a90c7583fdf003274709087c9e3fb50513fe02e1a` |
| `publication/2026-12/CLAIMS_REGISTER.md` | `7ad4e89914b70d84af466982fc5b2f427cfb6f8ff2535502f1a5f6257e73dc6b` |
| `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md` | `13eb381e710cce1925d745a73c73c1cd02bbb6ae8a1d2257d68ca6303fe3f210` |
| `publication/2026-12/REFERENCES.md` | `09ad8f24df67c175520e7e443f7b7fe676502b0a0e4e81e2d6ec3f93fd88deb8` |

The report and register digests equal the audit's inputs (task assumption 2), so the audit's report line locators apply unchanged.

## 3. Reads made before sealing

The task file, `AGENTS.md`, the neutrality standard, the audit's `VERIFICATION.md`, the 16 finding lines and report lines 56, 131, 240–249, 266–279, 340, 369, 443–455 and the section headings. Also the register rows and notes cited by the audit (lines 83–85, 106, 420, 542, 556, 565, 574, 620, 621, 639, 640, 651, 669, 674, 676, 679, 690, 702, 704–712, 989, 991, 1020, 1021, 1132, 1144) and the primary lines B6c `REPORT.md:41–60, 208`, B6d `REPORT.md` and `REPORT_STAGE2.md` register and stopping-rule lines, `REPORT_STAGE2B.md:259–272`, `REPORT_STAGE2C.md:1–20, 43–64`, `REPORT_STAGE2D.md:1–12`, B6 `AUDIT.md:171–174, 273–274`, `data/lab/b6d/stage2b/summary.txt:15–20`, `B4S_CONSISTENCY_AUDIT.md:143, 166, 167, 193, 205`, `REPORT_STEP4.md:176–177, 185–193`. A baseline run of the committed overreach detector went to scratch. These reads are what makes the plan in §5 possible. They are disclosed, not hidden.

## 4. Disposition categories

- **APPLIED:** the finding is confirmed by an independent primary-line re-check. The correction follows the audit's proposal, with editorial changes only.
- **APPLIED-MODIFIED:** the finding is confirmed, but the proposed wording is changed because one of its facts, tags or omissions does not match the primary record or the task constraints. The reason is given.
- **CHALLENGED:** the finding is not confirmed. A primary-line counter-locator is given and the line is not changed.

## 5. Planned change set (fixed now)

- Finding lines (16): 45, 60, 61, 79, 166, 167, 195, 200, 375, 376, 377, 378, 379, 461, 462, 463.
- Lockstep lines: none. A pre-seal search found the stale `[unreg: U-1]` tag only on lines 45, 60 and 61 and the `CLAIMS_REGISTER.md:106` locator only on lines 195 and 200. Line 369 (editorial caption, omits `stage2c/` and `stage2d/`) is not a finding line and does not quote finding text. It is left unchanged and listed as a follow-up.
- End of file: one empty separator line and one `*Editorial:*` line are appended (1152 → 1154 lines).
- If a re-check yields CHALLENGED, that line is dropped from the change set. Any other deviation is recorded as such in `REPORT.md`.

## 6. Constraints on corrected wording

C1. Each `[reg: ID; KIND; STATUS]` tag matches the live register row on ID, Kind and Status.
C2. Wherever B4K-12 counts appear, both minK readings appear side by side: 4 of 15 under the step-1 rule and 15 of 15 under the prospective rule. OD-005 is named as open.
C3. B4K-23, B4K-25 and B4K-39 (steps 4/5) carry their register Status `REVIEWED-SAME-PROVIDER`. No wording calls them cross-provider reviewed (OD-010).
C4. Every continuum count stays conditional on its stated assumptions, and the continuum questions B4S-23 and B4S-24 keep the label `[OPEN_QUESTION]`. OD-014 is not touched.
C5. No register Status, Reviews or verdict label is upgraded. The B4s binding INCONCLUSIVE verdicts stay.
C6. No statement about the foundational hypothesis is added.

## 7. Checker rules (`sim/lab/d2_report/foundfix-t1224-90a972/check_foundation_current.py`)

The checker is additive: it reads the report and the register and modifies nothing. It returns `RESULT: PASS` only if all rules hold.

- R1. No `[unreg: U-1]` tag anywhere in the report.
- R2. No `CLAIMS_REGISTER.md:106` locator anywhere in the report.
- R3. Lines 45 and 60 carry `[reg: B4S-42; MODEL_ASSUMPTION; UNREVIEWED]`. Line 61 carries it and keeps `[reg: B1-14; …]` and `[unreg: U-2]`. Line 195 names B4S-42 and `CLAIMS_REGISTER.md:420`. Line 200 cites `CLAIMS_REGISTER.md:420`.
- R4. Line 79 does not contain the bare clause "so the $l=0$ result rests on the non-symmetric eigensolver". It states the archived-`dsyev` caveat, the 15/1 coverage, both minK counts (4 of 15 and 15 of 15) and `OD-005`, and it carries B4K-12 and B4K-39 tags.
- R5. Lines 166 and 167 start with `- **[OPEN_QUESTION]**`. Line 166 carries B4K-01, B4K-12, B4K-23, B4K-25 and B4K-39 tags, both minK counts and the word "conditional". Line 167 carries B4K-25 and B4K-28 tags and "conditional".
- R6. Every `[reg: …]` tag on the 16 lines matches the live register on ID, Kind and Status. A Status that differs from the register fails, so an upgrade fails.
- R7. Any line that mentions B4K-12 counts (`of the 15` or `of 15`) mentions both 4 and 15 readings. No changed line contains "cross-provider" next to B4K-23, B4K-25 or B4K-39.
- R8. Line 375 lists h = 0.20. Line 376 lists 40 and `s(64,80)`, carries B6-05 and not B6-19. Line 377 names stages 2c and 2d and carries B6D-19. Line 378 names `max_iter=5000`, `1e-13` and B6C-05. Line 379 contains `X1`.
- R9. Line 461 cites `B6c-two-body-force-convergence/REPORT.md` and `REPORT_STAGE2D.md`. Line 462 cites B6c `REPORT.md:56`. Line 463 cites `summary.txt:17` and `:19` and not `:17–19`, and names B6D-22 and B6D-23.
- R10. Structure: 1154 lines, and the last line is the appended `*Editorial:*` D2 r30 line.

On the pre-task report, the checker must report each APPLIED or APPLIED-MODIFIED finding as failing (finding reproduction). In that mode R10 is reported but not counted as a finding.

## 8. Negative controls (`run_controls.py`; at least 10, applied to scratch copies of the revised report)

K1 reinsert `[unreg: U-1]` on line 45 · K2 reinsert `CLAIMS_REGISTER.md:106` on line 200 · K3 a single-rule B4K-12 count on line 79 (remove the step-1 reading) · K4 upgrade B4K-25 on line 167 to `REVIEWED-CROSS-PROVIDER` · K5 restore the "rests on the non-symmetric eigensolver" clause on line 79 · K6 change line 166's label to `[DERIVATION]` · K7 remove h = 0.20 from line 375 · K8 restore B6-19 on line 376 · K9 restore `summary.txt:17–19` on line 463 · K10 insert a line mid-file · K11 delete the `X1` clause on line 379 · K12 downgrade B4S-42 Kind on line 60 to `DERIVATION`. Every control must give `RESULT: FAIL`.

## 9. Line-diff rule (`line_diff.py`)

Compare the pre-task text (reconstructed from a scratch copy taken before the first edit and verified against the digest in §2) with the revised file. PASS only if lines 1–1152 pair one-to-one, the changed set equals the §5 set, and exactly two lines are appended (an empty line, then the editorial line).

## 10. Success and failure conditions

Success: all §6 constraints hold, the checker passes on the revised text, it reproduces every applied finding on the pre-task text, all controls are rejected, the line diff passes, the three non-report inputs are byte-identical at the end, and the three mandatory repository checks pass. Failure: any of these fails, or any write lands outside the task's `scope_paths`.
