# Can §10.4 cite the four reproduction records?

**DERIVATION · scope of every entry below.** Applying [the sealed decision order](PROTOCOL.md) to the retained evidence gives one full confirmation. Every available execution score agrees with its record, subject to the G6 log limitation. Three families fail the separate requirement that the test bind every claim-bearing field of each cited register entry. “VERDICT-NOT-SUPPORTED” here concerns use of the reproduction verdict for the full entry. It does not imply an observed change in a scientific verdict.

**MODEL_ASSUMPTION · N3 throughout, including the tables and proposed wording.** Each comparison concerns only the archived finite outputs and named executions in that family's `toolchain.txt` context (arm64 Mac, Apple clang 21, Python 3.14.8 for the recorded reruns). The B1 archive has a different recorded Python version. No inference about physical accuracy, stability, continuum limits, portability, other models, or the Dynamic-Space Hypothesis. No review promotion or owner decision.

| Family | DERIVATION under protocol | Premise and proposed use in §10.4 |
|---|---|---|
| G1/G2 | VERDICT-NOT-SUPPORTED | E3 leaves quoted diagnostics free. Cite agreement of verdicts, rule tallies and bracket certificates. Identify separately the diagnostic strings that happened to agree. |
| G7-2d | CONFIRMED | P4 binds both estimates, uncertainties and the decision. Cite reproduction of UNDECIDED for the two conditions at $R_0=24$ only. |
| G6 | VERDICT-NOT-SUPPORTED | P3 restricts FT to four grids. Cite log consistency for generated TEST 2 controls and selected rows on those grids. Keep the smaller-box failures outside that statement. |
| G5 | VERDICT-NOT-SUPPORTED | R3 leaves the quoted peak and rounding changes descriptive. Cite C/D verdict fields and threshold checks, with no verdict movement observed. |

## Evidence and procedure

**MODEL_ASSUMPTION · procedure, self-attested.** I wrote and hashed the nonempty protocol before opening target reports or verdicts. An initial failed shell redirection produced an empty file and empty-file hash, replaced before evaluation as disclosed in the seal. Within each family I read the rules and amendments, inspected the retained data, then consulted verdicts and reports. I reviewed the families in the listed order, building and testing the common implementation in that order after evidence inspection. No original comparator was imported, copied or executed. Some checksum lists cover tool source files, which were hashed as bytes. No optional solver runs. All authors' timing statements, including mine, are self-attested.

**NUMERICAL_OBSERVATION · command for every observation below and in the attached logs**, from repository root

```sh
sh sim/lab/xaudit_reexec_t1221-9da2ce/run.sh
```

**DERIVATION · evidence key.** In [the data directory](../../../data/lab/xaudit_reexec_t1221-9da2ce/), `rescore_*.txt` records measurements, digests and reconciliation. `field_map.csv` gives the full 22-entry map, including line pointers into the register and both drafts under `publication/2026-12/`. Its field classifications and `findings.csv` are manual derivations from the rules and those entries, encoded in the script. `verdicts.csv` applies the precedence rule to this snapshot after reconciliation. The comparator stops on unexpected evidence or a changed score, so it cannot silently affirm a different snapshot. No external physics or literature premise enters this file-comparison question.

**NUMERICAL_OBSERVATION · integrity.** All four re-execution preregistrations and both amendments match their receipts. The G5 amendment receipt is in the data directory. The ordinary before/after manifests match bytewise (37, 61, 54 and 15 entries respectively), as do the G1 intermediate and G5 frozen-file comparisons. All listed top-level rerun checksums verify, including G5 after reconstruction. The archived stage-2d list verifies. The inner B4k lists verify for retained files only. Their explicitly uncommitted scratch exports, eigensolver files and synthetic controls are unavailable for rehashing. Listed export digests agree across each pair. See logs for individual names. Hash equality cannot establish when the bytes were produced.

## G1/G2 · t1219-d21a87

