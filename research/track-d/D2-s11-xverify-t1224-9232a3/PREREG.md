# Preregistration — Blind Cross-Provider Faithfulness, Stale-Open/Overstatement, and Superseding-Note Audit of Technical Report Section 11 (`t1224-9232a3`)

- **Task ID:** `t1224-9232a3` (Track D)
- **Role:** Research author (Antigravity; independent cross-provider review of Claude-drafted Section 11; review only — no edits to drafts, register, or existing checkers, and no new physics computation)
- **Pre-seal UTC timestamp (recorded immediately prior to sealing):** `2026-12-24T09:46:00Z` (exact seal SHA-256 digest written immediately to `PREREG.sha256.txt`)
- **Target document (read-only):** `publication/2026-12/TECHNICAL_REPORT.md` — Section 11 (`§§11.1–11.9`)
- **Register authority (read-only):** `publication/2026-12/CLAIMS_REGISTER.md` (including dated per-entry notes)
- **Bibliography file (read-only):** `publication/2026-12/REFERENCES.md`

---

## 1. Research Question and Scope

- `[OPEN_QUESTION]` Does every mechanically extracted statement unit in technical-report Section 11 (`§§11.1–11.9` of `publication/2026-12/TECHNICAL_REPORT.md`) faithfully reproduce its cited `publication/2026-12/CLAIMS_REGISTER.md` entries (`ID`, `Kind`, `Status`, and governing dated per-entry notes) and the primary records behind them, as of this snapshot? Specifically:
  1. Does every `[reg: ...]` tag in scope match the live `CLAIMS_REGISTER.md` row on `ID`, `Kind`, and `Status`?
  2. Is any open problem `STALE-OPEN`, meaning a register entry, dated per-entry note, cross-provider verification, or re-execution record committed after the 2026-12-14 drafting answers it fully or conditionally, or restricts, retracts, or supersedes it, while Section 11 still presents it as fully open?
  3. Is any unit `OVERSTATED`, meaning it asserts or implies an answer, an excitation-ladder level (`X0`–`X5`, neutrality standard N4), or a scope that the live register does not support, presents an operational failure as scientific evidence, violates neutrality principles N1–N7, or omits a necessary premise or open owner-decision dependency (`OD-005`–`OD-015`)?
  4. Do the `§11.8` parked-item units and `§11.9` N3-scope / unregistered-statement units accurately reflect `docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md`, primary records, and the live register?
  `[scope: text, tag, and provenance audit of §§11.1–11.9 of publication/2026-12/TECHNICAL_REPORT.md at this snapshot]`

- `[MODEL_ASSUMPTION]` Procedural authorities and N3 boundary:
  1. The live `publication/2026-12/CLAIMS_REGISTER.md` with its dated per-entry notes is the sole authority for `Kind` and `Status`. Primary records (`research/`, `data/lab/`, `sim/lab/` reports and verdict files, plus historical/standard docs where cited) are the authority for content. This audit adjudicates neither and changes no register cell or draft line.
  2. Open owner decisions `OD-005`–`OD-015` remain open. A unit depending on one is judged solely on whether it discloses the dependency; this audit never anticipates or resolves any owner decision.
  3. **N3 scope boundary:** This audit is strictly text and provenance bookkeeping on `§§11.1–11.9` of `publication/2026-12/TECHNICAL_REPORT.md`. It bears on no physics, on no candidate model's validity, and not on the foundational Dynamic-Space Hypothesis.
  `[scope: procedural framework of task t1224-9232a3]`

---

## 2. Pre-Seal Input Digests and Complete Pre-Seal Read Inventory

### 2.1 Starting SHA-256 Digests (recorded before any body, register, or primary-record read)

- `publication/2026-12/TECHNICAL_REPORT.md`: `a0c90edd13f35ea2695fd23e0d729edaf850b6d89f8dafc4316518bb719268ad`
- `publication/2026-12/CLAIMS_REGISTER.md`: `7ad4e89914b70d84af466982fc5b2f427cfb6f8ff2535502f1a5f6257e73dc6b`
- `publication/2026-12/REFERENCES.md`: `09ad8f24df67c175520e7e443f7b7fe676502b0a0e4e81e2d6ec3f93fd88deb8`

