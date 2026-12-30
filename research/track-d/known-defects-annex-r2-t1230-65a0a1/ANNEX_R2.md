# Known-defects annex — successor r2 (2026-12-30, task t1230-65a0a1)

> **Generated** by `sim/lab/known_defects_annex_r2-t1230-65a0a1/build.py`; do not edit by hand. This annex sits **beside** the unchanged t1230-774401 annex and adds to it. It applies no correction. Review status: **same-provider** (Claude author, Claude reviewer). Scope (N3): draft text and provenance bookkeeping only. Nothing here bears on physics, any model class, or the foundational hypothesis.

Rules: `PREREG.md` (sealed), `PREREG_ADDENDUM_1.md` and `PREREG_ADDENDUM_2.md` (post-review, dated; changes no verdict or category). Quote roles: *sentence* = the draft line; *cited* = a file the defective sentence itself cites (bound mechanically, `quote_check.py` V3b); *context* = an uncited file. Verdict categories: CONSISTENT, NEEDS-REWORDING, MISSING-PREMISE, ERROR-FOUND, NOT-DETERMINED. The proposed wording is copied verbatim from the source record named in its locator. This task writes no correction text.

## 1. Entries (one per distinct live location)

### E1 — `TR:40` (units: TR-03)

- **Defective text** (SHA-256 `69dc88bf956809a8053219148a631964f996380aff061fcd017ca1c2ed6aef2d`):

  > *Editorial:* Article eligibility follows `publication/2026-12/README.md`: an article sentence needs a cited entry at `REVIEWED-SAME-PROVIDER` or better, a headline needs `REVIEWED-CROSS-PROVIDER`, and every `[unreg: …]` statement is not yet eligible for the article.

- **Persistence:** PRESENT (current line 40 of `publication/2026-12/TECHNICAL_REPORT.md`).
- **Readiness row (12-30 matrix):** `TR:36:3` (READY-WITH-DISCLOSED-LIMITATION).
- **Source class, TR-03 (t1230-2578fc):** ERROR-FOUND (`data/lab/ready_rows_spotaudit-t1230-2578fc/verdicts.csv#unit_id=TR-03:verdict`); recorded borderline, adjacent reading NEEDS-REWORDING (`research/track-d/ready-rows-spotaudit-t1230-2578fc/PREREG_ADDENDUM_R1.md:29`).
- **Re-adjudication (this task):** **ERROR-FOUND**; borderline: yes; adjacent reading: NEEDS-REWORDING.
- **Primary-source quotes** (machine-checked by `quote_check.py`):
  - `publication/2026-12/TECHNICAL_REPORT.md:40` (sentence): "Article eligibility follows `publication/2026-12/README.md`"
  - `publication/2026-12/README.md:13` (cited): "must cite a `CLAIMS_REGISTER` ID whose status is at least `REVIEWED`"
  - `publication/2026-12/README.md:13` (cited): "Claims that are only `UNREVIEWED` may appear in drafts but must be marked, and are removed before release."
  - `publication/2026-12/CLAIMS_REGISTER.md:7` (context): "A *headline* claim (abstract, title, conclusions) needs `REVIEWED-CROSS-PROVIDER`."
  - `sim/lab/d3_article/README.md:28` (context): "inside a headline zone only `REVIEWED-CROSS-PROVIDER`"
  - absence check: `publication/2026-12/README.md` contains "headline" (case-insensitive) 0 times
  - absence check: `publication/2026-12/README.md` contains "provider" (case-insensitive) 0 times
