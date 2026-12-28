# C1N-01 prior-art verification — preregistration (t1228-20156b)

Sealed 2026-12-28 (UTC), before any search request. Its SHA-256 is in `PREREG.sha256.txt`. After sealing, any change to §§2–7 needs a dated, re-hashed amendment that is disclosed in `REPORT.md`.

## 1. Question

Does any retrievable published source state, for **all** $Q$ (not only for large $Q$), the identity $4\pi C\sigma_\infty=E$ for stationary finite-energy Q-balls of the massless, potential-free FLS-type model (coupling $\sigma^2|\psi|^2$, $m_\sigma=0$)? Or does it state a general theorem from which the identity follows by substitution and premise checks alone? Given the answer, are TECHNICAL_REPORT.md lines 532, 719 and 1125 and POPULAR_SCIENCE_ARTICLE.md line 39 correct as worded?

**Target statement R1 [MODEL_ASSUMPTION, restating `NOVELTY_MATRIX.md` row R1 and `C1-virial-identity/AUDIT.md` §§2.5–2.6].** For $\mathcal L=-\tfrac12(\partial\sigma)^2-|\partial\psi|^2-\sigma^2|\psi|^2$ on flat $\mathbb R^{1,3}$, $\psi=e^{-i\omega t}\hat\psi(\mathbf x)$ with static $\sigma$, $\sigma\to\sigma_\infty$, $\sigma=\sigma_\infty-C/r+O(r^{-2})$, the energy satisfies $E=4\pi C\sigma_\infty$. Premises: P1 coupling exactly $\sigma^2|\psi|^2$; P2 $\alpha_b=0$ (no bare $\psi$ mass); P3 $m_\sigma=0$; P4 stationarity; $\sigma_\infty=1$ (or general $\sigma_\infty$, as stated); fall-off strong enough to drop the surface terms. The $M_g=M_i$ reading is not under test.

## 2. Success and failure conditions (fixed now)

* **Success:** all 12 preregistered requests below (2 forward-citation, 10 keyword) are sent and logged one by one, every hit is screened under §5, at most 12 works are full-text checked at equation level, and one row verdict from §7 is issued under the §7 precedence rule, with per-sentence verdicts.
* **Failure / partial:** any preregistered request that fails or times out and is not retried within the cap; any hit not screened; the shortlist not fully checked. In those cases the row verdict is INCONCLUSIVE-SEARCH-INCOMPLETE, unless a positive (PRIOR-ART-*) verdict is already established from verified text.
* A null outcome is **inconclusive**, not negative. Novelty is never claimed.

## 3. APIs, endpoints, timeouts, cap

* INSPIRE-HEP literature API: `https://inspirehep.net/api/literature?q=<query>&size=<n>&sort=mostrecent&fields=titles,abstracts,arxiv_eprints,dois,authors.full_name,publication_info,control_number`.
* arXiv API: `https://export.arxiv.org/api/query?search_query=<query>&start=0&max_results=50`.
* Full text: arXiv e-print TeX source `https://arxiv.org/e-print/<id>` (latest version). If that fails or is PDF-only: `https://arxiv.org/abs/<id>` for the version string plus `https://arxiv.org/html/<id>` (or ar5iv `https://ar5iv.labs.arxiv.org/html/<id>`) as fallback. One fallback request per work at most.
* Every request: `curl -sS -L --max-time 30`. A generic User-Agent (`gut-lab-literature-check/1.0`). No personal data in requests.
* **Hard total cap: 60 HTTP requests** in this session, counted from `search_log.csv`. The wrapper `sim/lab/c1n01_priorart-t1228-20156b/fetch.sh` refuses request 61. At most one retry per preregistered query after a failure, and at most one pagination request per forward-citation seed if the hit count exceeds the page size (page size 250).
* Every request is appended to `data/lab/c1n01_priorart-t1228-20156b/search_log.csv` by `fetch.sh` the moment it returns: UTC timestamp, request id, endpoint, exact query, HTTP status, hit count (if parsable, else `NA`), SHA-256 of the stored response. Raw responses go to `$LAB_SCRATCH/c1n01/raw/`; only their hashes are committed.

## 4. Query list (sealed)

Forward citation (INSPIRE, `size=250`):

