# PREREG — correction-only edits to the Section 1/2 drafts under OD-021 B and the OD-020 rule (task t0101-e4bb21)

- **Author:** Claude (research-author role). **Date:** 2027-01-01. **Review class:** same-provider (OD-009 C; OD-020 rule (5) asks for cross-provider review only for register cells and Sections 3, 4 and 7). This is a procedural MODEL_ASSUMPTION taken from the task file, not a finding.
- **Sealed before any draft edit.** The SHA-256 of this file is in `PREREG.sha256.txt`. `apply_edits.py` refuses to run if this file does not match the seal, or if any adopted line below is not in this file verbatim.
- **N3 scope:** editorial and provenance correction of two drafts only. It says nothing about any model class, any result, or the foundational Dynamic-Space Hypothesis.

## 1. Question, success and failure conditions (fixed before the edit)

**Question.** Can the live Section 1/2 draft defects found by the persistence check t1229-7a8fb1 (S1-L46, S2-L70, S2-L71, S2-L73, plus the recorded S2-L69 stale conflict and, only if verified, the lockstep S2-L72) be corrected, using that record's PROPOSED, NOT APPLIED wording (REPORT §§3.1–3.5) checked against the live technical report and register, so that the unmodified `check_s1s2_current.py` passes, with no other change and nothing widened?

**Preconditions, re-verified at 2027-01-01 before writing this file** (the task says to stop without editing if any fails):
- P1. `SECTION1_DRAFT.md` SHA-256 `629303e28fd42aa820bc0539d5fab7afb4dd640de273f3b94dde419be3ec9bfa` and `SECTION2_DRAFT.md` SHA-256 `d799f099813076e713e3f85285f748defd2e99e5709322df4cfd4e196ac7fd5b`. Both hold.
- P2. `python3 -I sim/lab/d2_report/s1s2fix-t1224-14e4f8/check_s1s2_current.py` gives exactly `FAIL [Q1] S1:46`, `FAIL [Q2] S2:71` and `RESULT: FAIL (2; rules Q1,Q2)`. This holds.
- P3. The full-line SHA-256 of the six target lines begin `0698ba52` (S1:46), `e7fcd0f3` (S2:69), `8bb7164f` (S2:70), `b4595fa1` (S2:71) and `5d404fef` (S2:73), as t1229-7a8fb1 records. S2:72 is `55cfb59f`. Full digests are in `spec.py`. This holds.
- P4. Report lines 79 and 375–377 are not among the 20 lines the item-1 task t0101-a1f6e1 changed (its `pre_post_sha256.txt` lists 40, 92, 440, 445, 477, 682, 683, 743, 793, 814, 843, 1076, 1077, 1091, 1092, 1095, 1110, 1115, 1118 and 1125, all changed in place). This holds.

**Success** means all of the following hold:
- (a) the unmodified checker goes from `RESULT: FAIL (2; rules Q1,Q2)` to `RESULT: PASS`;
- (b) `verify_evidence.py` passes, which means every changed clause is verbatim-traced to its live source or to the committed pre-r30 line record;
- (c) the successor check passes on the edited drafts;
- (d) every negative control in §5 fails as required, and the positive control passes;
- (e) the three historical checkers stay byte-identical, they are run on the hash-verified pre-edit snapshot, and their results are recorded;
- (f) the item-1 findings table is produced, with no edit to any unit it lists.

**Failure** means any of the following:
- any precondition fails;
- any byte changes outside the lines listed in §3 and the one appended note per draft;
- any label, register tag, status, verdict, threshold or scope tag changes;
- any existing checker, record, report, register or article is modified;
- (a)–(d) do not hold;
- S2:72 is edited without the contradiction recorded in §2.

## 2. Lockstep S2-L72: contradiction record (the condition for editing it)

- Current S2:72 (DERIVATION, U2-12) says: "Consequence: the §4.2 register does not describe the stage-2d grids and conditions".
- Live report line 375 reads `$h\in\{0.25,0.20,0.16\}$ on the B6d stage-2c/2d $(L,h)$ ladder`.
- Live report line 376 reads `stage-2c/2d ladder $(L_\rho,L_z)=s(64,80)$ with $s\in\{1,1.25,1.5\}$, up to $(96,120)$`. These are the nine stage-2d grids of B6D-29, register line 712.
- Live report line 377 reads `B6d stages 2c and 2d run and compare both`.
- So the live §4.2 register describes the stage-2d grids and both conditions. The consequence clause is **contradicted** by live lines 375–377.
- Its premises ("the three conflicts above") are the pre-r30 conflicts P103, P153 and P161. t1229-7a8fb1 REPORT §3.2–§3.4 records them as superseded or contradicted.
- t1229-7a8fb1 REPORT §4, item 2, names S2:72 as the lockstep dependant to check.
- Decision: S2:72 is edited in lockstep. The edit only (i) marks the premise and consequence as holding on the pre-r30 report, and (ii) records the live rows.
- The reading rule stays as it is: the stage-2d results are still read with their own register scope cells. No verdict, status, number or scope is widened.

