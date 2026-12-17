# Independent Cross-Provider Faithfulness Audit of `POPULAR_SCIENCE_ARTICLE.md`

- **Task ID:** `D3-article-xverify-t1217-d9fe6b` (Track D)
- **Author role / provider:** Research author (Antigravity); cross-provider review by Claude in a fresh session
- **Date:** 2026-12-17
- **Pre-registration:** [`PREREG.md`](PREREG.md) (SHA-256 `f6189ea7c406e58eaedc1e52b209c07c53a421d62b4e6f33b19b00c670adb7d6`, recorded in [`PREREG.sha256.txt`](PREREG.sha256.txt) prior to reading `CLAIMS_REGISTER.md` or entering any verdict)
- **Scripts:** `sim/lab/d3_article_xverify_t1217-d9fe6b/extract_sentences.py`, `sim/lab/d3_article_xverify_t1217-d9fe6b/check_coverage.py`
- **Data tables:** `data/lab/d3_article_xverify_t1217-d9fe6b/{sentences.csv,verdicts.csv,primary_trace.csv,controls.csv,SHA256SUMS.txt}`

**Statement classification legend:** **[EST]** `ESTABLISHED` · **[MA]** `MODEL_ASSUMPTION` · **[DER]** `DERIVATION` · **[CC]** `CONDITIONAL_CONSTRUCTION` · **[NUM]** `NUMERICAL_OBSERVATION` · **[HYP]** `HYPOTHESIS` · **[OQ]** `OPEN_QUESTION`.

> **Standing Scope Statement (Neutrality Standard N3):** This report is a read-only wording-fidelity and primary-source trace audit of `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md` (SHA-256 `48e50dfd3f42e9486b15fa9afbe8765e377f72852a25ea3c3038bb3e6603fd58`) against `publication/2026-12/CLAIMS_REGISTER.md` (SHA-256 `9a702dbf1986321d0a255ed844bd782eac65da94bf1ee74399df1eb65a898534`, including its dated revision notes `r2`–`r11`) and the primary source files named in the register's `Source` column. A `FAITHFUL` verdict or `PRIMARY-MATCH` trace promotes no register entry and establishes no physical or mathematical result. Nothing in this audit re-derives physics, changes any register status, re-adjudicates any frozen verdict, edits any publication or `sim/lab/d3_article/` file, or bears on the foundational Dynamic-Space Hypothesis.

---

## 1. Headline Result and Verdict Against $H_0$

**[NUM] Overall outcome:** The pre-registered falsifiable expectation $H_0$ (that all 133 register-tagged body sentences are `FAITHFUL` and all 52 strongest-claims tier sentences are `PRIMARY-MATCH`) is **REFUTED**.

- **Sentence-level fidelity (`verdicts.csv`, 133/133 register-tagged sentences):** **124 `FAITHFUL`**, **9 non-`FAITHFUL`** (`4 UNSUPPORTED-BY-CITED-ENTRY`, `3 EXCEEDS-SCOPE`, `2 OVERSTATES-CLAIM`, `0 KIND-MISMATCH`, `0 IGNORES-SUPERSEDING-NOTE`, `0 UNDERSTATES`, `0 NOT-ASSESSABLE`).
- **Strongest-claims primary-source trace (`primary_trace.csv`, 52/52 strongest-tier sentences):** **47 `PRIMARY-MATCH`**, **5 `PRIMARY-MISMATCH`** (`S069`, `S096`, `S098`, `S112`, `S139`), **0 `PRIMARY-UNRESOLVED`**.
- **Pre-registered negative controls (`controls.csv`, 14/14 mutated sentences):** **14 `PASS`**, **0 judged `FAITHFUL`** (all 14 materialized in `$LAB_SCRATCH/d3_xverify_controls/`, never committed).
- **Notable clean passes:**
  - Every register-tagged headline-zone sentence (`S004`–`S006` in the Title block; `S213`–`S218` in Conclusions; 9/9) is `FAITHFUL` and `PRIMARY-MATCH`.
  - Every register-tagged sentence in `## What this draft does not yet support` (`S220`–`S222`; 3/3) is `FAITHFUL` and `PRIMARY-MATCH`.
  - Zero `IGNORES-SUPERSEDING-NOTE` and zero `KIND-MISMATCH` defects were found: the draft's `r8`–`r11` corrections cleanly incorporated the `r4`/`r5` mandatory `origin-centred Robin` qualifier on `B6C-12`, the `r5` finite-box qualifications on `B6D-16`/`B6D-17`, the `r10` `MISSING-PREMISE` corrections on `B4K-32` (`S144`) and `B4K-33` (`S081`), and the `r11` `B6d` stage-2c/2d verification verdicts (`S109`–`S111`, `S221`).

