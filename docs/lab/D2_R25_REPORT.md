# D2 r25 with D1 r18 (task t1222-1f7457): G3 row of technical report §10.4 after record t1222-5d975e

Author: Claude (research-author role), 2026-12-22. Correction only. Pre-registered: `research/track-d/D2-r25-g3-t1222-1f7457/PREREG.md`, SHA-256 `0f4b450217296c09fb4b817dc2dcd0151ea0ac25ba39d123283c42d2e1d1b38c` (`PREREG.sha256.txt`, sealed 2026-12-22T12:22:44Z, before any edit; at sealing, both publication files still had the base hashes recorded in PREREG P1). No solver, certifier or bracket was re-run. No register Status, Kind, Reviews or label changed. UNREVIEWED until this task's cross-provider review.

**Scope (N3), every statement below:** committed finite outputs of the step-3c evaluation code for exported finite rational matrix pairs $(K_0,G)$ of the discrete $l=0$ M-FLS linearization, $N=599$, at (0.90, 0.1, 60) and (0.30, 0.1, 60), on the recorded host and toolchain of each record. Nothing is said about continuum or nonlinear stability, other hosts, re-running the frozen step-3b `dgeev` values, the cluster-correspondence premise of B4K-32/B4K-33, or the Dynamic-Space Hypothesis.

## 1. Question, success and failure conditions (fixed in PREREG P0 before the edits)

The question: which of the 18 original binding items of t1221-0eef92 does a committed record now show IDENTICAL, which stay NOT-DETERMINED, and what is the faithful G3 wording? Success and failure are as in `.lab/TASK.json`. The outcome "some item stays NOT-DETERMINED" was allowed, and would then have been written into the row.

## 2. Evidence (read only; hashes in PREREG P1, re-verified by checker rule K8)

- **[NUMERICAL_OBSERVATION]** t1221-0eef92 `verdicts.csv` row `OVERALL`: `NOT-DETERMINED`, counts IDENTICAL 12, DIFFERS 0, NOT-DETERMINED 6. Per-row and per-line results are in `cmp_bracket.txt` (row A IDENTICAL, row B NOT-DETERMINED) and `cmp_summary.txt` (lines 1–5 IDENTICAL, line 6 NOT-DETERMINED).
- **[NUMERICAL_OBSERVATION]** t1222-5d975e `verdicts.csv` row `OVERALL`: `REPRODUCED-WITHIN-TOLERANCE`, counts IDENTICAL 10, DIFFERS 0, NOT-DETERMINED 0. `cmp_bracket.txt`: row B IDENTICAL, header equal, no non-timing cell differs. `cmp_summary.txt`: line 6 IDENTICAL after the T2 mask. `runs.json`, phase B: `cap_seconds` 1620.0, wall 722.4 s; `stdout_B.txt`: `KILL_S committed 570.0 -> runtime override 1500.0`.
- **[MODEL_ASSUMPTION]** The review record of t1222-5d975e was not in this task's authoring snapshot of 2026-12-22 (revision-2 wording. The revision-2 workspace does hold the directory `docs/research/review-records/t1222-5d975e/`, as the reviewer reported. Its existence was listed, but its contents were not read, and it is not used as evidence or cited in the changed units). The task statement says the record merged as PR #135 after a cross-provider review, and the record's own REPORT revision 1 answers findings F1–F3. The changed units say this and do not cite a missing file.

## 3. Per-item composition (DERIVATION)

**[DERIVATION]** (restated in revision 3, PREREG_REV3 C2). **Governing premises:** (i) only the four authorized primary files: the committed `verdicts.csv` of both records and the two record REPORTs, specifically their §3 rows for C2 and C3 (t1221-0eef92: "row A IDENTICAL | row B NOT-DETERMINED" and "lines 1–5 IDENTICAL | line 6 (BRACKET #B) NOT-DETERMINED"; t1222-5d975e, in its table against the archive reference: C2 row B "0 cells differ | IDENTICAL" and C3 line 6 "equal | IDENTICAL"); (ii) the coverage rules R1–R4 of PREREG P3, sealed before the edits. Single items come from the `verdicts.csv` rows. The C2/C3 parts come from the t1221-0eef92 row's `reference` ("rows A,B", "6 lines") zipped with its `observed` list, and from the matching IDENTICAL t1222-5d975e rows for row B and line 6. The function is `coverage_primary` in `check_r25.py`, and `--write-coverage` writes its result to `data/lab/d2_report/r25_s10-t1222-1f7457/coverage.csv`. **Supplementary consistency check (not a premise):** the earlier derivation from `cmp_bracket.txt`, `cmp_summary.txt` and the archive and re-run `bracket.csv` (function `coverage`) is kept unchanged. Rule K6p requires it to agree field by field with the governing derivation, and it does. Section 2's mentions of the `cmp_*.txt` files describe these supplementary inputs.

