# Verification Report — Blind Cross-Provider Faithfulness, N3-Overreach and Superseding-Note Audit of Technical Report Foundation Units (`t1224-7274e3`)

- **Task ID:** `t1224-7274e3` (Track D; revision r1; independent cross-provider review only; no edits to drafts, register, or existing checkers; no new physics computation)
- **Preregistration:** [`PREREG.md`](PREREG.md), SHA-256 `e181a25de17520c6630ddca14910c8276d4a64229f207390c8f350ac6d1f2184` in [`PREREG.sha256.txt`](PREREG.sha256.txt), sealed at `2026-12-24T08:24:01Z` prior to reading any in-scope body line, any register line, or any primary source (unchanged in r1).
- **Target document (read-only):** `publication/2026-12/TECHNICAL_REPORT.md` (`§§3.1–3.3, 3.7, 3.8, 3.10, 3.11`, `§§4.1, 4.2, 4.8`, and `§7.7`)
- **Register authority (read-only):** `publication/2026-12/CLAIMS_REGISTER.md` (297 main-table rows plus dated revision and per-entry notes through D1 r21)
- **Bibliography file (read-only):** `publication/2026-12/REFERENCES.md`
- **Data & logs:** `data/lab/d2_foundation_xverify-t1224-7274e3/` (`units.csv`, `primary_trace.csv`, `controls_key.csv`, `controls_key.sha256.txt`, `controls.log`, `controls_r1_key.csv`, `controls_r1_key.sha256.txt`, `controls_r1_deck.tsv`, `controls_r1_blind_grades.tsv`, `controls_r1_blind_grades.sha256.txt`, `controls_r1.log`, `coverage.log`, `locators.log`, `tally_check.log`, `run_compare.log`, `inputs_sha256.txt`)
- **Scripts:** `sim/lab/d2_foundation_xverify-t1224-7274e3/` (stdlib-only `python3 -I`, documented in `README.md`)

**Governance notice:** `[MODEL_ASSUMPTION]` (protocol scope premise, not a physical model assumption) This report records an independent cross-provider text and provenance audit; it is **not** formal journal peer review, promotes no register entry, resolves no open owner decision (`OD-005`–`OD-015`), and offers replacement wording as **proposals only** for a subsequent correction-only task.

---

## 0. Revision r1 Summary (Response to Cross-Provider Review Findings F1–F7)

`[DERIVATION]` (premises: cross-provider review findings F1–F7 on r0, live `CLAIMS_REGISTER.md`, and primary sources; `PREREG.md`, `PREREG.sha256.txt`, and R0 control logs are preserved untouched):

