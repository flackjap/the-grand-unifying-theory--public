# D1 r25 report (task t1227-9152cc): record accounting (r13) and the C2 r3 Lin–Zeng corrections that can be applied without a checker failure

Author: Claude (research-author role), 2026-12-27. **UNREVIEWED.** The intended review is a same-provider fresh Claude session, and nothing here is presented as cross-provider. This is correction and provenance work only.

- Pre-registration: `PREREG.md`, SHA-256 `902c2aa19c4719fad610f01225711edce290991555fb3720ab58cc68459b15f5`, sealed 2026-12-27T10:56:09Z before any publication or checker edit and unchanged since.
- `PREREG_AMENDMENT_1.md` (dated 2026-12-27T10:59Z) adds control variant (i-map). It removes nothing.
- Data: `data/lab/d1_r25-t1227-9152cc/`. Scripts: `sim/lab/d1_r25-t1227-9152cc/`.

**Scope (N3).** This is provenance bookkeeping about review records, plus citation-accuracy and disclosure wording for Lin & Zeng (arXiv:1703.04016v4) in the claims register and the popular article. It has no bearing on any physics result, any model class, or the foundational Dynamic-Space Hypothesis. No claim changes Kind, Status, Reviews or verdict.

Statement labels used below: **[NO]** NUMERICAL_OBSERVATION (command in §9), **[DER]** DERIVATION (premises given), **[EST]** ESTABLISHED (cited), **[OQ]** OPEN_QUESTION.

## 1. Question, success and failure conditions

Two questions:
- Can the register checker be brought back to `RESULT: PASS` by additive accounting of the unaccounted review records, with no promotion?
- Which of the C2 r3 Lin–Zeng proposals can be applied verbatim without changing any Kind/Status/Reviews cell, without editing the technical report and without making a committed checker fail?

Success and failure conditions are those of `.lab/TASK.json`, fixed in PREREG P5, with control (iv) as in PREREG P4 and control (i) as amended (A1).

## 2. Summary of outcome

| Criterion | Outcome |
|---|---|
| PREREG sealed before the first publication/checker edit | Met. Hash unchanged. Pre-seal scratch dry runs are disclosed in PREREG P0. |
| records.csv + independent tally | Met. 24 tasks, 43 record files. Tally `AGREE (0 problems)`. [NO] |
| r13 only `other_records`, each line ends "r25 applies no promotion."; one mirrored loader block | Met. The diff is 12 added lines, 0 removed, an exact mirror of the r12 block with r12→r13 and D1 r21→D1 r25 (`check_register_diff.txt`). [NO] |
| Register checker `RESULT: PASS`; 0 Kind/Status/Reviews differences | Met. 297/297 rows identical in every cell. [NO] |
| Negative controls | **9 of 10 discriminate.** The preregistered (i-flag) `--drop-record` does **not** discriminate, for a structural reason (§5, amendment A1). Its replacement (i-map) discriminates. The summary "all controls discriminate" is **not** claimed. |
| Applied proposals shown old/new with uniqueness count 1 | Met for the 5 applied proposals (§4). |
| 4 register proposals (PC-01a, 04a, 05a, 08) | **Deferred**, because applying them makes the register checker fail (§4.2). |
| Technical report byte-identical; `line_diff.py` PASS | Met. [NO] |
| Article checker PASS, word count ≤ 5000; control verdicts unchanged | Met. 4998 words. 51/52 controls rejected before and after, C33 only (OD-011, pre-existing). [NO] |
| Deferred report proposals listed; divergence listed | §6 |
| Mandatory checks on a scratch copy of the final tree | All pass (§8). [NO] |

## 3. Part (a): record accounting

- **[NO]** At the task base, `check_register.py` printed `RESULT: FAIL (24 problems)`. All 24 FAIL lines are "review records of task … are not accounted for in the mapping file", for exactly the 24 task IDs in the task file. There were no further unaccounted tasks (`unaccounted_tasks_before.txt`).
- **[NO]** `classify_records.py` applied the PREREG P1 tests, which are the D1 r21 tests. Every one of the 24 tasks has at least one record with `verdict == "accept"` and `integrated_revision == true`. None owns an artifact in any mapping file r2–r12, and no open owner decision's Blocks line names register entries through any of them. Category tally: **DRAFT-OR-AUDIT-REVIEW-NO-ENTRY = 24**, PROMOTION-CANDIDATE = 0, OD-BLOCKED = 0, NOT-ACCEPTING = 0. Over the 43 record files: 35 cross-provider and 8 same-provider.
- **[NO]** `tally_check.py` shares no code with the classifier and re-derives everything from the raw JSON, a text scan of the mapping files and `OWNER_DECISIONS.md`. Result: `TALLY: AGREE (0 problems)`. 0 artifact-owning task IDs among the 24, and 12 open-decision Blocks lines read.
- Classification notes, recorded in records.csv:
  - The eight B6d algebraic-error-closure stage records fall to test 4 as verification reports. This reading of P1 was fixed in the PREREG before classification.
  - OD-016 names t1226-cf809a and the checker of t1224-90a972, but names no register entry. That is a note, not OD-BLOCKED.
  - t1226-0cb2e7 reviews register notes about B6D-27/B6D-28, which OD-010 (B6D-29…37) does not name.
