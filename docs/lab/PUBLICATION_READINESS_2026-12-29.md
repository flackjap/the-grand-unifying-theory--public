# Publication readiness at the 2026-12-29 snapshot (task t1229-1678d3, revision 3)

> **This is not release clearance.** The matrix is bookkeeping of draft text and review records. It changes no review status and resolves no owner decision. The owner-decision (OD) blockers and the checker blockers below are **the owner's to resolve** at the 12-31 release-or-postpone decision. Scope (N3): it says nothing about physics, any model or the foundational hypothesis.

Full report: [`research/track-d/readiness-matrix-t1229-1678d3/REPORT.md`](../../research/track-d/readiness-matrix-t1229-1678d3/REPORT.md). Data: `data/lab/readiness_matrix-t1229-1678d3/` (`matrix.csv`, `blockers.csv`, `verdict_sources.csv`, `corrections.csv`, `content_checks.csv`). Reproduce with `sh sim/lab/readiness_matrix-t1229-1678d3/run_all.sh`; it exits 1 if any check fails.

**How the rules were fixed.** The base rules were sealed before any script existed, and Addendum 1 before collection. Addenda 2, 3, 4 and 5 were written **after collection**, Addenda 3, 4 and 5 in response to cross-provider reviews. **Addendum 4 governs the classes.** Addendum 5 (revision 3) changes no class rule. It narrows one read attribution, adds a disclosed content comparison and adds fail-visible validation of the excluded sources. `rule_comparison.csv` keeps the sealed-rule and revision-1 classes for comparison. Eight rows differ from the sealed rules, and four differ from revision 1.

## Totals per manuscript and readiness class (110 rows)

| Class | Technical report (94 rows) | Section 1/2/9 drafts | Popular article (13 rows) |
|---|---|---|---|
| BLOCKED-BY-LIVE-ERROR | 18 | 1 (S9) | 3 |
| BLOCKED-BY-OWNER-DECISION | 37 | 1 (S2) | 3 |
| BLOCKED-BY-FROZEN-CHECKER-NO-OD | 0 | 0 | 2 |
| NOT-DETERMINED | 5 | 1 (S1) | 0 |
| READY-WITH-DISCLOSED-LIMITATION | 30 | 0 | 0 |
| READY-AS-LABELLED | 4 | 0 | 5 |

**What changed in revision 3:** no class changed. The tagged-only article audit t1217-d9fe6b is no longer credited to article §§1, 2 and 10, where it graded no sentence. Those sections keep their full-body read. The two foundation MISSING-PREMISE items now carry a content comparison (see item 4 below). The same-provider exclusion of t1227-31ebee is now checked against its hashed final record, and a run stops if that record changes. The technical report has 94 heading rows, not 92 as earlier revisions labelled it; the class counts were always correct.

**What changed in revision 2:**
- The numerical replay of TR Section 6 no longer counts as a text read, so `## 6.` moves to READY-WITH-DISCLOSED-LIMITATION.
- Six more merged cross-provider audits (12-21 onward) are now in the verdict inventory.
- Unresolvable persistence makes TR §§3.11 and 4.8 and S1 NOT-DETERMINED.

**Integrity.** The independent tally agrees on all 110 rows, all 792 items and every revision-3 check. All 15 negative controls were detected. Two runs gave byte-identical output. The 93 input hashes were unchanged.

## Release blockers in severity order (27 confirmed-live, 2 unresolved)

1. **ERROR-FOUND / S1 (7 items).**
   - Register line 446 (B1-05 cell). Blocked by the checkers `b2b1_pin_stage` and `d3r6_prehash_pin_stage`; no OD.
   - Register line 676 (PC-08). Blocked by **OD-017** and `check_register.py`.
   - Article line 57, in two records. One record names the pin-stage checkers; the other names no blocker.
   - TR lines 92 and 743. Blocked by OD-016 and OD-017.
   - Section 9 draft line 92. Blocked by the checker `check_section9.py`; no OD.
2. **MISSING-PREMISE (10 confirmed-live items).**
   - Register C1N-04 cell (REG:724). No blocker recorded. An additive register note at REG:1532 (correction task t1228-9fb17b, accepted cross-provider) supplies the premise. The cell itself and its UNREVIEWED status are unchanged.
   - Nine TR §11 units (lines 1076–1117, §§11.3–11.6, audit t1224-9232a3). No blocker recorded. These rows are already blocked for other reasons.
3. **S2 (10 items).**
   - Seven TR lines (230, 440, 445, 477, 683, 793, 1117). Blocked by OD-016.
   - Register lines 675 and 676 (DIV-3, DIV-4). Blocked by **OD-017** and `check_register.py`.
   - Register line 1424. No blocker recorded.
4. **Unresolved by the mechanical rule (2 items).** Foundation-audit MISSING-PREMISE units at TR:378 and TR:379. The audit recorded no text or unit hash, so the sealed rule cannot test them, and they stay listed. A separate, disclosed comparison (`content_checks.csv`) finds every omission the audit named now present on those lines: the `max_iter=5000` cap hit in all 140 solves and the `1e-11`/`1e-13` tolerances at TR:378, and X1 single-soliton existence under the radial ansatz with no static two-body solution at TR:379. **The named omissions appear to be addressed. No cross-provider verdict covers the new wording.** What remains for TR:378 is a review-status dependency, **OD-007** (B6D-09 stays UNREVIEWED). TR:379 has no recorded dependency.

The ERROR-FOUND at article line 71 is not counted because the judged sentence is gone. No standalone verdict in the enumerated corpus covers its replacement. The accepted correction record t1228-9fb17b quotes and supports it, but that acceptance upgrades no register status.

**Review-labelling blocker, not a text defect.** OD-012 decides how TR §§3.13–3.23 and §7.4 are labelled. It makes §§3.14–3.16 and §7.4 BLOCKED-BY-OWNER-DECISION.

## Limits

- **Reads.** A read means that an accepting record exists, not that the current text equals the revision that was read. Numerical replays and tagged-only audits are marked as such.
- **Content comparison.** The revision-3 token comparison covers only the two items in point 4. It shows that the text is present, not that it is faithful.
- **Persistence.** "Absent" means the judged text is gone. It does not verify the replacement. "Unresolved" means the record does not allow a check; it is not a finding of a defect.
- **Normalization.** Raw verdict vocabularies were mapped to tiers by the author's post-collection rule.
- **OD mapping.** OD-008, -009, -011 and -014 map to no row. OD-018 … OD-020 do not exist in the decision register.
- **Missing review records.** The 12-28 ledger r2 and t1229-41a940 have no committed review record in this snapshot.
