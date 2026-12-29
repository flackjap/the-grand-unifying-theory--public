# PREREG addendum 3 (t1229-1678d3), 2026-12-29 — POST-COLLECTION (revision 1)

**Disclosed as post-collection.** This addendum was written after the revision-0 outputs had been produced and after the cross-provider review (findings F1–F5) had been read. It changes rules, so the revision-1 outputs are **not** pre-registered results. The sealed PREREG together with Addendum 1 stays on record. Its classes are still computed and published next to the revised ones, in `rule_comparison.csv` columns `class_prereg_a1` and `class_a2_variant`. The governing columns of `matrix.csv` and `blockers.csv` now follow this addendum. Every rule below is fixed before the revised scripts run. The inputs these rules quote (record lines) were located while writing this addendum, as listed per rule.

## B1 (F1): blockers of L1 items under historical and current records

- The historical L1 fields are kept verbatim in separate columns: `l1_blocking_od`, `l1_applicability`, `l1_blocker_evidence`.
- **Current governing OD of an L1 item.** An OPEN decision governs an L1 item if one of its `blocks` items names the item. The table below is fixed. The script checks that each quoted substring occurs in that `blocks` item and that the OD is OPEN. If either check fails, it raises a structural error (exit 3).

  | L1 item | OD | `blocks` index | substring that must occur |
  |---|---|---|---|
  | PC-08 | OD-017 | 0 | `PC-08` |
  | DIV-3 | OD-017 | 1 | `divergence items 3 and 4` |
  | DIV-4 | OD-017 | 1 | `divergence items 3 and 4` |

  The L1 `blocking_od` field is still read and validated as sealed (UNKNOWN-OD → exit 3). An open OD in it also governs.
- **Named checker of an L1 item.** If `applicability = CHECKER-BLOCKED-NO-OD`, the checker is the clause of `blocker_evidence` that starts at `LIVE:` and ends before the first `;`, quoted verbatim as `checker:L1[<clause>]`. Any checker file token in that clause is resolved by the fixed map below. The script records whether each mapped path exists.

  | token | path | source of the mapping |
  |---|---|---|
  | `check_register.py` | `sim/lab/d1_register/check_register.py` | `docs/research/owner-decisions.json` OD-017 `question` |
  | `check_applied.py` | `sim/lab/d1_r25-t1227-9152cc/check_applied.py` | L1 clause says "D1 r25 check_applied.py"; the file is in the D1 r25 sim directory |
  | `check_section9.py` | `sim/lab/d2_report/section9-t1218-fb2b1d/check_section9.py` | the Section 9 task's sim directory |
  | `d3r6_prehash_pin_stage` | `sim/lab/d3_r6_c1n04fix-t1228-9fb17b/reproduce.sh` | `research/track-d/prereview-defects-r2-t1228-1494b9/PREREG_ADDENDUM_R1.md:6` |
  | `b2b1_pin_stage` | `data/lab/b2b1_xverify-t1228-a581a6/input_hashes_start.txt` (the pinned file) | L2B `first_added_line` |

- An item governed by an OPEN OD reports both the OD and its checker in `blocking`. Rubric §7 is unchanged in wording: an item with an open governing OD counts under class 2, and an item with only a checker counts under class 3.
- Addendum 2's `alt_chk` variant is now governing. Its sensitivity output is therefore folded into `rule_comparison.csv`.

## B2 (F2): persistence of verdicts that the PREREG left without a check string

These are V1, V3, V3S and the V4 per-claim verdicts. The PREREG §4 status NOT-STRING-CHECKABLE is replaced by the first applicable rule below:

1. **Committed original-text anchor.** The source task quoted the judged text, and the quote is used as a substring check (PRESENT / MOVED / AMBIGUOUS / ABSENT as in PREREG §5).
   - V1 `ART-S1`, `ART-S2`, `ART-S3`: the quoted sentence inside `> "…"` at `research/track-c/C1N04-xverify-t1228-9656a5/PREREG.md` lines 69, 71 and 73 respectively.
   - V1 `C1N-04-CELL`: the italic quote at `research/track-c/C1N04-xverify-t1228-9656a5/REPORT.md:233`, between `*"` and `"*`, truncated before its first `$`. The register writes the math with different spacing, so only the prose prefix can be matched exactly.

   For a register cell, PRESENT means the anchor is on the entry's line and MOVED means it is on exactly one other line.
2. **Committed whole-file hash.** The verifying task's own committed `input_hashes_start.txt` gives a SHA-256 for the target file. If that hash equals the current file's SHA-256, the status is **PRESENT-BY-FILE-HASH**: the text is byte-identical to the text that was judged. Sources: `data/lab/b2b1_xverify-t1228-a581a6/input_hashes_start.txt` for V3 and V3S, and `data/lab/c1a_b1_xverify-t1229-41a940/input_hashes_start.txt` for V4. If the hashes differ, the status is UNRESOLVED-PERSISTENCE.
3. Otherwise the status is **UNRESOLVED-PERSISTENCE**.

**Confirmed live** means PRESENT, MOVED or PRESENT-BY-FILE-HASH. **Unresolved** means AMBIGUOUS, UNRESOLVED-PERSISTENCE or NOT-STRING-CHECKABLE. ABSENT means not live. An ABSENT verdict means only that the judged text is gone. No record covers the replacement text, so the row receives no review credit from it.

Effect on the rubric (wording of the classes unchanged):
- Classes 1–3 are triggered only by confirmed-live items.
- An unresolved ERROR-FOUND, S1, MISSING-PREMISE, NEEDS-REWORDING or S2 item makes the row NOT-DETERMINED unless a higher class applies.