- **Reasoning:** Main proposition: the eligibility rule follows the cited README, and that rule has a body tier (same-provider) and a headline tier (cross-provider). The cited README (13 lines) states only 'at least REVIEWED' (supporting the body tier loosely and the unreg clause through the UNREVIEWED-marking sentence). It contains neither 'headline' nor 'provider'. The headline-tier clause therefore has no support in the cited target: ERROR-FOUND (attribution) under the sealed census-style definition. The rule itself is stated in CLAIMS_REGISTER.md:7 and enforced at sim/lab/d3_article/README.md:28, both uncited. Adjacent reading NEEDS-REWORDING: a cross-file locator slip, since the content is true of the repository's rules.
- **Proposed wording, copied verbatim from `data/lab/ready_rows_spotaudit-t1230-2578fc/verdicts.csv#unit_id=TR-03:proposed_wording`:**

  > *Editorial:* Article eligibility follows `publication/2026-12/README.md` and `publication/2026-12/CLAIMS_REGISTER.md` (which states the two-tier review rule, with unregistered statements ineligible because they lack a register ID): an article sentence needs a cited entry at `REVIEWED-SAME-PROVIDER` or better, a headline needs `REVIEWED-CROSS-PROVIDER`, and every `[unreg: …]` statement is not yet eligible for the article.

- **Gating:** recorded owner decision: NONE-RECORDED-IN-INPUTS; recorded checker: none recorded; matrix row blocker: TR:36:3=none; checker (mechanical, Addendum 1 A2): MECHANICAL: python3 -I sim/lab/d2_report/check_section3.py (named at publication/2026-12/TECHNICAL_REPORT.md:41).

### E2 — `ART:9` (units: ART-05)

- **Defective text** (SHA-256 `8003908d73dd460fd778be1760bfcaf1d4b518d431ad384247ecf265084de4a1`):

  > *Editorial:* PROVISIONAL DRAFT (task D3 r4, 2026-12-23, a correction-only closure of the three AMBIGUOUS findings of audit t1223-e46c1c; earlier revisions D3 r3, 2026-12-17, and D3 r2, 2026-12-14, the latter a correction of the D3 r1 draft of 2026-12-11 to the then-current register; author: Claude, research-author role).

- **Persistence:** PRESENT (current line 9 of `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md`).
- **Readiness row (12-30 matrix):** `ART:preamble` (READY-AS-LABELLED).
- **Source class, ART-05 (t1230-2578fc):** ERROR-FOUND (`data/lab/ready_rows_spotaudit-t1230-2578fc/verdicts.csv#unit_id=ART-05:verdict`).
- **Re-adjudication (this task):** **CONSISTENT**; borderline: yes; adjacent reading: ERROR-FOUND.
- **Primary-source quotes** (machine-checked by `quote_check.py`):
  - `docs/lab/D3_R4_REPORT.md:1` (cited): "# D3 r4 — correction-only closure of the three AMBIGUOUS findings (S003, S176, S222) of audit t1223-e46c1c"
  - `docs/lab/D3_R4_REPORT.md:4` (cited): "**Author / provider:** Claude (research author)."
  - `docs/lab/D3_R4_REPORT.md:5` (cited): "**Date:** 2026-12-23."
  - `research/track-d/D3-article-n3audit-t1223-e46c1c/REPORT.md:36` (cited): "| `AMBIGUOUS` | **3** |"
  - `docs/lab/D3_R3_REPORT.md:5` (cited): "**Date:** 2026-12-17."
  - `docs/lab/D3_R2_REPORT.md:1` (cited): "correction of the popular-science article's two-body and finite-matrix passages (2026-12-14)"
  - `docs/lab/D3_R2_REPORT.md:113` (cited): "a correction of the D3 r1 draft of 2026-12-11 to the current register"
  - `docs/lab/D3_R1_REPORT.md:1` (cited): "first full draft of the popular-science article (2026-12-11, revision 3)"
  - `docs/lab/D3_R4_REPORT.md:110` (cited): "Article `13eb381e710cce1925d745a73c73c1cd02bbb6ae8a1d2257d68ca6303fe3f210`"
  - `docs/lab/D3_R5_REPORT.md:124` (context): "The full list across revisions:"
  - `docs/lab/D3_R5_REPORT.md:126` (context): "`publication/2026-12/POPULAR_SCIENCE_ARTICLE.md`, `publication/2026-12/REFERENCES.md`"
  - `docs/lab/D3_R6_REPORT.md:22` (context): "**APPLIED.** Article line 71, sentences 1–2 only"
