# PREREG addendum 4 (t1229-1678d3), 2026-12-29 — POST-COLLECTION (revision 2)

**Disclosed as post-collection.** Written after the revision-1 outputs and the revision-1 cross-provider review (findings F1–F3) had been read. Its outputs are **not** pre-registered results. The revision-1 governing classes (PREREG + Addenda 1 and 3) are still computed and published in `rule_comparison.csv` column `class_a3_rev1`, next to the sealed `class_prereg_a1`. Pre-seal inspection for this addendum: the review-record JSON fields (`verdict`, `independence`, `integrated_revision`, providers) of every `docs/research/review-records/` directory dated t1221 or later; the headers and verdict-value counts of the CSV files named in C2; whether those files' committed whole-file hashes equal the current manuscript hashes (none do); the line-hash convention of the two `unit_text_sha256` sources (SHA-256 of the span lines joined by `\n`, no trailing LF: all 71 s11 units and 91 of 114 S1/S2 units match at the recorded line); the non-FAITHFUL rows of the foundation `units.csv` (16). No row class was computed under these rules before sealing.

Scope (N3): bookkeeping only. Nothing here clears anything for release, changes a review status or resolves an owner decision.

## C1 (F1): numerical corroboration is not a section read; tagged-only vs full-body

- `t1222-755f26` is removed from the section-read table. Its scope document (`research/track-c/E2-section6-xverify-t1222-755f26/PREREG.md`, token `Historical E2 only`) describes a numerical re-execution, not a text read. Its per-entry `findings.csv` is reported in a new matrix column `numerical_corroboration` on the rows citing those entries (verdict counts and record id). It has **no** rubric effect: it neither credits nor blocks a row.
- Each section read gets a `read_kind` from its scope document:
  - `t1217-d9fe6b` → `TAGGED-ONLY` (`research/track-d/D3-article-xverify-t1217-d9fe6b/PREREG.md`, token `Every register-tagged sentence`);
  - `t1223-e46c1c` → `FULL-BODY` (`research/track-d/D3-article-n3audit-t1223-e46c1c/PREREG.md`, token `both tagged and untagged body sentences`);
  - every other task in the table → `SECTION` (as sealed).
- Rubric class 6 (READY-AS-LABELLED) now needs a section read of kind `SECTION` or `FULL-BODY`. A `TAGGED-ONLY` read alone gives class 5 at best. The column `section_xp_read` shows `<record>[<read_kind>]`.

## C2 (F2): the complete verdict inventory, 2026-12-21 onward

**Inclusion rule.** A task is a verdict source if (a) its id is dated t1221 or later, (b) its highest-revision record in `docs/research/review-records/<task>/` has `verdict = accept`, `independence = cross-provider`, `integrated_revision = true`, and (c) it committed a per-claim, per-unit or per-sentence verdict file on one of the five manuscripts or the register. The sealed sources (L1, L2V/L2B, V1–V4S) stay. Added:

| id | task | file | locator | text / check |
|---|---|---|---|---|
| N1 | t1221-0513dd | `data/lab/d2_s7rest_xverify_t1221-0513dd/verdicts.csv` | `line` in TR | `statements.csv` `text` by `opaque_id`; rows whose `opaque_id` has `is_control = 1` in `controls_key.csv` are excluded |
| N2 | t1223-96f0ef | `data/lab/d2_s10_xverify_t1223-96f0ef/verdicts.csv` | none (subsection only) | `statements.csv` `text` by `audit_id`; `is_mutant = 1` rows of `controls_key.csv` excluded |
| N3 | t1223-e46c1c | `data/lab/d3_article_n3audit-t1223-e46c1c/verdicts.csv` | `line_start` in ART | `sentences.csv` `text` by `sentence_id` |
| N4 | t1224-7274e3 | `data/lab/d2_foundation_xverify-t1224-7274e3/units.csv` | `report_line` in TR | no text; `proposed_wording`; `od_dependencies` |
| N5 | t1224-9232a3 | `data/lab/d2_s11_xverify-t1224-9232a3/units.csv` | `start_line`–`end_line` in TR | `unit_text_sha256` |
| N6 | t1224-887bd5 | `data/lab/d2_s1s2_xverify_t1224-887bd5/units.csv` | `draft_line` in S1 or S2 | `unit_text_sha256` |
| NC | t1222-755f26 | `data/lab/e2_xverify_t1222-755f26/findings.csv` | register `entry` | numerical corroboration only (C1) |

