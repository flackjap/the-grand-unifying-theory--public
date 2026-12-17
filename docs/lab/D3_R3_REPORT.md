# D3 r3 — independent check and application of the cross-provider article-faithfulness audit (t1217-d9fe6b)

- **Task:** D3 r3 (Track D), correction only, size-bounded, no new computation.
- **Author / provider:** Claude (research author). Cross-provider review requested (Codex).
- **Date:** 2026-12-17. **Revision:** r1, answering the cross-provider review (findings R1–R6, §11).
- **Object:** `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md`, nine sentences flagged by the merged audit `research/track-d/D3-article-xverify-t1217-d9fe6b/VERIFICATION.md` (S042, S069, S089, S096, S098, S112, S139, S205, S206).

**Classification legend:** [EST] ESTABLISHED · [MA] MODEL_ASSUMPTION · [DER] DERIVATION · [CC] CONDITIONAL_CONSTRUCTION · [NUM] NUMERICAL_OBSERVATION · [HYP] HYPOTHESIS · [OQ] OPEN_QUESTION.

> **N3 scope sentence.** This task corrects the wording fidelity of nine article sentences against the live claims register and its cited primary sources only. It promotes no register entry, changes no register status, introduces no new computation or derivation, and bears on no model claim (M-FLS or other) and not on the foundational Dynamic-Space Hypothesis.

---

## 1. Pre-registration (written before any article edit)

### 1.1 Input hashes (SHA-256, recorded 2026-12-17 11:42 UTC, before any edit)

| File | SHA-256 | Audit-pinned value | Match |
|---|---|---|---|
| `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md` | `48e50dfd3f42e9486b15fa9afbe8765e377f72852a25ea3c3038bb3e6603fd58` | `48e50dfd…fd58` | yes |
| `publication/2026-12/CLAIMS_REGISTER.md` | `9a702dbf1986321d0a255ed844bd782eac65da94bf1ee74399df1eb65a898534` | `9a702dbf…8534` | yes |
| `publication/2026-12/TECHNICAL_REPORT.md` (read only) | `f12637c11240c4d6b22147a8369b76645d03b2b3e5683ebde352093fa19b5650` | — | — |
| `sim/lab/d3_article/check_article.py` | `c44bc59391ec934940a2a59518dbf7e2d18eb97d74b53c805992e9eda7f93dbd` | — | — |
| `sim/lab/d3_article/forbidden_phrases.txt` | `58fa02b13d46be2f0cc83f08176bb0aae3133d8f33c308f12cab4679412a90d0` | — | — |
| `sim/lab/d3_article/approved_headings.txt` | `24257928f334e4390ff5e272643f77eeb95ddedbb552166ecd0fd5d5308d0dfa` | — | — |
| `sim/lab/d3_article/run_controls.py` | `8e8c8f6829f11f0f90107f28b3861aaf5271a137b357379794e452a263aa8d02` | — | — |
| `sim/lab/d3_article/untagged_allowlist.txt` | `6a2ce5a05c4d269c799d5f3cec52537c67b10b5b0a7eac70d3f01abd81eb814c` | — | — |

The article matches the audit's pinned hash, so the audit's line numbers (33, 47, 61, 63, 65, 79, 109) are valid; each finding is nevertheless located by its quoted text. The audit's own manifest verifies (`shasum -a 256 -c data/lab/d3_article_xverify_t1217-d9fe6b/SHA256SUMS.txt`: all OK). The pre-registration time cannot be certified from the final snapshot (reviewer note); the r1 revision re-derives the edited article from this pinned pre-edit hash (§3).

### 1.2 Pre-edit baseline (the reference for the control criterion)

