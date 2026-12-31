# REPORT — technical-report correction package, prepared and NOT applied (task t1231-5a12d9)

*Author:* Claude (research-author role), 2026-12-31. Same-provider review is assigned. **Nothing in this package has been applied.** `publication/2026-12/TECHNICAL_REPORT.md`, the claims register, the popular article and every file under `publication/2026-12/article-release/` are byte-identical at the start and at the end of the task (`data/lab/tr_corrections_prep-t1231-5a12d9/inputs_sha256_start_end.txt`, `RESULT: start and end identical`). This package does not authorize, review or apply any correction. Application needs owner decisions OD-016 and OD-019 to be recorded as RESOLVED. Both are open, and this report does not anticipate or reinterpret either one.

**Scope (N3).** This is editorial and provenance bookkeeping on the wording of one draft. It changes no physics result and no claim classification. It bears on no model class and not on the foundational hypothesis.

**Rules.** `PREREG.md` (SHA-256 `8637b0d4db52b19d56737fcccec1820a426606e2b9e63dfd2b9e6c5c97fe4384`, sealed 2026-12-31T08:38:38Z, before any parser or dry run) and `PREREG_ADDENDUM_1.md` (SHA-256 `111360dc7556695cf66c5c6bffcfa89298b2603d08755edf27018b2d8e4949eb`, sealed 2026-12-31T08:43:12Z, after the first pipeline run and before the second; see §6), and `PREREG_ADDENDUM_2.md` (SHA-256 `84401e664ce37f71bb1d8c231faa968260ac095db1e6bfd7adeaafd71150501d`, sealed 2026-12-31T09:09:04Z in revision 1, before the extended checker sweep was first run; see §6 D5 and §7). Addendum 2 only adds a recording step. It cannot change any status, verdict, applicable unit, dry run or successor-check result.

**Revision 1.** This revision responds to review findings F1–F6. F1: the checker inventory is extended (§7, Addendum 2). F2: the register's own statement at `CLAIMS_REGISTER.md:1530` is cited (§4). F3: a note in the result is corrected. F4: the line-378 exception is disclosed (§6 D4). F5: check (f), control C9 and an absolute scratch path are added (§5). F6: the inherited citation locator is flagged (§10). The edit specification, consistency verdicts, dry run, `approved.json`, `successor_check.log` and `pinning_checkers_before_dryrun.txt` reproduced byte-identically after these changes. `controls.log` changed only by the added C9 row and its tally line. `inputs_sha256_start_end.txt` changed only by its end timestamp.

**Reproduce everything:** `sh sim/lab/tr_corrections_prep-t1231-5a12d9/run_all.sh` (optionally passing the task-start hash snapshot). It takes about 12 s, of which about 9 s is the checker sweep. Every NUMERICAL_OBSERVATION below comes from this command unless another command is named.

## 1. Headline results

