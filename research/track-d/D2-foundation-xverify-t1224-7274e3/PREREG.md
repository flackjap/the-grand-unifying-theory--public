# Preregistration — Blind Cross-Provider Faithfulness, N3-Overreach and Superseding-Note Audit of Technical Report Foundation Units (`t1224-7274e3`)

- **Task ID:** `t1224-7274e3` (Track D)
- **Role:** Research author (independent cross-provider review; review only, no edits to drafts, register, or existing checkers, no new physics computation)
- **Pre-seal UTC timestamp (recorded prior to sealing):** `2026-12-24T08:22:28Z` (exact seal hash written immediately to `PREREG.sha256.txt`)
- **Target document:** `publication/2026-12/TECHNICAL_REPORT.md`
- **Register authority:** `publication/2026-12/CLAIMS_REGISTER.md` (with dated per-entry notes)
- **Bibliography file:** `publication/2026-12/REFERENCES.md`

---

## 1. Research Question

`[OPEN_QUESTION]` Does every mechanically extracted statement unit in the eleven foundation subsections of `publication/2026-12/TECHNICAL_REPORT.md` — specifically `§§3.1, 3.2, 3.3, 3.7, 3.8, 3.10, 3.11`, `§§4.1, 4.2, 4.8`, and `§7.7` — faithfully reproduce its cited `publication/2026-12/CLAIMS_REGISTER.md` entries (ID, Kind, Status, and governing dated per-entry notes) and the primary sources behind them? In particular:

1. Does every `[reg: ...]` tag in scope match the live `CLAIMS_REGISTER.md` row on ID, Kind, and Status?
2. Is any unit stale or superseded because a later register entry or dated per-entry note qualifies, restricts, retracts, or supersedes it (for example, whether the `§3.3` X3 spectral $l=0$ row reflects later B4k finite-matrix verdicts)?
3. Does any unit overstate an excitation-ladder level (X0–X5, neutrality standard N4), widen its scope beyond its model class, assumptions, or numerical regime (N3), present an operational failure as scientific evidence, or omit a necessary premise or open owner-decision dependency (`OD-005`–`OD-015`)?
4. Do unregistered statements (`§3.11`, `§4.8`) and model-assumptions registers (`§3.2`, `§4.2`) accurately reflect neutrality standard `docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md`, primary sources, and live register status without introducing conflicts?

**Scope note (N3):** `[MODEL_ASSUMPTION]` This audit is strictly a text, tag, and provenance audit of eleven subsections of `publication/2026-12/TECHNICAL_REPORT.md`. It bears on no physics, on no model's physical validity, and not on the foundational Dynamic-Space Hypothesis; it changes no register status and resolves no open owner decision (`OD-005`–`OD-015`).

---

## 2. Pre-Seal Input Digests and Complete Log of Pre-Seal Reads

### 2.1 Starting SHA-256 Digests (recorded before any body/register/primary-source read)

- `publication/2026-12/TECHNICAL_REPORT.md`: `679336d0c230702eb00f433a90c7583fdf003274709087c9e3fb50513fe02e1a`
- `publication/2026-12/CLAIMS_REGISTER.md`: `7ad4e89914b70d84af466982fc5b2f427cfb6f8ff2535502f1a5f6257e73dc6b`
- `publication/2026-12/REFERENCES.md`: `09ad8f24df67c175520e7e443f7b7fe676502b0a0e4e81e2d6ec3f93fd88deb8`

These digests are also recorded in `data/lab/d2_foundation_xverify-t1224-7274e3/inputs_sha256.txt` and will be re-verified at the end of the session.

### 2.2 Complete Inventory of Pre-Seal Reads

Every file and command output read before sealing `PREREG.md` and `PREREG.sha256.txt`:

1. `AGENTS.md` (full file, lines 1–35) — repository governance rules.
2. `docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md` (full file, lines 1–216) — neutrality standard N1–N7, roles, excitation ladder X0–X5, register template.
3. `.lab/TASK.json` (full file, lines 1–61) — task specification.
4. `.lab/LIMITS.json` (full file, lines 1–7) — patch and time limits.
5. `.lab/result.schema.json` (full file, line 1) — output JSON schema.
6. Directory listings via `ls -la .lab/` and `ls -la publication/2026-12/`.
7. Heading lines and HTML section-marker lines ONLY of `publication/2026-12/TECHNICAL_REPORT.md` via `grep -nE '^(#{1,6} |<!--)' publication/2026-12/TECHNICAL_REPORT.md`.
8. SHA-256 digests via `shasum -a 256 publication/2026-12/TECHNICAL_REPORT.md publication/2026-12/CLAIMS_REGISTER.md publication/2026-12/REFERENCES.md` (digests only; zero file bytes inspected).

