# PREREG Amendment 2 (task t1227-9a6c4f), 2026-12-27: revision 1, after collection and after review

Disclosed as written **after** collection, in response to review findings F1–F8 (`.lab/REVIEW.json`, same-provider fresh-session review). It changes no severity level, no persistence rule (P6), no corpus file and no item's source locator. PREREG.md and its seal (`ba1b3ab5…8d18c`) are unchanged. Amendment 1 stays in force.

## B1. How a blocker is established (F1, F2)

PREREG P5 defines CHECKER-BLOCKED-NO-OD as "a frozen check prevents the edit but no open owner decision covers it". In revision 0 the author asserted blockers from the records without testing them. From this revision on, a check counts as a **blocker** only if it is shown on a scratch copy of the tree:

- **LIVE-BLOCK:** the check passes at baseline and fails after a probe edit of the item's target text.
- **ADDS-FAILURE:** the check already fails at baseline, and the edit adds new failure lines. This is recorded, but it is **not** sufficient for CHECKER-BLOCKED.
- A file-hash pin that already differs at baseline (stale pin) is **not** a blocker.

Tool: `sim/lab/prereview_defects-t1227-9a6c4f/probe_checkers.py`, with output in `checker_probe.csv` and `checker_probe_baseline.txt`. The probe edit is the recorded new string where one exists. Otherwise it is a marker edit, or for S9-OPEN8 the live OPEN count.

**Tested check set.** Ten frozen checks (check_register, foundfix and s1s2fix line_diff, check_r31, check_section1/2/9, check_foundation_current, check_r32, D1 r25 check_applied), plus a re-implementation of check_r33p rule Q10.

**Limit.** The set is not exhaustive. "No live blocker found" therefore means "none in the tested set". Items whose correction would itself be an edit to a frozen check (checker/control defects) keep CHECKER-BLOCKED-NO-OD on the basis of the task rule that forbids editing existing checks. They are labelled "not probe-testable".

None of the probed checks belongs to the three mandatory checks (`make verify`, `make replay-check`, `make stage0-verify`). "Blocked" therefore follows the lab precedent (D1 r25 §4.2) that a correction task must not make an existing frozen check fail. A failing mandatory check is not implied.

## B2. Two non-correction values in the applicability column (F3)

P5's four classes presuppose that a correction exists. Two values are added for rows where none is recorded:

- `NOT-APPLICABLE-NO-CORRECTION`: DIV-2. The source says "no correction is identified".
- `NOT-APPLICABLE-OPEN-QUESTION`: R30-PROPAGATION and R24-F4. The source item is a question, not a correction.

The R30-PROPAGATION search has now been run (`r30_propagation_search.csv`). Its hits are reported in REPORT §3.5 as **candidates**. Under the sealed P3 rule they are not corpus-recorded items, so they are not added to the ledger.

## B3. Reclassifications that follow from B1 and B2

Each change below results from applying P5 with A1 precedence to tested evidence:

| Item | rev 0 | rev 1 | Evidence (checker_probe.csv) |
|---|---|---|---|
| S9-OPEN8 | APPLICABLE-CORRECTION-ONLY | CHECKER-BLOCKED-NO-OD | check_section9.py S3 LIVE-BLOCK ("does not match tally ('8')"); Q10 S9 pin LIVE-BLOCK |
| S2-L53 | ALREADY-TARGETED | CHECKER-BLOCKED-NO-OD (secondary ALREADY-TARGETED) | s1s2fix line_diff.py D1 LIVE-BLOCK; Q10 S2 pin LIVE-BLOCK; A1 precedence puts CHECKER-BLOCKED above ALREADY-TARGETED |
| R24-L1424 | CHECKER-BLOCKED-NO-OD | APPLICABLE-CORRECTION-ONLY (conditional) | no tested check newly fails; the recorded blocker (Q10 register pin) already differs at baseline |
| R24-L710 | CHECKER-BLOCKED-NO-OD | APPLICABLE-CORRECTION-ONLY (conditional) | same prepared D1 r24 block and same recorded blocker; the EOF-append proxy triggers no tested check |
| DIV-2 | APPLICABLE-CORRECTION-ONLY | NOT-APPLICABLE-NO-CORRECTION | B2 |
| R30-PROPAGATION | APPLICABLE-CORRECTION-ONLY | NOT-APPLICABLE-OPEN-QUESTION | B2 |
| R24-F4 | CHECKER-BLOCKED-NO-OD | NOT-APPLICABLE-OPEN-QUESTION | B2 |

**Conditions on the R24 rows.** Both are conditional on two things:
- D1 r24's own K1–K14 checker has not been re-run against the current register.
- D1 r24 raised an owner question on the Q10 pin. It has no entry in the owner-decision register, so it is not an OD under P5. The owner may still regard it as binding.

## B4. New columns and totals (F4, F5, F6, F7)

New ledger columns:
- `live`: `no (ABSENT)` when persistence is ABSENT.
- `od_basis`: whether the OD *names* the item or blocks it by *mechanism*. For the by-mechanism OD-016 rows it adds that OD-016 option A, as worded, covers only the r31-deferred edits.
- `blocker_evidence`: the probe result.

New collector totals: live counts, and the number of distinct string-checked text locations. The DIV rows are cross-document views of PC rows at the same location.

The string origin of R24-L1424 is relabelled "recorded (truncated at ellipsis)".

The independent verifier compares persistence columns only, so it is unaffected. The new columns are not independently recomputed (REPORT §6).
