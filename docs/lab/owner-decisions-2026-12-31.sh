#!/bin/bash
# Owner decisions, prepared 2026-12-30. Run in your own terminal:
#   cd ~/projects/the-grand-unifying-theory/repo/lab
#   bash ../docs/lab/owner-decisions-2026-12-31.sh approved     # OD-005..OD-016, approved on 12-14, 12-26 and 12-30
#   bash ../docs/lab/owner-decisions-2026-12-31.sh recommended  # OD-017..OD-022, NOT yet approved: running it approves them
# It only calls `./labctl decide`. Each decision is shown in full and recorded only after you type
#   I DECIDE OD-0xx
# Anything else skips that decision and the script moves to the next one.
d() { echo; ./labctl decide "$1" --choice "$2" --note "$3" || echo "-- $1 not recorded"; }

approved() {
d OD-005 2 "Owner: B. Report results that pass the strict step-1 rule separately from results that pass only the prospective rule. The option text's counts (3 and 9) cover the earlier 12 settings; take current counts from the register when writing. Applies only to B4k INDEX-ZERO-PROVEN wording."
d OD-006 1 "Owner: A. Additive LF manifest beside the untouched original. Precondition checked 2026-12-30: 7 of 14 listed files differ, all 7 only by CRLF against LF. The task must re-verify this and stop if anything else differs."
d OD-007 2 "Owner approved A with fallback B. A's condition fails: the t1210-ec4131 r3 review text still fails the disclosure screen (checked 2026-12-30). So B applies: a fresh cross-provider review of B6D-04 to B6D-12. The withheld text stays withheld. A review is not new evidence, so the cutoff does not bar it."
d OD-008 1 "Owner: A (headline-impact order) and C (temporary capacity, expired). Weekly caps were 64/32 from 2026-12-17 and returned to 24/24 on 2026-12-28. Codex 12 a day was never activated. This record extends no authority."
d OD-009 3 "Owner: C. Cross-provider reads for headline Sections 3, 4 and 7. Other sections carry same-provider labels. Claim-level requirements unchanged."
d OD-010 1 "Owner: A. Keep the D1 criteria. Independent verifications may support new, separately registered claims. No retrospective promotion of an existing entry through another task's review."
d OD-011 1 "Owner: A. Dated, reviewed repair of C33 with a synthetic below-content-checked row in a scratch copy of REFERENCES.md, with before and after runs. Checker rule and earlier outcomes unchanged."
d OD-012 1 "Owner: A, conditional. Label 'non-blind (F1, timing self-attested)'. Independently verify every applied correction against primary evidence. If that cannot be shown, keep the status qualified and report it. Never present the audit as blind."
d OD-013 1 "Owner: A. NOT-REPRODUCED stays the governing stage-2c verdict, with 'solver outputs reproduce; the wall-clock planning label differs' beside it. No reclassification."
d OD-014 3 "Owner: C. Only the bounded B4k OQ5-1 investigation, without taking independent-review capacity from the publication package. Its results are excluded from this release whatever its date. Other threads stay parked."
d OD-015 3 "Owner: C. Accept for this release, labelled 'owner-accepted despite recorded governance failure 6e-R1'. Never call it cured. A fresh preregistered re-execution is a tracked follow-up (backlog R1)."
d OD-016 1 "Owner: A. Keep r30 line_diff.py unchanged and show it passes on its reconstructed, hash-verified snapshots. Add a hashed successor check covering exactly the new edits. Apply the twelve deferred corrections and the r31 header note in a correction-only task with independent review."
}

recommended() {
d OD-020 3 "Owner: C. ONE GENERAL RULE for verified correction-only edits to pinned drafts and register cells. (1) Only text that a committed record found defective may change, and only to wording that an independent review accepts against primary evidence. (2) The original checker and its result stay unchanged; it is also run on the hash-verified pre-edit snapshot and must pass there. (3) A dated successor check lists every edited line or cell with old and new SHA-256, fails on any other change, and has negative controls. (4) No status, verdict, threshold or scope is widened. (5) Cross-provider review for register cells and Sections 3, 4 and 7. Covers OD-017, OD-019, OD-021, OD-022, register cell C1A-08, and the live items of the known-defects annexes that name no decision."
d OD-017 1 "Owner: A for PC-01a, PC-04a, PC-05a and PC-08, under the OD-020 rule. C1A-08 is not one of these four cells and is covered by the OD-020 rule instead."
d OD-018 2 "Owner: B. Add the value-agnostic NC13 successor runner; keep the original runner and its failing log. The original seal criterion counts as failed and is labelled so. Because the decision counts change now, regenerate Section 9 once more with a complete seal instead of publishing the old count."
d OD-019 1 "Owner: A, under the OD-020 rule."
d OD-021 2 "Owner: B, covered by the OD-020 rule."
d OD-022 1 "Owner: A, under the OD-020 rule. The article part is needed only if the old draft is kept as a release text."
}

[ -x ./labctl ] || { echo "run this from the repo's lab directory"; exit 2; }
case "$1" in approved|recommended) "$1";; *) echo "usage: $0 approved|recommended"; exit 2;; esac
