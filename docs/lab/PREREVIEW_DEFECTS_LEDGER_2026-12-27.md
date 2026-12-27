# Pre-review known-defects ledger, 2026-12-27 (task t1227-9a6c4f, revision 1): summary for the 12-28 review package

**UNREVIEWED in this revision.** This page lists the defects the lab already knows about in its drafts. It does not clear the drafts for release.

**Sources.**
- Full report: `research/track-d/prereview-defects-t1227-9a6c4f/REPORT.md`.
- Ledger: `data/lab/prereview_defects-t1227-9a6c4f/ledger.csv` (50 rows).
- Blocker probe: `checker_probe.csv` in the same directory.
- Scripts: `sim/lab/prereview_defects-t1227-9a6c4f/`.
- PREREG SHA-256 `ba1b3ab5…8d18c`, sealed before any script existed.
- Amendments 1 and 2 were written after collection and are disclosed as such. Amendment 2 answers the revision-0 review: blockers must now be tested, and 7 rows were reclassified.

**Scope (N3).** This page covers the text and provenance of the drafts and checkers only. It makes no claim about physics, any model or the foundational hypothesis. It changes no draft and no register status, and it resolves no owner decision.

**Method.**
- **Corpus.** 63 merged records dated 2026-12-21 or later, plus the owner-decision register. Every item points to its machine-checked record line.
- **Persistence.** Exact-substring search: PRESENT (found once, at the recorded line), MOVED (found once, elsewhere), ABSENT (not found), AMBIGUOUS (found more than once).
- **Checks on the method.**
  - A second implementation with no shared code agrees on every row.
  - 5 of 5 controls behave as expected.
  - Two runs give byte-identical output, and input hashes are the same at the start and the end.
- **Blockers.** A check counts as blocking only if, on a scratch copy, it passes now and fails after the edit. None of these checks is part of the three mandatory `make` checks; "blocked" follows the lab rule that a correction task must not make an existing frozen check fail.

## Totals (50 rows; 49 live, at 33 distinct string-checked text locations plus 11 description-only rows)

The five DIV rows are cross-document views of PC rows at the same text. "50 rows" is therefore not "50 distinct defects".

| | all rows | live (not ABSENT) |
|---|---|---|
| Severity | S1 3 · S2 10 · S3 25 · S4 12 | **S1 2** · S2 10 · S3 25 · S4 12 |
| Persistence | PRESENT 35 · MOVED 1 · ABSENT 1 · AMBIGUOUS 2 · NOT-STRING-CHECKABLE 11 | — |
| Applicability | OD-BLOCKED 28 · CHECKER-BLOCKED-NO-OD 17 · APPLICABLE-CORRECTION-ONLY 2 (conditional) · NOT-APPLICABLE-NO-CORRECTION 1 · NOT-APPLICABLE-OPEN-QUESTION 2 | OD-BLOCKED 27 (**OD-016 24**, OD-011 1, OD-013 1, OD-015 1) · others unchanged |

## All S1 items

1. **PC-08: PRESENT at `CLAIMS_REGISTER.md:676`** (B4K-25 Claim). "no purely imaginary eigenvalue with nonpositive Krein signature" omits "nonzero". Source: D1 r25 REPORT:88, "The literal defect found by C2 r3 persists". CHECKER-BLOCKED-NO-OD: the fix fails `check_register.py` (R14…R32 row snapshot) and D1 r25 `check_applied.py`. No owner decision covers either check.
2. **S9-OPEN8: PRESENT at `SECTION9_DRAFT.md:92`.** `[[R:owner_decision_count:open=8]]` is a stale tally count presented as the register's current state; the live register has 12 open. Source: RELEASE_INVENTORY_2026-12-26.md:8. **CHECKER-BLOCKED-NO-OD.** The fix fails `check_section9.py` rule S3, which binds the number to the 12-18 tally ("does not match tally ('8')"), and the check_r33p Q10 hash pin on the file. No owner decision covers it. Revision 0 wrongly called this correction-only.
3. **R17-LOC106: ABSENT (not live).** The stale `CLAIMS_REGISTER.md:106` locator at TR:194/199 no longer occurs; D2 r30 corrected it. Source: D1_R17_REPORT.md:29.

## All S2 items

1. **OD016-L440, -L445, -L477, -L683, -L793, -L1117: PRESENT** at those TR lines. These are general statements that "no algebraic-error bound exists", although merged certificates now bound the algebraic error for specific cells. Source: D2_R31_REPORT.md:16 and :62. Blocked by OD-016, which names them.
2. **DIV-1: PRESENT.** TR:230 still cites Lin–Zeng (2.12)–(2.13), unpinned. Register note 1350 now cites (2.11)–(2.13), with the nondegeneracy premise. Source: D1 r25 REPORT:133. OD-016 blocks it by mechanism; option A as worded may not cover it.
3. **DIV-3: PRESENT.** Article line 81 discloses two sketches, but its register source B4K-24 (CR:675) discloses one. Source: D1 r25 REPORT:138. Blocked by `check_register.py`, with no owner decision.
4. **DIV-4: PRESENT.** The register B4K-25 lacks "nonzero", while TR:269 and the article have it. This is the same text as PC-08. Source: D1 r25 REPORT:142. Blocked by `check_register.py`, with no owner decision.
5. **R24-L1424: AMBIGUOUS** (the truncated recorded phrase occurs ×3 in the file, ×1 at line 1424). CR:1424 says "a rigorous algebraic-error bound … remain open" without a certificate qualification, and the prepared D1 r24 note was not applied. Source: D1_R24_REPORT.md:13. **APPLICABLE-CORRECTION-ONLY, conditional** (see below).

## What could be applied without owner action

**No live defect is unconditionally applicable.** Two rows are conditionally applicable:
- **R24-L1424 (S2)** and **R24-L710 (S3).** D1 r24 prepared their note text, and its only recorded blocker, the check_r33p Q10 register pin, already fails because later tasks changed the register. In the probe, no tested check newly fails.
- Conditions:
  - D1 r24's own checker must be re-run on the current register.
  - The prepared text must still match TR:378.
  - The owner must not regard D1 r24's open question on the Q10 pin as binding. That question has no owner-decision entry.

**Everything else is blocked:**
- **TR edits.** Each fails the foundfix `line_diff.py` (the OD-016 subject), D1 r25 `check_applied.py` and the Q10 TR pin.
  - 13 rows are named by OD-016 and 11 are blocked by mechanism.
  - OD-016 option A as worded covers only the r31 edits, and a successor for `line_diff.py` alone would not clear `check_applied.py`.
- **Register Claim cells** fail `check_register.py`.
- **S9-OPEN8 and S2-L53** fail section checks and hash pins.

**No owner decision covers the register, section or `check_applied.py` blockers.**

## Candidates not in the ledger (for reviewer judgement)

A search of the drafts for the stale text r30 corrected in TR turned up three candidates:
- `SECTION2_DRAFT.md:68` still describes TR §3.1/§3.2 as citing `[unreg: U-1]`, which TR no longer does. Likely stale; first pointed out by the reviewer.
- `CLAIMS_REGISTER.md:602` and `:989` contain "non-symmetric eigensolver". This may be legitimate historical text plus its supersession note.

These are not corpus-recorded defects, so they are not ledger items.

## Limits

- The ledger is only as complete as its sealed corpus and label regex.
- 11 rows cannot be checked by string search.
- Blockers were tested against 10 named checks plus Q10 logic, not every check in the tree, and marker edits are proxies for real corrections.
- Severity and class are the author's judgement under the sealed rubric.
