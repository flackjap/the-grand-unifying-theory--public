# D2 r23 — correction-only closure of the 16 non-FAITHFUL findings of audit t1221-0513dd (technical report §§7.9–7.12)

- **Task:** D2 r23 (Track D), author: Claude (research-author role), 2026-12-21.
- **Nature:** a correction of report text toward its primary sources. No computation, no solver run, no register edit, no Kind, Status, Reviews or audit-verdict-label change.
- **Pre-registration:** `data/lab/d2_report/r23_s7/PREREG_R23.md`, sealed before the first edit in `PREREG_R23.sha256` (`adde5b596dc2e8e5e216c1b0c309c17a1c6445ef9542b8ebd9f175abe8cc910b`; seal timing self-attested).
- **Review status of the corrected text:** at most a same-provider (fresh Claude) review, pending OD-009. Cross-provider review was not available for this task.

## 1. Question, success and failure conditions (restated before any edit)

**Question.** After correcting §§7.9–7.12 of `publication/2026-12/TECHNICAL_REPORT.md`, does every one of the 16 units that the cross-provider text audit t1221-0513dd graded non-FAITHFUL match its cited primary sources, without strengthening any statement and without changing any register Kind or Status?

**Success:** each of the 16 findings has a disposition (ACCEPTED / MODIFIED / REJECTED) made after a primary-source re-check, with verbatim before/after text and a file:line locator. The two §7.12 overclaims are narrowed to B4K-08, B4K-11 and the D1 r12 note `r12/drafts`. Kind-mixing rows are split. Stale locators point at supporting lines. The new checker passes and rejects ≥ 8 negative controls. Lines outside §§7.9–7.12 are unchanged, and so are the register and the article. The three mandatory checks are run.

**Failure:** any edited statement is stronger than its source, a register cell changes, text outside §§7.9–7.12 changes, a finding is dropped or applied without a re-check, or a mandatory check is skipped or its failure omitted.

**Outcome:** the success conditions are met (evidence in §§3–6). The disposition tally is ACCEPTED 3, MODIFIED 13, REJECTED 0. The pre-existing stale section checkers still fail, and two of them now fail more often (§6.2). That rise was expected and is explained.

## 2. Pre- and post-edit state

| File | Pre-edit SHA-256 | Post-edit SHA-256 |
|---|---|---|
| `publication/2026-12/TECHNICAL_REPORT.md` | `652d2ec43d44e126090d3d8127a1f4341f7df90f4c43afb93676e6e4f68d2ef3` (1138 lines) | `a2fb8c294bfe155396f300a988b34d9bbd36ea7284098f807d52279f0201124a` (1143 lines) |
| `publication/2026-12/CLAIMS_REGISTER.md` | `c2b537924155aa61b3b669550b33a057d4096be4f8d568befe16f8ae0d88c1ab` | identical |
| `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md` | `e16d654b87a6990fbffe4775be5929512b41422ca10a8d928074afaa886a5172` | identical |

- **[NUMERICAL_OBSERVATION]** The pre-edit report hash equals the audit snapshot hash `652d2ec4…2ef3` (`VERIFICATION.md:8`). The task assumption that D2 r22 changed the report after the audit therefore does not hold for this workspace: the D2 r22 header line (report line 19) is already part of the audited snapshot. The audit's line numbers apply unchanged. Edits were still located by U-ID and line prefix, not by number (`apply_r23.py` requires each prefix to match exactly one line inside §§7.9–7.12). Command: `shasum -a 256 publication/2026-12/TECHNICAL_REPORT.md` before editing.
- **[DERIVATION]** No D2 r23 header line was added at the top of the report (PREREG §2). Premises: the task allows at most one such line, and the register cites report lines by number (for example `TECHNICAL_REPORT.md:32`, `:182`, `:351`, `:425` in `CLAIMS_REGISTER.md`). An inserted line would shift all of these by one, and the register may not be edited. The provenance note is one `*Editorial:*` line at the end of §7.12 instead. Lines 1–749 are byte-identical and keep their numbers. Everything from `<!-- D2-SECTION-7-END -->` to EOF is byte-identical but shifted by +5 lines: three split rows, plus the blank line and the editorial line.

## 3. Dispositions of the 16 findings

Locators are to the current files. Report lines ≤ 749 are the same before and after. Register lines are unchanged. "Pre" is the pre-edit report line, which equals the audit line. Verbatim before/after text is in §8.

