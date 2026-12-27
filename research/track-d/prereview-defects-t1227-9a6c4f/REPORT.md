# Pre-review known-defects ledger (task t1227-9a6c4f, 2026-12-27), revision 1

Author: Claude (research-author role). **UNREVIEWED in this revision.** This is read-only bookkeeping on text and provenance.
- No draft, register, checker, snapshot, mapping or value-map file was edited. The blocker probe edits only scratch copies.
- No status changes, and no owner decision is resolved.
- **This is not release clearance.**

**Scope (N3).** Every statement below concerns draft text, record provenance and checker/control bookkeeping at this snapshot. None concerns physics, any model class or the foundational hypothesis.
- "PRESENT" means only that a recorded string still occurs where the rule says. The lab has not re-judged the defect's substance here; that is the source record's own finding.
- "Blocked" means that an existing frozen check that passes now would fail. None of the probed checks belongs to the three mandatory checks (§3.6).

## 1. Question, success and failure conditions

Written before collection in `PREREG.md`, SHA-256 `ba1b3ab55e88819d18b9c8ef35165ab266636d39220e4277eb6fa7fb82f8d18c`. It was sealed at 2026-12-27T11:31:39Z, before any script existed (`PREREG.sha256.txt`). The seal is unchanged in this revision.

The question has three parts:
1. Which known defects, recorded by merged records dated 2026-12-21 or later, persist in the technical report (TR), the claims register (CR), the popular article (ART) and the Section 1/2/9 drafts?
2. Which open owner decision (OD) blocks each one?
3. Which could a correction-only task apply without owner action?

Success and failure are the TASK.json criteria, unchanged.

## 2. Method

**Corpus (PREREG P2).**
- 63 label-qualifying records: REPORT/PREREG files of track-d task directories dated t1221 or later, C2 r3, the docs/lab D1/D2/D3 summaries dated 12-21 or later, and RELEASE_INVENTORY_2026-12-26.
- The OD register: `owner-decisions.json` and `OWNER_DECISIONS.md`.
- Two disclosed supplementary string sources, used only for verbatim old/new strings: C2 r3 `PROPOSED_CORRECTIONS.md` and D2 r31 `edits.py`.
- Six target drafts and the article-checker control file.

All 74 files are hashed in PREREG P8.

**Items.** `items.json` holds the items curated by the author. Each item has:
- a source locator `path:line`, whose declared anchor substring both implementations verify on that line;
- a check-string spec;
- a severity (P4), an applicability class (P5) and an OD;
- since revision 1, also `od_basis` and `blocker_evidence`.

**Persistence (P6).** Exact `str.count` over the whole file and over the recorded line:
- count 0 → ABSENT;
- count above 1 → AMBIGUOUS;
- count 1 at the recorded line → PRESENT; count 1 elsewhere → MOVED.

A pure addition (the r31 header note) with a new-string count of 0 is PRESENT: the addition is still missing. Items recorded only as descriptions are NOT-STRING-CHECKABLE. Check strings the author chose from the target are flagged `author-anchor` (C33, S2-L53, R30-L369, OD013-G7). The R24-L1424 string is the recorded fragment truncated at the source's ellipsis, and is labelled as such.

**Blocker probe (revision 1, Amendment 2 B1).** `probe_checkers.py` works on a scratch copy of the tree. For each of the 37 string-checkable, non-ABSENT draft rows, plus 3 R30 candidates and 1 append proxy, it:
1. applies a probe edit;
2. runs 10 frozen checks before and after, plus a re-implementation of check_r33p rule Q10;
3. restores the file and verifies its SHA-256.

A check is a blocker only if it is a **LIVE-BLOCK**: it passes at baseline and fails after the edit.

**Amendments, both disclosed as written after collection.**
- `PREREG_AMENDMENT_1.md` adds class precedence and the label-hit adjudication.
- `PREREG_AMENDMENT_2.md` answers review findings F1–F8. It requires tested blockers, adds two non-correction values (`NOT-APPLICABLE-NO-CORRECTION`, `NOT-APPLICABLE-OPEN-QUESTION`), reclassifies 7 rows (table in B3) and adds live and distinct-location totals.