`blockers.csv` keeps unresolved items but gives them `confirmed_live = no` and `decision_flag = CONSERVATIVE-UNRESOLVED`. They are excluded from the confirmed-live totals.

## B3 (F3): the explicit OD-012 section mapping

PREREG §3.3 states that OD-012 applies to the t1218-b9a6ae rows. The lexical rule of §6 missed it because neither `blocks` item of OD-012 contains "report". The following fixed mapping is added. The script checks that both substrings occur in OD-012's `blocks` items and that OD-012 is OPEN. If not, it raises a structural error.

| OD | `blocks` index and substring | rows | scope kind |
|---|---|---|---|
| OD-012 | 0: `Review-status labelling of the B4k part of Section 3`; 1: `§§3.13–3.23 and §7.4` | TR §§3.13–3.23 and §7.4 | `REVIEW-LABEL` |

Every section-level or ID-level OD block now carries a scope kind:
- `REVIEW-LABEL`: the decision governs how the section's review status is labelled, or whether a second audit happens. It does not govern a text correction.
- `SECTION-AS-WORDED`: from the sealed lexical rule; the `blocks` text is quoted.
- `ID`: the sealed ID-level rule.
- `ITEM`: from B1 or from an L2B `governing_od`.

A `REVIEW-LABEL` block makes the row BLOCKED-BY-OWNER-DECISION under rubric class 2. The matrix column `od_scopes` and the summary report state that this blocker concerns labelling, not text.

## B4 (F4): scope documents in the input manifest

`section_reads.csv` gains `scope_locator = <file>:<line>`. The line is the first line of the task's scope document that contains the fixed token below. A missing token gives `not located`.

| task | scope document | token |
|---|---|---|
| t1224-7274e3 | research/track-d/D2-foundation-xverify-t1224-7274e3/PREREG.md | `§§3.1, 3.2, 3.3, 3.7` |
| t1218-812684 | research/track-d/D2-s3b1b2b4s-xverify-t1218-812684/PREREG.md | `§§3.4, 3.5, 3.6, 3.9, 3.12` |
| t1218-b9a6ae | research/track-d/D2-s3b4k-xverify-t1218-b9a6ae/PREREG.md | `headings 7.4 and 7.5` |
| t1218-51f576 | research/track-d/D2-s4force-xverify-t1218-51f576/PREREG.md | `§§4.3–4.7` |
| t1219-0062fc | research/track-d/D2-s4c1a-xverify-t1219-0062fc/PREREG.md | `4.10–20` |
| t1221-0513dd | research/track-d/D2-s7rest-xverify-t1221-0513dd/PREREG.md | `§7.1, §7.9, §7.10, §7.11, and §7.12` |
| t1219-5baaf4 | research/track-d/D2-s8-xverify-t1219-5baaf4/PREREG.md | `§§8.1–8.6` |
| t1222-755f26 | research/track-c/E2-section6-xverify-t1222-755f26/PREREG.md | `Historical E2 only` |
| t1223-96f0ef | research/track-d/D2-s10-xverify-t1223-96f0ef/PREREG.md | `§§10.1–10.5` |
| t1224-9232a3 | research/track-d/D2-s11-xverify-t1224-9232a3/PREREG.md | `§§11.1–11.9` |
| t1224-887bd5 | research/track-d/D2-s1s2-xverify-t1224-887bd5/PREREG.md | `SECTION1_DRAFT.md` |
| t1217-d9fe6b | research/track-d/D3-article-xverify-t1217-d9fe6b/PREREG.md | `POPULAR_SCIENCE_ARTICLE.md` |
| t1223-e46c1c | research/track-d/D3-article-n3audit-t1223-e46c1c/PREREG.md | `POPULAR_SCIENCE_ARTICLE.md` |

Pre-seal note: the t1222-755f26 scope document describes a re-execution of the E2 family. It does not describe a text read of TR Section 6. The PREREG table already marked it "numerical re-verification". Its row credit is kept as sealed, and the limitation is stated in the REPORT.

The input manifest adds these 13 scope documents and the B2 anchor and hash sources:
- `research/track-c/C1N04-xverify-t1228-9656a5/PREREG.md` and `REPORT.md`;
- the two `input_hashes_start.txt` files;
- `research/track-d/prereview-defects-r2-t1228-1494b9/PREREG_ADDENDUM_R1.md`;
- the five B1 checker paths, hashed if they exist.

The revision-0 manifest of 49 files covered runtime inputs only.

## B5 (F5): wrapper exit status and an added control

- `run_all.sh` counts failures and exits nonzero if any of these fails: tally agreement, any control, the run-1/run-2 comparison, the input-hash comparison or any seal check. It keeps all diagnostic output in `run_compare.log`.
- **NC7** is added (the reviewer's deletion control, in both directions).
  - NC7a: in a scratch register copy, the line holding the `C1N-04-CELL` anchor is replaced by `Removed.`. That item must then be ABSENT and must not appear in confirmed-live `blockers.csv` rows.
  - NC7b: in a scratch article copy, the quoted original `ART-S2` sentence is appended to line 71. ART-S2 must then be PRESENT and must appear as a confirmed-live ERROR-FOUND blocker.
- **NC8** is added. In a scratch copy, one byte of the article is changed. Every V3S item must then be UNRESOLVED-PERSISTENCE, because the file hash no longer matches.

The existing controls NC1–NC6 and NC3b are kept as sealed. No acceptance threshold changes. All six of the task's required controls, plus NC3b, NC7 and NC8, must be detected.
