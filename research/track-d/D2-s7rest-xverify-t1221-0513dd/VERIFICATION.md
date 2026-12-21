# Cross-Provider Text Audit Report: `TECHNICAL_REPORT.md` §7.1 and §§7.9–7.12 (`D2-s7rest-xverify-t1221-0513dd`)

- **Task ID:** `t1221-0513dd` (Track D — blind cross-provider text audit; Revision 1 addressing cross-provider review findings F1–F6)
- **Author / Auditor:** Antigravity (cross-provider relative to the Claude-authored Section 7 draft; fresh Claude session reviews)
- **Audit type:** **Cross-provider, advance-sealed text audit** of `publication/2026-12/TECHNICAL_REPORT.md` subsections **§7.1, §7.9, §7.10, §7.11, and §7.12** (lines `667–671` and `750–820`).
- **Governance notice:** This is a **read-only text audit** of draft report subsections. It is **not** a review of `CLAIMS_REGISTER.md` entries, promotes **no** register entry, decides **no** open owner decision (`OD-005`–`OD-013`), and edits **no** draft, register, reference, checker, or frozen/historical file.
- **Advance-seal receipt:** `research/track-d/D2-s7rest-xverify-t1221-0513dd/PREREG.md` sealed at `PREREG.sha256.txt` (`81e676e5474550501246caaba68bcf8d583cf3414b609fd3daa55a75a9e85d8b`) before reading any target body line, register line, reference line, or primary source (**seal timing is self-attested**; see §6). Neither `PREREG.md` nor `controls_key.csv` was re-sealed in Revision 1.
- **Target snapshot SHA-256 hashes (verified unchanged):**
  - `publication/2026-12/TECHNICAL_REPORT.md` (1138 lines): `652d2ec43d44e126090d3d8127a1f4341f7df90f4c43afb93676e6e4f68d2ef3`
  - `publication/2026-12/CLAIMS_REGISTER.md` (1418 lines): `c2b537924155aa61b3b669550b33a057d4096be4f8d568befe16f8ae0d88c1ab`
  - `publication/2026-12/REFERENCES.md` (21 lines): `09ad8f24df67c175520e7e443f7b7fe676502b0a0e4e81e2d6ec3f93fd88deb8`

---

## 1. Executive Verdict Tally

**Classification:** `[NUMERICAL_OBSERVATION]` (deterministic extraction and verdict tally over the 53 mechanically extracted statement units in `publication/2026-12/TECHNICAL_REPORT.md` lines `667–671` and `750–820`; reproducible via `python3 -I data/lab/d2_s7rest_xverify_t1221-0513dd/audit_tools.py`).

### 1.1 Overall Tally (53 original statement units; exact 1-to-1 coverage confirmed in `coverage.log`)

| Dominant Verdict | Count | Share |
|---|---:|---:|
| `FAITHFUL` | 37 | 69.8% |
| `SOURCE-MISMATCH` | 8 | 15.1% |
| `NEEDS-QUALIFICATION` | 3 | 5.7% |
| `KIND-MISMATCH` | 3 | 5.7% |
| `MISSING-PREMISE` | 2 | 3.8% |
| `IGNORES-SUPERSEDING-NOTE` *(dominant)* | 0 | 0.0% |
| `STATUS-MISMATCH` *(dominant)* | 0 | 0.0% |
| `OVERCLAIM` *(dominant)* | 0 | 0.0% |
| `UNDERSTATES` | 0 | 0.0% |
| `NOT-ASSESSABLE` | 0 | 0.0% |
| **Total original units** | **53** | **100.0%** |
| **Total non-`FAITHFUL` units** | **16** | **30.2%** |

*(Notes: (1) Under the pre-registered tie-break rule in `PREREG.md §5.2`, `SOURCE-MISMATCH` takes priority over `IGNORES-SUPERSEDING-NOTE` and `OVERCLAIM`. Two `SOURCE-MISMATCH` units — lines 795 and 808, rows `U7-23` and `U7-36` — also ignore the governing D1 r12 note `r12/drafts` and overstate `B4K-11`/`B4K-08`. (2) **Revision-1 regrade disclosure:** Line 809 (`U063`, `U7-37`) was originally graded `FAITHFUL` in the blind pass (round-0 tally: 38 `FAITHFUL`, 15 non-`FAITHFUL`) and was regraded `KIND-MISMATCH` post-unblind in Revision 1 following cross-provider review finding F1 to enforce a uniform statement-column `KIND-MISMATCH` rule across all 53 units. (3) **Uniform `KIND-MISMATCH` rule:** Under `TECHNICAL_REPORT.md:38`, any `§7.12` row whose audited statement column (Column 2) carries a `[reg: ID; KIND; STATUS]` tag whose `Kind` differs from the row's opening bold `[KIND]` label — and whose row asserts that entry's substance under the mismatched tag — is graded `KIND-MISMATCH` (`L801`, `L802`, `L809`; an exhaustive mechanical scan confirms these are the exact 3 rows in scope with statement-column `Kind` mixing). By contrast, `POSSIBLE-ARTEFACT` rows citing an `OPEN_QUESTION` or cross-referenced `DERIVATION` dependence (`B6D-24`) solely in the `Verdict` column (`L792`, `L797`, `L798`, `L805`, `L810`, `L811`, `L816`) follow the `§7.12` editorial rubric (`L788`: "the row names the dependence and the open question") and are not flagged `KIND-MISMATCH`.)*

### 1.2 Breakdown by Subsection

| Subsection | Line Range | Units | `FAITHFUL` | Non-`FAITHFUL` | Non-`FAITHFUL` Breakdown |
|---|---|---:|---:|---:|---|
| §7.1 What counts as a negative result here | 667–671 | 2 | 2 | 0 | — |
| §7.9 Operational failures | 750–758 | 6 | 5 | 1 | 1 `NEEDS-QUALIFICATION` (L754) |
| §7.10 N3 scope & model-assumptions register | 759–763 | 2 | 0 | 2 | 1 `MISSING-PREMISE` (L761), 1 `NEEDS-QUALIFICATION` (L762) |
| §7.11 Unregistered statements | 764–785 | 17 | 10 | 7 | 5 `SOURCE-MISMATCH` (L772, L773, L774, L777, L780), 1 `MISSING-PREMISE` (L771), 1 `NEEDS-QUALIFICATION` (L775) |
| §7.12 Strongest-claims audit (task D2 r5) | 786–820 | 26 | 20 | 6 | 3 `SOURCE-MISMATCH` (L795, L807, L808), 3 `KIND-MISMATCH` (L801, L802, L809) |
| **Total** | **76 lines scanned** | **53** | **37** | **16** | **8 `SOURCE-MISMATCH`, 3 `NEEDS-QUALIFICATION`, 3 `KIND-MISMATCH`, 2 `MISSING-PREMISE`** |

