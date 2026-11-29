# Agent Instructions

Instructions for every AI agent and session working in this repository (Claude Code, Codex, Antigravity, and others). `CLAUDE.md` and `GEMINI.md` import this file; keep it as the single source.

## Scientific governance (takes precedence)

- **Precedence:** Frozen scientific specifications (e.g. `benchmarks/*/STAGE0_SPEC_v0.2.md`) and explicit owner authorizations take precedence over these general instructions. If they conflict, stop and ask the owner.
- **Blindness and read lists:** Observe each benchmark's permitted read list and blindness rules in [`benchmarks/STAGE1_HANDOFF.md`](benchmarks/STAGE1_HANDOFF.md) §3, and the stage workflow in the [cross-model collaboration protocol](docs/reviews/001-cross-model-protocol.md). They are not restated here.
- **No exposure by search:** Do not run unrestricted repository searches, recursive file inventories, branch-content listings, or worktree enumeration that could expose protected submissions (`stage1/*` branches, other agents' worktrees, `benchmarks/*/submissions/`). Scope searches to the paths your task needs.
- **No peeking:** Do not inspect, fetch, summarize, or receive excerpts from another agent's protected scientific artifacts (code, drafts, outputs, commit messages) before owner-authorized disclosure. Administrative coordination uses freeze receipts only (branch, commit SHA, completion status).
- **Isolated verification:** Run local verification only in your own clean worktree on your own or public (`main`/PR) commits; never check out or build another agent's protected branch.
- **No self-authorization:** No agent may authorize benchmark stage transitions, scientific disclosure, frozen-specification amendments, or merges of protected work. These are owner decisions.

## No CI: local verification is mandatory

By **project policy (owner budget decision)**, this repository does not use GitHub Actions or other paid CI. No checks run automatically on pushes or pull requests; a PR without a red X has **not** been verified by anything. (A prepared workflow is preserved, unmerged, on branch `ci/verify-workflow`.)

The agent preparing a PR or branch for merge must run the checks locally **before** asking the owner to merge, and report the results in the PR description or a PR comment:

```bash
make verify          # standalone regression assertions — must report 0 failed
make replay-check    # Issue #7 / Erratum 002 exact-format replay suite + discriminating controls
make stage0-verify   # frozen J2 Stage 0 manifest & CSVs bit-for-bit + corruption control
```

Rules:

- Run all three on the **exact head commit** being proposed, from a clean checkout or worktree — not from a dirty working tree — respecting the isolation rules above.
- Every command must exit 0. Paste the summary lines (pass/fail counts, `VERIFIED OK` lines) into the PR, together with the head SHA and toolchain (`g++ --version`, `python3 --version`).
- Re-run after every new commit pushed to the PR, and re-run against updated `main` before merging if `main` moved.
- A reviewer verifying a PR should re-run the checks independently rather than trust the author's report.
- Never weaken, skip, or edit a check to make it pass. A failure is a finding to report.
- Do not add GitHub Actions workflows or other paid CI without explicit owner approval.

The owner merges; agents do not merge PRs without explicit owner authorization.
