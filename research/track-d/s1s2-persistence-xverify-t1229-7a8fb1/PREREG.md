# Preregistration: Persistence and Faithfulness Cross-Verification of the 23 Unresolved Section 1 / Section 2 Draft Units (`t1229-7a8fb1`)

- **Task ID:** `t1229-7a8fb1`
- **Track:** D (Read-only cross-provider verification)
- **Author:** Antigravity (research-author role; independent of the Claude-authored Section 1 and Section 2 drafts)
- **Date:** 2026-12-29
- **Seal:** SHA-256 of this file is recorded in `research/track-d/s1s2-persistence-xverify-t1229-7a8fb1/PREREG.sha256.txt` **prior** to reading the current `SECTION1_DRAFT.md`, `SECTION2_DRAFT.md`, or recording any verdict. Any later rule modification requires a dated, hashed addendum disclosed as post-inspection.
- **Pre-seal inspection (disclosed):** Before sealing, the author read: `AGENTS.md`; `docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md`; `.lab/TASK.json`, `.lab/LIMITS.json`, `.lab/result.schema.json`; `data/lab/d2_s1s2_xverify_t1224-887bd5/units.csv`, `data/lab/d2_s1s2_xverify_t1224-887bd5/inputs_sha256.txt`, and `research/track-d/D2-s1s2-xverify-t1224-887bd5/VERIFICATION.md`; `data/lab/readiness_matrix-t1229-1678d3/items.csv` (N6 and S1/S2 rows) and `matrix.csv` (S1 and S2 rows); `research/track-d/readiness-matrix-t1229-1678d3/PREREG.md`, `PREREG_ADDENDUM_3.md`, `PREREG_ADDENDUM_4.md`, `PREREG_ADDENDUM_5.md`, and `REPORT.md`; `research/track-d/persistence-xverify-t1229-1943fd/PREREG.md`; and `docs/research/owner-decisions.json`. **Neither `SECTION1_DRAFT.md` nor `SECTION2_DRAFT.md` nor the current `TECHNICAL_REPORT.md`, `CLAIMS_REGISTER.md`, or `POPULAR_SCIENCE_ARTICLE.md` was read before sealing.**
- **Non-blindness disclosure:** By construction, this persistence check is non-blind to the prior audit findings (`t1224-887bd5`) and the readiness-matrix classification (`t1229-1678d3`). Every faithfulness verdict is formed independently against primary sources, never by resting on the prior audit's notes alone.
- **Scope (N3):** `[MODEL_ASSUMPTION, procedural]` Read-only editorial and provenance bookkeeping of 23 units across `SECTION1_DRAFT.md` and `SECTION2_DRAFT.md` on the 2026-12-29 workspace snapshot. No manuscript, draft, register, checker, or frozen/historical file is edited. No physical model is introduced or evaluated, and no conclusion generalizes beyond the 23 units and two drafts to any model class or to the foundational Dynamic-Space Hypothesis.

---

## 1. Research Question and Success / Failure Conditions

### 1.1 Question
For each of the 23 units of `data/lab/d2_s1s2_xverify_t1224-887bd5/units.csv` that the 2026-12-29 readiness matrix (`data/lab/readiness_matrix-t1229-1678d3/items.csv`) marks `UNRESOLVED-PERSISTENCE` (21 non-`FAITHFUL` units: 16 `LOCATOR-OR-QUOTE-DEFECT`, 4 `AMBIGUOUS`, 1 `ROLE-MISCLASSIFIED`; plus 2 prior-`FAITHFUL` units whose line hashes changed):
1. Does the recorded defect persist in the current `research/track-d/D2-section1-t1222-d40302/SECTION1_DRAFT.md` and `research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md`?
2. Is the current text faithful to its primary sources (the neutrality standard, the claims register, the technical report, and the cited primary reports and data)?
3. Under the governing readiness-matrix rule (`PREREG_ADDENDUM_4.md`), what readiness class does that imply for the `S1` and `S2` rows (readiness-matrix open question `OQ-5`)?

