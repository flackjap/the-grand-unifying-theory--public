# D1 r5 report: register B6d stages 2c and 2d, and qualify B6C-12, B6D-05, B6D-16, B6D-17 and B6D-20

**Author:** Claude (research-author role), task D1 r5, revision 1 (response to the cross-provider review of r5 r0; see §10), 2026-12-12. **Status of this report:** UNREVIEWED.
Labels: [EST] ESTABLISHED · [MA] MODEL_ASSUMPTION · [DER] DERIVATION · [CC] CONDITIONAL_CONSTRUCTION · [NUM] NUMERICAL_OBSERVATION · [HYP] HYPOTHESIS · [OQ] OPEN_QUESTION. Statements about this patch's own files are [NUM] with the command that shows them.

**Scope (N3).** All register statements concern only the in-phase S1+S1 constrained adiabatic superposition of M-FLS with only σ relaxed, the stage-2b SOR solver, the tested axisymmetric grids and two computational exterior conditions, neither of which is correct (B6D-19). The limit verdicts are for $R_0=24$ only. Nothing concerns gravity, a continuum force law, other configurations, other model classes or the foundational hypothesis.

## 1. Question and conditions (fixed before editing)

**Question.** Given the integrated stage-2c (r1) and stage-2d (r2) results, which register entries must be added or qualified? Does any entry or draft sentence say more than the evidence supports? This concerns in particular the r4 reading "B6C-12 holds only with the origin-centred condition", the two-centre FAILS verdict (B6D-16), BOUNDARY-SENSITIVE (B6D-17) and the condition-independent reading of B6D-05.

**Success conditions.** At most 20 new entries. Every pre-registered verdict, negative result and open question of both reports maps to exactly one entry (item-level crosswalk in the register, enforced by R15 from items that the checker extracts from the reports themselves; revision 1). Every new number is checked by the checker against the committed stage-2c/2d files. Notes for B6C-12, B6D-05, B6D-16, B6D-17 and B6D-20 carry the four qualifications. Existing observation text is byte-identical to r4. At least four new negative controls exit 1. The checker pass exits 0 with the status-rule hash unchanged. A draft-impact list is given. The repository checks pass.

**Failure conditions.** Any text that presents the 1.9% bound as holding or failing in the joint limit, presents a condition as correct, states B6D-05 as condition-independent, or extends a limit verdict to other $R_0$. A status promotion without a record. Any edit to existing observation text, the status rule, existing checks, OD wording, the stage-2b manifest, the drafts or frozen files. Any write outside scope.

## 2. What changed

