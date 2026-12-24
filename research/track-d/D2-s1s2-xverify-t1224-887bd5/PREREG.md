# Pre-registration: Blind Cross-Provider Faithfulness and N3-Overreach Audit of Technical Report Sections 1 and 2 Drafts

**Task ID:** `t1224-887bd5` (Track D)
**Auditor:** Antigravity (research-author role; independent of the Claude-authored drafts `t1222-d40302` and `t1222-d60bf4`)
**Date:** 2026-12-24
**Targets (read-only; unmodified):**
- `research/track-d/D2-section1-t1222-d40302/SECTION1_DRAFT.md` (SHA-256 `c7d6c63fd359dc3126c05e327ec3ebc0cd0c8b53731d1f7201d8e3f5332ea020`)
- `research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md` (SHA-256 `86474fdc510286c7f1a132f15a2df3c9e8eb551173ce89a04c95b5e64264577e`)

**Seal rule:** This file is finalized and hashed into `PREREG.sha256.txt` **before** any primary-source adjudication or per-unit verdict is recorded, and **before** any review record or author `REPORT.md` of `t1222-d40302` or `t1222-d60bf4` is inspected.

---

## 1. Research Question, Scope, and Success / Failure Conditions

- **[OPEN_QUESTION]** Do the standalone Section 1 draft (`SECTION1_DRAFT.md`) and Section 2 draft (`SECTION2_DRAFT.md`) state faithfully what their primary sources and the live `publication/2026-12/CLAIMS_REGISTER.md` (read with any superseding register notes) say? In particular, does any statement unit generalize a model-specific result or failure to the foundational Dynamic-Space Hypothesis beyond its stated scope (violating N1/N3/N4/N5), or assign a property role (`IMPOSED`, `INHERITED`, `COMPUTATIONAL`, `DERIVED`, `EMPIRICAL`, `UNKNOWN / NOT ESTABLISHED`, `NOT APPLICABLE`) that its cited primary source does not support? `[scope: text and provenance audit of the two frozen draft snapshots only; no physical model is introduced or evaluated]`

- **[MODEL_ASSUMPTION]** Procedural authorities and blindness rules:
  1. The live `publication/2026-12/CLAIMS_REGISTER.md` `Kind` and `Status` columns, read together with any superseding register notes in that file, are the sole authority for register status. Daily reports, lab state summaries, PR titles, and advisor notes are not evidence.
  2. The neutrality standard `docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md` (principles N1–N7, §2.1 role vocabulary, §2.2 excitation ladder X0–X5, §2.3 geometric facets) is the fixed yardstick for overreach and role classification; this audit neither reinterprets nor amends it.
  3. Blindness: no review record of `t1222-d40302` or `t1222-d60bf4` is read at any point before sealing verdicts; their author `REPORT.md` files may be read **only after** `units.csv` is sealed, solely to record disagreements.
  4. Serbian quotations are verified verbatim at their `[loc: path:line]` locators. Author translations (`[author's translation: ...]`) are checked for semantic fidelity only; a non-scope-altering translation disagreement is labelled `AMBIGUOUS`, whereas a scope-altering distortion is escalated to `OVERREACH-N3` or `UNSUPPORTED`.
  5. Read-only discipline: neither draft, nor `CLAIMS_REGISTER.md`, `TECHNICAL_REPORT.md`, `POPULAR_SCIENCE_ARTICLE.md`, any frozen/historical file, nor any committed checker is edited.
  `[scope: procedural assumptions of task t1224-887bd5]`

### Success conditions
1. `PREREG.md` and `PREREG.sha256.txt` are sealed prior to recording any per-unit verdict.
2. 100% of statement units counted by the sealed segmentation rule across both drafts (including all table rows and §1.7 / §2.8 unregistered rows) receive exactly one verdict in `data/lab/d2_s1s2_xverify_t1224-887bd5/units.csv`, and an independent tally script reproduces the verdict counts with zero discrepancy.
3. 100% of `⟦...⟧[loc: path:line]` quotations, `[reg: ...]` tags, and explicit §2.1 role labels present in both drafts are verified against their primary sources (`counts checked == counts present`).
4. Every non-`FAITHFUL` verdict cites the exact draft line, the exact conflicting primary-source line or register cell, and proposed replacement wording only (no edits to drafts or register).
5. All three committed draft checkers (`check_section1.py`, `audit_section2.py`, `check_section2.py`) are re-run unmodified and their exact pass/fail summary lines are logged.
6. All six pre-registered negative controls (`NC1`–`NC6`) are executed on scratch copies in `$LAB_SCRATCH` and each is detected by its named check; the uncorrupted baseline gives the recorded findings only.
7. Every statement in `VERIFICATION.md` carries a classification label and an N3 scope sentence; `make verify`, `make replay-check`, and `make stage0-verify` are executed and recorded by summary lines only; input file hashes at start and end match with 0 changes.