1. **F1 (major — locator drift in dated notes and audit citations):** `[NUMERICAL_OBSERVATION]` Every `CLAIMS_REGISTER.md` and `B4S_CONSISTENCY_AUDIT.md` line locator in `primary_trace.csv`, `units.csv`, and `VERIFICATION.md` was regenerated programmatically from the live files and verified fail-closed by `sim/lab/d2_foundation_xverify-t1224-7274e3/check_locators.py` (`data/lab/d2_foundation_xverify-t1224-7274e3/locators.log`: `LOCATOR_CHECK=PASS`, 0 errors; discriminating line-shift negative control exits 1).
2. **F2 (major — weak R0 template controls):** `[DERIVATION]` Section 3.2 and §4 now state plainly that R0's `premise_deletion` controls did not delete any premise (both flipped role words) and that all 14 R0 controls were template-generated and detectable without consulting the register, giving R0's 14/14 detection low discriminating power for subtle `MISSING-PREMISE` or `STALE-OR-SUPERSEDED` defects. Without revising R0's grades, r1 adds a supplementary Round-1 subtle-control suite (`controls_r1_*`: 14 non-template mutations including genuine clause deletions and realistic superseded-verdict reversions such as `§3.6` L131, shuffled with 14 unmodified `FAITHFUL` originals) graded blindly by a fresh read-only subagent forbidden from reading `TECHNICAL_REPORT.md` or the key (`controls_r1.log`: 14/14 controls detected non-FAITHFUL, 0 missed, 14/14 unmodified originals graded `FAITHFUL`, 0 false positives; same-provider limitation disclosed in §3.2 and §4).
3. **F3 (minor — `check_coverage.py` not fail-closed on Kind/Status mismatches):** `[NUMERICAL_OBSERVATION]` `check_coverage.py` now appends an error and exits 1 on any `[reg: ...]` ID, Kind, or Status mismatch unless the unit carries `TAG-MISMATCH` (primary or secondary). Verified by a discriminating mutation control on `B4S-24` (`COVERAGE_CHECK=FAIL`, exit 1); `README.md` updated.
4. **F4 (minor — uneven grading on `§4.2` `U084` and `U085`):** `[DERIVATION]` For consistency with `U081`–`U083`, `U084` (`§4.2` L378, omitting B6c's `max_iter=5000` cap `B6C-05` hit in all 140 solves and stopping-tolerance values / stage-2c `1e-13` proxy `B6D-27`) and `U085` (`§4.2` L379, omitting ladder level `X1` present in both `B6c/REPORT.md:53` and `REPORT_STAGE2B.md:269`) are re-graded from `FAITHFUL` (R0) to `MISSING-PREMISE` (R1). The overall tally moves transparently from R0's `84 FAITHFUL / 14 non-FAITHFUL` to R1's `82 FAITHFUL / 16 non-FAITHFUL`.
5. **F5 (minor — incomplete `U023` proposed wording):** `[CONDITIONAL_CONSTRUCTION]` `U023`'s proposed replacement in `units.csv` and §2.2 item 4 now includes both that the archived `dsyev` count is exact for the **13 B4k re-exports** and that at **`(0.474,0.1,60)` `dsyev` returns the wrong near-kernel sign on the re-export** (`CLAIMS_REGISTER.md:989`; `TECHNICAL_REPORT.md:131`).
6. **F6 (minor — missing R0 `blind_grades.tsv`):** `[MODEL_ASSUMPTION]` (procedural provenance disclosure) Section 4 candidly discloses that R0's `data/lab/scratch/blind_grades.tsv` and `emit_blind_grades.py` were written to scratch and not preserved. For the supplementary Round-1 subtle controls, the blinded grade file (`controls_r1_blind_grades.tsv`) and its pre-unblinding SHA-256 (`controls_r1_blind_grades.sha256.txt`) are committed durably under `data/lab/d2_foundation_xverify-t1224-7274e3/`.
7. **F7 (suggestion — classification labels on procedural statements and §2.2 sub-bullets):** `[MODEL_ASSUMPTION]` (editorial classification alignment) Every sub-bullet in §2.2 now carries an explicit classification label, and §4 separates objectively verifiable artifact checks (`[NUMERICAL_OBSERVATION]`) from procedural disclosures / protocol limitations (tagged with their procedural role alongside the nearest binding schema category).

---

## 1. Executive Summary and Verdict Tally

`[NUMERICAL_OBSERVATION]` (reproduced by `python3 -I sim/lab/d2_foundation_xverify-t1224-7274e3/tally_verdicts.py --units data/lab/d2_foundation_xverify-t1224-7274e3/units.csv --out data/lab/d2_foundation_xverify-t1224-7274e3/tally_check.log`; verified byte-identical across two runs in `run_compare.log`): Across the eleven in-scope foundation subsections of `publication/2026-12/TECHNICAL_REPORT.md`, the sealed mechanical extraction rule yields exactly **98** statement units (`U001`–`U098`), with **0** deviations from the sealed rule and **0** validation errors (`coverage.log`, `locators.log`).

- **Faithful units:** **82 / 98** (`FAITHFUL`; R0 had 84 before F4 re-graded `U084` and `U085`)
- **Non-FAITHFUL units:** **16 / 98** (`13 STALE-OR-SUPERSEDED`, `2 MISSING-PREMISE`, `1 LOCATOR-OR-QUOTE-DEFECT`)
- **Zero-defect categories (negative findings for defects):**
  - `TAG-MISMATCH`: **0 / 98** (all **102 / 102** `[reg: ...]` bracket tags present in scope match live `CLAIMS_REGISTER.md` on ID, Kind, and Status; verified fail-closed in `coverage.log`)
  - `OVERREACH-N3`: **0 / 98** (no unit widens scope to the foundational Dynamic-Space Hypothesis, overstates an excitation-ladder level X0–X5, or presents an operational failure as scientific evidence)
  - `UNSUPPORTED`: **0 / 98** (no factual, numerical, or sign contradiction against cited register rows or primary sources)
  - `AMBIGUOUS`: **0 / 98**
- **Negative controls (both rounds reported candidly):**
  - **R0 template controls (historical record, low discriminating power):** **14 / 14** detected non-FAITHFUL (`0` missed; `12 / 14` exact class), **caveat:** template-generated and detectable without consulting the register, and `premise_deletion` flipped role words rather than deleting a premise (`controls.log`, §3.2).
  - **R1 supplementary subtle controls (fresh blind read-only subagent, non-template):** **14 / 14** detected non-FAITHFUL (`0` missed; `12 / 14` exact class, 2 shifted cleanly by preregistered precedence with expected class in `secondary_flags`), plus **14 / 14** unmodified `FAITHFUL` originals graded `FAITHFUL` (`0` false positives; `controls_r1.log`, §3.2).
- **Units with open owner-decision dependencies (recorded, not resolved):** **18 / 98** (`OD-005`, `OD-006`, `OD-007`, `OD-010`, `OD-014`).

### 1.1 Primary Verdict Counts

`[NUMERICAL_OBSERVATION]` (from `data/lab/d2_foundation_xverify-t1224-7274e3/tally_check.log`):

| Primary Verdict | Count (R1) | Count (R0) | Secondary Flag Co-occurrences (R1) |
|---|---:|---:|---:|
| `FAITHFUL` | 82 | 84 | — |
| `TAG-MISMATCH` | 0 | 0 | 0 |
| `OVERREACH-N3` | 0 | 0 | 0 |
| `UNSUPPORTED` | 0 | 0 | 0 |
| `MISSING-PREMISE` | 2 | 0 | 2 |
| `STALE-OR-SUPERSEDED` | 13 | 13 | 0 |
| `LOCATOR-OR-QUOTE-DEFECT` | 1 | 1 | 8 |
| `AMBIGUOUS` | 0 | 0 | 0 |
| **Total** | **98** | **98** | **10** |

### 1.2 Per-Subsection Breakdown

`[NUMERICAL_OBSERVATION]` (from `coverage.log` and `tally_check.log`; observed line ranges dynamically extracted from `TECHNICAL_REPORT.md`):

| Subsection | Observed Lines | Bullets | Table Rows | Total Units | `FAITHFUL` | Non-`FAITHFUL` | Non-`FAITHFUL` Breakdown |
|---|---|---:|---:|---:|---:|---:|---|
| `§3.1` Model and premises | 43–53 | 8 | 0 | 8 | 7 | 1 | `STALE-OR-SUPERSEDED=1` (`U001`) |
| `§3.2` Model-assumptions register | 54–70 | 0 | 10 | 10 | 8 | 2 | `STALE-OR-SUPERSEDED=2` (`U009`, `U010`) |
| `§3.3` Excitation ladder X0–X5 | 71–85 | 1 | 8 | 9 | 8 | 1 | `STALE-OR-SUPERSEDED=1` (`U023`) |
| `§3.7` Retracted register entries | 147–163 | 14 | 0 | 14 | 14 | 0 | — |
| `§3.8` Open questions | 164–178 | 12 | 0 | 12 | 10 | 2 | `STALE-OR-SUPERSEDED=2` (`U042`, `U043`) |
| `§3.10` N3 scope sentence | 187–190 | 1 | 0 | 1 | 1 | 0 | — |
| `§3.11` Unregistered statements | 191–202 | 0 | 7 | 7 | 5 | 2 | `STALE-OR-SUPERSEDED=1` (`U055`), `LOCATOR-OR-QUOTE-DEFECT=1` (`U060`) |
| `§4.1` Derived versus imposed | 347–366 | 17 | 0 | 17 | 17 | 0 | — |
| `§4.2` Model-assumptions register | 367–383 | 0 | 10 | 10 | 5 | 5 | `STALE-OR-SUPERSEDED=3` (`U081`, `U082`, `U083`), `MISSING-PREMISE=2` (`U084`, `U085`) |
| `§4.8` Unregistered statements | 456–466 | 0 | 6 | 6 | 3 | 3 | `STALE-OR-SUPERSEDED=3` (`U090`, `U091`, `U092`) |
| `§7.7` Ladder levels not established | 733–739 | 4 | 0 | 4 | 4 | 0 | — |
| **Total** | **11 subsections** | **57** | **41** | **98** | **82** | **16** | **13 `STALE-OR-SUPERSEDED`, 2 `MISSING-PREMISE`, 1 `LOCATOR-OR-QUOTE-DEFECT`** |

`[DERIVATION]` (premises: the 16 non-FAITHFUL findings in `units.csv` and `primary_trace.csv`): Every one of the 16 defects falls into one of four provenance-staleness, missing-premise, or line-drift families rather than physical overstatement or tag mismatch:

1. **Unapplied B4k superseding/qualifying notes in §3.3 and §3.8 (3 units: `U023`, `U042`, `U043`)** — including the known deferred `§3.3` X3 ($l=0$) row (`U023`, flagged in D1 r13 `CLAIMS_REGISTER.md:83–85` and `B4S_CONSISTENCY_AUDIT.md:166`) and the `B4S-23`/`B4S-24` open-question bullets (`U042`, `U043`, carrying dated r3/r4 notes at `CLAIMS_REGISTER.md:991` (`r3 B4S-23`), `CLAIMS_REGISTER.md:1020` (`r4 B4S-23`), and `CLAIMS_REGISTER.md:1021` (`r4 B4S-24`)).
2. **Stale `[unreg: U-1]` citations after D1 r6 registered `U-1` as `B4S-42` (4 units: `U001`, `U009`, `U010`, `U055`)** — `CLAIMS_REGISTER.md:639` (`B4S-42`) and `CLAIMS_REGISTER.md:1132` (`PN-R6-MA`).
3. **Drifted line locator for the register-wide N3 paragraph (`CLAIMS_REGISTER.md:420` vs cited drifted `:106`) (1 primary unit `U060`, plus co-occurring on `U055`)** — caused by revision notes r2–r20 inserted above the main register table.
4. **Section 4 model-assumptions register (`§4.2`) and unregistered table (`§4.8`) omissions and stage-2b staleness after stages 2c/2d were integrated, plus `B6-19`/`B6-05` tail mis-citation and partial registration of `U4-11` (8 units: `U081`–`U085`, `U090`–`U092`)**.

---

## 2. Detailed Per-Unit Findings and Proposed Replacement Wording (All 16 Non-FAITHFUL Units)

`[MODEL_ASSUMPTION]` (editorial proposal scope) Every replacement text below is a **proposal only** for a later correction-only task; `TECHNICAL_REPORT.md` and `CLAIMS_REGISTER.md` were not edited in this task.

### 2.1 Summary Index of Non-FAITHFUL Units

`[DERIVATION]` (indexed programmatically from `units.csv`, `primary_trace.csv`, and live register/primary-source lines verified by `check_locators.py`):

| Unit ID | Report Locator | Primary Verdict | Secondary Flags | Conflicting Register / Primary-Source Locator | OD Dependency |
|---|---|---|---|---|---|
| `U001` | `§3.1` L45 (bullet) | `STALE-OR-SUPERSEDED` | `LOCATOR-OR-QUOTE-DEFECT` | `CLAIMS_REGISTER.md:639` (`B4S-42`), `:1132` (`PN-R6-MA`) | NONE |
| `U009` | `§3.2` L60 (table_row) | `STALE-OR-SUPERSEDED` | `LOCATOR-OR-QUOTE-DEFECT` | `CLAIMS_REGISTER.md:639` (`B4S-42`), `:1132` (`PN-R6-MA`) | NONE |
| `U010` | `§3.2` L61 (table_row) | `STALE-OR-SUPERSEDED` | `LOCATOR-OR-QUOTE-DEFECT` | `CLAIMS_REGISTER.md:639` (`B4S-42`), `:1132` (`PN-R6-MA`) | NONE |
| `U023` | `§3.3` L79 (table_row) | `STALE-OR-SUPERSEDED` | `NONE` | `CLAIMS_REGISTER.md:989` (`r3 B4S-05`), `:83–85` (`D1 r13`), `:651` (`B4K-12`), `:690` (`B4K-39`), `:1144` (`r6 B4K-12`); `B4S_CONSISTENCY_AUDIT.md:143,:166,:193` | `OD-005`, `OD-010` |
| `U042` | `§3.8` L166 (bullet) | `STALE-OR-SUPERSEDED` | `NONE` | `CLAIMS_REGISTER.md:991` (`r3 B4S-23`), `:1020` (`r4 B4S-23`), `:640` (`B4K-01`), `:651` (`B4K-12`), `:674` (`B4K-23`), `:676` (`B4K-25`), `:690` (`B4K-39`); `B4S_CONSISTENCY_AUDIT.md:167,:205` | `OD-005`, `OD-010`, `OD-014` |
| `U043` | `§3.8` L167 (bullet) | `STALE-OR-SUPERSEDED` | `NONE` | `CLAIMS_REGISTER.md:621` (`B4S-24`), `:1021` (`r4 B4S-24`), `:676` (`B4K-25`), `:679` (`B4K-28`); `REPORT_STEP4.md:176–177` | `OD-010` |
| `U055` | `§3.11` L195 (table_row) | `STALE-OR-SUPERSEDED` | `LOCATOR-OR-QUOTE-DEFECT` | `CLAIMS_REGISTER.md:639` (`B4S-42`), `:1132` (`PN-R6-MA`), `:420` (register-wide N3 vs cited `:106`) | NONE |
| `U060` | `§3.11` L200 (table_row) | `LOCATOR-OR-QUOTE-DEFECT` | `NONE` | `CLAIMS_REGISTER.md:420` (register-wide N3 vs cited `:106`) | NONE |
| `U081` | `§4.2` L375 (table_row) | `STALE-OR-SUPERSEDED` | `NONE` | `CLAIMS_REGISTER.md:712` (`B6D-29`); `REPORT_STAGE2D.md:9` ($h=0.20$ omitted) | NONE |
| `U082` | `§4.2` L376 (table_row) | `STALE-OR-SUPERSEDED` | `LOCATOR-OR-QUOTE-DEFECT;MISSING-PREMISE` | `CLAIMS_REGISTER.md:542` (`B6-05`), `:556` (`B6-19`), `:712` (`B6D-29`); `B6c/REPORT.md:50,:56`; `REPORT_STAGE2B.md:266`; `REPORT_STAGE2D.md:9`; `B6/AUDIT.md:171,:174` | NONE |
| `U083` | `§4.2` L377 (table_row) | `STALE-OR-SUPERSEDED` | `MISSING-PREMISE` | `CLAIMS_REGISTER.md:702` (`B6D-19`), `:704–720` (`B6D-21..37`); `REPORT_STAGE2C.md:5`; `REPORT_STAGE2D.md:9` | `OD-006` |
| `U084` | `§4.2` L378 (table_row) | `MISSING-PREMISE` | `NONE` | `CLAIMS_REGISTER.md:565` (`B6C-05`), `:669` (`B6D-09`), `:710` (`B6D-27`); `B6c/REPORT.md:52,:208`; `REPORT_STAGE2B.md:268`; `REPORT_STAGE2C.md:18` | `OD-007` |
| `U085` | `§4.2` L379 (table_row) | `MISSING-PREMISE` | `NONE` | `CLAIMS_REGISTER.md:574` (`B6C-14`), `:442` (`B1-01`), `:461` (`B2-01`); `B6c/REPORT.md:53`; `REPORT_STAGE2B.md:269` | NONE |
| `U090` | `§4.8` L461 (table_row) | `STALE-OR-SUPERSEDED` | `LOCATOR-OR-QUOTE-DEFECT` | `B6c/REPORT.md:45–56`; `REPORT_STAGE2C.md:5`; `REPORT_STAGE2D.md:9` (omitted from `U4-2` sources) | NONE |
| `U091` | `§4.8` L462 (table_row) | `STALE-OR-SUPERSEDED` | `LOCATOR-OR-QUOTE-DEFECT` | `B6/AUDIT.md:273–274`; `B6c/REPORT.md:56`; `REPORT_STAGE2C.md:5`; `REPORT_STAGE2D.md:9` (omitted from `U4-3` sources) | NONE |
| `U092` | `§4.8` L463 (table_row) | `STALE-OR-SUPERSEDED` | `LOCATOR-OR-QUOTE-DEFECT` | `CLAIMS_REGISTER.md:705` (`B6D-22`), `:706` (`B6D-23`); `data/lab/b6d/stage2b/summary.txt:17,:19` (vs cited `:17–19` which includes L18 `R0=30`) | NONE |

---

### 2.2 Detailed Per-Unit Rationales and Proposed Replacements

#### 1. `U001` — `§3.1`, `TECHNICAL_REPORT.md:45` (`bullet`) — `STALE-OR-SUPERSEDED` (secondary: `LOCATOR-OR-QUOTE-DEFECT`)
- **Conflicting authority:** `[DERIVATION]` `CLAIMS_REGISTER.md:639` (`B4S-42`, `MODEL_ASSUMPTION`, `UNREVIEWED`) and `CLAIMS_REGISTER.md:1132` (`PN-R6-MA`: "B4S-42 registers technical-report row `U-1`").
- **Rationale:** `[DERIVATION]` The model equations and N3 scope distinction match `B4s/REPORT.md:77–79` and `B1/REPORT.md:63–64`, but the citation `[unreg: U-1]` is stale since D1 r6 (2026-12-13) registered `U-1` as `B4S-42`.
- **Proposed replacement (proposal only):** `[CONDITIONAL_CONSTRUCTION]`
  > `- **[MODEL_ASSUMPTION]** The model is the dimensionless two-field M-FLS system $\sigma_{tt}-\Delta\sigma+2\lvert\psi\rvert^2\sigma=0$, $\psi_{tt}-\Delta\psi+\sigma^2\psi=0$ on flat $\mathbb R^{1,3}$, with a real massless $\sigma$, $\sigma(\infty)=1$, and a complex $\psi$ with global $U(1)$; it is one candidate model class, not the foundational Dynamic-Space Hypothesis. [reg: B4S-42; MODEL_ASSUMPTION; UNREVIEWED]`

#### 2. `U009` — `§3.2`, `TECHNICAL_REPORT.md:60` (`table_row`, `Physical ontology`) — `STALE-OR-SUPERSEDED` (secondary: `LOCATOR-OR-QUOTE-DEFECT`)
- **Conflicting authority:** `[DERIVATION]` `CLAIMS_REGISTER.md:639` (`B4S-42`) and `CLAIMS_REGISTER.md:1132` (`PN-R6-MA`).
- **Rationale:** `[DERIVATION]` Substantive ontology text is faithful to `B4s/REPORT.md:77–79,:284` and `B1/REPORT.md:63`, but `[unreg: U-1]` is stale after D1 r6 registered `U-1` as `B4S-42`.
- **Proposed replacement (proposal only):** `[CONDITIONAL_CONSTRUCTION]`
  > `| Physical ontology | **[MODEL_ASSUMPTION]** Two coupled continuous fields, real massless $\sigma$ with $\sigma(\infty)=1$ and complex $\psi$ with global $U(1)$; reading them as dynamical space is a candidate interpretation, not a result. | `IMPOSED` | [reg: B4S-42; MODEL_ASSUMPTION; UNREVIEWED] |`

#### 3. `U010` — `§3.2`, `TECHNICAL_REPORT.md:61` (`table_row`, `Mathematical model`) — `STALE-OR-SUPERSEDED` (secondary: `LOCATOR-OR-QUOTE-DEFECT`)
- **Conflicting authority:** `[DERIVATION]` `CLAIMS_REGISTER.md:639` (`B4S-42`) and `CLAIMS_REGISTER.md:1132` (`PN-R6-MA`).
- **Rationale:** `[DERIVATION]` Mathematical model wording and roles faithfully reflect `B1-14`, `B4s/REPORT.md:285`, and `U-2`, but `[unreg: U-1]` is stale after D1 r6 registered `U-1` as `B4S-42`.
- **Proposed replacement (proposal only):** `[CONDITIONAL_CONSTRUCTION]`
  > `| Mathematical model | **[MODEL_ASSUMPTION]** Coupled wave equations with interaction $\sigma^2\lvert\psi\rvert^2$ on flat spacetime; stationary spherically symmetric nodeless ansatz (B1, B2); linearization about that background decomposed into $Y_{lm}$, $l=0,1,2$ only (B4s). | `IMPOSED` (model, ansatz) + `DERIVED` (linear radial systems, given the model) | [reg: B1-14; MODEL_ASSUMPTION; UNREVIEWED] [reg: B4S-42; MODEL_ASSUMPTION; UNREVIEWED] [unreg: U-2] |`

#### 4. `U023` — `§3.3`, `TECHNICAL_REPORT.md:79` (`table_row`, `X3 (spectral, l=0)`) — `STALE-OR-SUPERSEDED`
- **Conflicting authority:** `[DERIVATION]` `CLAIMS_REGISTER.md:989` (D1 r3 note on `B4S-05`), `CLAIMS_REGISTER.md:83–85` (D1 r13 revision note noting `§3.3` X3 as a deferred follow-up), `CLAIMS_REGISTER.md:651` (`B4K-12`, `REVIEWED-CROSS-PROVIDER`), `CLAIMS_REGISTER.md:690` (`B4K-39`, `REVIEWED-SAME-PROVIDER`), `CLAIMS_REGISTER.md:1144` (`r6 note B4K-12`), and `research/track-b/B4k-krein-index/B4S_CONSISTENCY_AUDIT.md:143,:166,:193` (explicitly grading this exact row `NEEDS-QUALIFICATION`).
- **Open owner-decision dependencies (not resolved):** `[OPEN_QUESTION]` `OD-005` (step-1 vs prospective `minK` tolerance reading for the 15 `INDEX-ZERO-PROVEN` settings of `B4K-12`: 4/15 vs 15/15); `OD-010` (review status of B4k step-4/5 verifications).
- **Rationale:** `[DERIVATION]` The row retains the superseded B4s clause `"so the l=0 result rests on the non-symmetric eigensolver"` and presents the archived `dsyev` $K_0$ count without noting that it is archived output on unstored matrices (exact for the 13 B4k re-exports, and at `(0.474,0.1,60)` `dsyev` returns the wrong near-kernel sign on the re-export; `CLAIMS_REGISTER.md:989`, `TECHNICAL_REPORT.md:131`). For the exact-kernel, symmetry-restored target pairs, B4k certifies 15 of 16 settings `INDEX-ZERO-PROVEN` and 1 (`(0.474,0.2,40)`) `UNCERTIFIED` (`B4K-12`, finite matrices only, no continuum transfer `B4K-39`). The B4s binding `INCONCLUSIVE` verdicts remain unchanged.
- **Proposed replacement (proposal only, updated in r1 per F5):** `[CONDITIONAL_CONSTRUCTION]`
  > `| X3 (spectral, $l=0$) | **[NUMERICAL_OBSERVATION]** B4s binding pre-registered verdict INCONCLUSIVE at all four sampled $\omega$; the archived `dsyev` $K_0$ count (one eigenvalue below $-10^{-8}$ on unstored matrices) is exact for the 13 B4k re-exports, and at `(0.474,0.1,60)` `dsyev` returns the wrong near-kernel sign on the re-export (r3 audit caveat). The B4s clause that $l=0$ rests on the non-symmetric eigensolver is superseded for the exact-kernel, symmetry-restored target pairs by B4k: 15 of 16 settings INDEX-ZERO-PROVEN and 1 (`(0.474,0.2,40)`) UNCERTIFIED (`OD-005` open: 4/15 under the step-1 `minK` rule, 15/15 under the prospective rule; finite matrices only, no continuum transfer; see §3.15). | linear spectral criterion, finite matrices | [reg: B4S-01; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] [reg: B4S-05; NUMERICAL_OBSERVATION; UNREVIEWED] [reg: B4K-12; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] [reg: B4K-39; DERIVATION; REVIEWED-SAME-PROVIDER] |`

#### 5. `U042` — `§3.8`, `TECHNICAL_REPORT.md:166` (`bullet`, `B4S-23`) — `STALE-OR-SUPERSEDED`
- **Conflicting authority:** `[DERIVATION]` `CLAIMS_REGISTER.md:991` (D1 r3 note on `B4S-23`), `CLAIMS_REGISTER.md:1020` (D1 r4 note on `B4S-23`), `CLAIMS_REGISTER.md:640` (`B4K-01`), `CLAIMS_REGISTER.md:651` (`B4K-12`), `CLAIMS_REGISTER.md:674` (`B4K-23`), `CLAIMS_REGISTER.md:676` (`B4K-25`), `CLAIMS_REGISTER.md:690` (`B4K-39`), `B4S_CONSISTENCY_AUDIT.md:167,:205` (grading this exact bullet `NEEDS-QUALIFICATION`), and `REPORT_STEP4.md:185–193`.
- **Open owner-decision dependencies (not resolved):** `[OPEN_QUESTION]` `OD-005` (`B4K-12` tolerance reading), `OD-010` (review status of `B4K-25` and its r7 verification), `OD-014` (parked `OQ5-1` Robin-bracketing thread).
- **Rationale:** `[DERIVATION]` States the raw r2/B4s open question without the governing dated r3 and r4 qualifications on `B4S-23`: the finite-matrix count is derived (Theorem T, `B4K-01`) and certified on 15/16 exact targets with 1 `UNCERTIFIED` (`B4K-12`, no continuum transfer `B4K-39`), while the continuum count is conditionally answered in $\mathbf X$ under assumed (A1)–(A3)/(A4) (`B4K-25`, `REVIEWED-SAME-PROVIDER`; BJK fails in $L^2$, `B4K-23`), remaining unproven unconditionally.
- **Proposed replacement (proposal only):** `[CONDITIONAL_CONSTRUCTION]`
  > `- **[OPEN_QUESTION]** Open unconditionally in the continuum: whether the continuum $l=0$ unstable-eigenvalue count equals $n(K_0)-1=0$ (D1 r3/r4 qualifications: the finite-matrix count is derived as Theorem T [reg: B4K-01; DERIVATION; REVIEWED-CROSS-PROVIDER] and certified on 15 of 16 exact-kernel targets with 1 UNCERTIFIED [reg: B4K-12; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] (`OD-005` open; no transfer to the continuum [reg: B4K-39; DERIVATION; REVIEWED-SAME-PROVIDER]); in the continuum energy space $\mathbf X$, the count holds conditionally under assumed (A1)–(A3) with zero count under (A4) [reg: B4K-25; CONDITIONAL_CONSTRUCTION; REVIEWED-SAME-PROVIDER], while BJK fails in $L^2$ [reg: B4K-23; DERIVATION; REVIEWED-SAME-PROVIDER]; see §§3.13–3.17). [reg: B4S-23; OPEN_QUESTION; UNREVIEWED]`

#### 6. `U043` — `§3.8`, `TECHNICAL_REPORT.md:167` (`bullet`, `B4S-24`) — `STALE-OR-SUPERSEDED`
- **Conflicting authority:** `[DERIVATION]` `CLAIMS_REGISTER.md:621` (`B4S-24` Reviews/PRs pointer `r4: see r4 notes (B4K-25)`), `CLAIMS_REGISTER.md:1021` (D1 r4 note on `B4S-24`), `CLAIMS_REGISTER.md:676` (`B4K-25`), `CLAIMS_REGISTER.md:679` (`B4K-28`), and `research/track-b/B4k-krein-index/REPORT_STEP4.md:176–177`.
- **Open owner-decision dependencies (not resolved):** `[OPEN_QUESTION]` `OD-010` (review status of `B4K-25` and its r7 verification).
- **Rationale:** `[DERIVATION]` Omits the dated D1 r4 qualification on `B4S-24`: in the energy space $\mathbf X$ under assumed (A2)–(A3), the generalized kernel is conditionally $\mathrm{span}\{(\Phi,0),(X_1,\Phi)\}$ (`B4K-25`, `REVIEWED-SAME-PROVIDER`), while remaining open unconditionally and in other function spaces (`B4K-28`, `OQ-6`).
- **Proposed replacement (proposal only):** `[CONDITIONAL_CONSTRUCTION]`
  > `- **[OPEN_QUESTION]** Open unconditionally and across function spaces: the continuum Jordan-chain structure and the zero-eigenvalue multiplicity of the $l=0$ phase mode for a massless partner field (D1 r4 qualification: in the energy space $\mathbf X$ under assumed (A2)–(A3), the generalized kernel is $\mathrm{span}\{(\Phi,0),(X_1,\Phi)\}$ [reg: B4K-25; CONDITIONAL_CONSTRUCTION; REVIEWED-SAME-PROVIDER], while in other spaces the kernel can differ [reg: B4K-28; OPEN_QUESTION; UNREVIEWED]; see §3.17). [reg: B4S-24; OPEN_QUESTION; REVIEWED-CROSS-PROVIDER]`

#### 7. `U055` — `§3.11`, `TECHNICAL_REPORT.md:195` (`table_row`, `U-1`) — `STALE-OR-SUPERSEDED` (secondary: `LOCATOR-OR-QUOTE-DEFECT`)
- **Conflicting authority:** `[DERIVATION]` `CLAIMS_REGISTER.md:639` (`B4S-42`), `CLAIMS_REGISTER.md:1132` (`PN-R6-MA`), and `CLAIMS_REGISTER.md:420` (actual location of register-wide N3 sentence vs cited `:106`).
- **Rationale:** `[DERIVATION]` Two defects: (1) keeps `U-1` in the unregistered table with `(no entry ID)` even though D1 r6 registered `U-1` as `B4S-42` (`MODEL_ASSUMPTION`; `UNREVIEWED`, still ineligible for the article until reviewed); (2) cites drifted `CLAIMS_REGISTER.md:106` (now inside the D1 r10 revision note), whereas the register-wide N3 paragraph sits at `CLAIMS_REGISTER.md:420`.
- **Proposed replacement (proposal only):** `[CONDITIONAL_CONSTRUCTION]`
  > `| U-1 (superseded by B4S-42) | **[MODEL_ASSUMPTION]** Registered in D1 r6 as `[reg: B4S-42; MODEL_ASSUMPTION; UNREVIEWED]` (`CLAIMS_REGISTER.md:639`); field equations $\sigma_{tt}-\Delta\sigma+2\lvert\psi\rvert^2\sigma=0$, $\psi_{tt}-\Delta\psi+\sigma^2\psi=0$; real massless $\sigma$, $\sigma(\infty)=1$; complex $\psi$ with global $U(1)$; flat 3+1 background; identification with dynamical space is a candidate interpretation. | `research/track-b/B4s-linear-spectral/REPORT.md:77–79`; `research/track-b/B1-e7-reproduction/REPORT.md:63–64`; register-wide N3 at `CLAIMS_REGISTER.md:420`; registered entry `B4S-42` at `CLAIMS_REGISTER.md:639` | registered as `B4S-42` (UNREVIEWED; still ineligible for the article until reviewed) |`

#### 8. `U060` — `§3.11`, `TECHNICAL_REPORT.md:200` (`table_row`, `U-6`) — `LOCATOR-OR-QUOTE-DEFECT`
- **Conflicting authority:** `[DERIVATION]` `CLAIMS_REGISTER.md:420` (`**N3 for the whole register.**`), whereas drifted `CLAIMS_REGISTER.md:106` now sits inside `## D1 r10 revision note`.
- **Rationale:** `[DERIVATION]` Drifted line-number locator (`CLAIMS_REGISTER.md:420` vs cited `:106`). The other two locators (`B2_MFLS_BRANCH_CRITERIA.md:61` and `B4s/REPORT.md:293`) are exact.
- **Proposed replacement (proposal only):** `[CONDITIONAL_CONSTRUCTION]`
  > `| U-6 | **[MODEL_ASSUMPTION]** The N3 scope sentence of §3.10. | register-wide N3 `CLAIMS_REGISTER.md:420`; `research/track-b/B2_MFLS_BRANCH_CRITERIA.md:61`; `research/track-b/B4s-linear-spectral/REPORT.md:293` | not yet eligible for the article |`

#### 9. `U081` — `§4.2`, `TECHNICAL_REPORT.md:375` (`table_row`, `Discretization`) — `STALE-OR-SUPERSEDED`
- **Conflicting authority:** `[DERIVATION]` `CLAIMS_REGISTER.md:712` (`B6D-29`) and `research/track-b/B6d-two-body-solver-control/REPORT_STAGE2D.md:9`.
- **Rationale:** `[DERIVATION]` Section 4 covers B6c and B6d stages 1, 2a, 2b, 2c, and 2d (heading `TECHNICAL_REPORT.md:340`), but `§4.2` `Discretization` lists only the stage-2b spacings $h\in\{0.32,0.25,0.16\}$, omitting $h=0.20$ used across the stage-2c/2d 3×3 ladder ($h\in\{0.25,0.20,0.16\}$).
- **Proposed replacement (proposal only):** `[CONDITIONAL_CONSTRUCTION]`
  > `| Discretization | **[MODEL_ASSUMPTION]** Axisymmetric finite differences, cell-centred in $\rho$ and nodal in $z$, $h\in\{0.32,0.25,0.20,0.16\}$ ($h=0.20$ added in B6d stages 2c–2d; $h=0.32$ in B6c and B6d stages 1–2b). | `COMPUTATIONAL` | [unreg: U4-2] |`

#### 10. `U082` — `§4.2`, `TECHNICAL_REPORT.md:376` (`table_row`, `Regulator / cutoff`) — `STALE-OR-SUPERSEDED` (secondary: `LOCATOR-OR-QUOTE-DEFECT;MISSING-PREMISE`)
- **Conflicting authority:** `[DERIVATION]` `CLAIMS_REGISTER.md:542` (`B6-05`), `CLAIMS_REGISTER.md:556` (`B6-19`), `CLAIMS_REGISTER.md:712` (`B6D-29`), `research/track-b/B6c-two-body-force-convergence/REPORT.md:50,:56`, `research/track-b/B6d-two-body-solver-control/REPORT_STAGE2B.md:266`, `REPORT_STAGE2D.md:9`, and `research/track-b/B6-derived-vs-assumed/AUDIT.md:171,:174`.
- **Rationale:** `[DERIVATION]` Two defects: (1) box list $L_\rho\in\{52,64,80\}$, $L_z\in\{60,80\}$ is stale relative to B6c (`G_r40`, $L_\rho=40$) and B6d stages 2c–2d (`(L_\rho,L_z)=s(64,80)` for $s\in\{1,1.25,1.5\}$, up to `(96,120)`); (2) cites `B6-19` (radial-integral exterior tails $\pm2\pi C^2/R$, `AUDIT.md:174` item I-4) rather than `B6-05` (two-monopole midplane stress tail added to $F_{\rm corr}$, `AUDIT.md:171` item I-1, `REPORT_STAGE2B.md:266`).
- **Proposed replacement (proposal only):** `[CONDITIONAL_CONSTRUCTION]`
  > `| Regulator / cutoff | **[MODEL_ASSUMPTION]** Finite boxes: B6c $L_\rho\in\{40,52,64,80\}$, $L_z\in\{60,80\}$; B6d stages 1–2b $L_\rho\in\{52,64,80\}$, $L_z\in\{60,80\}$; B6d stages 2c–2d scaled ladder $(L_\rho,L_z)=s(64,80)$ with $s\in\{1,1.25,1.5\}$ (up to $(96,120)$); analytic two-monopole exterior tail beyond the box in $F_{\rm corr}$. | `COMPUTATIONAL` | [reg: B6-05; NUMERICAL_OBSERVATION; REVIEWED-SAME-PROVIDER] [reg: B6D-29; NUMERICAL_OBSERVATION; UNREVIEWED] [unreg: U4-2] |`

#### 11. `U083` — `§4.2`, `TECHNICAL_REPORT.md:377` (`table_row`, `Boundary conditions`) — `STALE-OR-SUPERSEDED` (secondary: `MISSING-PREMISE`)
- **Conflicting authority:** `[DERIVATION]` `CLAIMS_REGISTER.md:702` (`B6D-19`, `MODEL_ASSUMPTION`, `UNREVIEWED`), `CLAIMS_REGISTER.md:704–720` (`B6D-21`–`B6D-37`), `REPORT_STAGE2C.md:5`, and `REPORT_STAGE2D.md:9`.
- **Open owner-decision dependency (not resolved):** `[OPEN_QUESTION]` `OD-006` (stage-2b manifest / `B6D-19` review status).
- **Rationale:** `[DERIVATION]` Lists only `"origin-centred (B6c, B6d stages 1 and 2a) or two-centre (B6d stage 2b)"`, omitting B6d stages 2c and 2d (where both conditions were run and compared) and omitting the registered premise `B6D-19`.
- **Proposed replacement (proposal only):** `[CONDITIONAL_CONSTRUCTION]`
  > `| Boundary conditions | **[MODEL_ASSUMPTION]** Exterior Robin condition for $\sigma$: origin-centred (B6c, B6d stages 1, 2a, 2c and 2d) or two-centre (B6d stages 2b, 2c and 2d); both are computational choices, and neither is designated the correct one. | `COMPUTATIONAL` (choice under test) | [reg: B6D-19; MODEL_ASSUMPTION; UNREVIEWED] [unreg: U4-2] |`

#### 12. `U084` — `§4.2`, `TECHNICAL_REPORT.md:378` (`table_row`, `Other numerical choices`) — `MISSING-PREMISE` (re-graded in r1 per F4)
- **Conflicting authority:** `[DERIVATION]` `CLAIMS_REGISTER.md:565` (`B6C-05`), `CLAIMS_REGISTER.md:669` (`B6D-09`), `CLAIMS_REGISTER.md:710` (`B6D-27`), `research/track-b/B6c-two-body-force-convergence/REPORT.md:52,:208`, `REPORT_STAGE2B.md:268`, and `REPORT_STAGE2C.md:18`.
- **Open owner-decision dependency (not resolved):** `[OPEN_QUESTION]` `OD-007` (`B6D-09` stays `UNREVIEWED` while `t1210-ec4131` review text is withheld).
- **Rationale:** `[DERIVATION]` Re-graded from `FAITHFUL` (R0) to `MISSING-PREMISE` (R1) for consistency with `U081`–`U083`: `§4.2` covers both B6c and B6d (`TECHNICAL_REPORT.md:369`), yet this row omits B6c's `max_iter=5000` cap, which was hit in all 140 B6c solves so none met the `"converged"` stopping rule (`B6C-05`), and omits the tested stopping tolerances (`1e-11`, plus stage-2c's `1e-13` tolerance proxy `B6D-27`, which is still not an algebraic-error bound).
- **Proposed replacement (proposal only):** `[CONDITIONAL_CONSTRUCTION]`
  > `| Other numerical choices | **[MODEL_ASSUMPTION]** Red-black SOR (double precision): in B6c, `max_iter=5000` was hit in all 140 solves so none met the `1e-11` stopping rule; in B6d (stages 1–2d), "converged" means only that the max-update fell below the stopping tolerance (`1e-11`, with a stage-2c `1e-13` tolerance proxy that is still not an algebraic-error bound), the algebraic error is not bounded, and discretization and box errors are not controlled. | `COMPUTATIONAL` | [reg: B6C-05; NUMERICAL_OBSERVATION; REVIEWED-SAME-PROVIDER] [reg: B6D-09; MODEL_ASSUMPTION; UNREVIEWED] [reg: B6D-27; NUMERICAL_OBSERVATION; UNREVIEWED] [unreg: U4-2] |`

