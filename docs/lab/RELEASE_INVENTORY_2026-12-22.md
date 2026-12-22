# Release-readiness inventory, 2026-12-22 (task t1222-61f333) — summary

Status: UNREVIEWED. Full report: `research/track-d/release-inventory-t1222-61f333/REPORT.md`. Data: `data/lab/release_inventory-t1222-61f333/`. Commands: `sim/lab/release_inventory-t1222-61f333/README.md`.

**N3 scope sentence.** Every statement here holds only for the hashed snapshot of the technical report, the popular article, the Section 1, 2 and 9 drafts, the claims register and the owner-decision files, under the grammars of the sealed `PREREG.md`. It is text and provenance bookkeeping. It bears on no physics, no model's validity and not on the foundational hypothesis. It changes no register cell and resolves no owner decision.

- [NUMERICAL_OBSERVATION] 278 distinct register IDs are cited across the five documents (register: 297 rows). Partition: CROSS-PROVIDER 44, SAME-PROVIDER-ONLY 36, UNREVIEWED 174, CONTESTED-OR-RETRACTED 24 (23 RETRACTED, plus C1A-14 `UNREVIEWED · CONTESTED`), NOT-IN-REGISTER 0. Per document and headline zone: `partition_totals.csv`. The article's headline zones cite 6 IDs, all CROSS-PROVIDER.
- [NUMERICAL_OBSERVATION] 34 cited IDs are named as blocked by an open owner decision: OD-006 (B6D-13 … B6D-20), OD-007 (B6D-04 … B6D-12), OD-010 (B6D-29 … B6D-37, B4K-22 … B4K-26, B4K-36 … B4K-38). OD-005, OD-008 and OD-012 block at family level (labelled AMBIGUOUS). Eight further items are section- or wording-level (`od_blocks.csv`).
- [NUMERICAL_OBSERVATION] Tag audit: 868 report-form Kind/Status tags (TR, S1, S2), 19 Section 9 aggregate tags and 146 article tags checked against the live register; **0 disagreements**, so there are no findings to pass to a correction task (`tag_mismatches.csv`).
- [NUMERICAL_OBSERVATION] Controls 15/15 detected; independent tally AGREE; two runs byte-identical; 145 input hashes unchanged from start to end (`controls.log`, `tally_check.log`, `run_compare.log`, `inputs_sha256.txt`).
- [MODEL_ASSUMPTION, procedural] The per-ID citation counts in `cited_ids.csv` are offered to inform the ordering of the next cross-provider reviews. They do not decide it (OD-008 remains open).
- [OPEN_QUESTION] Reconstructing the exact 12-21 state was not attempted (no Git history in the workspace).