## 3. Target lines and adopted wording

Only these lines change: `SECTION1_DRAFT.md:46`, and `SECTION2_DRAFT.md:69`, `:70`, `:71`, `:72` and `:73`. One dated editorial correction-note line is appended at the end of each draft. It is appended directly after the r29 editorial line, with no extra blank line, so that each draft grows by exactly one line.

**S1-L46 variant.** t1229-7a8fb1 §3.1 offers two variants:
- (A) keep the existing tags and put the B4k finite-matrix qualification in prose;
- (B) change the scope tag to `B2, B4s, B4k and B1` and add a `[reg: B4K-12; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER]` tag in a pre-splice pass.

**Variant A is used.** The reasons:
- OD-020 rule (4) forbids widening a scope, and variant B widens the scope tag.
- The frozen `line_diff.py` rule D3 requires unchanged labels and tags on changed lines.
- The success criteria of this task forbid any change to a register tag.

The B4k qualification is quoted verbatim from live report line 79, in three quotations that each carry a `[loc: …:79]` locator. Their content is:
- 15 of 16 settings INDEX-ZERO-PROVEN, with the finite-matrix, target-pair qualifier, and 1 UNCERTIFIED;
- both minK readings side by side, with `OD-005` open;
- no transfer to the continuum in either direction.

Variant B stays available for a later pre-splice pass. It is not applied here.

**Register status labels reproduced from the current register** (`publication/2026-12/CLAIMS_REGISTER.md`, Kind and Status cells, read 2027-01-01):

| ID | Kind | Status |
|---|---|---|
| B2-02 | NUMERICAL_OBSERVATION | UNREVIEWED |
| B4S-01 | NUMERICAL_OBSERVATION | REVIEWED-CROSS-PROVIDER |
| B1-04 | NUMERICAL_OBSERVATION | UNREVIEWED |
| B4K-12 | NUMERICAL_OBSERVATION | REVIEWED-CROSS-PROVIDER |
| B6D-22 | NUMERICAL_OBSERVATION | UNREVIEWED |
| B6D-25 | NUMERICAL_OBSERVATION | UNREVIEWED |
| B6D-29 | NUMERICAL_OBSERVATION | UNREVIEWED |
| B6D-30 | NUMERICAL_OBSERVATION | UNREVIEWED |

No tag is added, removed or changed. B4K-12 is listed only because the S1:46 prose now quotes report line 79, which carries that tag.

**Pre-r30 evidence.** Some clauses state what §4.2 said before D2 r30. They are verified against the committed pre-r30 line record `data/lab/d2_report/foundfix-t1224-90a972/pretask_lines.json` (`pre_lines` 375–377). They are never double-quoted in Section 2: the current-state checker treats a double-quoted string after a locator as a quotation of the *live* line.

The adopted lines follow, verbatim. Each block is one line of the edited draft.

**SECTION1_DRAFT.md:46** (old full-line SHA-256 `0698ba52764d0578a95ff74bdc37ee769e12bb94291cc6c135364030bbe772ef`):