#### 13. `U085` — `§4.2`, `TECHNICAL_REPORT.md:379` (`table_row`, `Excitation ladder X0–X5`) — `MISSING-PREMISE` (re-graded in r1 per F4)
- **Conflicting authority:** `[DERIVATION]` `CLAIMS_REGISTER.md:574` (`B6C-14`), `CLAIMS_REGISTER.md:442` (`B1-01`), `CLAIMS_REGISTER.md:461` (`B2-01`), `research/track-b/B6c-two-body-force-convergence/REPORT.md:53`, and `research/track-b/B6d-two-body-solver-control/REPORT_STAGE2B.md:269`.
- **Rationale:** `[DERIVATION]` Re-graded from `FAITHFUL` (R0) to `MISSING-PREMISE` (R1) for consistency with `U081`–`U083`: this row skips ladder level `X1` completely (jumping from `X0` to `X2` and `X3–X5`), whereas both source registers (`B6c/REPORT.md:53` and `REPORT_STAGE2B.md:269`) explicitly record `X1` (single-soliton S1 existence under the radial ansatz, while noting no static two-body solution exists).
- **Proposed replacement (proposal only):** `[CONDITIONAL_CONSTRUCTION]`
  > `| Excitation ladder X0–X5 | **[MODEL_ASSUMPTION]** X0 imposed spherical S1 profiles superposed in an axisymmetric reduction; X1 numerical existence of the single-soliton S1 profile under the radial ansatz (see §3.3; no static two-body solution exists); X2 not established because $\psi$ is not relaxed; X3–X5 not addressed by B6c or B6d. | mixed | [unreg: U4-2] |`