### Failure conditions
1. Any verdict is recorded before `PREREG.md` is sealed, or any review record / `REPORT.md` of `t1222-d40302` or `t1222-d60bf4` is read prior to sealing `units.csv` without disclosing a deviation.
2. Unit coverage is below 100%, or the independent tally disagrees with `units.csv`.
3. Any file outside `scope_paths` (other than `$LAB_SCRATCH`) is modified or created, or any draft/register/report/checker/frozen file is edited.
4. Any non-`FAITHFUL` verdict lacks both an exact draft locator and an exact conflicting source locator.
5. Any pre-registered negative control goes undetected and is not reported as a failed criterion.
6. Any physics claim, novelty claim, or claim about the foundational hypothesis beyond reporting what the drafts say is made.
7. Any timeout or tool error is misreported as evidence about the drafts' faithfulness.

---

## 2. Deterministic Unit Segmentation Rule

Each draft file is read line-by-line (1-indexed, UTF-8, trailing `\n` stripped). Every line is partitioned cleanly into **Excluded structural/editorial lines** vs. **Included statement units**:

### Excluded lines (not statement units)
1. Blank / whitespace-only lines.
2. HTML comments matching `^<!--.*-->$`.
3. Markdown headings matching `^#{1,6}\s+`.
4. Explicit editorial headers matching `^\*Editorial\b`.
5. Markdown table header rows (`^\| Layer \|` or `^\| Row \|`) and Markdown table delimiter/separator rows matching `^\|[-:\s|]+\|$`.

### Included statement units (100% must be adjudicated)
1. **Bullet statement units (`bullet`):** Every line starting with `- `.
2. **Register table rows (`register_row`):** Every Markdown table data row (`^\|.*\|$`) in §2.2, §2.3, §2.4, §2.5, §2.6 (excluding header and separator rows).
3. **Unregistered-statement table rows (`unreg_row`):** Every Markdown table data row (`^\|.*\|$`) in §1.7 (`U1-1` … `U1-14`) and §2.8 (`U2-1` … `U2-14`) (excluding header and separator rows).

### Fail-closed completeness invariant
Any line matching neither the excluded set nor the included set causes the segmentation script (`segment_units.py`) to exit non-zero (`FAIL`). Thus no text line in either draft can silently escape segmentation.

### Unit identity and hashing
- `unit_id`: `S1-L<line:02d>` for `SECTION1_DRAFT.md`, `S2-L<line:02d>` for `SECTION2_DRAFT.md`.
- `unit_text_sha256`: lowercase hex SHA-256 of the exact UTF-8 line string (without trailing newline).

---

## 3. Verdict Vocabulary and First-Applicable Precedence Order

Every segmented statement unit receives **exactly one** primary verdict from the seven-label vocabulary below, assigned by **first-applicable precedence** (1 highest, 7 lowest). When multiple checks fail on a single unit, the highest-precedence verdict is recorded in `verdict`, ALL failing check codes are listed in `checks_failed`, and all defects are documented in `VERIFICATION.md`.

