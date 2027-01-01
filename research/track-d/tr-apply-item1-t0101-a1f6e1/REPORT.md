# REPORT: item-1 technical-report corrections, Part A applied, Part B prepared only (task t0101-a1f6e1, revision 2)

*Author:* Claude (research-author role), 2027-01-01. A cross-provider review is required. **Applied:** Part A, the 20 units, only. **Not applied:** Part B, which covers composed lines 1107 and 1117 and the r33 line-20 header note. It is kept as a prepared proposal (§5) because its clause trace is not a primary-record trace. Revision 2 answers the second review's findings F1–F5 (§0a). Revision 1 answered the first review's findings (§0b).

**Scope (N3).** This is editorial and provenance work on one draft, `publication/2026-12/TECHNICAL_REPORT.md`. It is checked against committed records of finite-grid **algebraic plus floating-point evaluation error** certificates for the B6d discrete $\sigma$ system. Nothing here bears on discretisation, box, continuum or joint-limit error, on any physical model class, or on the foundational hypothesis.

**Rules (sealed before the runs they govern).**
- `PREREG.md`: `d09c83b2900243cad504226b08b08a4d6df611f0c43f11328738f58c7a97ae61`, sealed 2027-01-01T08:15:37Z, before any edit or run.
- `PREREG_ADDENDUM_1.md` (Part B composition rule, revision 0): `2ad8c9025344f5a1622249925b69361715562fa37c13ed060eb7d46381a11b03`, sealed 08:24:21Z. It is non-blind (D4).
- `PREREG_ADDENDUM_2.md` (revision 1: Part B fallback, runner stop conditions, localization, wording): `7d56ef0e7dceda84e0e1b4fc4c8e1cd5ff80f42727bddf86fccd227c65d62aa8`, sealed 08:44:30Z. That was before any revision-1 edit or run.
- `PREREG_ADDENDUM_3.md` (revision 2: checker-specific POST signatures, pinned register baseline, C06/C10/C14 localization, new controls, write order, evidence wording): `c94a86679f53699ebbf3c1b569ddd9888bd0ff39ec65563622bf28c736e77f4b`, sealed 09:05:22Z. That was before any revision-2 run. The only earlier revision-2 actions were reading files and editing scripts.

**Reproduce.** From the repository root, run `sh sim/lab/tr_apply_item1-t0101-a1f6e1/run_all.sh`. Add `--write-report` to write the report. The script needs `python3` ≥ 3.10; pass `PYTHON3=…` to choose one. A full run, including all runner controls, takes about 35 s on the author's machine. Every NUMERICAL_OBSERVATION below comes from this command unless another command is named.

**Write order (stated exactly, F4).** During a run, `run_all.sh` writes this task's data artifacts under `data/lab/tr_apply_item1-t0101-a1f6e1/` as it goes: `approved.json`, `clause_trace.csv`, `composed_units.csv`, `controls.log`, `checker_prepost.csv`, `register_check_prepost.txt` and `runner_controls.log`. The report itself is written in step 8, and only when `--write-report` is given. Before that, every check of steps 1–6 must have passed, and so must every runner control of step 7. Finally `successor_check.log` and `pre_post_sha256.txt` are written from the on-disk report.