Neither amendment changes a severity level or the persistence rule.

## 3. Results [NUMERICAL_OBSERVATION; `python3 -I sim/lab/prereview_defects-t1227-9a6c4f/collect.py --root . --out data/lab/prereview_defects-t1227-9a6c4f`]

There are 50 items, all with a verified source locator. The full ledger is in `data/lab/prereview_defects-t1227-9a6c4f/ledger.csv`.
- 49 are **live**, meaning persistence is not ABSENT. R17-LOC106 is ABSENT: D2 r30 corrected it.
- The 38 live string-checked rows sit at **33 distinct text locations**. The five DIV rows DIV-1/3/4/5/6 are cross-document views of PC-02c/04a/08/01a/05a, at the same string and line.
- 11 more rows are description-only.
- So "50 items" is not "50 distinct defects".

| Severity | all | live | | Persistence | n | | Applicability | all | live |
|---|---|---|---|---|---|---|---|---|---|
| S1 | 3 | **2** | | PRESENT | 35 | | OD-BLOCKED | 28 | 27 |
| S2 | 10 | 10 | | MOVED | 1 | | CHECKER-BLOCKED-NO-OD | 17 | 17 |
| S3 | 25 | 25 | | ABSENT | 1 | | ALREADY-TARGETED | 0 | 0 |
| S4 | 12 | 12 | | AMBIGUOUS | 2 | | APPLICABLE-CORRECTION-ONLY | 2 | 2 (both conditional) |
| | | | | NOT-STRING-CHECKABLE | 11 | | NOT-APPLICABLE-NO-CORRECTION | 1 | 1 |
| | | | | | | | NOT-APPLICABLE-OPEN-QUESTION | 2 | 2 |

**Blocking ODs among live items.**
- OD-016: 24 items. 13 are named by OD-016 (the twelve r31 lines and the header note). 11 are blocked by mechanism, `od_basis` (§3.4).
- OD-011, OD-013 and OD-015: 1 item each.
- `none`: 22 items.

**Severity × persistence.**
- S1: 2 PRESENT, 1 ABSENT.
- S2: 9 PRESENT, 1 AMBIGUOUS.
- S3: 22 PRESENT, 3 NOT-STRING-CHECKABLE.
- S4: 2 PRESENT, 1 MOVED, 1 AMBIGUOUS, 8 NOT-STRING-CHECKABLE.

### 3.1 All S1 items

| Item | Persistence | Target | Defect (source wording) | Class / OD; tested blocker | Source |
|---|---|---|---|---|---|
| PC-08 | PRESENT (×1 at 676) | CR:676 (B4K-25 Claim) | "no purely imaginary eigenvalue with nonpositive Krein signature" omits "nonzero": "**The literal defect found by C2 r3 persists.**" | CHECKER-BLOCKED-NO-OD, none. LIVE-BLOCK: check_register.py (R14…R32 row snapshot of B4K-25) and D1 r25 check_applied.py ("PC-08 (deferred): old x0, new x1 (want 1, 0)") | D1 r25 REPORT:88 |
| S9-OPEN8 | PRESENT (×1 at 92) | S9:92 | `[[R:owner_decision_count:open=8]]` is a stale tally count presented as the register's current state; the live register has 12 open | CHECKER-BLOCKED-NO-OD, none (rev 0 said APPLICABLE; corrected, F1). LIVE-BLOCK: check_section9.py rule S3 ("bound number … does not match tally ('8')") and the Q10 S9 pin | RELEASE_INVENTORY_2026-12-26.md:8 |
| R17-LOC106 | **ABSENT** (×0) | TR:194/199 | Stale locator `CLAIMS_REGISTER.md:106`. D2 r30 records it as APPLIED-MODIFIED (r30 REPORT:37). | moot (not live). Listed only because a corpus record still names it | D1_R17_REPORT.md:29 |

### 3.2 All S2 items

