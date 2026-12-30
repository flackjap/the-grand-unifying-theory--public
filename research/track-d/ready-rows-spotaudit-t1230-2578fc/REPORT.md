# Independent Seeded Spot Audit of READY-Classified Draft Text (Task `t1230-2578fc`)

> **Classification legend:** Every substantive statement below carries one of `[ESTABLISHED]`, `[MODEL_ASSUMPTION]`, `[DERIVATION]`, `[CONDITIONAL_CONSTRUCTION]`, `[NUMERICAL_OBSERVATION]`, `[HYPOTHESIS]`, or `[OPEN_QUESTION]`, with explicit N3 scope.
> **Task ID:** `t1230-2578fc` (Track D — bookkeeping reliability audit; read-only on all drafts, the claims register, the readiness matrix, and all earlier records; **revision 1** addressing cross-provider review findings R1–R6, with non-blind post-review addendum in [`PREREG_ADDENDUM_R1.md`](PREREG_ADDENDUM_R1.md)).
> **Author / Auditor:** Antigravity (independent cross-provider relative to the Claude-authored readiness matrix `t1230-5670ee` and provisional drafts).
> **Non-blindness disclosure:** `[MODEL_ASSUMPTION]` The auditor is cross-provider, but is **not blind** to earlier audit records in the repository, which were searched to populate the descriptive `previously_audited` column. Every verdict below was adjudicated directly against `publication/2026-12/CLAIMS_REGISTER.md` and primary records, never inferred from an earlier audit's verdict.

---

## 1. Executive Summary

- **`[DERIVATION]`** *(premises: pre-registered outcome rules in `PREREG.md` §7; adjudicated verdicts in `data/lab/ready_rows_spotaudit-t1230-2578fc/verdicts.csv` verified by `quote_check.py`; post-review adjudication record in `PREREG_ADDENDUM_R1.md`; scope: bookkeeping reliability of the 2026-12-30 readiness matrix `READY` classes only, N3)*:
  - **Technical Report (`TR`, $n = 20$ sampled without replacement from $N = 36$ TR READY rows — 32 `READY-WITH-DISCLOSED-LIMITATION` + 4 `READY-AS-LABELLED`; 0 of 4 TR `READY-AS-LABELLED` rows drawn):** **19 `CONSISTENT`**, **0 `NEEDS-REWORDING`**, **0 `MISSING-PREMISE`**, **1 `ERROR-FOUND`** (`TR-03`), **0 `NOT-DETERMINED`**. Pre-registered filter outcome: **`FILTER-UNDERMINED`** ($n_{\text{err}} = 1 \ge 1$).
  - **Critical TR sensitivity (Review R1; `PREREG_ADDENDUM_R1.md` §1):** The entire TR `FILTER-UNDERMINED` outcome rests on a **single borderline unit (`TR-03`)**. `TR-03`'s normative rule matches `publication/2026-12/CLAIMS_REGISTER.md:7` verbatim and is not contradicted by `publication/2026-12/README.md:13`; its defect is an incomplete source attribution (citing `README.md` alone, which omits the headline `REVIEWED-CROSS-PROVIDER` clause). Under the alternative **`NEEDS-REWORDING`** reading (editorial slippage without contradiction under `PREREG.md` §6), TR becomes **0 defective of 20** $\Rightarrow$ **`FILTER-SUPPORTED`** with exact 95% upper bound **$K_{\text{upper}} = 3 / 36$ ($8.33\%$)**.
  - **Popular-Science Article (`ART`, $n = 5$ census of all $N = 5$ `READY-AS-LABELLED` rows, 1 eligible sentence sampled per row):** **2 `CONSISTENT`** (`ART-01`, `ART-03`), **0 `NEEDS-REWORDING`**, **1 `MISSING-PREMISE`** (`ART-02`, reclassified from `ERROR-FOUND` in r1; `PREREG_ADDENDUM_R1.md` §2), **2 `ERROR-FOUND`** (`ART-04`, `ART-05`), **0 `NOT-DETERMINED`**. Pre-registered filter outcome: **`FILTER-UNDERMINED`** (observed defective-row rate **$3/5 = 60.00\%$**; robust to excluding `ART-02`, as `ART-04` and `ART-05` alone give $2/5 = 40.00\%$ `ERROR-FOUND` and either triggers `FILTER-UNDERMINED`).
- **`[NUMERICAL_OBSERVATION]`** *(command: `python3 -I -B sim/lab/ready_rows_spotaudit-t1230-2578fc/bound.py --self-test`; output: `data/lab/ready_rows_spotaudit-t1230-2578fc/bound.txt`; scope: finite population of $N = 36$ eligible TR READY rows in `matrix.csv`)*:
  - **Exact finite-population (hypergeometric) one-sided 95% upper bound (TR):** For the estimand $K$ = number of TR READY rows (out of $N = 36$: 32 `READY-WITH-DISCLOSED-LIMITATION` + 4 `READY-AS-LABELLED`) **whose randomly chosen eligible sentence is `DEFECTIVE`** (`ERROR-FOUND` or `MISSING-PREMISE`), observing $k = 1$ defective row in $n = 20$ yields **$K_{\text{upper}} = 5 / 36$ ($13.89\%$)** at exact level $\alpha = 0.05$ ($P(X \le 1 \mid N=36, K=5, n=20) = 182/1683 \approx 0.10814023 > 0.05$; $P(X \le 1 \mid N=36, K=6, n=20) = 1703/34782 \approx 0.04896211 \le 0.05$). Under the alternative `NEEDS-REWORDING` reading of `TR-03` ($k = 0$), **$K_{\text{upper}} = 3 / 36$ ($8.33\%$)** ($P(X = 0 \mid N=36, K=3, n=20) = 4/51 \approx 0.07843137 > 0.05$; $P(X = 0 \mid N=36, K=4, n=20) = 52/1683 \approx 0.03089721 \le 0.05$).
