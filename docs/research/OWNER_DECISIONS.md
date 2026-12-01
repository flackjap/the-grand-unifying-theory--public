# Owner decisions register

Maintained by the research lab. Decisions are resolved only by the owner through the lab's authorization mechanism (`labctl decide`, or a policy change approved with `labctl approve-policy`). A pending decision blocks only the work listed under it.

## Open (0)

## Resolved (1)

### OD-001: Lab integration verification `make replay-check` is being killed (exit -15) on the runner. It failed integration of B1 (t1129-875b0f) and A2 (t1129-e273f6), even though make verify and make stage0-verify passed. During planning, `replay_f1_h1_i1_fixed_tqli --check --no-write` alone ran about 500 s in the foreground and then until a background time limit (up to 10 more minutes) without finishing, so its true run time is unmeasured. How should integration verification handle this check?

- **Significance:** Every lab PR, including today's task and re-attempts of B1 and A2, can fail integration for reasons unrelated to its content. Valid research outputs are then discarded and scarce cross-provider quota is wasted.
- **Options:** (a) Raise the runner's timeout for replay-check, after first measuring its full run time on the runner; (b) Run replay-check only when a PR touches files it covers (sim/replay_f1_h1_i1_fixed_tqli.cpp, F1/H1/I1 sources or replay data); run make verify and stage0-verify always; (c) Run replay-check in a scheduled job outside per-PR integration; (d) Leave unchanged and accept integration failures
- **Recommended:** (b), with (a) as a fallback (Lab outputs under research/, publication/ and similar paths cannot change the F1/H1/I1 replay results, so path-scoped triggering keeps the fail-closed guarantee where it matters and removes spurious failures. Option (a) needs a measured run time first, because the planning run only showed it exceeds 500 s. The lab may not change its own policy or runner, so only the owner can decide.)
- **Blocks:** Integration (PR merge) of lab tasks, including today's B6b and re-attempts of B1 and A2
- **Can continue meanwhile:** Authoring and same-session review of research artifacts; Planning and derivation work in all authorized tracks
- **Needs a policy change:** no
- Opened 2026-11-30; resolved 2026-12-01T01:50:35: **(a) Raise the runner's timeout for replay-check, after first measuring its full run time on the runner** ()