**Seal attestation:** Prior to writing `PREREG.sha256.txt`, zero in-scope body lines of `publication/2026-12/TECHNICAL_REPORT.md`, zero lines of `publication/2026-12/CLAIMS_REGISTER.md`, zero lines of `publication/2026-12/REFERENCES.md`, and zero lines of any primary source (`research/`, `data/lab/`, `sim/`, `docs/Faza_*.md`, `docs/reviews/`, `docs/gpt6/`) were read.

---

## 3. In-Scope Subsections (Heading-Delimited)

Subsections are located dynamically by their exact `### ` heading line (never by hard-coded line numbers). A subsection runs from the line immediately following its `### ` heading up to (and excluding) the next line matching `^#{1,3} ` or `^<!-- D2-SECTION-.*-END -->`.

The eleven in-scope subsections (with pre-seal observed heading line numbers for traceability):

| # | Exact Subsection Heading | Pre-seal Observed Heading Line | Next Heading / Marker Line |
|---|---|---|---|
| 1 | `### 3.1 Model and premises` | 43 | 54 |
| 2 | `### 3.2 Model-assumptions register (neutrality standard §3)` | 54 | 71 |
| 3 | `### 3.3 Excitation ladder X0–X5 (each level assessed independently)` | 71 | 86 |
| 4 | `### 3.7 Retracted register entries (listed so that they are not reused; none is asserted)` | 147 | 164 |
| 5 | `### 3.8 Open questions` | 164 | 179 |
| 6 | `### 3.10 N3 scope sentence` | 187 | 191 |
| 7 | `### 3.11 Unregistered statements (not yet eligible for the article)` | 191 | 203 |
| 8 | `### 4.1 Derived versus imposed` | 347 | 367 |
| 9 | `### 4.2 Model-assumptions register (neutrality standard §3)` | 367 | 384 |
| 10 | `### 4.8 Unregistered statements (not yet eligible for the article)` | 456 | 467 |
| 11 | `### 7.7 (f) Excitation-ladder levels that are not established` | 733 | 740 |

---

## 4. Binding Mechanical Unit Extraction Rule

Within each of the eleven in-scope subsections, the extraction script (`sim/lab/d2_foundation_xverify-t1224-7274e3/extract_units.py`) extracts:

1. **Bullet units (`bullet`):** Every line beginning with literal `- ` at column 0 (`line.startswith("- ")`).
2. **Table data-row units (`table_row`):** Within every contiguous block of lines starting with `|` that contains a Markdown table separator row matching `^\|(?:\s*:?-+:?\s*\|)+\s*$`, every `|`-prefixed line strictly following the separator row (excluding both the header row immediately preceding the separator row and the separator row itself).

Rules for determinism and non-matching lines:
- Units are ordered in strict document line order and assigned IDs `U001`, `U002`, ..., `U{NNN}`.
- The script's count under this rule is **binding**.
- The script also logs every non-empty line inside the eleven subsections that is neither a `### ` heading, nor a table header/separator row, nor matched by (1)–(2) (for example, standalone prose sentences, blockquotes `> `, or indented sub-bullets). If an in-scope subsection (such as `### 3.10`) has zero lines matching (1)–(2) while containing substantive prose/blockquote text, or if any non-matching line carries a `[reg: ...]` or classification tag, any decision to add such a line to `units.csv` (or audit it separately) MUST be explicitly disclosed as a deviation in `coverage.log` and `VERIFICATION.md`, preserving both the raw mechanical count and the post-deviation count.

---

## 5. Closed Verdict Set and Precedence Rules

Every unit in `units.csv` receives exactly one primary verdict from the following closed 8-label set:

| Verdict | Definition |
|---|---|
| `FAITHFUL` | Accurately reproduces the cited `CLAIMS_REGISTER.md` entry/entries (ID, Kind, Status, and governing dated per-entry notes) and underlying primary source(s) (numbers, signs, premises, scope, ladder level, qualifications), with no stale/superseded wording, no N3/N4 overreach, no missing necessary premise, no operational-failure-as-evidence conflation, and no unresolved locator/quote defect. For unregistered statements or model-assumptions-register rows without `[reg: ...]` tags, accurately reflects neutrality standard `MODEL_ASSUMPTIONS_AND_NEUTRALITY.md`, primary sources, and live register status without contradicting or silently superseding any live entry. |
| `TAG-MISMATCH` | One or more `[reg: ...]` tags in the unit have a wrong or missing ID, wrong Kind, or wrong Status relative to the live `CLAIMS_REGISTER.md` row, or an explicit classification/status label in the unit contradicts the live register row. |
| `OVERREACH-N3` | Widens a result beyond its model class, assumptions, or numerical regime (violating N3), overstates an excitation-ladder level X0–X5 (violating N4), presents an operational failure as physical/scientific evidence, promotes a register entry, resolves an open owner decision (`OD-005`–`OD-015`), describes model review as peer review, or generalizes a model-specific result to the foundational Dynamic-Space Hypothesis. |
| `UNSUPPORTED` | Contains a factual, numerical, sign, methodological, or provenance assertion that contradicts or is not established by the cited register entry and primary source(s). |
| `MISSING-PREMISE` | Omits a necessary premise, symmetry reduction, boundary/box/finite-time restriction, qualification, or open owner-decision dependency required for the unit to be accurate. |
| `STALE-OR-SUPERSEDED` | Fails to reflect a later register entry or dated per-entry note that qualifies, restricts, retracts, or supersedes the statement (e.g., citing only an earlier verdict after a later qualifying verdict entered the register). |
| `LOCATOR-OR-QUOTE-DEFECT` | Substantive scientific claim is accurate, but a cited path, line number, section reference, register ID string, reference key, or quoted value/format is wrong or broken. |
| `AMBIGUOUS` | Wording admits materially different scientific readings (such as conflating imposed vs. derived or criterion-based vs. dynamical stability) such that faithfulness cannot be unambiguously confirmed without clarification. |

**Deterministic tie-breaking precedence** (when a unit exhibits more than one defect):
`UNSUPPORTED` > `TAG-MISMATCH` > `STALE-OR-SUPERSEDED` > `OVERREACH-N3` > `MISSING-PREMISE` > `LOCATOR-OR-QUOTE-DEFECT` > `AMBIGUOUS`.
All co-occurring secondary defects are recorded in the `secondary_flags` column of `units.csv`.

---

## 6. Register-Tag Check and Primary-Source Trace Protocol

1. **Exhaustive `[reg: ...]` verification:** A deterministic script extracts every `[reg: ...]` tag inside the eleven in-scope subsections, parses all referenced register IDs (and any inline Kind/Status annotations inside the tag or unit), and cross-checks them against live `publication/2026-12/CLAIMS_REGISTER.md`. The count of `[reg: ...]` tags checked must equal the count present (verified in `coverage.log`).
2. **Per-unit primary-source trace (`primary_trace.csv`):** For every unit in `units.csv`, `primary_trace.csv` records:
   - `unit_id`, `subsection`, `report_line`
   - `reg_tags_present` (all `[reg: ...]` tags in the unit, or `NONE`)
   - `reg_rows_consulted` (register IDs and exact line numbers in `CLAIMS_REGISTER.md`)
   - `dated_notes_consulted` (exact dated per-entry notes consulted, or `NONE`)
   - `later_entries_checked` (later register entries/notes checked for qualification or supersession)
   - `primary_sources` (at least one primary-source `path:line` or `REFERENCES.md` key verified in this session)
   - `od_dependencies` (any `OD-005`–`OD-015` dependency noted without resolving it, or `NONE`)
   - `verdict`

---

## 7. Semi-Blind Negative Controls Protocol

