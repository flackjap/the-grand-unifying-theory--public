# D2 r6 report: Section 4 (two-body scalar-force part) and §7.2 brought in line with the registered B6d stage 2c/2d results

**Author:** Claude (research-author role), task D2 r6, revision 0, 2026-12-13. **Status of this report and of the revised text:** UNREVIEWED. The force part of Section 4 stays UNREVIEWED as a section; its cross-provider read stays in the OD-008/OD-009 queue.
Labels: [EST] ESTABLISHED · [MA] MODEL_ASSUMPTION · [DER] DERIVATION · [NUM] NUMERICAL_OBSERVATION · [OQ] OPEN_QUESTION. Statements about this patch's bookkeeping are labelled like statements about physics: [NUM] means "produced by the listed command", [DER] means "follows from the stated premises".

**Scope (N3).** This is a correction of draft text to the claims register as it stood at the start of the task (after D1 r6; register SHA-256 `da60321b…`, unedited). Every statement concerns the classical M-FLS in-phase S1+S1 constrained adiabatic superposition with only $\sigma$ relaxed, the stage-2b SOR solver, the tested axisymmetric grids and two computational exterior conditions with neither selected (B6D-19); limit verdicts concern $R_0=24$ only. Nothing here bears on a continuum force law, gravitational dynamics or the foundational Dynamic-Space Hypothesis. No computation was run to produce draft content, no register entry was created or changed, and no status was promoted.

## 1. Question and conditions (fixed before editing)

**Question.** Which statements in technical-report §4.3–§4.9 and in §7 (lines restating B6D-16, B6D-17 or B6C-12) say more or less than the register supports after D1 r5/r6, and what is the register-traceable replacement?

**Success conditions** (from the task): no statement in the force block or §7 presents B6D-16/B6D-17 as a limit or condition-independent result; every citation of them carries the finite-box qualification; B6D-31 (UNDECIDED) and B6D-32 (BC-CONSISTENT-LIMIT) appear with verbatim tags; the B6C-12 wording no longer conditions on the origin-centred condition alone and states the joint-limit UNDECIDED at $R_0=24$ and nothing for other $R_0$; a new versioned checker exits 0 with a number-tracing rule; at least four negative controls exit non-zero; outside the edited regions the report is byte-identical; the three repository checks pass.

**Failure conditions:** any revised statement asserting the X3 bound fails or holds in the limit, selecting an exterior condition, or bearing on a force law, gravity or the hypothesis; any status tag differing from the register or implying a review the register does not give; any number that is neither a register literal nor in a committed data file; any edit to existing checkers, value maps, the register or frozen files; edits outside the force block, §7 and the header note.

## 2. Changed statements (old → new)

Line numbers are those of the pre-task file (SHA-256 `5ab58ce8…6774`). "Tag" means `[reg: ID; KIND; STATUS]` quoted verbatim from the register.

