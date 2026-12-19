# Independent Recomputation & Cross-Check Scripts — Section 8 Cross-Provider Audit (`t1219-5baaf4`)

## Scripts

1. **`recompute.py`** — Independently re-executes the frozen and post-hoc rules of `data/lab/d2_report/section8/{PREREG,POSTHOC}.md` for all 29 primary items (`I01`–`I29`, `TECHNICAL_REPORT.md` §8.3) and all 20 post-hoc side-reading rows (`PH-A`, `PH-B`, `PH-C`, `PH-A+D`, `PH-D`, `TECHNICAL_REPORT.md` §8.3a) directly from the committed primary sources.
   - Does **not** import, call, or copy `sim/lab/d2_report/section8_margins.py`, and does not take recomputed values, margins, budgets, or labels from `data/lab/d2_report/section8/table.csv` or `posthoc.csv` (read solely for post-recomputation comparison).
   - **Scope of independence (disclosed per R3):** Independence is at the **executor level**, not the extraction-spec level: `recompute.py` parses the JSON item blocks in `PREREG.md` and `POSTHOC.md` (including literal `0` cutoffs for `I06`, `I07`, `I10`) so that any deviation from `section8_margins.py` is attributable to code/locator execution.
   - **Revision 1 hardening (answers R1 and R4):** Writes pure LF (`lineterminator='\n'`) CSV output so integrated files verify bit-for-bit under `shasum -a 256 -c`; verifies every `CLAIMS_REGISTER.md:<line>` locator in `posthoc.csv` `dropped_figures` against its actual `PREREG.md` regex (rather than checking for the filename substring); and replaces the r0 `+110` tie-break with explicit claim-ID resolution (`CROSS_ROW_CLAIM_IDS` and `spec["d"]` prefixes), failing loudly with `ValueError` on any ambiguous match.

2. **`csv_crosscheck.py`** (added in revision 1 per R3; extended in revision 2 per R1-F1) — Extraction-spec-independent full-precision primary CSV/summary cross-check. Reads **neither** `PREREG.md`/`POSTHOC.md` JSON blocks **nor** `section8_margins.py`; reads raw committed primary files (`b2_summary.txt`, `b4k/step3b/dual_tolerance.csv`, `b6c/verdict.csv`, `b6d/stage2*/{verdict,rescore,ladder,extrapolation}.csv`) directly to verify full-precision margins, budgets, labels (`0/8` label changes vs register-rounded tokens), the complete B6c/B6d same-quantity `G`/`L` ladder sweep (`I15`–`I26`), and auxiliary figures cited in `VERIFICATION.md`.

## Replay Commands

Run from the repository root with isolated Python (`-I`):

```bash
python3 -I sim/lab/d2_s8_xverify_t1219-5baaf4/recompute.py
python3 -I sim/lab/d2_s8_xverify_t1219-5baaf4/csv_crosscheck.py
shasum -a 256 -c data/lab/d2_s8_xverify_t1219-5baaf4/results.sha256.txt
```

## Output

`recompute.py` writes `data/lab/d2_s8_xverify_t1219-5baaf4/recompute.csv` (LF line endings, 49 rows: 29 §8.3 + 20 §8.3a), recording:
- resolved primary source locators (`primary_locator`),
- independently recomputed `v`, `c`, `m`, `B`, `label`, `B_all`, `supp_label`,
- printed values/labels from `TECHNICAL_REPORT.md`,
- overall `status` (`MATCH` / `MISMATCH`), `numeric_and_label_status`, `mismatch_attribution` (`value`, `cutoff`, `budget_figure`, `rounding`, `locator`, `rule_application`), and diagnostic notes.

## Execution Order and Seal History Disclosure

1. **Revision 0 (pre-comparison seal):** `recompute.py` was written and executed, and its CRLF output `recompute.csv` was SHA-256-sealed (`8d210a1918cfc5342ed23624d723443b7adc9f752f315bede7b2666ae7f62f38`, self-attested UTC `2026-12-19T09:54:54Z`) **before** `sim/lab/d2_report/section8_margins.py` was read or executed.
2. **Post-seal comparison:** Only afterwards (UTC `2026-12-19T09:55:01Z`) was `python3 -I sim/lab/d2_report/section8_margins.py --check` executed; it exited with code `1` (`OPERATIONAL FAILURE: no match publication/2026-12/CLAIMS_REGISTER.md:292`) due to the +110-line shift in `CLAIMS_REGISTER.md` between D1 r6 and D1 r14.
3. **Revision 1 (R1/R4 update):** `recompute.py` was updated to emit LF line endings and perform pattern-verified post-hoc locator checks without a hard-coded `+110` tie-break. The resulting LF `recompute.csv` reproduces bit-for-bit on replay (`d471592ff6d89440bc655877af4dfd1fa655ac25f309a9046d4db30b10800b7a`); the historical r0 CRLF digest and seal timestamp are preserved in `data/lab/d2_s8_xverify_t1219-5baaf4/results.sha256.txt`.

## N3 Scope

These scripts and their outputs concern only the verification of `publication/2026-12/TECHNICAL_REPORT.md` Section 8 and the classical M-FLS model implementations on their stated grids, boxes, exterior boundary conditions, and tolerances. No physics solver is run, and nothing here bears on the foundational Dynamic-Space Hypothesis or other model classes.
