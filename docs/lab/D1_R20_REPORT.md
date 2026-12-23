# D1 r20 + D2 r27 report — closure of finding B2-R3-02 on B2-19, in wording only (task t1223-6f190a, 2026-12-23)

Author: Claude (research-author role). **UNREVIEWED.** A cross-provider review is required. Full report: `research/track-d/D1-r20-b2r302-t1223-6f190a/REPORT.md`. Pre-registration: `research/track-d/D1-r20-b2r302-t1223-6f190a/PREREG.md`, sealed before the first publication edit.

**Outcomes**
- **(a) NUMERICAL_OBSERVATION.** A standalone recomputation from the committed B2 CSVs (`sim/lab/d1_r20_b2r302-t1223-6f190a/recompute_thresholds.py`) matches all 32 r3 $K_{\max}$ rows of `data/lab/b2_summary.txt` string for string, including lines 155 and 174–176. It reproduces the finding's 183.799361468816, and two runs are byte-identical.
  - Unrounded values: 1.7271031683351912, 183.79936146881573, 67.80305045663857, 34.364521107106775 (B2-19); 0.21004819884439382, 1.415058012278868 (B2-20).
  - Only the B2-19 token 183.8 is a permissive literal. It is displayed above its unrounded value and CORRECTED to 183.7.
  - 1.727, 67.80 and 34.36 are displayed below their unrounded values: NOT-A-DEFECT. The r2 mapping note that said they share the issue is corrected.
  - B2-20's 0.210 and 1.42 are reported $K_{\max}$ values in a failure statement, not bounds on $K$: NOT-A-DEFECT.
- **(b) DERIVATION** (premises P-reg, P-err, P-pos and P-Lip of `research/track-b/B2_MFLS_BRANCH_CRITERIA.md:324–339`).
  - The turning-point implication ($K<67.80$), the global slope implication ($K<1.727$), the $E/Q=1$ implication ($K<34.36$) and coverage of $[0.22,0.95]$ under P-pos all hold as B2 states them.
  - **Finding:** the slope and $E/Q$ lemmas in $\omega$ need $\omega(p)$ to be monotone on each gap, and B2-19 does not carry that premise. With one $K$ for all quantities, the turning-point test supplies it only for $K<67.80$. So the full-interval local-form slope exclusion holds for $K<67.80$, not up to 183.7, unless monotonicity is supplied separately. This is recorded as a finding, and no axiom is added.
- **(c) Corrections.** The B2-19 and B2-20 cells **cannot** be edited: the unchanged checker freezes them byte for byte (R14, R17, R19, R23, R32), and its value map pins 183.8. The correction is therefore made in the following places:
  - a dated D1 r20 revision note in `publication/2026-12/CLAIMS_REGISTER.md`;
  - an appended dated addition to the B2-19 review-mapping row;
  - an r20 per-entry notes table;
  - the B2-19 bullet of `publication/2026-12/TECHNICAL_REPORT.md` §3, plus a dated header line. The B2-20 lines and row U7-44 are unchanged.
- **(d) Status.** B2-19 stays `UNREVIEWED`. Its review-mapping coverage still reads `partial: finding`. No Kind, Status, Reviews or Scope cell changes.

**Checks** (summary lines only)
- **Unchanged D1 checker:** RESULT: FAIL (37 problems), the same set before and after the edits. All are pre-existing and none names B2-19 or B2-20: 32 unmapped review-record tasks and 5 R31-family lines on TR U7-37 and lines 795/810. The "checker passes" criterion is therefore **not met**, on this snapshot or before the edits.
- **Negative controls:** 19 of 19 discriminate (exit 1 plus a new FAIL line). Seeded S1 (a permissive literal restored) and S2 (an unrounded number injected) are rejected.
- **make verify:** PASS (30 passed, 0 failed), run on a scratch copy.
- **Input hashes:** all 54 unchanged.

**OPEN_QUESTION**
- Correcting the B2-19 cell itself, and any later promotion, would need a separate, reviewed revision of the checker's mapping inputs, row snapshots and value map.
- Is P-Lip meant to use one common $K$ or a separate constant for each quantity? B2 does not say.

**Scope (N3).** This concerns the arithmetic and logic of the B2 r3 between-sample conditional construction for the nodeless radial M-FLS branch in finite samples, under unestablished premises. It establishes no stability (B2-17) and says nothing about the foundational hypothesis.
