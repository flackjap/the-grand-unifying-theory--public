# D2 r7: technical report Section 3, B4k part, and corrections to stale B4S-03 and rule (a) lines

*Task:* lab task D2 r7 (track D; author Claude, research-author role; 2026-12-13). *Status of this report:* UNREVIEWED. It creates no register entry and changes no status. Every statement below carries one classification label.

## 1. Question and conditions (fixed before drafting)

- **[MODEL_ASSUMPTION]** Question: what does the claims register support about the B4k finite-matrix Hamiltonian–Krein index work after D1 r6, and how can that be stated in Section 3 with every unit classified, tagged verbatim and scoped per N3? Which existing lines in §3.6, §3.12, §7.4 and §7.12 now say more or less than the register supports?
- **[MODEL_ASSUMPTION]** Success means all of the following:
  - a delimited block sits between the Section 3 and Section 4 markers, and every unit in it is labelled and tagged verbatim;
  - Theorem T is stated with its premises, next to B4K-22, which records that it is not new;
  - the 15/1 verdicts appear with the 4 of 15 and 15 of 15 counts side by side, and neither rule is adopted;
  - the conditional continuum material lists (A1)–(A4) and presents the reductions as reductions, not proofs;
  - the stale lines are corrected, and the rule (a) FAIL is still counted;
  - the new checker passes and its negative controls fail;
  - the three mandatory checks pass.
- **[MODEL_ASSUMPTION]** Failure means any of the following:
  - a statement of continuum, nonlinear, orbital or $l\ge1$ stability;
  - a tag that differs from the register;
  - any novelty claim;
  - an untraced number;
  - an edit outside the block, the header note and the listed lines;
  - a dropped or relabelled rule (a) FAIL;
  - a failing mandatory check.

## 2. What was done

- **[NUMERICAL_OBSERVATION]** A new block `D2-SECTION-3-B4K` (§3.13–§3.23) was inserted after the Section 3 END marker and before the Section 4 force BEGIN marker of `publication/2026-12/TECHNICAL_REPORT.md`. `check_section3_b4k.py` reports 72 labelled units: 68 in the block and 4 corrected units. It reports 88 verbatim register tags, 9 U3K rows and 311 traced number tokens. Command: `python3 -I sim/lab/d2_report/check_section3_b4k.py`; log: `data/lab/d2_report/section3_b4k/check_pass.log`.
- **[DERIVATION]** Premise: the register rows B4K-01 … B4K-44 and B4S-03 after D1 r6, read but not edited. Every block statement is a restatement of a register claim text, scoped by that entry's scope cell. The exceptions are four U3K rows, which are not eligible for the article. No new claim is made.
- **[MODEL_ASSUMPTION]** Register IDs cited by tag in the block are B4K-01 … B4K-44, plus B4S-03. The corrected lines also cite B4K-10, B4K-19, B4K-29, B4K-32 and B4K-33.
- **[MODEL_ASSUMPTION]** `OD-005` is open. The block shows the step-1 count (4 of 15) beside the prospective count (15 of 15) and adopts neither. `OD-008` and `OD-009` are open. The block says it is UNREVIEWED as a whole and has had no cross-provider read, and it quotes each entry's status exactly as registered.

## 3. Changed pre-existing lines (old → new)

*Editorial:* The table below is generated from `line_edits` in `sim/lab/d2_report/value_map_section3_b4k.json`, which holds the exact old and new text of every changed line. The new text is checked byte for byte by rule S. Line numbers are those of the pre-task file (SHA-256 `5b0c7848b0ebb9fddbd403c167030b714f2b5757aa5178c311dc7081e806fa77`).

- **[MODEL_ASSUMPTION]** Pre-task line 4 (header note); revised-file line 4.
  - Old:

    ````text
    > **Section 3 drafted (lab task D2 r2, 2026-12-07) and UNREVIEWED.** The other sections are still the outline below.
    ````
  - New:

    ````text
    > **Section 3 drafted (lab task D2 r2, 2026-12-07) and UNREVIEWED.** The other sections are still the outline below. **Section 3, B4k part (Theorem T, certified finite-matrix index verdicts under both minK rules, exact eigenvalue brackets, conditional continuum count), drafted (lab task D2 r7, 2026-12-13) and UNREVIEWED.** D2 r7 also qualifies the B4S-03 magnitude lines of §3.6 and §3.12 by B4K-33, and replaces the unattributed (0.90,0.1,60) rule (a) FAIL lines of §7.4 and §7.12 by the attribution of B4K-29 and B4K-32, with the FAIL still counted (B4K-10); see `docs/lab/D2_R7_REPORT.md`.
    ````

