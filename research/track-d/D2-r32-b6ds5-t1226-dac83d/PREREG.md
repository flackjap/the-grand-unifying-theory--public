# PREREG — D2 r32 + D1 r23 (task t1226-dac83d): correction-only application of the B6d stage-5a and stage-5b outcomes

Author: Claude (research-author role). Written and sealed before any edit to `publication/2026-12/CLAIMS_REGISTER.md` or `publication/2026-12/TECHNICAL_REPORT.md`. The seal is the SHA-256 in `PREREG.sha256.txt`.

## 0. Question, success and failure conditions (fixed here)

**Question.** Since the merged stage-5a (t1226-4862d7) and stage-5b (t1226-994c1b) certificate decisions, which draft statements about B6d solver algebraic error are stale or inexact? Can the register and the technical report be brought into exact agreement with the seven-cell certificate state (P1, S1–S4, C1, C2; C3 not certified) as a correction only? That means no status change, and no executed existing checker changes its outcome.

**Success** (TASK success criteria, restated):
- this PREREG is sealed before any draft edit;
- the exact-rational ratio re-check reproduces 0.118259 (C1) and 0.0956433 (C2) at the printed precision;
- the register gains exactly one appended D1 r23 section, its first 1506 lines are byte-identical, and every status row is unchanged;
- every target ends as APPLIED or DEFERRED-CHECKER-CONFLICT, and none is dropped;
- the wording keeps N3 and the per-cell conditions, never calls C3 certified or its HOLDS verdict confirmed or refuted, and transfers no certificate;
- the task checker passes and all its negative controls are rejected;
- the tag audit shows 0 mismatches before and after;
- the three repository checks pass on a scratch copy.

**Failure:**
- any Kind, Status or Reviews change;
- any edit to an earlier record, frozen checker or frozen file;
- any solver, certificate or bound computation;
- any C3 wording that is used as evidence about its verdict;
- any certificate extended beyond its own row;
- a report edit applied although an executed checker changed outcome;
- an unreported ratio disagreement;
- a mandatory-check failure;
- an out-of-scope write.

## 1. Pre-edit state (recorded before the seal)

| file | lines | SHA-256 |
|---|---|---|
| `publication/2026-12/CLAIMS_REGISTER.md` | 1506 | `43d2afa6d5bedd2ac567444f8294b055fda7389aec61120cbb119a8972090c8b` |
| `publication/2026-12/TECHNICAL_REPORT.md` | 1154 | `e3f157c9103858f6ab676fb34f3b6664c139f58f792f3a95da936c457f5ebaa6` |
| `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md` | 127 | `13eb381e710cce1925d745a73c73c1cd02bbb6ae8a1d2257d68ca6303fe3f210` |

A full pre-edit copy of the workspace was made in `$LAB_SCRATCH/before` at 2026-12-26T10:09:41Z. Authoritative sources, cited as recorded and not re-derived (MODEL_ASSUMPTION, procedural):
- `research/track-b/B6d-two-body-solver-control/alg-bound-s5a-t1226-4862d7/REPORT.md` §2, §3, §7 and §8;
- `data/lab/b6d/alg_bound_s5a-t1226-4862d7/bounds.csv`;
- `research/track-b/B6d-two-body-solver-control/alg-bound-s5b-t1226-994c1b/REPORT.md` §2, §7 and §8;
- `data/lab/b6d/alg_bound_s5b-t1226-994c1b/bounds.csv` and `repro.csv`.

## 2. Recorded target search

Command: `python3 -I sim/lab/d2_r32_b6ds5-t1226-dac83d/search.py --root $LAB_SCRATCH/before --out data/lab/d2_r32_b6ds5-t1226-dac83d/targets.csv`. It searches the three drafts line by line with the fixed patterns P1–P7 in `search.py`:
- P1: `MODERATE`;
- P2: "five" near cert/cells/finite-grid;
- P3: "awaiting stage 5b", stage 5a/5b, s5a/s5b and the two task ids;
- P4: `G_r80` R0=24 two-centre;
- P5 and P6: `G_ref` and `G_h16` at R0=36 origin, plus the r22 joint phrase;
- P7: "P1, S1–S4".

