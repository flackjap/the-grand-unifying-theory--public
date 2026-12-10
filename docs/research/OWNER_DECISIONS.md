# Owner decisions register

Maintained by the research lab. Decisions are resolved only by the owner through the lab's authorization mechanism (`labctl decide`, or a policy change approved with `labctl approve-policy`). A pending decision blocks only the work listed under it.

## Open (1)

### OD-005: For publication wording, may the B4k INDEX-ZERO-PROVEN verdicts that depend on the prospectively fixed minK tolerance (half a printed unit plus 1e-8) be reported as proven, provided the step-1 rule (1e-8) result is shown beside them?

- **Significance:** 9 of the 12 INDEX-ZERO-PROVEN l=0 verdicts pass only under the prospectively fixed tolerance (5 of 7 in step 2, 4 of 5 in step 3a). Under the step-1 rule they would be UNCERTIFIED. This decides whether the drafts may say 'twelve' or must say 'three, plus nine under the prospective print-aware rule'.
- **Options:** A: Accept the prospective rule for publication, with both readings disclosed per setting and no verdict relabelled.; B: Publish only the 3 settings that pass the step-1 rule as proven, and list the other 9 separately as passing the prospective rule.; C: Require a separately preregistered redo with stored full-precision references before any of the 9 are cited.
- **Recommended:** A (The prospective rule was fixed in the step-2 and step-3 preregistrations before any computation. Every Δ (1.0–4.3e-8) is below the stored field's print half-unit, so the 1e-8 rule tests rounding of the archive rather than the matrix. The exact certification is about the target matrix in either case. Disclosing both readings keeps the result auditable without retroactive relabelling.)
- **Blocks:** Final wording of the B4k results in technical-report §3.6 and in the popular article
- **Can continue meanwhile:** B4k→B4s audit revision (it tabulates both readings either way); B4k step 3b; B6d stage 2; C1 novelty matrix; D2/D3 drafting with placeholders
- **Needs a policy change:** no
- Opened 2026-12-10

## Resolved (4)

### OD-001: Lab integration verification `make replay-check` is being killed (exit -15) on the runner. It failed integration of B1 (t1129-875b0f) and A2 (t1129-e273f6), even though make verify and make stage0-verify passed. During planning, `replay_f1_h1_i1_fixed_tqli --check --no-write` alone ran about 500 s in the foreground and then until a background time limit (up to 10 more minutes) without finishing, so its true run time is unmeasured. How should integration verification handle this check?

- **Significance:** Every lab PR, including today's task and re-attempts of B1 and A2, can fail integration for reasons unrelated to its content. Valid research outputs are then discarded and scarce cross-provider quota is wasted.
- **Options:** (a) Raise the runner's timeout for replay-check, after first measuring its full run time on the runner; (b) Run replay-check only when a PR touches files it covers (sim/replay_f1_h1_i1_fixed_tqli.cpp, F1/H1/I1 sources or replay data); run make verify and stage0-verify always; (c) Run replay-check in a scheduled job outside per-PR integration; (d) Leave unchanged and accept integration failures
- **Recommended:** (b), with (a) as a fallback (Lab outputs under research/, publication/ and similar paths cannot change the F1/H1/I1 replay results, so path-scoped triggering keeps the fail-closed guarantee where it matters and removes spurious failures. Option (a) needs a measured run time first, because the planning run only showed it exceeds 500 s. The lab may not change its own policy or runner, so only the owner can decide.)
- **Blocks:** Integration (PR merge) of lab tasks, including today's B6b and re-attempts of B1 and A2
- **Can continue meanwhile:** Authoring and same-session review of research artifacts; Planning and derivation work in all authorized tracks
- **Needs a policy change:** no
- Opened 2026-11-30; resolved 2026-12-01T01:50:35: **(a) Raise the runner's timeout for replay-check, after first measuring its full run time on the runner** ()

### OD-002: Should each lab task get a sanctioned, scoped scratch location for intermediate files, so that transient outputs no longer cause write-scope rejections of otherwise reviewed work?

- **Significance:** B6b was rejected solely on the write-scope criterion, and its scientific content was not adjudicated. Without a clear scratch policy, the same failure mode can recur in any numerical task and waste scarce cross-provider review calls.
- **Options:** (a) Sanction a per-task scratch subdirectory inside the task's own scope (e.g. data/lab/<task>/scratch/, excluded from the PR), with no retrospective waiver for past rejections; (b) Keep the current rule: any write outside scope_paths rejects the task; planners must list scratch paths explicitly in scope_paths; (c) Runner-provided ephemeral scratch location that is never integrated, configured by the operator
- **Recommended:** (a) (Option (a) keeps write scope fully auditable and inside the repository's allowed roots. It needs no change to verification code and matches the advisor's recommendation. Option (b) works but depends on every planner anticipating scratch paths. Option (c) requires runner changes. No retrospective waiver keeps B6b's rejection on record as it stands.)
- **Blocks:** B6b redo (combined scalar-plus-tensor exchange)
- **Can continue meanwhile:** D1 claims register; A1 re-run (J1.1 Stage 3); B6c independent control; C2 reference verification
- **Needs a policy change:** no
- Opened 2026-12-03; resolved 2026-12-04T10:31:08: **(a) Sanction a per-task scratch subdirectory inside the task's own scope (e.g. data/lab/<task>/scratch/, excluded from the PR), with no retrospective waiver for past rejections** (Owner authorization 2026-12-03: option (a), no retrospective waiver.)

### OD-003: How should cross-provider review verdicts for lab PRs be recorded in the repository, so that claims-register entries can move from UNREVIEWED to REVIEWED-SAME-PROVIDER or REVIEWED-CROSS-PROVIDER?

- **Significance:** D1 (PR #48) sets every one of its roughly 150 entries to UNREVIEWED. Its status rule requires a committed review record that accepts the exact cited revision, and none exists in the repository for B1, B2, C1a, B6, B6c or the J1.1 review (the C1a r2 Antigravity review and the B1/B2/A2 cross-provider reviews exist only in runner or PR records). The publication rule requires at least REVIEWED-SAME-PROVIDER for any article claim and REVIEWED-CROSS-PROVIDER for headline claims. Without a recording mechanism, the 2026-12-12 technical report and article cannot cite any lab result, and C1A-13 and C1A-14 cannot leave CONTESTED even though a third-provider adjudication reportedly happened. Agents have no GitHub access and cannot retrieve those records themselves.
- **Options:** A: The operator or runner commits each completed review verbatim (reviewer provider, model, session, reviewed commit SHA, verdict, findings) as a file next to the reviewed artifact, both going forward and as a verbatim backfill for PRs #40–#44 and #48. The register is then updated by a reviewed lab PR.; B: Forward-only. New reviews are committed as files, and past artifacts get fresh committed re-reviews by lab tasks, which costs reviewer quota before the deadline.; C: Allow the register to cite PR review records by PR number and commit SHA without committing them, accepting that the snapshot cannot verify them.; D: Keep the current rule unchanged. Publication drafts then carry only UNREVIEWED or clearly marked provisional claims.
- **Recommended:** A (Option A preserves exact provenance, is verifiable from the repository alone, costs no research quota and does not reclassify any claim: the register update itself remains a reviewed lab PR. B duplicates reviews that already exist and consumes scarce Codex and Antigravity quota needed for new evidence. C leaves statuses unverifiable in the snapshot the lab and advisor actually inspect. D is honest but leaves the milestone deliverables without citable reviewed claims.)
- **Blocks:** D2 technical report citing reviewed claims; D3 popular article citing reviewed claims; Register status upgrades for B1, B2, C1a (including resolution of C1A-13/C1A-14 CONTESTED), B6, B6c and the J1.1 review entries
- **Can continue meanwhile:** B6d two-centre boundary and converged-solver control (planned now); B3 three-dimensional existence validation and other new Track B evidence; Track C literature and reference verification; D2 drafting with entries explicitly marked UNREVIEWED
- **Needs a policy change:** no
- Opened 2026-12-03; resolved 2026-12-04T10:31:30: **A: The operator or runner commits each completed review verbatim (reviewer provider, model, session, reviewed commit SHA, verdict, findings) as a file next to the reviewed artifact, both going forward and as a verbatim backfill for PRs #40–#44 and #48. The register is then updated by a reviewed lab PR.** (Owner authorization 2026-12-03: option A, subject to existing disclosure safeguards; no automatic status upgrades.)

### OD-004: Should the approved policy's daily ceilings be raised for the milestone period (to 2026-12-31) so that the lab can use its whole research window? Specifically: iterations_per_day 6 to 9, invocations_per_day 30 to 40, and Codex and Antigravity per-provider invocations per day 4 to 6. Claude stays at 26.

- **Significance:** On 2026-12-07 and 2026-12-08 the lab reached the 6-iteration ceiling at about 13:00 and stopped, about three hours before the end of its research window. On 2026-12-08 an authored audit (t1208-cb1519) waited a day because both cross-provider reviewers had used their 4 daily invocations. These two ceilings now limit independently reviewable output more than any other factor.
- **Options:** (a) Raise all three as proposed, until 2026-12-31, then restore the current values; (b) Raise only the Codex and Antigravity daily ceilings (4 to 6); (c) Raise only iterations_per_day and invocations_per_day; (d) Leave the ceilings unchanged
- **Recommended:** (a) (The added capacity goes to reviewed science rather than orchestration: on 2026-12-04 to 2026-12-08 planning and reporting took about 4% of invocation time. The Claude ceiling, the reporter reserve, the 60-minute invocation limit, the weekly caps in config and every verification, independence and disclosure rule stay unchanged. The coordinator is told to plan no more cross-provider reviews than the reviewers can do. Option (b) alone removes the review bottleneck but still ends runs at about 13:00; option (c) alone produces more authored work that waits for review. The weekly caps (24 each in the milestone week) still bound total secondary use.)
- **Blocks:** N; o; t; h; i; n; g;  ; i; s;  ; b; l; o; c; k; e; d;  ; o; u; t; r; i; g; h; t; .;  ; W; i; t; h; o; u; t;  ; t; h; e;  ; c; h; a; n; g; e; ,;  ; e; a; c; h;  ; d; a; y;  ; e; n; d; s;  ; a; t;  ; a; b; o; u; t;  ; 1; 3; :; 0; 0;  ; a; n; d;  ; c; r; o; s; s; -; p; r; o; v; i; d; e; r;  ; r; e; v; i; e; w; s;  ; b; e; y; o; n; d;  ; 8;  ; a;  ; d; a; y;  ; w; a; i; t;  ; u; n; t; i; l;  ; t; h; e;  ; n; e; x; t;  ; d; a; y; .
- **Can continue meanwhile:** A; l; l;  ; r; e; s; e; a; r; c; h; ,;  ; r; e; v; i; e; w;  ; a; n; d;  ; d; r; a; f; t; i; n; g;  ; c; o; n; t; i; n; u; e; s;  ; w; i; t; h; i; n;  ; t; h; e;  ; c; u; r; r; e; n; t;  ; c; e; i; l; i; n; g; s; .
- **Needs a policy change:** yes
- Opened 2026-12-08; resolved 2026-12-08T21:38:00: **(a) Raise all three as proposed, until 2026-12-31, then restore the current values** (…)

