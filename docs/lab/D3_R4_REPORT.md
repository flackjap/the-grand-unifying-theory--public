# D3 r4 — correction-only closure of the three AMBIGUOUS findings (S003, S176, S222) of audit t1223-e46c1c

- **Task:** D3 r4 (Track D), task `t1223-66c8d0`, revision r0. Correction only. No computation, no register change, word-neutral.
- **Author / provider:** Claude (research author). Cross-provider review requested (Antigravity).
- **Date:** 2026-12-23.
- **Object:** `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md`. The three sentences flagged `AMBIGUOUS` by the merged blind cross-provider audit `research/track-d/D3-article-n3audit-t1223-e46c1c/REPORT.md` §3, plus the `*Editorial:*` banner (line 9).

**Classification legend:** [EST] ESTABLISHED · [MA] MODEL_ASSUMPTION · [DER] DERIVATION · [CC] CONDITIONAL_CONSTRUCTION · [NUM] NUMERICAL_OBSERVATION · [HYP] HYPOTHESIS · [OQ] OPEN_QUESTION. Each item carries its own N3 scope in brackets.

> **N3 scope sentence (whole report).** This task corrects the wording of three article sentences and one editorial line against the live claims register (SHA-256 `38dcf890…50d4b`, unchanged) and the neutrality standard. It changes no register cell or status, introduces no computation or derivation, and bears on no physical model (M-FLS or other). It bears neither for nor against the foundational Dynamic-Space Hypothesis.

---

## 1. Pre-registration (written before any edit)

### 1.1 Question

For each of S003 (line 6, title block), S176 (line 89, `[reg: B4S-24]`) and S222 (line 116, Conclusions, `[reg: B4K-17]`): does the sentence admit a reading that the live register (or, for S003, neutrality clause N3) does not support? If it does, can a minimal rewording remove that reading under the unchanged 5000-word ceiling, with no tag, number or other sentence changed?

### 1.2 Success and failure conditions (fixed before editing)

- **Success:** each finding is dispositioned APPLIED or CHALLENGED, with quoted register evidence. The checker passes with ≤ 5000 body words. Control outcomes equal the pre-edit baseline (51/52 rejected, C33 non-discriminating under OD-011). The sentence diff, made with the checker's own `split_sentences`, shows only the three flagged sentences changed and no sentence added or removed. Tags `[reg: B4S-24]` and `[reg: B4K-17]` are kept. S176 and S222 restrict the open point to the unconditional statement without presenting the conditional count as proven. S003 makes no evidential claim about the foundational hypothesis.
- **Failure:** any other body sentence changes. Or the word count exceeds 5000. Or any checker input, threshold or control logic changes. Or any control outcome changes without an anchor-only explanation. Or a tag is dropped or changed. Or a new number or ID appears. Or the conditional result is called proven. Or model results are framed as support or refutation of the foundational hypothesis.
- **Word budget (derived from the task):** baseline 4999, ceiling 5000. Net change over the three sentences is ≤ +1 word. The audit's proposals together add words (by the checker's count: S003 +4, S176 +1, S222 +1), so they cannot be applied verbatim.
- **Lexical constraint noted before drafting [NUM]:** `forbidden_phrases.txt` lists `proven  @od005` (allowed only with OD-005 and both tolerance readings) and `confirm*`. The rewordings therefore avoid "proven" and "confirm" entirely. [scope: checker inputs as hashed in §1.3]

### 1.3 Pre-edit hashes (SHA-256, recorded 2026-12-23 before any edit; also in `data/lab/d3_article/r4/inputs_sha256.txt`)

| File | SHA-256 | Audit/task-pinned | Match |
|---|---|---|---|
| `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md` | `e16d654b87a6990fbffe4775be5929512b41422ca10a8d928074afaa886a5172` | `e16d654b…5172` | **yes** |
| `publication/2026-12/CLAIMS_REGISTER.md` | `38dcf890ee8f72b23bae4bdb0e9b9254e464d3a9e284f9bacf6dec6db1650d4b` | `38dcf890…50d4b` | **yes** |
| `sim/lab/d3_article/check_article.py` | `c44bc59391ec934940a2a59518dbf7e2d18eb97d74b53c805992e9eda7f93dbd` | — | — |
| `sim/lab/d3_article/forbidden_phrases.txt` | `58fa02b13d46be2f0cc83f08176bb0aae3133d8f33c308f12cab4679412a90d0` | `PHRASES_SHA256` in checker | yes |
| `sim/lab/d3_article/approved_headings.txt` | `24257928f334e4390ff5e272643f77eeb95ddedbb552166ecd0fd5d5308d0dfa` | — | — |
| `sim/lab/d3_article/untagged_allowlist.txt` | `6a2ce5a05c4d269c799d5f3cec52537c67b10b5b0a7eac70d3f01abd81eb814c` | — | — |
| `sim/lab/d3_article/run_controls.py` | `fe07dcd441f23fc02d5f103930ee95115c2c7c8bb6c32d1c09ec47fed5bc08a0` | — | — |
| `sim/lab/d3_article/README.md` | `b744c5f4002a25322a8e9736f5f26a1edd459f48c9f66de82312f4badb77248d` | — | — |