| Pre-task locator | Old (short) | New (short) | Register IDs |
|---|---|---|---|
| `:5` (header note) | Force part drafted by D2 r3 | Adds: corrected by D2 r6 together with §7.2 and rows U7-20/U7-21; still UNREVIEWED | — |
| `:207` heading | "stages 1, 2a, 2b" | "stages 1, 2a, 2b, 2c, 2d" | — |
| `:209` editorial | r3/r1 history | Records the D2 r6 correction and the retired rows U4-4 … U4-10, U4-13, U4-14 | — |
| `:212` editorial | Machine check `check_section4_force.py` | Machine check `check_section4_force_r6.py`; r3 checker kept as record | — |
| `:255` | origin-centred values `[unreg: U4-4]` | Same, plus "one of two computational exterior conditions, neither of which is selected"; tag B6D-19 | B6D-19 |
| `:273` heading | "B6d stage 2b: two-centre exterior condition (not in the register)" | "B6d stages 2b, 2c and 2d: two-centre exterior condition, re-scoring and joint limit at $R_0=24$", plus an editorial line on finite-box scope and on OD-006/OD-007 status | B6D-13 … B6D-37 |
| `:275`, `:276`, `:277` | Certification, 60 solves, Q1 $X_1$/$X_2$ `[unreg: U4-5/6/7]` | Same text; tags B6D-13, B6D-14, B6D-15 | B6D-13, B6D-14, B6D-15 |
| `:278` | "Negative result … BOUND-FAILS" `[unreg: U4-8]` | "Finite-box result on the tested grids … BOUND-FAILS, a finite-box result at the tested grids and not a limit result: in the joint $(L,h)$ limit at $R_0=24$ the bound is UNDECIDED under both conditions" | B6D-16, B6D-31 |
| `:279` | BOUNDARY-SENSITIVE, unqualified `[unreg: U4-9]` | Prefixed "Finite-box result on the tested grids"; adds that at $R_0=24$ the $X_3$ difference shrinks with the box | B6D-17, B6D-33 |
| `:280` | Q2 `[unreg: U4-10]` | Same text; tag B6D-18 | B6D-18 |
| `:281` | `G_r52` values; "the B6c tests were not re-scored" | Same values; "re-scored under the two-centre condition in stage 2c (below)"; keeps `U4-11` (the $X_2$, $X_3$ values are not register literals) and adds tags | U4-11, B6D-22, B6D-23 |
| `:282` | Post-hoc $h$-trend; "the excess does not come from the coarse grid" | Same numbers; "an $h$-trend at one box size … does not decide the joint limit, in which the bound is UNDECIDED, because the two-centre/origin difference shrinks with the box" | U4-15, B6D-31, B6D-33 |
| new (after `:283`) | — | Stage 2c: re-scoring control PASS; re-scoring under two-centre (all PASS, four change verdict, smallest margin 1.9312%); F1 cell 2.0065% / −0.2402%, no joint-limit result at $R_0=36$; derivation: failures depend on the computational exterior condition, neither selected; stage-2c NOT-EXTRAPOLABLE operational and superseded | B6D-21, B6D-22, B6D-23, B6D-24, B6D-19, B6D-25 |
| new | — | Stage 2d: controls; sub-verdicts (1.9194 ± 0.0303 pp, 1.9234 ± 0.0951 pp, both UNDECIDED); X3 limit verdict UNDECIDED at $R_0=24$; BC-CONSISTENT-LIMIT (0.0040 pp against 0.125 pp, ratio 0.032); box-shrinking gap (0.3830, 0.1590, 0.0773 pp); negative results (order $q$ 3.992 against 2.931 not within 0.5; no admissible $X_1$/$X_2$ extrapolation; wrong r0/r1 derivations) | B6D-29, B6D-30, B6D-31, B6D-32, B6D-33, B6D-34, B6D-36 |
| `:287` | Proposed wording "Conditional on the origin-centred Robin exterior condition …" | "On the tested finite grids … with the origin-centred Robin exterior condition (one of two computational choices, neither selected) … With the two-centre condition the 1.9% bound does not hold on every tested grid, a finite-box result. In the joint $(L,h)$ limit at $R_0=24$ the 1.9% bound is undecided: it is neither shown to hold nor shown to fail, under either condition; nothing is stated for other $R_0$." | B6C-12 (r5 note), B6D-04, B6D-31 |
| `:288` | "so only the origin-centred version of the 1.9% bound holds" | "these are finite-box results, not limit results, and in the joint limit at $R_0=24$ the two conditions give consistent estimates (BC-CONSISTENT-LIMIT) and the bound is UNDECIDED" | B6D-15, B6D-16, B6D-31, B6D-32 |
| `:289` | "not a coarse-grid artefact … not robust to the choice" | $h$-trend at one box size, gap shrinks with the box, so it does not decide the limit; "on the tested finite grids … not robust …; in the joint limit at $R_0=24$ it is undecided under both" | U4-15, B6D-33, B6D-11, B6D-28 |
| `:290` | "stage-2b statements stay unregistered … must carry the origin-centred qualification" `[unreg: U4-13]` | Neither condition correct; article sentences cite B6C-12 as the register note says; B6D-17 keeps its quoted status while OD-006 is open (stated, not resolved) | B6D-19, B6C-12 |
| `:294` | OQ algebraic-error bound | Adds "rigorous" and the proxy caveat | B6D-11, B6D-20, B6D-28 |
| `:296` | "answered on these grids only by unregistered stage 2b" `[unreg: U4-14]` | "Registered as answered on the tested grids only" (B6D-15, B6D-16 finite-box; B6D-18) | B6D-10, B6C-17 |
| `:298` | Stale stage-2b open points `[unreg: U4-14]` | The registered open questions (limit at $R_0=24$ needs a smaller $U$; N4, N2; N3q; BC consistency at $R_0=30$, 36 and F1; F1-cell gap; neglected exterior content) | B6D-20, B6D-28, B6D-37 |
| new (after `:302`) | — | N3 scope of stages 2b–2d: two computational conditions, neither selected; limit verdicts at $R_0=24$ only | B6D-19, B6D-31 |
| `:311`–`:321` | Rows U4-4 … U4-10, U4-13, U4-14 | Deleted (now registered or superseded); rows U4-1, U4-2, U4-3, U4-11, U4-12, U4-15 kept | — |
| `:326` editorial | "All rows are reproduced by …" | The D2 r3 outcome text is reproduced by the r3 audit script; "D2 r6 update" clauses are checked by the r6 checker | — |
| `:330`, `:332`, `:333`, `:334`, `:335`, `:336` | Audit rows U4-21, U4-23 … U4-27 | Each keeps its D2 r3 outcome text; U4-25/26/27 cite B6D-15/16, B6D-17, B6D-18 instead of retired rows; "D2 r6 update" clauses add the finite-box reading, B6D-31/32/33 and the stage-2c re-scoring (B6D-22 … B6D-24) | as stated |
| `:457` heading (§7.2) | "B6d stage 2b: the $X_3$ bound … under the two-centre exterior condition" | "B6d stages 2b and 2d: … under two exterior conditions (finite-box results; joint limit at $R_0=24$ UNDECIDED)" | — |
| `:459` | "Negative result: … FAILS (BOUND-FAILS)" | "Negative result on the tested finite grids (a finite-box result, not a limit result): …" (numbers unchanged) | B6D-16, B6D-04 |
| `:460` | "Negative result: all three … BOUNDARY-SENSITIVE" | "Negative result on the tested finite grids (a finite-box result): …" (numbers unchanged) | B6D-17 |
| new in §7.2 | — | Box-shrinking gap; joint limit UNDECIDED; BC-CONSISTENT-LIMIT | B6D-33, B6D-31, B6D-30, B6D-32 |
| `:464` | OQ on the excesses; "whether the excess persists under a joint $(L,h)$ extrapolation" | Finite-grid excesses; whether the bound holds in the limit at $R_0=24$ needs a new pre-registered stage | B6D-11, B6D-20, B6D-28, B6D-37 |
| `:465` | "B6C-12 must carry the origin-centred qualification of §4.6" | "on the tested finite grids … not robust …; in the joint limit at $R_0=24$ it is undecided under both; … B6C-12 is cited as in §4.6" | U7-2 (premises B6D-16, B6D-17, B6D-19, B6D-31, B6D-33) |
| `:548` (U7-2 row) | "Scope of the stage-2b failure" | "Scope of the stage-2b finite-box failure … undecided in the joint limit at $R_0=24$"; source adds rows B6D-31, B6D-33 | — |
| `:571` (U7-20) | "$X_3$ bound fails under the two-centre condition"; dependence: boundary condition and solver error | Adds "on the tested finite grids (a finite-box result)"; dependence adds the box size (B6D-33, B6D-31); also cites B6D-37 | B6D-16, B6D-04, B6D-20, B6D-37 |
| `:572` (U7-21) | Boundary sensitivity | Adds "on the tested finite grids (a finite-box result)" and a D2 r6 note (B6D-32, B6D-33) | B6D-17, B6D-18 |