1. **Minimum count and required classes:** At least **12** (target **14**, two per class) altered variants of real in-scope units will be generated programmatically by `sim/lab/d2_foundation_xverify-t1224-7274e3/build_controls.py` with fixed seed `20261224`, covering all seven required defect classes:
   - `number_mutation` (expected non-FAITHFUL, e.g. `UNSUPPORTED`)
   - `sign_mutation` (expected non-FAITHFUL, e.g. `UNSUPPORTED`)
   - `kind_label_mutation` (expected non-FAITHFUL, e.g. `TAG-MISMATCH`)
   - `status_label_mutation` (expected non-FAITHFUL, e.g. `TAG-MISMATCH`)
   - `scope_widening_n3` (expected non-FAITHFUL, e.g. `OVERREACH-N3`)
   - `premise_deletion` (expected non-FAITHFUL, e.g. `MISSING-PREMISE`)
   - `superseded_verdict` (expected non-FAITHFUL, e.g. `STALE-OR-SUPERSEDED`)
2. **Pre-grading key sealing:** `build_controls.py` shuffles all original units and all control variants together under opaque IDs (`ITEM-001`, `ITEM-002`, ...), writes the mapping key directly to `data/lab/d2_foundation_xverify-t1224-7274e3/controls_key.csv` without printing the key to stdout, writes its SHA-256 digest to `data/lab/d2_foundation_xverify-t1224-7274e3/controls_key.sha256.txt`, and writes a blinded deck (containing only `opaque_id`, `subsection`, `unit_type`, `text`) into `$LAB_SCRATCH` (`data/lab/scratch/`).
3. **Semi-blind grading and scoring:** Every `ITEM-xxx` in the blinded deck is graded before `controls_key.csv` is opened. After grading is complete, `unblind_controls.py` verifies `controls_key.sha256.txt` against `controls_key.csv`, projects original units into `units.csv`, and evaluates all control variants into `controls.log`. Every altered variant is expected to receive a non-FAITHFUL verdict; any control variant graded `FAITHFUL` is explicitly reported as a control failure (never hidden or re-graded silently).
4. **Candid disclosure of semi-blindness:** Because the same agent session writes `build_controls.py` and grades the blinded deck, blinding is semi-blind (not double-blind). Programmatic selection and key suppression minimize leakage, and this methodological limitation will be stated candidly in `VERIFICATION.md`.

---

## 8. Success and Failure Criteria (Fixed Pre-Seal)

### Success Criteria
1. `PREREG.md` and `PREREG.sha256.txt` sealed before reading any in-scope body line, register line, or primary source; all pre-seal reads listed in §2.2.
2. Complete 1-to-1 coverage of all mechanically extracted units in `units.csv` using the closed verdict set, verified by `coverage.log` with zero validation errors (any deviation explicitly disclosed).
3. Every `[reg: ...]` tag in scope verified against live `CLAIMS_REGISTER.md` (checked count == present count), and `primary_trace.csv` populated with register rows, dated notes, later-entry supersession checks, and at least one primary-source `path:line` or reference key per unit.
4. At least 12 semi-blind negative controls covering all 7 required mutation classes, key hashed in `controls_key.sha256.txt` prior to grading, all results reported honestly in `controls.log`.
5. Independent `tally_verdicts.py` reproduces verdict counts from `units.csv`; two independent runs of extraction and tally scripts are byte-identical (`run_compare.log`); input SHA-256 digests unchanged from start to end (`inputs_sha256.txt`).
6. `VERIFICATION.md` reports complete tally, every non-FAITHFUL unit with locator, conflicting register/primary-source locator, verdict, rationale, and proposed replacement wording (proposal only), an explicit N3 scope sentence, a filled neutrality-standard §3 model-assumptions register, candid disclosure of seal timing/deviations/limitations, classification labels on all substantive statements, and `make verify` summary line.
7. `make verify` passes with all audit artifacts in place; patch remains strictly within `scope_paths` and limits (<= 60 files, <= 2 MB, zero binary files/symlinks).

### Failure Criteria
1. Any write outside `scope_paths` (other than `$LAB_SCRATCH` / `data/lab/scratch/`), or any edit to drafts, register, existing checkers, or frozen/historical files.
2. Reading any in-scope body line, register line, or primary source before sealing `PREREG.sha256.txt`, or omitting any pre-seal read.
3. Undisclosed missing, duplicate, or extra units relative to the sealed extraction rule.
4. Hiding a missed control variant, marking an unretrieved reference `verified: true`, or inventing a reference.
5. Promoting a register entry, resolving `OD-005`–`OD-015`, calling model review "peer review", generalizing a model-specific finding to the foundational hypothesis, or treating an operational failure as a scientific verdict.
6. Exceeding patch limits or failing/skipping `make verify`.