**NUMERICAL_OBSERVATION · E1–E6, REPORT §§4–5, rescore_G1_G2.** Both steps give REPRODUCED-WITHIN-TOLERANCE. All four 3a and five 3b file byte flags agree with the logs. Only 3a checks and 3b dual tolerance are byte-identical. No binding difference in either step, including the 14 and 15 binding summary lines. Rule (a) gives four FAIL and one PASS, then one FAIL and two PASS. Outside timing, the differing 3b checks value and the secondary summary suffix concern the same scratch hash. The original summary log reports zero information differences because it dropped the suffix. REPORT §4.2 discloses that omission and supplies the difference. The independent mask retains it. No changed dgeev result cell.

**DERIVATION · B4K-06–11.** E2 binds certification, rule outcomes, dual readings and bracket endpoints/signs, including the originally post hoc B4K-08 brackets. It binds the result of the nonzero check, while E3 leaves the sign of $S$ in information fields. Even a redundant field can be nonbinding. For example, the step-1 reading is checked through check outcomes despite the status of `step1rule_minK_ok`. E3 also leaves the explicit inertia/nonsingularity diagnostics, observed conjugacy, positive-real counts, minK differences and B4K-11 magnitude and factor outside the decision. In particular, a changed `dgeev_mag` alone would leave the bracket certificate intact. The original command-level wording stays host-limited. The timing exclusions for pilot and bracket decisions do not supply a cited numerical claim here.

## G7-2d · t1219-df340f

**NUMERICAL_OBSERVATION · P3–P7, REPORT §§0–6, rescore_G7-2d.** Nine successful phases, gate PASS and identical job multiset. All nine per-file scores agree. Ladder, extrapolation, control and derivation are byte-identical. Only exclusions differ elsewhere. The timing log counts 80 differing cells plus one whole-file exclusion marker. The summary reproduces offsets and uncertainties in percentage points of $1.9194$ with $0.0303$ and $1.9234$ with $0.0951$, both UNDECIDED. The BC comparison also agrees. Governing score REPRODUCED-WITHIN-TOLERANCE.

**DERIVATION · B6D-31.** The two displayed uncertainty ranges each contain 1.9. The registered summary prefixes and extrapolation cells bind the relevant decision and its inputs. The separate quadrature check and descriptive summary lines cannot replace or override those fields. The report stays within its host and driver scope. Keep the stage-specific result separate from the other part of the combined G7 row. No judgement on that other execution.

## G6 · t1220-930aba

**NUMERICAL_OBSERVATION · P3–P6, A1, REPORT §§1–3 and 7, rescore_G6.** No retained raw rerun pairs. The three B1 file logs show unequal bytes and zero binding differences. The report attributes this to line endings. Reference line counts reconcile when the terminal empty split is included. The four grid logs have zero binding differences and differing-line counts equal to their respective counts of ROW records. B1 and each grid therefore score REPRODUCED-WITHIN-TOLERANCE on receipts. The selected 16 force and 36 verdict rows score REPRODUCED-BYTE-IDENTICAL on receipts. Run caps, projections and control outcomes are consistent with those decisions. A1-b reports zero changes in the three cited configuration columns in a separate run.

**DERIVATION · B1-02–10, B1-19 and B6C-12.** All fields of the three generated B1 tables bind, including both energy denominators and endpoint versus excursion. The historical rounded samples in `original.txt` remain inputs. The grid RAW records bind geometry independently of the information-only configs check. FT binds the four named grids' force ratios and tests under the capped origin-centred setup. However, register line 529 also states test (c) failures at 36 on G_r52 and G_z60. P3 explicitly puts other grids' rows in information only and reuses their raw inputs. This is decisive even if the draft sentence at technical report line 389 quotes only the positive subset. The sealed rule operates on a draft-cited entry. This coverage failure precedes LOGS-ONLY. The G6 report limits its conclusion to named commands on this host. Spell out “selected rows” when citing it.

**DERIVATION · amendment scope.** A1 is a separate dated file despite the original append instruction. It explicitly postdates output and adds inventory, configuration and control information. The second run and added mantissa control do not change P4. The receipt counts cannot independently establish which individual cells changed or prove the reported line-ending explanation.

## G5 · t1220-b1229c lineage, governing redo t1220-663391