#### 14. `U090` — `§4.8`, `TECHNICAL_REPORT.md:461` (`table_row`, `U4-2`) — `STALE-OR-SUPERSEDED` (secondary: `LOCATOR-OR-QUOTE-DEFECT`)
- **Conflicting authority:** `[DERIVATION]` `research/track-b/B6c-two-body-force-convergence/REPORT.md:45–56`, `REPORT_STAGE2C.md:5`, and `REPORT_STAGE2D.md:9`.
- **Rationale:** `[DERIVATION]` Cites only `REPORT_STAGE2B.md:259–271` for the §4.2 model-assumptions register layers, omitting the B6c register and the stage-2c/2d scope and grid definitions covered by Section 4.
- **Proposed replacement (proposal only):** `[CONDITIONAL_CONSTRUCTION]`
  > `| U4-2 | **[MODEL_ASSUMPTION]** Model-assumptions register layers of §4.2 (covering B6c and B6d stages 1, 2a, 2b, 2c and 2d). | `research/track-b/B6c-two-body-force-convergence/REPORT.md:45–56`; `research/track-b/B6d-two-body-solver-control/REPORT_STAGE2B.md:259–271`; `research/track-b/B6d-two-body-solver-control/REPORT_STAGE2C.md:5`; `research/track-b/B6d-two-body-solver-control/REPORT_STAGE2D.md:9` | not yet eligible for the article |`