## 0a. Response to the second review (revision 2; PREREG_ADDENDUM_3)
| Finding | Disposition |
|---|---|
| **F1** (major): the runner accepted an unrelated POST failure, such as C05 exiting 127 with `command not found` | **Fixed.** `summarize_checkers.py` now has a per-checker table `SIG`. A row is OK only if five conditions hold: (a) the PRE and POST exits are exactly as expected (C-series 0/1, G-series and R1 1/1); (b) every required failure signature occurs in the POST output or the captured child log, so a missing diagnostic fails; (c) every `…Error:`/`…Exception:` line names an exception allowed for that checker and side; (d) no forbidden execution-error text appears (`command not found`, `No such file or directory`, `Permission denied`, `ModuleNotFoundError`, `ImportError`, `SyntaxError`, `Killed`, `Segmentation fault`); (e) for R1, the FAIL lines equal the pinned baseline. New runner controls R7–R14 (§7) include the reviewer's exact counterexample (R7), and all of them are rejected. |
| **F2** (major): the register baseline was compared by count only | **Fixed.** The five expected FAIL lines are pinned verbatim by task identifier (t1231-5a12d9, -8241d4, -97a785, -ac7673, -d878d3). Both `run_all.sh` step 6 and `summarize_checkers.py` row R1 require the PRE and the POST FAIL lines each to equal this list exactly. Control R11 replaces one identifier on both sides while keeping the count, and it is rejected. |
| **F3** (minor): C06, C10 and C14 were under-localized | **Fixed.** Three captures were added to the `child_log_localization_post` column, and each is required as a signature. C06 gets all 19 FAIL rows of its `s11_checks.csv`. C10 gets its per-ID DIFF lines. C14 gets its traceback frames plus a persistence probe for unit TR-03 (`loc_c14.py`). The values are in §6. The original checkers were not changed. |
| **F4** (minor): descriptions exceeded the evidence | **Fixed.** Control N14 (only line 1117 of the prepared composition) was added, and it is rejected. The input-hash claim (§3) is now limited to files that have both measurements. The write order is stated exactly (above). The runner controls now run **before** the report write. The Python < 3.10 control R5 runs `run_all.sh` in an isolated `LAB_SCRATCH` with runner controls disabled. |
| **F5** (minor): the revision-0 review cannot be retrieved | **Accepted.** The revision-0 review is not in this snapshot. Its findings are known only as summarized in PREREG_ADDENDUM_2 and §0b, so it is marked as **inherited, unverified evidence** (`verified: false` in the result). The revision-1 review (`.lab/REVIEW.json`, verdict `revise`, findings F1–F5) is present in this workspace and was read in this session. The Part B fallback does not depend on the revision-0 review: it follows from the task's all-or-nothing rule and from the content of `compose_trace.py` (§5), which any reviewer can inspect. |

## 0b. Response to the first review (revision 1)
| Finding | Disposition |
|---|---|
| **F1** (major): Part B applied without a primary-record trace | **Accepted; fallback taken.** Lines 20, 1107 and 1117 were restored to their Part A text, which is also their pre-edit text. The report is again the pinned Part A file `4f8262c8…db2c`. The composition is recorded as *prepared, not applied*. `compose_trace.py` now says in its own docstring that T1–T7 are text-identity and inherited-trace checks. The successor check is back to 20 lines. New controls N11–N13 require it to reject the prepared composition, and any single line of it. See §5. |
| **F2** (major): the runner wrote before checking and swallowed failures | **Fixed.** `run_all.sh` runs every check in scratch first. It writes the report only after all of them pass, then re-hashes the on-disk file and re-runs the successor check on it. No mandatory check has `|| true`. The `|| true` on the two `grep` calls only covers an empty FAIL list, and the count is asserted on the next line. `summarize_checkers.py` now enforces the PREREG_ADDENDUM_2 §2 expectations and exits 1 on any deviation or TIMEOUT. The `check_register.py` FAIL lines must equal the 5-line head baseline on PRE and must be the same on POST. The interpreter must be ≥ 3.10; it is put first on `PATH` for every checker clone. New `runner_controls.sh` exercises these stop conditions (§7). |
| **F3** (minor): C05, C08 and C09 were not localized | **Fixed.** Child logs are captured from each clone before it is deleted, into the new column `child_log_localization_post` (§6). |
| **F4** (minor): G4 wording | **Corrected.** Only G1, G2 and G3 gain an additional failure. G4 fails at the same `coverage.py` assertion on both snapshots, and only the hash it observes changes (§6). |