| Item | Persistence | Target | Defect | Class / OD; tested blocker | Source |
|---|---|---|---|---|---|
| OD016-L440 | PRESENT | TR:440 | "no rigorous algebraic-error bound exists" despite the certified P1/S1 excesses | OD-BLOCKED, OD-016 (named) | D2_R31_REPORT.md:16, :62 |
| OD016-L445 | PRESENT | TR:445 | "Open: a rigorous bound on the algebraic error …" | idem | idem |
| OD016-L477 | PRESENT | TR:477 | "no algebraic error bound exists to compare them with (B6D-11)" | idem | idem |
| OD016-L683 | PRESENT | TR:683 | neither excess distinguishable from algebraic solver error | idem | idem |
| OD016-L793 | PRESENT | TR:793 | dependence on "solver error that is not bounded" | idem | idem |
| OD016-L1117 | PRESENT | TR:1117 | two-centre algebraic-error bound listed as open | idem | idem |
| DIV-1 | PRESENT (TR side) | TR:230 vs CR:1350 | the register note now cites (2.11)–(2.13) with the nondegeneracy premise; TR:230 still cites (2.12)–(2.13), unpinned | OD-BLOCKED, OD-016 (mechanism) | D1 r25 REPORT:133 |
| DIV-3 | PRESENT (CR side) | CR:675 vs ART:81, TR:268/1059 | the article discloses two sketches, its register source one | CHECKER-BLOCKED-NO-OD. LIVE-BLOCK: check_register.py | D1 r25 REPORT:138 |
| DIV-4 | PRESENT | CR:676 vs TR:269, ART:81 | the register lacks "nonzero"; the report and article have it (same text location as PC-08) | CHECKER-BLOCKED-NO-OD. LIVE-BLOCK: check_register.py | D1 r25 REPORT:142 |
| R24-L1424 | **AMBIGUOUS** (×3 in file, ×1 at 1424) | CR:1424 | r11/B6D-28 says "a rigorous algebraic-error bound … remain open" with no certificate qualification; the prepared r24 note was not applied | **APPLICABLE-CORRECTION-ONLY (conditional)**. No tested check newly fails; the recorded blocker (Q10 register pin) already fails at baseline (§3.4) | D1_R24_REPORT.md:13 |

The AMBIGUOUS verdict for R24-L1424 comes from truncating the recorded fragment at its ellipsis. The phrase also occurs at CR:1125 and CR:1161. The recorded line 1424 holds it once.

**Severity split of the OD-016 set (author reading, disclosed).** D2 r31 says the twelve lines "still contradict, or fail to qualify against" the certificates, and names two groups:
- the "excess sentences" 440/445/477/683/793/1117, rated S2;
- the others, 682/814/843/1107/1115/1118, rated S3.

The record does not label each line separately, so this split is my mapping.

### 3.3 Other notable rows

- **Other OD-016 rows.** All PRESENT: the six S3 lines and the header note (`OD016-HDR`, addition missing).
- **`OD016-RESTATE` (S4).** Records the D2 r32/r33-prep finding that the held `edits.py` texts predate the stage 5a/5b certificates and must be restated before use.
- **Deferred C2 r3 proposals.** All 4 register and all 8 report proposals are PRESENT, each ×1 at its recorded line with new-string count 0.
- **AMBIGUOUS:** `OD013-G7`. Its author anchor occurs at TR:1008 and TR:1033.
- **MOVED:** `OD015-6eR1`, now at TR:1004 instead of 1003.
- **S2-L53.** Reclassified to CHECKER-BLOCKED-NO-OD (secondary ALREADY-TARGETED). LIVE-BLOCK: s1s2fix `line_diff.py` rule D1 ("S2:53 changed but is neither a finding line nor …") and the Q10 S2 pin.
- **Checker and control defects (S4, CHECKER-BLOCKED-NO-OD, not probe-testable).** The fix would itself be an edit to, or a successor of, a frozen check: the D1 r25 i-flag control, the undetected r7-note revert, the stale section checkers and value maps, the 12-22 hash pins in the S1/S2 checkers, the stale section-1 adjudications, the `check_r19.py` line windows and the unrebuildable r24/r25 checker bases. C33 is named by OD-011.

