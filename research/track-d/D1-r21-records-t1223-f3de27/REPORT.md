# D1 r21 + D2 r28 — accounting for 32 unmapped review records and adjudicating 5 lexical-guard failures (task t1223-f3de27)

- **Author:** Claude (research-author role), 2026-12-23.
- **Review:** same-provider only (fresh Claude session). Nothing here is a cross-provider result.
- **Nature:** correction and provenance bookkeeping only. No new computation, no physics claim, no status change, no promotion.
- **Pre-registration:** `PREREG.md`, SHA-256 `b9d85793ab7c274e49357a8ffaf7035a72f35729e2da081fc9c56f4cfa64f503` (`PREREG.sha256.txt`). It was sealed at 2026-12-23T12:28:56Z, before the first edit to any publication or checker file, and re-checked unchanged at the end (§8). The timing is self-attested from the shell clock.

## 0. Question, success and failure conditions (fixed before any edit)

At this snapshot the unchanged checker `sim/lab/d1_register/check_register.py` fails with 37 problems:

- 32 committed review-record tasks are accounted for by no mapping file.
- 5 lines are failures of the R31, R31a and R31d cluster-correspondence guards on technical-report §7.12 rows U7-23, U7-36 and U7-37.

For each record, the task asks what it reviews, its verdict and independence, and whether it bears on any entry's review status under the unchanged status rule (a). For each guard line, it asks whether the line is a genuine wording defect or a lexical false positive. The success and failure criteria are those of `.lab/TASK.json`, fixed in PREREG P3. The categories and the adjudication rule are in PREREG P1 and P2.

**Assumption check (NUMERICAL_OBSERVATION).** Running `python3 -I sim/lab/d1_register/check_register.py` on the pre-task snapshot gave `RESULT: FAIL (37 problems)`, exit 1. The 32 task IDs it printed (`data/lab/d1_r21_records-t1223-f3de27/unaccounted_tasks_before.txt`) are exactly the 32 the task lists. The 5 guard lines are in `guard_fail_lines_before.txt`. There is no difference from the task statement.

## 1. Per-record classification (32 tasks, 54 record files)

All 54 record JSON files were read in full by `classify_records.py`, including their `review` field where present. The verdict, revision, independence and integrated cells are copied from the record fields. `tally_check.py` re-derives them independently from the raw files and agrees: `TALLY: AGREE (0 problems)`, in `tally_check.log`. The full table, including record file names, review-text presence and notes, is `data/lab/d1_r21_records-t1223-f3de27/records.csv`.

**Tally (NUMERICAL_OBSERVATION, `tally_check.py`):**

| Category | Tasks |
|---|---|
| DRAFT-OR-AUDIT-REVIEW-NO-ENTRY | 31 |
| OD-BLOCKED | 1 |
| PROMOTION-CANDIDATE | 0 |
| NOT-ACCEPTING | 0 |

Independence by task: 25 cross-provider, 7 same-provider. Every task has an integrated `accept` record.

**DERIVATION (zero PROMOTION-CANDIDATEs).**

- *Premises:*
  - (P1) Under the unchanged rule (a), as recorded in the register's status-rule block and in OD-010, an accepting record counts only if it belongs to the task that produced the registered artifact and matches that artifact's revision label.
  - (P2) The producing task of each mapped registered artifact is the `task_id` field of its mapping entry in `review_mapping_r2.json` … `r10.json`. Those IDs are t1129-… to t1212-…, plus four `pending:` placeholders.
- *Step:* none of the 32 task IDs (t1217-… to t1222-…) occurs as an artifact `task_id`. `tally_check.py` confirms this with a text scan: "artifact-owning task IDs among the 32: 0".
- *Conclusion:* no record can count under rule (a), so no record is a PROMOTION-CANDIDATE. This holds for the mapped artifacts. If a registered artifact exists with no mapping entry at all, these premises do not cover it (§7, OQ-3).

**The OD-BLOCKED record.** t1217-ccc35d is the independent cross-provider verification of B6d stages 2c and 2d.