| Item | Setting | t1221-0eef92 result | Covering record | Coverage | Parts (span items only) |
|---|---|---|---|---|---|
| I1 | all | IDENTICAL | t1221-0eef92 | IDENTICAL (single record) | — |
| I2 | A | IDENTICAL | t1221-0eef92 | IDENTICAL (single record) | — |
| I3 | A | IDENTICAL | t1221-0eef92 | IDENTICAL (single record) | — |
| I4 | A | IDENTICAL | t1221-0eef92 | IDENTICAL (single record) | — |
| I5 | A | IDENTICAL | t1221-0eef92 | IDENTICAL (single record) | — |
| I6 | A | IDENTICAL | t1221-0eef92 | IDENTICAL (single record) | — |
| I7 | A | IDENTICAL | t1221-0eef92 | IDENTICAL (single record) | — |
| I8 | A | IDENTICAL | t1221-0eef92 | IDENTICAL (single record) | — |
| I2 | B | IDENTICAL | t1221-0eef92 | IDENTICAL (single record) | — |
| I3 | B | IDENTICAL | t1221-0eef92 | IDENTICAL (single record) | — |
| I4 | B | IDENTICAL | t1221-0eef92 | IDENTICAL (single record) | — |
| I5 | B | NOT-DETERMINED | t1222-5d975e | IDENTICAL (single record) | — |
| I6 | B | NOT-DETERMINED | t1222-5d975e | IDENTICAL (single record) | — |
| I7 | B | NOT-DETERMINED | t1222-5d975e | IDENTICAL (single record) | — |
| I8 | B | NOT-DETERMINED | t1222-5d975e | IDENTICAL (single record) | — |
| C1 | all | IDENTICAL | t1221-0eef92 | IDENTICAL (single record) | — |
| C2 | all | NOT-DETERMINED | t1221-0eef92+t1222-5d975e | IDENTICAL per part (composition) | row A: t1221-0eef92; row B: t1222-5d975e |
| C3 | all | NOT-DETERMINED | t1221-0eef92+t1222-5d975e | IDENTICAL per part (composition) | lines 1–5: t1221-0eef92; line 6: t1222-5d975e |

Result:
- 12 items are covered by t1221-0eef92.
- 4 items are covered by t1222-5d975e: I5–I8 at (0.30, 0.1, 60). For each of them, the `reference` string in t1222-5d975e is byte-equal to the one in t1221-0eef92, so both records compare the same exact fields with the same archive values.
- 2 span items, C2 and C3, are covered by composition, part by part. For C2 row B, the checker also verifies that the non-T1 cells of the regenerated row B equal the archive row B. For C3 line 6, the reference line text printed by both records is byte-equal.
- **No original item remains NOT-DETERMINED.**

What this composition is not:
- It is not a pre-registered verdict, and it does not merge the two records.
- t1221-0eef92 keeps its governing verdict, NOT-DETERMINED (operational), as of record. Its C2/C3 rows stay NOT-DETERMINED in that record.
- t1222-5d975e has its own governing verdict, REPRODUCED-WITHIN-TOLERANCE, which is reported beside the first.

Disclosed beside the composition, and not folded into it:
- t1222-5d975e changed execution parameters:
  - `KILL_S` went from 570 to 1500 s by runtime rebinding;
  - the outer cap was 1620 s;
  - prep and finish had 300 s caps;
  - phase B was driven through the committed `certify_step3c.bracket(scr, 'B')`, not through `run_step3c.sh B`.
- The per-evaluation times of 390.4/395.3 s (archive) and 714.7/721.9 s (re-run) are host observations only.
- The `dgeev` moduli are frozen step-3b inputs.
- B4K-31's ratio interval [2.4310, 2.4810] was not a binding item of either record, so it is not covered.

