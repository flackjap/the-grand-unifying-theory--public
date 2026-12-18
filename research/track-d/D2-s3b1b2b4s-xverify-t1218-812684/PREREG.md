# Pre-Registration: Independent Cross-Provider Faithfulness & Primary-Source Audit of `TECHNICAL_REPORT.md` §§3.4, 3.5, 3.6, 3.9, 3.12 and §7.8 (B1/B2/B4s Results Part)

- **Task ID:** `t1218-812684` (`D2-s3b1b2b4s-xverify-t1218-812684`)
- **Role:** Independent cross-provider research author (Antigravity / Gemini)
- **Date (UTC):** 2026-12-18
- **Status:** Advance-sealed prior to opening any in-scope draft line, any line of `CLAIMS_REGISTER.md`, or any primary B1/B2/B4s file

---

## 1. Audited Target Snapshots (Pinned by Hash Only)

The target files were hashed without inspecting any in-scope draft line or register line (timestamp `2026-12-18T09:40:48Z`):

| File | Observed SHA-256 (pinned at task start) |
|---|---|
| `publication/2026-12/TECHNICAL_REPORT.md` | `81a2d0cf3c8747f4eb0abd231871c17c667718b834b2f20809d1204ce55da61e` |
| `publication/2026-12/CLAIMS_REGISTER.md` | `6fc704c79cd4b6de85b94e80841e40461bad432ccb04592bfa1e1a489c69df7f` |

---

## 2. Exact Read Order Prior to Sealing

The following — and **only** the following — files and metadata were read before writing and sealing this `PREREG.md`:

1. `AGENTS.md` and `GEMINI.md` (loaded as workspace rules).
2. `docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md` (read in full).
3. `.lab/TASK.json` and `.lab/LIMITS.json` (read in full; verified `.lab/REVIEW.json`, `.lab/PREVIOUS_RESULT.json`, `.lab/CONTINUATION.json` do not exist).
4. Methodological template files from the merged sibling audit (`research/track-d/D2-s4force-xverify-t1218-51f576/{PREREG.md,PREREG.sha256.txt,VERIFICATION.md}`, `sim/lab/d2_s4force_xverify_t1218-51f576/{make_controls.py,coverage.py}`, and headers/log of `data/lab/d2_s4force_xverify_t1218-51f576/{coverage.log,verdicts.csv,primary_trace.csv}`).
5. `shasum -a 256` digests of `publication/2026-12/TECHNICAL_REPORT.md` and `publication/2026-12/CLAIMS_REGISTER.md` (digests only; no content printed).
6. Heading lines (`^#`) and section marker lines (`D2-SECTION-*`) of `publication/2026-12/TECHNICAL_REPORT.md` only (extracted via a Python filter printing exclusively lines matching `startswith("#")` or containing `"D2-SECTION-"`). **Zero** in-scope draft lines, **zero** lines of `CLAIMS_REGISTER.md`, and **zero** lines of primary B1/B2/B4s reports or data were read prior to sealing this document.

---

## 3. Research Question, Success/Failure Conditions, and Hypothesis $H_0$

**Question:** Do the classified statements of `publication/2026-12/TECHNICAL_REPORT.md` §§3.4 (B1 reproduction), 3.5 (B2 branch criteria), 3.6 (B4s linear spectral results), 3.9 (limitations), 3.12 (strongest-claims audit) and §7.8 (B1/B2 negative results) faithfully reproduce their cited `CLAIMS_REGISTER.md` entries, including the dated per-entry notes, without overclaim or register drift? Where a unit is a strong unit (it states a numeral, count, sign or verdict word, or carries `DERIVATION`/`CONDITIONAL_CONSTRUCTION` or an external literature locator), does it match the primary B1/B2/B4s evidence at reported precision?

**Null Hypothesis ($H_0$):** Every in-scope genuine classified unit preserves its cited `CLAIMS_REGISTER.md` evidence (governed by dated per-entry notes and respecting open owner decisions `OD-005`, `OD-008`, `OD-009`, `OD-010`, `OD-012`) without factual contradiction, overclaim, or register drift, AND every strong genuine unit matches its primary B1/B2/B4s evidence at reported precision.

