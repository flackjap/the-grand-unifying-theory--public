# REPORT: publication-readiness matrix and release-blocker list (task t1229-1678d3), revision 3

Author: Claude (research author), 2026-12-29.

**Rules.**

| File | Seal (UTC) | Status |
|---|---|---|
| `PREREG.md` | 07:58:53Z, SHA-256 `c6496de6…e513` | pre-registered |
| `PREREG_ADDENDUM_1.md` | 07:59:37Z | pre-collection |
| `PREREG_ADDENDUM_2.md` | 08:03:48Z | **post-collection**, sensitivity only |
| `PREREG_ADDENDUM_3.md` | 08:22:37Z, SHA-256 `4c52c7b6…8038` | **post-collection** (revision 1, after review F1–F5) |
| `PREREG_ADDENDUM_4.md` | 08:40:05Z, SHA-256 `176cba11…b9ee` | **post-collection** (revision 2, after the revision-1 review F1–F3; sealed before any revision-2 script change) |
| `PREREG_ADDENDUM_5.md` | 08:56:30Z, SHA-256 `99d7e750…eed5` | **post-collection** (revision 3, after the revision-2 review F1–F3; sealed before any revision-3 script change; changes no class rule) |

[MODEL_ASSUMPTION, procedural] The governing classes follow Addendum 4; Addendum 5 changes one display column, adds one annotation file and adds fail-visible validation, and changes no class rule. They are **not pre-registered results**. `rule_comparison.csv` publishes the classes under the sealed rules (`class_prereg_a1`), the Addendum-2 variant (`class_a2_variant`), the revision-1 rules (`class_a3_rev1`, which reproduces the submitted revision-1 matrix in all 110 rows) and the governing classes (`class_a4_governing`). The snapshot cannot itself prove the order in which seals and runs happened; the seal times are as recorded.

Outputs: `data/lab/readiness_matrix-t1229-1678d3/`. Code: `sim/lab/readiness_matrix-t1229-1678d3/`. Reproduce with `sh sim/lab/readiness_matrix-t1229-1678d3/run_all.sh` from the repository root; it exits 1 if any check fails.

**Scope (N3).** [MODEL_ASSUMPTION] This is bookkeeping of draft text, provenance and review records at this snapshot, for the 93 files hashed in `input_hashes_start.txt` under the stated rules. It says nothing about physics, any model or the foundational Dynamic-Space Hypothesis.

**This matrix is not release clearance.** It changes no review status and resolves no owner decision. A `READY-…` class is only a label under the rubric. The owner-decision (OD) blockers and the checker blockers are the owner's to resolve.

## 0a. Revision 3: response to the revision-2 review (F1–F3)

All three findings are accepted. The rules are in `PREREG_ADDENDUM_5.md`, sealed at 08:56:30Z, before any revision-3 script change. No readiness class changes: `rule_comparison.csv` and `totals.csv` are byte-identical to revision 2, and so is `items.csv`.

