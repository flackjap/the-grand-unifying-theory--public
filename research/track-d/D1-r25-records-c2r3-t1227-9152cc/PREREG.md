# PREREG — D1 r25 (task t1227-9152cc)

Sealed before the first edit to any publication or checker file. Author: Claude (research-author role), 2026-12-27.
Correction and provenance only. No computation about physics, no Kind/Status/Reviews change, no promotion. The task's review is same-provider (fresh Claude session), and nothing here is presented as cross-provider.

## P0. Question and pre-seal observations (disclosed)

At the task base, the unchanged register checker `sim/lab/d1_register/check_register.py` prints `RESULT: FAIL (24 problems)`. All 24 are "review records of task … are not accounted for in the mapping file", for exactly the 24 task IDs listed in `.lab/TASK.json` (no further unaccounted tasks). The task has two parts:

- (a) Classify the 24 record tasks and account for them additively in a new `review_mapping_r13.json`, with no promotion.
- (b) Apply the C2 r3 Lin–Zeng proposals PC-01a, 02a, 02b, 03a, 04a, 05a, 06, 08 (register) and PC-04c (article) verbatim, wherever this does not make a committed checker fail.

Before sealing I ran read-only and scratch-copy inspections. **No publication or checker file in the workspace was edited.** I disclose them here because they shape the apply/defer list in P3:

1. Baseline runs: the register checker gives 24 failures, all of the "not accounted" type. The article checker gives PASS with body word count 4992. The article controls give 52 controls, 51 rejected, only C33 NOT DISCRIMINATING (OD-011). `line_diff.py` (t1224-90a972) gives LINE_DIFF: PASS.
2. Scratch dry run (copy of the tree under `$LAB_SCRATCH`), all 9 proposals applied with `sim/lab/d1_r25-t1227-9152cc/apply_corrections.py`. Each 'old' string occurred exactly once. Besides the 24 record failures, the register checker then also failed on these:
   - `B4K-28: unmapped numeric token '2.2'` (from PC-05a, "Theorem 2.2"; R1);
   - `B4K-22/24/25/28: Claim/Kind/Scope/Source differ from the r4/r5/r6/r7 snapshot` (R14, R17, R19, R23);
   - `R32: B4K-22/24/25/28 Claim/Kind/Scope/Source cells differ from the r10 baseline`.

   These come from PC-01a (B4K-22), PC-04a (B4K-24), PC-08 (B4K-25) and PC-05a (B4K-28), which are the proposals that edit Claim cells of table rows. The proposals PC-02a, 02b, 03a and 06, which edit the r7 note lines 1350/1353 outside the table, and PC-04c, which edits the article, produced no checker failure.

   The R14/R17/R19/R23/R32 snapshot checks compare byte hashes of every row's Claim/Kind/Scope/Source cells against the committed files `r4_rows_sha256.json` … `r7_rows_sha256.json` and `r10_status_baseline.json`. Making them pass would need one of three edits: a change to those files, a change to existing checks, or an exemption mechanism inside existing checks. All three are excluded by the task's failure criteria ("no existing check … may be altered", "any edit to … an existing review_mapping or value_map file"; the snapshot files are also outside `scope_paths`). The '2.2' token could be mapped by an additive `value_map_r12.json` loader, but that would not remove the snapshot failures, so it is not needed.

## P1. Record-classification categories (as D1 r21 PREREG P1, unchanged)

Every record file of every task is read: all JSON fields, including `review` where it is present. Exactly one category is assigned per task, by the first matching test in this order:

1. **NOT-ACCEPTING.** The task has no record file that has both `verdict == "accept"` and `integrated_revision == true`.
2. **PROMOTION-CANDIDATE.** Under the unchanged status rule (a), the task's integrated accepting record counts for a registered artifact. That requires the task ID to equal the `task_id` of an artifact in any committed mapping file (r2–r12), and the record revision to match that artifact's revision label. Affected entry IDs are listed. **No promotion is applied.**
3. **OD-BLOCKED.** The record could bear on the review status of register entries that an *open* owner decision names in its "Blocks" line, and only through that decision's outcome. The decision ID is cited.
4. **DRAFT-OR-AUDIT-REVIEW-NO-ENTRY.** The record reviews draft text, an audit, a verification report, a re-execution record or a register/draft revision, and none of tests 1–3 applies.

An open decision that names the task without naming register entries (for example OD-016, which names t1226-cf809a for report lines) does not make the task OD-BLOCKED. The link is recorded in a `notes` column. Records of B6d algebraic-error-closure stages are pre-registered verification computations on existing B6d solver outputs. No mapping file names them as an artifact, and no open decision's Blocks line names register entries through them. They therefore fall to test 4 as verification reports, and the notes column says so. Verdict, revision, independence and integrated flags are copied from the record fields and never inferred. The reviewed artifact is identified from `task_title`, or, where the record withholds it, from committed repository paths or reports that name the task ID (locator given).