- **Mechanical observation:** live article SHA-256 409aa61ac79daa5fe374360601d1918ba044e07171992c91e8d8930cb308250e != post-r4 hash 13eb381e710cce1925d745a73c73c1cd02bbb6ae8a1d2257d68ca6303fe3f210.
- **Reasoning:** The cited targets (the D3 r1-r4 reports, located by Addendum 1 A1, and the t1223-e46c1c audit report) support every explicit clause: D3 r4, 2026-12-23, a correction-only closure of three AMBIGUOUS findings of t1223-e46c1c, by Claude; D3 r3 2026-12-17; D3 r2 2026-12-14 as a correction of the D3 r1 draft of 2026-12-11 to the register. Under the sealed target-based rule this is CONSISTENT. Adjacent reading ERROR-FOUND, with support inside a cited target: the cited D3 r4 record itself pins the post-r4 article SHA-256 at D3_R4_REPORT.md:110, and the live article does not match it (checked mechanically by the build). So the live text is not the text that the r4 record describes. Uncited records add that later edits were applied (D3 r5 lists the article among its changed files; D3 r6 applied article line 71). The CONSISTENT verdict therefore depends on one reading of the banner: that it names the task under which the draft was last labelled, and does not assert that the live text is the r4 text. Under the other reading, that the banner identifies the live text as the D3 r4 draft, the cited D3 r4 record contradicts it and the verdict is ERROR-FOUND, which is the spot audit's ART-05 verdict. The sealed rule does not choose between these readings, so the location is borderline. The verdict was frozen by PREREG section 6 before this was recognised (Addendum 2 B1), and it is not changed. The disagreement with the spot audit is reported, not resolved.
- **Proposed wording, copied verbatim from `data/lab/ready_rows_spotaudit-t1230-2578fc/verdicts.csv#unit_id=ART-05:proposed_wording`:**

  > *Editorial:* PROVISIONAL DRAFT (subsequently edited by D3 r6, 2026-12-28, task t1228-9fb17b, and D3 r5 / C2 r2, 2026-12-27, task t1227-f299fd; banner last updated at task D3 r4, 2026-12-23, a correction-only closure of the three AMBIGUOUS findings of audit t1223-e46c1c; earlier revisions D3 r3, 2026-12-17, and D3 r2, 2026-12-14, the latter a correction of the D3 r1 draft of 2026-12-11 to the then-current register; author: Claude, research-author role).

- **Gating:** recorded owner decision: NONE-RECORDED-IN-INPUTS; recorded checker: none recorded; matrix row blocker: ART:preamble=none; checker (mechanical, Addendum 1 A2): MECHANICAL: python3 -I sim/lab/d3_article/check_article.py --log data/lab/d3_article/check_pass.log (pointer at publication/2026-12/POPULAR_SCIENCE_ARTICLE.md:9; command at sim/lab/d3_article/README.md:18).

### E3 — `ART:99` (units: ART-04, P24)

- **Defective text** (SHA-256 `cde6406072beeeb2df16a4aa81b9cb97cc58ef23cfc93851604a49b77f725905`):

  > A claim reviewed only by an agent from the same provider may appear in an article body, while a headline claim needs a reviewer from a different provider [PROVENANCE: publication/2026-12/README.md].

