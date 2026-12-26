# D1 r24 report (task t1226-0cb2e7, 2026-12-26; revision r1)

**Result: partial. The notes were prepared and checked but not applied (DEFERRED-CHECKER-CONFLICT).** Details are in `research/track-d/D1-r24-b6dnotes-t1226-0cb2e7/REPORT.md`.

- **PREREG.** Sealed at 2026-12-26T12:12:30Z (SHA-256 `236816fd…dbdfd`), before any search or register edit, and unchanged since. It reuses the r33-prep classification rule verbatim and adds a borderline rule for proxy statements, fixed before line 710 was classified.
- **Amendment 1 (r1).** `PREREG_AMENDMENT_1.md` was sealed at 2026-12-26T12:41:35Z (SHA-256 `ed823a87…7fe9`). It is disclosed as written after the r0 outcomes and the same-provider review were seen. It does three things:
  - it corrects the line-710 note template (review F1);
  - it states the line-710 solve-set route explicitly (F5);
  - it adds checker rules K4b and K10–K14 and controls N11–N18, B3 and B4 (F2).

  The classification rule, the search patterns and the application rule are unchanged.
- **Search.** 74 register hit lines (patterns F1–F10). Two runs are byte-identical, and so is the r0 output. This shows determinism only, because the labels come from a fixed per-line table.
  - CONTRADICTING-UNQUALIFIED: line **1424** (r11/B6D-28, "a rigorous algebraic-error bound … remain open").
  - BORDERLINE: line **710** (B6D-27). The borderline rule requires a note, because the proxy's solve set contains P1 (from the line text) and S1 (through the cited `REPORT_STAGE2C.md:18` row and `tolerance.csv`).
  - 25 lines are QUALIFIED-ALREADY and 47 NOT-CONTRADICTING.
  - The result is consistent with r33-prep on all 73 shared lines, but by the same author lineage. It is not an independent re-check.
- **Correction (F1).** The r0 line-710 note said that the certificate excludes "a larger algebraic error", meaning larger than the proxy (1.70e-6 pp). That overstated the certificate. The certified bounds are 5.87e-4 pp (P1) and 8.46e-3 pp (S1): far above the proxy, and below their verdict margins. The r1 note says that the certificate excludes only an algebraic error larger than the certified bound, and that it does not bound the error to the size of the proxy. The r0 text was never applied.
- **Prepared block (r1).** `data/lab/d1_r24_b6dnotes-t1226-0cb2e7/r24_block_proposed.md` (`a44ea225…48ab`) has two rows. Each quotes the seven-cell state verbatim from `TECHNICAL_REPORT.md:378`.
  - Task checker (K1–K14): PASS on a scratch-applied copy, and two runs are byte-identical.
  - Controls: all 22 negative controls are rejected with their intended rule, and all 5 benign controls pass. The checker is a pattern checker, so whether a note states nothing beyond S7 remains a reviewer judgement.
- **Conflict (re-run on the r1 block).** These keep their outcome: r32 `check_r32.py`, the r32 30-invocation suite (covering r30, r31 and s1s2fix; 28/28 SAME), and the release inventory (0 → 0 tag findings). The r33-prep `check_r33p.py` changes from PASS to FAIL on rule Q10, which is a full-file register SHA-256 pin. Even a single appended newline triggers it. Under the pre-sealed application rule, both notes are DEFERRED-CHECKER-CONFLICT. The in-tree register is byte-identical to the pre-task file (`ed82b8e3…7d184`).
- **Scope (N3).** Claims-register bookkeeping of finite-grid B6d algebraic-error certificates only. No status change, no computation, and no claim about limits, other model classes or the foundational hypothesis.
- **Open questions.**
  - (owner) May the r33-prep Q10 full-file pin be superseded for later sanctioned register edits? The same pin also affects the OD-016 application.
  - (F4) Should lines 1358 and 984 get notes in a future pass, under its own sealed rule?
- **Repository checks.** Run on a scratch copy of the r1 tree: see `data/lab/d1_r24_b6dnotes-t1226-0cb2e7/repo_checks.txt`.
