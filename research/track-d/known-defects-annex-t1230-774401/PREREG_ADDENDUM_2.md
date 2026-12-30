# PREREG addendum 2 (revision r1): known-defects annex (task t1230-774401)

**Dated:** 2026-12-30, revision r1. Written after the first r1 run of `primary_checks.py`. This addendum is not blind.

**What happened.** In the first r1 run, N8-S2-L73 came out CORRECTION-DISPUTED. The cause was the provenance rule of Addendum 1 §A3.3, not the evidence. My two A3.4 substrings, `stage2c` and `stage2d`, were to be checked as *absent* from TR:369, but neither occurs verbatim in that item's own record texts. The provenance guard therefore failed. In the same run every other substring and every solver check for that item passed.

**Rule change.** The recorded correction says that TR:369 "still names only `sim/lab/b6d/` and `sim/lab/b6d/stage2b/`". I now check this literally:
- the set of backticked `sim/lab/b6d/...` paths on TR:369 must equal those two paths;
- both paths occur verbatim in the item's correction text.

This catches any added stage path, including `` `sim/lab/b6d/stage2d/` `` (control 13). No threshold or verdict vocabulary changed.
