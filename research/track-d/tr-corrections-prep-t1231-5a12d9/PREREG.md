# PREREG — technical-report correction package, prepared and not applied (task t1231-5a12d9)

*Author:* Claude (research-author role), 2026-12-31. Written and sealed **before** any parser, edit specification or dry run exists. Scope (N3): editorial and provenance work on the wording of `publication/2026-12/TECHNICAL_REPORT.md`. It changes no physics result and no claim classification, and has no bearing on the foundational hypothesis. **Nothing is applied to any publication file.** Application needs owner decisions OD-016 and OD-019 to be RESOLVED. This task does not anticipate either one.

## 1. Question

At the current report head (SHA-256 `2ae5bb61cb4373e117b9a3b21bbf1cb996e5230bd0e01bd553d12044edc1d6e1`, checked at task start), is each previously verified correction unit still live, unique and non-overlapping, and consistent with its source record and the current register? Can one successor check accept exactly the approved changes and reject everything else?

**Success:** the success criteria of `.lab/TASK.json`, in particular a 26-row parser-generated `edit_spec.csv` that reproduces byte-identically; a dry run whose diff touches exactly the lines of the applicable units; a successor check that passes on (current, dry-run) and rejects every control in §7.
**Failure:** any of the failure criteria of `.lab/TASK.json`; any authored new wording; a unit without a status; a control accepted; a dry-run change outside the applicable units.
A finding that units are STALE, AMBIGUOUS, OVERLAP or in conflict is **not** a task failure. It is a reported result.

## 2. Unit inventory (26) and source records

| Unit IDs | n | Source record (read only) | Old string | New string |
|---|---|---|---|---|
| `OD016-L440`, `-L445`, `-L477`, `-L682`, `-L683`, `-L793`, `-L814`, `-L843`, `-L1107`, `-L1115`, `-L1117`, `-L1118` | 12 | `sim/lab/d2_r31_b6dalg-t1226-cf809a/edits.py` (`TR_EDITS`, `DEFERRED_TR`, `TR_EDITS_EXTRA`); cross-checked against `data/lab/d2_r31_b6dalg-t1226-cf809a/dispositions.csv` and `pretask_lines.json`; narrative `research/track-d/D2-r31-b6dalg-t1226-cf809a/REPORT.md` | `TR_EDITS[n][0]` | `TR_EDITS[n][1]` |
| `OD016-HDR` | 1 | same `edits.py` (`HEADER_NOTE`) and `pretask_lines.json["TECHNICAL_REPORT.md"]["20"]` | the recorded pre-edit line 20 (whole line) | that line followed by `HEADER_NOTE` (the append that `build()` performs when `APPLY_HEADER_NOTE` is true) |
| `TR40` | 1 | `data/lab/known_defects_annex_r2-t1230-65a0a1/items.csv`, row `unit_id=TR-03` (annex r2 entry E1) | field `text` | field `proposed_wording` |
| `TR92`, `TR743` | 2 | `data/lab/known_defects_annex-t1230-774401/items.csv`, rows `item=L2V-TR:92`, `L2V-TR:743` | field `correction_old` | field `correction_text` |
| `TR1125` | 1 | `data/lab/c1n01_priorart-t1228-20156b/sentence_verdicts.csv`, row `location=…TECHNICAL_REPORT.md:1125` (C1N-01 record) | rule R-1125 below | field `proposed_minimal_wording` |
| `S11-N5-U019`, `-U020`, `-U031`, `-U032`, `-U035`, `-U044`, `-U047`, `-U048`, `-U051` | 9 | `data/lab/s11_premise_fixes-t1230-d7fa2e/proposals.csv` (fields `old_text`, `new_text`, `old_sha256`) and `verdicts.csv` | `old_text` | `new_text` |

Observed while choosing the sources (before sealing, by reading the records; no parser yet): `proposals.csv` has 8 rows, and `N5-U048` (verdict MISSING-PREMISE-DISPUTED in `verdicts.csv`) has no proposal row. It therefore gets status **NO-PROPOSAL** (§4). It is kept in the table and is not dropped.

## 3. Parsing rule

- Every old and new string is read from its source record by `sim/lab/tr_corrections_prep-t1231-5a12d9/parse_sources.py`. No wording is typed by the author. The `edits.py` module is loaded with `importlib` as data. Its `main()` is never called and nothing is written by it.
- **`OD016-L1117`** has two recorded sub-edits on one line (`TR_EDITS[1117]` and `TR_EDITS_EXTRA[1117]`). Each sub-old string must occur exactly once in the report. The unit's old string is the span of the current line from the start of the first sub-old to the end of the second. The new string is that span after both recorded replacements, applied in the order `build()` uses. If either sub-old is not unique, the unit takes the corresponding status.
- **R-1125** (the C1N-01 record gives no explicit old string). The target line is the report line whose SHA-256 (of the line plus `\n`) equals the recorded `line_sha256_of_sed_output_incl_LF`. If no line matches, the unit is STALE. The old string is the substring of that line from the first occurrence of the first word of `proposed_minimal_wording` up to, but not including, the first ` [reg:`. This rule is mechanical, and it is disclosed as the one old string derived rather than recorded.
- The parser writes `edit_spec.csv`. A second run must reproduce it byte-identically (compared by SHA-256).

