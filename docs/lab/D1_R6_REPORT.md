# D1 r6 report: review records of B6d stages 2c/2d and B4k steps 3c/5, new B4k entries, and two model assumptions

**Author:** Claude (research-author role), task D1 r6, revision 0, 2026-12-13. **Status of this report:** UNREVIEWED.
Labels: [EST] ESTABLISHED · [MA] MODEL_ASSUMPTION · [DER] DERIVATION · [CC] CONDITIONAL_CONSTRUCTION · [NUM] NUMERICAL_OBSERVATION · [HYP] HYPOTHESIS · [OQ] OPEN_QUESTION. Statements about this patch's bookkeeping are labelled like statements about physics: [NUM] means "produced by the listed command", and [DER] means "follows from the stated premises".

**Scope (N3).** Every register statement touched here concerns only the classical M-FLS model as implemented (register-wide N3 sentence). B6D statements concern the in-phase S1+S1 constrained adiabatic superposition with only σ relaxed, the stage-2b SOR solver and the tested grids, with two computational exterior conditions and neither selected (B6D-19); the limit verdicts concern $R_0=24$ only. B4K statements concern the $l=0$ linearization: the finite-difference matrices, or the continuum quadratic form in $\mathbf X_{\rm pos,rad}$, as each entry states. Nothing here bears on the foundational Dynamic-Space Hypothesis. A failure or a non-promotion here is a statement about review bookkeeping, not about M-FLS.

## 1. Question and conditions (fixed before editing)

**Question.** Under the unchanged D1 r2 status rule, which register entries do the review records committed since r5 support, and at what status? What must be added so that every preregistered verdict, negative result and open question of B4k steps 3c and 5 has exactly one register entry? Does any existing entry or draft sentence say more than these results support?

**Success conditions.** The extended checker passes with the status-rule hash unchanged. An r5 row snapshot, taken before any r6 edit, shows all 265 r5 rows unchanged in Claim, Kind, Scope and Source. Each of B6D-21 … B6D-37 has a mapping row whose status equals the rule outcome. The item-level crosswalk for steps 3c and 5 is checker-enforced. There are at most 20 new entries, and every number in them is checked. Step 5's verdict words are kept. At least five negative controls exit 1. The three repository checks pass.

**Failure conditions.** Any status above or below the rule outcome. Any promotion resting on a daily report, a STATE summary, a PR title or this task's own review. Any edit to the status rule, existing checks, thresholds, existing observation cells, OD wording, the stage-2b manifest, research reports, drafts, frozen files or review records. Any r6 text that presents the 1.9% bound as holding or failing in the joint limit, selects an exterior condition, states that (A2)–(A4) are proven, or extends a limit verdict to other $R_0$.

## 2. What changed