## P2. Mapping file and loader

- `sim/lab/d1_register/review_mapping_r13.json` holds `status_rule_sha256` (copied from r2), empty `artifacts` and `entries`, and one `other_records` line per task. Each line ends with "r25 applies no promotion."
- `check_register.py` gains exactly one block, inserted directly after the r12 block. It mirrors the r12 block line for line with `12` → `13`: the same status-rule hash check, the same rejection of artifact or entry mappings, and the same rejection of redefinitions. No other line of the checker changes. The committed diff is `data/lab/d1_r25-t1227-9152cc/check_register_diff.txt`.
- No value-map file is created or changed, because no applied proposal adds a token to a checked cell.

## P3. Proposals: apply / defer (fixed)

Applied verbatim, with old/new strings parsed from `PROPOSED_CORRECTIONS.md` by the script, never retyped. Each must have an occurrence count of 1 in the untouched file and immediately before its own application:

| ID | File | Location |
|---|---|---|
| PC-02a | CLAIMS_REGISTER.md | r7 note on B4K-22 (line 1350) |
| PC-02b | CLAIMS_REGISTER.md | line 1350 |
| PC-03a | CLAIMS_REGISTER.md | line 1350 |
| PC-06 | CLAIMS_REGISTER.md | r7 correction of B4K-25 (line 1353) |
| PC-04c | POPULAR_SCIENCE_ARTICLE.md | line 81 |

Deferred. Not applied, recorded with reasons:

| ID | Reason |
|---|---|
| PC-01a (B4K-22 Claim), PC-04a (B4K-24 Claim), PC-08 (B4K-25 Claim) | Application makes the committed register checker fail (R14/R17/R19/R23 row snapshots; R32 r10 baseline), which existing checks and snapshot files outside scope enforce (P0.2). This is the task's assumption 4 deferral rule. |
| PC-05a (B4K-28 Claim) | As above, and in addition the unmapped token '2.2' (R1). |
| PC-01b, 02c, 03b, 04b, 04d, 05b, 05c, 07a (technical report) | Not applied by task design: any report edit outside the earlier task checker's allowed lines makes `line_diff.py` (t1224-90a972) fail (OD-016). |

The PC-08 conjugation clause is a DERIVATION recorded in C2 r3 PC-07 (premises: $J$ and $L$ real). It is cited, not re-derived. Because PC-08 is deferred, the clause does not enter the register in this task.

The register-versus-report and register-versus-article wording divergence that remains is listed line by line in REPORT.md.

## P4. Controls (each on scratch copies of the final tree)

Each control is required to make its checker exit non-zero.

- (i) `check_register.py --drop-record T` for one r13 task (t1226-dac83d). Expected: FAIL "not accounted".
- (ii) A scratch copy of r13 whose `artifacts` gains one entry. Expected: FAIL "must add no artifact and no entry mapping". Variant (ii-b): a non-empty `entries` field.
- (iii) A scratch copy of r13 that adds an `other_records` key already defined in r12 (t1222-d40302). Expected: FAIL "redefines other_records".
- (iii-b) A scratch copy of r13 with a different `status_rule_sha256`. Expected: FAIL.
- (iv) Replaces task control (iv) as the task permits, since PC-08 is deferred.
  - (iv-a) A scratch copy of the final tree with the deferred PC-08 applied. Expected: register checker FAIL (R14/R17/R19/R23/R32). This shows the C2 r3 Claim-cell edits are checked, and it is the deferral evidence.
  - (iv-b) Applied edits post-condition check `sim/lab/d1_r25-t1227-9152cc/check_applied.py`. For each applied proposal it requires the new string ×1 and the old string ×0 in the final file. It also requires the technical report SHA-256 to equal its pre-task value. Controls: revert PC-06 in a scratch copy (FAIL); revert PC-04c in a scratch copy (FAIL); alter one byte of a scratch technical report (FAIL).
- Diagnostic, not a control: whether `check_register.py` notices a revert of PC-06 in a scratch copy. This is recorded as observed, whichever way it comes out.

Summary line: "all controls discriminate" only if every control above exits non-zero with its expected text.

## P5. Success criteria

As in `.lab/TASK.json`, with criterion (iv) of the controls as in P4. At the end:

- this PREREG hash is unchanged;
- 0 Kind/Status/Reviews differences across all register rows;
- register checker `RESULT: PASS`;
- the article checker PASSes with body word count ≤ 5000, and its control verdicts equal the base verdicts (51/52, C33 only);
- the technical report is byte-identical, and `line_diff.py` gives PASS;
- the mandatory checks have been run on a scratch copy of the final tree.

## P6. Scope (N3)

This is provenance bookkeeping about review records and citation-accuracy wording for Lin & Zeng (arXiv:1703.04016v4) in the register and article. It bears on no physics claim, no model class and not on the foundational Dynamic-Space Hypothesis.