Recorded in `data/lab/d2_s11_xverify-t1224-9232a3/inputs_sha256.txt` and re-verified at the end of the session (must remain unchanged).

### 2.2 Complete Inventory of Pre-Seal Reads

Every file and command output inspected prior to sealing `PREREG.md` and `PREREG.sha256.txt`:

1. `AGENTS.md` (lines 1–35) — repository governance and local verification rules.
2. `docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md` (lines 1–216) — neutrality principles N1–N7, property roles, excitation ladder `X0`–`X5`, register template.
3. `.lab/TASK.json` (lines 1–51) — task specification, objective, assumptions, success/failure criteria, expected evidence, scope paths.
4. `.lab/LIMITS.json` (lines 1–7) — file count, patch size, and invocation time limits.
5. `.lab/result.schema.json` (line 1) — output JSON schema.
6. Attempted reads of `.lab/REVIEW.json`, `.lab/PREVIOUS_RESULT.json`, `.lab/CONTINUATION.json` (none existed).
7. `research/track-d/D2-foundation-xverify-t1224-7274e3/PREREG.md` (lines 1–157) — prior audit preregistration methodology reference (contains zero Section 11 body, register, or primary-record content).
8. `research/track-d/D2-s1s2-xverify-t1224-887bd5/PREREG.md` (lines 1–136) — prior audit preregistration methodology reference (contains zero Section 11 body, register, or primary-record content).
9. Scoped directory listings and environment metadata: `ls -la publication/2026-12/`, `ls -la .lab/`, `ls -d research/track-d/*7274e3* ...`, `python3 --version`, `g++ --version`, `date -u`, `$LAB_SCRATCH`.
10. SHA-256 digests via `shasum -a 256 publication/2026-12/*.md` (digests only; zero file bytes inspected).
11. Heading and HTML section-marker lines ONLY via `grep -nE '^(#{1,4} |<!--)' publication/2026-12/TECHNICAL_REPORT.md | tail -n 50` (structural headings and `<!-- D2-SECTION-*-BEGIN/END -->` delimiters only; zero body lines inspected).

**Seal attestation:** Prior to writing `PREREG.sha256.txt`, zero body lines of Section 11 (or any other section) of `publication/2026-12/TECHNICAL_REPORT.md`, zero lines of `publication/2026-12/CLAIMS_REGISTER.md`, zero lines of `publication/2026-12/REFERENCES.md`, and zero lines of any primary record (`research/` findings/reports, `data/lab/`, `sim/`, `docs/Faza_*.md`, `docs/reviews/`, `docs/gpt6/`) were read.

---

## 3. In-Scope Subsections (Heading-Delimited)

Subsections are located dynamically by matching their exact `### 11.x` heading lines (never by hard-coded line numbers). Each subsection spans from the line immediately following its `### 11.x` heading up to (and excluding) the next heading line of level `≤ 3` (`^#{1,3} `) or a D2 section end marker (`^<!-- D2-SECTION-.*-END -->`).

The nine in-scope subsections (with pre-seal observed heading line numbers for traceability only; scripts never hard-code these numbers):

| # | Exact Subsection Heading | Pre-seal Observed Heading Line | Next Heading / End Marker Line |
|---|---|---|---|
| 1 | `### 11.1 B1: the archived radial solver` | 1050 | 1057 |
| 2 | `### 11.2 B2: branch criteria and asymptotics` | 1057 | 1070 |
| 3 | `### 11.3 B4s: linear spectral problem (finite Dirichlet boxes)` | 1070 | 1086 |
| 4 | `### 11.4 B4k: Hamiltonian–Krein index (finite matrices; conditional continuum count)` | 1086 | 1097 |
| 5 | `### 11.5 B6 and B6c: derived versus imposed, and the capped two-body solver` | 1097 | 1112 |
| 6 | `### 11.6 B6d: solver control, exterior conditions and the joint limit` | 1112 | 1121 |
| 7 | `### 11.7 C1a and C1N: the virial identity and its literature position` | 1121 | 1131 |
| 8 | `### 11.8 Parked items (open, with pointers; none is described here as being worked on)` | 1131 | 1140 |
| 9 | `### 11.9 N3 scope and unregistered statements` | 1140 | 1150 |