| Finding | Disposition | Where |
|---|---|---|
| F1: the tagged-only read t1217-d9fe6b was credited to article sections in which it graded no sentence | **Fixed** (Addendum 5 D1). [NUMERICAL_OBSERVATION; `run_all.sh` → `matrix.csv`, `section_reads.csv`] The t1217-d9fe6b read is now attributed only to article rows that have at least one row in its `verdicts.csv`, matched on the exact section title. It covers 10 of the 13 rows. `ART:11:1`, `ART:21:2` and `ART:123:10` (12/0, 12/0 and 5/0 sentences/verdicts) no longer show it. They keep the `FULL-BODY` read t1223-e46c1c, so their class (READY-AS-LABELLED) is unchanged. Under Addendum 4 C1 a TAGGED-ONLY read already had no rubric effect. `sentences.csv` and `verdicts.csv` are now hashed inputs. The independent tally recomputes the attribution set and agrees. Control **NC11** deletes the section-3 verdicts in a copy, and `ART:29:3` then loses the attribution. | `matrix.csv` `section_xp_read`; `section_reads.csv` `rows_attributed`; `controls.log` NC11 |
| F2: the summary said persistence of N4-U084/U085 could not be determined, although the current text supplies both named premises | **Fixed** (Addendum 5 D2). The sealed mechanical result is kept: both items stay `UNRESOLVED-PERSISTENCE`, `confirmed_live = no`, and the blocker counts are unchanged. [NUMERICAL_OBSERVATION; `run_all.sh` → `content_checks.csv`] A separately disclosed exact-substring comparison uses tokens fixed in Addendum 5 from the omissions named at `units.csv:85` and `:86`. All 4 U084 tokens (`max_iter=5000`, `all 140 solves`, `1e-11`, `1e-13`) are present on TR:378. All 3 U085 tokens (`X1 existence`, `radial ansatz`, `no static two-body solution exists`) are present on TR:379. Result: `ALL-NAMED-TOKENS-PRESENT` for both, shown in the new `blockers.csv` column `content_check`. [DERIVATION; premises: `content_checks.csv`, `units.csv:85`] The omissions the historical audit named are addressed in the current text. What remains for U084 is the review-status dependency that the record itself names, `OD-007 (B6D-09 stays UNREVIEWED while t1210-ec4131 review text is withheld)`. That is not evidence that the premise is missing. U085 records no dependency. No cross-provider fidelity verdict covers the new wording of either line. Control **NC12** removes one token in a copy and turns U084 to `TOKENS-MISSING`. | `content_checks.csv`; `blockers.csv` `content_check`; §2.4 |
| F3: the same-provider exclusion of t1227-31ebee was hard-coded, unhashed and not validated | **Fixed** (Addendum 5 D3). Each excluded task has a stated premise, which is checked against its highest-revision record: t1227-31ebee needs `independence = same-provider`; t1228-9fb17b needs `accept` and `cross-provider`. If a premise fails, the run stops with a structural error (exit 3). `verdict_sources.csv` now gives the locator `docs/research/review-records/t1227-31ebee/r0-claude-inv727.json:11`. The record is a hashed input (93 files, up from 90). Control **NC13** repeats the reviewer's mutation (`independence` → `cross-provider`): the primary exits 3 with `STRUCTURAL: A5 D3: exclusion premise of t1227-31ebee fails`. | `verdict_sources.csv`; `controls.log` NC13 |

A correction not raised by the review: revisions 1 and 2 labelled the technical-report column "92 rows". [NUMERICAL_OBSERVATION; `matrix.csv` grouped by `doc`] The technical report has **94** heading rows; 94 + 3 drafts + 13 article rows = 110. The class counts were always correct and summed to 94. Only the label was wrong, and it is now fixed here and in the summary page.

A second correction not raised by the review: in revision 2, the two `t1228-9fb17b` record paths in `input_hashes_*.txt` carried a `./` prefix, because one glob result was not normalized. The files were hashed correctly, and the revision-2 count of 90 distinct files stands. Revision 3 normalizes every manifest path. [NUMERICAL_OBSERVATION; `run_all.sh`] The manifest has 93 entries: no `./` prefix and no duplicates.

## 0. Revision 2: response to the review (F1–F3) (historical)

