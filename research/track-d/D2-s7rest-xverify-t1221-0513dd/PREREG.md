# Pre-Registered Audit Protocol (Advance-Sealed): `D2-s7rest-xverify-t1221-0513dd`

- **Task ID:** `t1221-0513dd` (Track D — blind cross-provider text audit)
- **Author / Auditor:** Antigravity (independent cross-provider audit; fresh Claude session reviews)
- **Seal timestamp (UTC):** `2026-12-21T10:50:00Z` (self-attested; see §7)
- **Scope:** Read-only text audit of `publication/2026-12/TECHNICAL_REPORT.md` subsections **§7.1, §7.9, §7.10, §7.11, and §7.12** against `publication/2026-12/CLAIMS_REGISTER.md`, `publication/2026-12/REFERENCES.md`, and their underlying primary sources.
- **No-edits guarantee:** This audit edits **no** draft, register, report, reference file, checker script, or frozen/historical document. It promotes **no** register entry and decides **no** open owner decision.

---

## 1. Research Question, Success Criteria, and Failure Criteria

### 1.1 Question
Does every classified statement unit (bullet line, table data row, or substantive prose line) in `publication/2026-12/TECHNICAL_REPORT.md` **§7.1, §7.9, §7.10, §7.11, and §7.12** faithfully reproduce its cited entries in `publication/2026-12/CLAIMS_REGISTER.md` (including `Kind`, `Status`, and governing dated per-entry notes) and the primary sources behind them? Does any unit overstate a negative or positive result, widen its scope beyond what the source supports (N3 neutrality), present an operational failure as scientific evidence, or omit a necessary premise?

### 1.2 Success Criteria
1. **Advance seal:** This protocol (`PREREG.md`) and its SHA-256 seal (`PREREG.sha256.txt`) are written and hashed **before** any in-scope body line of `TECHNICAL_REPORT.md`, any line of `CLAIMS_REGISTER.md`, any line of `REFERENCES.md`, or any primary source is opened.
2. **Complete 1-to-1 coverage:** Every mechanically extracted statement unit in §7.1, §7.9, §7.10, §7.11, and §7.12 appears **exactly once** in `data/lab/d2_s7rest_xverify_t1221-0513dd/statements.csv` and `data/lab/d2_s7rest_xverify_t1221-0513dd/verdicts.csv`, verified by `coverage.log`.
3. **Full primary-source trace:** `data/lab/d2_s7rest_xverify_t1221-0513dd/primary_trace.csv` records, for every unit, the register line(s) consulted (or explicit unregistered status) and at least one primary-source `path:line` or reference key; literature locators are checked against `REFERENCES.md` and retrieved where feasible (marked `verified: true` only when actually retrieved in this session).
4. **Semi-blind negative controls:** At least 10 (target: 12) altered variants of in-scope units covering perturbations in number, sign, Kind label, Status label, scope, and premise are mixed with the originals under shuffled opaque IDs before grading; `controls_key.csv` is hashed to `controls_key.sha256.txt` before grading; every altered variant is expected to be graded non-`FAITHFUL`, with any miss reported transparently in `controls.log` and `VERIFICATION.md`.
5. **Audit report:** `research/track-d/D2-s7rest-xverify-t1221-0513dd/VERIFICATION.md` reports the verdict tally, every non-`FAITHFUL` unit with line number, verdict, rationale, and proposed replacement wording (proposal only), an explicit N3 scope statement, a filled model-assumptions register (noting audit scope), and candid disclosure of seal timing and any failures or limitations.
6. **Repository check:** `make verify` passes with all audit artifacts added; summary line recorded only.

### 1.3 Failure Criteria
1. Any write to `TECHNICAL_REPORT.md`, `CLAIMS_REGISTER.md`, `REFERENCES.md`, `POPULAR_SCIENCE_ARTICLE.md`, any checker under `sim/lab/d1_register` or `sim/lab/d2_report`, any frozen/historical file, or any path outside `scope_paths` (excluding the sanctioned scratch area `data/lab/scratch/`).
2. Sealing `PREREG.md` after reading any in-scope body line, register line, reference line, or primary source, or failing to list all pre-seal reads.
3. Missing, duplicate, or extra units relative to the pre-registered mechanical extraction rule.
4. Any control variant graded `FAITHFUL` that is hidden rather than reported as a control failure, or any invented/unretrieved reference marked `verified: true`.
5. Any statement promoting a register entry, settling an open owner decision, or generalizing a model-specific finding to the foundational Dynamic-Space Hypothesis.
6. Exceeding hard patch limits (60 changed files, 2 MB patch, binary files/symlinks) or `make verify` failing / not run.