- **No promotion candidate exists, so there is nothing to list for a later task.** No status was changed.
- **[NO]** The loader block is diffed against the r12 block programmatically: `mirror exact: True` (§9, command C6).

## 4. Part (b): C2 r3 proposals

### 4.1 Applied (verbatim; old/new parsed from `PROPOSED_CORRECTIONS.md`, never retyped)

**[NO]** Each old string occurs exactly once, counted as occurrences (`str.count`), both in the untouched file and immediately before its own application (`applied_proposals.csv`). A dry run on the pre-task files reproduces the final SHA-256 of both files: register `e17a90bc…314e`, article `fd8d9564…e0`. So the final files differ from the pre-task files by exactly these five replacements.

| ID | File:line | old → new |
|---|---|---|
| PC-02a | CLAIMS_REGISTER.md:1350 | ``Lin–Zeng `arXiv:1703.04016v4` (2.12)–(2.13), both retrieved as TeX source on 2026-12-14`` → ``Lin–Zeng `arXiv:1703.04016v4` (2.11)–(2.13), both retrieved as TeX source on 2026-12-14`` |
| PC-02b | CLAIMS_REGISTER.md:1350 | ``…energy form on $E_{i\mu}$, as in Lin–Zeng (2.12)–(2.13).`` → ``…energy form on $E_{i\mu}$, as in Lin–Zeng (2.11) and (2.13).`` |
| PC-03a | CLAIMS_REGISTER.md:1350 | ``…is Lin–Zeng `arXiv:1703.04016v4` (2.13), with the zero term from (2.12), as in XP V1.`` → ``…is Lin–Zeng `arXiv:1703.04016v4` (2.13), with the zero term from (2.12) and $k_i^{\le0}=k_i^-$ because the energy form is nondegenerate on each finite-dimensional $E_{i\mu}$ (`research/track-b/B4k-krein-index/REPORT_STEP4.md:90`), as in XP V1.`` |
| PC-06 | CLAIMS_REGISTER.md:1353 | ``(Lin–Zeng §2.4 after Remark 2.10, Proposition 2.1, Remark 2.15)`` → ``(Lin–Zeng `arXiv:1703.04016v4` §2.4: Eq. (2.11), the paragraph after Remark 2.10, and Proposition 2.1)`` |
| PC-04c | POPULAR_SCIENCE_ARTICLE.md:81 | ``with one compactness step written only as a sketch [reg: B4K-24]`` → ``with one compactness step and one check on an operator's domain written only as sketches [reg: B4K-24]`` |

The full strings are in `applied_proposals.csv`. Lines 1350 and 1353 are rows of the r7 notes table, not 7-cell register rows, so none of their cells is frozen by R14–R32. They add no checked numeric token, so no value map was needed and `value_map_r12.json` was not created.

The premises of these locator corrections are C2 r3's, read against the v4 TeX source (`research/track-c/C2-reference-verification/r3-t1227-31ebee/PROPOSED_CORRECTIONS.md`, PC-02, PC-03, PC-06, and `RETRIEVAL_LOG.md` there). I did not re-retrieve arXiv:1703.04016v4 in this session (§10).

### 4.2 Deferred register proposals (PREREG P3; task assumption 4)

**[NO]** In a scratch copy with all nine proposals applied, the register checker additionally failed with:
- `B4K-28: unmapped numeric token '2.2'` (R1);
- `B4K-22/24/25/28: Claim/Kind/Scope/Source differ from the r4/r5/r6/r7 snapshot` (R14, R17, R19, R23);
- `R32: B4K-22/24/25/28 Claim/Kind/Scope/Source cells differ from the r10 baseline`.

Control (iv-a) reproduces this for PC-08 alone (`RESULT: FAIL (5 problems)`).

