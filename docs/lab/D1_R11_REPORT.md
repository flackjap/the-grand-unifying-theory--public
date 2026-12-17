# D1 r11 / D2 r17 report: B6d stage-2c/2d cross-provider verification verdicts mapped; draft wording corrected

- **Task:** D1 r11 with D2 r17 (correction only, size-bounded, pre-registered, no new computation), 2026-12-17. Author: Claude (research-author role). Cross-provider reviewer of the earlier attempt t1217-27cbc0: Codex (reject; findings closed in §0). Reviewer of this attempt: Antigravity (pending).
- **Source of record (cited VER):** `research/track-b/B6d-two-body-solver-control/xverify-stage2cd-t1217-ccc35d/VERIFICATION.md`, with its score table `data/lab/b6d/xverify_stage2cd_t1217-ccc35d/verdicts.csv` (cited VCSV). Task t1217-ccc35d, PR #104. Neither file was edited.
- **Pre-registration:** `data/lab/d1_register/r11/PREREG_R11.md`, SHA-256 `f55f6b0b16300645577728bbd7a4493c3e6ed359cb450d01517aa511389a8054` in `PREREG_R11.sha256`. **Timing is self-attested** (`[MODEL_ASSUMPTION]`, lab process). The workspace has no Git history. The order was: (1) generate `sim/lab/d1_register/r10_status_baseline.json` from the unedited register (SHA-256 `21f6a45b…abca`, 297 rows); (2) write and hash the prereg; (3) edit the drafts and the register. The prereg is not edited afterwards. Deviations from it are listed in §6.

## 0. Continuation record (2026-12-17): finishing t1217-27cbc0

This attempt continues from the rejected attempt t1217-27cbc0, whose last patch was already applied in the workspace. The reviewer (Codex, cross-provider) found the verdict mapping and the main correction supported. It rejected the attempt for writes outside the task scope (R1) and two content findings (R2, R3). Changes made by this attempt are pre-registered in the dated addenda `data/lab/d1_register/r11/PREREG_R11_ADDENDUM_1.md` (SHA-256 `e60a92a6…47b1`) and `PREREG_R11_ADDENDUM_2.md`, each with its own `.sha256`. `PREREG_R11.md` is unchanged, and its digest still verifies.

### 0.1 Scope-deviation record for the inherited patch (dated 2026-12-17)

`[NUMERICAL_OBSERVATION]` (`find . -newermt '2026-12-17 11:12' -type f`, excluding `data/lab/scratch/` and `.lab/`) The applied inherited patch has 25 files. All are inside the task's `scope_paths`: the 3 drafts; this report; 6 files under `sim/lab/d1_register/`; 15 files under `data/lab/d1_register/r11/`. No inherited file had to be dropped or relocated.

| Inherited path or side effect | In `scope_paths`? | Disposition |
|---|---|---|
| `publication/2026-12/{CLAIMS_REGISTER,TECHNICAL_REPORT,POPULAR_SCIENCE_ARTICLE}.md` | yes | kept; corrected further (A1, A2) |
| `docs/lab/D1_R11_REPORT.md` | yes | kept; this record added |
| `sim/lab/d1_register/{check_register.py, make_r10_status_baseline.py, r10_status_baseline.json, review_mapping_r11.json, value_map_r11.json, run_r11_negcontrols.py}` | yes | kept; additive changes listed in §0.3 |
| `data/lab/d1_register/r11/*` (prereg, sha256, 13 logs) | yes | kept; `check_pass_r11.log` regenerated on the final tree |
| `sim/lab/d2_report/__pycache__/` (side effect of the earlier run, not a patch file) | **no** | absent from this workspace (`find . -name __pycache__` outside scratch finds nothing); not recreated |
| `sim/verify_regressions` (build product of the earlier run, not a patch file) | **no** | absent from this workspace; not recreated |

`[MODEL_ASSUMPTION]` (lab process) The reviewer counted 26 patch files. This workspace has 25 files newer than the baseline tree, and it has no Git history that could identify a 26th. If the 26th was one of the two side effects above, it is dropped. The two out-of-scope writes of t1217-27cbc0 happened during that attempt's execution. Deleting them later does not undo them. They are recorded here as a **governance failure of the earlier attempt, for owner disposition** (finding R1). In this attempt every Python call uses `python3 -IB`. The section checkers run on scratch copies of the tree (`run_r11_a1_section_checkers.py`), and the three make targets run on a copy in `data/lab/scratch/tree_final/`. No build product or cache was written into the working tree (§0.4).

