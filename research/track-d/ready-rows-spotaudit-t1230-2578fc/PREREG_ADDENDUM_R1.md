# Non-Blind Post-Review Addendum (Revision 1 — 2026-12-30)

> **Status:** Dated **non-blind** addendum recorded during revision 1 after cross-provider review (`.lab/REVIEW.json`, Claude reviewer).
> **Immutability:** `PREREG.md` (SHA-256 `c46511906a9095a2f55937b5f2356aae8e9472a02fee2f000b45f3116cd40ad4`, sealed `2026-12-30T10:18:19Z` in `PREREG.sha256.txt`; timing self-attested) and `data/lab/ready_rows_spotaudit-t1230-2578fc/sample.csv` are **not modified**. No unit was re-drawn, added, or removed.
> **Scope (N3):** Concerns bookkeeping adjudication of two units (`TR-03`, `ART-02`) under `PREREG.md` §6 only. Says nothing about physics, M-FLS, any model class, or the foundational Dynamic-Space Hypothesis.

---

## 1. Re-evaluation of `TR-03` (`TECHNICAL_REPORT.md:40`) — Review Finding R1

**Draft sentence (`publication/2026-12/TECHNICAL_REPORT.md:40`):**
> ``*Editorial:* Article eligibility follows `publication/2026-12/README.md`: an article sentence needs a cited entry at `REVIEWED-SAME-PROVIDER` or better, a headline needs `REVIEWED-CROSS-PROVIDER`, and every `[unreg: …]` statement is not yet eligible for the article.``

**Correction of r0 overstatements:**
1. The r0 report labelled `TR-03` a "Primary-source contradiction". That wording was inaccurate: neither `publication/2026-12/README.md:13` nor `publication/2026-12/CLAIMS_REGISTER.md:7` contradicts the normative rule stated in `TR-03`.
2. The r0 rationale erroneously counted the `[unreg: …]` exclusion (and implicitly the body-tier threshold) as unsupported by `README.md:13`. In fact:
   - `publication/2026-12/CLAIMS_REGISTER.md:7`: ``"- An article claim needs at least `REVIEWED-SAME-PROVIDER`. A *headline* claim (abstract, title, conclusions) needs `REVIEWED-CROSS-PROVIDER`."`` — matches the normative rule verbatim.
   - `publication/2026-12/README.md:13`: ``"**Rule:** an article sentence that makes a substantive claim must cite a `CLAIMS_REGISTER` ID whose status is at least `REVIEWED`."`` — because no status is literally `REVIEWED` (`CLAIMS_REGISTER.md:3`), the lowest qualifying status is `REVIEWED-SAME-PROVIDER` (compatible with clause 1), and unregistered `[unreg: …]` statements lack a `CLAIMS_REGISTER` ID (supporting clause 3).
   - Only **clause 2** (that a *headline* needs `REVIEWED-CROSS-PROVIDER`) is absent from `publication/2026-12/README.md`.

**Adjudication against `PREREG.md` §6 definitions:**
- Case for **`ERROR-FOUND`** (`PREREG.md` §6: *"claim unsupported/refuted by primary evidence"*): the sentence makes an explicit provenance attribution (`"Article eligibility follows publication/2026-12/README.md:"`) asserting that the following three-part rule comes from `README.md`, whereas `README.md` (13 lines) does not state the headline `REVIEWED-CROSS-PROVIDER` tier (`CLAIMS_REGISTER.md:7` does).
- Case for **`NEEDS-REWORDING`** (`PREREG.md` §6: *"Not contradicted and omits no mandatory register/note qualification, but contains minor imprecision, ambiguous phrasing, or editorial slippage relative to the register or primary record"*): the normative rule itself is accurate and uncontradicted, two of its three clauses agree with `README.md:13`, and omitting `CLAIMS_REGISTER.md:7` in an `*Editorial:*` line is an incomplete source attribution ("editorial slippage") rather than a substantive error.