### 3.4 Correction-only applicability (the question's third part) [NUMERICAL_OBSERVATION from `probe_checkers.py`; DERIVATION for the class]

**Probe baseline** (`checker_probe_baseline.txt`):
- PASS: check_register, foundfix `line_diff.py`, s1s2fix `line_diff.py`, check_section9, check_foundation_current, D1 r25 check_applied.
- Already FAIL: check_r31, check_section1, check_section2, check_r32.
- Q10 logic: OK for TR, S1, S2 and S9; DIFFERS (stale pin) for CR, ART and REFERENCES. Review finding F2 is confirmed: Q10 does not currently block register edits.

**Answer.** Under the revised, tested rule, **no live defect is a known correction that can be applied without owner action unconditionally.** Two rows are APPLICABLE-CORRECTION-ONLY only under conditions:
- **R24-L1424 (S2)** and **R24-L710 (S3).**
  - D1 r24 prepared the correction text (`data/lab/d1_r24_b6dnotes-t1226-0cb2e7/r24_block_proposed.md`, two note rows), but its sealed application rule deferred it. The only conflict D1 r24 found was check_r33p Q10, which now already fails for the register because D1 r25 and others edited it later.
  - In the probe, neither a marker edit at CR:1424 nor an end-of-file append (a proxy for appending the note rows) makes any tested check newly fail.
  - Conditions: (i) D1 r24's own K1–K14 checker (`check_r24.py --pre …`) was not re-run against the current register; (ii) the prepared block quotes `TECHNICAL_REPORT.md:378` and must still match; (iii) D1 r24 asked the owner whether the Q10 pin may be superseded. That question has no OD entry, so it is not OD-BLOCKED under P5, but the owner may consider it binding. The tested check set is not exhaustive.

**Everything else that is live and has a correction is blocked:**
- **TR rows** (OD-016 named or by mechanism). Every probed TR edit is a LIVE-BLOCK for foundfix `line_diff.py` (the OD-016 subject), D1 r25 `check_applied.py` and the Q10 TR pin. It also adds failures to check_r31 C1 and check_r32 R4.
  - Review finding F7 holds. OD-016 names only the r31 lines and header note, and its option A ("successor check for the r31-deferred edits") as worded may not unblock the 11 by-mechanism rows: PC-01b…07a, DIV-1, R30-L369, OD013-G7's TR side and OD015-6eR1's TR side.
  - D1 r25 `check_applied.py` pins the whole TR to its pre-task hash, so a successor for `line_diff.py` alone would not suffice.
- **Register Claim-cell rows** (PC-01a/04a/05a/08, DIV-3…6). LIVE-BLOCK under check_register.py R14/R17/R19/R23/R32, and for the PC rows also under D1 r25 `check_applied.py`. No OD covers either check.
- **S9-OPEN8 and S2-L53.** Section-checker and hash-pin LIVE-BLOCKs, as above. No OD covers them.
- **DIV-2** needs no correction. **R30-PROPAGATION** and **R24-F4** are open questions.

### 3.5 R30-PROPAGATION search (review F3) [NUMERICAL_OBSERVATION; `r30_propagation_search.csv`]

The string-searchable stale statements that D2 r30 corrected in TR (r30 REPORT:71) are `[unreg: U-1]`, `CLAIMS_REGISTER.md:106` and "non-symmetric eigensolver". Searched over the six drafts:

| String | Hits outside TR | Probe |
|---|---|---|
| `[unreg: U-1]` | SECTION2_DRAFT.md:68 (×1), the statement that §3.1/§3.2 cite the field equations as `[unreg: U-1]`. TR now has 0 occurrences (r30 replaced the tag) | LIVE-BLOCK: s1s2fix line_diff D1, Q10 S2 pin |
| `CLAIMS_REGISTER.md:106` | none | — |
| "non-symmetric eigensolver" | CLAIMS_REGISTER.md:602 (B4S-05 row) and :989 (the r3 note on B4S-05) | :602 LIVE-BLOCK check_register; :989 no tested check fires |