### 0.2 Dispositions of the t1217-27cbc0 review findings

| Finding | Disposition | Where |
|---|---|---|
| R1 (critical): writes outside scope during execution | Accepted. Recorded as a governance failure for owner disposition (§0.1). This attempt keeps all Python caches and builds in scratch, and the patch contains only `scope_paths` files. | §0.1, §0.4 |
| R2 (major): "+0.040% … rounded to three decimals" mischaracterizes a double rounding | Accepted. `[DERIVATION]` (premise VER:200, $X_3-1=3.947668\times10^{-4}$, i.e. 0.03947668%) Rounding directly to three decimals gives +0.039%. Rounding first to four decimals (+0.0395%, TR §4.5) and then to three gives +0.040%. The §7.3 sentence now calls +0.040% the stage-2b report's double-rounded rendering, "not a direct three-decimal rounding of the underlying value". The historical token stays, because the `check_section7.py` value map binds it. No new number enters the draft; +0.039% appears only in this report. R34 forbids the old explanation, and P1 requires the new one (NC13). | §4 row 2; A1 |
| R3 (minor): B6D-35 note omits premises named at VER:126–128 | Accepted. The r11/B6D-35 note adds the mixed $h^aL^{-b}$ terms of the first-order one-sided Robin stencil and $L_r=L_\rho-h$ (P5, VER:126). It adds $V\ge0$, $\kappa\ge c_{\min}L^{-1}>0$ and axisymmetry, besides fixed aspect ratio and $L_z>R/2$ (VER:127). It records the scattering bound $w=e-E=O(QR^2L^{-5})$ and $e\vert_{\partial\Omega}=O(QL^{-3})$ as consequences of those conditions, not as separate premises. It states the midplane-stress replacement with an $O(RL^{-5})$ no-log remainder (VER:128). R33 requires all of these (NC12). The claim cell is unchanged. | §4 row 12; A2 |

### 0.3 Changes made by this attempt (before/after)

| # | Location | Before (inherited) | After |
|---|---|---|---|
| A1 | TR §7.3 bullet | "+0.040% ($X_3$), rounded to three decimals as in the stage-2b report (§4.5 gives four)." | "+0.040% ($X_3$), as rendered in the stage-2b report. That $X_3$ value is a double rounding: the stage-2b report rounds the underlying value first to the four decimals given in §4.5 and then rounds that rendering again, so it is not a direct three-decimal rounding of the underlying value (as noted by the cross-provider verification)." |
| A2 | Register r11/B6D-35 note | "…; P5 ($h$-step taken first); coercivity and the scattering bound $w=e-E=O(L^{-5})$; fixed aspect ratio and $L_z>R/2$; inner-region stress matching." | "…; P5 ($h$-step taken first), which includes assuming that the $h$-extrapolation removes the mixed $h^aL^{-b}$ terms of the solver's first-order one-sided Robin stencil, with $L_r=L_\rho-h$ (VER:126); coercivity and the scattering bound $w=e-E=O(L^{-5})$, where the coercivity and geometry conditions are $V\ge0$, $\kappa\ge c_{\min}L^{-1}>0$, fixed aspect ratio and $L_z>R/2$, and axisymmetry, which the verifier says hold automatically for M-FLS and the tested boxes (VER:127); the scattering bound, in the verifier's form $w=e-E=O(QR^2L^{-5})$, and $e\vert_{\partial\Omega}=O(QL^{-3})$ in weighted $L^2$ are consequences of these conditions, not separate premises; inner-region stress matching (midplane stress, replacing $\partial_\rho\sigma_\infty$ by $2C'/\rho^2$ with a remainder $O(RL^{-5})$ without a logarithm, VER:128)." |
| A3 | `check_register.py` | — | new in-memory flag `--r11-r34-sources TR ART` (positive control only); no existing rule touched |
| A4 | `value_map_r11.json` | P1 requires 12 phrases; 5 forbidden patterns | P1 additionally requires "That $X_3$ value is a double rounding" and "not a direct three-decimal rounding of the underlying value"; forbidden pattern `rounded to three decimals as in the stage-2b report` added |
| A5 | `review_mapping_r11.json` r11/B6D-35 | 12 required phrases | 10 more required phrases (A2 content) |
| A6 | `run_r11_negcontrols.py` NC9 | searched "; P5 ($h$-step taken first);" | searches "; P5 ($h$-step taken first), which includes" (follows the A2 text); expected failure unchanged |
| A7 | new: `make_r11_precorrection.py`, `run_r11_addendum1_controls.py`, `run_r11_a1_section_checkers.py`; `r11/PREREG_R11_ADDENDUM_{1,2}.md` + `.sha256`, `r11/check_r11a1_*.log` (5), `r11/section_checkers_a1.log`, `r11/SHA256SUMS.txt` | — | see §0.4 |

