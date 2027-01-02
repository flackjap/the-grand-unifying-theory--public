# Operations report, 2027-01-02

Health check of the whole lab, done at 02:30 to 04:00 on 2027-01-02 on main `ba2bd30`, with the lab idle. It answers the advisor's observation that the latest manifest was still dated 2026-12-31.

## 1. Summary

| Area | State | Note |
|---|---|---|
| Scheduled runs | Working | One run every day at 08:00, none missed from 12-20 to 01-01 |
| Research, review, merge | Working | 60 tasks finished since 12-22 |
| Daily report | Working | The 2027-01-01 report reached main |
| **Daily manifest** | **Broken on busy days** | §2. Fix prepared, needs the owner's approval |
| **Catch-up of older evidence** | **Broken since 12-22** | §2, same cause |
| **Owner decisions on main** | **Out of date since 12-27** | §3. Main showed 13 open decisions when none was open |
| Advisor guidance | Starved | The import works. The last guidance is from 12-21 because no review-ready handoff has reached the advisor since then |
| Disclosure screen | Working, strict | Nothing restricted was published. §4 |
| Claude | Available | 26 calls a day |
| **Codex and Antigravity** | **At their weekly caps** | 24 of 24 each. They return on Monday 2027-01-04. `labctl status` showed them as available, which is misleading |
| December limits | Expired correctly | Policy v0.8 is active with the January values |
| Public copy | Working | In step with main `ba2bd30`. The unreleased article and the advisor traffic are absent from it |
| Clean-up of finished tasks | Active from today's run | 47 GB free |
| Held or waiting tasks | Three | §5 |

## 2. Why the manifest stayed at 31 December

The report of 1 January was committed at 11:57. The manifest that should follow it was refused with "manifest blocked by scan", and the day was queued for a retry.

The refusal was a false alarm. The disclosure screen follows every path a document names and reads at most 400 files per document. A manifest names dozens of files, and each had already passed on its own, but together they exceeded the 400. So the busier the day, the surer the refusal. The catch-up handoff, which lists everything not yet reviewed, failed for the same reason every day from 22 December.

Seven daily manifests since 21 December were refused this way. The first six were published the next morning in a reduced form marked INCOMPLETE. The retry for 1 January would have met the same limit.

**Fix.** Each path that an index document names is now checked separately, with the same rules, the same depth and its own limit of 400 files. Nothing that was refused for its content is now accepted, and tests cover that. The fix is in the branch `lab/handoff-index-screen`. It changes runner code, so the owner merges it.

**Trial on the real data, nothing published.** The blocked manifest of 1 January goes through with 50 artifacts listed and 30 withheld. The catch-up is READY (§4). It took nine minutes on a busy machine, so the first run after the merge may start research a few minutes later than usual.

## 3. Why the decisions on main were out of date

The decision register is published only if its whole text passes the screen. Two decisions mention documents that lead, indirectly, to a file with a restricted-benchmark marker. Since then no update reached main, and the advisor kept seeing old decisions as open.

**Fix, same branch.** A decision whose text fails the screen is now published with its ID, status, dates and chosen option only. This is how withheld review records are already handled. In the trial the register shows 25 decisions resolved and none open, two of them without their text.

## 4. Evidence the advisor does not get

The fix reopens the channel but does not make everything visible. In the trial the catch-up is READY with 436 artifacts from 21 tasks. Another 57 tasks stay out, because a document their results mention leads to something the screen does not accept. The claims register and the technical report are withheld for the same kind of reason.

Nothing restricted was found behind this. Most cases end in 16 files that only contain the name of a closed benchmark. They are logs of our own check commands, file lists, and scripts with a loop variable that happens to have the same name. The remaining cases are references to whole folders, binary files and tasks that refer to more files than the limit.

An exempt list for those 16 files was tried. It would raise the number of visible tasks from 21 to 39 of 78, and the register and the report would still be withheld. That is a small gain for a change to the disclosure rules, so it is not recommended. The better remedy is a short publication text with few references (OD-026 A), which the advisor can receive whole. New reports should name the files they rely on and not whole folders.

## 5. Tasks that are not moving

| Task | State | What happens next |
|---|---|---|
| `t0101-8dcecc`, register corrections | Waiting for cross-provider review | Reviewed on Monday. Its present version applies nothing, so the application follows at once under OD-024 |
| `t1228-ad5c14`, article corrections | Blocked by a whole-file hash | Overtaken by OD-020 and OD-023. Do not resume it |
| `t1215-023286`, B4k verification | Held since 12-17 | Leave it held. The roadmap proposes ending that line of work |

**Effect on the article.** Two of the register entries waiting for correction, B4K-22 and B4K-25, are cited by the article candidate. The corrections were compared with the article text. No sentence becomes wrong. After the corrections merge, only the stored copy of the register rows has to be rebuilt.

## 6. Limits for January and February

The December limits were restored correctly, and they now bind in the wrong place. On 1 January the limit of six tasks ended the day at 11:52 with Claude calls and four hours unused. Recommendation, open as OD-028, until 2027-02-28:

| | Now | Proposed | Why |
|---|---|---|---|
| Tasks a day | 6 | 9 | The December value, which used the whole day |
| Agent calls a day | 30 | 37 | The sum of the values below |
| Claude a day | 26 | 26 | Unchanged |
| Codex a day, a week | 4, 24 | 5, 30 | Its own account limit was hit on 12-24 after 42 calls in seven days |
| Antigravity a day, a week | 4, 24 | 6, 36 | It ran at 6 a day in December without hitting a limit |

No purchase, paid overage or API billing is involved.
