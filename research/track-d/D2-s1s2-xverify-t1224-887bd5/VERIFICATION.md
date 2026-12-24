# Blind Cross-Provider Faithfulness and N3-Overreach Verification Report — Technical Report Sections 1 and 2 Drafts (`t1224-887bd5`)

**Task ID:** `t1224-887bd5` (Track D)
**Auditor:** Antigravity (research-author role; independent of the Claude-authored drafts `t1222-d40302` and `t1222-d60bf4`)
**Date:** 2026-12-24
**Targets (read-only; unmodified):**
- `research/track-d/D2-section1-t1222-d40302/SECTION1_DRAFT.md` (SHA-256 `c7d6c63fd359dc3126c05e327ec3ebc0cd0c8b53731d1f7201d8e3f5332ea020`)
- `research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md` (SHA-256 `86474fdc510286c7f1a132f15a2df3c9e8eb551173ce89a04c95b5e64264577e`)

**Seals:**
- Pre-registration: `research/track-d/D2-s1s2-xverify-t1224-887bd5/PREREG.md` — SHA-256 `250b5aa4ad3b0efae12f3bced0e3e65d937c591dc1bd452b69e6aa734dd64c38` (`PREREG.sha256.txt`), sealed prior to any primary-source adjudication or verdict recording.
- Per-unit verdicts: `data/lab/d2_s1s2_xverify_t1224-887bd5/units.csv` — SHA-256 `105fa51e127c0be01a578faa42169557fe18fbf3a836320273c605eab5352c85`, sealed prior to reading either author `REPORT.md`. No review record of `t1222-d40302` or `t1222-d60bf4` was read at any point.

---

## 1. Executive Summary and Verdict Totals

- **[MODEL_ASSUMPTION]** Procedural scope and authorities: this audit assesses textual faithfulness, quotation/locator accuracy, live register tag accuracy (`publication/2026-12/CLAIMS_REGISTER.md` read together with superseding revision and per-entry notes), neutrality-standard §2.1 property role accuracy (`docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md`), and N1–N7 / N3 overreach compliance of the two standalone drafts as they stand on the 2026-12-24 workspace snapshot. It introduces no physical model, edits no draft, register, report, or checker, and makes no physics or novelty claim. `[scope: procedural basis of task t1224-887bd5]`

- **[NUMERICAL_OBSERVATION]** (commands: `python3 -I sim/lab/d2_s1s2_xverify_t1224-887bd5/segment_units.py`, `python3 -I sim/lab/d2_s1s2_xverify_t1224-887bd5/run_checks.py`, `python3 -I sim/lab/d2_s1s2_xverify_t1224-887bd5/tally_verdicts.py`; output `data/lab/d2_s1s2_xverify_t1224-887bd5/tally_check.log`) Under the sealed segmentation rule (`PREREG.md` §2), the two drafts contain **114** statement units (**60** in Section 1: 46 bullets + 14 §1.7 unregistered rows; **54** in Section 2: 13 bullets + 27 §2.2–§2.6 register rows + 14 §2.8 unregistered rows). Coverage in `units.csv` is **114/114 (100.00%)** with `VALIDATION_ERRORS=0` and `TALLY_STATUS=PASS`. Counts checked equal counts present across every tracked artifact class: **45/45** `⟦...⟧[loc: ...]` verbatim quotations, **45/45** `[reg: ...]` register tags (checked against all **297** live `CLAIMS_REGISTER.md` entries), **68/68** `[unreg: ...]` tags, and **27/27** §2.2–§2.6 register `Role(s)` rows. `[scope: the two draft files on the 2026-12-24 snapshot at their recorded SHA-256 digests]`

| Verdict (priority order) | Section 1 (`n=60`) | Section 2 (`n=54`) | Combined (`n=114`) |
|---|---:|---:|---:|
| `OVERREACH-N3` | 0 | 0 | **0** |
| `ROLE-MISCLASSIFIED` | 0 | 1 | **1** |
| `TAG-MISMATCH` | 0 | 0 | **0** |
| `LOCATOR-OR-QUOTE-DEFECT` | 10 | 6 | **16** |
| `UNSUPPORTED` | 0 | 0 | **0** |
| `AMBIGUOUS` | 2 | 2 | **4** |
| `FAITHFUL` | 48 | 45 | **93** |
| **Total** | **60** | **54** | **114** |