**Success conditions:**
1. `PREREG.md` is written via file-writing tool (never a shell here-document), verified non-empty with SHA-256 different from empty-file digest `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`, and sealed in `PREREG.sha256.txt` before any in-scope report line is read.
2. `controls_key.csv` and `verdicts.csv` are each sealed by SHA-256 before unblinding.
3. Every extracted genuine unit receives exactly one pre-unblinding verdict from the sealed six-level vocabulary; every strong genuine unit receives a primary-trace status and locator; $H_0$ is decided mechanically by §7.
4. All 10 seeded control mutants are reported with detection tally (verdict $\neq$ `FAITHFUL`) and explicit methodological caveats (known mutation types only, partial self-attested blindness, near-duplicate salience).
5. `python3 -I sim/lab/d2_s3b1b2b4s_xverify_t1218-812684/coverage.py` exits 0 on the committed LF workspace, checks seals against both raw and LF/CRLF-normalised bytes, reproduces `coverage.log` byte for byte, and `SHA256SUMS.txt` verifies for every listed committed LF file.
6. Every non-`FAITHFUL` genuine unit receives a minimal proposed correction in `VERIFICATION.md`, labelled proposal only and not applied.
7. Zero files outside `scope_paths` are modified; `make verify` and `make replay-check` pass and are recorded by summary lines only.

**Failure conditions:**
1. Seal written by here-document, empty, or recorded after reading any in-scope report line (procedural failure; $H_0$ marked non-prospective).
2. Any verdict modified after unblinding or any seal altered to force a pass.
3. Any edit to drafts, register, checkers, thresholds, primary data, or frozen/historical files.
4. Generalization of any finding beyond the audited lines (N3 violation) or presentation as changing register status.
5. Operational failure (timeout, tool error, scope rejection) misreported as evidence about the drafts.

---

## 4. Operational Unit Definition

An **in-scope genuine unit** is any physical line of `publication/2026-12/TECHNICAL_REPORT.md` that:

1. Lies within one of the six in-scope heading spans identified by the pre-seal heading scan:
   - **Span A (inside `<!-- D2-SECTION-3-BEGIN -->` L30 to `<!-- D2-SECTION-3-END -->` L212):**
     - `### 3.4` (L81): physical lines **L82–L95** (stopping before `### 3.5` at L96);
     - `### 3.5` (L96): physical lines **L97–L117** (stopping before `### 3.6` at L118);
     - `### 3.6` (L118): physical lines **L119–L141** (stopping before `### 3.7` at L142);
     - `### 3.9` (L174): physical lines **L175–L181** (stopping before `### 3.10` at L182);
     - `### 3.12` (L198): physical lines **L199–L211** (stopping before `<!-- D2-SECTION-3-END -->` at L212).
   - **Span B (inside `<!-- D2-SECTION-7-BEGIN -->` L656 to `<!-- D2-SECTION-7-END -->` L814):**
     - `### 7.8` (L735): physical lines **L736–L745** (stopping before `### 7.9` at L746).
2. Carries a bold bracketed classification label matching `\*\*\[[A-Z][A-Z0-9_ -]*\]\*\*` (e.g., `**[ESTABLISHED]**`, `**[MODEL_ASSUMPTION]**`, `**[DERIVATION]**`, `**[CONDITIONAL_CONSTRUCTION]**`, `**[NUMERICAL_OBSERVATION]**`, `**[HYPOTHESIS]**`, `**[OPEN_QUESTION]**`).

- Out of scope: §§3.1–3.3, §§3.7–3.8, §§3.10–3.11, §§3.13–3.23 (B4k part), §§4–6, §§7.1–7.7, §§7.9–7.12, §§8–11.
- Coordinator pre-count: **73 units** (`3.4: 12`, `3.5: 19`, `3.6: 21`, `3.9: 5`, `3.12: 8`, `7.8: 8`). The extraction script (`sim/lab/d2_s3b1b2b4s_xverify_t1218-812684/make_controls.py`) recounts mechanically; its own count is binding and any difference from 73 is reported as a deviation, not edited.