- **NUMERICAL_OBSERVATION** (`run_all.sh` → `edit_spec.csv`). All 26 units are present in the specification, and a second parser run is byte-identical (SHA-256 `6507e73283dbd993e2c5945a6cf155b7c31112ac47dd5c0e05759074d6b037f5`). Status at head `2ae5bb61…6e1`: **LIVE 19, OVERLAP 5, AMBIGUOUS 1, NO-PROPOSAL 1, STALE 0.**
- **NUMERICAL_OBSERVATION** (`run_all.sh` → `consistency.csv`). Consistency verdicts: **VERIFIED-AGAINST-SOURCE 7, CONFLICT-WITH-REGISTER 11, CONFLICT-WITH-OTHER-UNIT 7, NOT-ASSESSED 1.** The **applicable set has 7 units**: TR40, TR1125, S11-N5-U019, -U020, -U032, -U035 and -U047.
- **NUMERICAL_OBSERVATION.** The dry run applied those 7 units to a scratch copy. Post SHA-256 is `96047cff85fa49932860a71f8768247aed7934b3e31891f32d369b99e2ec1ae7`. Exactly 7 lines changed (40, 1076, 1077, 1092, 1095, 1110, 1125), which are exactly the applicable units' lines (`dryrun.diff`, `dryrun_sha256.txt`, `approved.json`).
- **NUMERICAL_OBSERVATION.** `successor_check.py` gives `SUCCESSOR_CHECK: PASS (approved lines 7)` on (current report, dry-run copy). It **rejects 9/9** negative controls. C1–C8 are also rejected with the file-hash checks disabled. C9 is rejected only by the file-level cross-check (f), as it was built to be (`controls.log`, `CONTROLS: OK (negative rejected 9/9 in full mode; 8/9 also rejected by line-level checks alone; positive PASS)`).
- **NUMERICAL_OBSERVATION** (`run_all.sh` → `checker_sweep.txt`; revision 1). Applying the package would break **at least five committed checkers that pass at the current head**: the three of the sealed §8 inventory, plus the t1229-1943fd and t1229-7a8fb1 persistence `check.py`, both through their input-hash pins. A sixth, the t1230-d7fa2e `check.py`, also passes at the head and fails on the dry-run copy when it is run with its documented arguments. It fails on its K6 pin and on **15 old-text liveness checks** for the five applied S11 units. Two more already fail at the current head, and each gains one failure. See §7.
- **Main negative result (DERIVATION, §4).** None of the twelve OD-016 report lines, and not the r31 header note, is applicable at the current head. Ten carry clauses that the register's dated r23 notes declare superseded: "five cells only" and "the three MODERATE uncertified cells" are now seven certified cells. Two overlap Section 11 units on the same lines. The header note lists those two overlapping lines and also carries a superseded clause. The OD-016 package as recorded in `edits.py` is therefore **content-stale**, even though its old strings are still live and unique.

## 2. Unit table (26 rows; full strings and hashes in `edit_spec.csv`, evidence in `consistency.csv`)