### 1.3 Thematic Pattern of the 16 Non-`FAITHFUL` Findings (Negative Results of the Audit)
1. **Stale line locators after later D2/OD insertions (6 units — L772, L773, L774, L777, L780, L807):** Five rows in §7.11 (`U7-5`, `U7-6`, `U7-7`, `U7-10`, `U7-13`) and one row in §7.12 (`U7-35`) cite line numbers in `TECHNICAL_REPORT.md` or `OWNER_DECISIONS.md` that shifted when later revisions inserted §3.13–§3.23 (B4k) and new open owner decisions (`OD-005`–`OD-013`). All six locators now point to blank lines, table separators, or unrelated entries (`B4K-22`, `B4S-12`, `B4S-14`, `B6-04`, `OD-007`). One additional §7.11 row (`U7-8`, L775) points to a bullet heading (`:76`) rather than its concluding sentence (`:88`).
2. **D2 r18 / D1 r12 `r12/drafts` corrections to §7.4 not propagated to §7.11–§7.12 (4 units — L771, L795, L808, L809):**
   - `U7-23` (L795) and `U7-36` (L808) still quote removed sentences from `§7.4` attributing the `N=399` and `(0.474,0.1,60)` rule (a) FAILs to the "`dgeev` split type, not to the exact pair" and claiming "the dependence on `dgeev` is certified, not open". D2 r18 explicitly removed those attributions from `§7.4` (`TECHNICAL_REPORT.md:698–700`) per `CLAIMS_REGISTER.md:1408` (`r12/drafts`: *"drop `dgeev` split-type attributions not in the Claim cells of B4K-08 and B4K-11"*).
   - `U7-4` (L771) still omits background premise `P1` for D7c (stating only function-space premise `P2`), whereas D2 r18 added `P1` to `§7.4` (`:708`) per `r12/drafts`.
   - `U7-37` (L809, Revision-1 regrade) still keeps `[reg: B4K-32; DERIVATION; REVIEWED-SAME-PROVIDER]` and its count-discrepancy derivation inside a `**[NUMERICAL_OBSERVATION]**` row, whereas D2 r18 split `B4K-32` onto its own `**[DERIVATION]**` bullet in `§7.4` (`:702`) per `r12/drafts` (*"label the B4K-32 count discrepancy as a DERIVATION"*).
3. **D2 r7 B4k model-assumptions register `§3.20` omitted from `§7.10` (1 unit — L761) and narrow scope summary in `§7.10` (1 unit — L762):** `§7.10` claims `§3.2`, `§4.2`, and `§4.17` cover "every negative result above", omitting `§3.20` (`:295–311`, the B4k register covering `§7.4`). Its N3 sentence (L762) strictly upholds N3 neutrality, but omits the M-FLS deformations (§7.5), imposed tensor/prescribed-metric extensions (§7.6), and analytical finite-pencil/continuum entries (`B4K-15`, `B4S-09` in §7.4).
4. **Mixed epistemic `Kind` rows in `§7.12` (3 units — L801, L802, L809):** `U7-29` (L801) labels `C1A-12`/`C1A-13` (`DERIVATION`) together with `C1A-33` (`NUMERICAL_OBSERVATION`) under `**[NUMERICAL_OBSERVATION]**`; `U7-30` (L802) folds `B6-03` (`NUMERICAL_OBSERVATION`) into a `**[MODEL_ASSUMPTION]**` row; and `U7-37` (L809) folds `B4K-32` (`DERIVATION`) and its count-discrepancy restatement into a `**[NUMERICAL_OBSERVATION]**` row, contrary to `TECHNICAL_REPORT.md:38`.
5. **B6b operational rejection caveat in `§7.9` (1 unit — L754):** Treated as `NEEDS-QUALIFICATION` because `OD-002` (`OWNER_DECISIONS.md:111`, an owner-resolved decision record and the source cited by `U7-10`) is treated as governing over the provisional auto-generated 2026-12-02 daily report (`docs/research/daily-reports/2026-12-02-lab-20261202-0859-5fff.md:18`), avoiding `SOURCE-MISMATCH`; however, the draft imports `"r1"` from the daily report without disclosing its conflicting second rejection reason (open major review finding on undressed charges).

---

## 2. Detailed Non-`FAITHFUL` Findings and Proposed Replacement Wordings (Proposals Only)

> **Important:** Every replacement wording below is a **proposal only** for a future correction-only task. No draft or register file was modified by this audit.