- **[DERIVATION]** (premises: the sealed per-unit verdicts in `units.csv`, the independent tally `tally_check.log`, and the live snapshot diff against `data/lab/d2_report/section1-t1222-d40302/SHA256SUMS.txt` and `data/lab/d2_report/section2-t1222-d60bf4/audit_run.log`) Neither draft contains any `OVERREACH-N3` unit (0/114) or any `TAG-MISMATCH` (0/45 `[reg: ...]` tags) or any `UNSUPPORTED` factual/numerical claim (0/114). All 16 `LOCATOR-OR-QUOTE-DEFECT` findings (10 in Section 1, 6 in Section 2) arise from **line-number drift after 2026-12-22**: the 2026-12-23 D2 r27 header line added at `TECHNICAL_REPORT.md:19` shifted all subsequent `TECHNICAL_REPORT.md` lines by **+1**, and the 2026-12-23 D1 r19/r20 revision notes added at `CLAIMS_REGISTER.md:36–70` shifted all subsequent `CLAIMS_REGISTER.md` main-table rows by **+35**; every quoted string remains verbatim at its shifted line. Independent of line drift, the audit identifies **one** substantive `ROLE-MISCLASSIFIED` defect (`S2-L62`, CL5 omitting `COMPUTATIONAL` for finite windows and fixed point counts contrary to TR §6.1 and N2) and **four** `AMBIGUOUS` units (`S1-L52`, `S1-L63`, `S2-L09`, `S2-L54`). `[scope: text and provenance findings for the two drafts on the 2026-12-24 snapshot; says nothing about the physics of any model or about the foundational hypothesis]`

---

## 2. Detailed Non-`FAITHFUL` Findings (Proposed Wording Only; No Edits Made)

- **[NUMERICAL_OBSERVATION]** (source: `data/lab/d2_s1s2_xverify_t1224-887bd5/units.csv`, `tally_check.log`) There are **21** non-`FAITHFUL` units across the two drafts (**12** in Section 1 and **9** in Section 2). Every finding below cites the exact draft locator, the exact conflicting primary-source or register locator, the failed check code(s), and proposed replacement wording only. `[scope: all 21 non-FAITHFUL rows of units.csv]`

### 2.1 Section 1 (`research/track-d/D2-section1-t1222-d40302/SECTION1_DRAFT.md`, 12 non-`FAITHFUL` units)

#### Locator-drift defects (10 units: `LOCATOR-OR-QUOTE-DEFECT`, check `C1-QUOTE-LOC`)

All 10 findings below reflect the **+1** line shift in `publication/2026-12/TECHNICAL_REPORT.md` introduced by the D2 r27 header line (`TECHNICAL_REPORT.md:19`, 2026-12-23). In every case the quoted text is verbatim at the shifted line, and all `[reg: ...]` tags on these lines match the live register.