- [NUM] Snapshot before any edit: `python3 -IB sim/lab/d1_register/make_r5_rows_sha256.py publication/2026-12/CLAIMS_REGISTER.md` printed `265 41bd240c9bd93c44c61ade158e94c2e83630e530ae9a1bd921d4859d26bad7f1` (rows, and SHA-256 of the unedited r5 register). Output: `sim/lab/d1_register/r5_rows_sha256.json`. The row hash is the unchanged `make_r4_rows_sha256.row_hashes`.
- [NUM] On this snapshot the r5 checker exited 1 before any r6 edit: `python3 -I sim/lab/d1_register/check_register.py --brief` gave `RESULT: FAIL (7 problems)`. The review records of seven tasks (t1211-05364a, t1212-275287, t1212-7c23c7, t1212-999423, t1212-b1a18a, t1212-bb57b0, t1212-bd74a9) were not accounted for. r6 accounts for all seven: four as artifacts and three as other records.
- [NUM] Pass: `python3 -I sim/lab/d1_register/check_register.py --brief --log data/lab/d1_register/check_pass_r6.log`, exit 0, `RESULT: PASS (all numeric tokens mapped and matched)`, 283 entries. Its log reports, among others: `R14: 248 of 248 r4 rows unchanged`; `R17: 265 of 265 r5 rows unchanged in Claim, Kind, Scope and Source`; `R15: 52 source items` (r5) and `R15: 38 source items (claim=11, limitation=4, open=7, prediction=7, result=3, verdict=6), 38 crosswalk rows` (r6); `R16: … none affirming a limit hold/fail`; `R18: 8 verdict words checked; … all negated`; and the status-rule hash `2bf92c72…` (R10).
- [NUM] 18 new entries: B4K-29 … B4K-44 (16), B4S-42 and C1A-34. That is within the limit of 20. Every numeric token in them has a value spec in `sim/lab/d1_register/value_map_r6.json`. Data specs read `data/lab/b4k/step3c/bracket.csv` (end points, $N$, signs, `dgeev` moduli) and `data/lab/b4k/step5/results.csv` (the negative eigenvalue at $r_{\max}=40$ and the maximum residual, as an upper bound). Quote specs read the cited report line as standalone numbers. One assertion checks that the first-order prediction lies strictly inside both brackets (B4K-34). B4S-42 and C1A-34 contain no numeric token.
- [NUM] Checker changes are additive. New: the r6 files, the r6 mapping-table heading, R17, a rule-based item extractor for R15 (`report_items_rules`; r5 specs still use `report_items`), R18 and the flag `--tamper-sums`. Nothing of r1–r5 is relaxed. All 39 earlier negative-control commands listed in the r3–r5 documentation and the README were re-run against the extended checker (in memory, logs not regenerated). Every one still exits 1.
- [MA] Both exterior conditions remain computational choices; none is selected (B6D-19). The status rule is applied, not amended.

## 3. B6D-21 … B6D-37: per-entry mapping and status (before → after)

[DER] Premises: the unchanged D1 r2 rule (hash `2bf92c72…`), the committed records, and `check_pass_r6.log` (artifact lines `B6d-s2c` and `B6d-s2d`).

- **Stage `2c`.** Accepting record `t1212-bd74a9/r1-antigravity-inv238.json` (cross-provider, revision 1, integrated). The report label is "**Revision r1**" (`REPORT_STAGE2C.md:7`). The merge line PR #77 @ `b3bc614a1b12` matches the record (`2026-12-12-lab-20261212-1402-2125.md:393`). Rule (h) is **verified**: all 12 files of `data/lab/b6d/stage2c/SHA256SUMS.txt`, and `PREREG_STAGE2C.md` against `PREREG_STAGE2C.sha256.txt`.
- **Stage `2d`.** Record `t1212-999423/r0-antigravity-inv246.json` (cross-provider, accept, integrated, revision **0**). The report label is "revision r2" (`REPORT_STAGE2D.md:3`). The merge line PR #78 matches. Rule (h) is **verified** (16 files of `data/lab/b6d/stage2d/SHA256SUMS.txt`). **Blocking (rule definition "Accepting record", rule a):** record revision r0 ≠ cited revision r2, so there is no accepting record. The checker reports `NOT VALID (record revision r0 differs from cited revision r2)`. This is recorded, not worked around (§8, OQ-1).

