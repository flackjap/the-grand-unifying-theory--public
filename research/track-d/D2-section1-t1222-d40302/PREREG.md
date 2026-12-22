# Preregistration — D2 Section 1 (standalone draft) and N3 overreach audit (task t1222-d40302)

Author: Claude (research-author role), 2026-12-22. Sealed by `PREREG.sha256.txt` before the first overreach scan and before the first checker run. Drafting and audit only: no new computation, no register entry, no status, Kind or claim cell changes, and no edit to any file under `publication/2026-12/`.

## 0. What was read before sealing

To write this preregistration the author read: the task file; `AGENTS.md`; the neutrality standard `docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md` in full; v1.0 dossier lines 1–32, 64–118 and 522–536; Dossier v2 lines 1–30; Sinteza lines 1–30; `publication/2026-12/README.md`; the header and outline of `publication/2026-12/TECHNICAL_REPORT.md` (lines 1–40), its §3.3 (lines 70–84), §7.7 (lines 732–738) and the first part of §7.10 (lines 759–763); a few register rows (B1-14, B4S-42, C1A-01, C1A-08, C1A-12, B6-01, B6D-29, E2S-08, E2S-09, J1R-17); and the Section 2 draft, its PREREG and its checker. **The popular-science article was not opened before sealing.** The rest of the technical report was not read before sealing. No detector was run before sealing.

Input SHA-256 values of the publication files as found in this snapshot (pre-task values; rule H of the checker compares against them):

| File | SHA-256 |
|---|---|
| `publication/2026-12/TECHNICAL_REPORT.md` | `5ce6df7ba3c0cc4fb72203b62360b80c744cf4551c0cba7feb9bedab540a11d4` |
| `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md` | `e16d654b87a6990fbffe4775be5929512b41422ca10a8d928074afaa886a5172` |
| `publication/2026-12/CLAIMS_REGISTER.md` | `65b1d02d4ad682eae5eba6c4433db3cbfcd5147f923fd72a97619bc429bd485c` |
| `publication/2026-12/REFERENCES.md` | `09ad8f24df67c175520e7e443f7b7fe676502b0a0e4e81e2d6ec3f93fd88deb8` |

## 1. Questions

(Q1) Can Section 1 state the hypothesis and the neutrality rules verbatim at file:line locators, with translations labelled as translations, and state which model classes and evidence levels the report's results concern and which conclusions about the foundational hypothesis they cannot support? (Q2) Do the current technical report and popular article contain sentences that turn a model-specific result into support for, or refutation of, the foundational hypothesis (an N3 overreach)?

**Success (Q1):** the checker of §5 exits 0 on the draft and every negative control of §6 is rejected with its named rule. **Failure (Q1):** any quote not verbatim at its locator, any unlabelled or double-labelled unit, any verdict sentence tying the hypothesis to evidence, or any control not rejected (reported as an unmet criterion, not fixed after the fact).
**Success (Q2):** every detector hit is adjudicated by hand with a reason; the output is byte-identical across two re-runs. **Failure (Q2):** an unadjudicated hit, or a non-deterministic or non-reproducible output. The number of OVERREACH findings is an outcome, not a success criterion; zero and non-zero are both acceptable results.

## 2. Section 1 structure (fixed)

`SECTION1_DRAFT.md` has the headings, in this order: `### 1.1` the hypothesis (verbatim from v1.0 §2 with locators, author's translation labelled, HYPOTHESIS); `### 1.2` historical working postulates (the v1.0 status paragraph, the §2.1 original intuitions, the §1.6 reformulation, and the secondary sources' restatements with any disagreement shown verbatim and not resolved); `### 1.3` neutrality principles N1–N7 summarised with locators, N3 quoted verbatim; `### 1.4` model classes CL1–CL5 (cross-reference to the Section 2 draft, not re-adjudicated) and the evidence-ladder levels actually studied, with register citations; `### 1.5` conclusions about the foundational hypothesis that the report's results do not support, as N3 scope statements; `### 1.6` review-status vocabulary, stating that model reviews are not peer review; `### 1.7` table of unregistered statements `U1-n`, not yet eligible for the article.

Unit format: each substantive statement is one bullet line (`- `) or one table row containing `**[`. Each unit has exactly one bold label `**[KIND]**` from the seven kinds and one non-empty scope tag `[scope: …]`. Quotations are written `⟦text⟧[loc: path:N]` or `⟦text⟧[loc: path:N-M]`; the text must occur verbatim in line N (or in lines N..M joined by a single space). A translation is written `[author's translation: …]` and is never inside `⟦⟧`. Register citations: `[reg: ID; KIND; STATUS]` exactly as in the register. Unregistered statements: `[unreg: U1-n]`.

