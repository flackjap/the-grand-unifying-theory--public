# Task report — D2 Section 1 (standalone draft) and pre-registered N3 overreach audit (task t1222-d40302)

Author: Claude (research-author role), 2026-12-22. Drafting and audit only. No new physics computation, no register change, no edit to `publication/2026-12/**`, `docs/standards/**` or any frozen file. Status of everything here: UNREVIEWED.

## 1. Question

(Q1) Can Section 1 state the Dynamic-Space Hypothesis and the neutrality rules exactly as the sources give them (verbatim, with file:line locators, translations labelled), state which model classes and evidence levels the report's results concern, and list the conclusions about the foundational hypothesis they cannot support? (Q2) Do the current `TECHNICAL_REPORT.md` and `POPULAR_SCIENCE_ARTICLE.md` contain N3 overreach sentences, and where?

Success and failure conditions were fixed in `PREREG.md` §1 before any scan or checker run (sealed 2026-12-22T10:27:27Z; SHA-256 `6445a091…57d0` in `PREREG.sha256.txt`).

## 2. Method

1. Preregistration (`PREREG.md`): Section 1 structure, detector lexicon, sentence-splitting rule, adjudication categories OK / OVERREACH / AMBIGUOUS, 14 checker rules and 20 negative controls. §0 of the PREREG discloses what was read before sealing. The article was not opened before sealing.
2. Detector: `python3 -I sim/lab/d2_report/section1-t1222-d40302/audit_overreach.py`, run on both publication files as they are in this snapshot (input SHA-256: TR `5ce6df7b…5d0`, article `e16d654b…5172`; full values in `data/lab/d2_report/section1-t1222-d40302/SHA256SUMS.txt`). Every hit was adjudicated by hand in `adjudications.json`, and the audit fails if any hit is unadjudicated.
3. Determinism: two further runs into the scratch area were byte-identical to the committed CSVs (`audit_run.log`: 4 × IDENTICAL).
4. Draft: `SECTION1_DRAFT.md`, checked by `check_section1.py` (PASS: 46 units, 45 quotations verified verbatim at their locators, 20 register citations, 14 unreg rows; `check_pass.log`). Negative controls: `run_negative_controls.py`, all 20 rejected with the named rule, baseline PASS (`negative_controls.log`).

## 3. Results

### 3.1 Overreach audit (pre-registered tally)

| File | Lines* | Sentences | Hits | OK | OVERREACH | AMBIGUOUS |
|---|---|---|---|---|---|---|
| `TECHNICAL_REPORT.md` | 1149 | 2017 | 6 | 6 | 0 | 0 |
| `POPULAR_SCIENCE_ARTICLE.md` | 128 | 260 | 3 | 3 | 0 | 0 |

\*newline-separated segments (`wc -l` + 1).

- **[NUMERICAL_OBSERVATION]** Detector hits: TR:112:1 and TR:396:1 ("HYPOTHESIS" is a unit label for technical sub-hypotheses), TR:117:1 ("hypotheses" = theorem premises), TR:188:1, TR:314:2, TR:452:1 (negated N3 scope sentences of §3.10, §3.21, §4.7), ART:111:1, ART:111:2, ART:116:6 (negated N3 sentences, one restating the neutrality standard §7 wording). All 9 are OK. Reasons per hit are in `overreach_hits.csv`. [scope: the two files at the recorded SHA-256 values, under the fixed lexicon; a candidate detector, not a semantic proof]
- **Findings for a later correction task (pre-registered):** none. No hit was adjudicated OVERREACH or AMBIGUOUS.

### 3.2 Post-hoc reading (disclosed; not pre-registered; not part of the tally)

The lexicon cannot see every way of framing results as evidence, so after the scan the author read the whole article and every TR line that contains a hypothesis token (`dynamic-space`, `space itself`, `foundational`, `matter is`, `motion of space`): 16 TR lines.

