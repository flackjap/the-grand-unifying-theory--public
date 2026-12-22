# B4k step-3c re-execution, bracket #B only (t1222-5d975e): preregistration (sealed before any run)

Sealed 2026-12-22 by lab task t1222-5d975e (author: Claude, research-author role). I wrote it before running any phase of this task and before any output of this task existed. Its SHA-256 is recorded in `PREREG.sha256.txt` next to this file. The driver `sim/lab/b4k/reexec_step3c_b_t1222-5d975e/run_phase.py` recomputes that hash at the start and end of every phase. After a phase has started, no item, rule, compared field, excluded field, kill limit or cap is added, dropped or changed.

**Inheritance.** The binding-item definitions, the timing-exclusion list T1–T6 and the ordered verdict rule are those of the sealed predecessor preregistration `research/track-b/B4k-krein-index/reexec-step3c-t1221-0eef92/PREREG.md` (SHA-256 `ab6d36f825dc54ff11ad929f091cee803572e4f7192016203ce37e8478109fef`), sections R2, R3 and R5. They are restricted here to the #B items. Only the execution parameters (§Q1) differ. Where this file restates a rule, the restatement is meant to be identical in content. If any restatement differs from the predecessor, the predecessor's wording governs.

## Q0. Question, scope, success and failure conditions

**Question.** I run the committed, unchanged step-3c evaluation code on the gated #B export at $(\omega,h,r_{\max})=(0.30,0.1,60)$, $N=599$, with a certifier hard kill sized to this host. Does it reproduce the archived #B binding fields of `data/lab/b4k/step3c/{bracket.csv,summary.txt}`? These are `n_neg` lo/hi, `sign detQ` lo/hi, outcome `CERTIFIED`, the location statement $[5.323091, 5.432230]\times10^{-8}$, and the `OUTSIDE` classification of the frozen `dgeev` modulus `1.320616e-07` of type `REAL`. They also include the non-timing cells of `bracket.csv` row B and `summary.txt` line 6 after the T2 mask.

**Scope (MODEL_ASSUMPTION, N3).** The scope is one exported finite rational matrix pair $(K_0,G)$ of the discrete $l=0$ M-FLS linearization at (0.30, 0.1, 60), $N=599$, and the exact sign evaluations of $\det Q(\lambda)$ at the two pre-registered dyadic end points `0x1.c940000000000p-25` and `0x1.d2a0000000000p-25`. Any verdict is a statement about committed code and its output on this host and toolchain. It says nothing about the continuum, other settings or $N$, nonlinear or dynamical stability, other model classes or the foundational Dynamic-Space Hypothesis. There is no new physics and no change to any parameter, grid, end point or threshold. No register status changes.

**Success (for the task, not for the hypothesis).** Every binding item in Q3 gets exactly one result, and the record gets exactly one governing verdict under Q5. Both are produced mechanically by `sim/lab/b4k/reexec_step3c_b_t1222-5d975e/compare.py`. `data/lab/b4k/step3c/` and the committed `sim/lab/b4k/` top-level files must be byte-unchanged afterwards. Any of the verdicts is an acceptable outcome.

**Failure.** Any of the following is a failure: a phase starts before this hash is recorded; this file changes after a phase has started; phases run concurrently; more than one background command is launched; an evaluation runs outside the Q1 limits; the export gate is bypassed; a committed file outside the task's scope paths is written; a timing exclusion is added after results are seen; or a timeout or kill is reported as evidence about the bracket.

## Q1. Execution parameters (the only change relative to t1221-0eef92)

- **Driver.** `python3 -I sim/lab/b4k/reexec_step3c_b_t1222-5d975e/run_phase.py <phase>`, run from the repository root, in this order:
  1. `check before` (foreground): archive and code integrity check (Q2).
  2. `prep` (foreground): runs exactly `sh sim/lab/b4k/run_step3c.sh prep`, unchanged, with outer cap **300 s**. It also writes `toolchain.txt`.
  3. `B` (**the single background command** of this task): runs the #B evaluations through the **committed** function `certify_step3c.bracket(scr, 'B')`. A child process `python3 -IB run_phase.py _child_B <scr>` imports the unchanged module `sim/lab/b4k/certify_step3c.py`, sets the module constant **`KILL_S = 1500.0`** at runtime (committed value 570.0) and calls `bracket`. Nothing else in the module is touched. The child first repeats the runner's own checks for phases A and B: the `PREREG_STEP3C.md` SHA-256 against `PREREG_STEP3C.sha256.txt`, and the environment `VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1`. The committed `bracket` starts the `lo` and `hi` `certify_step2.py peval` workers in parallel, as committed. The **outer cap is 1620 s** on the process group, after which it is killed. A kill by either limit is an operational outcome.
  4. `finish` (foreground): runs exactly `sh sim/lab/b4k/run_step3c.sh finish`, unchanged, with outer cap **300 s**. It copies the regenerated `bracket.csv`, `checks.csv`, `summary.txt` and `SHA256SUMS.txt` (the last as `scratch_hashes.txt`) into the record.
  5. `check after` (foreground): same as step 1.
