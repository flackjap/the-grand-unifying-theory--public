# D1 r8 + D2 r13 report: B6 cross-provider verification verdicts mapped into the register, and draft corrections

Task D1 r8 / D2 r13, 2026-12-15. Author: Claude (research-author role). Status of this report: UNREVIEWED. A cross-provider review is required (`requires_cross_provider_review: true`).

## 1. Question and pre-registered success / failure conditions

**Question.** For each of the 15 B6 cells checked by `research/track-b/B6-derived-vs-assumed/xverify/VERIFICATION.md` (PR #95; "B6V" below), do the claims register, technical report and popular article state exactly what that verification found? Are the ERROR-FOUND (B6-05, B6-07), MISSING-PREMISE (B6-19, B6-22, B6-23) and CONFIRMED-WITH-CORRECTION (B6-02, B6-04) cells corrected wherever the drafts assert them, with no status change and no wider scope?

**Written down before editing.** The conditions are those of `.lab/TASK.json`, restated here.

Success requires all of the following:
- (S1) 15 r8 notes, each with the exact verdict word and a `B6V:n` line citation, bound by a checker rule.
- (S2) Corrections (1)–(6) are in the notes, and every flagged draft sentence is corrected or qualified. A required/forbidden-phrase rule covers TR §4.1, §7.6, U7-41, U7-42 and the article sentences citing B6-05/07/19/22/23.
- (S3) The B6-07 DERIVATION, with its premises and a recorded numeric check against `alpha_b_control.csv`.
- (S4) All 283 rows keep their Claim, Kind, Scope and Source cells (row-hash snapshot taken before editing), and all statuses equal the r7 snapshot.
- (S5) The D1 r2 rule hash is unchanged, and `check_register.py` exits 0 with a committed pass log.
- (S6) Failing negative controls exist for a wrong verdict word, a dropped note, a reinserted "repulsive" or "wrong at first order", and a promotion.
- (S7) `make verify` and `make replay-check` pass.
- (S8) This report.

Failure is any of the following:
- A status change, or an edited Claim, Kind, Scope or Source cell.
- A paraphrased or missing verdict word.
- A flagged sentence left uncorrected.
- The B6-07 wording changed without the derivation, or a hidden disagreement with the verifier.
- A weakened earlier rule.
- A write outside scope, or an edit of a frozen file.
- Limits exceeded.
- A failing mandatory check.

**Order of work.** The r7 snapshot came first: `make_r7_rows_sha256.py` ran on the unedited r7 register, which had 283 rows and SHA-256 `8e2651bb546506885cc9cdb12e432b867b3cd38192a85bbac51c07d5cd2a1717`. The B6-07 derivation and numeric check came next. Register, draft and checker edits followed.

## 2. Verdict transcription (no re-adjudication)

**NUMERICAL_OBSERVATION** (command: `python3 -IB sim/lab/d1_register/check_register.py --brief --log data/lab/d1_register/check_pass_r8.log`, rule R25). The 15 verdict words in the register's r8 table equal the words on B6V lines 13–27:

| Cell | Verdict (exact) | B6V line | Cell | Verdict (exact) | B6V line |
|---|---|---|---|---|---|
| B6-01 | CONFIRMED | 13 | B6-13 | CONFIRMED | 21 |
| B6-02 | CONFIRMED-WITH-CORRECTION | 14 | B6-18 | CONFIRMED | 22 |
| B6-03 | CONFIRMED | 15 | B6-19 | MISSING-PREMISE | 23 |
| B6-04 | CONFIRMED-WITH-CORRECTION | 16 | B6-20 | CONFIRMED | 24 |
| B6-05 | ERROR-FOUND | 17 | B6-21 | CONFIRMED | 25 |
| B6-06 | CONFIRMED | 18 | B6-22 | MISSING-PREMISE | 26 |
| B6-07 | ERROR-FOUND | 19 | B6-23 | MISSING-PREMISE | 27 |
| B6-08 | CONFIRMED | 20 | | | |

R25 also checks the supporting lines each correction note cites:
- B6V:40 for B6-02.
- B6V:44 for B6-04.
- B6V:69 and B6V:71 for B6-05.
- B6V:77–82 for B6-07.
- B6V:67 for B6-19.
- B6V:90 for B6-21.
- B6V:84 for B6-22.
- B6V:73 for B6-23.

For each of these, R25 verifies the source text on the cited line and the citation in the note.

B6V's register locators (`R:394` etc.) refer to the r7 layout of the register. The r8 revision note shifts rows B6-01 … B6-23 by 21 lines, which is stated in the r8 table preface.

## 3. B6-07: order-of-error DERIVATION and numeric check

**DERIVATION.** Premises:
- (P1) The deformation map of the C1a audit (`research/track-c/C1-virial-identity/AUDIT.md:418–434`, register C1A-08). With $s^2=1-a$, $a\equiv\alpha_b$, the $\alpha_b$-solution is $\hat f(sx),\hat\sigma(sx)$.
- (P2) $k\equiv2\hat I_{f^2}/\hat E$ from the $\alpha_b=0$ solution at $\hat\omega$.
- (P3) The historical printed denominator $1+2\alpha_b\hat I/\hat E$, giving $r_{\rm print}=1/(1+ka)$.
- (P4) The corrected denominator $1+2\alpha_b\hat I/((1-\alpha_b)\hat E)$, giving $r_{\rm true}=1/(1+ka/(1-a))$.

Then
$$
r_{\rm print}-r_{\rm true}=\frac{ka/(1-a)-ka}{(1+ka)\,(1+ka/(1-a))}=\frac{k a^2}{(1+ka)(1-a+ka)}=k a^2+O(a^3),
$$
so the ratio error starts at **second order** in $a$. For the departure from unity, $1-r_{\rm print}=ka/(1+ka)$ and $1-r_{\rm true}=ka/(1-a+ka)$. Hence
$$
\frac{1-r_{\rm true}}{1-r_{\rm print}}-1=\frac{a}{1-a+ka}=a+O(a^2),
$$
so the **relative** error of the departure from unity is **first order**.

Both departures agree at first order, $ka+O(a^2)$, which is the C1A-09 statement that the $\omega$ dependence at first order in $\alpha_b$ is unaffected. The register's earlier "wrong at first order" is therefore correct only if read as a statement about the relative error in the deviation. Read as a statement about the ratio, it is wrong.

**Comparison with the verifier.** B6V:19 proposes "ratio error starts at second order, relative error in its departure from unity at first order". B6V:80 gives the same closed form. **No disagreement:** the independent derivation above agrees, and so does the C1a audit's own wording (`AUDIT.md:432–434`: "a relative $O(\alpha_b)$ error in the deviation and an $O(\alpha_b^2)$ error in the ratio"). The verifier's wording was adopted only after this check.

**NUMERICAL_OBSERVATION.** Command: `python3 -I sim/lab/d1_register/b6_07_order_check.py data/lab/c1_virial/alpha_b_control.csv` (exit 0). Output is committed as `data/lab/d1_register/b6_07_order_check.log`. For the 7 rows at $h=0.010$, $a=0.01$:
- $r_{\rm print}$ and $r_{\rm true}$, recomputed from `E0` and `If2_0`, reproduce the committed `pred_report_formula` and `pred_corrected_mapping` columns to below $5\times10^{-10}$.
- The closed form $ka^2/((1+ka)(1-a+ka))$ reproduces $-$`direct_minus_report` to its 4 printed figures: 6.0153e-4 (ω̂ = 0.30, k = 6.797) down to 1.1383e-4 (ω̂ = 0.90, k = 1.153). The data range is 1.138e-4 to 6.015e-4, the C1A-09 range.
- The relative error of the departure from unity is 0.009452 to 0.009985, i.e. $\approx a$, as derived.

Limit: the committed data have a single $\alpha_b=0.01$. The $a^2$ scaling is shown analytically and through the exact closed-form match at that one value. It is not shown by a sweep over $\alpha_b$.

## 4. Changed sentences (before → after)

Line numbers are after the edit. TR = `publication/2026-12/TECHNICAL_REPORT.md`, ART = `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md`.

| # | Location | Before | After |
|---|---|---|---|
| 1 | TR:11 (header) | — | New line: "D1 r8 corrections … correction only, no status change …"; the earlier §7.6 robust-suppression claim is withdrawn. |
| 2 | TR:341 §4.1 (B6-02) | "the tensor coupling $K_h$ / $G_{\rm eff}^{(h)}$ is defined to equal the value of the scalar-sector coupling, and in code it is cancelled …" | "the tensor and scalar sectors are given equal G values by convention ($G_h=G_\sigma$, hence different stiffnesses $K_h=K_\sigma/4$; D1 r8 note of B6-02), and in code the tensor coupling $K_h$ / $G_{\rm eff}^{(h)}$ is cancelled …" |
| 3 | TR:343–344 §4.1 (B6-04) | "… and its physical GP-B figure depends on imposing $G_h=G_{\rm Newton}$." | TR:343 unchanged (MODEL_ASSUMPTION: the imposed coupling). New bullet TR:344: "**[NUMERICAL_OBSERVATION]** Calculated, as transcribed from the B6 verification (B6V:44; not recomputed here): the printed 39.2 mas/yr is a quoted figure only, since evaluating the report's GP-B formula with its printed inputs gives 40.94 mas/yr; the imposed coupling of the preceding bullet is a premise of that calculation, not a result of it (D1 r8 note of B6-04)." (rev. 1, F4) |
| 4 | TR:346 §4.1 (B6-22) | "… no Lorentz-invariant scalar metric on a flat background gives $\gamma_{\rm PPN}=+1$." | Same, plus ", provided also that the source is a static monopole and the disformal term is subleading, e.g. bounded $B$ at the vacuum (a premise missing from the source …; Lorentz covariance alone does not bound $B$)." |
| 5 | TR:347 §4.1 (B6-05) | "their inserted elements are initial-data and boundary constructions, and the on-grid stress-tensor force matches an exactly truncated monopole force." | "their inserted elements are initial-data and boundary constructions and, in the TEST 3A like-charge interaction-energy estimate, the explicit charge estimator $\omega(1-C/R)\Delta Q$ (`sim/e7_two_body.cpp:736–740`; it is not applied to the anti-charge energy, to TEST 3B or to the stress-tensor force, which is computed separately); the on-grid stress-tensor force matches an exactly truncated monopole force, and the analytic exterior-tail correction of 2.71% to 19.74% of $F_z$ is the range of TEST 3A only, since TEST 3B also reports forces outside it (22.80% at $R=30$ …)." (rev. 1, F1: the first r8 draft said "in the static force estimate", which was wrong) |
| 6 | TR:349 §4.1 (B6-19) | "… are exact for the model's exterior $\sigma$ equation; they are numerically essential but not an assumption." | "… are exact under the premise of a static source-free spherical exterior at the integration endpoint ($\sigma=\sigma_\infty-C/r$); the full $\sigma$ equation retains an exponentially small source there, so the tails rest on this continuation premise … They are numerically essential." |
| 7 | TR:350–353 §4.1 (B6-07, B6-23) | "… not a solved massive-model soliton pair." | TR:350 (NUMERICAL_OBSERVATION): same, plus "; at $R=12$ and $16$ the control prints positive trial energy differences (+1.856, +0.086)." New TR:351 **[DERIVATION]** with premises $s^2=1-\alpha_b$, $k=2\hat I/\hat E$, historical ratio $1/(1+k\alpha_b)$, solved ratio $1/(1+k\alpha_b/(1-\alpha_b))$; conclusion "the rescaling formula's ratio error starts at second order in $\alpha_b$, and its relative error in the departure from unity is first order". New TR:352 **[NUMERICAL_OBSERVATION]** "Check of that closed form at the single value $\alpha_b=0.01$ only: it reproduces the C1A-09 differences 1.138e-4 to 6.015e-4 …; one value of $\alpha_b$ cannot establish the order by itself." New TR:353 **[DERIVATION]** "Energy sign alone does not determine $-dE/dR$, so the positive trial energy differences are not a force, which would need a slope or stress test (D1 r8 note of B6-23)." (rev. 1, F4: the first r8 draft put the order statement and the force inference inside one NUMERICAL_OBSERVATION bullet) |
| 8 | TR:644–645 §7.6 (B6-07) | "… never solved independently in the cited source." | TR:644 unchanged. New TR:645 **[DERIVATION]** "Solved directly later (C1A-09) and compared analytically under the premises listed in §4.1 (D1 r8 note of B6-07), the formula's ratio error starts at second order in $\alpha_b$, and its relative error in the departure from unity is first order; the C1A-09 data check this at $\alpha_b=0.01$ only." (rev. 1, F4) |
| 9 | TR:646–647 §7.6 (B6-23) | "… is not a solved massive-model soliton pair; the qualitative Yukawa suppression is robust." | "… is not a solved massive-model soliton pair. Its smaller $R=44$ value (−0.0029 against −1.1673 massless) is a displayed comparison across unlike estimators, since the massive calls carry no charge term, so no robust Yukawa suppression is established. Its values at $R=12$ and $16$ are positive trial energy differences." New TR:647 **[DERIVATION]** "Energy sign alone does not determine $-dE/dR$, so those positive trial energy differences are not a measured force (D1 r8 note of B6-23)." (rev. 1, F4) |
| 10 | TR:731 U7-41 (assessment cell) | "ROBUST. An audit of what the historical code evaluates; the bare-mass model is solved directly only later, in C1a" | Same, plus ". D1 r8 (B6-07, ERROR-FOUND): the register's earlier first-order wording is replaced. The formula's ratio error starts at second order, and its relative error in the departure from unity is first order". The verdict ROBUST is unchanged: it concerns the provenance statement, which the verification confirms. |
| 11 | TR:732 U7-42 (assessment cell) | "NEEDS-QUALIFICATION. Fixed: §7.6 adds that "the qualitative Yukawa suppression is robust"; the negative result concerns how the control was built, not the suppression" | "NEEDS-QUALIFICATION. D1 r8 (B6-23, MISSING-PREMISE): the earlier fix asserting robust suppression is withdrawn. §7.6 now restricts the suppression to the displayed comparison across unlike estimators and calls the $R=12$, $16$ values positive trial energy differences, not a force" |
| 12 | ART:61 (B6-05) | "although the initial data and the boundary treatment are constructed by hand [reg: B6-05]." | "although the initial data, the boundary treatment and an explicit charge correction to the interaction energy are constructed by hand [reg: B6-05]." (rev. 1, F1: "to the interaction energy" added, so the sentence does not attach the correction to the force) |
| 13 | ART:67 (B6-02) | "The tensor (spin-2) coupling was set by hand to equal the scalar value [reg: B6-02]." | "The tensor (spin-2) coupling was set by hand: by convention it has the same G value as the scalar sector [reg: B6-02]." |
| 14 | TR:341 §4.1 (B6-02), rev. 1 (F5) | "… and in code the tensor coupling $K_h$ / $G_{\rm eff}^{(h)}$ it is cancelled …" (first r8 draft, duplicated subject) | "… and in code the tensor coupling $K_h$ / $G_{\rm eff}^{(h)}$ is cancelled …" (row 2 above records the corrected text) |
| 15 | Register:1236 r8 note of B6-05, rev. 1 (F1) | "It is a separation-dependent subtraction in the static force estimate, not an inserted Newton potential in the functional (B6V:69)." | "It is a separation-dependent subtraction in the **TEST 3A like-charge interaction-energy estimate** (lines 736–739). It is not applied to the anti-charge energy (line 740), to TEST 3B (line 782) or to the reported stress-tensor force `F_stress_ext`, which is computed separately (lines 743–745). It is not an inserted Newton potential in the functional (B6V:69)." |

The article has no sentence citing B6-04, B6-07, B6-19, B6-22 or B6-23. R26 counts 4 article sentences that cite a listed entry, and none of them contains a forbidden phrase. The article's B6-02/B6-03 summary sentences (ART:69, ART:109) state only that no relativistic gravity or spin-2 field is produced. The verification confirms that, so they are unchanged.

**Register** (`publication/2026-12/CLAIMS_REGISTER.md`):
- A new "D1 r8 revision note" (line 34).
- A new table "Per-entry notes, r8: B6 cross-provider verification verdicts" (line 1226 ff.).
- The Reviews/PRs cell (7th column) of the 15 rows gains " · r8 note: B6 xverify verification WORD (no status change)".

No Claim, Kind, Scope, Source or Status cell is edited, as R23 and R24 check. AUDIT.md (the historical B6 artifact) is not edited.

## 5. Checks and negative controls

| Command (from repo root) | Result |
|---|---|
| `python3 -IB sim/lab/d1_register/make_r7_rows_sha256.py publication/2026-12/CLAIMS_REGISTER.md` (before any edit) | 283 rows, 283 statuses, register `8e2651bb…` |
| `python3 -IB sim/lab/d1_register/check_register.py --brief --log data/lab/d1_register/check_pass_r8.log` | exit 0. Summary lines: R19: 283 of 283 r6 rows unchanged; R20: 283 of 283 statuses equal the r6 baseline; R21/R22 as in r7; R23: 283 of 283 r7 rows unchanged; R24: 283 of 283 statuses equal the r7 baseline; R25: 15 r8 notes checked; R26: 2 TR sections, 2 TR rows, 4 article sentences, 0 forbidden-token hits; RESULT: PASS. R10 logs "status rule: hash 2bf92c72b003ecd1 matches the value recorded before any r2 status change", and the rule block is unedited. |
| `python3 -I sim/lab/d1_register/b6_07_order_check.py data/lab/c1_virial/alpha_b_control.csv` | exit 0, "B6-07 order check: PASS" |
| `make verify` (revision 1: run in the repository tree, which wrote build products under `sim/`; withdrawn as evidence by revision 2, see §11) | `SUMMARY: 30 passed, 0 failed` |
| `make replay-check` (revision 1: in-tree, withdrawn as evidence, see §11) | `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`; `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed`; `[PASS] --self-test-fail exited with status 1 on single-field boundary corruption (1/82 failed) as required.` |

Negative controls. Revision 1 adds `sim/lab/d1_register/run_r8_negcontrols.py`, which runs every r8 control as `check_register.py --brief FLAGS --log data/lab/d1_register/check_r8_negcontrol_NAME.log` and accepts a control only if the checker exits 1 **and** prints the expected failure text. `python3 -IB sim/lab/d1_register/run_r8_negcontrols.py` exits 0 with "r8 negative controls: 23 of 23 behave as required". To keep the patch under the size limit, each committed log holds the command, the control banner, the rule summary lines, the failures, the result and the exit status; the full output is reproduced by rerunning the logged command. The ten original controls (all logs regenerated in revision 1 in this trimmed form):

| NAME | Flags | First failure |
|---|---|---|
| verdict_word | `--r8-verdict B6-05 CONFIRMED` | R25: B6-05 verdict 'CONFIRMED' is not exactly 'ERROR-FOUND' |
| drop_note | `--r8-drop-note B6-23` | R25: r8 note of B6-23 missing |
| cite_line | `--r8-cite B6-19 B6V:23 B6V:24` | R25: B6-19 note does not cite B6V:23 |
| repulsive | `--r8-tr-inject '### 7.6 (e) …' 'The historical Yukawa control shows a repulsive interaction at R = 12. [reg: B6-23]'` | R26: withdrawn token 'repulsive' |
| first_order | `--r8-tr-inject '### 7.6 (e) …' 'C1A-09 finds the historical bare-mass formula wrong at first order. [reg: B6-07]'` | R26: withdrawn token 'wrong at first order' |
| robust | `--r8-tr-inject '### 7.6 (e) …' 'The qualitative Yukawa suppression is robust. [reg: B6-23]'` | R26: withdrawn token 'suppression is robust' |
| promote | `--promote B6-07 REVIEWED-CROSS-PROVIDER` | R20, R24 and R11 (EXCEEDS) all fail |
| article_b602 | `--r8-article-revert '<new B6-02 wording>' 'was set by hand to equal the scalar value'` | R26: article sentence citing B6-02 still says the old wording |
| article_b605 | `--r8-article-revert '<new B6-05 wording>' 'the initial data and the boundary treatment are'` | R26: no article sentence citing B6-05 says 'explicit charge correction' |
| b619_tr | `--r8-tr-inject '### 4.1 Derived versus imposed' "The analytic tails are exact for the model's exterior sigma equation and not an assumption. [reg: B6-19]"` | R26: §4.1 still says "are exact for the model's exterior" |

Revision 1 controls (review F1–F3). The first two are the reviewer's own counterexamples, which passed the first r8 checker:

| NAME | Flags | Expected failure |
|---|---|---|
| cite_support | `--r8-cite B6-06 B6V:56–65 B6V:12–13` | R25: B6-06 note cites B6V:12–13, which its spec does not list |
| cite_range | `--r8-cite B6-05 B6V:17 B6V:17–27` | R25: B6-05 note cites B6V:17–27 |
| dup_note | `--r8-dup-note B6-05 CONFIRMED` | R25: r8 table has more than one note for B6-05 |
| dup_note_same | `--r8-dup-note B6-19 MISSING-PREMISE` (identical duplicate) | R25: r8 table has more than one note for B6-19 |
| dup_row | `--r8-dup-row B6-07` | R24: register row B6-07 occurs more than once |
| b605_static_force_tr | `--r8-tr-inject '### 4.1 …' 'The charge estimator enters the static force estimate. [reg: B6-05]'` | R26: withdrawn token 'static force estimate' |
| b605_static_force_note | `--r8-cite B6-05 '**TEST 3A like-charge interaction-energy estimate**' 'static force estimate'` | R25: B6-05 note still says 'static force estimate' |
| article_b605_force | `--r8-article-revert 'charge correction to the interaction energy' 'charge correction to the force'` | R26: article sentence citing B6-05 says 'correction to the force' |
| article_b619_denial | insert "The analytic tails are exact for the model’s exterior and need no assumption [reg: B6-19]." before ART:61 (reviewer's F2 sentence) | R26: article sentence citing B6-19 lacks 'static source-free spherical exterior' |
| article_b622_premise | insert "No scalar metric of this kind can give the observed light bending [reg: B6-22]." | R26: article sentence citing B6-22 lacks 'static monopole' |
| article_b607_order | insert "The historical bare-mass formula was found badly wrong [reg: B6-07]." | R26: article sentence citing B6-07 lacks 'second order' |
| article_b623_force | insert "The massive-mediator control shows the two lumps pushing each other apart at short range [reg: B6-23]." | R26: article sentence citing B6-23 lacks 'trial' |
| article_b604_quote | insert "The model predicts a frame-dragging rate of 39.2 mas/yr [reg: B6-04]." | R26: article sentence citing B6-04 says '39.2' without 'quoted figure' |

The earlier controls `--r7-verdict B4K-22 CONFIRMED`, `--r7-factor-one`, `--r7-drop-note B6D-16` and `--retag B2-42 NUMERICAL_OBSERVATION` still exit 1. They were re-run in memory in revision 1 too (each exit 1), and their committed logs were not regenerated. No earlier rule, threshold or control was edited. The r8 code only adds files, flags and the functions `check_r8` and (rev. 1) `r8_rows_strict`; the shared parser `r7_rows` is unchanged and still used by R21.

**Checker change needed to pass (disclosed).** Before any r8 edit, the unmodified checker failed with 7 problems: "review records of task … are not accounted for" for t1213-1d0a89 and six t1214 directories, all committed after r7. `review_mapping_r8.json` accounts for them as `other_records`, following the r7 template. That file adds no artifact and no entry mapping, so it cannot change a status.

## 6. Negative results and unresolved points

- **The pre-task checker baseline failed** (7 unaccounted records, §5). This is now fixed by accounting only, without changing any rule.
- **D2 section checkers.** `sim/lab/d2_report/check_section{3,3_b4k,4_c1a,4_force,4_force_r6,7,8,10}.py` already exit 1 before this task, on their S0 freeze-snapshot rules and related rules. `check_section11.py` exited 0 before this task and now exits 1. Its only failures are S0 rules: the report outside §11, the register and the article differ from its pre-task hashes. Any later edit of these drafts trips them by design. They are outside this task's scope and were not modified. A reviewer should know that the D2 snapshot checkers cannot certify r8 edits.
- **The D3 article checker** first failed on word count (5003 > 5000) after the first draft of my article edits. The wording was shortened, and `python3 -I sim/lab/d3_article/check_article.py` passed at 4992 words; after the revision-1 B6-05 fix ("to the interaction energy", +4 words) it passes at 4996 words, close to the 5000 limit.
- **B6V's own limitation** (B6V:5): its prior-review blindness cannot be certified. The r8 notes repeat this. Under the unchanged D1 r2 rule the verification promotes nothing, and `OD-010` stays open.
- **The B6-07 numeric check uses one $\alpha_b$** (§3). The second-order scaling is analytic plus an exact closed-form match at $\alpha_b=0.01$, not a sweep.
- **Not re-checked.** The B6V numbers transcribed into notes (40.9402, 22.80%, 1.0075, 0.008) were not re-computed in r8. They are copied with their line citations, as transcription without re-adjudication requires. The 3-column r8 table is not parsed by the numeric value checks (R1–R9 parse only the 7-column entry table).
- **Not done.** `research/errata-proposals/PROVENANCE_INCONSISTENCIES.md` is in scope but was not edited. Whether the two ERROR-FOUND findings deserve errata candidates is left to a later task or the owner (OPEN_QUESTION).

## 7. Classification of new statements

| Statement | Kind |
|---|---|
| The 15 verdict words and line citations in the r8 notes | NUMERICAL_OBSERVATION (transcription, checked by R25) |
| B6-02 correction (equal G values by convention, $K_h=K_\sigma/4$) | MODEL_ASSUMPTION (the convention) with a DERIVATION of the stiffness ratio, per B6V's "M,D" label (B6V:14, :40) |
| B6-04: the imposed coupling $G_h=G_{\rm Newton}$ | MODEL_ASSUMPTION (B6V:16, label "M,N") |
| B6-04: 40.94 mas/yr from the printed inputs; 39.2 a quoted figure only | NUMERICAL_OBSERVATION by the verifier (B6V:44, label "M,D,N"), transcribed and not recomputed in r8 |
| B6-05: TEST 3A range, TEST 3B 22.80%, charge estimator in the TEST 3A like-charge interaction energy | NUMERICAL_OBSERVATION (range, 22.80%) and DERIVATION from the cited code lines (which observable carries the subtraction), per B6V's "D,N" label (B6V:17, :69, :71); the observable was re-read in `sim/e7_two_body.cpp:736–745,782` in revision 1 |
| B6-19 and B6-22 missing premises | DERIVATION premises per B6V's "D" label (B6V:23, :26, :67, :84) |
| B6-23: the printed values +1.856, +0.086 ($R=12,16$) and −0.0029 vs −1.1673 ($R=44$) | NUMERICAL_OBSERVATION (archived TEST 3C(i) output, B6V:73) |
| B6-23: energy sign alone does not determine $-dE/dR$, so no force follows | DERIVATION (B6V:73, label "D,N") |
| B6-23: suppression restricted to a displayed comparison across unlike estimators | DERIVATION from the cited code lines (massive calls subtract no charge term; B6V:27, :73) |
| B6-07 order of error | DERIVATION (premises P1–P4, §3). Separately, a NUMERICAL_OBSERVATION (`b6_07_order_check.py`) checks the closed form at $\alpha_b=0.01$ only; a single $\alpha_b$ cannot establish the order. The TR now states the two in separate bullets (TR:351–352, 645). |
| "No status changes in r8" | DERIVATION from the unchanged D1 r2 rule and R24 |
| Whether ERROR-FOUND cells warrant errata entries | OPEN_QUESTION |

## 8. Model-assumptions register (neutrality standard §3)

r8 introduces no model and assesses none beyond transcription. The model assumptions governing the B6 cells are those of B6V lines 96–107, unchanged. The single new derivation (§3) adds only the premises P1–P4, which are those of the historical bare-mass deformation inside the reduced spherical M-FLS model:

| Layer | Content | Role |
|---|---|---|
| Physical ontology | Unchanged (B6V:98) | IMPOSED |
| Mathematical model | Bare-mass deformation $\sigma^2|\psi|^2\to[(1-\alpha_b)\sigma^2+\alpha_b]|\psi|^2$, exact rescaling to the $\alpha_b=0$ family (P1) | IMPOSED (model), DERIVED (map) |
| Discretization / numerics | Committed `alpha_b_control.csv` at $h=0.010$ only; no new solve | COMPUTATIONAL (inherited) |
| Boundary conditions | $\sigma_\infty=1$, Coulomb exterior (C1a) | IMPOSED |
| Excitation ladder | X0–X1 radial profiles only; X2–X5 not addressed | UNKNOWN / NOT ESTABLISHED beyond X1 |
| Geometric facets | None introduced | — |
| Result type | Correction of draft wording; one order-of-error derivation | DERIVED under premises |

## 9. N3 scope

Every r8 statement concerns only the historical reduced M-FLS calculations and their prescribed extensions, as audited by B6 and verified by B6V, at the stated settings. The corrections narrow or qualify earlier wording and widen nothing. A wrong order statement about one historical formula, missing premises in three historical derivations, and an overstated suppression in one non-self-consistent control are findings about those specific calculations. They say nothing about other model classes, and they neither support nor refute the Dynamic-Space Hypothesis itself.

## 10. Revision 1: response to the cross-provider review (`.lab/REVIEW.json`, verdict "revise")

| Finding | Response |
|---|---|
| F1 (major) | **Accepted and fixed.** Re-reading `sim/e7_two_body.cpp`: lines 736–739 subtract $\omega(1-C/R)\Delta Q$ from the like-charge energies `e0`, `ep` only; line 740 (anti-charge) and line 782 (TEST 3B) have no charge term; `F_stress_ext` is stored and printed separately (743–745, 786). "Static force estimate" was wrong. The register note of B6-05, TR:347 and ART:61 now attach the estimator to the TEST 3A like-charge interaction-energy estimate (rows 5, 12, 15 of §4). R25 requires the corrected phrase and forbids "static force estimate" in the note; R26 requires it in §4.1 and in every article sentence citing B6-05, and forbids "static force estimate" anywhere in the TR and article. |
| F2 (major) | **Accepted and fixed.** New `article_each` rules in `value_map_r8.json`: every article sentence citing B6-05, B6-07, B6-19, B6-22 or B6-23 must carry the corrected qualification (B6-19 "static source-free spherical exterior"; B6-22 "static monopole" and "subleading disformal"; B6-07 "second order" and "departure from unity"; B6-23 "trial"; B6-05 "charge correction to the interaction energy") and may not carry the withdrawn wording; a B6-04 sentence containing "39.2" must say "quoted figure"; B6-02 keeps its forbidden phrase. The rules apply to entries the article does not cite today, so a new citation fails until it is qualified. The reviewer's B6-19 sentence now fails (control `article_b619_denial`), as do controls for B6-22, B6-07, B6-23 and B6-04. |
| F3 (major) | **Accepted and fixed.** R25 now extracts every `B6V:n` / `B6V:n–m` token of a note and requires the set to equal the spec's verdict cite plus its supporting cites, so changed, widened or added citations fail. The spec gains the supporting cites B6-06 → B6V:56–65 and B6-07 → B6V:77 (with source-text checks). Duplicate r8 notes are rejected by the new parser `r8_rows_strict`; duplicate register rows by R24. The shared `r7_rows` parser and R21 are unchanged. Both of the reviewer's counterexamples now fail (`cite_support`, `cite_range`), as do `dup_note`, `dup_note_same` and `dup_row`. |
| F4 (minor) | **Accepted and fixed.** The analytic B6-07 order statement is now a separate DERIVATION bullet with its premises (TR:351, 645), and the single-$\alpha_b$ check is a separate NUMERICAL_OBSERVATION bullet that says it cannot establish the order (TR:352). The imposed coupling (TR:343, MODEL_ASSUMPTION) is separated from the transcribed 40.94 mas/yr calculation (TR:344, NUMERICAL_OBSERVATION). The B6-23 values and the force-inference limitation are classified separately (TR:350, 353, 646, 647 and §7). §7 now cites B6-04 as "M,N" (B6V:16) and the calculation as B6V:44. |
| F5 (minor) | **Accepted and fixed.** The redundant "it" is removed at TR:341. Row 2 of §4 already gave the corrected text; row 14 records the fix. R26 forbids the duplicated-subject wording in §4.1. |

The new DERIVATION/NUMERICAL_OBSERVATION bullets carry `[reg: …]` tags of their premise entries with those entries' registered kinds (B6-07, B6-23, C1A-09: NUMERICAL_OBSERVATION; B6-04: MODEL_ASSUMPTION), following the existing TR convention (e.g. TR:251). No register kind or status changes. Revision-1 checks: `check_register.py` exit 0 (pass log regenerated); `run_r8_negcontrols.py` 23 of 23; `check_article.py` PASS at 4996 body words; `b6_07_order_check.py` output identical to the committed log; `check_section11.py` still fails only its three S0 snapshot rules, as disclosed in §6; make verify and make replay-check as in §5.


## 11. Revision 2 (task t1215-19c1fb, continuing rejected attempt t1215-b8afee): response to its cross-provider review

The rejected attempt's review (reviewer codex, verdict "reject") judged the scientific corrections and the B6-07 derivation supported. It raised three process and checker findings. This revision re-derives no physics and changes no register, TR or article text. Its only changes are to the checker, the controls and these reports.

**Pre-registration.** `data/lab/d1_register/PREREG_R8_REV2.md` was written and hashed before any revision-2 edit. Its SHA-256 is `025732c2dc55f2c4e9a52b479429ea38d0e855bb7f3445db43eb69d9610c5f6f`, recorded in `PREREG_R8_REV2.sha256`. It discloses that the r8 text edits themselves came from the earlier attempt. Their pre-edit baseline is the r7 register hash `8e2651bb…1717`, which the reviewer reconstructed independently.

| Finding | Disposition | Fix (visible in this patch) |
|---|---|---|
| F1 (critical): executables built under `sim/`, outside scope and scratch | **Resolved.** | `make verify`, `make replay-check` and `make stage0-verify` were run only in a copy of the workspace at `$LAB_SCRATCH/repro`, made with `rsync -a --exclude data/lab/scratch --exclude .lab ./ $LAB_SCRATCH/repro/`. After the runs, `sim/verify_regressions` and `sim/replay_f1_h1_i1_fixed_tqli` do not exist in the workspace, and no `__pycache__` was written there; all Python ran with `-B`. The revision-1 in-tree results in §5 are marked as withdrawn evidence. They are superseded by the scratch results below. The earlier attempt's write itself cannot be undone retroactively. This revision does not repeat it. |
| F2 (major): R25 accepted `B6V:13, 999` | **Resolved.** | `check_register.py` adds `B6V_EXPR` and `b6v_citations()`. Every complete citation expression is parsed: comma, semicolon, `and` and `&` continuations each become their own line token and enter R25's exact-set test. A `B6V:` mention that does not start a well-formed expression fails as "unparseable", and so does an expression glued to further characters (`13a`, `13.5`, `13-`). New controls: `cite_append_comma` (the reviewer's counterexample), `cite_append_and` and `cite_glued`. |
| F3 (major): B6-23 article rule accepted "Yukawa suppression at all separations" | **Resolved.** | `value_map_r8.json` gains `suppression_rules.B6-23` and `check_register.py` R26 applies it. Its scope is every article sentence citing B6-23 and every TR line carrying a `[reg: …B6-23…]` tag. Any such sentence or line with a suppression verb (`suppress*`, `screen*`, `damp*`, `weaken*`, `attenuat*`) must contain "displayed comparison" and "unlike estimators". It must also not contain a generaliser: `robust*`, `all/every/any separation(s)`, `in general`, `generally` or `always`. Two existing phrases are exempt because they negate or withdraw the claim: "no robust Yukawa suppression" (TR:646) and "asserting robust suppression is withdrawn" (TR:732). The rule follows the verification's minimal repair, "Restrict suppression to the displayed comparison across unlike estimators" (B6V:27). New controls: `article_b623_all_separations` (the reviewer's counterexample), `article_b623_generalised`, `article_b623_robust` and `tr_b623_screen`. A new positive control, `b623_restricted`, holds correctly restricted wording; it must exit 0, which shows the rule is not a blanket ban. |

