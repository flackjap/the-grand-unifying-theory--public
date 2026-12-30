# Pre-Registration: Independent Seeded Spot Audit of READY-Classified Draft Text (Task `t1230-2578fc`)

> **Status:** Sealed prior to reading any sampled draft text or executing the selection script.
> **Task ID:** `t1230-2578fc` (Track D — bookkeeping & verification audit)
> **Auditor:** Independent cross-provider agent (Antigravity), checking Claude-authored readiness matrix (`t1230-5670ee`) and provisional drafts against `CLAIMS_REGISTER.md` and primary repository records.
> **Disclosure:** The auditor is cross-provider relative to the readiness matrix and drafts, but is **not blind** to earlier audit records in the repository, which are consulted only after verdicts are anchored to primary evidence (and used to populate the descriptive `previously_audited` flag).

---

## 1. Research Question

Does the 2026-12-30 readiness matrix (`data/lab/readiness_matrix_successor-t1230-5670ee/matrix.csv`, task `t1230-5670ee`) reliably filter provisional draft sections classified as `READY-WITH-DISCLOSED-LIMITATION` or `READY-AS-LABELLED` so that randomly drawn substantive sentences from those sections are free of `ERROR-FOUND` and `MISSING-PREMISE` defects when checked independently against `publication/2026-12/CLAIMS_REGISTER.md` and primary records?

**Scope restriction (Neutrality Standard N3):** This audit evaluates **bookkeeping reliability only**. Its outcome says nothing about physics, M-FLS stability, any physical model class, or the foundational Dynamic-Space Hypothesis. It changes no review status and modifies no draft, register, matrix, or prior audit record.

---

## 2. Pinned Input Files (Read-Only)

Verified at start before pre-registration sealing (recorded in `data/lab/ready_rows_spotaudit-t1230-2578fc/inputs_sha256_start.txt`) and re-verified at completion (`inputs_sha256_end.txt`):

| File | Pinned SHA-256 |
|---|---|
| `publication/2026-12/TECHNICAL_REPORT.md` | `2ae5bb61cb4373e117b9a3b21bbf1cb996e5230bd0e01bd553d12044edc1d6e1` |
| `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md` | `409aa61ac79daa5fe374360601d1918ba044e07171992c91e8d8930cb308250e` |
| `publication/2026-12/CLAIMS_REGISTER.md` | `602c821b49537f62d34b6d32cff70240246e8f9a378ba46c081ae1b16a88ac68` |
| `data/lab/readiness_matrix_successor-t1230-5670ee/matrix.csv` | `c05550abef652925a7e859bb7f92bfa788dc758a2dffb4b6d9418ff44a23f816` |

---

## 3. Population and Span Definition

1. **CSV parsing:** Parse `data/lab/readiness_matrix_successor-t1230-5670ee/matrix.csv` with Python's standard `csv.DictReader` (handling quoted commas).
2. **Population inclusion:** Select all rows satisfying both:
   - `readiness_class` $\in \{\text{READY-WITH-DISCLOSED-LIMITATION},\; \text{READY-AS-LABELLED}\}$, and
   - `doc` $\in \{\text{TR},\; \text{ART}\}$.
   - Expected population sizes: $N_{\text{TR}} = 36$ rows (`doc == "TR"`) and $N_{\text{ART}} = 5$ rows (`doc == "ART"`). Any discrepancy with these counts is recorded immediately and halts before adjudication.
3. **Row text span:** Each row's text span in its `path` document is the 1-indexed inclusive line range `[line_start, line_end]`.
   - `line_start` is parsed as a positive integer.
   - If `line_end` is missing, empty, or non-numeric (fails integer parsing or `< line_start`), `line_end` is defined as `(next_line_start - 1)`, where `next_line_start` is the smallest `line_start` strictly greater than the current row's `line_start` among **all** rows of `matrix.csv` with the same `doc`. If no such subsequent row exists in that document, `line_end` is the final line number of the document.

---

## 4. Mechanical Eligible-Sentence Extraction Rule

For a given row span `[line_start, line_end]` in its document (read as UTF-8, line endings `\r\n` / `\n` stripped):