| Unit ID | Draft locator | Verdict & failed check | Conflicting source locator | Proposed wording (locator update only) |
|---|---|---|---|---|
| `S1-L42` | `SECTION1_DRAFT.md:42` | `LOCATOR-OR-QUOTE-DEFECT` (`C1-QUOTE-LOC`) | `publication/2026-12/TECHNICAL_REPORT.md:44` (blank line; quote is verbatim at `:45`) | Update `[loc: publication/2026-12/TECHNICAL_REPORT.md:44]` → `:45`. |
| `S1-L43` | `SECTION1_DRAFT.md:43` | `LOCATOR-OR-QUOTE-DEFECT` (`C1-QUOTE-LOC`) | `publication/2026-12/TECHNICAL_REPORT.md:74` (table separator `\|---\|`; quote is verbatim at `:75`) | Update `[loc: publication/2026-12/TECHNICAL_REPORT.md:74]` → `:75`. |
| `S1-L44` | `SECTION1_DRAFT.md:44` | `LOCATOR-OR-QUOTE-DEFECT` (`C1-QUOTE-LOC`) | `publication/2026-12/TECHNICAL_REPORT.md:75` (X0 row; quote is verbatim at `:76`) | Update `[loc: publication/2026-12/TECHNICAL_REPORT.md:75]` → `:76`. |
| `S1-L45` | `SECTION1_DRAFT.md:45` | `LOCATOR-OR-QUOTE-DEFECT` (`C1-QUOTE-LOC`) | `publication/2026-12/TECHNICAL_REPORT.md:76` (X1 row; quote is verbatim at `:77`) | Update `[loc: publication/2026-12/TECHNICAL_REPORT.md:76]` → `:77`. |
| `S1-L46` | `SECTION1_DRAFT.md:46` | `LOCATOR-OR-QUOTE-DEFECT` (`C1-QUOTE-LOC`) | `publication/2026-12/TECHNICAL_REPORT.md:77–79` (X2, X3 criteria, X3 spectral; the three quotes are verbatim at `:78`, `:79`, `:80`) | Update `[loc: publication/2026-12/TECHNICAL_REPORT.md:77]`, `:78`, `:79` → `:78`, `:79`, `:80`. |
| `S1-L47` | `SECTION1_DRAFT.md:47` | `LOCATOR-OR-QUOTE-DEFECT` (`C1-QUOTE-LOC`) | `publication/2026-12/TECHNICAL_REPORT.md:80` (X3 direct dynamical row; quote is verbatim at `:81`) | Update `[loc: publication/2026-12/TECHNICAL_REPORT.md:80]` → `:81`. |
| `S1-L48` | `SECTION1_DRAFT.md:48` | `LOCATOR-OR-QUOTE-DEFECT` (`C1-QUOTE-LOC`) | `publication/2026-12/TECHNICAL_REPORT.md:81` (X4 row; quote is verbatim at `:82`) | Update `[loc: publication/2026-12/TECHNICAL_REPORT.md:81]` → `:82`. |
| `S1-L49` | `SECTION1_DRAFT.md:49` | `LOCATOR-OR-QUOTE-DEFECT` (`C1-QUOTE-LOC`) | `publication/2026-12/TECHNICAL_REPORT.md:83` (blank line; quote is verbatim at `:84`) | Update `[loc: publication/2026-12/TECHNICAL_REPORT.md:83]` → `:84`. |
| `S1-L82` | `SECTION1_DRAFT.md:82` (`U1-8`) | `LOCATOR-OR-QUOTE-DEFECT` (`C1-QUOTE-LOC`) | `publication/2026-12/TECHNICAL_REPORT.md:44` (blank; statement at `:45`) | Update Basis cell `TR line 44` → `TR line 45`. |
| `S1-L83` | `SECTION1_DRAFT.md:83` (`U1-9`) | `LOCATOR-OR-QUOTE-DEFECT` (`C1-QUOTE-LOC`) | `publication/2026-12/TECHNICAL_REPORT.md:74–83` (shifted +1; §3.3 data rows and result line at `:75–84`) | Update Basis cell `TR §3.3, lines 74–83` → `TR §3.3, lines 75–84`. |

#### Ambiguity findings (2 units: `AMBIGUOUS`, check `C7-SUBSTANCE`)

- **`S1-L52`** (`SECTION1_DRAFT.md:52`, verdict `AMBIGUOUS`, check `C7-SUBSTANCE`):
  - **Conflicting locators:** `docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md:177` (table row 2 of §5: *"Regular discrete microscopic structures & local Hamiltonians"*); `publication/2026-12/TECHNICAL_REPORT.md:27` (Outline item 5: *"Relativistic gravity and spin-2: the obstruction landscape (Weinberg, Weinberg–Witten), J1.1 results and their Stage 3 review (A1–A5)"*) and `:1138` (§11.8 deferring Track A / `J1R` to a future Section 5 task).
  - **Issue:** The unit says *"The report studies no model from the admissible families of the neutrality standard §5 beyond CL1–CL5: no discrete dynamical network with emergent geometry other than the historical E2 sprinklings, and no collective quantum structure without pre-existing spatial geometry."* While true of the currently drafted TR sections (§§3, 4, 6, 7, 8, 10, 11), the post-colon list quotes v1.0 §12.1's phrasing and omits neutrality standard §5's second row (*regular discrete microscopic structures & local Hamiltonians*, active benchmark J1 / historical C3), and does not distinguish the drafted sections from the undrafted Outline §5 (`TECHNICAL_REPORT.md:27`).
  - **Proposed wording:** *"The drafted sections of this report (§§3, 4, 6, 7, 8, 10 and 11; Section 5 on Track A / J1.1 is undrafted) study no model from the admissible families of the neutrality standard §5 beyond CL1–CL5: no regular discrete microscopic lattice/Hamiltonian model, no discrete dynamical network with emergent geometry other than the historical E2 sprinklings, and no collective quantum structure without pre-existing spatial geometry."*