## 4. Status categories (whole-report search on the pre-file)

`count` = number of (possibly overlapping) occurrences of the old string in the whole report. Precedence, first match wins:
1. **NO-PROPOSAL**: the source record contains no new string (declared extension, needed for `N5-U048`).
2. **STALE**: `count = 0`.
3. **AMBIGUOUS**: `count > 1`.
4. **OVERLAP**: `count = 1`, but the unit's character span intersects the span of any occurrence of another unit's old string, **or** lies on the same report line as one. The same-line rule applies because the successor check works line by line.
5. **LIVE**: otherwise.

Overlap partners are recorded for every unit, whatever its status. Only LIVE units that are also VERIFIED-AGAINST-SOURCE (§6) form the **applicable set**.

## 5. Dry run and successor check

- `dry_run.py` copies the report into the scratch area, applies every unit of the applicable set as one exact substring replacement, and asserts that each old string occurs once before replacement and that each new string occurs once afterwards. It writes the post SHA-256 to `dryrun_sha256.txt` and a unified diff to `dryrun.diff` (both committed), plus `approved.json`: the pre and post SHA-256 and, per changed line, its line number and old and new line SHA-256. The approved changed-line set must equal the set of lines of the applicable units.
- `successor_check.py PRE POST` verifies: (a) SHA-256(PRE) equals the recorded head; (b) SHA-256(POST) equals the recorded dry-run hash; (c) the line counts are equal and both files end in `\n`; (d) the set of changed lines equals the approved set; (e) for each approved line, the old and new line SHA-256 match. It reports every failing sub-check and exits 0 only if all pass.

## 6. Consistency verdict per unit

Precedence: **STALE** (status STALE); **CONFLICT-WITH-OTHER-UNIT** (status OVERLAP, or AMBIGUOUS with an overlap partner, or the header note's listed target lines not all being applicable OD-016 units at those line numbers); **NOT-ASSESSED** (declared extension: NO-PROPOSAL, or AMBIGUOUS without a partner); **CONFLICT-WITH-REGISTER** (a claim ID in the new string is absent from or not unique in the register's 7-column entry tables, or a `[reg: ID; KIND; STATUS]` tag in the new string disagrees with the register's Kind or Status cells); **SOURCE-MISMATCH** (declared extension: the new string, or the pre-edit line, does not match a hash recorded in its source record, where one exists); otherwise **VERIFIED-AGAINST-SOURCE**.
Source hash comparisons: TR92/TR743 `correction_sha256` and `correction_old_sha256`; TR40 `proposed_wording_sha256` and `text_sha256`; S11 `old_sha256` against the current line; OD-016 `dispositions.csv` `sha256_line_before` against the current line (recorded as an observation; the line may legitimately have moved or changed, which is reported, not fixed); TR1125 the recorded line hash (rule R-1125). Every claim ID in each new string is listed with its current register Kind and Status. Conflicts are reported and not fixed.

## 7. Negative controls for the successor check (each must be rejected)

C1 an extra unapproved one-character edit; C2 one approved edit dropped; C3 one approved new string altered by one character; C4 one approved edit duplicated (the edited line inserted a second time); C5 a modified pre-file (one character on an unapproved line); C6 old and new swapped (PRE and POST exchanged); C7 the trailing newline removed from POST; C8 one approved line's edit applied to a different line as well. C0 is the positive control (current, dry-run), which must pass. Each control is also run with the hash checks (a) and (b) disabled (`--no-file-hash`), to show that the line-level checks (c)–(e) reject it independently; C5 and C6 are expected to be caught only by (a) or (a)+(b) in that mode, and this is recorded as such.

## 8. Existing pinning checkers (unchanged, run as they are)

`sim/lab/d2_report/foundfix-t1224-90a972/line_diff.py`, `sim/lab/d1_r25-t1227-9152cc/check_applied.py`, `sim/lab/known_defects_annex-t1230-774401/build.py`, and any other script under `sim/` found to contain the current head digest. Each runs on the current report and on a scratch root copy holding the dry-run report. Only summary lines are recorded. Any output files go to the scratch area. An expected failure on the dry-run copy is attributed to the specific pin that fails.

## 9. Invariants

The technical report, the claims register, the popular article and every file under `publication/2026-12/article-release/` are hashed at the start and at the end, and must be identical. Repository checks run on a scratch copy of the final tree and are recorded by summary line only.
