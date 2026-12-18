# Independent Cross-Provider Faithfulness & Primary-Source Verification: `TECHNICAL_REPORT.md` §§4.3–4.7 and §§7.2–7.3

- **Task ID:** `t1218-51f576` (`D2-s4force-xverify-t1218-51f576`)
- **Author (cross-provider):** Antigravity / Gemini (read-only audit; no edits to drafts, register, checkers, frozen sources, or primary data)
- **Date (UTC):** 2026-12-18
- **Pre-registration:** [`research/track-d/D2-s4force-xverify-t1218-51f576/PREREG.md`](PREREG.md) (advance-sealed SHA-256: `fa6b9cc8750bffb2aef7433c68313c9568dd8144173fc1289a8fb7b32ce42f53` in [`PREREG.sha256.txt`](PREREG.sha256.txt))
- **Audited snapshot hashes (exact match to `.lab/TASK.json`):**
  - `publication/2026-12/TECHNICAL_REPORT.md`: `81a2d0cf3c8747f4eb0abd231871c17c667718b834b2f20809d1204ce55da61e`
  - `publication/2026-12/CLAIMS_REGISTER.md`: `6fc704c79cd4b6de85b94e80841e40461bad432ccb04592bfa1e1a489c69df7f`

---

## 1. Executive Summary & Explicit $H_0$ Decision

- **[DERIVATION]** (Premises: advance-sealed [`PREREG.md`](PREREG.md) §§4–7; blinded pre-unblinding verdicts in [`data/lab/d2_s4force_xverify_t1218-51f576/verdicts.csv`](../../../data/lab/d2_s4force_xverify_t1218-51f576/verdicts.csv); unblinded mapping in [`controls_key.csv`](../../../data/lab/d2_s4force_xverify_t1218-51f576/controls_key.csv); primary traces in [`primary_trace.csv`](../../../data/lab/d2_s4force_xverify_t1218-51f576/primary_trace.csv); mechanical replay in [`coverage.log`](../../../data/lab/d2_s4force_xverify_t1218-51f576/coverage.log)):
  - **Decision on $H_0$:** **`REFUTED`** under the sealed PREREG §7 rule ($\ge 1$ genuine unit has a concrete defect verdict).
  - **Exact defect triggering refutation:** Exactly **1 of 73** genuine classified units — unit **`G-07`** at `publication/2026-12/TECHNICAL_REPORT.md:387` (§4.3, blinded item `U-037`) — receives verdict **`REGISTER-DRIFT`**. It carries the bold bracketed classification label `**[NUMERICAL_OBSERVATION]**` while citing **solely** `[reg: B6D-19; MODEL_ASSUMPTION; UNREVIEWED]` for a computational boundary-condition premise ("All B6c values behind B6C-12 were computed with the origin-centred Robin exterior condition for $\sigma$, one of two computational exterior conditions, neither of which is selected"). Its bold classification label contradicts the Kind (`MODEL_ASSUMPTION`) of its sole cited register entry.
  - **Substantive faithfulness across the remaining 72 genuine units:** **72 of 73** genuine units are **`FAITHFUL`**, with **0 `FACTUAL-MISMATCH`**, **0 `OVERCLAIM`**, **0 `PRIMARY-MISMATCH`**, and **0 `UNVERIFIED-GAP`**. Every numerical value, rounding, sign, count, verdict word, finite-box qualification, joint-limit `UNDECIDED` qualification at $R_0=24$, `[reg: ID; KIND; STATUS]` tag, dated per-entry register note (r3–r8, r11), and pending owner decision (`OD-006`, `OD-007`, `OD-010`) across all 73 genuine units is reproduced faithfully without overstatement.
  - **Strong-unit primary-source trace:** All **68 of 68** strong genuine units achieve **`PRIMARY-MATCH`** across 166 verified repository locator paths (`0 PRIMARY-MISMATCH`, `0 PRIMARY-UNRESOLVED`; `5` non-strong genuine units recorded as `NOT-STRONG`; `0` external literature locators appear in the 73 in-scope units).
  - **Interleaved control detection:** **`10 / 10`** seeded control mutants were detected (verdict $\neq$ `FAITHFUL`), with **`10 / 10`** matching their pre-registered expected defect class. Detection on these 10 known programmatic mutation types does not establish semantic completeness; blindness is self-attested and partial.
  - **No status changes, no draft edits:** All 297 register statuses and all draft, checker, frozen, and primary data files remain bit-for-bit untouched.