| Unit | Source (anchor) | Line (recorded → current) | Count | Status | Consistency verdict | Applicable |
|---|---|---|---|---|---|---|
| OD016-L440 | `edits.py` `TR_EDITS[440]` | 440 → 440 | 1 | LIVE | CONFLICT-WITH-REGISTER (2 superseded clauses) | no |
| OD016-L445 | `TR_EDITS[445]` | 445 → 445 | 1 | LIVE | CONFLICT-WITH-REGISTER (2) | no |
| OD016-L477 | `TR_EDITS[477]` | 477 → 477 | 1 | LIVE | CONFLICT-WITH-REGISTER (2) | no |
| OD016-L682 | `TR_EDITS[682]` | 682 → 682 | 1 | LIVE | CONFLICT-WITH-REGISTER (2) | no |
| OD016-L683 | `TR_EDITS[683]` | 683 → 683 | 1 | LIVE | CONFLICT-WITH-REGISTER (2) | no |
| OD016-L793 | `TR_EDITS[793]` | 793 → 793 | 1 | LIVE | CONFLICT-WITH-REGISTER (2) | no |
| OD016-L814 | `TR_EDITS[814]` | 814 → 814 | 1 | LIVE | CONFLICT-WITH-REGISTER (1: MODERATE clause) | no |
| OD016-L843 | `TR_EDITS[843]` | 843 → 843 | 1 | LIVE | CONFLICT-WITH-REGISTER (2) | no |
| OD016-L1107 | `TR_EDITS[1107]` | 1107 → 1107 | 1 | OVERLAP (S11-N5-U044) | CONFLICT-WITH-OTHER-UNIT; also 2 superseded clauses | no |
| OD016-L1115 | `TR_EDITS[1115]` | 1115 → 1115 | 1 | LIVE | CONFLICT-WITH-REGISTER (2) | no |
| OD016-L1117 | `TR_EDITS[1117]` + `TR_EDITS_EXTRA[1117]` | 1117 → 1117 | 1 | OVERLAP (S11-N5-U051) | CONFLICT-WITH-OTHER-UNIT; also 2 superseded clauses | no |
| OD016-L1118 | `TR_EDITS[1118]` | 1118 → 1118 | 1 | LIVE | CONFLICT-WITH-REGISTER (2) | no |
| OD016-HDR | `HEADER_NOTE` + `pretask_lines.json[20]` | 20 → 20 | 1 | LIVE | CONFLICT-WITH-OTHER-UNIT (lists lines 1107 and 1117); also 1 superseded clause | no |
| TR40 | annex r2 `items.csv` `TR-03` | 40 → 40 | 1 | LIVE | VERIFIED-AGAINST-SOURCE | **yes** |
| TR92 | annex `items.csv` `L2V-TR:92` | 92 → 92;743 | 2 | AMBIGUOUS (TR743) | CONFLICT-WITH-OTHER-UNIT | no |
| TR743 | annex `items.csv` `L2V-TR:743` | 743 → 743 | 1 | OVERLAP (TR92) | CONFLICT-WITH-OTHER-UNIT | no |
| TR1125 | C1N-01 `sentence_verdicts.csv` row TR:1125 | 1125 → 1125 | 1 | LIVE | VERIFIED-AGAINST-SOURCE | **yes** |
| S11-N5-U019 | s11 `proposals.csv` | 1076 → 1076 | 1 | LIVE | VERIFIED-AGAINST-SOURCE | **yes** |
| S11-N5-U020 | `proposals.csv` | 1077 → 1077 | 1 | LIVE | VERIFIED-AGAINST-SOURCE | **yes** |
| S11-N5-U031 | `proposals.csv` | 1091 → 1091 | 1 | LIVE | CONFLICT-WITH-REGISTER (`OD-010` not a register entry; see D1) | no |
| S11-N5-U032 | `proposals.csv` | 1092 → 1092 | 1 | LIVE | VERIFIED-AGAINST-SOURCE | **yes** |
| S11-N5-U035 | `proposals.csv` | 1095 → 1095 | 1 | LIVE | VERIFIED-AGAINST-SOURCE | **yes** |
| S11-N5-U044 | `proposals.csv` | 1107 → 1107 | 1 | OVERLAP (OD016-L1107) | CONFLICT-WITH-OTHER-UNIT | no |
| S11-N5-U047 | `proposals.csv` | 1110 → 1110 | 1 | LIVE | VERIFIED-AGAINST-SOURCE | **yes** |
| S11-N5-U048 | s11 `verdicts.csv` (no proposal row) | 1114 → — | — | NO-PROPOSAL | NOT-ASSESSED (source verdict MISSING-PREMISE-DISPUTED) | no |
| S11-N5-U051 | `proposals.csv` | 1117 → 1117 | 1 | OVERLAP (OD016-L1117) | CONFLICT-WITH-OTHER-UNIT | no |

- **NUMERICAL_OBSERVATION.** No unit is STALE: no line number has shifted, and every old string is still in the report. For the 7 applicable units, every hash recorded in the source record matches. TR40: `text_sha256` and `proposed_wording_sha256`. TR1125: the recorded line hash matches line 1125 only. S11: `old_sha256` equals both the old string and the whole current line. For the 12 OD-016 lines, the current line SHA-256 equals both `dispositions.csv` `sha256_line_before` and `pretask_lines.json`. The source files of TR92/TR743, TR1125 and S11 match their own task's `SHA256SUMS.txt`. Columns `source_hash_mismatches` and `source_file_vs_task_sha256sums` hold the evidence.
- **NUMERICAL_OBSERVATION** (supplementary cross-check, command in §8). The t1230-774401 annex `items.csv` carries six OD016 items. For 440, 445, 477, 683 and 793 its `correction_old`/`correction_text` equal the strings parsed from `edits.py`. For 1117 its `correction_old`/`correction_text` and `extra_correction_old`/`extra_correction_text` equal `TR_EDITS[1117]` and `TR_EDITS_EXTRA[1117]`. This package merges those two into one span (PREREG §3).

## 3. Parsing (how old and new strings were obtained)

- **DERIVATION** (premises: PREREG §3; `parse_sources.py`). Every old and new string is a field value or a module constant of its source record. `edits.py` is loaded as data with `importlib`, and its `main()` is not called. Two strings are composed mechanically and are disclosed here. (i) OD016-L1117 merges the two recorded sub-edits into one span of the current line. (ii) TR1125 has a **rule-derived old string** (R-1125), because the C1N-01 record supplies only the proposed wording and a line hash. The old string runs from the first word of the proposed wording ("Whether") up to the first ` [reg:` on the hash-matched line. No wording was typed or reworded by the author.

