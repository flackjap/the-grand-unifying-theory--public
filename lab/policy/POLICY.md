# Research-lab authorization policy (v0.6, for owner approval)

**Status:** v0.1 approved by the owner 2026-11-29 (sha `36e2cc8d…`). v0.2 PROPOSED the same day for the GPT-6.2 advisor integration: it turns on `unattended_scheduling` and `publish_reports_to_main` and widens the daily window to 8 h. v0.2 approved 2026-11-29 (sha `23d69301…`). v0.3 (approved, sha `a8c35eee…`) turned on `delegated_merge`. v0.4 (approved, sha `e6261ddf…`) turned on `publish_public_snapshot`, a daily snapshot to the public repository. v0.5 PROPOSED (owner authorization 2026-12-03): `publish_review_records` for owner decision OD-003, the immutable path `docs/research/review-records/**`, and the `[disclosure]` allowlist for the fail-closed advisor handover (§5c); approved 2026-12-04. v0.6 PROPOSED (owner decision OD-004, 2026-12-08): for the milestone period until 2026-12-31, daily ceilings of 9 iterations and 40 invocations (from 6 and 30), and 6 invocations a day each for Codex and Antigravity (from 4). Claude stays at 26. The previous values are to be restored after 2026-12-31. v0.8 PROPOSED (2026-12-31; v0.7 was never approved): that restoration, 6 iterations, 30 invocations, and 4 a day each for Codex and Antigravity, with Claude unchanged at 26. Nothing below is active until the owner both
1. merges this document and `policy.toml` (both are owner-only paths), and
2. runs `lab/labctl approve-policy` in an interactive terminal, which records the SHA-256 of the approved `policy.toml`.

The runner refuses to start if the approved file's hash does not match. It cannot write the approved copy itself, and no worker sandbox can reach it. The policy is stored apart from everything agents can change (plans, backlog, Beads, research files). **No component of the lab can modify or widen its own authority.**

The machine-readable version is [`policy.toml`](policy.toml). This document explains it. If they ever disagree, the stricter reading applies and the owner is asked.

---

## 1. What the lab may do without per-task approval

Within the approved backlog directions (Tracks A–D, `lab/BACKLOG.md`):

- Select, decompose and prioritize research tasks; dispatch Claude, Codex and Antigravity workers; commission independent reviews; request revisions.
- Run literature reviews, exploratory derivations and simulations within the stated scope, each with explicit success and failure conditions.
- Create and update Beads tasks, using neutral administrative text only.
- Create `lab/<task-id>` branches, commits and PRs containing provisional research records under the writable paths (§3).
- Prepare publication drafts, all marked **provisional** until the owner's final release.
- **J1.1 Stage 3** adversarial cross-review and replication of the two disclosed J1.1 submissions (owner authorization 2026-11-29). Original submissions stay frozen. Reviews and revised investigations are separate artifacts.

Scientific findings are integrated as *provisional research records*, never as validated discoveries.

## 2. What remains owner-controlled (the runner refuses)

J1.2 · any J2 Stage 1 content, J2 Stage 2 or J2 review (the Anthropic J2 track is retained and stays blind) · J3 / Issue #9 · new formal benchmarks · amendments to frozen specifications · scientific governance and physical axioms · external publication · repository visibility · credentials and access permissions · changes to the lab's own code or policy.

Also never allowed, at any authority level: force pushes, history rewrites, deletion of scientific records, bypassing required permissions, purchasing credits or enabling pay-as-you-go billing, account rotation, and quota circumvention.

## 3. Paths