- **Environment overrides** for every phase, and no others: `B4K3C_OUT=$LAB_SCRATCH/reexec_t1222/out`, `B4K3C_SCRATCH=$LAB_SCRATCH/reexec_t1222/scr`, `TMPDIR=$LAB_SCRATCH/reexec_t1222/tmp`.
- **Export gate (precondition of `B`).** Before it launches the child, the driver reads `scr/gate.json`. It requires `selftest` true, `endpoints.B` true and `export.B.match` true, and it requires the SHA-256 of `scr/k0_export_w300_r60_h01.txt` to equal `cf2ca27fe3f14e3a9916aab3bd66d2f42e3b4df5946081b136b98e5de27cdb01`. If any of these fails, no evaluation runs. The driver records `not_started` with the reason, and the dependent items are DIFFERS (gate failure is not operational, per t1221 R3).
- **Phase order.** The driver refuses to run a phase unless every earlier phase has a record in `runs.json`.
- **Not re-run.** Bracket #A (phase `A`) is **not** run. The predecessor record already reproduced it, and it is out of scope here. The `finish` step will therefore write row A of `bracket.csv` and line 4 of `summary.txt` as `NOT RUN (operational): no evaluation output`. This is known before any run. Row A and line 4 are not binding here and bear on nothing (Q4).
- **Recorded** in `data/lab/b4k/reexec_step3c_b-t1222-5d975e/`: `runs.json` (per phase: command, overrides, UTC start and end, wall seconds, exit code, `timed_out`, cap, PREREG hash at start and end, `uptime` load averages before and after), `stdout_<phase>.txt`, `toolchain.txt`, `archive_check_before.txt` and `archive_check_after.txt`, `code_check_before.txt` and `code_check_after.txt`, the copies listed under `finish`, `verdicts.csv`, `cmp_*.txt` and `SHA256SUMS.txt`. Exports and JSON stay in scratch. Only their hashes are committed.

## Q2. Integrity checks

- **Archive.** `shasum -a 256 -c` is run in `data/lab/b4k/step3c/` against the first three lines of its `SHA256SUMS.txt`. It must report `bracket.csv: OK`, `checks.csv: OK`, `summary.txt: OK` and exit 0, both before and after.
- **Code.** The SHA-256 of every top-level committed file `sim/lab/b4k/*.py`, `*.cpp`, `*.sh` must be identical before and after. No `__pycache__` directory may appear in `sim/lab/b4k/` (all Python runs with `-B`, and the committed module sets `sys.dont_write_bytecode`).
- **PREREG.** The hash of this file must match `PREREG.sha256.txt` at the start and end of every phase.

## Q3. Binding items (#B restriction of t1221 R3; all comparisons are exact string or byte identity)

References: the committed `data/lab/b4k/step3c/{bracket.csv,checks.csv,summary.txt}` and the hashes recorded in `data/lab/b4k/step3c/SHA256SUMS.txt`.

