# AMENDMENT A1 to PREREG.md (task t1220-a8a32f, revision r1)

Written 2026-12-20T09:45Z, **after** the r0 run and after the cross-provider review r1. It was hashed into `AMENDMENT-A1.sha256.txt` before the revised `compare.py`/`controls.py` were first executed. `PREREG.md` is **not** edited. Its original seal (`PREREG.sha256.txt`, `1a4a875e…a727`) still verifies. This amendment adds rules. It does not relax any rule.

## A1.1 Governing exclusion rule (review finding F1)

The task file (`.lab/TASK.json`, assumptions) lists the excluded fields: `wall_s`, utc/start times, `t_p_s`, `T_proj_s`, `used_s`, compute-used lines, and the summary `Mode:` line. It states: "Any other difference is NOT-REPRODUCED for that item." Sealed P4 also excluded the pilot.csv `decision` column, which goes beyond that list. The r0 run then showed `decision` changing from `PARTIAL-GO` to `GO`.

Rule from now on:
- **Governing verdict** (`verdicts.csv` column `verdict`): the task file's list. pilot.csv `decision` is **binding**. Every other field class in P4 is unchanged.
- **Sealed-P4 verdict** (`verdicts.csv` column `verdict_sealed_P4`): computed and reported alongside, unchanged.
- The overall verdict follows the governing column. This amendment does not add an exclusion. It removes one. Any future change to the governing exclusion list requires owner authorization.

Expected consequence, stated before re-running: pilot.csv becomes NOT-REPRODUCED (governing) and the overall verdict becomes NOT-REPRODUCED (governing). The sealed-P4 overall verdict stays REPRODUCED-WITHIN-TOLERANCE.

## A1.2 Header cells (review finding F3)

P4 makes the header binding. The r0 `compare.py` applied column exclusions to row 0 as well. Fix: header cells are always binding under both rules.

## A1.3 Additional discriminating controls (registered now, expectations sealed)

| id | manipulation of a copy of the committed reference | expected governing / sealed-P4 |
|---|---|---|
| K13 | pilot.csv header `decision` renamed `NO-GO (pilot failed)` | NOT-REPRODUCED / NOT-REPRODUCED |
| K14 | ck_rows.csv header `wall_s` renamed `wall_x` | NOT-REPRODUCED / NOT-REPRODUCED |
| K15 | pilot.csv `decision` data cell altered (PARTIAL-GO ↔ GO) | NOT-REPRODUCED / REPRODUCED-WITHIN-TOLERANCE |
| K16 | pilot.csv `used_s` data cell altered | REPRODUCED-WITHIN-TOLERANCE / REPRODUCED-WITHIN-TOLERANCE |

K0–K12 keep their sealed expectations (P7). Under the governing rule they are unchanged, because none of them touches `decision` or a header.

## A1.4 Re-comparison procedure (no new solves)

The r0 scratch working copy no longer exists. The regenerated outputs committed in `data/lab/b6d/reexec_stage2c-t1220-a8a32f/` (12 files plus `chain_stage2d_summary.txt`) are used as the candidate. Before re-comparison, `recompare_a1.sh` checks that each copy's SHA-256 equals the "regenerated" hash recorded in the r0 `cmp_*.txt` (stored in `r0_regenerated_sha256.txt`). The solver phases are not re-run. The reviewer already re-ran all 19 steps independently, and the comparison inputs are hash-pinned.

Acceptance for the r1 tool changes: under the sealed-P4 column, every item verdict must equal the r0 `verdicts.csv`. Any change other than the pilot.csv governing verdict and the governing overall verdict must be reported.

## A1.5 Wording corrections (findings F2, F4; no rule change)

- In archive mode, stage-2d `analyze --archive` reads the stage-2c `tolerance.csv`, `ladder.csv` and `control.csv` (`sim/lab/b6d/stage2d/run_stage2d.py`, lines 405, 416 and 448). It does **not** read stage-2c `ck_rows.csv`. Its gate and stage-2d checkpoint inputs come from the committed `data/lab/b6d/stage2d` archive.
- timing.csv information-only differences: 38 committed r1 `rerun_*` rows plus one within-phase ordering difference (39 entries in total).
