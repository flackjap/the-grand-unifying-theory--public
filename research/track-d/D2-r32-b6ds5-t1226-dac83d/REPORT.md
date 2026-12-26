# REPORT — D2 r32 + D1 r23 (task t1226-dac83d): B6d stage-5a and stage-5b outcomes applied to the claims register and the technical report (correction only)

Author: Claude (research-author role). UNREVIEWED until this task's cross-provider review.

- Preregistration: `PREREG.md`, SHA-256 `b9aa229415887f8c5b7f1c4a9072d10779ad1601ae0de5b5d2ab952ce5923922` (`PREREG.sha256.txt`). It was sealed 2026-12-26T10:15:24Z, before any draft edit, and re-verified after the work (`PREREG.md: OK`).
- Code: `sim/lab/d2_r32_b6ds5-t1226-dac83d/`. Data: `data/lab/d2_r32_b6ds5-t1226-dac83d/`.
- No solver, certificate tool or bound computation was run.
- Revision r1, after the cross-provider review (verdict: revise; findings F1–F3, all in the task checker): only `check_r32.py`, `checker.log`, `repo_checks.txt`, this report, the scripts README and `docs/lab/D2_R32_REPORT.md` changed. Both publication drafts are byte-identical to round 0. See §2 (task checker) and §3 items 3 and 5.

Labels: **E** ESTABLISHED, **MA** MODEL_ASSUMPTION, **D** DERIVATION, **NO** NUMERICAL_OBSERVATION, **OQ** OPEN_QUESTION.

**Scope sentence (N3).** Every statement here concerns only the algebraic plus floating-point evaluation error of committed finite-grid discrete σ systems of the B6d M-FLS constrained adiabatic two-body configuration, under each certificate's own per-cell premises. It concerns only the verdict rows those certificates name. It says nothing about discretisation, box, continuum or joint-limit error, about other cells or models, or about the Dynamic-Space Hypothesis.

## 1. Question and conditions

These are restated from PREREG §0, which was fixed before any edit. The question has two parts:
- Which draft statements on B6d algebraic error became stale after stage 5a (t1226-4862d7) and stage 5b (t1226-994c1b)?
- Can they be corrected to the seven-cell state (P1, S1–S4, C1, C2; C3 not certified) with no status change, and without any executed existing checker changing its outcome?

## 2. Results

**MA (procedural).** The committed stage-5a and stage-5b reports, `bounds.csv` and `repro.csv` are the authoritative sources. They are cited as recorded and are not re-derived or edited.

**NO (target search).** Command: `python3 -I sim/lab/d2_r32_b6ds5-t1226-dac83d/search.py --root $LAB_SCRATCH/before --out data/lab/d2_r32_b6ds5-t1226-dac83d/targets.csv` (log `search.log`). There are 15 hit lines and 14 targets:
- register lines 1488, 1492–1502 and 1506 (the whole r22 block);
- report line 378.

Register line 240 is NOT-TARGET (an unrelated B6C-12 phrase). The popular article has 0 hits, so there is no article proposal. No draft line says "awaiting stage 5b".

**NO (ratio re-check).** Command: `python3 -I sim/lab/d2_r32_b6ds5-t1226-dac83d/ratio_recheck.py --out data/lab/d2_r32_b6ds5-t1226-dac83d/ratio_recheck.csv`. It computes the exact rational quotient of the committed strings:
- C1: 1.583489e-03 / 1.339003465e-02 = 31669780/267800693 = **0.118259**;
- C2: 1.835231e-03 / 1.918827833e-02 = 183523100/1918827833 = **0.0956433**.

Both equal the stage-5a REPORT §2 values at the printed precision. B_tot < margin and enclosure hi < threshold hold for both. The stage-5b C3 row is NOT-CERTIFIED and has empty numeric fields. Result: `RATIO_RECHECK: PASS`.

Side observation (NO). For C1 the printed B_tot string equals the printed B_alg string, although B_eval = 4.146e-12. Each string is rounded up separately at 7 significant digits, so this is not an inconsistency. The conservative ratio (B_alg + B_eval strings)/margin also prints as 0.118259.

**NO (dispositions; `dispositions.csv`).** All 14 targets are APPLIED. None is DEFERRED-CHECKER-CONFLICT and none is dropped.
- T1–T13 (register): the lines are unchanged and hash-locked. Each is qualified by one row of the new section "### Per-entry notes, r23: …", and by the state statement Q23.
- T14 (report line 378): one segment is replaced, with its labels, tags and cell count kept.