These are **candidates, not ledger items**: they are not corpus-recorded defects (sealed P3).
- S2:68 is very likely stale, because TR no longer carries the tag. This was first pointed out by the reviewer.
- CR:602/989 may be legitimate. The r3 note at :989 is itself the supersession note r30 relied on, and the row at :602 is historical text qualified by that note. Reviewer judgement is needed.

The stage-2b-only box and $h$ lists are not string-searchable and were not searched.

### 3.6 What "blocked" means here

None of the probed checks is part of `make verify`, `make replay-check` or `make stage0-verify`. The block is the lab precedent (D1 r25 §4.2, D1 r24) that a correction task may not make an existing frozen check fail. Whether that precedent binds future correction tasks is an owner matter, and it is not decided here.

## 4. Independent check, controls, determinism [NUMERICAL_OBSERVATION]

- **Independent verifier.** `verify_independent.py` shares no code with the collector. It parses `edits.py` with `tokenize` (the collector uses `ast`), parses PC strings by delimiter scanning, and counts with `re.finditer`. On all 50 rows it compares the persistence-bearing columns, including the check-string SHA-256: **`RESULT: AGREE (every row, every compared column)`** (`agreement.txt`). The revision-1 columns `applicability`, `od_basis` and `blocker_evidence` are author classifications and are not independently recomputed. Their evidence is `checker_probe.csv`.
- **Controls.** `run_controls.py` (`controls.csv`) runs each control on a fresh scratch copy, and both implementations agree:
  - (a) PC-08 old string altered → ABSENT;
  - (b) a line inserted before TR:440 → MOVED;
  - (c) the S9 old string duplicated → AMBIGUOUS;
  - (d) `docs/lab/D2_R31_REPORT.md` removed → collector exit 2 with `MISSING-ITEM` lines;
  - baseline → PRESENT.
  - **CONTROLS: 5 of 5 as expected.** It now creates its `--out` directory (F8).
- **Probe controls.** The probe's discrimination is shown by its own contrasts: the same file and same check give LIVE-BLOCK for some edits and NOT-TRIGGERED for others (CR:676 vs CR:1424; CR:602 vs CR:989). Every probed file is restored and its hash re-asserted.
- **Determinism.** Two full runs (data directory and `$LAB_SCRATCH/run2`, with a fresh probe tree) are byte-identical for all 10 outputs (`run1_run2_cmp.txt`).
- **Input hashes.** All 74 inputs are SAME-AS-SEAL, and the PREREG seal re-verifies. `input_hashes_start.txt` and `input_hashes_end.txt` are identical. The item spec hash changed between revision 0 and revision 1 because of Amendment 2. Both files record the revision-1 hash.

## 5. Label-hit adjudication

All 182 hits have a disposition (`label_hits.csv`; `NOT-ADJUDICATED 0`):

| Disposition | Hits |
|---|---|
| ITEM-SOURCE | 17 |
| SUPPORTS (an existing item) | 71 |
| PROCEDURAL | 73 |
| RESOLVED-IN-RECORD | 19 |
| NOT-DRAFT-DEFECT | 2 |

These are the author's single reading, not machine-checked semantics. This revision does not change them.

## 6. Limitations and negative results

- **Completeness is bounded by the label regex and the sealed corpus.** The R30 search shows that defects implied by the corpus but not recorded as items exist (S2:68).
- **Item curation, severity and class are the author's judgement.** That includes the S2/S3 split of the OD-016 set and the S1 rating of the S9 count.
- **The blocker probe covers 10 checks plus Q10 logic, not every frozen check in the tree.** Several register-referencing checks already fail at baseline, or need task-specific arguments (`check_r24.py`, `check_r25.py`, D1 r24 `check_r24.py`, `check_r33p.py` itself). Those were not run.
- **Marker edits are proxies.** A real correction could trigger checks that a marker edit does not, especially numeric-token rules. For the R24 rows this is condition (i) in §3.4.
- **11 items are NOT-STRING-CHECKABLE.** Their persistence is unverified; they are not verified ABSENT.
- **Four check strings are author anchors.** Their verdict shows only that the anchor text is still there.
- **AMBIGUOUS rows are left unresolved** (R24-L1424, OD013-G7).
- **A fix in other wording is not detected.** The ledger cannot tell whether a defect was fixed by wording other than the recorded new string.
- **Revision 0 asserted untested blockers.** It wrongly called S9-OPEN8 correction-only and cited a stale Q10 pin for the register. Both are corrected here after review.

