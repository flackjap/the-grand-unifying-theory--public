# PREREG_REV4: D2 r24 / D1 r17, revision 4 (task t1222-c2141f, continue_from t1222-d23a88)

This file and `PREREG_REV4.sha256.txt` were written before any revision-4 edit. The earlier manifests (`PREREG.md` … `PREREG_REV3.*`) stay unchanged.

## Q. Question
Once findings R1–R4 of the t1222-d23a88 review are closed, does the applied r24/r17 correction still match the merged records t1222-755f26, t1221-0eef92 and t1221-ce8775? The correction covers report §6, §§10.4–10.5 and the register's E2S notes. This revision is a correction only: no new computation and no status change.

## P1. Findings and planned dispositions
Each finding gets one disposition: ACCEPTED, MODIFIED, or REJECTED with a primary-source reason.

- **R1** (major; the original manifest omitted four inputs). Planned: ACCEPTED as a finding. The author cannot backdate a past hash. The exact pre-task report base is also missing from this workspace: there is no Git metadata, no patch, and the pre-edit G3 row is not present. So the correction cannot be repeated from the original bases. The historical manifests are kept. This manifest is complete for revision 4. The owner disposition stays an OPEN_QUESTION, and the status stays `partial` for that reason alone.
- **R2** (major; the rest and boosted means can be swapped without detection). Planned: ACCEPTED. New checker rule C8d (v5) checks the report's E2S-07 derivation line. The ordered pair (rest, boosted) must equal `data/lab/d2_report/section6/e2_3_quadrature.csv` rows mass_rest and mass_boost, column panels24, displayed to 7 decimals. The continuum must equal that file's continuum column, displayed to 4 decimals. The 7-decimal values must also agree with the audit's 2048-panel, middle=-2 Simpson row (`data/lab/e2_xverify_t1222-755f26/quadrature.csv`). The register r17/E2S-07 pair, at 8 decimals, is bound to the Simpson row's (rest, boost) columns. Two new controls: the reviewer's reversal on the report line (expected to fail C8), and a reversal of the register pair (expected to fail C3 and C8).
- **R3** (minor; the 12/30 split is wrong). Planned: ACCEPTED. The checker's C8 label-rule line will report the split per file and whether the ID sets are equal. The structured result will state 21 frozen plus 21 audit labels over the same 21 IDs.
- **R4** (minor; the permutation statement at `docs/lab/D2_R24_REPORT.md:178` is too broad). Planned: ACCEPTED. Narrow the statement in place and quote the withdrawn wording. The narrowed statement covers only permutations that preserve every anchored C3 substring and the C6 per-line multiset.

## P2. Success
- `check_r24 v5` reports no failure except the disclosed C0 line for the approximate report base.
- C1 still shows 305 register entries, with every cell IDENTICAL.
- All 20 controls (18 old, 2 new) behave as required.
- The report and register have no prose change. P1 plans none.
- `make verify`, `make replay-check` and `make stage0-verify` exit 0. They are recorded by summary line only.

## P3. Failure
- Any change to a register Kind, Status, Reviews or Claim cell.
- Any prose change in the report or register.
- Any rule or threshold weakened.
- Any control dropped.
- Any mandatory-check failure hidden.
