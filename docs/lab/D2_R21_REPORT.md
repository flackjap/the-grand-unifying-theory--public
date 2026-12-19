# D2 r21 with D1 r15 — Section 8 correction after audit t1219-5baaf4, and claim-ID reproduction of the §8 CSVs

**Task:** D2 r21 + D1 r15 (`.lab/TASK.json`), 2026-12-19. **Author:** Claude (research-author role). **Status:** UNREVIEWED until this task's cross-provider review.
**Nature:** correction only, sized to the task. No new physics computation and no solver run. No status, Kind, Reviews or label change. No sealed or frozen file edited.
**Scope (N3):** the text of Section 8 of `publication/2026-12/TECHNICAL_REPORT.md` and the arithmetic reproduction of two committed CSV files. All statements concern only the classical M-FLS implementations on their stated grids, boxes, exterior conditions, tolerances and precision settings. Nothing here concerns the foundational Dynamic-Space Hypothesis, and no model-specific finding is generalised to it.

## 1. Question and pre-registered success and failure conditions

Question (task): (i) Do the 11 non-FAITHFUL findings of the cross-provider text audit t1219-5baaf4 on Section 8 hold under an independent primary-source re-check? (ii) Can the §8 claim that `section8_margins.py --check` reproduces `table.csv` and `posthoc.csv` be made true at the current register (D1 r14) by a disclosed, claim-ID-based locator resolution that leaves every sealed file untouched? If not, the claim must be narrowed.

Success and failure conditions are those of `.lab/TASK.json`. The disposition rule, the locator-resolution rule (fail closed on ambiguity), the exact-match criterion and the negative controls were fixed in `data/lab/d2_report/r21_s8/PREREG_R21.md` before any draft edit and before the reproduction script was written. SHA-256 `289e2c28c7d6a1cc8477a32ad1ca413277b547afda5fdf142ed4a0a6fab7cc5a` (`PREREG_R21.sha256`), sealed 2026-12-19T11:11:41Z. Disclosure: the prereg is not blind. The author had already read the audit verdicts and the frozen locators, and knew that the existing check fails (PREREG_R21 header).

Pinned inputs re-verified at the start. Report SHA-256 `3b21f551260dfbef…` (prefix `3b21f551260d`, match). Register SHA-256 `191a7d1b159aabc0…` (prefix `191a7d1b159a`, match). The audit's line numbers therefore apply unchanged, and no re-mapping was needed.

## 2. Per-finding dispositions

The audit CSV (`data/lab/d2_s8_xverify_t1219-5baaf4/verdicts.csv`) carries no H/M/L identifiers. The author's mapping orders the findings by severity, then by line (PREREG_R21 §1). Register rows are cited by claim ID. Line numbers are those of the pinned register `191a7d1b159a`.