### 1.2 Success Conditions
- This `PREREG.md` and `PREREG.sha256.txt` are sealed before reading the target drafts or recording any verdict.
- Every one of the 23 units has exactly one persistence verdict and one faithfulness verdict in `data/lab/s1s2_persistence_xverify-t1229-7a8fb1/verdicts.csv` (23 data rows, LF line endings), with a byte-verified current-text quotation at a recorded line and primary-evidence locator(s) (`file:line`), or `TEXT-ABSENT`/`UNDETERMINABLE` with a stated reason.
- A deterministic standard-library Python checker (`sim/lab/s1s2_persistence_xverify-t1229-7a8fb1/check.py`, run with `python3 -I`) re-verifies every quotation, every draft and cited target line locator, every primary-evidence locator's line bounds, and every input hash, exiting nonzero on any mismatch.
- Two full runs produce byte-identical outputs (`run_compare.log`).
- All 5 required negative controls on scratch copies (shifted locator, deleted quote, wrong unit ID, mutated input hash, fabricated `FAITHFUL` verdict on an absent quote) are rejected by `check.py`, with before/after outputs logged in `controls.log`.
- Input hashes (only the files read by this task) are identical at start and end (`inputs_sha256_start.txt` and `inputs_sha256_end.txt`); zero files outside `scope_paths` (excluding `$LAB_SCRATCH`) are modified.
- Every live defect receives proposed replacement wording (`PROPOSED, NOT APPLIED`) naming any gating frozen pin or owner decision without naming restricted areas.
- `REPORT.md` states the implied readiness classes for `S1` and `S2`, explicitly notes that `S2` stays `BLOCKED-BY-OWNER-DECISION` on its recorded open OD dependencies whatever this check finds (unless an `ERROR-FOUND` raises it to Class 1, while those OD dependencies remain open in any case), classifies substantive statements, and includes a procedural model-assumptions register and N3 scope sentence.
- Total changed files $\le 12$, zero binary files, total patch size well under 2 MB.

### 1.3 Failure Conditions
- Any modification to any file outside `scope_paths` (other than `$LAB_SCRATCH`).
- Any verdict lacking a byte-verified quotation (unless justified `TEXT-ABSENT` or `UNDETERMINABLE`), or any `FAITHFUL` verdict on a substantive unit without a primary-source locator.
- Clearing any unit on the prior audit's notes alone without primary-source verification.
- Any silent post-seal rule or target-set change, any unrejected negative control, non-deterministic output, naming of closed benchmarks or restricted directories, or N3 over-generalization.

---

## 2. Fixed Target Set (23 Units)

Identified prior to sealing from `data/lab/readiness_matrix-t1229-1678d3/items.csv` (all rows with `src == "N6"` and `persistence == "UNRESOLVED-PERSISTENCE"`) and cross-referenced to `data/lab/d2_s1s2_xverify_t1224-887bd5/units.csv`:

| # | `unit_id` | `items.csv` ID | `units.csv` line | Target draft | Recorded line | Prior raw verdict (`t1224-887bd5`) | Category |
|---:|---|---|---:|---|---:|---|---|
| 1 | `S1-L41` | `N6-S1-L41` | 25 | `SECTION1_DRAFT.md` | 41 | `FAITHFUL` | Prior-FAITHFUL unresolved |
| 2 | `S1-L42` | `N6-S1-L42` | 26 | `SECTION1_DRAFT.md` | 42 | `LOCATOR-OR-QUOTE-DEFECT` | Locator |
| 3 | `S1-L43` | `N6-S1-L43` | 27 | `SECTION1_DRAFT.md` | 43 | `LOCATOR-OR-QUOTE-DEFECT` | Locator |
| 4 | `S1-L44` | `N6-S1-L44` | 28 | `SECTION1_DRAFT.md` | 44 | `LOCATOR-OR-QUOTE-DEFECT` | Locator |
| 5 | `S1-L45` | `N6-S1-L45` | 29 | `SECTION1_DRAFT.md` | 45 | `LOCATOR-OR-QUOTE-DEFECT` | Locator |
| 6 | `S1-L46` | `N6-S1-L46` | 30 | `SECTION1_DRAFT.md` | 46 | `LOCATOR-OR-QUOTE-DEFECT` | Locator |
| 7 | `S1-L47` | `N6-S1-L47` | 31 | `SECTION1_DRAFT.md` | 47 | `LOCATOR-OR-QUOTE-DEFECT` | Locator |
| 8 | `S1-L48` | `N6-S1-L48` | 32 | `SECTION1_DRAFT.md` | 48 | `LOCATOR-OR-QUOTE-DEFECT` | Locator |
| 9 | `S1-L49` | `N6-S1-L49` | 33 | `SECTION1_DRAFT.md` | 49 | `LOCATOR-OR-QUOTE-DEFECT` | Locator |
| 10 | `S1-L52` | `N6-S1-L52` | 36 | `SECTION1_DRAFT.md` | 52 | `AMBIGUOUS` | Substantive |
| 11 | `S1-L63` | `N6-S1-L63` | 44 | `SECTION1_DRAFT.md` | 63 | `AMBIGUOUS` | Substantive |
| 12 | `S1-L82` | `N6-S1-L82` | 55 | `SECTION1_DRAFT.md` | 82 | `LOCATOR-OR-QUOTE-DEFECT` | Locator (`§1.7` row `U1-8`) |
| 13 | `S1-L83` | `N6-S1-L83` | 56 | `SECTION1_DRAFT.md` | 83 | `LOCATOR-OR-QUOTE-DEFECT` | Locator (`§1.7` row `U1-9`) |
| 14 | `S1-L87` | `N6-S1-L87` | 60 | `SECTION1_DRAFT.md` | 87 | `FAITHFUL` | Prior-FAITHFUL unresolved |
| 15 | `S2-L09` | `N6-S2-L09` | 62 | `SECTION2_DRAFT.md` | 9 | `AMBIGUOUS` | Substantive |
| 16 | `S2-L54` | `N6-S2-L54` | 87 | `SECTION2_DRAFT.md` | 54 | `AMBIGUOUS` | Substantive |
| 17 | `S2-L62` | `N6-S2-L62` | 90 | `SECTION2_DRAFT.md` | 62 | `ROLE-MISCLASSIFIED` | Substantive |
| 18 | `S2-L69` | `N6-S2-L69` | 94 | `SECTION2_DRAFT.md` | 69 | `LOCATOR-OR-QUOTE-DEFECT` | Locator (`P103`) |
| 19 | `S2-L70` | `N6-S2-L70` | 95 | `SECTION2_DRAFT.md` | 70 | `LOCATOR-OR-QUOTE-DEFECT` | Locator (`P153`) |
| 20 | `S2-L71` | `N6-S2-L71` | 96 | `SECTION2_DRAFT.md` | 71 | `LOCATOR-OR-QUOTE-DEFECT` | Locator (`P161`) |
| 21 | `S2-L73` | `N6-S2-L73` | 98 | `SECTION2_DRAFT.md` | 73 | `LOCATOR-OR-QUOTE-DEFECT` | Locator (post-hoc) |
| 22 | `S2-L74` | `N6-S2-L74` | 99 | `SECTION2_DRAFT.md` | 74 | `LOCATOR-OR-QUOTE-DEFECT` | Locator (`P064`) |
| 23 | `S2-L75` | `N6-S2-L75` | 100 | `SECTION2_DRAFT.md` | 75 | `LOCATOR-OR-QUOTE-DEFECT` | Locator (`P195/P196`) |

Full paths of target drafts:
- `SECTION1_DRAFT.md` = `research/track-d/D2-section1-t1222-d40302/SECTION1_DRAFT.md`
- `SECTION2_DRAFT.md` = `research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md`

Counts: 14 units in Section 1 (2 `FAITHFUL`, 10 `LOCATOR-OR-QUOTE-DEFECT`, 2 `AMBIGUOUS`) + 9 units in Section 2 (6 `LOCATOR-OR-QUOTE-DEFECT`, 2 `AMBIGUOUS`, 1 `ROLE-MISCLASSIFIED`) = **23 units total**.