## 7. Model-assumptions register (neutrality standard §3)

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | none; no model is introduced or assessed | NOT APPLICABLE | — |
| Mathematical model | exact-substring counting over UTF-8 text; checker pass/fail before and after a probe edit | COMPUTATIONAL | PREREG P6; Amendment 2 B1 |
| Discretization / regulator / boundary | none | NOT APPLICABLE | — |
| Other numerical choices | line split on `\n`; `str.count` vs `re.finditer`; marker-edit proxy for corrections without recorded text | COMPUTATIONAL | collect.py, verify_independent.py, probe_checkers.py |
| Excitation ladder X0–X5 | not applicable | NOT APPLICABLE | — |
| Geometric facets | not applicable | NOT APPLICABLE | — |
| Result type | bookkeeping inventory | | |
| Scope sentence (N3) | "This ledger holds for the 74 hashed files at this snapshot under PREREG P2–P6 and Amendments 1–2, with blockers tested against the named checks only. It says nothing about physics, any model or the foundational hypothesis." | | |

## 8. Mandatory checks (scratch copy of the final revision-1 tree)

The summary lines are in §10. All three passed.

## 9. Operational notes (disclosed)

- **Seal.** The first seal attempt (11:31:08Z) was hit by a blocked here-document and was overwritten and re-sealed at 11:31:39Z, before any script existed.
- **First run.** The first collector run (11:36Z) had 46 items and 169 unadjudicated hits. Amendment 1 followed it.
- **Revision 1.** Done after review, and disclosed in Amendment 2. Its changes:
  - items.json: classes, `od_basis`, `blocker`, and the R24-L1424 origin label;
  - collect.py: new columns and live/distinct totals;
  - run_controls.py: mkdir;
  - new: probe_checkers.py.

## 10. Response to review (revision 1)

| Finding | Disposition |
|---|---|
| F1 S9-OPEN8 class | Fixed. Reproduced: check_section9 S3 and Q10 S9 are LIVE-BLOCKs. Reclassified CHECKER-BLOCKED-NO-OD (Amendment 2 B3). |
| F2 untested blockers, stale Q10 | Fixed. Every probe-testable row now has a tested `blocker_evidence`. Q10 is stale for CR, ART and REFERENCES. Re-examining R24-L1424/L710 made them conditional APPLICABLE-CORRECTION-ONLY. |
| F3 R30-PROPAGATION, DIV-2 | Fixed. Search run (§3.5); S2:68 and CR:602/989 reported as candidates. Both rows now carry non-correction values. |
| F4 duplicated locations | Fixed. 33 distinct live text locations reported; DIV rows explained. |
| F5 live counts | Fixed. Live column and totals added; S1 live = 2, OD-016 live = 24. |
| F6 truncated origin | Fixed. Labelled "recorded (truncated at ellipsis …)". |
| F7 OD-016 by mechanism | Fixed. `od_basis` column added; §3.4 notes option A's wording and the extra check_applied pin. |
| F8 run_controls mkdir | Fixed. |

Mandatory checks ran on a scratch copy (`$LAB_SCRATCH/final`) of the revision-1 tree, taken after every data, script and summary file was final. Only this REPORT's §10 lines were edited afterwards, which is Markdown only.
- `make verify`: `SUMMARY: 30 passed, 0 failed` (exit 0)
- `make replay-check`: `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`; `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed`; `--self-test-fail` exited with status 1 as required (exit 0)
- `make stage0-verify`: VERIFIED OK, both optimization levels (exit 0)