## 1. Question, success and failure conditions (PREREG §1, fixed before any run)
- **Q-A.** Can the 20 VERIFIED units of t1231-ac7673 be applied byte-exactly under OD-020 C, rules (1)–(4)?
- **Q-B.** Can 1107 and 1117, with the dependent header note, be resolved by one composed wording that is traced clause by clause to primary records? If not, they stay unchanged and the proposal is recorded as prepared.

The success and failure conditions are those in PREREG §1 and §5, ADDENDUM_1 and ADDENDUM_2.

## 2. Authority (procedural MODEL_ASSUMPTION) and snapshot discrepancy
- The task file records OD-016 = A, OD-019 = A and OD-020 = C as RESOLVED.
- **Snapshot discrepancy (disclosed).** `STATE.md` is not in this snapshot. `docs/research/OWNER_DECISIONS.md` and `owner-decisions.json` predate the recording: OD-016 appears only as an open question, at `OWNER_DECISIONS.md:127`.
- The option and note texts are quoted from `docs/lab/owner-decisions-2026-12-31.sh` as the owner's prepared wording: OD-016 at line 23, OD-020 at line 27, OD-019 at line 30. That script lists OD-017 to OD-022 as "recommended … NOT yet approved: running it approves them".
- The only support in this snapshot for their having been recorded is `lab/BACKLOG.md:46`.
- The decisions are not interpreted beyond their notes.

## 3. Headline results (final state, revision 2)
- **NUMERICAL_OBSERVATION.** The on-disk report hashes to **`4f8262c8e64d8fe1d587d94e35dd9cd3b569ec10230a8a9946d94588e801db2c`**, equal to the pinned Part A dry-run hash. `run_all.sh` prints `report written; sha256 4f8262c8…` and `pre_post_sha256.txt` line `report_on_disk` records it.
- **NUMERICAL_OBSERVATION.** Reverse substitution rebuilds the pre-edit file, which hashes to `2ae5bb61cb4373e117b9a3b21bbf1cb996e5230bd0e01bd553d12044edc1d6e1` (`pre_reconstructed`). No copy of the report had to be committed.
- **NUMERICAL_OBSERVATION.** The reconstructed pre-edit file and the report differ on exactly the 20 approved lines: 40, 92, 440, 445, 477, 682, 683, 743, 793, 814, 843, 1076, 1077, 1091, 1092, 1095, 1110, 1115, 1118 and 1125 (`changed_lines_pre_vs_disk`). Lines 20, 1107 and 1117 are unchanged.
- **NUMERICAL_OBSERVATION.** `apply.py` uses only the `edit_spec.csv` `old_string` → `new_string` pairs, so there is no author wording. Each `old_string` is unique on its line, and each resulting line hash equals `new_line_sha256` and the ac7673 `approved.json`. Two dry runs are byte-identical.
- **NUMERICAL_OBSERVATION.** The result is `SUCCESSOR_CHECK t0101-a1f6e1 (2027-01-01): PASS (approved lines 20)`. Two scratch runs are byte-identical, and the check re-runs on the on-disk file after the write. `CONTROLS: OK (negative rejected 15/15; benign pass 1/1)`. `RUNNER_CONTROLS: OK`, with R0–R14 all behaving as required.
- **NUMERICAL_OBSERVATION.** `CHECKER_EXPECTATIONS: OK (19 checkers)` under the checker-specific rules of PREREG_ADDENDUM_3 §1:
  - C01–C14 exit 0 on PRE and 1 on POST, and every POST signature is present;
  - G1–G4 and R1 exit 1 on both sides, with the head signature on PRE and the recorded POST signature;
  - no unexpected exception and no execution-error text appeared;
  - there were no timeouts.