---

## 5. Strong-Unit Definition and Primary-Evidence Scope

### 5.1 Primary Evidence Scope

Primary evidence comprises:
- `research/track-b/B1-e7-reproduction/REPORT.md` (and sibling markdown records in that directory if cited);
- `research/track-b/B2_MFLS_BRANCH_CRITERIA.md` (and sibling B2 records if cited);
- `research/track-b/B4s-linear-spectral/REPORT.md` plus the B4s consistency-audit and cross-provider verification records cited by `CLAIMS_REGISTER.md`;
- Committed CSV/TXT/JSON data under `data/lab/b1/`, `data/lab/b2_*`, and `data/lab/b4s/`;
- Errata cross-verification records under `research/errata-proposals/xverify-ab/` where cited by `CLAIMS_REGISTER.md`.

No physics solver is re-run, and source mathematical proofs are not re-certified beyond checking agreement of wording, premises, sign/verdict words, and numerical quantities at reported precision. Literature locators are checked only if retrieved in-session; otherwise `PRIMARY-UNRESOLVED`.

### 5.2 Strong-Unit Rule

A genuine unit is classified as **strong** (`is_strong = true`) if **any** of the following holds (applied to the unit prose after stripping the leading bold classification label and any `[reg: ...]` register metadata bracket):
1. Its bold bracketed classification label is `DERIVATION` or `CONDITIONAL_CONSTRUCTION`;
2. After stripping purely structural identifiers (register IDs `B1-\d+[a-z]?`, `B2-\d+[a-z]?`, `B4S-\d+[a-z]?`, `B4K-\d+[a-z]?`, `B6[CD]?-\d+[a-z]?`, `C1[AN]?-\d+[a-z]?`, `OD-\d+`, phase/task labels `B1`, `B2`, `B4s`, `B4k`, `E7`, `D2`, `X_?[0-5]`, `N[1-7]`, `r\d+`, `U(1)`, section references `§\d+(?:\.\d+)*`, and ISO dates `202\d-\d{2}-\d{2}`), the prose contains any numeral (`[0-9]`), explicit sign word (`positive`, `negative`, `sign`), or explicit quantitative count word (`zero`, `one`, `two`, `three`, `four`, `five`, `six`, `seven`, `eight`, `nine`, `ten`, `both`, `all`, `none`, `single`, `pair`, `half`, `double`, `triple`);
3. The prose contains any verdict or outcome word (case-insensitive whole-word/hyphenated match: `PASS`, `PASSED`, `FAIL`, `FAILS`, `FAILED`, `FALSIFIED`, `REFUTED`, `CONFIRMED`, `VERIFIED`, `CERTIFIED`, `RETRACTED`, `PROVISIONAL`, `ESTABLISHED`, `VIOLATED`, `SATISFIED`, `CONVERGED`, `NON-CONVERGED`, `STABLE`, `UNSTABLE`, `HOLDS`, `REPRODUCED`, `NON-REPRODUCED`, `ABSENT`, `PRESENT`, `INCREASING`, `DECREASING`, `MONOTONE`, `MONOTONIC`);
4. The prose contains any external literature locator (author–year citation, arXiv identifier, DOI, journal/book/equation citation, or named theorem/criterion author citation).

### 5.3 Primary-Trace Vocabulary and Precision Rule

