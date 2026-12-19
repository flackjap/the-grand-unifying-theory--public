# PREREG_R19 revision-2 addendum (continue_from t1218-82f25d; review finding R19-R1-01)

Date: 2026-12-18. Author: Claude (research-author role). Written and sealed before any verification run of this revision.
`PREREG_R19.md` (C01–C18) and `PREREG_R19_REV1.md` (C19–C21) are unchanged and remain binding.

## A. Finding addressed

R19-R1-01 (major, governance): in the earlier attempt, running the unmodified section checkers
(`sim/lab/d2_report/check_section*.py`) created `sim/lab/d2_report/__pycache__/`, and `make verify` /
`make replay-check` built `sim/verify_regressions` and `sim/replay_f1_h1_i1_fixed_tqli`. Both paths lie outside
`scope_paths` and outside the sanctioned scratch area. These were write-scope violations even though the files
were not in the patch.

## B. Plan (fixed before running)

1. Take a SHA-256 manifest of every workspace file outside `data/lab/scratch/` and `.lab/` before any run
   (`manifest_start`).
2. Copy the workspace into `$LAB_SCRATCH/r19r2/iso/` and run every verification there, never in the workspace:
   `check_r19.py`, `run_r19_controls.py`, the nine existing `check_section*.py` and `check_register.py --brief`
   on the current drafts and on the reconstructed pinned drafts, `make verify`, `make replay-check`, and
   `make stage0-verify`. All Python is run with `-B` (and `-I` where the earlier attempt used it) and with
   `PYTHONDONTWRITEBYTECODE=1`. Compiled binaries land in the scratch copy only.
3. Afterwards, check that the copy and the workspace contain no `__pycache__`/`*.pyc` outside scratch, and diff
   the workspace manifest against `manifest_start`.
4. No edit to the technical report, the register, the edit table or any checker in this revision. The only
   durable changes are this addendum and its seal, `write_scope_audit.txt`, a refreshed `check_pass.log`,
   `controls.log`, `existing_checkers_before_after.txt`, `SHA256SUMS.txt`, and `docs/lab/D2_R19_REPORT.md`.

## C. Success and failure conditions for revision 2

Success, all of:
- `check_r19.py`: RESULT PASS, 297 of 297 statuses equal.
- Controls: base PASS, 21 of 21 REJECTED.
- Existing checker summary lines on the current drafts are byte-identical to the "after revision 1" block, and on
  the reconstructed pinned drafts they are identical to the "before" block, of `existing_checkers_before_after.txt`.
- `make verify` 0 failed; `make replay-check` exit 0; `make stage0-verify` VERIFIED OK at both optimization levels.
- The workspace manifest diff lists only files inside `scope_paths`, and no `__pycache__`, `*.pyc` or build product
  exists in the workspace outside `data/lab/scratch/`.

Failure: any of the above does not hold, or any run times out. Item 4 of §B is binding: a draft edit in this
revision would be a failure.

## D. Disclosure

The violation of the earlier attempt cannot be undone retroactively. It is disclosed in `docs/lab/D2_R19_REPORT.md`
§11 for owner disposition. This revision only shows that the same evidence can be reproduced without writing
outside the permitted paths.