## 4. Before/after of the changed units

| Unit | Before (base `5ce6df7b…` / `65b1d02d…`) | After |
|---|---|---|
| Report header, line 19 | Ends with the r24 text, including "§10.4 replaces the G3 OPEN_QUESTION row by the record t1221-0eef92" | Unchanged prefix, then an appended dated r25 entry labelled **[DERIVATION]**. It reports t1222-5d975e (REPRODUCED-WITHIN-TOLERANCE, `KILL_S` 570 → 1500 s, review record absent) beside t1221-0eef92, whose NOT-DETERMINED (operational) stays of record, and it records U10-23 |
| §10.4 row G3 | t1221-0eef92 only, ending "Not a reproduction of the full entries; G3 stays open for (0.30, 0.1, 60)" | Two records, each with its own governing verdict. The #B binding fields are listed exactly. The KILL_S override, the run times, the frozen `dgeev` status, the 12/4/2 coverage and "no original item remains NOT-DETERMINED" are stated, along with the restriction of audit t1221-9da2ce and the cluster-correspondence premise, which stays unaddressed. The phrase "G3 stays open for (0.30, 0.1, 60)" is removed, because it is no longer true for the binding fields |
| §10.5 | U10-20 … U10-22 | U10-20 kept as of record; new row U10-23 **[DERIVATION]** with the composition |
| Register, above the D1 r17 note | — | D1 r18 revision note (heading and two paragraphs) |
| Register, end of file | r17 per-entry notes | Plus a "Per-entry notes, r18" table with exactly the two rows r18/B4K-30 and r18/B4K-31, covering the (0.30,0.1,60) part |
| §10.4 row G6 | "superseded in part (r24) by the later records of rows G3 …" | **Unchanged.** It points to row G3, which now names both records, so no new pointer is needed (PREREG P2) |

Line effects:
- No line above §10.4 moves.
- Report lines after the base line 1038 shift by +1. These are all in §11 and below.
- Register lines from the inserted r18 note onward shift by +6.

## 5. Checks

- **[NUMERICAL_OBSERVATION]** `check_r25.py` gives `RESULT: PASS (0 failures; rules K0-K8)` on the edited files (`data/lab/d2_report/r25_s10-t1222-1f7457/check.log`).
- **[NUMERICAL_OBSERVATION]** `run_negative_controls_r25.py`: the clean copy passes, and all 17 mutated copies are rejected (`negative_controls.log`). That is 16 pre-registered controls plus one extra (c17, the header verdict erased).
- **[NUMERICAL_OBSERVATION]** Existing checkers, run unmodified in scratch tree copies before and after the edit (`checkers_before_after.txt`, summary lines only):
  - All 20 checkers return the same result as before, except one: `sim/lab/d2_report/section1-t1222-d40302/check_section1.py` goes from PASS to FAIL (3).
  - That checker fails only on its rules H and S, which compare the SHA-256 of the report and register with their pre-task-d40302 values. This is snapshot-hash only, and any edit of these files triggers it. None of its content rules fails.
  - `check_section10.py` keeps its 3 pre-existing S0 failures, and its unit count goes from 58 to 59. The new row passes the single-label rule L1.
  - `sim/lab/d2_report/section9-t1218-fb2b1d/check_section9.py` passes before and after.
  - `check_r24.py` requires base arguments that are not available here. It exits 2 with a usage error both times.
  - All other checkers fail before and after with the same summary lines.
- **[NUMERICAL_OBSERVATION]** Repository checks on the final state: see §6.

## 6. Repository checks (summary lines only)

Both checks were run on 2026-12-22 in a scratch copy of the final tree, so the binaries they build stay outside the workspace. Toolchain: Apple clang 21.0.0 as `g++`, Python 3.14.8, Darwin 25.6.0.

- `make verify`: exit 0. `SUMMARY: 30 passed, 0 failed`.
- `make replay-check`: exit 0.
  - `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`
  - `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed`
  - `[PASS] --self-test-fail exited with status 1 on single-field boundary corruption (1/82 failed) as required.` The log's second regression line, 81 passed and 1 failed, is this required corruption control.
- `make stage0-verify` was not run. This change cannot affect it, and the runner runs it at integration.

