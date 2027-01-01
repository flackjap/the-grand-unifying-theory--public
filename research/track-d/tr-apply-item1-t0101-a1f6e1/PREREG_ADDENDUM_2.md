# PREREG ADDENDUM 2: revision 1 of task t0101-a1f6e1 (response to the cross-provider review)

Sealed before any revision-1 run, edit or composition. The addendum changes no acceptance criterion, threshold, unit set or checker. It fixes how this revision responds to review findings F1–F4 (`.lab/REVIEW.json`, verdict `revise`).

## 1. Part B decision (F1): fallback, fixed now

The review found that the revision-0 `compose_trace.py` does not trace the composed 1107/1117 clauses to primary records. It checks text identity against an inherited trace table (the t1231-ac7673 `clause_trace.csv`). It still passed all 52 checks with the primary certificate files removed and the inherited table truncated to one row. The task says Part B is all or nothing: it may be applied only if every clause traces by script to a primary record. That condition is **not met**. This revision has a hard 60-minute limit, and it will not build and validate an independent re-derivation from the stage-5a/5b bounds, recheck and coverage records, the seven-cell premises, the exclusions, the aggregate coverage and the header claims.

Therefore, per the task's Part B fallback:
- Lines 20, 1107 and 1117 are restored to their Part A (that is, pre-edit) text. The report is written as the Part A file, which must hash to `4f8262c8e64d8fe1d587d94e35dd9cd3b569ec10230a8a9946d94588e801db2c`.
- The composed wording produced by `compose_trace.py` (hash `4c8043fd…21f3`, as recorded in revision 0) is kept as a **prepared, not applied** proposal. Its `clause_trace.csv` is labelled a text-identity and inherited-trace check, not a primary-record trace.
- The successor check reverts to the 20 approved lines. Part B's prepared file must be **rejected** by it (a new negative control).

## 2. Runner (F2)

`run_all.sh` is restructured so that the report is written only after all of the following pass on scratch copies. Any failure exits non-zero and leaves the report untouched:
1. the interpreter check: `python3` must be at least 3.10. The original checkers C04/C05 use `X | Y` annotations, and at 3.9 they fail on PRE for a reason unrelated to the report. The chosen interpreter is put first on `PATH` for every checker run;
2. the pre pin and the Part A pin;
3. the successor check, which must pass twice byte-identically;
4. the controls, all as expected;
5. `regtags.py` PASS on PRE and POST;
6. `check_register.py`: the PRE FAIL lines equal the recorded head baseline (5 unmapped review-record problems), and the POST FAIL lines equal the PRE FAIL lines;
7. the original checkers: C01–C14 must have PRE exit 0 and POST exit non-zero. G1–G4 and R1 must have PRE exit 1 with the head signature recorded in revision 0 and reproduced by the reviewer. Those signatures are: G1 `targets checked: 12; RESULT: FAIL (3)`, G2 `RESULT: FAIL (3)`, G3 `RESULT: FAIL (1 error(s))`, G4 a `coverage.py` AssertionError against the pre-edit hash, and R1 `RESULT: FAIL (5 problems)`. Any other PRE outcome, any TIMEOUT, or a POST outcome different from the expectation is fatal.

After the write, the on-disk report is re-hashed and the successor check is re-run on it. No `|| true` remains on any mandatory check.

## 3. Localization (F3)

For C05, C08 and C09, the child logs are captured from each clone before it is deleted. C05 uses the `check1.log` of its runner, C08 the diff of its `select.py` run against the committed `sample.csv`, and C09 the `tally_run1.log` error lines. They are recorded in a new column of `checker_prepost.csv`.

## 4. Wording (F4)

Only three of the four already-failing checkers (G1, G2 and G3) gain an additional failure. G4 fails at the same assertion on both snapshots, and only the hash it observes changes. REPORT and the result summary must say so.