**Non-blind revision-1 disposition (retained with explicit sensitivity disclosure):**
- `TR-03` is **retained as `ERROR-FOUND`** in `verdicts.csv` as the conservative, primary adjudication (avoiding a post-hoc softening after seeing that reclassifying this single borderline unit flips the TR outcome, and maintaining consistency with `ART-04`'s unsupported `README.md` attribution — while noting that `ART-04` is clearer because the two-tier split is its *sole* proposition and `README.md` is its *sole* `[PROVENANCE]` tag).
- Because the entire TR filter outcome and upper bound rest on this single borderline unit, **`REPORT.md` (Executive Summary and §5), `outcome.txt`, and `bound.txt` explicitly report both readings side by side**:
  - **Primary (strict `ERROR-FOUND` reading):** TR = 19 `CONSISTENT`, 1 `ERROR-FOUND` (`TR-03`), 0 `MISSING-PREMISE`, 0 `NOT-DETERMINED` $\Rightarrow$ **`FILTER-UNDERMINED`**, exact 95% upper bound $K_{\text{upper}} = 5/36$ ($13.89\%$).
  - **Sensitivity (alternative `NEEDS-REWORDING` reading):** TR = 19 `CONSISTENT`, 1 `NEEDS-REWORDING` (`TR-03`), 0 `DEFECTIVE`, 0 `NOT-DETERMINED` $\Rightarrow$ **`FILTER-SUPPORTED`**, exact 95% upper bound $K_{\text{upper}} = 3/36$ ($8.33\%$; $P(X = 0 \mid N=36, K=3, n=20) = 4/51 \approx 0.07843137 > 0.05$; $P(X = 0 \mid N=36, K=4, n=20) = 52/1683 \approx 0.03089721 \le 0.05$).

---

## 2. Re-evaluation and Reclassification of `ART-02` (`POPULAR_SCIENCE_ARTICLE.md:125`) — Review Finding R2

**Draft sentence (`publication/2026-12/POPULAR_SCIENCE_ARTICLE.md:125`):**
> `The repository holds the code, the data, the pre-registrations, the review records and the claims register behind every tagged sentence in this article [PROVENANCE: publication/2026-12/CLAIMS_REGISTER.md].`

**Corrections of r0 evidence:**
1. **Dropped item (3) (workspace vs repository):** `publication/2026-12/CLAIMS_REGISTER.md:749` states ``"The submission under review (`disclosed/j1.1/antigravity/`) is **not in this workspace**."`` That describes the sanitized lab workspace snapshot, not necessarily the full repository, and is removed as contradiction evidence.
2. **Dropped unlocated pre-registration claim:** The r0 claim that B1, B2, C1a, and B6 lack sealed pre-registrations had no verbatim line-checked locator and is removed.
3. **Corrected reading of withheld review texts:** For B1 (`publication/2026-12/CLAIMS_REGISTER.md:754`), B6d stage 2a (`publication/2026-12/CLAIMS_REGISTER.md:997`), and C1N (`publication/2026-12/CLAIMS_REGISTER.md:117`), the accepting review record JSON files exist in the repository while their review texts are withheld (`review: null`), so `"holds ... the review records"` is not flatly contradicted; rather, an important qualification (that review texts are withheld and claim-level coverage cannot be inspected) is omitted.

**Locator-verified defect retained:**
- `ART-02` states unconditionally that the repository holds the review records and claims register `"behind every tagged sentence in this article"`, omitting three material qualifications documented in its cited provenance file `CLAIMS_REGISTER.md` and in the article itself:
  1. Withheld review texts (`review: null`, claim-level coverage uncheckable) for article-cited families B1 (`publication/2026-12/CLAIMS_REGISTER.md:754`), B6d stage 2a (`publication/2026-12/CLAIMS_REGISTER.md:997`), and C1N (`publication/2026-12/CLAIMS_REGISTER.md:117`);
  2. No accepting review record matching revision r2 for B6d stage 2d (`publication/2026-12/CLAIMS_REGISTER.md:1133`), cited on `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md:65` (`"[reg-unrev: B6D-30, B6D-31]"` etc.);
  3. Ten unresolved `[ESTABLISHED: ref needed]` placeholder tags in the article (e.g., `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md:23`; 10 occurrences across lines 23, 25, 31, 39, 51, 67).

**Non-blind revision-1 disposition:**
- `ART-02` is **reclassified from `ERROR-FOUND` to `MISSING-PREMISE`** under `PREREG.md` §6 (*"omits a primary-record condition that materially narrows the stated claim"*).
- **Effect on ART filter outcome:** None. ART now has 2 `CONSISTENT` (`ART-01`, `ART-03`), 0 `NEEDS-REWORDING`, 1 `MISSING-PREMISE` (`ART-02`), 2 `ERROR-FOUND` (`ART-04`, `ART-05`), 0 `NOT-DETERMINED` $\Rightarrow$ **3/5 ($60.00\%$) `DEFECTIVE`**, **`FILTER-UNDERMINED`** (unchanged; `ART-05` alone and `ART-04` alone each trigger `FILTER-UNDERMINED`, and excluding `ART-02` still leaves 2/5 = 40.00% `ERROR-FOUND`).