**[DER]** Premises:
- (1) R14/R17/R19/R23/R32 compare a hash of every register row's Claim/Kind/Scope/Source cells with the committed files `r4_rows_sha256.json`, `r5_…`, `r6_…`, `r7_rows_sha256.json` and `r10_status_baseline.json` (`check_register.py`, R14 block after the `check()` call; `check_r11`).
- (2) PC-01a, 04a, 05a and 08 change the Claim cells of B4K-22, 24, 28 and 25.
- (3) The task forbids editing existing checks and existing mapping/value-map files, and the snapshot files lie outside `scope_paths`.

Conclusion: these four proposals cannot be applied in this task without a checker failure, so they are deferred. The same freeze would block any future Claim-cell correction on any row present in those snapshots. Lifting it is an owner-level question (§7).

| ID | Target | Effect of deferral |
|---|---|---|
| PC-01a | B4K-22 Claim (line 673) | Version pin `arXiv:1703.04016v4` absent from the Claim cell. The r7 note at line 1350 does pin v4. |
| PC-04a | B4K-24 Claim (line 675) | The register discloses only the compactness sketch, not the (H1) domain-bookkeeping sketch (`REPORT_STEP4.md:166`). |
| PC-05a | B4K-28 Claim (line 679) | OQ-5 wording still says "whether Lin–Zeng's exponential trichotomy … applies". C2 r3 PC-05 argues that this is no longer the open part, conditional on B4K-24. |
| PC-08 | B4K-25 Claim (line 676) | **The literal defect found by C2 r3 persists.** "no purely imaginary eigenvalue with nonpositive Krein signature" omits "nonzero", while the report (TR:269), the article (line 81) and the record (`REPORT_STEP4.md:188`) all say "nonzero". The conjugation clause (C2 r3 PC-07 DERIVATION, premises $J$, $L$ real) is likewise not entered. |

## 5. Negative controls (`run_controls.py`; each on a fresh scratch copy of the final tree)

| Control | Mutation | Checker | Result [NO] |
|---|---|---|---|
| i-flag | `--drop-record t1226-dac83d` (as preregistered) | register | exit 0, `RESULT: PASS` → **NOT DISCRIMINATING** |
| i-map | r13 copy without `other_records['t1226-dac83d']` | register | exit 1, "not accounted" → discriminates |
| ii | r13 copy with an artifact mapping | register | exit 1 → discriminates |
| ii-b | r13 copy with an entry mapping | register | exit 1 → discriminates |
| iii | r13 copy redefining r12's `t1222-d40302` | register | exit 1 → discriminates |
| iii-b | r13 copy with a different status-rule hash | register | exit 1 → discriminates |
| iv-a | deferred PC-08 applied | register | exit 1 (R14 … R32) → discriminates |
| iv-b1 | PC-06 reverted | `check_applied.py` | exit 1 → discriminates |
| iv-b2 | PC-04c reverted | `check_applied.py` | exit 1 → discriminates |
| iv-b3 | one byte of the technical report altered | `check_applied.py` | exit 1 → discriminates |
| diagnostic | PC-06 reverted | register | exit 0, `RESULT: PASS` (observation) |

Summary line: **CONTROLS: 9 of 10 discriminate.** The exception is (i-flag).

- **[DER] Why (i-flag) cannot discriminate.** Premises (`check_register.py`):
  - `load_records(…, drop_task)` removes the task's record files;
  - `artifact_states` fails only for a task that has records and is not in the mapping;
  - no check requires an `other_records` key to have records.

  Dropping the records of an `other_records` task therefore leaves nothing unaccounted. The flag can bite only for artifact tasks. This is a property of the pre-existing checker, not of r13. The D1 r21 precedent implemented "drop one record" as (i-map) (`sim/lab/d1_r21_records-t1223-f3de27/run_controls.py:52`).
- **[NO] Diagnostic.** The register checker does **not** notice a revert of the r7-note correction PC-06, and by the same construction not of PC-02a/02b/03a either. Those edits are protected only by this task's `check_applied.py`, which is not part of any mandatory check.

## 6. Deferred technical-report proposals and the remaining wording divergence

**Deferred by task design.** Applying any of these would make `line_diff.py` (t1224-90a972) fail ("rebuilt pre-task text does not match the recorded SHA-256"), which is the subject of OD-016. Line numbers and current counts are generated by `divergence.py` (`proposals_applied_deferred.csv`).