- **`S1-L63`** (`SECTION1_DRAFT.md:63`, verdict `AMBIGUOUS`, check `C7-SUBSTANCE`):
  - **Conflicting locators:** `data/lab/d2_report/section1-t1222-d40302/SHA256SUMS.txt:4–5` (`TECHNICAL_REPORT.md` `5ce6df7b…`, `POPULAR_SCIENCE_ARTICLE.md` `e16d654b…`) vs. live 2026-12-24 snapshot (`TECHNICAL_REPORT.md` `679336d0…`, `POPULAR_SCIENCE_ARTICLE.md` `13eb381e…`).
  - **Issue:** The prose states *"found 9 sentences in the current technical report and article"*, creating a tension with the `[scope: ...]` tag (which pins the 2026-12-22 digests in `SHA256SUMS.txt`), because both files were edited on 2026-12-23 (D2 r26/r27/r28).
  - **Proposed wording:** Replace *"in the current technical report and article"* with *"in the 2026-12-22 technical report and article snapshots pinned in `SHA256SUMS.txt`"* (or re-run `audit_overreach.py` on the final pre-splice snapshot and update `SHA256SUMS.txt` in the splice task).

---

### 2.2 Section 2 (`research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md`, 9 non-`FAITHFUL` units)

#### Role-classification defect (1 unit: `ROLE-MISCLASSIFIED`, check `C4-ROLE`)

- **`S2-L62`** (`SECTION2_DRAFT.md:62`, §2.6 CL5 Supplied ingredients row, verdict `ROLE-MISCLASSIFIED`, check `C4-ROLE`):
  - **Conflicting locators:** `publication/2026-12/TECHNICAL_REPORT.md:601` (§6.1 Discretization row: *"fixed point counts, not Poisson counts, in all three tests"* → `` `IMPOSED` / `COMPUTATIONAL` ``) and `:603` (§6.1 Boundary conditions row: *"finite windows: square windows per frame (E2-1), unit diamonds (E2-2), a past diamond of side 24 (E2-3)"* → `` `COMPUTATIONAL` ``); `docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md:14` (N2: finite-box/window boundary and discretization choices are `COMPUTATIONAL`, distinguished from physical `IMPOSED` premises).
  - **Issue:** The Content cell explicitly bundles *"fixed point counts rather than Poisson counts, the finite windows"* with the flat Minkowski embedding, $\epsilon=0.08$, target dimensions, longest chain, and E2-1 statistic, but the `Role(s)` cell assigns only `` `IMPOSED` + `INHERITED` ``, omitting `` `COMPUTATIONAL` ``. This directly conflicts with TR §6.1's classification of those same `E2S-09` ingredients and conflates finite-window computational boundary choices with physical/mathematical premises under N2.
  - **Proposed wording:** Update the `Role(s)` cell of `S2-L62` from `` `IMPOSED` + `INHERITED` `` to `` `IMPOSED` + `INHERITED` + `COMPUTATIONAL` (finite windows, fixed counts) ``.

#### Locator-drift defects (6 units: `LOCATOR-OR-QUOTE-DEFECT`, check `C1-QUOTE-LOC`)

All 6 findings below reflect the **+1** shift in `publication/2026-12/TECHNICAL_REPORT.md` (D2 r27, 2026-12-23) and the **+35** shift in `publication/2026-12/CLAIMS_REGISTER.md` (D1 r19/r20, 2026-12-23). All neutrality-standard locators (`:100`, `:132`) remain exact, all quoted strings are verbatim at their shifted lines, and all `[reg: ...]` tags match the live register.

