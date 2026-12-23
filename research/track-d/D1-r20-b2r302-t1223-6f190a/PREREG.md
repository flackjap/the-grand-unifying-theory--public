# PREREG — D1 r20 + D2 r27 (task t1223-6f190a): correction-only closure of finding B2-R3-02 on B2-19

Author: Claude (research-author role), 2026-12-23. Sealed by SHA-256 in `PREREG.sha256.txt` before the first edit to `publication/2026-12/CLAIMS_REGISTER.md` or `publication/2026-12/TECHNICAL_REPORT.md`.

## 0. Disclosure of what was known at sealing time

Before sealing, the author had already:
1. hashed the inputs (`data/lab/b2_refine.csv`, `data/lab/b2_mfls_branch.csv`, `data/lab/b2_prec.csv`, `data/lab/b2_summary.txt`, the review record `docs/research/review-records/t1129-d71986/r3-codex-inv52.json`, `sim/lab/b2_analyze.py`, `research/track-b/B2_MFLS_BRANCH_CRITERIA.md`, `sim/lab/d1_register/*`), at 2026-12-23 12:52 CET;
2. written `sim/lab/d1_r20_b2r302-t1223-6f190a/recompute_thresholds.py` and run it once in scratch. All controls passed. The unrounded values were therefore known when this file was written. The decision rules below are the ones stated in the task, and they do not depend on those values;
3. run the unchanged checker `sim/lab/d1_register/check_register.py` on the unedited snapshot. It exits 1 with 37 `FAIL` lines, none naming a B2 entry: 32 "review records of task … are not accounted for in the mapping file", plus R31/R31a/R31d on technical-report lines 795 and 810 and row U7-37;
4. run the unchanged checker once with an in-memory edit of the B2-19 Claim cell (`--r10-reg-replace`, nothing written to disk). Besides the expected value-map failures, the edit fails rules R14, R17, R19, R23 and R32. Those rules require the Claim, Kind, Scope and Source cells of B2-19 (and of every r4–r10 row) to be byte-identical to the frozen snapshots `r4/r5/r6/r7_rows_sha256.json` and `r10_status_baseline.json`. The checker and these snapshots may not be changed (task failure criterion).

## 1. Display-correction rule (fixed before any publication edit)

For each threshold token $t$ with $d$ displayed decimals, let $U$ be the unrounded value recomputed by the standalone script (§2):
- **R-1 (B2-19 tokens 1.727, 183.8, 67.80, 34.36).** The register uses each one as a literal upper bound "$K<t$". If $t>U$, the token is a defect and its corrected display is $\lfloor U\cdot10^{d}\rfloor/10^{d}$, rounded toward zero at the same number of decimals. This is **CORRECTED**. If $t\le U$, it is **NOT-A-DEFECT**: $K<t\le U$ implies $K<U$.
- **R-2 (B2-20 tokens 0.210, 1.42).** These are reported values of $K_{\max}$ in a failure statement ("fails ($K_{\max}=0.210$, below the required 1)"; "the turning-point threshold falls to 1.42"). They are not used as permissive upper bounds on $K$. A token is NOT-A-DEFECT if nearest rounding of $U$ reproduces it and the stated comparison ($0.210<1$) holds for $U$. Otherwise it is CORRECTED with the R-1 rule.
- **R-3 (premise completeness).** If the derivation (§3) shows that a frequency-domain conclusion of B2-19 needs a premise or a threshold that the B2-19 wording does not carry, this is recorded as a finding. The correction states the missing condition in terms already present in B2 (P-reg, P-err, P-pos, P-Lip, the turning-point test). No new axiom is introduced.

## 2. Control definitions for the recomputation

The recomputation is `python3 -I sim/lab/d1_r20_b2r302-t1223-6f190a/recompute_thresholds.py OUTDIR`. It is written from the B2 §5.8 definitions and does not import or copy `sim/lab/b2_analyze.py`. It counts as a control only if all of the following hold:
- **C1.** Formatted as `b2_summary.txt` formats them, its outputs match lines 155, 174, 175 and 176 string for string. **C1b**, additional: they also match all 32 r3 $K_{\max}$ rows, lines 142–157 and 161–176.
- **C2.** The refine local form at $\varepsilon_\omega=10^{-6}$, $\eta=10^{-2}$ gives `183.799361468816` at 12 decimals.
- **C3, a negative control.** Scaling one input slope by $1.001$ changes at least one of lines 174–176.
- **C4.** Two runs into different directories give byte-identical `thresholds.csv` and `controls.log` (`cmp`).

If C1, C2 or C4 fails, no correction based on the recomputation is applied.

## 3. Derivation to be written

For the global slope form, the local slope form, the turning-point test and the $E/Q=1$ test: does $K<K_{\max}$ imply exclusion on every analysed gap? Does the gap chain cover $[0.22,0.95]$ under P-pos? The derivation uses only the B2 §5.8 premises, as stated at `research/track-b/B2_MFLS_BRANCH_CRITERIA.md:324–339`.

## 4. Editable lines (exhaustive list)

Because of §0 item 4, the B2-19 and B2-20 Claim and Scope cells are **not edited**. Editing them would break five rules of the unchanged checker, and those rules may not be changed. The correction is applied, following the precedent of the D1 r11–r19 notes, only at these places:
- `publication/2026-12/CLAIMS_REGISTER.md`:
  - (a) a new section "D1 r20 revision note", inserted directly after the line `<!-- D1-R2-STATUS-RULE-END -->` and its following blank line, so before the D1 r19 note;
  - (b) the last cell (the note) of the B2-19 row in "Per-entry notes, r2: review mapping" (currently line 870). Text is appended only. The record path, revision, commit, disposition quote, the coverage word `partial: finding` and the carried caveat stay verbatim;
  - (c) a new table "Per-entry notes, r20: B2-R3-02 display correction", appended at the end of the file.
- `publication/2026-12/TECHNICAL_REPORT.md`:
  - (d) line 119 (the B2-19 bullet in §3). Its tag `[reg: B2-19; CONDITIONAL_CONSTRUCTION; UNREVIEWED]` is unchanged;
  - (e) one new dated header blockquote line, inserted after the last header blockquote line (currently line 19).
  - Line 120 (B2-20) and row U7-44 (line 819) are edited only if §1 R-2 classifies a B2-20 token as CORRECTED.

No Kind, Status, Reviews or Scope cell changes, and no other line of either file changes.

## 5. Acceptance of the edits

- The unchanged checker gives no failure that names B2-19 or B2-20. Its set of `FAIL` lines equals the pre-edit set in §0 item 3, compared as sets of lines.
- **Seeded control S1** must be rejected: restoring a permissive literal ("K < 183.8") in the claim cell, in memory.
- **Seeded control S2** must be rejected: injecting an unmapped unrounded number (e.g. 183.7993) into the B2-19 Claim cell, in memory.
- The README negative controls are re-run with logs in `data/lab/d1_r20_b2r302-t1223-6f190a/`, and each must exit 1.
- The input hashes are unchanged from start to end.
