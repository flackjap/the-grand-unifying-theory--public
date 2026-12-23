# PREREG amendment REV2 — D2 r25 / D1 r18 (task t1222-1f7457), revision 2 after the second cross-provider review

Author: Claude (research-author role), 2026-12-23. Sealed by `PREREG_REV2.sha256.txt` **before** any revision-2 edit to `publication/2026-12/TECHNICAL_REPORT.md`, `publication/2026-12/CLAIMS_REGISTER.md`, the checker files or the logs. `PREREG.md` (`0f4b4502…`) and `PREREG_REV1.md` (`31f61980…`) stay unchanged. This amendment adds rules and controls and rewords three phrases; it removes and weakens no rule. The only changed required strings are the K4 review-record phrase (F3) and the K9 templates whose sentences are reworded (F2, F3); each new string is at least as specific as the old one.

## B0. Review findings addressed

- **F1 (major).** K9 blanked record ids, item/field ids (I, C, T) and repository paths as declared non-data contexts. So the U-RN opening record id, a record-specific citation and the timing-field list could be swapped for another valid value without detection.
- **F2 (minor).** G3 says "with one execution-parameter change" while the record t1222-5d975e lists three changed execution parameters (its REPORT §1): `KILL_S` = 1500 s by runtime rebinding of the module constant, an outer cap of 1620 s on the background command, and 300 s caps on `prep` and `finish`.
- **F3 (minor).** "absent from / not in this snapshot" is present tense and depends on snapshot provenance.

## B1. Units (same list; text changes)

The units are the same as in PREREG P2 / REV1 A1: U-H, U-G3, U-23 (report) and U-RN, r18/B4K-30, r18/B4K-31 (register). The register per-entry header line `### Per-entry notes, r18: …` (part of U-PE) is now also checked by K9/K10 as unit `r18/header`. It is not changed. No other unit is touched, and the G6 row is still not touched.

- **F2 wording.** In U-G3 the sentence "It ran the committed evaluation code with one execution-parameter change, the certifier hard kill `KILL_S` raised from 570 to 1500 s (outer cap 1620 s), and for …" becomes: "Its only override to the committed evaluation code was the certifier hard kill, with `KILL_S` raised from 570 to 1500 s by runtime rebinding of the module constant; separately, its driver limits were an outer cap of 1620 s on the phase-B background command and 300 s caps on prep and finish. For … it gave …". In U-H, U-23 and U-RN, "`KILL_S` raised from 570 to 1500 s" is followed by "as its only override to the evaluation code". In r18/B4K-30, "(outer cap 1620 s)" becomes "as the only override to the evaluation code (driver outer cap 1620 s on phase B)".
- **F3 wording.** In U-H and U-RN, "its review record is absent from this snapshot" becomes "its review record was not in this task's authoring snapshot of 2026-12-22 and is not cited". In U-G3, "that review record is not in this snapshot" becomes "that review record was not in this task's authoring snapshot of 2026-12-22 and is not cited here". The same anchoring is applied to `docs/lab/D2_R25_REPORT.md` §2.

## B2. Report editing

The exact report base is still not in the workspace. `edits_r25.py` gains a mode `--masked` that applies U-H, U-G3 and U-23 to a G3-masked base whose masked hash equals `MASKED_BASE_REPORT_SHA` (REV1 A2). Its output differs from what exact-base mode would give only in nothing: the G3 line is replaced whole in both modes. Exact-base mode is kept.

## B3. Added and tightened checker rules

- **K9a (record ids bound).** After all bound templates are blanked, the residual text of each unit may not contain the string `t1221-0eef92` or `t1222-5d975e` anywhere, including inside repository paths. Every record id and every record-specific path must therefore sit inside a template that fixes its context: the opening of U-RN, the evidence cells of G3, U10-23, r18/B4K-30 and r18/B4K-31, the review-record pointer of G3, and the r18 header line. The record-specific paths in templates are built from the record id. Each template whose citation names rows of a record's `verdicts.csv` requires those rows to exist in that file.
- **K9b (item and field ids bound).** The declared non-data context for ids is narrowed to F (finding), P (PREREG section), K (rule) and G (report row) ids. Item ids I…, span ids C… and timing-field ids T… must sit inside templates. The timing-field list of G3 is read from the sentence "differences confined to the sealed timing fields …" of the t1222-5d975e `REPORT.md`. The span-item citation of U10-23 is bound to the C2 and C3 parts of the recomputed coverage.
- **K9c (driver limits bound).** The F2 sentence is a template. `KILL_S` values come from `stdout_B.txt` and must equal `kill_s_override` in `runs.json`. The outer cap is the phase-B `cap_seconds`. The prep/finish cap is the common `cap_seconds` of the `prep` and `finish` phases, which must be equal.
- **K4 (F3 phrase).** The required G3 string "review record is not in this snapshot" is replaced by "review record was not in this task's authoring snapshot of 2026-12-22". U-H and U-RN must contain "was not in this task's authoring snapshot of 2026-12-22". The phrases "absent from this snapshot" and "not in this snapshot" become forbidden in every changed unit.

## B4. Added negative controls (each must be rejected; c00 clean must pass; c01–c29b kept)

30. U-RN: the opening record id t1222-5d975e → t1221-0eef92 (reviewer mutation 1; K9a).
31. U-G3: the bracket-#B `verdicts.csv` citation replaced by the t1221-0eef92 `verdicts.csv` path (reviewer mutation 2; K9a).
32. U-G3: timing-field list "T1, T2 and T6" → "T1, T2 and T3" (reviewer mutation 3; K9b).
33. U-H: the F3 phrase reverted to "its review record is absent from this snapshot" (K4).
34. U-G3: the t1221-0eef92 `run_phase.py` path replaced by the t1222-5d975e one, which exists (K9a).
35. r18/B4K-31: evidence rows "I7, I8" → "I7, I6" (rows exist, wrong set; K9b).
36. r18/header: record id t1222-5d975e → t1221-0eef92 (K9a).
37. U-G3: prep/finish cap 300 s → 540 s (a valid cap of the other record; K9c).
38. U-G3: "on the phase-B background command" → "on the prep background command" (K9c).
39. U-23: span-item citation "C2 (`bracket.csv` rows A and B)" → "C2 (`bracket.csv` row B)" (K9b).

## B5. Unchanged

The question, the coverage rule P3, the 18-item list and its result, rules K0–K10 except as tightened above, the existing-checker protocol P6, and all failure criteria of `.lab/TASK.json`. No solver, certifier or bracket evaluation is run.
