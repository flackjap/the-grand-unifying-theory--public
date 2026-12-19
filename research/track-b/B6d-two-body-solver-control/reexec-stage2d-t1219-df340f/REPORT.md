# B6d stage 2d: pre-registered re-execution of the committed command (task t1219-df340f) — report

Date: 2026-12-19. Track B. Governed by [`PREREG.md`](PREREG.md) (SHA-256 `394a8bbafa85325803aec43cbf45f9db8b686ed8c6e12e491dff6f07f62e65e4`, in [`PREREG.sha256.txt`](PREREG.sha256.txt)). Tools: `sim/lab/b6d/reexec_stage2d_t1219-df340f/` (standard library only, no solver code). Receipts: `data/lab/b6d/reexec_stage2d-t1219-df340f/`.

**N3 scope sentence.** Every result below is a statement about whether one committed command (the B6d stage-2d driver `sim/lab/b6d/stage2d/run_stage2d.py`, phases build → analyze in fresh-run mode, with the unmodified stage-2b solver copy and imported stage-2c scoring code) regenerates its committed outputs in `data/lab/b6d/stage2d/` on one Darwin arm64 host with the toolchain in §2. It is not a solver-accuracy, joint-limit, continuum, gravitational-dynamics or review-status statement. It changes no register entry or claim wording, and it says nothing about the foundational Dynamic-Space Hypothesis.

## 0. Result

**[NUMERICAL_OBSERVATION]** (scope: the committed stage-2d command on this host and toolchain) Preregistered verdict: **REPRODUCED-WITHIN-TOLERANCE**. Every binding field is string-identical to the committed value. `ladder.csv`, `extrapolation.csv`, `control.csv` and `derivation.csv` are byte-identical. `ck_rows.csv`, `gate.csv`, `pilot.csv`, `summary.txt` and `timing.csv` differ only in preregistered excluded timing fields. No information-only field differs. Command: `sh sim/lab/b6d/reexec_stage2d_t1219-df340f/finalize.sh` (runs `compare.py`), after the nine phase commands of §3. Receipt: `verdicts.csv`.

## 1. Question, success and failure conditions (fixed before any run)

- **[OPEN_QUESTION]** (scope: the committed stage-2d command on this host) Does the unchanged driver, re-executed from source in a scratch working copy against the committed stage-2c inputs, regenerate the committed binding outputs? These are the 32 final-checkpoint rows, gate PASS, control PASS, per-grid X3, the two extrapolated X3 limits with their uncertainties, `VERDICT X3 limit: UNDECIDED` and `VERDICT BC comparison: BC-CONSISTENT-LIMIT`, which underlie register entries B6D-30/B6D-31. (Answered in §0 and §4 for this host.)
- **[MODEL_ASSUMPTION]** (scope: this audit) The following are those of `PREREG.md` P2–P8, sealed before the first run: verdict categories, binding/excluded/information-only fields, phase order, the 900 s per-phase cap, the `B6D2D_LEFT_MIN` values (52, 52, 51, 48, 44), the verdict rule and the controls. The test is the driver README's statement that all solver outputs except `wall_s` are deterministic. That statement is not a premise.
- **[MODEL_ASSUMPTION]** (scope: this audit) The working copy holds copies of `sim/`, `data/lab/b6d/` (with `stage2d/` emptied) and `research/track-b/B6d-two-body-solver-control/`. `B6D2D_OUT`, `LAB_SCRATCH` and `TMPDIR` point inside it (PREREG P1). The phases `sums`, `correct` and `flux` were not run.

## 2. Freeze, toolchain and integrity