- **[MODEL_ASSUMPTION]** Pre-task line 114 (§3.6, B4S-03 bullet); revised-file line 114.
  - Old:

    ````text
    - **[NUMERICAL_OBSERVATION]** Over the 48 verdict settings the largest computed Re λ is 1.320615e-7, at $\omega=0.30$, $l=0$, $(h,r_{\max})=(0.1,60)$, against the pre-registered GROWING threshold Re λ ≥ 1e-3. [reg: B4S-03; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER]
    ````
  - New:

    ````text
    - **[NUMERICAL_OBSERVATION]** Over the 48 verdict settings the largest computed Re λ is 1.320615e-7, at $\omega=0.30$, $l=0$, $(h,r_{\max})=(0.1,60)$, against the pre-registered GROWING threshold Re λ ≥ 1e-3. Magnitude caveat (D2 r7, step 3c): that archived value is a `dgeev` value on the bit-identical matrix and lies a factor 2.43–2.48 above the unique positive real eigenvalue certified there, so it is not the size of that eigenvalue; the B4S-03 verdict is not affected and is not re-adjudicated (§3.16). [reg: B4S-03; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] [reg: B4K-33; NUMERICAL_OBSERVATION; REVIEWED-SAME-PROVIDER]
    ````

- **[MODEL_ASSUMPTION]** Pre-task line 199 (§3.12, audit row U-A4); revised-file line 199.
  - Old:

    ````text
    | U-A4 | **[NUMERICAL_OBSERVATION]** 12 binding INCONCLUSIVE verdicts, 12 tolerance-only NO RESOLVED readings, maximum Re λ 1.320615e-7. [reg: B4S-01; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] [reg: B4S-02; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] [reg: B4S-03; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] | Flags and verdicts recomputed from the four `max_re_*` columns (`data/lab/b4s/verdicts.csv`); maxima cross-checked in `spectrum_summary.csv`, `spectrum_supplementary_h005.csv`, `top_eigenvalues.csv` | consistent; counterexample search in `top_eigenvalues.csv` finds no Re λ above 1.320615e-7. Scope overstatement in the source report (already registered as B4S-04): its "four orders of magnitude" exceeds the actual margins 7.57e3 and 2.76e3. | not yet eligible for the article |
    ````
  - New:

    ````text
    | U-A4 | **[NUMERICAL_OBSERVATION]** 12 binding INCONCLUSIVE verdicts, 12 tolerance-only NO RESOLVED readings, maximum Re λ 1.320615e-7. [reg: B4S-01; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] [reg: B4S-02; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] [reg: B4S-03; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] | Flags and verdicts recomputed from the four `max_re_*` columns (`data/lab/b4s/verdicts.csv`); maxima cross-checked in `spectrum_summary.csv`, `spectrum_supplementary_h005.csv`, `top_eigenvalues.csv` | consistent; counterexample search in `top_eigenvalues.csv` finds no Re λ above 1.320615e-7. Scope overstatement in the source report (already registered as B4S-04): its "four orders of magnitude" exceeds the actual margins 7.57e3 and 2.76e3. D2 r7 update: the maximum 1.320615e-7 is a `dgeev` value on the bit-identical matrix and lies a factor 2.43–2.48 above the unique positive real eigenvalue certified there, so it is not the size of that eigenvalue; no B4s verdict changes (§3.16) [reg: B4K-33; NUMERICAL_OBSERVATION; REVIEWED-SAME-PROVIDER]. | not yet eligible for the article |
    ````