## 4. Consistency findings (each reported, none fixed)

- **DERIVATION, OD-016 content staleness** (premises: `CLAIMS_REGISTER.md:1516–1528`, the dated r23 notes, verbatim; `CLAIMS_REGISTER.md:1530`; the parsed OD-016 strings; PREREG_ADDENDUM_1 rule S). The register itself states the conclusion at line 1530. The twelve technical-report lines left DEFERRED-CHECKER-CONFLICT by D2 r31 "are unchanged; their texts proposed in D2 r31 predate stage 5a and stage 5b, so any later application must first restate them to Q23". So the register already requires the r31 texts to be restated before application. Rule S, which was sealed after the first run, is a mechanical check that agrees with that statement, not the only basis for it. The r23 notes say the r22 clauses "Finite-grid algebraic-error certificates exist for five cells only" and "including the three MODERATE uncertified cells (`G_h16` and `G_ref` at R0=36, origin, X2; `G_r80` at R0=24, two-centre, X3)" "are superseded by Q23: seven certified cells". With backticks removed, these clauses occur in the OD-016 report wordings, which are built from `edits.py` `STD_TR`. The edits would introduce them, since they are absent from the old strings. 10 of the 12 lines have both clauses, except L814, which has the MODERATE clause only. The two overlapping lines also have both, and the header note has the reg:1528 clause. Corroboration: the current report line 378, the one r31 line that was applied, now reads "certificates exist for seven cells only". Applying the OD-016 wordings would therefore also contradict the report itself. *Consequence:* these wordings need re-derivation from the stage-5a/5b records before any application. Under TASK assumption 2 that work belongs to a later task, and no wording is composed here.
- **DERIVATION, same-line conflicts** (premises: PREREG §4 same-line rule; `edit_spec.csv`). OD016-L1107 and S11-N5-U044 both rewrite line 1107. OD016-L1117 and S11-N5-U051 both rewrite line 1117. The S11 units replace the **whole** line, starting from the current text, while the OD-016 units replace a sub-span. Applying either member of a pair invalidates the other's old string. The two pairs cannot both be applied as recorded, and choosing between them, or merging them, needs new wording.
- **DERIVATION, TR92/TR743** (premises: annex `items.csv` rows; PREREG §4). TR92's old string "holds only at the endpoint" occurs on lines 92 and 743. Its occurrence on 743 lies inside TR743's old string "holds only at the endpoint, also". The annex already recorded this as `persistence = AMBIGUOUS` with `found_lines 92;743`. A plain substring application of TR92 would hit the wrong line, or both lines. A longer, line-unique anchor for TR92 is needed. It is not composed here.
- **DERIVATION, header note** (premises: `HEADER_NOTE` text; statuses above). The note states that "lines 378, 440, 445, 477, 682, 683, 793, 814, 843, 1107, 1115, 1117 and 1118 are qualified to the five finite-grid B6d algebraic-error certificates". If it were applied while 1107 and 1117 stayed unapplied, it would misstate the report. Its "five" clause is also superseded (reg:1528).
- **NUMERICAL_OBSERVATION, register Kind/Status** (`consistency.csv` column `register_kind_status`). Every claim ID in every new string resolves to exactly one register entry row, with two exceptions. `OD-010` (S11-N5-U031) and `U7-44` (OD016-HDR) resolve to none. No `[reg: ID; KIND; STATUS]` tag in any new string disagrees with the register's Kind or Status cell. In the applicable set, TR40 mentions no claim ID. TR1125 keeps the existing tags, C1A-21 OPEN_QUESTION/REVIEWED-CROSS-PROVIDER and C1N-01 DERIVATION/UNREVIEWED, which match `CLAIMS_REGISTER.md:524` and `:721`.

## 5. Successor check and controls (`successor_check.py`, `run_controls.py`; `controls.log`)