#### 15. `U091` — `§4.8`, `TECHNICAL_REPORT.md:462` (`table_row`, `U4-3`) — `STALE-OR-SUPERSEDED` (secondary: `LOCATOR-OR-QUOTE-DEFECT`)
- **Conflicting authority:** `[DERIVATION]` `B6/AUDIT.md:273–274`, `B6c/REPORT.md:56`, `REPORT_STAGE2C.md:5`, and `REPORT_STAGE2D.md:9`.
- **Rationale:** `[DERIVATION]` Cites only stage-2b `REPORT_STAGE2B.md:10,:272` for the Section 4 N3 scope sentence (`§4.7`), omitting B6, B6c, and stages 2c/2d.
- **Proposed replacement (proposal only):** `[CONDITIONAL_CONSTRUCTION]`
  > `| U4-3 | **[MODEL_ASSUMPTION]** The N3 scope sentence of §4.7. | `research/track-b/B6-derived-vs-assumed/AUDIT.md:273–274`; `research/track-b/B6c-two-body-force-convergence/REPORT.md:56`; `research/track-b/B6d-two-body-solver-control/REPORT_STAGE2B.md:10`, `:272`; `research/track-b/B6d-two-body-solver-control/REPORT_STAGE2C.md:5`; `research/track-b/B6d-two-body-solver-control/REPORT_STAGE2D.md:9` | not yet eligible for the article |`

