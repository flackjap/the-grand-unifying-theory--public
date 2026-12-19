# Report — D2 Section 9 standalone draft: contribution provenance and review methodology (task t1218-fb2b1d)

Author: Claude (research-author role). Revision r0 and r1 on 2026-12-18, revision r2 on 2026-12-19. Status: **UNREVIEWED**. A fresh-session same-provider review is the planned review, so the most this report can reach is same-provider review. No physics claim is made.

## 1. Question, success and failure (fixed before any run)

The question, tally definitions, section structure, checker rules S1–S12 and negative controls NC01–NC16 were fixed in `PREREG.md`. Its SHA-256, `0d4e529d5da23d0662ffe3a6193dc3917c1e0d150cf1f30a88d2a453688f5c57`, was written to `PREREG.sha256.txt` at 12:05:03 UTC on 2026-12-18. The first tally run started at 12:06:06 UTC, so the order was PREREG first, then the tally. **That timing is self-attested and cannot be verified from the patch,** because the workspace has no git history (review finding F6 of r1). To make the order verifiable at integration, PREREG.md and PREREG.sha256.txt could be committed in a separate commit ahead of the rest; this report does not do that, since commits are outside its control. `shasum -a 256 -c PREREG.sha256.txt` still prints `PREREG.md: OK` at the end of revision r2 (§6). PREREG.md has never been edited.

## 2. Method

- **[NUMERICAL_OBSERVATION]** `tally_provenance.py` parses the register's single entry table, every JSON file under `docs/research/review-records/`, the D1 r2 status-rule block, `docs/research/OWNER_DECISIONS.md`, and the header lines of the technical report and the article. Command: `python3 -I sim/lab/d2_report/section9-t1218-fb2b1d/tally_provenance.py`.
- **[NUMERICAL_OBSERVATION]** Determinism (revision r2): two runs into scratch (`--out data/lab/scratch/r2x`, `--out data/lab/scratch/r2y`) and the committed run are byte-identical for all four CSV outputs (`cmp`). Their SHA-256 values are in `data/lab/d2_report/section9-t1218-fb2b1d/SHA256SUMS.txt`. Revisions r0 and r1 passed the same test on the earlier snapshot.
- **[MODEL_ASSUMPTION]** The draft tables were generated mechanically from the tally CSVs by a scratch helper, which is not evidence. `check_section9.py` binds the table cells and the tagged and bound numbers to the CSVs, so the committed check is the evidence, not the helper. Its coverage is exactly rules S1–S12 (pre-registered), S8b and S13–S18 (r1 additions), and S7b, S8c, S9b, S16b and S19–S22 (r2 additions; §7). Free prose is checked only by fixed wordings: bare digits; label and citation presence; "peer review", refereeing and external-review wording; resolution, recommendation or acceptance wording next to an open owner decision; daily-report promotion wording; REVIEWED-* wording above a named family's highest status, or whole-family REVIEWED-* wording unless every entry of the family has that status; provider names next to a `[rec:]` or `[providers:]` tag; ESTABLISHED labels; and wording that transfers review to a section ("thereby reviewed", "inherits review", "counts as reviewed"). The meaning of free prose is not otherwise checked, and paraphrases outside these patterns can still pass.

## 3. Input hashes and snapshot drift (revision r2)

- **[NUMERICAL_OBSERVATION]** Revision r2 runs on a newer repository snapshot than the one PREREG §2 fixed. The tally writes `input_drift` rows to `header_interpretation.csv` comparing each PREREG §2 hash (and the r0/r1 record aggregate) with the current file. Four inputs changed (`input_drift_count,changed,4`):
  - register `6fc704c7…df7f` → `4ffb4b11…f376`;
  - technical report `81a2d0cf…a61e` → `f04f799c…ffea3`;
  - owner decisions `dfe23e56…2fde` → `f0b9cec2…bca8`;
  - review-record aggregate `75160af2…ebcc` → `73b445fa…f0d2`.

  The article (`e16d654b…5172`) and the r10 baseline (`29ba254f…a239`) are unchanged. The current values are in the `input_sha256` rows.