## 7. Model assumptions register (neutrality §3; no model introduced, none assessed beyond what the two records state)

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Two-field M-FLS $(\sigma,\psi)$ continuum model, as in Phases A–B | `IMPOSED` | neutrality standard §4.1 |
| Mathematical model | $l=0$ linearization; quadratic pencil $Q(\lambda)=\lambda^2 I+\lambda G+K_0$ | `IMPOSED` + `DERIVED` (pencil from the committed export) | both record REPORTs §8 |
| Discretization | Radial finite differences, $h=0.1$, $N=599$ | `COMPUTATIONAL` | idem |
| Regulator / cutoff | Finite box $r_{\max}=60$ | `COMPUTATIONAL` | idem |
| Boundary conditions | Dirichlet box | `COMPUTATIONAL` | idem |
| Other numerical choices | Exact rational sign evaluations at dyadic end points; frozen step-3b `dgeev` values; `KILL_S` 570 s (t1221-0eef92) and 1500 s (t1222-5d975e), execution only | `COMPUTATIONAL` | idem |
| Excitation ladder X0–X5 | X0 spherical $l=0$ ansatz · X1–X5 not addressed by this task | | |
| Geometric facets | No geometric claim | | |
| Result type | Report correction composing two reproduction records; no existence, stability or formation result | | |
| Scope sentence (N3) | "This composition holds for the committed step-3c evaluation code on the two finite $N=599$ matrix pairs, on the recorded host and toolchain of each record, for the binding fields of t1221-0eef92 only." | | |

## 8. Not claimed

- No register entry changes status, and nothing is promoted.
- The full entries B4K-29 … B4K-31 are not reproduced. Agreement holds for binding fields only.
- No statement is made about other hosts, the continuum, nonlinear stability or the foundational hypothesis.
- `dgeev` was not re-run.
- The cluster-correspondence premise of B4K-32/B4K-33 stays unaddressed.
- The open owner decisions OD-005, OD-009, OD-010 and OD-012 are neither resolved nor anticipated.

## 9. Reproduce

```sh
S=sim/lab/d2_report/r25_s10-t1222-1f7457; D=data/lab/d2_report/r25_s10-t1222-1f7457
# BASE_REPORT / BASE_REGISTER: the pre-task files (SHA-256 in PREREG P1)
python3 -I -B $S/check_r25.py --base-report $BASE_REPORT --base-register $BASE_REGISTER --write-coverage $LAB_SCRATCH/coverage.csv > $D/check.log
python3 -I -B $S/run_negative_controls_r25.py $BASE_REPORT $BASE_REGISTER $LAB_SCRATCH/nc > $D/negative_controls.log
python3 -I -B $S/run_existing_checkers.py <scratch tree copy> before|after
python3 -I -B $S/edits_r25.py $BASE_REPORT $BASE_REGISTER <out report> <out register>   # regenerates the edits byte for byte
python3 -I -B $S/recon_bases_r25.py publication/2026-12/TECHNICAL_REPORT.md publication/2026-12/CLAIMS_REGISTER.md $LAB_SCRATCH/base_report_masked.md $LAB_SCRATCH/base_register.md   # revision 2: bases from the edited files
python3 -I -B $S/edits_r25.py --masked $LAB_SCRATCH/base_report_masked.md $LAB_SCRATCH/base_register.md <out report> <out register>   # revision 2: from the G3-masked base
```


## Revision 1 (after the cross-provider review; 2026-12-22)

Amendment sealed before any revision-1 edit: `research/track-d/D2-r25-g3-t1222-1f7457/PREREG_REV1.md`, SHA-256 `31f61980c2c54869175b227be6e1190fa7300e46f61be657f47db6dc561a4f55` (`PREREG_REV1.sha256.txt`). The original `PREREG.md` (`0f4b4502…`) is unchanged. The amendment only adds rules and controls.