| Id | Unit / line | Audit verdict | Disposition | Primary-source re-check (locator) |
|---|---|---|---|---|
| H1 | S8-18 / 845 | SOURCE-MISMATCH, high | **ACCEPTED** | `python3 -I sim/lab/d2_report/section8_margins.py --check` exits 1 at the pinned head with `OPERATIONAL FAILURE: no match publication/2026-12/CLAIMS_REGISTER.md:292` (run in this task). `data/lab/d2_report/section8/check_pass.log` (D2 r9) records `check_section8 … 0 failures -> PASS`, which includes T1 (the `--check`), with the register pinned in `sim/lab/d2_report/value_map_section8.json` as `da60321b…`. That is the register after D1 r6 (`docs/lab/D1_R7_REPORT.md:28`, `docs/lab/D2_R6_REPORT.md:6`). All 28 frozen register lines moved by +110 (`locator_diff.csv`). The audit's premise holds, and its "+110 after D1 r6" description is confirmed. |
| M1 | S8-14 / 838 | NEEDS-QUALIFICATION | **ACCEPTED** | C1A-04 claim row (`CLAIMS_REGISTER.md:464`): "consistent with an undiagnosed floor of a few 1e-12". r2 map note of C1A-04 (`:850`): F-R2-4 attributes the floor to boundary-derivative round-off in C_flux_R. C1A-05 (`:465`): "do discriminate in every case tested". `research/track-c/C1-virial-identity/AUDIT.md:568`: the discriminating quantities are $V_1$, $V_2$, $R_G$, $R_\phi$ and the pointwise residuals. The wording follows the already corrected §4.12/§4.13 (D2 r20). |
| M2 | S8-23 / 855 (I05) | SOURCE-MISMATCH | **ACCEPTED-MODIFIED** | B2-02 (`:419`) prints $E/Q=0.9999891$. `table.csv` shows 0.999989 because of the `%.6g` format of `section8_margins.py` (function `g`), while $m$ = 1.09e-05 is computed from 0.9999891. The shown row is inconsistent at face value ($\lvert0.999989-1\rvert$ = 1.1e-05). Modification: the shown $v$ cannot change, because `table.csv` is sealed and `check_section8.py` T2 binds the cell to it. The register value and the display rule are therefore added in the Quantity cell and in the rounding note. The audit's word "truncates" is imprecise: `%.6g` rounds, and for these values rounding and truncation coincide. |
| M3 | S8-50 / 885 | NEEDS-QUALIFICATION | **ACCEPTED** | Same sources as M2, L2 and L3. The rounding note now discloses the 6-significant-figure display for I05, I09 and I10 and the I05 face-value inconsistency (`aux_figures.csv` rows A-I05-*, A-I09-*, A-I10-*). |
| M4 | S8-76 / 921 | NEEDS-QUALIFICATION | **ACCEPTED** | The sentence "the box-scale differences (L) are smaller than the h-rungs" holds only for the frozen pairing (L = 0.0132441 and 0.0200919 pp in `table.csv` I23/I24 against G = 0.0248 and 0.0308 pp). It fails on `data/lab/b6d/stage2c/rescore.csv` rows (two,c,G_r52,24)/(two,c,G_ref,24), where $L_\rho$ 52–64 = 0.029722 pp > 0.0248 pp, and on `data/lab/b6d/stage2d/ladder.csv`, two-centre $X_3$, where the $h$ rung 0.20→0.16 at $s=1$ is 0.008877 pp < the box rung $s$ 1→1.25 at $h=0.16$, 0.013244 pp (`aux_figures.csv`). |
| M5 | S8-79 / 924 | SOURCE-MISMATCH | **ACCEPTED** | `table.csv`: X figures exist only for I16–I19, I21–I24 and I26 (all supplementary MARGIN-WITHIN). I20, I25, I27 and I28 have none. B6D-32 (`:672`) and `data/lab/b6d/stage2d/extrapolation.csv` rows (X3,two,RESULT)/(X3,origin,RESULT) give a limit gap of 0.00399156 pp, less than the margins 0.0194 and 0.0234 pp (I27/I28). The r5 note of B6D-17 (`:1081`): finite-box result, $X_3$ at $R_0=24$ only. `PREREG.md` (D2 r9), descriptions of the I21/I22 X figures: "max exterior-condition change … over binding cells". The audit's same-cell figures for I21/I22 (stage2b `verdict.csv` rows 50 and 63) were **not** re-derived. The row semantics (`Q3-cell` section, `threshold` column) were not established in the time available, so the text states only that the assigned figures are set-wide maxima, not same-cell figures. |
| M6 | S8-84 / 937 (U8-2) | NEEDS-QUALIFICATION | **ACCEPTED** | Same sources as H1. |
| L1 | S8-09 / 833 | NEEDS-QUALIFICATION | **ACCEPTED-MODIFIED** | `data/lab/b4k/audit/dual_tolerance.csv` and `step3b/dual_tolerance.csv` contain 7 + 5 + 3 = 15 rows (steps 2, 3a, 3b), and the step-1 setting (0.474,0.2,40) is not among them (`aux_figures.csv` A-L1-*). B4K-12 (`:608`): 16 settings, 15 INDEX-ZERO-PROVEN and 1 UNCERTIFIED (0.474,0.2,40). B4K-03 (`:599`). Modification: the original sentence was not false (it described the steps it named), but it was incomplete as an inventory. The step-1 setting and the total of 16 are added, and the N list is scoped to the 15 CSV rows because N for step 1 is not stated in those files. |
| L2 | S8-27 / 859 (I09) | NEEDS-QUALIFICATION | **ACCEPTED-MODIFIED** | B4S-03 (`:557`) prints 1.320615e-7, shown as 1.32061e-07. The r6 note of B4S-03 (`:1102`) and the r10 note S3C-5 on B4K-33 (`:1358`, superseding the r6 wording) give the ratio 2.43–2.48 to the step-3c root and say the archive matrix identity is unknown. Modification: the shown value is kept (sealed, T2). A Quantity-cell pointer and a separate caveat bullet are added, and the I09 labels are unchanged. The bullet avoids the word "certified" because `check_section8.py` E1 allows it only when negated. It says "the positive root that step 3c brackets", with §3.6 as the full statement. |
| L3 | S8-28 / 860 (I10) | NEEDS-QUALIFICATION | **ACCEPTED-MODIFIED** | B4S-05 (`:559`) prints 4.861231e-5, shown as 4.86123e-05 (`%.6g`). Same treatment as M2: Quantity cell plus rounding note. The shown $v$ and $m$ are unchanged. |
| L4 | S8-73 / 918 | NEEDS-QUALIFICATION, lower | **ACCEPTED** | r3 note of B6C-02 (`:938`): "Do not cite as a converged-solver pass … test (a) FAILS … See B6D-05". `table.csv` I15 lists S = 0.0133 (B6D-05, same cell). `data/lab/b6c/verdict.csv` rows (a3,G_ref,36) and (a3,G_r52,36): 0.00919483 and 0.019932, so the $L_\rho$ rung is 1.07372 pp (`aux_figures.csv` A-L4-Lrho). That rung is larger than the margin 0.007 pp, so the label would not change. The audit's further pointer to a two-centre PASS (B6D-23) is not added; this unit concerns the capped B6c pass only. |