| id | query |
|---|---|
| F1 | `refersto:arxiv:1010.0030` |
| F2 | `refersto:arxiv:1805.11929` |

Keyword queries (K1–K6, K9 arXiv API; K7, K8, K10 INSPIRE `size=100`):

| id | API | query |
|---|---|---|
| K1 | arXiv | `abs:"Q-ball" AND abs:"scalar charge"` |
| K2 | arXiv | `abs:"Q-balls" AND abs:"without a potential"` |
| K3 | arXiv | `abs:"Friedberg" AND abs:"Lee" AND abs:"Sirlin" AND abs:"massless"` |
| K4 | arXiv | `abs:"Q-ball" AND abs:"virial"` |
| K5 | arXiv | `abs:"Laue" AND abs:"energy-momentum" AND abs:"trace"` |
| K6 | arXiv | `abs:"soliton" AND abs:"dilatation" AND abs:"virial"` |
| K7 | INSPIRE | `t "scalar charge" and t soliton` |
| K8 | INSPIRE | `t "non-topological soliton" and t massless` |
| K9 | arXiv | `abs:"scale invariant" AND abs:"soliton" AND abs:"surface term"` |
| K10 | INSPIRE | `t "virial theorem" and t "field theory" and t soliton` |

## 5. Title/abstract screening rule (sealed, implemented in `screen_and_tabulate.py`)

Text $T$ = lower-cased title + " " + abstract, with hyphens and spaces both kept.

* **A (Q-ball family):** $T$ contains any of `q-ball`, `q ball`, `qball`, `non-topological soliton`, `nontopological soliton`, `friedberg`.
* **B (long-range/massless hair):** $T$ contains any of `massless`, `long-range`, `long range`, `without a potential`, `without potential`, `scalar charge`, `coulomb`.
* **C (identity family):** $T$ contains any of `virial`, `laue`, `trace of the energy`, `energy-momentum trace`, `dilatation`, `dilation current`, `scale invarian`, `pohozaev`, `derrick`, `scalar charge`.
* **S (soliton):** $T$ contains `soliton` or A.

Decision: `INCLUDE-M` if A and B; `INCLUDE-G` if not INCLUDE-M and C and S; otherwise `EXCLUDE`.

**Shortlist (cap 12).** Slots 1–2 are the two seeds (arXiv:1010.0030, arXiv:1805.11929), re-read for this session's verification. The remaining ≤10 slots are filled in the order: INCLUDE-M with C; INCLUDE-M without C; INCLUDE-G. Ties are broken by the number of seeds the work cites (from F1/F2, descending), then by arXiv id ascending (works without an arXiv id go last and are not retrievable under §3, so they are recorded NOT-RETRIEVED). Works beyond slot 12 are recorded `INCLUDED-NOT-CHECKED` and listed in REPORT.md as a search limit.

## 6. Full-text check and "direct special case" test

For each shortlisted work, the TeX source (or HTML fallback) is retrieved, stored in scratch and hashed, and the author reads the relevant equations. `candidates.csv` records the bibliographic data, the equation/theorem numbers read, the model and coupling, exact vs large-$Q$, premise coverage, `verified` and a per-work verdict:

* `EXACT-ALL-Q`: states $E=4\pi C\sigma_\infty$ (or a substitution-equivalent: $E=4\pi\phi_1 C$, $E=8\pi C\xi_\infty$ in the other normalisation, etc.) as exact for all solutions of a model that covers P1–P4.
* `GENERAL-THEOREM-COVERS`: passes the direct-special-case test below.
* `LARGE-Q-ONLY`: states the identity (or its equivalent) only in a large-$Q$/thin-wall/approximate regime.
* `RELATED-NOT-PRIOR-ART`: on-topic but states neither.
* `NOT-RELEVANT`, `NOT-RETRIEVED`.