- **`[DERIVATION]`** *(post hoc descriptive counts only — does not alter any pre-registered outcome; premises: `verdicts.csv`; scope: the 25 audited units only)*:
  - **0 of 14** scientific-content TR units (`TR-01`, `TR-02`, `TR-04`, `TR-06`, `TR-07`, `TR-09`, `TR-10`, `TR-12`, `TR-13`, `TR-14`, `TR-15`, `TR-16`, `TR-18`, `TR-20`) had a defect: every audited numerical observation, derivation, open question, and retracted-entry notice matched `CLAIMS_REGISTER.md` and primary records.
  - **4 of 4** defective units across both documents (`TR-03`, `ART-02`, `ART-04`, `ART-05`) — or 3 of 3 under the `NEEDS-REWORDING` reading of `TR-03` — occurred in **editorial or `[PROVENANCE: ...]` sentences**: incomplete `README.md` attribution for the headline `REVIEWED-CROSS-PROVIDER` tier (`TR-03`, `ART-04`), omitted register qualifications on withheld review texts / stage-2d r2 revision mismatch / unresolved reference placeholders (`ART-02`), and a stale `D3 r4 (2026-12-23)` preamble banner (`ART-05`).
- **`[HYPOTHESIS]`** *(untested post-hoc causal mechanism; small counts, with TR contributing only 1 borderline unit; scope: the 2026-12-30 readiness-matrix bookkeeping workflow only, N3)*:
  - Because the automated article checker verifies only path existence for `[PROVENANCE: ...]` tags (`sim/lab/d3_article/README.md:33`: `"the path exists in the repository"`) and prior text audits focused on `[reg: ...]` claim fidelity and N3 framing (`d3_article_n3audit-t1223-e46c1c`, `d3_article_xverify_t1217-d9fe6b`) rather than provenance-target content or post-r4 banner freshness, editorial and `[PROVENANCE: ...]` defects may systematically slip past the readiness matrix's `READY` roll-up. This mechanism was not experimentally tested here.
- **`[MODEL_ASSUMPTION]` (N3 scope):** This audit tests **bookkeeping reliability of the 2026-12-30 readiness matrix `READY` classes only**. Its outcomes say nothing about physics, M-FLS stability, any physical model class, or the foundational Dynamic-Space Hypothesis. No draft, register, matrix, or prior record was modified, and no review status is changed or claimed.

---

## 2. Method, Pre-Registration, and Reproducibility Controls

### 2.1 Question and Pre-Registered Conditions

- **`[MODEL_ASSUMPTION]`** *(scope: this audit protocol)*: The task tests whether rows classed by `data/lab/readiness_matrix_successor-t1230-5670ee/matrix.csv` (task `t1230-5670ee`) as `READY-WITH-DISCLOSED-LIMITATION` or `READY-AS-LABELLED` — comprising **36 TR READY rows (32 `READY-WITH-DISCLOSED-LIMITATION` + 4 `READY-AS-LABELLED`)** and **5 ART READY rows (all 5 `READY-AS-LABELLED`)** — yield randomly selected eligible sentences that are free of `ERROR-FOUND` and `MISSING-PREMISE` defects when checked independently against `publication/2026-12/CLAIMS_REGISTER.md` and primary records.
- **`[NUMERICAL_OBSERVATION]`** *(command: `grep -v '^sealed_utc:' research/track-d/ready-rows-spotaudit-t1230-2578fc/PREREG.sha256.txt | shasum -a 256 -c -`; scope: pre-registration hash integrity)*:
  - `PREREG.md` (fixing population, span resolution, mechanical eligible-sentence extraction, seed `random.Random(20261230)`, replacement rule, verdict taxonomy, filter-outcome rules, and exact hypergeometric bound method) matches its recorded SHA-256 **`c46511906a9095a2f55937b5f2356aae8e9472a02fee2f000b45f3116cd40ad4`** in `PREREG.sha256.txt` (recorded timestamp `2026-12-30T10:18:19Z`) and was not modified in revision 1.
  - **Self-attestation disclosure (Review R6):** While the SHA-256 hash integrity of `PREREG.md` is mechanically verified from this workspace, the `sealed_utc` timestamp and the claim that `PREREG.md` was sealed before `select.py` ran or any sampled draft text was read are **self-attested** (verifiable only from commit history or harness logs at integration, not from a static snapshot without git history). Post-review adjudication refinements in revision 1 are documented separately in the dated non-blind addendum [`PREREG_ADDENDUM_R1.md`](PREREG_ADDENDUM_R1.md).

### 2.2 Pinned Input Verification (Start and End)

- **`[MODEL_ASSUMPTION]`** *(provenance premise; scope: snapshot authenticity)*: The four pinned input files are assumed authentic read-only snapshot inputs.
- **`[NUMERICAL_OBSERVATION]`** *(command: `bash sim/lab/ready_rows_spotaudit-t1230-2578fc/run_all.sh`; outputs: `data/lab/ready_rows_spotaudit-t1230-2578fc/inputs_sha256_start.txt` and `inputs_sha256_end.txt`; scope: the four pinned input files)*: All four pinned SHA-256 digests matched `TASK.json` at task start and remained byte-identical at task end (`cmp -s inputs_sha256_start.txt inputs_sha256_end.txt` exit 0):

| File | Pinned SHA-256 (Start = End) |
|---|---|
| `publication/2026-12/TECHNICAL_REPORT.md` | `2ae5bb61cb4373e117b9a3b21bbf1cb996e5230bd0e01bd553d12044edc1d6e1` |
| `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md` | `409aa61ac79daa5fe374360601d1918ba044e07171992c91e8d8930cb308250e` |
| `publication/2026-12/CLAIMS_REGISTER.md` | `602c821b49537f62d34b6d32cff70240246e8f9a378ba46c081ae1b16a88ac68` |
| `data/lab/readiness_matrix_successor-t1230-5670ee/matrix.csv` | `c05550abef652925a7e859bb7f92bfa788dc758a2dffb4b6d9418ff44a23f816` |

### 2.3 Selection Reproducibility and Population Check

