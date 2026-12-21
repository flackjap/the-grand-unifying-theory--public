# PREREG — D2 r22 with D1 r16 (technical report §10.4 reproduction gaps)

Written 2026-12-21 by Claude (research-author role) before any edit of `publication/2026-12/TECHNICAL_REPORT.md` or `publication/2026-12/CLAIMS_REGISTER.md`. Its SHA-256 is recorded in `PREREG_R22.sha256` before the first draft edit.

**Non-blindness (disclosed).** The author has read the audit `research/track-b/xaudit-reexec-t1221-9da2ce/AUDIT.md` and its `findings.csv`, `verdicts.csv` and the claim column of `field_map.csv`, and has read the current §10.4/§10.5 text, before writing this file. Dispositions are therefore not blind to the audit's conclusions; they are made checkable by requiring a primary-source locator for each one.

## P1 Question

What may §10.4 truthfully say about G1, G2, G3, G5, G6 and G7 given the merged re-execution records t1219-d21a87, t1219-df340f, t1220-a8a32f lineage (stage 2c), t1220-b1229c/t1220-663391 lineage (B4s) and t1220-930aba, and which register entries may carry a dated r16 reproduction-record note, with what restriction?

## P2 Disposition rule for the 8 audit findings (`data/lab/xaudit_reexec_t1221-9da2ce/findings.csv`)

For each finding the author re-reads the record's own PREREG rule and at least one data file or report line, and records a locator (`path:line` or CSV file + row key).

- **ACCEPTED**: the primary source confirms the finding as stated; the proposed correction is applied as worded (or with wording that is no broader).
- **ACCEPTED-MODIFIED**: the primary source confirms the substance, but the locator shows a narrower or differently worded restriction is accurate; the applied restriction must be at least as restrictive as the audit's on every full-entry credit.
- **REJECTED**: the primary source shows the finding is wrong; requires a locator that contradicts the finding. A REJECTED major finding is the only route by which a full register entry may be credited with reproduction against the audit.
- A finding whose locator cannot be found is not REJECTED; it defaults to ACCEPTED (fail closed).

## P3 Fail-closed wording rules

W1. No §10.4 row or register note says a full register entry is "reproduced" for B4K-06…11, B6C-12, B1-02…10, B1-19, B4S-01…03 or B4S-14 unless P2 gives REJECTED for the corresponding major finding. Allowed: "the binding verdict fields / rule tallies / bracket certificates (as named) agree".
W2. G1/G2: signs, numerical deltas and `dgeev` diagnostics are labelled "observed match outside the binding rule (E3)"; uncommitted scratch exports, eigensolver files and synthetic inputs are named "unavailable for rehashing".
W3. G7 is two rows. Stage 2d: UNDECIDED under both exterior conditions at $R_0=24$ only, quoting 1.9194 ± 0.0303 pp and 1.9234 ± 0.0951 pp exactly as printed in the record. Stage 2c: the governing pre-registered verdict NOT-REPRODUCED first, then the timing diagnosis (`decision` depends on wall-clock time alone) and the sealed-P4 reading, with the literal marker "final wording pending OD-013".
W4. G6: names the B1 TEST 2 generated controls, the four selected grids under the capped origin-centred setup, and "selected rows", on log evidence only; states explicitly that the test (c) failures at $R_0=36$ on G_r52 and G_z60 are excluded from the reproduction statement; never-re-run families summarised with counts computed from `data/lab/repro_g6_t1220-930aba/inventory.csv`.
W5. G5: C/D verdict fields and threshold checks governing, no verdict movement observed; peak and rounding comparisons labelled descriptive / post hoc; H12 failure outside the label disclosed; the A/B label mapping disclosed as post hoc; run B not equated with historical r2.
W6. G3 stays an OPEN_QUESTION with unchanged substance.
W7. No open owner decision (OD-005, OD-007, OD-009, OD-010, OD-012, OD-013) is described as resolved. The audit is never called a review of register entries. No status, Kind, Reviews or label field changes.
W8. Every number quoted in new text must occur byte-for-byte at the same printed precision in its named committed source.

## P4 Checker criterion (`sim/lab/d2_report/r22_s10/check_r22.py`)

Exit 0 iff all hold: (a) every new/changed line in the report and register equals the text recorded in `edits_r22.json`; (b) for every (token, source path) pair declared in `edits_r22.json`, the token occurs verbatim in the source file, and every declared path exists; (c) required phrases present (W2–W6 markers, "NOT-REPRODUCED", "final wording pending OD-013", the G6 exclusion sentence, "selected rows", "G3"); (d) forbidden patterns absent (full-entry reproduction credit for any W1 entry, "OD-013 resolved", stage-2c verdict other than NOT-REPRODUCED in the 2c row, G5 peak called binding); (e) inventory counts quoted in G6 equal counts recomputed from the inventory CSV; (f) outside §10.4, §10.5 and the one new header line, the report is byte-identical to the pre-edit snapshot hash; the register outside the added section is byte-identical; Status/Kind/Reviews/label cells of all claim rows unchanged.

## P5 Negative controls (`run_controls.py`, on scratch copies only)

At least 6, each must make the checker exit nonzero with a named diagnostic: C1 stage-2c verdict changed to REPRODUCED; C2 OD-013 marker removed; C3 G6 exclusion sentence removed; C4 G5 peak cited as binding; C5 full-entry reproduction claim for B4K-06; C6 one quoted number changed (1.9194 → 1.9195); C7 a register Status cell changed; C8 a line outside §10 changed.

## P6 No computation

No solver, re-execution or physics computation is run. Only file reads, text edits, hash/diff/check scripts.