Classification rule: a hit is a TARGET if the line states one of the following:
- the certificate state of the three MODERATE cells;
- the five-cell certificate list;
- "awaiting stage 5b";
- the uncertified status of `G_ref` R0=36 origin X2, `G_r80` R0=24 two-centre X3 or `G_h16` R0=36 origin X2.

Otherwise the hit is NOT-TARGET, with a reason.

Result (15 hit lines; full current text and line SHA-256 in `targets.csv`):

| # | file:line | patterns | class | current content (summary; full text in targets.csv) |
|---|---|---|---|---|
| T1 | CLAIMS_REGISTER.md:1488 | P2 | TARGET | r22 introduction: "the five finite-grid certificates of records …" |
| T2–T12 | CLAIMS_REGISTER.md:1492–1502 | P1 P2 P4 P5 P6 | TARGET | the 11 r22 note rows (r22/L323, r22/B6D-09, r22/B6D-11, r22/B6D-16, r22/B6D-20, r22/B6D-28, r22/B6C-15, r22/B6C-16, r22/L1088, r22/B6D-16-r5, r22/B6D-20-r5). Each says "certificates exist for five cells only" and "including the three MODERATE uncertified cells (…)"; 1495 also says "the cells `G_h32` and `G_r80` at R0=24 are uncertified" |
| T13 | CLAIMS_REGISTER.md:1506 | P1 P2 P7 | TARGET | D1 r22 revision note: "the five finite-grid B6d algebraic-error certificates P1 and S1–S4"; "The three MODERATE uncertified cells … stay open" |
| T14 | TECHNICAL_REPORT.md:378 | P1 P2 P4 P5 P6 | TARGET | model-assumptions row "Other numerical choices": "certificates exist for five cells only … including the three MODERATE uncertified cells (…)" |
| — | CLAIMS_REGISTER.md:240 | P2 | NOT-TARGET | r5 revision note, "five auxiliary B6C-12 cells"; not a B6d algebraic-error statement |

- POPULAR_SCIENCE_ARTICLE.md: 0 hits. No article line states the MODERATE-cell status, so there is no proposal for the article.
- No line says "awaiting stage 5b".
- The twelve report lines already DEFERRED-CHECKER-CONFLICT in D2 r31 (440, 445, 477, 682, 683, 793, 814, 843, 1107, 1115, 1117, 1118) do not match P1–P7. They are not targets here. Their r31-held proposals are, however, noted in the closing register paragraph as predating stage 5a/5b.

## 3. Ratio re-check (run before the seal; no bound computed)

Command: `python3 -I sim/lab/d2_r32_b6ds5-t1226-dac83d/ratio_recheck.py --out data/lab/d2_r32_b6ds5-t1226-dac83d/ratio_recheck.csv`. Exact `fractions` quotient of the committed `B_tot_pp_rounded_up` and `margin_pp_rounded_down` strings, compared via `%.6g` with the stage-5a REPORT §2 printed ratios.

Result:
- C1: 31669780/267800693 = 0.118259;
- C2: 183523100/1918827833 = 0.0956433;
- `RATIO_RECHECK: PASS`.

Pre-seal script correction (disclosed). The first version also required the printed B_tot string to be at least the sum of the printed B_alg and B_eval strings. That check failed for C1: B_tot `1.583489e-03` equals B_alg `1.583489e-03`, and B_eval is `4.146e-12`. Each string is rounded up separately at 7 significant digits, so that inequality is not implied, and the check was wrong to require it. It is now informational. The conservative ratio (B_alg string + B_eval string)/margin is also reported. It is 0.118259 for C1 and 0.0956433 for C2, both below 1. No verdict rule or threshold of any earlier record is touched.

## 4. Exact proposed wording