- **[OPEN_QUESTION]** PH1 (`POPULAR_SCIENCE_ARTICLE.md:6`, sentence 2, headline zone): "This article reports what one research project's computations and derivations support on that question so far, and where they stop". "That question" is sentence 1's "Could particles be knots of motion in space rather than objects placed in it", i.e. the foundational question. The detector misses it because the sentence has no hypothesis token. One reading is that the results bear on the question as evidence, which would conflict with the article's own N3 sentences (lines 111 and 116). The other reading is that "support" refers to the model results that the article goes on to report. Post-hoc category: AMBIGUOUS. This is a **candidate for the correction task** (for example "what … found about models motivated by that question"). [scope: one article sentence]
- **[OPEN_QUESTION]** PH2 (`POPULAR_SCIENCE_ARTICLE.md:17`): this is a paraphrase-fidelity point, not an N3 overreach. The article renders v1.0 §2 as "two faces of one underlying structure" (source line 76: "manifestacije jedne fundamentalne fizičke strukture", manifestations of one fundamental physical structure), "self-sustaining configuration" (line 78: "stabilna", stable) and "tied to how those configurations move and are organized" (line 80). It is offered to the correction task for a check against §1.1 of the draft. [scope: one article paragraph]
- **[OPEN_QUESTION]** PH3 (`POPULAR_SCIENCE_ARTICLE.md:61`): the sentence "If matter is a disturbance of a shared structure, two lumps should feel each other through it", sourced to v1.0 §2, is followed directly by the scoped CL1 two-body attraction result. The next sentence is explicitly scoped ("In this model's constrained in-phase two-body computations"), so the post-hoc reading is OK. A careful reader might still take the juxtaposition as illustration. This is noted only. [scope: one article paragraph]
- **[NUMERICAL_OBSERVATION]** PH4: all 16 TR lines with hypothesis tokens either name the hypothesis (title, outline) or deny any bearing on it (lines 44, 188, 314, 452, 453, 561, 592, 669, 762, 828, 938, 961, 1011, 1140). Three of them use "bears neither for nor against" (lines 561, 762, 1140), which the lexicon does not contain. All of these are negated. No TR overreach was found post hoc. [scope: TR at the recorded SHA-256; post-hoc read by one author]
- **[OPEN_QUESTION]** PH5 (outside the audit scope; frozen or historical files, not to be edited): the Sinteza (line 13) says naive realizations are "strogo opovrgavaju" (strictly refuted), and Dossier v2 (line 25) says some are "Odbačeni u testiranim formulacijama" (rejected in the tested formulations). Both scope the rejection to realizations and formulations, not to the hypothesis. They are recorded only because Section 1 cites these files as secondary sources.

### 3.3 Section 1 draft

- **[NUMERICAL_OBSERVATION]** `SECTION1_DRAFT.md` has §§1.1–1.7 as preregistered. Every unit carries exactly one label and one scope tag, and every one of its 45 quotations is verbatim at its locator (rule Q). Serbian quotations carry the author's translation, labelled as such and kept out of the quotation brackets (rule T). The draft contains no sentence that ties the hypothesis to evidence without a negation (rule G). Command: `python3 -I sim/lab/d2_report/section1-t1222-d40302/check_section1.py`. [scope: the draft at this commit]
- **[OPEN_QUESTION]** The draft reports two source disagreements verbatim and does not resolve them. D1: Dossier v2 line 18 has "na fundamentalnom nivou postoje samo prostor i kretanje" (at the fundamental level there exist only space and motion), tagged `[U]`, against v1.0 Axiom 1 (line 76) and the modal summary (line 11). D2: the Sinteza (lines 19–23) gives a four-axiom restatement tagged `[U]`, with a different Axiom 3 verb ("mere", measure) and Axiom 4 merged with the gravity hypothesis.

## 4. Deviations from PREREG