The first A1 wording (addendum 1) contained "The +0.040% is a double rounding" and the locator "(VERIFICATION.md:200 …)". The out-of-scope D2 r6 checker's NT6 rule counted both as new unregistered numbers. Addendum 2 removes both numeric tokens from the draft sentence, with the same content. No checker was changed.

### 0.4 Checks of this attempt

| Command | Result |
|---|---|
| `python3 -IB sim/lab/d1_register/make_r11_precorrection.py` | `RECONSTRUCTION: BYTE-EXACT`. Reversing every r11 draft edit reproduces the pre-edit SHA-256 recorded in `PREREG_R11.md` for both the TR (`9a0a8664…10ac`) and the article (`90b35d81…5166`). The before texts of §4 below are therefore exact. |
| `python3 -IB sim/lab/d1_register/run_r11_addendum1_controls.py` | `ALL 5 ADDENDUM-1 CONTROLS BEHAVED AS REQUIRED: YES`. **PC1 (positive control):** the R34 rule run on the byte-exact pre-correction drafts exits 1 with 44 R34 problems, among them "says 'not re-scored'" at TR lines 468, 469, 688, 775, 803 and 804, and "says '1.5-fold, so this is a finite-box result'" at article line 65. NC11 (B6D-33 promoted), NC14 (B6D-37 promoted), NC12 (B6D-35 axisymmetry premise dropped) and NC13 (old rounding explanation reinserted) are each rejected with their expected texts. |
| `python3 -IB sim/lab/d1_register/run_r11_negcontrols.py` | `ALL 10 CONTROLS REJECTED: YES` (logs regenerated on the final tree) |
| `python3 -IB sim/lab/d1_register/check_register.py --brief` | exit 0, `RESULT: PASS`, R32–R34 0 problems (`check_pass_r11.log`) |
| `python3 -IB sim/lab/d1_register/run_r11_a1_section_checkers.py` | `check_section7.py` 12 → 12 FAIL lines; `check_section4_force.py` 63 → 63; `check_section4_force_r6.py` 20 → 20 (same multiset); `check_article.py` PASS, 4998 words; no FAIL line added or removed by this attempt (`section_checkers_a1.log`) |
| `make verify`, `make replay-check`, `make stage0-verify` (copy of the final tree in `data/lab/scratch/tree_final/`) | `make verify`: `SUMMARY: 30 passed, 0 failed` (exit 0). `make replay-check`: exit 0; boundary self-test 11/11 discriminating controls; the `--self-test-fail` corruption control exits 1 as required (it finished after the structured result of this attempt was submitted, which had reported it as unfinished). `make stage0-verify`: exit 0, VERIFIED OK, both optimization levels; corruption control rejected at both levels. |

## 1. Question, success and failure conditions (fixed before any edit)

`[OPEN_QUESTION]` (as posed) Do the register, the technical report (TR) or the popular article still state anything that VER found contradicted, mis-scoped or in need of correction? If so, what is the smallest correct wording that is faithful to B6D-21 … B6D-37?

Success and failure are the criteria in `.lab/TASK.json`, unchanged. The decisive ones are these. No status may change. All 17 verdict words must be byte-exact with locators. No draft sentence may still say or imply that the B6c tests were not re-scored under the two-centre condition. No new number may be introduced, and no existing check may be weakened.

**Answer.** `[DERIVATION]` (premises: VER L19, L200–L207 and the exhaustive search in §3) Yes. Six TR passages and one article sentence contradicted or mis-scoped the verified entries, and all are corrected. The six TR passages are §7.3, U7-15, U7-38 and U7-39, flagged by VER, and U4-23 and U4-24, which R34 found after the pre-registration (§6, D2). The article sentence is §5 L65. The register records all 17 verdicts. No status changes.