- **NUMERICAL_OBSERVATION.** `REGTAGS: PASS (50 tags on 20 edited lines, 0 failures)` on both PRE and POST. `check_register.py` gives `RESULT: FAIL (5 problems)` on both. The PRE and POST FAIL lines each byte-equal the pinned five-identifier baseline, so the edit adds no new register-tag or claim-ID failure.
- **NUMERICAL_OBSERVATION.** Two consecutive revision-2 `run_all.sh` runs (the first with `--write-report`) leave every file under `data/lab/tr_apply_item1-t0101-a1f6e1/` byte-identical (`diff -r`). Compared with revision 1, exactly four data files changed: `checker_prepost.csv`, `controls.log`, `register_check_prepost.txt` and `runner_controls.log`.
- **NUMERICAL_OBSERVATION (qualified, F4).** `inputs_sha256_start_end.txt` has a **revision-2 start** block and a **revision-2 end** block over 20 files. Every file other than the report has the same hash in both, and the report is `4f8262c8…` in both. For files that also have a task-start hash (the first nine listed), it equals the revision-2 value, except for the report, which this task writes. Seven other files have no task-start hash, so no claim is made for them before their first measurement. Five of them are the files of D7: the four Part B data inputs and ADDENDUM_1. The other two are ADDENDUM_2 and ADDENDUM_3, which were written during the task. Four files are measured for the first time in revision 2: `sample.csv`, the C14 `build.py`, the C06 `check.py` and the C10 `tally_check.py`.

## 4. Part A: the 20 units (content inherited, not re-adjudicated)
The units are TR40, TR92, TR743 and TR1125; R33P-L440/445/477/682/683/793/814/843/1115/1118; and S11-N5-U019/U020/U031/U032/U035/U047. Their old and new line hashes and strings are in `approved.json`.

**MODEL_ASSUMPTION (inherited verification; a stated limitation).** The content verification of these 20 units comes from t1231-ac7673 and its source tasks. The package was accepted cross-provider at revision 1. This task re-verified only the following:
- liveness;
- uniqueness on the line;
- string and line pins against `edit_spec.csv` and the ac7673 `approved.json`;
- register tags.

It did **not** re-adjudicate content.

## 5. Part B: prepared, not applied
**Decision (PREREG_ADDENDUM_2 §1).** Part B is all or nothing. It may be applied only if every clause traces *by script to a primary record*.