| Finding | Disposition | Where |
|---|---|---|
| F1: the numerical replay t1222-755f26 got section-read credit; tagged-only article audits were not distinguished | **Fixed.** t1222-755f26 is no longer a section read. Its per-entry findings are shown in a new column `numerical_corroboration`, which has no rubric effect. Each read now carries a `read_kind`. t1217-d9fe6b is `TAGGED-ONLY`, by its PREREG ("Every register-tagged sentence"). t1223-e46c1c is `FULL-BODY` ("both tagged and untagged body sentences"). Every other read is `SECTION`. READY-AS-LABELLED now needs a `SECTION` or `FULL-BODY` read. Result: `## 6.` (TR:589) goes from READY-AS-LABELLED to READY-WITH-DISCLOSED-LIMITATION, as the reviewer's control showed. The 8 §6 rows now have no read. The ART rows keep their `FULL-BODY` read. Control NC10 removes the FULL-BODY token, and every ART READY-AS-LABELLED row then drops (5 → 0). | Addendum 4 C1; `matrix.csv` `section_xp_read`, `numerical_corroboration` |
| F2: the verdict corpus omitted qualifying post-12-21 audits | **Fixed.** Inclusion rule: dated t1221 or later, final record accept + cross-provider + integrated, and a per-claim, per-unit or per-sentence verdict file. Six sources were added (N1 t1221-0513dd, N2 t1223-96f0ef, N3 t1223-e46c1c, N4 t1224-7274e3, N5 t1224-9232a3, N6 t1224-887bd5), plus t1222-755f26 as numerical corroboration. Exclusions are listed with reasons in `verdict_sources.csv`. Raw verdicts are normalized to tiers (Addendum 4 C2). Each item gets a persistence check by text, unit hash, file hash or proposed wording, with UNRESOLVED as the fallback. Trivial verdicts are kept as well, so `worst_live_verdict` now shows, for example, `OK(OK)@…/verdicts.csv:10` for `ART:preamble` (S001). §3.10's U054 FAITHFUL is UNRESOLVED-PERSISTENCE, because t1224-7274e3 records no text or unit hash and the TR file hash has changed. Its worst live verdict therefore stays `none`, and `items.csv` shows why. U084 and U085 (MISSING-PREMISE) are UNRESOLVED-PERSISTENCE and listed as unresolved blockers. Absent historical defects are listed in the new column `historical_nonlive`. | Addendum 4 C2; `items.csv`; `verdict_sources.csv`; `blockers.csv` |
| F3: the absence claim was too broad; the register's additive qualification was not shown | **Fixed.** `corrections.csv` records the accepted correction t1228-9fb17b (`r1-codex-inv747.json`). It also records the applied article text it quotes (`…t1228-9fb17b/REPORT.md:102`) and the additive register note (`CLAIMS_REGISTER.md:1532`). ART-S2 stays ABSENT. The claim is now restricted: no **standalone verdict in the enumerated corpus** covers the replacement sentence, but the accepted correction record quotes it and states its support. C1N-04-CELL stays PRESENT at cell level, with the unchanged Claim cell and UNREVIEWED status. The `register_or_correction_note` field and the blocker row state that the note at REG:1532 supplies the missing premise. "Cell unchanged" and "qualification missing from the register" are now distinct statements. | Addendum 4 C3; `corrections.csv`; `items.csv`; `blockers.csv` |

## 1. Question and conditions

[MODEL_ASSUMPTION, procedural; fixed in PREREG §§1–7 before the runs] For each manuscript section, the questions are:
- the review partition of its cited claims;
- whether a section-level cross-provider read exists;
- which defects remain live;
- what blocks each live defect;
- which rows would be blocked at the unchanged standard.

The success conditions are:
- sealed rules exist before the scripts;
- every row is classified;
- the independent tally AGREEs;
- every control is detected;
- two runs are byte-identical;
- the input hashes are unchanged.

## 2. Results

### 2.1 Run integrity

- [NUMERICAL_OBSERVATION; `sh sim/lab/readiness_matrix-t1229-1678d3/run_all.sh`, exit 0] The independent tally `tally.py` shares no code with the primary. It AGREEs on **all 110 rows** (partition counts and spans) and **all 792 items** (persistence of every ledger and verdict item, trivial ones included), with 0 disagreements (`independent_tally.csv`, last line). For the Addendum-4 sources it uses its own overlapping-regex scan, bisect line location and byte-window hashing.
- [NUMERICAL_OBSERVATION; same command] **15 of 15 controls were detected** (`controls.log`): NC1–NC6 and NC3b as sealed, NC7a, NC7b and NC8 from Addendum 3, NC9 and NC10 from Addendum 4, and NC11–NC13 from Addendum 5 (revision 3). In revision 3 the tally also recomputes the D1 attribution set (10 rows) and the 7 D2 token results, and it AGREEs on all of them. In revision 2 the NC2 parser was adapted to the Addendum-4 output format `<tier>(<raw>)@<record line>`. Its criterion is unchanged: the row's worst verdict is ERROR-FOUND from V2. The first run with the old parser reported NC2 as MISSED, and the log line showed `worst=ERROR-FOUND(ERROR-FOUND)@…c1n01…:2`. The format change is the only reason for that miss.
- [NUMERICAL_OBSERVATION; `run_all.sh` run twice, with `diff -r` between a scratch copy of the first output directory and the second: `ALL-FILES-IDENTICAL`] Run 1 and run 2 are IDENTICAL for all 12 output CSVs (`run_compare.log`). The input manifest, 93 files in revision 3, is unchanged from start to end. All six seals verify. Revision 3 ran `run_all.sh` twice, and `diff -r` between a scratch copy of the first invocation's output directory and the second gave `ALL-FILES-IDENTICAL`.
- [operational] The mandatory repository checks were **not re-run in revisions 2 and 3**. Only files under the task's scope paths changed, and none of the checks reads them. The revision-0 scratch-copy summaries were: `make verify` 30 passed, 0 failed; `make replay-check` 82 passed, 0 failed; `make stage0-verify` VERIFIED OK at both optimization levels. The reviewer reproduced all three in revision 1. The runner runs them at integration.