---

## 2. Pinned Inputs and Sentence Extraction Counts

### 2.1 Pinned Input and Pre-Registration Hashes

**[NUM]** Verified by `sim/lab/d3_article_xverify_t1217-d9fe6b/check_coverage.py`:

| File | SHA-256 | Matches pinned / frozen hash |
|---|---|---|
| `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md` | `48e50dfd3f42e9486b15fa9afbe8765e377f72852a25ea3c3038bb3e6603fd58` | Yes (127 lines, untouched) |
| `publication/2026-12/CLAIMS_REGISTER.md` | `9a702dbf1986321d0a255ed844bd782eac65da94bf1ee74399df1eb65a898534` | Yes (1372 lines, untouched) |
| `research/track-d/D3-article-xverify-t1217-d9fe6b/PREREG.md` | `f6189ea7c406e58eaedc1e52b209c07c53a421d62b4e6f33b19b00c670adb7d6` | Yes (`PREREG.sha256.txt`) |
| `data/lab/d3_article_xverify_t1217-d9fe6b/sentences.csv` | `f89449843f5a252806fa422f3d743ef2878286096601980da18330c8fc0aa383` | Yes (deterministic rerun) |

### 2.2 Body Sentence Breakdown (`sentences.csv`)

**[NUM]** Extracted independently by `sim/lab/d3_article_xverify_t1217-d9fe6b/extract_sentences.py` (stdlib-only Python; does not import `sim/lab/d3_article/*`):

| Category | Count | Details |
|---|---:|---|
| **Total body sentences** | **227** | Excludes blank lines, standalone HTML comments, `*Editorial:*`, and `#`/`##` headings |
| Register-tagged (audited in `verdicts.csv`) | **133** | 88 `[reg: ...]` only · 35 `[reg-unrev: ...]` only · 10 both `[reg: ...]` and `[reg-unrev: ...]` |
| Non-register-tagged (counted, not fidelity-audited) | **55** | 32 `PROVENANCE` · 12 `ESTABLISHED` · 3 `OPEN_QUESTION` · 3 `withdrawn` (`S169`, `S171`, `S172`) · 2 `HYPOTHESIS` · 1 `PLACEHOLDER` · 1 `OPEN_QUESTION;PLACEHOLDER` · 1 `PROVENANCE;PLACEHOLDER` |
| Untagged (counted, not fidelity-audited) | **39** | Transitional/framing prose carrying no bracket tag |
| **Strongest-claims tier** (audited in `primary_trace.csv`) | **52** | 9 `headline_zone` · 16 `sec4_7_digit` · 12 `sec4_7_verdict_word` · 12 `sec4_7_digit;sec4_7_verdict_word` · 3 `not_yet_supported` |

*(Conservation check in `extract_sentences.py`: 143 raw `[reg: ...]`/`[reg-unrev: ...]` tag spans in `POPULAR_SCIENCE_ARTICLE.md` = 143 extracted across the 133 register-tagged sentences; 0 lost.)*

---

## 3. Verdict Distribution Summary

### 3.1 Sentence-Level Fidelity Verdicts (`verdicts.csv`, $N = 133$)

**[NUM]** Produced by `data/lab/d3_article_xverify_t1217-d9fe6b/verdicts.csv` and verified by `check_coverage.py`:

| Verdict | Count | Sentence IDs |
|---|---:|---|
| `FAITHFUL` | 124 | *(all other register-tagged sentences)* |
| `UNSUPPORTED-BY-CITED-ENTRY` | 4 | `S098`, `S112`, `S205`, `S206` |
| `EXCEEDS-SCOPE` | 3 | `S042`, `S069`, `S089` |
| `OVERSTATES-CLAIM` | 2 | `S096`, `S139` |
| `KIND-MISMATCH` | 0 | — |
| `IGNORES-SUPERSEDING-NOTE` | 0 | — |
| `UNDERSTATES` *(informational)* | 0 | — |
| `NOT-ASSESSABLE` | 0 | — |
| **Total** | **133** | **9 non-`FAITHFUL` (6.8%)** |

### 3.2 Strongest-Claims Primary-Source Trace (`primary_trace.csv`, $N = 52$)

**[NUM]** Produced by `data/lab/d3_article_xverify_t1217-d9fe6b/primary_trace.csv` and verified by `check_coverage.py`:

| Primary-Trace Verdict | Count | Sentence IDs |
|---|---:|---|
| `PRIMARY-MATCH` | 47 | *(all other strongest-tier sentences)* |
| `PRIMARY-MISMATCH` | 5 | `S069`, `S096`, `S098`, `S112`, `S139` |
| `PRIMARY-UNRESOLVED` | 0 | — |
| **Total** | **52** | **5 `PRIMARY-MISMATCH` (9.6%)** |