- **[NUMERICAL_OBSERVATION]** Effect of the drift on the tally:
  - Register statuses: every per-family and per-status count is unchanged. The entry table moved from lines 387–683 to 393–689, and the status-rule block (lines 12–32, hash `2bf92c72…2ab2`) is unchanged.
  - Records: 9 new record files under `t1218-51f576`, `t1218-812684`, `t1218-b8f3c4` and `t1218-b9a6ae`, giving 103 records and 59 task ids.
  - OD-012 now has a heading and reads as open.
  - The technical report gained header line 16 (D2 r19), and its later lines shifted by one.
- **[MODEL_ASSUMPTION]** Handling: PREREG §2 says a hash difference "is reported and nothing is silently re-based". Revision r2 reports the drift mechanically, as above and in draft §9.6, and re-bases the draft openly on the current snapshot, so every committed output can be reproduced from the workspace. The alternative was to keep r1's numbers, which can no longer be reproduced here. It was rejected because the evidence rule requires every number to come from a listed command.

## 4. Tally summary (current snapshot)

- **[NUMERICAL_OBSERVATION]** Register: 297 entry rows (lines 393–689) in 11 families. UNREVIEWED 190, UNREVIEWED · CONTESTED 2, REVIEWED-SAME-PROVIDER 37, REVIEWED-CROSS-PROVIDER 45, RETRACTED 23, and 0 of each REVIEWED-… · CONTESTED status. The status totals and the family totals both sum to 297, and no status falls outside the seven defined ones. Every row has 7 cells under the `check_register.py` splitting rule. Source: `register_status_tally.csv`.
- **[NUMERICAL_OBSERVATION]** Records: 103 files parsed, 0 unparseable, 59 task ids.
  - Verdicts: 59 accept (all integrated) and 44 revise.
  - Independence: cross-provider 41 accept and 36 revise; same-provider 18 accept and 8 revise. Every independence label agrees with its provider pair.
  - 36 records have withheld review text, and 36 have an empty `task_title`.
  - 6 task ids have more than one reviewer provider, and 0 have more than one author provider.
  - The pair × verdict table sums to 103.

  Source: `review_records_tally.csv`.
- **[NUMERICAL_OBSERVATION]** The status-rule block hash equals the value recorded in `review_mapping_r2.json`.
- **[NUMERICAL_OBSERVATION]** Owner decisions read mechanically: OD-001 … OD-004 are resolved, and OD-005 … OD-012 are open (8 open, 4 resolved).

## 5. Header-consistency findings (for a later correction task; no draft edited)