| # | Line | Opaque ID | Subsec | U-ID | Dominant Verdict | Summary of Defect |
|---:|---:|---|---|---|---|---|
| 1 | 754 | `U009` | §7.9 | `U7-10` | `NEEDS-QUALIFICATION` | Treats `OD-002` as governing, but imports `"r1"` from 2026-12-02 daily report without noting its conflicting second rejection reason (open major review finding) |
| 2 | 761 | `U008` | §7.10 | `U7-13` | `MISSING-PREMISE` | Omits B4k model-assumptions register `§3.20` while claiming `§3.2`, `§4.2`, `§4.17` cover "every negative result above" |
| 3 | 762 | `U037` | §7.10 | `U7-14` | `NEEDS-QUALIFICATION` | N3 neutrality intact, but scope list omits §7.5 deformations, §7.6 imposed extensions, and §7.4 continuum/pencil derivations |
| 4 | 771 | `U030` | §7.11 | `U7-4` | `MISSING-PREMISE` | Omits background premise `P1` for D7c (contrary to `B4S-09`, `REPORT.md:247`, and `r12/drafts`) |
| 5 | 772 | `U006` | §7.11 | `U7-5` | `SOURCE-MISMATCH` | Stale locator `TECHNICAL_REPORT.md:228` points to `B4K-22` (§3.13) instead of `U4-1` (`:364`, §4.1) |
| 6 | 773 | `U016` | §7.11 | `U7-6` | `SOURCE-MISMATCH` | Stale locator `TECHNICAL_REPORT.md:69` is blank; §3.3 X5 row is at `:81` |
| 7 | 774 | `U010` | §7.11 | `U7-7` | `SOURCE-MISMATCH` | All 6 `TECHNICAL_REPORT.md` locators (`:134, :226, :352, :364, :371, :384`) are stale/wrong |
| 8 | 775 | `U065` | §7.11 | `U7-8` | `NEEDS-QUALIFICATION` | Locator `OPERATIONS_ASSESSMENT_2026-12-08.md:76` is bullet heading; conclusion sits at `:88` |
| 9 | 777 | `U019` | §7.11 | `U7-10` | `SOURCE-MISMATCH` | Stale locator `OWNER_DECISIONS.md:31` points to `OD-007` instead of `OD-002` (`:111`); `"r1"` absent from `OD-002` |
| 10 | 780 | `U029` | §7.11 | `U7-13` | `SOURCE-MISMATCH` | Stale locator `TECHNICAL_REPORT.md:41` is blank; registers start at `:53`, `:295`, `:366`, `:535` |
| 11 | 795 | `U064` | §7.12 | `U7-23` | `SOURCE-MISMATCH` | Misquotes removed §7.4 `dgeev` split-type attribution (`r12/drafts`); overstates `B4K-11` as certified split-type attribution |
| 12 | 801 | `U031` | §7.12 | `U7-29` | `KIND-MISMATCH` | Tags `DERIVATION` entries `C1A-12`/`C1A-13` under `**[NUMERICAL_OBSERVATION]**` alongside `C1A-33` |
| 13 | 802 | `U052` | §7.12 | `U7-30` | `KIND-MISMATCH` | Tags `NUMERICAL_OBSERVATION` entry `B6-03` ("metric results prescribed") under `**[MODEL_ASSUMPTION]**` |
| 14 | 807 | `U046` | §7.12 | `U7-35` | `SOURCE-MISMATCH` | Stale locator `TECHNICAL_REPORT.md:64` points to §3.2 `B4S-14` instead of §3.3 ladder (`:76, :80–81`); omits `B1-17`/`B2-26`/`U7-6` |
| 15 | 808 | `U021` | §7.12 | `U7-36` | `SOURCE-MISMATCH` | Misquotes removed §7.4 `dgeev` split-type attribution (`r12/drafts`); overstates `B4K-08` as certified split-type attribution |
| 16 | 809 | `U063` | §7.12 | `U7-37` | `KIND-MISMATCH` *(r1 regrade)* | Tags `DERIVATION` entry `B4K-32` and its count-discrepancy derivation under `**[NUMERICAL_OBSERVATION]**` contrary to `:38` and `r12/drafts` (`:1408`) |

### Per-Unit Rationales and Proposed Replacement Wordings

1. **Line 754 (`U009`, §7.9, `U7-10`) — `NEEDS-QUALIFICATION`**
   - **Rationale:** `OD-002` (`docs/research/OWNER_DECISIONS.md:111`: *"B6b was rejected solely on the write-scope criterion, and its scientific content was not adjudicated"*) is an owner-resolved decision record and the source cited by `U7-10`, whereas `docs/research/daily-reports/2026-12-02-lab-20261202-0859-5fff.md` carries a provisional auto-generated banner (*"Provisional, auto-generated by the research lab. Not peer-reviewed"*). Treating `OD-002` as governing avoids a `SOURCE-MISMATCH` grade against `OD-002`. However, `NEEDS-QUALIFICATION` is required because the draft imports `"r1"` from the 2026-12-02 daily report (`:10`, absent from `OD-002`) while omitting that daily report's conflicting statement (`:18`) that rejection had two reasons: an out-of-scope scratch write and an open major Codex review finding on undressed charges. *(Note: a stricter reading treating the 2026-12-02 daily report as co-equal primary evidence alongside `OD-002` would grade this unit `MISSING-PREMISE` or `SOURCE-MISMATCH`.)*
   - **Proposed replacement (proposal only):**
     > `- **[DERIVATION]** The B6b task (`B6b r1` in the 2026-12-02 daily report) was recorded in `OD-002` as rejected solely on the write-scope criterion (a file written outside its scope paths) without scientific adjudication, while the provisional 2026-12-02 daily report also notes an open major review finding on undressed charges; the write-scope rejection itself is an operational event and is not evidence for or against any claim. [unreg: U7-10]`

2. **Line 761 (`U008`, §7.10, `U7-13`) — `MISSING-PREMISE`**
   - **Rationale:** Asserts that `§3.2`, `§4.2`, and `§4.17` *"apply unchanged to every negative result above"*. However, `§3.2` (`TECHNICAL_REPORT.md:55`) covers only `B1`, `B2`, and `B4s`, whereas `§7.4` includes extensive `B4k` negative results (`B4K-03`, `B4K-07`, `B4K-08`, `B4K-10`, `B4K-11`, `B4K-12`, `B4K-15`, `B4K-17`, `B4K-18`, `B4K-19`, `B4K-29`, `B4K-32`) whose model-assumptions register is **`§3.20`** (`TECHNICAL_REPORT.md:295–311`, added in D2 r7).
   - **Proposed replacement (proposal only):**
     > `- **[MODEL_ASSUMPTION]** Model-assumptions registers: this section introduces no model; the registers of §3.2 (radial M-FLS soliton: B1, B2, B4s), §3.20 (B4k finite-matrix Hamiltonian–Krein index and conditional continuum count), §4.2 (axisymmetric two-body scalar-force configuration) and §4.17 (C1a virial identity) apply unchanged to every negative result above. [unreg: U7-13]`