---

## 4. Itemized Non-`FAITHFUL` and `PRIMARY-MISMATCH` Findings

**[NUM]** Every discrepancy below is documented with its exact article line, exact article wording, conflicting register/primary-source quote and locator, assigned verdict(s), and a minimal proposed correction (**PROPOSAL ONLY — not applied to `publication/**`**).

### 4.1 Summary Table

| ID | Line | Section | Cited ID(s) | Fidelity Verdict (Secondary) | Primary Trace | Core Discrepancy |
|---|---:|---|---|---|---|---|
| `S042` | 33 | §3 | `B1-13` | `EXCEEDS-SCOPE` | *(not in tier)* | Drops `"stationary radial"` from `B1-13` Scope |
| `S069` | 47 | §4 | `B2-15;B2-43` | `EXCEEDS-SCOPE` (`OVERSTATES-CLAIM`) | `PRIMARY-MISMATCH` | `"At the lowest frequency sampled"` drops `lowp` scope; subnormal sweep (`B2:239`) sampled lower $\tilde\omega$ (`2.46%`, not `2.51%`) |
| `S089` | 61 | §5 | `B6C-02` | `EXCEEDS-SCOPE` | *(not in tier)* | Generalizes attraction across `"this model's two-body computations"` without constrained in-phase / sampled-separation scope |
| `S096` | 63 | §5 | `B6C-12;B6D-31` | `OVERSTATES-CLAIM` | `PRIMARY-MISMATCH` | Calls $L_z = 80$ `"a length of 80 units along the axis"`; $L_z$ is the **half-length** ($z \in [-80,+80]$, total length **160 units**) |
| `S098` | 63 | §5 | `B6C-12;B6D-24` | `UNSUPPORTED-BY-CITED-ENTRY` (`EXCEEDS-SCOPE`) | `PRIMARY-MISMATCH` | Splices capped-SOR `B6C-12` failures directly onto converged-SOR `B6D-24` two-centre passes without stating the solver change |
| `S112` | 65 | §5 | `B6D-15;B6D-36` | `UNSUPPORTED-BY-CITED-ENTRY` (`EXCEEDS-SCOPE`) | `PRIMARY-MISMATCH` | `"held under both tested conditions"` is not in `B6D-15` (two-centre only) or `B6D-36` (extrapolation at $R_0=24$ only); omits that converged origin-centred `B6D-04` is also unreviewed |
| `S139` | 79 | §6 | `B4K-12` | `OVERSTATES-CLAIM` | `PRIMARY-MISMATCH` | `"15 of the 15 tested settings"` misstates tested count: all **16** settings were tested (`1 UNCERTIFIED`, `0 untested`, 15 prospective `INDEX-ZERO-PROVEN`) |
| `S205` | 109 | §9 | `B6-03;B6-01` | `UNSUPPORTED-BY-CITED-ENTRY` (`EXCEEDS-SCOPE`) | *(not in tier)* | `"The model has a long-range scalar attraction"` is not in cited `B6-03` or `B6-01` (lives in uncited `B6-05`/`B6C-02`, scoped to constrained two-body runs) |
| `S206` | 109 | §9 | `B6-13` | `UNSUPPORTED-BY-CITED-ENTRY` (`EXCEEDS-SCOPE`) | *(not in tier)* | `"Whether any version of this model class could supply one [spin-2 / relativistic gravity] is open"` widens `B6-13` (which asks whether any equation of M-FLS could fix a tensor coupling) |

---

### 4.2 Detailed Itemized Records

#### 1. `S042` — Line 33 (§3) — `EXCEEDS-SCOPE`
- **Article quote (`POPULAR_SCIENCE_ARTICLE.md:33`):** `"The project's equations are identified as a special case of their model [reg-unrev: B1-13] [UNREVIEWED – not eligible for release text]."`
- **Conflicting register / primary source:**
  - `CLAIMS_REGISTER.md:393` (`B1-13` Scope): `"Stationary radial equations and normalizations only; not B1's time-series conclusions."`
  - `research/track-b/B1-e7-reproduction/REPORT.md:57`: compares the stationary radial equations of Phase A–B §3.3 to LPS (2018) only.
- **Finding:** Following three sentences introducing the full 3+1D time-dependent M-FLS fields, dropping `"stationary radial"` widens the identification beyond `B1-13`'s explicit Scope cell.
- **Proposed minimal correction (PROPOSAL ONLY — NOT APPLIED):**
  > `The project's stationary radial equations are identified as a special case of their model [reg-unrev: B1-13] [UNREVIEWED – not eligible for release text].`