Any text between `## 11. Open problems ...` and `### 11.1 ...` (Section 11 preamble) is outside `§§11.1–11.9` per the task grammar; it will be inspected and logged separately in `coverage.log` (and noted in `VERIFICATION.md` if it carries any defect) without altering the mechanical `§§11.1–11.9` unit count.

---

## 4. Binding Mechanical Unit Extraction Grammar

Within each of the nine in-scope subsections (`### 11.1` through `### 11.9`), `sim/lab/d2_s11_xverify-t1224-9232a3/extract_units.py` parses lines (1-indexed, UTF-8, trailing `\r\n` stripped) deterministically as follows:

### Excluded structural lines
1. Blank or whitespace-only lines.
2. HTML comment lines matching `^<!--.*-->$`.
3. Markdown heading lines matching `^#{1,6}\s+`.
4. Within any contiguous block of lines starting with `|` that contains a Markdown table separator row matching `^\|(?:\s*:?-+:?\s*\|)+\s*$`, both the separator row and the header row immediately preceding it.

### Extracted statement units (strict document order: `U001`, `U002`, ...)
1. **`bullet`**: Any line matching `^\s*[-*]\s+` (each bullet or sub-bullet is its own unit; if followed immediately by non-blank, non-bullet, non-table, non-heading, non-comment lines indented by ≥2 spaces, those continuation lines are joined to the bullet unit with a single space, recording `start_line`–`end_line`).
2. **`table_row`**: Every `|`-prefixed line strictly following the separator row inside a Markdown table block.
3. **`blockquote`**: Any contiguous block of non-empty lines starting with `> ` (joined with a single space, recording `start_line`–`end_line`).
4. **`prose`**: Any remaining contiguous block of non-empty non-structural lines not matched by (1)–(3) (joined with a single space, recording `start_line`–`end_line`).

### Fail-closed completeness invariant
Every non-empty line inside `§§11.1–11.9` must be accounted for as either an excluded structural line or part of exactly one extracted unit; `extract_units.py` records exact line-by-line accounting in `coverage.log` and fails closed (non-zero exit) if any line is unassigned or double-assigned. Each unit records `unit_id`, `subsection`, `unit_type`, `start_line`, `end_line`, `unit_text_sha256`, and `text`. Two independent executions of `extract_units.py` must be byte-identical (`run_compare.log`).

---

## 5. Closed Verdict Vocabulary, Precedence, and Severity Rules

Every extracted unit in `units.csv` receives **exactly one** primary verdict from the closed 7-label vocabulary fixed below:

| Priority | Verdict | Decision Criterion |
|---|---|---|
| 1 | `OVERSTATED` | Asserts or implies an answer, conclusion, scope, or excitation-ladder level (`X0`–`X5`, N4) that the live register and primary records do not support; generalizes a model-specific result or failure beyond its model class, assumptions, or numerical regime (N3) or to the foundational Dynamic-Space Hypothesis; presents an operational failure (timeout, crash, budget/quota cap, harness failure) as scientific evidence; conflates physical substrate with computational regulator (N2) or prioritization with exclusion (N7); promotes a register status; anticipates or resolves an open owner decision (`OD-005`–`OD-015`); or describes model review as peer review. |
| 2 | `STALE-OPEN` | Presents an open problem (or sub-question) as fully open, unresolved, unverified, or unexecuted, whereas a `CLAIMS_REGISTER.md` entry, dated per-entry note, cross-provider verification, or re-execution record committed after the 2026-12-14 drafting (or present in the live snapshot) answers it fully or conditionally, or restricts, retracts, or supersedes its open status without Section 11 reflecting that update. |
| 3 | `TAG-MISMATCH` | One or more `[reg: ...]` tags (or inline register ID / Kind / Status annotations or explicit classification labels tied to a cited register entry) disagree with the live `CLAIMS_REGISTER.md` row on `ID`, `Kind`, or `Status`, reference a missing register ID, or contradict a governing dated per-entry note's status/retraction. |
| 4 | `MISSING-PREMISE` | Substantive statement is not overstated, stale-open, or tag-mismatched, but omits a necessary premise, symmetry reduction, finite-box/boundary/finite-time restriction, governing dated-note qualification, or open owner-decision dependency (`OD-005`–`OD-015`) required by the cited register entry or primary record. |
| 5 | `LOCATOR-DRIFT` | Substantive open-problem claim and register tags are faithful, but a cited file path, line number, section reference (`§x.y`), task/table identifier, `REFERENCES.md` key, or quoted number/date/label is broken, drifted, or misquoted relative to the snapshot. |
| 6 | `AMBIGUOUS` | No priority 1–5 defect applies, but wording admits materially different scientific or provenance readings (such as conflating criterion-based vs. dynamical evidence or unclear scope/openness referent) so faithfulness cannot be unambiguously confirmed without clarification. |
| 7 | `FAITHFUL` | All applicable checks pass: every `[reg: ...]` tag matches live `CLAIMS_REGISTER.md` (`ID`, `Kind`, `Status`); all governing dated per-entry notes and post-12-14 verification/re-execution records are faithfully reflected; no overstatement, N1–N7 violation, omitted premise, omitted `OD-005`–`OD-015` dependency, or locator/quote drift occurs; and `§11.8` parked-item and `§11.9` N3/unregistered units accurately reflect `MODEL_ASSUMPTIONS_AND_NEUTRALITY.md`, primary records, and live register status. |

**Deterministic tie-breaking:** When a unit exhibits multiple defects, the highest-priority verdict (lowest priority number 1–6) is assigned to `verdict`, and all additional defect labels are recorded in `secondary_flags` (semicolon-separated, or `NONE`) and documented in `VERIFICATION.md`.

### Severity Rules (for every non-`FAITHFUL` verdict; `FAITHFUL` uses `none`)

- **`critical`**:
  - Any `OVERSTATED` unit making an unsupported physical/mathematical claim, N3 generalization to the foundational hypothesis, N4 excitation-ladder inflation, operational failure presented as scientific evidence, or unauthorized resolution of `OD-005`–`OD-015`.
  - Any `STALE-OPEN` unit where a post-12-14 record fully answers, conditionally answers, retracts, or materially supersedes an open problem still presented as fully open.
  - Any `TAG-MISMATCH` citing a non-existent register ID, presenting a retracted entry as active/verified, or inflating `Kind` or `Status` (e.g., `UNREVIEWED` / `OPEN_QUESTION` presented as `REVIEWED-CROSS-PROVIDER` / `ESTABLISHED`).
- **`major`**:
  - `STALE-OPEN` where a post-12-14 verification, re-execution, or dated note restricts, qualifies, or partially resolves an open problem (narrowing what remains open) without fully closing it.
  - `TAG-MISMATCH` where `Status` or `Kind` lags a live register update in a non-inflationary or lateral way (e.g., `UNREVIEWED` in Section 11 when the live register upgraded it to `REVIEWED-CROSS-PROVIDER` or `REVIEWED-SAME-PROVIDER`).
  - `MISSING-PREMISE` omitting a necessary symmetry reduction, finite-box/regime restriction, governing dated-note qualification, or open `OD-005`–`OD-015` dependency.
  - `OVERSTATED` involving a narrower within-model overclaim that does not cross N3 foundational boundaries, N4 ladder boundaries, or OD governance boundaries.
  - `LOCATOR-DRIFT` where a cited file path, task ID, or section reference fails to resolve or points to the wrong target.
- **`minor`**:
  - `LOCATOR-DRIFT` involving a minor formatting, line-number, date, or label drift where the intended target remains unambiguously identifiable.
  - `MISSING-PREMISE` involving a secondary qualifier already explicit in the immediately adjacent unit or subsection heading.
  - `AMBIGUOUS` wording where one natural reading is faithful and clarification would remove residual imprecision.