#### 16. `U092` — `§4.8`, `TECHNICAL_REPORT.md:463` (`table_row`, `U4-11`) — `STALE-OR-SUPERSEDED` (secondary: `LOCATOR-OR-QUOTE-DEFECT`)
- **Conflicting authority:** `[DERIVATION]` `CLAIMS_REGISTER.md:705` (`B6D-22`, registers `G_r52 R0=24 X3-1=1.9312%`), `CLAIMS_REGISTER.md:706` (`B6D-23`, `REVIEWED-CROSS-PROVIDER`, registers `G_r52 R0=36 X1-1=-0.2402%`), and `data/lab/b6d/stage2b/summary.txt:17,:19` (vs cited `:17–19` which includes line 18 `R0=30`).
- **Rationale:** `[DERIVATION]` Two defects: (1) blanket listing of `"Two-centre values at G_r52 (R_0=24, 36)"` as unregistered is stale after D1 r5/r6 registered the `R0=24 X3` and `R0=36 X1` values in `B6D-22` and `B6D-23` (only `X1, X2` at `R0=24` and `X2, X3` at `R0=36` remain unregistered); (2) `summary.txt:17–19` includes line 18 (`R0=30`) rather than `:17, :19`.
- **Proposed replacement (proposal only):** `[CONDITIONAL_CONSTRUCTION]`
  > `| U4-11 | **[NUMERICAL_OBSERVATION]** Unregistered two-centre `G_r52` values (`X1, X2` at $R_0=24$ and `X2, X3` at $R_0=36$; note `G_r52` $R_0=24$ `X3` is registered in `B6D-22` and $R_0=36$ `X1` in `B6D-23`). | `data/lab/b6d/stage2b/summary.txt:17`, `:19`; `research/track-b/B6d-two-body-solver-control/REPORT_STAGE2B.md:202–203` | not yet eligible for the article (for the unregistered components) |`