- [NUM] 17 new entries, B6D-21 … B6D-37, all `UNREVIEWED`. Checker: `python3 -IB sim/lab/d1_register/check_register.py --brief --log data/lab/d1_register/check_pass_r5.log`, exit 0, 265 entries, `RESULT: PASS`, `status rule: hash 2bf92c72b003ecd1 matches`.
- [NUM] Observation text unchanged. The new check R14 compares the Claim, Kind, Scope and Source cells of all 248 r4 rows with `sim/lab/d1_register/r4_rows_sha256.json`. That snapshot was made from the unedited r4 register by `python3 -IB sim/lab/d1_register/make_r4_rows_sha256.py <copy of r4 register>` before any r5 edit. The log line reads `R14: 248 of 248 r4 rows unchanged in Claim, Kind, Scope and Source`. Only the Reviews/PRs cells of B6C-12, B6D-05, B6D-16, B6D-17 and B6D-20 changed (r5 flag).
- [NUM] The new value map `value_map_r5.json` checks: $x^\infty-1$ and $U$ for both conditions (1.9194/0.0303 pp tc, 1.9234/0.0951 pp or; `extrapolation.csv`, rows `X3,*,RESULT`); $|\Delta|$ = 0.0040 pp, $U_{\rm tc}+U_{\rm or}$ = 0.125 pp, ratio 0.032 (expressions over the same rows); the F1-cell value −0.2402% (`stage2c/rescore.csv`, `two,a3,G_r52,36`); the six per-grid tc−or differences (expressions over `stage2d/ladder.csv`, col `X3`). R13 verdict words are checked against the data cells: UNDECIDED, BC-CONSISTENT-LIMIT, the stage-2c NOT-EXTRAPOLABLE/BC-NOT-DETERMINED, the re-scoring PASS/FAIL/changed cells, the gate and control SUMMARY rows, and the inadmissible $X_1$/$X_2$ rows.
- [NUM] On this snapshot the r4 checker exited 1 before any r5 edit. Five review records committed after r4 (t1210-ea4361, t1211-05f578, t1211-37357c, t1211-511490, t1211-7405d0) were not accounted for. `review_mapping_r5.json` lists them under `other_records` only. It defines no artifact, maps no entry and promotes nothing. Command: the checker command above, run before the edit, printed 5 `FAIL: review records of task … are not accounted for`.
- [DER] (premises: the unchanged D1 r2 rule; no record of t1212-bd74a9 or t1212-999423 in `docs/research/review-records/`) No status changes. The ALL count line goes `133 → 173` UNREVIEWED and `155 → 265` total.
- [NUM] Revision 1 adds two checks. **R15**: `report_items` extracts 52 source items from the two reports: every data row of each §1 verdict table, every bullet of the negative-results section (2c §7, 2d §9) and every `- **[OQ]**` line. Each item must appear exactly once in the register's "Coverage crosswalk, r5". Its destination entry must exist and cite the item's line in its Source cell, and it must be named in the B6d coverage-table row. An open question must land on an `OPEN_QUESTION` entry or be labelled "answered". **R16**: in the claims of B6D-21 … B6D-37 and in the five r5 notes, every sentence containing a hold/fail/pass verdict word must be one of the 28 approved sentences in `value_map_r5.json` (`limit_sentences.approved`; I read each one against B6D-30 … B6D-32). A sentence that mentions a limit with a hold/fail word and no negation is rejected even if approved. The pass log reads `R15: 52 source items (negative=14, open=12, verdict=26), 52 crosswalk rows` and `R16: 87 sentences in 22 texts, 28 with verdict words, all approved and none affirming a limit hold/fail`.
- [NUM] Revision 1 text changes in new entries: B6D-23, B6D-25, B6D-27, B6D-29, B6D-35, B6D-36 and B6D-37 (claims and Source locators); B6D-26 (one Source locator); the r5 notes of B6D-16 and B6D-20; the B6d coverage row (pointer to the crosswalk); the r5 revision note. The r5 flag that r0 had appended to five auxiliary B6C-12 cells (r3 checked-note, r2 mapping row, r3 and r4 notes, unlabelled-artifact row) was removed. Those cells are again as in r4. R14 still reads 248 of 248 unchanged.
- [MA] Both exterior conditions remain computational choices; none is selected (B6D-19).

## 3. Coverage (stage 2c r1, stage 2d r2 → register)

[NUM, `check_pass_r5.log` line R15] The authoritative item-level table is "Coverage crosswalk, r5" in `publication/2026-12/CLAIMS_REGISTER.md`. It has one row per source item and exactly one destination each, and R15 enforces it against the items it extracts from the reports. Summary by destination (locators are report line numbers; "2C" = `REPORT_STAGE2C.md`, "2D" = `REPORT_STAGE2D.md`):

| Entry | Source items (category) |
|---|---|
| B6D-21 | 2C:23 re-scoring control (verdict) |
| B6D-22 | 2C:24–30 (a1), (a2), (a3), test (a), (b), (c), strict (c) under tc (verdict) |
| B6D-23 | 2C:31 F1 cell (verdict) |
| B6D-24 | 2C:83 negative for B6D-05 as a general statement (negative) |
| B6D-25 | 2C:21, :22 NOT-EXTRAPOLABLE, BC-NOT-DETERMINED (verdict); 2C:80 operational shortfall (negative); 2C:64, :129 joint limit and missing grids (open, answered by stage 2d) |
| B6D-26 | 2C:17 manifest comparison (verdict); 2C:81 raw-byte manifest mismatch (negative) |
| B6D-27 | 2C:15, :16, :18, :19, :20 reproduction, tolerance proxy, control, r1 re-execution (verdict); 2C:82 record-keeping, :84 no failed solve (negative) |
| B6D-28 | 2C:130–132 F1-cell gap, CRLF location / `OD-006`, algebraic-error bound (open) |
| B6D-29 | 2D:27–29 gate, control, ladder completeness; 2D:35 solve budget (verdict) |
| B6D-30 | 2D:30, :31 sub-verdicts (verdict) |
| B6D-31 | 2D:32 X3 limit verdict (verdict); 2D:225 rule does not decide (negative) |
| B6D-32 | 2D:33 BC comparison (verdict) |
| B6D-34 | 2D:34 q comparison (verdict); 2D:226, :227 failed origin order, r1 correction (negative) |
| B6D-35 | 2D:231 the O(L⁻³) origin term does not exist (negative) |
| B6D-36 | 2D:228 incomplete response, conditional orders; :229 X1/X2; :230 r0 archived-input fallback; :232 r1 fail-open analysis; :233 transient writes (negative) |
| B6D-37 | 2D:194 single-power L-step bias if N2 (open); 2D:237–242 limit at $R_0=24$, N3q, N4, N2, other $R_0$/F1 cell, tc remainder (open) |