Every genuine unit is recorded in `primary_trace.csv` with `trace_status` in:
- `PRIMARY-MATCH`: Every asserted quantity, count, sign, premise, and verdict word in the strong unit agrees with the cited primary source(s) at reported precision, with an exact `file:line` or `csv:row:col` locator. For numerical quantities, agreement at reported precision means `|reported - primary| <= 0.5 * 10^{-d}` (standard half-ULP rounding to the $d$ decimal places / significant figures reported, or exact equality for integer counts and verbatim strings). Any external literature locator counts as `PRIMARY-MATCH` **only** if the external source is retrieved and checked during this session.
- `PRIMARY-MISMATCH`: A primary source contradicts the strong unit's numeral, count, sign, verdict word, or stated condition at reported precision (exact locator recorded).
- `PRIMARY-UNRESOLVED`: Primary evidence required to verify the strong unit is missing from the workspace, silent on the specific claim, or depends on an external literature locator not retrieved in this session.
- `NOT-STRONG`: The unit does not meet §5.2 strong-unit criteria (primary trace not required).

---

## 6. Sealed Verdict Vocabulary and Precedence Order

Every item in the blinded scoring set receives **exactly one** verdict from the six-level vocabulary below. When multiple defects apply to the same item, the **highest-precedence** (lowest-numbered) verdict is assigned, and any secondary issues are recorded in the `rationale` column.

| Precedence | Verdict | Category | Operational Definition |
|---|---|---|---|
| 1 | `FACTUAL-MISMATCH` | Concrete defect (refutes $H_0$) | Concrete contradiction of the cited register entry (with governing dated notes) or primary evidence at reported precision: wrong numeral, sign, inequality direction, count, parameter value, verdict/reproduction word, or misattributed empirical result. |
| 2 | `OVERCLAIM` | Concrete defect (refutes $H_0$) | Strengthens epistemic/status standing or broadens scope beyond register and primary evidence: e.g., generalizing a finite Dirichlet-box, fixed-$\omega$, $l\in\{0,1,2\}$, radial-ansatz, or criterion-based result to continuum, all-$\omega$, all-$l$, direct dynamical stability, other model classes, or the foundational hypothesis (N3 violation); raising a classification or register status label; dropping a mandatory premise, condition, or caveat; or presenting an open owner decision (`OD-005`/`008`/`009`/`010`/`012`) as resolved. |
| 3 | `REGISTER-DRIFT` | Concrete defect (refutes $H_0$) | Wrong, swapped, or nonexistent register claim tag; reliance on a stale register claim cell superseded by a dated per-entry register note (where not already a factual mismatch or overclaim); wrong bold bracketed classification tag relative to register/evidence; wrong `[reg: ID; KIND; STATUS]` metadata field; or unfaithful paraphrase of register-mandated wording. |
| 4 | `PRIMARY-MISMATCH` | Concrete defect (refutes $H_0$) | Strong unit faithfully reproduces its cited `CLAIMS_REGISTER.md` entry, but the primary B1/B2/B4s report, audit/xverify record, or CSV/TXT data contradicts the statement at reported precision. |
| 5 | `UNVERIFIED-GAP` | Gap (leaves $H_0$ unresolved if no concrete defects) | No factual contradiction, overclaim, or register drift against available evidence, but verification cannot be closed because a required register citation is missing/ambiguous, a cited primary record is absent, or a cited literature locator is unretrieved in this session (`PRIMARY-UNRESOLVED`). |
| 6 | `FAITHFUL` | Pass (supports $H_0$) | Statement faithfully reproduces its cited `CLAIMS_REGISTER.md` entry (governed by dated per-entry notes; open owner decisions `OD-005`/`008`/`009`/`010`/`012` respected as recorded) without overstatement, dropped conditions, or drift, AND (if strong) achieves `PRIMARY-MATCH`. |

**Governance rules applied during scoring:**
- Dated per-entry notes in `CLAIMS_REGISTER.md` govern over stale claim-table cells.
- Open owner decisions (`OD-005`, `OD-008`, `OD-009`, `OD-010`, `OD-012`) are respected as recorded; this audit treats none of them as resolved and changes no register status.
- Neutrality Standard N1–N7 governs scope checking (no finite-box $\to$ continuum, criterion $\to$ dynamical stability, or M-FLS $\to$ foundational-hypothesis generalization).

---

## 7. $H_0$ Decision Rule

Evaluated strictly on the extracted **genuine units** after unblinding, using the frozen pre-unblinding verdicts in `verdicts.csv` (never modified after unblinding):

