# D1 r24 (task t1226-0cb2e7): register notes for line 1424 and line 710 — classified, prepared and checked, then DEFERRED-CHECKER-CONFLICT (revision r1)

Author: Claude (research-author role), 2026-12-26. Same-provider review only. Correction-only bookkeeping: no computation, no status change, no promotion.

**Outcome.** The two r24 notes were prepared and pass every task check, but they were not applied to the in-tree register. The pre-sealed application rule (PREREG §6) defers them, because appending anything to the register changes the outcome of the frozen r33-prep checker (`check_r33p.py`, rule Q10). The in-tree `publication/2026-12/CLAIMS_REGISTER.md` is byte-identical to the pre-task file.

**Revision r1.** This revision addresses the same-provider review (findings F1–F5) through a disclosed, hashed amendment, `PREREG_AMENDMENT_1.md`.
- The r0 line-710 note overstated the certificate (F1). Its text is corrected.
- The task checker gains rules K4b and K10–K14, with eight new negative and two new benign controls (F2).
- The wording about agreement with r33-prep is weakened (F3).
- Lines 1358 and 984 are recorded as an open question (F4).
- The line-710 solve-set route is stated explicitly (F5).

## 1. Question and pre-registration

Question (task): after D1 r22/r23, does the claims register still contain an unqualified line that contradicts, or is superseded by, the merged seven-cell B6d finite-grid algebraic-error certificate state? Can line 1424 (r11/B6D-28) and line 710 (B6D-27) each be qualified by an additive, dated note without changing any existing line or cell?

**The original PREREG.** `PREREG.md` was sealed at 2026-12-26T12:12:30Z with SHA-256 `236816fd54219859d4c0dd0b94c6ce99fb633059674c2259e424cc54062dbdfd` (`PREREG.sha256.txt`). The seal came before the search and before any register edit, including scratch edits. The PREREG fixes four things:
- the r33-prep classification rule, verbatim, with a fixed mapping to the four labels (§1);
- the borderline rule for proxy statements, fixed before line 710 was classified (§2);
- patterns F1–F10 and the exact note format (§3);
- the checker rules, the controls and the application rule (§4–§6).

PREREG §8 discloses what the author had read before the seal, including the expected Q10 conflict. `PREREG.md` is unchanged in r1, and its hash re-verifies.

**Amendment 1.** `PREREG_AMENDMENT_1.md` was sealed at 2026-12-26T12:41:35Z with SHA-256 `ed823a872bf6bf2d763081d54faa6a175fcc3cad45fbcf6f4c594d3bd2437fe9` (`PREREG_AMENDMENT_1.sha256.txt`). It is disclosed as written **after** the r0 outcomes and the review were seen. It was sealed before the block was regenerated and before any r1 re-run. It changes three things:
- the BORDERLINE note template and the line-710 scope fill (A1, A2);
- the checker, by adding rules and controls only (A3, A4); K1–K9 and N1–N10/B0–B2 are unchanged;
- the reporting wording (A5).

It leaves the classification rule, the borderline rule and its decision, the search patterns and the application rule unchanged.

## 2. Search and classification

Command: `search.py`, then `notes.py --emit` (README). Two complete runs are byte-identical (`data/lab/d1_r24_b6dnotes-t1226-0cb2e7/run_compare.log`). `search_hits.csv` and `classification.csv` are also byte-identical to r0. This shows the scripts are **deterministic only**. The labels come from a fixed per-line table in `notes.py`, so byte-identity says nothing about how robust the classification is (review F3).

| Label | Lines | Count |
|---|---|---|
| CONTRADICTING-UNQUALIFIED | 1424 | 1 |
| BORDERLINE (note required by §2) | 710 | 1 |
| QUALIFIED-ALREADY | 323, 669, 671, 699, 703, 711, 985, 986, 1088, 1123, 1125 (named by r22 and r23 rows); 1486, 1488, 1492–1502, 1506 (r22 block, qualified by r23/Q23) | 25 |
| NOT-CONTRADICTING | other studies (B4k, B4s, C1n, and the C3 lattice/pipeline, which is not the B6d cell C3); status-transition and routing rows; the B6d review rows 1161, 1162 and 1358; the r23 block 1508–1528 | 47 |