- Its per-claim verdicts cover B6D-21 … B6D-37 (D1 r11 notes).
- It is not the producing task, so rule (a) does not count it.
- OD-010 is open. Its "Blocks" line names "Promotion of B6D-29…B6D-37 on the existing cross-provider accept". This verification is exactly the second case OD-010 describes: an independent cross-provider verification task whose per-claim verdicts cover an earlier artifact's entries.

So the record bears on B6D-29 … B6D-37 only through the outcome of OD-010. r21 does not act on it. B6D-21 … B6D-28 are covered by the same verdicts, but OD-010 does not name them (§7, OQ-2).

**Open-decision links that are not OD-BLOCKED** (per P1, a decision that names a task without naming register entries):

- t1218-b9a6ae: OD-012, a review-package question about this audit.
- t1220-dcffc0: OD-013, G7 review-package wording.
- t1221-ce8775: OD-007 names B6D-04 … B6D-12, but it asks about releasing the review text of t1210-ec4131 or commissioning a fresh review. A re-execution record is neither.

**Finding (NUMERICAL_OBSERVATION).** The task names open decisions OD-005 to OD-015. In this snapshot, `docs/research/OWNER_DECISIONS.md` lists 10 open decisions, OD-005 … OD-014. It has no OD-015 entry (`grep -n OD-015 docs/research/OWNER_DECISIONS.md` gives no output). No classification here depends on OD-015.

**Artifact identification.** Six records have an empty `task_title` but are named in committed text, and the locator is cited in the CSV: t1217-68c357, t1217-9d71bd, t1220-ecdb9d, t1221-0eef92, t1222-c2141f and t1222-d40302.

Four are named in no committed text: t1218-7f2cc7, t1219-f846d7, t1221-9aff06 and t1221-e7d6e0. For these, the artifact column is marked **inferred**, from date, PR order, finding counts and independence. These inferences are HYPOTHESIS-level, not evidence. The category does not depend on them: none of the four IDs owns a mapped artifact, and no open decision names them. They are classified DRAFT-OR-AUDIT-REVIEW-NO-ENTRY on the premise that they review draft or register revisions. If one of them reviewed a registered artifact without a mapping entry, OQ-3 applies.

**Per-record table** (generated from `records.csv`; "int." means `integrated_revision: true`):