| ID | TR line | Status now |
|---|---|---|
| PC-01b | 229 | old ×1 (no v4 pin) |
| PC-02c | 230 | old ×1 ("Lin & Zeng (2.12)–(2.13)") |
| PC-03b | 230 | old ×1 (no v4 pin; no $k_i^{\le0}=k_i^-$ nondegeneracy premise) |
| PC-04b | 268 | old ×1 (compactness sketch only) |
| PC-04d | 1059 | old ×1 (compactness sketch only) |
| PC-05b | 292 | old ×1 ("whether Lin–Zeng's exponential trichotomy … applies") |
| PC-05c | 1093 | old ×1 (same) |
| PC-07a | 269 | old ×1 (no $-i\mu$ conjugation remark) |

**Line-by-line divergence after this task** [NO, from the counts above]:

1. **Register r7 note line 1350 vs TR:230.**
   - The register now cites "(2.11)–(2.13)" and "(2.11) and (2.13)" (PC-02a/b) and states $k_i^{\le0}=k_i^-$ by nondegeneracy (PC-03a).
   - TR:230 still cites "Lin & Zeng (2.12)–(2.13)" and "`eq. (2.13)`, with the zero term from (2.12)", unpinned and without the premise.
   - This divergence is **new** in this task.
2. **Register r7 note line 1353 vs the report.** The register locator now reads "§2.4: Eq. (2.11), the paragraph after Remark 2.10, and Proposition 2.1" (PC-06). The report has no "Remark 2.15" string (grep count 0), so there is no report counterpart.
3. **Article line 81 vs register B4K-24 (line 675), TR:268 and TR:1059.**
   - The article now discloses two sketches: the compactness step and the operator-domain check (PC-04c).
   - The register cell it cites (`[reg: B4K-24]`) and the report still disclose only the compactness sketch (PC-04a/b/d deferred).
   - This divergence is **new**. The article is more cautious than its register source, and its added disclosure rests on `REPORT_STEP4.md:166` via C2 r3 PC-04.
4. **Register B4K-25 (line 676) vs TR:269, the article line 81 and `REPORT_STEP4.md:188`.**
   - The register lacks "nonzero". The others have it.
   - This divergence is **pre-existing and unresolved** (PC-08 deferred). Neither register nor report carries the conjugation remark (PC-07a and the PC-08 clause both deferred).
5. **Register B4K-22 (line 673) vs TR:229.** Both are unpinned (PC-01a/b deferred), so they are consistent with each other. Both differ from the v4 pin already present in the register note at line 1350. This is pre-existing.
6. **Register B4K-28 (line 679) vs TR:292 and TR:1093.** All three keep the old OQ-5 wording (PC-05a/b/c deferred), so they are consistent with each other but uncorrected. This is pre-existing.

## 7. Open questions [OQ]

- **OQ-r25-1.** The R14/R17/R19/R23/R32 row-snapshot checks freeze every Claim cell present in the r4–r10 snapshots. Should the lab create a successor check, with the same mechanism as the OD-016 question for `line_diff.py`, so that the deferred register Claim-cell corrections PC-01a, 04a, 05a and 08 can be applied in a correction-only task?
  - That would be an additive snapshot that records the r25-approved cells with old/new hashes, plus a value-map spec for PC-05a's "2.2".
  - It is an owner decision. This task does not act on it.
  - The PC-08 defect is literal ("no purely imaginary eigenvalue" includes $\lambda=0$, whose energy-form count is $k_0^{\le0}=1$ under (A4) according to C2 r3), which makes it the most pressing of the four.
- **OQ-r25-2.** Should the r7-note corrections (lines 1350, 1353) be protected by a register-checker rule? Today only `check_applied.py` detects their reversion (§5 diagnostic).
- **OQ-r25-3.** Article line 81 now discloses more than the register cell it cites (§6 item 3). Is that acceptable for the 12-28 package until PC-04a can be applied, or should PC-04c have been held back for symmetry? It was applied because the task lists it as an article proposal to apply. I record the asymmetry rather than resolve it.
- OD-008's Blocks line ("Promotion of the same-provider B4k and B6d entries cited by the drafts") names no entry IDs. None of the 24 records reviews B4k or B6d register entries per claim, so it does not make any of them OD-BLOCKED under P1. This is recorded and not acted on.

## 8. Mandatory checks (scratch copy of the final tree, `data/lab/scratch/r25/final`)

Toolchain: Apple clang version 21.0.0 (clang-2100.3.34.2) via `g++`; Python 3.14.8.

