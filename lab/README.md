# gutlab — the research lab runner

A small Python program (standard library only, Python ≥ 3.12, macOS) that runs the project's daily research loop. Claude Code coordinates and does most of the research. Codex and Antigravity contribute original work, alternative implementations, replications and adversarial reviews. GPT-6.2 steers through imported notes.

**Authority:** [`policy/POLICY.md`](policy/POLICY.md) and [`policy/policy.toml`](policy/policy.toml) (owner-controlled, hash-approved). **Backlog:** [`BACKLOG.md`](BACKLOG.md). **Config (non-authoritative):** [`config.toml`](config.toml).

## Architecture

```
launchd (daily, only if activated) ──► labctl daily ──► Lab.run()  [deterministic Python, unsandboxed, single-instance lock]
                                                         │
     ┌───────────────────────────────────────────────────┼───────────────────────────────────────────┐
     │ plan: Claude coordinator ─► validate vs policy ─► author (Claude|Codex|AGY) ─► patch + path/secret checks
     │   ─► independent reviewer (fresh session; cross-provider when required) ─► revise ≤3 ─► integrate:
     │   branch in protected-free clone ─► make verify/replay-check/stage0-verify on exact head (sandboxed) ─► PR
     │   ─► delegated merge gate (policy §4) ─► Beads sync ─► next iteration ─► end-of-day report
     │   ─► publish report + LATEST.json to main ─► public snapshot (policy §5b)
     └───────────────────────────────────────────────────────────────────────────────────────────────────┘
every agent call: sandbox-exec (Seatbelt) + per-call egress proxy + per-provider lab HOME + task workspace
```

| Module | Role |
|---|---|
| `gutlab/policy.py` | Load the approved policy and verify its hash, path classes, gates, ceilings; `approve` (interactive owner only) |
| `gutlab/state.py` | SQLite state: runs, tasks (resumable steps), invocations, provider availability, events; crash recovery |
| `gutlab/sandbox.py` | Seatbelt profile, CONNECT-allowlist proxy, supervised execution (timeout, stall, stop, process-group kill) |
| `gutlab/workspace.py` | Single-branch integration clone with allowlisted refs (fails closed), `git archive` snapshots, patch extraction, path/secret/protected scans |
| `gutlab/providers.py` | Claude / Codex / Antigravity adapters: command, output parsing, limit/auth classification; `Fake` for dry runs |
| `gutlab/advisor.py` | GPT-6.2 exchange on main: publish report + `LATEST.json`, import and screen steering files (see `docs/research/ADVISOR_CONTRACT.md`) |
| `gutlab/decisions.py` | Owner-decision register (OD-NNN), `labctl decision` / `labctl decide` |
| `gutlab/loop.py` | The research loop, budgets, quota-aware allocation, deferral (authorship is never reassigned) |
| `gutlab/integrate.py` | Branch, exact-commit verification, PR with evidence, delegated-merge eligibility (pure function) |
| `gutlab/report.py` | Daily report: deterministic operations sections plus LLM scientific narrative; local and sanitized repository copies |
| `gutlab/cleanup.py` | After the daily report: archive and remove the repository copies of tasks merged at least `[cleanup] keep_days` ago. Unfinished, rejected, failed and blocked tasks are never touched |
| `gutlab/beads.py` | Neutral Beads create/update/close as actor `gutlab` |
| `prompts/`, `schemas/` | Role prompts and strict JSON result contracts (plan, result, review, report) |

Runtime data lives outside the repository, in `~/gut-lab/` (override with `GUTLAB_HOME`): `approved/` (policy copy + hash), `state/lab.sqlite`, `runs/<run>/<task>/<invocation>/` (cmd, sandbox profile, stdout/stderr, egress log, outcome), `ws/` (task workspaces), `preserved/` (local archives, never committed), `homes/<provider>/` (lab identities), `integration/repo`, `inbox/steering/`, `reports/`, `control/`.

## Commands