| Item | Rule |
|---|---|
| I1 `selftest` (prerequisite of #B) | regenerated `checks.csv` pencil self-test row result `OK`, and `summary.txt` line `PENCIL SELF-TEST: PASS` present |
| I2 `endpoints_B` | `checks.csv` end-point row B: value equals the committed value and result `OK`; `bracket.csv` row B `lam_lo_hex`, `lam_hi_hex`, `lam_lo`, `lam_hi` identical |
| I3 `gate_B` | `checks.csv` matrix-gate row B `MATCH`, with value identical to the committed value |
| I4 `export_hash_B` | SHA-256 of the regenerated `k0_export_w300_r60_h01.txt` = `cf2ca27fe3f14e3a9916aab3bd66d2f42e3b4df5946081b136b98e5de27cdb01` |
| I5 `nneg_sign_B` | `bracket.csv` row B `n_neg_lo`, `n_neg_hi`, `signdetQ_lo`, `signdetQ_hi` identical to the committed values (600, 599, −1, 1) |
| I6 `outcome_B` | `bracket.csv` row B `outcome` identical (`CERTIFIED`) |
| I7 `location_B` | `bracket.csv` row B `statement` identical |
| I8 `dgeev_B` | `bracket.csv` row B `dgeev_vs_location` identical (`OUTSIDE`), with `dgeev_mag` and `dgeev_type` identical (`1.320616e-07`, `REAL`) |
| C2 row B | same header in `bracket.csv`; row B present; every cell of row B except T1 (`seconds_lo`, `seconds_hi`) string-identical under Python `csv` parsing |
| C3 line 6 | `summary.txt` line 6 (`BRACKET #B …`) identical after replacing the T2 token (`seconds <a>/<b>`) by `seconds <T>` |

**Per-item result.** Each item gets `IDENTICAL`, `DIFFERS` or `NOT-DETERMINED`, as in t1221 R3. An item is `NOT-DETERMINED` (operational) if any of the following holds: the phase that produces it timed out, was killed, exited non-zero or did not start for a non-gate reason; the output it needs is missing; or a needed evaluation carries a `NOT RUN (operational)` note (certifier hard kill or worker exit failure). Otherwise the comparison is made and the item is `IDENTICAL` or `DIFFERS`. A `NOT RUN:` caused by a self-test FAIL, an end-point mismatch or a gate MISMATCH is not operational. In that case the upstream item and the dependent items are `DIFFERS`. I1–I4 are produced by `prep` and `finish`. I5–I8, C2 row B and C3 line 6 are produced by `prep`, `B` and `finish`.

**Timing exclusions** (t1221 R2, unchanged): T1 `bracket.csv` `seconds_lo`, `seconds_hi`; T2 the `seconds <a>/<b>` token in `BRACKET` lines of `summary.txt`; T3 `gate.json` `export.<k>.seconds`; T4 `seconds` in `peval_*.json` and `eval_*.json`; T5 runner stdout timing; T6 the hash lines of `bracket.csv`, `summary.txt`, `gate.json`, `peval_*.json` and `eval_*.json`. No other field is excluded. The `note` and `statement` cells are **not** excluded.

## Q4. Not binding (information only, reported beside the verdict)

The following are information only: T1–T6 values and hashes; wall times and load; `checks.csv` byte identity (C1, reproduced in t1221 and not re-adjudicated here, though it is reported); row A of `bracket.csv` and lines 1–5 of `summary.txt` (row A and line 4 are expected to read NOT RUN because phase A is not executed by design); and the `k0_export_w900` hash.

## Q5. Governing verdict (t1221 R5, restricted to #B; the first rule that applies decides)

1. If a PREREG integrity check failed, or the archive or code check (Q2) fails before or after, the verdict is **NOT-DETERMINED** (integrity). A failure after the run is also reported as a task failure.
2. If any Q3 item is `DIFFERS`, the verdict is **NOT-REPRODUCED**, whatever the state of the other items.
3. If any Q3 item is `NOT-DETERMINED`, the verdict is **NOT-DETERMINED** (operational). A timeout or kill is never evidence about the bracket.
4. If all Q3 items are `IDENTICAL` and the regenerated `bracket.csv` row B and `summary.txt` line 6 are byte-identical to the committed ones, including the timing cells, the verdict is **REPRODUCED-BYTE-IDENTICAL**.
5. Otherwise, with all Q3 items `IDENTICAL` and all #B differences confined to T1–T6, the verdict is **REPRODUCED-WITHIN-TOLERANCE**. The only "tolerance" is the exclusion of T1–T6. There is no numerical tolerance.

## Q6. What the record will not claim

- It makes no claim about the continuum, other settings or $N$, nonlinear or dynamical stability, other model classes or the foundational hypothesis.
- Only #B binding fields bear on B4K-29 … B4K-31. The frozen step-3b `dgeev` magnitude and type (`1.320616e-07`, `REAL`) are inputs hard-coded in `certify_step3c.py` and are not re-run. The OUTSIDE classification is therefore reproduced only as a comparison of the re-certified exact bracket against frozen numbers.
- The cluster-correspondence premise of B4K-32 and B4K-33 is not addressed. The cross-provider re-implementation of step 3c is not re-adjudicated.
- A reproduction verdict is not a review of register entries. No technical report, claims register, article or publication file is edited. A proposed row G3 wording is given in `REPORT.md` for a later report task.