- **`[NUMERICAL_OBSERVATION]`** *(command: `bash sim/lab/ready_rows_spotaudit-t1230-2578fc/run_all.sh` executing `sim/lab/ready_rows_spotaudit-t1230-2578fc/select.py` twice from clean state; output: `data/lab/ready_rows_spotaudit-t1230-2578fc/sample.csv`; scope: Python 3.14.8, seed `20261230`)*:
  - Population verified: $N_{\text{TR}} = 36$ TR READY rows (**32 `READY-WITH-DISCLOSED-LIMITATION` + 4 `READY-AS-LABELLED`**: `TR:187:3.10`, `TR:668:7.1`, `TR:751:7.9`, `TR:1044:11`) and $N_{\text{ART}} = 5$ ART READY rows (all 5 `READY-AS-LABELLED`). Every one of the 36 TR rows and 5 ART rows contained $\ge 1$ eligible sentence (`zero_eligible = 0` for both), so $N_{\text{pop}} = 36$ exactly and **0 `NO-ELIGIBLE-SENTENCE` replacements** occurred.
  - **Class coverage in the TR draw (Review R4):** Although all 36 TR READY rows (both classes) entered the sampling frame with equal probability, **0 of the 4 TR `READY-AS-LABELLED` rows** were drawn in the seeded 20-row sample (exact probability $\binom{32}{20}/\binom{36}{20} = 52/1683 \approx 3.09\%$); all 20 sampled TR rows carry `READY-WITH-DISCLOSED-LIMITATION`.
  - Two independent clean executions of `select.py` produced byte-identical CSVs (`cmp -s` exit 0; SHA-256 `6de28adb65995804beabbba9b00b3e82968c417fa5578b7dec9db09d28f2a493`), matching committed `sample.csv` byte for byte.

### 2.4 Verbatim Quote Verification and Discriminating Controls

- **`[NUMERICAL_OBSERVATION]`** *(command: `python3 -I -B sim/lab/ready_rows_spotaudit-t1230-2578fc/quote_check.py --self-test --report research/track-d/ready-rows-spotaudit-t1230-2578fc/REPORT.md research/track-d/ready-rows-spotaudit-t1230-2578fc/PREREG_ADDENDUM_R1.md`; scope: all 25 rows of `verdicts.csv`, `REPORT.md`, and `PREREG_ADDENDUM_R1.md`)*:
  - **25/25 units** matched `sample.csv` on `unit_id`, `doc`, `row_id`, `draft_locator`, and exact `sentence_sha256`.
  - **141/141 structured verbatim line-checked quotes** (25 draft quotes, 37 register quotes in `CLAIMS_REGISTER.md`, and 79 primary-record quotes across cited repository files) were machine-verified to occur verbatim on their exact single cited `path:line`.
  - **4/4 proposed wordings** (`TR-03`, `ART-02`, `ART-04`, `ART-05`) were machine-verified to be strictly insertion-only relative to `old_text` (`difflib.SequenceMatcher` opcodes strictly in `{'equal', 'insert'}`).
  - **Inline prose and rationale locator check (Review R3):** Every explicit inline quoted locator of the form `` `path:line`: `"quote"` `` in `REPORT.md` and `PREREG_ADDENDUM_R1.md` was machine-verified verbatim, and every full `path:line` reference appearing in `verdicts.csv` `rationale`, `REPORT.md`, and `PREREG_ADDENDUM_R1.md` was checked for file existence and line-range validity. Unquoted contextual short `:line` cross-references inside `rationale` are not semantically quote-checked by the script (they were audited manually in r1).
  - **Discriminating negative controls (`--self-test`):** mutating one primary quote in memory and deleting one character from a `proposed_wording` were both rejected by `quote_check.py` (`SELF-TEST PASSED`).
- **`[NUMERICAL_OBSERVATION]`** *(command: `python3 -I -B sim/lab/ready_rows_spotaudit-t1230-2578fc/bound.py --self-test`; scope: exact hypergeometric upper bound and outcome partition)*:
  - Verified exact analytic benchmark $k=0, N=36, n=20 \Rightarrow K_{\text{upper}} = 3$ ($P(X=0 \mid K=3) = 4/51 = 3360/42840 > 0.05$, $P(X=0 \mid K=4) = 52/1683 = 43680/1413720 \le 0.05$).
  - Verified exact uniform coverage $P(K \le K_{\text{upper}}(X) \mid K) \ge 19/20 = 0.95$ over all $K \in \{0, 1, \dots, 36\}$ using exact rational arithmetic (`fractions.Fraction` + `math.comb`).
  - Verified all filter-outcome decision boundaries for both `TR` and `ART`.

---

## 3. Per-Unit Verdict Table (All 25 Sampled Units)