```bash
cd lab
./labctl status                      # policy, authority, runner, providers, open tasks, recent runs
./labctl probe                       # CLI versions and lab-identity readiness
./labctl selftest-isolation          # 23 probes under the worker profile + unsandboxed discriminating controls
./labctl smoke claude|codex|antigravity   # a REAL agent tries to reach protected material; must fail
./labctl run --dry-run --iterations 2     # fake agents in the real sandbox; no quota, no PRs
./labctl run [--iterations N]        # attended run (requires approved policy)
./labctl daily                       # what launchd calls: advisor-sync + run (to 16:00) + report + publish + public snapshot
./labctl advisor-sync                # import new GPT-6.2 guidance from main (screened)
./labctl publish-report [--llm]      # publish today's report, then LATEST.json, to main
./labctl publish-public              # push a scan-gated, history-free snapshot of main to the public repo
./labctl disclosure-selftest         # check the fail-closed advisor-handover filter (policy §5c)
./labctl publish-review-records [--task TID] [--dry-run]  # operator: commit verbatim review records (OD-003)
./labctl decision list|add FILE.json # owner-decision register (OD-NNN)
./labctl decide OD-NNN --choice X    # OWNER: interactive, records an owner decision
./labctl pause | resume | stop       # idle at next checkpoint / continue / kill worker group and checkpoint
./labctl task-add FILE.json          # queue an explicit task (validated like a coordinator plan)
./labctl steer FILE|- [--source gpt62]   # import GPT-6.2 / owner steering notes for the next cycle
./labctl handoff-note FILE|-          # operator note for the next advisor handoff (screened; withheld if unsafe)
./labctl review-catch-up [--dry-run]   # READY catch-up handoff for evidence no READY handoff listed (also runs at daily start)
./labctl hold-task <id> --reason "..."      # operator: park a task for an owner decision (never resumed or continued)
./labctl release-task <id> --reason "..."   # operator, on an owner decision: return a HELD task to the queue (DEFERRED)
./labctl report [--day D] [--llm] [--repo-dir DIR]
./labctl set-reviewer TID PROVIDER  # operator: choose the next reviewer (cross-provider rule kept)
./labctl provider-reset NAME         # clear a parked provider after a fix (operator)
./labctl requeue-verification TID   # operator: re-verify accepted work cut off by infrastructure (killed check, GH007 push, withdrawn reviewer model)
./labctl approve-policy [PATH]       # OWNER: interactive, typed confirmation, records sha256
./labctl set-claude-token            # OWNER: store `claude setup-token` output in the keychain
./labctl login codex|antigravity     # OWNER: one-time sign-in of the lab identity
./labctl launchd install|uninstall   # refused unless authority.unattended_scheduling = true
python3 -m unittest -v tests.test_lab    # 91 tests incl. stop/resume, crash recovery, advisor exchange, merges, public export, killed checks,
                                         # handover disclosure (mixed-scope, indirect references, fallback), review records, task scratch
```

## Public snapshot

After each daily report the runner publishes a snapshot of `main` to the public repository `flackjap/the-grand-unifying-theory--public` with [`tools/release/export_public.py`](../tools/release/export_public.py). This needs `authority.publish_public_snapshot` (policy v0.4, [§5b](policy/POLICY.md)).

- **One-way and history-free.** Each public commit is a `git archive` of one private commit. No other branches, no old commit metadata, and no advisor steering files leave the private repository.
- **Scan-gated.** Any secret-shaped string, unknown email address or the machine's configured personal email blocks the push.
- **Never runnable.** Paths with a `.github` component (workflows, actions, CI) are never exported.
- **Noreply identity.** Snapshot commits are authored and committed by the owner's GitHub noreply address, checked before each push. Pushes are fast-forward only. GitHub's "Block command line pushes that expose my email" setting is a server-side backstop.
- **The public side is untrusted.** The exporter builds on public `main` only if every commit there is one of its own snapshots; anything else stops it for the owner to inspect. Git hooks are disabled in the public clone. The lab never reads public content, issues, PRs or comments, and nothing flows back. Issues, wiki and projects are disabled on the public repository; it contains no workflows, so Actions has nothing to run.

The public clone lives at `~/gut-lab/public-clone`.

## Steering notes from GPT-6.2

The daily exchange is automatic over `main` (see `docs/research/ADVISOR_CONTRACT.md`). Manual notes still work:

Paste the advisor's note into a file and run `./labctl steer note.md`, or drop a `.md` file into `~/gut-lab/inbox/steering/`. The coordinator reads new notes at its next planning step, then moves them to `steering-consumed/` and keeps the last three as context. If no note arrives, the lab continues already-authorized work.

## Failure semantics

A timeout, stall, non-zero exit, missing or invalid structured output, a policy-violating patch, or failed verification is an explicit failure, never a completion. A limit or authentication error, or a configured model the CLI does not recognize (`CONFIGURATION_INVALID`, cleared when the configured model changes), parks that provider until its reset (no repeated invocations) and defers the task with its artifacts preserved. Task commits pushed to GitHub use the owner's GitHub noreply identity (`[git]` in `config.toml`), never the global git config. Three consecutive failures stop the run as a blocker. A same-provider review is always labeled as such and never counts as cross-provider validation.