| Class | Paths | Rule |
|---|---|---|
| Immutable | frozen specs, J2 fixtures and generator, `benchmarks/*/submissions/**`, `docs/Faza_*.md`, v1.0 dossier, `docs/gpt6/**`, `docs/reviews/001-*`, `disclosed/**`, the advisor-exchange files (daily reports, steering, owner-decision register) and `docs/research/review-records/**` | Any change rejects the whole patch |
| Owner-only | `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `lab/policy/**`, `lab/gutlab/**`, `lab/sandbox/**`, `benchmarks/STAGE1_HANDOFF.md`, `benchmarks/*/STAGE*`, `docs/standards/**`, the cross-model protocol, `Makefile`, verification sources, `.github/**`, `README.md` | Lab may *propose* in a PR; never merged by delegated authority |
| Writable | `research/**`, `publication/**`, `reports/daily/**`, `benchmarks/j1/reviews/**`, `docs/en/**`, `docs/lab/**`, `sim/lab/**`, `data/lab/**`, `figures/lab/**` | Allowed when inside the task's declared scope |

**Task scratch (owner decision OD-002, option a, 2026-12-03).** Every task workspace has a sanctioned scratch area, `data/lab/scratch/`, exposed to agents as `$LAB_SCRATCH`, with `$TMPDIR` inside it. It lies within the writable roots, is excluded from every patch by runner-owned metadata (and any patch path under it is rejected), so nothing in it is ever integrated or cited as evidence. Writes there are not scope violations; writes anywhere else outside `scope_paths` still are. There is no retrospective waiver: tasks already rejected on write scope, such as B6b r1, stay rejected, and a redo is a new task.

## 4. Delegated merge policy (`authority.delegated_merge = true` in v0.3)

When activated, this **supersedes the AGENTS.md "owner merges" rule for eligible routine PRs only**. It does not alter any frozen benchmark protocol, and owner-only paths remain owner-merged.

A lab PR may be merged by the runner only if **all** of the following hold. They are checked by deterministic code (`lab/gutlab/integrate.py:merge_eligibility`), not by a model:

1. **Authorized scope:** the PR comes from a lab task in an open track, and the task requested integration.
2. **Paths:** every changed path is merge-eligible (writable class). The patch touches no immutable or owner-only path, has at most 60 files and is under 2 MB, and passes the secret and protected-content scans.
3. **Independent review:** a reviewer session other than the author returned `accept`. For `benchmarks/j1/reviews/**`, and for any task flagged `requires_cross_provider_review`, the reviewer must be a **different provider** than the author. A Claude-on-Claude review is labeled "same-provider fresh session" and never satisfies this.
4. **Findings disposed:** no critical or major finding remains open. Minor findings and suggestions are recorded in the PR.
5. **Verification:** `make verify`, `make replay-check` and `make stage0-verify` all exit 0 on a clean, sandboxed, network-less export of the **exact head commit**, with summary lines and toolchain recorded in the PR body.
6. **Freshness.** The PR head must equal the verified commit. If `origin/main` has moved since verification, one of two things happens:
   - If it moved **only** in advisor-exchange paths (steering files, daily reports, the decision register), which no check reads, the verification stands.
   - Otherwise the runner builds the exact merge of the PR into the current `main` and re-runs all three checks on it, sandboxed. A conflict or any failing check leaves the PR open.

   The merge uses `gh pr merge --merge --match-head-commit <sha>`: a merge commit, never squash or force.
7. **Concurrency:** one runner at a time (an exclusive lock), so there are no concurrent merges.
8. **Record:** the PR body carries the evidence summary, and a PR comment records the merge commit SHA and the policy hash.

Failure of any check leaves the PR open for the owner. Open PRs are retried at the start and end of every run (the merge sweep), so a PR blocked only because `main` moved is merged later the same day once it passes.

What this does **not** cover:
- Owner-only paths: lab code, policy, governance, `README.md` and the rest of the owner-only class.
- Immutable paths.
- Any PR without an accepting independent review.
- J1 Stage 3 reviews without a cross-provider review.

Those always wait for the owner. A research record merged this way is still a **provisional** record. A same-provider (Claude-on-Claude) review is labeled as such in the PR, the report and the manifest. Publication claims still need cross-provider review under the claims-register rules.

## 5. Unattended scheduling (`authority.unattended_scheduling = true` in v0.2)

`labctl launchd install` registers a daily launchd job at 08:00 Europe/Belgrade. It runs `labctl daily`:
1. import advisor guidance;
2. research until 16:00, within at most 8 h, 6 iterations and 30 invocations;
3. write the report and publish it by 18:00.

These are ceilings, not targets. The run also stops when the backlog has nothing useful left, on three consecutive failures, or on any `STOP`. The report is published with the run's actual status even after an error. Before installing the job, the owner should decide on the dedicated worker user (residual risk 1).

## 5a. GPT-6.2 advisor exchange (`authority.publish_reports_to_main = true` in v0.2)

The contract is [`docs/research/ADVISOR_CONTRACT.md`](../../docs/research/ADVISOR_CONTRACT.md).

- The runner may fast-forward `main` with **only** its daily report, `LATEST.json`, the owner-decision register and (with `publish_review_records`, §5c) review records. The allowed paths are a code constant, checked on every commit before the push. It never force-pushes, and it rebuilds on the new tip if `main` moved.
- Agents can never write those paths, nor `docs/research/steering/**`: they are immutable for agent patches.
- Advisor guidance is read only from `docs/research/steering/` on `main`. It must match a published report (date, run id, cited `report_ref`) or it is rejected. It is screened deterministically before any model sees it: restricted or protected markers mean quarantine unread, and authority-shaped text is flagged and has no effect. This screening is keyword-based defense in depth, **not a guarantee of blindness**. The binding controls are the enforced workspace and context isolation, together with the advisor's own commitment not to transmit protected information.
- Steering files are excluded from every worker workspace.
- Guidance never changes this policy. Gates, path classes and context sets apply to every planned task whatever the steering says.
- Owner decisions from the ChatGPT conversation take effect only once the owner records them with `labctl decide` (interactive), or through a policy change and `labctl approve-policy`.

## 5b. Public snapshot (`authority.publish_public_snapshot = true` in v0.4)

After each daily report, the runner pushes a snapshot of `main` to `flackjap/the-grand-unifying-theory--public` using `tools/release/export_public.py`.
- The snapshot is history-free: one `git archive` commit, so no other branches and no old commit metadata leave the private repository.
- It leaves out `docs/research/steering/**` and every path with a `.github` component, so no workflow or CI configuration can ever run on the public repository.
- It is scan-gated. Any secret-shaped string, unknown email address, or the machine's configured personal email aborts the push.
- It is committed with the owner's GitHub noreply identity, which is checked before the push, and pushed fast-forward only.
- The public repository is untrusted. The exporter builds on public `main` only if every commit there is one of its own snapshots; any other commit (a web edit, a collaborator push) stops the export for the owner to inspect. Git hooks are disabled in the public clone.
- The lab never reads the public repository's content, issues, PRs or comments, and nothing flows back from it.

## 5c. Fail-closed advisor handover and review records (v0.5; owner authorization 2026-12-03)

**Disclosure filter.** Everything handed to the advisor must be independently safe to disclose. The runner (`lab/gutlab/disclosure.py`) enforces, before anything is committed or listed:
- *Allowlist.* The manifest may list as evidence only paths matching `[disclosure].advisor_evidence` and none of `[disclosure].never`. Without an approved `[disclosure]` section nothing is listed and no handoff is READY.
- *Whole-artifact content screen.* Each artifact is read at its exact ref and screened for secret-shaped strings, protected-submission markers and restricted-benchmark markers. A mixed-scope artifact is withheld as a whole, never partially redacted. Binary or undecodable content cannot be screened and is withheld.
- *Indirect references.* Paths named inside an artifact (and inside the report, the register and each review record) are followed to `max_reference_depth` levels. A named file is screened like the artifact. A named directory may hold no `never` path at any depth, and each file directly inside it is screened. Any failure withholds the referring artifact; so does exceeding the per-artifact scan budget. `reference_exempt` lists governance and standards text that names benchmarks without containing their material; it may be referred to, and is never listed as evidence.
- *Deterministic fallback.* When the reporter narrative is unavailable or fails the screen, the fallback summary carries each task's recorded results and reviews complete (no truncation, every caveat and finding). Each task section is screened separately; a failing section is replaced as a whole by a neutral notice, and the handoff is then INCOMPLETE, not READY.
- *Self-test before READY.* The filter must reject built-in mixed-scope, indirect-reference and fallback-report samples (`labctl disclosure-selftest`) or the handoff is INCOMPLETE. The publisher refuses READY if the report fails the screen.
- Withheld evidence is counted, not named. Reasons are neutral codes; restricted content is never echoed into shared records.

**Review records (`authority.publish_review_records`, owner decision OD-003 option A).** For every completed review of a task whose work reached the repository, the runner commits a verbatim record to `docs/research/review-records/<task_id>/` from its own local logs: reviewer provider, model and session, the reviewed revision (patch SHA-256, and for the integrated revision the task commit and PR), the verdict and the structured review verbatim. Records are append-only, immutable to agents, and screened like evidence. A record that fails the screen is replaced by a sanitized attestation (metadata, verdict, finding count, SHA-256 of the withheld record), never a partial copy. Records are provenance only: they promote no claim. Claims-register status changes require a reviewed lab PR. `labctl publish-review-records` backfills records for already integrated tasks.

This is defense in depth. The binding controls remain workspace and context isolation and the advisor's own commitments. No earlier violation is waived retrospectively.

## 6. Providers and quota

- **Subscription auth only, no API keys.** The runner strips `ANTHROPIC_API_KEY`, `OPENAI_API_KEY` and `GEMINI_API_KEY` from worker environments so that a subscription CLI can never silently switch to metered billing. `--max-budget-usd` is not used.
- Each provider runs under **its own lab identity** (separate HOME / config dir, signed in once by the owner) under `~/gut-lab/homes/<provider>`. The owner's normal Codex memories and sessions, Claude projects and memory, and Antigravity history and knowledge are unreachable.
- Ceilings per day: Claude 26, Codex 4, Antigravity 4 invocations. Weekly self-caps of 16 each for Codex and Antigravity, with a 25% reserve for high-priority work. These are *estimates*: the CLIs do not expose reliable remaining-quota values to scripts. Provider-reported limit information is recorded only when actually emitted.
- On any limit or authentication error, the provider is parked (RATE_LIMITED / WEEKLY_LIMIT_REACHED / AUTHENTICATION_REQUIRED) until its reset time and is not retried. Tasks are preserved. A task that needs cross-provider independence is **deferred**, never silently reviewed by the same provider.
- **Antigravity (`agy -p`)**: the owner chose direct headless invocation on 2026-11-29, accepting the risk under Google's consumer terms (Antigravity FAQ: headless mode is "intended for direct scripting and CI workflows"; "wrapping agy inside third-party coding agents or applications … is not supported under consumer plans"). The owner can revoke this by setting `authority.direct_agy = false`, after which Antigravity tasks show MANUAL_EXECUTION_REQUIRED.
- **Claude**: `claude -p` on a Max subscription draws on the plan's limits. Anthropic's terms describe usage limits as assuming "ordinary, individual usage of Claude Code and the Agent SDK". The 30-invocations/day ceiling was chosen with that in mind. The milestone-period raise to 40 (OD-004) adds no Claude invocations: Claude stays at 26.
- **Codex**: from December 2026, ChatGPT and Codex share one allowance. Codex is capped low to preserve the owner's GPT-6.2 advisory usage.

## 7. Isolation guarantees (enforced by the OS, tested by `labctl selftest-isolation`)

Workers run under a macOS Seatbelt profile around the entire process tree:

- The home directory and the project tree are unreadable. That covers the owner repo, its `.git` object store with the protected `stage1/*` commits, and every worktree. Only the task workspace, the provider's lab HOME and read-only tool install paths are visible.
- The workspace is a `git archive` export of permitted trees, re-initialized as a one-commit repository, so it holds no other objects.
- All IP egress is denied except to a per-invocation CONNECT proxy. The proxy allowlists the model API plus literature sites and always refuses GitHub.
- `gh`, `ssh`, `security` and git credential helpers cannot execute.
- Git and GitHub operations are performed only by the deterministic runner, in a single-branch integration clone whose refs are allowlisted and checked to fail closed.
- Additional denials (two adversarial review rounds, 2026-11-29): no writes anywhere except the workspace and provider home; no Unix sockets (ssh-agent), DNS, pasteboard, LaunchServices or AppleEvents; no preference writes (cfprefsd); no reading or signalling processes outside the sandbox; no access to the owner's terminals (sandbox-owned PTYs only); the owner's per-user TMPDIR, `/private/tmp`, `/private/var/tmp` and `/Users/Shared` are unreachable.
- The runner never executes git against worker-controlled metadata. Snapshot repositories use runner-owned `GIT_DIR`s outside the workspace with hooks, fsmonitor and external diff disabled. Patch paths come from the patch text and are cross-checked by `git apply --numstat`. Symlinks, gitlinks, renames and **binary content** are rejected; binary content can't be secret-scanned, so generated binaries are produced by committed scripts.
- Worker stdio uses pipes. After every invocation the runner kills the process group, every process carrying the invocation token, and every process whose cwd is inside the workspace. Each attempt gets a fresh, uniquely named workspace. Provider config files that could carry hooks or MCP servers are restored from runner-held pinned copies before every invocation and before any owner sign-in.

### Residual risks (accepted until mitigated; owner decision before unattended activation)

1. **Same-uid processes.** Workers run as the owner's macOS user. A worker process that `setsid`s, hides its environment token *and* changes its cwd outside the workspace could survive an invocation, keeping write access to its provider home until the next scrub. The keychain daemon (securityd) is still reachable, but `security` and credential helpers cannot be executed. **Recommended before activating unattended scheduling:** run workers as a dedicated, unprivileged macOS user (`sudo` is required to create one; an owner action). Its processes can then be terminated as a group with `pkill -u`, and it has no access to the owner's keychain.
2. **Model-API egress.** A worker can send data it can read to its own model provider, which is inherent. It can only read the task workspace and its own lab identity.
4. **Advisor write access to `main`.** The ChatGPT connector can commit to `main` directly. The lab restricts what it *reads* (only `docs/research/steering/`, screened), but it cannot technically restrict what the advisor *writes*. Branch protection or a ruleset limiting direct pushes would be an owner settings change. Code reaching `main` by direct advisor commits would still not be run by the lab until it passes the lab's own checks: the runner executes only its installed code, and lab code changes are owner-merged.
3. **Gate screening is advisory.** Closed-gate detection in task text is a fail-closed pattern screen and can be evaded by unusual phrasing. The binding controls are path classes, context sets (no J2 material exists in any workspace) and the refusal to fetch non-allowlisted refs.