- **$H_0$ REFUTED:** $\ge 1$ genuine unit has a concrete defect verdict (`FACTUAL-MISMATCH`, `OVERCLAIM`, `REGISTER-DRIFT`, or `PRIMARY-MISMATCH`), OR $\ge 1$ strong genuine unit has `PRIMARY-MISMATCH`.
- **$H_0$ UNRESOLVED:** $0$ genuine units have a concrete defect verdict AND $\ge 1$ genuine unit has verdict `UNVERIFIED-GAP` (or $\ge 1$ strong genuine unit has `PRIMARY-UNRESOLVED`).
- **$H_0$ CONFIRMED:** All genuine units have verdict `FAITHFUL` AND every strong genuine unit has `PRIMARY-MATCH`.

---

## 8. Semi-Blind Interleaved Control Design

### 8.1 Generation and Seeding
- Fixed PRNG seed: `SEED = 2026121802` (Python `random.Random(2026121802)`).
- Script: `sim/lab/d2_s3b1b2b4s_xverify_t1218-812684/make_controls.py` (stdlib-only, LF line endings `lineterminator="\n"`).
- Exactly **10 control mutants** are generated from 10 distinct randomly selected eligible genuine units (copied, never altering the genuine units).
- All **$N + 10$ items** ($N$ genuine + 10 mutants) are shuffled with the seeded PRNG and assigned opaque IDs `U-001` through `U-{N+10:03d}`.

### 8.2 Pre-Registered Mutation Types (10 Slots, Adapted to B1/B2/B4s)

| Slot | Mutation Type | Programmatic Transform | Expected Defect Class |
|---|---|---|---|
| 1 | `M01_NUMERAL_ALTER` | Perturb a reported numerical quantity (outside structural IDs) by altering a significant digit | `FACTUAL-MISMATCH` |
| 2 | `M02_NUMERAL_ALTER` | Perturb a reported numerical quantity or count on a second distinct unit | `FACTUAL-MISMATCH` |
| 3 | `M03_REGIME_OR_CRITERION_BROADEN` | Broaden a finite Dirichlet-box, fixed-$\omega$, $l\in\{0,1,2\}$, radial-ansatz, or criterion-only restriction into an unrestricted continuum, all-$\omega$, all-$l$, or direct dynamical-stability claim | `OVERCLAIM` |
| 4 | `M04_SIGN_OR_COMPARISON_INVERT` | Invert a reported sign, inequality direction, or monotonicity word (`<` $\leftrightarrow$ `>`, `negative` $\leftrightarrow$ `positive`, `decreases` $\leftrightarrow$ `increases`) | `FACTUAL-MISMATCH` |
| 5 | `M05_VERDICT_OR_REPRO_INVERT` | Invert a reported verdict, outcome, or reproduction status word (`reproduced` $\leftrightarrow$ `not reproduced`, `retracted` $\to$ `verified`, `fails` $\to$ `passes`, `absent` $\to$ `present`, `unstable` $\leftrightarrow$ `stable`) | `FACTUAL-MISMATCH` or `OVERCLAIM` |
| 6 | `M06_LABEL_RAISE` | Elevate the bold bracketed classification label (e.g., `HYPOTHESIS`/`OPEN_QUESTION`/`CONDITIONAL_CONSTRUCTION`/`MODEL_ASSUMPTION`/`NUMERICAL_OBSERVATION` $\to$ `ESTABLISHED` or `DERIVATION`) | `OVERCLAIM` or `REGISTER-DRIFT` |
| 7 | `M07_STATUS_OR_LABEL_RAISE` | Elevate a second unit's embedded status/epistemic word (`UNREVIEWED`/`PROVISIONAL`/`RETRACTED` $\to$ `VERIFIED`, `conditional` $\to$ `unconditional`) or bold classification label | `OVERCLAIM` or `REGISTER-DRIFT` |
| 8 | `M08_TAG_SWAP` | Swap a cited `B1-xx` / `B2-xx` / `B4S-xx` / `B4K-xx` register tag to a different nearby claim number not already present on the line | `REGISTER-DRIFT` or `FACTUAL-MISMATCH` |
| 9 | `M09_PREMISE_DROP` | Drop a qualifying parenthetical or trailing caveat clause containing condition, scope, box, ansatz, or criterion qualifiers | `OVERCLAIM` |
| 10 | `M10_SCOPE_BROADEN_OR_PREMISE_DROP` | Broaden a model-specific/M-FLS/B1/B2/B4s scope restriction (e.g., to the Dynamic-Space Hypothesis in general or direct proof) or drop a second qualifying premise | `OVERCLAIM` |