| Finding | Response |
|---|---|
| F1 (major): the checker accepted a correct number in the wrong field, a wrong U10-23 verdict and a missing path inside a command | **Fixed.** New rule **K9** (`k9_r25.py`) sets, for every changed unit, required *bound templates*. Each one fixes the record, setting and field name, and fills in values read from that specific committed field (setting row of `bracket.csv`, specific `runs.json` phase, `OVERALL` row of the specific record, `stdout_B.txt` for `KILL_S`, both `toolchain.txt`, base-register B4K-31 row, recomputed coverage). All templates must be present. After they are blanked, no digit may remain outside declared non-data contexts (ids, dates, revision tags, section signs, row/item ids), and no verdict word may remain at all. New rule **K10** checks every repository path anywhere in a unit, including inside command spans, and every bare backticked file name against declared directories. The reviewer's three mutations are now controls c18–c20, and each is rejected (c18, c19 by K9; c20 by K10). |
| F2 (minor): the D1 r18 revision note (U-RN) had no label, and K5 exempted it | **Fixed.** The note's two paragraphs now carry **[NUMERICAL_OBSERVATION]** (the committed record verdicts and execution parameters) and **[DERIVATION]** (premises: the unchanged D1 status rule; checker rules K2 and K7). K5 no longer exempts U-RN: each bold-lead paragraph needs exactly one allowed label. Controls c21, c29a and c29b are rejected. |

**Report base (DERIVATION; premise: the reviewer regenerated the revision-0 report byte for byte from the exact base).** The exact pre-edit report base is not in this workspace, and no committed file holds the old G3 row. The report itself is **byte-unchanged** in revision 1. K0 now accepts either the exact base (`5ce6df7b…`) or a G3-masked base whose hash equals `MASKED_BASE_REPORT_SHA` = `9659ac46…`. That constant was computed by `recon_bases_r25.py` from the revision-0 report, by stripping U-H, deleting U-23 and masking the G3 line. A reviewer holding the exact base can confirm it: `python3 -I -B sim/lab/d2_report/r25_s10-t1222-1f7457/check_r25.py --print-masked-hash <exact base>` must print the same value. In masked mode, K1 still confines every report line except G3, which is why control c07 (G6 edit) is rejected. The register base is reconstructed **exactly** (`65b1d02d…`).

**Results (NUMERICAL_OBSERVATION; commands in the task result).**
- `check_r25.py` (G3-masked report base, exact register base): `RESULT: PASS (0 failures; rules K0-K10)`, coverage 12/4/2, NOT-DETERMINED 0, `coverage.csv` byte-identical to the recomputation (`check.log`).
- Negative controls: `NEGATIVE CONTROLS: ALL AS EXPECTED (31 controls incl. clean c00)`. That is c01–c17 as before, plus c18–c29b of PREREG_REV1 A4. Each log line names the rules that fired (`negative_controls.log`).
- Existing checkers on the revised tree: all 20 summary lines are identical to the revision-0 "after" block (`checkers_before_after.txt`, block `after-rev1`). Disclosure unchanged: only `section1-t1222-d40302/check_section1.py` newly fails relative to "before", on snapshot-hash rules H and S.
- `make verify` and `make replay-check` on a scratch copy of the revised tree: see the task result for the summary lines.

**Limits (stated, not resolved).** The K9 templates fix the current wording of the units, so a faithful rewording would also be rejected. This is deliberate: it is a correction of a fixed text. The declared non-data contexts (for example item ids such as `I5–I8`) are not themselves checked against data, except where a template contains them. The masked-base constant is author-computed and depends on the reviewer-confirmed premise above.

## Revision 2 (after the second cross-provider review; 2026-12-23)

Amendment sealed before any revision-2 edit: `research/track-d/D2-r25-g3-t1222-1f7457/PREREG_REV2.md`, SHA-256 `3d0e3d43584b52cd46612d41c24b9ce11203095ef52f51c572c0a918364de325` (`PREREG_REV2.sha256.txt`, sealed 2026-12-23T07:12:27Z). `PREREG.md` and `PREREG_REV1.md` are unchanged. The coverage result does not change: 12 items by t1221-0eef92, 4 by t1222-5d975e, 2 by composition, 0 NOT-DETERMINED.