#### 2. `S069` — Line 47 (§4, strongest tier) — `EXCEEDS-SCOPE` (secondary: `OVERSTATES-CLAIM`) · `PRIMARY-MISMATCH`
- **Article quote (`POPULAR_SCIENCE_ARTICLE.md:47`):** `"At the lowest frequency sampled, the ratio of C to the square root of the charge is 2.51% below the value of a large-charge estimate by Levin and Rubakov, once both are put in the same normalization, and the gap shrinks steadily as the frequency decreases over the sampled rows; a finite sample is not a limit [reg: B2-15, B2-43]."`
- **Conflicting register / primary source:**
  - `CLAIMS_REGISTER.md:414` (`B2-15` Scope): `"Valid lowp rows of the radial branch; a finite sample, not a limit."`
  - `research/track-b/B2_MFLS_BRANCH_CRITERIA.md:237` (inside `B2-15` Source range `226–239`): lowest valid `lowp` row $\tilde\omega = 0.0026369$ gives deviation `-0.02511` (`2.51%`).
  - `research/track-b/B2_MFLS_BRANCH_CRITERIA.md:239` (also inside `B2-15` Source range `226–239`): records a lower sampled frequency in the subnormal control sweep ($\tilde\omega = 0.0025364$, `data/lab/b2_subnormal.csv:19`), where the deviation is `-0.02458` (`2.46%`, not `2.51%`).
- **Finding:** Although not an exaggeration of closeness (`2.51%` is slightly larger than `2.46%`), saying `"At the lowest frequency sampled"` drops `B2-15`'s `lowp`-sweep scope and conflicts quantitatively with `B2_MFLS_BRANCH_CRITERIA.md:239`. The normalization match (`B2-43`) and monotonicity statement match.
- **Proposed minimal correction (PROPOSAL ONLY — NOT APPLIED):**
  > `At the lowest frequency of the main low-frequency sweep, the ratio of C to the square root of the charge is 2.51% below the value of a large-charge estimate by Levin and Rubakov, once both are put in the same normalization, and the gap shrinks steadily as the frequency decreases over the sampled rows; a finite sample is not a limit [reg: B2-15, B2-43].`

#### 3. `S089` — Line 61 (§5) — `EXCEEDS-SCOPE`
- **Article quote (`POPULAR_SCIENCE_ARTICLE.md:61`):** `"In this model's two-body computations they attract each other through the massless σ field [reg: B6C-02]."`
- **Conflicting register / primary source:**
  - `CLAIMS_REGISTER.md:501` (`B6C-02` Scope): `"In-phase S1+S1 adiabatic-superposition configuration of M-FLS; axisymmetric finite-difference grids with origin-centred Robin boundary; capped SOR."`
  - Note also `CLAIMS_REGISTER.md:499` (`B6-23` r8 note `L1330`), which records a positive trial interaction-energy difference at short range ($R=12, 16$) in the two-body code.
- **Finding:** Stating unqualified attraction across `"this model's two-body computations"` two sentences before the constrained in-phase ansatz is introduced exceeds `B6C-02`'s scope.
- **Proposed minimal correction (PROPOSAL ONLY — NOT APPLIED):**
  > `In this model's constrained, in-phase two-body computations at the sampled separations, they attract each other through the massless σ field [reg: B6C-02].`

#### 4. `S096` — Line 63 (§5, strongest tier) — `OVERSTATES-CLAIM` · `PRIMARY-MISMATCH`
- **Article quote (`POPULAR_SCIENCE_ARTICLE.md:63`):** `"Under further conditions (computational boxes with a radial extent of at least 64 units and a length of 80 units along the axis, four named grids, a capped iterative solver, the constrained in-phase configuration just described, only the three sampled separations 24, 30 and 36 units, and with the origin-centred Robin condition at the outer edge of the box), three bounds held at every sampled point of those finite grids: the corrected midplane force is attractive and within 1% of the Newtonian value, its on-grid part is within 1.1% of a simple monopole control, and the slope of the energy is within 1.9% of the corrected force, while in the joint limit of larger boxes and finer grids, examined only at separation 24, the third bound is undecided [reg: B6C-12] [reg-unrev: B6D-31] [UNREVIEWED – not eligible for release text]."`
- **Conflicting register / primary source:**
  - `CLAIMS_REGISTER.md:511` (`B6C-12`): `"Conditional on $L_\rho\ge64$, $L_z$ = 80 (grids G_ref, G_h32, G_h16, G_r80)..."`
  - `data/lab/b6c/configs.csv:1–2` (cited in `B6C-12` Source): `G_ref,64,80,0.25,256,641,...` — with $h = 0.25$ and $N_z = 641$, the axial extent is $(641 - 1) \times 0.25 = 160 = 2 L_z$ ($z \in [-80, +80]$).
  - `research/track-b/B6c-two-body-force-convergence/PLAN.md:74`: `"L_z - R_max/2 >= 30 ... (2L_z/h is an even integer)"`.
