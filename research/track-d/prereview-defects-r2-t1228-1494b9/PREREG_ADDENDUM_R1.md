# PREREG addendum R1 — revision 1 (task t1228-1494b9), dated 2026-12-28 (written 13:01Z UTC)

**Status.** Dated, disclosed amendment written *after* the first collection (r0) and in response to the cross-provider review `R0-F1`…`R0-F5`. `PREREG.md` is unchanged and its seal (`2857a9df…ac38`) still verifies. This addendum adds rules. It removes none. The Q3 location rules, the Q5 verdict definitions, the Q7 persistence rule (12-27 P6, unchanged) and the Q8 controls are **not** changed. The SHA-256 of this file is in `PREREG_ADDENDUM_R1.sha256.txt`. It was written before any r1 script edit.

## A1. Additional check in the Q6 blocker probe (R0-F1)
The review found a second committed SHA-256 pin that r0 omitted. It is the pre-state reconstruction of `sim/lab/d3_r6_c1n04fix-t1228-9fb17b/reproduce.sh` (lines 13–14 `PRE_ART`, `PRE_REG`; lines 27–40 rsync pre/post copies, `apply_edits.py … revert`, hash comparisons that `exit 4` on mismatch). It is added to the Q6 check list as `d3r6_prehash_pin_stage`, executed the same way as the b2b1 pin stage:
- Run verbatim: the script's lines from the top through the `PRE_REG=` line, then from `# 3. pre and post scratch copies` through the `echo "mode: …"` line. This runs on the scratch tree, with `LAB_SCRATCH` set to the probe's scratch area, followed by `echo PIN-STAGE-OK`.
- Steps 1–2 (exact derivations; g++ compile and C3 run) and steps 4–5 are excluded. They do not involve the hash pin and are out of the time budget. This is disclosed.
- Mechanism keys for the governing-OD search: `d3_r6_c1n04fix`, `t1228-9fb17b`.
- Outcome classes are unchanged (LIVE-BLOCK / ADDS-FAILURE / NOT-TRIGGERED).

**Disclosed completeness scan (not exhaustive).** Two searches were run under `sim/lab/` only:
- `*.sh` files naming the article or register.
- The hex prefixes of the current and d3r6 pre-state hashes of the article and register: `409aa61a`, `602c821b`, `fd8d9564`, `e17a90bc`.

Only `d3_r6_c1n04fix-t1228-9fb17b/reproduce.sh` hard-codes such a hash. The other shell scripts found write manifests or use pinned historical copies, and they are not added. Pins expressed in other ways (Python constants with different prefixes, `.txt` manifests) were not searched exhaustively. That remains an open limitation.

## A2. Minimal correction for ART:39 (R0-F3)
The article body count at baseline is exactly 5000, the `check_article.py` ceiling. Any edit that adds net words fails that check whatever its content. r0's correction for ART:39 was +11 words. That probe outcome measured the word cap, not the wording fix.
- The r1 minimal correction is the zero-net-word-or-shorter substitution `Whether the explicit statement for this kind of Q-ball` → `Whether the exact all-charge statement for these Q-balls` (9 → 8 words). It still restricts the claim to the exact identity valid for every charge.
- The r0 outcome (5011 words, check_article LIVE-BLOCK, keyword match to OD-011) is kept in REPORT.md as a disclosed r0 result. It is not deleted.
- This is a change of the author's correction text, which Q6 leaves to the author. It is not a rule change. Through Q7 rule (b), it can change which 12-27 items count as *touched*. That effect is reported.

## A3. Anchor fix (R0-F4)
The CR:446 anchor `holds only at the endpoi` was truncated. It is restored to `holds only at the endpoint`. The verdict is unchanged, and the anchor is still machine-checked verbatim.

## A4. Fail-closed R-EXPL (R0-F5)
The Q4 R-EXPL fallback is replaced by a fail-closed rule:
- `run_all.sh` now **requires** `LR_TEX` to be an existing file, and exits nonzero otherwise, before writing any output.
- `rederive.py` exits nonzero if `--lr-tex` is given but missing, or if the check does not confirm.

A failed retrieval is therefore reported as a failed run, not written over the verified `lr_check.txt`. The previously preregistered `UNDECIDED-NOT-REDERIVED` reporting still applies to the verdicts, if retrieval fails. The exact retrieval and extraction commands are listed in `run_all.sh`.

## A5. Report arithmetic (R0-F2)
§6 of REPORT.md is corrected from the r1 `persistence_1227.csv` row counts. The count is computed, not typed.