| Entry | Record | Disposition(s) | Coverage | Rule (h) | Status r5 → r6 |
|---|---|---|---|---|---|
| B6D-21 | 2c r1 | [8] | partial ("certified" not stated) | verified (12 + 1 files) | UNREVIEWED → UNREVIEWED |
| B6D-22 | 2c r1 | [8], [9] | partial (strict form of (c) not stated) | verified | UNREVIEWED → UNREVIEWED |
| B6D-23 | 2c r1 | [8] | **full** | verified | UNREVIEWED → **REVIEWED-CROSS-PROVIDER** |
| B6D-24 | 2c r1 | [9] | **full** | verified | UNREVIEWED → **REVIEWED-CROSS-PROVIDER** |
| B6D-25 | 2c r1 | [4] | partial (supersession by 2d not stated) | verified | UNREVIEWED → UNREVIEWED |
| B6D-26 | 2c r1 | [0], [1] | partial: finding (B6D2C-R1-03 names the "driver writes its two text files" premise) | verified | UNREVIEWED → UNREVIEWED |
| B6D-27 | 2c r1 | [2], [3], [7] | partial (2a/2b row reproduction, "none failed" not stated) | verified | UNREVIEWED → UNREVIEWED |
| B6D-28 | 2c r1 | [1] | partial (OQ: questions not posed) | verified | UNREVIEWED → UNREVIEWED |
| B6D-29 | 2d r0 | [2] | partial | verified (16 files) | UNREVIEWED → UNREVIEWED (no accepting record) |
| B6D-30 | 2d r0 | [0] | full | verified | UNREVIEWED → UNREVIEWED (no accepting record) |
| B6D-31 | 2d r0 | [0], [9] | full | verified | UNREVIEWED → UNREVIEWED (no accepting record) |
| B6D-32 | 2d r0 | [1] | full | verified | UNREVIEWED → UNREVIEWED (no accepting record) |
| B6D-33 | 2d r0 | none | none | verified | UNREVIEWED → UNREVIEWED |
| B6D-34 | 2d r0 | [6] | partial | verified | UNREVIEWED → UNREVIEWED |
| B6D-35 | 2d r0 | [3], [5] | partial | verified | UNREVIEWED → UNREVIEWED |
| B6D-36 | 2d r0 | [7] | partial | verified | UNREVIEWED → UNREVIEWED |
| B6D-37 | 2d r0 | [9] | partial (OQ) | verified | UNREVIEWED → UNREVIEWED |

[NUM] The checker enforces that each status equals the rule outcome (rule i). Each mapping row (register "Per-entry notes, r6: review mapping") carries the record path, revision, commit prefix and PR, the disposition indices with verbatim quotes, and the coverage justification. B6D-30, B6D-31 and B6D-32 would be promoted to `REVIEWED-CROSS-PROVIDER` if the owner ruled that a `continue_from` task's r0 record satisfies the lineage label r2. r6 does not anticipate that ruling.

**Promotion means only what rule (j) says.** B6D-23 and B6D-24 are reviewed as worded: the F1 cell's two finite-grid values, and the condition dependence of the B6D-05 failure. Neither selects a condition. Neither says anything about a joint limit at $R_0=36$.

## 4. New entries (B4k steps 3c and 5; two model assumptions)

