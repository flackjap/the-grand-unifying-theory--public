# PREREG amendment REV1 — D2 r25 / D1 r18 (task t1222-1f7457), revision 1 after cross-provider review

Author: Claude (research-author role), 2026-12-22. Sealed by `PREREG_REV1.sha256.txt` **before** any revision-1 edit to `publication/2026-12/CLAIMS_REGISTER.md`, `check_r25.py`, `run_negative_controls_r25.py` or the logs. The sealed `PREREG.md` (SHA-256 `0f4b4502…`) is kept unchanged. This amendment only **adds** rules and controls. It removes and weakens none.

## A0. Review findings addressed

- **F1 (major).** K3 matched each number against one global value set, so a correct number in the wrong field passed (B4K-30 `n_neg` 599/600). Verdict checks covered mainly G3, so an incorrect U10-23 verdict passed. K3 only saw paths at the start of a backtick span, so `sh sim/lab/b4k/missing.sh` passed.
- **F2 (minor).** U-RN (the D1 r18 revision note) carried no claim label, and K5 exempted it.

## A1. Units (unchanged list; one unit's text changes)

- Report units U-H, U-G3 and U-23: **no change in revision 1.** The report file stays byte-identical to the revision-0 file that the reviewer regenerated from the exact base.
- Register U-RN: each of its two paragraphs gets exactly one label in bold square brackets, placed right after the paragraph's bold lead. "What r18 records" becomes **[NUMERICAL_OBSERVATION]** (it reports committed record verdicts and execution parameters). "They change no claim cell and no status" becomes **[DERIVATION]**, with its premises named: the unchanged D1 status rule and the K2/K7 checks. Nothing else changes in U-RN.
- U-PE (rows r18/B4K-30 and r18/B4K-31): no change.

## A2. Base handling (K0 extension)

The exact pre-edit report base is not in the revision-1 workspace, and no committed file holds the base G3 row. The register base is reconstructed exactly by removing U-RN and U-PE; K0 checks it against `65b1d02d…`. For the report, K0 accepts a supplied base if either (a) its SHA-256 equals `5ce6df7b…` (exact base), or (b) the SHA-256 of the base with its single `| G3 |` line replaced by `| G3 | <masked> |` equals the constant `MASKED_BASE_REPORT_SHA`. The constant is computed from the revision-0 report, which the reviewer reproduced byte for byte from the exact base, by stripping U-H, deleting U-23 and masking G3. Anyone holding the exact base can check the constant: `check_r25.py --print-masked-hash <exact base>` must print the same value. Under (b), K1 cannot compare the old G3 text; it still confines all other report changes.

## A3. Added checker rules

- **K5 (extended).** U-RN is no longer exempt. Each paragraph of U-RN that starts with a bold lead must contain exactly one allowed label in bold square brackets. Every r18 row keeps its `(LABEL,` form. All units keep the N3 scope phrase.
- **K9 (field-bound values and verdicts).** For each changed unit (U-H, U-G3, U-23, U-RN, r18/B4K-30, r18/B4K-31), the checker builds a list of required **bound templates**. Each template is a text fragment whose field name, record id or setting is fixed by the checker, and whose values are read from the specific committed field: the setting row of `bracket.csv` (archive for the archive values, t1222-5d975e for the re-run values), the specific `runs.json` phase, the `OVERALL` row of the specific record's `verdicts.csv`, `stdout_B.txt` for the `KILL_S` values, both `toolchain.txt` files for the host class, the base register B4K-31 row for the ratio interval, the PREREG SHA-256 of each record from its `runs.json`, and the recomputed coverage counts. Every template must occur in its unit. Then every occurrence of every template is blanked. After that, the residual text must contain:
  - no numeric token, except tokens inside declared non-data contexts (revision tags `D2 r25`/`r24`, task ids, dates, section signs `§`/`§§` with their numbers, row/item/rule ids such as `U10-23`, `B4K-30`, `G3`, `I5–I8`, `C2`, `T1`, `F1–F3`, `P3`, `PR #135`, and repository paths);
  - no verdict token from {IDENTICAL, DIFFERS, NOT-DETERMINED, REPRODUCED-WITHIN-TOLERANCE, CERTIFIED, OUTSIDE, INSIDE, UNDECIDABLE, MATCH, PASS, FAIL, REAL, IMAG}.

  So a number or verdict passes only when it stands in the template for its own record, setting and field.
- **K10 (paths anywhere).** Every repository-path-like token `(research|data|sim|docs|publication|benchmarks)/…` anywhere in a changed unit must exist, including tokens inside command spans (for example `sh sim/lab/b4k/run_step3c.sh`). Every bare backticked file name `name.ext` must exist in one of the declared directories: the two record data directories, `data/lab/b4k/step3c/`, `sim/lab/b4k/`, the two records' `sim/lab/b4k/reexec_step3c*/` directories, and `data/lab/d2_report/r25_s10-t1222-1f7457/`.

## A4. Added negative controls (each must be rejected; c00 clean must pass; c01–c17 kept)

18. r18/B4K-30 `n_neg` 600/599 → 599/600 (reviewer mutation 1; K9).
19. U-23: t1222-5d975e governing verdict REPRODUCED-WITHIN-TOLERANCE → DIFFERS (reviewer mutation 2; K9).
20. U-G3: `run_step3c.sh` → `missing.sh` inside the command span (reviewer mutation 3; K10).
21. U-RN: the **[NUMERICAL_OBSERVATION]** label removed (F2; K5).
22. U-G3: the (0.90, 0.1, 60) location replaced by the (0.30, 0.1, 60) location (a valid value in the wrong setting; K9).
23. U-G3: t1222-5d975e phase B wall time 722.4 → 540.1 (a valid value of the other record; K9).
24. U-H: `KILL_S` 570 → 540 (a valid cap value in the wrong field; K9).
25. U-G3: bare file name `compare.py` → `compar.py` (K10).
26. r18/B4K-31: frozen `dgeev` modulus 1.320616e-07 → 4.646556e-08 (the other setting's value; K9).
27. r18/B4K-31: an extra valid committed number (" (factor 2.456)") inserted outside any template (K9 residual).
28. U-23: the t1221-0eef92 governing verdict NOT-DETERMINED (operational) → IDENTICAL (operational) (K9).
29. U-RN: the **[DERIVATION]** label replaced by **[ESTABLISHED]**, then by **[MADE_UP]** (two sub-mutations, each must fail; K5 rejects the unknown label, and K9 binds the DERIVATION label of U-RN paragraph 2 as a template).

The controls take a base register and a base report (exact or G3-masked) as arguments. All mutated copies go to `$LAB_SCRATCH`.

## A5. Unchanged

The question, the coverage rule P3, the 18-item list, rules K0–K8 as sealed (except the K0 base extension in A2 and the K5 extension in A3), the existing-checker protocol P6, and all failure criteria of `.lab/TASK.json`.