**DERIVATION** (premise: the reviewer's discriminating control in `.lab/REVIEW.json` F1, plus reading `compose_trace.py`). The revision-0 check T1 accepts the PASS column of the ac7673 `clause_trace.csv` as given. T1–T5 compare text with the `edit_spec.csv`, s11 and r33p records and register lines. No check re-derives any of the following from the stage-5a/5b `bounds.csv`, `recheck.csv` or `coverage.csv`:
- the seven-cell figures;
- the per-cell premises;
- the NOT-CERTIFIED exclusion;
- the `2/12` aggregate coverage;
- the header claims.

The script therefore passes with those records absent. The condition for application is **not met**.

**NUMERICAL_OBSERVATION.** `run_all.sh` rebuilds the prepared composition in scratch, twice, byte-identically. Its 52 text-identity checks report 0 FAIL. Its hash is `4c8043fd45e0a40ba737968517c2c9f4bede46acfadfb872416c66d8f32f21f3`. That equals the revision-0 value in `partB_dryrun_sha256.txt`, a historical record of the prepared composition. `composed_units.csv` holds the proposed old and new text of lines 20, 1107 and 1117. `clause_trace.csv` holds the text-identity checks, which are **not** a primary-record trace.

**What the prepared composition does (DERIVATION; premises: ADDENDUM_1 rules, the recorded strings, difflib opcodes).**
- **1107.** R33P-L1107 is kept whole. U044's insertions at 262 and 462 are kept verbatim. Its insertions at 548 and 580 are dropped: they fall inside the r33p span, and r33p carries the same two qualifiers in its own words.
- **1117.** Both R33P-L1117 segments are kept, and the U051 insertion at 488 is placed adjacent to them. This states the partial answer twice; it is redundant but consistent.
- **Line 20.** The R33P-HDR note is appended verbatim.

**OPEN_QUESTION.** What remains before Part B can be applied? A script that checks each clause of the seven-cell block in 1107 and 1117, and the header's line list, directly against the primary records. It would need missing-record and truncated-trace controls, as the reviewer requested. Then a reviewed application: the successor check would be extended to 23 lines and the pinned final hash re-recorded from a dry run. Not done in this task.

## 6. Original checkers, unchanged, on PRE and POST (`checker_prepost.csv`)
**Setup.** Each checker runs in its own fresh APFS clone of the tree, minus `data/lab/scratch` and `.lab`, with a 180 s alarm. The interpreter is Python 3.14.8, first on `PATH`.
- **PRE** carries the reconstructed report `2ae5bb61…`.
- **POST** carries the Part A report `4f8262c8…`.

All 19 outcomes matched the checker-specific expectations of PREREG_ADDENDUM_3 §1. For each row, the exact exits are as listed, every signature quoted below is required, and the exception and execution-error rules are enforced (`summarize_checkers.py`, table `SIG`). The expected exceptions are `CalledProcessError` (C09 POST), `AssertionError` (C11 and C12 POST, G4 PRE and POST) and `IndexError` (C14 POST). No other checker may show any exception on either side.

| id | checker (documented invocation in PREREG §4) | PRE | POST | localized pin / failing line (POST) |
|---|---|---|---|---|
| C01 | foundfix `line_diff.py` (**OD-016-named r30 checker**) | **0 PASS** (`LINE_DIFF: PASS`) | 1 | `LINE_DIFF: FAIL`: pre-task rebuild (`line_diff.py:19–23`) |
| C02 | D1 r25 `check_applied.py --root .` | 0 | 1 | "technical report differs from its pre-task state" (`TR_PRETASK_SHA256`) |
| C03 | t1230-774401 `build.py` | 0 | 1 | `PIN-MISMATCH … 4f8262c8… != 2ae5bb61…`; `errors=8` |
| C04 | s1s2 persistence `check.py` | 0 | 1 | "input hash mismatch for …TECHNICAL_REPORT.md: actual=4f8262c8… expected=2ae5bb61…" |
| C05 | s1s2 persistence `run_all.sh` | 0 | 1 | child `check1.log`: "ERROR: inputs_sha256_start.txt and inputs_sha256_end.txt differ"; "ERROR: input hash mismatch for …TECHNICAL_REPORT.md: actual=4f8262c8… expected=2ae5bb61…"; `RESULT: FAIL (2 errors)` |
| C06 | s11 premise-fixes `check.py` | 0 (160/160) | 1 | `check: FAIL 141/160`. The generated `s11_checks.csv` has 19 FAIL rows plus `ALL,OVERALL,FAIL,141/160`: `K1:unit-live`, `K1:old-text` and `K9:bound` for each of N5-U019 (line 1076), U020 (1077), U031 (1091), U032 (1092), U035 (1095) and U047 (1110), i.e. the six applied S11 units, plus `ALL,K6:…TECHNICAL_REPORT.md` with start = end = `2ae5bb61…` and now = `4f8262c8…` |
| C07 | ready-rows `quote_check.py` | 0 | 1 | "TR-03: draft_quote not found verbatim on …:40" |
| C08 | ready-rows `run_all.sh` | 0 | 1 | the `select.py` run differs from the committed `sample.csv` at row 4 (unit TR-03, line 40): the pinned quote hash `69dc88bf…` becomes `55c24e55…` |
| C09 | s11 xverify `run_compare.py` | 0 | 1 | child `tally_run1.log`: `validation_errors=9`, `unit_text_sha256` mismatches for U019, U020, U031, U032, U035, U047, U049, U052 and U056 |
| C10 | release-inventory r2 `tally_check.py` | 0 | 1 | "per-ID totals compared: 278 IDs, 2 differ": `per-ID total DIFF B4K-23 tally=5 inventory=4` and `per-ID total DIFF B6D-31 tally=40 inventory=30`. The tally is the checker's own recount over the report and four other drafts; the inventory is the committed `cited_ids.csv`. Consistent with this, raw occurrences in the report alone go from 2 to 3 for B4K-23 and from 22 to 32 for B6D-31, PRE to POST (`grep -o ID FILE \| wc -l` on the scratch `pre.md` and `post.md`). 0 partition cells differ |
| C11 | 5a12d9 `run_all.sh` | 0 | 1 | `assert sha(tr) == HEAD` ("pre-file is not the recorded head") |
| C12 | 5a12d9 `dry_run.py` | 0 | 1 | the same assertion |
| C13 | annex r2 `run_all.sh` | 0 | 1 | "INPUT HASH MISMATCH before build" |
| C14 | annex r2 `build.py` (+ `quote_check.py`) | 0 | 1 | `IndexError: list index out of range` at `build.py` line 168 in `main` → line 169 in `<lambda>`: the sort key calls `k.split(":")[1]` on the location `ABSENT`, which has no colon. `loc_c14.py` gives `TR-03 recorded_line=40 ABSENT sentence_sha256=69dc88bf956809a8`: the committed TR-03 sentence (pre-edit line 40) no longer occurs on the report, because unit TR40 was applied |
| G1 | r31 `check_r31.py` | 1, FAIL (3), head signature | 1, FAIL (4) | **one additional failure**: "C1: report differs … outside the declared lines" |
| G2 | r32 `check_r32.py` | 1, FAIL (3), head signature | 1, FAIL (4) | **one additional failure**: "R4 … outside the declared segment of line 378" |
| G3 | 1943fd persistence `check.py` | 1, 1 error, head signature | 1, 2 errors | **one additional failure**: "on-disk SHA-256 changed for …TECHNICAL_REPORT.md" |
| G4 | s10 xverify `coverage.py` | 1, `AssertionError … hash mismatch: 2ae5bb61…` | 1 | **no additional failure**: the same `PINNED_REPORT_SHA` assertion; only the observed hash changes, to `4f8262c8…` |
| R1 | D1 `check_register.py` | 1, FAIL (5), head signature | 1, FAIL (5), identical FAIL lines | none new |

**NUMERICAL_OBSERVATION.**
- All 14 pass-at-head checkers pass on PRE.
- G1–G4 and R1 show on PRE exactly the head failure signature recorded in revision 0, which the reviewer reproduced.
- No original checker newly fails on the pre-edit snapshot.
- Three of the four already-failing checkers (G1, G2 and G3) gain one failure on POST. G4 keeps the same single assertion failure, with a changed observed hash.
- Each POST failure is a pin or pre-edit-line failure expected under OD-020 rule (2).
- **No checker was edited or superseded.**

**NUMERICAL_OBSERVATION (negative).** `check_register.py` fails at the head of this snapshot, before any edit. Review records of t1231-5a12d9, -8241d4, -97a785, -ac7673 and -d878d3 are unmapped. Fixing that is backlog work (`lab/BACKLOG.md:31`), outside this task.

**DERIVATION.** Under Python 3.9, C04 and C05 fail on PRE for an interpreter reason (an `X | Y` annotation at `check.py:192`, per the reviewer). That is why the runner now refuses interpreters older than 3.10.

## 7. Successor check and controls
`successor_check.py` is dated 2027-01-01 and covers the 20 Part A lines. It checks the following:
- **(R1)** It rebuilds PRE by reversing the 20 units and checks it against the hard-coded `2ae5bb61…`.
- **(R2)** It checks the hard-coded `4f8262c8…`.
- **(R3)** It checks the per-line old and new hashes, cross-checked against the ac7673 `approved.json` and `edit_spec.csv`.
- **(R4)** It requires that the changed set is exactly the 20 lines, with a line count of 1154 and the same final LF.
- **(R5)** It checks an optional supplied pre file.

The revision-0 Part B layer was removed.

**Controls** (`controls.log`; every negative control exits 1):
- N1: an extra changed line.
- N2: approved line 40 left unapplied.
- N3: the old hash tampered.
- N4: the new hash tampered.
- N5: the pre pin tampered.
- N6: the post pin tampered.
- N7: a line deleted.
- N8a and N8b: a one-character change inside and outside the new string of line 440.
- N9: an `approved.json` made self-consistent for a one-character change.
- N10: an extra line in the approved set.
- **N11:** the prepared Part B file.
- **N12:** only its line 1107.
- **N13:** only its header note.
- **N14 (revision 2):** only its line 1117. Rejected: R2 gives post `2b414edd…` ≠ pin, and R1 gives a reconstructed pre `5239a2e3…` ≠ pin.
- Benign B1, an exact byte copy, exits 0.

N11–N14 together cover the whole prepared file and each of its three lines on its own.

**Runner controls** (`runner_controls.log`). Each control doctors a scratch copy of the checker outputs and must make `summarize_checkers.py` exit 1:
- R1: C04 fails on PRE.
- R2: C02 times out on POST.
- R3: G4's PRE signature is altered.
- R4: C01 passes on POST.
- R6: R1 passes on PRE.
- **Revision 2 (PREREG_ADDENDUM_3 §4):**
  - R7: C05 POST exit 127 plus `command not found` (the reviewer's counterexample).
  - R8: C05 POST with exit 1 but its child-log signature removed.
  - R9: C03 POST with an unrelated `KeyError:` line.
  - R10: G1 POST with its signature changed from `FAIL (4)` to `FAIL (5)`.
  - R11: R1 with `t1231-97a785` replaced by `t1231-000000` on both PRE and POST, keeping the count.
  - R12: C14 POST with the ABSENT localization removed.
  - R13: C10 POST with the B6D-31 DIFF line removed.
  - R14: C09 POST with a `ModuleNotFoundError` line.

R0, the unmodified copy, exits 0. R5 runs `run_all.sh --write-report` with `/usr/bin/python3` (3.9.6), in an isolated `LAB_SCRATCH` and with runner controls disabled. It exits 1 at the interpreter check, and the report hash is unchanged. All 16 controls (R0–R14, including R5) behaved as required. Since revision 2, all of them run **before** the report write.

**Limitation (DERIVATION).** These controls show that the listed classes of deviation are rejected. They do not show that every conceivable unrelated failure is. An unrelated failure could still pass only if it had the exact expected exit, contained every required signature and no forbidden or unexpected exception text. The signatures are specific pins, such as hashes and unit identifiers, which makes this unlikely, but it is not excluded by proof.

## 8. Deviations (all disclosed)
- **D1.** PREREG §4 also planned a separate HEAD clone. It was not run. The PRE clone is the head tree with the reconstructed, hash-verified report.
- **D2.** In revision 0, the first `regtags.py` run reported 9 false FAILs because the parser split cells on `|` inside LaTeX. It was fixed by re-implementing the same cell rule as `check_register.py`, which was not edited.
- **D3.** The control set goes beyond PREREG §3. N8b, N9, N10, N11–N14 and the runner controls R0–R14 only add requirements.
- **D4.** The Part B rule (ADDENDUM_1) was sealed after I had seen the opcode positions, so it is non-blind. This is moot now, because Part B is not applied.
- **D5.** Revision 0 applied Part B (`4c8043fd…`). Revision 1 reverts it, under the task's fallback, after review finding F1. The revision-0 file existed only in the workspace between the revisions.
- **D6.** The head failure signatures that `summarize_checkers.py` enforces for G1–G4 and R1 come from the revision-0 PRE run, which the reviewer reproduced. They are not taken from an independent HEAD clone (D1).
- **D7.** In `inputs_sha256_start_end.txt`, five Part B input files have no task-start hash; they are listed from the revision-0 end onward. Their hashes are the same at the revision-0 end, the revision-1 end and in both revision-2 blocks.
- **D8 (revision 2).** The G1–G4 and R1 PRE signatures and all POST signatures in `SIG` were transcribed from the revision-1 `checker_prepost.csv` and from the second review's evidence text. They were fixed in PREREG_ADDENDUM_3 before the revision-2 run. For C10 the B4K-23 and B6D-31 DIFF lines are required by identifier; the tally and inventory values are recorded as observed (§6) and are not part of the regex. The first revision-2 run passed every signature, so the §6 fallback of ADDENDUM_3 was not used and no signature was changed after a run.
- **D9 (revision 2).** `loc_c14.py` is a new localization probe written for this task. It is not one of the original checkers, and it runs after the unchanged C14 checker in the same clone. It reproduces the substring test of `build.py` `persistence()` for unit TR-03 only, the only TR unit in that checker's `SPOT_UNITS`.
- **D10 (revision 2, F5).** The revision-0 review is not in this snapshot, so it is cited as inherited and unverified.

## 9. Negative results and open points
- **NEGATIVE.** Part B is **not** applied: the clause trace is not a primary-record trace (§5). Lines 1107 and 1117 still carry the pre-edit wording that the r33p and S11 records identify as defective.
- **NEGATIVE.** `check_register.py` does not pass at the head (§6).
- **OPEN_QUESTION.** Who re-records the pins of the 14 checkers that now fail, and of G1–G4, and when? Under OD-020 rule (2), they stay unchanged, with their pre pass and post failure recorded here.
- **OPEN_QUESTION.** What would a primary-record trace for Part B need? See §5.
- **Out of scope, untouched:** S11-N5-U048 (no proposal) and T-S2-53 (Section 2 draft).

## 10. Model-assumptions register (neutrality standard §3)
| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | none introduced or assessed (editorial task) | NOT APPLICABLE | — |
| Mathematical model | none assessed; the report text refers to the B6d discrete $\sigma$ system, whose certificate records are only quoted | NOT APPLICABLE (quoted records) | `edit_spec.csv` |
| Discretization / regulator / boundary | finite-grid certificate cells as recorded; nothing new | INHERITED (from records) | stage-5a/5b records via ac7673 |
| Other numerical choices | SHA-256 pins; difflib opcodes (`autojunk=False`) for the prepared composition | COMPUTATIONAL | `apply.py`, `compose_trace.py` |
| Excitation ladder X0–X5 | NOT APPLICABLE | | |
| Geometric facets | NOT APPLICABLE | | |
| Result type | editorial correction of a draft under a pre-registered procedure | | |
| Scope sentence (N3) | "This result holds for the wording of one draft, checked against committed finite-grid algebraic-plus-evaluation-error certificate records and register rows; it says nothing about discretisation, box, continuum or joint-limit error, any physical model class, or the foundational hypothesis." | | |

## 11. Repository checks (summary lines only)
Revision 2 ran each check in its own rsync copy of the revision-2 tree, with the report at `4f8262c8…`, after both revision-2 runs. The copies were made in the scratch area, excluding the scratch area and `.lab`. The checks ran in parallel from 09:14:05Z to 09:18:52Z (machine clock). Toolchain: Python 3.14.8. Revision 1 gave the same summary lines.
- `make verify`: exit 0; `SUMMARY: 30 passed, 0 failed`.
- `make replay-check`: exit 0:
  - `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`;
  - `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed`;
  - the expected self-test corruption control gave 81 passed, 1 failed.
- `make stage0-verify`: exit 0; stage0-verify: VERIFIED OK, both optimization levels.

The REPORT.md edits made after these checks ran touch only this file, which none of the checks reads.

None of these checks reads the report draft or this task's files.