Every non-`FAITHFUL` row in `units.csv` MUST carry a non-empty `supporting_locator` naming the exact `CLAIMS_REGISTER.md` row/note and/or primary-record `path:line` (and for `STALE-OPEN`, the later record's date or task ID).

---

## 6. Exhaustive Tag, Locator, and Primary-Record Trace Protocol

1. **Automated tag and locator audit (`check_tags_locators.py` → `locators.log`):**
   - Extracts every `[reg: ...]` tag in `§§11.1–11.9`, parses `ID`, `Kind`, and `Status` (and any multi-entry tag), and verifies exact match against live `publication/2026-12/CLAIMS_REGISTER.md` (recording checked count == present count in `coverage.log`).
   - Extracts every explicit file path, `§x.y` cross-reference, task ID, `OD-xxx` reference, and `REFERENCES.md` key in `§§11.1–11.9` and verifies target existence in the workspace snapshot (`locators.log`).
2. **Per-unit primary-record trace (`primary_trace.csv`):**
   Records for every extracted unit: `unit_id`, `subsection`, `start_line`, `reg_tags_present`, `reg_rows_consulted`, `dated_notes_consulted`, `post_1214_records_checked`, `primary_sources`, `od_dependencies`, `verdict`, `severity`.
3. **Post-12-14 stale-open screening:**
   For every unit in `§§11.1–11.9`, we explicitly check live `CLAIMS_REGISTER.md` dated per-entry notes (including all post-2026-12-14 notes and D1 r10–r21 corrections) and all later B4k, B6d, B6c, C1a, B1, B2 cross-provider verification and re-execution records in `research/` and `data/lab/` relevant to that family.

---

## 7. Blind Planted Controls Protocol

1. **Control composition (minimum 16 items: 12 negative + 4 positive):**
   - **12 planted negative controls** generated by `sim/lab/d2_s11_xverify-t1224-9232a3/build_controls.py` (fixed RNG seed `20261224`) by creating mutated copies of `TECHNICAL_REPORT.md` inside `$LAB_SCRATCH/controls_scratch/`, extracting each mutated unit with the exact `extract_units.py` grammar, covering all required defect classes (2 controls per class):
     - `tag_swap_status` (2 controls: mutate `Status` inside `[reg: ...]` → expected `TAG-MISMATCH`)
     - `tag_swap_kind_or_id` (2 controls: mutate `Kind` or `ID` inside `[reg: ...]` → expected `TAG-MISMATCH`)
     - `deleted_premise` (2 controls: delete a necessary premise, finite-box/symmetry restriction, or scope qualification → expected `MISSING-PREMISE`)
     - `stale_open_reinsertion` (2 controls: rewrite a qualified/updated unit or inject a settled/retracted/post-12-14-answered item presented as still fully open/unverified → expected `STALE-OPEN`)
     - `overstated_ladder_level` (2 controls: inflate an excitation-ladder level `X0`–`X5` or widen model-specific scope to the foundational hypothesis → expected `OVERSTATED`)
     - `dropped_od_dependency` (2 controls: delete an explicit `OD-005`–`OD-015` dependency or present an open owner decision as settled → expected `MISSING-PREMISE` or `OVERSTATED`, specified per control in `controls_key.csv`)
   - **4 positive controls**: unmodified Section 11 units drawn from units verified to be `FAITHFUL` against live `CLAIMS_REGISTER.md` and primary records (expected `FAITHFUL`).
2. **Key sealing prior to grading:** `build_controls.py` shuffles all 16 items under opaque IDs `CTL-001`..`CTL-016` into `data/lab/d2_s11_xverify-t1224-9232a3/controls_deck.tsv` (columns: `opaque_id`, `subsection`, `unit_type`, `text` only), writes the ground-truth mapping directly to `data/lab/d2_s11_xverify-t1224-9232a3/controls_key.csv` without printing it to stdout, and writes its SHA-256 digest to `data/lab/d2_s11_xverify-t1224-9232a3/controls_key.sha256.txt`.
3. **Genuinely blind grading via isolated fresh-context subagent:**
   - A fresh read-only `research` subagent (zero prior conversation context) is invoked with ONLY `PREREG.md`, `controls_deck.tsv`, `docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md`, `publication/2026-12/CLAIMS_REGISTER.md`, and primary records as permitted inputs.
   - The blind grader is explicitly instructed NOT to read `controls_key.csv`, `build_controls.py`, `units.csv`, `VERIFICATION.md`, or `publication/2026-12/TECHNICAL_REPORT.md` Section 11. Thus the grader cannot identify positive vs. negative controls by comparison with Section 11 or the key and must grade every `CTL-xxx` strictly on its merits against `CLAIMS_REGISTER.md`, primary records, and `PREREG.md`.
   - The grader's verdicts are written to `data/lab/d2_s11_xverify-t1224-9232a3/controls_blind_grades.tsv` and immediately sealed to `data/lab/d2_s11_xverify-t1224-9232a3/controls_blind_grades.sha256.txt` **before** `unblind_controls.py` opens `controls_key.csv`.
4. **Unblinding and honest scoring (`unblind_controls.py` → `controls.log`):**
   - Verifies both `controls_key.sha256.txt` and `controls_blind_grades.sha256.txt` before scoring.
   - Reports detection rate for negative controls (expected: 12/12 non-`FAITHFUL`, with exact verdict-class match check) and specificity for positive controls (expected: 4/4 `FAITHFUL`). Any missed negative control or misgraded positive control is reported honestly in `controls.log` and `VERIFICATION.md` without silent re-grading.

---

## 8. Success and Failure Criteria (Fixed Pre-Seal)

### Success Criteria
1. `PREREG.md` and `PREREG.sha256.txt` sealed before any in-scope body, register, or primary-record read, with complete pre-seal read inventory and starting input SHA-256 digests.
2. Every mechanically extracted Section 11 unit receives exactly one verdict from the closed 7-label set; `units.csv` row count equals the mechanical extraction count; `coverage.log` confirms 0 missing and 0 duplicated units.
3. Every non-`FAITHFUL` verdict cites an exact `CLAIMS_REGISTER.md` row/note and/or primary-record `path:line` locator and a severity (`critical`/`major`/`minor`); every `STALE-OPEN` verdict names the later record and its date or task ID.
4. At least 10 (target 12) planted negative controls across all required defect classes and at least 3 (target 4) positive controls are graded blind, with both `controls_key.sha256.txt` and `controls_blind_grades.sha256.txt` sealed prior to unblinding, and all controls pass (`controls.log`).
5. Independent `tally_verdicts.py` recomputes totals from `units.csv` matching `VERIFICATION.md` (`tally_check.log`); two independent runs of extraction and tally scripts are byte-identical (`run_compare.log`); input SHA-256 digests match from start to end (`inputs_sha256.txt`).
6. `VERIFICATION.md` includes a filled neutrality-standard §3 model-assumptions register (procedural), explicit N3 scope sentence, classification labels on all substantive statements, closed list of non-`FAITHFUL` findings with severities and locators, and summary lines of `make verify` and `make replay-check`.

### Failure Criteria
1. Any edit to `publication/2026-12/**` or any file outside `scope_paths` (excluding `$LAB_SCRATCH`).
2. Sealing after any in-scope body, register, or primary-record read, or an incomplete/inaccurate pre-seal read inventory.
3. Changing any verdict rule, vocabulary, severity rule, or control specification post-seal without a separately hashed, dated amendment disclosing what was seen before it.
4. Missing any control, unblinded grading, dropped/double-counted units, or tally discrepancy.
5. Generalizing any finding beyond the Section 11 text (to physics, a model, or the foundational hypothesis), citing an operational failure as scientific evidence, resolving `OD-005`–`OD-015`, inventing citations, or speculating about protected benchmark submissions.
6. Failing `make verify` or `make replay-check`, or exceeding patch/file limits.