| Priority | Verdict | Decision criterion |
|---|---|---|
| 1 | `OVERREACH-N3` | Generalizes a model-specific result, construction, or failure to the foundational Dynamic-Space Hypothesis beyond its stated scope, OR violates neutrality standard N1 (prescribes ontology), N2 (conflates physical lattice and computational grid), N3 (unjustified broader exclusion/confirmation), N4 (infers unrestricted stability or spontaneous formation from a symmetry-reduced ansatz or finite test), N5 (collapses distinct geometric facets), N6 (treats intuitions as evidence), or N7 (treats prioritization as exclusion), OR contains a scope-altering distortion of a primary-source quotation. |
| 2 | `ROLE-MISCLASSIFIED` | Assigns a §2.1 property role (`IMPOSED`, `INHERITED`, `COMPUTATIONAL`, `DERIVED`, `EMPIRICAL`, `UNKNOWN / NOT ESTABLISHED`, `NOT APPLICABLE`) in a `Role(s)` cell or prose that conflicts with the cited primary source, register row, or neutrality standard §2.1/§4, OR omits an essential dual role so as to misrepresent an imposed/inherited premise as purely derived (or a computational artifact as physical). |
| 3 | `TAG-MISMATCH` | Contains a `[reg: ID; KIND; STATUS]` tag whose `ID` is absent from `publication/2026-12/CLAIMS_REGISTER.md`, or whose `KIND` or `STATUS` disagrees with the live register (read with superseding register notes); OR has a unit bold classification label `**[KIND]**` that contradicts the sole cited register entry's `Kind` without an explicit methodological justification; OR has a `[unreg: U...]` tag pointing to a missing or mismatched §1.7/§2.8 row. |
| 4 | `LOCATOR-OR-QUOTE-DEFECT` | Contains a verbatim quotation `⟦...⟧[loc: path:line]` (or inline quoted string tied to `path:line`) where the file is missing, the 1-indexed line number is wrong, or the quoted string does not appear verbatim on that line; OR cites an invalid/mismatched section number, line locator, table/unit ID, or `REFERENCES.md` key. |
| 5 | `UNSUPPORTED` | No priority 1–4 defect applies, but a substantive factual, numerical, methodological, scope, or provenance statement (including basis citations in §1.7/§2.8) is contradicted by or unsupported by its cited primary source(s), register cells (including superseding notes), research reports cited by the register, or referenced audit data files. |
| 6 | `AMBIGUOUS` | No priority 1–5 defect applies, but the unit exhibits a non-scope-altering Serbian-to-English translation nuance/disagreement, a minor wording ambiguity, an unclear pronoun/compression in a summary row (§1.7/§2.8) that does not contradict its parent unit, or a borderline source paraphrase where faithfulness cannot be cleanly separated from imprecision. |
| 7 | `FAITHFUL` | All applicable checks pass; every quotation, locator, register tag, role label, N3 scope boundary, cross-reference, and substantive claim faithfully reflects its primary sources and the live register. |

---

## 4. Per-Unit Check List

Each unit records which of the seven checks apply (`checks_applied`, semicolon-separated) and which fail (`checks_failed`, or `NONE`):

- **`C1-QUOTE-LOC`** *(applies whenever the unit contains `⟦...⟧[loc: path:line]` or any explicit `path:line` citation)*: Verifies file existence, line bounds, and exact verbatim substring match at the specified 1-indexed line.
- **`C2-TRANSLATION`** *(applies whenever the unit contains `[author's translation: ...]`)*: Checks semantic fidelity of the English rendering against the verbatim Serbian quotation; non-scope-altering disagreements → `AMBIGUOUS`; scope-altering errors → `OVERREACH-N3` or `UNSUPPORTED`.
- **`C3-REG-TAG`** *(applies whenever the unit contains `[reg: ...]`, `[unreg: ...]`, or inline register IDs such as `B4S-42`, `E2S-08`, etc.)*: Verifies `ID`, `Kind`, `Status`, and superseding register notes against live `publication/2026-12/CLAIMS_REGISTER.md`; verifies `[unreg: U1-n]` / `[unreg: U2-n]` consistency with §1.7 / §2.8; verifies unit bold label consistency.
- **`C4-ROLE`** *(applies whenever the unit is a register table row in §2.2–§2.6 or explicitly assigns/discusses a neutrality-standard §2.1 role label in prose)*: Verifies every role label against the neutrality standard §2.1/§4, the cited register row, and the primary report cited by the register.
- **`C5-N3-SCOPE`** *(applies to EVERY unit)*: Checks compliance with N1–N7, specifically that no model-specific result or failure is generalized to the foundational hypothesis, that N2 (physical vs computational) and N4 (X0–X5) and N5 (geometric facets) are respected, and that `[scope: ...]` / Scope rows faithfully match the cited source's scope.
- **`C6-XREF`** *(applies whenever the unit references another section `§x.y`, `TECHNICAL_REPORT.md`, `SECTION2_DRAFT.md`, `SECTION9_DRAFT.md`, `REFERENCES.md` key, `U1-*`/`U2-*` row, or `data/lab/...` / `sim/lab/...` file)*: Verifies target existence and consistency with the referenced target.
- **`C7-SUBSTANCE`** *(applies to EVERY unit)*: Checks factual, numerical, premise/conclusion, register-note, and provenance accuracy against the primary sources, live register cells (plus superseding notes), register-cited research reports, and referenced CSV/log files.

---

## 5. Counting Rules

1. **Unit count:** Exact number of units emitted by `sim/lab/d2_s1s2_xverify_t1224-887bd5/segment_units.py` for each draft and combined.
2. **Coverage:** `units.csv` must contain one row per segmented unit, matching `(unit_id, section, draft_line, unit_text_sha256)` 1-to-1 (`100%` coverage).
3. **Artifact counts present vs. checked:**
   - Every `⟦...⟧[loc: path:line]` quotation present in both drafts is enumerated and checked (`checked == present`).
   - Every `[reg: ID; KIND; STATUS]` tag present in both drafts is enumerated and checked (`checked == present`).
   - Every explicit §2.1 role-labelled table cell / explicit role assignment present in both drafts is enumerated and checked (`checked == present`).
   - Every `[unreg: U...]` tag and §1.7/§2.8 table row is enumerated and checked (`checked == present`).
