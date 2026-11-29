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
     │   ─► [delegated merge gate, inactive] ─► Beads sync ─► next iteration ─► end-of-day report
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
| `gutlab/beads.py` | Neutral Beads create/update/close as actor `gutlab` |
| `prompts/`, `schemas/` | Role prompts and strict JSON result contracts (plan, result, review, report) |

Runtime data lives outside the repository, in `~/gut-lab/` (override with `GUTLAB_HOME`): `approved/` (policy copy + hash), `state/lab.sqlite`, `runs/<run>/<task>/<invocation>/` (cmd, sandbox profile, stdout/stderr, egress log, outcome), `ws/` (task workspaces), `homes/<provider>/` (lab identities), `integration/repo`, `inbox/steering/`, `reports/`, `control/`.

## Commands

```bash
cd lab
./labctl status                      # policy, authority, runner, providers, open tasks, recent runs
./labctl probe                       # CLI versions and lab-identity readiness
./labctl selftest-isolation          # 23 probes under the worker profile + unsandboxed discriminating controls
./labctl smoke claude|codex|antigravity   # a REAL agent tries to reach protected material; must fail
./labctl run --dry-run --iterations 2     # fake agents in the real sandbox; no quota, no PRs
./labctl run [--iterations N]        # attended run (requires approved policy)
./labctl daily                       # what launchd calls: advisor-sync + run (to 16:00) + report + publish
./labctl advisor-sync                # import new GPT-6.2 guidance from main (screened)
./labctl publish-report [--llm]      # publish today's report, then LATEST.json, to main
./labctl decision list|add FILE.json # owner-decision register (OD-NNN)
./labctl decide OD-NNN --choice X    # OWNER: interactive, records an owner decision
./labctl pause | resume | stop       # idle at next checkpoint / continue / kill worker group and checkpoint
./labctl task-add FILE.json          # queue an explicit task (validated like a coordinator plan)
./labctl steer FILE|- [--source gpt62]   # import GPT-6.2 / owner steering notes for the next cycle
./labctl report [--day D] [--llm] [--repo-dir DIR]
./labctl provider-reset NAME         # clear a parked provider after a fix (operator)
./labctl approve-policy [PATH]       # OWNER: interactive, typed confirmation, records sha256
./labctl set-claude-token            # OWNER: store `claude setup-token` output in the keychain
./labctl login codex|antigravity     # OWNER: one-time sign-in of the lab identity
./labctl launchd install|uninstall   # refused unless authority.unattended_scheduling = true
python3 -m unittest -v tests.test_lab    # 18 tests incl. stop/resume and crash recovery
```

## Steering notes from GPT-6.2

The daily exchange is automatic over `main` (see `docs/research/ADVISOR_CONTRACT.md`). Manual notes still work:

Paste the advisor's note into a file and run `./labctl steer note.md`, or drop a `.md` file into `~/gut-lab/inbox/steering/`. The coordinator reads new notes at its next planning step, then moves them to `steering-consumed/` and keeps the last three as context. If no note arrives, the lab continues already-authorized work.

## Failure semantics

A timeout, stall, non-zero exit, missing or invalid structured output, a policy-violating patch, or failed verification is an explicit failure, never a completion. A limit or authentication error parks that provider until its reset (no repeated invocations) and defers the task with its artifacts preserved. Three consecutive failures stop the run as a blocker. A same-provider review is always labeled as such and never counts as cross-provider validation.