| # | Pre line | U-ID | Audit verdict | Disposition | Primary-source re-check (file:line) and reason |
|---:|---:|---|---|---|---|
| 1 | 754 | U7-10 (§7.9) | NEEDS-QUALIFICATION | **MODIFIED** | `docs/research/OWNER_DECISIONS.md:111` says "B6b was rejected solely on the write-scope criterion, and its scientific content was not adjudicated". The daily report `docs/research/daily-reports/2026-12-02-lab-20261202-0859-5fff.md` carries a provisional banner (`:6`), gives the label r1 (`:10`), and names a second reason, an open major finding on undressed charges (`:18`, `:62`). The finding is upheld. The applied text attributes "solely" to OD-002 and names the daily report's second reason. It differs from the proposal in one respect: "not evidence for or against any claim" is scoped to the write-scope rejection only, and the review finding is marked "not adjudicated here". That finding is scientific, not operational, so the not-evidence premise of U7-8 does not cover it. |
| 2 | 761 | U7-13 (§7.10) | MISSING-PREMISE | **MODIFIED** | §3.20 (`TECHNICAL_REPORT.md:295`) is the B4k register and was omitted. Added as proposed. The re-check found more: §4.2 covers only B6c and B6d (`TECHNICAL_REPORT.md:368`), and no register in the report covers the §7.6 historical B6 entries. Their scope is "M-FLS plus its postulated linear tensor sector" (`CLAIMS_REGISTER.md:503`, B6-01). "apply unchanged to every negative result above" therefore still overstated the coverage. It is narrowed to "to the negative results above that they cover", and the §4.1 premise entries are named (`TECHNICAL_REPORT.md:348–351`, `:358–359`). |
| 3 | 762 | U7-14 (§7.10) | NEEDS-QUALIFICATION | **MODIFIED** | The scope list now names the deformations and extensions that register entries carry. Examples: C1A-12, scope "M-FLS with an added $\sigma$ mass term" (`CLAIMS_REGISTER.md:480`), and B6-01, scope "postulated linear tensor sector" (`:503`). The proposal's "or continuum formulation" is **not** adopted, because it would extend the N3 sentence to a formulation in which §7 states no negative result. D7c is a CONDITIONAL_CONSTRUCTION (`CLAIMS_REGISTER.md:571`), and B4K-15 is a finite-pencil derivation (`TECHNICAL_REPORT.md:703`). D7c is instead named as not a negative result, with its premises P1 and P2. The canonical N3 phrases ("classical two-field M-FLS model on flat space", "not generalized to other model classes", "neither for nor against the foundational Dynamic-Space Hypothesis") are kept. |
| 4 | 771 | U7-4 (§7.11) | MISSING-PREMISE | **ACCEPTED** | `research/track-b/B4s-linear-spectral/REPORT.md:229` (P1), `:230` (P2), `:247` ("if P1–P2 hold"); B4S-09 "Under premises P1–P2" (`CLAIMS_REGISTER.md:571`); §7.4 already states P1 (`TECHNICAL_REPORT.md:707`). The proposal is applied verbatim, with locator `:229–230`. |
| 5 | 772 | U7-5 (§7.11) | SOURCE-MISMATCH (locator) | **MODIFIED** (wording only) | `TECHNICAL_REPORT.md:228` is B4K-22. The consequence is at `:364` (`[unreg: U4-1]`, premises B6-01 … B6-06), and the §7.6 bullet citing U7-5 is at `:730`. The locator is the proposal's. The parenthetical names what `:364` carries. |
| 6 | 773 | U7-6 (§7.11) | SOURCE-MISMATCH (locator) | **ACCEPTED** | `:69` is blank. The X5 ladder row is at `TECHNICAL_REPORT.md:81`. |
| 7 | 774 | U7-7 (§7.11) | SOURCE-MISMATCH (locators) | **ACCEPTED** | The RETRACTED tags are at `TECHNICAL_REPORT.md:148–161` (B2-32 … B2-41, B4S-32 … B4S-35), `:362–363` (B6-17, B6-18), `:494` (C1A-27, C1A-26), `:506` (C1A-30), `:513` (C1A-28) and `:526` (C1A-25). C1A-29 and C1A-31 are RETRACTED (`CLAIMS_REGISTER.md:497`, `:499`) and absent from Sections 3–4. |
| 8 | 775 | U7-8 (§7.11) | NEEDS-QUALIFICATION (locator) | **MODIFIED** (wording only) | `docs/lab/OPERATIONS_ASSESSMENT_2026-12-08.md:76` is the "Failed or rejected" heading, and `:88` is "None of these is a negative scientific finding." The locator `:76–88` is as proposed, with a short description added. |
| 9 | 777 | U7-10 (§7.11) | SOURCE-MISMATCH (locator) | **MODIFIED** | `OWNER_DECISIONS.md:31` is OD-007 and OD-002 is at `:111`. The proposal's locators are applied, and the daily report's banner `:6` and its rejection line `:62` are added. The statement now says which parts (r1, second reason) come from the provisional daily report, consistent with #1. |
| 10 | 780 | U7-13 (§7.11) | SOURCE-MISMATCH (locator) | **MODIFIED** | `:41` is blank. The registers are at `TECHNICAL_REPORT.md:53`, `:295`, `:366` and `:535`, as proposed. The §4.1 premise locators `:348–351` and `:358–359` are added, consistent with #2. |
| 11 | 795 | U7-23 (§7.12) | SOURCE-MISMATCH (+ IGNORES-SUPERSEDING-NOTE, OVERCLAIM) | **MODIFIED** | The re-check confirms that the quoted §7.4 sentence no longer exists (`TECHNICAL_REPORT.md:700`). It also confirms that B4K-11 (`CLAIMS_REGISTER.md:615`) states a unique positive real eigenvalue of the exact companion matrix, with the `dgeev` magnitude outside the bracket (factor 1.978) and the FAIL still counted. It states no split-type attribution and nothing "certified, not open". The D1 r12 note `r12/drafts` (`CLAIMS_REGISTER.md:1408`) drops such attributions. The applied verdict text restates only B4K-07 (`:611`, no eigenvalue with `WI`=0, `WR`>0) and B4K-11, quoting §7.4 `:700` verbatim. It also says that no split-type attribution is made at this setting, and that the one attribution in §7.4, at (0.90,0.1,60), is conditional on the cluster-correspondence premise (row U7-47). The proposal's parenthetical "a certified positive-real count and magnitude discrepancy" is **not** adopted. The count discrepancy is an inference from two entries that neither Claim cell states, and `r12/drafts` labels the analogous B4K-32 count discrepancy a DERIVATION. Putting it in a NUMERICAL_OBSERVATION row would recreate the Kind-mixing of #16. Verdict label NEEDS-QUALIFICATION is unchanged. |
| 12 | 801 | U7-29 (§7.12) | KIND-MISMATCH | **MODIFIED** | C1A-12 and C1A-13 are DERIVATION (`CLAIMS_REGISTER.md:480–481`) and C1A-33 is NUMERICAL_OBSERVATION (`:501`). The row is split as proposed. U7-29 keeps its label and audits C1A-33, quoting §7.5 `:717`. New row U7-45 (**[DERIVATION]**) audits C1A-12 and C1A-13. The proposal's verdict ROBUST for the derivation row is **not** adopted. PREREG §4 rule 2 keeps verdict labels unchanged, so both rows carry the parent's NEEDS-QUALIFICATION, marked "not re-adjudicated". |
| 13 | 802 | U7-30 (§7.12) | KIND-MISMATCH | **MODIFIED** (wording only) | B6-03 is NUMERICAL_OBSERVATION (`CLAIMS_REGISTER.md:505`), while B6-01 and B6-02 are MODEL_ASSUMPTION (`:503–504`). The row is split as proposed. U7-30 keeps **[MODEL_ASSUMPTION]** for B6-01 and B6-02 and adds the r8 correction (equal $G$ by convention, coupling still not fixed by the scalar-sector equations; `:1341`). New row U7-46 (**[NUMERICAL_OBSERVATION]**) covers B6-03. Both keep the parent verdict ROBUST. "CONFIRMED-WITH-CORRECTION" is paraphrased as "r8 correction note", so that the text does not use an unnegated confirmation token (rubric G1 of the Section-7 checker). |
| 14 | 807 | U7-35 (§7.12) | SOURCE-MISMATCH (locator; + NEEDS-QUALIFICATION) | **MODIFIED** | `:64` is in §3.2. The ladder rows are X2 at `TECHNICAL_REPORT.md:76`, X4 at `:80` and X5 at `:81`. The §7.7 lines are `:734` (B4S-27), `:735` (B1-17, B2-26) and `:737` (U7-6). The proposal's range `:734–737` is not used because `:736` is the X0 bullet (B1-14). The tags of B1-17 and B2-26 are added (both OPEN_QUESTION; UNREVIEWED; `CLAIMS_REGISTER.md:423`, `:451`). The verdict text no longer calls X4 a pure absence of tests: it names the finite-matrix $l=1,2$ computations and D7c (§7.7 `:735`). The verdict label ROBUST is unchanged. |
| 15 | 808 | U7-36 (§7.12) | SOURCE-MISMATCH (+ IGNORES-SUPERSEDING-NOTE, OVERCLAIM) | **MODIFIED** | The re-check confirms that the quoted sentence is absent from §7.4 (`TECHNICAL_REPORT.md:698–699`). B4K-08 (`CLAIMS_REGISTER.md:612`) certifies a positive real eigenvalue of the exact floating companion matrix at the four N=399 settings and keeps the FAILs counted. It states no split-type attribution and nothing "not open". The applied text restates B4K-07 and B4K-08 only, quoting §7.4 `:699` verbatim, and cites the notes `r12/B4K-08` (`:1406`) and `r12/drafts` (`:1408`). Brackets are not reprinted, because `r12/B4K-08` supersedes two printed upper end points. The proposal's "a positive-real count discrepancy" is not adopted, for the same reason as #11. The verdict label is unchanged. |
| 16 | 809 | U7-37 (§7.12) | KIND-MISMATCH (Revision-1 regrade) | **MODIFIED** | B4K-32 is DERIVATION (`CLAIMS_REGISTER.md:648`), while B4K-10 and B4K-29 are NUMERICAL_OBSERVATION (`:614`, `:645`). `r12/drafts` labels the count discrepancy a DERIVATION (`:1408`), and S3C-4 (`:1365`) makes the split-type attribution conditional on cluster correspondence. The row is split as proposed. U7-37 keeps **[NUMERICAL_OBSERVATION]** for B4K-10 and B4K-29. The sentence "so the positive-real count discrepancy is certified" leaves that row. New row U7-47 (**[DERIVATION]**, B4K-32) quotes §7.4 `:702` for the count discrepancy and the conditional attribution, including the cluster-correspondence premise and `data/lab/b4k/xp_verify_step3c/verdicts.csv:5` (`B4K-32,MISSING-PREMISE`). Both rows keep the parent verdict NEEDS-QUALIFICATION. |