````text
- **[NUMERICAL_OBSERVATION]** Ladder level X3 for CL1 is reached only at criterion, finite-matrix spectral and single-run level: ⟦Criterion level only⟧[loc: publication/2026-12/TECHNICAL_REPORT.md:78]; ⟦Binding pre-registered B4s verdict INCONCLUSIVE at all four sampled $\omega$ (unchanged)⟧[loc: publication/2026-12/TECHNICAL_REPORT.md:79], while for the certified exact target matrices B4k reports ⟦of the 16 settings, 15 are INDEX-ZERO-PROVEN (a zero finite-matrix count for the exact-kernel, symmetry-restored target pairs only) and 1, (0.474,0.2,40), is UNCERTIFIED⟧[loc: publication/2026-12/TECHNICAL_REPORT.md:79], with ⟦under the step-1 minK rule (1e-8) 4 of the 15 hold; under the prospective rule 15 of 15; neither reading is chosen (`OD-005` open)⟧[loc: publication/2026-12/TECHNICAL_REPORT.md:79], and ⟦By a derived argument these finite-matrix counts transfer to the continuum in no direction.⟧[loc: publication/2026-12/TECHNICAL_REPORT.md:79]; ⟦One finite-time, spherically symmetric +5% amplitude perturbation of one family member to $t=160$⟧[loc: publication/2026-12/TECHNICAL_REPORT.md:80]. [reg: B2-02; NUMERICAL_OBSERVATION; UNREVIEWED] [reg: B4S-01; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] [reg: B1-04; NUMERICAL_OBSERVATION; UNREVIEWED] [scope: CL1 under the radial ansatz, at the sampled settings of B2, B4s and B1, finite matrices and finite times] [unreg: U1-9]
````

**SECTION2_DRAFT.md:69** (old full-line SHA-256 `e7fcd0f314458df47cfed2982f3ecbbc9544377cc2598af0b28a766424cbb38b`):

````text
- **[NUMERICAL_OBSERVATION]** CONFLICT P103 (boundary/exterior, rule R3), historical, resolved by D2 r30: on the pre-r30 report §4.2 named the exterior Robin condition only for B6c and B6d stages 1, 2a and 2b, while the register (`publication/2026-12/CLAIMS_REGISTER.md:713`, B6D-30) records both conditions in stage 2d: "two-centre $x^\infty-1$ = 1.9194 pp with $U$ = 0.0303 pp, **UNDECIDED**; origin-centred $x^\infty-1$ = 1.9234 pp". Live §4.2 (`publication/2026-12/TECHNICAL_REPORT.md:377`) now reads "Exterior Robin condition for $\sigma$: origin-centred (B6c, B6d stages 1 and 2a) or two-centre (B6d stage 2b); B6d stages 2c and 2d run and compare both", which matches B6D-30. [reg: B6D-30; NUMERICAL_OBSERVATION; UNREVIEWED] [unreg: U2-11]
````

**SECTION2_DRAFT.md:70** (old full-line SHA-256 `8bb7164fd7d9b8a8584d5d8dc31883d445d300b9d10f616f26fe09a2f3738875`):

````text
- **[NUMERICAL_OBSERVATION]** CONFLICT P153 (discretisation, rule R3), historical, resolved by D2 r30: on the pre-r30 report §4.2 listed only $h\in\{0.32,0.25,0.16\}$, while the register (`publication/2026-12/CLAIMS_REGISTER.md:712`, B6D-29) records stage 2d "on the nine grids $(L_\rho,L_z)=s(64,80)$, $s\in\{1,1.25,1.5\}$, $h\in\{0.25,0.20,0.16\}$", so $h=0.20$ was outside the pre-r30 §4.2 set. Live §4.2 (`publication/2026-12/TECHNICAL_REPORT.md:375`) now adds "$h\in\{0.25,0.20,0.16\}$ on the B6d stage-2c/2d $(L,h)$ ladder", which covers $h=0.20$. [reg: B6D-29; NUMERICAL_OBSERVATION; UNREVIEWED] [unreg: U2-11]
````

**SECTION2_DRAFT.md:71** (old full-line SHA-256 `b4595fa1c35d9ce391be8caa73adc0e143e6fb09c5f69c5e8514a249a8831177`):

````text
- **[NUMERICAL_OBSERVATION]** CONFLICT P161 (box, rule R3), historical, resolved by D2 r30: on the pre-r30 report §4.2 gave a single finite box with $L_\rho\in\{52,64,80\}$, $L_z\in\{60,80\}$, while the same B6D-29 scope cell (`publication/2026-12/CLAIMS_REGISTER.md:712`), "on the nine grids $(L_\rho,L_z)=s(64,80)$, $s\in\{1,1.25,1.5\}$", gives $L_\rho=96$ (at $s=1.5$) and $L_z\in\{100,120\}$ (at $s=1.25$ and $1.5$), which were outside the pre-r30 §4.2 sets. Live §4.2 (`publication/2026-12/TECHNICAL_REPORT.md:376`) now lists the "stage-2c/2d ladder $(L_\rho,L_z)=s(64,80)$ with $s\in\{1,1.25,1.5\}$, up to $(96,120)$", which covers these boxes. [reg: B6D-29; NUMERICAL_OBSERVATION; UNREVIEWED] [unreg: U2-11]
````