3. **Line 762 (`U037`, §7.10, `U7-14`) — `NEEDS-QUALIFICATION`**
   - **Rationale:** Strictly upholds N3 neutrality (no generalization to other model classes or the foundational Dynamic-Space Hypothesis), but its scope summary (*"classical two-field M-FLS model on flat space, in the radial, finite-matrix or axisymmetric discretization..."*) omits the bare-mass and massive-$\sigma$ deformations in `§7.5` (`C1A-08`, `C1A-09`, `C1A-12`, `C1A-13`, `C1A-33`), the postulated linear spin-two / prescribed-metric extensions in `§7.6` (`B6-01`–`B6-04`, `B6-23`), and the analytical finite-pencil / continuum entries `B4K-15` and `B4S-09` in `§7.4`.
   - **Proposed replacement (proposal only):**
     > `- **[MODEL_ASSUMPTION]** N3 scope: every negative result in this section holds only for the classical two-field M-FLS model on flat space (and its tested bare-mass/massive-$\sigma$ deformations or postulated tensor/prescribed-metric extensions), in the radial, finite-matrix, axisymmetric or continuum formulation, solver, boundary condition and tolerance named in its register entry; it is not generalized to other model classes, and it bears neither for nor against the foundational Dynamic-Space Hypothesis. [unreg: U7-14]`

4. **Line 771 (`U030`, §7.11, `U7-4`) — `MISSING-PREMISE`**
   - **Rationale:** States *"D7c is a conditional continuum statement under the function-space premise P2"*, omitting background premise **P1** required by `B4S-09` (`CLAIMS_REGISTER.md:571`), `research/track-b/B4s-linear-spectral/REPORT.md:247`, and D1 r12 note `r12/drafts` (`CLAIMS_REGISTER.md:1408`; already applied to `§7.4` at `:708`).
   - **Proposed replacement (proposal only):**
     > `| U7-4 | **[CONDITIONAL_CONSTRUCTION]** B4k covers $l=0$ only; $l\ge3$ and unsampled $\omega$ are untested; D7c is a conditional continuum statement under background premise P1 and the unverified function-space premise P2. | \`research/track-b/B4s-linear-spectral/REPORT.md:229–230\`, \`:247\`, \`:250\`; \`publication/2026-12/CLAIMS_REGISTER.md\` rows B4K-12, B4S-09 | not yet eligible for the article |`

5. **Line 772 (`U006`, §7.11, `U7-5`) — `SOURCE-MISMATCH`**
   - **Rationale:** Cites `publication/2026-12/TECHNICAL_REPORT.md:228`, which now points to `B4K-22` (Theorem T literature position in `§3.13`). The tensor-sector consequence (`U4-1`) is at `TECHNICAL_REPORT.md:364` (`§4.1`), and the `§7.6` bullet is at `:730`.
   - **Proposed replacement (proposal only):**
     > `| U7-5 | **[DERIVATION]** Consequence of the imposed-premise entries for tensor-sector results. | \`publication/2026-12/TECHNICAL_REPORT.md:364\` (§4.1 U4-1; §7.6 :730) | not yet eligible for the article |`

6. **Line 773 (`U016`, §7.11, `U7-6`) — `SOURCE-MISMATCH`**
   - **Rationale:** Cites `publication/2026-12/TECHNICAL_REPORT.md:69`, which is a blank line before `§3.3`. The `§3.3` X5 ladder row is at `TECHNICAL_REPORT.md:81`.
   - **Proposed replacement (proposal only):**
     > `| U7-6 | **[OPEN_QUESTION]** X5 untested (ladder row of §3.3). | \`publication/2026-12/TECHNICAL_REPORT.md:81\` | not yet eligible for the article |`

7. **Line 774 (`U010`, §7.11, `U7-7`) — `SOURCE-MISMATCH`**
   - **Rationale:** All six `TECHNICAL_REPORT.md` line locators (`:134`, `:226`, `:352`, `:364`, `:371`, `:384`) are stale and point to unrelated or blank lines (`B4S-12`, blank, `B6-04`, `U4-1`, table separator, blank). The actual retracted-entry lines are `:148–161` (`§3.7`), `:362–363` (`§4.1`), `:494` (`§4.10`), `:506` (`§4.12`), `:513` (`§4.13`), and `:526` (`§4.15`). (`C1A-29` and `C1A-31` are verified `RETRACTED` at `CLAIMS_REGISTER.md:497, :499` and absent from Sections 3–4.)
   - **Proposed replacement (proposal only):**
     > `| U7-7 | **[DERIVATION]** Location of the retracted entries in §3.7, §4.1, §4.10, §4.12, §4.13 and §4.15; C1A-29 and C1A-31 not listed in Sections 3 or 4. | \`publication/2026-12/TECHNICAL_REPORT.md:148–161\`, \`:362–363\`, \`:494\`, \`:506\`, \`:513\`, \`:526\`; \`publication/2026-12/CLAIMS_REGISTER.md\` rows C1A-25 … C1A-31 | not yet eligible for the article |`

8. **Line 775 (`U065`, §7.11, `U7-8`) — `NEEDS-QUALIFICATION`**
   - **Rationale:** Cites `docs/lab/OPERATIONS_ASSESSMENT_2026-12-08.md:76`, which is the bullet heading `- **Failed or rejected:**`. The supporting statement (*"None of these is a negative scientific finding."*) sits at `:88`.
   - **Proposed replacement (proposal only):**
     > `| U7-8 | **[DERIVATION]** Operational failures carry no scientific information. | \`docs/lab/OPERATIONS_ASSESSMENT_2026-12-08.md:76–88\` (conclusion at \`:88\`) | not yet eligible for the article |`

9. **Line 777 (`U019`, §7.11, `U7-10`) — `SOURCE-MISMATCH`**
   - **Rationale:** Cites `docs/research/OWNER_DECISIONS.md:31`, which is inside `OD-007` (B6d stage-2a review text). `OD-002` (B6b write-scope rejection) is at `docs/research/OWNER_DECISIONS.md:109–118` (specifically `:111`); `"r1"` appears in `docs/research/daily-reports/2026-12-02-lab-20261202-0859-5fff.md:10, :18`, not in `OD-002`.
   - **Proposed replacement (proposal only):**
     > `| U7-10 | **[DERIVATION]** B6b write-scope rejection (`OD-002`; `B6b r1` in 2026-12-02 daily report). | \`docs/research/OWNER_DECISIONS.md:111\`; \`docs/research/daily-reports/2026-12-02-lab-20261202-0859-5fff.md:10\`, \`:18\` | not yet eligible for the article |`