- [NUM] `python3 -I sim/lab/d3_article/check_article.py`: `RESULT: PASS (0 failures)`, body word count **4998** (range 3000–5000), 39 untagged sentences on the allowlist.
- [NUM] `python3 -I sim/lab/d3_article/run_controls.py`: 51 of 52 controls `REJECTED (ok)`; **C33 NOT DISCRIMINATING** (known since C2 r1, OD-011 open); exit 1, `ALL CONTROLS REJECTED: NO`.
- [NUM] Observation: the committed `data/lab/d3_article/check_pass.log` and `controls.txt` were stale before this task (the log names register `da60321b…` and article `bd57064c…`; the controls file differs from a fresh run in FAIL-line counts and in C13's inflated word count, 8535 committed vs 8569 fresh). Control **outcomes** in the stale file equal the fresh baseline. Both files are regenerated in this task.

**Word budget.** The baseline is 2 words below the 5000-word ceiling, and the ceiling is a check threshold that must not change. Rewrites are therefore written to a net change of at most +2 words over the nine sentences.

### 1.3 Disposition rubric

For each finding the author re-reads, independently of the audit text, (i) the cited register entry rows (claim, kind, scope cell, status, per-entry notes and dated revision notes), and (ii) the primary-source locator that the audit quotes.

- **APPLIED** — the register and/or primary source, as re-read, show that the article sentence states something its cited entries do not support (content, number, scope or status), or misstates the primary source. The sentence is rewritten.
- **CHALLENGED** — the re-read evidence does not show a defect, or shows that the audit's reading is wrong. The sentence is left unchanged and the contrary evidence is recorded.
- A finding can be APPLIED while part of the audit's reasoning is rejected; such partial disagreements are recorded in the row.

### 1.4 Minimal-edit rule

- Only the flagged sentence may change (a finding may also drop or replace a clause inside that sentence). No other body sentence changes, no sentence is added or removed.
- The audit's proposed wording is advisory.
- The verification is a sentence-level diff using `split_sentences` imported from `sim/lab/d3_article/check_article.py` itself (committed as `data/lab/d3_article/r3/diff_sentences.txt`).

### 1.5 Tag rules (unchanged)

- `[reg: …]` only for `REVIEWED-*` entries; `[reg-unrev: …]` plus the visible marker for `UNREVIEWED` entries, never in a headline zone.
- No new number unless it appears in a cited entry.
- Every sentence citing B6C-12 keeps "origin-centred Robin".
- B6D-31 stays UNDECIDED in the joint limit at $R_0=24$; no sentence presents the X3 bound as holding or failing there.
- OD-005 is open: S139 shows both minK readings (prospective and step-1) and adopts neither.
- OD-011 is open: C33 is not repaired. The only permitted change to `run_controls.py` is re-anchoring a control whose anchor text lies inside a rewritten sentence, with the corruption kept equivalent.

---

## 2. Disposition table

All nine findings are **APPLIED** after independent re-reading; none is CHALLENGED. Two findings are applied with part of the audit's reasoning or proposal rejected (S089, S112), and two audit proposals are replaced by smaller edits (S205, S112). In revision r1 (review R1, R2), S089 and S205 are narrowed further. Every row with a primary source now carries exact quotations with locators (review R3: S112 and S139; also added for S089 and S205). The full before/after sentences, register quotes with line locators, primary-source quotes and the independent-check text are in `data/lab/d3_article/r3/dispositions.csv` (generated by `python3 -I -B data/lab/d3_article/r3/make_dispositions.py`, which takes the sentence texts from the checker-splitter diff). Every primary-source quotation added in r1 was checked to occur verbatim at its stated line.

| Finding | Disposition | Independent evidence (register `CLAIMS_REGISTER.md` line; primary source) | Edit |
|---|---|---|---|
| S042 | APPLIED | B1-13 (:393) Scope "Stationary radial equations and normalizations only" | "The project's equations are identified as" → "The project's stationary radial equations are" |
| S069 | APPLIED | B2-15 (:414) Scope "Valid `lowp` rows"; `B2_MFLS_BRANCH_CRITERIA.md:239`: subnormal control at $\tilde\omega=0.0025364$, deviation $-0.02458$, i.e. below the 2.51% row | "At the lowest frequency sampled" → "At the lowest frequency of the 31-row sample"; "over the sampled rows" → "over those rows" |
| S089 | APPLIED (audit's B6-23 argument rejected) | B6C-02 (:501) "Attraction holds on all grids", Scope "In-phase S1+S1 adiabatic-superposition …"; B6C-14 (:513, REVIEWED-SAME-PROVIDER) "a constrained configuration (fixed adiabatic ψ, only σ relaxed)"; `B6c…/REPORT.md:230` "(a1) … on all 7 grids and at all 4 $R_0$", `:234` "*Scope:* $R_0=24$–36, the scored grids", `PLAN.md:91`. B6-23 is the massive-mediator control on non-self-consistent profiles (:499, r8 :1328) and is not evidence here | "In this model's two-body computations they attract" → "In this model's constrained in-phase two-body computations, at sampled separations, they attract"; tag `[reg: B6C-02]` → `[reg: B6C-02, B6C-14]` |
| S096 | APPLIED | B6C-12 (:511) "$L_z$ = 80"; `data/lab/b6c/configs.csv:2` `G_ref,64,80,0.25,256,641,63.75`: $(641-1)\times0.25=160=2L_z$, whereas $L_r=63.75\approx L_\rho$; `B6c…/PLAN.md:74` "$2L_z/h$ is an even integer" | "a length of 80 units" → "a half-length of 80 units" (no new number) |
| S098 | APPLIED | B6C-12 (:511) failures are capped-solver; B6D-24 (:646) concerns the converged B6D-05/B6D-06 failures, "same grids and solver", Scope "stage 2b SOR solver"; B6D-06 (:605): same (c) cells fail capped and converged; `REPORT_STAGE2C.md:73,76` | inserts "with converged σ fields" before "these failures"; drops "described below" (word budget) |
| S112 | APPLIED (proposal's `[reg: B6C-12]` not adopted) | B6D-15 (:637) two-centre only; B6D-36 (:658) X1/X2, $R_0=24$ only; B6D-04 (:603) converged origin-centred, UNREVIEWED (note :949). Primary: `REPORT_STAGE2B.md:20–21` (two-centre; all 60 solves met the stopping rule; Q1 BOUND-HOLDS 12/12); `REPORT_STAGE2.md:28` (origin-centred Robin, SOR to max-update $<10^{-11}$), `:120`, `:124` (all three bounds hold in all 12 binding cells with converged σ-solves); `REPORT_STAGE2D.md:1`, `:78`, `:229` ($R_0=24$; X1, X2 not extrapolable under either condition) | "has so far held under both tested conditions, but the two-centre evidence for it is not yet reviewed, and this quantity" → "has held with converged σ fields under both tested conditions, on evidence not yet reviewed, and at separation 24 this quantity"; adds B6D-04 to the `reg-unrev` tag |
| S139 | APPLIED | B4K-12 (:590) "16 … settings: 15 INDEX-ZERO-PROVEN, 1 UNCERTIFIED …, 0 untested … step-1 … 4 of the 15 … prospective … 15 of 15"; `REPORT_STEP3B.md:17` "15 INDEX-ZERO-PROVEN, 1 UNCERTIFIED (…, step 1, not re-adjudicated), 0 untested. Under the step-1 minK rule, 4 of the 15 hold; under the prospective rule, 15 of 15."; `dual_tolerance.csv` counts (§4) | "the outcome depends" → "the outcome at the other 15 depends"; "15 of the 15 tested settings" → "all 15"; both readings and OD-005 kept |
| S205 | APPLIED (deletion instead of new citations) | B6-01 (:477) tensor sector imposed, no kinetic term derived; r8 note (:1314) "The tensor dynamics are supplied in C1, not derived from the M-FLS Lagrangian."; B6-03 (:479) optical numbers from prescribed metrics; `B6-derived-vs-assumed/AUDIT.md:116` "**Metrics are prescribed analytically**". Neither entry mentions a scalar attraction or establishes the absence of relativistic gravity | "The model has a long-range scalar attraction, but no derived spin-2 sector, no derived light bending and no relativistic gravity" → "The model has no derived spin-2 sector and no derived light bending" (r1 also deletes "no relativistic gravity") |
| S206 | APPLIED | B6-13 (:489) "could the tensor coupling be fixed by any equation of this model class?"; `B6-derived-vs-assumed/AUDIT.md:285` | "Whether any version of this model class could supply one is open" → "Whether any equation of this model class could fix the tensor coupling is open" |

**Tag-rule check of the rewrites** [DER, premises: the live register statuses quoted above and the §1.5 rules]:
- S112 cites B6D-04, B6D-15 and B6D-36 with `reg-unrev` and the marker; all three are UNREVIEWED.
- S089 cites B6C-02 and B6C-14 with `reg`; both are REVIEWED-SAME-PROVIDER. "Sampled" adds no number.
- S205 keeps `[reg: B6-03]` (REVIEWED-SAME-PROVIDER) and `[reg-unrev: B6-01]` with the marker.
- S098 and S096 keep "origin-centred Robin", as they cite B6C-12. S096 keeps the B6D-31 UNDECIDED clause.
- No rewrite lies in a headline zone; lines 33–109 are §§3–9.
- The new numerals are "31" (S069) and "24" (S112). They occur in B2-15 and B6D-36 respectively.
- S139 adopts neither minK reading.
- No sentence presents the X3 bound as holding or failing in the joint limit.

## 3. Sentence-level diff

[NUM] `python3 -I -B data/lab/d3_article/r3/edits.py` (output `data/lab/d3_article/r3/diff_sentences.txt`) does the following:
1. It reverses the ten fragment edits on the live article.
2. It requires the result to hash to the audit-pinned `48e50dfd…fd58`. The result is **MATCH**.
3. It splits both bodies with `split_sentences` imported from `check_article.py`.

Result:
- 240 body sentences before and after.
- **9 changed, 0 added, 0 removed; 0 changes not tied to a finding.** Each of the nine findings has exactly one changed sentence.
- Net body-word change **+1**. Per sentence: S069 +2, S089 +5, S098 +1, S112 −1, S205 −8, S206 +2, others 0.
- `RESULT: OK`.

In r1 the article was rebuilt as follows: the r0 fragment edits were reversed to the pinned pre-edit bytes (hash checked), the article was restored, and the revised fragment list was applied with `edits.py --apply`.

## 4. Checker and controls

- [NUM] `python3 -I -B sim/lab/d3_article/check_article.py --log data/lab/d3_article/check_pass.log`: exit 0, `RESULT: PASS (0 failures)`, body word count **4999** (range 3000–5000), article SHA-256 `e16d654b87a6990fbffe4775be5929512b41422ca10a8d928074afaa886a5172`.
- [NUM] `python3 -I -B sim/lab/d3_article/run_controls.py` (writes `data/lab/d3_article/controls.txt`):
  - 51 of 52 `REJECTED (ok)`. **C33 is NOT DISCRIMINATING**, unchanged, with OD-011 open. Exit 1, as at baseline.
  - Every control has the same outcome as in the pre-edit baseline.
  - The only textual difference from the baseline run is C13's inflated word count, which goes from 8569 to 8577. C13 duplicates §§3–7. The rewrites add +7 words there (S069 +2, S089 +5, S098 +1, S112 −1), and the whole article gains +1.
- **Re-anchoring (documented).**
  - C49's anchor (`… and a length of 80 units along the axis`) lay inside S096. It is re-anchored to `… and a half-length of 80 units along the axis`, with the same replacement (`large computational boxes`) and the same expected failure. C49 is still REJECTED.
  - No other control anchor lies in a rewritten sentence. The r1 changes to S089 and S205 touch no control anchor (checked by search of `run_controls.py`).
  - C51's `t.replace` anchor `Across 16 settings of this radial finite-matrix problem` is kept verbatim in S139. The global-replace controls (C24, C34, C35, C37, C50) target strings the rewrites do not touch.
  - No control is removed or weakened, and C33 is not altered.
- [NUM] Hashes before and after (`data/lab/d3_article/r3/hashes_before_after.txt`, every after-hash re-checked in r1):
  - Byte-unchanged: `check_article.py`, `forbidden_phrases.txt`, `approved_headings.txt`, `untagged_allowlist.txt`, `CLAIMS_REGISTER.md`, `TECHNICAL_REPORT.md`, `REFERENCES.md`, `README.md` and the audit's `VERIFICATION.md`.
  - Changed: only the article and `run_controls.py` (the C49 anchor).
- [NUM] S139 primary counts: `awk -F, 'FNR>1{n++;s+=($9=="yes");p+=($10=="yes")}END{print n,s,p}' data/lab/b4k/{audit,step3b}/dual_tolerance.csv` gives `12 3 12` and `3 1 3`. That is 15 adjudicated settings, 4 holding under the step-1 rule and 15 under the prospective rule. With the one UNCERTIFIED setting, 16 settings were tested.

## 5. Technical-report scan (read only)

[NUM] `python3 -I -B data/lab/d3_article/r3/techreport_scan.py` writes `data/lab/d3_article/r3/techreport_scan.txt`. `TECHNICAL_REPORT.md` (SHA-256 `f12637c1…5650`) is read only and not edited.

**What the detectors are (review R5).** The DEFECT expressions are **lexical candidate detectors**, not diagnoses:
- Each is an include regex with an optional exclude regex, applied to sentence-like fragments of each line.
- In r1 they were made to discriminate between the known defective and corrected sentences. Each detector is run on the before and after sentence of its finding in `dispositions.csv`, and must match the before sentence and not the after sentence.
- [NUM] All 5 discrimination controls are OK (`before matched=True, after matched=False`). The script exits 1 if any control fails.
- The r1 exclusions hide no technical-report hit. As a control, the include regexes alone also give 0 hits per line.
- Every hit, DEFECT or CONTEXT, is adjudicated by hand in the RULING lines.

| Pattern | Defect candidates | Context reviewed by hand | Follow-up (not acted on) |
|---|---|---|---|
| S069 lowest frequency | 0 | `:106`, `:205` say "lowest archived row"/"lowest row" (register wording) | "archived" could become "lowest `lowp` row" |
| S096 $L_z$ as length | 0 | `:385`, `:432` use the symbol $L_z=80$ | symbol never glossed as half-length |
| S098 capped/converged splice | 0 | `:420`, `:689`, `:1089`: condition dependence tied to the converged stage-2a failures | none |
| S112 "both conditions" | 0 | 16 lines: each concerns the X3 joint limit, X1/X2 extrapolation, condition dependence or the B6D-18 spans | none |
| S139 tested count | 0 | `:236`, `:327`, `:699`: 16 settings, 1 UNCERTIFIED, 0 untested, both readings | none |

No candidate for any of the five defects was found in the technical report, and the hand-reviewed context lines show none of them. The search is lexical, so a paraphrase outside the regexes would be missed. The context lists reduce this risk but do not remove it.

## 6. Repository checks and execution history

**Delivered patch versus execution history (review R4).** The r0 invocation ran `make verify` in the workspace. The Makefile builds `sim/verify_regressions` in place, and the Python runs (without `-B`) wrote `__pycache__` directories under `sim/lab/d3_article/` and `data/lab/d3_article/r3/`. These were **transient writes outside `scope_paths` and outside `$LAB_SCRATCH`, a scope violation of the binding write rule**, recorded here as such. They were removed before r0 finished, and no such file is in the delivered patch.

In r1:
- Every Python command runs with `-I -B`, so no bytecode is written.
- The three repository checks were run in a copy of the workspace under `$LAB_SCRATCH/repo_copy` (`rsync`, excluding the scratch area and `.lab`) with `PYTHONDONTWRITEBYTECODE=1`.
- No `__pycache__` directory or `sim/verify_regressions` binary exists in the workspace after r1. This was checked with `find . -name __pycache__` (scratch excluded) and `ls sim/verify_regressions`.

Summary lines (r1 head content, Apple clang 21.0.0, Python 3.14.8):
- `make verify`: `SUMMARY: 30 passed, 0 failed` (exit 0).
- `make replay-check`: exit 0. `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`, and the self-test fail control was rejected as required (1/82, exit status 1).
- `make stage0-verify`: VERIFIED OK, both optimization levels (exit 0).

The reviewer's Stage 0 failure (review R6) was under Python 3.9.6. With Python 3.14.8 the unchanged suite passes, and no frozen file was modified.

## 7. Statement classifications

| Statement | Class |
|---|---|
| All nine audit findings are reproduced from the register and primary sources and applied (§2) | DERIVATION (premises: the quoted register rows at hash `9a702dbf…`, the quoted primary-source lines) |
| S089 as revised states only what B6C-02 and B6C-14 support: attraction in the constrained in-phase configuration at the sampled separations | DERIVATION (premises: register :501, :513; `B6c…/REPORT.md:230,234`) |
| S205 as revised asserts only the absence of a derivation (spin-2 sector, light bending), not the absence of relativistic gravity | DERIVATION (premises: register :477, :479, :1314) |
| $L_z=80$ is the axial half-length of the B6c boxes | DERIVATION (premises: `configs.csv` $h$, $N_z$; PLAN.md:74 construction rule) |
| Only the nine flagged sentences changed; net word change +1 | NUMERICAL_OBSERVATION (`python3 -I -B data/lab/d3_article/r3/edits.py`) |
| Checker PASS at 4999 words; controls 51/52 rejected, C33 unchanged | NUMERICAL_OBSERVATION (commands in §4) |
| 15 adjudicated B4K settings; 4 step-1, 15 prospective | NUMERICAL_OBSERVATION (`awk` command in §4) |
| Technical report contains no candidate for the five defect detectors, which discriminate the known before/after sentences | NUMERICAL_OBSERVATION (`python3 -I -B data/lab/d3_article/r3/techreport_scan.py`, lexical scope only) |
| The committed check log and controls file were stale before this task | NUMERICAL_OBSERVATION (§1.2, comparison of committed and fresh runs) |
| Whether the article as a whole now states the register faithfully | OPEN_QUESTION: this task checked only the nine flagged sentences; the other register-tagged sentences rest on the audit's FAITHFUL verdicts, not on a re-check here |

## 8. Model-assumptions register (neutrality standard §3)

This task introduces and assesses **no physical model**. Methodological assumptions:
- (M1) The live register, including dated notes r2–r11, is the authority for claim wording, kind, scope and status.
- (M2) The checker's `split_sentences` defines the sentence unit.
- (M3) The audit is an input to be checked, not an authority.

Excitation ladder, geometric facets and result type: NOT APPLICABLE (wording-fidelity task).

**N3 scope.** This task corrects wording fidelity only. It promotes no register entry, changes no register status and bears on no model claim and not on the foundational hypothesis.

## 9. Negative results and limits

- No finding was CHALLENGED. Part of the audit's reasoning for S089 (B6-23) was rejected. Its proposed citations for S112 and S205 were not adopted; the reasons are in `dispositions.csv`.
- The first revision (r0) of S089 and S205 was still broader than its evidence (review R1, R2). Both are corrected in r1.
- r0 made transient writes outside scope (§6). They are not in the patch but are recorded.
- The 5000-word ceiling constrained every rewrite. After r1 the article has 4999 words, so one word of slack remains. Any later addition needs a matching cut.
- C33 remains NOT DISCRIMINATING (OD-011), so `run_controls.py` still exits 1, as before.

## 10. Reproduction

```bash
python3 -I -B data/lab/d3_article/r3/edits.py              # sentence diff + pinned pre-edit hash reconstruction
python3 -I -B data/lab/d3_article/r3/make_dispositions.py  # dispositions.csv
python3 -I -B data/lab/d3_article/r3/techreport_scan.py    # techreport_scan.txt (+ 5 discrimination controls)
python3 -I -B sim/lab/d3_article/check_article.py --log data/lab/d3_article/check_pass.log
python3 -I -B sim/lab/d3_article/run_controls.py           # exit 1: C33 only (OD-011)
shasum -a 256 -c data/lab/d3_article/r3/SHA256SUMS.txt
```

## 11. Response to the cross-provider review (r1)

| Finding | Response |
|---|---|
| R1 (S089 too broad) | Fixed. S089 now reads "constrained in-phase two-body computations, at sampled separations" and cites B6C-14 for "constrained" (§2). The words are recovered from S205. |
| R2 (S205 "no relativistic gravity") | Fixed. The categorical clause is deleted, and the remaining clauses state only the absence of a derivation (§2). |
| R3 (missing primary quotes) | Fixed. S112 and S139 carry exact quotations with locators, including the origin-centred `REPORT_STAGE2.md:28,120,124` evidence for B6D-04. S089 and S205 also gained quotations. All quotations were checked verbatim at their lines, and the CSV and manifest were regenerated. |
| R4 (transient writes) | Recorded explicitly as a scope violation of r0 (§6). In r1, all Python runs use `-B` and all builds run in a scratch copy, and the workspace was checked clean. |
| R5 (scan expressions) | Fixed. The detectors are described as candidate detectors with manual adjudication, made to discriminate, and controlled against the known before/after sentences (5/5 OK, §5). |
| R6 (Stage 0 under Python 3.9.6) | All three checks ran unchanged under Python 3.14.8 in a scratch copy and passed (§6). No frozen file was modified. |