- [NUM] Both pinned hashes match, so the audit's line numbers are valid. Each sentence was also located by its quoted text. [scope: snapshot at task start]
- [NUM] The committed `data/lab/d3_article/check_pass.log` was stale before this task: it names register `9a702dbf…` rather than the live `38dcf890…`. It is regenerated below. [scope: that log file]

### 1.4 Pre-edit baseline

- [NUM] `python3 -I sim/lab/d3_article/check_article.py`: `RESULT: PASS (0 failures)`, `body word count: 4999 (range 3000-5000)`, 39 untagged sentences on the 39-entry allowlist. [scope: article `e16d654b…`, register `38dcf890…`]
- [NUM] `python3 -I sim/lab/d3_article/run_controls.py`: exit 1. 51 of 52 controls `REJECTED (ok)`. **C33 NOT DISCRIMINATING** (known, OD-011 open, not repaired). `ALL CONTROLS REJECTED: NO`. [scope: the 52 controls of `run_controls.py` at `fe07dcd4…`]

---

## 2. Register evidence re-read (quoted from `CLAIMS_REGISTER.md` at `38dcf890…`)

| Entry / note | Quoted text (verbatim, LaTeX as in the register) | Location |
|---|---|---|
| **B4S-24** claim row | "Open: the continuum Jordan-chain structure and the zero-eigenvalue multiplicity of the $l=0$ phase mode for a massless partner field (choice of phase space; domain and range at the threshold)." Kind `OPEN_QUESTION`; Status `REVIEWED-CROSS-PROVIDER`; Reviews cell "… r4: see r4 notes (B4K-25)" | register line 604 |
| **B4S-24** r4 note | "In $\mathbf X$ and under (A2), (A3), the generalized kernel is $\mathrm{span}\{(\Phi,0),(X_1,\Phi)\}$ (B4K-25). In other spaces the kernel can differ (B4K-28, `OQ-6`)." | "Per-entry notes, r4: qualifications…", line 1004 |
| **B4K-17** claim row | "Open: the continuum $l=0$ count. The finite-matrix counts of B4K-04, B4K-06, B4K-09 do not answer it." Kind `OPEN_QUESTION`; Status `REVIEWED-CROSS-PROVIDER`; Reviews cell "… r4: answered conditionally (B4K-25, B4K-26)" | line 639 |
| **B4K-17** r4 note | "Answered **conditionally**: the continuum $l=0$ count holds in $\mathbf X$ under the assumed (A1)–(A3), and is zero under (A4) (B4K-25, B4K-26). (A2)–(A4) are not derived (B4K-27). Not a proof, and nothing about nonlinear, orbital or $l\ge1$ stability." | line 997 |
| **B4K-25** claim row | "… The continuum count is **conditional, not proven**: (A2)–(A4) are assumed, not derived. It is a linear spectral statement about eigenvalues only. …" Kind `CONDITIONAL_CONSTRUCTION`; Status `REVIEWED-SAME-PROVIDER` (not headline-eligible); Scope "… nothing about other model classes or the foundational hypothesis." | line 659 |
| **B4K-25** r7 note | "CONFIRMED-WITH-CORRECTION … The count stays a CONDITIONAL_CONSTRUCTION under (A1)–(A3), with (A4) for the corollary. … No stability claim of any kind (continuum, nonlinear, orbital or asymptotic) is made." | line 1336 |
| **B4K-26** claim row | "(A1) … ASSUMED (background model assumption). (A2) the radial kernel of $K$ in $\mathbf X_{\rm pos}$ is $\mathrm{span}\,\Phi$: ASSUMED. (A3) $S^\infty=dQ/d\omega|_{\sigma(\infty)=1}\neq0$: ASSUMED (nonvanishing) … (A4, corollary only) … ASSUMED." Kind `MODEL_ASSUMPTION`; Status `UNREVIEWED` | line 660 |
| **B4K-26** r4 note | "Partial mapping only; `UNREVIEWED` (r4 revision 1, review D1-R4-02 …)." | line 1001 |
| **B4K-26** r6 note | "**Narrowed by step `5` (same-provider review only).** … B4K-26's statement that (A2) and the (A4) count are ASSUMED therefore stands, and neither is proven. The sign premise (A3) is untouched." | line 1125 |
| **B4K-26** r7 note | "CONFIRMED. … (A1)–(A4) stay ASSUMED." | line 1337 |
| **B4K-27** (context) | "… Until these are settled the continuum $l=0$ count stays conditional (B4K-25)." | line 661 |
| **Neutrality N3** | "Positive and negative results are scoped to their stated assumptions, mathematical model class, numerical regime, and evidence. … A broader exclusion requires an explicit argument that the excluded class or assumptions cover the broader hypothesis." | `docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md` §1 N3 |