10. **Line 780 (`U029`, §7.11, `U7-13`) — `SOURCE-MISMATCH`**
    - **Rationale:** Cites `publication/2026-12/TECHNICAL_REPORT.md:41`, which is a blank line before `§3.1`. The applicable model-assumptions registers begin at `:53` (`§3.2`), `:295` (`§3.20`, B4k), `:366` (`§4.2`), and `:535` (`§4.17`).
    - **Proposed replacement (proposal only):**
      > `| U7-13 | **[MODEL_ASSUMPTION]** Applicable model-assumptions registers (§3.2, §3.20, §4.2, §4.17). | \`publication/2026-12/TECHNICAL_REPORT.md:53\`, \`:295\`, \`:366\`, \`:535\` | not yet eligible for the article |`

11. **Line 795 (`U064`, §7.12, `U7-23`) — `SOURCE-MISMATCH` *(secondary: `IGNORES-SUPERSEDING-NOTE`, `OVERCLAIM`)* **
    - **Rationale:** Quotes `§7.4` as saying *"at (0.474,0.1,60) the FAIL is attributed to the `dgeev` split type, not to the exact pair"*. That sentence no longer exists in `§7.4` (`TECHNICAL_REPORT.md:700`): D2 r18 removed it per governing D1 r12 note `r12/drafts` (`CLAIMS_REGISTER.md:1408`: *"drop `dgeev` split-type attributions not in the Claim cells of B4K-08 and B4K-11"*). Moreover, asserting *"so the dependence on `dgeev` is certified, not open"* overstates `B4K-11`, which certifies a unique positive real eigenvalue of the exact companion matrix and that the `dgeev` magnitude lies outside the bracket (a positive-real count and magnitude discrepancy, not an unconditional split-type attribution of a particular cluster pair without cluster correspondence; cf. `B4K-32` r10 note `S3C-4`). Independently corroborated by `sim/lab/d2_report/check_section7.py` rule `A1` (`U7-23: fix phrase not found`).
    - **Proposed replacement (proposal only):**
      > `| U7-23 | **[NUMERICAL_OBSERVATION]** Floating-pair rule (a) FAIL at (0.474,0.1,60), N=599 [reg: B4K-07; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] [reg: B4K-11; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] | \`publication/2026-12/CLAIMS_REGISTER.md\` rows B4K-07, B4K-11 | NEEDS-QUALIFICATION. Fixed: §7.4 states only what B4K-11 certifies — a unique positive real eigenvalue of the exact companion matrix in [6.126356e-8, 6.251503e-8] with the \`dgeev\` magnitude 1.223930e-7 outside (factor 1.978) while \`dgeev\` reports no positive real eigenvalue (a certified positive-real count and magnitude discrepancy, without an unconditional split-type attribution); the FAIL stays counted by pre-registration | not yet eligible for the article |`

12. **Line 801 (`U031`, §7.12, `U7-29`) — `KIND-MISMATCH`**
    - **Rationale:** Opens with `**[NUMERICAL_OBSERVATION]**` while auditing *"Identity deformed under bare mass and massive $\sigma$"* and citing `C1A-12` (`DERIVATION`) and `C1A-13` (`DERIVATION`) alongside `C1A-33` (`NUMERICAL_OBSERVATION`); the Verdict cell explicitly writes *"the derivation C1A-12 is not so restricted"*. Putting `DERIVATION` claims under a `NUMERICAL_OBSERVATION` row tag violates `TECHNICAL_REPORT.md:38` (*"It opens with one classification label in bold square brackets, and every sentence on that line carries that label"*).
    - **Proposed replacement (proposal only):** Split into two rows (one `**[DERIVATION]**` row for `C1A-12`/`C1A-13`, verdict `ROBUST`, and one `**[NUMERICAL_OBSERVATION]**` row for the massive-$\sigma$ numerical control `C1A-33`, verdict `NEEDS-QUALIFICATION`, quoting `§7.5 :716`).

13. **Line 802 (`U052`, §7.12, `U7-30`) — `KIND-MISMATCH`**
    - **Rationale:** Opens with `**[MODEL_ASSUMPTION]**` while asserting *"metric results prescribed"* and citing `[reg: B6-03; NUMERICAL_OBSERVATION; REVIEWED-SAME-PROVIDER]` (`CLAIMS_REGISTER.md:505`), mixing a `NUMERICAL_OBSERVATION` claim into a `MODEL_ASSUMPTION` statement unit contrary to `TECHNICAL_REPORT.md:38`.
    - **Proposed replacement (proposal only):** Split into a `**[MODEL_ASSUMPTION]**` row for `B6-01` and `B6-02` (*"Tensor sector and coupling imposed, not derived"*, noting `B6-02` r8 `CONFIRMED-WITH-CORRECTION`: equal $G$ by convention) and a separate `**[NUMERICAL_OBSERVATION]**` row for `B6-03` (*"Historical effective-metric light-bending, Shapiro and perihelion numbers come from prescribed metrics"*).

14. **Line 807 (`U046`, §7.12, `U7-35`) — `SOURCE-MISMATCH` *(secondary: `NEEDS-QUALIFICATION`)* **
    - **Rationale:** Cites `publication/2026-12/TECHNICAL_REPORT.md:64`, which is in `§3.2` (`Other numerical choices`, `B4S-14`), NOT the `§3.3` excitation ladder (`:76` for X2, `:80` for X4, `:81` for X5). Secondary qualification: the row audits X2, X4, and X5 but cites only `[reg: B4S-27]` (omitting `B1-17`, `B2-26`, and `U7-6` cited in `§7.7`), and calls all three purely *"An absence of tests"*, whereas X4 has finite-matrix $l=1,2$ linear spectral computations in B4s (`§7.7 :735`).
    - **Proposed replacement (proposal only):**
      > `| U7-35 | **[OPEN_QUESTION]** Ladder levels X2, X4, X5 not established [reg: B4S-27; OPEN_QUESTION; UNREVIEWED] [reg: B1-17; OPEN_QUESTION; UNREVIEWED] [reg: B2-26; OPEN_QUESTION; UNREVIEWED] | \`publication/2026-12/TECHNICAL_REPORT.md:76\`, \`:80–81\`; §7.7 (\`:734–737\`) | ROBUST. X2 and X5 are untested (recorded as NOT ESTABLISHED, not as a failure of the level); full 3D X4 stability is NOT ESTABLISHED (only finite-matrix $l=1,2$ spectral computations and conditional D7c exist) | not yet eligible for the article |`