- **[MODEL_ASSUMPTION]** Pre-task line 492 (§7.4, B4K-10 bullet); revised-file line 611.
  - Old:

    ````text
    - **[NUMERICAL_OBSERVATION]** Negative result: step 3b adds one rule (a) FAIL at (0.90,0.1,60), where `dgeev` returns a conjugate pair; across steps 3a and 3b the rule (a) tally on the 8 $h=0.1$ settings is 5 FAIL, 3 PASS; the (0.90,0.1,60) FAIL has no bracket and is unattributed. [reg: B4K-10; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] [reg: B4K-19; OPEN_QUESTION; UNREVIEWED]
    ````
  - New:

    ````text
    - **[NUMERICAL_OBSERVATION]** Negative result: step 3b adds one rule (a) FAIL at (0.90,0.1,60), where `dgeev` returns a conjugate pair; across steps 3a and 3b the rule (a) tally on the 8 $h=0.1$ settings is 5 FAIL, 3 PASS. D2 r7 update: the step-3c exact bracket certifies a unique positive real eigenvalue of the exact companion matrix of that exported pair, so this FAIL is attributable to a `dgeev` split-type error on that matrix, not to the exact pair; the FAIL stays counted as a FAIL and the tally is unchanged (§3.16). The attribution carries the same-provider review status of B4K-32 only. [reg: B4K-10; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] [reg: B4K-29; NUMERICAL_OBSERVATION; REVIEWED-SAME-PROVIDER] [reg: B4K-32; DERIVATION; REVIEWED-SAME-PROVIDER] [reg: B4K-19; OPEN_QUESTION; UNREVIEWED]
    ````

- **[MODEL_ASSUMPTION]** Pre-task line 597 (§7.12, audit row U7-37); revised-file line 716.
  - Old:

    ````text
    | U7-37 | **[NUMERICAL_OBSERVATION]** Floating-pair rule (a) FAIL at (0.90,0.1,60) [reg: B4K-10; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] | `publication/2026-12/CLAIMS_REGISTER.md` rows B4K-10, B4K-19 | POSSIBLE-ARTEFACT. Dependence: the `dgeev` split type of the zero cluster, untested by an exact bracket at this setting; open question [reg: B4K-19; OPEN_QUESTION; UNREVIEWED] | not yet eligible for the article |
    ````
  - New:

    ````text
    | U7-37 | **[NUMERICAL_OBSERVATION]** Floating-pair rule (a) FAIL at (0.90,0.1,60) [reg: B4K-10; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] [reg: B4K-29; NUMERICAL_OBSERVATION; REVIEWED-SAME-PROVIDER] [reg: B4K-32; DERIVATION; REVIEWED-SAME-PROVIDER] | `publication/2026-12/CLAIMS_REGISTER.md` rows B4K-10, B4K-19, B4K-29, B4K-32 | NEEDS-QUALIFICATION (D2 r7; the D2 r5 verdict POSSIBLE-ARTEFACT rested on the then missing exact bracket). Fixed: §7.4 says "this FAIL is attributable to a `dgeev` split-type error on that matrix, not to the exact pair"; the step-3c exact bracket certifies a unique positive real eigenvalue of the exact companion matrix there and `dgeev` reports none, so the dependence on `dgeev` is certified, not open; the FAIL stays counted (5 FAIL, 3 PASS on the 8 $h=0.1$ settings), and the open question keeps its status [reg: B4K-19; OPEN_QUESTION; UNREVIEWED] | not yet eligible for the article |
    ````

- **[DERIVATION]** Why these lines changed:
  - **Header.** The note now names the new block, its UNREVIEWED status and the corrections.
  - **§3.6 and §3.12 (B4S-03).** The archived maximum 1.320615e-7 is a `dgeev` value that lies a factor 2.43–2.48 above the eigenvalue certified on the same matrix (B4K-33), so these lines were missing a caveat. The B4S-03 verdict is unchanged.
  - **§7.4 and §7.12 (rule (a)).** The text "the (0.90,0.1,60) FAIL has no bracket and is unattributed" is contradicted by B4K-29 and B4K-32, so these lines said more than the register supports. The FAIL is still counted (5 FAIL, 3 PASS; B4K-10).
  - **U7-37 verdict.** It moves from POSSIBLE-ARTEFACT to NEEDS-QUALIFICATION, by the §7.12 definition: the dependence on `dgeev` is now certified by an exact computation. This is an author audit judgement and changes no register status.

## 4. Checks run (summary lines only)