| # | Task | Revisions: verdict (integrated) | Independence | Reviewed artifact | Category | Entries / decision |
|---|---|---|---|---|---|---|
| 1 | t1217-68c357 | r0 accept (int.) | cross-provider | D1 r10 revision r4 continuation: register/draft revision and article corrections | DRAFT-OR-AUDIT-REVIEW-NO-ENTRY | — |
| 2 | t1217-9d71bd | r0 revise (not int.), r1 accept (int.) | cross-provider | D3 r3 article corrections (popular-article draft text) | DRAFT-OR-AUDIT-REVIEW-NO-ENTRY | — |
| 3 | t1217-a9bb50 | r0 accept (int.) | cross-provider | D1 r11 + D2 r17: register notes and draft wording (title) | DRAFT-OR-AUDIT-REVIEW-NO-ENTRY | — |
| 4 | t1217-ccc35d | r0 accept (int.) | cross-provider | B6d stages 2c/2d independent cross-provider verification report (title; research/track-b/B6d-two-body-solver-control/xverify-stage2cd-t1217-ccc35d/VERIFICATION.md) | OD-BLOCKED | B6D-29, B6D-30, B6D-31, B6D-32, B6D-33, B6D-34, B6D-35, B6D-36, B6D-37 / OD-010 |
| 5 | t1217-d9fe6b | r0 accept (int.) | cross-provider | cross-provider faithfulness audit of the popular-article draft (title) | DRAFT-OR-AUDIT-REVIEW-NO-ENTRY | — |
| 6 | t1218-51f576 | r0 revise (not int.), r1 accept (int.) | cross-provider | cross-provider audit of technical-report Section 4 force part and 7.2-7.3 (title) | DRAFT-OR-AUDIT-REVIEW-NO-ENTRY | — |
| 7 | t1218-7f2cc7 | r0 revise (not int.), r1 revise (not int.), r2 accept (int.) | cross-provider | inferred: D2 r19 + D1 r13 continuation of t1218-82f25d (draft corrections); finding counts 4/4/1 match docs/lab/D2_R19_REPORT.md revisions 2-4 (R19-R2-01..04, R19-R3-01..04); not confirmed by committed text naming t1218-7f2cc7 | DRAFT-OR-AUDIT-REVIEW-NO-ENTRY | — |
| 8 | t1218-812684 | r0 revise (not int.), r1 accept (int.) | cross-provider | cross-provider audit of technical-report Section 3 B1/B2/B4s part and 7.8 (title) | DRAFT-OR-AUDIT-REVIEW-NO-ENTRY | — |
| 9 | t1218-b8f3c4 | r0 revise (not int.), r1 accept (int.) | cross-provider | D2 r18 + D1 r12 draft/register corrections (title) | DRAFT-OR-AUDIT-REVIEW-NO-ENTRY | — |
| 10 | t1218-b9a6ae | r0 revise (not int.), r1 revise (not int.), r2 accept (int.) | cross-provider | cross-provider audit of technical-report Section 3 B4k part (title) | DRAFT-OR-AUDIT-REVIEW-NO-ENTRY | — |
| 11 | t1218-fb2b1d | r0 revise (not int.), r1 revise (not int.), r2 accept (int.) | same-provider | D2 Section 9 standalone draft (title) | DRAFT-OR-AUDIT-REVIEW-NO-ENTRY | — |
| 12 | t1219-0062fc | r0 revise (not int.), r1 accept (int.) | cross-provider | cross-provider audit of technical-report Section 4 C1a part and 7.5-7.7 (title) | DRAFT-OR-AUDIT-REVIEW-NO-ENTRY | — |
| 13 | t1219-5baaf4 | r0 revise (not int.), r1 revise (not int.), r2 accept (int.) | cross-provider | cross-provider audit of technical-report Section 8 (title) | DRAFT-OR-AUDIT-REVIEW-NO-ENTRY | — |
| 14 | t1219-be84c7 | r0 revise (not int.), r1 revise (not int.), r2 accept (int.) | cross-provider | D2 r20 + D1 r14 draft/register corrections (title) | DRAFT-OR-AUDIT-REVIEW-NO-ENTRY | — |
| 15 | t1219-d21a87 | r0 revise (not int.), r1 accept (int.) | same-provider | B4k steps 3a/3b pre-registered re-execution record (title) | DRAFT-OR-AUDIT-REVIEW-NO-ENTRY | — |
| 16 | t1219-df340f | r0 accept (int.) | same-provider | B6d stage 2d pre-registered re-execution record (title) | DRAFT-OR-AUDIT-REVIEW-NO-ENTRY | — |
| 17 | t1219-f846d7 | r0 accept (int.) | cross-provider | inferred: D2 r21 + D1 r15 Section 8 correction (date 2026-12-19 and PR order after t1219-5baaf4); not confirmed by committed text naming t1219-f846d7 | DRAFT-OR-AUDIT-REVIEW-NO-ENTRY | — |
| 18 | t1220-930aba | r0 revise (not int.), r1 accept (int.) | same-provider | G6 re-execution record (B1 TEST 2 controls, B6c ladders) and inventory (title) | DRAFT-OR-AUDIT-REVIEW-NO-ENTRY | — |
| 19 | t1220-dcffc0 | r0 revise (not int.), r1 accept (int.) | cross-provider | B6d stage 2c pre-registered re-execution record (title) | DRAFT-OR-AUDIT-REVIEW-NO-ENTRY | — |
| 20 | t1220-ecdb9d | r0 accept (int.) | same-provider | B4s re-execution packaging revision (re-execution record) | DRAFT-OR-AUDIT-REVIEW-NO-ENTRY | — |
| 21 | t1221-0513dd | r0 revise (not int.), r1 accept (int.) | cross-provider | blind cross-provider text audit of technical-report 7.1 and 7.9-7.12 (title) | DRAFT-OR-AUDIT-REVIEW-NO-ENTRY | — |
| 22 | t1221-0eef92 | r0 accept (int.) | cross-provider | G3 B4k step-3c re-execution record | DRAFT-OR-AUDIT-REVIEW-NO-ENTRY | — |
| 23 | t1221-9aff06 | r0 revise (not int.), r1 accept (int.) | cross-provider | inferred: D2 r22 + D1 r16 10.4 correction (2026-12-21; r0 has 8 findings, matching docs/lab/D2_R22_REPORT.md "findings F1-F8"); not confirmed by committed text naming t1221-9aff06 | DRAFT-OR-AUDIT-REVIEW-NO-ENTRY | — |
| 24 | t1221-9da2ce | r0 accept (int.) | cross-provider | cross-provider re-scoring audit of four same-provider reproduction verdicts (title) | DRAFT-OR-AUDIT-REVIEW-NO-ENTRY | — |
| 25 | t1221-ce8775 | r0 accept (int.) | cross-provider | B6d stage 1/2a re-execution record, final fix (title) | DRAFT-OR-AUDIT-REVIEW-NO-ENTRY | — |
| 26 | t1221-e7d6e0 | r0 accept (int.) | same-provider | inferred: D2 r23 correction of 7.9-7.12 (same-provider review, 2026-12-21; docs/lab/D2_R23_REPORT.md: "at most a same-provider (fresh Claude) review"); not confirmed by committed text naming t1221-e7d6e0 | DRAFT-OR-AUDIT-REVIEW-NO-ENTRY | — |
| 27 | t1222-5d975e | r0 revise (not int.), r1 accept (int.) | cross-provider | G3 bracket #B re-execution record (title) | DRAFT-OR-AUDIT-REVIEW-NO-ENTRY | — |
| 28 | t1222-61f333 | r0 accept (int.) | same-provider | release-readiness inventory (title) | DRAFT-OR-AUDIT-REVIEW-NO-ENTRY | — |
| 29 | t1222-755f26 | r0 accept (int.) | cross-provider | E2 Section-6 cross-provider audit: re-derivation and re-execution of E2S-01..E2S-08 (title) | DRAFT-OR-AUDIT-REVIEW-NO-ENTRY | — |
| 30 | t1222-c2141f | r0 accept (int.) | cross-provider | D2 r24 / D1 r17 revision 4: verification and report | DRAFT-OR-AUDIT-REVIEW-NO-ENTRY | — |
| 31 | t1222-d40302 | r0 accept (int.) | cross-provider | D2 Section 1 standalone draft and N3 overreach audit (research/track-d/D2-section1-t1222-d40302/) | DRAFT-OR-AUDIT-REVIEW-NO-ENTRY | — |
| 32 | t1222-d60bf4 | r0 revise (not int.), r1 accept (int.) | cross-provider | D2 Section 2 draft and model-assumptions consistency audit (title) | DRAFT-OR-AUDIT-REVIEW-NO-ENTRY | — |