Tally: 7 ACCEPTED (H1, M1, M3, M4, M5, M6, L4), 4 ACCEPTED-MODIFIED (M2, L1, L2, L3) and 0 REJECTED. The audit's replacement language was not copied: every corrected sentence was rewritten from the register rows, notes and CSV rows listed.

## 3. Before/after (full text of every changed line in `data/lab/d2_report/r21_s8/edits_r21.json`)

Line numbers are pre-task → post-task. Only the changed clause is quoted.

| Id | Line | Before | After |
|---|---|---|---|
| — | — → 18 | (none) | One dated D2 r21 / D1 r15 header line, marking the corrections UNREVIEWED until this task's review |
| L1 | 833 → 834 | "There are seven $h=0.2$ settings (step 2) and five plus three $h=0.1$ settings (steps 3a, 3b). The matrix sizes are N = 199, 299, 399 and 599 (…)" | "There are 16 settings in all (B4K-12): the step-1 setting (0.474,0.2,40), whose binding verdict is UNCERTIFIED (B4K-03), seven … The matrix sizes of the 15 settings of steps 2, 3a and 3b are … (…; the step-1 setting is not a row of these files)", with citations B4K-03 and B4K-12 added |
| M1 | 838 → 839 | "with fourth-order ratios over 0.08→0.02 and a floor of a few 1e-12 at the last refinement. The printed ratio … is not a discriminating test, while the separate virial residuals are." | "with successive error ratios 15.21–16.71 … consistent with a floor of a few 1e-12 that the audit artifact did not diagnose. The register's r2 map note of C1A-04 records … F-R2-4 … What discriminates, in every case tested on the listed trial families, is the separate residuals read jointly (…; AUDIT.md:568), not $V_1$ alone (§4.13)." |
| H1 | 845 → 846 | "`… section8_margins.py --check` recomputes … and reproduces both exactly. It runs no solver." | "Reproduction (corrected in D2 r21). `… --check` … reproduced both exactly when they were written (D2 r9, on the register after D1 r6, SHA-256 `da60321b…`; check_pass.log). On the current register (after D1 r14 …) it exits 1 with `OPERATIONAL FAILURE: no match …:292` … The additive command `python3 -I sim/lab/d2_report/r21_s8/reproduce_by_claim_id.py` … reproduces both files byte for byte, with their frozen locator strings (29 and 20 rows) … Neither command runs a solver." |
| M2 | 855 → 856 | Quantity "B2 largest $E/Q$ (uppermost point)" | "… ; register value 0.9999891, $v$ shown to 6 significant figures, $m$ from the register value (rounding note)" (numeric cells unchanged) |
| L2 | 859 → 860 | Quantity "B4s largest Re λ, 48 verdict settings" | "… ; register value 1.320615e-7, shown to 6 significant figures; magnitude caveat below" |
| L3 | 860 → 861 | Quantity "B4s smallest $\min K_1$" | "… ; register value 4.861231e-5, shown to 6 significant figures" |
| M3 | 885 → 886 | Rounding note ended at "… shrinks from 1e-9 to 0.98e-9." | Rounding note extended with "Display rounding (added in D2 r21): … I05 (register 0.9999891, shown 0.999989), I09 (…), I10 (…) … For I05 the shown row is therefore inconsistent at face value … The tabulated $m$ is the margin of record, and no label depends on the display." |
| L2 | — → 887 | (none) | New bullet "Magnitude caveat on I09 (added in D2 r21)", citing B4S-03 and B4K-33 |
| L4 | 918 → 920 | "Within the stated budget, and not refuted: the B6c test (a) pass, a capped value, has margin 0.007 pp against the 0.044 pp cap effect. …" | "… not refuted as a capped result … The frozen assignment also lists the same-cell … 0.0133 pp … This capped pass must not be cited as a converged-solver pass … The committed $L_\rho$ rung … 1.0737 pp … was not assigned by the frozen rule … would not change the label", with citation B6D-05 added |
| M4 | 921 → 923 | "Both are finite-box results at the tested grids, and the box-scale differences (L) are smaller than the $h$-rungs." | "Both are finite-box results at the tested grids. In the frozen assignment, the stage-2d box-scale figures given to these two items (L = 0.0132 and 0.0201 pp) are smaller than their stage-2b $h$-rungs. That ordering holds only for this pairing … 0.0297 pp … 0.0089 pp … 0.0132 pp …", with citation B6D-22 added |
| M5 | 924 → 926 | "Supplementary reading: once the exterior-condition change (X) is admitted, every B6d bound verdict audited falls within it. …" | "Supplementary reading (narrowed in D2 r21): nine B6d items receive … X … (I16–I19, I21–I24, I26) … The reading does not cover I20 and I25 … It does not cover the stage-2d joint-limit items I27 and I28 either: … 0.0040 pp (B6D-32), which is less than either margin … finite-box … (r5 note of B6D-17) … For I21 and I22 the frozen rule assigns the largest … changes over the binding cells …, not same-cell figures.", with citations B6D-32 and B6D-33 added |
| M6 | 937 → 939 | U8-2: "The recomputed margins, labels and counts of `table.csv` and `posthoc.csv`, from `section8_margins.py`." | "… These are D2 r9 outputs of `section8_margins.py`, written and reproduced on the register after D1 r6. On the D1 r14 register that command fails (stale register line locators), and `…/reproduce_by_claim_id.py` reproduces both files exactly by claim-ID locator resolution (D2 r21)." |