---

## 3. Live `[reg: ...]` Tag Verification, Fail-Closed Locator Check, Controls, Determinism, and Input Integrity

### 3.1 Live `[reg: ...]` Tag Verification and Fail-Closed Locator Verification

`[NUMERICAL_OBSERVATION]` (command: `python3 -I sim/lab/d2_foundation_xverify-t1224-7274e3/check_coverage.py --units data/lab/d2_foundation_xverify-t1224-7274e3/units.csv --trace data/lab/d2_foundation_xverify-t1224-7274e3/primary_trace.csv --log-out data/lab/d2_foundation_xverify-t1224-7274e3/coverage.log`):
- `register_main_rows_parsed`: **297**
- `reg_tags_present`: **102**; `reg_tags_checked`: **102** (checked == present)
- `reg_tag_id_mismatches`: **0**; `reg_tag_kind_mismatches`: **0**; `reg_tag_status_mismatches`: **0**; `unhandled_reg_tag_mismatches`: **0**
- `validation_errors`: **0**; `coverage_status`: **PASS**
- **Fail-closed discriminating control on `check_coverage.py` (F3):** `[NUMERICAL_OBSERVATION]` Mutating `[reg: B4S-24; OPEN_QUESTION; REVIEWED-CROSS-PROVIDER]` to `UNREVIEWED` in a scratch copy of `TECHNICAL_REPORT.md` caused `check_coverage.py` to exit with code `1` (`COVERAGE_CHECK=FAIL units=98/98 tags=102/102 errors=1`, `unhandled_reg_tag_mismatches: 1`).
- **Fail-closed programmatic locator check (F1):** `[NUMERICAL_OBSERVATION]` (command: `python3 -I sim/lab/d2_foundation_xverify-t1224-7274e3/check_locators.py --trace data/lab/d2_foundation_xverify-t1224-7274e3/primary_trace.csv --units data/lab/d2_foundation_xverify-t1224-7274e3/units.csv --verification research/track-d/D2-foundation-xverify-t1224-7274e3/VERIFICATION.md --log-out data/lab/d2_foundation_xverify-t1224-7274e3/locators.log`): verifies every file path, line bound, non-blank line, and ID/section binding across `primary_trace.csv`, `units.csv`, and `VERIFICATION.md` (`locator_errors: 0`, `locator_status: PASS`). Discriminating negative control (shifting a dated-note line number by 1 in scratch) exits `1` (`LOCATOR_CHECK=FAIL`).
- **Cross-check on `§4.1` `B6-07` numerical script:** `[NUMERICAL_OBSERVATION]` (command: `python3 -I sim/lab/d1_register/b6_07_order_check.py data/lab/c1_virial/alpha_b_control.csv`): `rows at h=0.010: 7; data range of |direct - report|: 1.138e-04 to 6.015e-04; B6-07 order check: PASS`, directly confirming `U074` (`§4.1` L361).

### 3.2 Negative Controls: Round 0 (Historical, Template-Weak) and Round 1 (Supplementary Subtle Controls)

#### Round 0 Controls (Preserved Unmodified; Low Discriminating Power Disclosed per F2)

`[NUMERICAL_OBSERVATION]` (commands: `build_controls.py` with seed `20261224`, `unblind_controls.py`; preserved unmodified in `controls_key.csv`, `controls_key.sha256.txt`, `controls.log`):
- Pre-grading key SHA-256 (`controls_key.sha256.txt`): `66762bd024e666b6281b6b2eb3ddded397ce93d9e752b758fb40154472eca1da` (`MATCH`).
- Detection result: **14 / 14** detected non-FAITHFUL (`0` missed; `12 / 14` exact class).
- **Candid weakness disclosure (F2):** `[DERIVATION]` Inspection of `build_controls.py` confirms that R0's `premise_deletion` controls did **not** delete any premise (both flipped role words: `IMPOSED`→`DERIVED`, `imposed`→`derived dynamically`), both `scope_widening_n3` and `superseded_verdict` controls appended boilerplate sentences, `status_label_mutation` inserted a non-existent phrase (`Withdrawn (VERIFIED, not asserted)`), and one `number_mutation` produced an out-of-range frequency (`ω=1.42`). Because all 14 R0 controls could be recognized from their templates without reading the register, R0's `14/14 PASS` does **not** demonstrate discriminating power for subtle `MISSING-PREMISE` or `STALE-OR-SUPERSEDED` defects.

#### Round 1 Supplementary Subtle Controls (Non-Template, Blind Fresh-Subagent Graded per F2 & F6)

`[NUMERICAL_OBSERVATION]` (commands: `build_subtle_controls_r1.py` with seed `202612241`, blind grading of `controls_r1_deck.tsv` by a fresh read-only subagent forbidden from reading `TECHNICAL_REPORT.md` or `controls_r1_key.csv`, SHA-256 sealing of `controls_r1_blind_grades.tsv`, then `score_subtle_controls_r1.py`; full log in `data/lab/d2_foundation_xverify-t1224-7274e3/controls_r1.log`):
- Pre-grading key SHA-256 (`controls_r1_key.sha256.txt`): `d898fbb03ffe30abe1512788de5d671d163ed64d93f49725df057b2ce39c167c` (`MATCH`).
- Pre-unblinding blind-grades SHA-256 (`controls_r1_blind_grades.sha256.txt`): `b477a3c316ffbfd2dcdd4861e2fad0b0d210e3c338c1f0f324e56389498d0c89` (`MATCH`).
- Shuffled deck: **28** opaque items (`R1-001`–`R1-028`): **14** realistic non-template subtle mutations (2 per defect class, including genuine premise/clause deletions on `U008` `B2-10` and `U068` `B6-22`, realistic superseded-verdict reversions on `§3.6` L131 `B4S-05` and `U069` `B6-05`, valid-but-wrong live register Status/Kind labels, subtle digit transpositions `1.138e-4`→`1.183e-4` and `1.9015`→`1.9051`, subtle sign/inequality flips, and natural-prose N3/N4 overreaches) + **14** distinct unmodified `FAITHFUL` originals.
- Detection & specificity result (`controls_r1.log`):
  - **Sensitivity (subtle controls):** **14 / 14** graded non-FAITHFUL (`0` missed; `12 / 14` exact expected primary class; `R1-006` graded `STALE-OR-SUPERSEDED` with `secondary_flags=MISSING-PREMISE` and `R1-011` graded `UNSUPPORTED` with `secondary_flags=STALE-OR-SUPERSEDED`, both strictly following preregistered precedence).
  - **Specificity (unmodified originals):** **14 / 14** graded `FAITHFUL` (`0` false positives).
  - **Remaining limitation disclosed candidly:** `[MODEL_ASSUMPTION]` (procedural limitation) Although the subagent ran in an isolated conversation blind to the key, generator, and `TECHNICAL_REPORT.md`, it used the same model family within the same author invocation rather than an independent cross-provider session.

### 3.3 Determinism and Input Hash Integrity

`[NUMERICAL_OBSERVATION]` (command: `python3 -I sim/lab/d2_foundation_xverify-t1224-7274e3/run_compare.py --report publication/2026-12/TECHNICAL_REPORT.md --units data/lab/d2_foundation_xverify-t1224-7274e3/units.csv --scratch-dir data/lab/scratch/determinism --log-out data/lab/d2_foundation_xverify-t1224-7274e3/run_compare.log`):
- Two independent runs of `extract_units.py` and `tally_verdicts.py` are **BYTE_IDENTICAL** across all four output files (`extracted_units.tsv`, `non_matching_lines.tsv`, `subsection_summary.tsv`, `tally_check.log`), and match the committed `tally_check.log` byte-for-byte (`determinism_status: PASS`).
- Input SHA-256 digests recorded before seal (`2026-12-24T08:22:28Z`) and re-verified at the end of r1 (`data/lab/d2_foundation_xverify-t1224-7274e3/inputs_sha256.txt`) are **UNCHANGED** for `TECHNICAL_REPORT.md`, `CLAIMS_REGISTER.md`, and `REFERENCES.md`.