## 2. Guard adjudications (5 failure lines, 3 rows)

Flagged sentences are quoted as the checker's own `sentences()` splitter produces them. The splitter breaks after `.` or `;` plus whitespace. Before-text is from the pre-task report, SHA-256 `107b7d92…9ae6` (`inputs_sha256.txt`).

| # | Failure line(s) | Flagged sentence (before) | Adjudication | After |
|---|---|---|---|---|
| G1, G2 | R31a line 796; R31d block at line 796 (row U7-23) | "The rule (a) FAIL stays counted as a FAIL by pre-registration." No \`dgeev\` split-type attribution of a particular pair is made at this setting (none is in the Claim cell of B4K-11;" | **DEFECT-CORRECTED.** The sentence denies a split-type attribution and does not itself state that such an attribution is conditional on the cluster-correspondence premise. The conditional sat only in a later sentence, after a `;`. This is a form defect, not a factual error: the denial is true, since no attribution is made. | "… No \`dgeev\` split-type attribution of a particular pair, which would be conditional on the cluster-correspondence premise, is made at this setting (none is in the Claim cell of B4K-11;" |
| G3, G4 | R31a line 811; R31d block at line 811 (row U7-36) | "the rule (a) FAILs remain counted." No \`dgeev\` split-type attribution of a particular pair is made at these settings (none is in the Claim cell of B4K-08;" | **DEFECT-CORRECTED.** Same reasoning as G1/G2. | "… No \`dgeev\` split-type attribution of a particular pair, which would be conditional on the cluster-correspondence premise, is made at these settings (none is in the Claim cell of B4K-08;" |
| G5 | R31: row U7-37 lacks 'cluster-correspondence premise' | Row U7-37: "(D2 r7; corrected in D1 r10; split in D2 r23, the count discrepancy and its conditional attribution are audited in row U7-47)" | **DEFECT-CORRECTED.** The row refers to the split-type attribution ("its conditional attribution") without naming the premise. When D2 r23 split U7-37 into U7-37 and U7-47, the premise phrase moved to U7-47 and was lost from U7-37. | "(D2 r7; corrected in D1 r10; split in D2 r23, the count discrepancy and its split-type attribution, which is conditional on the cluster-correspondence premise, are audited in row U7-47)" |

**FALSE-POSITIVE-RECORDED: none.** All five lines meet the P2 defect test.

Each correction only adds the premise, in the wording of U7-47 ("conditional on the cluster-correspondence premise"). It matches B4K-32/B4K-33, which say "presumes" or "needs the cluster-correspondence premise". No fact, premise, conditional, verdict label (`NEEDS-QUALIFICATION`) or bracketed Kind tag changed. No guard regex, value map or threshold changed. The edits are made by `apply_tr_corrections.py`, where each replacement must match exactly once.

The D2 r28 editorial line is appended at the end of the technical report, after the closing rule. Inserting it beside the D2 r23 line instead would shift every later line number. In a first attempt it did: historical checker `check_r26.py` (line-pinned) went from 31 to 32 failures. The end-of-file placement moves no line.

## 3. Mapping input and checker change

- `sim/lab/d1_register/review_mapping_r12.json` holds `artifacts: {}`, `entries: {}`, the r2 status-rule hash, and 32 `other_records` lines. Each line states the task's category and ends "r21 applies no promotion."
- The checker diff, `data/lab/d1_r21_records-t1223-f3de27/check_register_diff.txt`, is one hunk of 12 added lines and 0 removed lines, placed directly after the r10 loader. It is the r10 loader with `10` → `12`. The one structural difference: the file path is built inline (`os.path.join(HERE, 'review_mapping_r12.json')`) rather than through a module-level constant, so that no second hunk is needed.
- The register note **D1 r21 revision note** is appended at the end of `CLAIMS_REGISTER.md`. A first placement above the D1 r20 note shifted register line numbers that historical checker `check_r19.py` pins (G-41 numerals: 6 → 7 failures). At the end of the file it moves no line.

## 4. Results (NUMERICAL_OBSERVATION; commands in §9)

- **Checker after the edits:** `RESULT: PASS (all numeric tokens mapped and matched)`, exit 0, 0 FAIL lines. Summary lines are in `check_pass.log`.
- **Status cells:** `status cells: 297 rows before, 297 after, 0 rows differ in any compared cell`, in `status_cells_before_after.csv`. The comparison covers Claim, Kind, Scope, Source, Status and Reviews.
- **Independent tally:** `TALLY: AGREE (0 problems)`.
- **Negative controls** (`controls.log`, scratch copy). The baseline gives exit 0 and PASS. Each control gives exit 1 with a new FAIL line:

| Control | New FAIL line |
|---|---|
| (i) drop t1222-d60bf4 from r12 | "review records of task t1222-d60bf4 are not accounted for in the mapping file" |
| (ii) inject an artifact | "review_mapping_r12.json must add no artifact and no entry mapping" |
| (iii) redefine r10 key t1215-092a33 | "… redefines other_records t1215-092a33 of an earlier mapping" |
| (iv-a) "The FAILs are attributed to a \`dgeev\` split-type error …" in U7-36 | R31, R31a and R31d (4 lines) |
| (iv-b) pre-r21 U7-37 wording | "R31: technical report row U7-37 lacks 'cluster-correspondence premise'" |
| (v) status-rule hash set to zeros | "review_mapping_r12.json records a different status-rule hash than review_mapping_r2.json" |

  Result: `CONTROLS: ALL DISCRIMINATE`.
- **`make verify`** on a scratch copy of the edited workspace: `SUMMARY: 30 passed, 0 failed`, exit 0 (Python 3.14.8).
- **Existing checkers** (`existing_checkers_before_after.txt`): 23 committed draft and register checkers were run on before and after copies. Only `check_register.py` changes result (37 problems → PASS). The other 22 print identical summary lines before and after:
  - 20 already fail at baseline, on pre-existing snapshot or hash rules;
  - `check_section9.py` and `check_article.py` pass both times;
  - `check_r24.py` and `check_r25.py` exit 2 both times (they expect arguments).
- `make replay-check` and `make stage0-verify` were not run. This change cannot affect them, and the runner runs them at integration.

## 5. Model-assumptions register (neutrality standard §3) — procedural, no physical model

| Field | Entry | Role | Source |
|---|---|---|---|
| Model | none (bookkeeping on review provenance and draft wording) | — | `.lab/TASK.json` |
| Fixed inputs | status rule (a); all checker rules, regexes, thresholds, value maps, baselines and mappings r2–r11 | `IMPOSED` (procedural) | PREREG P4; `inputs_sha256.txt` |
| Classification rule | P1 categories, applied in order | `IMPOSED` (procedural) | PREREG P1 |
| Re-execution and audit records do not review entries | restriction recorded by audit t1221-9da2ce | `IMPOSED` (task assumption) | `.lab/TASK.json` assumptions |
| Inferred artifact identity (4 tasks) | date, PR order, finding counts | `HYPOTHESIS`; not used for any category | `records.csv` |
| Scope sentence (N3) | see §6 | — | — |

## 6. N3 scope sentence

This result holds for the provenance accounting of 32 review-record tasks and for the wording of three technical-report §7.12 rows. These concern the classical M-FLS finite-model B4k artifacts and the historical E2 computations, under the unchanged status rule (a) and the open owner decisions as of this snapshot. It bears on no physics claim, on no other model family, and neither for nor against the foundational Dynamic-Space Hypothesis.

## 7. OPEN_QUESTIONs (none acted on)

- **OQ-1:** There are no PROMOTION-CANDIDATE entries. No separate reviewed mapping task is needed for rule-(a) promotion from these 32 records.
- **OQ-2 (OD-010):** If OD-010 adopts an amendment, could t1217-ccc35d count for B6D-29 … B6D-37? Could it also count for B6D-21 … B6D-28, which its verdicts cover but OD-010 does not name? This is an owner matter.
- **OQ-3:** Does any of the 32 tasks, especially the four with inferred artifacts, review a registered artifact that has no mapping entry in r2–r11? No committed text indicates one. Confirming this needs the withheld review texts or PR metadata, which this workspace does not have.
- **OQ-4:** May an independent cross-provider audit with per-claim verdicts, such as t1222-755f26 for E2S-01 … E2S-08, ever count under rule (a)? No open decision names the E2S entries. The E2S entries stay as the register states.
- **OQ-5:** OD-015 is named by the task but absent from this snapshot's decision register.

## 8. Self-check

- PREREG hash re-checked at the end: unchanged (§9).
- Changed files: within `scope_paths`, and the count is within the limit.
- No frozen or historical file, review record, guard, value map or earlier mapping was edited.

## 9. Commands

```bash
python3 -I sim/lab/d1_register/check_register.py
python3 -I sim/lab/d1_r21_records-t1223-f3de27/classify_records.py data/lab/d1_r21_records-t1223-f3de27/unaccounted_tasks_before.txt --write-mapping
python3 -I sim/lab/d1_r21_records-t1223-f3de27/tally_check.py
python3 -I sim/lab/d1_r21_records-t1223-f3de27/apply_tr_corrections.py          # applied once to the pre-task report
python3 -I sim/lab/d1_r21_records-t1223-f3de27/status_cells.py BEFORE.md publication/2026-12/CLAIMS_REGISTER.md data/lab/d1_r21_records-t1223-f3de27/status_cells_before_after.csv
python3 -I sim/lab/d1_r21_records-t1223-f3de27/run_controls.py "$LAB_SCRATCH"
sh sim/lab/d1_r21_records-t1223-f3de27/checkers_before_after.sh BEFORE_WS AFTER_WS
(cd <scratch copy> && make verify)
shasum -a 256 research/track-d/D1-r21-records-t1223-f3de27/PREREG.md
```
