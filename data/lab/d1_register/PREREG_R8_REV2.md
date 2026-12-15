# Pre-registration: D1 r8 + D2 r13, revision 2 (continuation of t1215-b8afee)

Written and hashed (`PREREG_R8_REV2.sha256`) before any edit of this revision. Date: 2026-12-15.

**Honest scope of this pre-registration.** The r8 register notes and draft corrections were made by the rejected attempt t1215-b8afee. That attempt's pre-edit baseline is the r7 register snapshot: 283 rows, SHA-256 `8e2651bb546506885cc9cdb12e432b867b3cd38192a85bbac51c07d5cd2a1717`. The reviewer reconstructed this hash independently. This file cannot predate those edits. It pre-registers what *this* revision changes and how the result is judged. Its conditions apply to the whole r8 patch as it will be submitted.

## 1. Claim list (what the submitted patch asserts)

| # | Claim | Type | N3 scope |
|---|---|---|---|
| P1 | Each of the 15 verified B6 cells (B6-01…B6-08, B6-13, B6-18…B6-23) has exactly one dated r8 register note. The note quotes the verdict word on `VERIFICATION.md` lines 13–27 and cites that line and its supporting lines. | NUMERICAL_OBSERVATION (check_register.py R25) | register bookkeeping only |
| P2 | No register status label changes relative to the r7 baseline. | NUMERICAL_OBSERVATION (R24) | register only |
| P3 | Register, TR and article passages citing B6-02, B6-04, B6-05, B6-07, B6-19, B6-22 and B6-23 carry the verification's minimal repairs and no withdrawn wording. | NUMERICAL_OBSERVATION (R26) | historical reduced M-FLS calculations and their prescribed extensions; not the foundational hypothesis |
| P4 | (review F2) Every `B6V` citation expression in an r8 note is parsed completely. Comma, semicolon or "and" continuations are expanded into individual line tokens, and any unparseable `B6V` mention fails. | NUMERICAL_OBSERVATION (R25, rev2) | checker behaviour |
| P5 | (review F3) Any article or TR sentence citing B6-23 that asserts suppression must carry "displayed comparison" and "unlike estimators", and must not generalise it. | NUMERICAL_OBSERVATION (R26, rev2) | checker behaviour |

## 2. Target passages

- `publication/2026-12/CLAIMS_REGISTER.md`: the r8 per-entry table only (heading `### Per-entry notes, r8: B6 cross-provider verification verdicts`). This revision makes no planned text change. Any change is listed in the report.
- `publication/2026-12/TECHNICAL_REPORT.md`: §4.1, §7.6, rows U7-41 and U7-42, and the D1 r8 banner. This revision makes no planned text change.
- `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md`: sentences citing B6-02 and B6-05. This revision makes no planned text change.
- Checker: `sim/lab/d1_register/check_register.py` (only the r8 functions R24–R26 introduced by the unmerged attempt), `value_map_r8.json`, `run_r8_negcontrols.py`. Rules R1–R23 and their thresholds stay unchanged.

## 3. Forbidden phrases

The existing r8 lists in `value_map_r8.json` are kept. This revision only adds to them.

- TR and article everywhere: `repulsive`, `wrong at first order`, `suppression is robust`, `static force estimate`.
- B6-23 sentences (article and TR, new): when a suppression verb (`suppress*`, `screen*`, `damp*`, `weaken*`, `attenuat*`) occurs, both `displayed comparison` and `unlike estimators` are required. The generalisers `all separations`, `every separation`, `any separation`, `in general`, `generally`, `always` and `robust` are forbidden unless preceded by `no `.
- R25 notes (new): `B6V:<n>` followed by `, <n>`, `; <n>` or ` and <n>` counts as additional cited lines. A `B6V` mention that is not a well-formed token fails.

## 4. Pass rule

The revision passes only if all of the following hold:

1. `python3 -IB sim/lab/d1_register/check_register.py --brief` exits 0. R24 reports 283/283, R25 reports 15 notes, and R26 reports 0 forbidden-token hits.
2. `python3 -IB sim/lab/d1_register/run_r8_negcontrols.py` exits 0. Each control must exit 1 with its expected failure text. The controls are the 23 earlier ones plus new ones, including the reviewer's two counterexamples: `--r8-cite B6-01 B6V:13 'B6V:13, 999'`, and the article insertion `The trial shows Yukawa suppression at all separations [reg: B6-23].`
3. The four r7 controls still exit 1.
4. `python3 -IB sim/lab/d3_article/check_article.py` exits 0.
5. `make verify`, `make replay-check` and `make stage0-verify` are run **only in a scratch copy** under `$LAB_SCRATCH` (review F1). Each must exit 0. Only their summary lines are recorded.
6. No register status label changes. No earlier rule or threshold is relaxed. No write occurs outside scope_paths except in the scratch area.

Failure of any item is reported as a failure, and the status becomes `partial` or `failed`.