**Excluded, with reason (reported in `verdict_sources.csv`).** `t1227-31ebee` (record `independence = same-provider`); `t1228-9fb17b` (its `verdicts.csv` checks facts of a correction, not manuscript sentences; it is a correction record, C3); ledger, inventory and register-maintenance tasks whose CSVs hold status snapshots, ratio rechecks or dispositions, not manuscript verdicts; every task dated before t1221 (outside the task's date window; their section reads are kept as sealed).

**Normalization (raw verdict → tier; the raw value is always reported).** `MISSING-PREMISE` → MISSING-PREMISE. `FACTUAL-MISMATCH` → ERROR-FOUND (conservative: a factual mismatch is treated as an error for blocking). `FAITHFUL`, `OK`, `CONFIRMED` → trivial. Every other raw value (`NEEDS-QUALIFICATION`, `SOURCE-MISMATCH`, `KIND-MISMATCH`, `PRIMARY-MISMATCH`, `OVERCLAIM`, `REGISTER-DRIFT`, `STALE-OR-SUPERSEDED`, `LOCATOR-OR-QUOTE-DEFECT`, `LOCATOR-DRIFT`, `ROLE-MISCLASSIFIED`, `AMBIGUOUS`) → NEEDS-REWORDING.

**Persistence of N1–N6 (first applicable rule).**
1. *Text* (N1, N2, N3): exact-substring search of the recorded text in the whole target file. A match is located at the line where it starts. PRESENT = a match starts on the recorded line; MOVED = none there, exactly one elsewhere; AMBIGUOUS = none there, two or more elsewhere; ABSENT = no match. For N2 (no recorded line): exactly one match → MOVED (located), two or more → AMBIGUOUS, none → ABSENT.
2. *Unit hash* (N5, N6): SHA-256 of lines `start..end` joined by `\n` without trailing LF. PRESENT = matches at the recorded span; MOVED = exactly one other span of the same length matches. Otherwise go to rule 3 (a hash miss can be a unit-boundary artefact, so it is not ABSENT).
3. *Committed whole-file hash* in the source task's `inputs_sha256.txt`: equal → PRESENT-BY-FILE-HASH; otherwise rule 4.
4. *Proposed wording* (N4): the record's `proposed_wording`, if not `NONE`, found as an exact substring → CORRECTION-APPLIED (not live; the judged text was replaced by the proposed text).
5. Otherwise UNRESOLVED-PERSISTENCE.

Confirmed live = PRESENT, MOVED, PRESENT-BY-FILE-HASH (as in Addendum 3). ABSENT and CORRECTION-APPLIED are **historical**, not live: they go into a new column `historical_nonlive` and never block. Unresolved non-trivial items make a row NOT-DETERMINED unless a higher class applies (Addendum 3 B2, unchanged).

**Worst verdict.** `worst_live_verdict` is now taken over all confirmed-live verdicts, trivial ones included (so a row whose only live verdict is `FAITHFUL` or `OK` shows it with its record line). The format is `<tier>(<raw>)@<file>:<csv line>`.

**Blockers of N-items.** N4 `od_dependencies` OD ids are validated (unknown → exit 3); OPEN ones become the item's recorded OD (scope `ITEM-DEPENDENCY`). N1–N3, N5 and N6 name no blocker, so theirs is `none`, and the rubric's existing "no recorded blocker → NOT-DETERMINED" applies. `blockers.csv` additionally lists every confirmed-live or unresolved N-item of tier ERROR-FOUND or MISSING-PREMISE.

## C3 (F3): correction records and register qualifications

- A new output, `corrections.csv`, lists the accepted cross-provider correction task `t1228-9fb17b` (final record `t1228-9fb17b/r1-codex-inv747.json`). It gives the applied article text locator (`research/track-d/D3-r6-c1n04fix-t1228-9fb17b/REPORT.md`, first line containing `**Applied article text**`) and the register note. The note is located as the `CLAIMS_REGISTER.md` line containing `C1N-04 cross-provider verdicts and executed-run premise (task t1228-9fb17b`.
- `ART-S2`: its persistence stays ABSENT. The REPORT and summary now say that no **standalone verdict in the enumerated corpus** covers the replacement sentence, but the accepted correction record t1228-9fb17b quotes it and gives its support. Accepting a correction task does not upgrade C1N-04, which stays as the register states.
- `C1N-04-CELL`: its cell-level persistence stays PRESENT (the judged prose of the Claim cell is unchanged). A new field `register_qualification` records that the additive note at the located register line supplies the missing premise while the cell and its UNREVIEWED status are unchanged. The blocker row quotes it. The rubric treatment is unchanged: the cell-level item stays confirmed live. "Defective cell unchanged" and "qualification absent from the register" are now distinct statements.

## C4 controls and runs

NC1–NC8 are kept unchanged. Two controls are added:
- **NC9.** In a scratch article copy, the text of the first N3 sentence with verdict AMBIGUOUS that is ABSENT at baseline is appended to its recorded line. That item must become PRESENT.
- **NC10.** In a scratch tree, the C1 read-kind token is removed from the t1223-e46c1c scope document. The ART rows then have only a TAGGED-ONLY read, so no ART row may be READY-AS-LABELLED.

All controls must be detected. Run, hash and seal procedures are unchanged, and the seal check now includes this addendum. The input manifest adds the C2 files (verdict files, text sources, controls keys, `inputs_sha256.txt` files), the C1 scope documents and the C3 correction REPORT and record.