The check verifies (a) the pre hash equals the head, (b) the post hash equals the dry-run hash, (c) the line counts are equal and both files end in LF, (d) the changed-line set equals the approved set, and (e) the old and new SHA-256 of each approved line match. Revision 1 adds (f), which answers review F5. (a) and (b) compare against pins in the editable `approved.json`, so (f) cross-checks those pins against values recorded outside it. The approved record's `pre_sha256` must equal the head hard-coded in `successor_check.py`. Its `post_sha256` must equal the `post` line of `dryrun_sha256.txt`. A missing or duplicated `post` line fails closed. `--no-file-hash` disables (a), (b) and (f).

| Control | Full mode | Line-level only (`--no-file-hash`) |
|---|---|---|
| C0 positive (current, dry-run) | PASS | PASS |
| C1 extra unapproved one-character edit | rejected: (b), (d) | rejected: (d) |
| C2 approved edit dropped | rejected: (b), (d), (e) | rejected: (d), (e) |
| C3 approved new string altered by one character | rejected: (b), (e) | rejected: (e) |
| C4 approved edit duplicated (line inserted twice) | rejected: (b), (c), (d), (e) | rejected: (c), (d), (e) |
| C5 modified pre-file | rejected: (a), (d) | rejected: (d) |
| C6 old/new swapped | rejected: (a), (b), (e) | rejected: (e) |
| C7 trailing newline removed | rejected: (b), (c) | rejected: (c) |
| C8 approved line also written onto an unapproved line | rejected: (b), (d) | rejected: (d) |
| C9 (revision 1) `approved.json` re-recorded around an unapproved one-character edit: new post pin, extra approved line | rejected: (f) only | accepted, as designed: (f) is disabled and (a)–(e) are consistent with the forged record |

NUMERICAL_OBSERVATION: `CONTROLS: OK (negative rejected 9/9 in full mode; 8/9 also rejected by line-level checks alone; positive PASS)`. C9 shows that (f) can tell the cases apart. Without it, a re-recorded approved file would pass (a)–(e). (f) is only as strong as the separation between `approved.json`, `dryrun_sha256.txt` and the hard-coded head. A person who edits all three is not caught. That is a limitation of any self-contained check and is recorded here as found. PREREG §7 expected C5 and C6 to be caught only by the hash checks in line-level mode. In fact (d) catches C5 and (e) catches C6. This is stricter than expected and is recorded as found.

## 6. Deviations and post-seal additions (disclosed)

- **D1 (kept as sealed; probable false positive).** The sealed ID pattern also matches `OD-010`, an owner-decision ID in the pre-existing text of line 1091, which is not a claim ID. So S11-N5-U031 is CONFLICT-WITH-REGISTER under the sealed rule and is left out of the applicable set. The informational column `info_register_conflicts_introduced_ids_only` shows that no ID **introduced** by U031's edit conflicts. If that conservative exclusion is relaxed, U031 is a candidate for the later task, needing only that decision. The verdict is not changed here.
- **D2 (PREREG_ADDENDUM_1, rule S).** The first pipeline run applied the sealed PREREG §6 rule only. It gave 17 VERIFIED units, a dry run of 17 lines (post SHA-256 `3a9b092be46f12f2ab1b225778ab9310d52b4b9c708a31c0be5760b9cee3c230`), and a successor check that passed with 8/8 controls rejected. When the author then read the register, the r23 supersession notes (§4) came to light. The sealed rule compares only IDs and tags, so it could not see them. The addendum was sealed **before** the second run. It adds one mechanical comparison that can only remove units from the applicable set: ten OD-016 lines were removed. The committed artifacts are from the post-addendum run. The first-run outputs are not committed. They are reproduced by `python3 -I sim/lab/tr_corrections_prep-t1231-5a12d9/dry_run.py --root . --spec data/lab/tr_corrections_prep-t1231-5a12d9/edit_spec.csv --outdir <scratch> --scratch <scratch>/dry --no-rule-s`, which gives `applicable=17`, post `3a9b092b…c230` (checked in this session).
- **D3 (declared categories).** NO-PROPOSAL (status), NOT-ASSESSED and SOURCE-MISMATCH (verdicts) were added to the task's category lists in the sealed PREREG, before any run, because `proposals.csv` has no row for N5-U048. SOURCE-MISMATCH did not occur.
- **D4 (undeclared exception, disclosed in revision 1, review F4).** The header-note conflict check in `dry_run.py` skips line 378 (`if n == 378: continue`). The header note lists line 378 among the lines it covers. Line 378 was applied in r31/r32 and is not one of the 26 units, so it cannot conflict with another unit. PREREG §6 does not state this exception. It changes no verdict: OD016-HDR is CONFLICT-WITH-OTHER-UNIT anyway, through lines 1107 and 1117, and also carries a superseded clause.
- **D5 (PREREG_ADDENDUM_2, rule P; revision 1).** The sealed §8 inventory found checkers by a literal-digest search only. Addendum 2 adds a mechanical sweep, sealed before its first run (§7). It is a recording step and cannot change any unit's status, verdict or applicability. One run goes beyond rule P and is disclosed here. The t1230-d7fa2e `check.py` needs positional arguments, so under rule P it only crashes. It was also run with the invocation documented in its own docstring and in its committed `run_all.sh`. Its output CSV went to scratch, not to its own data directory. That run is a documented invocation, not a guessed argument list. No other argument-requiring candidate was run with arguments (§7).

