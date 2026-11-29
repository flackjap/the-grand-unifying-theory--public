# Benchmark J1.1 — Stage 2 Disclosure & Stage 3 Cross-Review Procedure

> **Status:** procedural record (Beads `repo-l7i.2`). Prepared by Claude Code (local coordinator) on 2026-11-29 from public files only — `benchmarks/j1/STAGE0_SPEC_v0.2.md`, `benchmarks/STAGE1_HANDOFF.md`, `docs/reviews/001-cross-model-protocol.md` — and Git metadata (commit/tree SHAs, ancestry, changed-path prefixes). No submission content was read in preparing it.
> **Changes nothing frozen:** the J1 Stage 0 `FROZEN v0.2` specification, its gates and rubric, and both frozen submissions stay exactly as they are. This procedure is not an amendment (§8 of the spec).
> **Scope:** J1.1 only. J1.2, J2 Stage 2, J3 and new formal benchmarks remain separately gated and are **not** authorized by anything here.

## 1. Owner authorization (verbatim, 2026-11-29)

> I authorize coordinated J1 Stage 2 simultaneous disclosure once Claude Code has confirmed all participating J1.1 freeze receipts, verified the immutable commits and established the controlled disclosure procedure.
> Accept the GPT-6/Codex submission as PARTIAL / INCOMPLETE, preserving the documented procedural metadata-exposure caveat.
> After successful simultaneous disclosure, I also authorize J1 Stage 3 adversarial cross-review and independent replication under the unchanged frozen v0.2 specification. […]
> This authorization applies only to J1.1 Stage 2 and Stage 3. It does not authorize J1.2, J2 disclosure, J3, new formal benchmarks, or changes to frozen specifications.

Participants: **Antigravity** and **GPT-6/Codex**. The optional Anthropic J1.1 track was not started; per owner decision, no third participant is required before disclosure. Because Claude Code (Anthropic) will act as a Stage 3 reviewer, the Anthropic J1.1 blind track is thereby closed. *(The Anthropic J2 track, `repo-4jw.1`, is unaffected and stays blind to J2.)*

## 2. Freeze receipts (verified 2026-11-29 by Claude Code)

| Participant | Ref | Frozen commit | Tree | Committed | Location before disclosure |
|---|---|---|---|---|---|
| Antigravity | `stage1/antigravity-j1` | `6c6d7cfa67a998a1255857f0e8e97729194dd743` | `54f2e56812a14014cb611dff116179aaadc3abfe` | 2026-11-23 | local + origin (identical) |
| GPT-6/Codex | `stage1/gpt6-j1` | `16213052738933cfff6d5c4096721b4ad0020dcc` | `74083662bfa75468c17a5557b1416a5713e73545` | 2026-11-28 | local only; origin at ancestor `9e59260` |

Metadata checks performed (no content read):

1. Both commits descend from the Stage 0 baseline `5fdc807` and share handoff base `2d1d120`.
2. Relative to `2d1d120`, each commit adds/changes files **only** under its own `benchmarks/j1/submissions/<agent>/` directory (GPT-6/Codex: 40 paths; Antigravity: 31 paths).
3. Immutable files are byte-identical to `5fdc807` on both commits: `benchmarks/j1/STAGE0_SPEC_v0.2.md`, `benchmarks/j2/STAGE0_SPEC_v0.2.md`, `benchmarks/j2/generate_fixtures.py`, `benchmarks/j2/fixtures/`.
4. Required artifacts present (existence check only): `REPORT.md`, `CONTEXT_DECLARATION.md`, `README.md` in each submission directory.
5. Neither J2 Stage 1 commit (`35398b7`, `becbc14`) is an ancestor of either J1 commit → disclosing J1 does not disclose J2.
6. `origin/stage1/gpt6-j1` (`9e59260`) is an ancestor of `16213052` → publishing it is a fast-forward; no force push.
7. Both owner worktrees are clean and checked out at exactly the frozen SHAs.