## 2. Verdict map (17 rows; verdict words copied byte-exactly)

| Entry | Verdict (VCSV field 3) | VCSV line | VER table line | Register status (unchanged) | r11 note: what is recorded |
|---|---|---|---|---|---|
| B6D-21 | CONFIRMED | 2 | 176 | UNREVIEWED | origin-centred re-scoring control reproduces the registered outcomes |
| B6D-22 | CONFIRMED | 3 | 177 | UNREVIEWED | all B6c tests PASS under the two-centre condition on the tested finite grids; TR stale wording corrected |
| B6D-23 | CONFIRMED | 4 | 178 | REVIEWED-CROSS-PROVIDER | F1 cell values; no joint-limit result at $R_0=36$ |
| B6D-24 | CONFIRMED | 5 | 179 | REVIEWED-CROSS-PROVIDER | failures depend on the computational exterior condition; neither condition selected |
| B6D-25 | CONFIRMED | 6 | 180 | UNREVIEWED | operational stage-2c outcome, superseded by stage 2d |
| B6D-26 | CONFIRMED-WITH-CORRECTION | 7 | 181 | UNREVIEWED | core claim holds; correction applied: `posthoc.txt` written with LF by `sim/lab/b6d/stage2b/posthoc.py:55`, not by `run_stage2b.py` (VER:144) |
| B6D-27 | CONFIRMED | 8 | 182 | UNREVIEWED | receipts consistent; verifier note on missing per-solve `ck_rows` carried |
| B6D-28 | CONFIRMED | 9 | 183 | UNREVIEWED | three open questions remain open |
| B6D-29 | CONFIRMED | 10 | 184 | UNREVIEWED | stage-2d gate, control, convergence and budget |
| B6D-30 | CONFIRMED | 11 | 185 | UNREVIEWED | both $X_3$ sub-verdicts UNDECIDED at $R_0=24$ |
| B6D-31 | CONFIRMED | 12 | 186 | UNREVIEWED | joint $X_3$ limit UNDECIDED at $R_0=24$; nothing for other $R_0$ |
| B6D-32 | CONFIRMED | 13 | 187 | UNREVIEWED | BC-CONSISTENT-LIMIT, selects neither condition |
| B6D-33 | CONFIRMED | 14 | 188 | UNREVIEWED | gaps cover $X_3$ at $R_0=24$ only; article §5 restricted |
| B6D-34 | CONFIRMED | 15 | 189 | UNREVIEWED | fitted $L$-orders |
| B6D-35 | CONFIRMED-WITH-CORRECTION | 16 | 190 | UNREVIEWED | core claim holds; correction applied: the reference field $\Phi$ and the infinite-domain exterior field $\varphi=1-\sigma_\infty$ (not $e$) are harmonic and decaying outside the box; premises D1, P5, coercivity/scattering bound, fixed aspect ratio and $L_z>R/2$, inner-region stress matching (VER:123–128) |
| B6D-36 | CONFIRMED | 17 | 191 | UNREVIEWED | $X_1$, $X_2$ inadmissible; records accurate |
| B6D-37 | CONFIRMED | 18 | 192 | UNREVIEWED | seven open questions remain open |

The tally is 15 CONFIRMED and 2 CONFIRMED-WITH-CORRECTION, matching VER L19. Both CONFIRMED-WITH-CORRECTION verdicts are recorded as "core claim holds; correction applied", never as a refutation. I do not disagree with either correction.

**Why the claim cells of B6D-26 and B6D-35 are not edited (prereg M5).** `[MODEL_ASSUMPTION]` (lab process) The existing checks R17, R19 and R23 bind the Claim/Kind/Scope/Source cells of both rows to the r5, r6 and r7 snapshots. The negative control `b6d35_claim_cell` shows all three firing. A cell edit would therefore require weakening existing checks, which is forbidden. Each correction is instead applied as a superseding r11 note. The Reviews/PRs flag of each row reads "claim-cell wording superseded by the r11 note (no status change)", which is the D1 r7/r8/r10 practice. The task permits the cell corrections but does not require them, so the stricter option was taken.

## 3. Exhaustive search for the superseded wording

