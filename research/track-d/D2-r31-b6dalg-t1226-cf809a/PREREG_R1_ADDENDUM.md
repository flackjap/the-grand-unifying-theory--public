# PREREG addendum, revision 1 (task t1226-cf809a; D2 r31 + D1 r22)

Sealed by SHA-256 in `PREREG_R1_ADDENDUM.sha256.txt` before any revision-1 change to the drafts. The original `PREREG.md` (seal `89b0035e…988d`) is unchanged. This addendum only narrows what is applied; it relaxes no rule.

## Why a revision

The cross-provider review (`.lab/REVIEW.json`, verdict *revise*) found the following.

- **F1.** The first patch made a previously passing checker fail: `sim/lab/d2_report/foundfix-t1224-90a972/line_diff.py`. That triggers a failure criterion of the task. The task's own rule applies: "Any line whose correction would break a frozen existing requirement is left unedited and recorded as DEFERRED-CHECKER-CONFLICT."
- **F2.** Line 378 lies in that checker's `ALLOWED` set, so editing it alone gives no conflict.
- **F3.** The comparison of existing checkers must keep unavailable checks (`check_r24.py`, `check_r25.py`) separate from executed validations, and must keep raw diagnostic differences next to the normalised ones.

## Pre-declared revision-1 dispositions

| Target | Revision-1 disposition | Reason |
|---|---|---|
| `TECHNICAL_REPORT.md:378` | APPLIED-MODIFIED (the round-0 text, unchanged) | Line 378 is in the r30 `ALLOWED` set. Isolation run: NO-CONFLICT |
| `TECHNICAL_REPORT.md` lines 440, 445, 477, 682, 683, 793, 814, 843, 1107, 1115, 1117, 1118 | DEFERRED-CHECKER-CONFLICT | The r30 `line_diff.py` lets only its 16 r30 lines differ from the recorded pre-r30 digest. Any change to these lines makes `rebuild_pretask` fail ("rebuilt pre-task text does not match the recorded SHA-256") |
| Report header r31 note (line 20) | DEFERRED-CHECKER-CONFLICT | Line 20 is not in `ALLOWED`. Nothing may be appended after the r30 editorial line. So no header location exists that leaves the checker passing |
| 11 register targets (r22 notes) | APPLIED-MODIFIED (round-0 text). The D1 r22 revision note is changed only to state the deferral | The appended block conflicts with no checker |

The task checker `check_r31.py` is changed in two ways, and both are stricter:

1. In the after-text, each deferred line and line 20 must be byte-identical to the pre-edit text. The content rules C5/C6 then apply only to line 378.
2. Rule C8 (header note present) is replaced by C8' (header line 20 unchanged).

The 24-target pre-text reproduction is unchanged. Negative controls that mutated deferred lines are re-targeted to line 378 or to the r22 rows. A deferred-line edit is added as an extra control.

## Pass conditions for revision 1

- The r30 `line_diff.py` passes on the after-text. Each other executed checker keeps its exit code and an identical normalised problem list. Raw differences are listed one by one.
- `check_r31.py` passes. `--pretask` reproduces 24/24 targets. All controls are REJECTED.
- The tag audit finds 0 mismatches. The three mandatory repository commands exit 0 on a scratch copy of the final tree.