- **Persistence:** PRESENT (current line 99 of `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md`).
- **Readiness row (12-30 matrix):** `ART:95:8` (READY-AS-LABELLED).
- **Source class, ART-04 (t1230-2578fc):** ERROR-FOUND (`data/lab/ready_rows_spotaudit-t1230-2578fc/verdicts.csv#unit_id=ART-04:verdict`).
- **Source class, P24 (t1230-f68ff6):** ERROR-FOUND (`data/lab/article_provenance_census-t1230-f68ff6/verdicts.csv#unit_id=P24:verdict`); recorded borderline, adjacent reading MISSING-PREMISE (`data/lab/article_provenance_census-t1230-f68ff6/verdicts.csv#unit_id=P24:borderline`).
- **Re-adjudication (this task):** **ERROR-FOUND**; borderline: yes; adjacent reading: NEEDS-REWORDING.
- **Primary-source quotes** (machine-checked by `quote_check.py`):
  - `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md:99` (sentence): "a headline claim needs a reviewer from a different provider [PROVENANCE: publication/2026-12/README.md]"
  - `publication/2026-12/README.md:13` (cited): "must cite a `CLAIMS_REGISTER` ID whose status is at least `REVIEWED`"
  - `publication/2026-12/CLAIMS_REGISTER.md:7` (context): "An article claim needs at least `REVIEWED-SAME-PROVIDER`."
  - `sim/lab/d3_article/README.md:28` (context): "inside a headline zone only `REVIEWED-CROSS-PROVIDER`"
  - absence check: `publication/2026-12/README.md` contains "headline" (case-insensitive) 0 times
  - absence check: `publication/2026-12/README.md` contains "provider" (case-insensitive) 0 times
- **Reasoning:** The sentence's only proposition is the same-provider body / cross-provider headline split, and its sole tag cites the README. The README states only 'at least REVIEWED' and contains neither 'provider' nor 'headline'. The main proposition therefore has no support in the cited target: ERROR-FOUND (attribution). The split is stated in CLAIMS_REGISTER.md:7 and enforced at sim/lab/d3_article/README.md:28, both uncited. Adjacent reading NEEDS-REWORDING: a cross-file locator slip.
- **Proposed wording, copied verbatim from `data/lab/ready_rows_spotaudit-t1230-2578fc/verdicts.csv#unit_id=ART-04:proposed_wording`:**

  > A claim reviewed only by an agent from the same provider may appear in an article body, while a headline claim needs a reviewer from a different provider [PROVENANCE: publication/2026-12/README.md] [PROVENANCE: publication/2026-12/CLAIMS_REGISTER.md].

- **Proposed wording, copied verbatim from `data/lab/article_provenance_census-t1230-f68ff6/verdicts.csv#unit_id=P24:advisory_wording`:**

  > A claim reviewed only by an agent from the same provider may appear in an article body, while a headline claim needs a reviewer from a different provider [PROVENANCE: publication/2026-12/README.md] [PROVENANCE: publication/2026-12/CLAIMS_REGISTER.md].

- **Gating:** recorded owner decision: NONE-RECORDED-IN-INPUTS; recorded checker: none recorded; matrix row blocker: ART:95:8=none; checker (mechanical, Addendum 1 A2): MECHANICAL: python3 -I sim/lab/d3_article/check_article.py --log data/lab/d3_article/check_pass.log (pointer at publication/2026-12/POPULAR_SCIENCE_ARTICLE.md:9; command at sim/lab/d3_article/README.md:18).

### E4 — `ART:103` (units: P25)

- **Defective text** (SHA-256 `4f6d4ef030f447d4d71e3b6acddf77f74ee8b80f2eb177ad21b452086f898338`):

  > Substantive sentences are meant to carry a tag, and a script checks every tag against the register and its eligibility rules; any sentence without a tag must appear on a hand-audited list of non-substantive sentences [PROVENANCE: sim/lab/d3_article/README.md].

- **Persistence:** PRESENT (current line 103 of `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md`).
- **Readiness row (12-30 matrix):** `ART:95:8` (READY-AS-LABELLED).
- **Source class, P25 (t1230-f68ff6):** MISSING-PREMISE (`data/lab/article_provenance_census-t1230-f68ff6/verdicts.csv#unit_id=P25:verdict`); recorded borderline, adjacent reading ERROR-FOUND (`data/lab/article_provenance_census-t1230-f68ff6/verdicts.csv#unit_id=P25:borderline`).
- **Re-adjudication (this task):** **MISSING-PREMISE**; borderline: yes; adjacent reading: NEEDS-REWORDING.
- **Primary-source quotes** (machine-checked by `quote_check.py`):
  - `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md:103` (sentence): "a script checks every tag against the register and its eligibility rules"
  - `sim/lab/d3_article/README.md:28` (cited): "each ID exists; status is `REVIEWED-SAME-PROVIDER` or `REVIEWED-CROSS-PROVIDER`"
  - `sim/lab/d3_article/README.md:31` (cited): "| `[HYPOTHESIS]`, `[OPEN_QUESTION]` | Classification labels | — |"
  - `sim/lab/d3_article/README.md:32` (cited): "KEY is a key of the `REFERENCES.md` table"
  - `sim/lab/d3_article/README.md:33` (cited): "| the path exists in the repository |"
  - `sim/lab/d3_article/README.md:42` (cited): "must carry a tag. This is a heuristic"
  - `sim/lab/d3_article/README.md:54` (cited): "every untagged body sentence must appear verbatim (whitespace-normalized) in `untagged_allowlist.txt`, a hand-audited list of non-substantive sentences"
