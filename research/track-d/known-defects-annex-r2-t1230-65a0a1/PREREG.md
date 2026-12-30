# PREREG — Known-defects annex successor r2 (task t1230-65a0a1)

**Status:** sealed before any re-adjudication. Its SHA-256 is in `PREREG.sha256.txt`. Seal time (UTC) is stated there. Any rule added after the seal goes in a dated, separately hashed addendum. No earlier threshold or verdict is changed.

**Scope (N3).** This is bookkeeping about draft text and its provenance only. Nothing here bears on physics, on any model class, or on the foundational hypothesis.

## 1. Question

Do the defective units found by the seeded READY-row spot audit (t1230-2578fc: TR-03, ART-02, ART-04, ART-05) and the article PROVENANCE-tag census (t1230-f68ff6: P24, P25, P33) still appear in the current drafts? Do they hold up under an independent re-adjudication against the primary target each sentence cites? Do the two audits agree where their units overlap?

## 2. What the author read before sealing (non-blindness disclosure)

Read: `AGENTS.md`, the neutrality standard, `.lab/TASK.json`, `.lab/LIMITS.json`. Also read: the **header lines** of the CSVs of the four source records; both `outcome.txt` files (these list each unit's recorded verdict class and the census borderline set, so **the source verdict classes were known before sealing**); the `sample.csv` rows of TR-03, ART-02, ART-04 and ART-05 (sentence text, row id, line); the `units.csv` rows of P02, P08, P13, P16, P24, P25, P29, P32 and P33 (sentence, line, cited target path); the verdict-definition tables of both source PREREGs (2578fc PREREG.md lines 104–110, f68ff6 PREREG.md lines 50–72); and the `readiness_class`, `blocker`, `od_*` and `unresolved_defects` fields of matrix rows TR:36:3, ART:preamble, ART:95:8 and ART:123:10.

Not read before sealing: any `rationale`, `register_quotes`, `primary_quotes`, `target_quotes`, `proposed_wording`, `advisory_wording` or `cross_ref` cell; either source `REPORT.md`; the spot audit's `PREREG_ADDENDUM_R1.md`; the t1230-774401 `ANNEX.md`, `items.csv` and `REPORT.md`; and every primary target. The re-adjudication is therefore **not blind** to the source verdict classes. It is blind to the source rationales only until each unit's own verdict has been recorded in scratch (§6).

Independence: the author is a fresh Claude session. Relative to the Antigravity-authored spot audit this is cross-provider. Relative to the Claude-authored census and drafts it is same-provider.

## 3. Units and mechanical de-duplication

The seven source units are TR-03, ART-02, ART-04, ART-05 (spot audit, text = `sample.csv:sentence_text`) and P24, P25, P33 (census, text = `units.csv:sentence`). Each unit's text is searched as an exact substring in its current draft (`TECHNICAL_REPORT.md` for TR, `POPULAR_SCIENCE_ARTICLE.md` for ART and P). The **location key** is `(draft file, 1-based line of the hit)`. Units with the same key are one distinct location. Expected: 5 locations (TR:40, ART:9, ART:99, ART:103, ART:125). The build script computes this. It does not assume it.

Every source-record locator (`file:unit_id` row, column) must resolve to an existing row. Otherwise the run fails.

## 4. Persistence (per unit, then per location)

- `PRESENT`: exact text found exactly once, at the recorded line.
- `MOVED`: exact text found exactly once, at a different line.
- `ABSENT`: exact text not found.
- `AMBIGUOUS`: exact text found more than once.

The defective text's SHA-256 is computed over its UTF-8 bytes with no trailing newline. It is compared with the recorded `sentence_sha256` where the source records one.

## 5. Re-adjudication rule (sealed)

**Primary cited target.** This is the file the sentence itself names, either in its `[PROVENANCE: …]` tag or as an explicit repository path in the sentence text. If the sentence names no path but names task or audit ids (for example an editorial preamble), the primary targets are the repository records whose directory name carries that id. They are located by a directory-name match scoped to `research/`, `data/lab/` and `docs/`, and the match is recorded. If no such record exists in the snapshot, the claim it carries is `NOT-DETERMINED` for that clause (reason: target absent from snapshot). It is **not** `ERROR-FOUND`, unless another cited target contradicts it.

**Categories.** Only these five are allowed, with the census PREREG definitions (f68ff6 PREREG.md lines 50–54), because those definitions are target-based:

| Verdict | Defective? | Definition (restated) |
|---|---|---|
| `CONSISTENT` | No | Supported by the cited target. No contradiction. No omission of a qualification the target makes mandatory. |
| `NEEDS-REWORDING` | No | Not contradicted and omits no mandatory qualification, but has minor imprecision, paraphrase drift, or an imprecise locator. |
| `MISSING-PREMISE` | Yes | Omits a qualification, condition or scope restriction that the cited target states and that materially narrows the sentence. |
| `ERROR-FOUND` | Yes | Contradicted by the cited target, or the cited target contains no support for the sentence's main proposition, or the target path does not exist. |
| `NOT-DETERMINED` | No (reported separately) | Cannot be adjudicated from the snapshot. Reason stated. |

Multi-clause rule: each clause is judged separately, and the location verdict is the worst clause verdict (ERROR-FOUND > MISSING-PREMISE > NOT-DETERMINED > NEEDS-REWORDING > CONSISTENT). Serbian sources: a faithful paraphrase counts as support.

**Evidence.** Every verdict cites at least one quote `path:line|quote`, where the quote is a non-empty verbatim substring of that line. A claim of absence ("the target contains no X") is recorded as a search string with its expected hit count (`path|string|0`), and the script checks it mechanically.

**Borderline.** A location is `borderline` if the author judges that its verdict could reasonably fall into an adjacent class, or if any source record marks the unit borderline (census `borderline=yes`). TR-03 is treated as borderline by task instruction. For a borderline location both readings are reported: the re-adjudication verdict and the adjacent reading. The effect of each reading on the row class is shown.

## 6. Order of work

1. For each location, read the primary target and record the verdict, quotes and borderline flag in scratch (`$LAB_SCRATCH/blind_verdicts.txt`, with a timestamp), **before** reading that unit's source rationale columns.
2. Only then read the source rationale, proposed-wording and cross-ref cells. Copy proposed wording verbatim. The re-adjudication verdict is not revised after this point. A disagreement is reported beside the source verdict, not resolved.

## 7. Concordance

For each overlapping location (expected ART:99 = P24 + ART-04, and ART:125 = P33 + ART-02):
- `class_agreement` = `AGREE` if both recorded verdicts are identical, else `DISAGREE`.
- `defectiveness_agreement` = `AGREE` if both are defective or both are non-defective, else `DISAGREE`.
- The re-adjudication is compared with each source audit in the same two ways.

Disagreements are reported, not resolved. No source verdict is changed.

## 8. Readiness-row class changes

Rows are those of `data/lab/readiness_matrix_successor-t1230-5670ee/matrix.csv` whose `[line_start, line_end]` contains a location's current line. For a row whose recorded class is `READY-*`:
- **Proposed class (conservative):** `BLOCKED-BY-LIVE-ERROR` if any location in the row is live (`PRESENT`/`MOVED`) and at least one of {re-adjudication, any source audit} reads it `ERROR-FOUND` or `MISSING-PREMISE`. Otherwise the class is unchanged.
- Also reported: the class under the re-adjudication reading alone, under the source-audit reading alone, and under every borderline alternative reading.
- `BLOCKED-BY-LIVE-ERROR` is used because it is the existing 12-30 matrix class name for rows carrying live ERROR-FOUND/MISSING-PREMISE defects. The 12-30 matrix rule set is **not** re-run. The change is a proposal only and is applied to no file.

## 9. Proposed wording and gating

The proposed wording is copied verbatim from the source record cell (2578fc `verdicts.csv:proposed_wording`, f68ff6 `verdicts.csv:advisory_wording`), with locator `file#unit_id:column`. No new correction text is written. The script checks that each copied wording occurs byte-for-byte in its cited record cell.

Gating is taken first as recorded: the matrix row fields `blocker`, `od_section_blocks` and `od_id_blocks`, plus `OD-\d+` or `checker:` tokens in the unit's source-record cells. If nothing is recorded, gating is `NONE-RECORDED-IN-INPUTS`. This is reported as an open question, and no gate is invented.

## 10. Non-blocking list

P02, P08, P13, P16, P29 and P32 (census NEEDS-REWORDING) get a persistence check only, with no re-adjudication.

## 11. Outputs, controls and determinism

`sim/lab/known_defects_annex_r2-t1230-65a0a1/run_all.sh` builds every CSV under `data/lab/known_defects_annex_r2-t1230-65a0a1/` twice, into two scratch directories, compares the two byte for byte (`run_compare.log`), and then installs one copy. The quote checker must accept the committed outputs and reject these four negative controls: (a) a mutated quote, (b) a wrong line number, (c) a missing locator, and (d) a correction text found in no record. Any control that is accepted, or any mismatch between the two builds, is a failure (exit 1).

## 12. Success and failure

Success means: all 7 units are mapped; every locator resolves; every location has a persistence verdict and a re-adjudication verdict with machine-checked quotes; both concordances are reported; borderline readings are reported; the two builds are byte-identical; all controls are rejected; and the input hashes at start equal those at end. Failure means any of the task's failure criteria. A failure is reported, not repaired by changing rules.
