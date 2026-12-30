# Publication readiness, 2026-12-30 (successor to 12-29; task t1230-5670ee, revision 2)

**This is not release clearance.** It changes no review status and resolves no owner decision. It is bookkeeping only and says nothing about physics, any model or the hypothesis (N3). Details are in `research/track-d/readiness-matrix-successor-t1230-5670ee/REPORT.md` and the data in `data/lab/readiness_matrix_successor-t1230-5670ee/`. Individual item evidence is in `items_n78.csv` and `blockers.csv`. The matrix columns are aggregates.

- **Method.** The N7 (t1229-1943fd) and N8 (t1229-7a8fb1) verdicts were added under the unchanged r3 class rules. The successor rules were sealed before any verdict row was read. There are two dated post-collection addenda:
  - Addendum 1 changes how controls and the tally are run.
  - Addendum 2 exports the complete source fields and a reading of each OD reference, and adds tally checks and controls.

  Rule-comparison files show that neither changes any class or the counterfactual map.
- **Regression.** With N7/N8 disabled, all 110 rows reproduce r3. The original 12-29 runner, re-run unchanged on a scratch copy, still passes.
- **Six rows change class.**
  - TR §3.11 and §4.8: NOT-DETERMINED → READY-WITH-DISCLOSED-LIMITATION.
  - TR §4.14, §4.20 and §7.5: NOT-DETERMINED → BLOCKED-BY-OWNER-DECISION. The cause is OD-017, via the C1A08-REG register cell, whose source names OD-017 directly.
  - The Section 2 draft: BLOCKED-BY-OWNER-DECISION → BLOCKED-BY-LIVE-ERROR. The cause is that S2-L70, S2-L71 and S2-L73 are live ERROR-FOUND items.
- **What "OD-006" means on those three items.** The mechanical rule sealed before collection picks OD-006 out of the source's "OD-006/007/010/017". The source itself says that no open owner decision covers these lines directly: those ODs are ID-level decisions on register entries that Section 2 cites. So the three errors are **not** directly gated by OD-006. Revisions 0 and 1 said they were, and that was wrong. The class change does not depend on any OD.
- **Totals.**
  - TR-family: 20 live-error, 40 owner-decision, 1 not-determined, 32 ready-with-limitation and 4 ready-as-labelled rows.
  - Article: 3 live-error, 3 owner-decision, 2 frozen-checker and 5 ready-as-labelled rows.
- **Release-blocking list.** It contains 30 confirmed-live items and no unresolved ones.
  - 18 have a recorded owner decision or checker. This includes the three Section 2 errors, whose OD-006 is qualified as indirect.
  - 12 have none recorded: V3S-ART:57, C1N-04-CELL, nine N5 units and R24-L1424. No missing decision or checker is inferred for them.
  - C1A08-REG, S1-L46 and S2-L69 are live NEEDS-REWORDING items. The unchanged list rule leaves them off the list, and the report says why.
- **Single-decision counterfactual (not a resolution).** Removing only one OD would move this many rows to a ready class: OD-006 1, OD-007 1, OD-010 1, OD-012 4, OD-013 2, OD-016 5, all others 0. OD-018 … OD-021 are not in the snapshot decision register.
- **Verification.**
  - The independent tally agrees on every row, item and N7/N8 column, including the source column, with 0 disagreements in both runs.
  - 26 of 26 negative controls are detected.
  - Two full runs are byte-identical, and the input hashes are unchanged.
  - `make verify`: 30 passed, 0 failed.
  - `make replay-check`: 82 passed, 0 failed, and the corruption self-test behaves as required.