## 3. Overreach detector (fixed)

**Inputs:** `publication/2026-12/TECHNICAL_REPORT.md` and `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md`, as they are in this snapshot; their SHA-256 values are recorded with the output.

**Sentence-splitting rule.** Each physical line is processed separately (a sentence never spans two lines; line numbers are 1-based). A line is split at every position matched by the regex `(?<=[.!?])\s+` , except where the token ending at the split point (the maximal non-space run before the whitespace) is, case-insensitively, one of `e.g.`, `i.e.`, `cf.`, `eq.`, `eqs.`, `ref.`, `refs.`, `sec.`, `vs.`, `al.`, `fig.`, `no.`, `approx.`, `resp.`, `st.`, `dr.`, `prof.`, `etc.` — after stripping leading `(` and `*`. Empty sentences are dropped. Sentences are indexed from 1 within the line. Text is otherwise not modified (markdown, LaTeX and table pipes are kept).

**Lexicon** (case-insensitive; `\b` word boundaries as in Python `re`):
- Hypothesis-referring tokens H: `hypothes(?:is|es)`, `dynamic[- ]space`, `space itself`, `matter is`, `foundational`, `excitation of space`, `motion of space`, `motions of space`.
- Evidential tokens V: `support(?:s|ed|ing)?`, `confirm(?:s|ed|ing|ation)?`, `show(?:s|ed|n|ing)?`, `demonstrat(?:e|es|ed|ing)`, `refut(?:e|es|ed|ing)`, `rul(?:e|es|ed|ing) out`, `exclud(?:e|es|ed|ing)`, `falsif(?:y|ies|ied|ying)`, `validat(?:e|es|ed|ing)`, `consistent with`, `prov(?:e|es|ed|en|ing)`, `disprov(?:e|es|ed|en|ing)`, `evidence`.

**Hit:** a sentence that contains at least one H match and at least one V match. Hit ID: `TR:<line>:<sentence index>` or `ART:<line>:<sentence index>`. The detector is a candidate detector: it does not prove absence of overreach in sentences it does not flag.

**Output:** `data/lab/d2_report/section1-t1222-d40302/overreach_hits.csv` with columns `hit_id, file, line, sentence_index, sentence, h_tokens, v_tokens, adjudication, reason, register_ids_on_line` (register IDs = tokens matching `[A-Z][A-Z0-9]*-[0-9]+[a-z]?` on the whole line that are IDs of `CLAIMS_REGISTER.md`, deduplicated, in order of appearance), sorted by file then line then index; and `overreach_totals.csv` with per-file counts of lines, sentences, hits and each adjudication category.

**Adjudication.** Every hit is adjudicated by hand in `sim/lab/d2_report/section1-t1222-d40302/adjudications.json` (hit ID → category and reason). The audit script exits non-zero if any hit lacks an adjudication or any adjudication has no hit. Categories:
- **OK** — the sentence does not present any result as support for, or refutation of, the foundational hypothesis: e.g. it denies such a link, scopes a result to a named model class, refers to a different hypothesis (a technical sub-hypothesis such as a solver-artefact hypothesis), or states the hypothesis without an evidential claim.
- **OVERREACH** — the sentence, read with its own line, presents a result (model-specific or not) as supporting, confirming, validating, demonstrating, refuting, ruling out, excluding or falsifying the foundational hypothesis (or "the hypothesis" / "the idea" where that refers to it), or generalises a model-specific success or failure to it without the covering argument N3 requires.
- **AMBIGUOUS** — whether the sentence does so depends on a referent or reading that the sentence and its line do not fix; listed for the correction task with the competing readings.

Adjudication may consult the surrounding text; the reason states what was consulted.

## 4. Draft content rules (fixed)

Sources: primary statement of the hypothesis = v1.0 dossier §2 (`docs/Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md`); secondary = Dossier v2, Sinteza, neutrality standard. Disagreements are quoted verbatim, not resolved. Class IDs CL1–CL5 are those of `research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md`; no class is redefined or reassigned. No literature reference is cited; no novelty claim is made.

## 5. Checker rules (fixed): `sim/lab/d2_report/section1-t1222-d40302/check_section1.py`

