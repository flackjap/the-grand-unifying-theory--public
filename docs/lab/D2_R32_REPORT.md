# D2 r32 + D1 r23 (task t1226-dac83d): B6d stage-5a and stage-5b outcomes applied to the claims register and the technical report

Author: Claude (research-author role). UNREVIEWED until this task's cross-provider review. This is a correction only. No solver, certificate or bound computation was run, and no Kind, Status, Reviews, Scope, Claim, Source or label cell was changed.

- Full record: `research/track-d/D2-r32-b6ds5-t1226-dac83d/REPORT.md`.
- PREREG SHA-256 `b9aa229415887f8c5b7f1c4a9072d10779ad1601ae0de5b5d2ab952ce5923922`, sealed 2026-12-26T10:15:24Z, before any draft edit.

## Summary

**`[NUMERICAL_OBSERVATION]` Targets.** The recorded search (`data/lab/d2_r32_b6ds5-t1226-dac83d/targets.csv`) found 14 targets:
- register lines 1488, 1492–1502 and 1506 (the r22 block);
- technical-report line 378.

The popular article has no hit, so it needs no proposal.

**`[NUMERICAL_OBSERVATION]` Dispositions** (`dispositions.csv`):

| Disposition | Count | Lines |
|---|---|---|
| APPLIED | 14 | register 1488, 1492–1502, 1506 (each line unchanged, qualified by one row of the appended section "Per-entry notes, r23" and by the state statement Q23); technical report 378 (one segment replaced) |
| DEFERRED-CHECKER-CONFLICT | 0 | — |

**`[NUMERICAL_OBSERVATION]` Existing checkers.** 30 invocations were run: the r31 list plus `check_r31.py`, `check_r31.py --pretask` and the r31 `evidence.py`. Result:
- 28 of 28 executed checkers keep their exit code and an identical normalised problem list;
- 2 are NOT-EXECUTED in both states (`existing_checkers_before_after.log`).

**`[NUMERICAL_OBSERVATION]` Ratio re-check.** The exact rational quotients of the committed stage-5a strings are C1 = 0.118259 and C2 = 0.0956433. Both match the stage-5a report. Output: `RATIO_RECHECK: PASS`.

**`[NUMERICAL_OBSERVATION]` Task checker.**
- `RESULT: PASS`;
- `CONTROLS: 19/19 negative controls rejected; intended rule fired in 19/19; benign controls passed 2/2 -> PASS` (revision r1: the task checker was repaired after the cross-provider review, see below);
- tag audit 0 findings before and after;
- register prefix byte-identical (first 1506 lines) and 297/297 status rows unchanged.

The three repository checks pass on a scratch copy (`repo_checks.txt`; summary lines only).

**`[DERIVATION]` Certificate state now stated in both drafts** (premises: the committed stage-5a and stage-5b records):
- P1 and S1–S4 are certified as before.
- C1 (`G_ref` R0=36 origin X2) and C2 (`G_r80` R0=24 two-centre X3) are certified BOUND-BELOW-MARGIN. C2 is conditional on the inherited, uncertified 1e-10 force-evaluation allowance, and the stage-3 tolerance-proxy check was not available for it.
- C3 (`G_h16` R0=36 origin X2) is NOT-CERTIFIED: there was a reproduction-rule failure and no bound. Its committed HOLDS verdict is neither confirmed nor contradicted.
- The origin X2 BOUND-HOLDS aggregate stays not covered (2/12).
- B6D-11, B6D-20 and B6D-28 stay partly answered, and B6D-31 stays UNDECIDED.

**`[OPEN_QUESTION]`** C3. The other 10 constituents of the origin X2 aggregate. The joint-limit inputs.

## Revision r1 (task checker only)

The cross-provider review (verdict: revise) found three defects in the task checker `check_r32.py`. Both drafts are unchanged by this revision.
- **F1.** The line-378 rules R9 and R6 ran only when the exact new wording was present, so mutations of it were caught by the hash rule R4 alone.
- **F2.** R6 split the C3 sentence at a semicolon inside parentheses, and it missed positive wording placed before the C3 mention. Two C3-certified mutations passed the whole checker.
- **F3.** R3 compared the register with its own prefix.

All three are fixed: R9 and R6 always run; R6 uses a bracket-aware clause split with attribution to the nearest cell mention; R3 uses the recorded, hash-pinned pre-edit status rows. Each control must now fire its intended rule. The reviewer's two counterexamples are new controls (K14, K15), and two benign controls guard against false positives. R6 is a lexical screen, and its tested reach is its control set. The round-0 statement that K11–K13 demonstrated R6 on both files was wrong, and it is withdrawn (full record §3 items 3 and 5).

## N3 scope

Every corrected statement concerns only the algebraic plus floating-point evaluation error of the committed finite-grid discrete σ systems of the seven certified B6d cells, under their per-cell premises, and only their own verdict rows. Nothing here bears on discretisation, box, continuum or joint-limit error, on other cells or models, or on the foundational hypothesis.

## Follow-ups (not edited here)

- **Restate the twelve r31 proposals first.** The twelve report lines left DEFERRED-CHECKER-CONFLICT by r31 still await the already-open owner decision on superseding the r30 line-diff checker. Their held proposals in `sim/lab/d2_r31_b6dalg-t1226-cf809a/edits.py` predate stage 5a/5b and must be restated to the seven-cell state before they are applied.
- **Check the section-2 draft.** `research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md:53` was outside this task's scope and may need the same qualification.
- **Wording constraint from a frozen checker.** The frozen r31 checker still has a sealed rule against "certified" in any clause naming `G_r80`. Line 378 was worded within it ("certificates exist for seven cells"). A successor check should drop that rule.