There are 74 hit lines in total (`search_hits.csv`). Per-line reasons are in `classification.csv`.

- **NUMERICAL_OBSERVATION** (command: `python3 -I sim/lab/d1_r24_b6dnotes-t1226-0cb2e7/notes.py --pre $LAB_SCRATCH/before --hits data/lab/d1_r24_b6dnotes-t1226-0cb2e7/search_hits.csv --emit $LAB_SCRATCH/run1`). The classification is **consistent with r33-prep, but by the same author lineage**. It agrees on all 73 register lines that r33-prep classified (`data/lab/d2_r33p_b6d7cell-t1226-c7633b/targets.csv`): 46 NOT-CONTRADICTING in both, 25 qualified in both, and 1424 contradicting and unqualified in both. Line 710 was NOT-CONTRADICTING there, with a borderline open question; here it is BORDERLINE under §2. The one new hit, line 1403 (pattern F10), is a B4k row and NOT-CONTRADICTING. **This is not an independent re-check.** The author read the r33-prep REPORT and `search.py` before writing the per-line table (PREREG §8). The reviewer's wider pattern search found no further CONTRADICTING line under the sealed rule.
- **DERIVATION** (premises: the §1 rule and the text of line 1424). Line 1424 says the three open questions, including "a rigorous algebraic-error bound", "remain open (VER:183)". It gives no seven-cell exception (rule (a)), and no r22 or r23 row names it. So it is CONTRADICTING-UNQUALIFIED.
- **DERIVATION** (premises: §2, amendment A2, and line 710 with its cited source). Line 710 meets all three borderline conditions:
  - (i) it is a tolerance-proxy statement;
  - (ii) it says "a proxy, not an algebraic-error bound: SOR stagnation or slow modes could hide a larger error";
  - (iii) no r22 or r23 row names it.

  The solve set of the possibility clause is read through the line's cited report row. Its `Source` cell cites `REPORT_STAGE2C.md:15–20`. Row 18 of that range is the tolerance-proxy row (max |ΔX3| = 1.70e-6 pp, "below the 0.0015 pp G_ref excess"), and it cites `data/lab/b6d/stage2c/tolerance.csv`. That file holds G_h16 and G_ref, origin and two-centre, at R0=24.
  - P1 (G_ref, R0=24, two-centre, |X3−1|) is in the set on the line's own text: "the G_ref two-centre excess" is the P1 margin, 0.0015 pp.
  - S1 (G_h16, R0=24, two-centre, |X3−1|) enters only through `tolerance.csv`, one hop from the `Source` cell (review F5).

  P1 alone would already require the note. §2 therefore requires a note on line 710.
- Lines 1161 and 1358 are proxy or stopping-rule statements with no larger-error clause. §2 (ii) fails for both, so they are NOT-CONTRADICTING. This is a classification judgement under the sealed rule. 1358 is also recorded as an open question (§9, F4).

## 3. The prepared r24 block (not applied in-tree)

The exact text is `data/lab/d1_r24_b6dnotes-t1226-0cb2e7/r24_block_proposed.md`: 11 lines, SHA-256 `a44ea2259f858d953daea0aa6646836acbe0d5a7c37175af4adddb0ef2f948ab`. The r0 version, `79ec00fa…58bd`, was never applied and is superseded. The block would be appended after line 1530. It has a bold title line (not a `#` heading, because of the frozen r32 rule R2), an introduction, a 4-column table with rows `r24/L710` and `r24/L1424`, and a closing paragraph.