---

## 3. Sealed Verdict Vocabularies and Adjudication Rules

Both vocabularies are reused **unchanged** from `research/track-d/persistence-xverify-t1229-1943fd/PREREG.md` §3. Every unit receives exactly one `persistence_verdict` and exactly one `faithfulness_verdict`.

### 3.1 Persistence Vocabulary (4 tokens)
- `DEFECT-ADDRESSED`:
  - For the 21 prior non-`FAITHFUL` units: the current draft text has been substantively modified so that the earlier recorded defect no longer occurs (for locator units, strictly subject to §3.3).
  - For the 2 prior-`FAITHFUL` unresolved units (`S1-L41`, `S1-L87`, which had no defect in `t1224-887bd5` and became `UNRESOLVED-PERSISTENCE` solely because their exact line bytes changed): the unit is located in the current draft, the edit introduced no defect (consistent with its primary sources and locator rule §3.3), and persistence uncertainty is resolved cleanly.
- `DEFECT-PERSISTS`:
  - For the 21 prior non-`FAITHFUL` units: the earlier recorded defect remains present in the current draft text, either verbatim or substantively unchanged (including any locator that still fails §3.3).
  - For the 2 prior-`FAITHFUL` unresolved units: the current unit is located in the current draft and exhibits a live defect (locator mismatch, overreach, or unfaithful phrasing).
- `TEXT-ABSENT`: Neither the earlier unit nor a corresponding replacement bullet/row exists in the current target draft.
- `UNDETERMINABLE`: Persistence cannot be determined from the current draft and prior audit record. **Binding rule:** `undeterminable_reason` MUST be non-empty whenever `persistence_verdict == UNDETERMINABLE` and empty otherwise.

### 3.2 Faithfulness Vocabulary (5 tokens)
- `FAITHFUL`: Accurately reflects its primary evidence (primary-source text/data/register/standard) without material distortion, omitted required qualification, locator error, or factual/role error. **Binding rule:** `FAITHFUL` is forbidden when `persistence_verdict == TEXT-ABSENT` or `quoted_text` is empty.
- `NEEDS-REWORDING`: Core substance is largely supported, but phrasing is imprecise, ambiguous, incomplete, conflates categories, or cites a stale/shifted line locator where the quoted/referenced content still exists verbatim elsewhere in the current target file.
- `MISSING-PREMISE`: Omits an essential model assumption, boundary condition, regime restriction, or Neutrality Standard (N2/N3/N4) role/qualification required by the primary evidence (e.g., omitting `COMPUTATIONAL` for computational boundary/discretization choices).
- `ERROR-FOUND`: Contains a factual, numerical, mathematical, misquotation (quoted text absent from the target file), or attribution error directly contradicted by primary evidence.
- `STALE-OR-SUPERSEDED`: Relies on an outdated, retracted, or superseded source/result or describes a claim superseded in the primary record (also paired with `TEXT-ABSENT` if a deleted unit has no current claim to verify).

### 3.3 Binding Locator Rule
A locator defect is `DEFECT-ADDRESSED` **only if** every cited locator in the current unit resolves to the exact line or inclusive line range of the current target file:
1. **Explicit verbatim quotations (`⟦...⟧[loc: <file>:<line[-line]>]`):** Every quoted string (or, if elided with `...`/`…`, every non-ellipsis segment in order) MUST appear verbatim as a substring of the exact cited line (or inclusive line range joined by space/newline) in the current target file on disk. Even a $\pm 1$ line shift fails this rule and MUST be judged `DEFECT-PERSISTS` with `NEEDS-REWORDING` (if the quote exists verbatim on another line of the target file) or `ERROR-FOUND` (if the quoted string does not exist in the target file).
2. **Table Basis-cell line references without quotation marks (`S1-L82`, `S1-L83`):** Every cited line or line range (e.g., `TR line N`, `TR §3.3, lines A–B`) MUST match the exact current lines of `publication/2026-12/TECHNICAL_REPORT.md` containing the referenced statement or §3.3 rows/result line. Any shift MUST be judged `DEFECT-PERSISTS` with `NEEDS-REWORDING` (or `ERROR-FOUND` if the referenced content is absent/contradicted).
3. **Register tag check (`[reg: ID | Kind | Status]`):** For any unit carrying `[reg: ...]` tags, each cited `ID`, `Kind`, and `Status` is also verified against the live `publication/2026-12/CLAIMS_REGISTER.md` entry table (any mismatch → non-`FAITHFUL`).