**NO (existing checkers; `existing_checkers_before_after.log`).** The r31 list of 27 invocations was run, plus `check_r31.py`, `check_r31.py --pretask` and `evidence.py` of D2 r31 (30 invocations in all). They ran unmodified on full before- and after-copies in `$LAB_SCRATCH`, using `sim/lab/d2_r32_b6ds5-t1226-dac83d/existing_checkers.py` and `compare_checkers.py`.
- Result: `SUMMARY: 28 of 28 executed checkers SAME (normalised); 26 of 28 with byte-identical raw problem lists; 2 invocations NOT-EXECUTED`. The two NOT-EXECUTED invocations are `check_r24.py` and `check_r25.py`, which hit an argparse required-argument error both before and after, as in r31.
- The two raw differences are masked by the r31 normalisation. One is an embedded reconstructed-hash digest in `check_section3_b4k.py`. The other is the register line total in `check_r19.py`, which goes from 1501 vs 1389 to 1525 vs 1389.
- In both states the r30 `line_diff.py` gives `LINE_DIFF: PASS`, `check_r31.py` gives `RESULT: PASS`, `--pretask` gives `PASS (24/24)`, and the files written by `evidence.py` give `LINE_DIFF_R31: PASS` and `REGISTER_PREFIX: PASS`.

**NO (register integrity; `register_prefix_check.txt`, `status_cells_before_after.csv`).**
- The first 1506 lines are byte-identical.
- 24 lines are appended, with one new heading and 13 r23 rows.
- All 297 status rows have identical Kind, Status and Reviews cells.
- Report: `LINE_DIFF_R32: PASS`. Only line 378 differs, and the line count stays at 1154.

**NO (task checker; `checker.log`).** Command: `python3 -I sim/lab/d2_r32_b6ds5-t1226-dac83d/check_r32.py --controls --log data/lab/d2_r32_b6ds5-t1226-dac83d/checker.log` → `RESULT: PASS`; `CONTROLS: 19/19 negative controls rejected; intended rule fired in 19/19; benign controls passed 2/2 -> PASS` (revision r1; see §3 item 5). Each negative control must be rejected **and** must fire the rule it targets (the log lists every rule that fired). The controls, with their intended rule, are:
- K1, K2: wrong C1 or C2 ratio (R5);
- K3: the C2 1e-10 condition removed in the register (R5); K3b: the same in report line 378 (R9);
- K4, K11, K13, K14–K18: C3 called certified (R6). K4: "is certified in record t1226-994c1b" in Q23. K11: added "C3 is certified as well." K13: line 378 "which is certified by the fail-closed". K14: "is certified (not NOT-CERTIFIED)", which keeps the `NOT-CERTIFIED` token (reviewer counterexample 1). K15: pre-mention "The certified cell C3 has a bound." (reviewer counterexample 2). K16: "C2 is certified and so is C3." K17: "All three MODERATE cells are certified." K18: "certified" inside the C3 parenthesis of line 378;
- K5: a Kind cell of B6D-11 changed (R3, and R1);
- K6: 3/12 coverage (R5);
- K7: prefix line altered (R1);
- K8, K12: C3 verdict called confirmed or refuted (R6);
- K9: another report line altered (R4);
- K10: an r23 row removed (R7).

Benign controls, which must **not** be rejected (false-positive guards for R6): B1 adds "C1 and C2 are certified, and C3 is NOT-CERTIFIED."; B2 adds "C3 stays uncertified and not covered."

R6 is a lexical screen. It is not a proof that no wording could call C3 certified. Its tested reach is exactly the controls above.

**NO (tag audit; `tag_audit.log`).** 0 tag findings before and after.

**NO (repository checks; `repo_checks.txt`, summary lines only).**
- `make verify` 30 passed, 0 failed.
- `make replay-check` 82 passed, 0 failed, with its controls as required.
- stage0-verify: VERIFIED OK at both optimization levels, with the corruption control rejected.

All three exit 0 on a scratch copy of the after-state.

**D (Q23; premises: stage-5a REPORT §2, §3, §7; stage-5b REPORT §2, §7; their bounds.csv and repro.csv as recorded).** Certificates exist for seven cells:
- **P1 and S1–S4**, under their r22 premises.
- **C1** (`G_ref`, R0=36, origin, $X_2-1$): BOUND-BELOW-MARGIN, under stage-1 Lemma 1, Corollary 2 and Proposition 3, re-checked per matrix.
- **C2** (`G_r80`, R0=24, two-centre, $|X_3-1|$): BOUND-BELOW-MARGIN, under the same premises. It is also conditional on the inherited, uncertified `F_EVAL_UNCERT = 1e-10` force-evaluation allowance, and the stage-3 tolerance-proxy check (iv) was not available for it.