### 2.2 Totals per manuscript and class (governing, Addendum 4)

[NUMERICAL_OBSERVATION; `run_all.sh` → `matrix.csv`, `totals.csv`]

| Class | TR (94 rows) | S1/S2/S9 drafts (3) | ART (13) |
|---|---|---|---|
| BLOCKED-BY-LIVE-ERROR | 18 | 1 (S9) | 3 (§4, §6, §9) |
| BLOCKED-BY-OWNER-DECISION | 37 | 1 (S2) | 3 (§5, §7, "What this draft does not yet support") |
| BLOCKED-BY-FROZEN-CHECKER-NO-OD | 0 | 0 | 2 (§3, Conclusions) |
| NOT-DETERMINED | 5 (§§3.11, 4.8, 4.14, 4.20, 7.5) | 1 (S1) | 0 |
| READY-WITH-DISCLOSED-LIMITATION | 30 | 0 | 0 |
| READY-AS-LABELLED | 4 (§3.10, §7.1, §7.9, `## 11.`) | 0 | 5 (preamble, §1, §2, §8, §10) |

### 2.3 Class changes

[NUMERICAL_OBSERVATION; `rule_comparison.csv`] Four rows changed relative to revision 1 (`changed_vs_rev1 = yes`):

| Row | Revision 1 | Revision 2 | Cause (record line in `items.csv` / `matrix.csv`) |
|---|---|---|---|
| TR:191 §3.11 | READY-WITH-DISCLOSED-LIMITATION | NOT-DETERMINED | N4-U055 STALE-OR-SUPERSEDED (`d2_foundation…/units.csv:56`), UNRESOLVED-PERSISTENCE |
| TR:456 §4.8 | READY-WITH-DISCLOSED-LIMITATION | NOT-DETERMINED | N4-U090, U091, U092 STALE-OR-SUPERSEDED, UNRESOLVED-PERSISTENCE |
| TR:589 `## 6.` | READY-AS-LABELLED | READY-WITH-DISCLOSED-LIMITATION | C1: the numerical replay is no longer a section read |
| S1 | READY-WITH-DISCLOSED-LIMITATION | NOT-DETERMINED | 12 N6 non-FAITHFUL units (e.g. `d2_s1s2…/units.csv:26`), whose unit hashes no longer match and whose file hash changed: UNRESOLVED-PERSISTENCE |

Against the sealed rules (`changed_vs_prereg = yes`), 8 rows differ: these four, plus the four OD-012 rows from revision 1 (TR §§3.14–3.16, §7.4).

[DERIVATION; premises: Addendum 4 C2 persistence rules, `items.csv`] The three NOT-DETERMINED changes rest on **unresolved** persistence, not on confirmed live defects. The foundation audit records no text or unit hash, and the TR file has changed since it was hashed. Several S1 units no longer hash-match at their recorded line, which is consistent with edits but does not prove them. A persistence check that can see the judged text would resolve them either way.

### 2.4 Release-blocker list (`blockers.csv`, severity order)

