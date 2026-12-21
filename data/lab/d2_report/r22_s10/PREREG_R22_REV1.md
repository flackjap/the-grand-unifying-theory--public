# PREREG addendum — D2 r22 / D1 r16, revision 1 (after cross-provider review of this task)

Written 2026-12-21 by Claude (research-author role) before any revision-1 edit of `publication/2026-12/TECHNICAL_REPORT.md` or `publication/2026-12/CLAIMS_REGISTER.md`. Its SHA-256 is recorded in `PREREG_R22_REV1.sha256` before the first revision-1 draft edit (author-attested chronology; the workspace has no git history or timestamp receipt). `PREREG_R22.md` and its hash are unchanged; every rule P1–P6 of it still applies. This addendum only adds rules. Non-blind: the author has read the review findings F1–F8.

## Q1 Starting point

The revision-0 draft files are taken as input only if their SHA-256 equal `post_report_sha256` / `post_register_sha256` recorded by revision 0 in `edits_r22.json` (`894c6763…ffe7`, `6f173042…a6d9`). The pre-r22 snapshots of revision 0 were in scratch and are no longer available; the verbatim pre-r22 text of the replaced §10.4 rows is therefore disclosed as unrecoverable in this workspace, not reconstructed. The pre-r22 register is reconstructed by removing the r16 lines, and accepted only if its SHA-256 equals `191a7d1b…a59f`.

## Q2 Added wording rules

W9 (review F2). The G6 inventory sentence states the P7 scope of `inventory.csv` (NOT-RE-RUN = no re-execution record in §10.2 or in t1220-930aba, not "never re-run"), says that `n_numerical` counts NUMERICAL_OBSERVATION plus CONDITIONAL_CONSTRUCTION, names the five P7 NOT-RE-RUN rows that have the records reported in G1, G2, G5, G7-2d, G7-2c, and gives the repository-wide counts of `inventory_all_records.csv` rows with no re-execution record. Every count is recomputed by the checker from the CSVs (family rows joined on `prefix` + `family_source`; kind split from `inventory_entries.csv`).
W10 (review F3). G5 cites t1220-ecdb9d and record §§9–12, gives `packaging_check.sh` with a scratch output path as the reproduction command, says that `g5_final.sh` needs `pack_tables.py unpack` first, and discloses chunked contexts with concurrent C/D chunks (deviation D10) and the reused, not recomputed, C3/C4 controls.
W11 (review F5). G1 cites record §§4.1, 4.3; G2 cites §§4.2, 4.3 and the record's `verdicts.csv`.
W12 (review F8). G6 states that `data/lab/b1/original.txt` remains a fixed historical input; G7-2c names B6D-21 … B6D-28 as uncredited.
W1–W8 are unchanged. No status, Kind, Reviews or label change; no claim row cell change.

## Q3 Added checker criteria (`check_r22.py`, revision 1)

(g) The report with all r22 changed lines removed must hash to the value pinned from the revision-0 output with the revision-0 changed lines removed (covers G3, G4, U10-1…U10-13 and every other unchanged line of §10.4/§10.5); the earlier outside-region pin (f) stays. (h) D3 covers every W1 entry and B6D-21…B6D-28, in report and register. (i) The forbidden-pattern scan covers the whole current §10.4–§10.5 region, the r22 header line, the full D1 r16 revision note and the r16 table. (j) Every number in every r22 changed report line and r16 register line (after removing code spans, identifiers, dates and section signs) must be declared in `edits_r22.json` `numbers` with a source file in which it occurs verbatim. (k) The register main table is compared row by row with the reconstructed pre-r22 register using the ` | ` cell split, over all rows (`register_fields.py`).

## Q4 Added negative controls (on scratch copies)

C10 G4 row mutated (8 → 99 items); C11 U10-11 mutated; C12 full-entry claim for B6C-12; C13 full-entry claim for B4S-01; C14 "OD-013 is resolved" inserted in the D1 r16 note body; C15 G6 never-re-run count changed (13 → 18); C16 P7-scope phrase removed from G6; C17 G5 command reverted to direct `g5_final.sh` only; C18 a main-table register row containing a LaTeX bar (B4K-22) mutated, run through `register_fields.py`. Each must be rejected with its named diagnostic.

## Q5 Failure conditions

Any control not rejected, any count not matching the CSVs, any number without a verbatim source, or any change outside the declared lines fails revision 1. No computation is run.