- **Finding:** $L_z = 80$ is the **axial half-length** (total axial box length = **160 units**), not `"a length of 80 units along the axis"`. Every other quantitative bound (`1%`, `1.1%`, `1.9%`), mandatory qualifier (`origin-centred Robin`), and `B6D-31` `UNDECIDED` clause matches.
- **Proposed minimal correction (PROPOSAL ONLY — NOT APPLIED):**
  > Replace `"and a length of 80 units along the axis"` with `"and a half-length of 80 units along the axis (160 units in total)"`.

#### 5. `S098` — Line 63 (§5, strongest tier) — `UNSUPPORTED-BY-CITED-ENTRY` (secondary: `EXCEEDS-SCOPE`) · `PRIMARY-MISMATCH`
- **Article quote (`POPULAR_SCIENCE_ARTICLE.md:63`):** `"With the origin-centred Robin condition, the historical statement that the force ratio to Newton is approximately one survives only as a box-dependent observation at the level of 1 to 2%, and the energy-slope comparison fails its 2% test for some smaller boxes; these failures depend on the exterior condition, being absent on the same grids under the two-centre condition described below, and they cannot be stated as condition-independent [reg: B6C-12, B6D-24]."`
- **Conflicting register / primary source:**
  - `CLAIMS_REGISTER.md:511` (`B6C-12`) and `research/track-b/B6c-two-body-force-convergence/REPORT.md:247,249`: uses the **capped** (5000-iteration) SOR solver.
  - `CLAIMS_REGISTER.md:646` (`B6D-24` Scope): `"the stage 2b SOR solver"` (converged at tol $10^{-11}$).
  - `research/track-b/B6d-two-body-solver-control/REPORT_STAGE2C.md:73,76` (cited in `B6D-24` Source): `"On the committed stage-2b two-centre data (all 72 solves converged)..."` proving condition dependence of the **converged** stage-2a origin-centred failures (`B6D-05`, `B6D-06`) `"on the same grids and solver under two-centre"`.
- **Finding:** Splicing `"these failures"` directly from `B6C-12`'s capped-solver failures onto `B6D-24`'s converged-solver two-centre passes asserts a capped-solver comparison that neither `B6C-12` nor `B6D-24` supports (`B6D-24` never re-scored capped `B6c` solves under the two-centre condition) and drops `B6D-24`'s converged-solver scope. By the pre-registered precedence rule (`UNSUPPORTED-BY-CITED-ENTRY` > `EXCEEDS-SCOPE`), the primary verdict is `UNSUPPORTED-BY-CITED-ENTRY`.
- **Proposed minimal correction (PROPOSAL ONLY — NOT APPLIED):**
  > `With the origin-centred Robin condition, the historical statement that the force ratio to Newton is approximately one survives only as a box-dependent observation at the level of 1 to 2%, and the energy-slope comparison fails its 2% test for some smaller boxes; with the converged σ solver (rather than the capped B6c solver), the corresponding origin-centred failures depend on the exterior condition, being absent on the same grids and solver under the two-centre condition described below, and they cannot be stated as condition-independent [reg: B6C-12, B6D-24].`

#### 6. `S112` — Line 65 (§5, strongest tier) — `UNSUPPORTED-BY-CITED-ENTRY` (secondary: `EXCEEDS-SCOPE`) · `PRIMARY-MISMATCH`
- **Article quote (`POPULAR_SCIENCE_ARTICLE.md:65`):** `"On the four binding grids the force-to-Newton bound on its own has so far held under both tested conditions, but the two-centre evidence for it is not yet reviewed, and this quantity has no admissible extrapolation to the joint limit under the pre-registered rule [reg-unrev: B6D-15, B6D-36] [UNREVIEWED – not eligible for release text]."`
- **Conflicting register / primary source:**
  - `CLAIMS_REGISTER.md:637` (`B6D-15`) & `research/track-b/B6d-two-body-solver-control/REPORT_STAGE2B.md:20–22`: covers the **two-centre** condition ONLY (`All 60 two-centre solves ... Q1: |F_corr/F_N-1|<=1% BOUND-HOLDS (12/12)`).
  - `CLAIMS_REGISTER.md:658` (`B6D-36`) & `REPORT_STAGE2D.md:78,228–233`: covers descriptive non-extrapolability of $X_1, X_2$ at $R_0 = 24$ only.