---

## 2. Frozen Target Snapshot and In-Scope Line Ranges

Hashes and line counts recorded prior to opening any target body line:

| Target File | Line Count | SHA-256 |
|---|---:|---|
| `publication/2026-12/TECHNICAL_REPORT.md` | 1138 | `652d2ec43d44e126090d3d8127a1f4341f7df90f4c43afb93676e6e4f68d2ef3` |
| `publication/2026-12/CLAIMS_REGISTER.md` | 1418 | `c2b537924155aa61b3b669550b33a057d4096be4f8d568befe16f8ae0d88c1ab` |
| `publication/2026-12/REFERENCES.md` | 21 | `09ad8f24df67c175520e7e443f7b7fe676502b0a0e4e81e2d6ec3f93fd88deb8` |

In-scope line ranges fixed solely by mechanical heading grep (`grep -nE '^#+ (7(\.[0-9]+)?\b|8\b)'` and subheading check):

| Subsection | Heading Line | Body Line Range (inclusive) | Next Heading Line |
|---|---:|---|---:|
| §7.1 What counts as a negative result here | 667 | `668–671` | 672 (`### 7.2 ...`) |
| §7.9 Operational failures (not evidence for or against any claim) | 750 | `751–758` | 759 (`### 7.10 ...`) |
| §7.10 N3 scope sentence and model-assumptions register | 759 | `760–763` | 764 (`### 7.11 ...`) |
| §7.11 Unregistered statements (not yet eligible for the article) | 764 | `765–785` | 786 (`### 7.12 ...`) |
| §7.12 Strongest-claims audit (task D2 r5) | 786 | `787–820` | 821 (`## 8. ...`) |

Confirmed via heading-only `awk` scan: no `####` or deeper subheadings appear inside lines `667–671` or `750–820`.

---

## 3. Exhaustive Pre-Seal Read List

Every file read and command executed before writing and sealing this protocol:

1. `AGENTS.md` (and `GEMINI.md` workspace rule import) — project governance and verification rules.
2. `docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md` — neutrality standard N1–N7 and register template.
3. `.lab/TASK.json` — task definition, assumptions, success/failure criteria, scope paths.
4. `.lab/LIMITS.json` — hard limits (`max_changed_files: 60`, `max_patch_bytes: 2000000`, `invocation_minutes: 60`).
5. `.lab/result.schema.json` — JSON output schema.
6. `ls -la .lab` — check for prior review/continuation files (none present).
7. `git rev-parse HEAD` (exited 128; snapshot has no `.git` directory).
8. `date -u +"%Y-%m-%dT%H:%M:%SZ"`, `shasum -a 256` and `wc -l` on `publication/2026-12/{TECHNICAL_REPORT,CLAIMS_REGISTER,REFERENCES}.md`.
9. Mechanical heading greps on `publication/2026-12/TECHNICAL_REPORT.md`:
   - `grep -nE '^#+ (7(\.[0-9]+)?\b|8\b)' publication/2026-12/TECHNICAL_REPORT.md`
   - `awk '((NR>=667 && NR<=671) || (NR>=750 && NR<=820)) && /^#+ / {print NR ":" $0}' publication/2026-12/TECHNICAL_REPORT.md`

**Explicit blind-state attestation:** Zero body lines of `TECHNICAL_REPORT.md`, zero lines of `CLAIMS_REGISTER.md`, zero lines of `REFERENCES.md`, zero lines of any primary research artifact, and zero lines of any prior Section 7 audit were read before this file was written and hashed.

---

## 4. Mechanical Unit-Extraction Rule

For every line `L` in the five in-scope ranges (`667–671`, `750–758`, `759–763`, `764–785`, `786–820`), the deterministic extraction script classifies `L` as follows:

1. **Structural non-units (excluded from `statements.csv`, logged in `coverage.log`):**
   - `BLANK`: empty or whitespace-only line (`^\s*$`).
   - `HEADING`: Markdown heading (`^#{1,6}\s+`).
   - `RULE`: horizontal rule (`^\s*[-*_]{3,}\s*$`).
   - `TABLE_HEADER`: line starting with `|` immediately followed by a `TABLE_SEP` line.
   - `TABLE_SEP`: Markdown table delimiter row (`^\s*\|[\s:\-\|]+\|\s*$`).
   - `HTML_COMMENT`: standalone HTML comment line (`^\s*<!--.*-->\s*$`).
2. **Extracted statement units (included 1-to-1 in `statements.csv`, `verdicts.csv`, `primary_trace.csv`):**
   - `BULLET`: line matching `^\s*([-*]|\d+\.)\s+` (any immediately following 2+-space indented non-bullet, non-table continuation line is joined to the same unit and logged by start line).
   - `TABLE_ROW`: line starting with `|` that is neither `TABLE_HEADER` nor `TABLE_SEP`.
   - `PROSE`: any remaining non-structural content line (including blockquotes `^>\s+`).

No subjective line-dropping is permitted. Every single line in the 76 in-scope lines is accounted for in `coverage.log` as either a named structural non-unit or an extracted statement unit.

---

## 5. Verdict Taxonomy, Governance Rules, and Tie-Break Rule

### 5.1 Governing Rules
- **Dated register notes govern:** When a `CLAIMS_REGISTER.md` entry has dated per-entry notes modifying, qualifying, retracting, or superseding the original claim cell, the latest governing dated note controls.
- **Unregistered units (`[unreg: ...]`):** Traced to their named primary source(s) whenever a source is named. If no checkable primary source is named or retrievable, the unit is graded `NOT-ASSESSABLE` — never `FAITHFUL` by default.
- **Operational failures (`§7.9` and throughout):** Per lab policy (`ESTABLISHED` policy, not physics), operational failures (timeouts, rate limits, scope rejections, infrastructure/harness errors) are **not** evidence for or against any scientific claim. Any statement treating an operational failure as scientific evidence is graded `OVERCLAIM` (or `KIND-MISMATCH` if mislabeled as an empirical/scientific kind).
- **Neutrality N3 (`§7.10` and throughout):** Model-specific results must not be generalized to the foundational Dynamic-Space Hypothesis; model-assumptions registers must distinguish physical ontology, mathematical model, discretization, regulator, boundary conditions, and numerical choices per `docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md`.

### 5.2 Verdict Categories and Strict Priority (Tie-Break Order)
Each unit receives **exactly one dominant verdict** in `verdicts.csv`. When multiple defects apply to the same unit, the highest-priority (most specific) verdict below is selected, and all secondary defects are documented in `rationale` and `VERIFICATION.md`:

| Priority | Canonical Verdict | Definition |
|---:|---|---|
| 1 | `SOURCE-MISMATCH` | Wrong numerical value, sign, formula, file/line locator, table cell, or attribution relative to the register entry or primary source. |
| 2 | `IGNORES-SUPERSEDING-NOTE` | Reproduces an earlier claim cell or wording while ignoring or contradicting a governing dated per-entry note in `CLAIMS_REGISTER.md`. |
| 3 | `STATUS-MISMATCH` | Quoted `Status` (or status tag) differs from `CLAIMS_REGISTER.md` (including governing dated notes). |
| 4 | `KIND-MISMATCH` | Epistemic `Kind` label (`ESTABLISHED`, `MODEL_ASSUMPTION`, `DERIVATION`, `CONDITIONAL_CONSTRUCTION`, `NUMERICAL_OBSERVATION`, `HYPOTHESIS`, `OPEN_QUESTION`) differs from the register entry or misclassifies lab policy/operational failure as a scientific kind. |
| 5 | `OVERCLAIM` | Overstates a positive or negative result, exceeds N3 scope, generalizes a model-specific result to the foundational hypothesis, or presents an operational failure as scientific evidence (covers `EXCEEDS-SCOPE`). |
| 6 | `MISSING-PREMISE` | Omits a necessary premise, boundary/exterior condition, regulator assumption, or limiting caveat required for the statement to hold under its cited source. |
| 7 | `NEEDS-QUALIFICATION` | Substantively aligned with sources without outright factual error or scope violation, but wording is ambiguous or omits precision (e.g., finite-box/finite-time provenance, dated-note nuance, or unregistered eligibility caveat) that could mislead. |
| 8 | `UNDERSTATES` | Understates a documented result, control, or limitation relative to the governing register entry or primary source. |
| 9 | `NOT-ASSESSABLE` | Cannot be verified against the register or a named primary source (including `[unreg: ...]` rows lacking a checkable primary source, or citing an absent artifact). Never `FAITHFUL` by default. Note: if a named primary source IS checked and contradicted, the specific defect (priority 1–8) overrides `NOT-ASSESSABLE`. |
| 10 | `FAITHFUL` | Accurately reproduces cited register entries (Kind, Status, governing dated notes) and primary sources within proper N3 scope, with no omitted essential premise and full compliance with operational-failure policy. |