It is held as data in `sim/lab/d2_r32_b6ds5-t1226-dac83d/edits.py`, reproduced verbatim in §8 below, and applied by `python3 -I sim/lab/d2_r32_b6ds5-t1226-dac83d/edits.py --root . --tr378 {APPLIED|DEFERRED}`:
- (a) Register: one appended section "### Per-entry notes, r23: …". It contains an introduction, the state statement Q23, one note row per target line T1–T13, and a closing paragraph. The closing paragraph has two fixed variants, depending on the line-378 disposition. No existing line is altered.
- (b) Report line 378: exactly one segment (OLD378, from "Finite-grid algebraic-error certificates exist for five cells only" to "two-centre, X3).") is replaced by NEW378. Every other byte of the line, including labels, tags and the cell count, is kept.

Pre-seal screening (disclosed; not a draft edit). The wording was applied to a scratch copy (`$LAB_SCRATCH/trialA`) and the 30 checker invocations of §5 were run. A first NEW378 draft contained the tokens HOLDS and BOUND-HOLDS. It changed the normalised problem list of the frozen `check_section4_force_r6.py`: two new NT6 messages said that the verdict tokens BOUND-HOLDS and HOLDS on force line 40 are not literals of a register entry named in the unit. The wording was then changed to "its committed verdict" and "the origin X2 aggregate (`stage2/verdict.csv:117`)". The text in §8 is the screened version. It was also chosen so that the r31 checker's sealed rules hold:
- the word "certified" does not appear in a clause that names `G_r80`, or `G_ref`/`G_h16` at R0=36, without "MODERATE";
- no owner-decision ID appears in the register tail;
- "answered" never appears without "partly".

These r31 rules predate stage 5a. The wording states the certificates as "certificates exist for seven cells", which is accurate. This is disclosed as a wording constraint imposed by a frozen checker, not as a weakening.

## 5. Checker-conflict rule (binding)

Executed existing checkers are the 27 invocations of the r31 list (`sim/lab/d2_r31_b6dalg-t1226-cf809a/existing_checkers.py`) plus `check_r31.py`, `check_r31.py --pretask` and `evidence.py --out <scratch dir in the copy>` of D2 r31. All are run unmodified by `sim/lab/d2_r32_b6ds5-t1226-dac83d/existing_checkers.py` on a full before-copy and a full after-copy. The normalisation is that of r31 (hex digests, "N vs M lines" totals and NT6 ID lists masked; count lines dropped).

A report target is **APPLIED** only if every executed checker keeps its exit code and a byte-identical normalised problem list between the before-copy and the after-copy. The comparison script is `compare_checkers.py`. Otherwise the line is restored to its pre-edit bytes and recorded as **DEFERRED-CHECKER-CONFLICT**, with the failing checker and its new or removed message. It falls under the already-open owner decision on superseding the frozen checker, and no new owner question is raised. The register block is part of both states. If the register block itself changes a checker outcome, the task fails, because the register qualification is the deliverable. Invocations that exit 2 with an argparse "required" message are NOT-EXECUTED (as in r31). The `evidence.py` written outputs `LINE_DIFF_R31` and `REGISTER_PREFIX` are also compared.

## 6. Task checker (written after the seal; rules fixed here)

`check_r32.py` checks the following rules:
- R1: the register's first 1506 lines are byte-identical (prefix SHA-256 = §1).
- R2: exactly one r23 heading, after the r22 revision note; there is no second new `##` heading.
- R3: entry rows, Kind, Status and Reviews cells are identical (r31 `reg_rows`).
- R4: the report differs from the pre-edit text at most on line 378, and only if line 378 is APPLIED; the line count is unchanged.
- R5: Q23 contains the ratio strings `0.118259` and `0.0956433`, the condition `1e-10`, "(iv) was not available", `NOT-CERTIFIED`, "neither confirmed nor contradicted", `2/12`, "partly answered", `UNDECIDED (B6D-31)`, and "no bound on discretisation, box, continuum or joint-limit error".
- R6: no r23 clause or line-378 clause says that C3 or `G_h16` R0=36 is "certified" or "covered" (a NOT- prefix is allowed), or that its verdict is "confirmed", "refuted" or "wrong" (only the phrase "neither confirmed nor contradicted" is allowed).
- R7: each of T1–T13 is named in exactly one r23 row.
- R8: the frozen files and earlier records are unchanged (SHA-256 list).
- R9: NEW378, if applied, contains "seven cells", `C1`, `C2`, "NOT-CERTIFIED", "neither confirmed nor contradicted", `1e-10`, "tolerance-proxy check not available", `2/12`, and keeps all labels and tags.