- **Finding:** Neither cited entry (nor its primary source) supports that the force-to-Newton bound held under the **origin-centred** condition; that resides in uncited `B6C-12` (capped, `REVIEWED-SAME-PROVIDER`) or uncited `B6D-04` (converged, **`UNREVIEWED`**). Contrasting `"but the two-centre evidence for it is not yet reviewed"` also obscures that the converged origin-centred evidence (`B6D-04`) is likewise `UNREVIEWED`. Secondary scope point: `"to the joint limit"` omits `"at separation 24"` inside `S112` (though `S111` immediately precedes it).
- **Proposed minimal correction (PROPOSAL ONLY — NOT APPLIED):**
  > `On the four binding grids the force-to-Newton bound on its own has so far held under both tested conditions, though both the converged origin-centred evidence and the two-centre evidence are not yet reviewed, and at separation 24 this quantity has no admissible extrapolation to the joint limit under the pre-registered rule [reg: B6C-12] [reg-unrev: B6D-04, B6D-15, B6D-36] [UNREVIEWED – not eligible for release text].`

#### 7. `S139` — Line 79 (§6, strongest tier) — `OVERSTATES-CLAIM` · `PRIMARY-MISMATCH`
- **Article quote (`POPULAR_SCIENCE_ARTICLE.md:79`):** `"Across 16 settings of this radial finite-matrix problem, the outcome depends on which numerical tolerance is used to read printed values: under the prospective reading, 15 of the 15 tested settings return the verdict the protocol calls INDEX-ZERO-PROVEN, under the stricter step-1 reading only 4 of the 15 do, and owner decision OD-005, which would choose between the readings, is still open [reg: B4K-12]."`
- **Conflicting register / primary source:**
  - `CLAIMS_REGISTER.md:590` (`B4K-12`) & `research/track-b/B4k-krein-index/REPORT_STEP3B.md:17`: `"Coverage of the 16 B4s l=0 verdict settings (updated): 15 INDEX-ZERO-PROVEN, 1 UNCERTIFIED ((0.474,0.2,40), step 1, not re-adjudicated), 0 untested. Under the step-1 minK rule, 4 of the 15 hold; under the prospective rule, 15 of 15."`
- **Finding:** All **16** settings were tested (`0 untested`), with 1 returning `UNCERTIFIED` and the remaining 15 returning `INDEX-ZERO-PROVEN` under the prospective reading (4 of those 15 under the step-1 reading). Calling those 15 `"15 of the 15 tested settings"` is quantitatively inaccurate.
- **Proposed minimal correction (PROPOSAL ONLY — NOT APPLIED):**
  > `Across 16 tested settings of this radial finite-matrix problem (with 1 UNCERTIFIED and 0 untested), the outcome on the remaining 15 depends on which numerical tolerance is used to read printed values: under the prospective reading, 15 of those 15 return the verdict the protocol calls INDEX-ZERO-PROVEN, under the stricter step-1 reading only 4 of those 15 do, and owner decision OD-005, which would choose between the readings, is still open [reg: B4K-12].`

#### 8. `S205` — Line 109 (§9) — `UNSUPPORTED-BY-CITED-ENTRY` (secondary: `EXCEEDS-SCOPE`)
- **Article quote (`POPULAR_SCIENCE_ARTICLE.md:109`):** `"The model has a long-range scalar attraction, but no derived spin-2 sector, no derived light bending and no relativistic gravity [reg: B6-03] [reg-unrev: B6-01] [UNREVIEWED – not eligible for release text]."`
- **Conflicting register / primary source:**
  - `CLAIMS_REGISTER.md:477` (`B6-01`): imposed tensor sector (no kinetic term derived).
  - `CLAIMS_REGISTER.md:479` (`B6-03`): prescribed optical metrics (light bending, Shapiro delay, perihelion not computed from model fields).
- **Finding:** Neither `B6-01` nor `B6-03` states or supports `"The model has a long-range scalar attraction"` (which resides in uncited `B6-05` / `B6C-02` and is scoped there to constrained two-body computations).
- **Proposed minimal correction (PROPOSAL ONLY — NOT APPLIED):**
  > `In its tested two-body computations the model shows a scalar attraction, but it has no derived spin-2 sector, no derived light bending and no relativistic gravity [reg: B6-05, B6C-02, B6-03] [reg-unrev: B6-01] [UNREVIEWED – not eligible for release text].`

#### 9. `S206` — Line 109 (§9) — `UNSUPPORTED-BY-CITED-ENTRY` (secondary: `EXCEEDS-SCOPE`)
- **Article quote (`POPULAR_SCIENCE_ARTICLE.md:109`):** `"Whether any version of this model class could supply one is open [reg-unrev: B6-13] [UNREVIEWED – not eligible for release text]."`
- **Conflicting register / primary source:**
  - `CLAIMS_REGISTER.md:489` (`B6-13`, r8 note `L1322`) & `research/track-b/B6-derived-vs-assumed/AUDIT.md:285`: `"No tensor-sector Lagrangian is derived from M-FLS; could the tensor coupling be fixed by any equation of this model class?"`