Command: `grep -n -i "re-scor\|rescor" publication/2026-12/TECHNICAL_REPORT.md publication/2026-12/POPULAR_SCIENCE_ARTICLE.md`, run on the unedited drafts. It was then repeated over every line and logical Markdown block by the new check R34, using `not\s+(?:been\s+|yet\s+)?re-scored`.

| Location (unedited TR line) | Wording | Disposition |
|---|---|---|
| L469 (§4 audit row U4-23) | "test (a) was not re-scored there. D2 r6 update: re-scored in stage 2c; …" | corrected (found by R34; see §6, D2) |
| L470 (§4 audit row U4-24) | "not re-scored. D2 r6 update: re-scored in stage 2c; …" | corrected (found by R34; see §6, D2) |
| L688 (§7.3) | "the B6c tests were not re-scored under that condition" | corrected (VER M1) |
| L775 (§7.11 U7-15) | "B6c tests not re-scored there" | corrected (VER M2) |
| L803 (§7.12 U7-38) | "(the two-centre values of U7-15 were not re-scored)" | corrected (VER M2) |
| L804 (§7.12 U7-39) | "which were not re-scored under the two-centre condition" | corrected (VER M2) |
| L335, L403, L413, L416–L418 | state the stage-2c re-scoring correctly | unchanged |
| article | no occurrence | — |

After the edits R34 finds 0 occurrences in 2203 lines and blocks of the TR and the article (`check_pass_r11.log`).

## 4. Before/after table (every changed passage)