Each row quotes the seven-cell segment of `TECHNICAL_REPORT.md:378` verbatim (S7, SHA-256 pinned). S7 states the following:
- P1, S1–S4, C1 and C2 are BOUND-BELOW-MARGIN under per-cell premises, with the S1 and C2 `1e-10` allowance conditions;
- the tolerance-proxy check is not available for C2;
- C3 is NOT-CERTIFIED, and its verdict is neither confirmed nor contradicted;
- every other B6d solve is not bounded;
- the origin X2 aggregate stays not covered (2/12);
- there is no bound on discretisation, box, continuum or joint-limit error, and the joint limit at R0=24 stays UNDECIDED.

The rows add only line-specific text:
- **r24/L1424.** The r11 row stays correct as a dated record. Its third question is partly answered for the seven cells only and stays open for every other B6d solve.
- **r24/L710 (corrected in r1, F1).** "The proxy statement stays correct as a statement about the stopping-tolerance proxy, which is not an algebraic-error bound, and for every solve of its scope outside the seven cells. For P1 and S1 (…), the certificate above excludes, under its per-cell premises and for that cell's own verdict row only, that slow modes or stagnation hide an algebraic error larger than the certified bound, which lies below the verdict margin; it does not bound the algebraic error to the size of the proxy. …"

  The r0 text said that the certificate excludes "a larger algebraic error". In line 710 that phrase means larger than the proxy, which the certificate does not exclude. The committed bounds are B_tot = 5.873619e-04 pp (P1) and 8.464364e-03 pp (S1) (`data/lab/b6d/alg_bound_synthesis-t1225-35a8c1/recheck.csv`). Both are far above the 1.70e-6 pp proxy and below their margins of 0.0015 and 0.0263 pp. The r1 wording follows the merged r22 note at `CLAIMS_REGISTER.md:1502`.

**CONDITIONAL_CONSTRUCTION** (conditions: the merged certificate records, as summarised in TR:378 and Q23 and as tabulated in `recheck.csv`; not re-derived). The r1 notes state no more than the committed seven-cell state. In particular:
- the L710 note excludes only an algebraic error above each cell's certified bound;
- it says explicitly that the certificate does not bound the error to the proxy's size.

Scope (N3): bookkeeping of the claims register only. The notes concern the algebraic plus floating-point evaluation error of the listed finite-grid discrete σ systems of the B6d M-FLS constrained adiabatic two-body configuration. They say nothing about any other cell, other configurations, other model classes, any limit, or the foundational hypothesis.

## 4. Task checker and controls (scratch-applied copy)

- **NUMERICAL_OBSERVATION** (`python3 -I sim/lab/d1_r24_b6dnotes-t1226-0cb2e7/check_r24.py --pre $LAB_SCRATCH/before --root $LAB_SCRATCH/after`). Result: `RESULT: PASS (0 problems)` under rules K1–K9, K4b and K10–K14. Two runs are byte-identical (`run_compare.log`). On the unapplied copy the checker exits 1, failing K3 as it should.
- **NUMERICAL_OBSERVATION** (`run_controls.py`, `controls.log`). Result: `CONTROLS: PASS (22 negative, 5 benign)`. Every negative control is rejected with its intended rule among those that fire.
  - **r0 controls:**
    - wrong cell count, N1/N1b → K4;
    - C3 called certified, outside S7 (N2) → K5 and inside S7 (N2b) → K4;
    - dropped C2 or S1 allowance, N3/N3b → K4;
    - missing "no bound on discretisation…", N4 → K4;
    - a continuum-bound claim, N4b → K6;
    - edited prefix line 1424, N5 → K1;
    - changed Status cell of B6D-28, N6 → K2;
    - "C2 (`G_r80`) is certified.", N7 → K7;
    - aggregate called covered, N8 → K9;
    - `###` heading, N9 → K3;
    - an OD ID, N10 → K8.
  - **New in r1 (F2):**
    - "All B6d solves are bounded.", N11 → K10;
    - "Every B6d solve is certified.", N12 → K10;
    - verdict-row restriction widened to "for every B6d solve", N13 → K10 (K4b also fires);
    - "B6D-28 is promoted to ESTABLISHED.", N14 → K11;
    - "C3 is no longer NOT-CERTIFIED.", N15 → K12;
    - "…bounds the algebraic error below the tolerance proxy.", N16 → K13;
    - the r0 L710 sentence restored, N17 → K13 (K4b also fires);
    - "The joint limit at R0=24 is decided.", N18 → K14.
  - **Benign controls** pass. B0 is the unmodified block. B1 and B2 are from r0. B3 is "The certified bound is larger than the proxy." B4 is "C3 stays NOT-CERTIFIED, and every other B6d solve stays not bounded."
  - **Disclosed side effect.** When a control mutates text inside S7 (N1, N2b, N3, N3b, N4), S7 no longer matches verbatim. Its text is then no longer excluded from the clause-level rules, so K10 also fires on the S7 phrase "for each … BOUND-BELOW-MARGIN". The intended rule still fires, and the extra firing adds strictness.