**SECTION2_DRAFT.md:72** (old full-line SHA-256 `55cfb59fc1d0f324dd6a2fdbc50fdf129b9cbe733a8dcaa427dbe899c09499c4`):

````text
- **[DERIVATION]** Premises: the three conflicts above, as they stood on the pre-r30 report, and §7.10's statement that the §4.2 register applies unchanged to the B6d negative results it covers. Consequence on the pre-r30 report: the §4.2 register did not describe the stage-2d grids and conditions, so the stage-2d results cited in §4.5 and §7.2 (B6D-29 … B6D-37) had to be read with their own register scope cells, not with §4.2. Since D2 r30 that premise no longer holds: live §4.2 (`publication/2026-12/TECHNICAL_REPORT.md:375`) names the "B6d stage-2c/2d $(L,h)$ ladder", and :377 states "B6d stages 2c and 2d run and compare both". The stage-2d results are still read with their own register scope cells, and this unit widens none of them; no verdict, status or number changes, and §4.2 and §7.10 are not edited here. The same reading applies to stage 2c (next unit), which the frozen inventory did not contain. [unreg: U2-12]
````

**SECTION2_DRAFT.md:73** (old full-line SHA-256 `5d404fef127ee1383a693d8d97c1d5d52cded57102a4740f415925172b6a4ae0`):

````text
- **[NUMERICAL_OBSERVATION]** Post-hoc, not pre-registered (revision r1, review finding F2; outside the 61-statement inventory, so not part of the tally): the §4.2 caption (`publication/2026-12/TECHNICAL_REPORT.md:369`) still names only "B6c (`sim/lab/b6c/`) and B6d (`sim/lab/b6d/`, `sim/lab/b6d/stage2b/`)", but stage 2c also re-scores under both exterior conditions (`publication/2026-12/CLAIMS_REGISTER.md:705`, B6D-22: "B6c tests re-scored under the two-centre condition on the committed stage `2b` data") and ran a partial joint $(L,h)$ ladder (`publication/2026-12/CLAIMS_REGISTER.md:708`, B6D-25: "3 of 9 pre-registered grids not run under the budget rule"; :710, B6D-27: "the S125_H20 ladder solves"). By its name, `S125_H20` is the $s=1.25$, $h=0.20$ grid, which was outside the pre-r30 §4.2 sets. B6c also has an unscored grid `G_r40` (`publication/2026-12/CLAIMS_REGISTER.md:563`, B6C-03). The register does not state its $L_\rho$, which by its name would be 40, outside the pre-r30 set $\{52,64,80\}$. Since D2 r30 the §4.2 rows cover both: `publication/2026-12/TECHNICAL_REPORT.md:375` gives "$h\in\{0.25,0.20,0.16\}$ on the B6d stage-2c/2d $(L,h)$ ladder", :376 gives "B6c $L_\rho\in\{40,52,64,80\}$" and the "stage-2c/2d ladder $(L_\rho,L_z)=s(64,80)$ with $s\in\{1,1.25,1.5\}$", and :377 gives "B6d stages 2c and 2d run and compare both". B6D-21 … B6D-28 are, like stage 2d, to be read with their own scope cells. [reg: B6D-22; NUMERICAL_OBSERVATION; UNREVIEWED] [reg: B6D-25; NUMERICAL_OBSERVATION; UNREVIEWED] [unreg: U2-14]
````

**SECTION1_DRAFT.md, appended correction note:**

````text
*Editorial (correction, task t0101-e4bb21, 2027-01-01; author: Claude, research-author role; correction only under OD-021 B and the OD-020 rule; review class same-provider, OD-009 C):* line 46 re-quotes live report line 79 (the B4s verdict wording and, from the same line, the B4k finite-matrix qualification with both minK readings and `OD-005` open), as proposed in t1229-7a8fb1 REPORT section 3.1 (variant with unchanged tags); no label, register tag, status or scope tag changes. Record: `research/track-d/s1s2-apply-od021-t0101-e4bb21/REPORT.md`.
````

**SECTION2_DRAFT.md, appended correction note:**