Negative controls (each on a scratch copy, each must be rejected):
- K1: wrong C1 ratio;
- K2: wrong C2 ratio;
- K3: C2 `1e-10` condition removed;
- K4: C3 described as certified;
- K5: a register Status cell changed;
- K6: aggregate coverage changed from 2/12 to 3/12;
- K7: a register prefix line altered;
- K8: C3 verdict called confirmed;
- K9: a report line other than 378 altered;
- K10: one r23 row removed.

## 7. Deviations policy

Any deviation after the seal is disclosed in REPORT.md. It never changes a verdict rule, threshold or existing checker.

## 8. Exact wording (verbatim from edits.py)


### 8.1 Report line 378, segment replaced (OLD378)

```text
Finite-grid algebraic-error certificates exist for five cells only, P1 (`G_ref`, `R0=24`, two-centre, $\lvert X_3-1\rvert$), S1 (`G_h16`, `R0=24`, two-centre, $\lvert X_3-1\rvert$), S2 (`G_h32`, `R0=36`, origin, $X_2-1$), S3 (`G_h32`, `R0=36`, origin, $\lvert X_3-1\rvert$) and S4 (`G_r52`, `R0=36`, origin, $X_1-1$); for each, a certificate bounds the algebraic plus floating-point evaluation error of the committed discrete $\sigma$ system below the verdict margin (figures: `data/lab/b6d/alg_bound_synthesis-t1225-35a8c1/recheck.csv`), conditional on per-cell premises (S1: A3–A6 of the stage-4b report, where A4, the uncertified `1e-10` F allowance, and A5, the inferred `G_h16` tool equivalence, are S1-specific; P1, S2, S3 and S4: the stage-1 report §3 mathematics, `Lemma 1` to `Proposition 4`, with its `premises 1–4`); for every other B6d solve the algebraic error is not bounded, including the three MODERATE uncertified cells (`G_h16` and `G_ref` at `R0=36`, origin, X2; `G_r80` at `R0=24`, two-centre, X3).
```

### 8.2 Report line 378, replacement (NEW378)

```text
Finite-grid algebraic-error certificates exist for seven cells only, P1 (`G_ref`, `R0=24`, two-centre, $\lvert X_3-1\rvert$), S1 (`G_h16`, `R0=24`, two-centre, $\lvert X_3-1\rvert$), S2 (`G_h32`, `R0=36`, origin, $X_2-1$), S3 (`G_h32`, `R0=36`, origin, $\lvert X_3-1\rvert$), S4 (`G_r52`, `R0=36`, origin, $X_1-1$), C1 (`G_ref`, `R0=36`, origin, $X_2-1$) and C2 (`G_r80`, `R0=24`, two-centre, $\lvert X_3-1\rvert$); for each, a certificate bounds the algebraic plus floating-point evaluation error of the committed discrete $\sigma$ system below the verdict margin (figures: `data/lab/b6d/alg_bound_synthesis-t1225-35a8c1/recheck.csv` for P1 and S1–S4, `data/lab/b6d/alg_bound_s5a-t1226-4862d7/bounds.csv` for C1 and C2, verdict BOUND-BELOW-MARGIN), conditional on per-cell premises (S1: A3–A6 of the stage-4b report, where A4, the uncertified `1e-10` F allowance, and A5, the inferred `G_h16` tool equivalence, are S1-specific; P1, S2, S3 and S4: the stage-1 report §3 mathematics, `Lemma 1` to `Proposition 4`, with its `premises 1–4`; C1 and C2: the stage-1 `Lemma 1`, `Corollary 2` and `Proposition 3`, re-checked per matrix in the stage-5a report, and for C2 also the inherited uncertified `1e-10` F allowance, with the stage-3 tolerance-proxy check not available for it); for every other B6d solve the algebraic error is not bounded, including the third MODERATE cell (`G_h16` at `R0=36`, origin, X2), which is NOT-CERTIFIED by the fail-closed reproduction rule of the stage-5b report (one `E_tot` string mismatch, no bound), so its committed verdict is neither confirmed nor contradicted, and the origin X2 aggregate (`stage2/verdict.csv:117`) stays not covered (`2/12`).
```