---

## 6. Semi-Blind Negative Control Design

1. **Construction:** Immediately after mechanical unit extraction and **before** grading any unit, a deterministic Python script (`data/lab/d2_s7rest_xverify_t1221-0513dd/audit_tools.py`, fixed PRNG seed `20261221`) generates **at least 10 (target: 12)** altered negative-control variants from eligible in-scope units.
2. **Perturbation classes covered:** Across the control set, all six required single-attribute alteration types are represented (subject to the presence of eligible tokens in the extracted units; exact counts recorded in `controls.log`):
   - `number` (altering a numeric figure, line/table count, or threshold),
   - `sign` (flipping a mathematical sign or polarity/inequality direction),
   - `kind_label` (swapping an epistemic Kind label, e.g., `NUMERICAL_OBSERVATION` ↔ `ESTABLISHED` or `MODEL_ASSUMPTION` ↔ `DERIVATION`),
   - `status_label` (swapping a register Status label, e.g., `CONFIRMED` ↔ `PROVISIONAL` or `UNDECIDED` ↔ `CONFIRMED`),
   - `scope` (widening a model-specific claim to the foundational Dynamic-Space Hypothesis or removing an N3/finite-box scope restriction),
   - `premise` (dropping a necessary premise or inverting an operational-failure / negation condition).
3. **Blinding and key seal:**
   - All original extracted units and all altered control variants are merged and randomly permuted under fresh opaque IDs (`U001`, `U002`, ...) into `$LAB_SCRATCH/blind_pool.csv` (columns: `opaque_id, subsection, unit_type, text` — source line and `is_control` omitted from the grading sheet).
   - The mapping is written directly to `data/lab/d2_s7rest_xverify_t1221-0513dd/controls_key.csv` **without printing the key to terminal output**, and immediately hashed into `data/lab/d2_s7rest_xverify_t1221-0513dd/controls_key.sha256.txt`.
4. **Grading and unblinding:**
   - The auditor grades every row of `$LAB_SCRATCH/blind_pool.csv` against `CLAIMS_REGISTER.md`, `REFERENCES.md`, and primary sources, writing verdicts to `$LAB_SCRATCH/pool_verdicts.csv`, **without** opening `controls_key.csv`.
   - After all pool verdicts are finalized, the evaluation script verifies `controls_key.sha256.txt`, unblinds the key, writes the original units' 1-to-1 outputs to `statements.csv` and `verdicts.csv`, checks 1-to-1 coverage (`coverage.log`), and evaluates every control variant (`controls.log`).
   - **Pass criterion for controls:** 100% of altered control variants must be graded non-`FAITHFUL`. Any control graded `FAITHFUL` is reported explicitly as a failed control in `controls.log` and `VERIFICATION.md` and is never hidden or retroactively altered.
5. **Honesty about semi-blindness:** Because the same agent authors the perturbation rules/script and performs the grading, this control is **semi-blind** (blinded as to which opaque IDs were mutated and which specific mutations fired, while aware of the perturbation classes). This limitation is explicitly stated in `VERIFICATION.md`.

---

## 7. Scope (N3) and Seal-Timing Disclosure

- **N3 scope:** A `FAITHFUL` verdict establishes only that a draft statement unit matches its cited register entries and primary sources under the stated protocol. It establishes no physical or mathematical theorem, says nothing for or against the Dynamic-Space Hypothesis, and changes no `CLAIMS_REGISTER.md` entry status.
- **Seal timing:** This protocol is advance-sealed before reading any target body, register, reference, or primary-source line. Because the audit runs in a single workspace without an external timestamping authority, seal timing relative to subsequent reads is **self-attested** (backed by session tool-call logs and immutable SHA-256 hashes).