`[DERIVATION]` *(premises: each unit's verbatim draft line, cited `CLAIMS_REGISTER.md` lines, and primary-record lines verified in `data/lab/ready_rows_spotaudit-t1230-2578fc/verdicts.csv`; scope: the 25 selected sentences only)*. Full verbatim quotes, rationales, and proposed minimal insertion-only wordings are recorded in [`verdicts.csv`](../../../data/lab/ready_rows_spotaudit-t1230-2578fc/verdicts.csv).

| Unit | Doc | Row ID | Readiness Class | Draft Line | Verdict | Register Locator(s) (`CLAIMS_REGISTER.md`) | Primary Record Locator(s) | Prev. Audited |
|---|---|---|---|---|---|---|---|---|
| `TR-01` | TR | `TR:456:4.8` | `READY-WITH-DISCLOSED-LIMITATION` | `TECHNICAL_REPORT.md:465` | `CONSISTENT` | `:699`, `:714` | `data/lab/b6d/stage2b/posthoc.txt:7`; `verdict.csv:28,31,34`; `REPORT_STAGE2B.md:168` | yes (`d2_foundation_xverify-t1224-7274e3/units.csv:95`) |
| `TR-02` | TR | `TR:503:4.12` | `READY-WITH-DISCLOSED-LIMITATION` | `TECHNICAL_REPORT.md:506` | `CONSISTENT` | `:507`, `:893` | `C1-virial-identity/AUDIT.md:680,684,688`; `t1129-f80d09/r2-antigravity-inv62.json:38,94` | yes (`d2_s4c1a_xverify_t1219-0062fc/statements.csv:10`) |
| `TR-03` | TR | `TR:36:3` | `READY-WITH-DISCLOSED-LIMITATION` | `TECHNICAL_REPORT.md:40` | **`ERROR-FOUND`** *(borderline vs `NEEDS-REWORDING`)* | `:7` | `publication/2026-12/README.md:13` | no |
| `TR-04` | TR | `TR:656:6.7` | `READY-WITH-DISCLOSED-LIMITATION` | `TECHNICAL_REPORT.md:658` | `CONSISTENT` | `:738` | `data/lab/d2_report/section6/consistency.csv:9,15`; `Faza_E2…md:39` | no |
| `TR-05` | TR | `TR:760:7.10` | `READY-WITH-DISCLOSED-LIMITATION` | `TECHNICAL_REPORT.md:763` | `CONSISTENT` | `:420`, `:606` | `MODEL_ASSUMPTIONS_AND_NEUTRALITY.md:16`; `B4s-linear-spectral/REPORT.md:229,230` | yes (`d2_s7rest_xverify_t1221-0513dd/statements.csv:11`) |
| `TR-06` | TR | `TR:524:4.15` | `READY-WITH-DISCLOSED-LIMITATION` | `TECHNICAL_REPORT.md:527` | `CONSISTENT` | `:528` | `C1-virial-identity/AUDIT.md:110` | yes (`d2_s4c1a_xverify_t1219-0062fc/statements.csv:22`) |
| `TR-07` | TR | `TR:147:3.7` | `READY-WITH-DISCLOSED-LIMITATION` | `TECHNICAL_REPORT.md:149` | `CONSISTENT` | `:492` | `B2_MFLS_BRANCH_CRITERIA.md:110,372,538` | yes (`d2_foundation_xverify-t1224-7274e3/units.csv:29`) |
| `TR-08` | TR | `TR:220:3` | `READY-WITH-DISCLOSED-LIMITATION` | `TECHNICAL_REPORT.md:222` | `CONSISTENT` | `:186` | `docs/lab/D2_R7_REPORT.md:3`; `t1213-ad4e72/r0-claude-inv273.json:4,6,11` | no |
| `TR-09` | TR | `TR:733:7.7` | `READY-WITH-DISCLOSED-LIMITATION` | `TECHNICAL_REPORT.md:735` | `CONSISTENT` | `:624` | `B4s-linear-spectral/REPORT.md:290,505`; `MODEL_ASSUMPTIONS_AND_NEUTRALITY.md:52` | yes (`d2_foundation_xverify-t1224-7274e3/units.csv:96`) |
| `TR-10` | TR | `TR:618:6.3` | `READY-WITH-DISCLOSED-LIMITATION` | `TECHNICAL_REPORT.md:620` | `CONSISTENT` | `:65`, `:729` | `e2_xverify_t1222-755f26/README.md:1`; `runs.json:21`; `cmp_files.txt:2,11`; `REPORT.md:9` | no |
| `TR-11` | TR | `TR:662:7` | `READY-WITH-DISCLOSED-LIMITATION` | `TECHNICAL_REPORT.md:666` | `CONSISTENT` | `:420`, `:433` | `TECHNICAL_REPORT.md:27,662`; `MILESTONE_ASSESSMENT_2026-12-12.md:314` | no |
| `TR-12` | TR | `TR:610:6.2` | `READY-WITH-DISCLOSED-LIMITATION` | `TECHNICAL_REPORT.md:614` | `CONSISTENT` | `:727` | `C1-novelty-matrix/NOVELTY_MATRIX.md:161,382,441` | no |
| `TR-13` | TR | `TR:54:3.2` | `READY-WITH-DISCLOSED-LIMITATION` | `TECHNICAL_REPORT.md:65` | `CONSISTENT` | `:611`, `:990` | `B1/REPORT.md:68`; `B2…md:57`; `B4s/REPORT.md:289`; `B4S_CONSISTENCY_AUDIT.md:162` | yes (`d2_foundation_xverify-t1224-7274e3/units.csv:15`) |
| `TR-14` | TR | `TR:490:4.10` | `READY-WITH-DISCLOSED-LIMITATION` | `TECHNICAL_REPORT.md:492` | `CONSISTENT` | `:504`, `:1146` | `C1-virial-identity/AUDIT.md:98,108,111,224,248` | yes (`d2_s4c1a_xverify_t1219-0062fc/statements.csv:2`) |
| `TR-15` | TR | `TR:43:3.1` | `READY-WITH-DISCLOSED-LIMITATION` | `TECHNICAL_REPORT.md:49` | `CONSISTENT` | `:453` | `B1-e7-reproduction/REPORT.md:26`; `TECHNICAL_REPORT.md:45,46` | yes (`d2_foundation_xverify-t1224-7274e3/units.csv:6`) |
| `TR-16` | TR | `TR:553:4.18` | `READY-WITH-DISCLOSED-LIMITATION` | `TECHNICAL_REPORT.md:556` | `CONSISTENT` | `:523`, `:903` | `C1-virial-identity/AUDIT.md:826` | yes (`d2_s4c1a_xverify_t1219-0062fc/statements.csv:38`) |
| `TR-17` | TR | `TR:22:Outline (to be filled by lab task D2)` | `READY-WITH-DISCLOSED-LIMITATION` | `TECHNICAL_REPORT.md:27` | `CONSISTENT` | `:749`, `:420` | `MILESTONE_ASSESSMENT_2026-12-12.md:314`; `daily-reports/2026-11-29…md:154,155` | no |
| `TR-18` | TR | `TR:639:6.5` | `READY-WITH-DISCLOSED-LIMITATION` | `TECHNICAL_REPORT.md:647` | `CONSISTENT` | `:737`, `:733` | `sim/e2_poisson_causal_network.cpp:181`; `consistency.csv:9,11`; `e2_xverify/findings.csv:6` | no |
| `TR-19` | TR | `TR:484:4` | `READY-WITH-DISCLOSED-LIMITATION` | `TECHNICAL_REPORT.md:486` | `CONSISTENT` | `:265` | `daily-reports/2026-12-11…md:249`; `t1211-37357c/r0-antigravity-inv218.json:5,10` | no |
| `TR-20` | TR | `TR:347:4.1` | `READY-WITH-DISCLOSED-LIMITATION` | `TECHNICAL_REPORT.md:364` | `CONSISTENT` | `:555`, `:1384` | `B6-derived-vs-assumed/AUDIT.md:287,296`; `B6/xverify/VERIFICATION.md:22` | yes (`d2_foundation_xverify-t1224-7274e3/units.csv:78`) |
| `ART-01` | ART | `ART:11:1` | `READY-AS-LABELLED` | `POPULAR_SCIENCE_ARTICLE.md:15` | `CONSISTENT` | `:420` | `MODEL_ASSUMPTIONS_AND_NEUTRALITY.md:24` | yes (`d3_article_n3audit-t1223-e46c1c/verdicts.csv:17`) |
| `ART-02` | ART | `ART:123:10` | `READY-AS-LABELLED` | `POPULAR_SCIENCE_ARTICLE.md:125` | **`MISSING-PREMISE`** *(r1; `PREREG_ADDENDUM_R1.md`)* | `:117`, `:754`, `:997`, `:1133` | `POPULAR_SCIENCE_ARTICLE.md:65,23` | yes (`d3_article_n3audit-t1223-e46c1c/verdicts.csv:231`) |
| `ART-03` | ART | `ART:21:2` | `READY-AS-LABELLED` | `POPULAR_SCIENCE_ARTICLE.md:25` | `CONSISTENT` | `:420` | `Hipoteza_dinamickog_prostora…md:50` | yes (`d3_article_n3audit-t1223-e46c1c/verdicts.csv:32`) |
| `ART-04` | ART | `ART:95:8` | `READY-AS-LABELLED` | `POPULAR_SCIENCE_ARTICLE.md:99` | **`ERROR-FOUND`** | `:7` | `publication/2026-12/README.md:13` | yes (`d3_article_n3audit-t1223-e46c1c/verdicts.csv:197`) |
| `ART-05` | ART | `ART:preamble` | `READY-AS-LABELLED` | `POPULAR_SCIENCE_ARTICLE.md:9` | **`ERROR-FOUND`** | `:1532` | `D3_R4_REPORT.md:110`; `D3_R5_REPORT.md:3,48`; `D3_R6_REPORT.md:3,22`; `POPULAR_SCIENCE_ARTICLE.md:67,71` | yes (`d3_article_n3audit-t1223-e46c1c/verdicts.csv:8`, pre-r4 text) |

---

## 4. Detailed Findings for All Defective (`ERROR-FOUND` and `MISSING-PREMISE`) Units

`[DERIVATION]` *(premises: exact verbatim quotes verified by `quote_check.py`; scope: the four defective draft sentences only; proposed minimal insertion-only wordings are advisory only and are NOT applied)*.

### 4.1 `TR-03` — `TECHNICAL_REPORT.md:40` (`TR:36:3`) — `ERROR-FOUND` (Source-Attribution Error; Borderline vs `NEEDS-REWORDING`)

- **Verbatim old text:**
  > ``*Editorial:* Article eligibility follows `publication/2026-12/README.md`: an article sentence needs a cited entry at `REVIEWED-SAME-PROVIDER` or better, a headline needs `REVIEWED-CROSS-PROVIDER`, and every `[unreg: …]` statement is not yet eligible for the article.``
- **Source-attribution error (cited source lacks the headline-tier clause):**
  - The sentence's normative rule matches `publication/2026-12/CLAIMS_REGISTER.md:7` verbatim:
    > ``- An article claim needs at least `REVIEWED-SAME-PROVIDER`. A *headline* claim (abstract, title, conclusions) needs `REVIEWED-CROSS-PROVIDER`.``
  - `publication/2026-12/README.md` (13 lines) does **not** contradict any of the three clauses. Its rule (`publication/2026-12/README.md:13`) reads:
    > ``**Rule:** an article sentence that makes a substantive claim must cite a `CLAIMS_REGISTER` ID whose status is at least `REVIEWED`. Claims that are only `UNREVIEWED` may appear in drafts but must be marked, and are removed before release.``
  - Clause 1 (body $\ge$ `REVIEWED-SAME-PROVIDER`) is compatible with `README.md:13` because no status is literally `REVIEWED` (`REVIEWED-SAME-PROVIDER` is the lowest qualifying status), and clause 3 (`[unreg: …]` ineligible) follows from `README.md:13` because unregistered statements lack a `CLAIMS_REGISTER` ID.
  - Only **clause 2** (that a *headline* needs `REVIEWED-CROSS-PROVIDER`) is absent from `README.md` — it is stated only in `publication/2026-12/CLAIMS_REGISTER.md:7`.
- **Adjudication note (`PREREG_ADDENDUM_R1.md` §1):** Retained as `ERROR-FOUND` under `PREREG.md` §6 (*"claim unsupported/refuted by primary evidence"* — attributing the headline-tier clause to `README.md`), while noting it is genuinely borderline against `NEEDS-REWORDING` (*"editorial slippage relative to the register or primary record"*). Sensitivity to the `NEEDS-REWORDING` reading is reported in §§1 and 5 and in `outcome.txt` / `bound.txt`.
- **Proposed minimal insertion-only wording (advisory, not applied):**
  > ``*Editorial:* Article eligibility follows `publication/2026-12/README.md` and `publication/2026-12/CLAIMS_REGISTER.md` (which states the two-tier review rule, with unregistered statements ineligible because they lack a register ID): an article sentence needs a cited entry at `REVIEWED-SAME-PROVIDER` or better, a headline needs `REVIEWED-CROSS-PROVIDER`, and every `[unreg: …]` statement is not yet eligible for the article.``

### 4.2 `ART-02` — `POPULAR_SCIENCE_ARTICLE.md:125` (`ART:123:10`) — `MISSING-PREMISE` (Reclassified from `ERROR-FOUND` in r1; `PREREG_ADDENDUM_R1.md` §2)

- **Verbatim old text:**
  > `The repository holds the code, the data, the pre-registrations, the review records and the claims register behind every tagged sentence in this article [PROVENANCE: publication/2026-12/CLAIMS_REGISTER.md].`
- **Omitted material qualifications (verified in its own cited provenance file `CLAIMS_REGISTER.md` and in the article):**
  1. **Withheld review texts (`review: null`):** Accepting review-record JSON files exist in the repository, so `"holds ... the review records"` is not flatly contradicted, *but* their review texts are withheld so claim-level coverage cannot be inspected for article-cited families B1 (`publication/2026-12/CLAIMS_REGISTER.md:754`: ``"Its review text is **withheld** (`review: null`), so claim-level coverage cannot be checked"``), B6d stage 2a (`publication/2026-12/CLAIMS_REGISTER.md:997`: ``"the accepting cross-provider record `t1210-ec4131/r3-antigravity-inv178.json` exists, but its review text is **withheld**"``), and C1N (`publication/2026-12/CLAIMS_REGISTER.md:117`: ``"It has no `claim_dispositions`, and its review text is withheld."``).
  2. **No accepting review record matching cited revision:** For B6d stage 2d r2 (cited on `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md:65` as `"[reg-unrev: B6D-30, B6D-31]"` etc.), `publication/2026-12/CLAIMS_REGISTER.md:1133`: ``"B6D-29 … B6D-37 (stage `2d`) stay `UNREVIEWED`, and this is **blocking**: `REPORT_STAGE2D.md:3` labels the report revision r2, while the only record of task t1212-999423 is `r0-antigravity-inv246.json` (revision 0)."``
  3. **Unresolved reference placeholders:** Ten tagged sentences in the article carry `[ESTABLISHED: ref needed]` placeholders (e.g., `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md:23`: `"[ESTABLISHED: ref needed]"`; 10 occurrences across lines 23, 25, 31, 39, 51, 67).
  - *(Note: Two r0 arguments — the workspace-absent J1.1 submission note at `CLAIMS_REGISTER.md:749`, which describes the sanitized workspace rather than the repository, and an unlocated pre-registration claim — were withdrawn in revision 1; see `PREREG_ADDENDUM_R1.md` §2.)*
- **Proposed minimal insertion-only wording (advisory, not applied):**
  > `The repository holds the code, the data, the pre-registrations, the review records (with withheld review texts and unreviewed or revision-mismatched revisions noted in the register) and the claims register behind every tagged sentence in this article (with remaining reference placeholders marked) [PROVENANCE: publication/2026-12/CLAIMS_REGISTER.md].`

### 4.3 `ART-04` — `POPULAR_SCIENCE_ARTICLE.md:99` (`ART:95:8`) — `ERROR-FOUND`

- **Verbatim old text:**
  > `A claim reviewed only by an agent from the same provider may appear in an article body, while a headline claim needs a reviewer from a different provider [PROVENANCE: publication/2026-12/README.md].`
- **Source-attribution error (sole cited provenance target omits the sentence's sole proposition):**
  - Unlike `TR-03` (which includes two clauses compatible with `README.md:13`), `ART-04`'s **sole** proposition is the two-tier same-provider-body vs cross-provider-headline split, and its **sole** provenance tag is `[PROVENANCE: publication/2026-12/README.md]`. The 13-line `README.md` (`publication/2026-12/README.md:13`) states only ``"at least `REVIEWED`"`` and mentions neither same-provider/cross-provider review nor headline claims; that two-tier rule resides in `publication/2026-12/CLAIMS_REGISTER.md:7` (and is enforced by `sim/lab/d3_article/README.md:28`).
- **Proposed minimal insertion-only wording (advisory, not applied):**
  > `A claim reviewed only by an agent from the same provider may appear in an article body, while a headline claim needs a reviewer from a different provider [PROVENANCE: publication/2026-12/README.md] [PROVENANCE: publication/2026-12/CLAIMS_REGISTER.md].`

### 4.4 `ART-05` — `POPULAR_SCIENCE_ARTICLE.md:9` (`ART:preamble`) — `ERROR-FOUND`

- **Verbatim old text:**
  > `*Editorial:* PROVISIONAL DRAFT (task D3 r4, 2026-12-23, a correction-only closure of the three AMBIGUOUS findings of audit t1223-e46c1c; earlier revisions D3 r3, 2026-12-17, and D3 r2, 2026-12-14, the latter a correction of the D3 r1 draft of 2026-12-11 to the then-current register; author: Claude, research-author role).`
- **Primary-source contradiction (stale revision banner):**
  - The post-D3-r4 article had SHA-256 `13eb381e710cce1925d745a73c73c1cd02bbb6ae8a1d2257d68ca6303fe3f210` (`docs/lab/D3_R4_REPORT.md:110`).
  - The current snapshot (`409aa61a...`) already contains **two subsequent applied revisions** that the preamble banner fails to disclose:
    1. **D3 r5 / C2 r2** (task `t1227-f299fd`, 2026-12-27; `docs/lab/D3_R5_REPORT.md:3`, `:48`): resolved P12 (`[ESTABLISHED: Deser1970]` on `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md:67`), reworded P07 (`LPS2018`) and P08 (Laue symmetry).
    2. **D3 r6** (task `t1228-9fb17b`, 2026-12-28; `docs/lab/D3_R6_REPORT.md:3`, `:22`; `publication/2026-12/CLAIMS_REGISTER.md:1532`): rewrote sentences 1–2 of `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md:71`.
- **Proposed minimal insertion-only wording (advisory, not applied):**
  > `*Editorial:* PROVISIONAL DRAFT (subsequently edited by D3 r6, 2026-12-28, task t1228-9fb17b, and D3 r5 / C2 r2, 2026-12-27, task t1227-f299fd; banner last updated at task D3 r4, 2026-12-23, a correction-only closure of the three AMBIGUOUS findings of audit t1223-e46c1c; earlier revisions D3 r3, 2026-12-17, and D3 r2, 2026-12-14, the latter a correction of the D3 r1 draft of 2026-12-11 to the then-current register; author: Claude, research-author role).`

---

## 5. Pre-Registered Filter Outcomes, Sensitivity, and Finite-Population 95% Upper Bound

`[NUMERICAL_OBSERVATION]` *(command: `python3 -I -B sim/lab/ready_rows_spotaudit-t1230-2578fc/bound.py --self-test`; outputs: `data/lab/ready_rows_spotaudit-t1230-2578fc/outcome.txt`, `data/lab/ready_rows_spotaudit-t1230-2578fc/bound.txt`; scope: bookkeeping reliability of the 2026-12-30 readiness matrix `READY` rows only)*:

| Document | Population $N$ | Sample $n$ | `CONSISTENT` | `NEEDS-REWORDING` | `MISSING-PREMISE` | `ERROR-FOUND` | `NOT-DETERMINED` | Defective $k$ | Pre-Registered Outcome |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **TR** (32 `READY-WITH-DISCLOSED-LIMITATION` + 4 `READY-AS-LABELLED`) | 36 | 20 *(all 20 `RWDL`)* | 19 | 0 | 0 | 1 | 0 | 1 (5.00%) | **`FILTER-UNDERMINED`** |
| **TR — sensitivity** *(if `TR-03` = `NEEDS-REWORDING`)* | 36 | 20 *(all 20 `RWDL`)* | 19 | 1 | 0 | 0 | 0 | 0 (0.00%) | **`FILTER-SUPPORTED`** |
| **ART** (5 `READY-AS-LABELLED`) | 5 | 5 (census) | 2 | 0 | 1 | 2 | 0 | 3 (60.00%) | **`FILTER-UNDERMINED`** |

- **Estimand (TR):** $K$ (and proportion $p = K / 36$) = the number (proportion) of TR READY rows among the $N = 36$ eligible TR READY rows (32 `READY-WITH-DISCLOSED-LIMITATION` + 4 `READY-AS-LABELLED`) **whose randomly chosen eligible sentence is `DEFECTIVE`** (`ERROR-FOUND` or `MISSING-PREMISE`).
- **Exact one-sided 95% hypergeometric upper bound (TR, $\alpha = 0.05$):**
  - **Primary ($k = 1$, `TR-03` = `ERROR-FOUND`):**
    $$P(X \le 1 \mid N = 36,\; K = 5,\; n = 20) = \frac{\binom{5}{0}\binom{31}{20} + \binom{5}{1}\binom{31}{19}}{\binom{36}{20}} = \frac{182}{1683} \approx 0.10814023 > 0.05,$$
    $$P(X \le 1 \mid N = 36,\; K = 6,\; n = 20) = \frac{\binom{6}{0}\binom{30}{20} + \binom{6}{1}\binom{30}{19}}{\binom{36}{20}} = \frac{1703}{34782} \approx 0.04896211 \le 0.05.$$
    Therefore **$K_{\text{upper}} = 5 / 36$ ($13.89\%$)** (exact uniform coverage $\ge 95\%$ for every $K \in \{0, \dots, 36\}$).
  - **Sensitivity ($k = 0$, if borderline `TR-03` is read as `NEEDS-REWORDING`; `PREREG_ADDENDUM_R1.md` §1):**
    $$P(X = 0 \mid N = 36,\; K = 3,\; n = 20) = \frac{\binom{33}{20}}{\binom{36}{20}} = \frac{4}{51} \approx 0.07843137 > 0.05,$$
    $$P(X = 0 \mid N = 36,\; K = 4,\; n = 20) = \frac{\binom{32}{20}}{\binom{36}{20}} = \frac{52}{1683} \approx 0.03089721 \le 0.05.$$
    Under that reading, TR becomes **`FILTER-SUPPORTED`** with **$K_{\text{upper}} = 3 / 36$ ($8.33\%$)**.
- **ART:** All $N = 5$ ART `READY-AS-LABELLED` rows were audited (a census of rows, with 1 eligible sentence sampled per row), giving an exact observed count of **$3 / 5$ ($60.00\%$)** defective rows (**2 `ERROR-FOUND`**, **1 `MISSING-PREMISE`**; no between-row sampling uncertainty, though within-row sentence sampling remains for multi-sentence rows). Even if `ART-02` (`MISSING-PREMISE`) were excluded, the remaining 2 `ERROR-FOUND` rows (`ART-04`, `ART-05`; $2/5 = 40.00\%$) — and `ART-05` alone — still yield **`FILTER-UNDERMINED`**.

---

## 6. Limitations, Post-Hoc Breakdown, and Open Questions

- **`[DERIVATION]` (Post-hoc descriptive counts only; does not modify the pre-registered outcomes; scope: the 25 audited units):**
  - Partitioning the 20 TR units post hoc into **scientific-content units** (14 units: `TR-01`, `TR-02`, `TR-04`, `TR-06`, `TR-07`, `TR-09`, `TR-10`, `TR-12`, `TR-13`, `TR-14`, `TR-15`, `TR-16`, `TR-18`, `TR-20`) and **editorial / outline / N3-scope units** (6 units: `TR-03`, `TR-05`, `TR-08`, `TR-11`, `TR-17`, `TR-19`) yields **0/14** defective scientific-content TR units and **1/6** defective editorial TR units (`TR-03`; or **0/6** under the `NEEDS-REWORDING` reading).
  - All 5 ART READY rows (`ART:preamble`, `ART:11:1`, `ART:21:2`, `ART:95:8`, `ART:123:10`) yielded editorial or `[PROVENANCE: ...]` sentences, with **3/5** defective (2 `ERROR-FOUND`, 1 `MISSING-PREMISE`).
- **`[HYPOTHESIS]` (Untested post-hoc causal mechanism; scope: the 2026-12-30 readiness-matrix bookkeeping workflow only, N3):**
  - Because `sim/lab/d3_article/README.md:33`: `"the path exists in the repository"` checks only path existence for `[PROVENANCE: ...]` tags (not content fidelity) and prior text audits focused on `[reg: ...]` claims and N3 framing rather than provenance-file verification or editorial-banner freshness, editorial and `[PROVENANCE: ...]` rows may be systematically under-checked relative to scientific-content rows in the readiness matrix's `READY` roll-up. This causal mechanism is inferred post hoc from small counts (with TR contributing only 1 borderline unit) and was not experimentally tested.
- **`[MODEL_ASSUMPTION]` (Methodological limitations):**
  1. *Single-sentence-per-row sampling:* One eligible sentence was sampled uniformly from each row. A row that passed on its drawn sentence could still contain an unsampled defective sentence; conversely, the hypergeometric bound estimates the finite-population count of rows whose randomly drawn eligible sentence is defective.
  2. *Unsampled TR `READY-AS-LABELLED` stratum (Review R4):* All 4 TR `READY-AS-LABELLED` rows (`TR:187:3.10`, `TR:668:7.1`, `TR:751:7.9`, `TR:1044:11`) fell outside the seeded 20-row TR sample ($\binom{32}{20}/\binom{36}{20} = 52/1683 \approx 3.09\%$). While the population-level hypergeometric bound remains exact for the 36-row TR READY population as a whole, the sample provides no direct observation of the 4 TR `READY-AS-LABELLED` rows specifically.
  3. *Non-blindness:* The auditor searched committed audit CSVs to populate `previously_audited` (`11/20` TR units and `5/5` ART units were listed in prior audit CSVs; notably, all 3 defective ART units had been marked `OK` by the N3 neutrality audit `d3_article_n3audit-t1223-e46c1c`).
  4. *Editorial/outline rows in the READY population:* The readiness matrix classified `TR:22:Outline (to be filled by lab task D2)` and several pure editorial header rows as `READY-WITH-DISCLOSED-LIMITATION`, diluting the scientific-content fraction of the TR READY population.
- **`[OPEN_QUESTION]`:**
  1. Whether narrowing the readiness matrix's `READY` filter to require content-checked `[PROVENANCE: ...]` verification and fresh editorial revision banners — and excluding undrafted outline rows — would eliminate the observed failure mode.
  2. Whether any unsampled sentence inside the 16 unaudited TR READY rows (including the 4 unsampled TR `READY-AS-LABELLED` rows) or inside multi-sentence audited rows carries a scientific-content or `MISSING-PREMISE` defect.

---

## 7. Model-Assumptions / Bookkeeping Register (Neutrality Standard §3)

### Model assumptions register — Readiness-matrix READY-class spot audit (`sim/lab/ready_rows_spotaudit-t1230-2578fc/`)

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | None (bookkeeping and provenance audit of provisional draft text; introduces no physical model or axiom). | `NOT APPLICABLE` | `PREREG.md` §1 |
| Mathematical model | Exact finite-population hypergeometric sampling without replacement ($\text{Hypergeom}(N=36, K, n=20)$) for TR (32 `READY-WITH-DISCLOSED-LIMITATION` + 4 `READY-AS-LABELLED`); row-level census ($N=n=5$) for ART (`READY-AS-LABELLED`); exact one-sided 95% upper confidence bound via exact binomial coefficients (`math.comb`). | `IMPOSED` (pre-registered statistical model) + `DERIVED` (exact tail probabilities and coverage) | `PREREG.md` §§7–8; `bound.py` |
| Discretization | Sentence-level splitting of row line spans (`[line_start, line_end]` from `matrix.csv`) on `(?<=[.?!]) (?=[A-Z])` and line ends, keeping table rows intact. | `COMPUTATIONAL` | `PREREG.md` §4; `select.py` |
| Regulator / cutoff | Eligibility filter (register ID or ASCII digit; $\ge 3$ non-locator alphabetic words); exact level $\alpha = 0.05 = 1/20$. | `IMPOSED` (pre-registered protocol) | `PREREG.md` §§4, 8 |
| Boundary conditions | Read-only snapshot inputs pinned by SHA-256; closed repository snapshot without network/GitHub access. | `IMPOSED` (snapshot boundary) | `inputs_sha256_start.txt` |
| Other numerical choices | Python 3.14.8 `random.Random(20261230)` (Mersenne Twister); exact integer/rational arithmetic (`math.comb`, `fractions.Fraction`) in `bound.py`; UTF-8 verbatim substring check and `difflib` insertion-only check in `quote_check.py`. | `COMPUTATIONAL` | `select.py`, `quote_check.py`, `bound.py` |
| Excitation ladder X0–X5 | X0: N/A · X1: N/A · X2: N/A · X3: N/A · X4: N/A · X5: N/A (no physical excitation modelled). | `NOT APPLICABLE` | `PREREG.md` §1 |
| Geometric facets | dimensionality: N/A · topology: N/A · adjacency: N/A · background: N/A · effective metric: N/A. | `NOT APPLICABLE` | `PREREG.md` §1 |
| Result type | Bookkeeping reliability audit (seeded spot check + exact finite-population upper bound). | `DERIVED` + `NUMERICAL_OBSERVATION` | `outcome.txt`, `bound.txt` |
| Scope sentence (N3) | "This result holds only for the bookkeeping reliability of the 36 TR READY rows (32 `READY-WITH-DISCLOSED-LIMITATION` + 4 `READY-AS-LABELLED`; 0 of 4 `READY-AS-LABELLED` drawn) and 5 ART `READY-AS-LABELLED` rows of `data/lab/readiness_matrix_successor-t1230-5670ee/matrix.csv` against the pinned 2026-12-30 snapshot of `TECHNICAL_REPORT.md`, `POPULAR_SCIENCE_ARTICLE.md`, `CLAIMS_REGISTER.md`, and cited primary records; it says nothing about physics, M-FLS, any model class, or the foundational Dynamic-Space Hypothesis." | `IMPOSED` (N3 scope) | `PREREG.md` §1 |

---

## 8. Reproduction Commands and Repository Checks

- **`[NUMERICAL_OBSERVATION]`** *(full audit pipeline; scope: all files under `scope_paths`)*:
  ```bash
  bash sim/lab/ready_rows_spotaudit-t1230-2578fc/run_all.sh
  ```
  Re-verifies `PREREG.sha256.txt`, runs `select.py` twice cleanly into `$LAB_SCRATCH` and byte-compares both outputs against committed `sample.csv`, runs `quote_check.py --self-test --report research/track-d/ready-rows-spotaudit-t1230-2578fc/REPORT.md research/track-d/ready-rows-spotaudit-t1230-2578fc/PREREG_ADDENDUM_R1.md` (25/25 units, 141/141 structured verbatim quotes, 4/4 insertion-only wordings, inline prose quotes & full path:line range checks, plus both negative controls), runs `bound.py --self-test` (regenerating `outcome.txt` and `bound.txt` + exact coverage self-test), and confirms `inputs_sha256_start.txt` == `inputs_sha256_end.txt`.
- **`[NUMERICAL_OBSERVATION]`** *(repository checks run in a scratch copy of unmodified `Makefile` and C++ sources so no binaries were written into `sim/`; scope: repository regression and replay suites)*:
  - `make verify`: `SUMMARY: 30 passed, 0 failed`
  - `make replay-check`: `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`; `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed`; `[PASS] --self-test-fail exited with status 1 on single-field boundary corruption (1/82 failed) as required.`
  - Toolchain: `Apple clang version 21.0.0 (clang-2100.3.34.2)`, `Python 3.14.8`
