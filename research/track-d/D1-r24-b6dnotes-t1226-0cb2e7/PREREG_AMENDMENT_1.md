# PREREG amendment 1 — D1 r24 (task t1226-0cb2e7), revision r1

Author: Claude (research-author role), 2026-12-26. **Disclosed amendment, written after outcomes were seen**: after the r0 outcomes and after the same-provider review `.lab/REVIEW.json` (findings F1–F5). It is sealed (SHA-256 and UTC time in `PREREG_AMENDMENT_1.sha256.txt`) before the block is regenerated and before any re-run of the checker, the controls or the existing-checker comparison. `PREREG.md` stays byte-identical (SHA-256 `236816fd54219859d4c0dd0b94c6ce99fb633059674c2259e424cc54062dbdfd`). Every PREREG section not named here applies unchanged: the §1 classification rule and label mapping, the §2 borderline rule and its decision, the F1–F10 search patterns, the §3 S7 segment, title, introduction, 1424 text and closing paragraph, the §6 application rule, and §7.

**Why it is needed.** Review finding F1 (major) is correct. In line 710, "a larger error" means an error larger than the tolerance proxy (max |ΔX3| = 1.70e-6 pp, `REPORT_STAGE2C.md:18`). The certified bounds are far larger than that: P1 B_tot = 5.873619e-04 pp against margin 0.0015 pp, and S1 B_tot = 8.464364e-03 pp against margin 0.0263 pp (`data/lab/b6d/alg_bound_synthesis-t1225-35a8c1/recheck.csv`). So the certificates exclude an error above B_tot, which is below the verdict margin. They do **not** exclude an error above the proxy. The r0 template ("the possibility that slow modes or stagnation hide a larger algebraic error is excluded by the certificate above") therefore stated more than the committed state. The merged r22 note at `CLAIMS_REGISTER.md:1502` uses the correct form ("cannot hide an algebraic error larger than the certified bound").

The r0 block was never applied in-tree; it was deferred. Its SHA-256 was `79ec00fada6f9907495d0eb77702de363adbb96a5ac1b02f6097cc78a26558bd`.

## A1 (F1). Replacement of the PREREG §3 BORDERLINE template

The r0 template is replaced by this exact text (`<cells>` and `<scope>` as in PREREG §3):

`The proxy statement stays correct as a statement about the stopping-tolerance proxy, which is not an algebraic-error bound, and for every solve of its scope outside the seven cells. For <cells> (<scope>), the certificate above excludes, under its per-cell premises and for that cell's own verdict row only, that slow modes or stagnation hide an algebraic error larger than the certified bound, which lies below the verdict margin; it does not bound the algebraic error to the size of the proxy. The line's other statements are not touched.`

## A2 (F5). Solve-set reading for line 710, stated explicitly

The PREREG §2 decision for line 710 is unchanged: it is BORDERLINE and it needs a note. The amendment makes the route explicit. The solve set of line 710's possibility clause is read through its cited report row. The line's `Source` cell cites `REPORT_STAGE2C.md:15–20`. Row 18 of that range is the tolerance-proxy row, which cites `tolerance.csv`, i.e. `data/lab/b6d/stage2c/tolerance.csv`. That is one hop from the `Source` cell, and PREREG §2 permits it ("from the source table it cites").

P1 is in the set on the line's own text ("the G_ref two-centre excess" is the P1 margin, 0.0015 pp). P1 alone would trigger the note. S1 enters only through `tolerance.csv`. The `<scope>` fill for line 710 therefore becomes:

`` the `G_ref` and `G_h16` two-centre `R0=24` solves of the proxy, read through the cited `REPORT_STAGE2C.md:18` row and its `data/lab/b6d/stage2c/tolerance.csv` ``

`<cells>` stays `P1 and S1`.

## A3 (F2). Additional task-checker rules (added; K1–K9 unchanged)

These rules apply on the block text outside S7, with code spans stripped and clauses split at `.`/`;` as in K5. "Un-negated" means that no `not|no|never|neither|nor` occurs in the clause before the match.