**C3** (`G_h16`, R0=36, origin, X2) is NOT-CERTIFIED by the fail-closed reproduction rule: one E_tot string mismatch, no bound. This outcome is neither evidence for nor against its committed HOLDS verdict.

The origin X2 BOUND-HOLDS aggregate stays not covered (2/12: S2, C1). B6D-11, B6D-20 and B6D-28 stay partly answered, with unchanged Kind and Status. The R0=24 joint limit stays UNDECIDED (B6D-31). Each certificate covers only its own row. There is no transfer to other cells or to discretisation, box, continuum or joint-limit error.

**D (B6D-16 narrowing).** The r22 clause "the cells `G_h32` and `G_r80` at R0=24 are uncertified" is now inexact for `G_r80`, which is C2. C2 is a certified HOLDS constituent. The BOUND-FAILS aggregate does not need it, so B6D-16 and the aggregate are unchanged. `G_h32` at R0=24 stays uncertified.

## 3. Deviations and disclosures

1. **Pre-seal wording screening.** The wording was applied to a scratch copy and the 30 checker invocations were run before the seal (PREREG §4). One draft of NEW378 contained the tokens HOLDS and BOUND-HOLDS. It added two NT6 messages to the frozen `check_section4_force_r6.py`, so the draft was reworded ("its committed verdict", "the origin X2 aggregate (`stage2/verdict.csv:117`)"). The register Q23 still names the HOLDS verdict and the BOUND-HOLDS aggregate.
   The wording also respects stale sealed rules of the r31 checker:
   - "certified" may not appear in a clause naming `G_r80`;
   - no owner-decision ID may appear in the register tail.

   So line 378 says "certificates exist for seven cells" and does not call C2 "certified". The meaning is the same. The constraint is recorded here.
2. **Pre-seal ratio-script correction.** See §2 and PREREG §3. A string-sum inequality that the stage-5a rounding does not imply was made informational.
3. **Post-seal checker-implementation narrowing (D1, `check_r32.py`).** The first run of R6 flagged two false positives: "stays not covered" (negated) and "C1, C2 are certified … and the third (C3) is NOT-CERTIFIED". In round 0, R6 counted a positive word against C3 only if it followed a C3 mention within 120 characters and was not negated. The sealed rule text, which says that C3 must not be said to be certified or covered, is unchanged. Controls K11–K13 were added after this change. The round-0 claim that they "show that R6 still rejects positive C3 statements in both files" was **wrong**: the cross-provider review (findings F1, F2) showed that K13 and K4 were rejected by R4 and R5 alone, and that two C3-certified mutations of Q23 passed the whole checker. D1 is superseded by item 5. The round-0 run is not kept, because it was overwritten by the passing run. This is disclosed here.
4. **Label correction in the copied runner.** The header string of `existing_checkers.py`, copied from r31, was relabelled from t1226-cf809a to t1226-dac83d, and both states were re-run. The results are identical.
5. **Revision r1: task-checker repair (deviation D2, `check_r32.py` only; review findings F1–F3).** No draft, wording, sealed rule text, existing checker or earlier record was changed. Both drafts are byte-identical to round 0.
   - **F1 (major).** In round 0, R9 and the line-378 R6 ran only when the exact NEW378 string was present, so every mutation of NEW378 was caught by R4 alone. Now R9 and R6 always run on line 378. Doing this exposed a second gap: R9's bare `` `1e-10` `` token is also satisfied by S1's A4 allowance on the same line, so K3b still did not fire R9. R9 now also requires the C2-specific phrase "for C2 also the inherited uncertified `1e-10` F allowance". This tightens the check. It implements the sealed R9 intent (the C2 condition) and no threshold is involved.
   - **F2 (major).** In round 0, R6 split clauses at every `;`, including the `;` inside "C3 (`G_h16`, R0=36, origin, X2; `…:113`)". This cut Q23's C3 sentence apart, so R6 never fired on K4. It also looked only at positive words that came after a C3 mention, within 120 characters. Now clauses are split only at a top-level `.` or `;`, outside brackets, code spans and math. Each un-negated "certified"/"covered" is attributed to the nearest cell mention before it in its clause, or, if there is none, to the nearest one after it. The word is rejected if it is attributed to C3, or if the clause contains an inclusive marker ("so is", "as well", "also", "both", "all three", …). "All/the/each of the three MODERATE cells" counts as a C3 mention. Both reviewer counterexamples are now controls (K14, K15) and are rejected. The reviewer's `"C3 (" + 125×"x" + ") is certified."` also gives an R6 message. Benign controls B1 and B2 guard against the round-0 false positives.
   - **F3 (minor).** In round 0, R3 compared the after-register with its own first 1506 lines, so it could not detect a prefix change (only R1 could). Now R3 compares against the recorded pre-edit status rows in `data/lab/d2_r32_b6ds5-t1226-dac83d/status_cells_before_after.csv`. That file is written by `evidence.py` from the before-copy, and its SHA-256 (`70f475bc…5cf2`) is pinned in `check_r32.py`. K5 now fires R3 as well as R1.
   - **Controls harness.** `--controls` now requires each negative control to fire its intended rule. It also requires the benign controls to pass, and it rejects a vacuous mutation (one whose replacement string is absent). `checker.log` was regenerated.
   - **Re-verification after the repair (r1).** The after-state was checked in four ways:
     - PREREG seal: `PREREG.md: OK`.
     - `evidence.py`: re-run into scratch, with all 4 outputs byte-identical to the committed files, so both drafts are unchanged.
     - Frozen list: `frozen_sha256.txt` gives 0 mismatches.
     - Existing checkers: the 30 invocations were re-run on a rebuilt before-copy (both drafts restored to the PREREG §1 SHA-256s, task paths removed) and on a fresh after-copy. `compare_checkers.py` gives a summary identical to lines 1–43 of the committed `existing_checkers_before_after.log` (`28 of 28 executed checkers SAME (normalised)`), and all 60 raw lines match the committed raw section.

     The tag audit gives 0 findings, and the three repository checks pass again (`repo_checks.txt`, r1 block).