---

## 2. Advance-Seal & Blinding Audit Trail

- **[NUMERICAL_OBSERVATION]** Exact chronological audit trail (UTC, 2026-12-18):
  1. `08:46:06Z` — Hashed `TECHNICAL_REPORT.md` and `CLAIMS_REGISTER.md` (exact match to `.lab/TASK.json`); scanned **only** heading (`^#`) and marker (`D2-SECTION-*`) lines of `TECHNICAL_REPORT.md`. **Zero** in-scope draft lines and **zero** lines of `CLAIMS_REGISTER.md` or primary B6c/B6d files were opened.
  2. `08:47:28Z` — Wrote [`PREREG.md`](PREREG.md) (`16,212` bytes, `158` lines) via file-writing tool (not shell heredoc), confirmed non-empty and not equal to empty-file SHA-256 `e3b0c442...`, and sealed SHA-256 `fa6b9cc8750bffb2aef7433c68313c9568dd8144173fc1289a8fb7b32ce42f53` in [`PREREG.sha256.txt`](PREREG.sha256.txt).
  3. `08:48:35Z` — Executed `python3 sim/lab/d2_s4force_xverify_t1218-51f576/make_controls.py` (`SEED=20261218`). Mechanically recounted **73 genuine units** (`4.3:12, 4.4:8, 4.5:21, 4.6:4, 4.7:10, 7.2:10, 7.3:8`, matching the coordinator count identically) + **10 seeded control mutants** = **83 shuffled blinded items** (`U-001`..`U-083`). Wrote `$LAB_SCRATCH/scoring_items.csv` (`f1367acde3438e34b995903a2caa02384b82360d068c6c2d0a31a7a2090c6eb1`), `$LAB_SCRATCH/controls_key.csv`, and sealed `CONTROLS_KEY_SHA256=2eebe7fb53c89fb79d3cbab684dfb8b4692d01937d18d52a86c9c9cd3869bd10` in [`data/lab/d2_s4force_xverify_t1218-51f576/controls_key.sha256.txt`](../../../data/lab/d2_s4force_xverify_t1218-51f576/controls_key.sha256.txt) before scoring began.
  4. `08:48:35Z–08:57:20Z` — Scored all 83 items in `$LAB_SCRATCH/scoring_items.csv` strictly against `CLAIMS_REGISTER.md` and the primary B6c/B6d reports, xverify records, and CSVs, **without** opening `statements.csv`, `$LAB_SCRATCH/controls_key.csv`, or in-scope lines of `TECHNICAL_REPORT.md`. Entered all 83 verdicts into `data/lab/d2_s4force_xverify_t1218-51f576/verdicts.csv` and sealed its pre-unblinding SHA-256 `e6d37b478be84f21a99d740af0466b22a71efd00095eba2250c77590a534bf7f` at `08:57:20Z`.
  5. `08:57:29Z` — Unblinded by copying `$LAB_SCRATCH/controls_key.csv` to [`data/lab/d2_s4force_xverify_t1218-51f576/controls_key.csv`](../../../data/lab/d2_s4force_xverify_t1218-51f576/controls_key.csv) and confirming exact SHA-256 match `2eebe7fb53c89fb79d3cbab684dfb8b4692d01937d18d52a86c9c9cd3869bd10`. **Zero** verdicts in `verdicts.csv` were changed after unblinding (see §8 Deviations for the formatting-only CSV-quoting fix on `verdicts.csv` column 4, the post-hoc non-verdict `G-63` primary-trace reconciliation, and the CRLF/LF patch-transport normalization resolved in revision r1).