[NUMERICAL_OBSERVATION; `blockers.csv`, `totals.csv`] There are **27 confirmed-live items**: 7 ERROR-FOUND or S1, 10 MISSING-PREMISE and 10 S2. There are also **2 unresolved items**, both MISSING-PREMISE. Compared with revision 1, the new items are the 9 confirmed-live §11 MISSING-PREMISE units from N5 (t1224-9232a3) and the 2 unresolved N4 units.

| # | Item (source record line) | Located at | Kind | Persistence | Blocking (per records) |
|---|---|---|---|---|---|
| 1 | L2V-CR:446 (`prereview_defects_r2…/verdicts.csv:41`) | REG:446 | ERROR-FOUND | PRESENT | checkers `b2b1_pin_stage`, `d3r6_prehash_pin_stage`, no OD |
| 2 | PC-08 (`…t1227…/ledger.csv:19`) | REG:676 | S1 | PRESENT | **OD-017** + checker `check_register.py …` (the historical L1 field says `none`) |
| 3 | V3S-ART:57 (`b2b1_xverify…/sentence_verdicts.csv:8`) | ART:57 | ERROR-FOUND | PRESENT-BY-FILE-HASH | none recorded |
| 4 | L2V-ART:57 (`…r2…/verdicts.csv:72`) | ART:57 | ERROR-FOUND | PRESENT | checkers `b2b1_pin_stage`, `d3r6_prehash_pin_stage`, no OD |
| 5–6 | L2V-TR:92, L2V-TR:743 (`…r2…/verdicts.csv:4, :17`) | TR:92, TR:743 | ERROR-FOUND | PRESENT | OD-016, OD-017 |
| 7 | S9-OPEN8 (`…t1227…/ledger.csv:34`) | S9:92 | S1 | PRESENT | checker `check_section9.py` rule S3, no OD |
| 8 | C1N-04-CELL (`c1n04_xverify…/verdicts.csv:2`) | REG:724 | MISSING-PREMISE | PRESENT (cell prose unchanged) | none recorded; additive note at REG:1532 (t1228-9fb17b, accepted cross-provider) supplies the premise; cell and UNREVIEWED status unchanged |
| 9–17 | N5-U019, U020, U031, U032, U035, U044, U047, U048, U051 (`d2_s11_xverify…/units.csv:20, 21, 32, 33, 36, 45, 48, 49, 52`) | TR:1076, 1077, 1091, 1092, 1095, 1107, 1110, 1114, 1117 (§§11.3–11.6) | MISSING-PREMISE | PRESENT (unit hash at the recorded span) | none recorded |
| 18–19 | DIV-3, DIV-4 (L1:30, :31) | REG:675, 676 | S2 | PRESENT | **OD-017** + `check_register.py` |
| 20 | R24-L1424 (L1:38) | REG:1424 | S2 | PRESENT | none recorded |
| 21–27 | DIV-1, OD016-L440, -L445, -L477, -L683, -L793, -L1117 | TR:230, 440, 445, 477, 683, 793, 1117 | S2 | PRESENT | OD-016 |
| U1 | N4-U084 (`d2_foundation…/units.csv:85`) | TR:378 (recorded) | MISSING-PREMISE | UNRESOLVED-PERSISTENCE (mechanical); content check ALL-NAMED-TOKENS-PRESENT | OD-007 (from the record's `od_dependencies`: B6D-09 review status) |
| U2 | N4-U085 (`d2_foundation…/units.csv:86`) | TR:379 (recorded) | MISSING-PREMISE | UNRESOLVED-PERSISTENCE (mechanical); content check ALL-NAMED-TOKENS-PRESENT | none recorded |

[NUMERICAL_OBSERVATION; `content_checks.csv`; DERIVATION for the reading] U1 and U2 remain in the unresolved list only because the mechanical rule keeps them there. The disclosed content comparison (Addendum 5 D2) finds every omission the audit named on the recorded lines. They are therefore best read as *probably addressed, not re-verified*. U1's OD-007 is a review-status dependency of B6D-09, not a missing premise.

[DERIVATION; premises: the table above] By blocker type:
- **Open OD:** items 2, 5–6, 18–19 (OD-017; 5–6 also OD-016) and 21–27 (OD-016). The unresolved U1 depends on OD-007.
- **Named checker, no OD:** items 1, 4 and 7.
- **No recorded blocker:** items 3, 8, 9–17 and 20, and U2. Nothing in the records prevents their correction, and they remain live defects (U2 is unresolved). The 9 §11 units sit in rows that are already blocked by a live error or an OD (§§11.3–11.4 LIVE-ERROR, §§11.5–11.6 OWNER-DECISION), so they change no class.

### 2.5 Section-level reads and the verdict inventory

- [NUMERICAL_OBSERVATION; `section_reads.csv`] All 13 mapped tasks have a final record with `verdict = accept` and `independence = cross-provider`. Under C1, 12 count as reads, and 93 of 110 rows have one. The 17 rows without a read are: TR preamble, Outline, the intro rows of `## 3.`, `## 3 (continued)`, `## 4.`, `## 4 (continued)` and `## 7.`, §4.9, the 8 §6 rows, and S9.
- [NUMERICAL_OBSERVATION; `verdict_sources.csv`] Persistence of the added sources (raw verdict / persistence):
  - N1: 37 FAITHFUL MOVED; all 16 non-FAITHFUL ABSENT.
  - N2: 53 FAITHFUL located (MOVED); all 6 non-FAITHFUL ABSENT, including both FACTUAL-MISMATCH.
  - N3: 222 OK PRESENT, 8 OK ABSENT; the 3 AMBIGUOUS are ABSENT.
  - N4: 82 FAITHFUL and 12 non-FAITHFUL UNRESOLVED; 4 CORRECTION-APPLIED.
  - N5: 61 FAITHFUL, 9 MISSING-PREMISE and 1 LOCATOR-DRIFT, all PRESENT.
  - N6: 91 FAITHFUL PRESENT, 2 FAITHFUL UNRESOLVED; all 21 non-FAITHFUL UNRESOLVED.
  - NC: 6 CONFIRMED and 2 CONFIRMED-WITH-CORRECTION, numerical only.
- [NUMERICAL_OBSERVATION; `source_records.csv`] Two sealed source tasks have **no committed review record** in this snapshot: the 12-28 ledger r2 (t1228-1494b9) and t1229-41a940.

## 3. Findings about the records (reported, not reconciled)

- **F-1** [NUMERICAL_OBSERVATION; `items.csv`] Persistence of the 12-27 ledger (unchanged from revision 1): PRESENT 35, NOT-STRING-CHECKABLE 11, MOVED 2, ABSENT 2. None of the 11 NOT-STRING-CHECKABLE items is S1 or S2.
- **F-2** [NUMERICAL_OBSERVATION] The 12-27 ledger gives `blocking_od = none` for PC-08, DIV-3 and DIV-4, while the current OPEN OD-017 names them. Both records are reported, and the current OD governs (Addendum 3 B1).
- **F-3** [NUMERICAL_OBSERVATION; `items.csv`, `corrections.csv`] ART-S2 (V1 ERROR-FOUND, ART:71) is ABSENT, because the judged sentence quoted at `research/track-c/C1N04-xverify-t1228-9656a5/PREREG.md:71` no longer occurs. No standalone verdict in the enumerated corpus covers the replacement. The accepted cross-provider correction record t1228-9fb17b quotes the replacement at its `REPORT.md:102` and states its support. That acceptance does not upgrade C1N-04's register status.
- **F-4** [NUMERICAL_OBSERVATION] Article line 57 carries two records (items 3 and 4).
- **F-5** [NUMERICAL_OBSERVATION] Section-level OD mapping is unchanged from revision 1. OD-008, OD-009, OD-011 and OD-014 map to no row.
- **F-6** [NUMERICAL_OBSERVATION] OD-018 … OD-020 are not keys of `owner-decisions.json`.
- **F-7** [NUMERICAL_OBSERVATION; `items.csv`] Of the 30 historical non-trivial verdicts that are ABSENT or CORRECTION-APPLIED, 4 are tier ERROR-FOUND or MISSING-PREMISE in the added sources: N1-U008 and N1-U030 (MISSING-PREMISE), and N2-S10-AUD-045 and -058 (FACTUAL-MISMATCH). With ART-S2 that makes 5. They are listed in `historical_nonlive` and are not blockers.

## 4. Limitations

- **L-POSTCOLL.** The governing columns follow a post-collection addendum written after the review. The sealed-rule and revision-1 classes are published next to them.
- **L-NORM.** Normalizing raw verdicts into tiers is the author's mapping (Addendum 4 C2). Mapping FACTUAL-MISMATCH to ERROR-FOUND is conservative. At this snapshot both FACTUAL-MISMATCH items are ABSENT, so the choice changes no row.
- **L-CONTENT.** The Addendum-5 content comparison is an exact-substring test on tokens the author chose from the record's rationale. It shows that the named premise text is present. It is not a fidelity verdict, and it covers only N4-U084 and N4-U085, the two unresolved blocker items. The other 10 unresolved N4 units and the 21 unresolved N6 units were not content-checked.
- **L-UNRES.** UNRESOLVED-PERSISTENCE means "not determinable from the committed record". It makes rows NOT-DETERMINED and does not assert a live defect. N4 and part of N6 are unresolved for this reason.
- **L-TEXT.** Text-based ABSENT means the exact recorded string is gone. Markdown or whitespace edits would also produce ABSENT. For the 8 N3 OK sentences that are ABSENT, it was not determined whether the cause is a content edit or a formatting change.
- **L-READ.** A read shows that an accepting cross-provider record exists. It does not show that the current text equals the revision that was read.
- **L-ANCHOR / L-FILEHASH.** As in revision 1. The C1N-04-CELL anchor matches only the prose prefix. PRESENT-BY-FILE-HASH holds only while the file is byte-identical (NC8).
- **L-TAG, L-ODMAP, L-ATTACH, L-CHKPATH.** Unchanged from revision 1.
- **L-WINDOW.** The added sources are the merged cross-provider audits dated t1221 or later. Older audits keep only their section-read role.

## 5. Open questions

- **OQ-1** [OPEN_QUESTION] Could an owner decision supersede the L2B pin stages that block items 1 and 4? No OD names them.
- **OQ-2** [OPEN_QUESTION] Should the current ART:71 replacement, which correction record t1228-9fb17b supports, receive a standalone sentence verdict before release?
- **OQ-3** [OPEN_QUESTION] Should C1A-08 (NEEDS-REWORDING, PRESENT-BY-FILE-HASH) get a blocker record? Without one, §§4.14, 4.20 and 7.5 stay NOT-DETERMINED.
- **OQ-4** [OPEN_QUESTION] May a correction-only task address the items with no recorded blocker (3, 8, 9–17, 20)? That is the owner's decision.
- **OQ-5** [OPEN_QUESTION] Would a text-level persistence check of the remaining 10 unresolved N4 units (U084 and U085 are content-checked, see §0a) and the 21 unresolved N6 units clear §§3.11 and 4.8 and S1 from NOT-DETERMINED, or confirm their defects?

## 6. Model-assumptions register (neutrality standard §3): procedural bookkeeping model

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | none; no physical model is introduced or assessed | NOT APPLICABLE | task scope |
| Mathematical model | row spans, ID grammar, partition, persistence (substring, line or unit hash, quoted anchor, file hash, proposed wording), tier normalization, rubric | IMPOSED (procedural) | PREREG §§2–7, Addenda 3–5 |
| Discretization / regulator / boundary | none | NOT APPLICABLE | |
| Other numerical choices | exact substring and SHA-256 search; deterministic CSV output | COMPUTATIONAL | `matrix.py`, `tally.py` |
| Excitation ladder X0–X5 | NOT APPLICABLE | | |
| Geometric facets | NOT APPLICABLE | | |
| Result type | bookkeeping inventory (not existence, stability or formation) | | |
| Scope sentence (N3) | "This result holds for the hashed snapshot inputs under the stated rules (PREREG, Addenda 1–5); it concerns draft text and review bookkeeping only." | | |