## 4. Negative results and open points

- **OQ.** C3 (`G_h16`, R0=36, origin, X2) remains uncertified against algebraic error. The 10 uncertified constituents of the origin X2 HOLDS aggregate are open. The joint-limit inputs are open (B6D-31 UNDECIDED).
- **NO (negative).** The twelve report lines that r31 left DEFERRED-CHECKER-CONFLICT (440, 445, 477, 682, 683, 793, 814, 843, 1107, 1115, 1117, 1118) are unchanged. They still await the already-open owner decision on superseding the r30 `line_diff.py`. The proposals that r31 holds for them (`sim/lab/d2_r31_b6dalg-t1226-cf809a/edits.py`) state the five-cell state and "three MODERATE uncertified cells". They are now stale and must be restated to Q23 before any application. That file is a frozen earlier record and is not edited here.
- **NO.** `research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md:53` (the r31 follow-up) was not searched. It is outside this task's three-file search and write scope.
- No review records for t1226-4862d7 or t1226-994c1b are in the snapshot. Register Reviews cells are not touched in any case.

## 5. Model-assumptions register (neutrality standard §3)

### Model assumptions register — B6d σ-system algebraic-error certificate state as applied to the drafts (this report)
| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Not assessed. The A–B M-FLS two-field solitons are taken as given | NOT APPLICABLE (editorial correction about numerical certificates) | neutrality standard §4.1 |
| Mathematical model | Discrete linear σ systems $A\sigma=b$ with ψ frozen, from the committed B6d solvers | `IMPOSED` (inherited) | stage-1 PREREG §1 (via stage-5a REPORT) |
| Discretization | Committed finite grids `G_ref`, `G_h16`, `G_h32`, `G_r52`, `G_r80` | `COMPUTATIONAL` | B6d stage 2/2b records |
| Regulator / cutoff | Finite box ($L_\rho$, $L_z$); its error is not bounded by any certificate | `COMPUTATIONAL` | stage-5a/5b scope sentences |
| Boundary conditions | Committed solver boundary conditions; origin-centred and two-centre exterior rows | `COMPUTATIONAL` | B6d records |
| Other numerical choices | SOR stopping 1e-11 (a stopping rule, not a bound); M-matrix barrier + DWR certificates; `F_EVAL_UNCERT=1e-10` (C2, S1; uncertified, inherited) | `COMPUTATIONAL` + `IMPOSED` (allowance) | stage-5a REPORT §3 |
| Excitation ladder X0–X5 | Not assessed (no excitation claim is made or changed) | NOT APPLICABLE | — |
| Geometric facets | Not assessed | NOT APPLICABLE | — |
| Result type | Conditional construction: correction of draft wording to recorded certificate verdicts | | |
| Scope sentence (N3) | "These corrections hold for the committed finite-grid discrete σ systems of the seven certified B6d cells under their per-cell premises. They bound only algebraic plus floating-point evaluation error, for their own verdict rows." | | |