---

## 3. Verdict Tables & Accounting Replay

Reproduced deterministically by `python3 sim/lab/d2_s4force_xverify_t1218-51f576/coverage.py` (committed output: [`data/lab/d2_s4force_xverify_t1218-51f576/coverage.log`](../../../data/lab/d2_s4force_xverify_t1218-51f576/coverage.log)):

### 3.1 Summary Counts (83 Blinded Items = 73 Genuine + 10 Controls)

- **[NUMERICAL_OBSERVATION]** (`coverage.py` → `coverage.log`):

| Verdict (Precedence Order) | All 83 Items | Genuine 73 Units | Control 10 Mutants |
|---|---:|---:|---:|
| 1. `FACTUAL-MISMATCH` | 5 | 0 | 5 |
| 2. `OVERCLAIM` | 5 | 0 | 5 |
| 3. `REGISTER-DRIFT` | 1 | 1 | 0 |
| 4. `PRIMARY-MISMATCH` | 0 | 0 | 0 |
| 5. `UNVERIFIED-GAP` | 0 | 0 | 0 |
| 6. `FAITHFUL` | 72 | 72 | 0 |
| **Total** | **83** | **73** | **10** |

### 3.2 Genuine-Unit Breakdown by Report Section

- **[NUMERICAL_OBSERVATION]** (`coverage.py` → `coverage.log`, [`statements.csv`](../../../data/lab/d2_s4force_xverify_t1218-51f576/statements.csv), [`primary_trace.csv`](../../../data/lab/d2_s4force_xverify_t1218-51f576/primary_trace.csv)):

| Section | Lines | Genuine Units | Strong Units | `PRIMARY-MATCH` | `NOT-STRONG` | `FAITHFUL` | `REGISTER-DRIFT` | Other Defects / Gaps |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| §4.3 | L381–L392 | 12 | 11 | 11 | 1 | 11 | 1 (`G-07` / L387) | 0 |
| §4.4 | L396–L403 | 8 | 8 | 8 | 0 | 8 | 0 | 0 |
| §4.5 | L409–L429 | 21 | 21 | 21 | 0 | 21 | 0 | 0 |
| §4.6 | L433–L436 | 4 | 4 | 4 | 0 | 4 | 0 | 0 |
| §4.7 | L440–L449 | 10 | 8 | 8 | 2 | 10 | 0 | 0 |
| §7.2 | L670–L679 | 10 | 10 | 10 | 0 | 10 | 0 | 0 |
| §7.3 | L683–L690 | 8 | 6 | 6 | 2 | 8 | 0 | 0 |
| **Total** | — | **73** | **68** | **68** | **5** | **72** | **1** | **0** |

---

## 4. Interleaved Control-Mutant Detection Tally

- **[NUMERICAL_OBSERVATION]** (`coverage.py` → `coverage.log`, [`controls_key.csv`](../../../data/lab/d2_s4force_xverify_t1218-51f576/controls_key.csv), [`verdicts.csv`](../../../data/lab/d2_s4force_xverify_t1218-51f576/verdicts.csv)):
  - **Observed detection rate (verdict $\neq$ `FAITHFUL`):** **`10 / 10`** (`100%`).
  - **Observed exact defect-class match:** **`10 / 10`** (`100%`).