### 8.3 Register: appended block, variant APPLIED (the DEFERRED variant differs only in its last paragraph, 8.4)

```markdown

### Per-entry notes, r23: B6d algebraic-error stage-5a and stage-5b outcomes (qualifications of existing entries)

Additive notes (D1 r23, 2026-12-26; UNREVIEWED until the cross-provider review of task t1226-dac83d). No existing line is changed, including the r22 block above, and no Claim, Kind, Status, Reviews, Scope, Source or label cell is changed; no promotion is applied. Each note below names one existing line and qualifies it by the r23 certificate state Q23. Where Q23 and an r22 clause differ, Q23 states the current certificate state; every other part of the r22 notes stands as written.

**Q23, r23 certificate state (DERIVATION; premises: the committed stage-5a and stage-5b records as recorded, `research/track-b/B6d-two-body-solver-control/alg-bound-s5a-t1226-4862d7/REPORT.md` §2, §3 and §7 with `data/lab/b6d/alg_bound_s5a-t1226-4862d7/bounds.csv`, and `research/track-b/B6d-two-body-solver-control/alg-bound-s5b-t1226-994c1b/REPORT.md` §2 and §7 with `data/lab/b6d/alg_bound_s5b-t1226-994c1b/bounds.csv` and `data/lab/b6d/alg_bound_s5b-t1226-994c1b/repro.csv`; not re-derived; status unchanged).** Finite-grid algebraic-error certificates exist for seven cells only. Five are P1 and S1–S4, as stated in the r22 notes and under their r22 per-cell premises. Two were certified BOUND-BELOW-MARGIN in record t1226-4862d7 (stage 5a): C1 (`G_ref`, R0=36, origin, $X_2-1$; `data/lab/b6d/stage2/verdict.csv:107`; $B_{\rm tot}$ 1.583489e-03 pp against the margin 1.339003465e-02 pp, $B_{\rm tot}$/margin 0.118259) and C2 (`G_r80`, R0=24, two-centre, $\lvert X_3-1\rvert$; `data/lab/b6d/stage2b/verdict.csv:37`; $B_{\rm tot}$ 1.835231e-03 pp against the margin 1.918827833e-02 pp, $B_{\rm tot}$/margin 0.0956433). The premises of C1 and C2 are Lemma 1, Corollary 2 and Proposition 3 of the stage-1 report, re-checked per matrix in stage 5a. C2 is in addition conditional on the inherited, uncertified force-evaluation allowance `F_EVAL_UNCERT = 1e-10` (stage-3 PREREG §4), and the stage-3 tolerance-proxy check (iv) was not available for C2. The third MODERATE cell, C3 (`G_h16`, R0=36, origin, X2; `data/lab/b6d/stage2/verdict.csv:113`), is NOT-CERTIFIED in record t1226-994c1b (stage 5b) by the fail-closed reproduction rule: one committed stopped-iterate string, E_tot, did not reproduce byte for byte, and no bound was obtained. The committed HOLDS verdict of C3 is neither confirmed nor contradicted by that outcome. The origin-centred X2 BOUND-HOLDS aggregate (`data/lab/b6d/stage2/verdict.csv:117`, 12 constituents) stays not covered, with 2/12 constituents certified (S2, C1). Each certificate concerns only its own verdict row and only the algebraic plus floating-point evaluation error of its committed discrete $\sigma$ system of the B6d M-FLS constrained adiabatic two-body configuration; it gives no bound on discretisation, box, continuum or joint-limit error and transfers to no other cell. For every other B6d solve the algebraic error is not bounded. B6D-11, B6D-20 and B6D-28 stay partly answered, with unchanged Kind and Status, and the joint limit at R0=24 stays UNDECIDED (B6D-31).

| Item | Line qualified | Entries | Note |
|---|---|---|---|
| r23/L1488 | `CLAIMS_REGISTER.md:1488` (r22 introduction) | — | "the five finite-grid certificates" is read as the five certificates P1 and S1–S4, which are five of the seven of Q23. The review-record sentence is unchanged; no review record of records t1226-4862d7 or t1226-994c1b is cited here. |
| r23/L1492 | `CLAIMS_REGISTER.md:1492` (r22/L323, on `CLAIMS_REGISTER.md:323`) | B6D-09, B6D-11, B6D-05 | The r22 clauses "Finite-grid algebraic-error certificates exist for five cells only" and "including the three MODERATE uncertified cells (`G_h16` and `G_ref` at R0=36, origin, X2; `G_r80` at R0=24, two-centre, X3)" are superseded by Q23: seven certified cells; C1 and C2 BOUND-BELOW-MARGIN under their premises, C2 conditional on the 1e-10 allowance and without the proxy check; C3 NOT-CERTIFIED, with its HOLDS verdict neither confirmed nor contradicted. The B6D-05 part of the r22 note is unchanged: the test (a) row stays UNCERTIFIED and nothing bounds its capped side. |
| r23/L1493 | `CLAIMS_REGISTER.md:1493` (r22/B6D-09, on `CLAIMS_REGISTER.md:669`) | B6D-09 | The r22 clauses "Finite-grid algebraic-error certificates exist for five cells only" and "including the three MODERATE uncertified cells (`G_h16` and `G_ref` at R0=36, origin, X2; `G_r80` at R0=24, two-centre, X3)" are superseded by Q23: seven certified cells; C1 and C2 BOUND-BELOW-MARGIN under their premises, C2 conditional on the 1e-10 allowance and without the proxy check; C3 NOT-CERTIFIED, with its HOLDS verdict neither confirmed nor contradicted. "Converged" stays a stopping rule, not an error bound. |
| r23/L1494 | `CLAIMS_REGISTER.md:1494` (r22/B6D-11, on `CLAIMS_REGISTER.md:671`) | B6D-11 | The r22 clauses "Finite-grid algebraic-error certificates exist for five cells only" and "including the three MODERATE uncertified cells (`G_h16` and `G_ref` at R0=36, origin, X2; `G_r80` at R0=24, two-centre, X3)" are superseded by Q23: seven certified cells; C1 and C2 BOUND-BELOW-MARGIN under their premises, C2 conditional on the 1e-10 allowance and without the proxy check; C3 NOT-CERTIFIED, with its HOLDS verdict neither confirmed nor contradicted. B6D-11 stays partly answered; its Kind (OPEN_QUESTION) and Status are unchanged. It stays open for every converged $\sigma$-solve outside the seven cells. |
| r23/L1495 | `CLAIMS_REGISTER.md:1495` (r22/B6D-16, on `CLAIMS_REGISTER.md:699`) | B6D-16 | The r22 clauses "Finite-grid algebraic-error certificates exist for five cells only" and "including the three MODERATE uncertified cells (`G_h16` and `G_ref` at R0=36, origin, X2; `G_r80` at R0=24, two-centre, X3)" are superseded by Q23: seven certified cells; C1 and C2 BOUND-BELOW-MARGIN under their premises, C2 conditional on the 1e-10 allowance and without the proxy check; C3 NOT-CERTIFIED, with its HOLDS verdict neither confirmed nor contradicted. The r22 clause "the cells `G_h32` and `G_r80` at R0=24 are uncertified" is narrowed: `G_r80` at R0=24 (two-centre, $\lvert X_3-1\rvert$) is C2, a certified HOLDS constituent, which the BOUND-FAILS aggregate (`data/lab/b6d/stage2b/verdict.csv:40`) does not need; `G_h32` at R0=24 stays uncertified. The P1 and S1 statements, the aggregate and B6D-16 are unchanged. |
| r23/L1496 | `CLAIMS_REGISTER.md:1496` (r22/B6D-20, on `CLAIMS_REGISTER.md:703`) | B6D-20 | The r22 clauses "Finite-grid algebraic-error certificates exist for five cells only" and "including the three MODERATE uncertified cells (`G_h16` and `G_ref` at R0=36, origin, X2; `G_r80` at R0=24, two-centre, X3)" are superseded by Q23: seven certified cells; C1 and C2 BOUND-BELOW-MARGIN under their premises, C2 conditional on the 1e-10 allowance and without the proxy check; C3 NOT-CERTIFIED, with its HOLDS verdict neither confirmed nor contradicted. B6D-20 stays partly answered for its first item, with unchanged Kind and Status; C2 adds a certified HOLDS cell and no excess, and the other two-centre solves outside the seven cells stay open. |
| r23/L1497 | `CLAIMS_REGISTER.md:1497` (r22/B6D-28, on `CLAIMS_REGISTER.md:711`) | B6D-28 | The r22 clauses "Finite-grid algebraic-error certificates exist for five cells only" and "including the three MODERATE uncertified cells (`G_h16` and `G_ref` at R0=36, origin, X2; `G_r80` at R0=24, two-centre, X3)" are superseded by Q23: seven certified cells; C1 and C2 BOUND-BELOW-MARGIN under their premises, C2 conditional on the 1e-10 allowance and without the proxy check; C3 NOT-CERTIFIED, with its HOLDS verdict neither confirmed nor contradicted. B6D-28 stays partly answered, with unchanged Kind and Status; its other items are not touched. |
| r23/L1498 | `CLAIMS_REGISTER.md:1498` (r22/B6C-15, on `CLAIMS_REGISTER.md:985`) | B6C-15, B6D-11 | The r22 clauses "Finite-grid algebraic-error certificates exist for five cells only" and "including the three MODERATE uncertified cells (`G_h16` and `G_ref` at R0=36, origin, X2; `G_r80` at R0=24, two-centre, X3)" are superseded by Q23: seven certified cells; C1 and C2 BOUND-BELOW-MARGIN under their premises, C2 conditional on the 1e-10 allowance and without the proxy check; C3 NOT-CERTIFIED, with its HOLDS verdict neither confirmed nor contradicted. The capped solves still carry no algebraic-error certificate; for the converged solves B6D-11 stays partly answered. |
| r23/L1499 | `CLAIMS_REGISTER.md:1499` (r22/B6C-16, on `CLAIMS_REGISTER.md:986`) | B6C-16, B6D-11, B6D-12 | The r22 clauses "Finite-grid algebraic-error certificates exist for five cells only" and "including the three MODERATE uncertified cells (`G_h16` and `G_ref` at R0=36, origin, X2; `G_r80` at R0=24, two-centre, X3)" are superseded by Q23: seven certified cells; C1 and C2 BOUND-BELOW-MARGIN under their premises, C2 conditional on the 1e-10 allowance and without the proxy check; C3 NOT-CERTIFIED, with its HOLDS verdict neither confirmed nor contradicted. "the algebraic error outside the five certified cells" is read as outside the seven cells of Q23 (B6D-11, partly answered); the $F_{\rm corr}$ order (B6D-12) is not touched. |
| r23/L1500 | `CLAIMS_REGISTER.md:1500` (r22/L1088, on `CLAIMS_REGISTER.md:1088`) | B6D-28 | The r22 clauses "Finite-grid algebraic-error certificates exist for five cells only" and "including the three MODERATE uncertified cells (`G_h16` and `G_ref` at R0=36, origin, X2; `G_r80` at R0=24, two-centre, X3)" are superseded by Q23: seven certified cells; C1 and C2 BOUND-BELOW-MARGIN under their premises, C2 conditional on the 1e-10 allowance and without the proxy check; C3 NOT-CERTIFIED, with its HOLDS verdict neither confirmed nor contradicted. The crosswalk row stays read as partly answered (B6D-28). |
| r23/L1501 | `CLAIMS_REGISTER.md:1501` (r22/B6D-16-r5, on `CLAIMS_REGISTER.md:1123`) | B6D-16, B6D-27, B6D-28 | The r22 clauses "Finite-grid algebraic-error certificates exist for five cells only" and "including the three MODERATE uncertified cells (`G_h16` and `G_ref` at R0=36, origin, X2; `G_r80` at R0=24, two-centre, X3)" are superseded by Q23: seven certified cells; C1 and C2 BOUND-BELOW-MARGIN under their premises, C2 conditional on the 1e-10 allowance and without the proxy check; C3 NOT-CERTIFIED, with its HOLDS verdict neither confirmed nor contradicted. The finite-box reading of the FAIL verdict and the P1 and S1 statements are unchanged. |
| r23/L1502 | `CLAIMS_REGISTER.md:1502` (r22/B6D-20-r5, on `CLAIMS_REGISTER.md:1125`) | B6D-20, B6D-27, B6D-28 | The r22 clauses "Finite-grid algebraic-error certificates exist for five cells only" and "including the three MODERATE uncertified cells (`G_h16` and `G_ref` at R0=36, origin, X2; `G_r80` at R0=24, two-centre, X3)" are superseded by Q23: seven certified cells; C1 and C2 BOUND-BELOW-MARGIN under their premises, C2 conditional on the 1e-10 allowance and without the proxy check; C3 NOT-CERTIFIED, with its HOLDS verdict neither confirmed nor contradicted. The P1 and S1 statement is unchanged; "for the other cells the question stays open" is read as: open for every cell outside the seven of Q23, with C2 certified for its own HOLDS verdict row only. |
| r23/L1506 | `CLAIMS_REGISTER.md:1506` (D1 r22 revision note) | B6D-11, B6D-20, B6D-28, B6D-31 | "the five finite-grid B6d algebraic-error certificates P1 and S1–S4" and "The three MODERATE uncertified cells ... stay open" are superseded by Q23: two of the three MODERATE cells (C1, C2) are certified BOUND-BELOW-MARGIN and the third (C3) is NOT-CERTIFIED. The joint-limit inputs stay open, and the rest of that note stands. |

**What r23 records (correction only; no status change).** The r23 notes above qualify 13 existing register lines (1488, 1492 to 1502, 1506) to the seven-cell certificate state Q23. No Kind, Status, Reviews, Scope, Claim or Source cell is changed and no promotion is applied. The companion D2 r32 edit corrects `TECHNICAL_REPORT.md:378` in place to the same state. The twelve technical-report lines left DEFERRED-CHECKER-CONFLICT by D2 r31 (440, 445, 477, 682, 683, 793, 814, 843, 1107, 1115, 1117, 1118) are unchanged; their texts proposed in D2 r31 predate stage 5a and stage 5b, so any later application must first restate them to Q23. Report: `docs/lab/D2_R32_REPORT.md`.
```

### 8.4 Register closing paragraph, variant DEFERRED

```markdown
**What r23 records (correction only; no status change).** The r23 notes above qualify 13 existing register lines (1488, 1492 to 1502, 1506) to the seven-cell certificate state Q23. No Kind, Status, Reviews, Scope, Claim or Source cell is changed and no promotion is applied. The companion D2 r32 edit of `TECHNICAL_REPORT.md:378` is DEFERRED-CHECKER-CONFLICT, so that line still states the five-cell state and Q23 is the authoritative qualification. The twelve technical-report lines left DEFERRED-CHECKER-CONFLICT by D2 r31 (440, 445, 477, 682, 683, 793, 814, 843, 1107, 1115, 1117, 1118) are unchanged; their texts proposed in D2 r31 predate stage 5a and stage 5b, so any later application must first restate them to Q23. Report: `docs/lab/D2_R32_REPORT.md`.
```
