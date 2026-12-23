# Post-Freeze Agreement Comparison (`t1223-e46c1c` vs. `t1222-d40302`)

> **Immutability attestation:** All verdicts in `data/lab/d3_article_n3audit-t1223-e46c1c/verdicts.csv` were finalized and hashed in `data/lab/d3_article_n3audit-t1223-e46c1c/verdicts_freeze.sha256.txt` **before** any file under `research/track-d/D2-section1-t1222-d40302/**` or `data/lab/d2_report/section1-t1222-d40302/**` was opened. No byte of `sentences.csv`, `verdicts.csv`, or `superseding_check.csv` was modified after freezing.
>
> **Frozen SHA-256 receipts (`verdicts_freeze.sha256.txt`):**
> - `sentences.csv`: `87bfe6fcec30c59f6484319264a5980fad936f5240f76d12fa0c78307c340841`
> - `verdicts.csv`: `82b7c8f78bf1681616c0d4ea5a3e81f542477875a8d46fc427ab771407c7e9e4`
> - `superseding_check.csv`: `ee175f7d8e19f43888d917d4bb8fde08636cc81941ec5a41b54ae1fdfc023c1d`

---

## 1. Input Alignment and Scope Differences

- **[NUMERICAL_OBSERVATION]** Both audits evaluated the exact same byte-identical `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md` (SHA-256 `e16d654b87a6990fbffe4775be5929512b41422ca10a8d928074afaa886a5172`). [scope: pinned article hash in `inputs_sha256.txt` and `data/lab/d2_report/section1-t1222-d40302/overreach_totals.csv`]
- **[DERIVATION]** (premises: `PREREG.md` §4 of this task vs. `t1222-d40302` `REPORT.md` §3.1) The sentence counts differ (233 body sentences here vs. 260 in `t1222-d40302`) solely because this task's independent extractor excludes ATX headings and standalone HTML comment lines and protects bracketed tags, inline code spans, filenames, and decimal numbers from splitting, whereas `t1222-d40302`'s script scanned all lines. All 6 targeted items in `t1222-d40302` map cleanly by line number and exact text to our extracted `sentence_id`s. [scope: sentence-segmentation comparison on the pinned article]
- **[DERIVATION]** (premises: `.lab/TASK.json` vs. `research/track-d/D2-section1-t1222-d40302/REPORT.md` §1–§3) The two audits differ in rubric breadth: `t1222-d40302` audited N3 overreach only (via a pre-registered lexicon detector plus a disclosed post-hoc full read), whereas `t1223-e46c1c` audited N3 overreach, Kind overstatement, and superseding/qualifying dated register notes across every body sentence blindly. [scope: methodological scope comparison]

---

## 2. Item-by-Item Comparison: `t1222-d40302` Detector Hits and `PH1`–`PH3`

