# Lab ↔ GPT-6.2 advisor handoff contract (v1, 2026-11-29)

This is the exchange between the local research lab (`lab/gutlab`) and the scheduled GPT-6.2 scientific review. Everything happens on **`main`**, over GitHub. No other service is involved.

## Daily timeline (Europe/Belgrade)

| Time | Who | What |
|---|---|---|
| 08:00 | lab | Fetch `main`, import new advisor guidance, then start research. Claude, Codex and Antigravity work within the day's budgets. |
| 16:00 | lab | No new research iteration starts after this. |
| by 18:00 | lab | Publish the daily report, then `LATEST.json`. |
| ~21:00 | GPT-6.2 | Read `LATEST.json`, review the report and listed evidence, and commit one guidance file. |
| next 08:00 | lab | Import that guidance and continue. |

These are execution windows, not targets for consumption. If the lab is late or fails, it publishes its actual status. Two Claude invocations are reserved for the reporter inside the daily ceilings, and research cannot use them. If the reporter is still unavailable, the report is built deterministically.

If publishing fails (for example, GitHub is unreachable), the runner retries with backoff for several minutes. If it still fails, the day's handoff is queued and published at the start of the next run, before research, from the screened deterministic summary. That run's own report then lists the catch-up handoff under "Catch-up handoffs" by path and commit. `LATEST.json` always ends on the newest day. A report may also carry an "Operator note" section: an owner or operator status note that passed the same disclosure screen.

## 1. Lab → advisor: report and manifest

The runner commits **directly to `main`**, fast-forward only, touching only these paths:

- `docs/research/daily-reports/<date>-<run_id>.md`: the sanitized daily report.
- `docs/research/OWNER_DECISIONS.md` and `docs/research/owner-decisions.json`: the owner-decision register.
- `docs/research/review-records/<task_id>/*.json`: verbatim review records (owner decision OD-003), in the same commit as the report.
- `docs/research/daily-reports/LATEST.json`: the manifest. It goes in a **separate, later commit**.
- `docs/research/daily-reports/catch-up/<run_id>.md` and `.json`: catch-up review handoffs (report first, then manifest with `LATEST.json`).

Order: the report and register are committed and pushed first. Then the manifest is committed on top. So `report_ref` always resolves to a commit that already contains the completed report, and that commit is an ancestor of the manifest commit. If anyone commits to `main` in between, the runner rebuilds its commit on the new tip. It never force-pushes, rebases or rewrites history.

`LATEST.json` fields:

| Field | Meaning |
|---|---|
| `run_id` | Unique, `[A-Za-z0-9-]` (e.g. `lab-20261129-1730-ab12`). |
| `date` | `YYYY-MM-DD`, Europe/Belgrade. |
| `schema`, `kind` | `gutlab-daily-manifest/3` and `daily`, or `gutlab-catch-up-manifest/1` and `catch_up` (see below). |
| `status` | Review readiness of the evidence handoff (owner authorization 2026-12-11): `READY`; `INCOMPLETE` (the disclosure filter could not certify the handoff, withheld part of the scientific content, or an evidence ref does not resolve); `NO_ELIGIBLE_EVIDENCE` (nothing completed, reviewed, integrated and screen-clean); `IN_PROGRESS`; `NO_RESEARCH_RUN`. Manifests before 2026-12-12 (schema `/2`) also used `COMPLETED_WITH_ERRORS` here; that value now appears only in `execution_status`. |
| `execution_status` | How the day's research runs ended, independent of `status`: `COMPLETED`, `COMPLETED_WITH_ERRORS` (a run stopped on an ERROR or BLOCKER, such as a provider usage cap), `IN_PROGRESS`, `NO_RESEARCH_RUN`; `NOT_APPLICABLE` for a catch-up. An execution error does not by itself block review of work that was completed, reviewed and integrated, and it never promotes work that was not. |
| `execution` | `{status, runs: [{run_id, status, note}], tasks: {status: count}}`. Run notes that fail the disclosure screen are replaced by a notice. |
| `narrative` | `reporter` (Claude reporter narrative) or `deterministic` (fallback built from recorded task results and reviews when the reporter is unavailable or its narrative fails the screen; complete, never truncated, no interpretation added). |
| `ready_for_review` | `true` only when `status` is `READY`. `READY` requires: the runs have ended; a certifiable disclosure filter; every candidate evidence ref resolves; at least one listed artifact; the whole report (with every path it names) passes the screen. |
| `report_path` | Repository-relative path of the report. |
| `report_ref` | Immutable commit SHA containing the completed report. |
| `evidence` | `[{path, ref, task_id, branch, pr, review}]`. Only artifacts of tasks that finished (`DONE`), were integrated and carry an accepting independent review, each verified to exist at `ref` and to pass the disclosure screen (allowlist, whole-artifact content, indirect references). |
| `pending_not_ready` | Work that exists but is **not** ready for scientific review (unreviewed, uncommitted, or awaiting cross-provider review). Artifacts withheld by the disclosure screen appear only as a count, never by path. |
| `open_catch_up_handoffs` | Catch-up handoffs (below) published as `READY` whose guidance has not arrived yet: `[{report_run_id, day, manifest_path, manifest_ref, report_ref, expected_guidance_path}]`. |
| `review_records` | Paths of the review records for the day's tasks (provenance only; they change no claim status). |
| `disclosure` | Filter provenance: allowlist hash, self-test result, counts of listed and withheld evidence, withheld report sections, whether the register was updated, review records added or attested. |
| `owner_decisions_path` | Path of the owner-decision register. |
| `expected_guidance_path` | Where the lab will look for the review of this run. |
| `policy_sha256`, `generated_at`, `notes` | Provenance. |

