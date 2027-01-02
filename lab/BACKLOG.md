# Authorized research backlog — 2026-11-30 → 2026-12-31

> Planning input for the coordinator. Authority comes from the approved policy (`lab/policy/policy.toml`); this list can **narrow** that authority but never extends it. Each item states its question, its falsifiable objective and its default allocation. Priorities: **P0** blocks the milestone, **P1** is high, **P2** is normal. Items are candidates, not quotas: skip anything that would not change what we believe.
>
> The publication deadline never changes how a claim is classified.

## Timeline (owner-approved 2026-12-06)

The owner approved this revised timeline on the scientific advisor's recommendation. It replaces the single 2026-12-12 deadline.

| Date | Milestone |
|---|---|
| 2026-12-12 | Internal scientific assessment and initial publication drafts (D1–D3). |
| 2026-12-21 | Target scientific evidence cutoff. After this date, plan new research only to resolve a review finding or a reproduction gap in a claim the drafts already make. |
| 2026-12-28 | Independent publication review. |
| 2026-12-31 | Provisional public release. Preparing it is drafting work; the release itself remains an owner decision. Postponable since 2026-12-30: the owner put scientific integrity ahead of the date. |

The extra time is for scientific quality, not for a wider scope. It authorizes no new direction. Track Q and Track L stay post-milestone.

## Publication completion, from 2026-12-31 (owner instruction of 2026-12-30)

This section takes precedence over every section below. **The 12-31 date may be postponed. Finish the corrections; do not work to the date.** The release stays an owner decision. Authority still comes only from the approved policy and from decisions recorded in the register: plan work that depends on a decision only when STATE.md shows it RESOLVED, and follow its note. All conditions in the 12-28 section below still hold; where the two differ on order or date, this one governs.

**Two separate deliverables.** (A) The popular article, which may be released first. A reader-facing candidate that cites only reviewed entries is in `publication/2026-12/article-release/`. It is excluded from the public snapshot until the owner approves its release. Its next step is item 0. Do not edit the text itself: findings go to the operator. Do not quote more than short phrases of it in files outside that directory, because those files become public. Do not spend tasks on the old draft `POPULAR_SCIENCE_ARTICLE.md` except where a correction below names it. (B) The technical report with its register, references and Sections 1, 2 and 9.

**Stop measuring, start correcting.** Do not plan another inventory, readiness matrix, defect annex, spot audit or census of text that has not changed since the last one. The defects are known: `known-defects-annex-t1230-774401`, `known-defects-annex-r2-t1230-65a0a1`, `s11_premise_fixes-t1230-d7fa2e`. One new readiness matrix is due only after the corrections below have merged.