B6D-33 (per-grid tc−or gap, 2D §4) is a descriptive observation. It is not an item of the three categories and is a premise of the r5 notes.

## 4. Qualifications of existing entries (register "Per-entry notes, r5")

- [DER] **B6C-12.** The r4 phrase "hold only with the origin-centred condition" is superseded. The stage-2b two-centre FAIL and BOUNDARY-SENSITIVE verdicts are finite-box results at the tested grids (B6D-33). In the joint $(L,h)$ limit at $R_0=24$ the conditions agree within uncertainty (B6D-32), and the 1.9% bound is UNDECIDED: it neither holds nor fails (B6D-31). Premises: B6D-30 … B6D-33.
- [DER] **B6D-05.** The failure is condition-dependent (B6D-22 … B6D-24). Neither condition is correct (B6D-19). The F1 cell ($R_0=36$) has no limit result.
- [DER] **B6D-16, B6D-17.** These are finite-box results at the tested grids. They must not be cited as a failure (or a hold) in the limit. The G_ref excess is insensitive to the tested tolerance tightening (proxy, B6D-27). That does not bound the algebraic error, which stays open (B6D-28; revision 1, R5-04).
- [DER] **B6D-20.** Partly answered; the remaining points are B6D-28 and B6D-37.

## 5. Negative controls (each exits 1; logs in `data/lab/d1_register/`)

Command prefix: `python3 -IB sim/lab/d1_register/check_register.py --brief`.

| # | Control | Flags | Log | Caught by |
|---|---|---|---|---|
| i | Entry states the X3 bound HOLDS in the joint limit | `--flip-text B6D-31 '**X3 limit verdict UNDECIDED**' '**X3 limit verdict BOUND-HOLDS-IN-LIMIT**'` | `check_r5_negcontrol_limit_holds.log` | R13 |
| ii | Entry states it FAILS in the joint limit | `--flip-text B6D-31 '**X3 limit verdict UNDECIDED**' '**X3 limit verdict BOUND-FAILS-IN-LIMIT**'` | `check_r5_negcontrol_limit_fails.log` | R13 |
| iii | Corrupted $x^\infty$ | `--corrupt B6D-30:1.9194` | `check_r5_negcontrol_xinf_corrupt.log` | R3 (1.9197 vs 1.91936851) |
| iii′ | Corrupted $U$ | `--corrupt B6D-30:0.0951` | `check_r5_negcontrol_U_corrupt.log` | R3 |
| iv | New entry promoted without a record | `--promote B6D-31 REVIEWED-CROSS-PROVIDER` | `check_r5_negcontrol_promote.log` | R11 (exceeds UNREVIEWED) |
| v | BC verdict flipped | `--flip-text B6D-32 '**BC-CONSISTENT-LIMIT**' '**BC-INCONSISTENT-LIMIT**'` | `check_r5_negcontrol_bc_flip.log` | R13 |
| vi | Corrupted F1-cell value | `--corrupt 'B6D-23:−0.2402'` | `check_r5_negcontrol_f1_corrupt.log` | R3 |
| vii | r4 observation text of B6D-16 edited | `--flip-text B6D-16 '**FAILS** (BOUND-FAILS)' '**FAILS** (BOUND-FAILS-IN-LIMIT)'` | `check_r5_negcontrol_r4text.log` | R13 and R14 |

Revision 1 controls (review findings R5-01 and R5-02):