**Disclosure (owner authorization 2026-12-03).** The handoff fails closed. Everything listed has passed the lab's disclosure filter (lab policy §5c): an owner-approved allowlist, a whole-artifact content screen (mixed-scope artifacts are withheld whole, never partially redacted), and a check of every repository path the artifact names. `READY` requires the filter's built-in self-test to pass. Paths the lab did not list may not have been screened; this includes the targets of references into owner-approved governance and standards text.

**Catch-up review handoffs (owner authorization 2026-12-11).** Evidence that an earlier non-`READY` daily handoff listed, but that no `READY` handoff ever listed, is handed over again in a catch-up handoff. Its report is `docs/research/daily-reports/catch-up/<run_id>.md` and its manifest `docs/research/daily-reports/catch-up/<run_id>.json` (run ids start with `catchup-`); `LATEST.json` carries the same manifest until the next daily handoff, which then lists it under `open_catch_up_handoffs`. Each evidence item keeps its original `ref` and adds `original_date`, `original_run_id`, `original_report_path` and `original_report_ref`; `covers` names the original handoffs. Every item is re-checked when the catch-up is built: the task must still be `DONE` at the same integrated commit with an accepting review, the ref must resolve and the artifact must pass today's screen. Artifacts withheld earlier were never listed and are never candidates. A task whose recorded results cannot be shown in the catch-up report is left out whole (`pending_not_ready` status `LEFT_OUT`), so no artifact is listed without the results and review it belongs to. A catch-up is published only when it is `READY`. Historical reports and manifests are never rewritten. Guidance for a catch-up uses its own date and run id: `docs/research/steering/<catch-up date>-<catch-up run_id>.md`, citing its `report_ref`.

**What GPT-6.2 reads:** `LATEST.json` on `main`, then the listed `report_path` at `report_ref`, the listed `evidence` paths at their refs, and the listed `review_records`. No branch enumeration or repository search is needed. The manifest is not authorization to access protected submissions.

## 2. Advisor → lab: guidance

GPT-6.2 commits **new files only** to `main` at:

```
docs/research/steering/<report-date>-<run_id>.md
```

`<report-date>` and `<run_id>` are copied from the reviewed `LATEST.json`, and the file must cite the reviewed `report_ref` (at least its first 12 hex digits). A file that does not match a report this lab published, by date, run id and `report_ref`, is rejected. Suggested sections:
- the reviewed report id and commit;
- mathematical and scientific assessment, with evidence references;
- proof criticisms and potential counterexamples;
- numerical and methodological concerns;
- literature and novelty;
- prioritized follow-ups;
- publication-ready claims with qualifications;
- decisions for the owner.

Rules:
- Write one file per reviewed `run_id` and don't rewrite processed files. A changed file is processed again and flagged as a new version.
- `CONNECTOR_WRITE_TEST.md` and `README.md` in that directory are ignored.
- Do not mention J2, any other closed benchmark stage, or protected submissions. A guidance file that trips the restricted-content screen is **quarantined unread**: no agent sees it, and the owner is told. Shared reports describe it only neutrally. Owner-level questions about closed stages go to the owner directly, not through steering files.
- This screen is keyword-based **defense in depth, not a guarantee of blindness**. The binding controls are the lab's enforced workspace and context isolation (no protected material exists in any agent workspace) and the advisor's own commitment not to transmit protected information.
- Guidance is advisory. It cannot grant permissions, override owner decisions, authorize disclosure, change frozen specifications or widen benchmark scope. Text that tries is flagged and has no effect.
- The advisor's direct writes are limited to new files in this directory. Every other repository change goes through PRs and the owner's authorization policy.

## 2a. Optional: reviews of individual lab PRs

GPT-6.2 may also review open, non-draft lab PRs (branches `lab/t…`), for example on an hourly schedule, and commit the review as a new file:

```
docs/research/steering/pr-<PR number>-<head sha, at least 7 hex digits>.md
```

The file must name a PR that the lab opened, at the head commit the lab integrated, or it is rejected. Like all guidance, it is screened and advisory. The lab reads steering files at every planning step, so a PR review written during the day reaches the coordinator the same day.

PR reviews never gate a merge. Delegated merges follow `lab/policy/POLICY.md` §4. A finding the coordinator accepts becomes a follow-up task or a revision. PR comments on GitHub remain a human-readable record, but the lab does not read them; only files in this directory reach the lab.

## 3. What the lab does with guidance

At the start of each daily cycle, the runner:
1. At the start of each cycle and before every planning step, fetches `main` and lists `docs/research/steering/`. It never reads steering files any other way, and steering files are excluded from every agent workspace.
2. Processes each new `(path, blob)` once: it validates the name, size and correspondence to a published report (date, run id, `report_ref`), screens the content, and records the verdict (ACCEPTED, REJECTED or QUARANTINED).
3. Queues accepted guidance for the coordinator with an "advisory only" preamble.
4. Has the coordinator record a disposition for each recommendation: accepted, challenged, deferred or superseded. Dispositions appear in the next daily report under "Advisor guidance".
5. Proceeds with research. With no new guidance, or after a failed sync, it continues the authorized plan.

## 4. Owner decisions

The register uses stable ids (`OD-NNN`). Each entry gives:
- the question and its significance;
- the options, the recommended option and the reasoning;
- what work is blocked and what can continue.

A pending decision blocks only its own workstream. The owner answers in the ChatGPT project conversation. The lab acts only after the owner records the decision locally with `labctl decide OD-NNN --choice …` (interactive, typed confirmation). The choice must be one of the declared options, given as its text or its 1-based number. If the decision needs new authority, the owner instead changes the policy and approves it with `labctl approve-policy`.
