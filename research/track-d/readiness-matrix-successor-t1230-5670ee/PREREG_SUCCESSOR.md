# PREREG_SUCCESSOR (t1230-5670ee), 2026-12-30: successor to the 12-29 readiness matrix (t1229-1678d3 r3)

**Sealing order.** This file is written, and its SHA-256 recorded in `PREREG_SUCCESSOR.sha256.txt`, **before any data row of either new verdict file is read**. Before sealing the author read: `AGENTS.md`, the neutrality standard, `.lab/TASK.json` and `.lab/LIMITS.json`; the t1229-1678d3 scripts (`matrix.py`, `run_all.sh`, `verify_hashes.py`, the top of `tally.py`), its Addenda 4 and 5, and its committed `matrix.csv`/`items.csv` (r3 outputs, read for item ids and class totals); `PREREG.md` and `PREREG_ADDENDUM_1.md` of t1229-1943fd and t1229-7a8fb1 (vocabulary and column schemas); the scalar fields (`verdict`, `independence`, `revision`, `integrated_revision`) of both tasks' final review records; and the id/status list of `docs/research/owner-decisions.json`. The author did **not** read either `verdicts.csv` (no header or data row) or either task's `REPORT.md`. Before sealing, the original `run_all.sh` was re-run unchanged in a scratch copy of the snapshot, as recorded in `original_rerun.txt`.

Scope (N3): procedural bookkeeping only. Nothing here clears anything for release, changes a review status, resolves an owner decision, or says anything about physics, any model or the foundational hypothesis.

## S0. What stays unchanged

All class rules (PREREG + Addenda 1–5 of t1229-1678d3, governing class = Addendum-4 class), the Addendum-4 C2 normalization of N1–N6, the persistence rules for every existing source, the `blockers.csv` inclusion rule (confirmed-live or unresolved items of tier ERROR-FOUND / MISSING-PREMISE, or severity S1/S2), and the Addendum-5 attribution rules. The successor only adds two verdict sources. When the flag `--no-n78` is given, the successor `matrix.py` must reproduce the r3 `readiness_class` of all 110 rows. Any difference is a failure.

## S1. Sources

| id | task | verdict file | final review record | inclusion premise (validated; failure → exit 3) |
|---|---|---|---|---|
| N7 | t1229-1943fd | `data/lab/persistence_xverify-t1229-1943fd/verdicts.csv` | `docs/research/review-records/t1229-1943fd/r1-claude-inv790.json` (highest revision) | `verdict = accept`, `independence = cross-provider`, `integrated_revision = true` |
| N8 | t1229-7a8fb1 | `data/lab/s1s2_persistence_xverify-t1229-7a8fb1/verdicts.csv` | `docs/research/review-records/t1229-7a8fb1/r2-claude-inv797.json` (highest revision) | same |

The PREREG and PREREG_ADDENDUM_1 seals of both tasks are re-verified against their `.sha256.txt` files. A mismatch is an operational failure (exit 3), not a manuscript finding. Each source's vocabulary is the one in its own PREREG §3, together with its Addendum 1. For N7 this includes the Group-C meaning of `TEXT-ABSENT`, under which the passage is present at a non-empty locator. For N8 it is the restored t1229-1943fd faithfulness vocabulary. Verdicts are taken as recorded and are not re-adjudicated.

## S2. Faithfulness → tier (identity onto the existing tiers)

`FAITHFUL` → trivial (`FAITHFUL`; kept for `worst_live_verdict`, carries no limitation, as Addendum 4 treats `FAITHFUL`). `NEEDS-REWORDING` → NEEDS-REWORDING. `STALE-OR-SUPERSEDED` → NEEDS-REWORDING (as in Addendum 4 C2). `MISSING-PREMISE` → MISSING-PREMISE. `ERROR-FOUND` → ERROR-FOUND. Any other token → exit 3. The raw token is always reported.

## S3. Tie to current text (persistence of the new item)

The current-text verdict of each N7/N8 row becomes one new item `N7-<target_id>` / `N8-<unit_id>`. Its persistence is decided by the first rule that applies:
1. The locator is `ABSENT` (N7 `current_locator`, N8 `current_line`): **ABSENT**, which is historical and non-live. It never blocks and never clears.
2. N7: `current_locator` is `L<a>` or `L<a>-L<b>`. N8: `current_line` is the integer `a`, with `b = a`. `target_file` must be one of the five manuscripts or the claims register, otherwise exit 3. The item is **PRESENT** at line `a` if `quoted_text` is non-empty, it is an exact substring of lines `a..b` of the current `target_file` joined by `\n`, and SHA-256(`quoted_text`) equals `quoted_text_sha256`.
3. Otherwise: **UNRESOLVED-PERSISTENCE**. The item is not counted as a defect or a clearance, and it makes a row NOT-DETERMINED only through the unchanged rule for unresolved non-trivial items.

The item is attached to rows by the unchanged `attach()` rule: by section for manuscript files, and by register entry for the claims register (that is, to every row citing the entry at line `a`).

## S4. Persistence vocabulary → resolution of an earlier unresolved item