## 7. Existing pinning checkers (unchanged; `pinning_checkers_before_dryrun.txt`, `checker_sweep.txt`)

### 7.1 Sealed §8 inventory (literal head digest)

The scripts under `sim/` that contain the current head digest are `sim/lab/known_defects_annex-t1230-774401/build.py` and `sim/lab/d1_r25-t1227-9152cc/check_applied.py`, plus this task's own `dry_run.py`. The foundfix `line_diff.py` pins a rebuilt pre-task digest. All three were run unchanged. Output files went to the scratch area only.

| Checker | Current report | Dry-run copy | Attribution of the dry-run failure |
|---|---|---|---|
| `sim/lab/d2_report/foundfix-t1224-90a972/line_diff.py` | exit 0, `LINE_DIFF: PASS` | exit 1, `LINE_DIFF: FAIL` (`ERROR: rebuilt pre-task text does not match the recorded SHA-256`) | Its pin. It rebuilds the pre-task text by overlaying recorded lines only on its `ALLOWED` set {45, 60, 61, 79, 166, 167, 195, 200, 375–379, 461–463}. Any change elsewhere, here lines 40, 1076, 1077, 1092, 1095, 1110 and 1125, breaks the recorded digest. |
| `sim/lab/d1_r25-t1227-9152cc/check_applied.py` | exit 0, `RESULT: PASS` | exit 1, `RESULT: FAIL (1 problems)` (`FAIL: technical report differs from its pre-task state`) | Its pin `TR_PRETASK_SHA256 = 2ae5bb61…6e1`. All of its register and article proposal checks still pass. |
| `sim/lab/known_defects_annex-t1230-774401/build.py` | exit 0, `build: items=33 errors=0` | exit 1, `build: items=33 errors=1` (`PIN-MISMATCH publication/2026-12/TECHNICAL_REPORT.md 96047cff… != 2ae5bb61…`) | Its input pin only. With the first-run, 17-unit dry run it also reported `CORRECTION-OLD-NOT-ON-LINE` for OD016-L440/445/477/683/793. That came from its persistence check of corrections that were then applied, and it does not arise for the final 7-unit set. |

DERIVATION (premises: the three failure lines above). **For these three checkers**, every dry-run failure comes from a pin of the current or an earlier report state, not from a defect in the dry-run text.

### 7.2 Extended sweep (PREREG_ADDENDUM_2 rule P, revision 1; `checker_sweep.txt`)

Candidates are every `check*.py` in a `sim/` directory with a `.py` file that mentions `TECHNICAL_REPORT`, 38 in all. Each was run unchanged with no arguments in two scratch copies of the tree, one with the current report and one with the dry-run report. NUMERICAL_OBSERVATION (`run_all.sh`): `SWEEP: BREAKS-ON-APPLICATION 2, PRE-EXISTING-FAIL 34, UNAFFECTED 2`.