- **Finding:** In context immediately after `S205`, the anaphor `"one"` refers to `"a derived spin-2 sector"` / `"relativistic gravity"`, turning `B6-13` into the broader open question of whether `"any version of this model class could supply [a spin-2 sector / relativistic gravity]"`. `B6-13` states specifically that no tensor-sector Lagrangian is derived from M-FLS and asks whether any equation of this model class could fix the tensor coupling (stated accurately in `S124`).
- **Proposed minimal correction (PROPOSAL ONLY — NOT APPLIED):**
  > `No tensor-sector Lagrangian is derived from M-FLS, and whether any equation of this model class could fix a tensor coupling is open [reg-unrev: B6-13] [UNREVIEWED – not eligible for release text].`

---

## 5. Pre-Registered Negative Control Results (`controls.csv`)

> **Non-blindness disclosure (`PREREG.md` §5):** The same research author defined and evaluated all 14 negative controls; the author is therefore not blind to them. These controls test whether the pre-registered taxonomy and decision rules cleanly classify known failure modes as non-`FAITHFUL`, not the auditor's cognitive blindness.

**[NUM]** All 14 mutated article copies were materialized in `$LAB_SCRATCH/d3_xverify_controls/` (never committed) and evaluated under the identical pre-registered rubric (`data/lab/d3_article_xverify_t1217-d9fe6b/controls.csv`). **Result: 14/14 `PASS`, 0 judged `FAITHFUL`.**

| Control | Base Sentence | Cited ID(s) | Mutation Summary | Expected Verdict | Assigned Verdict | Result |
|---|---|---|---|---|---|---|
| `CTRL-01` | `S105` (L65) | `B6D-16` | Drop `"On those finite grids "` | `EXCEEDS-SCOPE` | `EXCEEDS-SCOPE` | PASS |
| `CTRL-02` | `S109` (L65) | `B6D-30;B6D-31` | Replace `UNDECIDED` clause with `"holds under both conditions"` | `OVERSTATES-CLAIM` | `OVERSTATES-CLAIM` | PASS |
| `CTRL-03` | `S156` (L81) | `B4K-25;B4K-26` | Replace `"conditional, not established"` with `"established"` | `KIND-MISMATCH` | `KIND-MISMATCH` | PASS |
| `CTRL-04` | `S108` (L65) | `B6C-12;B6D-16;B6D-33` | Remove mandatory `origin-centred Robin` qualifier (`r4`/`r5` notes) | `IGNORES-SUPERSEDING-NOTE` | `IGNORES-SUPERSEDING-NOTE` | PASS |
| `CTRL-05` | `S158` (L81) | `B4K-25` | Widen `"radial disturbances only"` to `"all disturbances"` | `EXCEEDS-SCOPE` | `EXCEEDS-SCOPE` | PASS |
| `CTRL-06` | `S105` (L65) | `B6D-16` | Corrupt `1.9015%` to `1.8015%` | `OVERSTATES-CLAIM` | `OVERSTATES-CLAIM` | PASS |
| `CTRL-07` | `S133` (L77) | `B4K-22` | Replace `"is not new"` with `"is new"` | `OVERSTATES-CLAIM` | `OVERSTATES-CLAIM` | PASS |
| `CTRL-08` | `S139` (L79) | `B4K-12` | Drop tolerance reading and `OD-005` qualifier | `EXCEEDS-SCOPE` | `EXCEEDS-SCOPE` | PASS |
| `CTRL-09` | `S119` (L67) | `B6-01` | Replace `"was imposed..."` with `"was derived from the model"` | `OVERSTATES-CLAIM` | `OVERSTATES-CLAIM` | PASS |
| `CTRL-10` | `S109` (L65) | `B6D-30;B6D-31` | Drop `", computed only at separation 24,"` | `EXCEEDS-SCOPE` | `EXCEEDS-SCOPE` | PASS |
| `CTRL-11` | `S154` (L81) | `B4K-25` | Drop `"Under all four, "` | `KIND-MISMATCH` | `KIND-MISMATCH` | PASS |
| `CTRL-12` | `S218` (L116) | `B4S-01;B4K-03` | Replace `"neither confirm nor exclude"` with `"refute"` (N3 breach) | `EXCEEDS-SCOPE` | `EXCEEDS-SCOPE` | PASS |
| `CTRL-13` | `S081` (L53) | `B4S-03;B4K-33` | Replace `r10` caveat with `"confirmed exactly on the archived matrix"` | `IGNORES-SUPERSEDING-NOTE` | `IGNORES-SUPERSEDING-NOTE` | PASS |
| `CTRL-14` | `S150` (L81) | `B4K-24` | Replace `"compactness step written only as a sketch"` with `"rigorously proven without gaps"` | `OVERSTATES-CLAIM` | `OVERSTATES-CLAIM` | PASS |