No later dated note (r8–r19) touches B4S-24, B4K-17, B4K-25 or B4K-26 except the r12 "draft alignment only, register text unchanged" row, which names B4K-25 and restates its premises ((A1)–(A3), with (A4) for the zero count). [NUM: located by `grep -n -E "B4S-24|B4K-17|B4K-25|B4K-26" publication/2026-12/CLAIMS_REGISTER.md`; scope: register `38dcf890…`]

---

## 3. Dispositions

| Finding | Disposition | Reasoning (classified) |
|---|---|---|
| **S003** (title block) | **APPLIED** | [DER; premises: N3 as quoted; the Conclusions N3 sentence "neither confirm nor exclude the foundational hypothesis"; B4K-25 Scope "nothing about … the foundational hypothesis"] In "what … computations and derivations **support on that question**", the phrase "on that question" refers back to S002, the foundational question. So the sentence can be read as saying the model computations give evidential support on the foundational hypothesis itself. N3 does not license that reading without an argument that the tested model classes cover the hypothesis, and no register entry supplies one. The audit's proposal ("actually establish in candidate models motivated by that question") removes that reading. But "actually establish" is a strengthening, and it costs +4 words. The rewrite replaces the four words with four neutral words, "show in candidate models". This scopes the computations to candidate models and makes no claim for or against the hypothesis. [scope: the sentence's wording only] |
| **S176** (§7, `[reg: B4S-24]`) | **APPLIED** | [DER; premises: B4S-24 row and its r4 note; B4K-25 row; B4K-26 row and its r6/r7 notes] The original says the mode's continuum structure "is now an open question", with no qualifier. Since r4 the register records a conditional characterization: in $\mathbf X$ under assumed (A2), (A3), the generalized kernel is identified (B4S-24 r4 note). So a reading that nothing at all is known about the continuum structure is not supported. What the register leaves open is the statement without the assumed premises, and the structure in other spaces ("In other spaces the kernel can differ"). The rewrite adds "unconditional". It restructures "The continuum structure of that mode" as "That mode's … continuum structure", which saves one word. The sentence still says the point is open. It does not state the conditional result or call it proven, and the tag stays `[reg: B4S-24]`. [scope: the sentence's wording only] |
| **S222** (Conclusions, `[reg: B4K-17]`) | **APPLIED** | [DER; premises: B4K-17 row and its r4 note; B4K-25 row "conditional, not proven"; B4K-26 row and its r6/r7 notes; B4K-27] B4K-17's own r4 note says the continuum $l=0$ count is "Answered **conditionally** … Not a proof". On its own in the Conclusions, "Its continuum counterpart remains an open question" can be read as saying no continuum result exists at all, and the register does not support that reading. Adding "unconditional" narrows the open point to the unconditional count. That is what the r4 note and B4K-27 leave open ("Until these are settled the continuum $l=0$ count stays conditional"). The headline zone cannot cite B4K-25 (same-provider) or B4K-26 (unreviewed), so the rewrite names no conditional result. It only qualifies the open question. The implied existence of a conditional answer rests on B4K-17's own r4 note. The tag stays `[reg: B4K-17]`, which is `REVIEWED-CROSS-PROVIDER`. [scope: the sentence's wording only] |

No finding is CHALLENGED. [DER; premises as in the table; scope: these three findings]

### 3.1 Sentence-level diff (from `data/lab/d3_article/r4/diff_sentences.txt`; checker word counts)

| ID | Before | After | Words |
|---|---|---|---|
| S003 | This article reports what one research project's computations and derivations support on that question so far, and where they stop [PROVENANCE: publication/2026-12/CLAIMS_REGISTER.md]. | This article reports what one research project's computations and derivations show in candidate models so far, and where they stop [PROVENANCE: publication/2026-12/CLAIMS_REGISTER.md]. | 20 → 20 |
| S176 | The continuum structure of that mode is now an open question instead [reg: B4S-24]. | That mode's unconditional continuum structure is now an open question instead [reg: B4S-24]. | 12 → 11 |
| S222 | Its continuum counterpart remains an open question [reg: B4K-17]. | Its unconditional continuum counterpart remains an open question [reg: B4K-17]. | 7 → 8 |

- [NUM] `python3 -I data/lab/d3_article/r4/diff_sentences.py` (exit 0). It imports `split_sentences` from `sim/lab/d3_article/check_article.py`. It reconstructs the pre-edit article by inverting `edits.py`, and the reconstruction matches the audit-pinned hash (`audit-pinned match: yes`). Result: 240 body units (sentences plus headings) pre and post, 3 one-for-one replacements, 0 insert/delete opcodes, net word change +0. One editorial line changed, with 0 register-like tags in the new line. [scope: article `e16d654b…` → `13eb381e…`]
- [NUM] The audit counts 233 sentences, not 240, because its extractor does not count headings as units. Its word counts (22/14/9) differ from the checker's (20/12/7) because its counting rule differs. This report uses the checker's counts, which govern the ceiling. [scope: the two segmenters/counters]

### 3.2 Word-budget accounting

| | S003 | S176 | S222 | Net | Body total |
|---|---:|---:|---:|---:|---:|
| Change | 0 | −1 | +1 | **0** | 4999 → **4999** (ceiling 5000) |

---

## 4. Editorial banner and items not addressed

- **Banner (line 9), changed.** The banner now begins "PROVISIONAL DRAFT (task D3 r4, 2026-12-23, a correction-only closure of the three AMBIGUOUS findings of audit t1223-e46c1c; earlier revisions D3 r3, 2026-12-17, and D3 r2, 2026-12-14, …)". It carries no `[reg…]`, `[withdrawn…]` or other register tag. Editorial lines are excluded from the word count. This also closes the audit's non-rubric note on S007, that the banner lagged. [NUM: diff output "register-like tags in new editorial line: 0"; scope: line 9]
- **S214, not addressed (by instruction).** The audit's non-rubric completeness note says that S214 lists J1R-03, J1R-14 and C1N-04 without E2S-01 … E2S-10 and C1N-05 … C1N-08. It is outside the rubric and would add words, so it is left open. [OQ; scope: S214 wording only]
- **S019–S021 paraphrase fidelity (audit PH2).** Outside this task. Not addressed. [OQ; scope: those sentences]

---

## 5. Post-edit verification

- [NUM] `python3 -I sim/lab/d3_article/check_article.py --log data/lab/d3_article/check_pass.log`: exit 0, `RESULT: PASS (0 failures)`, `body word count: 4999 (range 3000-5000)`. Article `13eb381e710cce1925d745a73c73c1cd02bbb6ae8a1d2257d68ca6303fe3f210`, register `38dcf890…` (297 entries). Apart from the article hash, the output is identical to the pre-edit run: the same citation counts per status, 79 distinct cited IDs, and 39 untagged sentences. So no tag, status mix or ID changed. [scope: post-edit article vs live register]
- [NUM] `python3 -I sim/lab/d3_article/run_controls.py`: exit 1. **51 of 52 rejected**, C33 NOT DISCRIMINATING (OD-011, not repaired), `ALL CONTROLS REJECTED: NO`. Every outcome line (`<control>: exit …, expected failure …, … -> …`, 54 lines including BASELINE and the total) is byte-identical to the pre-edit baseline. Only two indented detail lines differ, and both differences come from the anchor text alone: C12 (truncation keeps the title block and Conclusions) reports word count 850 instead of 849 (S222 +1), and C13 (duplicates §§3–7) reports 8576 instead of 8577 (S176 −1). The anchors `[reg: B4S-24]` (C02), `[reg: B4K-17]` (C06, C08) and `remains an open question [reg: B4K-17]` (C28) sit inside the rewritten sentences and are preserved verbatim, so no control was re-anchored. `run_controls.py` is unchanged. [scope: the 52 controls]
- [NUM] The checker inputs are unchanged after the edit (`check_article.py`, `forbidden_phrases.txt`, `approved_headings.txt`, `untagged_allowlist.txt`, `run_controls.py`, `README.md`), as are the register and the technical report. See `data/lab/d3_article/r4/inputs_sha256.txt`. [scope: those files]

### 5.1 Mandatory checks (clean copy in `data/lab/scratch/repo_clean/`, never in-tree; summary lines only)

- [NUM] `make verify`: `SUMMARY: 30 passed, 0 failed` (exit 0).
- [NUM] `make replay-check`: `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`; `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed`. `--self-test-fail` exited 1 on single-field boundary corruption (1/82 failed), as required. Overall exit 0.
- [NUM] `make stage0-verify`: `VERIFIED OK, both optimization levels` (exit 0).
- Toolchain: Python 3.14.8; Apple clang version 21.0.0 (clang-2100.3.34.2).

[scope: the snapshot copied to scratch after the edit, excluding `data/lab/scratch` and `.lab`]

---

## 6. Limitations and open points

- [OQ] "Unconditional" in S176 is a one-word compression. The register's open point for B4S-24 has two parts: the structure without the assumed (A2), (A3), and its dependence on the choice of phase space (B4K-28, `OQ-6`). The word covers the second part only if the reader takes "unconditional" to include "independent of the chosen space". A fuller wording would exceed the word budget. A reviewer may judge this insufficient. [scope: S176 wording]
- [OQ] S222's "unconditional" implies that a conditional continuum answer exists. In the headline zone that implication is supported only by B4K-17's own r4 dated note, not by a cross-provider-reviewed entry stating the conditional count (B4K-25 is same-provider). Whether a dated note on a cross-provider entry is enough support for headline text is a rule question. This report does not resolve it. [scope: headline-eligibility reading of S222]
- [MA] (procedural) The disposition is a model-executed text check, not peer review. [scope: this task]
- OD-005, OD-010 and OD-011 remain open. Nothing here bears on them. [scope: owner decisions]

---

## 7. Model-assumptions register (neutrality standard §3)

### Model assumptions register — none (text-fidelity correction only; `docs/lab/D3_R4_REPORT.md`)
| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | None introduced or assessed | `NOT APPLICABLE` | `.lab/TASK.json` |
| Mathematical model | None (wording correction; register entries B4S-24, B4K-17, B4K-25, B4K-26 read, not changed) | `NOT APPLICABLE` | §2 |
| Discretization | Sentence segmentation by the checker's `split_sentences` | `COMPUTATIONAL` | `sim/lab/d3_article/check_article.py` |
| Regulator / cutoff | 5000-word ceiling (unchanged verification input) | `IMPOSED` (procedural) | checker `WORD_MAX` |
| Boundary conditions | Audit-pinned input hashes | `IMPOSED` (procedural) | §1.3 |
| Other numerical choices | Python 3.14.8, stdlib only, deterministic | `COMPUTATIONAL` | §5 |
| Excitation ladder X0–X5 | `NOT APPLICABLE` | | |
| Geometric facets | all `NOT APPLICABLE` | | |
| Result type | Text-fidelity correction (none of existence / stability / formation / conditional construction) | | |
| Scope sentence (N3) | "This result holds for the wording of S003, S176, S222 and the editorial banner of `POPULAR_SCIENCE_ARTICLE.md` read against register `38dcf890…` and N3; it bears on no physical model and not on the foundational Dynamic-Space Hypothesis." | | |

---

## 8. Reproduction

```bash
python3 -I -B data/lab/d3_article/r4/edits.py            # only on the pinned pre-edit article (refuses otherwise)
python3 -I -B sim/lab/d3_article/check_article.py --log data/lab/d3_article/check_pass.log
python3 -I -B sim/lab/d3_article/run_controls.py           # exit 1 expected: 51/52, C33 under OD-011
python3 -I -B data/lab/d3_article/r4/diff_sentences.py > data/lab/d3_article/r4/diff_sentences.txt
sed -n '/^# post-edit/,$p' data/lab/d3_article/r4/inputs_sha256.txt | grep -v '^#' | shasum -a 256 -c   # 14 OK
```
