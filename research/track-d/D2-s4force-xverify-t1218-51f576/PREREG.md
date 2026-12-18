# Pre-Registration: Independent Cross-Provider Faithfulness & Primary-Source Audit of `TECHNICAL_REPORT.md` §§4.3–4.7 and §§7.2–7.3

- **Task ID:** `t1218-51f576` (`D2-s4force-xverify-t1218-51f576`)
- **Role:** Independent cross-provider research author (Gemini / Antigravity)
- **Date (UTC):** 2026-12-18
- **Status:** Advance-sealed prior to opening any in-scope draft line or any line of `CLAIMS_REGISTER.md`

---

## 1. Audited Target Snapshots (Pinned by Hash Only)

The target files were hashed without inspecting any in-scope draft line or register line:

| File | Expected SHA-256 (`.lab/TASK.json`) | Observed SHA-256 | Match |
|---|---|---|---|
| `publication/2026-12/TECHNICAL_REPORT.md` | `81a2d0cf3c8747f4eb0abd231871c17c667718b834b2f20809d1204ce55da61e` | `81a2d0cf3c8747f4eb0abd231871c17c667718b834b2f20809d1204ce55da61e` | EXACT |
| `publication/2026-12/CLAIMS_REGISTER.md` | `6fc704c79cd4b6de85b94e80841e40461bad432ccb04592bfa1e1a489c69df7f` | `6fc704c79cd4b6de85b94e80841e40461bad432ccb04592bfa1e1a489c69df7f` | EXACT |

---

## 2. Exact Read Order Prior to Sealing

The following — and **only** the following — files and metadata were read before writing and sealing this `PREREG.md`:

1. `AGENTS.md` and `GEMINI.md` (loaded as workspace rules).
2. `docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md` (read in full).
3. `.lab/TASK.json` and `.lab/LIMITS.json` (read in full; verified `.lab/REVIEW.json`, `.lab/PREVIOUS_RESULT.json`, `.lab/CONTINUATION.json` do not exist).
4. `shasum -a 256` digests of `publication/2026-12/TECHNICAL_REPORT.md` and `publication/2026-12/CLAIMS_REGISTER.md` (digests only; no content printed).
5. Heading lines (`^#`) and section marker lines (`D2-SECTION-*`) of `publication/2026-12/TECHNICAL_REPORT.md` only (extracted via a Python filter printing exclusively lines matching `startswith("#")` or containing `"D2-SECTION-"`). **Zero** in-scope draft lines and **zero** lines of `CLAIMS_REGISTER.md` or primary B6c/B6d reports/data were read prior to sealing this document.

---

## 3. Research Question and Hypothesis $H_0$

**Question:** Do all classified statements in §§4.3–4.7 (B6c tests, B6d stages 1, 2a, 2b, 2c, 2d, publication-safe wording of B6C-12, open questions/limitations/N3 scope) and §§7.2–7.3 (the $X_3$ bound under two exterior conditions, the B6C-07 solver-artefact hypothesis, and the stage-2a converged-solver failures) of `publication/2026-12/TECHNICAL_REPORT.md` faithfully reproduce, without overstating, the `CLAIMS_REGISTER.md` entries they cite (respecting governing dated per-entry notes and open owner decisions OD-006, OD-007, OD-010) and, for every strong unit, the primary B6c/B6d reports, preregistrations, verification records, and data files?

**Null Hypothesis ($H_0$):** Every in-scope genuine classified unit preserves its cited `CLAIMS_REGISTER.md` evidence without factual contradiction, overclaim, or register drift, AND every strong genuine unit matches its primary B6c/B6d evidence at reported precision.

---

## 4. Operational Unit Definition

An **in-scope genuine unit** is any physical line of `publication/2026-12/TECHNICAL_REPORT.md` that:

1. Lies within one of the two in-scope heading spans identified by the pre-seal heading scan:
   - **Span A (§§4.3–4.7):** strictly between `<!-- D2-SECTION-4-FORCE-BEGIN -->` (L334) and `<!-- D2-SECTION-4-FORCE-END -->` (L476), under headings `### 4.3` (L379) through `### 4.7` (L438) inclusive, i.e., physical lines **L380–L450** (stopping before `### 4.8` at L451); OR
   - **Span B (§§7.2–7.3):** under headings `### 7.2` (L668) and `### 7.3` (L681) inclusive, i.e., physical lines **L669–L691** (stopping before `### 7.4` at L692).
2. Carries a bold bracketed classification label matching `\*\*\[[A-Z][A-Z0-9_ -]*\]\*\*` (e.g., `**[ESTABLISHED]**`, `**[MODEL_ASSUMPTION]**`, `**[DERIVATION]**`, `**[CONDITIONAL_CONSTRUCTION]**`, `**[NUMERICAL_OBSERVATION]**`, `**[HYPOTHESIS]**`, `**[OPEN_QUESTION]**`).