| Checker | Current report | Dry-run copy | Attribution (author's reading of the dry-run-only lines) |
|---|---|---|---|
| `sim/lab/persistence_xverify-t1229-1943fd/check.py` | exit 0, `RESULT: PASS (0 errors)` | exit 1, `RESULT: FAIL (1 error(s))` (`ERROR: inputs: on-disk SHA-256 changed for publication/2026-12/TECHNICAL_REPORT.md (2ae5bb61… != 96047cff…)`) | Pin: its recorded input hash |
| `sim/lab/s1s2_persistence_xverify-t1229-7a8fb1/check.py` (not named in the review; found by rule P) | exit 0, `RESULT: PASS (0 errors)` | exit 1, `RESULT: FAIL (2 errors)` (`ERROR: input hash mismatch for publication/2026-12/TECHNICAL_REPORT.md: actual=96047cff… expected=2ae5bb61…`; `ERROR: end input hash mismatch …`) | Pin: its recorded start and end input hashes |
| `sim/lab/s11_premise_fixes-t1230-d7fa2e/check.py`, documented arguments (supplement, §6 D5) | exit 0, `check: PASS 160/160`, 0 FAIL rows | exit 1, `check: FAIL 144/160`, 16 FAIL rows plus `OVERALL` | **Pin and content liveness.** Pin: `K6:publication/2026-12/TECHNICAL_REPORT.md` (start/end = `2ae5bb61…`). Liveness: `K1:unit-live`, `K1:old-text` and `K9:bound` fail for each of N5-U019, -U020, -U032, -U035 and -U047, 15 rows. These checks require the recorded *old* text to be on the line, and applying the unit removes it on purpose. The application step must expect these failures. They do not show a defect in the new text. |
| `sim/lab/d2_r31_b6dalg-t1226-cf809a/check_r31.py` | exit 1, `targets checked: 12; RESULT: FAIL (3)` | exit 1, `RESULT: FAIL (4)` (adds `FAIL C1: report differs from the pre-edit text outside the declared lines`) | Already failing at the current head, from earlier history. The added failure is its pre-edit-text pin. |
| `sim/lab/d2_r32_b6ds5-t1226-dac83d/check_r32.py` | exit 1, `RESULT: FAIL (3)` | exit 1, `RESULT: FAIL (4)` (adds `FAIL R4: report differs from the pre-edit text outside the declared segment of line 378`) | Already failing at the current head. The added failure is its pre-edit-text pin. |
| 21 further candidates with a substantive result | exit 1 | exit 1, **same summary line** | Already failing at the current head. Several print the new report hash or a different reconstructed pre-task hash, but their failure counts do not change. The full list is in `checker_sweep.txt`. |
| 7 candidates that require arguments (exit 2, usage error), among them `check_applied.py`, which §7.1 runs with `--root .` | exit 2 | exit 2 | Not assessed under rule P (Addendum 2 item 5) |
| 4 candidates that raise an exception without arguments (including the s11 `check.py`, which the supplement row above runs properly, and `check_g3_and_hashes.py`, `AssertionError: Regenerated hash_checks.csv differs from committed copy`) | exit 1 | exit 1, same | Already failing, or not assessable without arguments |
| `check_foundation_current.py`, `check_section9.py` | exit 0 | exit 0 | Unaffected |

DERIVATION (premises: the rows above; Addendum 2 item 4). Applying the package would make at least six checkers that pass at the current head fail: the three of §7.1, the two persistence checkers, and the s11 checker with its documented arguments. Two checkers that already fail would gain one failure each. Every one of these failures is a pin of the current or an earlier report state, with one exception: the s11 checker also fails on old-text liveness checks, which the edit invalidates on purpose. The application task must expect all of these. Superseding these checkers with `successor_check.py`, or re-recording their pins, is an owner matter. The `D2-r31` REPORT already says so for `line_diff.py`. It is not decided here. **Scope:** the sweep covers only candidates matched by rule P. The 7 argument-requiring candidates and 3 of the 4 crashing ones were not assessed with arguments, so they may pin the report too. The list is therefore a lower bound, not a complete inventory.

## 8. Commands and repository checks

- `sh sim/lab/tr_corrections_prep-t1231-5a12d9/run_all.sh data/lab/scratch/inputs_start.txt`, exit 0. It produces every file in `data/lab/tr_corrections_prep-t1231-5a12d9/`. Across repeated full runs, every committed data file was byte-identical except the end timestamp line of `inputs_sha256_start_end.txt`. In revision 1, the task-start snapshot passed as the argument is the `## task start` block of the committed `inputs_sha256_start_end.txt`, extracted to scratch with `awk`. So the original task-start record (2026-12-31T08:37:53Z) is kept and compared against the revision-1 end state.
- Supplementary annex cross-check (§2): a short `python3 -I -c` comparison of `known_defects_annex-t1230-774401/items.csv` with `edit_spec.csv` and with `edits.py`. Result: 5/5 plus the two 1117 sub-edits equal.
- Repository checks, re-run in revision 1 on a scratch copy of the final revised tree, with the same summary lines as in the first round: `make verify`: `SUMMARY: 30 passed, 0 failed`. `make replay-check`: `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`, `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed`, single-field corruption 81 passed, 1 failed, as required. `make stage0-verify`: VERIFIED OK, both optimization levels. All three exited 0.

## 9. Model-assumptions register (neutrality standard §3)

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | None. Editorial work on draft wording | NOT APPLICABLE | TASK assumption 1 |
| Mathematical model | None. String and line-hash bookkeeping | NOT APPLICABLE | — |
| Discretization / regulator / boundary | None | NOT APPLICABLE | — |
| Other numerical choices | SHA-256 over UTF-8 bytes. Exact substring search, overlapping occurrences counted. LF line splitting | COMPUTATIONAL | `parse_sources.py`, `successor_check.py` |
| Excitation ladder X0–X5 | NOT APPLICABLE | — | — |
| Geometric facets | NOT APPLICABLE | — | — |
| Result type | Conditional construction of an unapplied edit package and its check, under the sealed rules | — | PREREG, ADDENDUM 1 |
| Scope sentence (N3) | "These statuses and verdicts hold for the 26 recorded correction units against the technical report at SHA-256 `2ae5bb61…6e1` and the register at `602c821b…ac68`, under PREREG and Addendum 1. They say nothing about any physical model or about the foundational hypothesis." | | |

## 10. Open questions (for later tasks and owner decisions; none is decided here)

- **OPEN_QUESTION.** OD-016 wordings: should a later task re-derive the twelve report lines and the header note from the stage-5a/5b certificate records (seven cells), replacing the r31 `STD_TR` text the register now marks superseded? Until that happens, the r31 OD-016 package cannot be applied without contradicting `CLAIMS_REGISTER.md:1516–1528` and `TECHNICAL_REPORT.md:378`.
- **OPEN_QUESTION.** Lines 1107 and 1117: which source governs, the OD-016 certificate qualification or the S11 premise insertion? Or should a merged wording be produced and verified?
- **OPEN_QUESTION.** TR92 needs a line-unique anchor. Which recorded text should supply it?
- **OPEN_QUESTION.** S11-N5-U031 is excluded only through the `OD-010` token (D1). Should the later task treat it as applicable?
- **OPEN_QUESTION.** S11-N5-U048 (DISPUTED, no proposal): should it stay unchanged?
- **OPEN_QUESTION.** Do any of the 7 argument-requiring sweep candidates, or the 3 that crash without arguments, also pin the report? Rule P does not assess them (§7.2).
- **OPEN_QUESTION (review F6; flagged, not checked).** The applicable TR1125 wording, inherited verbatim from the C1N-01 record, brings a citation locator into the report: Levin–Rubakov, Eqs. (9)–(10). The reviewer retrieved arXiv:1010.0030 (V. Rubakov and A. Levin, "Q-balls with scalar charges", Mod. Phys. Lett. A 26 (2011) 409–413) but did not check the equation numbers. This author did not retrieve the paper in this session either. The applying task should check the equation locator against the paper before the package is applied. The wording is not changed here (TASK assumption 2).
- **OPEN_QUESTION (owner).** Should the pinning checkers of §7 be superseded by `successor_check.py`, or have their pins re-recorded, when the package is applied? This depends on OD-016 and OD-019 and is not anticipated here.