15. **Line 808 (`U021`, §7.12, `U7-36`) — `SOURCE-MISMATCH` *(secondary: `IGNORES-SUPERSEDING-NOTE`, `OVERCLAIM`)* **
    - **Rationale:** Quotes `§7.4` as saying *"the three N=399 FAILs are attributed to the `dgeev` split type, not to the exact pair"*. That sentence no longer exists in `§7.4` (`TECHNICAL_REPORT.md:698–699`): D2 r18 removed it per governing D1 r12 note `r12/drafts` (`CLAIMS_REGISTER.md:1408`). Asserting *"the post-hoc exact brackets certify the dependence on `dgeev`, so it is not open"* also overstates `B4K-08`, which certifies a positive real eigenvalue of the exact floating companion matrix (a positive-real count discrepancy vs `dgeev`), not a certified split-type attribution of a particular cluster pair without cluster correspondence (cf. `B4K-32` r10 note `S3C-4`). Independently corroborated by `sim/lab/d2_report/check_section7.py` rule `A1` (`U7-36: fix phrase not found`).
    - **Proposed replacement (proposal only):**
      > `| U7-36 | **[NUMERICAL_OBSERVATION]** Floating-pair rule (a) FAILs at the three N=399 settings (0.474,40), (0.30,40), (0.90,40) [reg: B4K-07; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] [reg: B4K-08; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] | \`publication/2026-12/CLAIMS_REGISTER.md\` rows B4K-07, B4K-08 (and r12/B4K-08) | NEEDS-QUALIFICATION. Fixed: §7.4 states only what B4K-08 certifies post hoc — a positive real eigenvalue of the exact floating companion matrix at each N=399 setting while \`dgeev\` reports none at the three failing settings (a positive-real count discrepancy, without an unconditional split-type attribution); the rule (a) FAILs remain counted | not yet eligible for the article |`

16. **Line 809 (`U063`, §7.12, `U7-37`) — `KIND-MISMATCH` *(Revision-1 post-unblind regrade following review finding F1; originally graded `FAITHFUL` in round 0)* **
    - **Rationale:** Opens with `**[NUMERICAL_OBSERVATION]**` while its audited statement column cites `[reg: B4K-32; DERIVATION; REVIEWED-SAME-PROVIDER]` (`CLAIMS_REGISTER.md:648`) and its Verdict column explicitly restates the `B4K-32` count-discrepancy derivation (*"so the positive-real count discrepancy is certified"*). This is the exact same statement-column Kind-mixing pattern graded `KIND-MISMATCH` at L801 and L802 under `TECHNICAL_REPORT.md:38`. Furthermore, D1 r12 note `r12/drafts` (`CLAIMS_REGISTER.md:1408`) explicitly records that D2 r18 *"label[ed] the B4K-32 count discrepancy as a DERIVATION"* in `§7.4` (`:702`), without propagating that split to `§7.12` (`:809`). Substantively, the row accurately reproduces `B4K-10`, `B4K-19`, `B4K-29`, `B4K-32`, `data/lab/b4k/xp_verify_step3c/verdicts.csv:5`, and D1 r10 notes `S3C-4`/`S3C-8` (`CLAIMS_REGISTER.md:1365, :1369`).
    - **Proposed replacement (proposal only):** Split into two rows mirroring `§7.4 :701–702` (and using the `'Fixed:'` phrase convention expected by `check_section7.py` if updated):
      - Row A (`**[NUMERICAL_OBSERVATION]**`): audits `B4K-10` and `B4K-29` (step-3b rule (a) FAIL at `(0.90,0.1,60)` and step-3c exact bracket certifying a unique positive real eigenvalue of the exact companion matrix; FAIL stays counted, 5 FAIL / 3 PASS on the 8 $h=0.1$ settings; open question `B4K-19`).
      - Row B (`**[DERIVATION]**`): audits `B4K-32` (positive-real count discrepancy between `dgeev` and the exact pair is derived; attributing it to a `dgeev` split-type error of the particular pair is conditional on the cluster-correspondence premise, step-3c verification `MISSING-PREMISE`, `data/lab/b4k/xp_verify_step3c/verdicts.csv:5`; same-provider review status of `B4K-32` only).

---

## 3. Operational-Failure Policy (`§7.9`) and Literature Check (`REFERENCES.md`)

- **Operational failures (`§7.9`, lines 752–757):** `[DERIVATION]` (premises: lab policy that operational failures are not evidence for or against any claim; `docs/lab/OPERATIONS_ASSESSMENT_2026-12-08.md:88`). Every one of the six `§7.9` units explicitly states that the operational failure is *"not evidence for or against any claim"*. An automated grep over `publication/2026-12/CLAIMS_REGISTER.md` confirms zero register entries depend on any of the listed `§7.9` operational events (`U028` verified). Only `L754` (`U009`, B6b) requires qualification (treating `OD-002` as governing over the provisional 2026-12-02 daily report, while flagging the unacknowledged `"r1"` import and conflicting `"open major finding"` statement; its `U7-10` locator at `L777` is also stale).
- **Literature citations (`REFERENCES.md`):** `[NUMERICAL_OBSERVATION]` `publication/2026-12/REFERENCES.md` (SHA-256 `09ad8f24df67c175520e7e443f7b7fe676502b0a0e4e81e2d6ec3f93fd88deb8`) was inspected in full. **Zero** of the 53 in-scope statement units in `§7.1` and `§§7.9–7.12` cite an external literature key directly (all citations are to `CLAIMS_REGISTER.md`, `TECHNICAL_REPORT.md`, `MODEL_ASSUMPTIONS_AND_NEUTRALITY.md`, `OPERATIONS_ASSESSMENT_2026-12-08.md`, `OWNER_DECISIONS.md`, or Track B/C reports and CSVs). Accordingly, `literature_refs` is `NONE` and `literature_verified` is `N/A` in `primary_trace.csv`, and no unretrieved external source is marked verified.