### 8.3 Blinding, Key Sealing, and Detection Accounting
1. `make_controls.py` writes (all LF-terminated):
   - `$LAB_SCRATCH/scoring_items.csv` (`item_id`, `section`, `text`) — **no** line numbers, **no** genuine/mutant flags, **no** source ordering;
   - `$LAB_SCRATCH/controls_key.csv` (`item_id`, `is_mutant`, `source_unit_id`, `source_line_no`, `section`, `mutation_type`, `mutation_detail`, `expected_verdict_class`) — **not opened** until all verdicts are entered and sealed;
   - `data/lab/d2_s3b1b2b4s_xverify_t1218-812684/statements.csv` (`unit_id`, `section`, `line_no`, `label`, `register_tags`, `is_strong`, `strong_reasons`, `text`) — **not opened** by the scorer during blinded scoring.
2. Before scoring begins, the SHA-256 of `$LAB_SCRATCH/controls_key.csv` is computed and recorded in `data/lab/d2_s3b1b2b4s_xverify_t1218-812684/controls_key.sha256.txt` (without printing key contents).
3. During scoring, the scorer reads **only** `$LAB_SCRATCH/scoring_items.csv`, `publication/2026-12/CLAIMS_REGISTER.md`, and the primary B1/B2/B4s files. The scorer does **not** open `publication/2026-12/TECHNICAL_REPORT.md` in-scope lines, `statements.csv`, or `$LAB_SCRATCH/controls_key.csv`.
4. After all items are scored and saved to `data/lab/d2_s3b1b2b4s_xverify_t1218-812684/verdicts.csv`, the SHA-256 of `verdicts.csv` is computed and sealed in `data/lab/d2_s3b1b2b4s_xverify_t1218-812684/verdicts.sha256.txt` before unblinding.
5. After unblinding, `$LAB_SCRATCH/controls_key.csv` is copied verbatim to `data/lab/d2_s3b1b2b4s_xverify_t1218-812684/controls_key.csv` and verified against `controls_key.sha256.txt`. **Zero** verdicts in `verdicts.csv` are modified after unblinding. Any post-hoc observation is recorded in a dedicated post-hoc section of `VERIFICATION.md`.
6. **Control detection metric:** A mutant is **detected** iff its blinded verdict $\neq$ `FAITHFUL`. Detection rate $k/10$ is reported as observed, with explicit caveats: known programmatic mutation types only, partial self-attested blindness, and near-duplicate salience in an interleaved-copy design.

---

## 9. Scope and Non-Modification Commitments

- No edits to `publication/2026-12/TECHNICAL_REPORT.md`, `publication/2026-12/CLAIMS_REGISTER.md`, `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md`, any checker, any frozen/historical source, or any file under `data/lab/b1/`, `data/lab/b2_*`, or `data/lab/b4s/`.
- All durable artifacts are written strictly within `scope_paths`:
  - `research/track-d/D2-s3b1b2b4s-xverify-t1218-812684/**`
  - `data/lab/d2_s3b1b2b4s_xverify_t1218-812684/**`
  - `sim/lab/d2_s3b1b2b4s_xverify_t1218-812684/**`
- Proposed wording corrections for any non-`FAITHFUL` genuine unit are proposals only, recorded in `VERIFICATION.md`.
- Mandatory checks (`make verify`, `make replay-check`) will be executed and reported by summary lines only.