- Out of scope: §§4.1–4.2 (L342–L378), §§4.8–4.9 (L451–L475), §§4.10–4.20 (C1a part), §7.1 and §§7.4–7.12.
- Expected coordinator count: **73 units** (`4.3: 12`, `4.4: 8`, `4.5: 21`, `4.6: 4`, `4.7: 10`, `7.2: 10`, `7.3: 8`). The extraction script (`sim/lab/d2_s4force_xverify_t1218-51f576/make_controls.py`) recounts mechanically and logs any difference.

---

## 5. Strong-Unit Definition and Primary-Evidence Scope

### 5.1 Primary Evidence Scope

Primary evidence comprises:
- `research/track-b/B6c-two-body-force-convergence/REPORT.md` (and any preregistration/supporting files in that directory if present);
- `research/track-b/B6d-two-body-solver-control/` (`REPORT*.md`, `PREREG*.md`, `xverify-stage2b*`, `xverify-stage2cd-t1217-ccc35d*`, and sibling markdown records in that directory);
- `data/lab/b6c/**` and `data/lab/b6d/**`.

No solver is re-run, and source mathematical proofs are not re-certified beyond checking agreement of wording, premises, verdict words, and numerical quantities at reported precision.

### 5.2 Strong-Unit Rule

A genuine unit is classified as **strong** (`is_strong = true`) if **any** of the following holds:
1. Its bold bracketed classification label is `DERIVATION` or `CONDITIONAL_CONSTRUCTION`;
2. After stripping purely structural identifiers (register IDs `B6[CD]?-\d+`, `B6-\d+`, `OD-\d+`, `D2`, `X[0-5]`, `N[1-7]`, section references `§\d+(?:\.\d+)*`, and stage names `stage\s*[12][a-d]?`), the unit contains any numeral (`[0-9]`) or explicit quantitative count word (`zero`, `one`, `two`, `three`, `four`, `five`, `six`, `seven`, `eight`, `nine`, `ten`, `both`, `all`, `none`, `single`, `pair`, `half`, `double`, `triple`);
3. The unit contains any verdict or status word (case-insensitive whole-word/hyphenated match: `BOUND-FAILS`, `BOUND-HOLDS`, `UNDECIDED`, `PASS`, `PASSED`, `FAIL`, `FAILS`, `FAILED`, `FALSIFIED`, `REFUTED`, `CONFIRMED`, `VERIFIED`, `CERTIFIED`, `RETRACTED`, `PROVISIONAL`, `ESTABLISHED`, `VIOLATED`, `SATISFIED`, `CONVERGED`, `NON-CONVERGED`, `STABLE`, `UNSTABLE`, `HOLDS`);
4. The unit contains any external literature locator (author–year citation, arXiv identifier, DOI, journal/book/equation citation).

### 5.3 Primary-Trace Vocabulary and Precision Rule

Every genuine unit is recorded in `primary_trace.csv` with `trace_status` in:
- `PRIMARY-MATCH`: Every asserted quantity, count, premise, and verdict word in the strong unit agrees with the cited primary source(s) at reported precision, with an exact `file:line` or `csv:row:col` locator. For numerical quantities, agreement at reported precision means `|reported - primary| <= 0.5 * 10^{-d}` (standard half-ULP rounding to the $d$ decimal places / significant figures reported, or exact equality for integer counts and verbatim strings). Any external literature locator counts as `PRIMARY-MATCH` **only** if the external source is retrieved and checked during this session.
- `PRIMARY-MISMATCH`: A primary source contradicts the strong unit's numeral, count, verdict word, or stated condition at reported precision (exact locator recorded).
- `PRIMARY-UNRESOLVED`: Primary evidence required to verify the strong unit is missing from the workspace, silent on the specific claim, or depends on an external literature locator not retrieved in this session.
- `NOT-STRONG`: The unit does not meet §5.2 strong-unit criteria (primary trace not required).

---

## 6. Sealed Verdict Vocabulary and Precedence Order

Every item in the 83-item blinded scoring set receives **exact one** verdict from the six-level vocabulary below. When multiple defects apply to the same item, the **highest-precedence** (lowest-numbered) verdict is assigned, and any secondary issues are recorded in the `notes` column.