**Direct-special-case test.** A general theorem passes only if (i) each of its hypotheses is checked for M-FLS by substitution or inspection (symmetric conserved $T^{\mu\nu}$, stationarity, its stated fall-off condition, its stated scale-invariance/trace-divergence condition), and (ii) its conclusion, after substituting the M-FLS Lagrangian and the asymptotic tail $\sigma=\sigma_\infty-C/r$, yields $E=4\pi C\sigma_\infty$ with **no new derivation step**. Evaluating a surface integral that the theorem states explicitly, on the stated tail, counts as substitution. Combining two separately published theorems (e.g. a trace identity with von Laue's theorem), or computing a trace not given in the source, is a new derivation step and **fails** the test. (Such combinations are what the matrix already classifies as REFORMULATED.)

Verification rule: `verified: true` only if the text was retrieved in this session, its SHA-256 is recorded, and equation/theorem numbers were read. Abstract-only reads are `SCREEN-ONLY` and cannot support a PRIOR-ART verdict.

## 7. Row verdict categories and precedence (sealed)

Applied in this order; the first that applies is issued.

1. `PRIOR-ART-EXACT`: ≥1 verified `EXACT-ALL-Q` work with all R1 premises covered.
2. `SPECIAL-CASE-OF-PUBLISHED-GENERAL`: ≥1 verified `GENERAL-THEOREM-COVERS` work.
3. `INCONCLUSIVE-SEARCH-INCOMPLETE`: any §2 failure condition holds.
4. `LARGE-Q-ONLY-CONFIRMED`: search complete; ≥1 verified `LARGE-Q-ONLY` work; nothing in 1–2.
5. `NOT-FOUND-IN-BOUNDED-SEARCH`: search complete; nothing in 1, 2 or 4.

Verdicts 4 and 5 are null results of a bounded search; they leave the exact identity **unknown whether novel**.

## 8. Sentence verdicts

For TR 532, 719, 1125 and article 39: SHA-256 of the verbatim line, a verdict from `HOLDS-AS-WORDED / NEEDS-REWORDING / ERROR-FOUND / MISSING-PREMISE`, and, where needed, proposed minimal wording. A sentence holds as worded if each factual claim in it is consistent with the row verdict and the verified sources. No draft is edited.

## 9. Negative controls (validation in `screen_and_tabulate.py`)

* NC1: a candidate row with `verified: true` and an empty or unmatched retrieved-text hash must be rejected.
* NC2: a candidate row whose statement type is `large-Q` but whose verdict is `EXACT-ALL-Q` must be rejected.
* Determinism: the table generation is run twice on the same stored responses and compared with `cmp`.

## 10. Scope (N3)

Every result concerns the literature status of one classical identity of the M-FLS model on flat $\mathbb R^{1,3}$ under P1–P4 and the fall-off premises. Nothing bears on the foundational Dynamic-Space Hypothesis.

---

## Amendment A1 (2026-12-28; disclosed in REPORT.md §2)

**Reason.** F1 and F2, sent exactly as sealed, returned HTTP 200 with `hits.total = 25505`, and the first titles are unrelated (quantum codes, QCD). INSPIRE did not parse `refersto:arxiv:<id>` as a citation filter and returned the unfiltered database. Both requests are logged as **failed** (semantic failure), and their responses are not screened.

**Change (retry under §3's one-retry rule).** For each seed, one lookup request `arxiv:<id>` (INSPIRE, default fields) obtains the seed's INSPIRE `control_number` <cn>. The retry is then `refersto:recid:<cn>` with `size=250` (ids F1r, F2r; lookups F1L, F2L). This adds 4 requests within the 60-request cap. Nothing else changes: not the keyword list, the screening rule, the shortlist cap or the verdict categories. If a retry also fails, the forward-citation part is recorded as failed and §7 rule 3 applies.

**Ordering disclosure.** A first attempt to append this amendment failed (shell heredoc refused by the sandbox), and the lookups F1L and F2L (10:23 UTC; seed-metadata lookups only, returning 1 hit each: recid 871602 and recid 1675687) were sent before this text was on disk. The `amendment_A1` line written at 10:23:09 in `PREREG.sha256.txt` therefore hashes the **unamended** file and is superseded by the `amendment_A1_corrected` line. The retries F1r and F2r are sent only after the corrected hash is recorded.

## Amendment A2 (2026-12-28, after requests T1–T12; disclosed in REPORT.md §2)

The e-print endpoint returns the latest version without a version string. Instead of up to 12 per-work `abs` fallback requests (§3), **one** arXiv API request `id_list=<the 12 shortlisted ids>` (id M1) is used to record the version, authors, year and journal reference of every shortlisted work. It is metadata only and does not change any query, screening rule, cap or verdict category.