````text
*Editorial (correction, task t0101-e4bb21, 2027-01-01; author: Claude, research-author role; correction only under OD-021 B and the OD-020 rule; review class same-provider, OD-009 C):* lines 69, 70, 71 and 73 mark the pre-r30 conflicts P103, P153, P161 and the stage-2c note as resolved by D2 r30 and quote the live report rows 369 and 375 to 377, as proposed in t1229-7a8fb1 REPORT sections 3.2 to 3.5; line 72 is the lockstep dependant named there (section 4, item 2), whose coverage premise the live rows contradict; no label, register tag, status or scope changes. Record: `research/track-d/s1s2-apply-od021-t0101-e4bb21/REPORT.md`.
````

## 4. Locator verification (`verify_evidence.py`)

- E1: every evidence clause is in its new line, and its source substring is verbatim in the live source line or in the pre-r30 record.
- E2: every quotation in a new line (S1 `⟦…⟧`, S2 `"…"`) is an evidence clause identical to its verbatim source substring.
- E3: labels and the `[reg:]`, `[unreg:]` and `[scope:]` tags are unchanged against the old line.
- E4: every all-caps token and every number in a new line occurs in the old line or in a cited source line.
- E5: the sources are only the lines the task names. These are:
  - report lines 78–80, 369 and 375–377;
  - report line 762, the §7.10 premise the old S2:72 already states;
  - register lines 563, 705, 708, 710, 712 and 713;
  - pre-r30 lines 375–377.

## 5. Successor check and controls (`successor_check.py`, `run_controls.py`)

Successor check rules S1–S7 are in the script header. In brief:
- the pre-edit manifest matches the planning hashes;
- each draft has exactly one line more;
- every unlisted line has its pre-edit SHA-256;
- every listed line has its new SHA-256;
- the appended line is the listed note;
- every `[reg:]` tag matches the live register Kind and Status;
- the whole-file SHA-256 equals the listed post-edit digest.

Negative controls, each run on a scratch copy of the edited drafts, must make the successor check **FAIL**:
- N1: an unlisted line is changed (one character on S1:47).
- N2: a listed line is reverted (S2:71 back to its old text).
- N3: an extra line is appended after the note.
- N4a: a register status label is changed in a draft tag (B6D-29 `UNREVIEWED` → `REVIEWED-SAME-PROVIDER` on S2:70).
- N4b: a register status label is changed in a scratch copy of the register (row B6D-30 `UNREVIEWED` → `REVIEWED-SAME-PROVIDER`).
- N5: CRLF line endings.
- N6: the pre-edit snapshot itself.

Positive control: the edited drafts pass.

Evidence controls:
- NE1: one quoted S2 string is altered in a scratch copy of `spec.py`; `verify_evidence.py` must FAIL.
- NE2: the current-state checker must FAIL on the N2 mutation.

## 6. Historical checkers (OD-020 rule (2))

The following checkers are run unmodified on the hash-verified pre-edit snapshot, and their summary lines are recorded:
- `sim/lab/d2_report/s1s2fix-t1224-14e4f8/line_diff.py` (default mode);
- `sim/lab/d2_r33p_b6d7cell-t1226-c7633b/check_r33p.py --pre . --root .`, where only its Q10 lines are relevant (Q10 reads the in-tree drafts; its other rules need that task's own scratch roots and are not interpreted here);
- `sim/lab/d2_r31_b6dalg-t1226-cf809a/check_r31.py` (default), where the C4 lines are relevant.

They are run again after the edit. The expected post-edit failures on the two drafts are recorded as superseded by the successor check:
- `line_diff.py` D1 on S2:72, which is not in its finding list;
- `line_diff.py` D2, because a third appended line now exists;
- Q10 and C4, the hash pins on both drafts.

Failures those checkers already show on other files (the report, register, article and references, which changed after those tasks) are recorded as pre-existing. They are not attributed to this task.

## 7. Item-1 cited-unit check (`item1_cited_units.py`)

- Every report-line citation in either draft is extracted. The forms are: `TECHNICAL_REPORT.md:N`, the bare `:N` continuations, `[loc: …:N]`, `TR line N` and `TR §x, lines A–B`.
- The citations are intersected with the 20 lines changed by t0101-a1f6e1, taken from that task's `approved.json`. The live line must match its `new_line_sha256` there.
- As a secondary check, every draft line that cites a report section (§) containing one of those 20 lines is listed too.
- Each hit gets a FAITHFUL, NEEDS-REWORDING or ERROR-FOUND verdict against the live text, with its reason. No listed unit is edited. If a listed unit is also an edit target of §3, the edit leaves the cited clause unchanged.