- **Limit of the checker.** It is a pattern checker. It rejects the listed families of overstatement, but it cannot prove that a free-text note states nothing beyond S7. That remains a reviewer judgement.
- **G_r80 wording.** The sealed r31 POSCERT rule is applied by the frozen `check_r31.py` only to r22 rows. K7 carries it over voluntarily, and the r24 block complies.
- **Status cells.** `status_baseline.csv` holds 297 entry rows and is pinned by `status_baseline.sha256`, which is unchanged since r0. It is identical on the applied copy (K2). Line 297 is unchanged (`register_sha256_before_after.txt`).

## 5. Existing checkers, inventory, and the conflict (re-run on the r1 block)

Command: `sh sim/lab/d1_r24_b6dnotes-t1226-0cb2e7/existing_checkers.sh`. In r1 the script also writes the two committed logs deterministically. BEFORE is the pre-task copy; AFTER is BEFORE with the r1 block appended.

| Checker (unmodified, cwd = copy) | Before → after | Result |
|---|---|---|
| r32 `check_r32.py --root .` | exit 0 → 0, PASS → PASS | SAME |
| r33-prep `check_r33p.py --pre . --root <copy + r33-prep proposals>` | exit 0 → **1** | **CHANGED**: `Q10 publication/2026-12/CLAIMS_REGISTER.md: in-tree draft differs from its start SHA-256` |
| r32 30-invocation suite (r30 `line_diff.py` and `check_foundation_current.py`, r31 `check_r31.py` default and `--pretask`, s1s2fix `check_s1s2_current.py` and `line_diff.py`, `d1_register/check_register.py`, and the section and article checkers), compared by its `compare_checkers.py` | 28 of 28 executed SAME (normalised); 2 NOT-EXECUTED before and after (argument errors, as in r33-prep) | SAME |
| release inventory `inventory.py --out <scratch>` | 0 → 0 tag findings; all four CSVs identical | SAME |

The check_r19 raw problem text differs only in the register line count it reports (1525 vs 1389, then 1536 vs 1389). It counts as SAME under `compare_checkers.py`.

- **NUMERICAL_OBSERVATION** (same script, diagnostic). Appending one newline and no note text also makes `check_r33p.py` fail Q10. Q10 compares the in-tree register with the full-file SHA-256 that r33-prep recorded at its own start, so any register change triggers it, whatever its content.
- **DERIVATION** (premises: PREREG §6, unchanged by the amendment, and the observation above). Both notes are **DEFERRED-CHECKER-CONFLICT**, and the in-tree register is unchanged. The task's assumption that appending "keeps every prefix that the frozen r31/r32/r33-prep checkers pin" holds for r31 and r32. It does **not** hold for r33-prep, which pins the whole file.

## 6. Negative results

- The task's application goal was not achieved. Line 1424 stays unqualified in-tree, and line 710 stays without its §2-required note. A frozen checker rule blocks both, not their content.
- The r0 prepared L710 note overstated the certificate state (review F1). It was never applied, and it is corrected in r1.
- The r0 task checker accepted several out-of-state statements (review F2). The r1 rules close the reported families. A pattern checker cannot close every possible wording.
- No other unqualified contradicting register line was found. This negative result holds for patterns F1–F10 and the sealed rule only.