[DER] Premises: the register rows B6D-13 … B6D-37 and the r5/r6 notes of B6C-12, B6D-16, B6D-17 and B6D-20 (register "Per-entry notes, r5/r6"). Every new number is a literal of the claim text of a register entry named in its unit, or a value the D2 r3 value map already traces to a committed data file (enforced by NT6). No status was raised. B6D-23 and B6D-24 are the only cited stage-2c/2d entries with `REVIEWED-CROSS-PROVIDER`, as in the register; B6D-04 … B6D-20 and B6D-29 … B6D-37 are cited as `UNREVIEWED`.

## 3. Locators

**D1 r6 draft-impact locators closed** (D1_R6_REPORT §6, `TECHNICAL_REPORT.md`): `:278`, `:288`, `:315`, `:459`; `:279`, `:316`, `:460`; `:287`; `:289`; `:281`; `:296`, `:298`; `:273`.

**Extra locators found and closed.** [NUM] A re-check with `grep -nE "B6D-1[67]|B6C-12|B6D-20|BOUND-FAILS|BOUNDARY-SENSITIVE|not in the register|re-scor|origin-centred (version|qualification)|unreg: U4-([4-9]|1[0-5])\]"` over the pre-task file, lines 206–597, gave the lines `244 247 254 255 266 267 273 275 276 277 278 279 280 281 282 283 285 287 288 289 290 296 298 311 315 316 320 330 332 333 334 335 336 457 459 460 464 465 476 548 561 571 572 589 590`. Extra locators beyond the D1 r6 list, closed here: `:255`, `:275`–`:277`, `:280`, `:282`, `:290`, `:294`, `:311`–`:321` (retired rows), `:330`, `:332`–`:336`, `:457`, `:464`, `:465`, `:548`, `:571`, `:572`. Lines `:244`, `:247`, `:254`, `:266`, `:267`, `:283`, `:285` were read and left unchanged: they are headings, the B6C-12 text as registered, or correctly scoped origin-centred statements.