Tally under the PREREG categories: **ACCEPTED 3** (#4, #6, #7), **MODIFIED 13** (of which #5, #8 and #13 are wording-only modifications), **REJECTED 0**.

Every finding of the audit is upheld as a defect. No REJECTED disposition was found.

## 4. Requirements on the two §7.12 overclaims (task success criterion 3)

- **[DERIVATION]** After the edit, rows U7-23 and U7-36 attribute no `dgeev` split-type error to the particular pair and state nothing beyond the Claim cells of B4K-07, B4K-08 and B4K-11 and the note `r12/drafts`. Premises: the applied text (§8, F11 and F15) and the register cells cited in §3 #11 and #15. Mechanical support: rule C6 of `check_r23.py` finds none of the four overclaim phrases in §§7.9–7.12.
- **[DERIVATION]** The cluster-correspondence premise is named on every §§7.9–7.12 line that contains "split-type": U7-23, U7-36 and U7-47. Rule C7 (`check_r23.py`) checks this. The step-3c MISSING-PREMISE verdict is named in U7-47, which is the only row that carries the attribution. Rows U7-23 and U7-36 point to it.

## 5. Occurrences of the two overclaims elsewhere (listed, not edited; open item)

Search: `grep -nE 'split.type|certified, not open|not open|attribut|dgeev'` over `publication/2026-12/TECHNICAL_REPORT.md` outside §§7.9–7.12 and over `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md`, plus `grep -rlE` for the exact phrases over `publication`, `docs/lab` and `sim/lab/d2_report`.

- **[NUMERICAL_OBSERVATION]** The popular article contains no occurrence of either overclaim. It does not mention `dgeev` or a split type.
- **[NUMERICAL_OBSERVATION]** The report outside §§7.9–7.12 contains no occurrence. The split-type mentions at §3.16 (`:259`, `:260`), §3.23 U3K-A3 (`:333`) and §11.4 (`:1083`, pre-edit `:1078`) concern (0.90,0.1,60) and already name the cluster-correspondence premise. They are not repeats of the two overclaims.
- **[NUMERICAL_OBSERVATION]** The removed phrases survive in the stale checker value maps `sim/lab/d2_report/value_map_section7.json` and `value_map_section3_b4k.json`. They also survive in the historical task reports `docs/lab/D2_R7_REPORT.md`, `docs/lab/D2_R18_REPORT.md` and `docs/lab/D1_R10_REPORT.md`, which are records and are not edited. **Open item for a later task:** update the stale Section-7 checker and its value map, which are not editable here.

This search is pattern-based. A paraphrase that uses none of the patterns would not be found.

## 6. Checks

### 6.1 New checker and controls

| Command | Result |
|---|---|
| `python3 -I sim/lab/d2_report/r23_s7/check_r23.py` | `RESULT: PASS (rules C1-C9; §§7.9-7.12 of the technical report)`, exit 0 |
| same, `--report <pre-edit copy>` | `RESULT: FAIL (14 failures; rules C5-KIND-MIX,C6-OVERCLAIM,C8-UNITS,C9-LOCATOR)`: the checker detects the audit's defects in the pre-edit text |
| `python3 -I sim/lab/d2_report/r23_s7/run_controls.py "$LAB_SCRATCH/r23/controls"` | `CONTROLS: 17 negative controls, 17 rejected with the named diagnostic; positive control PASS`, `RESULT: PASS` |
| `python3 -I sim/lab/d2_report/r23_s7/apply_r23.py <pre-edit copy> <out>` then `cmp` | edited report reproduced byte-for-byte |

Logs: `data/lab/d2_report/r23_s7/check.log`, `data/lab/d2_report/r23_s7/controls.log`. The controls cover every rule C1–C9. Mutated copies are written to `$LAB_SCRATCH` only.

Limitation: C9 checks that each locator *named in a disposition* holds a fixed content token. For other report locators in §7.11/§7.12 it checks only that the target line is non-blank. A locator that points to a wrong but non-blank line outside the disposition list would pass C9.

### 6.2 Pre-existing stale section checkers (not edited)

Each `sim/lab/d2_report/check_section*.py` was run before and after the edit (`python3 -I <script>`, last line recorded).

| Checker | Before | After |
|---|---|---|
| check_section10.py | FAIL (3 failures) | unchanged |
| check_section11.py | FAIL (4 failures) | unchanged |
| check_section3.py | FAIL (4 failures; R2,S0) | unchanged |
| check_section3_b4k.py | FAIL (19 failing checks; N,S) | unchanged |
| check_section4_c1a.py | FAIL (3 failures; S0,U1) | unchanged |
| check_section4_force.py | FAIL (63 failures) | unchanged |
| check_section4_force_r6.py | FAIL (25 failures; INNER-A1,INNER-N1,INNER-V1,NT6,S0R6) | FAIL (40 failures; INNER-A1,INNER-A2,INNER-N1,INNER-U1,INNER-V1,NT6,S0R6) |
| check_section7.py | FAIL (14 failures; A1,N1,S0) | FAIL (21 failures; A1,A2,N1,S0,U1) |
| check_section8.py | FAIL (4 failures) | unchanged |

- **[NUMERICAL_OBSERVATION]** `check_section7.py` has 8 new failures and 1 resolved one. The resolved failure is `A1: U7-37: NEEDS-QUALIFICATION without 'Fixed:'`. The new failures are U1 ×3 (U7-45, U7-46, U7-47 "not cited by any statement unit"), A1 ×2 ("negative result C1A-12 / B6-03 has no audit row") and A2 ×3 (C1A-12, C1A-13, B6-03 "not in the audit table"). All eight come from one cause. The checker's frozen value map lists the audit-row IDs as U7-20 … U7-44 (`check_section7.py:187`, `:277`). It therefore treats the new split rows as unregistered-statement rows and ignores their tags, although U7-45 cites C1A-12 and C1A-13 and U7-46 cites B6-03. This is a value-map artefact. Recognising new audit-row IDs would need a checker or value-map update, which this task does not make. The pre-existing failures (S0, N1, A1 on U7-23/U7-36/U7-37/U7-42 fix phrases) remain. An earlier draft of this correction also tripped G1, G4 and G5. G4 and G5 require the canonical N3 phrases, and G1 flags an unnegated "CONFIRMED" token. All three point to real rubric phrases, and the final wording satisfies them.
- **[NUMERICAL_OBSERVATION]** `check_section4_force_r6.py` gains the same INNER-U1 ×3, INNER-A1 ×2 and INNER-A2 ×3 failures and loses the INNER-A1 'Fixed:' failure. It also gains NT6 ×8, its number-provenance rule applied to §7 text. The flagged numbers are "2026" (the dated daily-report name in U7-10), "3" and "4" (in U7-7, now flagged because the unit's cited-ID set changed), "599" (N=599 in U7-23, unchanged text) and "1", "2" (in "$l=1,2$" in U7-35, wording from §7.7 `:735`). None of these is a changed numerical claim.

### 6.3 Mandatory repository checks

Run in this workspace, which is a dirty working tree and not a git checkout (`git status` reports "not a git repository"). The task file asks for these results to be recorded by summary line. The runner repeats the checks at integration.

| Command | Summary line | Exit |
|---|---|---|
| `make verify` | `SUMMARY: 30 passed, 0 failed` | 0 |
| `make replay-check` | `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`; `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed`; `--self-test-fail exited with status 1 … as required` | 0 |
| `make stage0-verify` | stage0-verify: VERIFIED OK, both optimization levels; corruption negative control PASS at both levels | 0 |

Toolchain: Python 3.14.8. `g++ --version` failed under the sandbox (`xcrun: error: couldn't create cache file`), so the compiler version was not recorded. That failure is an operational one. The built binaries `sim/verify_regressions` and `sim/replay_f1_h1_i1_fixed_tqli` were deleted after the runs.

## 7. Model-assumptions register and N3 scope

### Model assumptions register — D2 r23 text correction (`docs/lab/D2_R23_REPORT.md`)
| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | None introduced or assessed | `NOT APPLICABLE` | this report |
| Mathematical model | None. The corrected units restate register entries; no derivation is added | `NOT APPLICABLE` | §3 |
| Discretization | None. Statement units are lines of the report, as in the report's labelling rule (`TECHNICAL_REPORT.md:38`) | `COMPUTATIONAL` (text unit) | `TECHNICAL_REPORT.md:38`, `:664` |
| Regulator / cutoff | Disposition categories and the no-strengthening rule, fixed in advance | `IMPOSED` (method) | `PREREG_R23.md` §§3–4 |
| Boundary conditions | Edits limited to §§7.9–7.12; register, article and other sections byte-identical | `IMPOSED` (task scope) | `.lab/TASK.json`; `check_r23.py` C1–C2 |
| Other numerical choices | SHA-256 via `shasum -a 256` and `hashlib` | `COMPUTATIONAL` | `check.log` |
| Excitation ladder X0–X5 | X0–X5: N/A (no excitation modelled) | `NOT APPLICABLE` | — |
| Geometric facets | all N/A | `NOT APPLICABLE` | — |
| Result type | text-faithfulness correction | — | — |
| Scope sentence (N3) | "This correction holds only for the 16 audited units of `TECHNICAL_REPORT.md` §§7.9–7.12 (pre-edit SHA-256 `652d2ec4…2ef3`), checked against the register (`c2b53792…c1ab`) and the cited primary files. It states text faithfulness only. It bears neither for nor against the foundational Dynamic-Space Hypothesis, promotes no register entry and resolves no open owner decision." | `IMPOSED` | `PREREG_R23.md` §7 |

- **[MODEL_ASSUMPTION]** The audit's verdicts were treated as review findings to be re-checked, not as conclusions to copy (task assumption). Every disposition cites the primary line that was re-read.
- **[OPEN_QUESTION]** The corrected §§7.9–7.12 text has at most a same-provider (fresh Claude) review. Whether a cross-provider read is required before release is the open owner decision OD-009, which this task does not resolve.

## 8. Verbatim before/after text

Generated by `python3 -I sim/lab/d2_report/r23_s7/apply_r23.py <pre-edit copy> <out> <before_after.md>`. The finding keys (F01–F16) follow the audit's §2 numbering. N00 is the provenance note, which answers no finding.

### F01 L754 U7-10 (§7.9) (pre-edit line 754)

Before:

```text
- **[DERIVATION]** The B6b r1 task was rejected solely on the write-scope criterion (a file written outside its scope paths), and its scientific content was not adjudicated; this is not evidence for or against any claim. [unreg: U7-10]
```

After:

```text
- **[DERIVATION]** The B6b task (B6b r1 in the 2026-12-02 daily report) is recorded in `OD-002` as rejected solely on the write-scope criterion (a file written outside its scope paths), with its scientific content not adjudicated; the provisional, auto-generated 2026-12-02 daily report also names an open major review finding on undressed charges as a second reason. The write-scope rejection is an operational event and is not evidence for or against any claim; the review finding is not adjudicated here. [unreg: U7-10]
```

### F02 L761 U7-13 (§7.10) (pre-edit line 761)

Before:

```text
- **[MODEL_ASSUMPTION]** Model-assumptions registers: this section introduces no model; the registers of §3.2 (radial M-FLS soliton), §4.2 (axisymmetric two-body scalar-force configuration) and §4.17 (C1a virial identity) apply unchanged to every negative result above. [unreg: U7-13]
```

After:

```text
- **[MODEL_ASSUMPTION]** Model-assumptions registers: this section introduces no model; the registers of §3.2 (radial M-FLS soliton: B1, B2, B4s), §3.20 (B4k finite-matrix Hamiltonian–Krein index and conditional continuum count), §4.2 (axisymmetric two-body scalar-force configuration: B6c, B6d) and §4.17 (C1a virial identity) apply unchanged to the negative results above that they cover. The §7.6 entries on the historical B6 reports (M-FLS plus its postulated linear tensor sector) are covered by none of these four registers; their imposed, inherited and inserted premises are listed in §4.1 (B6-01 … B6-04, B6-07). [unreg: U7-13]
```

### F03 L762 U7-14 (§7.10) (pre-edit line 762)

Before:

```text
- **[MODEL_ASSUMPTION]** N3 scope: every negative result in this section holds only for the classical two-field M-FLS model on flat space, in the radial, finite-matrix or axisymmetric discretization, solver, boundary condition and tolerance named in its register entry; it is not generalized to other model classes, and it bears neither for nor against the foundational Dynamic-Space Hypothesis. [unreg: U7-14]
```

After:

```text
- **[MODEL_ASSUMPTION]** N3 scope: every negative result in this section holds only for the classical two-field M-FLS model on flat space or, where its register entry says so, a deformation or extension of it named there (the bare-mass and massive-$\sigma$ deformations of §7.5, or the postulated linear tensor sector of the historical code examined in §7.6), and only in the radial, finite-matrix or axisymmetric discretization (for a derivation, under the premises), solver, boundary condition and tolerance named in that entry; the conditional continuum statement D7c of §7.4 is not a negative result and keeps its premises P1 and P2. It is not generalized to other model classes, and it bears neither for nor against the foundational Dynamic-Space Hypothesis. [unreg: U7-14]
```

### F04 L771 U7-4 (§7.11) (pre-edit line 771)

Before:

```text
| U7-4 | **[CONDITIONAL_CONSTRUCTION]** B4k covers $l=0$ only; $l\ge3$ and unsampled $\omega$ are untested; D7c is a conditional continuum statement under the function-space premise P2. | `research/track-b/B4s-linear-spectral/REPORT.md:230`, `:247`, `:250`; `publication/2026-12/CLAIMS_REGISTER.md` rows B4K-12, B4S-09 | not yet eligible for the article |
```

After:

```text
| U7-4 | **[CONDITIONAL_CONSTRUCTION]** B4k covers $l=0$ only; $l\ge3$ and unsampled $\omega$ are untested; D7c is a conditional continuum statement under the background premise P1 and the unverified function-space premise P2. | `research/track-b/B4s-linear-spectral/REPORT.md:229–230`, `:247`, `:250`; `publication/2026-12/CLAIMS_REGISTER.md` rows B4K-12, B4S-09 | not yet eligible for the article |
```

### F05 L772 U7-5 (§7.11) (pre-edit line 772)

Before:

```text
| U7-5 | **[DERIVATION]** Consequence of the imposed-premise entries for tensor-sector results. | `publication/2026-12/TECHNICAL_REPORT.md:228` | not yet eligible for the article |
```

After:

```text
| U7-5 | **[DERIVATION]** Consequence of the imposed-premise entries for tensor-sector results. | `publication/2026-12/TECHNICAL_REPORT.md:364` (§4.1, the consequence U4-1 with premises B6-01 … B6-06; the §7.6 bullet restating it is at `:730`) | not yet eligible for the article |
```

### F06 L773 U7-6 (§7.11) (pre-edit line 773)

Before:

```text
| U7-6 | **[OPEN_QUESTION]** X5 untested (ladder row of §3.3). | `publication/2026-12/TECHNICAL_REPORT.md:69` | not yet eligible for the article |
```

After:

```text
| U7-6 | **[OPEN_QUESTION]** X5 untested (ladder row of §3.3). | `publication/2026-12/TECHNICAL_REPORT.md:81` | not yet eligible for the article |
```

### F07 L774 U7-7 (§7.11) (pre-edit line 774)

Before:

```text
| U7-7 | **[DERIVATION]** Location of the retracted entries in §3.7, §4.1, §4.10, §4.12, §4.13 and §4.15; C1A-29 and C1A-31 not listed in Sections 3 or 4. | `publication/2026-12/TECHNICAL_REPORT.md:134`, `:226`, `:352`, `:364`, `:371`, `:384`; `publication/2026-12/CLAIMS_REGISTER.md` rows C1A-25 … C1A-31 | not yet eligible for the article |
```

After:

```text
| U7-7 | **[DERIVATION]** Location of the retracted entries in §3.7, §4.1, §4.10, §4.12, §4.13 and §4.15; C1A-29 and C1A-31 not listed in Sections 3 or 4. | `publication/2026-12/TECHNICAL_REPORT.md:148–161`, `:362–363`, `:494`, `:506`, `:513`, `:526`; `publication/2026-12/CLAIMS_REGISTER.md` rows C1A-25 … C1A-31 | not yet eligible for the article |
```

### F08 L775 U7-8 (§7.11) (pre-edit line 775)

Before:

```text
| U7-8 | **[DERIVATION]** Operational failures carry no scientific information. | `docs/lab/OPERATIONS_ASSESSMENT_2026-12-08.md:76` | not yet eligible for the article |
```

After:

```text
| U7-8 | **[DERIVATION]** Operational failures carry no scientific information. | `docs/lab/OPERATIONS_ASSESSMENT_2026-12-08.md:76–88` (the table of failed or rejected tasks, and its conclusion at `:88`) | not yet eligible for the article |
```

### F09 L777 U7-10 (§7.11) (pre-edit line 777)

Before:

```text
| U7-10 | **[DERIVATION]** B6b r1 scope rejection. | `docs/research/OWNER_DECISIONS.md:31` | not yet eligible for the article |
```

After:

```text
| U7-10 | **[DERIVATION]** B6b write-scope rejection as recorded in `OD-002`; the run label r1 and the second reason (an open major review finding) are taken from the provisional 2026-12-02 daily report. | `docs/research/OWNER_DECISIONS.md:111`; `docs/research/daily-reports/2026-12-02-lab-20261202-0859-5fff.md:6` (provisional banner), `:10`, `:18`, `:62` | not yet eligible for the article |
```

### F10 L780 U7-13 (§7.11) (pre-edit line 780)

Before:

```text
| U7-13 | **[MODEL_ASSUMPTION]** Applicable model-assumptions registers. | `publication/2026-12/TECHNICAL_REPORT.md:41` | not yet eligible for the article |
```

After:

```text
| U7-13 | **[MODEL_ASSUMPTION]** Applicable model-assumptions registers (§3.2, §3.20, §4.2, §4.17), and the §4.1 premise entries for the historical B6 results of §7.6. | `publication/2026-12/TECHNICAL_REPORT.md:53`, `:295`, `:366`, `:535`; `:348–351`, `:358–359` (§4.1) | not yet eligible for the article |
```

### F11 L795 U7-23 (§7.12) (pre-edit line 795)

Before:

```text
| U7-23 | **[NUMERICAL_OBSERVATION]** Floating-pair rule (a) FAIL at (0.474,0.1,60), N=599 [reg: B4K-07; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] [reg: B4K-11; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] | `publication/2026-12/CLAIMS_REGISTER.md` rows B4K-07, B4K-11 | NEEDS-QUALIFICATION. Fixed: §7.4 says "at (0.474,0.1,60) the FAIL is attributed to the `dgeev` split type, not to the exact pair"; the exact bracket excludes the `dgeev` magnitude and shows a positive real eigenvalue of the exact pair, so the dependence on `dgeev` is certified, not open; the FAIL stays counted by pre-registration | not yet eligible for the article |
```

After:

```text
| U7-23 | **[NUMERICAL_OBSERVATION]** Floating-pair rule (a) FAIL at (0.474,0.1,60), N=599 [reg: B4K-07; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] [reg: B4K-11; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] | `publication/2026-12/CLAIMS_REGISTER.md` rows B4K-07, B4K-11; D1 r12 note r12/drafts | NEEDS-QUALIFICATION. Fixed: (D2 r18; this row corrected in D2 r23) §7.4 states only what B4K-07 and B4K-11 state, that `dgeev` returns no eigenvalue with `WI`=0, `WR`>0 at this setting and that "the exact companion matrix of the exported pair has a unique positive real eigenvalue there; the bracket excludes the `dgeev` magnitude 1.223930e-7 (factor 1.978). The rule (a) FAIL stays counted as a FAIL by pre-registration." No `dgeev` split-type attribution of a particular pair is made at this setting (none is in the Claim cell of B4K-11; D1 r12 note r12/drafts), and no dependence on `dgeev` is called certified; the one split-type attribution in §7.4, at (0.90,0.1,60), is conditional on the cluster-correspondence premise (row U7-47) | not yet eligible for the article |
```

### F12 L801 U7-29 (§7.12) (pre-edit line 801)

Before:

```text
| U7-29 | **[NUMERICAL_OBSERVATION]** Identity deformed under bare mass and massive $\sigma$ [reg: C1A-12; DERIVATION; UNREVIEWED] [reg: C1A-13; DERIVATION; REVIEWED-CROSS-PROVIDER] [reg: C1A-33; NUMERICAL_OBSERVATION; UNREVIEWED] | `publication/2026-12/CLAIMS_REGISTER.md` rows C1A-12, C1A-13, C1A-33 | NEEDS-QUALIFICATION. Fixed: §7.5 says the control "was run at one frequency with a pure-Yukawa outer boundary condition"; the derivation C1A-12 is not so restricted | not yet eligible for the article |
```

After:

```text
| U7-29 | **[NUMERICAL_OBSERVATION]** Massive-$\sigma$ numerical control of the deformed identity [reg: C1A-33; NUMERICAL_OBSERVATION; UNREVIEWED] | `publication/2026-12/CLAIMS_REGISTER.md` row C1A-33 | NEEDS-QUALIFICATION. Fixed: §7.5 says the control "was run at one frequency with a pure-Yukawa outer boundary condition" (split in D2 r23: the deformation derivations are audited in row U7-45) | not yet eligible for the article |
| U7-45 | **[DERIVATION]** Identity deformed under bare mass and massive $\sigma$ [reg: C1A-12; DERIVATION; UNREVIEWED] [reg: C1A-13; DERIVATION; REVIEWED-CROSS-PROVIDER] | `publication/2026-12/CLAIMS_REGISTER.md` rows C1A-12, C1A-13 | NEEDS-QUALIFICATION (verdict of the D2 r5 parent row U7-29, kept on both split rows and not re-adjudicated; split out of U7-29 in D2 r23). Fixed: the one-frequency, pure-Yukawa restriction of §7.5 belongs to the numerical control (row U7-29); the derivation C1A-12 is not so restricted (register scope: M-FLS with an added $\sigma$ mass term) | not yet eligible for the article |
```

### F13 L802 U7-30 (§7.12) (pre-edit line 802)

Before:

```text
| U7-30 | **[MODEL_ASSUMPTION]** Tensor sector and coupling imposed, metric results prescribed, not derived [reg: B6-01; MODEL_ASSUMPTION; UNREVIEWED] [reg: B6-02; MODEL_ASSUMPTION; REVIEWED-SAME-PROVIDER] [reg: B6-03; NUMERICAL_OBSERVATION; REVIEWED-SAME-PROVIDER] | `publication/2026-12/CLAIMS_REGISTER.md` rows B6-01, B6-02, B6-03 | ROBUST. A code and text audit of the historical reports; no tolerance or solver input | not yet eligible for the article |
```

After:

```text
| U7-30 | **[MODEL_ASSUMPTION]** Tensor sector and coupling imposed, not derived [reg: B6-01; MODEL_ASSUMPTION; UNREVIEWED] [reg: B6-02; MODEL_ASSUMPTION; REVIEWED-SAME-PROVIDER] | `publication/2026-12/CLAIMS_REGISTER.md` rows B6-01, B6-02 and the r8 note of B6-02 | ROBUST. A code and text audit of the historical reports; no tolerance or solver input. Per the r8 correction note of B6-02, the tensor and scalar sectors are given equal $G$ values by convention, and the coupling is still not fixed by the scalar-sector field equations (split in D2 r23: the prescribed-metric results are audited in row U7-46) | not yet eligible for the article |
| U7-46 | **[NUMERICAL_OBSERVATION]** The historical light-bending, Shapiro-delay and perihelion numbers come from prescribed metrics, not from the model's fields [reg: B6-03; NUMERICAL_OBSERVATION; REVIEWED-SAME-PROVIDER] | `publication/2026-12/CLAIMS_REGISTER.md` row B6-03 | ROBUST (verdict of the D2 r5 parent row U7-30, kept on both split rows and not re-adjudicated; split out of U7-30 in D2 r23). A code and text audit of the historical reports; no tolerance or solver input | not yet eligible for the article |
```

### F14 L807 U7-35 (§7.12) (pre-edit line 807)

Before:

```text
| U7-35 | **[OPEN_QUESTION]** Ladder levels X2, X4, X5 not established [reg: B4S-27; OPEN_QUESTION; UNREVIEWED] | `publication/2026-12/TECHNICAL_REPORT.md:64` | ROBUST. An absence of tests, recorded as NOT ESTABLISHED, not as a failure of the level | not yet eligible for the article |
```

After:

```text
| U7-35 | **[OPEN_QUESTION]** Ladder levels X2, X4, X5 not established [reg: B4S-27; OPEN_QUESTION; UNREVIEWED] [reg: B1-17; OPEN_QUESTION; UNREVIEWED] [reg: B2-26; OPEN_QUESTION; UNREVIEWED] | `publication/2026-12/TECHNICAL_REPORT.md:76`, `:80`, `:81` (§3.3); §7.7 (`:734`, `:735`, `:737`, the last citing U7-6) | ROBUST. X2 and X5 are absences of tests, and for X4 there are only the finite-matrix $l=1,2$ spectral computations at four $\omega$ and the conditional continuum statement D7c (§7.7); each level is recorded as NOT ESTABLISHED, not as a failure of the level | not yet eligible for the article |
```

### F15 L808 U7-36 (§7.12) (pre-edit line 808)

Before:

```text
| U7-36 | **[NUMERICAL_OBSERVATION]** Floating-pair rule (a) FAILs at the three N=399 settings (0.474,40), (0.30,40), (0.90,40) [reg: B4K-07; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] [reg: B4K-08; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] | `publication/2026-12/CLAIMS_REGISTER.md` rows B4K-07, B4K-08 | NEEDS-QUALIFICATION. Fixed: §7.4 says "the three N=399 FAILs are attributed to the `dgeev` split type, not to the exact pair"; the post-hoc exact brackets certify the dependence on `dgeev`, so it is not open | not yet eligible for the article |
```

After:

```text
| U7-36 | **[NUMERICAL_OBSERVATION]** Floating-pair rule (a) FAILs at the three N=399 settings (0.474,40), (0.30,40), (0.90,40) [reg: B4K-07; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] [reg: B4K-08; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] | `publication/2026-12/CLAIMS_REGISTER.md` rows B4K-07, B4K-08; D1 r12 notes r12/B4K-08 and r12/drafts | NEEDS-QUALIFICATION. Fixed: (D2 r18; this row corrected in D2 r23) §7.4 states only what B4K-07 and B4K-08 state, that `dgeev` returns no eigenvalue with `WI`=0, `WR`>0 at these settings and that, "Post hoc and non-binding, exact sign changes of $\det Q$ certify a positive real eigenvalue of the exact floating companion matrix at the four N=399 settings; the rule (a) FAILs remain counted." No `dgeev` split-type attribution of a particular pair is made at these settings (none is in the Claim cell of B4K-08; D1 r12 note r12/drafts), and no dependence on `dgeev` is called certified; the one split-type attribution in §7.4, at (0.90,0.1,60), is conditional on the cluster-correspondence premise (row U7-47) | not yet eligible for the article |
```

### F16 L809 U7-37 (§7.12) (pre-edit line 809)

Before:

```text
| U7-37 | **[NUMERICAL_OBSERVATION]** Floating-pair rule (a) FAIL at (0.90,0.1,60) [reg: B4K-10; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] [reg: B4K-29; NUMERICAL_OBSERVATION; REVIEWED-SAME-PROVIDER] [reg: B4K-32; DERIVATION; REVIEWED-SAME-PROVIDER] | `publication/2026-12/CLAIMS_REGISTER.md` rows B4K-10, B4K-19, B4K-29, B4K-32 | NEEDS-QUALIFICATION (D2 r7; the D2 r5 verdict POSSIBLE-ARTEFACT rested on the then missing exact bracket). Fixed (D2 r7; corrected in D1 r10): the step-3c exact bracket certifies a unique positive real eigenvalue of the exact companion matrix there and `dgeev` reports none, so the positive-real count discrepancy is certified; §7.4 now says that attributing it to a `dgeev` split-type error of the particular pair is conditional on the cluster-correspondence premise (step-3c verification MISSING-PREMISE, `data/lab/b4k/xp_verify_step3c/verdicts.csv:5`); the FAIL stays counted (5 FAIL, 3 PASS on the 8 $h=0.1$ settings), and the open question keeps its status [reg: B4K-19; OPEN_QUESTION; UNREVIEWED] | not yet eligible for the article |
```

After:

```text
| U7-37 | **[NUMERICAL_OBSERVATION]** Floating-pair rule (a) FAIL at (0.90,0.1,60), and the step-3c exact bracket there [reg: B4K-10; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] [reg: B4K-29; NUMERICAL_OBSERVATION; REVIEWED-SAME-PROVIDER] | `publication/2026-12/CLAIMS_REGISTER.md` rows B4K-10, B4K-19, B4K-29 | NEEDS-QUALIFICATION (D2 r7; the D2 r5 verdict POSSIBLE-ARTEFACT rested on the then missing exact bracket). Fixed: (D2 r7; corrected in D1 r10; split in D2 r23, the count discrepancy and its conditional attribution are audited in row U7-47) §7.4 says that `dgeev` returns a conjugate pair there (B4K-10) and that the step-3c exact bracket certifies a unique positive real eigenvalue of the exact companion matrix of that exported pair (B4K-29); the FAIL stays counted (5 FAIL, 3 PASS on the 8 $h=0.1$ settings), and the open question keeps its status [reg: B4K-19; OPEN_QUESTION; UNREVIEWED] | not yet eligible for the article |
| U7-47 | **[DERIVATION]** Positive-real count discrepancy between `dgeev` and the exact pair at (0.90,0.1,60), premises those of the step-3c correction S3C-4 [reg: B4K-32; DERIVATION; REVIEWED-SAME-PROVIDER] | `publication/2026-12/CLAIMS_REGISTER.md` rows B4K-10, B4K-29, B4K-32; D1 r10 notes S3C-4, S3C-8; `data/lab/b4k/xp_verify_step3c/verdicts.csv:5` | NEEDS-QUALIFICATION (verdict of the D2 r7 parent row U7-37, kept on both split rows and not re-adjudicated; split out of U7-37 in D2 r23). Fixed: (D1 r10) §7.4 says that this FAIL "reflects a proved positive-real count discrepancy between `dgeev` and the exact pair" and that attributing it to a `dgeev` split-type error of the particular near-zero pair "is conditional on the cluster-correspondence premise, which is not shown (step-3c verification MISSING-PREMISE, `data/lab/b4k/xp_verify_step3c/verdicts.csv:5`)"; the count mismatch carries the same-provider review status of B4K-32 only, and the FAIL stays counted | not yet eligible for the article |
```

### N00 D2 r23 editorial note (end of §7.12) (pre-edit line 816)

Before:

```text
| U7-44 | **[NUMERICAL_OBSERVATION]** Global slope test fails on the coarse 77-gap pool [reg: B2-20; NUMERICAL_OBSERVATION; UNREVIEWED] | `publication/2026-12/CLAIMS_REGISTER.md` rows B2-19, B2-20 | POSSIBLE-ARTEFACT. Dependence: the resolution of the coarse branch pool (the refined pool supports only the conditional construction B2-19, whose premises are not established); open question [reg: B2-29; OPEN_QUESTION; UNREVIEWED] | not yet eligible for the article |
```

After:

```text
| U7-44 | **[NUMERICAL_OBSERVATION]** Global slope test fails on the coarse 77-gap pool [reg: B2-20; NUMERICAL_OBSERVATION; UNREVIEWED] | `publication/2026-12/CLAIMS_REGISTER.md` rows B2-19, B2-20 | POSSIBLE-ARTEFACT. Dependence: the resolution of the coarse branch pool (the refined pool supports only the conditional construction B2-19, whose premises are not established); open question [reg: B2-29; OPEN_QUESTION; UNREVIEWED] | not yet eligible for the article |

*Editorial:* D2 r23 (lab task D2 r23, 2026-12-21; author: Claude, research-author role), correction only: no register Kind, Status or Reviews cell and no audit verdict label is changed. After an independent primary-source re-check of the 16 non-FAITHFUL findings of the cross-provider text audit t1221-0513dd (a text audit of report sections, not a review of register entries), the §7.9 B6b bullet, both §7.10 bullets, the §7.11 rows U7-4, U7-5, U7-6, U7-7, U7-8, U7-10 and U7-13, and the §7.12 rows U7-23, U7-29, U7-30, U7-35, U7-36 and U7-37 are corrected; rows U7-45, U7-46 and U7-47 are split off from U7-29, U7-30 and U7-37 so that each row carries one classification label. These corrections have at most a same-provider (fresh Claude) review, pending OD-009. Dispositions and before/after text: `docs/lab/D2_R23_REPORT.md`.
```