- **DV1 (first checker run failed; draft fixed, rules unchanged).** The first run of `check_section1.py` reported 5 failures, all of them draft defects. (a) Rule L counted the bold `**[U]**`/`**[P]**` markup inside two quotations (v1.0 lines 66, 90) and one Sinteza quotation (line 19) as extra labels. The quotations were narrowed to start after the tag, and the tag is now stated outside the quotation, so each quotation is still verbatim at its locator. (b) The editorial format line showed the quotation brackets literally and was reworded. (c) One locator was wrong (`SECTION2_DRAFT.md:18` → `:20`). No checker rule, lexicon or category was changed after any run.
- **DV2 (rule C implementation).** PREREG §5 says "class table of the Section 2 draft". That draft has no class table (the table is in the Section 2 PREREG §2), so the checker reads class IDs from the draft's `### 2.x CLn —` headings. This was decided when the checker was written, before its first run.
- **DV3 (editorial outputs not named in PREREG).** The `lines` column definition, and the exclusion of `check_pass.log` and `negative_controls.log` from `SHA256SUMS.txt` (they are regenerated by the checks), are documented in the sim README.
- The checker's direct-phrase regex was simplified before its first run. This is not a deviation, but it is recorded here.

## 5. Section 1 open questions

1. Which wording of the hypothesis does the owner endorse where the sources disagree (D1, D2)? This is an owner decision. The draft follows the task's assumption that v1.0 §2 is primary.
2. `publication/2026-12/README.md:13` requires "at least `REVIEWED`" for article claims, while `CLAIMS_REGISTER.md:7` requires `REVIEWED-SAME-PROVIDER`. The draft quotes both and does not reconcile them.
3. N3 statements and the neutrality principles are labelled MODEL_ASSUMPTION, following the precedent of the Section 2 draft (U2-2) and §§3.21, 4.18, 7.10. The lab vocabulary has no kind for methodological rules.
4. §1.4 relies on the class IDs of the Section 2 draft, which is itself UNREVIEWED.
5. Splicing into the TR shifts locators and changes the TR hash pinned by rule H. Integration is a separate task.
6. The detector's recall is limited by its lexicon (see PH1, PH4). A cross-provider semantic read of both publication files is still needed before release.
7. PH1 is offered to the correction task as an AMBIGUOUS candidate, even though it is not a pre-registered finding.

## 6. Model-assumptions register (neutrality standard §3)

### Model assumptions register — none (no model introduced) (research/track-d/D2-section1-t1222-d40302)
| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | No model introduced; the foundational hypothesis is quoted, not modelled | NOT APPLICABLE | v1.0 dossier §2 |
| Mathematical model | none | NOT APPLICABLE | — |
| Discretization | none | NOT APPLICABLE | — |
| Regulator / cutoff | none | NOT APPLICABLE | — |
| Boundary conditions | none | NOT APPLICABLE | — |
| Other numerical choices | Text audit only: fixed lexicon and sentence-split rule (PREREG §3) | COMPUTATIONAL (text processing) | `audit_overreach.py` |
| Excitation ladder X0–X5 | Not assessed here; §1.4 restates TR §3.3 for CL1 without re-adjudication | NOT APPLICABLE | TR:74–83 |
| Geometric facets | NOT APPLICABLE | | |
| Result type | Drafting and text audit; no existence, stability, formation or construction result | | |
| Scope sentence (N3) | "This audit holds for the two publication files at the recorded SHA-256 values under the pre-registered lexicon; it says nothing about the physics of any model or about the foundational hypothesis." | | |

## 7. Repository checks (summary lines; run in this workspace snapshot, not a git checkout)

- `make verify`: SUMMARY: 30 passed, 0 failed (exit 0).
- `make replay-check`: REPLAY REGRESSION CHECKS: 82 passed, 0 failed; BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed. The single-field corruption negative control failed 1/82 as required (exit 0).
- `make stage0-verify`: VERIFIED OK, both optimization levels (exit 0).
- Toolchain: Python 3.14.8.

## 8. Files

`research/track-d/D2-section1-t1222-d40302/{PREREG.md, PREREG.sha256.txt, SECTION1_DRAFT.md, REPORT.md}`; `sim/lab/d2_report/section1-t1222-d40302/{audit_overreach.py, adjudications.json, check_section1.py, run_negative_controls.py, README.md}`; `data/lab/d2_report/section1-t1222-d40302/{overreach_hits.csv, overreach_totals.csv, audit_run.log, check_pass.log, negative_controls.log, SHA256SUMS.txt}`.