| Entry | Kind | Content (short) | Record / disposition | Status |
|---|---|---|---|---|
| B4K-29 | NUM | `(0.90,0.1,60)` CERTIFIED, bracket, gates | 3c r0 [0], [2], [3] full | REVIEWED-SAME-PROVIDER |
| B4K-30 | NUM | `(0.30,0.1,60)` CERTIFIED | 3c r0 [1], [2], [3] full | REVIEWED-SAME-PROVIDER |
| B4K-31 | NUM | `dgeev` moduli OUTSIDE, ratio bounds | 3c r0 [5] full | REVIEWED-SAME-PROVIDER |
| B4K-32 | DER | Rule (a) FAIL attributable to split-type error; FAIL stays counted; modulus reading not registered | 3c r0 [6] full, caveat F2 | REVIEWED-SAME-PROVIDER |
| B4K-33 | NUM | B4S-03 magnitude is a `dgeev` value, factor 2.43–2.48 above λ* | 3c r0 [7] full, caveat F2 | REVIEWED-SAME-PROVIDER |
| B4K-34 | NUM | Prediction inside both brackets (width only) | none | UNREVIEWED |
| B4K-35 | OQ | `dgeev` mechanism; cross-provider review pending | 3c r0 [10] partial | UNREVIEWED |
| B4K-36 | DER | Q1 ONE-SIDED-DERIVED | 5 r0 [0], [1], [9] full | REVIEWED-SAME-PROVIDER |
| B4K-37 | DER | Q2 (A4) REDUCED-TO-STATED-CONDITION; $n^-\ge1$ unconditional | 5 r0 [2], [6], [9] full | REVIEWED-SAME-PROVIDER |
| B4K-38 | DER | Q3 (A2) REDUCED-TO-STATED-CONDITION; $\ker K_V=\mathrm{span}\,f$ | 5 r0 [3], [6], [9] full, caveat F1 | REVIEWED-SAME-PROVIDER |
| B4K-39 | DER | FD counts transfer in no direction (G1–G3) | 5 r0 [4] full, caveat F4 | REVIEWED-SAME-PROVIDER |
| B4K-40 | DER | Continuum Dirichlet balls kernel-blind | 5 r0 [5] full, caveat F5 | REVIEWED-SAME-PROVIDER |
| B4K-41 | CC | Robin bracketing, $(C_{\rm Rob})$ not evaluated | 5 r0 [6] full | REVIEWED-SAME-PROVIDER |
| B4K-42 | NUM | Q4 CONFIRMED (FD matrices only) | 5 r0 [8], [9] full | REVIEWED-SAME-PROVIDER |
| B4K-43 | HYP | Neumann bracketing may be lossy by one | 5 r0 [7] full, caveat F3 | REVIEWED-SAME-PROVIDER |
| B4K-44 | OQ | OQ5-1 … OQ5-5 | 5 r0 [7] partial | UNREVIEWED |
| B4S-42 | MA | M-FLS field equations as used in the drafts (`U-1`) | none | UNREVIEWED |
| C1A-34 | MA | $M_g/M_i\equiv4\pi C/E$ is an imposed identification (`U4C-1`) | none | UNREVIEWED |

[DER] Rule (h) for both B4k artifacts is verified (log lines `B4k-s3c` and `B4k-s5`): the committed outputs on the first manifest lines, and each preregistration against its hash file. The remaining manifest lines list uncommitted scratch files and cannot be checked; this is stated in the mapping file. Both records are same-provider, so `REVIEWED-SAME-PROVIDER` is the ceiling. None of these entries may carry a headline claim.

[DER] Wording constraints, enforced by R18. Step 5's verdict words appear exactly and match the report's verdict table (`REPORT_STEP5.md:145–148`): ONE-SIDED-DERIVED, REDUCED-TO-STATED-CONDITION (twice) and CONFIRMED; CONFIRMED is scoped to the finite-difference matrices. In the r6 entries and the r6 sections of the register, every sentence with "proven", "established", "stable" or "stability" carries a negation in the same clause. No sentence affirms that the 1.9% bound holds or fails.

**Model-assumptions register (neutrality §3) for the two MA entries.**

| Layer | B4S-42 (`U-1`) | C1A-34 (`U4C-1`) |
|---|---|---|
| Physical ontology | Two continuous classical fields; reading them as dynamical space is a candidate interpretation (`IMPOSED`) | Scalar charge read as gravitational mass (`IMPOSED`, interpretive) |
| Mathematical model | $\sigma_{tt}-\Delta\sigma+2\lvert\psi\rvert^2\sigma=0$, $\psi_{tt}-\Delta\psi+\sigma^2\psi=0$, $\sigma(\infty)=1$, global $U(1)$ (`IMPOSED`) | The identity $4\pi C\sigma_\infty=E$ is `DERIVED` (C1A-01); the $M_g/M_i$ reading is `IMPOSED` |
| Geometric facets | Flat $\mathbb R^{1,3}$, imposed; no effective metric | No effective metric computed; not a derived metric property |
| Discretization / regulator / BCs | Not applicable (a model statement); each numerical entry states its own | Not applicable |
| Excitation ladder | Not applicable | Not applicable |
| Result type | Model assumption | Model assumption (identification) |
| Scope (N3) | Classical M-FLS as implemented; not the foundational hypothesis or other model classes | Stationary finite-energy M-FLS solutions under C1A-01's premises; not gravity or GR |