| Unit ID | Draft locator | Verdict & failed check | Conflicting source locators | Proposed wording (locator update only) |
|---|---|---|---|---|
| `S2-L69` | `SECTION2_DRAFT.md:69` (`P103`) | `LOCATOR-OR-QUOTE-DEFECT` (`C1-QUOTE-LOC`) | `TECHNICAL_REPORT.md:376` (actual `:377`); `CLAIMS_REGISTER.md:678` (actual `:713`, `B6D-30`) | Update `TECHNICAL_REPORT.md:376` → `:377` and `CLAIMS_REGISTER.md:678` → `:713`. |
| `S2-L70` | `SECTION2_DRAFT.md:70` (`P153`) | `LOCATOR-OR-QUOTE-DEFECT` (`C1-QUOTE-LOC`) | `TECHNICAL_REPORT.md:374` (actual `:375`); `CLAIMS_REGISTER.md:677` (actual `:712`, `B6D-29`) | Update `TECHNICAL_REPORT.md:374` → `:375` and `CLAIMS_REGISTER.md:677` → `:712`. |
| `S2-L71` | `SECTION2_DRAFT.md:71` (`P161`) | `LOCATOR-OR-QUOTE-DEFECT` (`C1-QUOTE-LOC`) | `TECHNICAL_REPORT.md:375` (actual `:376`); `CLAIMS_REGISTER.md:677` (actual `:712`, `B6D-29`) | Update `TECHNICAL_REPORT.md:375` → `:376` and `CLAIMS_REGISTER.md:677` → `:712`. |
| `S2-L73` | `SECTION2_DRAFT.md:73` (post-hoc) | `LOCATOR-OR-QUOTE-DEFECT` (`C1-QUOTE-LOC`) | `TECHNICAL_REPORT.md:368, :376` (actual `:369, :377`); `CLAIMS_REGISTER.md:670, :673, :675, :528` (actual `:705, :708, :710, :563` for `B6D-22`, `B6D-25`, `B6D-27`, `B6C-03`) | Update TR locators `:368, :376` → `:369, :377` and register locators `:670, :673, :675, :528` → `:705, :708, :710, :563`. |
| `S2-L74` | `SECTION2_DRAFT.md:74` (`P064`) | `LOCATOR-OR-QUOTE-DEFECT` (`C1-QUOTE-LOC`) | `TECHNICAL_REPORT.md:65` (Other numerical choices; quote at `:66`). (`MODEL_ASSUMPTIONS_AND_NEUTRALITY.md:100` is exact.) | Update `TECHNICAL_REPORT.md:65` → `:66`. |
| `S2-L75` | `SECTION2_DRAFT.md:75` (`P195/P196`) | `LOCATOR-OR-QUOTE-DEFECT` (`C1-QUOTE-LOC`) | `TECHNICAL_REPORT.md:600` (actual `:601`); `CLAIMS_REGISTER.md:702` (actual `:737`, `E2S-09`). (`MODEL_ASSUMPTIONS_AND_NEUTRALITY.md:132` is exact.) | Update `TECHNICAL_REPORT.md:600` → `:601` and `CLAIMS_REGISTER.md:702` → `:737`. |

#### Ambiguity findings (2 units: `AMBIGUOUS`, checks `C6-XREF`/`C7-SUBSTANCE`)

- **`S2-L09`** (`SECTION2_DRAFT.md:9`, §2.1 class list, verdict `AMBIGUOUS`, checks `C6-XREF;C7-SUBSTANCE`):
  - **Conflicting locators:** `research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md:55` (§2.5 CL4 Grids row includes `§4.17 (C1a)`); `publication/2026-12/TECHNICAL_REPORT.md:59` (B1/B2 use RK4 and Dormand–Prince 5(4) shooting rather than finite differences) and `:544–547` (C1a uses finite-difference radial grids $h\in\{0.08, 0.04, 0.02, 0.01\}$ on finite radius $R$).
  - **Issue:** Defines CL4 as *"the finite-difference and finite-box computational models of B1, B2, B4s, B4k, B6c and B6d"*, omitting `C1a` even though §2.5 (`S2-L55`) places `§4.17 (C1a)` inside CL4, and grouping B1/B2 shooting solvers under "finite-difference". (Note: `SECTION1_DRAFT.md:41` quotes `S2-L09` verbatim; if `S2-L09` is revised in a later task, `S1-L41` should be updated in lockstep.)
  - **Proposed wording:** *"CL4 the finite-difference, shooting and finite-box computational models of B1, B2, B4s, B4k, B6c, B6d and C1a."*

- **`S2-L54`** (`SECTION2_DRAFT.md:54`, §2.5 CL4 B6c/B6d exterior row, verdict `AMBIGUOUS`, check `C7-SUBSTANCE`):
  - **Conflicting locators:** `publication/2026-12/CLAIMS_REGISTER.md:702` (`B6D-19`: *"Neither condition is presented as the correct one, and none is selected."*); `publication/2026-12/TECHNICAL_REPORT.md:377` (§4.2: *"neither is designated the correct one"*).
  - **Issue:** Compresses the source's methodological non-selection phrasing (*"neither is presented/designated as the correct one, and none is selected"*) to *"neither is the correct one"*.
  - **Proposed wording:** *"Origin-centred and two-centre Robin conditions are both computational exterior conditions; neither is designated as the correct one, and neither is selected."*

---

## 3. Committed Draft Checkers Re-Run (`checkers.log`)

