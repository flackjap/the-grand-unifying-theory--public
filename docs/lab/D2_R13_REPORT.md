# D2 r13 report: technical-report and article mirrors of the B6 cross-provider verification (2026-12-15)

Companion to `docs/lab/D1_R8_REPORT.md`, which holds the full before/after table (§4), the B6-07 derivation (§3), the checks (§5), the model-assumptions register (§8) and the revision history (§10, §11). This file gives the per-cell mapping for the drafts and the dispositions of the earlier review. Task t1215-19c1fb continues the rejected attempt t1215-b8afee.

Abbreviations:
- B6V = `research/track-b/B6-derived-vs-assumed/xverify/VERIFICATION.md` (merged; not edited).
- REG = `publication/2026-12/CLAIMS_REGISTER.md`.
- TR = `publication/2026-12/TECHNICAL_REPORT.md`.
- ART = `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md`.

Line numbers refer to the files as submitted.

## 1. Question, success and failure conditions

The question and conditions are the task's own (`.lab/TASK.json`). They are restated and pre-registered for this revision in `data/lab/d1_register/PREREG_R8_REV2.md`, SHA-256 `025732c2dc55f2c4e9a52b479429ea38d0e855bb7f3445db43eb69d9610c5f6f`. It passes only if:
- the register checker exits 0;
- every negative control is caught and the positive control passes;
- no status label changes;
- the three mandatory checks pass in a scratch copy.

## 2. Dispositions of the t1215-b8afee review

| Finding | Disposition | Where fixed |
|---|---|---|
| F1 (critical): in-tree build products under `sim/` | Resolved. The mandatory checks were run only in `$LAB_SCRATCH/repro`. No build product exists in the workspace. | D1_R8_REPORT §11; §5 rows marked as withdrawn evidence |
| F2 (major): `B6V:13, 999` accepted by R25 | Resolved. Complete citation expressions are parsed, and continuations become cited lines. | `sim/lab/d1_register/check_register.py` (`B6V_EXPR`, `b6v_citations`); controls `cite_append_comma`, `cite_append_and`, `cite_glued` |
| F3 (major): generalised B6-23 suppression accepted in the article | Resolved. A suppression claim citing B6-23 needs "displayed comparison" and "unlike estimators", and generalisers are forbidden. This applies to article sentences and TR lines. | `value_map_r8.json` `suppression_rules`; R26 in `check_register.py`; controls `article_b623_all_separations`, `article_b623_generalised`, `article_b623_robust`, `tr_b623_screen`; positive control `b623_restricted` |

None is contested.

## 3. Per-cell mapping

Each REG note is in the table "Per-entry notes, r8: B6 cross-provider verification verdicts (D1 r8, 2026-12-15)" (REG:1226). It quotes the B6V verdict word and the minimal repair. No status label changes; R24 checks this against the r7 baseline. The reason is the unchanged D1 status rule: an independent verification task's verdict is not the producing task's review record while the owner decision on that rule is open.

| Cell | Verdict (B6V line) | REG note | Passages corrected (before → after, abridged; full text in D1_R8_REPORT §4) |
|---|---|---|---|
| B6-01 | CONFIRMED (13) | REG:1232 | none needed |
| B6-02 | CONFIRMED-WITH-CORRECTION (14) | REG:1233 | TR §4.1: "defined to equal the value of the scalar-sector coupling" → "given equal G values by convention ($G_h=G_\sigma$, hence … $K_h=K_\sigma/4$)". ART:67: "set by hand to equal the scalar value" → "set by hand: by convention it has the same G value as the scalar sector" |
| B6-03 | CONFIRMED (15) | REG:1234 | none needed |
| B6-04 | CONFIRMED-WITH-CORRECTION (16) | REG:1235 | TR §4.1: new bullet saying 39.2 mas/yr "is a quoted figure only"; the printed inputs give 40.94 mas/yr (transcribed from B6V:44, not recomputed) |
| B6-05 | ERROR-FOUND (17) | REG:1236 | TR §4.1: adds the explicit charge estimator $\omega(1-C/R)\Delta Q$ in the TEST 3A like-charge interaction-energy estimate. It also states that 2.71–19.74 % "is the range of TEST 3A only", and that "TEST 3B also reports forces outside it". ART:61: "the initial data and the boundary treatment" → "…, the boundary treatment and an explicit charge correction to the interaction energy" |
| B6-06 | CONFIRMED (18) | REG:1237 | none needed |
| B6-07 | ERROR-FOUND (19) | REG:1238 | TR §4.1, §7.6, U7-41: the register's first-order wording → "ratio error starts at second order; relative error in the departure from unity is first order". The historical formula's provenance is kept |
| B6-08 | CONFIRMED (20) | REG:1239 | none needed |
| B6-13 | CONFIRMED (21) | REG:1240 | none needed |
| B6-18 | CONFIRMED (22) | REG:1241 | none needed |
| B6-19 | MISSING-PREMISE (23) | REG:1242 | TR §4.1: "are exact for the model's exterior $\sigma$ equation; … not an assumption" → "exact under the premise of a static source-free spherical exterior at the integration endpoint" |
| B6-20 | CONFIRMED (24) | REG:1243 | none needed |
| B6-21 | CONFIRMED (25) | REG:1244 | none needed |
| B6-22 | MISSING-PREMISE (26) | REG:1245 | TR §4.1: adds "provided also that the source is a static monopole and the disformal term is subleading, e.g. bounded $B$ at the vacuum" |
| B6-23 | MISSING-PREMISE (27) | REG:1246 | TR §7.6 and U7-42: "the qualitative Yukawa suppression is robust" → the suppression is "a displayed comparison across unlike estimators, … so no robust Yukawa suppression is established". The values at $R=12,16$ are "positive trial energy differences", not a force. TR §4.1 gets the same values and the slope/stress caveat |

The ART does not cite B6-04, B6-07, B6-19, B6-22 or B6-23. R26's `article_each` and `suppression_rules` make any future citation of these cells fail unless it carries the corrected qualification.

**Register Claim cells.** These are not rewritten. R23 holds the Claim, Kind, Scope and Source cells of all 283 rows byte-identical to the r7 snapshot. The correction of the claim text is carried by the dated r8 note in each row, which the Reviews/PRs cell links. The drafts mirror the corrected wording. Whether the owner prefers the Claim cells themselves to be rewritten is left as an OPEN_QUESTION. This task does not decide it.

## 4. Classification of statements in this file

| Statement | Type | Evidence | N3 scope |
|---|---|---|---|
| The 15 verdict words and minimal repairs are as transcribed. | NUMERICAL_OBSERVATION | `check_register.py --brief` R25 (exit 0) | B6V cells only |
| No status label changed. | NUMERICAL_OBSERVATION | R24 283/283 against `r7_status_baseline.json` | register only |
| The TR and ART passages carry the repairs and none of the withdrawn wording. | NUMERICAL_OBSERVATION | R26 (exit 0, 0 forbidden-token hits); `check_article.py` PASS | drafts only |
| Every reinsertion of withdrawn wording that was tested is caught. | NUMERICAL_OBSERVATION | `run_r8_negcontrols.py`: 30/30 negative and 1/1 positive | the tested strings only. The checker is lexical, so an untested paraphrase may pass (D1_R8_REPORT §11) |
| The corrections concern the historical reduced M-FLS calculations and their prescribed extensions. They imply nothing about the foundational Dynamic-Space Hypothesis. | MODEL_ASSUMPTION (scope statement, task assumption 4) | — | — |

No novelty claim is made and no reference is added. The mandatory checks (summary lines only, run in a scratch copy) are listed in D1_R8_REPORT §11.