| # | Location | Before | After | Label of the new statement |
|---|---|---|---|---|
| 1 | TR header (new line after the D1 r10 line) | — | "> **D1 r11 corrections (lab task D1 r11 with D2 r17, 2026-12-17), correction only, no status change.** §7.3 …, the §7.11 row U7-15, the §7.12 rows U7-38 and U7-39, and the residual pre-stage-2c wording in the §4 audit rows U4-23 and U4-24 are corrected … Before/after: `docs/lab/D1_R11_REPORT.md`." | editorial |
| 2 | TR §7.3 (L688→L689) | "… +0.040% ($X_3$); the B6c tests were not re-scored under that condition, so whether the stage-2a failures at that cell are artefacts of the origin-centred condition is open. [unreg: U7-15] [reg: B6D-20; OPEN_QUESTION; UNREVIEWED]" | "… +0.040% ($X_3$), as rendered in the stage-2b report. That $X_3$ value is a double rounding: … not a direct three-decimal rounding of the underlying value (as noted by the cross-provider verification). [this attempt, A1] The B6c tests were re-scored under that condition in stage 2c (six-grid retest set, $R_0\in\{24,30,36\}$): on the tested finite grids all B6c tests and the F1 cell PASS under the two-centre condition, while the stage-2a failures above stay negative results for the origin-centred condition. The stage-2a failures at that cell therefore depend on the computational exterior condition; the B6D-05 failure cannot be stated as condition-independent, the two-centre passes cannot be stated as the true outcome, and neither condition is designated correct. A joint $(L,h)$ limit was computed only for $X_3$ at $R_0=24$, where it is UNDECIDED; no joint-limit result exists at $R_0=36$. [unreg: U7-15] [reg: B6D-22; NUMERICAL_OBSERVATION; UNREVIEWED] [reg: B6D-23; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] [reg: B6D-24; DERIVATION; REVIEWED-CROSS-PROVIDER] [reg: B6D-31; NUMERICAL_OBSERVATION; UNREVIEWED] [reg: B6D-20; OPEN_QUESTION; UNREVIEWED]" | NUMERICAL_OBSERVATION (bullet label kept); the dependence sentence is the DERIVATION of B6D-24 |
| 3 | TR §7.11 U7-15 | "Two-centre values of the G_r52, $R_0=36$ cell; B6c tests not re-scored there." · source `REPORT_STAGE2B.md:202` | "Two-centre values of the G_r52, $R_0=36$ cell; the B6c tests were re-scored there in stage 2c and PASS under the two-centre condition on the tested finite grids (B6D-22, B6D-23)." · source adds "`publication/2026-12/CLAIMS_REGISTER.md` rows B6D-22, B6D-23" | NUMERICAL_OBSERVATION |
| 4 | TR §7.12 U7-38 (verdict POSSIBLE-ARTEFACT kept) | "… the origin-centred exterior condition (the two-centre values of U7-15 were not re-scored); open question [reg: B6D-20 …]" | "… the origin-centred exterior condition (re-scored in stage 2c, the F1 cell PASSES under the two-centre condition on the tested finite grid, so the failure depends on the computational exterior condition and neither condition is designated correct; no joint-limit result exists at $R_0=36$) [reg: B6D-23; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] [reg: B6D-24; DERIVATION; REVIEWED-CROSS-PROVIDER]; open question [reg: B6D-20 …]" | audit label unchanged; DERIVATION (B6D-24) |
| 5 | TR §7.12 U7-39 (verdict POSSIBLE-ARTEFACT kept) | "… under the origin-centred exterior condition, which were not re-scored under the two-centre condition; open question …" | "… under the origin-centred exterior condition; re-scored in stage 2c, (b) and (c) PASS under the two-centre condition on the tested finite grids, so these failures depend on the computational exterior condition and neither condition is designated correct [reg: B6D-22; NUMERICAL_OBSERVATION; UNREVIEWED] [reg: B6D-24; DERIVATION; REVIEWED-CROSS-PROVIDER]; open question …" | audit label unchanged; DERIVATION (B6D-24) |
| 6 | TR §4 audit U4-23 | "… test (a) was not re-scored there. D2 r6 update: re-scored in stage 2c; the failure depends …" | "… test (a) was re-scored there in stage 2c (D2 r6 update; the earlier contrary wording was removed in D1 r11): the failure depends …" | NUMERICAL_OBSERVATION (row label kept) |
| 7 | TR §4 audit U4-24 | "… ($X_3$); not re-scored. D2 r6 update: re-scored in stage 2c; the (b)/(c) failures …" | "… ($X_3$); re-scored in stage 2c (D2 r6 update; the earlier contrary wording was removed in D1 r11): the (b)/(c) failures …" | NUMERICAL_OBSERVATION (row label kept) |
| 8 | Article §5 L65 | "…when the boundary condition is swapped; at separation 24 the energy-slope gap between the conditions shrinks from 0.3830 to 0.0773 percentage points as the box grows 1.5-fold, so this is a finite-box result [reg-unrev: B6D-17, B6D-33] […]" | "…when the boundary condition is swapped; for the energy-slope quantity at separation 24 only, the gap shrinks from 0.3830 to 0.0773 percentage points as the box grows 1.5-fold: a finite-box result there [reg-unrev: B6D-17, B6D-33] […]" | NUMERICAL_OBSERVATION (B6D-33), scope restricted to $X_3$ at $R_0=24$ |
| 9 | Register: new "## D1 r11 revision note" above the r10 note | — | what r11 does; statuses unchanged; most important correction | editorial / MODEL_ASSUMPTION (lab process) |
| 10 | Register: Reviews/PRs cells of B6D-21 … B6D-37 | "PN-B6D-R5 · r5 map: none (no record) · r6 map" | the same, followed by " · r11 note: B6d stage-2c/2d xverify verification WORD (no status change)". For B6D-26 and B6D-35 the flag adds "; claim-cell wording superseded by the r11 note". | editorial |
| 12 | Register r11/B6D-35 note (this attempt, A2) | the inherited premise list | the extended list of §0.3 A2 | DERIVATION premises as named by VER:124–128; nothing new |
| 11 | Register: new section "### Per-entry notes, r11: …" at the end | — | N3 scope paragraph and a 17-row table (Item, Verdict, Verdict lines, Note) | each note records a verdict; nothing is re-adjudicated |

No number enters the drafts. The only decimal values in the r11 notes are 2.0065%, −0.2402% and 1.9312%. `value_map_r11.json` declares them, and R33 confirms they are held by the register rows B6D-23 and B6D-22.

## 5. Checks (commands and results)