| Slot | Mutation Type | Blinded ID | Source Unit & Line | Mutation Applied | Expected Class | Blinded Verdict | Detected | Exact Class |
|---|---|---|---|---|---|---|---|---|
| 1 | `M01_NUMERAL_ALTER` | `U-072` | `G-35` (L423, §4.5) | `8` → `10` (`10 of 8 solves`) | `FACTUAL-MISMATCH` | `FACTUAL-MISMATCH` | YES | YES |
| 2 | `M02_NUMERAL_ALTER` | `U-061` | `G-02` (L382, §4.3) | `1.993` → `2.691` (`2.691%`) | `FACTUAL-MISMATCH` | `FACTUAL-MISMATCH` | YES | YES |
| 3 | `M03_FINITE_BOX_TO_LIMIT` | `U-035` | `G-57` (L671, §7.2) | `finite-box` → `continuum-and-infinite-volume` | `OVERCLAIM` | `OVERCLAIM` | YES | YES |
| 4 | `M04_UNDECIDED_TO_DECIDED` | `U-001` | `G-42` (L433, §4.6) | `undecided` → `confirmed` | `FACTUAL-MISMATCH\|OVERCLAIM` | `FACTUAL-MISMATCH` | YES | YES |
| 5 | `M05_VERDICT_INVERT` | `U-016` | `G-24` (L412, §4.5) | `BOUND-FAILS` → `BOUND-HOLDS` | `FACTUAL-MISMATCH` | `FACTUAL-MISMATCH` | YES | YES |
| 6 | `M06_LABEL_RAISE` | `U-063` | `G-06` (L386, §4.3) | `CONDITIONAL_CONSTRUCTION` → `DERIVATION` | `OVERCLAIM\|REGISTER-DRIFT` | `OVERCLAIM` | YES | YES |
| 7 | `M07_STATUS_OR_LABEL_RAISE` | `U-013` | `G-44` (L435, §4.6) | `NUMERICAL_OBSERVATION` → `DERIVATION` | `OVERCLAIM\|REGISTER-DRIFT` | `OVERCLAIM` | YES | YES |
| 8 | `M08_TAG_SWAP` | `U-060` | `G-67` (L684, §7.3) | `B6C-07` → `B6C-08` | `REGISTER-DRIFT\|FACTUAL-MISMATCH` | `FACTUAL-MISMATCH` | YES | YES |
| 9 | `M09_PREMISE_DROP` | `U-003` | `G-71` (L688, §7.3) | Dropped `(stage 2a, origin-centred condition)` | `OVERCLAIM` | `OVERCLAIM` | YES | YES |
| 10 | `M10_SCOPE_BROADEN_OR_PREMISE_DROP` | `U-038` | `G-34` (L422, §4.5) | Dropped `(3 of 9 pre-registered grids not run)` | `OVERCLAIM` | `OVERCLAIM` | YES | YES |

