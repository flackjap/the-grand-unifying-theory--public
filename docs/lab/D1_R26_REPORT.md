# D1 r26 report (task t1231-8241d4, 2026-12-31): additive accounting of 21 review-record tasks

**Result: applied. `check_register.py` now passes** (RESULT: PASS). It reported FAIL (21 problems) at the task head.

- **What changed.**
  - `sim/lab/d1_register/review_mapping_r14.json`: `other_records` only. It covers 21 tasks, t1226-724016 to t1230-f68ff6, exactly the tasks the unchanged checker printed, with 45 record files. Each value is read mechanically from the record files: the task title, the verdict per revision, the independence and providers, and the integrated flags. Each ends "r26 applies no promotion."
  - A 12-line loader block in `check_register.py` that mirrors the r13 block exactly: the same status-rule hash guard, the no-artifact/no-entry guard and the redefinition guard.
  - Nothing else changed: no other checker line, mapping, baseline, value map, status rule or R-check.
  - No status changes, because r14 adds no artifact and no entry mapping.
- **Pin sweep, before the edit** (`data/lab/register_corrections_prep-t1231-8241d4/pin_sweep_partB.txt`).
  - No committed script pins the SHA-256 of the checker or of a mapping file.
  - Of 24 scripts run unchanged on scratch roots, none passes at head and fails with r14.
  - Scripts that need arguments were not exercised, apart from the r21 and r25 control suites.
- **Output diff** (`check_register_before_after.diff`). Only the 21 FAIL lines and the RESULT line change.
- **Controls** (`partb_controls.log`): all 5 behave as required.
  - Removing one task brings back exactly its FAIL line.
  - Adding an artifact or an entry mapping trips the guard.
  - Redefining an r12 record trips the guard.
- **Not covered.** Review records of t1231-* tasks are not in the snapshot and are not accounted for here. Records committed after this snapshot will again show as unaccounted.
- **Scope (N3).** Review-provenance bookkeeping only. No claim, status or scientific result changes.
- **Details.** `research/track-d/register-corrections-prep-t1231-8241d4/REPORT.md` §5. Reproduce with `sh sim/lab/register_corrections_prep-t1231-8241d4/run_all.sh`.
