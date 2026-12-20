# AMENDMENT A2 to PREREG.md (task t1220-a8a32f, finishing task t1220-dcffc0, revision r2)

Written 2026-12-20T10:04Z, **after** revision r1 and its cross-provider review (findings F1–F4). It is hashed into `AMENDMENT-A2.sha256.txt` before the revised `compare.py`, `controls.py`, `recompare_a2.sh` and the new `audit_r2.py` are first executed. `PREREG.md` (seal `1a4a875e…a727`) and `AMENDMENT-A1.md` (seal `325bfba3…35fa`) are **not** edited, and both seals must still verify. A2 changes no tolerance, adds no exclusion, and keeps the governing rule of A1.1 (pilot.csv `decision` binding). A2 runs no solver.

## A2.1 Candidate-side `rerun_*` rows in timing.csv (review F2)

Sealed P4/D3 exempt the **committed** r1 `rerun_*` rows (information only). D3 states that the regenerated sequence contains no `rerun_*` rows. P4 does not classify a regenerated `rerun_*` row, and r1 `compare.py:91` silently dropped such rows on the candidate side.

Rule from now on, under **both** verdict columns: every regenerated `timing.csv` row whose phase starts with `rerun_` is a **binding** difference. It is listed with all its values. The exemption applies to the reference side only. This can only move a verdict towards NOT-REPRODUCED.

Expected effect on the real data, stated before running: none. The regenerated `timing.csv` (SHA-256 `bccf1a25…bf05`) contains 0 `rerun_*` rows.

## A2.2 Field-level listing of within-phase order differences (review F3)

The aggregate message "row order within phase differs" is replaced by one information-only entry per differing position of the ordered (non-`rerun_`) row sequences. Each entry gives the position, the committed `(phase, job)` and the regenerated `(phase, job)`. The classification stays information only (P4). Expected on the real data, stated before running: 83 rows on each side; differing positions are listed individually (the r1 reviewer counted 6).

## A2.3 Wrapper exit status (review F4)

`recompare_a2.sh` (and the corrected `recompare_a1.sh` and `finalize.sh`) keeps all diagnostic output. It exits non-zero if any of the following fails: a seal check, the candidate hash pin, the control suite, the integrity manifest comparison, or the A2.5 acceptance check. Failure is never masked with `|| echo` or `|| true` on the final status.

## A2.4 Additional discriminating controls (expectations sealed now)

| id | manipulation of a copy of the committed reference used as candidate | expected governing / sealed-P4 (timing.csv) |
|---|---|---|
| K17 | append regenerated row `rerun_fake,fake,utc,0,1,False` (the reviewer's counterexample) | NOT-REPRODUCED / NOT-REPRODUCED |
| K18 | append regenerated row `rerun_fake,fake,utc,0.000,0,False` (completed, exit 0) | NOT-REPRODUCED / NOT-REPRODUCED |
| K19 | committed `rerun_*` rows removed from the candidate (reference unchanged) | REPRODUCED-WITHIN-TOLERANCE / REPRODUCED-WITHIN-TOLERANCE |
| K20 | K6 swap (two job rows of one phase): the information entry must name both swapped job ids at their positions | REPRODUCED-WITHIN-TOLERANCE / REPRODUCED-WITHIN-TOLERANCE, plus a listing check |

K19 checks that the reference-side exemption still holds. K0–K16 keep their sealed expectations. The control suite passes only if all 21 controls (K0–K20) give their registered result.

## A2.5 Acceptance of the r2 tool changes (no relabelling)

- The candidate files are the hash-pinned regenerated outputs (`r0_regenerated_sha256.txt`). No solve is re-run.
- The new `verdicts.csv` must be **byte-identical** to the r1 `verdicts.csv` (SHA-256 `5c8b5bc6ef4dfe06c57dedab2d1c0fee592a69c45822170c250aa20668a1b138`), apart from the `n_info_diff` count of `timing.csv`. That count may change only because A2.2 lists positions individually. Any other change is reported as a finding, not absorbed.
- The governing overall verdict is expected to stay **NOT-REPRODUCED**.

## A2.6 Per-cell classification and pilot-gate derivation (task t1220-dcffc0; information only, no rule change)

`audit_r2.py` reads only committed files. It writes:
- `cells.csv`: one row per solver job and per skipped command, with its status in the archived run (committed `timing.csv`, r0 and r1 rows) and in the regenerated run, and its class:
  - (a) completed in both;
  - (b) completed in only one run;
  - (n) run in neither.

  For class (a), the row records whether the binding outputs fed by that job agree under P4/A1.
- `pilot_gate.txt`: the PREREG_STAGE2C §4 GO test and the per-command budget gate, evaluated from the recorded `t_p`, `T_proj`, `used`, the projections and the frozen constants (`BUDGET_S = 1500`, `KAPPA = 1.5`). It shows numerically whether each decision depends only on timing inputs.

These outputs do not enter any verdict.

## A2.7 Governance disclosure (review F1)

In revision r1, `make` was run at the repository root of the author workspace. This created two build products outside scope and outside scratch: `sim/replay_f1_h1_i1_fixed_tqli` and `sim/verify_regressions`. The author deleted them afterwards. This is a write-scope violation, and deleting the files does not undo it. It is disclosed here and in the task report for owner disposition. In r2, all `make` targets run only in a copy of the repository under `$LAB_SCRATCH`.