| # | Control | Flags | Log | Caught by |
|---|---|---|---|---|
| viii | Contradictory verdict added while the required wording stays (reviewer's counterexample) | `--flip-text B6D-31 '**X3 limit verdict UNDECIDED**' '**X3 limit verdict UNDECIDED**. The bound HOLDS in the joint limit.'` | `check_r5_negcontrol_contra_holds.log` | R16 (unapproved; affirms a limit hold) |
| ix | Same, FAILS | `--flip-text B6D-31 '**X3 limit verdict UNDECIDED**' '**X3 limit verdict UNDECIDED**. The bound FAILS in the joint limit.'` | `check_r5_negcontrol_contra_fails.log` | R16 |
| x | Hold sentence added to the B6C-12 r5 note | `--flip-text B6C-12 'it neither holds nor fails, under either condition.' 'it neither holds nor fails, under either condition. Under the two-centre condition it holds.'` | `check_r5_negcontrol_note_holds.log` | R16 (unapproved) |
| xi | Required crosswalk mapping removed (gate row) | `--drop-crosswalk REPORT_STAGE2D.md:27` | `check_r5_negcontrol_drop_crosswalk.log` | R15 (mapped 0 times) |
| xii | Reviewer's counterexample: "gate and control → B6D-29" removed from the B6d coverage row | `--flip-text B6d 'gate and control → B6D-29, ' ''` | `check_r5_negcontrol_drop_covrow.log` | R15 (B6D-29 not named in the coverage row) |
| xiii | Open question mapping removed (2D §6.3 `[OQ]`) | `--drop-crosswalk REPORT_STAGE2D.md:194` | `check_r5_negcontrol_drop_oq.log` | R15 |

[NUM] All fourteen controls (i–vii above and viii–xiii) exited 1. The pass run exited 0. All of them were re-run with the final revision-1 checker and register, using the scratch runner `data/lab/scratch/run_controls.sh`, which writes the logs listed above and is not integrated. The commands are the flags shown, appended to the prefix, with `--log data/lab/d1_register/<log>`.

## 6. Draft-impact list (the drafts are not edited)

[DER, premises: the r5 notes of §4. Each listed sentence cites B6C-12, B6D-05, B6D-16 or B6D-17 in a way that r5 qualifies. Located with `grep -n "B6C-12\|B6D-05\|B6D-16\|B6D-17"` on both drafts.]

| Locator | Present reading | Proposed replacement wording |
|---|---|---|
| `publication/2026-12/TECHNICAL_REPORT.md:250` | "…this pass does not survive converged solves on the six-grid retest set (see B6D-05)." It does not name the exterior condition, although the two-centre re-scoring passes (revision 1, R5-03). | "…this pass does not survive converged solves with the origin-centred exterior condition on the six-grid retest set (see B6D-05). Re-scored with the two-centre condition, the same retest passes, including that cell (−0.2402% against 2%; B6D-22, B6D-23). The failure is therefore condition-dependent (B6D-24), and neither condition is selected as correct (B6D-19)." |
| `publication/2026-12/TECHNICAL_REPORT.md:296` | "Open in the register, answered on these grids only by unregistered stage 2b: whether the B6C-12 bounds survive a two-centre exterior condition…" | "Registered since D1 r5: on the tested finite grids the two-centre condition exceeds the $X_3$ bound in two cells at $R_0=24$ (B6D-16), and the difference between the conditions shrinks with the box (B6D-33). In the joint $(L,h)$ limit at $R_0=24$ the conditions agree and the bound is undecided (B6D-31, B6D-32). Still open: deciding the bound at $R_0=24$, and any limit at $R_0=30$, $36$ (B6D-37)." |
| `publication/2026-12/TECHNICAL_REPORT.md:330` (U4-21) | "…under the two-centre condition the 1.9% bound has 2 counterexample cells (§4.6)" | "…under the two-centre condition the 1.9% bound has 2 counterexample cells on the tested finite grids (§4.6). In the joint $(L,h)$ limit at $R_0=24$ it is undecided under both conditions (B6D-31)." |
| `publication/2026-12/TECHNICAL_REPORT.md:281` | "the B6c tests were not re-scored under the two-centre condition" | "Under the two-centre condition the B6c tests were re-scored in stage 2c: all pass on the six-grid set, and the F1 cell gives $X_1-1=-0.2402\%$ (B6D-22, B6D-23). The origin-centred failures are therefore condition-dependent (B6D-24); neither condition is correct (B6D-19)." |
| `publication/2026-12/TECHNICAL_REPORT.md:288` | "…so only the origin-centred version of the 1.9% bound holds on all four grids." | Keep the finite-grid numbers, then add: "These are finite-box results at the tested grids. In the joint $(L,h)$ limit at $R_0=24$ the two conditions give consistent limits (BC-CONSISTENT-LIMIT, $|\Delta|=0.0040$ pp, ratio 0.032), and the 1.9% bound is undecided: $1.9194\pm0.0303$ pp (two-centre) and $1.9234\pm0.0951$ pp (origin-centred), both intervals containing 1.9% (B6D-30 … B6D-32)." |
| `publication/2026-12/TECHNICAL_REPORT.md:290` | "the stage-2b statements stay unregistered … must carry the origin-centred qualification" | "The stage-2b, 2c and 2d statements are registered (B6D-13 … B6D-37, UNREVIEWED). An article sentence citing B6C-12 must say that it is a finite-grid statement with the origin-centred condition and that the 1.9% bound is undecided in the joint limit at $R_0=24$." |
| `publication/2026-12/TECHNICAL_REPORT.md:287` | §4.6 proposed wording (origin-centred, finite grids) | Append: "In the joint $(L,h)$ limit at $R_0=24$ the $X_3$ bound is undecided under both exterior conditions, which agree within uncertainty (B6D-31, B6D-32). No limit result exists at $R_0=30$ or $36$." |
| `publication/2026-12/TECHNICAL_REPORT.md:332` (U4-23) | "test (a) was not re-scored there" | "test (a) was re-scored there in stage 2c and passes under the two-centre condition (B6D-22, B6D-23); the failure is condition-dependent (B6D-24)." |
| `publication/2026-12/TECHNICAL_REPORT.md:459` | "under the two-centre … bound … FAILS (BOUND-FAILS)…" | Add after the sentence: "This is a finite-box result at the tested grids; in the joint $(L,h)$ limit at $R_0=24$ the bound is UNDECIDED under both conditions (B6D-31)." |
| `publication/2026-12/TECHNICAL_REPORT.md:460` | BOUNDARY-SENSITIVE, 36 of 36 | Add: "The $X_3$ difference between the conditions shrinks with the box (0.3830 → 0.0773 pp at $h=0.16$ for $s=1\to1.5$, B6D-33), and the joint-limit estimates at $R_0=24$ agree (B6D-32). The sensitivity is a finite-box effect at the tested grids." |
| `publication/2026-12/TECHNICAL_REPORT.md:465` | "the 1.9% bound of B6C-12 is not robust to the choice between two computational exterior conditions" | "on the tested finite grids, the 1.9% bound of B6C-12 is not robust to the choice between two computational exterior conditions. In the joint $(L,h)$ limit at $R_0=24$ the conditions agree and the bound is undecided (B6D-31, B6D-32). This concerns neither a stationary two-body force law nor the correctness of either condition." |
| `publication/2026-12/TECHNICAL_REPORT.md:474` | Stage-2a test (a) FAIL, no condition caveat beyond the heading | Add: "Under the two-centre condition the same cell passes (−0.2402%); the failure is condition-dependent (B6D-24)." |
| `publication/2026-12/TECHNICAL_REPORT.md:548` (U7-2) | "Scope of the stage-2b failure: non-robustness to the exterior condition, not a failed force law." | "Scope of the stage-2b failure: non-robustness to the exterior condition on the tested finite grids, a finite-box result. In the joint $(L,h)$ limit at $R_0=24$ the conditions agree (B6D-32). It is not a failed force law." |
| `publication/2026-12/TECHNICAL_REPORT.md:571` (U7-20) | "$X_3$ bound fails under the two-centre condition" | "$X_3$ bound exceeded on two finite grids under the two-centre condition; undecided in the joint limit at $R_0=24$ under both conditions (B6D-31)." |
| `publication/2026-12/TECHNICAL_REPORT.md:572` (U7-21) | Boundary sensitivity | Add: "finite-box at the tested grids; joint-limit estimates of $X_3$ at $R_0=24$ consistent (B6D-32)." |
| `publication/2026-12/TECHNICAL_REPORT.md:589` (U7-38) | "the two-centre values of U7-15 were not re-scored" | "under the two-centre condition the re-scored cell passes (B6D-23); the failure is condition-dependent (B6D-24)." |
| `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md:65` | "The third bound … fails … So, of the two exterior conditions tested, the combined three-bound result of B6C-12 held with the origin-centred Robin condition and failed with the two-centre condition…" | "On the tested grids the third bound is exceeded narrowly with the two-centre choice (1.9015% and 1.9263% against 1.9%). But that difference between the two choices shrinks as the box grows. When the results are extrapolated to an infinitely fine grid in an infinitely large box at the shortest separation, both choices give the same answer within its uncertainty, about 1.92% ± 0.03–0.10%. That is too close to 1.9% to say whether the bound holds or fails there [reg-unrev: B6D-31, B6D-32]. Neither choice is the correct one [reg-unrev: B6D-19]. B6C-12 should be quoted as a finite-grid result with the origin-centred condition, undecided in that limit." |
| `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md:91` | "So does the finding that, of the two exterior conditions tested, the combined three-bound result held with the origin-centred Robin condition and failed narrowly with the two-centre condition [reg: B6C-12] [reg-unrev: B6D-16, B6D-17] …" (revision 1, R5-03: r0 wrongly called this match unrelated) | "So does the finding that, on the tested finite grids, the combined three-bound result held with the origin-centred Robin condition and failed narrowly with the two-centre condition. When the results at the shortest separation are extrapolated to an infinitely fine grid in an infinitely large box, the two conditions agree, and the third bound is undecided: it is neither shown to hold nor shown to fail [reg: B6C-12] [reg-unrev: B6D-16, B6D-17, B6D-31, B6D-32] [UNREVIEWED – not eligible for release text]." |
| `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md:121` | "the boundary dependence of the two-body bounds rest on entries that are not yet cross-provider reviewed" | Keep, and change "the boundary dependence of the two-body bounds" to "the finite-box boundary dependence of the two-body bounds and the undecided limit (B6D-31, B6D-32)". |

Sentences that need no change, and why:
- `TECHNICAL_REPORT.md:244`, `:247`, `:254`, `:255`, `:266`, `:267`, `:311`, `:320`: they state the origin-centred finite-grid B6C-12 content or its provenance, which r5 does not change. `:254` already says that the conditioning clause omits the exterior condition and points to §4.6, which is listed above.
- `TECHNICAL_REPORT.md:268`: it opens with "Negative result, origin-centred condition", so the failure is already scoped to that condition and to the finite retest grids. Optional: add "(condition-dependent, B6D-24)". (`:250` was in this list in r0 and is now a replacement row above.)
- `POPULAR_SCIENCE_ARTICLE.md:63`: it quotes B6C-12 with the origin-centred condition and the sampled separations, a finite-grid statement. It is correct as far as it goes; the limit caveat belongs to `:65` above.

## 7. Model-assumptions register (assessed model; no new model introduced)

| Layer | Content | Role | Source |
|---|---|---|---|
| Physical ontology | M-FLS fields $(\sigma,\psi)$, massless σ, $\sigma(\infty)=1$ | `IMPOSED` | `REPORT_STAGE2D.md` §8 |
| Mathematical model | Static σ equation with ψ frozen to the in-phase S1+S1 superposition; not a stationary two-body solution | `IMPOSED` (ansatz) | as above |
| Discretization | Axisymmetric FD grids of stages 2b–2d | `COMPUTATIONAL` | as above |
| Regulator / cutoff | Finite box; analytic two-monopole tail in $F_{\rm corr}$ | `COMPUTATIONAL` | as above |
| Boundary conditions | Origin-centred and two-centre Robin; neither correct | `COMPUTATIONAL` | B6D-19 |
| Other numerical choices | SOR stopping rule (algebraic error not rigorously bounded), frozen power-law extrapolation and linear $U$ | `COMPUTATIONAL` | `REPORT_STAGE2C.md` §11 |
| Derivation premises | N2, N3q, N4 open; P7 and N1 superseded | `UNKNOWN` / superseded | `REPORT_STAGE2D.md` §6.3 |
| Excitation ladder | X1 established under ansatz; X2–X5 not established | mixed | neutrality §4.1 |
| Scope sentence (N3) | "For the constrained in-phase S1+S1 configuration of M-FLS with only σ relaxed, these two computational exterior conditions, this solver and the frozen extrapolation rule; limit verdicts at $R_0=24$ only." | | |

## 8. Repository checks

Revision 1 re-ran all three on a fresh `rsync` copy of the final revision-1 workspace (code, data, register and logs; excluding `data/lab/scratch` and `.lab`) in `$LAB_SCRATCH/repo_copy`, so no build product touched the workspace. Only this Markdown section was edited afterwards. The summary lines are the same as in r0.
- [NUM] `make verify`: exit 0, "SUMMARY: 30 passed, 0 failed".
- [NUM] `make replay-check`: exit 0, "REPLAY REGRESSION CHECKS: 82 passed, 0 failed"; "BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed". The "81 passed, 1 failed" line belongs to the deliberate corruption self-test.
- [NUM] `make stage0-verify` (with `/opt/homebrew/bin` first on PATH): exit 0, VERIFIED OK at both optimization levels.

## 9. Open points

- [OQ] Promoting B6D-21 … B6D-37 needs a committed accepting record of the exact cited revisions (stage-2c r1, stage-2d r2) and a later D1 revision.
- [OQ] Mapping the dispositions of t1210-ea4361 and t1211-05f578 (records with review text) to register entries, if any concern the register, is left to a later D1 revision.
- [OQ] The mappings in §3 are the author's coverage judgement and are open to review.
- [OQ] Draft-impact proposals are wording proposals only. The drafts are edited by their own tasks.
- [OQ] R16's approved-sentence list is a closed list. A later D1 revision that rewords B6D-21 … B6D-37 or the r5 notes must re-approve the changed sentences explicitly. That is intended, but it means R16 checks consistency with a human-read list, not the meaning of the prose.

## 10. Revision 1: response to the r5 review (reviewer codex, verdict revise)

| Finding | Response |
|---|---|
| R5-01 (major): R13 accepted a contradictory limit verdict beside the required wording | **Fixed.** New R16 (`check_limit_sentences`). The reviewer's counterexample and its FAILS twin now exit 1 (controls viii, ix), and so does a hold sentence added to the B6C-12 note (x). R13 is unchanged. |
| R5-02 (major): coverage not enforced; re-execution PASS unqualified; 2D:194 open question and the 2D §9 archived-input fallback unmapped | **Fixed.** New R15 (`report_items`, `check_crosswalk`) and the register table "Coverage crosswalk, r5" (52 items, each mapped once). The reviewer's removal of "gate and control → B6D-29" now exits 1 (xii), as do removing a crosswalk row (xi) and an open-question row (xiii). B6D-27 now reads "PASS for the executed subset only", with the S125_H20 ladder and G_h16 tolerance solves NOT-RUN in r1. B6D-37 carries 2D:194, and B6D-36 carries 2D:228 and 2D:230. |
| R5-03 (major): draft-impact list missed article :91 and technical report :250 | **Fixed.** Replacement rows for both in §6. The r0 claim that :91 was unrelated was wrong. Three further B6C-12/B6D-16/B6D-17 citations found on re-reading, `TECHNICAL_REPORT.md:296`, `:330` and `:548`, also get rows. `:268` keeps its no-change rationale. |
| R5-04 (major): fifth-order claim too strong; tolerance insensitivity treated as ruling out an algebraic-error artefact | **Fixed.** B6D-35 now says $O(L^{-5})$ "is an upper order: no nonzero fifth-order coefficient is derived". It names the continuum Robin form, exterior harmonicity with neglected tails (T), P1/P2/P6, and for the stress step P8 and a regular, even scaled harmonic response. The r5 notes of B6D-16 and B6D-20 now report only insensitivity to the tested tightening and leave the algebraic error open (B6D-28). B6D-27 states the SOR stagnation and slow-mode caveat of 2C §3. |
| R5-05 (minor): B6D-23 called the boundary dependence unmeasured; auxiliary B6C-12 flags | **Fixed.** B6D-23 keeps both finite-grid values and names the unmeasured quantity: how the gap depends on box size at that cell (B6D-28). The five auxiliary flags are removed. The qualification sits in the main-table Reviews/PRs cell and the r5 note only. |