- **Reasoning:** The allowlist clause and the tag requirement are supported (lines 42 and 54). The clause 'a script checks every tag against the register and its eligibility rules' omits a restriction the target's own table states: only reg-type tags are checked against the register (line 28); ESTABLISHED keys are checked against REFERENCES.md (line 32); PROVENANCE tags are checked only for path existence (line 33); and classification labels have no check (line 31, cell '—'). The omission materially widens what the reader is told was machine-checked: MISSING-PREMISE. Adjacent reading NEEDS-REWORDING, if 'its eligibility rules' is read as each tag type's own rule.
- **Proposed wording, copied verbatim from `data/lab/article_provenance_census-t1230-f68ff6/verdicts.csv#unit_id=P25:advisory_wording`:**

  > Substantive sentences are meant to carry a tag, and a script checks every register tag against the register and its eligibility rules (provenance tags only for the existence of the cited path, and classification labels not at all); any sentence without a tag must appear on a hand-audited list of non-substantive sentences [PROVENANCE: sim/lab/d3_article/README.md].

- **Gating:** recorded owner decision: NONE-RECORDED-IN-INPUTS; recorded checker: none recorded; matrix row blocker: ART:95:8=none; checker (mechanical, Addendum 1 A2): MECHANICAL: python3 -I sim/lab/d3_article/check_article.py --log data/lab/d3_article/check_pass.log (pointer at publication/2026-12/POPULAR_SCIENCE_ARTICLE.md:9; command at sim/lab/d3_article/README.md:18).

### E5 — `ART:125` (units: ART-02, P33)

- **Defective text** (SHA-256 `5eae376c94ed7ae6e096068f6968c9d744f3a7b79e85ce2b22c035e8ce9510f0`):

  > The repository holds the code, the data, the pre-registrations, the review records and the claims register behind every tagged sentence in this article [PROVENANCE: publication/2026-12/CLAIMS_REGISTER.md].

- **Persistence:** PRESENT (current line 125 of `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md`).
- **Readiness row (12-30 matrix):** `ART:123:10` (READY-AS-LABELLED).
- **Source class, ART-02 (t1230-2578fc):** MISSING-PREMISE (`data/lab/ready_rows_spotaudit-t1230-2578fc/verdicts.csv#unit_id=ART-02:verdict`).
- **Source class, P33 (t1230-f68ff6):** MISSING-PREMISE (`data/lab/article_provenance_census-t1230-f68ff6/verdicts.csv#unit_id=P33:verdict`); recorded borderline, adjacent reading ERROR-FOUND (`data/lab/article_provenance_census-t1230-f68ff6/verdicts.csv#unit_id=P33:borderline`).
- **Re-adjudication (this task):** **MISSING-PREMISE**; borderline: yes; adjacent reading: NEEDS-REWORDING.
- **Primary-source quotes** (machine-checked by `quote_check.py`):
  - `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md:125` (sentence): "the review records and the claims register behind every tagged sentence in this article [PROVENANCE: publication/2026-12/CLAIMS_REGISTER.md]"
  - `publication/2026-12/CLAIMS_REGISTER.md:3` (cited): "**source** (repository path + line, or a verified reference)"
  - `publication/2026-12/CLAIMS_REGISTER.md:26` (cited): "Where the accepting record's review text is withheld, claim-level coverage cannot be checked"
  - `publication/2026-12/CLAIMS_REGISTER.md:754` (cited): "Its review text is **withheld** (`review: null`)"
  - `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md:23` (context): "[ESTABLISHED: ref needed]"
