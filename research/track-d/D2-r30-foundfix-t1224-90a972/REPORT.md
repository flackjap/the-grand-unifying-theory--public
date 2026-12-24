# D2 r30: correction-only closure of the 16 non-FAITHFUL foundation-unit findings of audit t1224-7274e3 (task t1224-90a972)

- **Author:** Claude (research-author role), 2026-12-24. Same-provider author; cross-provider review (Antigravity) pending. This is not peer review.
- **Preregistration:** [`PREREG.md`](PREREG.md), SHA-256 `88d96040540fd0e5c469a667b33bd7d6144d8e40a3b28f7bbb59cb4a28367073` in [`PREREG.sha256.txt`](PREREG.sha256.txt). It was sealed at 2026-12-24T09:21:00Z, before the first edit to the report. The reads made before sealing are listed in PREREG §3.
- **Changed file:** `publication/2026-12/TECHNICAL_REPORT.md` (SHA-256 `679336d0…2e1a` → `a0c90edd13f35ea2695fd23e0d729edaf850b6d89f8dafc4316518bb719268ad`, 1152 → 1154 lines).
- **Scripts:** `sim/lab/d2_report/foundfix-t1224-90a972/` (stdlib only, `python3 -I`; see its `README.md`). **Data:** `data/lab/d2_report/foundfix-t1224-90a972/`.

**Labels.** Every statement carries one of `[ESTABLISHED]`, `[MODEL_ASSUMPTION]`, `[DERIVATION]`, `[CONDITIONAL_CONSTRUCTION]`, `[NUMERICAL_OBSERVATION]`, `[HYPOTHESIS]` or `[OPEN_QUESTION]`. **N3 scope of the whole record** `[MODEL_ASSUMPTION]` (protocol premise): this is a text and provenance correction of 16 lines of one draft against the live claims register and the committed primary records in this snapshot. It bears on no physics, on no model's validity, and not on the foundational Dynamic-Space Hypothesis. It changes no register cell and resolves no owner decision.

## 1. Question, success and failure conditions

`[MODEL_ASSUMPTION]` (protocol). The question and the success and failure conditions are those in PREREG §§1 and 10, fixed before any edit. In short: re-check each of the 16 findings against primary lines. Then give it a disposition (APPLIED, APPLIED-MODIFIED or CHALLENGED). Correct the accepted ones by one-line-for-one-line replacement, with no register change and with OD-005, OD-010 and OD-014 left open.

## 2. Results at a glance