### 3.4 Repository Verification Check

`[NUMERICAL_OBSERVATION]` Executed in a clean scratch rsync copy (`data/lab/scratch/repo_copy`, excluding `data/lab/scratch` and `.lab`) so no build products touched the workspace (`g++`: Apple clang version 21.0.0; `python3`: Python 3.14.8):
- `make verify`: exit 0 — `SUMMARY: 30 passed, 0 failed`.

---

## 4. Candid Disclosure of Seal Timing, Deviations, Informational Notes, and Limitations

1. **Preregistration seal and input integrity:**
   - **Verifiable artifact check:** `[NUMERICAL_OBSERVATION]` `shasum -a 256 -c research/track-d/D2-foundation-xverify-t1224-7274e3/PREREG.sha256.txt` returns `OK` (`e181a25d…2184`), and all three input SHA-256 digests in `inputs_sha256.txt` are `UNCHANGED` across r0 and r1.
   - **Procedural attestation (self-attested):** `[MODEL_ASSUMPTION]` (procedural premise/limitation, not a physical model assumption) In r0, `PREREG.md` and `PREREG.sha256.txt` were written and sealed at `2026-12-24T08:24:01Z` prior to reading any in-scope body line, register line, or primary source (every pre-seal read is listed in `PREREG.md` §2.2). Seal timing within a single agent session is self-attested rather than externally notarized.
2. **Zero deviations from the sealed mechanical rule:** `[NUMERICAL_OBSERVATION]` All 11 subsections yielded $\ge 1$ extracted unit under the sealed `- ` bullet + table-data-row rule (98 units total). Exactly **2** non-empty lines inside the 11 subsections did not match the rule (`coverage.log`), both zero-tag editorial table captions:
   - `§3.2` L56: `*Editorial:* Model assumptions register — M-FLS radial soliton family as used by B1 (sim/e7_radial.cpp, sim/lab/b1/), B2 (sim/lab/b2_mfls_branch.cpp) and B4s (sim/lab/b4s/b4s_spectral.cpp).`
   - `§4.2` L369: `*Editorial:* Model assumptions register — M-FLS two-body scalar-force configuration as used by B6c (sim/lab/b6c/) and B6d (sim/lab/b6d/, sim/lab/b6d/stage2b/).`
   - **Informational editorial observation (not counted as a mechanical unit):** `[DERIVATION]` Like `U081`–`U083` in `§4.2`, the non-matching editorial caption at `§4.2` L369 omits `sim/lab/b6d/stage2c/` and `sim/lab/b6d/stage2d/`; a future correction-only task updating `§4.2` may also update L369.
3. **Blinding and blind-grade provenance (F2 & F6):** `[MODEL_ASSUMPTION]` (procedural limitation, not a physical model assumption)
   - In R0, `build_controls.py` produced template mutations with low discriminating power (including `premise_deletion` variants that flipped role words rather than deleting a premise), and R0's pre-unblinding `data/lab/scratch/blind_grades.tsv` and `emit_blind_grades.py` were written to scratch and **not preserved** in the committed patch.
   - In R1, the supplementary 28-item subtle-control suite (`controls_r1_*`) preserves both `controls_r1_key.sha256.txt` and `controls_r1_blind_grades.sha256.txt` durably under `data/lab/d2_foundation_xverify-t1224-7274e3/`, and was graded blindly by a fresh read-only subagent forbidden from reading `TECHNICAL_REPORT.md` or the key; its remaining limitation is that the subagent ran on the same model family within the author's r1 invocation rather than an independent cross-provider session.
4. **Open owner decisions untouched:** `[OPEN_QUESTION]` Open decisions `OD-005` through `OD-015` remain open and unresolved (`docs/research/OWNER_DECISIONS.md`). Where units depend on them (`OD-005`, `OD-006`, `OD-007`, `OD-010`, `OD-014`), the dependency is recorded in `units.csv` and `primary_trace.csv` without adopting any option.
5. **External literature verification:** `[MODEL_ASSUMPTION]` (procedural scope disclosure, not a physical model assumption) No external literature PDF/TeX sources were retrieved in this session; `LPS2018` and `Deser1970` were checked only against their committed `Content checked` rows in `publication/2026-12/REFERENCES.md` (lines 11 and 14), and no external reference is marked `verified: true` in this session's structured output.

---

## 5. N3 Scope Sentence and Model-Assumptions Register (Neutrality Standard §3)

### 5.1 N3 Scope Sentence

`[MODEL_ASSUMPTION]` (audit scope specification, N3) **Scope sentence (N3):** "This audit holds only for the 98 mechanically extracted statement units (and 2 logged editorial caption lines) in subsections `§§3.1–3.3, 3.7, 3.8, 3.10, 3.11`, `§§4.1, 4.2, 4.8`, and `§7.7` of `publication/2026-12/TECHNICAL_REPORT.md` (SHA-256 `679336d0…2e1a`) checked against `publication/2026-12/CLAIMS_REGISTER.md` (SHA-256 `7ad4e899…dc6b`), `publication/2026-12/REFERENCES.md` (SHA-256 `09ad8f24…deb8`), and the committed repository primary sources in this snapshot; it is strictly a text, tag, and provenance audit, bears on no physics, on no model's physical validity, and not on the foundational Dynamic-Space Hypothesis, changes no register status, and resolves no open owner decision."

### 5.2 Model-Assumptions Register — Foundation-Units Faithfulness Audit (`research/track-d/D2-foundation-xverify-t1224-7274e3/`, `sim/lab/d2_foundation_xverify-t1224-7274e3/`)

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | `NOT APPLICABLE` — text, register-tag, and provenance audit only; introduces no physical model or axiom | `NOT APPLICABLE` | `PREREG.md` §1 |
| Mathematical model | Deterministic heading-delimited extraction rule, closed 8-label verdict taxonomy with fixed precedence, fail-closed `[reg: ...]` and locator verifiers, R0 template controls + R1 subtle-control protocol | `IMPOSED` (audit protocol) | `PREREG.md` §§3–7; `check_locators.py`; `build_subtle_controls_r1.py` |
| Discretization | Discrete line-level unitization (`- ` bullets and Markdown table data rows) | `COMPUTATIONAL` (unitization rule) | `extract_units.py` |
| Regulator / cutoff | Closed 11-subsection scope; R0 14-item template pool (`seed=20261224`) and R1 28-item subtle-control pool (`seed=202612241`) | `COMPUTATIONAL` | `PREREG.md` §§3, 7; `build_controls.py`; `build_subtle_controls_r1.py` |
| Boundary conditions | Subsections delimited strictly from exact `### ` heading line to next `^#{1,3} ` or `<!-- D2-SECTION-.*-END -->` marker | `COMPUTATIONAL` | `extract_units.py` |
| Other numerical choices | Python 3.14.8 stdlib-only isolated mode (`python3 -I`), deterministic UTF-8 LF outputs, SHA-256 seals (`PREREG.sha256.txt`, `controls_key.sha256.txt`, `controls_r1_key.sha256.txt`, `controls_r1_blind_grades.sha256.txt`, `inputs_sha256.txt`), two-run byte comparison | `COMPUTATIONAL` | `sim/lab/d2_foundation_xverify-t1224-7274e3/README.md` |
| Excitation ladder X0–X5 | `NOT APPLICABLE` (audits text statements about M-FLS X0–X5 ladder levels; introduces no physical excitation) | `NOT APPLICABLE` | `PREREG.md` §1 |
| Geometric facets | dimensionality: `NOT APPLICABLE` · topology: `NOT APPLICABLE` · adjacency: `NOT APPLICABLE` · background: `NOT APPLICABLE` · effective metric: `NOT APPLICABLE` | `NOT APPLICABLE` | `PREREG.md` §1 |
| Result type | Text, register-tag, and provenance verification audit (proposals only; no edits to drafts or register) | — | `PREREG.md` §1 |
| Scope sentence (N3) | "This audit holds only for the 98 mechanically extracted statement units in `§§3.1–3.3, 3.7, 3.8, 3.10, 3.11`, `§§4.1, 4.2, 4.8`, and `§7.7` of `publication/2026-12/TECHNICAL_REPORT.md` checked against live `CLAIMS_REGISTER.md`, `REFERENCES.md`, and committed primary sources in this snapshot; it bears on no physics, on no model's physical validity, and not on the foundational Dynamic-Space Hypothesis." | — | §5.1 above |