1. **Line-level exclusions:** Iterate 1-indexed line `L` from `line_start` to `line_end`. Skip line `L` if any of the following hold:
   - Blank or whitespace-only (`line.strip() == ""`).
   - Markdown heading (`re.match(r"^\s*#", line)`).
   - Markdown table separator line (`re.match(r"^\s*\|?[\s:\-]+\|[\s:\-\|]*$", line)` and `"-"` in `line`).
   - Markdown horizontal rule (`re.match(r"^\s*([-*_])(?:\s*\1){2,}\s*$", line)`).
   - Fenced code block delimiter (`re.match(r"^\s*```", line)`).
2. **Sentence splitting:**
   - **Table rows** (`line.lstrip().startswith("|")`): do not split internally; the stripped line is a single candidate unit at line `L`.
   - **All other non-excluded lines** (prose paragraphs, list items, blockquotes): split at line ends and internally on `re.split(r"(?<=[.?!]) (?=[A-Z])", line.strip())` (i.e., literal `". "`, `"? "`, or `"! "` immediately followed by an ASCII uppercase letter `[A-Z]`). Strip surrounding whitespace from each resulting segment.
   - Every candidate unit preserves its exact 1-indexed draft line number `L` and is guaranteed to occur verbatim as a substring of line `L`.
3. **Eligibility criteria:** A candidate unit `s` is **eligible** if and only if:
   - **Substantive marker:** `s` contains at least one register claim ID matching `r"\b[A-Z][A-Z0-9]{1,4}-[0-9]{2}\b"` OR at least one ASCII digit `r"[0-9]"`.
   - **Not a pure locator list:** Construct `residual` by removing from `s`:
     - Register claim IDs (`\b[A-Z][A-Z0-9]{1,4}-[0-9]{2}\b`),
     - File-path / line-locator tokens (`[A-Za-z0-9_./-]+\.(?:md|csv|txt|py|cpp|hpp|c|h|sh|json|yaml|yml)(?::\d+(?:[-–]\d+)?)?`),
     - Line/section/row reference tokens (`\bL\d+(?:[-–]\d+)?\b`, `§+\s*\d+(?:\.\d+)*`),
     - Boilerplate locator labels (`\b(?:sources?|locators?|claims?|claim\s+ids?|refs?|references?|evidence|see|lines?|rows?|table|tables)\b`, case-insensitive).
     Count alphabetic words matching `[A-Za-z]{2,}` in `residual`. Exclude `s` as a pure locator list if this count is `< 3`.

---

## 5. Seeded Random Selection Rule

- **PRNG:** Python standard library `random.Random(20261230)` (Python 3.14.8, Mersenne Twister).
- **TR sample ($n = 20$):**
  1. Sort the eligible population `TR` `row_id` list lexicographically ascending (standard Python `str` order).
  2. Draw 20 distinct rows without replacement: `initial_tr = rng.sample(tr_row_ids, 20)`.
  3. Define the replacement pool `remaining_tr = [r for r in tr_row_ids if r not in set(initial_tr)]` (preserving sorted order).
  4. Process `initial_tr` in draw order (`draw_order = 1, 2, ...`):
     - Extract eligible sentences in document order (ascending line number, then left-to-right within line).
     - If $\ge 1$ eligible sentence exists: select `s = rng.choice(eligible)` and accept the unit.
     - If $0$ eligible sentences exist: record the row in `sample.csv` with `status = NO-ELIGIBLE-SENTENCE` and `replaced_by` set to the next replacement draw `rep = rng.choice(remaining_tr)` (removing `rep` from `remaining_tr`), then process `rep` immediately by the same rule until 20 accepted TR units are obtained (or `remaining_tr` is exhausted).
- **ART sample ($n = 5$, census of ART READY rows):**
  1. Sort the `ART` READY `row_id` list lexicographically ascending.
  2. For each row in sorted order: extract eligible sentences in document order. If $\ge 1$ eligible sentence exists, select `s = rng.choice(eligible)`. If $0$ eligible sentences exist, record `NO-ELIGIBLE-SENTENCE` (no replacement pool exists because all 5 ART READY rows are included).
- **Sentence digest:** For every accepted unit, record `sentence_sha256 = SHA-256(sentence.encode("utf-8"))`.
- **Reproducibility verification:** Run `select.py` twice from a clean state (writing to `$LAB_SCRATCH` and to `data/lab/ready_rows_spotaudit-t1230-2578fc/sample.csv`) and byte-compare (`cmp`) both outputs; they must be byte-identical.

---

## 6. Adjudication Protocol and Verdict Categories

Each of the 25 accepted units is checked independently against:
1. Its governing row(s) in `publication/2026-12/CLAIMS_REGISTER.md` (`Claim`, `Scope`, `Status`, and dated per-entry notes), and
2. The cited primary record(s) (reports, CSV outputs, code, errata, or specification files referenced by the register or draft).

**Locator requirement:** Every verdict must cite exact, verbatim, machine-checked locators:
- Draft file and 1-indexed line number (with verbatim quote),
- Register line number(s) in `publication/2026-12/CLAIMS_REGISTER.md` (with verbatim quote(s)), and
- Primary record `path:line` (with verbatim quote(s)).
All quotes are verified programmatically by `quote_check.py` to occur verbatim on their cited lines. Verdicts are never inferred from an earlier audit's verdict.

**Verdict taxonomy (mutually exclusive):**

| Verdict | Definition | Counted as DEFECTIVE? |
|---|---|---|
| `CONSISTENT` | Supported by and consistent with the governing register (`Claim`, `Scope`, `Status`, dated notes) and primary record(s); no contradiction and no omission of a mandatory qualification. | No |
| `NEEDS-REWORDING` | Not contradicted and omits no mandatory register/note qualification, but contains minor imprecision, ambiguous phrasing, or editorial slippage relative to the register or primary record. | No |
| `MISSING-PREMISE` | Omits a qualification, caveat, condition, or scope restriction that its governing register `Claim`/`Scope` cell or dated note makes mandatory (or omits a primary-record condition that materially narrows the stated claim). | **Yes** |
| `ERROR-FOUND` | Contradicted by the register (`Claim`/`Scope`/`Status`/dated notes) or by the primary record (e.g., wrong numerical value, sign/direction error, claim-ID mismatch, factual contradiction, or claim unsupported/refuted by primary evidence). | **Yes** |
| `NOT-DETERMINED` | Cannot be adjudicated from the available repository snapshot, with an explicit stated reason. | No (triggers `INCONCLUSIVE` above threshold) |

**Proposed wording rule:** For every `DEFECTIVE` (`ERROR-FOUND` or `MISSING-PREMISE`) or `NEEDS-REWORDING` unit, record the verbatim old text and — where the primary sources fix it — a proposed minimal insertion-only wording. Proposed wording is advisory only and is **never** applied to any draft.

**Previously-audited flag (descriptive only):** For each unit, search committed audit CSVs under `data/lab/` (scoped strictly to public non-benchmark audit directories) for the draft line number or sentence text and record `yes` (with `path:line`), `no`, or `unknown`. This flag is descriptive only and does not influence any verdict.

---

## 7. Pre-Registered Filter Outcome Rule

Computed separately for **TR** ($n_{\text{TR}} = 20$) and **ART** ($n_{\text{ART}} = 5$). Let $n_{\text{err}}$ = count of `ERROR-FOUND`, $n_{\text{mp}}$ = count of `MISSING-PREMISE`, $n_{\text{def}} = n_{\text{err}} + n_{\text{mp}}$, and $n_{\text{nd}}$ = count of `NOT-DETERMINED`.

| Document | Condition (evaluated top-to-bottom) | Filter Outcome |
|---|---|---|
| **TR** | $n_{\text{nd}} > 3$ | `INCONCLUSIVE` |
| **TR** | $n_{\text{err}} \ge 1$ or $n_{\text{def}} \ge 2$ | `FILTER-UNDERMINED` |
| **TR** | $n_{\text{mp}} = 1$ and $n_{\text{err}} = 0$ | `FILTER-QUESTIONED` |
| **TR** | $n_{\text{def}} = 0$ and $n_{\text{nd}} \le 3$ | `FILTER-SUPPORTED` |
| **ART** | $n_{\text{nd}} > 1$ | `INCONCLUSIVE` |
| **ART** | $n_{\text{err}} \ge 1$ or $n_{\text{def}} \ge 2$ | `FILTER-UNDERMINED` |
| **ART** | $n_{\text{mp}} = 1$ and $n_{\text{err}} = 0$ | `FILTER-QUESTIONED` |
| **ART** | $n_{\text{def}} = 0$ and $n_{\text{nd}} \le 1$ | `FILTER-SUPPORTED` |

---

## 8. Exact Finite-Population (Hypergeometric) 95% Upper Bound Method

- **Estimand (TR):** $K$ (and proportion $p = K / N_{\text{pop}}$) = the number (proportion) of TR READY rows in the eligible TR READY population ($N_{\text{pop}} = 36 - n_{\text{no-elig}}$, expected $36$) **whose randomly chosen eligible sentence is `DEFECTIVE`** (`ERROR-FOUND` or `MISSING-PREMISE`).
- **Exact one-sided $(1-\alpha) = 95\%$ upper confidence bound ($\alpha = 0.05$):**
  Given $k = n_{\text{def}}$ observed defective units out of $n_{\text{eval}} = n_{\text{TR}} - n_{\text{nd}}$ adjudicated TR units sampled without replacement from $N_{\text{pop}}$ rows, define the exact hypergeometric lower-tail probability using exact integer binomial coefficients (`math.comb`):
  $$F(k;\, N_{\text{pop}}, K, n_{\text{eval}}) = P(X \le k \mid N_{\text{pop}}, K, n_{\text{eval}}) = \sum_{x=\max(0,\, n_{\text{eval}} - (N_{\text{pop}} - K))}^{\min(k,\, K)} \frac{\binom{K}{x}\binom{N_{\text{pop}} - K}{n_{\text{eval}} - x}}{\binom{N_{\text{pop}}}{n_{\text{eval}}}}.$$
  The exact one-sided 95% upper bound $K_{\text{upper}}$ is the largest integer $K \in \{k, \dots, N_{\text{pop}}\}$ such that $F(k;\, N_{\text{pop}}, K, n_{\text{eval}}) > 0.05$. By construction, every $K > K_{\text{upper}}$ is rejected at exact level $\le 0.05$, guaranteeing coverage $\ge 95\%$ uniformly over all $K \in \{0, \dots, N_{\text{pop}}\}$.
- **Sensitivity reporting:** If $n_{\text{nd}} > 0$, report both the evaluated-sample bound ($k$ of $n_{\text{eval}}$) and the conservative worst-case bound treating all `NOT-DETERMINED` units as defective ($k + n_{\text{nd}}$ of $n_{\text{TR}}$).
- **ART:** Since all $N_{\text{ART}} = 5$ ART READY rows are audited (a census of ART READY rows, sampling one eligible sentence per row), report the exact observed count $k_{\text{ART}} / 5$ without applying a between-row hypergeometric expansion.

---

## 9. Success and Failure Conditions

**Success conditions:**
1. `PREREG.md` is sealed in `PREREG.sha256.txt` with SHA-256 and UTC timestamp before `select.py` runs or any sampled text is read.
2. `select.py` reproduces the identical 25-unit sample across two clean runs (byte-compared).
3. All 25 units receive adjudicated verdicts with machine-verified verbatim locators (draft line, register line(s), primary record `path:line`).
4. Filter outcomes (TR and ART) and exact hypergeometric 95% upper bound (TR) are computed by committed scripts and reported with exact estimand and N3 scope.
5. Every `DEFECTIVE` or `NEEDS-REWORDING` unit has verbatim old text and (where sources fix it) proposed minimal insertion-only wording, never applied.
6. All pinned input hashes match at start and end; zero edits outside `scope_paths`.
7. `make verify` and `make replay-check` exit 0 (summary lines recorded only).

**Failure conditions:**
1. Any edit outside `scope_paths` (excluding `$LAB_SCRATCH`) or to any frozen/pinned file.
2. Sealing `PREREG.md` after selection or modifying the sample post-selection (except pre-registered `NO-ELIGIBLE-SENTENCE` replacement).
3. Missing or unverified verbatim locators, or inferring a verdict from an earlier audit's verdict.
4. Generalizing the bookkeeping filter outcome to physics, M-FLS, or the Dynamic-Space Hypothesis, or altering/claiming review status.
5. $>3$ TR units or $>1$ ART unit ending `NOT-DETERMINED` without reporting `INCONCLUSIVE`.
6. Misreporting operational/tool failures as scientific or bookkeeping findings.