- **Reasoning:** The cited register states that a source may be 'a verified reference' (external to the repository) and that some accepting records have their review text withheld (rule (e), e.g. line 754). So the repository does not hold the review text behind every register-tagged sentence. The universal 'behind every tagged sentence' omits this materially narrowing qualification: MISSING-PREMISE. The article's own uncited [ESTABLISHED: ref needed] tags (e.g. line 23) are further tagged sentences with no source yet. Adjacent reading NEEDS-REWORDING, if 'review records' is read as the existence of record files, which the register confirms even where the text is withheld.
- **Proposed wording, copied verbatim from `data/lab/ready_rows_spotaudit-t1230-2578fc/verdicts.csv#unit_id=ART-02:proposed_wording`:**

  > The repository holds the code, the data, the pre-registrations, the review records (with withheld review texts and unreviewed or revision-mismatched revisions noted in the register) and the claims register behind every tagged sentence in this article (with remaining reference placeholders marked) [PROVENANCE: publication/2026-12/CLAIMS_REGISTER.md].

- **Proposed wording, copied verbatim from `data/lab/article_provenance_census-t1230-f68ff6/verdicts.csv#unit_id=P33:advisory_wording`:**

  > The repository holds the code, the data, the pre-registrations, the review records and the claims register behind every tagged sentence in this article (provenance-tagged sentences point to project files instead, some review texts are withheld, and remaining reference placeholders are marked) [PROVENANCE: publication/2026-12/CLAIMS_REGISTER.md].

- **Gating:** recorded owner decision: NONE-RECORDED-IN-INPUTS; recorded checker: none recorded; matrix row blocker: ART:123:10=none; checker (mechanical, Addendum 1 A2): MECHANICAL: python3 -I sim/lab/d3_article/check_article.py --log data/lab/d3_article/check_pass.log (pointer at publication/2026-12/POPULAR_SCIENCE_ARTICLE.md:9; command at sim/lab/d3_article/README.md:18).

## 2. Inter-audit concordance

| Location | Spot audit | Census | Audits: class / defective | Re-adj. | Re-adj. vs spot: class / defective | Re-adj. vs census: class / defective |
|---|---|---|---|---|---|---|
| `TR:40` | TR-03 ERROR-FOUND | -  | n/a / n/a | ERROR-FOUND | AGREE / AGREE | n/a / n/a |
| `ART:9` | ART-05 ERROR-FOUND | -  | n/a / n/a | CONSISTENT | DISAGREE / DISAGREE | n/a / n/a |
| `ART:99` | ART-04 ERROR-FOUND | P24 ERROR-FOUND | AGREE / AGREE | ERROR-FOUND | AGREE / AGREE | AGREE / AGREE |
| `ART:103` | -  | P25 MISSING-PREMISE | n/a / n/a | MISSING-PREMISE | n/a / n/a | AGREE / AGREE |
| `ART:125` | ART-02 MISSING-PREMISE | P33 MISSING-PREMISE | AGREE / AGREE | MISSING-PREMISE | AGREE / AGREE | AGREE / AGREE |

Disagreements are reported, not resolved. No source verdict is changed.

## 3. Readiness-row class changes (proposed, not applied)