[MA] Neither entry adds a physical axiom. Each registers an assumption that the drafts already make (`TECHNICAL_REPORT.md:32`, `:182`; `:351`, `:425`). Family placement is bookkeeping (PN-R6-MA).

## 5. Coverage of steps 3c and 5

[NUM, `check_pass_r6.log`, second R15 line] The authoritative item-level table is "Coverage crosswalk, r6" in the register. R15 extracts **38 items** from the reports themselves, using the rules in `value_map_r6.json`:
- Step 3c: §0 verdict-table rows (2), §0 result bullets (3), `[OPEN_QUESTION]` bullets (2).
- Step 5: §4 verdict-table rows (4), §5 binding-prediction bullets P1–P6 (7, P3′ included), §7 claims-table rows C1–C11 (11), `OQ5-` bullets (5), §10 limitation bullets (4).

Each item maps to exactly one entry. That entry cites the item's line and is named in the B4k coverage row. The open questions land on the OPEN_QUESTION entries B4K-35 and B4K-44. Neither report has a section headed "negative results". Their negative results are therefore extracted from the verdict rows (`dgeev` OUTSIDE), the §0 bullets (FAIL stays counted; B4S-03 magnitude), claims C5, C7 and C9, and the limitation bullets. This choice of extraction sections is the author's judgement and is open to review.

**Existing entries partly answered (notes only; texts and statuses unchanged).**
- B4K-19: the bracket has now been run (B4K-29, B4K-31, B4K-32), at same-provider level. B4K-19 stays `UNREVIEWED` with partial mapping.
- B4K-26: narrowed. $n^-\ge1$ and $\ker K_V$ are derived; (A2) and the (A4) count stay ASSUMED, reduced to $\ker K_{UW}=\{0\}$ and $n^-(K_{UW})\le1$.
- B4K-27: OQ-1 is partly answered (B4K-36, B4K-39, B4K-40), OQ-2 is reduced (B4K-38) and OQ-3 is untouched. The entry stays `REVIEWED-SAME-PROVIDER`.
- Also noted: B4K-12, B4S-03, C1A-01 and B6C-12 (register "Per-entry notes, r6: qualifications of existing entries").

## 6. Draft-impact list (drafts not edited)

[DER] Premises: the r6 register statuses and notes above, and a read of the drafts' current text. Each line below says more than, or less than, the r6 register supports, or carries a stale tag.