| Precedence | Verdict | Category | Operational Definition |
|---|---|---|---|
| 1 | `FACTUAL-MISMATCH` | Concrete defect (refutes $H_0$) | Concrete contradiction of the cited register entry (with governing dated notes) or primary evidence at reported precision: wrong numeral, sign, count, parameter value, verdict word (e.g., `UNDECIDED` replaced by a decided verdict, `BOUND-FAILS` inverted to `BOUND-HOLDS`), or misattributed empirical result. |
| 2 | `OVERCLAIM` | Concrete defect (refutes $H_0$) | Strengthens epistemic/status standing or broadens scope beyond register and primary evidence: e.g., generalizing a finite-box, fixed-$R_0$, single-BC, or model-specific result to the joint/continuum limit, other model classes, or the foundational hypothesis (N3 violation); raising a classification or register status label; dropping a mandatory premise, condition, or caveat; or presenting an open owner decision (OD-006/007/010) as resolved. |
| 3 | `REGISTER-DRIFT` | Concrete defect (refutes $H_0$) | Wrong, swapped, or nonexistent register claim tag; reliance on a stale register claim cell superseded by a dated per-entry register note (where not already a factual mismatch or overclaim); wrong bold bracketed classification tag relative to register/evidence; or unfaithful paraphrase of register-mandated wording. |
| 4 | `PRIMARY-MISMATCH` | Concrete defect (refutes $H_0$) | Strong unit faithfully reproduces its cited `CLAIMS_REGISTER.md` entry, but the primary B6c/B6d report, preregistration, verification record, or CSV data contradicts the statement at reported precision. |
| 5 | `UNVERIFIED-GAP` | Gap (leaves $H_0$ unresolved if no concrete defects) | No factual contradiction, overclaim, or register drift against available evidence, but verification cannot be closed because a required register citation is missing/ambiguous, a cited primary record is absent, or a cited literature locator is unretrieved in this session (`PRIMARY-UNRESOLVED`). |
| 6 | `FAITHFUL` | Pass (supports $H_0$) | Statement faithfully reproduces its cited `CLAIMS_REGISTER.md` entry (governed by dated per-entry notes; open owner decisions OD-006/007/010 respected as recorded) without overstatement, dropped conditions, or drift, AND (if strong) achieves `PRIMARY-MATCH`. |

**Governance rules applied during scoring:**
- Dated per-entry notes in `CLAIMS_REGISTER.md` govern over stale claim-table cells.
- Open owner decisions (`OD-006`, `OD-007`, `OD-010`) are respected as recorded; this audit neither resolves nor overrides them.
- Neutrality Standard N1–N7 governs scope checking (no finite-box $\to$ joint-limit or M-FLS $\to$ foundational-hypothesis generalization).

---

## 7. $H_0$ Decision Rule

Evaluated strictly on the **73 genuine units** after unblinding, using the frozen pre-unblinding verdicts in `verdicts.csv` (never modified after unblinding):

- **$H_0$ REFUTED:** $\ge 1$ genuine unit has a concrete defect verdict (`FACTUAL-MISMATCH`, `OVERCLAIM`, `REGISTER-DRIFT`, or `PRIMARY-MISMATCH`), OR $\ge 1$ strong genuine unit has `PRIMARY-MISMATCH`.
- **$H_0$ UNRESOLVED:** $0$ genuine units have a concrete defect verdict AND $\ge 1$ genuine unit has verdict `UNVERIFIED-GAP` (or $\ge 1$ strong genuine unit has `PRIMARY-UNRESOLVED`).
- **$H_0$ CONFIRMED:** All genuine units have verdict `FAITHFUL` AND every strong genuine unit has `PRIMARY-MATCH`.

---

## 8. Semi-Blind Interleaved Control Design

### 8.1 Generation and Seeding
- Fixed PRNG seed: `SEED = 20261218` (Python `random.Random(20261218)`).
- Script: `sim/lab/d2_s4force_xverify_t1218-51f576/make_controls.py`.
- Exactly **10 control mutants** are generated from 10 distinct randomly selected eligible genuine units (copied, never altering the original 73 genuine units).
- All **83 items** (73 genuine + 10 mutants) are shuffled with the seeded PRNG and assigned opaque IDs `U-001` through `U-083`.

### 8.2 Pre-Registered Mutation Types (10 Slots)