- **[DERIVATION]** Premises: (i) the technical report's §3 editorial rule ("UNREVIEWED as a whole until a review record of task D2 accepts it", now at TR:34), which K1 extends to every section; (ii) checks K0–K5 of `PREREG.md` T5; (iii) **K1 counts any accepting, integrated record whose `task_title` names the task label as accepting the section as it stands now. It ignores the record's revision and any edit made to the section after the review.** Premise (iii) was used but not stated in r0 and r1 (review finding F1 of r1). The register's rule (a) requires a matching revision, so (iii) is weaker than the register rule.
- **[NUMERICAL_OBSERVATION]** Counts (finding F2 of r1 corrected): `header_consistency.csv` has **27 check rows over 18 distinct header units**. The rows are 7 MISMATCH, 12 CONSISTENT, 8 UNCHECKABLE and 0 INDETERMINATE. The 8 UNCHECKABLE rows cover 6 units: D2 r2, D2 r4, D2 r8 (K1 and K2b), D2 r14 (K1 and K3), and the two D2 r19 units (`16:u1`, `16:u2`). Revision r1 wrote "24 header units" and "seven units are UNCHECKABLE". Those were check rows, not units: r1's snapshot had 24 rows over 16 units, with 7 UNCHECKABLE rows over 5 units.
- **[DERIVATION]** The seven K1 MISMATCH units, each with its accepting record(s), and the later edit units the tally lists (`post_review` rows; edit wording, a date on or after the record's `reviewed_at`, and the same top-level section):

  | Unit | Task | Accepting record (revision, reviewed date) | Later edit units (tally) |
  |---|---|---|---|
  | `TR:4:u2` | D2 r7 | `t1213-ad4e72/r0-claude-inv273.json` (r0, 2026-12-13) | 6: D2 r6 (same day), D1 r8, D1 r10, D1 r11, D2 r18, D2 r19 |
  | `TR:5:u1` | D2 r3 | `t1210-ea4361/r1-claude-inv198.json` (r1, 2026-12-11) | 4: D2 r6, D1 r8, D1 r11, D2 r19 |
  | `TR:5:u2` | D2 r6 | `t1213-bb42eb/r1-claude-inv270.json` (r1, 2026-12-13) | 6: D2 r7 (same day), D1 r8, D1 r10, D1 r11, D2 r18, D2 r19 |
  | `TR:7:u1` | D2 r5 | `t1211-05364a/r1-claude-inv233.json` (r1, 2026-12-12) | 6: D2 r7, D2 r6, D1 r8, D1 r10, D1 r11, D2 r18 |
  | `TR:8:u1` | D2 r9 | `t1213-fc9191/r2-claude-inv285.json` (r2, 2026-12-13) | 0 |
  | `TR:10:u1` | D2 r12 | `t1214-5a204a/r1-claude-inv322.json` (r1, 2026-12-14) | 1: D1 r10 (§11.4) |
  | `TR:15:u1` | D2 r18 | `t1218-b8f3c4/r1-antigravity-inv410.json` (cross-provider; r1, 2026-12-18) | 1: D2 r19 (same day) |

  Matching is at top-level-section granularity, so the lists are over-inclusive. D2 r19, for example, names §3.6, §3.12 and §4.3, none of which lies in D2 r18's §§3.13–3.23 or §7.4. The lists point the correction task at what to check. They do not prove that reviewed text changed. The direction statement (7 understating, 0 overstating) therefore holds **only under premise (iii)**. For the six units with later edit units, "the header states less than the records show" is not established.
- **[DERIVATION]** Section-local conventions (`conv` rows; added in r1, unchanged in method):
  - D2 r3 and D2 r6 (editorial TR:338) say that a same-provider read does not change UNREVIEWED. They are consistent with that section rule.
  - D2 r7 (TR:218) and D2 r9 (TR:820) tie UNREVIEWED to a pending cross-provider read.
  - D2 r5 (TR:660) states no convention.
  - D2 r18 has no section editorial (NOT-STATED).
  - D2 r12 (TR:1021) repeats the §3 rule. **Revision r1's claim that D2 r12 is "a MISMATCH under its own section's stated rule as well" is withdrawn.** D1 r10 corrected §11.4 after the accepting record, so it is not established that the current §11 text is the text that record accepted. The draft now carries this as an OPEN_QUESTION.
- **[DERIVATION]** New at this snapshot, D2 r18 (`TR:15:u1`): the header says UNREVIEWED and "These corrections have not been reviewed", while a cross-provider accepting record of task t1218-b8f3c4 ("D2 r18 + D1 r12", r1, integrated) is now committed. Under premises (i)–(iii) this is a MISMATCH. It is the only MISMATCH backed by a cross-provider record. It is a candidate stale header for the correction task. Whether it is stale is not established, because a same-day D2 r19 edit is listed. The overlap is at top-level-section granularity only.
- **[MODEL_ASSUMPTION]** Caution for the correction task (requested by finding F1): a K1 MISMATCH alone does not justify rewording a header to "reviewed". Where the section was edited after the accepting record, such a rewording would state review of text that may never have been reviewed. Register rule (a), with its matching-revision requirement, governs.
- **[NUMERICAL_OBSERVATION]** K4 ("no status change") for D1 r8, D1 r10, D1 r11, D1 r12 and D1 r13 is CONSISTENT. The current statuses equal the latest earlier baseline. K0 ("not peer-reviewed", in both drafts) and K5 (article headline zones cite only REVIEWED-CROSS-PROVIDER entries) are CONSISTENT. The UNCHECKABLE units cannot be resolved from the repository alone, because records with an empty title cannot be related to a header label.

## 6. Checks (revision r2)

- **[NUMERICAL_OBSERVATION]** `python3 -I sim/lab/d2_report/section9-t1218-fb2b1d/check_section9.py --log data/lab/d2_report/section9-t1218-fb2b1d/check_pass.log` gives `RESULT: PASS (0 failures)` over 103 statement units.
- **[NUMERICAL_OBSERVATION]** `python3 -I sim/lab/d2_report/section9-t1218-fb2b1d/run_negative_controls_section9.py --log data/lab/d2_report/section9-t1218-fb2b1d/negative_controls.log` gives `SUMMARY: 41/41 controls rejected; baseline PASS`.
  - Each control fails at least its intended rule.
  - S8b and S8c report with the S8 prefix, S9b with S9, and S7b with S7. NC24, NC31 and NC40 are S8-family rejections, NC30 is S9b and NC33 is S7b.
  - NC05 and NC07 also trip S3, because their inserted text contains digits.
- **[NUMERICAL_OBSERVATION]** `make verify`-equivalent: `sim/verify_regressions.cpp` was built in the scratch area with the Makefile's `CXX` and `CXXFLAGS` (`g++ -O3 -std=c++17 -Wall -Wextra -Wno-unused-variable -Wno-unused-but-set-variable -Wno-unused-parameter -o data/lab/scratch/verify_regressions sim/verify_regressions.cpp`) and run from the repository root. It gave `SUMMARY: 30 passed, 0 failed`. This follows suggestion F5 of r1: no build product was written outside scope or scratch in r2. The compiler printed harmless `xcrun` cache-file warnings, because the sandbox blocks the system temporary directory.
- **[MODEL_ASSUMPTION]** `make replay-check` and `make stage0-verify` were **skipped**. This task touches no code, fixture or data they cover: its only writes are files in its three scope directories.
- **[NUMERICAL_OBSERVATION]** `shasum -a 256 -c PREREG.sha256.txt`, run in `research/track-d/D2-section9-t1218-fb2b1d/`, prints `PREREG.md: OK`. `shasum -a 256 -c data/lab/d2_report/section9-t1218-fb2b1d/SHA256SUMS.txt`, run from the repository root, prints OK for every line.

## 7. Deviations (disclosed)

1. **`PREREG.md` is unchanged in every revision.** Items 2–16 are implementation choices or additions made after the preregistration. Apart from item 13, none changes a pre-registered definition, rule or threshold. Item 13 is the re-basing of PREREG §2's input snapshot, and it is reported, not hidden.
2. The checker's identifier allowlist (S3) also accepts `K0`–`K5`, `T1`–`T5` and `Sn`. This was written before the first checker run.
3. The first r0 checker run failed on 7 draft lines. The **draft** was fixed and the checker was not relaxed.
4. After the first r0 control run, the control log format changed from "first failing rule" to "all failing rules". No control or verdict changed.
5. Revision r0 wrote an extra file, `inputs_sha256.txt`. It is folded into `header_interpretation.csv` (item 11).

**Revision r1** (2026-12-18).

6. Tally additions (additive only): two `derived` rows (`tasks_multi_reviewer_provider`, `tasks_multi_author_provider`), and `header_interpretation.csv` with `conv`, `k1_mismatch_reading` and `direction` rows. The conv patterns and precedence were written after the K1 verdicts were known. They are an interpretation aid and change no verdict.
7. Checker additions (tightening only): S8b and S13–S18.
8. Control additions: NC17–NC28.
9. Aggregate-hash formula. There is one line per file under `docs/research/review-records/`, of the form `<sha256 hex>  <repository-root-relative path>\n`. The lines are ordered by relative path and concatenated, and the hash is the SHA-256 of the UTF-8 bytes.
10. Draft text changes for r0 findings F1, F2 and F5–F7.
11. File-count limit (at most 15 files): the input hashes are written as `input_sha256` rows of `header_interpretation.csv`.
12. In r1, `make verify` rebuilt the gitignored `sim/verify_regressions` in the workspace. Revision r2 builds in scratch instead (§6).

**Revision r2** (2026-12-19, after the same-provider review of r1).

13. **Snapshot re-basing (§3).** The workspace snapshot changed between r1 and r2, and 4 PREREG-fixed inputs differ. The tally now writes `input_drift` rows, with the PREREG hash, the current hash and SAME/CHANGED for each input, and an `input_drift_count` row. The draft binds that count and states the drift in an editorial and in §9.6. All numbers are recomputed on the current snapshot: records 94→103, task ids 55→59, accept 55→59, revise 39→44, withheld 34→36, OD-012 absent→open, open ODs 7→8, header rows 24→27, MISMATCH 6→7. Register status counts are unchanged.
14. **Post-review edits (finding F1).** The tally now writes `post_review`, `post_review_n` and `post_review_count` rows (rule in §5 and in the script comment). Each record's `reviewed_at` is read for this purpose. The draft states premise (iii) explicitly in §9.7, qualifies the direction bullet, adds a `[post:]` tag for every K1 MISMATCH unit, withdraws the D2 r12 "own rule as well" claim (now an OPEN_QUESTION), and adds a caution bullet for the correction task. This rule was written after the K1 verdicts were known. It changes no verdict.
15. **Checker additions (finding F3; tightening only, no pre-registered rule relaxed).**
    - S7b: rejects refereeing and external-review wording.
    - S8c: rejects recommendation, "should", proposal, acceptance or adoption wording on a line that names an open OD.
    - S9b: rejects promotion or review-level wording on daily-report lines.
    - S16b: rejects whole-family quantifiers with a REVIEWED-* token unless every entry of the family has that status.
    - S19: providers are stated only by one `[providers:]` tag, which must equal the provider set of the pair × verdict rows, with no provider names in that line's prose. This ties the §9.1 provider list to the tally.
    - S20: rejects the ESTABLISHED label, since this section cites no external literature. Bound numbers and table rows must be NUMERICAL_OBSERVATION or DERIVATION.
    - S21: rejects "thereby reviewed", "inherits review/status" and "counts as reviewed".
    - S22: `[post:]` tags must equal `post_review_n`, and every K1 MISMATCH unit needs one.

    Draft edits made to comply: the §9.4 sentence "A family is therefore never described as reviewed as a whole" was reworded to "so their statuses are mixed", and the §9.7 open-question bullet no longer says "should adopt".
16. **Controls.**
    - NC29–NC35 encode the r1 reviewer's accepted mutations: a whole-family B6/B6C promotion, daily-report promotion, a recommendation under OD-009, "thereby reviewed", "refereed external reviews", an invented provider in the tag and in prose, and ESTABLISHED relabelling. NC35 and NC36 cover the last two.
    - NC37–NC41 mutate the new tags and rules.
    - NC08, NC16, NC18, NC26, NC27 and NC28 were **retargeted** with the same intent. Their literal targets were r1 snapshot values, such as the hash's first digit, `records_parsed=94`, `387-683` and `TR:337`, and these no longer exist. They now use value-agnostic patterns. No pre-registered control was dropped or weakened.
17. **Finding F4.** The §9.1 provider bullet is split into a MODEL_ASSUMPTION schema convention and a NUMERICAL_OBSERVATION that carries the `[providers:]` tag.
18. **Finding F2.** The unit and row counts are corrected in §5.

## 8. What this task does not establish

- It does not edit or correct the technical report, the register or the article. It does not decide how any MISMATCH header unit should be reworded.
- It does not establish whether reviewed text changed after review for any unit. The `post_review` lists are over-inclusive pointers at top-level-section granularity, and they do not compare revisions or text.
- It does not resolve, interpret or recommend the outcome of any owner decision (OD-005 … OD-012).
- It does not scan daily reports for reviews without a record, so no list of daily-report-only reviews is given. This remains a disclosed gap.
- It does not verify claim-level mappings (rules (c)–(h)). It counts statuses as the register states them.
- It does not describe, or speculate about, any withheld review text.
- The checker does not verify the meaning of free prose beyond the fixed rules listed in §2.
- The PREREG-before-tally order is self-attested and cannot be verified from the patch (§1).
- Its counts hold only at the recorded hashes and must be recomputed at splice time. The snapshot has already moved once (§3).

## 9. Model-assumptions register

Not applicable. No physical or mathematical model is introduced or assessed. The section's MODEL_ASSUMPTION units are adopted reporting conventions only. Under N3 they concern the lab's provenance records at the recorded snapshot, not the Dynamic-Space Hypothesis or any model class.