**Order of work.** Each item is one task unless it says otherwise. Skip an item whose decision is still open and take the next.
0. **Second cross-provider reading of the article candidate, corrected text only.** The first review (t1231-d878d3) is done, and the operator applied its 15 findings on 2026-12-31. Author Codex or Antigravity, not Claude. Read `CHANGES_2026-12-31.md` in the article directory, which lists every changed sentence before and after, and give a verdict on (a) every changed sentence and (b) every untagged sentence that makes a claim, using `release_article.py check --list-untagged`. The first review gave no verdict on the untagged ones. Do not repeat the unchanged, tagged sentences. Report exact quote, evidence and suggested wording. Write only to `publication/2026-12/article-release/reviews/`. Do not edit the text. No decision is needed for this.
1. **Technical-report corrections (OD-016, OD-019, general rule OD-020).** One successor check for the report, then the twelve deferred OD-016 lines with the r31 header note, and in the same task or the next the other verified report corrections: lines 40, 92, 743 and 1125, and the nine Section 11 premise units with the wording verified by t1230-d7fa2e. One successor check for all of these, not one per line. Cross-provider review.
2. **Register-cell corrections (OD-017, general rule OD-020).** PC-01a, PC-04a, PC-05a, PC-08, L2V-CR:446, C1N-04 and the note at register line 1424. Add C1A-08: its cell says the "interaction integrals" scale as (1-alpha_b)^(-1/2). The raw integral scales as (1-alpha_b)^(-3/2); only the integral including its coupling factor (1-alpha_b) scales as (1-alpha_b)^(-1/2). The formula for M_g/M_i is unaffected. Cross-provider review. In the same task, or before it if the decisions are still open, account for the review records that `check_register.py` reports as unmapped (21 on 2026-12-31, tasks t1226-724016 to t1230-f68ff6), as D1 r25 did: additive mapping, no promotion, checker rule unchanged. The checker must pass before the register can be released.
3. **New entries from existing independent verifications (OD-010 A).** Many entries the report cites are UNREVIEWED although a cross-provider verification of the same statement is committed (see the register's "xverify verification CONFIRMED" notes and t1228-a581a6, t1229-41a940, t1228-9656a5). Register the independently verified statements as new entries under the unchanged D1 rules. Start with those the report's headline sections use: B6-01, B6D-15, B6D-16, B6D-17, B6D-19, B4K-26, B1-14, B2-13, C1A-03, C1A-05. The old entries keep their status.
4. **Fresh cross-provider review of B6D-04 to B6D-12 (OD-007 B).**
5. **Small authorized items, together if they fit one task:** OD-006 LF manifest (7 of 14 files differ, by line endings only), OD-011 C33 repair, the OD-012, OD-013 and OD-015 labels, OD-005 wording.
6. **Sections 1, 2 and 9 (OD-021, OD-018).** Correct the four Section 1/2 units. Regenerate Section 9 with current decision counts and a complete seal.
7. **Reconcile and assemble** the report, then one independent cross-provider read of the changed text and of Sections 3, 4 and 7, then one readiness matrix.

**State on 2027-01-02.** Codex and Antigravity have used up their weekly caps, so no cross-provider review is possible before Monday 2027-01-04. Use Saturday and Sunday for work that Claude can complete, or can leave finished and waiting for review. In this order:
1. **One correction patch for the technical report.** Trace lines 20, 1107 and 1117 clause by clause to primary records (the open part of t0101-a1f6e1), apply what the trace supports, and put the labels of OD-005, OD-012, OD-013 and OD-015 into the same patch. One successor check for all of it. It waits for one cross-provider review on Monday.
2. **Section 9 as a separate text** under `research/track-d/`, regenerated as OD-018 B says, with decision counts taken from the register when it is written and a complete seal. Do not splice it into the report while the patch of point 1 is waiting.
3. **Rows for new register entries (OD-010 A, OD-023 A)** as text under `research/track-d/`, starting with B6-01, B6D-15, B6D-16, B6D-17, B6D-19, B4K-26, B1-14, B2-13, C1A-03 and C1A-05. `t0101-8dcecc` owns the register until it is done, so do not edit the register itself.
4. **B4k OQ5-1, stage 1 (OD-014 C), reading first.** The target is the upper bound of one negative direction at l=0. Before any interval computation is preregistered, establish from the full text of Friedberg, Lee and Sirlin (Phys. Rev. D 13, 2739) and of Panin and Smolyakov (arXiv:1612.00737, section 2.2) whether that bound is already proven for this model, under which hypotheses, and which of them hold for a massless scalar field. Report exactly that. If a full text cannot be reached from the sandbox, say so and do not fill the gap from memory. Same-provider review is enough at this stage, and the result stays out of the release.

On Monday review `t0101-8dcecc` first, then the patch of point 1. The present version of `t0101-8dcecc` applies nothing. Apply its corrections in the next task, under OD-024. After that merge, tell the operator to rebuild the article's stored register rows. No article sentence changes.

Three decisions are open. **OD-026** asks in what form the technical publication is released. If it is resolved as A, plan the concise paper from reviewed entries only, and finish only those corrections to the long report that the paper relies on or that are already prepared. **OD-027** concerns the directions P1 to P6 of `docs/lab/ROADMAP_2027-01_02.md`. Do not start any of them before it is resolved. **OD-028** concerns the daily limits.

New checks pin the rows or lines they test, not the hash of a whole shared file, unless the whole file is what is being tested. This changes no existing check.

**State on 2027-01-01 (evening).** Item 0 is done (t0101-77b453), and the operator applied its findings and stored the Linux replay log in `data/lab/linux_replay-2027-01-01/`. Do not plan another reading of the article. No review item is open for deliverable A, which waits only for the owner. Spend review capacity on deliverable B.

**State on 2026-12-31 (evening).** Item 4 is done (t1231-97a785). Items 1 and 2 are prepared but not applied: use the packages of t1231-ac7673 (20 of 26 report units) and t1231-8241d4 (five register cells), and do not prepare them again. OD-005 to OD-023 are all recorded as RESOLVED since 2026-12-31 (evening), so items 1, 2, 3 and 6 can now be applied, each within the conditions written in its resolution note. The register checker passed after t1231-8241d4 and now lists only the review records of 2026-12-31 as unmapped. Account for them in the same way when item 2 is applied.

If none of the decisions is recorded, the useful independent work is limited: finish deferred reviews, prepare (as text under `research/`, not applied) the successor checks and exact edits for items 1 and 2 so that they can land in one step, then stop. Do not fill the day.

**Surface decisions early.** If a task is blocked by a pin or a rule that OD-020 does not cover, raise it in the same run with the exact file and check.

## Publication finish, 2026-12-28 to 2026-12-31 (owner handoff of 2026-12-26)

This section takes precedence over every section below until the release. Authority still comes only from the approved policy and from decisions **recorded** in the decision register with `labctl decide`. The owner's handoff states which options the owner approved for OD-005 to OD-016. Plan work that depends on one of those decisions only after STATE.md shows it RESOLVED, and only within the conditions written in its resolution note. OD-017 to OD-023 were recorded on 2026-12-31 (evening). Follow the option and the note in the register, not an older recommendation.

**P0 (blocks the 12-28 review package and the 12-31 release)**
1. **OD-016 successor check (high priority).** Leave the r30 `line_diff.py` unchanged. Reconstruct and hash-verify its historical pre-task and post-task snapshots, and show the historical checker still passes on them. Add a successor line-diff check that covers exactly the newly authorized edits. Then, in a correction-only task, apply the twelve deferred report-line corrections of D2 r31 and its header qualification, worded consistently with the merged B6d algebraic-error certificates and the register. Cross-provider review.
2. **OD-011 C33 repair.** Add a synthetic below-content-checked reference row to the control's scratch copy of REFERENCES.md, show before and after runs, leave the checker rule and earlier outcomes unchanged, and date the repair.
3. **Required qualifications.** OD-012: label the §§3.13–3.23 and §7.4 audit "non-blind (F1, timing self-attested)", keep the audit and its limits, verify that each applied correction was checked against primary evidence, and if that cannot be shown, leave the status qualified and report it. OD-015: label the B6d stage 1/2a evidence "Owner-accepted despite recorded governance failure 6e-R1", keep finding 6e-R1 and never call it cured. OD-013: keep the governing NOT-REPRODUCED verdict for stage 2c with the scoped diagnosis beside it, replacing the "pending OD-013" wording only.
4. **Earlier decisions, once recorded.** OD-006: an additive line-ending-normalised manifest beside the untouched stage-2b original, after verifying that every discrepancy is line-ending only. OD-007: release the t1210-ec4131 review text only with verified exact-revision provenance and disclosure eligibility, otherwise a fresh cross-provider review. OD-005: proven-under-strict-rule results separate from prospective-rule results, with counts taken from the register at the time of writing, never hardcoded. OD-009: cross-provider reads for Sections 3, 4 and 7, same-provider labels elsewhere.
5. **Reconcile** the technical report, the article and the register after these changes.

**P1:** finish outstanding independent reviews of headline sections; check citation accuracy and evidence provenance; check that every mathematical, numerical and empirical claim carries its qualification; produce one publication-readiness matrix for both manuscripts; list every remaining release-blocking inconsistency. If the requirements cannot be met, narrow the scope or recommend postponement to the owner. Never lower a standard to meet the date.

**P2:** the B4k OQ5-1 derivation with its size-bounded stage-1 preregistration (OD-014 C), only when it takes no independent-review capacity from P0 and P1, and with its results excluded from the 12-31 release. The other parked B4k threads, the new B6d stage and the B6b redo stay parked until after the release.

## Standing task-selection principles (owner, 2026-12-22 and 2026-12-26; apply after the release too)

1. **Preserve before cleaning.** Original numerical artifacts, review records, failed results and negative controls are kept. A correction is a dated successor next to the original, never a rewrite of it. Workspace cleanup happens only after the bytes a committed checksum list names are preserved.
2. **A successor check, not a weaker check.** When a frozen checker blocks an authorized correction, keep the original checker and its result, and add a hashed successor that covers exactly the authorized change.
3. **Scope before calendar.** If a milestone cannot be met at the existing standard, narrow the scope or postpone. A date never changes a classification or a threshold.
4. **Spend independent review where it changes the headline.** Cross-provider capacity goes first to claims the drafts headline, then to the rest.
5. **Finish what is in flight before starting more.** Do not plan a new task when the Claude invocations left today cannot also cover the review and integration of tasks already in progress.
6. **Owner decisions come only from the register.** An advisor or handoff message is advisory until the owner records the decision with `labctl decide`.
7. **Prefer a test that could expose our own error.** Before a large new computation, try to fool the diagnostic it relies on (22 December assessment).

## Finishing focus, 2026-12-13 to 2026-12-21 (owner decision 2026-12-12)

Until the evidence cutoff, plan finishing work only. In order, that is cross-provider review of what the drafts cite, technical report sections, the claims register and then the article. New computation is allowed only to resolve a review finding or a reproduction gap in a claim the drafts already make. The B4k continuum transfer, the B6d X3 limit, the B6b redo and the untested directions are parked until 12-22. `docs/lab/FOCUS_2026-12-13_TO_12-21.md` has the ordered list and the parking notes, with each thread's state and next step. This section takes precedence over the priorities below until 12-21.

## Current priorities (owner-approved advisor recommendations, 2026-12-06)

1. **B4k.** Diagnose the operational failure and resume (see the B4k row below).
2. **Prefer mathematical stability analysis to broad numerical sweeps.** A sweep has to answer a stated question that a derivation cannot.
3. **B6d.** Continue the two-body force convergence investigation (see the B6d row below).
4. **Review provenance and the claims register (D1).** Cite the committed review records. A status is upgraded only when an exact-revision review supports it.
5. **D2 and D3 in parallel with research.** Use claim-ID placeholders. Never describe a claim as reviewed unless the register says so.
6. **Keep capacity for coordination and reporting.** Do not plan work that would use up the day's or the week's budget before the reporter runs.
7. **Separate operational failures from negative scientific findings.** A timeout, rate limit, tool or provider failure, scope rejection or oversized task is an operational failure. It is recorded as such and never reported as evidence for or against a claim. A negative scientific finding needs a completed computation or derivation that meets its preregistered criteria.

## Workstream status and order (2026-12-08 assessment; `docs/lab/OPERATIONS_ASSESSMENT_2026-12-08.md`)

| Workstream | Status | Next step | Depends on |
|---|---|---|---|
| B4k | Steps 1, 2 and 3a integrated with cross-provider review (PRs #58–#60): 7 h=0.2 settings and the h=0.1, r_max=40 settings INDEX-ZERO-PROVEN; floating-pair rule (a) FAILs at N=599 (0.474, 0.1, 60), unexplained. The B4k→B4s consistency audit (t1208-cb1519) is authored and awaits cross-provider review. | **P0.** Cross-provider review of t1208-cb1519. Then step 3b: h=0.1, r_max=60 at ω ∈ {0.30, 0.70, 0.90}, plus an exact bracket of the N=599 rule (a) failure. | Reviewer capacity only. |
| B6d | Stage 1 integrated (PR #61): the iteration-cap control on G_ref, with a same-provider fresh-session review. | **P1.** Stage 2: converged solves on G_h16, G_h32 and G_r80 and R0=24 (do the B6C-12 bounds hold?), then the two-centre exterior boundary (B6c OQ2/OQ4). | Nothing. |
| B6b | r1 rejected (operational scope violation, not a scientific finding). Not yet re-planned. | **P2.** Redo with the scratch area *after* B6d stage 2 gives a converged scalar force. Keep it labelled conditional on the postulated linear tensor sector. Do not add a sector or coupling to obtain agreement. | B6d stage 2. |
| D1 | r2 integrated (PR #55): status rule machine-enforced; 15 entries REVIEWED-CROSS-PROVIDER, 16 REVIEWED-SAME-PROVIDER, the rest UNREVIEWED. | **P1.** Map B4k and B6d entries and the integrated reviews to the register as they land. Resolve the stale "not reviewed" headers it found (B2, C1a, B4s). | Review records (committed by the runner). |
| D2 | Section 3 (M-FLS radial soliton) integrated (PR #56), UNREVIEWED as a section. | **P0 for 12-12.** Sections for C1a, B6/B6c/B6d and limitations, one section per task, within the patch limits. | D1 entries. |
| D3 | Stub only. | **P1.** First full draft before 12-12, with claim-ID placeholders, no claim described as reviewed unless the register says so. | D2 sections for the claims it uses. |
| C1 / C2 | C1a integrated (2026-11-29). The C1 novelty matrix and C2 reference verification have not started. | **P1.** C1 now, because the drafts make novelty statements. C2 before the 12-21 cutoff, once the drafts' references settle. | Nothing for C1; the drafts for C2. |

## Track A — Mathematical foundations: J1.1 Stage 3 (owner-authorized 2026-11-29)

Context set: `j1-disclosed`. Protocol: `benchmarks/j1/STAGE2_DISCLOSURE_PROCEDURE.md` §4. Outputs go under `benchmarks/j1/reviews/`. Frozen submissions are never edited.

| ID | P | Question / objective | Author | Reviewer |
|---|---|---|---|---|
| A1 | P0 | **Antigravity reviews the GPT-6/Codex J1.1 submission.** Check artifact completeness (HANDOFF §4), rubric conformance and the J1-A…J1-E gates against the frozen v0.2 spec. Re-run the reproduction command. Assess the scope of every theorem and its loopholes. Classify findings by severity. | antigravity | claude (fresh) |
| A2 | P0 | **Codex reviews the Antigravity J1.1 submission.** Same checklist as A1. | codex | claude (fresh) |
| A3 | P1 | **Independent Claude review of both submissions.** This is a third, same-family-independent reading. It is labeled Claude-only and is not cross-provider validation. | claude | codex or antigravity |
| A4 | P1 | **Independent numerical replication.** Re-implement the critical step of each submission (mode count / dispersion / control) from the spec and the submission's stated model. Do not copy its code. Compare numbers within stated tolerances. | codex (of AG), antigravity (of GPT-6) | claude |
| A5 | P1 | **"Class-specific theorem vs full benchmark" memo.** For each no-go or partial result, state exactly which class 𝒞 is excluded, which assumptions carry the proof, and what the result does **not** exclude (N3). | claude | cross-provider |
| A6 | P2 | Author replies (accepted / contested / needs experiment) to findings from A1–A4, recorded as separate artifacts. | original authors' providers | — |

Stage 3 conclusion: a recommendation on whether J1.2 should be **proposed** to the owner. Proposing is not authorizing.

## Track B — Dynamical excitations (already-disclosed historical research only)

Sources: `docs/Faza_A_B_*.md`, `sim/e7_radial.cpp`, `sim/e7_two_body.cpp`, `docs/Faza_C2_*.md`, `sim/c2_rotation_fd.cpp`, `docs/gpt6/` M2a–M2c, and the neutrality standard §4.1–4.2 / §4.7 registers. Outputs go under `research/track-b/`, `sim/lab/`, `data/lab/`.

| ID | P | Question / objective | Author | Reviewer |
|---|---|---|---|---|
| B1 | P0 | **Reproduce A–B `TEST 1/2`** from `sim/e7_radial.cpp` at the recorded parameters. Add resolution / `r_max` / boundary convergence. Falsifiable: the energy-radiated and core-charge-change figures must agree within the stated tolerances, or the result is recorded as non-reproduced. | claude | codex |
| B2 | P0 | **Independent check of the M-FLS branch criteria.** Recompute E/Q and dQ/dω along ω̃∈[0.22, 0.95] (Vakhitov–Kolokolov). Compare with Friedberg–Lee–Sirlin (Phys. Rev. D 13, 2739 (1976)) and the standard Q-ball literature. Distinguish the energetic criterion from dynamical evidence (ladder X3). | claude | antigravity |
| B3 | P1 | **X2 validation.** Is the radial solution a solution of the *unrestricted* 3D equations? Evolve the radial profile on a 3D Cartesian grid for a finite time, with resolution controls. Scope: existence validation only. | claude | codex |
| B4 | P1 | **X4 symmetry-breaking stability (finite-time).** Apply ℓ=1, 2 deformations and random-phase perturbations to the B1/B3 soliton in 3D. Record the perturbation class, amplitude and observation time. Success and failure conditions must be stated before running. | codex (alternative implementation) | claude |
| B5 | P2 | **C2 toroidal vortex.** List which results rest on the axisymmetric reduction. Run one bounded non-axisymmetric perturbation test, or record it as infeasible within budget. | claude | antigravity |
| B6 | P2 | **"Derived vs assumed interactions" audit** for A–B / C1 / C2: which inter-soliton forces come from the field equations, and which from imposed sectors (e.g. the C1 spin-2 sector)? | antigravity (original analysis) | claude |
| B4k | P0 | **Finite-matrix Hamiltonian–Krein index count, l=0 sector (B4s OQ5).** On 2026-12-06, two 45-minute author invocations timed out without a result. That was an operational failure, not a scientific finding. The author started long background eigen/inertia jobs over the full frequency × box ladder, polled them, and ran the full repository checks inside its own invocation. Re-plan it as **size-bounded steps that each fit in one invocation**: (1) the preregistration and the finite-dimensional DERIVATION of the count; (2) the certified inertia of K_0 at the B4s settings for one ω, with its controls; (3) the remaining ω values and the larger r_max. The preregistered criteria and verdict categories (INDEX-ZERO-PROVEN, INDEX-MISMATCH, UNCERTIFIED) are unchanged. Use `$LAB_SCRATCH` for intermediates. | claude | codex or antigravity |
| B6d | P1 | **Two-body scalar force: converged-solver and two-centre exterior-boundary controls (B6c open questions).** Two earlier attempts were rejected. Keep a fixed writable scope, put intermediates in `$LAB_SCRATCH`, preregister the acceptance criteria, and use a small pilot before any ladder. | claude | codex or antigravity |
| B7 | P2 | **Spontaneous formation (X5) scoping.** Literature review on Q-ball and oscillon formation from generic initial data, and whether a bounded experiment is meaningful here. Scoping only; any experiment needs an explicit task. | claude | — |

## Track C — Literature and novelty

| ID | P | Question / objective | Author | Reviewer |
|---|---|---|---|---|
| C1 | P0 | **Novelty matrix** for our strongest disclosed results (A–B virial M_g=M_i identity, C3 operator spectrum, E2 Myrheim–Meyer recovery, the Weinberg–Witten discussion). Classify each as established / reformulated / computational demonstration / potential extension / potentially novel / unresolved, with exact references. | claude | codex |
| C2 | P1 | Verify every reference cited in the publication drafts. Each must exist and support the claim it is cited for. | claude | antigravity |
| C3 | P2 | Literature map for "matter as excitations of space" (Clifford, Wheeler geons, analogue gravity, emergent gravity programs), with honest positioning. | antigravity | claude |

## Track D — Communication and publication (initial drafts 2026-12-12; evidence cutoff 2026-12-21; release candidate for the 2026-12-28 review)

| ID | P | Question / objective | Author | Reviewer |
|---|---|---|---|---|
| D1 | P0 | Maintain `publication/2026-12/CLAIMS_REGISTER.md`. Every article claim maps to a reviewed register entry and an accessible source. | claude | cross-provider for headline claims |
| D2 | P0 | `TECHNICAL_REPORT.md`: definitions, assumptions, theorem statements, proofs, methods, controls, error budgets, limitations, provenance, reproduction. | claude | codex + antigravity (critical claims) |
| D3 | P0 | `POPULAR_SCIENCE_ARTICLE.md` (3,000–5,000 words), working title "What If Matter Is a Motion of Space Itself?". Drafted after D1/D2 have stable entries. | claude | claude (fresh) + one cross-provider read |
| D4 | P1 | Figures for the publication, generated from scripts under `figures/lab/` with reproduction links. | claude | — |
| D5 | P1 | **Wave 1 English translation** (`repo-f42.2`: README, Dossier v2, Synthesis). Assigned to Antigravity. If no Antigravity PR exists by 2026-12-02, Claude drafts it and Antigravity reviews. | antigravity | claude |
| D6 | P2 | Neutrality-standard register entries for C1, D/E, F, G, H, I2 and GPT-6 M1, M3–M6, M8–M12 (descriptive, source-cited). Note: edits to `docs/standards/**` are owner-merged. | claude | codex |
| D7 | P2 | Research explorer English localization (`repo-dak.2`, blocked on D5). | claude | — |

## Long-term roadmap (after the 2026-12-31 provisional release; not schedulable before it)

### Mandatory post-release follow-ups (tracked; schedulable from 2027-01-01)

| ID | P | Task | Source |
|---|---|---|---|
| R1 | P0 (post-release) | **B6d stage 1/2a fresh re-execution.** A new preregistration and a full re-execution from an isolated scratch working copy, meeting every scope, integrity and reproducibility requirement on its own. It does not cure 6e-R1 retroactively. | OD-015 C |
| R2 | P1 (post-release) | **Blind re-audit of §§3.13–3.23 and §7.4**, if the owner wants the non-blind label removed. | OD-012 |
| R3 | P1 (post-release) | **The parked threads:** remaining B4k continuum threads (OQ5-2…5), the B6d X3 limit stage, the B6b redo. `docs/lab/FOCUS_2026-12-13_TO_12-21.md` has their state. | OD-014 C |
| R4 | P1 (post-release) | **Families with no re-execution record** in the G6 inventory of the technical report §10. | reproduction gap |
| R5 | P2 (post-release) | **Linux portability of the historical replay** (17 failures with g++ 14.2 on x86_64; reference Mac passes). Investigate only; no threshold changes. **Investigated 2026-12-31** (`docs/lab/REPLAY_PORTABILITY_2026-12-31.md`): last-bit rounding, mainly fused multiply-add, decides when the deliberately preserved defective solver misfires. The corrected solver agrees everywhere to 1.6e-8. Not a publication blocker while the platform limit is disclosed. Dated note added to Erratum 002. | PR #130 |

### Track Q — Quantum foundations: deterministic dynamics and emergent quantum statistics

Source: [owner input, 2026-12-01](../docs/research/QUANTUM_FOUNDATIONS_OWNER_INPUT.md), with its qualifications, which are binding here:
- This is a **candidate research direction**. It is not an established result, a new axiom or a formal benchmark.
- Determinism and superdeterminism are **not** mandatory axioms or model assumptions. The four historical working postulates are unchanged.
- The goal is a physical model that satisfies Bell's constraints and *explains*, rather than encodes, the observed correlations. A fitted measurement-dependent distribution is a fit, not a dynamical explanation.

Do not plan Track Q work before the milestone deliverables (Track D) are complete, and never in place of them.

| ID | P | Question / objective | Author | Reviewer |
|---|---|---|---|---|
| Q1 | P2 (post-milestone) | **Assumption audit and literature positioning** (owner input §4.1–4.2). Compare the proposal with Bell-local stochastic and deterministic models, de Broglie–Bohm, contextual, measurement-dependent, retrocausal and cellular-automaton approaches. State which premises are imposed, inherited or derived. Include the CHSH bound for measurement-independent local models as a **known control theorem**, not a discovery. Use disclosed sources only. | claude | cross-provider |
| Q2 | P3 (post-Q1) | **Mechanism and operational-constraint scoping** (owner input §4.3–4.6). Scope only: what a model would have to specify (state space, evolution law, ensemble, measurement map, locality notion, setting-dependence mechanism, imposed vs derived), and the operational targets it must meet (full singlet statistics, no-signalling, robustness, Born rule, falsifiability). No model is committed to and no benchmark is proposed without an owner decision. | claude | codex or antigravity |

A new formal benchmark, a change to model definitions or postulates, or any claim that the project has a measurement-dependent mechanism needs an explicit owner decision (OD entry).

### Track L — Lean pilot: machine-checked proofs of exact algebraic claims

Owner request, 2026-12-02. This is a narrow pilot of the Lean 4 proof assistant with a pinned Mathlib. It is **not** a mandatory check. It covers only finite, exact algebraic statements where a machine-checked proof is cheaper and stronger than a reviewer reading a script. Out of scope: existence, stability, decay or regularity results (PDE or functional analysis), numerical results, and premises. A proof covers only the statement as written, so premise and scope review stay with the human-style reviewers.

Do not plan Track L work before the milestone deliverables (Track D) are complete, and never in place of them.

| ID | P | Question / objective | Author | Reviewer |
|---|---|---|---|---|
| L0 | P2 (post-milestone) | **Toolchain setup.** Create `formal/` (a Lake project) with the Lean toolchain and Mathlib version pinned, and a documented build command. Record build time and disk cost. Do not add it to `make verify` or the runner's mandatory checks. | claude | codex |
| L1 | P2 (post-L0) | **A2 / J1.1 rank bound.** Formalize, over ℚ, the exact rank computations behind the A2 finding (rank 4 → 5 for the omitted O_h-invariant cubic electric stencil at the stated k values) and the surviving narrower rank bound, as far as it is a finite statement. Use only the disclosed J1.1 material on main. | codex | claude |
| L2 | P2 (post-L0) | **C1a bare-mass scaling.** Formalize the algebraic step E − 4πC = 2α_b I_{f²} under the scaling ansatz, with the (1−α_b)^{-3/2} and (1−α_b)^{-1/2} integral scalings taken as explicit hypotheses. Show that the historical (1−α_b)^{-1} form differs. | claude | antigravity |
| L3 | P3 (post-L0) | **B6b coefficients.** Formalize γ_eff = (G_h − G_σ)/(G_h + G_σ) from the stated leading-order potentials, and its identity with the Damour–Esposito-Farèse form for α0² = G_σ/G_h. This is algebra only. B6b itself stays rejected and its open finding about undressed charges is unaffected. | claude | codex |

Each finding records either "DERIVATION (machine-checked: `formal/…`, Lean/Mathlib versions)" or "statement not formalized". After L1–L3, write a short evaluation: what Lean caught, what it cost, and whether it made review cheaper. Making Lean a mandatory check for exact-algebra claims needs an explicit owner decision (OD entry).

## Not authorized (refuse; surface to the owner if needed)

J1.2 · anything touching J2 Stage 1 content or J2 Stage 2 · J3 / Issue #9 · new formal benchmarks (including any quantum-foundations benchmark) · determinism or superdeterminism as a mandatory axiom or model assumption · amendments to frozen specs · external publication or repository-visibility changes · credentials and access · changes to governance documents or to the lab's own policy.