| Row | Old class | Locations | Proposed (conservative) | Re-adj. | Re-adj. adjacent | Source | Source adjacent | Lenient | Reason |
|---|---|---|---|---|---|---|---|---|---|
| `ART:123:10` | READY-AS-LABELLED | ART:125 | **BLOCKED-BY-LIVE-ERROR** | BLOCKED-BY-LIVE-ERROR | READY-AS-LABELLED | BLOCKED-BY-LIVE-ERROR | BLOCKED-BY-LIVE-ERROR | READY-AS-LABELLED | ART:125 live (PRESENT): reradj MISSING-PREMISE (adjacent NEEDS-REWORDING); source ART-02=MISSING-PREMISE, P33=MISSING-PREMISE [adj ERROR-FOUND] |
| `ART:95:8` | READY-AS-LABELLED | ART:99;ART:103 | **BLOCKED-BY-LIVE-ERROR** | BLOCKED-BY-LIVE-ERROR | READY-AS-LABELLED | BLOCKED-BY-LIVE-ERROR | BLOCKED-BY-LIVE-ERROR | READY-AS-LABELLED | ART:99 live (PRESENT): reradj ERROR-FOUND (adjacent NEEDS-REWORDING); source ART-04=ERROR-FOUND, P24=ERROR-FOUND [adj MISSING-PREMISE]; ART:103 live (PRESENT): reradj MISSING-PREMISE (adjacent NEEDS-REWORDING); source P25=MISSING-PREMISE [adj ERROR-FOUND] |
| `ART:preamble` | READY-AS-LABELLED | ART:9 | **BLOCKED-BY-LIVE-ERROR** | READY-AS-LABELLED | BLOCKED-BY-LIVE-ERROR | BLOCKED-BY-LIVE-ERROR | BLOCKED-BY-LIVE-ERROR | READY-AS-LABELLED | ART:9 live (PRESENT): reradj CONSISTENT (adjacent ERROR-FOUND); source ART-05=ERROR-FOUND |
| `TR:36:3` | READY-WITH-DISCLOSED-LIMITATION | TR:40 | **BLOCKED-BY-LIVE-ERROR** | BLOCKED-BY-LIVE-ERROR | READY-WITH-DISCLOSED-LIMITATION | BLOCKED-BY-LIVE-ERROR | READY-WITH-DISCLOSED-LIMITATION | READY-WITH-DISCLOSED-LIMITATION | TR:40 live (PRESENT): reradj ERROR-FOUND (adjacent NEEDS-REWORDING); source TR-03=ERROR-FOUND [adj NEEDS-REWORDING] |

The conservative class is `BLOCKED-BY-LIVE-ERROR` if the location is live and the re-adjudication or any source audit reads it as defective. 'Lenient' means defective only if every reading (re-adjudication, its adjacent reading, each source verdict and each source adjacent reading) is defective. The 12-30 matrix rule set was not re-run (PREREG §8). The class name `BLOCKED-BY-LIVE-ERROR` is borrowed from the matrix vocabulary **by analogy** (Addendum 2 B2). Its governing rule in the matrix was neither inspected nor re-run. Every existing matrix row in that class carries a non-empty blocker, and some have no live ERROR-FOUND/MISSING-PREMISE verdict, whereas all four rows here have blocker `none`. The matrix rule might therefore assign a different class.

## 4. Non-blocking census NEEDS-REWORDING units (persistence check only)

| Unit | Recorded verdict | Recorded line | Current line(s) | Persistence | Text SHA-256 |
|---|---|---|---|---|---|
| P02 | NEEDS-REWORDING | 13 | 13 | PRESENT | `81ab27b31cde1349f80a7b43fd99201e7a8b4fc8950cc33124ba921798d0cf91` |
| P08 | NEEDS-REWORDING | 17 | 17 | PRESENT | `d4c7d10673881490d42a1fb75824607dd8bee741589f32530b5fda2c9a7cb1d8` |
| P13 | NEEDS-REWORDING | 27 | 27 | PRESENT | `59b3b4e227973aba24ba18a310bec75ff5870be746a74210719eebf2e42afd97` |
| P16 | NEEDS-REWORDING | 45 | 45 | PRESENT | `1489ea56d64ed471352275dc3b6895eeff37133433901f1face866f1e91e508b` |
| P29 | NEEDS-REWORDING | 109 | 109 | PRESENT | `c4c0ab7a82f5a8f0e90f66edf25628f1955078130d21ad946297c58882bef36b` |
| P32 | NEEDS-REWORDING | 111 | 111 | PRESENT | `98602a0bde13fca1a346756aadd521d0cd6cf777b5b92ef232654e91226545ba` |