- **[NUMERICAL_OBSERVATION]** (command: `python3 -I sim/lab/d2_s1s2_xverify_t1224-887bd5/run_committed_checkers.py`; full log `data/lab/d2_s1s2_xverify_t1224-887bd5/checkers.log`) All three committed checkers were re-run unmodified on the 2026-12-24 snapshot. Because `audit_section2.py` overwrites `pairwise_comparison.csv` and `SHA256SUMS.txt` inside `data/lab/d2_report/section2-t1222-d60bf4/` (outside this task's `scope_paths`), the runner backed up that directory into `data/lab/scratch/` beforehand and restored it byte-identically afterward (0 bytes changed outside `scope_paths`). `[scope: live 2026-12-24 snapshot, unmodified committed checkers]`

| Checker command | Exit code | Summary line / outcome | Root cause on 2026-12-24 snapshot |
|---|---:|---|---|
| `python3 -I sim/lab/d2_report/section1-t1222-d40302/check_section1.py` | 1 | `RESULT: FAIL (15)` | 3 pre-task hash mismatches (`[H]`: TR, article, register) + 2 `SHA256SUMS.txt` mismatches (`[S]`: TR, article) + 10 stale TR verbatim quotes (`[Q]`: `:44`, `:74–81`, `:83`). Independently matches our 8 Section 1 bullet `LOCATOR-OR-QUOTE-DEFECT` units. |
| `python3 -I sim/lab/d2_report/section2-t1222-d60bf4/check_section2.py` *(pre-audit, committed 2026-12-22 CSV)* | 1 | `RESULT: FAIL (431 failures; rules H,Q)` | 3 pre-task hash mismatches (`H`) + 428 stale line locators (`Q`) in committed `pairwise_comparison.csv`. |
| `python3 -I sim/lab/d2_report/section2-t1222-d60bf4/audit_section2.py` | 0 | `RESULT: PASS (audit complete)` | Reproduces `pairs=224 attribution_rows=13` (`primary 47/3/154`, `secondary 5/3/12`) and updates the 6 conflict locators to the live lines (`TR:66,375,376,377,601`; `REG:712,713,737`). |
| `python3 -I sim/lab/d2_report/section2-t1222-d60bf4/check_section2.py` *(post-audit, refreshed live CSV)* | 1 | `RESULT: FAIL (9 failures; rules C,H)` | 3 pre-task hash mismatches (`H`) + 6 conflict locator mismatches (`C`: `P064`, `P103`, `P153`, `P161`, `P195`, `P196`) against unmodified `SECTION2_DRAFT.md`. Independently matches our 6 Section 2 `LOCATOR-OR-QUOTE-DEFECT` units. |

---

## 4. Pre-Registered Negative Controls (`controls.log`)

- **[NUMERICAL_OBSERVATION]** (command: `python3 -I sim/lab/d2_s1s2_xverify_t1224-887bd5/run_controls.py`; log `data/lab/d2_s1s2_xverify_t1224-887bd5/controls.log`) All six pre-registered negative controls (`PREREG.md` §6) were executed on scratch copies inside `data/lab/scratch/` and **6/6 were detected** under their exact pre-registered check code and verdict class (`CONTROLS_SUMMARY: 6/6 DETECTED | EXIT=0`). The uncorrupted baseline flagged only the 14 automated locator-drift units (`S1-L42`–`S1-L49`, `S2-L69`–`S2-L71`, `S2-L73`–`S2-L75`) with 0 false positives on `C3-REG-TAG`, `C4-ROLE`, or `C5-N3-SCOPE`. `[scope: automated check harness run_checks.py on scratch copies of the two drafts]`

| Control | Mutation (scratch copy only) | Expected check / verdict | Outcome |
|---|---|---|---|
| `NC1` | Corrupted word in verbatim quotation (`S1:10`, `manifestacije` → `iluzije`) | `C1-QUOTE-LOC` / `LOCATOR-OR-QUOTE-DEFECT` | **DETECTED** |
| `NC2` | Wrong register Status (`S1:42`, `B4S-42` `UNREVIEWED` → `REVIEWED-CROSS-PROVIDER`) | `C3-REG-TAG` / `TAG-MISMATCH` | **DETECTED** |
| `NC3` | Swapped role label (`S2:23`, `C1A-34` `` `IMPOSED` `` → `` `DERIVED` ``) | `C4-ROLE` / `ROLE-MISCLASSIFIED` | **DETECTED** |
| `NC4` | Inserted N3 overreach generalizing CL1 failures to refute foundational hypothesis (`S1:64`) | `C5-N3-SCOPE` / `OVERREACH-N3` | **DETECTED** |
| `NC5` | Shifted locator line number (`S1:10`, `:76` → `:77`) | `C1-QUOTE-LOC` / `LOCATOR-OR-QUOTE-DEFECT` | **DETECTED** |
| `NC6` | Wrong register Kind (`S2:23`, `C1A-34` `MODEL_ASSUMPTION` → `DERIVATION`) | `C3-REG-TAG` / `TAG-MISMATCH` | **DETECTED** |

---

## 5. Post-Seal Comparison with Author Reports (Blindness Preserved)

- **[DERIVATION]** (premises: `units.csv` was sealed at SHA-256 `105fa51e127c0be01a578faa42169557fe18fbf3a836320273c605eab5352c85` before reading `research/track-d/D2-section1-t1222-d40302/REPORT.md` and `research/track-d/D2-section2-t1222-d60bf4/REPORT.md`; no review record of either task was read; no sealed verdict was modified after reading the reports) Comparing the sealed audit verdicts against the two author reports yields the following agreements and disagreements: `[scope: comparison of task t1224-887bd5 sealed verdicts against the two author REPORT.md files]`
  1. **Agreements:** Both drafts pass N3 overreach scrutiny (0 `OVERREACH-N3`), preserve exact Serbian quotations and semantically accurate author translations, match all 45 `[reg: ...]` tags to the live 297-entry register, and faithfully report the 13 `MODEL_ASSUMPTION` attributions and 224-pair / 6-conflict audit counts.
  2. **Disagreement — Snapshot locator drift (16 units + `S1-L63`):** Both author reports recorded `PASS` on 2026-12-22 before the 2026-12-23 D1 r19/r20 and D2 r26/r27/r28 commits shifted `TECHNICAL_REPORT.md` (+1) and `CLAIMS_REGISTER.md` (+35) and changed the file hashes. On the live 2026-12-24 snapshot, both committed checkers fail (`check_section1.py`: 15 failures; `check_section2.py`: 431 pre-audit / 9 post-audit failures) and 16 units carry stale line locators (`S1-L42`–`S1-L49`, `S1-L82`–`S1-L83`, `S2-L69`–`S2-L71`, `S2-L73`–`S2-L75`), while `S1-L63`'s prose *"current"* diverges from its pinned 2026-12-22 digests.
  3. **Disagreement — Substantive defects missed by the author reports and committed checkers (4 units):**
     - `S2-L62` (`ROLE-MISCLASSIFIED`): Section 2's CL5 register omits `COMPUTATIONAL` for the finite windows and fixed point counts despite TR §6.1 (`:601`, `:603`) and neutrality standard N2.
     - `S1-L52` (`AMBIGUOUS`): Section 1's enumeration of unstudied neutrality-standard §5 families omits §5 row 2 (*regular discrete microscopic structures & local Hamiltonians*) and does not distinguish drafted TR sections from undrafted Outline §5 (`TECHNICAL_REPORT.md:27`).
     - `S2-L09` (`AMBIGUOUS`): Section 2's CL4 definition omits `C1a` despite `S2-L55` including `§4.17 (C1a)` in CL4, and calls B1/B2 shooting solvers "finite-difference".
     - `S2-L54` (`AMBIGUOUS`): Section 2 compresses `B6D-19`'s non-selection phrasing (*"Neither condition is presented as the correct one, and none is selected"*) to *"neither is the correct one"*.
  4. **Unit-count convention difference (non-substantive):** `t1222-d40302/REPORT.md` counts 46 Section 1 bullet units separately from the 14 §1.7 table rows; our sealed `PREREG.md` §2 counts all 60 (46 + 14) as statement units per `.lab/TASK.json`, so every §1.7 row receives its own verdict (`S1-L82` and `S1-L83` caught two additional stale TR locators in §1.7).

---

## 6. Deviations, Input Integrity, and Repository Checks

- **[MODEL_ASSUMPTION]** Deviations from `PREREG.md`: **none** in segmentation, verdict vocabulary, precedence order, per-unit checks, blindness, or negative controls. One operational scope guard was applied when re-running `audit_section2.py` (backing up and byte-identically restoring `data/lab/d2_report/section2-t1222-d60bf4/` via `data/lab/scratch/` so the committed script's in-place writes do not violate `scope_paths`). `[scope: procedural record of task t1224-887bd5]`

- **[NUMERICAL_OBSERVATION]** (file: `data/lab/d2_s1s2_xverify_t1224-887bd5/inputs_sha256.txt`) All 15 audited input files (both drafts, `CLAIMS_REGISTER.md`, `TECHNICAL_REPORT.md`, `POPULAR_SCIENCE_ARTICLE.md`, `README.md`, `REFERENCES.md`, `MODEL_ASSUMPTIONS_AND_NEUTRALITY.md`, frozen v1.0 dossier, Dossier v2, Sinteza, `SECTION9_DRAFT.md`, and all three committed checkers) had identical SHA-256 digests at start and end of the task (`DIFF_SUMMARY: 0 changed`). `[scope: input integrity check for task t1224-887bd5]`

- **[NUMERICAL_OBSERVATION]** Mandatory repository checks (summary lines only; compiled binaries removed after execution; toolchain: `Apple clang version 21.0.0`, `Python 3.14.8`):
  - `make verify` (exit 0): `SUMMARY: 30 passed, 0 failed`
  - `make replay-check` (exit 0): `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`; `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed`; `--self-test-fail` exited 1 on single-field boundary corruption (1/82 failed) as required.
  - `make stage0-verify` (exit 0): `VERIFIED OK`, both optimization levels (including corruption self-test).
  `[scope: repository regression and integrity checks on the 2026-12-24 snapshot]`

---

## 7. Model-Assumptions Register (Neutrality Standard §3)

### Model assumptions register — none (text and provenance audit only; `research/track-d/D2-s1s2-xverify-t1224-887bd5`)
| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | No physical model is introduced or evaluated. | `NOT APPLICABLE` | `.lab/TASK.json` |
| Mathematical model | None. | `NOT APPLICABLE` | `.lab/TASK.json` |
| Discretization | Deterministic line-based statement-unit segmentation (`PREREG.md` §2). | `COMPUTATIONAL` (text processing) | `sim/lab/d2_s1s2_xverify_t1224-887bd5/segment_units.py` |
| Regulator / cutoff | None. | `NOT APPLICABLE` | — |
| Boundary conditions | Read-only snapshot of 2026-12-24; scratch-only mutations for negative controls (`NC1`–`NC6`). | `COMPUTATIONAL` (audit harness) | `sim/lab/d2_s1s2_xverify_t1224-887bd5/run_controls.py` |
| Other numerical choices | Isolated Python 3.14.8 (`python3 -I`), standard library only, SHA-256 unit/input hashing, first-applicable 7-label verdict precedence. | `COMPUTATIONAL` (audit harness) | `PREREG.md` §§2–6 |
| Excitation ladder X0–X5 | X0: N/A · X1: N/A · X2: N/A · X3: N/A · X4: N/A · X5: N/A (audit only; no physical excitation modelled). | `NOT APPLICABLE` | `docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md` §2.2 |
| Geometric facets | dimensionality: N/A · topology: N/A · adjacency: N/A · background: N/A · effective metric: N/A. | `NOT APPLICABLE` | `docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md` §2.3 |
| Result type | Cross-provider text faithfulness, role-classification, and N3-overreach audit (neither existence, stability, formation, nor physical construction). | — | `PREREG.md` §1 |
| Scope sentence (N3) | "This audit result holds strictly for `research/track-d/D2-section1-t1222-d40302/SECTION1_DRAFT.md` (SHA-256 `c7d6c63f…`) and `research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md` (SHA-256 `86474fdc…`) evaluated against the live 2026-12-24 primary sources and `publication/2026-12/CLAIMS_REGISTER.md` under the sealed rules of `PREREG.md`; it makes no physical claim, introduces no axiom, and states nothing for or against any physical model class or the foundational Dynamic-Space Hypothesis." | — | `docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md` N3 |

---

## 8. Open Questions for the Pre-Splice / Correction Task

- **[OPEN_QUESTION]** Before splicing `SECTION1_DRAFT.md` and `SECTION2_DRAFT.md` into `publication/2026-12/TECHNICAL_REPORT.md` for the 12-28 review package: (1) Should a dedicated splice/correction task refresh the 16 stale line locators (`S1-L42`–`S1-L49`, `S1-L82`–`S1-L83`, `S2-L69`–`S2-L71`, `S2-L73`–`S2-L75`), fix the `S2-L62` `COMPUTATIONAL` role omission, resolve the four `AMBIGUOUS` wordings (`S1-L52`, `S1-L63`, `S2-L09`, `S2-L54`), and re-run `audit_overreach.py` and `audit_section2.py` on the final pre-splice snapshot? (2) Because splicing Sections 1 and 2 into `TECHNICAL_REPORT.md` will shift all downstream line numbers again, should Section 1 and Section 2 adopt section/claim-ID locators alongside line locators so future header/revision additions do not silently invalidate verbatim-quote checks? `[scope: editorial/release-engineering follow-up for the 12-28 review package; no physical claim]`