**NUMERICAL_OBSERVATION · PREREG §§2–4, amendment, REPORT §§9–12, rescore_G5.** Reconstruction verifies 71 earlier file lengths and hashes. The remaining disposition is KEPT-AMENDED for the report, whose old bytes are not asserted equal. The auxiliary whole-revision manifest differs at exactly the seven disclosed paths in `manifest_r3_check.txt`. These include the label validator, controls and report. Archive and frozen manifest equality is a separate check. The consolidated comparison receipts cover A–D, while the standalone verdict CSV covers A/B. Both pairs score G5-CLOSED-VERDICT-FIELDS, with only C/D governing.

**NUMERICAL_OBSERVATION · finite spectra.** Every run matches all six R1 fields in all 12 cells. No movement, no R2 failure or threshold crossing. R3 main `max_re` matches are 46/48 in C and 38/48 in D. Supplementary matches are 12/12 and 11/12. The recorded 16-row zero-cluster counts use main settings only. H12 fails at $(0.70,1)$ in A, B and D, while C passes. This structural prediction is outside the label. **Post hoc** comparison finds the same main maximum $1.320615\times10^{-7}$ at $(0.30,0,0.1,60)$ in the archive and all four runs, with matching verdict-table maxima.

**DERIVATION · B4S-01–03 and 14.** R1 binds strict and tolerance flags and both classifications. R2 binds inertia, noncluster comparisons and the threshold. For a numeric archive string $a$ the comparator uses $|b-a|\le u/2+10^{-8}|a|$, taking the last printed unit $u$ for the finest minK from its archive spectrum row. R2d permits a changed subthreshold peak. R3 describes the exact strings central to B4S-03 and the context differences of B4S-14. A possible future movement remains a hypothesis. The host-limited closing label covers the verdict fields. It cannot certify the complete archived driver, reused C3/C4 controls or exact spectrum.

**DERIVATION · lineage.** REPORT §§9–12 disclose a post hoc A/B label mapping and input validation changes. The separately hashed amendment specifies the same mapping before C/D by author attestation, concurrent load and C/D precedence. The report discloses a foreground harness handoff during the final chunk and later data consolidation. The chunk records show completion. The supporting pinned B execution is distinct from historical r2. No owner disposition of historical scope issues is inferred.

**OPEN_QUESTION · all four records.** No undisclosed post-output change to a governing criterion was identified in the available rules, discrepancies, amendments and disclosures. Independent chronology and unretained intermediate states cannot be recovered from this snapshot.

### Model assumptions register — conditional file comparison

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | No substrate evaluated | NOT APPLICABLE | Audit protocol |
| Mathematical model | MODEL_ASSUMPTION. Compare recorded outputs under the original field rules | IMPOSED | E2–4, P3–5, G5 §3 |
| Discretization | MODEL_ASSUMPTION. Fixed archived finite settings only | COMPUTATIONAL | Linked field map and source headers |
| Regulator / cutoff | MODEL_ASSUMPTION. Original resolution and finite boxes held fixed | COMPUTATIONAL | Family preregistrations |
| Boundary conditions | MODEL_ASSUMPTION. Retain recorded box, boundary controls and condition labels | COMPUTATIONAL | B1 summary, raw GRID, stage-2d ladder |
| Other numerical choices | MODEL_ASSUMPTION. Original toolchains, text comparisons, decimal arithmetic for G5, no new simulation or seed | COMPUTATIONAL | Toolchain receipts and audit.py |
| Excitation ladder | X0 no new ansatz. X1, X2, X3, X4, X5 each outside the comparison | NOT APPLICABLE | Audit protocol |
| Geometric facets | Dimension, topology, adjacency, coordinates, background metric, causal/Lorentz structure, effective metric, operational distances, curvature and clocks each outside this audit | NOT APPLICABLE | Audit protocol |
| Result type | CONDITIONAL_CONSTRUCTION. Evidence audit given the recorded rules | DERIVED | Verdict table |
| Scope sentence (N3) | DERIVATION. Results hold for these finite file comparisons on the documented execution contexts only | DERIVED | Above evidence |