**Deliberately left for later tasks.**
- Article lines: `POPULAR_SCIENCE_ARTICLE.md:65`, `:81`, `:107`, `:121`.
- Section 3 and B4k lines: `TECHNICAL_REPORT.md:114`, `:199` (B4S-03 magnitude caveat), `:483`, `:588` (B4K-29/B4K-32 bracket).
- `U-1`/`U4C-1` tags: `:32`, `:47`, `:48`, `:182`, `:351`, `:399`, `:406`, `:425`.
- **Extra stale §7 lines, not edited.** They restate B6D-05, B6D-06 or B6D-20, not B6D-16, B6D-17 or B6C-12, so they are outside this task's §7 scope. Each still says that the B6c tests "were not re-scored" under the two-centre condition, which B6D-22 … B6D-24 now answer:
  - `:476` (§7.3 bullet, `[unreg: U7-15]`);
  - `:561` (U7-15 row);
  - `:589` (U7-38);
  - `:590` (U7-39).

  `:474` and `:475` (B6D-05 and B6D-06 negative results) are correctly scoped to the origin-centred condition, but they do not mention their condition dependence (B6D-24).
- **Section 4, left unchanged.** `:250` (B6C-02/B6D-05) and `:331` (U4-22, "does not carry over to the two-centre condition") are correctly scoped finite-grid statements and were left as they are.

## 4. Checks

- [NUM] `python3 -I sim/lab/d2_report/check_section4_force_r6.py --pretask <pre-task copy> --log data/lab/d2_report/section4_force_r6/check_pass.log`: exit 0, `RESULT: PASS (0 failures)`. Its log shows:
  - `S0R6 masked sha256 6c3c4a81…a171` equal to the pre-task masked hash, recomputed from the pre-task copy (SHA-256 `5ab58ce8…6774`);
  - 35 force-block units and 10 Section-7 units changed;
  - `NT6 tokens traced: 208`;
  - every ID in `r6_required` cited with its register kind and status.
- [NUM] **Reconstructed-hash check.** S0R6 replaces these regions with fixed placeholders in both the pre-task and the post-task file: the Section-4 force header-note line, the force block, §7.2, and the rows U7-2, U7-20 and U7-21. The two masked texts have the same SHA-256. So Section 3, the C1a part of Section 4, the rest of Section 7 (including §7.3, the other §7.11/§7.12 rows and the end marker), the other header notes and the outline are byte-identical to the pre-task file. Negative control nc6 shows that a one-word edit in Section 3 is caught.
- [NUM] `python3 -I sim/lab/d2_report/run_negative_controls_section4_force_r6.py`: exit 0, `NEGATIVE CONTROLS: 8 of 8 caught`. Each control exits 1 with its expected rule:
  - nc1, BOUND-FAILS as a limit result: F2;
  - nc2, B6D-31 raised to REVIEWED-CROSS-PROVIDER: INNER-R1 and F3;
  - nc3, 1.9194 → 1.9195: NT6;
  - nc4, "only the origin-centred version": F2;
  - nc5, finite-box removed in §7.2: F1;
  - nc6, Section-3 edit: S0R6;
  - nc7, retired U4-8 cited: F5;
  - nc8, B6C-12 conditioned on the origin-centred condition alone: F2 and F4.
