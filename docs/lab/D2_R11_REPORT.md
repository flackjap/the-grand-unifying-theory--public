# D2 r11 report: §10 rows for the B6d stage-2b fresh re-execution audit

Author: Claude (research-author role), 2026-12-14. Scope (N3): §10 of `publication/2026-12/TECHNICAL_REPORT.md` only,
recording a reproducibility audit of the committed B6d stage-2b pipeline (classical M-FLS two-body σ model) on one host.
Nothing here bears on solver accuracy, any continuum limit or the foundational hypothesis. No register entry or status
changes.

Evidence: `research/track-b/B6d-two-body-solver-control/reexec-stage2b/PREREG.md` (frozen, hash in
`PREREG.sha256.txt`), `research/track-b/B6d-two-body-solver-control/reexec-stage2b/REPORT.md`,
`data/lab/b6d/reexec_stage2b/` (verdicts, comparison logs, `runs.json`, toolchain, information-only manifest table,
comparison self-test).

## 1. Edits (all inside the Section-10 markers of `publication/2026-12/TECHNICAL_REPORT.md`)

| Section | Change |
|---|---|
| §10.2 | New row `S2B` (**[NUMERICAL_OBSERVATION]**): whole stage-2b pipeline re-run under its own preregistration; 8 of 8 items reproduced (I1, I2, I5–I8 REPRODUCED-BYTE-IDENTICAL, I3, I4 REPRODUCED-WITHIN-TOLERANCE, timing fields only); 196.1 s summed. Cites B6D-13 … B6D-18 as `NUMERICAL_OBSERVATION; UNREVIEWED` and U10-11. The row id is not of the form `R<n>`, so it is not checked against the D2 r8 `verdicts.csv` (it has its own receipts). |
| §10.4 | Row G4 relabelled from **[OPEN_QUESTION]** to **[NUMERICAL_OBSERVATION]**: re-run on 2026-12-14 (row S2B), closed for reproducibility on this host only; runtime cell adds the 196.1 s re-run time; adds `[unreg: U10-11]`. |
| §10.5 | New rows U10-10 (**[MODEL_ASSUMPTION]**, scope and reference conventions), U10-11 (**[NUMERICAL_OBSERVATION]**, 8/8 reproduced, V3/V4 REPRODUCED, X3 exceedances regenerated), U10-12 (**[NUMERICAL_OBSERVATION]**, information-only manifest hashes), U10-13 (**[OPEN_QUESTION]**, what the re-run does not establish). |

No other section of the report, no register entry, no article text, no checker, snapshot, threshold or value map was
edited. No 64-hex hash was added to the §10 block (the checker's H1 rule admits only value-map hashes); the PREREG hash
is referenced through `PREREG.sha256.txt`.

**Not edited, flagged for a follow-up task.** §4.5 and §8.1 still describe the stage-2b gate as an archived receipt with
the fresh gate comparison NOT_CHECKED (D2 r10 wording). That wording is now outdated by row S2B (V4 REPRODUCED on this
host), but those sections are outside this task's scope. Whether to update them, and whether the register notes for
B6D-13/B6D-16 should record the re-execution, are open owner decisions (`OD-006` is open).

## 2. Checks

- **[NUMERICAL_OBSERVATION]** `python3 -I sim/lab/d2_report/check_section10.py` before the edit: exit 1,
  `check_section10: 40 units, 3 failures -> FAIL`, failure set
  {`S0 report outside Section 10 and its note differs from the pre-task text`,
  `S0 publication/2026-12/CLAIMS_REGISTER.md changed`, `S0 publication/2026-12/POPULAR_SCIENCE_ARTICLE.md changed`}.
- **[NUMERICAL_OBSERVATION]** After the edit: exit 1, `check_section10: 45 units, 3 failures -> FAIL`, the same three
  S0 failures and no other. These S0 failures predate this task (they compare against the D2 r8 pre-task snapshot,
  which later tasks changed); they are not resolved here and no snapshot was changed. An intermediate run, before the
  U10 rows existed, showed the additional failure `R1 cited row U10-11 does not exist`; it was removed by adding the
  row.
- **[NUMERICAL_OBSERVATION]** `make verify`: `SUMMARY: 30 passed, 0 failed` (exit 0).
- **[NUMERICAL_OBSERVATION]** `make replay-check`: `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`,
  `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed` (exit 0).
- **[NUMERICAL_OBSERVATION]** `make stage0-verify`: not run (this change touches no Stage 0 path; it runs at
  integration).
- **[NUMERICAL_OBSERVATION]** Toolchain: Apple clang version 21.0.0 (clang-2100.3.34.2) as `g++`; Python 3.14.8;
  macOS 26.6.2 arm64 (`data/lab/b6d/reexec_stage2b/toolchain.txt`).