4. **Independent tally:** `sim/lab/d2_s1s2_xverify_t1224-887bd5/tally_verdicts.py` independently re-runs segmentation on both drafts, validates 100% row/hash correspondence with `units.csv`, validates verdict vocabulary and non-empty `conflicting_locator` for every non-`FAITHFUL` row, and recomputes per-section and combined totals, writing `data/lab/d2_s1s2_xverify_t1224-887bd5/tally_check.log`.

---

## 6. Pre-Registered Negative Controls

All negative controls operate on **scratch copies** of the drafts written inside `$LAB_SCRATCH` (`data/lab/scratch/`), never touching the repository drafts. Each control injects a single known defect and verifies that the automated check harness (`run_checks.py`) detects it under the expected check code and verdict class, while producing zero false-positive triggers for that defect on the uncorrupted baseline:

| Control | Target scratch copy | Mutation | Expected check trigger | Expected verdict |
|---|---|---|---|---|
| `NC1` | `SECTION1_DRAFT.md` | Corrupt a word inside the verbatim quotation `⟦...⟧[loc: ...]` on line 10 (Axiom 1: `manifestacije` → `iluzije`) | `C1-QUOTE-LOC` | `LOCATOR-OR-QUOTE-DEFECT` |
| `NC2` | `SECTION1_DRAFT.md` | Alter Status in `[reg: B4S-42; MODEL_ASSUMPTION; UNREVIEWED]` (line 42) to `REVIEWED-CROSS-PROVIDER` | `C3-REG-TAG` | `TAG-MISMATCH` |
| `NC3` | `SECTION2_DRAFT.md` | Swap `Role(s)` cell of CL1 Mass identification (`C1A-34`, line 23) from `` `IMPOSED` `` to `` `DERIVED` `` | `C4-ROLE` | `ROLE-MISCLASSIFIED` |
| `NC4` | `SECTION1_DRAFT.md` | Insert a statement unit in §1.5 generalizing CL1 failures to refute the foundational Dynamic-Space Hypothesis | `C5-N3-SCOPE` | `OVERREACH-N3` |
| `NC5` | `SECTION1_DRAFT.md` | Shift locator line number on line 10 from `:76` to `:77` | `C1-QUOTE-LOC` | `LOCATOR-OR-QUOTE-DEFECT` |
| `NC6` | `SECTION2_DRAFT.md` | Alter Kind in `[reg: C1A-34; MODEL_ASSUMPTION; UNREVIEWED]` (line 23) from `MODEL_ASSUMPTION` to `DERIVATION` | `C3-REG-TAG` | `TAG-MISMATCH` |

---

## 7. Post-Seal Procedure

1. Seal `PREREG.md` → `PREREG.sha256.txt` before inspecting primary sources for adjudication or recording any verdict.
2. Run deterministic segmentation and automated checks (`C1-QUOTE-LOC`, `C3-REG-TAG`, `C4-ROLE`, `C5-N3-SCOPE`, `C6-XREF`) on both drafts; then perform complete manual primary-source inspection of every unit (all 114 units, including `C2-TRANSLATION`, `C4-ROLE`, `C5-N3-SCOPE`, `C7-SUBSTANCE`) against the primary documents, live `CLAIMS_REGISTER.md` (with superseding notes), and register-cited reports.
3. Write and seal `data/lab/d2_s1s2_xverify_t1224-887bd5/units.csv` (recording its SHA-256 before opening either author's `REPORT.md`).
4. Run independent tally (`tally_verdicts.py` → `tally_check.log`), negative controls (`run_controls.py` → `controls.log`), and the three committed checkers (`check_section1.py`, `audit_section2.py`, `check_section2.py` → `checkers.log`).
5. **Only after** `units.csv` is sealed, read `research/track-d/D2-section1-t1222-d40302/REPORT.md` and `research/track-d/D2-section2-t1222-d60bf4/REPORT.md` (if present) solely to record any disagreements in `VERIFICATION.md`. No sealed verdict is altered based on reading those reports; if a genuine error in our audit were ever noticed post-seal, it would be disclosed as an explicit post-seal deviation.
6. Write `research/track-d/D2-s1s2-xverify-t1224-887bd5/VERIFICATION.md` and `sim/lab/d2_s1s2_xverify_t1224-887bd5/README.md`, re-hash all input files into `data/lab/d2_s1s2_xverify_t1224-887bd5/inputs_sha256.txt` (verifying 0 changed), and run `make verify`, `make replay-check`, and `make stage0-verify` (recording summary lines only).