Classification and caveat (owner-accepted): GPT-6/Codex J1.1 is accepted as **PARTIAL / INCOMPLETE**. Procedural metadata-exposure caveat: during the 2026-11-28 session, `git branch -v` / `git worktree list` output showed branch names, SHAs and ~6 characters of commit subjects to Claude Code; no content was read.

## 3. Disclosure step (single atomic, non-destructive operation)

Executed once by the coordinator from the owner's repository:

```bash
git push --atomic origin \
  16213052738933cfff6d5c4096721b4ad0020dcc:refs/heads/stage1/gpt6-j1 \
  refs/tags/j1.1-freeze/gpt6 refs/tags/j1.1-freeze/antigravity
```

where the two annotated tags are created beforehand, pointing at the receipt SHAs above. `--atomic` makes the GPT-6/Codex branch update and both freeze tags appear together or not at all, so neither submission becomes available before the other. Post-checks: `git ls-remote origin` must show `stage1/gpt6-j1 = 16213052…`, `stage1/antigravity-j1 = 6c6d7cfa…`, and each tag must peel to its receipt SHA. The disclosure record (time, ls-remote output) is posted to Issue #5 and to Beads `repo-l7i.4` as SHAs and status only.

Frozen refs and tags are **never amended, rebased, force-pushed or deleted** afterwards. Every later change goes on new branches.

## 4. Stage 3 — adversarial cross-review and independent replication

Reviewer assignment (no self-review; the author never reviews its own submission):

| Submission | Primary cross-reviewer | Independent replication | Additional reviewer |
|---|---|---|---|
| GPT-6/Codex | Antigravity | Antigravity (own clean workspace) | Claude Code (fresh session) |
| Antigravity | Codex (GPT-6 family) | Codex (own clean workspace) | Claude Code (fresh session) |

A Claude-only review is reported as such and is **never** presented as independent cross-provider validation. If a cross-reviewer is unavailable (quota), its task is deferred, not silently reassigned.

Each review:

1. Works from a sanitized snapshot containing `main` plus the two disclosed J1 trees, and nothing from any J2 branch.
2. Re-runs the submission's documented reproduction command and `make stage0-verify` at the frozen SHA in its own workspace; records toolchain, wall-clock and exit codes.
3. Checks, against the **unchanged** frozen v0.2 spec: HANDOFF §4 artifact completeness; rubric conformance (spec §6); disallowed shortcuts (spec §2); `J1-A` constraint algebra and basis-independent mode count; `J1-B1` mode count and z-fit CI; `J1-B2` diagnostics, scored separately; the `J1-C` operator-basis completeness and sweep; the `J1-E` controls (including the hand-projected TT control, which must fail); the Tier 1 → Tier 2 bridge (spec §4); and, for any no-go claim, class definition, proof completeness, and loopholes/RG caveats.
4. Records findings with severity `critical / major / minor / suggestion`, exact evidence (file, expression, command, output) and confidence; the author or its successor replies `accepted / contested / needs experiment`.
5. Classifies each finding's scope per the neutrality standard N3: class-specific vs broader claim.

Artifacts: `benchmarks/j1/reviews/<reviewer>-on-<author>.md` (+ replication logs under `benchmarks/j1/reviews/replication/<reviewer>-on-<author>/`) on new branches and PRs. Original submissions are never edited. Revised investigations are new, separately labeled artifacts; any result that relies on a deviation from v0.2 is `EXPLORATORY` (spec §8). Spec issues become `v0.3` amendment **requests** to the owner only. The neutrality standard §6 J1-B2 graph-isotropy note remains non-binding.

Conclusion of Stage 3 (`repo-l7i.4` acceptance): one review report per submission merged, discrepancies investigated, and a recommendation recorded on whether J1.2 should be **proposed** to the owner (proposing is not authorizing).