The §8.3 and §8.3a numeric cells ($v,c,m,B$, label, $B'$), all frozen-rule and post-hoc labels, the minK (OD-005) wording and the §8 editorial line are unchanged. No other report section is changed except the header line.

## 4. Reproduction result

- **[NUMERICAL_OBSERVATION]** `python3 -I sim/lab/d2_report/r21_s8/reproduce_by_claim_id.py` exits 0. It reproduces `data/lab/d2_report/section8/table.csv` (29 rows) and `posthoc.csv` (20 rows) byte for byte, with frozen locator strings, on register `191a7d1b159a` (D1 r14). It resolves 83 register locators by claim ID (28 distinct lines, all shifted +110). The current-locator renderings (`table_r14.csv`, `posthoc_r14.csv`) differ from the sealed files only in register line numbers: 29 of 30 table lines and 8 of 21 posthoc lines (header included), all in locator columns. Old→new map: `locator_diff.csv`. Scope: arithmetic reproduction of committed numbers. It says nothing about the correctness of the underlying solver results.
- **[NUMERICAL_OBSERVATION]** `python3 -I sim/lab/d2_report/r21_s8/run_controls.py --log data/lab/d2_report/r21_s8/controls.log`: positive control exit 0. The 8 negative controls, all on scratch copies, are all rejected with their named diagnostics: NC1 VALUE-MISMATCH (register value), NC2 AMBIGUOUS-CLAIM-ID (duplicated B6D-16 claim row), NC3 MISSING-CLAIM-ID (B4S-03 deleted), NC4 VALUE-MISMATCH (register threshold 1e-8→2e-8), NC5 PREREG-HASH (frozen rule changed), NC6 REGEX-NO-MATCH, NC7 table.csv corrupted (reported first as VALUE-MISMATCH on I23, then REPRODUCTION-MISMATCH), NC8 ORDER-INCONSISTENT.
- **[MODEL_ASSUMPTION]** (procedural) The claim-ID map is derived from the frozen spec (the `reg` field, a claim-ID prefix of `d`, and three declared exceptions: I06/c→B2-02, I12/c and I14/c→B4K-04). It does not use the current register. The order check, the per-locator regex check and the value check against the sealed CSVs are what make this map testable. The D1 r6 register itself is not in the workspace, so the old line→claim ID correspondence is established by those checks, not by reading the old file.
- **[NUMERICAL_OBSERVATION]** `python3 -I sim/lab/d2_report/r21_s8/aux_figures.py --write` regenerates every auxiliary figure quoted in the new text (`aux_figures.csv`). `python3 -I sim/lab/d2_report/r21_s8/check_r21.py --log …/check_pass.log` gives `check_r21: 13 edits, 22 register citations checked, 0 failures -> PASS`. Rules: E0 is the reverse-to-pinned SHA plus the requirement that only the 11 audited lines are replaced. E1 checks citations, E2 the table cells against the sealed CSVs, E3 retired and required phrases, E4 the quoted figures, and E5 the reproduction.

## 5. Existing checkers and mandatory checks

- `check_section8.py`: before, exit 1 with 88 units and 4 failures (S0 ×3, T1). After, exit 1 with 89 units and the same 4 failures. The only change is the unit count, from the inserted I09 caveat bullet. `run_negative_controls_section8.py` gives byte-identical output before and after. Its positive control already fails at baseline, so those controls do not discriminate at the integration head. This is a pre-existing defect, reported here and not fixed, because the checker and its value map may not be edited. Details: `data/lab/d2_report/r21_s8/existing_checkers_before_after.txt`.
- `sh sim/lab/d2_report/r21_s8/isolated_verify.sh` ran in scratch copies (excluding .git, .lab, scratch, submissions): reproduction, check_r21 and the controls exit 0. The wrapper control (a mutated copy) is rejected. The existing checker diff between the pinned and edited copies is only 88→89 units. Mandatory checks: `make verify` SUMMARY: 30 passed, 0 failed; `make replay-check` exit 0 (`--self-test-fail` PASS line); stage0-verify: VERIFIED OK, both optimization levels. Log: `data/lab/d2_report/r21_s8/isolated_verify.log`. Toolchain: python3 3.14.8, Apple clang 21.0.0.
- Workspace manifest (`manifest_r21.py`, reusing the unedited r20 functions): no file outside `scope_paths` changed, apart from the sanctioned scratch area (`manifest_summary.txt`). One operational slip, disclosed: the first run of the reproduction script wrote `sim/lab/d2_report/__pycache__/section8_margins.cpython-314.pyc` (outside scope) when it imported the sealed script. The file was deleted, and the script now sets `sys.dont_write_bytecode = True`.

## 6. Register (D1 r15)

No disposition needs a register-level pointer. All corrected units are report text or the unregistered row U8-2, and every cited register cell is quoted as it stands. `CLAIMS_REGISTER.md` is therefore **not edited**: its SHA-256 is still `191a7d1b159a…`, so every status, Kind and Reviews cell equals the previous baseline. "D1 r15" in this task therefore makes no register change.

## 7. Deferred same-class follow-ups (not edited; listed only)

- `sim/lab/d2_report/README_SECTION8.md:4` still annotates `section8_margins.py --check` with "REPRODUCED", and `:6` says the checker exits 0. Both are stale at D1 r14. The file is outside `scope_paths`, and the script is sealed.
- In the report, only §8 (lines 846 and 939 after the edit) cites `section8_margins.py`. Other D2 sections whose generators read register lines by number (frozen `file:line` locators) may have the same stale-locator class. Not swept.
- `%.6g` display rounding of 7-digit register values may also affect other D2 tables generated by the same pattern. Not swept.
- The I21/I22 same-cell exterior-condition figures (audit M5 detail, stage2b `verdict.csv` rows 50 and 63) and the I25 X figure (rescore.csv rows 68 and 167, 0.8479 pp) were not re-derived here.
- `check_section8.py` S0/T1 and its non-discriminating negative controls at the head need an owner-authorised successor checker. This task does not change them.

## 8. Model-assumptions register (neutrality standard §3)

No new model is introduced and no model is assessed. This task corrects report text and reproduces arithmetic. The registers of §3.2, §3.20, §4.2 and §4.17 of the report apply unchanged. Procedural assumptions: PREREG_R21 §2–§4 (disposition rule, claim-ID resolution, exact-match criterion).

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | not applicable (no model) | NOT APPLICABLE | — |
| Mathematical model | not applicable | NOT APPLICABLE | — |
| Discretization / regulator / boundary | not applicable to this task; the quoted figures inherit those of B4s, B4k, B6c, B6d and C1a as registered | INHERITED (from cited register rows) | register rows cited in §2 |
| Other numerical choices | `%.6g` display of the sealed D2 r9 script; float arithmetic on committed decimal strings | COMPUTATIONAL | `section8_margins.py` (function `g`) |
| Excitation ladder X0–X5 | not assessed | NOT APPLICABLE | — |
| Result type | text correction plus arithmetic reproduction | — | — |
| Scope sentence (N3) | "These corrections hold for Section 8 of the draft at report `3b21f551260d` → edited, and register `191a7d1b159a`; they concern the classical M-FLS implementations on the stated grids and boxes only, and nothing about the foundational hypothesis." | | |

## 9. Commands

```
python3 -I sim/lab/d2_report/section8_margins.py --check                 # exit 1 (stale locator), before and after
python3 -I sim/lab/d2_report/r21_s8/reproduce_by_claim_id.py             # exit 0; writes table_r14.csv, posthoc_r14.csv, locator_diff.csv
python3 -I sim/lab/d2_report/r21_s8/run_controls.py --log data/lab/d2_report/r21_s8/controls.log
python3 -I sim/lab/d2_report/r21_s8/aux_figures.py --write
python3 -I sim/lab/d2_report/r21_s8/edits_r21.py record <pinned pre-task copy> publication/2026-12/TECHNICAL_REPORT.md
python3 -I sim/lab/d2_report/r21_s8/check_r21.py --log data/lab/d2_report/r21_s8/check_pass.log
python3 -I sim/lab/d2_report/check_section8.py ; python3 -I sim/lab/d2_report/run_negative_controls_section8.py
sh sim/lab/d2_report/r21_s8/isolated_verify.sh                          # mandatory checks in a scratch copy
python3 -I -B sim/lab/d2_report/r21_s8/manifest_r21.py newer . .lab/TASK.json
shasum -a 256 -c data/lab/d2_report/r21_s8/SHA256SUMS.txt
```