- `make verify`: SUMMARY: 30 passed, 0 failed (exit 0)
- `make replay-check`: REPLAY REGRESSION CHECKS: 82 passed, 0 failed; BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed; `--self-test-fail` exited with status 1 as required (exit 0; about 283 s)
- `make stage0-verify`: VERIFIED OK, both optimization levels; corruption control run (exit 0)

## 9. Commands (repository root unless stated; `S=$LAB_SCRATCH/r25`)

- C1 `python3 -I sim/lab/d1_register/check_register.py` at the base. Result: `RESULT: FAIL (24 problems)`.
- C2 `python3 -I sim/lab/d1_r25-t1227-9152cc/classify_records.py data/lab/d1_r25-t1227-9152cc/unaccounted_tasks_before.txt --write-mapping`
- C3 `python3 -I sim/lab/d1_r25-t1227-9152cc/tally_check.py`. Result: `TALLY: AGREE`.
- C4 `python3 -I sim/lab/d1_r25-t1227-9152cc/apply_corrections.py --root .`, after a `--dry-run`. The `applied_proposals.csv` table was regenerated by a `--dry-run --table` on a scratch root holding the pre-task files.
- C5 `python3 -I sim/lab/d1_register/check_register.py --brief` on the final tree. Result: `RESULT: PASS`.
- C6 loader mirror check: diff of the pre-task and final `check_register.py`. The added lines equal the r12 block with r12→r13 and D1 r21→D1 r25 (`mirror exact: True`).
- C7 `python3 -I sim/lab/d1_r21_records-t1223-f3de27/status_cells.py $S/before/CLAIMS_REGISTER.md publication/2026-12/CLAIMS_REGISTER.md data/lab/d1_r25-t1227-9152cc/status_cells_before_after.csv`. Result: 0 rows differ.
- C8 `python3 -I sim/lab/d1_r25-t1227-9152cc/check_applied.py --root .`. Result: `RESULT: PASS`.
- C9 `python3 -I sim/lab/d1_r25-t1227-9152cc/run_controls.py --scratch $LAB_SCRATCH/r25_controls --log data/lab/d1_r25-t1227-9152cc/controls.log`. Result: 9 of 10 (exit 1).
- C10 `python3 -I sim/lab/d3_article/check_article.py`, before and after. Result: PASS; 4992 → 4998.
- C11 `LAB_SCRATCH=… python3 -I sim/lab/d3_article/run_controls.py` in scratch copies of the base and final trees. Result: 51/52 both, C33 only.
- C12 `python3 -I sim/lab/d2_report/foundfix-t1224-90a972/line_diff.py --log $S/…`, before and after. Result: `LINE_DIFF: PASS`.
- C13 `python3 -I sim/lab/d1_r25-t1227-9152cc/divergence.py data/lab/d1_r25-t1227-9152cc/proposals_applied_deferred.csv`
- C14 `make verify`, `make replay-check`, `make stage0-verify` in `$S/final`.

## 10. Operational incident (disclosed)

Applying the restricted proposal set needed a script edit. I first made that edit through a shell one-liner, whose first command (`python3 -`) exited 0 without running, so the edit never happened. The unmodified script then applied **all nine** proposals to the workspace copies of the register and article. I restored both files at once from the pre-task copies in scratch and confirmed byte identity with the recorded pre-task SHA-256 (`ed82b8e3…7184`, `75f13d76…691b`) before continuing. This happened after the PREREG seal. The final state is pre-task plus exactly the five applied proposals, reproduced by hash (§4.1). The transient state was never run through any checker and is not part of the patch.

## 11. References

- Z. Lin and C. Zeng, "Instability, index theorem, and exponential trichotomy for linear Hamiltonian PDEs", arXiv:1703.04016 (v4). Cited only through C2 r3's verified retrieval (`research/track-c/C2-reference-verification/r3-t1227-31ebee/RETRIEVAL_LOG.md`). **Not retrieved in this session.** The proposals were applied as text, and no locator was re-checked here.

## 12. Model-assumptions register (neutrality standard §3)

This task introduces and assesses no physical or mathematical model. Every layer of the register (physical ontology, mathematical model, discretization, regulator, boundary conditions, numerical choices, X0–X5, geometric facets) is NOT APPLICABLE.
- Result type: provenance and citation-accuracy bookkeeping.
- Scope sentence (N3): "This result holds for the D1 claims register, its checker and the popular-article sentence at line 81 at this snapshot. It says nothing about any physics claim or the foundational hypothesis."