- **[NUMERICAL_OBSERVATION]** `python3 -I sim/lab/d2_report/check_section3_b4k.py --log data/lab/d2_report/section3_b4k/check_pass.log` gives `RESULT PASS (0 failing checks; rules: -)`. Rule S confirms that outside the block and the 5 listed lines the file is byte-identical to the pre-task file.
- **[NUMERICAL_OBSERVATION]** `python3 -I sim/lab/d2_report/run_negative_controls_section3_b4k.py --log data/lab/d2_report/section3_b4k/negative_controls.log` gives `RESULT ALL CONTROLS DISCRIMINATE (9 controls)`. The baseline exits 0. Each control exits 1 with its expected rule:
  - G for a wrong status tag;
  - N for an untraced digit;
  - S for an outside edit and for an edit to a listed line;
  - L for a missing label;
  - F for "novel", for "prospective rule is adopted" and for a nonlinear-stability claim;
  - C for a dropped FAIL.
- **[NUMERICAL_OBSERVATION]** `make verify` gives `SUMMARY: 30 passed, 0 failed`. `make replay-check` gives `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`, with its discriminating self-test controls passing as required, and exits 0. `make stage0-verify` gives `VERIFIED OK, both optimization levels`. All three were run on the working tree, not on a clean commit: this workspace is not a git checkout.
- **[NUMERICAL_OBSERVATION]** The earlier checkers are unchanged. On the revised file they fail by design:
  - `check_section3.py`: S0, and R2 (B4K-33 is outside its admitted families);
  - `check_section7.py`: S0, and A1 for U7-37, because its unchanged value map has no fix phrase for the new verdict; its A2 passes after B4K-29 and B4K-32 were tagged in the U7-37 claim cell;
  - `check_section4_force_r6.py`: S0R6, and its inner A1.

  Command: `python3 -I sim/lab/d2_report/check_section7.py`, and the same for the other two.

## 5. Stale or shifted locators left for later tasks

- **[NUMERICAL_OBSERVATION]** NEEDS-QUALIFICATION lines that B4K-14 and B4K-21 name and that D2 r7 does not change:
  - §3.6: the B4S-04 bullet (pre-task line 115), the B4S-14 bullet (116) and the B4S-05 $l=0$ bullet (118);
  - §3.8: the B4S-23 open question (153);
  - the §3.3 $l=0$ spectral row (66).

  The B4K-14 audit locates six technical-report locations. Which pre-task line corresponds to each was not re-derived here.
- **[NUMERICAL_OBSERVATION]** §7.4 bullet B4K-17 (pre-task line 498) still reads "the continuum $l=0$ count, which the finite-matrix counts do not answer". It is not wrong, but it omits the conditional answer B4K-25. Section 7.4 also does not cite the step-3c entries B4K-29 … B4K-34 outside the corrected line.
- **[NUMERICAL_OBSERVATION]** Locators that the inserted block shifts by +119 lines:
  - `TECHNICAL_REPORT.md` line locators in §7.11 that point past pre-task line 205 (U7-5 `:228`; U7-7 `:226`, `:352`, `:364`, `:371`, `:384`);
  - the register's C1A-01 note locator `TECHNICAL_REPORT.md:351`.

  The register is not editable here. Locators before pre-task line 205 are unchanged, because the header note was edited in place.

## 6. Scope (N3) and model assumptions

- **[MODEL_ASSUMPTION]** N3: every statement drafted here restates register entries about:
  - finite real matrices of the B4s discrete $l=0$ M-FLS linearization and their target pairs;
  - Theorem T for finite real gyroscopic pencils under its premises;
  - a continuum $l=0$ count that is conditional on (A1)–(A4).

  Nothing here bears on $l\ge1$, unsampled $\omega$, nonlinear or orbital stability, gravity, other model classes or the foundational Dynamic-Space Hypothesis. A failure or open point excludes nothing beyond this tested construction.
- **[MODEL_ASSUMPTION]** Model-assumptions register: this task introduces no model. The B4k register of §3.20 (rows U3K-1, U3K-2) assesses the existing B4k construction, using the neutrality-standard §3 template.

## 7. Open points

- **[OPEN_QUESTION]** The OD-005 wording, the OD-008/OD-009 review queue, and a cross-provider read of this block and of B4k steps 3b and 3c (B4K-35) are all pending.
- **[OPEN_QUESTION]** Whether the earlier checkers should get versioned successors that accept D2 r7 is left to the owner. They were not edited.