N7 rows whose `target_id` matches `N4-U\d+` map to the prior item of that id. Every N8 row maps to prior item `N6-<unit_id>`. No other N7 row has a prior item. This covers `ART-L71-S2`, whose prior `ART-S2` stays as r3 computed it, and the six `C1A08-*` rows. A prior item is overridden **only if** its r3-rule persistence is in `UNRESOLVED_P` (AMBIGUOUS, UNRESOLVED-PERSISTENCE, NOT-STRING-CHECKABLE) **and** the new item is PRESENT under S3 (tied). The override is then:

| recorded `persistence_verdict` | prior item persistence becomes |
|---|---|
| `DEFECT-PERSISTS` | PRESENT (confirmed live; keeps its recorded tier and recorded ODs) |
| `DEFECT-ADDRESSED` | CORRECTION-APPLIED (historical, non-live) |
| `TEXT-ABSENT` | ABSENT (historical, non-live). Under S3, Groups A/B `TEXT-ABSENT` have no locator and are never tied, so this applies only to tied rows |
| `UNDETERMINABLE` | unchanged (stays unresolved) |

Prior items whose persistence was already determined mechanically are never overridden. A conflict is reported as a note in `items_n78.csv`. Any other persistence token → exit 3. If a mapped prior item does not exist, the run exits 3.

## S5. Blockers named by N7/N8

The N7 `blocker` field and the N8 `gating_pin_or_od` field are scanned with the unchanged `OD-\d+` pattern. An id present in `owner-decisions.json` is validated as in Addendum 4 C2: OPEN ids become the item's ODs, with scope `ITEM-DEPENDENCY`. Ids that are present but not OPEN are recorded as non-open. An id **absent** from the snapshot's `owner-decisions.json` is not a structural error for N7/N8. It is reported as `UNREGISTERED:<id>` in `items_n78.csv` and `blockers.csv`, and it has **no** class effect: it is not an OPEN OD of the register. This is the conservative choice. The item then counts as having "no recorded blocker" unless another blocker applies. Non-OD text, such as checker or pin names, is quoted verbatim in `blockers.csv`. It does not become a class-3 checker, because class 3 stays limited to L2B `LIVE-BLOCK` checkers.

## S6. Outputs and attribution

- `matrix.csv` and the other r3 outputs are produced with N7/N8 enabled. `items_n78.csv` lists every N7/N8 row with its tie, item persistence, tier, prior item, override and ODs.
- `class_changes.csv` holds every row whose governing class differs from the committed r3 `matrix.csv`. The `attributing_items` column lists the N7/N8 effects on that row: new items attached to it, and prior items on it overridden by N7/N8. For each changed row a leave-one-out column gives the class obtained when the row's N7/N8 effects are removed one at a time. A changed row with no N7/N8 effect, or any class difference in the `--no-n78` run, is a failure (exit 1).
- `od_dependency.csv` (COUNTERFACTUAL) has one row per OD-005 … OD-021. It records the register status (`OPEN`, or `NOT-IN-SNAPSHOT-REGISTER`), the rows currently blocked by that OD, and the rows whose governing class becomes READY-WITH-DISCLOSED-LIMITATION or READY-AS-LABELLED when **only** that OD is removed from every OD set (section, id, label and item ODs), all else fixed. Those are the rows whose only remaining blocker is that decision. The counterfactual class distribution of the blocked rows is also given. The file never treats any OD as resolved.

## S7. Controls, tally, runs

- All inherited controls NC1–NC13 (incl. NC3b, NC7a/b, NC6) are run on the successor outputs. A control's expected baseline is the r3 baseline. If an N7/N8 effect changes a control's baseline premise, the control is reported as failed (not adapted silently).
- New controls on scratch copies, each of which must change the output: **NC14** flip the faithfulness verdict of the first N7 row whose item is PRESENT to the other of {FAITHFUL, ERROR-FOUND}. **NC15** remove the first N7 data row. **NC16** flip the first PRESENT N8 row as in NC14. **NC17** remove the first N8 data row. **NC18** mutate one byte of `quoted_text` of the first PRESENT N8 row, which must make that item UNRESOLVED-PERSISTENCE. **NC19** set `independence` to `same-provider` in a copy of the N7 final record, which must give exit 3. Detection is a change in `matrix.csv`, `items_n78.csv` or `blockers.csv`, or the stated exit code.
- Independent tally. The inherited `tally.py` (copied) is run on the outputs. Its persistence recomputation for the N4/N6 items applies the S4 override independently from the raw N7/N8 files. A new `tally_n78.py`, which shares no code with `matrix.py`, recomputes S2–S5 for every N7/N8 row from the raw files: tie, item persistence, tier, prior item, override, OPEN/unregistered ODs and attached rows (from the row spans and cited ids in `matrix.csv`). It compares the result with `items_n78.csv`. It also checks two things. First, every row in `class_changes.csv` has at least one N7/N8 effect. Second, every row without an N7/N8 effect has its r3 class. Any disagreement is a failure.
- Two full runs must be byte-identical. Input hashes at start and end must be identical and cover only the files this task reads.

Any change to S1–S7 after N7/N8 rows are read is made only in a dated addendum disclosed as post-collection, with a rule-comparison file.