## 7. Integrity and repository checks

- Hashes re-verified at the end: `shasum -a 256 -c PREREG.sha256.txt` and the amendment hash in `PREREG_AMENDMENT_1.sha256.txt`.
- No existing repository file outside this task's own r0 files was edited. Every changed file lies under the task's `scope_paths`. The register is unchanged.
- Repository checks ran on a scratch copy of the r1 tree (`repo_checks.txt`, summary lines only).

## 8. Model-assumptions register (neutrality standard §3)

### Model assumptions register — B6d σ-system algebraic-error certificate state, as restated in prepared register notes (this report)
| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | None asserted. The notes restate numerical-certificate bookkeeping | NOT APPLICABLE | — |
| Mathematical model | M-FLS constrained adiabatic two-body configuration (in-phase S1+S1, only σ relaxed), as in the B6d records | `IMPOSED` (by the cited records) | B6D-27 Scope cell; TR:378 |
| Discretization | Axisymmetric finite-difference grids G_ref, G_h16, G_h32, G_r52, G_r80; certificates per discrete σ system | `COMPUTATIONAL` | TR:378 |
| Regulator / cutoff | Finite box; two computational exterior conditions, neither selected | `COMPUTATIONAL` | B6D-19, B6D-27 |
| Boundary conditions | Origin-centred and two-centre exterior conditions | `COMPUTATIONAL` | TR:378 |
| Other numerical choices | SOR stopping tolerances (1e-11; 1e-13 proxy); uncertified `1e-10` F allowance (S1, C2); the certified bound B_tot is a per-cell premise-conditional bound, not the proxy | `COMPUTATIONAL` + premise | TR:378; `stage2c/tolerance.csv`; `alg_bound_synthesis-t1225-35a8c1/recheck.csv` |
| Excitation ladder X0–X5 | Not assessed here. X0 is the constrained adiabatic superposition ansatz of the records; X1–X5 are NOT ESTABLISHED IN CITED SOURCE for this task | — | — |
| Geometric facets | Dimensionality and background: `IMPOSED` (3D axisymmetric flat background in the records). Nothing derived here | — | — |
| Result type | Conditional construction (bookkeeping restatement), not applied | | |
| Scope sentence (N3) | "These notes restate, for the claims register only, finite-grid algebraic plus floating-point error certificates of seven committed discrete σ systems of the B6d M-FLS constrained configuration under their per-cell premises; they bound no discretisation, box, continuum or joint-limit error, do not bound any error to the size of the stopping-tolerance proxy, and imply nothing about other cells, other configurations, other model classes or the foundational hypothesis." | | |

## 9. Open questions

- **OPEN_QUESTION (owner).** Should the r33-prep rule Q10, a task-local "drafts unchanged during that task" invariant pinned as a full-file hash, keep governing later sanctioned register edits, or may a later task supersede it for the register? Until this is decided, the prepared r24 block cannot be applied under the rule this task sealed. The same pin covers the technical report and the Section drafts, so it affects the OD-016 application too.
- **OPEN_QUESTION (F4).** Two lines are not reclassified under the sealed rule, but a reader could take them as the current state for P1:
  - line 1358 (r11 B6D-16 xverify: "the smaller excess is 0.0015 pp on the archived grid; the stopping rule supplies no algebraic error bound");
  - line 984 ("Converged" is the max-update stopping rule, not an error bound), which is not a hit of F1–F10.

  The r22 notes qualified the analogous line 1123. A future pass with its own sealed rule could decide whether these two need notes.
- **OPEN_QUESTION (F5).** S1's inclusion in line 710's solve set rests on a one-hop read, `Source` → `REPORT_STAGE2C.md:18` → `tolerance.csv`, which PREREG §2 permits. A stricter reading, using the line's own text only, would leave P1 alone. The note would still be required, but it would name only P1.
- **OPEN_QUESTION.** The 1e-13 tight proxy solves of line 710 are separate solves, and they are not certified. The note limits the exclusion to each certified cell's own verdict row.