- `[NUMERICAL_OBSERVATION]` All 16 findings are confirmed: 9 APPLIED (U001, U009, U010, U023, U043, U060, U083, U084, U092), 7 APPLIED-MODIFIED (U042, U055, U081, U082, U085, U090, U091), 0 CHALLENGED. In five of its proposals the audit has a fact, locator or source wrong. These are listed in §4.
- `[NUMERICAL_OBSERVATION]` The line diff gives `LINE_DIFF: PASS`. The changed lines are exactly 45, 60, 61, 79, 166, 167, 195, 200, 375–379 and 461–463. Two lines are appended (an empty line, then the D2 r30 editorial line), and nothing is inserted or deleted above them. Command: `python3 -I sim/lab/d2_report/foundfix-t1224-90a972/line_diff.py --log data/lab/d2_report/foundfix-t1224-90a972/line_diff.log`. The log holds the full before and after text of every changed line.
- `[NUMERICAL_OBSERVATION]` The checker gives `RESULT: PASS` on the revised report. All tags on the changed lines (R6) match the live register on ID, Kind and Status. Command: `python3 -I sim/lab/d2_report/foundfix-t1224-90a972/check_foundation_current.py --log data/lab/d2_report/foundfix-t1224-90a972/check.log`.
- `[NUMERICAL_OBSERVATION]` On the pre-task text (rebuilt and digest-verified), the checker reproduces 16 of 16 findings: `PRETASK_REPRODUCTION: PASS (16/16 findings)`. Command: the same with `--pretask --log …/check_pretask.log`.
- `[NUMERICAL_OBSERVATION]` Negative controls: 13 of 13 are rejected (`CONTROLS: 13/13 rejected -> PASS`). They include a reinserted `[unreg: U-1]` (K1), a reinserted `:106` (K2), a single-rule B4K-12 count (K3), an upgraded B4K-25 Status (K4) and cross-provider prose for a step-5 entry (K13). Command: `python3 -I sim/lab/d2_report/foundfix-t1224-90a972/run_controls.py --scratch data/lab/scratch/controls --log data/lab/d2_report/foundfix-t1224-90a972/controls.log`.
- `[NUMERICAL_OBSERVATION]` The committed overreach detector `sim/lab/d2_report/section1-t1222-d40302/audit_overreach.py` was re-run unmodified. It finds 9 hits (6 in the report, 3 in the article), all OK, 0 OVERREACH and 0 AMBIGUOUS. All 9 sentences are byte-identical to hits already adjudicated in the committed `overreach_hits.csv`, and the D2 r30 edits create no new hit. The committed `adjudications.json` keys have drifted by one line from earlier edits; a pre-edit baseline run already failed for that reason. The adjudications are therefore carried over additively by `build_additive_adjudications.py`. Commands: `python3 -I sim/lab/d2_report/foundfix-t1224-90a972/build_additive_adjudications.py`, then `python3 -I sim/lab/d2_report/section1-t1222-d40302/audit_overreach.py --out data/lab/d2_report/foundfix-t1224-90a972/overreach --adjudications data/lab/d2_report/foundfix-t1224-90a972/adjudications_additive.json`.
- `[NUMERICAL_OBSERVATION]` `CLAIMS_REGISTER.md`, `POPULAR_SCIENCE_ARTICLE.md` and `REFERENCES.md` are byte-identical at start and end (`inputs_sha256.txt`).
- `[NUMERICAL_OBSERVATION]` Repository checks: recorded in §7 by their summary lines.

## 3. Per-finding dispositions

`[DERIVATION]` Premises for every row: (P1) the live register row or dated note at the locator given is the authority for ID, Kind, Status and Reviews (task assumption 1). (P2) The primary lines named were re-read at this snapshot in this session; the commands are in PREREG §3 and the structured result. (P3) The audit's wording is a proposal and was checked fact by fact. "Before" is the pre-task text and "after" the revised text, both reproduced in full in `line_diff.log`.