| Command | Result |
|---|---|
| `python3 -I sim/lab/d1_register/make_r10_status_baseline.py` (before any edit) | 297 rows; register SHA-256 `21f6a45b…abca` |
| `python3 -IB sim/lab/d1_register/check_register.py --brief` | exit 0; R32: 297/297 statuses and 297/297 cell hashes equal the r10 baseline; R33: 17 r11 notes checked; R34: 0 forbidden hits; all earlier checks (R1–R31e) pass; `RESULT: PASS` (`data/lab/d1_register/r11/check_pass_r11.log`) |
| `python3 -IB sim/lab/d1_register/run_r11_negcontrols.py` | `ALL 10 CONTROLS REJECTED: YES` (logs `check_r11_negcontrol_*.log`, 10 files) |
| `python3 -IB sim/lab/d2_report/check_section7.py` | exit 1 before and after; identical list of 12 pre-existing FAIL lines (S0 ×2, A1 ×4 for U7-37/U7-42, N1 ×6); **no new failure** |
| `python3 -IB sim/lab/d2_report/check_section4_force.py` | exit 1 before and after; identical list of 63 pre-existing FAIL lines; no new failure |
| `python3 -IB sim/lab/d2_report/check_section4_force_r6.py` | exit 1 before and after; 17 FAIL lines before, 20 after. **3 new NT6 failures**, quoted verbatim in `section_checkers.log`: "FAIL NT6: s7 line 35: number −0.240 / −0.303 / +0.040 is neither a literal of a register entry named in the unit (…) nor a checked data-file capture". See §7, N1. |
| `python3 -I sim/lab/d3_article/check_article.py` | exit 0, `RESULT: PASS (0 failures)`, body word count 4998 (limit 5000) |
| `python3 -I sim/lab/d3_article/run_controls.py` (on a scratch copy of the tree) | exit 1; 51 of 52 controls rejected; the one unmet control is the known stale **C33** (OD-011, pre-existing, not repaired) (`article_check.log`) |
| `make verify` (scratch copy of the tree) | `SUMMARY: 30 passed, 0 failed` |
| `make replay-check` (scratch copy) | summary: replay 82/82 passed; boundary self-test 11/11; the `--self-test-fail` control exits 1 as required; exit 0 |
| `make stage0-verify` (scratch copy) | `VERIFIED OK`, both optimization levels; corruption control rejected at both levels; exit 0 |

Toolchain: Python 3.14.8. `g++ --version` could not be printed in this sandbox (xcrun cache-file permission error), but the C++ targets of `make verify` and `make replay-check` compiled and ran. The make targets were run on a scratch copy (`$LAB_SCRATCH/tree`) so that no build product was written into the patch.

## 6. Deviations from the pre-registration (disclosed)

- **D1 (article wording, P6).** The pre-registered text split the sentence into two tagged sentences and added ", computed only at separation 24," to the last L65 sentence. That text failed two existing, unchanged constraints. First, the article checker's word limit: the unedited article has 4999 words against a limit of 5000, and the pre-registered text made 5031. Second, the anchor of article control C05 (`[reg-unrev: B6D-17, B6D-33]` followed by the marker), so the control runner aborted at set-up. The final text is one sentence that keeps the original combined tag and is restricted to "for the energy-slope quantity at separation 24 only" (4998 words). The ", computed only at separation 24," addition was dropped. Two sentences earlier, L65 already says the joint limit was "computed only at separation 24" and that "Nothing is stated about that limit at the separations 30 and 36". No threshold or control was changed.
- **D2 (two extra TR rows).** The prereg listed four "not re-scored" occurrences. My first grep output was cut at 300 characters per line, which hid the phrase in the §4 audit rows U4-23 and U4-24. The pre-registered R34 forbidden pattern found both on its first run (2 lines, 2 blocks). They are corrected (rows 6–7 of §4) and named in the TR header. The phrase was stale pre-stage-2c text followed by a "D2 r6 update" that contradicted it in the same cell.
- **D3 (R33 number scan).** Section references such as "§7.3" are masked before the decimal scan in R33. This is a refinement of a new r11 check made before its first pass, not a change to any existing check.

## 7. Negative results and unresolved points