| Locator | Current text (short) | Why stale after r6 |
|---|---|---|
| `publication/2026-12/TECHNICAL_REPORT.md:32`, `:47`, `:48`, `:182` | `[unreg: U-1]` on the field equations | Now registered as B4S-42 (MODEL_ASSUMPTION, UNREVIEWED); the tag should become `[reg-unrev: B4S-42]` |
| `TECHNICAL_REPORT.md:351`, `:399`, `:406` | `[unreg: U4C-1]` | Now registered as C1A-34 (MODEL_ASSUMPTION, UNREVIEWED) |
| `TECHNICAL_REPORT.md:425` | U4C-1 row: "Proposed for a later D1 task: add it as a MODEL_ASSUMPTION entry" | Done (C1A-34) |
| `TECHNICAL_REPORT.md:114`, `:199` | Largest Re λ 1.320615e-7 (B4S-03) with no magnitude caveat | B4K-33: a `dgeev` value a factor 2.43–2.48 above the certified eigenvalue on that matrix (verdict unaffected) |
| `TECHNICAL_REPORT.md:483` | "the (0.90,0.1,60) FAIL has no bracket and is unattributed" | Bracket run; FAIL attributable to a `dgeev` split-type error and still counted (B4K-29, B4K-32; same-provider) |
| `TECHNICAL_REPORT.md:588` | U7-37 POSSIBLE-ARTEFACT, "untested by an exact bracket" | Tested (B4K-32); the FAIL stays counted |
| `TECHNICAL_REPORT.md:278`, `:288`, `:315`, `:459` | Stage-2b two-centre $X_3$ bound "FAILS"/"EXCEEDED"; "only the origin-centred version of the 1.9% bound holds" | Since r5 these are finite-box results at the tested grids (B6D-33). In the joint limit at $R_0=24$ the bound is UNDECIDED (B6D-31, `UNREVIEWED`: stage-2d record blocked). The draft states the superseded reading without that qualification |
| `TECHNICAL_REPORT.md:279`, `:316`, `:460` | BOUNDARY-SENSITIVE as an unqualified negative result | Finite-box result (B6D-33); joint limits BC-CONSISTENT (B6D-32, `UNREVIEWED`) |
| `TECHNICAL_REPORT.md:287` | Proposed B6C-12 wording "Conditional on the origin-centred Robin exterior condition" | The r4 qualifier "only with the origin-centred condition" was superseded in r5 (B6C-12 r5 note) |
| `TECHNICAL_REPORT.md:289` | "not a coarse-grid artefact … the 1.9% bound is not robust to the choice" | The box-size dependence (B6D-33) and the UNDECIDED limit (B6D-31) are not mentioned |
| `TECHNICAL_REPORT.md:281` | G_r52 values 1.9312% and −0.2402% as descriptive stage-2b numbers | Now B6D-22 (UNREVIEWED) and **B6D-23 (REVIEWED-CROSS-PROVIDER)**; condition dependence of B6D-05 is **B6D-24 (REVIEWED-CROSS-PROVIDER)** |
| `TECHNICAL_REPORT.md:296`, `:298` | Open: "whether the $X_3$ excess persists under a joint $(L,h)$ extrapolation … a re-scoring of B6c tests (a)–(c) under the two-centre condition" | Re-scoring done (B6D-22 … B6D-24); joint limit UNDECIDED (B6D-31) |
| `TECHNICAL_REPORT.md:273` | Heading "B6d stage 2b … (not in the register)" | Stage 2b has been registered since r4 (B6D-13 … B6D-20). This was already stale before r6 |
| `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md:65` | Two-centre "third bound … fails", values 1.9015% and 1.9263% | Finite-box result; the limit is UNDECIDED (B6D-31, B6D-33). The test-(a)/F1 condition dependence (B6D-24) is now `REVIEWED-CROSS-PROVIDER` |
| `POPULAR_SCIENCE_ARTICLE.md:121` | "boundary dependence of the two-body bounds rest on … B6D-16, B6D-17" | Those are finite-box verdicts; B6D-24 is the cross-provider-reviewed statement of condition dependence (B6D-05 only) |
| `POPULAR_SCIENCE_ARTICLE.md:81` | Continuum count "only under three assumptions", (A4) for the zero count | (A4) is now reduced to $n^-(K_{UW})\le1$ and (A2) to $\ker K_{UW}=\{0\}$; $n^-\ge1$ is derived (B4K-37, B4K-38, same-provider). (A2) and (A4) are still not proven, so the "conditional" wording stays correct but is now less precise than the register |
| `POPULAR_SCIENCE_ARTICLE.md:107` | "Whether the linearized count holds in the continuum … is open [B4K-17, B4K-27]" | Still open. B4K-27 is partly answered (r6 note): box counts transfer in no direction (B4K-39) |

[NUM] The list was made by `grep -n` over the two drafts for the affected IDs and for "1.9", "two-centre", "BOUNDARY-SENSITIVE", "dgeev", "U-1" and "U4C-1" (commands in the structured result). Lines that cite an affected entry only as an unchanged status tag are not listed. The list may be incomplete for paraphrases that name no entry.

## 7. Negative controls (each exits 1; logs in `data/lab/d1_register/`)