---

## 4. Fixed Primary-Source List for the 5 Substantive Units

Faithfulness verdicts for the 5 substantive units are evaluated directly against these primary sources (not against `t1224-887bd5` notes):

1. **`S1-L52`** (admissible families beyond CL1–CL5; drafted vs. undrafted TR sections):
   - `docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md` (§5 admissible families table, N1, N7)
   - `docs/Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md` (§12.1 admissible variants)
   - `publication/2026-12/TECHNICAL_REPORT.md` (Outline §5, drafted section headings, §11.8 Track A / J1.1 deferral)
2. **`S1-L63`** (overreach audit sentence count and pinned snapshot digests):
   - `data/lab/d2_report/section1-t1222-d40302/SHA256SUMS.txt`
   - `data/lab/d2_report/section1-t1222-d40302/overreach_totals.csv` and `overreach_hits.csv`
   - Current on-disk SHA-256 of `publication/2026-12/TECHNICAL_REPORT.md` and `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md`
3. **`S2-L09`** (CL4 definition: member model families and numerical methods):
   - `research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md` (§2.5 CL4 register rows, internal consistency)
   - `publication/2026-12/TECHNICAL_REPORT.md` (§3.2 B1/B2 shooting/RK4/Dormand–Prince solvers; §4.17 C1a finite-difference radial grids; B4s, B4k, B6c, B6d method summaries)
   - `publication/2026-12/CLAIMS_REGISTER.md` (CL4 entries: B1, B2, B4s, B4k, B6c, B6d, C1a)
4. **`S2-L54`** (CL4 B6c/B6d exterior boundary condition non-selection wording):
   - `publication/2026-12/CLAIMS_REGISTER.md` (entry `B6D-19`)
   - `publication/2026-12/TECHNICAL_REPORT.md` (§4.2 exterior boundary-condition discussion)
5. **`S2-L62`** (CL5 supplied ingredients `Role(s)` classification under N2):
   - `publication/2026-12/TECHNICAL_REPORT.md` (§6.1 E2/CL5 model-assumptions register: Discretization and Boundary conditions rows)
   - `publication/2026-12/CLAIMS_REGISTER.md` (entry `E2S-09`)
   - `docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md` (N2, §2.1 property roles, §4.4 E2 historical register)

Primary sources for the 16 locator units and 2 prior-`FAITHFUL` units (`S1-L41`, `S1-L87`): `publication/2026-12/TECHNICAL_REPORT.md`, `publication/2026-12/CLAIMS_REGISTER.md`, `docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md`, `research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md` (for `S1-L41`), and `data/lab/d2_report/section1-t1222-d40302/SHA256SUMS.txt` (if referenced by `S1-L87`).

---

## 5. Readiness-Implication Rule (Governing Rule of `t1229-1678d3`)

Applied strictly as written in `research/track-d/readiness-matrix-t1229-1678d3/PREREG.md` §7, `PREREG_ADDENDUM_3.md` B2, and `PREREG_ADDENDUM_4.md` C2 (reported as an implication only; does not alter or reclassify any committed record):