- **N1.** `[NUMERICAL_OBSERVATION]` (`python3 -IB sim/lab/d2_report/check_section4_force_r6.py`) The D2 r6 checker's NT6 rule now reports 3 new failures, for −0.240, −0.303 and +0.040 on the §7.3 bullet. NT6 traces a number only to a register entry named in the unit or to an r3-engine capture of the §4 force block. These three values are unchanged, pre-existing tokens taken from `REPORT_STAGE2B.md:202`, and `check_section7.py`'s value map (V1) binds them to that file and passes. They became "changed-unit" tokens only because the rest of the sentence changed. No register entry holds them (B6D-23 holds −0.2402%; none holds −0.3033% or +0.0395%). Removing them would delete V1 value-map entries, which is forbidden, and NT6 is out of scope. **The failure is reported, not fixed.** A future task could add a file capture to NT6 or register the values.
- **N2.** `[OPEN_QUESTION]` VER's minor remarks are not mismatches and are not acted on. They are: the double rounding +0.040% vs +0.0395% is now addressed by A1 (§0.2, R2), not left open; B6D-26 and B6D-35 not being summarized in §4.5; B6D-27 not cited in §7.2 L676 and §11 L1088; §11 L1081 not saying that stage 2d tested $R_0=24$ only; the end of article L65 naming only $X_1$, not $X_2$. They remain follow-ups.
- **N3.** `[OPEN_QUESTION]` `sim/lab/d2_report/audit_strongest_section4_force.py` (lines 147 and 157) still prints "not re-scored" in its historical audit log. It is out of scope and is not draft text.
- **N4.** `[MODEL_ASSUMPTION]` OD-005 … OD-011 remain open. C33 stays stale (OD-011).

## 8. Classification of statements in this task's outputs

- ESTABLISHED: none. No physics or mathematics outside the repository is cited.
- MODEL_ASSUMPTION (lab process): rule (a) of D1 r2 makes a verification report a non-record, so no status changes. Notes supersede claim cells, which stay as the earlier record (M5). Timing is self-attested.
- DERIVATION: "the stage-2a failures depend on the computational exterior condition" (B6D-24; premises B6D-21 … B6D-23, the frozen B6c definitions and B6D-19). "The drafts contradicted B6D-22 … B6D-24" (premises: the before-texts and the register).
- NUMERICAL_OBSERVATION: the verdict words and line numbers (VCSV, VER, read by R33); the check results in §5, each with its command; the article word counts 4999 (before) and 4998 (after).
- CONDITIONAL_CONSTRUCTION, HYPOTHESIS: none.
- OPEN_QUESTION: N2 and N3; the joint limit at $R_0=24$ remains UNDECIDED (B6D-31); nothing is known about any joint limit at $R_0\in\{30,36\}$.

## 9. Model-assumptions register (neutrality standard §3; this task assesses wording about an existing model and introduces none)

| Property | Role | Note |
|---|---|---|
| Physical ontology (classical two-field M-FLS on flat space) | `IMPOSED` | unchanged; not assessed here |
| In-phase S1+S1 constrained adiabatic superposition, only $\sigma$ relaxed | `IMPOSED` (ansatz) | scope of every B6D entry |
| Axisymmetric finite-difference grids, finite boxes | `COMPUTATIONAL` | results hold on the tested finite grids only |
| Origin-centred and two-centre Robin exterior conditions | `COMPUTATIONAL` | neither designated correct (B6D-19) |
| Red-black SOR max-update stopping rule | `COMPUTATIONAL` | algebraic error not rigorously bounded (B6D-28) |
| Joint $(L,h)$ limit | `UNKNOWN / NOT ESTABLISHED` | UNDECIDED for $X_3$ at $R_0=24$; not computed elsewhere |

**N3 scope sentence.** Every statement here concerns the in-phase S1+S1 constrained adiabatic superposition of classical M-FLS with only $\sigma$ relaxed. It holds on the tested finite axisymmetric grids, under the red-black SOR max-update stopping rule and the two computational Robin exterior conditions, neither of which is designated correct. Nothing is generalized to stationary two-body dynamics, a continuum force law, gravity, other model classes or the foundational Dynamic-Space Hypothesis, and this task is neither for nor against that hypothesis.

## 10. Files

Changed: `publication/2026-12/{CLAIMS_REGISTER.md, TECHNICAL_REPORT.md, POPULAR_SCIENCE_ARTICLE.md}`, `sim/lab/d1_register/check_register.py` (additive: `check_r11`, four control flags). New: `sim/lab/d1_register/{make_r10_status_baseline.py, r10_status_baseline.json, value_map_r11.json, review_mapping_r11.json, run_r11_negcontrols.py}`, `data/lab/d1_register/r11/{PREREG_R11.md, PREREG_R11.sha256, check_pass_r11.log, section_checkers.log, article_check.log, check_r11_negcontrol_*.log (10)}`, and this report. `sim/lab/d2_report/value_map_section7.json` and `check_section7.py` are unchanged.