| # | Mutation (in memory only) | Command flags | Log | Caught by |
|---|---|---|---|---|
| 1 | Promotion without a covering disposition | `--promote B4K-34 REVIEWED-SAME-PROVIDER` | `check_r6_negcontrol_promote.log` | R11: exceeds the rule outcome (rule (d): coverage none) |
| 2 | Corrupted step-5 number | `--corrupt B4K-42:4.567` | `check_r6_negcontrol_step5_corrupt.log` | R3: quote 4.560 not on `REPORT_STEP5.md:165` |
| 3 | Dropped crosswalk item | `--drop-crosswalk REPORT_STEP5.md:199` | `check_r6_negcontrol_drop_crosswalk.log` | R15: item mapped 0 times |
| 4 | Edited r5 observation cell | `--flip-text B6D-28 'which was not measured' 'which was measured'` | `check_r6_negcontrol_r5_cell.log` | R17 only (B6D-28 is not an r4 row) |
| 5 | Rule (h) hash mismatch | `--tamper-sums data/lab/b4k/step5/SHA256SUMS.txt` | `check_r6_negcontrol_hash.log` | Rule (h): B4k-s5 not valid, B4K-36 … B4K-43 exceed the outcome |
| 6 | Stage-2d promotion despite the revision mismatch | `--promote B6D-30 REVIEWED-CROSS-PROVIDER` | `check_r6_negcontrol_s2d_promote.log` | R11: no valid accepting record |
| 7 | (A4) stated as proven | `--flip-text B4K-37 'so (A4) is not proven' 'so (A4) is proven'` | `check_r6_negcontrol_overclaim.log` | R18 |
| 8 | Step-5 verdict word changed | `--flip-text B4K-36 '**ONE-SIDED-DERIVED**' '**TWO-SIDED-DERIVED**'` | `check_r6_negcontrol_verdict_word.log` | R18 |
| 9 | Stability claimed | `--flip-text B4K-29 'it is not a stability' 'it is a stability'` | `check_r6_negcontrol_stability.log` | R18 |

All commands are `python3 -I sim/lab/d1_register/check_register.py --brief <flags> --log <log>`.

**Negative result about my own check (fixed before commit).** The first version of R18 accepted any negator anywhere in a sentence, and control 7 exited 0: "…, which is not evaluated (B4K-44), so (A4) is proven." passed. A 60-character window still exited 0. R18 now requires the negation in the same clause, before the word (text after the last `,`, `;` or `:`). Control 7 then exits 1. Two sentences in my own revision note had to be reworded to satisfy the stricter rule. R18 is a lexical guard. It cannot catch an overclaim worded without its trigger words, for example "(A4) holds".

## 8. Open questions and unresolved points

- [OQ] **OQ-1 (owner matter).** Does a `continue_from` task's own record revision (t1212-999423 r0) satisfy an artifact's lineage revision label (r2)? Under the rule as written it does not, and B6D-29 … B6D-37 stay `UNREVIEWED`. Changing this needs a dated amendment of the rule, which only the owner can authorize.
- [OQ] The coverage judgements are the author's. B6D-21 ("certified"), B6D-22 (strict form of (c)) and B6D-27 were read strictly as partial. A reviewer may judge one of them full. Conversely, the full mappings of B4K-33 and B4K-36 rest on reading "is a `dgeev` value" and "lower bounds only" as covered by the quoted statements.
- [OQ] B4S-42 and C1A-34 have no review record. Since they register assumptions, a later D1 task could ask a reviewer to confirm only their wording.
- [OQ] Cross-provider review of steps 3c and 5 (B4K-35) and of this register revision. Both join the OD-008 queue.

## 9. Repository checks (summary lines only)

Run on a copy of the workspace in `$LAB_SCRATCH` (toolchain Apple clang 21.0.0, Python 3.14.8):
- `make verify`: exit 0, `SUMMARY: 30 passed, 0 failed`.
- `make replay-check`: exit 0, `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`, `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed`; the built-in corruption self-test fails as required (81 passed, 1 failed).
- `make stage0-verify`: exit 0, `VERIFIED OK` at both optimization levels; both corruption self-tests `NEGATIVE CONTROL PASS`.