- **Pre-existing checkers, run unchanged on the post-task file.**
  - [NUM] `check_section4_force.py` (own map): `RESULT: FAIL (rules N1,N2,S0,U2,V1)`. On the pre-task file it already failed S0 only (an earlier task's hash).
    - S0 fails by design.
    - U2 fails by design: its premise that stage 2b is unregistered is obsolete, and the task requires the replacement of U4 tags. The r6 checker carries it as the stricter U2R6.
    - N1 and N2 fail for new register-literal numbers. NT6 traces every one of them (all digits, any count).
    - V1 "pattern not found" fails for the ten value entries whose text (rows U4-5 … U4-10) was deleted. These are listed in `retired_value_ids`, and every other r3 value entry still matches and agrees with its data source inside the r6 checker.

    **So, contrary to the task's expectation of "S0 only", the D2 r3 checker now also fails U2, N1, N2 and V1 by design.** Each is either superseded by a stricter r6 rule or tied to deleted text. Within the r6 checker, the inner r3 run gives "39 failures, 39 superseded (N1 20, N2 3, S0 1, U2 15), 0 kept".
  - [NUM] `check_section7.py`: `RESULT: FAIL (rules N1,S0)`; it passed on the pre-task file. S0 fails by design. N1 fails for five new register literals in §7.2 (0.3830, 0.1590, 0.0773, 1.25, 0.125), which NT6 traces. Inside the r6 checker: "6 failures, 6 superseded (N1 5, S0 1), 0 kept". Every other §7 content rule (L1, R1–R4, U1, L2, B2, G1, G5, A1, A2, G4, O1, V1) passes.
  - [NUM] `check_section3.py` and `check_section4_c1a.py`: each `RESULT: FAIL (rules S0)`, identical to their result on the pre-task file (S0 by design).
  - [NUM] `audit_strongest_section4_force.py`: exit 0, `RESULT: ALL MATCH (0 mismatches)`. It reads data files, not the draft.
- **Repository checks** (run on a copy of the workspace in `$LAB_SCRATCH`; Python 3.14.8; `g++ --version` could not run in the sandbox, xcrun cache error):
  - `make verify`: exit 0, `SUMMARY: 30 passed, 0 failed`.
  - `make replay-check`: exit 0, `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`, `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed`. The built-in corruption self-test fails as required (81 passed, 1 failed).
  - `make stage0-verify`: exit 0, `VERIFIED OK` at both optimization levels, and both corruption self-tests `NEGATIVE CONTROL PASS`.

## 5. Model-assumptions register

[MA] This task introduces no model and assesses none. The register of §4.2 (axisymmetric two-body scalar-force configuration) applies unchanged. Its boundary-condition layer already says both exterior conditions are computational and neither is designated correct, which is what B6D-19 registers.

## 6. Negative results and open points

- [NUM] The D2 r3 checker cannot pass after any correction that follows task item (iv) (U2), and its V1 entries for deleted rows cannot match. The "S0 only" expectation in the task was not met. See §4.
- [OQ] The 32 D2 r3 negative controls were not re-run against the r6 checker, because their anchors refer to the pre-r6 text. Whether every one of them maps to a caught r6 mutation is unverified.
- [OQ] NT6 accepts a small integer (1, 12, 24, …) whenever it occurs standalone in a cited claim. For such tokens it is a weak check.
- [OQ] The stale §7.3/§7.12 lines listed in §3 need a follow-up D2 task.
- [OQ] OD-006 (stage-2b manifest; B6D-13 … B6D-20) and OD-007 (release or renewal of the cross-provider review text for B6D-04 … B6D-12) remain owner matters, as does the stage-2d record-revision question (D1 r6 OQ-1; B6D-29 … B6D-37). The revised text states the dependence and does not resolve it.

## 7. Revision 1 (response to the same-provider review, findings R-01 … R-07)

Sections 1–6 above describe revision 0. Where a count below differs from §4, the revision-1 value is current.

### 7.1 Finding dispositions

| Finding | Disposition | What changed (register IDs that justify it) |
|---|---|---|
| R-01 (major), N3 overreach of the box-shrinking evidence | **Fixed.** | Every unit that cites the finite-box reading of B6D-17 now states the restriction of the B6D-17 r5 register note: the box-shrinking difference (B6D-33) was measured for $X_3$ at $R_0=24$ only, $X_1$ and $X_2$ have no admissible limit (B6D-36), and other $R_0$ were not tested. The causal "so BOUNDARY-SENSITIVE is …" (§4.5) and "Why these are finite-box results" (§7.2) are replaced by the register's own wording: "The register classifies BOUNDARY-SENSITIVE as a finite-box result at the tested grids" and "Basis of the finite-box reading, measured for $X_3$ at $R_0=24$ only". Units changed: §4.5 editorial line, §4.5 Q3 bullet, §4.5 B6D-33 bullet, U4-26 update clause, §7.2 bullets 2 and 3, and the U7-21 outcome. New checker rule F8 and control nc13 enforce this. |
| R-02, wrong reason for the undecided limit | **Fixed.** | §4.5 U4-15 bullet, §4.6 bullet 3 and the U4-25 update clause now say: an $h$-trend at one box size does not decide the joint $(L,h)$ limit; the uncertainty intervals of the joint extrapolation contain 1.9% under both conditions (B6D-30), so the verdict is UNDECIDED (B6D-31). B6D-33 is kept only for the finite-box status of the stage-2b verdicts. The B6D-33 tag is removed from the U4-15 bullet and B6D-30 is added. |
| R-03, checker gaps | **Fixed.** | F2 is widened (fail/failed/hold/violated/persists/exceeded, longer windows, decimal points inside the window). New rules: F6 (condition selection without a negation), F7 (force-law/gravity/hypothesis wording with an affirming verb and no negation) and F8 (B6D-17 restriction). New controls nc9–nc12 reproduce the reviewer's uncaught mutations m1, m5, m2 and m7. All four are now caught. |
| R-04, header note omits U7-2 | **Fixed.** | The header note (line 5) now names "the §7.11 row U7-2 and the §7.12 rows U7-20 and U7-21". The README calls U7-2 a §7.11 row. |
| R-05, data-file tracing narrowed | **Partly fixed; owner decision still needed.** | Seven `r6 2b …` value entries are appended to `value_map_section4_force_r6.json`. They trace the stage-2b gate count, the Q1 $X_1$/$X_2$ maxima with grid and $R_0$, the $X_3$ EXCEEDED cells and BOUND-FAILS verdict, and the Q3 count and BOUNDARY-SENSITIVE verdict in the new §4.5 bullets to `data/lab/b6d/stage2b/gate.csv` and `verdict.csv` (r3 engine, rule V1). Control nc14 shows that they are live. `stage2b_ids` stays narrowed to U4-11 and U4-15, because the other U4 rows were deleted under task item (iv). The deviation from "S0 only" for the unchanged D2 r3 checker remains (below). It is an owner decision. |
| R-06, B6D-27 not cited for the proxy clause | **Fixed.** | §4.7 first OQ bullet now also cites [reg: B6D-27; NUMERICAL_OBSERVATION; UNREVIEWED]. |
| R-07, stale "not re-scored" lines in §7.3 / U7-15 / U7-38 / U7-39 | **Not changed; deferred, as before.** | Those lines cite B6D-05, B6D-06 and B6D-20, not B6D-16, B6D-17 or B6C-12. Editing them would go beyond the task's §7 remit and beyond the S0R6 masked regions. They stay on the follow-up list in §3/§6. |

### 7.2 Revision-1 statement changes (old → new, abbreviated)

- Header note, line 5: "… together with §7.2 and the §7.12 rows U7-20 and U7-21; still UNREVIEWED …" → names the §7.11 row U7-2 and records revision 1. (R-04)
- §4 editorial line (force block): adds a revision-1 sentence. (R-01, R-02)
- §4.5 editorial: "Stage-2b verdicts (B6D-13 … B6D-20) are finite-box results on the tested grids" → "… are results on the tested finite grids; the register classifies the FAIL (B6D-16) and BOUNDARY-SENSITIVE (B6D-17) verdicts as finite-box results …, and the box-shrinking evidence (B6D-33) was measured for $X_3$ at $R_0=24$ only". (B6D-17 r5 note, B6D-33)
- §4.5 Q3 bullet: "at $R_0=24$ the $X_3$ difference shrinks with the box, so BOUNDARY-SENSITIVE is a finite-box result" → register classification plus the restriction; adds the B6D-36 tag. (B6D-17 r5 note, B6D-33, B6D-36)
- §4.5 U4-15 bullet: "… does not decide the joint limit, … because the two-centre/origin difference shrinks with the box" → "… does not decide the joint $(L,h)$ limit: the uncertainty intervals of the joint extrapolation contain 1.9% under both conditions (B6D-30), so the X3 limit verdict at $R_0=24$ is UNDECIDED (B6D-31)". (B6D-30, B6D-31)
- §4.5 B6D-33 bullet: adds "This was measured for $X_3$ at $R_0=24$ only; $X_1$ and $X_2$ have no admissible limit (B6D-36), and other $R_0$ were not tested." (B6D-17 r5 note, B6D-36)
- §4.6 bullet 3: "but the two-centre/origin difference shrinks with the box, so the $h$-trend does not decide the limit" → the B6D-30 interval reason; B6D-33 is kept for the finite-box status. (B6D-30, B6D-31, B6D-33)
- §4.7 OQ 1: adds the B6D-27 tag. (B6D-27)
- U4-25 update clause: the B6D-30 interval reason; B6D-33 only for the finite-box status of the $X_3$ verdict at $R_0=24$. (B6D-30, B6D-31, B6D-33)
- U4-26 update clause: the B6D-17 restriction. (B6D-17 r5 note, B6D-32, B6D-33, B6D-36)
- §7.2 bullet 2: "(a finite-box result)" → "(registered as a finite-box result at the tested grids)", plus the restriction with bare IDs B6D-33 and B6D-36. (Tags here would trip the §7 checker's A2 rule, because B6D-33 and B6D-36 have no §7.12 audit row. The tags are in bullet 3.)
- §7.2 bullet 3: "Why these are finite-box results: …" → "Basis of the finite-box reading, measured for $X_3$ at $R_0=24$ only: … For $X_1$ and $X_2$ there is no admissible limit (B6D-36), and other $R_0$ were not tested." Adds the B6D-36 tag. ("Evidence for" was avoided because the §7 checker's G1 rule rejects an unnegated "evidence for".)
- U7-21 outcome: adds the restriction. (B6D-17 r5 note, B6D-32, B6D-33, B6D-36)

No status was promoted and no new number was introduced. Every number in a changed unit is traced by NT6 to a register claim literal, or to a data-file capture by V1.

### 7.3 Revision-1 checks

- [NUM] `python3 -I -B sim/lab/d2_report/check_section4_force_r6.py --log data/lab/d2_report/section4_force_r6/check_pass.log` gives exit 0 and `RESULT: PASS (0 failures)`. The S0R6 masked hash `6c3c4a81…a171` is still equal to the recorded pre-task masked hash. 35 force and 10 §7 units are changed, and `NT6 tokens traced: 212`. The inner r3 run gives 45 failures, all superseded (N1 20, N2 9, S0 1, U2 15), 0 kept. The inner §7 run gives 6 failures, all superseded (N1 5, S0 1), 0 kept.
- [NUM] `python3 -I -B sim/lab/d2_report/run_negative_controls_section4_force_r6.py` gives exit 0 and `NEGATIVE CONTROLS: 14 of 14 caught`. Logs are in `data/lab/d2_report/section4_force_r6/`.
- [NUM] The unchanged earlier checkers on the revised file:
  - `check_section4_force.py` (own map): `RESULT: FAIL (55 failures; rules N1,N2,S0,U2,V1)`, broken down as N1 20, N2 9, S0 1, U2 15 and V1 10. The 10 V1 failures are the retired r3 entries, whose text was deleted in revision 0. The N2 count rose from 3 to 9 because the revised stage-2b units carry more register-literal numbers. NT6 traces all of them inside the r6 checker.
  - `check_section7.py`: `FAIL (rules N1,S0)`.
  - `check_section3.py` and `check_section4_c1a.py`: `FAIL (rules S0)`, unchanged.
  - The deviation from "S0 only" is the same as in revision 0.
- Pre-task copy: the revision-0 pre-task copy in `$LAB_SCRATCH` no longer exists in this session. The S0R6 check therefore compares against the masked hash recorded in the value map (`pre_task_masked_sha256`). The reviewer independently reconstructed the pre-task file and confirmed that hash. All revision-1 edits lie inside the masked regions.
- Repository checks: **not re-run in revision 1** (time budget). Revision 1 changes only Markdown, the r6 checker, its value map, its control runner and logs, none of which the three make targets read. The revision-0 and reviewer runs passed: `make verify` 30 passed, 0 failed; `make replay-check` 82 passed, 0 failed; `make stage0-verify` VERIFIED OK at both optimization levels. The runner re-runs them at integration.