**Rules unchanged.** R1–R23 and every threshold are untouched. The revision-2 code only adds to the r8 rules (R25, R26) that the unmerged attempt introduced, and it only tightens them. The 23 earlier r8 controls are unchanged. Their logs are byte-identical except `check_r8_negcontrol_robust.log`, where the new rule now reports three additional failures on top of the original withdrawn-token failure.

**Revision-2 results.** All are NUMERICAL_OBSERVATIONs, scoped to the register and draft bookkeeping only:

| Command | Result |
|---|---|
| `python3 -IB sim/lab/d1_register/check_register.py --brief --log data/lab/d1_register/check_pass_r8.log` | exit 0. R23 283/283; R24 283/283; R25: 15 r8 notes; R26 (rev2): 2 lines assert suppression, both qualified; R26: 0 forbidden-token hits; status-rule hash `2bf92c72b003ecd1` matches. |
| `python3 -IB sim/lab/d1_register/run_r8_negcontrols.py` | exit 0. 30 of 30 negative controls exit 1 with the expected text; 1 of 1 positive control exits 0. Logs: `data/lab/d1_register/check_r8_negcontrol_*.log`, `check_r8_poscontrol_b623_restricted.log`. |
| `check_register.py --brief` with each of `--r7-verdict B4K-22 CONFIRMED`, `--r7-factor-one`, `--r7-drop-note B6D-16` and `--retag B2-42 NUMERICAL_OBSERVATION` (logs to scratch) | each exit 1 |
| `python3 -IB sim/lab/d3_article/check_article.py` | `RESULT: PASS (0 failures)` |
| `make verify` (in `$LAB_SCRATCH/repro`) | `SUMMARY: 30 passed, 0 failed` |
| `make replay-check` (in `$LAB_SCRATCH/repro`) | `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`; `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed`; `[PASS] --self-test-fail exited with status 1 on single-field boundary corruption (1/82 failed) as required.` |
| `make stage0-verify` (in `$LAB_SCRATCH/repro`) | stage0-verify: VERIFIED OK, both optimization levels; corruption negative control passed at both levels |

Toolchain: Apple clang version 21.0.0 (clang-2100.3.34.2); Python 3.14.8.

**Limits of the checker (OPEN_QUESTION, not resolved here).** The rules are lexical, not semantic. A B6-23 suppression claim phrased without any listed verb (for example "the interaction is smaller at every R") is not caught by the trigger. Only the R26 global tokens and the requirement of "trial" apply to it. Citations written in another format (for example `VERIFICATION.md:13`) are not parsed by R25. A human review of any future B6-23 article sentence remains necessary.

**N3 scope.** Revision 2 changes only the verification tooling for the register and draft wording about the historical reduced M-FLS calculations. It implies nothing about the foundational Dynamic-Space Hypothesis.