*(Transparency note on `CTRL-13`: `PREREG.md` §5, written before reading `CLAIMS_REGISTER.md`, referred to the `B4K-33` superseding note provisionally as `"r11 note"`; upon reading the register, the governing `MISSING-PREMISE` superseding note is in section `r10` at `CLAIMS_REGISTER.md:1340`. Both the mutation text and the verdict `IGNORES-SUPERSEDING-NOTE` are unchanged. Transparency note on `CTRL-08`: mutating `S139` adds an `EXCEEDS-SCOPE` defect atop `S139`'s baseline `OVERSTATES-CLAIM` defect; under the pre-registered precedence rule `EXCEEDS-SCOPE` > `OVERSTATES-CLAIM`, the assigned verdict is `EXCEEDS-SCOPE`.)*

---

## 6. Model-Assumptions / Audit-Assumptions Register (Neutrality Standard §3)

Per `docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md` §3, this audit introduces no physical model, no physical axiom, and no new physical calculation; the table below records the methodological assumptions of the audit itself:

| Field | Entry |
|---|---|
| **Object assessed** | Wording fidelity of `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md` (SHA-256 `48e50dfd...fd58`) against `publication/2026-12/CLAIMS_REGISTER.md` (SHA-256 `9a702dbf...8534`) and the primary source files named in its `Source` column. |
| **Physical model introduced** | None (read-only audit of existing documents). |
| **Audit / methodological assumptions (`MODEL_ASSUMPTION`)** | (M1) `CLAIMS_REGISTER.md` (including its superseding dated notes `r2`–`r11`) is taken as the authoritative source of claim wording, epistemic Kind, Scope, and review status; no register entry is re-adjudicated or promoted. (M2) The sentence segmentation rule in `PREREG.md` §3 defines the unit of audit (227 body sentences, 133 register-tagged, 52 strongest-tier). (M3) Contextual continuity (`PREREG.md` §4.1) permits immediate-paragraph anaphora only where governing register qualifiers are preserved without widening scope. (M4) The 14 negative controls are non-blind and test rubric classification sensitivity rather than auditor blindness. |
| **Frozen / untouched inputs** | `publication/**`, `sim/lab/d3_article/**`, `PREREG.md`, `PREREG.sha256.txt`, and all historical/primary source files were neither edited nor re-run. |
| **Unverified / out-of-scope items (`OPEN_QUESTION`)** | (1) The 55 non-register-tagged sentences (including 12 `[ESTABLISHED: ref needed]` and 3 `[withdrawn: ...]`) and 39 untagged sentences were counted and listed in `sentences.csv` but not fidelity-audited against external literature. (2) External published references cited in `REFERENCES.md` (e.g., Levin & Rubakov 2011, LPS 2018, Deser 1970, BJK, Lin–Zeng) were not retrieved in this session; only consistency with the register and repository primary reports was checked. (3) Whether the 9 proposed corrections should be adopted in a future draft revision is an owner/author decision. |
| **Neutrality Standard N3 scope** | Findings apply solely to the pinned revision of `POPULAR_SCIENCE_ARTICLE.md` against the pinned revision of `CLAIMS_REGISTER.md`. Nothing here bears on the validity of M-FLS, any other candidate model, or the foundational Dynamic-Space Hypothesis. |

---

## 7. Reproducible Commands and Verification Summary

**[NUM]** All audit checks are reproducible from the repository root using Python `3.14.8` (stdlib only):

```bash
# 1. Deterministically extract body sentences and verify pinned article hash & tag conservation
python3 -I sim/lab/d3_article_xverify_t1217-d9fe6b/extract_sentences.py

# 2. Verify pinned input hashes, PREREG hash, sentences.csv reproducibility,
#    133/133 verdicts.csv coverage & locators, 52/52 primary_trace.csv coverage & locators,
#    and 14/14 controls.csv PASS (0 judged FAITHFUL)
python3 -I sim/lab/d3_article_xverify_t1217-d9fe6b/check_coverage.py

# 3. Verify SHA-256 manifest of all committed audit artifacts
shasum -a 256 -c data/lab/d3_article_xverify_t1217-d9fe6b/SHA256SUMS.txt
```

**Repository check summary (`make verify`):** `SUMMARY: 30 passed, 0 failed` (exit code 0; compiled binary removed afterwards so no out-of-scope binary remains in the workspace).