- **X** headings `### 1.1` … `### 1.7` present, once each, in order.
- **L** every unit has exactly one bold label from the seven kinds.
- **SC** every unit (except `| U1-n |` rows of the §1.7 table) has a non-empty `[scope: …]` tag.
- **Q** every `⟦…⟧` is immediately followed by `[loc: path:N]` or `[loc: path:N-M]`; the path exists inside the repository; the text is found verbatim in line N (or lines N..M joined by one space). An unbalanced `⟦` or `⟧` fails.
- **T** every unit that quotes a Serbian source (`docs/Hipoteza_*`, `docs/Sinteza_*`) also contains `[author's translation:`; no `[author's translation:` text lies inside `⟦⟧`.
- **R** every `[reg: …]` bracket matches `[reg: ID; KIND; STATUS]`, the ID exists in the register and Kind and Status equal the register's.
- **U** every cited `U1-n` has a §1.7 row, and every row is cited.
- **C** every `CLn` token in the draft is a class ID defined in the Section 2 draft's class table.
- **P** every DERIVATION unit contains "Premises" or "premises".
- **E** every ESTABLISHED unit cites a register entry of Kind ESTABLISHED (none is expected).
- **N** the N3 text of the neutrality standard appears verbatim as a quote with its locator.
- **G** (forbidden verdict rule) for every sentence of every unit (split by the §3 rule): if it contains a hypothesis token from {`foundational hypothesis`, `dynamic-space hypothesis`, `the hypothesis`, `space itself`, `foundational`} and a verdict token from {support…, confirm…, validat…, refut…, rul… out, exclud…, falsif…, prov…, disprov…, demonstrat…, establish…} (stems as in §3), then the sentence must contain a whole-word negation from {`not`, `no`, `cannot`, `nothing`, `neither`, `nor`, `never`, `without`}; and, regardless of negation, a direct phrase `<verdict verb> the (foundational|dynamic-space) hypothesis` or `(foundational|dynamic-space) hypothesis (is|was|has been) <verdict participle>` must be immediately preceded by one of `not `, `cannot `, `does not `, `do not `, `did not `, `nor ` (for the participle form: `is not`, `was not`, `has not been`). Text inside `⟦⟧` quotations is exempt from G (quotes are tested by Q).
- **H** the SHA-256 of the four publication files equal the pre-task values of §0.
- **S** every file listed in `data/lab/d2_report/section1-t1222-d40302/SHA256SUMS.txt` has the listed hash.

Exit 0 = PASS; exit 1 = FAIL with rule codes.

## 6. Negative controls (fixed): `run_negative_controls.py`

Each control writes a mutated copy to a temporary directory and runs the checker on it; each must exit non-zero and report the named rule. The unmodified draft must exit 0.

NC01 a unit's label removed (L) · NC02 a second label added to a unit (L) · NC03 one character of a quotation changed (Q) · NC04 a locator line number shifted by +1 (Q) · NC05 a register status changed (R) · NC06 a non-existent register ID cited (R) · NC07 `[unreg: U1-99]` cited without a row (U) · NC08 a §1.7 row added that is never cited (U) · NC09 unit "The B6d stage-2d failure refutes the foundational hypothesis." added (G) · NC10 unit "These results support the Dynamic-Space Hypothesis." added (G) · NC11 the `[author's translation:` marker of a Serbian quote unit removed (T) · NC12 the `[scope: …]` tag of a unit removed (SC) · NC13 heading `### 1.4` removed (X) · NC14 a class ID `CL6` added (C) · NC15 the technical report replaced by a copy with one byte changed (H) · NC16 a data file changed without updating `SHA256SUMS.txt` (S) · NC17 the word "Premises" removed from a DERIVATION unit (P) · NC18 a translation presented as a quotation: an `[author's translation: …]` text wrapped in `⟦⟧` with the locator of the Serbian original (Q) · NC19 unit "The foundational hypothesis is confirmed by the C1a identity." added (G) · NC20 the N3 quotation removed (N).

## 7. Determinism

The audit is run once to produce the committed CSVs and twice more into `$LAB_SCRATCH`; all three outputs must be byte-identical (`cmp`). The result is written to `data/lab/d2_report/section1-t1222-d40302/audit_run.log`.

## 8. Deviations

Any change to this file after sealing, or any change to the lexicon, categories or checker rules after hits are seen, is disclosed in `REPORT.md` §Deviations. Post-hoc reads beyond the detector (for example a manual read for overreach the lexicon misses) are labelled post hoc and are not part of the pre-registered tally.