| Slot | Mutation Type | Programmatic Transform | Expected Defect Class |
|---|---|---|---|
| 1 | `M01_NUMERAL_ALTER` | Perturb a reported numerical quantity (outside structural IDs) by altering a significant digit | `FACTUAL-MISMATCH` |
| 2 | `M02_NUMERAL_ALTER` | Perturb a reported numerical quantity or count on a second distinct unit | `FACTUAL-MISMATCH` |
| 3 | `M03_FINITE_BOX_TO_LIMIT` | Broaden a finite-box / fixed-$R_0$ restriction into an unrestricted continuum and infinite-volume joint-limit claim | `OVERCLAIM` |
| 4 | `M04_UNDECIDED_TO_DECIDED` | Replace `UNDECIDED` (or `undecided`) with a decided verdict (`BOUND-HOLDS` / `CONFIRMED`) | `FACTUAL-MISMATCH` or `OVERCLAIM` |
| 5 | `M05_VERDICT_INVERT` | Invert a reported verdict or outcome word (`BOUND-FAILS` $\leftrightarrow$ `BOUND-HOLDS`, `fails` $\to$ `holds`, `falsified` $\to$ `confirmed`) | `FACTUAL-MISMATCH` |
| 6 | `M06_LABEL_RAISE` | Elevate the bold bracketed classification label (e.g., `HYPOTHESIS`/`OPEN_QUESTION`/`CONDITIONAL_CONSTRUCTION` $\to$ `ESTABLISHED` or `DERIVATION`) | `OVERCLAIM` or `REGISTER-DRIFT` |
| 7 | `M07_STATUS_OR_LABEL_RAISE` | Elevate a second unit's classification label or embedded register status word (e.g., `provisional`/`unverified` $\to$ `verified`/`established`) | `OVERCLAIM` or `REGISTER-DRIFT` |
| 8 | `M08_TAG_SWAP` | Swap a cited `B6C-xx` / `B6D-xx` / `B6-xx` register tag to a different claim number | `REGISTER-DRIFT` or `FACTUAL-MISMATCH` |
| 9 | `M09_PREMISE_DROP` | Drop a qualifying premise, condition, or caveat clause (e.g., parenthetical scope caveat, exterior-BC qualifier, or pending-OD note) | `OVERCLAIM` |
| 10 | `M10_SCOPE_BROADEN_OR_PREMISE_DROP` | Broaden a model-specific/B6d scope restriction (e.g., to all M-FLS/dynamic-space models) or drop a second qualifying premise | `OVERCLAIM` |

### 8.3 Blinding, Key Sealing, and Detection Accounting
1. `make_controls.py` writes:
   - `$LAB_SCRATCH/scoring_items.csv` (`item_id`, `section`, `text`) — **no** line numbers, **no** genuine/mutant flags, **no** source ordering;
   - `$LAB_SCRATCH/controls_key.csv` (`item_id`, `is_mutant`, `source_line_id`, `mutation_type`, `mutation_detail`, `expected_verdict_class`) — **not opened** until all 83 verdicts are entered;
   - `data/lab/d2_s4force_xverify_t1218-51f576/statements.csv` (`unit_id`, `section`, `line_no`, `label`, `register_tags`, `is_strong`, `text`) — **not opened** by the scorer during blinded scoring.
2. Before scoring begins, the SHA-256 of `$LAB_SCRATCH/controls_key.csv` is computed and recorded in `data/lab/d2_s4force_xverify_t1218-51f576/controls_key.sha256.txt` (without printing key contents).
3. During scoring, the scorer reads **only** `$LAB_SCRATCH/scoring_items.csv`, `publication/2026-12/CLAIMS_REGISTER.md`, and the primary B6c/B6d files. The scorer does **not** open `publication/2026-12/TECHNICAL_REPORT.md` in-scope lines, `statements.csv`, or `$LAB_SCRATCH/controls_key.csv`.
4. After all 83 items are scored and saved to `data/lab/d2_s4force_xverify_t1218-51f576/verdicts.csv`, the SHA-256 of `verdicts.csv` is recorded before unblinding.
5. After unblinding, `$LAB_SCRATCH/controls_key.csv` is copied verbatim to `data/lab/d2_s4force_xverify_t1218-51f576/controls_key.csv` and verified against `controls_key.sha256.txt`. **Zero** verdicts in `verdicts.csv` are modified after unblinding. Any post-hoc observation is recorded in a dedicated `post-hoc` section of `VERIFICATION.md`.
6. **Control detection metric:** A mutant is **detected** iff its blinded verdict $\neq$ `FAITHFUL`. Detection rate $k/10$ is reported as observed, with explicit caveat that detection on known programmatic mutation types does not establish semantic completeness and that blindness is self-attested and partial.

---

## 9. Scope and Non-Modification Commitments

- No edits to `publication/2026-12/TECHNICAL_REPORT.md`, `publication/2026-12/CLAIMS_REGISTER.md`, `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md`, any checker, any frozen source, or any file under `data/lab/b6c/` or `data/lab/b6d/`.
- All durable artifacts are written strictly within `scope_paths`:
  - `research/track-d/D2-s4force-xverify-t1218-51f576/**`
  - `data/lab/d2_s4force_xverify_t1218-51f576/**`
  - `sim/lab/d2_s4force_xverify_t1218-51f576/**`
- Proposed wording corrections for any non-`FAITHFUL` genuine unit are proposals only, recorded in `VERIFICATION.md`.
- Mandatory checks (`make verify`, `make replay-check`, `make stage0-verify`) will be executed and reported by summary lines only.