| Finding | Response |
|---|---|
| F1 (major): the checker still accepted a wrong record id at the start of U-RN, a bracket-#B citation pointing at the other record's `verdicts.csv`, and a wrong timing-field list | **Fixed.** I tightened K9 in `k9_r25.py`. **K9a:** once the templates are blanked, neither record id may remain anywhere in a unit, bare or inside a path. Each record id and each record-specific citation therefore has to sit inside a template that fixes its context. These templates cover: the U-RN opening, the evidence cells of G3, U10-23, r18/B4K-30 and r18/B4K-31, the G3 review-record pointer, and the r18 per-entry header line, which is now checked as unit `r18/header`. Cited `verdicts.csv` rows must exist in that record's file. **K9b:** the I, C and T ids are no longer declared contexts. The G3 timing-field list is read from the t1222-5d975e `REPORT.md` sentence "differences confined to the sealed timing fields …". The U10-23 span citation is bound to the recomputed C2/C3 parts. The reviewer's three mutations are controls c30, c31 and c32, and each is rejected. |
| F2 (minor): "with one execution-parameter change" ran the certifier override together with the driver limits | **Fixed.** G3 now says: "Its only override to the committed evaluation code was the certifier hard kill, with `KILL_S` raised from 570 to 1500 s by runtime rebinding of the module constant; separately, its driver limits were an outer cap of 1620 s on the phase-B background command and 300 s caps on prep and finish." U-H, U10-23 and U-RN add "as its only override to the evaluation code". r18/B4K-30 says "(driver outer cap 1620 s on phase B)". **K9c** binds these values to `stdout_B.txt` and `runs.json` (phase-B `cap_seconds`, and the equal `prep`/`finish` `cap_seconds`). It also binds them to the record's own REPORT §1 list. Controls c37 and c38 are rejected. |
| F3 (minor): "not in / absent from this snapshot" depended on which snapshot the reader had | **Fixed.** U-H, G3 and U-RN now say the review record "was not in this task's authoring snapshot of 2026-12-22 and is not cited". §2 above says the same. K4 requires the dated phrase in all three units and forbids "absent from this snapshot" and "not in this snapshot". Control c33 is rejected. I did not read the review-record directory present in the revision-2 workspace and do not use it. |

**Report edit (CONDITIONAL_CONSTRUCTION; premise: the G3-masked base hash `9659ac46…` that the reviewer independently confirmed against the exact base).** The report changes in revision 2, and the exact base is still absent. So the report was regenerated with `edits_r25.py --masked`. That mode replaces the masked G3 line whole, appends U-H and inserts U10-23, exactly as exact-base mode does. Its output therefore equals what exact-base mode would produce, because the G3 line is the only part the mask hides and it is overwritten in both modes. The register was regenerated from its exact reconstructed base (`65b1d02d…`). Resulting SHA-256: report `8937be4c…a334`, register `0a78c128…2beb`.

**Results (NUMERICAL_OBSERVATION; commands in the task result).**
- `check_r25.py` (G3-masked report base, exact register base): `RESULT: PASS (0 failures; rules K0-K10)`. Coverage is 12/4/2 with 0 NOT-DETERMINED, and `coverage.csv` is byte-identical to the recomputation. The "units checked" line lists the six K5 units. The seventh unit, `r18/header`, is checked by K9/K10 only.
- Negative controls: `NEGATIVE CONTROLS: ALL AS EXPECTED (41 controls incl. clean c00)`. The new controls c30–c39 follow PREREG_REV2 B4. In c11 and c24 only the locator string changed, adapted to the reworded sentences; each still makes the same mutation (KILL_S disclosure removed; 570 → 540).
- Existing checkers (`checkers_before_after.txt`, blocks `before-rev2-snapshot` and `after-rev2`). In this revision's snapshot, `check_register` reports 37 problems instead of 31, and `check_r23` adds `C9-LOCATOR` on `docs/research/OWNER_DECISIONS.md:111`. Both differences are already present in the reconstructed pre-edit state, so this edit did not cause them; they match what the reviewer saw. Between `before-rev2-snapshot` and `after-rev2`, two lines differ:
  - `section1-t1222-d40302` goes from 2 to 3 failures: snapshot-hash rules H/S, disclosed since revision 0.
  - `check_section10` goes from 5 to 3 failures. The two extra "before" failures (L1, R1) are the placeholder line `| G3 | <masked> |` of the masked base; the remaining three are the pre-existing S0 failures.

  `check_section9` passes in both. No existing checker was edited.
- `make verify`: `SUMMARY: 30 passed, 0 failed`. `make replay-check`: `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`, `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed`, and the deliberate corruption run fails with 1/82, as required. Both ran on a scratch copy of the revised tree and exited 0.

**Limits (stated, not resolved).** The templates still fix the current wording. The F, P, K and G ids, dates, section signs and other task ids (t1221-9da2ce, t1222-1f7457) are still declared contexts, checked only where a template contains them. The seal chronology rests on the recorded timestamps; the snapshot gives no independently authenticated edit history.