- **[NUMERICAL_OBSERVATION]** `PREREG.md` was hashed at 2026-12-19T13:00:52Z (`shasum -a 256 PREREG.md > PREREG.sha256.txt`). `manifest_before.txt` was taken immediately after. The first phase (`build`) started at 13:00:53Z (`runs.json`). Limitation: the snapshot has no Git metadata, so the freeze evidence is the hash plus the timestamps, not a commit.
- **[NUMERICAL_OBSERVATION]** Toolchain (`toolchain.txt`): macOS 26.6.2 arm64; Python 3.14.8 (`/opt/homebrew/opt/python@3.14/bin/python3.14`); `g++` = Apple clang 21.0.0 (clang-2100.3.34.2), target arm64-apple-darwin25.6.0. The original run used Python 3.14.8 and `g++ -O3 -std=c++17 -Wall`. Its compiler version is not recorded in the committed stage-2d outputs, so whether the compiler was identical is **unknown**. The regenerated `timing.csv` build note carries the same prereg, solver and stage-2c-driver SHA-256 values as the committed one: `436de593…0643`, `6e55f910…72f5`, `c082d2e6…5004`.
- **[NUMERICAL_OBSERVATION]** The integrity manifest covers 61 files in `data/lab/b6d/stage2c/`, `data/lab/b6d/stage2d/`, `sim/lab/b6d/**` (this task's tool directory excluded) and the B6d `PREREG*` files. It is identical before and after the run (`manifest_check.txt`: `manifest_before == manifest_after: IDENTICAL (61 files)`). Command: `sh sim/lab/b6d/reexec_stage2d_t1219-df340f/manifest.sh`.
- **[NUMERICAL_OBSERVATION]** Build stderr contained two `xcrun: error: couldn't create cache file …` lines (sandbox, system temp directory). The build exited 0 and the driver printed `prereg sha ok, solver sha ok`.

## 3. Run record (`runs.json`; each phase = `python3 -I sim/lab/b6d/reexec_stage2d_t1219-df340f/reexec.py phase <phase>`)

| # | phase | LEFT_MIN | start (UTC) | wall s | exit | killed | driver output (last line) |
|---|---|---|---|---|---|---|---|
| 1 | build | – | 13:00:53 | 1.4 | 0 | no | build exit 0 prereg sha ok, solver sha ok |
| 2 | derive | – | 13:00:55 | 0.6 | 0 | no | origin predicted effective q 2.9314 |
| 3 | gate | 52 | 13:01:02 | 22.3 | 0 | no | GATE PASS (wall 22.2s) |
| 4 | pilot | 52 | 13:01:24 | 77.2 | 0 | no | PILOT t_p=76.70s ok=True T_proj=481.1s used=99.0s -> GO |
| 5 | ladder S125_H16 | 51 | 13:02:44 | 143.6 | 0 | no | failed/killed: [] |
| 6 | ladder S150_H20 | 48 | 13:05:08 | 213.6 | 0 | no | failed/killed: [] |
| 7 | ladder S150_H16 | 44 | 13:08:45 | 480.4 | 0 | no | failed/killed: [] used 935.9s |
| 8 | ckrows | – | 13:16:48 | 0.1 | 0 | no | ck_rows.csv: 32 rows |
| 9 | analyze | – | 13:16:48 | 0.1 | 0 | no | (summary printed, exit 0) |

- **[NUMERICAL_OBSERVATION]** All nine phases exited 0, well within the 900 s cap, in the preregistered order (`reexec.py` refuses out-of-order or repeated phases). The driver's internal solve wall time was 935.9 s (original 964.0 s). The regenerated `timing.csv` has the same 38 (phase, job, exit, killed) records as the committed one, with no `__skipped__` or killed job. The order differs only by worker completion order, which is a timing effect.
- **[NUMERICAL_OBSERVATION]** Execution mode, disclosed as it happened. Phases 1–4 and 8–9 ran as foreground tool calls, with several phase commands chained by `&&` in one call. Phases 5 and 6 ran as one background tool call that chained the two phase commands with `&&`, so they ran strictly sequentially. Phase 7 ran alone as one background call. For phases 5–7, the author waited with a single blocking `kqueue` NOTE_EXIT wait on the process (no polling loop). No two phases overlapped (the start/end times in `runs.json` do not overlap). Whether chaining two sequential phases in one background call counts as a "batch" under the task wording is left to the reviewer.

## 4. Field-level comparison (`verdicts.csv`, `cmp_<file>.txt`)

| file | byte-identical | binding diffs | info diffs | excluded diffs | result |
|---|---|---|---|---|---|
| `ck_rows.csv` | no | 0 | 0 | 32 (`wall_s`) | BINDING-IDENTICAL |
| `gate.csv` | no | 0 | 0 | 1 (`wall 21.6s` → `wall 22.2s`) | BINDING-IDENTICAL |
| `ladder.csv` | yes | 0 | 0 | 0 | BYTE-IDENTICAL |
| `extrapolation.csv` | yes | 0 | 0 | 0 | BYTE-IDENTICAL |
| `control.csv` | yes | 0 | 0 | 0 | BYTE-IDENTICAL |
| `derivation.csv` | yes | 0 | 0 | 0 | BYTE-IDENTICAL (incl. `quad_check` 3.886e-15) |
| `pilot.csv` | no | 0 | 0 | 4 (`utc`, `t_p_s` 76.384→76.703, `T_proj_s` 479.1→481.1, `used_s` 98.2→99.0; `decision` GO in both) | BINDING-IDENTICAL |
| `summary.txt` | no | 0 | 0 | 1 (`Solve wall time used … 964.0 s` → `935.9 s`) | BINDING-IDENTICAL |
| `timing.csv` | no | – | – | whole file (excluded) | BINDING-IDENTICAL |

- **[NUMERICAL_OBSERVATION]** (P6 items) The regenerated `summary.txt` contains `VERDICT X3 limit: UNDECIDED` and `VERDICT BC comparison: BC-CONSISTENT-LIMIT (|d|/(U_tc+U_or) = 0.032)`. The lines `X3 limit tc: x_inf = 1.0191936851, x_inf-1 = +1.9194 pp, U = 0.0303 pp …` and `X3 limit or: x_inf = 1.0192336007, x_inf-1 = +1.9234 pp, U = 0.0951 pp …` are string-identical to the committed ones, as are the gate line (`PASS`), the control line (`PASS`; byte-identical to stage-2c `control.csv`: YES) and all per-grid lines. All 32 `ck_rows.csv` rows (every one of the 49 columns except `wall_s`) are string-identical. The gate's 8 rows are `IDENTICAL` with 43 fields.
- **[NUMERICAL_OBSERVATION]** The only differing cells are preregistered timing exclusions. All are listed with both values in `cmp_ck_rows_csv.txt`, `cmp_gate_csv.txt`, `cmp_pilot_csv.txt`, `cmp_summary_txt.txt` and `cmp_timing_csv.txt`. No binding or information-only cell differs, so there is no differing binding or information-only cell to list.

## 5. Discriminating controls (`controls.log`; `python3 -I sim/lab/b6d/reexec_stage2d_t1219-df340f/controls.py $LAB_SCRATCH/reexec2d_t1219/controls data/lab/b6d/reexec_stage2d-t1219-df340f/controls.log`)

- **[NUMERICAL_OBSERVATION]** All 8 controls gave their preregistered result (`ALL CONTROLS AS PRE-REGISTERED: YES`):
  - K0: each of the 9 committed references compared with itself gives REPRODUCED-BYTE-IDENTICAL, and every file is sha-identical.
  - K1 (`ck_rows` `E_tot` digit), K2 (`extrapolation` `x_inf` digit), K3 (UNDECIDED line changed) and K4 (gate PASS→FAIL) each give NOT-REPRODUCED.
  - K5 (`extrapolation.csv` removed) and K7 (`runs.json` phase killed at cap) each give NOT-DETERMINED (operational).
  - K6 (timing-only change) gives REPRODUCED-WITHIN-TOLERANCE.
- **[NUMERICAL_OBSERVATION]** A tooling dry run of `controls.py` on the committed references only was made before sealing, in scratch (not evidence). It gave the same outcomes.

## 6. Limitations and what remains open

- **[OPEN_QUESTION]** (scope: reproduction gap G7 of the technical-report draft) The **stage-2c** part of G7 is still open: the stage-2c ladder (summed `__command__` wall time 1366 s) was not re-run here. This record closes, for this host and toolchain only, the stage-2d part of G7. Whether the drafts' G7 row is updated is an owner/editor decision. This task does not edit the technical report, the article or the claims register.
- **[DERIVATION]** (premises: the committed stage-2d inputs to `analyze` are `gate.csv`, `ck_rows.csv`, `timing.csv`, `derivation.csv`; the imported stage-2c scoring is deterministic given those inputs) The binding inputs to the stage-2d X3 limits and verdicts were regenerated from fresh solves. So the B6D-31 verdict line is a deterministic function of a regenerable computation on this host, not of an archived intermediate only. This says nothing about whether UNDECIDED is the correct physical or continuum verdict. Solver accuracy, the joint (L,h) limit and the review status of B6D-30/B6D-31 are untouched.
- **[HYPOTHESIS]** (scope: other hosts/toolchains) Byte-level agreement on a different CPU architecture, compiler or optimisation behaviour is not tested. Floating-point results of `-O3` builds can differ across compilers, so cross-host reproduction remains untested.
- **[MODEL_ASSUMPTION]** (scope: this audit's verdict rule) Rule ordering (PREREG P5) puts any nonzero exit before field comparison. A regenerated control FAIL would make `analyze` exit 1 and would be classified NOT-DETERMINED rather than NOT-REPRODUCED. This branch did not occur (control PASS, byte-identical). It is noted as a weakness of the rule as written, not changed after the run.
- **[OPEN_QUESTION]** (scope: independence of this replication) The committed outputs record neither the original run's compiler version nor its machine. Whether this host and compiler are the same as the original run's is therefore unknown. The result shows that the committed command is regenerable here. It is not established as independent-hardware replication.

## 7. Model-assumptions register (neutrality standard §3)

This task introduces no physical model and assesses none. The only assumptions are procedural:

| id | assumption | type | where used | effect if false |
|---|---|---|---|---|
| A1 | Committed driver, solver copy, stage-2c module, PREREG_STAGE2D and stage-2c data are used unmodified | MODEL_ASSUMPTION (procedural), checked by driver hash asserts and the 61-file manifest | all phases | a re-run of a different command; would be caught by the manifest/hash asserts |
| A2 | Timing fields (`wall_s`, wall text, pilot projection/GO, `timing.csv`) are non-binding | MODEL_ASSUMPTION (preregistered exclusion) | compare.py | a timing-dependent decision path (e.g. a skip) would surface as an operational `__skipped__` row, which is checked |
| A3 | String identity is the tolerance for binding fields | MODEL_ASSUMPTION (preregistered) | compare.py | stricter than needed; cannot cause a false REPRODUCED |
| A4 | The scratch working copy reproduces the repository-relative layout the driver needs | MODEL_ASSUMPTION | reexec.py setup | a missing input would give a nonzero exit (operational), not a false pass |

## 8. Repository checks (after the last artifact; summary lines only)

These lines were appended after the checks ran. No other artifact was changed after the checks. Toolchain as in §2, working snapshot without Git metadata (no head SHA available).

- **[NUMERICAL_OBSERVATION]** `make verify`: `SUMMARY: 30 passed, 0 failed` (exit 0).
- **[NUMERICAL_OBSERVATION]** `make replay-check`: `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`; `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed`; the deliberate single-field corruption self-test reported 81 passed, 1 failed and exited 1, as required (exit 0 overall).
- **[NUMERICAL_OBSERVATION]** `make stage0-verify`: VERIFIED OK, both optimization levels (exit 0).