---

## 4. Semi-Blind Negative Controls (`controls.log`) and Seal Verification

**Classification:** `[NUMERICAL_OBSERVATION]` (reproducible via `audit_tools.py prepare --seed 20261221` and `audit_tools.py unblind`).

- **Design and advance seal (CRLF note):** Before grading, `audit_tools.py prepare --seed 20261221` generated **12** single-attribute mutated control variants (2 each for `number`, `sign`, `kind_label`, `status_label`, `scope`, `premise`), shuffled them with the 53 original units under opaque IDs `U001`–`U065` in `data/lab/scratch/blind_pool.csv` (without `source_line` or `is_control`), wrote `data/lab/d2_s7rest_xverify_t1221-0513dd/controls_key.csv` via Python `csv.writer` (CRLF terminators) without printing it to stdout, and sealed those exact CRLF bytes in `controls_key.sha256.txt` (`f287f208632ad9d008ffcd512d7a0b64ab3e678877fcc9888639c57eb1ea27dc`).
  - **Line-ending verification note (review finding F2):** Because git patch transport normalizes `controls_key.csv` from CRLF to LF (raw LF SHA-256 `63b62d3b2fe611c2610b7a768c94f53b1c9e462aef8cba5fc4ade65ce4ec1a36`), direct `shasum -a 256 -c data/lab/d2_s7rest_xverify_t1221-0513dd/controls_key.sha256.txt` fails on an LF-normalized checkout. The key was deliberately **not** re-sealed (re-sealing would break advance-sealing). On any LF- or CRLF-normalized checkout, verify the sealed CRLF hash with:
    ```bash
    awk '{sub(/\r$/,""); printf "%s\r\n", $0}' data/lab/d2_s7rest_xverify_t1221-0513dd/controls_key.csv | shasum -a 256
    ```
    which reproduces `f287f208632ad9d008ffcd512d7a0b64ab3e678877fcc9888639c57eb1ea27dc` exactly (and re-running `audit_tools.py prepare --seed 20261221` in a scratch copy regenerates the identical CRLF bytes and hash). `audit_tools.py unblind` verifies raw bytes first and accepts LF-normalized transport only when CRLF restoration matches `controls_key.sha256.txt` bit-for-bit.
- **Overall vs. discriminating control counts (review finding F3):**
  - **Overall binary pass:** **12 / 12** altered control variants were flagged non-`FAITHFUL` (**0 failed** under the binary criterion).
  - **Discriminating controls (from `FAITHFUL` originals):** **6 / 6** (`U001`, `U002`, `U004`, `U027`, `U048`, `U055`) — down from `7 / 7` in round 0 because `U063` (L809, source of `U012`) was regraded `KIND-MISMATCH` in Revision 1.
  - **Non-discriminating binary controls (from already non-`FAITHFUL` originals):** **6 / 6** (`U012`, `U013`, `U014`, `U034`, `U035`, `U051`). For these six controls, the binary outcome (`verdict != FAITHFUL`) cannot discriminate because the unmutated source unit is already non-`FAITHFUL`; detection evidence rests instead on the blind rationale of every control explicitly naming its injected alteration (documented in `data/lab/d2_s7rest_xverify_t1221-0513dd/controls.log`).
  - **Methodological limitation disclosed:** Under the purely binary pass criterion, `6` strictly discriminating controls is below the task's `>= 10` control target.
- **Honesty disclosure on blinding limitations (review finding F3):**
  1. The same agent authored the perturbation templates in `audit_tools.py` and performed the blind grading (aware of the six perturbation classes, though blinded to opaque IDs and fired mutations until unblinding).
  2. **Text-diff route to unblinding:** Because verifying cross-references and quotes requires inspecting `publication/2026-12/TECHNICAL_REPORT.md` during grading, any pool item whose text departs from the verbatim report line can be recognized as a control variant by text comparison. This weakens blinding beyond what "semi-blind" alone implies.
  3. **Recommendation for future audits:** Draw negative controls from clean/held-out units (or separate generator and grader across agents) and score mutation-specific defect detection rather than solely the binary non-`FAITHFUL` indicator.

---

## 5. Model-Assumptions Register (Neutrality Standard §3) and N3 Scope

### Model assumptions register — Text audit `D2-s7rest-xverify-t1221-0513dd` (`research/track-d/D2-s7rest-xverify-t1221-0513dd/`)

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | None introduced. This is a methodological text audit comparing report statements against `CLAIMS_REGISTER.md` and primary artifacts. | `NOT APPLICABLE` | `PREREG.md` §1, §7 |
| Mathematical model | None introduced. No equations are derived or solved. | `NOT APPLICABLE` | `PREREG.md` §1 |
| Discretization | Deterministic line-based mechanical unit extraction (`BULLET`, `TABLE_ROW`, `PROSE`) over lines `667–671` and `750–820` of `TECHNICAL_REPORT.md`. | `COMPUTATIONAL` | `PREREG.md` §4; `audit_tools.py` |
| Regulator / cutoff | Verdict taxonomy (10 canonical labels) and strict priority tie-break rule fixed in `PREREG.md §5.2` prior to reading target body lines. | `IMPOSED` (methodological rule) | `PREREG.md` §5.2 |
| Boundary conditions | Scope strictly bounded to `§7.1`, `§7.9`, `§7.10`, `§7.11`, `§7.12`; `§§7.2–7.8` consulted read-only solely to verify cross-references and verbatim quotes from `§7.12`. | `IMPOSED` (task scope) | `.lab/TASK.json`; `PREREG.md` §2 |
| Other numerical choices | Python `random.Random(20261221)` for control selection and pool shuffling; SHA-256 seals via `shasum -a 256` / `hashlib.sha256`. | `COMPUTATIONAL` | `audit_tools.py` |
| Excitation ladder X0–X5 | X0: N/A · X1: N/A · X2: N/A · X3: N/A · X4: N/A · X5: N/A (text audit, no physical excitation modelled). | `NOT APPLICABLE` | `MODEL_ASSUMPTIONS_AND_NEUTRALITY.md` §2.2 |
| Geometric facets | Dimensionality, topology, adjacency, coordinates, background metric, causal structure, effective metric, operational distances, curvature, clocks: all `NOT APPLICABLE` (no geometric model introduced). | `NOT APPLICABLE` | `MODEL_ASSUMPTIONS_AND_NEUTRALITY.md` §2.3 |
| Result type | Text faithfulness verification (`FAITHFUL` vs non-`FAITHFUL` per statement unit) with semi-blind negative controls; not a physical or mathematical existence/stability result. | `DERIVED` (text comparison given protocol) | `verdicts.csv`, `primary_trace.csv` |
| Scope sentence (N3) | "This audit holds only for the exact snapshot of `publication/2026-12/TECHNICAL_REPORT.md` (§7.1, §§7.9–7.12; SHA-256 `652d2ec4...2ef3`) graded against `CLAIMS_REGISTER.md` (`c2b53792...c1ab`), `REFERENCES.md` (`09ad8f24...deb8`), and their cited primary sources under `PREREG.md` (`81e676e5...5d8b`). A `FAITHFUL` verdict states only that a draft line matches its sources; a non-`FAITHFUL` verdict identifies a text/locator/premise defect in the draft. Neither establishes any physical or mathematical result, says anything for or against the foundational Dynamic-Space Hypothesis, promotes any register entry, or decides any open owner decision." | `IMPOSED` (N3 scope) | `PREREG.md` §7 |