| `t1222-d40302` Item | Type in `t1222-d40302` | Line | Mapped `t1223-e46c1c` ID(s) | `t1222-d40302` Label | `t1223-e46c1c` Frozen Verdict | Agreement Class | Notes |
|---|---|---|---|---|---|---|---|
| `ART:111:1` | Pre-registered lexicon hit | 111 | `S217` | `OK` | `OK` | `EXACT_AGREE` | Both confirm explicit negated N3 scope sentence (`"neither confirm nor exclude the foundational hypothesis"`). |
| `ART:111:2` | Pre-registered lexicon hit | 111 | `S218` | `OK` | `OK` | `EXACT_AGREE` | Both confirm accurate restatement of Neutrality Standard §7 preferred wording (`"A failed model excludes that construction..."`). |
| `ART:116:6` | Pre-registered lexicon hit | 116 | `S224` | `OK` | `OK` | `EXACT_AGREE` | Both confirm Conclusions negated N3 scope sentence (`"scoped to the classical two-field model on flat spacetime and neither confirm nor exclude the foundational hypothesis"`). |
| `PH1` | Post-hoc reading (not pre-registered) | 6 | `S003` | `AMBIGUOUS` (post-hoc) | `AMBIGUOUS` (blind, pre-registered) | `EXACT_AGREE` | Independent blind cross-provider confirmation: `"what one research project's computations and derivations support on that question so far"` following the foundational hypothesis question (`S002`) admits both a neutral evidential-warrant reading (`OK`) and an N3-overreach reading implying support for DSH. |
| `PH2` | Post-hoc reading (paraphrase note) | 17 | `S019`, `S020`, `S021` | Not N3 overreach (`OK` under N3; paraphrase-fidelity note) | `OK` | `EXACT_AGREE` | Both judge line 17 free of N3 overreach. See Post-Hoc Note 1 below on Serbian-to-English paraphrase fidelity (outside this task's rubric). |
| `PH3` | Post-hoc reading | 61 | `S094`, `S095` | `OK` | `OK` | `EXACT_AGREE` | Both judge `"If matter is a disturbance of a shared structure, two lumps should feel each other through it"` followed immediately by `"In this model's constrained in-phase two-body computations..."` to be `OK` because the model result is explicitly scoped. |

**Targeted-set result (6 items):** **[NUMERICAL_OBSERVATION]** **6/6 `EXACT_AGREE`** (3/3 on pre-registered detector hits; 3/3 on post-hoc items `PH1`–`PH3`). [scope: the 6 named article items of `t1222-d40302` compared against frozen `verdicts.csv`]

---

## 3. Discrepancies: Findings Unique to Either Audit

### 3.1 Flagged by `t1223-e46c1c` (blind) and NOT flagged by `t1222-d40302`

| `sentence_id` | Line | Section | Frozen Verdict | Cited Entry & Governing Note | Why `t1222-d40302` Did Not Flag It |
|---|---|---|---|---|---|
| `S176` | 89 | §7 (`The value of being wrong`) | `AMBIGUOUS` | `B4S-24` (`r4` note: conditional characterization in $\mathbf{X}$ under assumed (A2)–(A3), `B4K-25`) | `t1222-d40302` audited N3 overreach only, not live-register superseding/qualifying dated notes. |
| `S222` | 116 | `Conclusions` (headline) | `AMBIGUOUS` | `B4K-17` (`r4` note: `"Answered conditionally: the continuum l=0 count holds in X under the assumed (A1)–(A3)..."`) | Same reason: register-qualification check was outside `t1222-d40302`'s scope. |

### 3.2 Flagged by `t1222-d40302` and NOT flagged by `t1223-e46c1c`

- **None** (0 items). Every item flagged as `AMBIGUOUS` or `OVERREACH` by `t1222-d40302` (namely `PH1` = `S003`, post-hoc) was independently flagged with the exact same verdict (`AMBIGUOUS`) by `t1223-e46c1c` blindly.

---

## 4. Quantitative Agreement Metrics

All corpus-wide metrics below are evaluated on the 233 extracted body sentences of `POPULAR_SCIENCE_ARTICLE.md` (binary collapse: `OK` vs. `non-OK`, plus sensitivity splits per `PREREG.md` §7). **[NUMERICAL_OBSERVATION]** (computed via Python from frozen `verdicts.csv` and `t1222-d40302` `REPORT.md`/`overreach_hits.csv`):

| Comparison Regime | $N$ | Both `non-OK` ($a$) | Only `t1223` `non-OK` ($b$) | Only `t1222` `non-OK` ($c$) | Both `OK` ($d$) | Raw Agreement $p_0$ | Cohen's $\kappa$ | Gwet's $AC_1$ | Flagged Jaccard $J$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Targeted 6 items (3 hits + `PH1`–`PH3`, incl. post-hoc `PH1`) | 6 | 1 | 0 | 0 | 5 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| Full corpus vs. `t1222` **pre-registered lexicon only** (0 flagged) | 233 | 0 | 3 | 0 | 230 | 0.9871 | 0.0000* | 0.9870 | 0.0000 |
| Full corpus vs. `t1222` **incl. post-hoc `PH1`** (1 flagged) | 233 | 1 | 2 | 0 | 230 | 0.9914 | 0.4968* | 0.9913 | 0.3333 |
| Full corpus, **N3-only scope** (excl. register-note items `S176`, `S222`) vs. `t1222`+post-hoc | 233 | 1 | 0 | 0 | 232 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| Full corpus, **strict violations only** (excl. `AMBIGUOUS`) | 233 | 0 | 0 | 0 | 233 | 1.0000 | undef. (0/0)* | 1.0000 | undef. (0/0) |

*\*Prevalence-paradox note (`ESTABLISHED` statistical property of Cohen's $\kappa$, e.g., Gwet 2008 / Feinstein & Cicchetti 1990 — not retrieved in session; noted methodologically only): when `OK` prevalence exceeds 98%, Cohen's $\kappa$ becomes degenerate or severely deflated even at >98.7% raw agreement; Gwet's $AC_1$ and the raw confusion cells $(a,b,c,d)$ plus Jaccard $J$ on flagged sentences are therefore reported alongside $\kappa$.*

---

## 5. Interpretation and Post-Hoc Notes (Frozen Verdicts Unchanged)

1. **Cross-provider confirmation of `t1222-d40302`'s main conclusion:** **[DERIVATION]** (premises: frozen `verdicts.csv` and `t1222-d40302` `REPORT.md` §3) An independent, blind, cross-provider full-sentence semantic read confirms `t1222-d40302`'s central finding on `POPULAR_SCIENCE_ARTICLE.md`: there are **0 definite `N3-OVERREACH` violations** in the pinned article, and the single N3-related candidate requiring editorial attention is indeed **`S003` (`PH1`, line 6)**, judged `AMBIGUOUS` independently by both providers. [scope: pinned `POPULAR_SCIENCE_ARTICLE.md` under the frozen rubric]
2. **Confirmation of lexicon-detector blind spot:** Comparing against `t1222-d40302`'s pre-registered lexicon detector alone ($J = 0.0000$, 0/3 flagged) empirically confirms `t1222-d40302`'s own caveat that keyword-based detection misses framing-based ambiguity (`S003`/`PH1`) and cannot evaluate live-register superseding/qualifying notes (`S176`, `S222`).
3. **POST-HOC NOTE 1 (`PH2`, line 17 — frozen verdict `OK` unchanged):** `t1222-d40302` noted that line 17 paraphrases Serbian source v1.0 §2 ("manifestacije jedne fundamentalne fizičke strukture" → "two faces of one underlying structure"; "stabilna" → "self-sustaining"). Checking Serbian-to-English quotation fidelity against v1.0 §2 was outside `t1223-e46c1c`'s pre-registered rubric (N3 overreach, Kind overstatement, live-register superseding notes), so `S019`–`S021` properly remain `OK` in frozen `verdicts.csv`; this observation agrees with `t1222-d40302`'s classification of `PH2` as a non-N3 paraphrase-fidelity check for a later editorial task.
4. **POST-HOC NOTE 2 (scope sentence):** This agreement comparison concerns text-provenance and semantic-compliance auditing only. It establishes no physics, changes no register cell or status, is not peer review, and bears neither for nor against any physical model or the foundational Dynamic-Space Hypothesis (Neutrality Standard N3).