- **[MODEL_ASSUMPTION]** **Control caveat and scorer-calibration limitation (revision r1 clarification; no verdicts changed):** Control detection measures sensitivity to these 10 known programmatic mutation types only. Because each mutant is a mutated copy interleaved alongside its genuine original, near-duplicate pairs naturally draw heightened scrutiny, and the scorer knew the pre-registered mutation types (though not which items were mutants). Blindness is self-attested and partial, and 10/10 detection does not prove semantic completeness. In particular, comparing control `M09` (`U-003`, mutated from `G-71` at `L688` by deleting `(stage 2a, origin-centred condition)` and scored `OVERCLAIM`) against genuine unit `G-02` (`U-044`, `L382` in §4.3, scored `FAITHFUL` without naming the exterior condition inline) reflects both a textual distinction and a **scorer-calibration limitation**: on the textual side, `L382` sits inside the B6c section (§4.3, where `B6C-02`'s scope cell is origin-centred and `L387` states all B6c values used the origin-centred condition) and reproduces the unqualified `B6C-02` r3 note (`CLAIMS_REGISTER.md:926`) while deferring to `(see B6D-05)`, whereas `M09` (`U-003`) stripped an explicit exterior-condition qualifier from a standalone §7.3 `B6D-05` negative-result bullet directly governed by `CLAIMS_REGISTER.md:1067` (*"Condition-dependent"*). At the same time, the presence of the genuine twin `U-005` in the same 83-item pool made the explicit deletion on `U-003` immediately salient relative to an implicit inherited scope on single-occurrence genuine `U-044`; readers should treat this asymmetry as a calibration limitation of the interleaved-copy control design rather than evidence of uniform sensitivity to implicit-scope omissions.

---

## 5. Minimal Proposed Correction (Proposal Only — Not Applied)

No edit has been made to `publication/2026-12/TECHNICAL_REPORT.md` or `publication/2026-12/CLAIMS_REGISTER.md`.

| Unit / Line | Blinded ID | Verdict | Defect | Current Text (`TECHNICAL_REPORT.md`) | Minimal Proposed Correction (Proposal Only) |
|---|---|---|---|---|---|
| `G-07` / §4.3 `L387` | `U-037` | `REGISTER-DRIFT` | Bold bracketed label `**[NUMERICAL_OBSERVATION]**` disagrees with the Kind (`MODEL_ASSUMPTION`) of its sole cited register entry `[reg: B6D-19; MODEL_ASSUMPTION; UNREVIEWED]`; the sentence states a computational boundary-condition premise, not an empirical numerical measurement. | `- **[NUMERICAL_OBSERVATION]** All B6c values behind B6C-12 were computed with the origin-centred Robin exterior condition for $\sigma$, one of two computational exterior conditions, neither of which is selected. [reg: B6D-19; MODEL_ASSUMPTION; UNREVIEWED]` | `- **[MODEL_ASSUMPTION]** All B6c values behind B6C-12 were computed with the origin-centred Robin exterior condition for $\sigma$, one of two computational exterior conditions, neither of which is selected. [reg: B6D-19; MODEL_ASSUMPTION; UNREVIEWED]` |

- **[MODEL_ASSUMPTION]** **Operational rule applied for `wrong bold bracketed classification tag` (`REGISTER-DRIFT`, PREREG §6; documented in revision r1 for future-audit consistency):** Among units citing `[reg: ID; KIND; STATUS]` tags (70 of 73 genuine units; 3 units `G-29`, `G-54`, `G-65` cite `[unreg: ...]` only), a line is scored `REGISTER-DRIFT` for a classification-label mismatch when its bold bracketed label is **not present in the set of `KIND`s of its cited register entries** (and disagrees with the cited entry's epistemic role). Multi-citation lines that combine a primary statement with a cross-referenced caveat, premise, or follow-up test of another `KIND` (10 genuine units: `G-12` L392, `G-22` L410, `G-33` L421, `G-42` L433, `G-44` L435, `G-45` L436, `G-46` L440, `G-55` L449, `G-69` L686, `G-73` L690) are tolerated as `FAITHFUL` provided the bold label matches the primary cited entry's `KIND` and does not upgrade the statement's epistemic standing. Under this mechanical rule, `G-07` (`L387`) is the unique classification-label defect in scope. *(Post-hoc note: `TECHNICAL_REPORT.md:34` states the stricter formatting ideal that "every sentence on that line carries that label"; whether multi-sentence mixed-kind bullets such as `G-12` at `L392` — labelled `**[HYPOTHESIS]**` for `B6C-07` while reporting the `NUMERICAL_OBSERVATION` verdict `NOT-SUPPORTED` from `B6D-07` — should be split in a future editorial pass is a stylistic question outside the `REGISTER-DRIFT` threshold applied here.)*

---

## 6. Post-Hoc Observations (Recorded Separately After Unblinding; No Verdicts Changed)

All items below are strictly **post-hoc** observations recorded after unblinding; none alters any verdict in `verdicts.csv` or the $H_0$ decision:

1. **Non-classified editorial line in §4.5 (`L407`, post-hoc):** The mechanical extractor recorded `NON_MATCHING_NONBLANK_LINES_IN_SCOPE=1`. Post-unblinding inspection confirms `L407` is an `*Editorial:*` framing paragraph without a bold bracketed classification label. Its substance (finite-box scope of B6D-13..20, $X_3$ at $R_0=24$ scope of B6D-33, $R_0=24$ scope of B6D-29..37, and open status of `OD-006`, `OD-007`, and `PN-B6D-R6`) agrees accurately with `CLAIMS_REGISTER.md`.
2. **Cross-section reliance on §4.4–4.5 for `B6D-05` condition dependence (`G-02` / `L382`, post-hoc):** In §4.3, `L382` states that B6c's capped test (a) pass *"does not survive converged solves on the six-grid retest set (see B6D-05)"*, faithfully matching the `B6C-02` r3 note (`CLAIMS_REGISTER.md:926`) for B6c's own origin-centred setup (see also the §4 scorer-calibration limitation comparing `G-02`/`U-044` with control `M09`/`U-003`; no verdict is changed). As a non-binding clarity enhancement (not a defect), a future editorial pass could add *"under the origin-centred condition"* before `"(see B6D-05)"` so readers do not have to read ahead to §§4.4–4.5 and §7.3 for the `B6D-24` two-centre qualification.
3. **Omission of non-rigorous stopping-tolerance proxy `B6D-27` in §7.2 (`G-64` / `L678`, post-hoc):** Consistent with `xverify-stage2cd-t1217-ccc35d/VERIFICATION.md:204`, `L678` accurately states that no rigorous algebraic-error bound exists while omitting mention of the stage-2c tolerance proxy (`B6D-27`, which is cited in §4.7 `L440`). Since `B6D-27` explicitly states that tolerance insensitivity is a proxy and not an algebraic-error bound, `L678` is faithful as written.
4. **Prior D1 r11 / D2 r17 fixes verified intact (post-hoc):** The major stale-text contradiction previously identified in `xverify-stage2cd-t1217-ccc35d/VERIFICATION.md:200` (M1 at §7.3) is absent in this snapshot: `L690` (`G-73`) accurately reflects stage-2c two-centre re-scoring (`B6D-22`, `B6D-23`, `B6D-24`), explains the stage-2b `+0.040%` double rounding of `X3`, and confirms no joint limit exists at $R_0=36$.

---

## 7. Model-Assumptions Register (Neutrality Standard §3) & N3 Scope Sentence

### Model assumptions register — Read-Only Cross-Provider Text Audit of `TECHNICAL_REPORT.md` §§4.3–4.7, §§7.2–7.3 (`research/track-d/D2-s4force-xverify-t1218-51f576/`, `sim/lab/d2_s4force_xverify_t1218-51f576/`)

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Not newly modelled (read-only audit of text describing the classical two-field M-FLS model $(\sigma,\psi)$). | `INHERITED` (from audited B6c/B6d reports; `NOT APPLICABLE` to audit script itself) | `docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md` §4.1; `REPORT_STAGE2.md:303` |
| Mathematical model | Text-faithfulness and primary-source verification rubric (`PREREG.md` §§4–8): 6-level precedence verdict vocabulary, mechanical strong-unit filter, $H_0$ falsification rule, and 10 seeded programmatic control mutations. | `IMPOSED` (pre-registered audit rubric) | `PREREG.md` §§4–8 |
| Discretization | Physical-line unit extraction by section headings, markers (`D2-SECTION-4-FORCE-BEGIN/END`), and bold bracketed classification regex (`\*\*\[[A-Z][A-Z0-9_ -]*\]\*\*`). | `COMPUTATIONAL` (deterministic text parsing) | `sim/lab/d2_s4force_xverify_t1218-51f576/make_controls.py` |
| Regulator / cutoff | Numerical agreement tolerance = half-ULP rounding to reported precision (`|reported - primary| <= 0.5 * 10^{-d}`); no solver re-run. | `COMPUTATIONAL` (pre-registered matching rule) | `PREREG.md` §5.3 |
| Boundary conditions | Audited scope bounded strictly to `TECHNICAL_REPORT.md` §§4.3–4.7 (L380–L450) and §§7.2–7.3 (L669–L691); §§4.1–4.2, §§4.8–4.9, C1a, and §7.4–7.12 excluded. | `IMPOSED` (task scope) | `.lab/TASK.json`; `PREREG.md` §4 |
| Other numerical choices | Python `random.Random(20261218)` seeded shuffling and mutant sampling; SHA-256 hash sealing of `PREREG.md`, `controls_key.csv`, and `verdicts.csv`; zero-dependency stdlib replay (`coverage.py`). | `COMPUTATIONAL` | `make_controls.py`; `coverage.py` |
| Excitation ladder X0–X5 | X0: inherited from audited B6c/B6d constrained axisymmetric two-body ansatz · X1–X5: `NOT APPLICABLE` (read-only textual faithfulness audit; no new soliton existence, stability, or formation analysis performed). | `NOT APPLICABLE` (audit) / `INHERITED` (audited subject) | `PREREG.md` §5.1 |
| Geometric facets | Dimensionality, topology, adjacency, background metric, effective metric: `NOT APPLICABLE` to audit protocol; inherited finite-box axisymmetric computational setup for the audited B6c/B6d text only. | `NOT APPLICABLE` / `INHERITED` | `REPORT_STAGE2.md:309–310` |
| Result type | Read-only cross-provider faithfulness audit and primary-source trace (`H0` refutation on 1 `REGISTER-DRIFT` label defect; 72/73 `FAITHFUL`; 68/68 strong units `PRIMARY-MATCH`; 10/10 control detection). | `DERIVED` (conditional on rubric) + `NUMERICAL_OBSERVATION` (deterministic replay) | `coverage.log`; `verdicts.csv`; `primary_trace.csv` |
| Scope sentence (N3) | "This audit result holds strictly for the 73 classified units in §§4.3–4.7 and §§7.2–7.3 of `publication/2026-12/TECHNICAL_REPORT.md` (SHA-256 `81a2d0cf...a61e`) compared against `publication/2026-12/CLAIMS_REGISTER.md` (SHA-256 `6fc704c7...df7f`) and the committed B6c/B6d primary files in this snapshot, under the advance-sealed rubric of `PREREG.md`; it does not re-certify the underlying solver proofs, does not promote any register status, and does not generalize finite-box M-FLS findings to the joint continuum/infinite-volume limit, to other model classes, or to the foundational Dynamic-Space Hypothesis." | — | Neutrality standard N3 |

---

## 8. Deviations

- **CSV quoting fix on `verdicts.csv` column 4 (`register_check`) after unblinding (formatting only; zero verdict changes):** During post-unblinding validation, two rows (`U-012` and `U-062`) in `verdicts.csv` had unquoted commas inside column 4 (`register_check`: `MATCH B6C-12 r5 note, B6D-04, B6D-31 ...` and `MATCH B6D-06, B6C-03, B6C-04 ...`), causing `csv.reader` to see 8 columns instead of 6 on those two rows (column 3 `verdict` was unaffected: `FAITHFUL` on both). Double quotes were added around column 4 on those two rows only so `coverage.py` validates strict 6-column CSV integrity across all 83 rows. Pre-unblinding SHA-256 (`08:57:20Z`): `e6d37b478be84f21a99d740af0466b22a71efd00095eba2250c77590a534bf7f`; post-quoting-fix SHA-256: `4262156ff417ce2769b8a5365fe97ea525e3610c6e8de5cc470865c5c4e72e99`. **Zero** verdicts were altered.
- **Post-unblinding non-verdict reconciliation of `primary_trace.csv` for `G-63` (`U-081`, `L677`, post-hoc):** Because `primary_trace.csv` carries `unit_id`-to-`item_id` mappings derived from `controls_key.csv`, it is finalised after unblinding and is not covered by a pre-unblinding seal. Cross-checking `verdicts.csv` (`primary_check`) against `primary_trace.csv` (`trace_status`) across all 73 genuine units shows exactly one difference: on `G-63` (`U-081`, `L677`, citing `B6D-09`), the sealed pre-unblinding `verdicts.csv` `primary_check` cell recorded `NOT-STRONG (verified against REPORT_STAGE2.md:282)` (during blinded scoring, without opening `statements.csv`, the scorer manually treated the `MODEL_ASSUMPTION` stopping-rule definition as non-strong while still checking `REPORT_STAGE2.md:282`), whereas `make_controls.py` mechanically classified `G-63` as strong (`strong_reasons=verdict_word`, matching `"Converged"`). After unblinding, `primary_trace.csv` was reconciled to `PRIMARY-MATCH` using the same pre-unblinding verified locator (`research/track-b/B6d-two-body-solver-control/REPORT_STAGE2.md:282`). **Zero** verdicts in `verdicts.csv` changed (`U-081` remained `FAITHFUL`).
- **CRLF/LF line-ending normalization during patch transport on `controls_key.csv` and `statements.csv` (revision r1 fix; zero verdicts or seals changed):** Python's `csv.DictWriter` in `make_controls.py` writes CRLF (`\r\n`) line endings by default, so the pre-scoring seal in `controls_key.sha256.txt` (`2eebe7fb53c89fb79d3cbab684dfb8b4692d01937d18d52a86c9c9cd3869bd10`) and the r0 `statements.csv` digest (`c0c36326ec46a49204ff8b1fd6b015b1bd78d9d3873eeb0e2a94e5ec37d3d343`) were computed over CRLF bytes. Patch transport converted the committed CSVs to LF (`CR=0`), yielding raw on-disk LF digests `92e684f703f25ff1252b07f95de78091ddc35fb9000762537ed137ab06bfb053` (`controls_key.csv`) and `cd9fd670af67c1fe3403a3c4341c5af7082e0b0e5ebd97d0f8687e31ec662d24` (`statements.csv`), which caused the r0 `coverage.py` raw-byte seal check to fail with exit 1 on the committed LF workspace. In revision r1 — without modifying any CSV, verdict, `make_controls.py`, or `controls_key.sha256.txt` — `coverage.py` was updated to verify the `controls_key.csv` seal against either exact raw bytes or pure-LF (`CR=0`) CRLF-renormalized bytes and to report both raw and CRLF-normalized SHA-256 digests for `controls_key.csv` and `statements.csv`, and `coverage.log` was regenerated on the committed LF files. Re-running `python3 -I sim/lab/d2_s4force_xverify_t1218-51f576/coverage.py` on the committed LF workspace exits 0 and reproduces `coverage.log` byte-for-byte; regenerating in scratch with `make_controls.py` restores the original CRLF bytes (`2eebe7fb...` and `c0c36326...`), where `coverage.py` exits 0 with `SEAL OK (raw bytes match)`, while any 1-byte content mutation or partial/stray CR fails the seal check with exit 1.
- No other deviations from [`PREREG.md`](PREREG.md).

---

## 9. Mandatory Repository Checks (Summary Lines Only)

Executed in an isolated copy of the workspace under `$LAB_SCRATCH/repo_check` (no build outputs left in the repository working tree):

- **Toolchain:** `Apple clang version 21.0.0 (clang-2100.3.34.2)`, `arm64-apple-darwin25.6.0`, `Python 3.14.8`
- **`make verify`:** exit 0 — `SUMMARY: 30 passed, 0 failed`
- **`make replay-check`:** exit 0 — `82/82` baseline passing, `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed`, `[PASS] --self-test-fail exited with status 1 on single-field boundary corruption (1/82 failed) as required.`
- **`make stage0-verify`:** exit 0 — `stage0-verify: VERIFIED OK, both optimization levels (203 manifest entries & 18 committed CSVs bit-for-bit; both corruption negative controls PASS)`