Precedence (top-down, first match wins):
1. `BLOCKED-BY-LIVE-ERROR`: confirmed-live `ERROR-FOUND` verdict or confirmed-live S1 ledger item (`PRESENT`/`MOVED`).
2. `BLOCKED-BY-OWNER-DECISION`: confirmed-live item blocked by an OPEN OD, or section-level/ID-level OPEN OD block.
3. `BLOCKED-BY-FROZEN-CHECKER-NO-OD`: confirmed-live item with an L2B `LIVE-BLOCK` checker and no governing OD.
4. `NOT-DETERMINED`: unresolved `ERROR-FOUND`/`S1`, or confirmed-live/unresolved `MISSING-PREMISE`/`NEEDS-REWORDING`/`S2` (note: `STALE-OR-SUPERSEDED` normalizes to `NEEDS-REWORDING` under Addendum 4 C2) with no recorded blocker, or cited ID not in register.
5. `READY-WITH-DISCLOSED-LIMITATION`: none of Classes 1–4, but at least one of: cited ID not `REVIEWED-CROSS-PROVIDER`; no `SECTION`/`FULL-BODY` cross-provider read; live S3/S4 item; live `CONFIRMED-WITH-CORRECTION`/`CONFIRMED-WITH-QUALIFICATION` verdict.
6. `READY-AS-LABELLED`: all cited IDs `REVIEWED-CROSS-PROVIDER` (or none), `SECTION`/`FULL-BODY` cross-provider read exists, no live item of any kind.

### Application to `S1` and `S2` (holding all non-N6 readiness-matrix inputs fixed from `data/lab/readiness_matrix-t1229-1678d3/matrix.csv`):
- **`S1` row** (baseline non-N6 state: `n_cross=3, n_same_only=2, n_unreviewed=12`, `section_xp_read = t1224-887bd5[SECTION]`, live `V3-B2-01` = `CONFIRMED-WITH-QUALIFICATION`, no ledger defects, no OD blocks, no L2B blockers):
  - Any S1 unit confirmed-live `ERROR-FOUND` $\implies$ `BLOCKED-BY-LIVE-ERROR`.
  - Else any S1 unit confirmed-live non-`FAITHFUL` (`NEEDS-REWORDING`, `MISSING-PREMISE`, `STALE-OR-SUPERSEDED`) or `UNDETERMINABLE` (with no recorded OD/L2B blocker) $\implies$ `NOT-DETERMINED`.
  - Else all 14 S1 units resolved `DEFECT-ADDRESSED` + `FAITHFUL` $\implies$ `READY-WITH-DISCLOSED-LIMITATION` (cannot reach `READY-AS-LABELLED` due to `n_same_only=2, n_unreviewed=12` and live `CONFIRMED-WITH-QUALIFICATION`).
- **`S2` row** (baseline non-N6 state: `n_cross=6, n_same_only=3, n_unreviewed=38`, `section_xp_read = t1224-887bd5[SECTION]`, live `V4-C1A-08` = `NEEDS-REWORDING`, live S3 ledger items `PC-01a`, `DIV-5`, `R24-L710`, `S2-L53`, OPEN OD-ID blocks `OD-006;OD-007;OD-010;OD-017`):
  - Any S2 unit confirmed-live `ERROR-FOUND` $\implies$ Class 1 `BLOCKED-BY-LIVE-ERROR` (while the four OPEN OD-ID dependencies remain open regardless).
  - Otherwise (whether all 9 S2 units are cleared or any remain `NEEDS-REWORDING`/`MISSING-PREMISE`/`UNDETERMINABLE`) $\implies$ `BLOCKED-BY-OWNER-DECISION` (`OD-006;OD-007;OD-010;OD-017`), because Class 2 outranks Classes 3–6.

---

## 6. Data Schema, Mechanical Verification, and Negative Controls

### 6.1 `data/lab/s1s2_persistence_xverify-t1229-7a8fb1/verdicts.csv` (23 rows, LF line endings)
Columns:
1. `unit_id` — exact ID from §2 (23 rows in §2 order)
2. `section` — `S1` or `S2`
3. `prior_verdict` — raw verdict from `t1224-887bd5/units.csv`
4. `target_file` — repo-relative path to current draft
5. `current_line` — 1-based line number in `target_file` (or `ABSENT`)
6. `quoted_text` — exact verbatim UTF-8 substring of `target_file` at `current_line` (empty iff `TEXT-ABSENT`)
7. `quoted_text_sha256` — lowercase 64-hex SHA-256 of `quoted_text` UTF-8 bytes (empty iff `TEXT-ABSENT`)
8. `cited_locators_checked` — semicolon-separated list of `<file>:<line[-line]>` locators verified inside the unit (or `NONE`)
9. `persistence_verdict` — one of the 4 tokens in §3.1
10. `faithfulness_verdict` — one of the 5 tokens in §3.2
11. `primary_evidence_locator` — semicolon-separated `<file>:<line[-line]>` locators in primary sources
12. `undeterminable_reason` — non-empty iff `persistence_verdict == UNDETERMINABLE`
13. `proposed_wording` — concrete replacement wording (prefixed `PROPOSED, NOT APPLIED:`) for any live defect; empty if `FAITHFUL`
14. `gating_pin_or_od` — named frozen checker pin or owner decision that would gate applying the edit, or `none` (never naming restricted areas)
15. `rationale` — concise evidence-based justification

