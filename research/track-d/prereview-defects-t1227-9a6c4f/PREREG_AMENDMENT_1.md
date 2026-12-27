# PREREG Amendment 1 (task t1227-9a6c4f), 2026-12-27, written after collection began

Disclosed as written **after** the first collector run (11:36Z) had produced a ledger. It changes no severity level, no applicability definition and no persistence rule in PREREG P4–P6. It adds two things that the sealed text left unspecified.

## A1. Precedence when several applicability classes apply

PREREG P5 defines four classes, and each row carries one class, but P5 does not say which class wins when several apply. Rule added: **OD-BLOCKED > CHECKER-BLOCKED-NO-OD > ALREADY-TARGETED > APPLICABLE-CORRECTION-ONLY**. The highest applicable class is recorded. A lower class that also applies is quoted in `source_wording`.

Effect on the ledger:
- `S2-L53` changes from APPLICABLE-CORRECTION-ONLY to ALREADY-TARGETED. D2 r33-prep (`research/track-d/D2-r33p-b6d7cell-t1226-c7633b/REPORT.md:22`) already holds a seven-cell restatement for `SECTION2_DRAFT.md:53`, and OD-016 lists that item under `continues`, not `blocks`.
- The thirteen OD-016 rows keep OD-BLOCKED. Their `source_wording` now notes that D2 r33-prep holds their restatement (secondary class ALREADY-TARGETED).

Before the amendment, the first run gave APPLICABLE-CORRECTION-ONLY 3, CHECKER-BLOCKED-NO-OD 15, OD-BLOCKED 28 (46 items). The final figures are in REPORT §3.

## A2. Disposition of label hits

PREREG P3 requires every label hit to carry a disposition: either an item id or `NOT-ADJUDICATED`. In the first run, 169 of 182 hits were `NOT-ADJUDICATED`. The author has now read every hit and recorded a disposition in `sim/lab/prereview_defects-t1227-9a6c4f/label_adjudication.json`, using this vocabulary:
- `ITEM-SOURCE` (computed): the hit is an item's own locator.
- `SUPPORTS:<items>`: the hit restates an existing item.
- `PROCEDURAL`: preregistration vocabulary, rules or control design, not a defect statement.
- `RESOLVED-IN-RECORD`: the record itself states that it applied or fixed the item.
- `NOT-DRAFT-DEFECT`: a defect in something other than the drafts, a checker or a control.

The collector fails if an adjudication key matches no hit. This guard caught three range-assigned keys, which were removed.

Reading the hits added four items: `R30-PROPAGATION`, `S1-ADJ-STALE`, `R26-CHKR19` and `R31-L14`. Each has a corpus locator, and each was added to `items.json` under the unchanged P3–P6 rules.

These dispositions are the author's single reading of the hits. They are not machine-checked semantics.