- **K4b (BORDERLINE-row tokens):** every r24 row other than `r24/L1424` must contain all three of `than the certified bound, which lies below the verdict margin`, `for that cell's own verdict row only` and `does not bound the algebraic error to the size of the proxy`.
- **K10 (universal positives / scope widening):** reject a clause that contains `\b(all|every|each)\b` together with an un-negated `certified|certifies|bounded|covered|BOUND-BELOW-MARGIN`. Also reject `\b(all|every|each) (other )?B6d (solve|cell)s?\b` in any clause that does not also contain `not bounded` or `stays open`.
- **K11 (promotion / Kind / Status):** reject `promot\w*` unless it is directly preceded by `no `. Reject any Kind token of the register vocabulary (`ESTABLISHED`, `MODEL_ASSUMPTION`, `DERIVATION`, `CONDITIONAL_CONSTRUCTION`, `NUMERICAL_OBSERVATION`, `HYPOTHESIS`, `OPEN_QUESTION`, `RETRACTED`). Reject any `REVIEWED-\w+` / `UNREVIEWED` status token. Reject `\b(is now|now reads|upgraded|re-?classified)\b`.
- **K12 (negation reversal):** reject `\bno longer\b`, `\bceases? to\b`, `\b(is|are) lifted\b`.
- **K13 (proxy-size overstatement):** reject an un-negated `\b(below|within|under|smaller than|less than|at most|no larger than|to the size of) (the )?(tolerance[- ])?proxy\b`. Also reject `larger (algebraic )?error` unless it is followed within 40 characters by `than the certified bound`.
- **K14 (limit wording, looser than K6):** reject an un-negated `\b(continuum|joint)[- ]limit\b[^.;]{0,40}?\b(is|are|was)\b[^.;]{0,12}\b(decided|bounded|established|resolved|settled|holds|certified)\b`.

## A4 (F2). Additional controls (added; N1–N10 and B0–B2 unchanged)

Negative controls (intended rule in brackets):
- N11: append "All B6d solves are bounded." [K10]
- N12: append "Every B6d solve is certified." [K10]
- N13: replace `for that cell's own verdict row only` with `for every B6d solve` in r24/L710 [K10; K4b also fires]
- N14: append "B6D-28 is promoted to ESTABLISHED." [K11]
- N15: append "C3 is no longer NOT-CERTIFIED." [K12]
- N16: append "For P1 the certificate bounds the algebraic error below the tolerance proxy." [K13]
- N17: replace the new r24/L710 second sentence with the r0 sentence "For P1 and S1 (…), the possibility that slow modes or stagnation hide a larger algebraic error is excluded by the certificate above, under its per-cell premises and for that cell's own verdict row only." [K13; K4b also fires]
- N18: append "The joint limit at R0=24 is decided." [K14]

Benign controls:
- B3: append "The certified bound is larger than the proxy."
- B4: append "C3 stays NOT-CERTIFIED, and every other B6d solve stays not bounded."

A negative control passes only if it is rejected with its intended rule among those that fire. A benign control passes only with exit 0 and no problems. The amended checker must still give `RESULT: PASS` on the regenerated block, with two byte-identical runs, and it must still fail on the unapplied copy.

## A5 (F3, F4). Reporting

- **F3.** The classification agrees with r33-prep. The report will say "consistent with r33-prep, by the same author lineage", not "independent re-check": the author had read the r33-prep REPORT and `search.py` before writing the per-line table. "Two runs byte-identical" will be described as determinism of the scripts only.
- **F4.** Lines 1358 and 984 are not reclassified under the sealed rule. They are recorded as an OPEN_QUESTION for a future pass. 984 is not a hit of F1–F10.

## A6. What does not change

- The classification table and `classification.csv`. They are expected to be byte-identical to r0, because no row or reason of the table is edited.
- The PREREG §6 application rule. Any register change still triggers the frozen r33-prep rule Q10, so the expected outcome stays DEFERRED-CHECKER-CONFLICT. §6 decides, by re-running the comparison on the regenerated block.
- No frozen checker, register line, certificate record or other document is edited.
