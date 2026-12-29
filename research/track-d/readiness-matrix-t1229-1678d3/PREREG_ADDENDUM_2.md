# PREREG addendum 2 (t1229-1678d3), 2026-12-29 — POST-COLLECTION

**Disclosed as post-collection.** Written after run 1 outputs (matrix.csv, blockers.csv) had been seen.

Observation that prompted it: PREREG §6 takes the L1 blocker only from `blocking_od`. L1 also has an `applicability` column. For four live L1 items (PC-08, DIV-3, DIV-4, S9-OPEN8), `applicability = CHECKER-BLOCKED-NO-OD` and `blocker_evidence` names live checkers. Under the sealed rule their `blocking` column reads `none`; the checker text is carried only in `record_evidence`.

Rule added (sensitivity only; the sealed rule and its outputs stay governing and unchanged):

S-L1C. A variant classification is computed in which every live L1 item with `applicability = CHECKER-BLOCKED-NO-OD` and no open OD in `blocking_od` gets the blocker `checker:L1-applicability(<item>)`. All other rules are as sealed. `sensitivity_l1checker.csv` lists per row: `row_id, class_prereg, class_variant, changed`. The REPORT gives the number of changed rows. The variant is not substituted for the pre-registered classes anywhere.