### 6.2 Deterministic Checker (`sim/lab/s1s2_persistence_xverify-t1229-7a8fb1/check.py`)
Run with `python3 -I` (standard library only; read-only on committed files):
- Verifies `PREREG.md` SHA-256 matches `PREREG.sha256.txt`.
- Verifies `inputs_sha256_start.txt` and `inputs_sha256_end.txt` are byte-identical and match on-disk SHA-256 for every listed input file (task-read files only).
- Verifies `verdicts.csv` has LF-only line endings, exact 23 unit IDs with no duplicates/omissions, valid vocabulary tokens, `TEXT-ABSENT`/`FAITHFUL` mutual exclusion, `UNDETERMINABLE` reason invariant, and non-empty `primary_evidence_locator` with valid in-bounds `<file>:<line[-line]>` targets.
- Re-verifies that every non-`TEXT-ABSENT` `quoted_text` is a verbatim substring of `target_file` at `current_line` and matches `quoted_text_sha256`.
- Re-verifies every `⟦...⟧[loc: <file>:<line[-line]>]` quotation appearing inside `quoted_text`: if `persistence_verdict == DEFECT-ADDRESSED` and `faithfulness_verdict == FAITHFUL`, every cited locator MUST match its quoted text at the cited line/range of the current target file (any mismatch → nonzero exit); if `persistence_verdict == DEFECT-PERSISTS` for a locator unit, at least one cited locator MUST fail to match at the cited line/range.
- Exits 0 only if all checks pass; exits nonzero on any mismatch.

### 6.3 Required Negative Controls (on scratch copies under `$LAB_SCRATCH`)
Executed by `run_all.sh` and logged with both before (clean) and after (mutated) runs in `data/lab/s1s2_persistence_xverify-t1229-7a8fb1/controls.log`:
1. **NC1 — Shifted locator:** Shift `current_line` by `+1` on a verdict row in a scratch copy of `verdicts.csv` → `check.py` MUST exit nonzero.
2. **NC2 — Deleted quote:** Empty `quoted_text` (or delete a word from it) on a non-`TEXT-ABSENT` row → `check.py` MUST exit nonzero.
3. **NC3 — Wrong unit ID:** Replace one unit ID (e.g. `S1-L41`) with `S1-L99` → `check.py` MUST exit nonzero.
4. **NC4 — Mutated input hash:** Alter one hex digit in a scratch copy of `inputs_sha256_end.txt` → `check.py` MUST exit nonzero.
5. **NC5 — Fabricated `FAITHFUL` on absent quote:** Set `persistence_verdict=TEXT-ABSENT`, `current_line=ABSENT`, `quoted_text=""`, `quoted_text_sha256=""`, `faithfulness_verdict=FAITHFUL` on a row → `check.py` MUST exit nonzero.

### 6.4 Determinism and Output Hashes
`sim/lab/s1s2_persistence_xverify-t1229-7a8fb1/run_all.sh` runs the full pipeline twice (first into `data/lab/s1s2_persistence_xverify-t1229-7a8fb1/`, second into `$LAB_SCRATCH/run2/`), verifies byte-identical outputs (`run_compare.log`), runs all 5 negative controls (`controls.log`), verifies start/end input hashes, and writes `SHA256SUMS.txt` covering only this task's durable outputs.