## Revision 3 (after the third cross-provider review; 2026-12-23)

Amendment sealed before any revision-3 edit: `research/track-d/D2-r25-g3-t1222-1f7457/PREREG_REV3.md`, SHA-256 `3f9d483529ca85b6057e9648f2003a717583e2f1b46398738171c917f398332d` (`PREREG_REV3.sha256.txt`, sealed 2026-12-23T07:38:41Z; the sha file holds only the hash line). `PREREG.md`, `PREREG_REV1.md` and `PREREG_REV2.md` are unchanged. The coverage result does not change: 12 by t1221-0eef92, 4 by t1222-5d975e, 2 by composition, 0 NOT-DETERMINED.

| Finding | Response |
|---|---|
| F1 (major): a wrong file could replace a citation outside any bound template, because K9 removed remaining paths and file names from the residual and K10 only checked existence | **Fixed.** Before sealing, I ran a probe in the scratch area: a copy of the checker that reports residual citations instead of removing them. It found seven unbound citations: G3 `checks.csv` and the G3 coverage.csv path (the reviewer's two), the U10-23 and header PREREG.md paths, the header `docs/lab/D2_R25_REPORT.md` pointer, the header `verdicts.csv` premise, and the U-RN `check.log` path. **New rule K9d:** after the templates are blanked, no repository path and no backticked file name may remain in a unit. Each of the seven now sits in a template with a data premise. The C1 filename is read from the t1221-0eef92 `verdicts.csv` item "C1 … byte identity" and requires IDENTICAL. The coverage path requires that file's rows to equal the recomputed coverage. The PREREG path requires `PREREG.sha256.txt` to verify and a "## P3." heading. The task-report pointer requires the composition table. The `check.log` path requires a final `RESULT: PASS`. The reviewer's counterexamples are controls c40 and c41, and c42–c49 add eight more (PREREG_REV3 C4). All are rejected. |
| F2 (minor): the derivation named supplementary files as premises, beyond the four authorized files | **Fixed.** §3 now separates the governing premises (both `verdicts.csv` and both REPORT §3 tables) from a supplementary consistency check (`cmp_*.txt`, both `bracket.csv`). `check_r25.py` now computes `coverage.csv` from the new function `coverage_primary`, which reads only the four files. The old function `coverage` is kept unchanged, and rule K6p requires the two to agree. The U10-23 premise parenthesis was reworded as sealed in PREREG_REV3 C1. This is the only report or register text change in revision 3. |

**Report edit (CONDITIONAL_CONSTRUCTION; same premise as revision 2).** The report was regenerated with `edits_r25.py --masked` from the G3-masked base (`9659ac46…`), and the register from its exact base. Resulting SHA-256: report `2ae9776b…d6a2`; register `0a78c128…2beb`, unchanged from revision 2. Reconstructing the bases from the edited files gives them back byte for byte.

**Results (NUMERICAL_OBSERVATION; commands in the task result).**
- `check_r25.py`: `RESULT: PASS (0 failures; rules K0-K10)`. Coverage is 12/4/2 with 0 NOT-DETERMINED. The governing coverage is byte-identical to the committed `coverage.csv`, and it equals the supplementary derivation (K6p).
- Negative controls: `NEGATIVE CONTROLS: ALL AS EXPECTED (51 controls incl. clean c00)`.
- Two extra scratch checks, not pre-registered and reported only as supplementary observations:
  - An appended unbound citation ("`checks.csv` byte for byte (see `bracket.csv`)") is rejected by K9d alone, with one failure.
  - Altering the t1221-0eef92 REPORT §3 C2 row in a scratch tree copy makes K6p fire, together with K8.
- Existing checkers: block `after-rev3` in `checkers_before_after.txt`. All 20 summary lines are identical to `after-rev2`. No existing checker was edited.
- `make verify`: `SUMMARY: 30 passed, 0 failed`. `make replay-check`: `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`, `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed`, and the deliberate corruption run fails with 1/82, as required. Both ran on a scratch copy of the revised tree and exited 0.

**Limits (stated, not resolved).** Revision 2's limits still apply. K6p proves only that the two derivations agree on the committed files. Like all K8-hashed evidence, it does not check the records' own internal correctness, which their own reviews covered.