---

## 6. Methodological Honesty, Limitations, Revision Log, and Checks

- **Seal timing (self-attested):** `PREREG.md` was written and hashed (`PREREG.sha256.txt`) after running only the pre-seal reads enumerated in `PREREG.md §3` (governance rules, task spec, target file hashes/line counts, and heading-only greps) and **before** any in-scope body line, register line, reference line, or primary source was opened. Because this audit ran in a single workspace without an external timestamping authority, seal timing is **self-attested**.
- **Post-unblind edits (full audit trail):**
  1. *Round 0 rationale-locator cleanup (0 verdict changes):* After unblinding and verifying 12/12 controls, a mechanical line-citation check over the written rationales caught **7** off-by-1..8 `CLAIMS_REGISTER.md` note line numbers (`1340→1346`, `1348→1354`, `1337→1343`, `1357→1365`, `1361→1369`, `1409→1408`, `949→948`). Those exact line numbers in the rationale text were corrected with **zero changes to any verdict, any `kind_label`, or any control outcome**. *(Corrected from "6" to "7" in Revision 1 per review finding F4.)*
  2. *Revision 1 changes (addressing cross-provider review findings F1–F6):*
     - **F1:** Regraded `L809` (`U063`, `U7-37`) from `FAITHFUL` to `KIND-MISMATCH` post-unblind to enforce consistent statement-column `KIND-MISMATCH` grading alongside `L801` and `L802`, updating the tally to `37 FAITHFUL / 16 non-FAITHFUL` and adding `U7-37` to §2 and `primary_trace.csv`.
     - **F2:** Preserved `controls_key.csv` and `controls_key.sha256.txt` without re-sealing; documented the CRLF seal verification command for LF-normalized checkouts; updated `audit_tools.py unblind` to verify CRLF-restored bytes when patch transport normalizes `controls_key.csv` to LF and to write `statements.csv`/`verdicts.csv` with LF line endings.
     - **F3:** Reported the strictly discriminating binary-control count separately (`6/6` from `FAITHFUL` originals; `6/6` from non-`FAITHFUL` originals requiring mutation-specific rationale evidence) and explicitly disclosed the `< 10` binary-control limitation and the text-diff route to unblinding.
     - **F4:** Added real disk-existence path verification to `audit_tools.py check-trace` (126 path references across 30 unique files, `0 missing on disk`) and fixed the rationale-fix count from `6` to `7`.
     - **F5:** Ran `sim/lab/d2_report/check_section7.py` read-only as an independent cross-check (below) without editing it.
     - **F6:** Documented explicitly in `verdicts.csv`, `primary_trace.csv`, and §2 why `OD-002` is treated as governing over the provisional 2026-12-02 daily report at `L754` (`U009`), while keeping `NEEDS-QUALIFICATION`.
- **1-to-1 coverage and primary-trace checks:**
  - `data/lab/d2_s7rest_xverify_t1221-0513dd/coverage.log`: `PASS (exact 1-to-1)` across all 53 extracted units (`statements.csv`, `verdicts.csv`, `primary_trace.csv`; 0 missing, 0 extra, 0 duplicates).
  - `python3 -I data/lab/d2_s7rest_xverify_t1221-0513dd/audit_tools.py check-trace`: `TRACE_CHECK_OK rows=53 unique_paths=30 path_refs=126 missing_paths=0`.
- **Independent read-only Section-7 checker corroboration (review finding F5):**
  - `python3 -I sim/lab/d2_report/check_section7.py` (unmodified, run read-only): `RESULT: FAIL (14 failures; rules A1,N1,S0)` (exit 1).
  - Its rule `A1` failures for `U7-23` and `U7-36` (`fix phrase not found in the block outside the audit table`) independently corroborate our `SOURCE-MISMATCH` findings at `L795` and `L808`. Its `A1` failures for `U7-37` and `U7-42` (`NEEDS-QUALIFICATION without 'Fixed:'`) and its `S0`/`N1` failures reflect checker/format drift since D2 r5 (`U7-42` is content-faithful to `§7.6` and `B6-23` r8; `U7-37` has the `KIND-MISMATCH` reported above). Updating the stale checker is recorded as an open item for the future correction-only task; `check_section7.py` was not edited here.
- **Mandatory local repository check (`make verify`):**
  - Executed `make verify` (Apple clang version 21.0.0, `arm64-apple-darwin25.6.0`; Python 3.14.8):
  - Summary line: `SUMMARY: 30 passed, 0 failed` (exit 0).
  - The compiled transient binary `sim/verify_regressions` was removed immediately afterward so zero files exist or are modified outside `scope_paths`.