| # | Unit / line | Audit verdict | Primary lines re-read (this snapshot) | Disposition | What changed (after) |
|---|---|---|---|---|---|
| 1 | U001 / L45 | STALE (U-1) | `CLAIMS_REGISTER.md:639` (B4S-42, MODEL_ASSUMPTION, UNREVIEWED, "technical-report row `U-1`"); `:1132` (PN-R6-MA) | APPLIED | `[unreg: U-1]` → `[reg: B4S-42; MODEL_ASSUMPTION; UNREVIEWED]`; text otherwise identical |
| 2 | U009 / L60 | STALE (U-1) | as #1 | APPLIED | same tag replacement |
| 3 | U010 / L61 | STALE (U-1) | as #1; B1-14 row `:455` (MODEL_ASSUMPTION, UNREVIEWED) kept | APPLIED | same tag replacement; B1-14 and U-2 kept |
| 4 | U023 / L79 | STALE (B4k) | `:989` (r3 note on B4S-05: archived `dsyev` output, exact for re-exports, eigensolver clause superseded for exact targets, wrong sign at (0.474,0.1,60)); `:83–85` (r13 note: §3.3 X3 row deferred); `:651` (B4K-12: 15 INDEX-ZERO-PROVEN, 1 UNCERTIFIED (0.474,0.2,40), step-1 4/15, prospective 15/15, OD-005 not resolved); `:690` (B4K-39, REVIEWED-SAME-PROVIDER); `:1144`; `B4S_CONSISTENCY_AUDIT.md:143, :166, :193` (NEEDS-QUALIFICATION, INCONCLUSIVE untouched); report L131 and L241 | APPLIED (editorial: wording aligned with L131 and L241; "(1e-8)" and "neither reading is chosen" added) | INCONCLUSIVE kept; archived-`dsyev` caveat; clause stated as superseded for the certified exact targets; 15/1 coverage; step-1 4 of 15 and prospective 15 of 15 side by side, `OD-005` open; no-direction continuum transfer; B4K-12 and B4K-39 tags added |
| 5 | U042 / L166 | STALE (B4k) | `:620` (B4S-23 statement, OPEN_QUESTION, UNREVIEWED); `:991` (r3 note); `:1020` (r4 note: "answered **conditionally** (B4K-25) … BJK … does not apply in $L^2$ (B4K-23). Not a proven continuum count."); `:640` B4K-01; `:651` B4K-12; `:674` B4K-23 (h1, h2 fail; "BJK gives no continuum count in $L^2$"); `:676` B4K-25 (A1–A3; with A4 no eigenvalue off $i\mathbb R$; "conditional, not proven"); `:690` B4K-39; `B4S_CONSISTENCY_AUDIT.md:167, :205`; `REPORT_STEP4.md:185–193` | APPLIED-MODIFIED: (a) both minK counts added (the proposal gave only "`OD-005` open", which PREREG C2 and the task's OD-005 constraint forbid); (b) "BJK fails in $L^2$" replaced by B4K-23's actual statement (its compactness premises fail, so it gives no count in $L^2$); (c) the original question text, including function space and constraint scalar, is kept rather than dropped; (d) "zero count under (A4)" replaced by B4K-25's wording | label stays `[OPEN_QUESTION]`; original question kept; r3/r4 qualifications with tags B4K-01, B4K-12, B4K-39, B4K-25, B4K-23; "not a proven continuum count" |
| 6 | U043 / L167 | STALE (B4k) | `:621` (B4S-24, REVIEWED-CROSS-PROVIDER, "r4: see r4 notes (B4K-25)"); `:1021` (r4 note); `:676` B4K-25; `:679` B4K-28 (OPEN_QUESTION, UNREVIEWED, OQ-6); `REPORT_STEP4.md:176–177` | APPLIED (editorial: "only conditionally", `OQ-6` named) | label stays `[OPEN_QUESTION]`; r4 qualification with B4K-25 and B4K-28 tags |
| 7 | U055 / L195 | STALE + LOCATOR | `:639`, `:1132`; `:420` (N3 for the whole register); `:106` is now inside a revision-note block | APPLIED-MODIFIED: the ID cell reads "U-1 (registered since D1 r6 as B4S-42)" and the statement opens with "Superseded row, kept in place so that line locators stay fixed". The eligibility cell gives the stated reason (B4S-42 is UNREVIEWED), not the proposal's general rule "ineligible until reviewed", which this author did not locate in the register | row rewritten in place, not deleted; `:106` → `:420`; B4S-42 locator `:639` added |
| 8 | U060 / L200 | LOCATOR | `:420`; `B2_MFLS_BRANCH_CRITERIA.md:61` and `B4s/REPORT.md:293` not re-litigated (the audit found them exact) | APPLIED | `:106` → `:420` |
| 9 | U081 / L375 | STALE (B6d 2c/2d) | B6c `REPORT.md:49` ($h\in\{0.16,0.25,0.32\}$); B6d `REPORT.md:67` (stage 1: G_ref, $h=0.25$ only); `REPORT_STAGE2.md:305` (2a: $\{0.32,0.25,0.16\}$); `REPORT_STAGE2B.md:265`; `REPORT_STAGE2C.md:52` (ladder $h$ = 0.25, 0.20, 0.16); `REPORT_STAGE2D.md:9`; register `:712` (B6D-29 scope) | APPLIED-MODIFIED: the proposal says "$h=0.32$ in B6c and B6d stages 1–2b". **Counter-locator:** B6d `REPORT.md:67` shows stage 1 used $h=0.25$ only | per-stage $h$ sets; $h=0.20$ on the 2c/2d ladder |
| 10 | U082 / L376 | STALE + LOCATOR + MISSING-PREMISE | B6c `REPORT.md:50` ($L_\rho\in\{40,52,64,80\}$; tail `IMPOSED` in the estimator); B6d `REPORT.md:68` (stage 1: $(64,80)$ only); `REPORT_STAGE2.md:305`; `REPORT_STAGE2B.md:266`; `REPORT_STAGE2D.md:9` ($s(64,80)$, $s\in\{1,1.25,1.5\}$); register `:542` (B6-05: stress-tensor exterior-tail correction; `AUDIT.md:171` I-1) vs `:556` (B6-19: radial-integral tails, `AUDIT.md:174` I-4) | APPLIED-MODIFIED: (a) **counter-locator** for the proposal's "B6d stages 1–2b $L_\rho\in\{52,64,80\}$": B6d `REPORT.md:68` (stage 1 used $(64,80)$ only); (b) the B6D-29 tag is not added, because B6D-29 registers the stage-2d *controls*. The ladder box set is sourced through `[unreg: U4-2]`, whose sources now include `REPORT_STAGE2D.md:9`; (c) the role "tail model `IMPOSED` in the estimator" is added from B6c `REPORT.md:50`. Premise for (B6-05 replacing B6-19): B6-05 is scoped to `sim/e7_two_body.cpp`, and B6c/B6d use a parameterized copy with identical numerics (B6C-05, `:565`). It is the nearest registered entry for the $F_{\rm corr}$ tail; B6-19 concerns a different tail | per-stage boxes; B6-05 replaces B6-19 |
| 11 | U083 / L377 | STALE + MISSING-PREMISE | register `:702` (B6D-19, MODEL_ASSUMPTION, UNREVIEWED); `REPORT_STAGE2B.md:265`; `REPORT_STAGE2C.md:5, :15–16` (R-tc and R-or reproductions), `:52` (tc/or ladder); `REPORT_STAGE2D.md:9` | APPLIED (editorial: 2c/2d stated as "run and compare both", not merged into the two lists). OD-006 is untouched | B6D-19 tag added; stages 2c and 2d named |
| 12 | U084 / L378 | MISSING-PREMISE | register `:565` (B6C-05); `:669` (B6D-09); `:710` (B6D-27: proxy, not a bound); B6c `REPORT.md:52, :208`; B6d `REPORT.md:70`; `REPORT_STAGE2.md:308`; `REPORT_STAGE2B.md:268`; `REPORT_STAGE2C.md:18` ($10^{-11}\to10^{-13}$) | APPLIED (editorial). OD-007 is untouched: B6D-09 stays UNREVIEWED | cap hit in all 140 B6c solves; stopping rule; 1e-13 proxy; B6C-05 and B6D-27 tags added, B6D-09 kept |
| 13 | U085 / L379 | MISSING-PREMISE | B6c `REPORT.md:53` (X1: S1 existence under the radial ansatz); `REPORT_STAGE2B.md:269`; register `:574` (B6C-14: no static two-body solution); report L76 (§3.3 X1: numerically supported at sampled points only) | APPLIED-MODIFIED: "(numerical, at sampled points; §3.3)" added so that X1 is not stated more strongly than §3.3 states it, and the B6C-14 tag is added for "no static two-body solution exists" | X1 clause inserted |
| 14 | U090 / L461 | STALE + LOCATOR | B6c `REPORT.md:44–56` (header :44, separator :45, rows :46–56); B6d `REPORT.md:67–70`; `REPORT_STAGE2.md:305–308`; `REPORT_STAGE2C.md:5`; `REPORT_STAGE2D.md:9` | APPLIED-MODIFIED: cites `:46–56`, not the audit's `:45–56` (line 45 is the table separator; minor). Adds the stage-1 and stage-2a register sources because rows L375–L378 now state stage-1/2a facts | sources for B6c and all B6d stages |
| 15 | U091 / L462 | STALE + LOCATOR | §4.7 N3 sentence (report L453: "capped or to the $10^{-11}$ … stopping rule", "B6c estimators"); B6c `REPORT.md:56`; `REPORT_STAGE2C.md:5`; `REPORT_STAGE2D.md:9`; B6 `AUDIT.md:273–274` | APPLIED-MODIFIED: B6 `AUDIT.md:273–274` is not added. **Counter-locator:** `AUDIT.md:273` scopes the B6 audit to "the M-FLS two-field model class and its stated tensor-sector extension … as implemented in the four cited source files". That is a different scope sentence from the §4.7 S1+S1 construction sentence it would be cited for | B6c `:56`, 2c `:5` and 2d `:9` added to the U4-3 sources |
| 16 | U092 / L463 | STALE + LOCATOR | `data/lab/b6d/stage2b/summary.txt:17` (G_r52 R0=24), `:18` (R0=30), `:19` (R0=36); register `:705` (B6D-22: tc $X_3-1$ = 1.9312% at G_r52, $R_0=24$); `:706` (B6D-23: tc $X_1-1$ = −0.2402% at G_r52, $R_0=36$); a register search found no other G_r52 two-centre value (0.4007, 0.4436, 0.3033, 0.0395) | APPLIED | unregistered components listed; locator split into `:17`, `:19` |

`[DERIVATION]` (premise: the table above). No finding is CHALLENGED. Every audit verdict is confirmed at the line level. The modifications concern the audit's proposed wording, not its findings.

## 4. Errors found in the audit's own proposals

`[NUMERICAL_OBSERVATION]` (primary lines re-read at this snapshot; see §3):

1. U081 proposal: "$h=0.32$ in B6c and B6d stages 1–2b" is wrong for stage 1. Counter-locator: `research/track-b/B6d-two-body-solver-control/REPORT.md:67` (stage 1 grid G_ref, $h=0.25$).
2. U082 proposal: "B6d stages 1–2b $L_\rho\in\{52,64,80\}$, $L_z\in\{60,80\}$" is wrong for stage 1. Counter-locator: same `REPORT.md:68` ($L_\rho=64$, $L_z=80$).
3. U042 proposal: it states the B4K-12 coverage under no minK reading (it gives only "`OD-005` open"). It also paraphrases B4K-23 as "BJK fails in $L^2$", which is not B4K-23's wording; the register says the compactness premises fail and the theorem gives no count (`CLAIMS_REGISTER.md:674`).
4. U090 proposal: `B6c/REPORT.md:45–56` starts at the table separator. The register rows are `:46–56` (header `:44`).
5. U091 proposal: it would cite B6 `AUDIT.md:273–274`, whose scope sentence covers a different object (`AUDIT.md:273`).

`[DERIVATION]` The audit's register locators (`:83–85`, `:420`, `:542`, `:556`, `:565`, `:574`, `:621`, `:639`, `:640`, `:651`, `:669`, `:674`, `:676`, `:679`, `:690`, `:702`, `:705`, `:706`, `:710`, `:712`, `:989`, `:991`, `:1020`, `:1021`, `:1132`, `:1144`) were all found at the stated lines with the stated content. No wrong register counter-locator was found.

## 5. Constraint compliance (OD-005, OD-010, OD-014; no upgrade)

- `[NUMERICAL_OBSERVATION]` (checker rules R6 and R7, `check.log`) Every `[reg: …]` tag on the 16 lines matches the live register on ID, Kind and Status. The B4K-12 counts on L79 and L166 appear only with both readings. No changed B4 line says "cross-provider" in prose next to B4K-23, B4K-25 or B4K-39; these carry `REVIEWED-SAME-PROVIDER` as in their register rows (`:674`, `:676`, `:690`).
- `[DERIVATION]` (premise: the after-text in `line_diff.log`) L166 and L167 keep the label `[OPEN_QUESTION]`, and every continuum statement on them is marked conditional on the assumed (A1)–(A4). OD-014 (Robin bracketing) is not mentioned, so it is not pre-empted. The B4s INCONCLUSIVE verdicts on L79 are kept.
- `[DERIVATION]` No register file was edited (`inputs_sha256.txt`), so no Status or Reviews cell changed.

## 6. Open follow-ups (out of scope here; not edited)

- `[OPEN_QUESTION]` Report line 369 (the §4.2 editorial caption) still lists only `sim/lab/b6d/` and `sim/lab/b6d/stage2b/`. It omits `stage2c/` and `stage2d/`. This is not a finding line and was left unchanged (PREREG §5).
- `[OPEN_QUESTION]` The popular article, the register and the standalone section drafts were not searched in full for the corrected stale statements (the `[unreg: U-1]` tag, `CLAIMS_REGISTER.md:106`, the "rests on the non-symmetric eigensolver" clause, and the stage-2b-only box and $h$ lists). The overreach scan covers the article for N3 wording only. Any such repetitions are an open follow-up for a later correction task.
- `[OPEN_QUESTION]` The committed `sim/lab/d2_report/section1-t1222-d40302/adjudications.json` is keyed by stale line numbers, so the detector fails on its default adjudications. Each re-run needs an additive file such as this task's. Whether to re-key it is an owner or maintainer decision.
- `[OPEN_QUESTION]` OD-005, OD-006, OD-007, OD-010 and OD-014 stay open.

## 7. Repository checks

`[NUMERICAL_OBSERVATION]` These ran in a clean scratch rsync copy of the workspace (excluding `data/lab/scratch` and `.lab`), after all edits to the report. The summary lines are filled in below.

- `make verify`: see §7.1
- `make replay-check`: see §7.1
- `make stage0-verify`: see §7.1

### 7.1 Summary lines

- `make verify`: exit 0, `SUMMARY: 30 passed, 0 failed`.
- `make replay-check`: exit 0, `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`. The discriminating controls pass, and the single-field corruption control fails as required (1/82).
- `make stage0-verify`: exit 0, VERIFIED OK at both optimization levels, and the corruption control behaves as required.

The checks ran after all edits to the report. A later edit to `check_foundation_current.py` (only `sys.dont_write_bytecode`, so that no `__pycache__` is committed) touches no file that these checks read.

## 8. Model-assumptions register (neutrality standard §3) — this correction task

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | NOT APPLICABLE: a text and provenance correction; no physical model or axiom is introduced | `NOT APPLICABLE` | PREREG §1 |
| Mathematical model | The register is the authority (task assumption 1). Fixed disposition categories; checker rules R1–R10; controls K1–K12 as preregistered, plus K13 (cross-provider prose for a step-5 entry), added after sealing as a deviation that strengthens the suite and weakens no rule | `IMPOSED` (protocol) | PREREG §§4, 7, 8 |
| Discretization | Line-level units: one report line per finding; one-for-one in-place replacement | `COMPUTATIONAL` | PREREG §5 |
| Regulator / cutoff | Closed change set of 16 lines plus 2 appended lines | `COMPUTATIONAL` | PREREG §5 |
| Boundary conditions | Pre-task text rebuilt from `pretask_lines.json` and accepted only at digest `679336d0…2e1a` | `COMPUTATIONAL` | `line_diff.py` |
| Other numerical choices | Python 3 stdlib, `python3 -I`, UTF-8 LF | `COMPUTATIONAL` | `README.md` |
| Excitation ladder X0–X5 | NOT APPLICABLE. The text corrected states M-FLS ladder levels: L379 adds X1 as B6c and stage 2b record it, at no higher level than §3.3 | `NOT APPLICABLE` | §3 row 13 |
| Geometric facets | NOT APPLICABLE | `NOT APPLICABLE` | — |
| Result type | Text and provenance correction (no existence, stability or formation result) | — | — |
| Scope sentence (N3) | "This correction holds for the 16 named lines of `publication/2026-12/TECHNICAL_REPORT.md` checked against `CLAIMS_REGISTER.md` (`7ad4e899…dc6b`) and the committed primary records in this snapshot. It bears on no physics, on no model's validity, and not on the foundational Dynamic-Space Hypothesis." | — | — |
