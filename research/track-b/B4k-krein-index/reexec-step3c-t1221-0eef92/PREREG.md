# B4k step-3c re-execution (t1221-0eef92): preregistration (sealed before any run)

Sealed 2026-12-21 by lab task t1221-0eef92 (author: Claude, research-author role). It was written before any phase of `sim/lab/b4k/run_step3c.sh` was started in this task and before any re-run output existed. Its SHA-256 is recorded in `PREREG.sha256.txt` next to this file. The driver checks that hash at the start and at the end of every phase. No item, rule, compared field or excluded field is added, dropped or re-ruled after any phase has started.

## R0. Question, scope, success and failure conditions

**Question.** When the committed step-3c pipeline is re-executed unchanged on this host (`sh sim/lab/b4k/run_step3c.sh prep`, then `A`, then `B`, then `finish`), does it reproduce the committed outputs in `data/lab/b4k/step3c/` (`bracket.csv`, `checks.csv`, `summary.txt`) and the recorded scratch-file hashes in `data/lab/b4k/step3c/SHA256SUMS.txt`?

**Scope (MODEL_ASSUMPTION, N3).** The re-run concerns only the two exported finite rational matrix pairs $(K_0, G)$ of the discrete $l=0$ M-FLS linearization at $(\omega,h,r_{\max}) = (0.90,0.1,60)$ [#A] and $(0.30,0.1,60)$ [#B], $N=599$, and the exact sign evaluations of $\det Q(\lambda)$ at the two pre-registered dyadic end points per setting. Any verdict is a statement about a committed command and its output on this host. It says nothing about the continuum, other settings, nonlinear or dynamical stability, other model classes or the foundational Dynamic-Space Hypothesis. No new physics, no parameter, grid or threshold change. No register status changes.

**Success condition (for the task, not for the hypothesis).** Each binding item (R3) gets exactly one per-item result and the record gets exactly one governing verdict (R5), both produced mechanically by `sim/lab/b4k/reexec_step3c_t1221-0eef92/compare.py`, with `data/lab/b4k/step3c/` byte-unchanged afterwards. Any of the four verdicts is an acceptable outcome. **Failure conditions:** a phase starts before this hash is recorded; this file changes after a phase has started; phases run concurrently; a committed file outside the task scope paths is written; a timing exclusion is added after results are seen.

## R1. Execution rules

- Driver: `python3 -I sim/lab/b4k/reexec_step3c_t1221-0eef92/run_phase.py <phase>`, `<phase>` in `prep`, `A`, `B`, `finish`, run from the repository root, **one foreground command per phase, in this order**, never concurrently. The driver refuses to start a phase unless every earlier phase has a record in `runs.json`.
- The driver runs exactly `sh sim/lab/b4k/run_step3c.sh <phase>` from the repository root, with these environment overrides and no others:
  - `B4K3C_OUT=$LAB_SCRATCH/reexec_t1221/out`
  - `B4K3C_SCRATCH=$LAB_SCRATCH/reexec_t1221/scr`
  - `TMPDIR=$LAB_SCRATCH/reexec_t1221/tmp`
  The runner sets `VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1` itself and checks the frozen `PREREG_STEP3C.md` SHA-256 itself. The committed `sim/lab/b4k/*.py`, `*.cpp` and `run_step3c.sh` are used unchanged. Inside phases `A` and `B` the committed certifier runs its `lo` and `hi` evaluations as two parallel workers. That is part of the committed pipeline. Phases are never concurrent with each other.
- Caps: **540 s** wall-clock per phase and **1500 s** total. The driver runs the runner in its own process group and kills the group at `min(540, 1500 - elapsed_total)` seconds. It refuses to start a phase once 1500 s of total phase wall time has been used. The certifier's own hard kill is at 570 s per bracket. It cannot fire before the driver's 540 s cap.
- PREREG integrity: at the start and end of every phase, the driver recomputes the SHA-256 of this file and compares it with `PREREG.sha256.txt`. A mismatch aborts the phase (start) or is recorded (end) and makes the governing verdict NOT-DETERMINED (integrity).
- Recorded in `data/lab/b4k/reexec_step3c-t1221-0eef92/`: `runs.json` (per phase: command, overrides, UTC start and end, wall seconds, exit code, timed_out flag, PREREG hash checks at start and end), `stdout_<phase>.txt` (runner stdout and stderr), `toolchain.txt`. After `finish`: copies of the regenerated `bracket.csv`, `checks.csv`, `summary.txt` and the regenerated `SHA256SUMS.txt` (as `scratch_hashes.txt`). Exports and JSON stay in scratch. Only their hashes are committed.
- Integrity of the committed archive: before the first phase and after `finish`, `shasum -a 256 -c` is run in `data/lab/b4k/step3c/` against the first three lines of its `SHA256SUMS.txt`. Both outputs are committed (`archive_check_before.txt`, `archive_check_after.txt`).

## R2. Timing exclusion list (sealed, from code inspection)

From `certify_step3c.py` (`prep`, `bracket`, `finish`), `certify_step2.py` (`peval`, `pencil_selftest`, `bracket_jobs`, `bracket_summary`), `certify_step3.py` (`tag3`, `sha256`), `export_k0.cpp` and `run_step3c.sh`, the only wall-clock-dependent fields that reach any compared file are:

| # | File | Field | Origin |
|---|---|---|---|
| T1 | `bracket.csv` | columns `seconds_lo`, `seconds_hi` (columns 20 and 21) | `'%.1f' % ev[n]['seconds']` |
| T2 | `summary.txt` | in each `BRACKET #` line, the single token `<a>/<b>` that follows the literal `seconds ` | `seconds %.1f/%.1f` |
| T3 | `gate.json` | `export.<A|B>.seconds` | `time.time() - t` in `prep` |
| T4 | `peval_*.json`, `eval_*.json` | key `seconds` | `time.time() - t_start` in `peval`, or the wall value of an operational NOT RUN |
| T5 | runner stdout | `RUNTIME` lines, `(export rc …, … s)` in `MATRIX GATE` lines, `seconds=` in `PEVAL`/`done peval` lines | stdout only, not a compared artifact |
| T6 | `SHA256SUMS.txt` | the hash lines of `bracket.csv`, `summary.txt`, `gate.json`, `peval_*.json`, `eval_*.json` | hashes of files that contain T1–T4 |

Consequences fixed here: the hashes of `gate.json`, `peval_*.json` and `eval_*.json`, and of the regenerated `bracket.csv` and `summary.txt`, are timing-dependent. Differences in them are reported beside the verdict as timing diagnostics and are not binding. `checks.csv` contains no timing field (its self-test text is seeded and deterministic and its gate cells are hashes and fixed hex strings), so it is compared byte-for-byte. `k0_export_*.txt` contains no time and no path (header values, `%a` matrix entries and LAPACK `dsyev` minima printed to `%.9e`), so its hash is binding. No other file or field is excluded. The `note` and `statement` columns of `bracket.csv` are **not** excluded.

## R3. Binding items and comparison rules

References: the committed `data/lab/b4k/step3c/{bracket,checks,summary}.csv|txt` and the recorded hashes in `data/lab/b4k/step3c/SHA256SUMS.txt`.

| Item | Rule (all comparisons are exact string or byte identity) |
|---|---|
| I1 `selftest` | regenerated `checks.csv` pencil self-test row result `OK`, and `summary.txt` line `PENCIL SELF-TEST: PASS` present |
| I2 `endpoints_A`, `endpoints_B` | `checks.csv` end-point row value equals the committed value and result `OK`; `bracket.csv` `lam_lo_hex`, `lam_hi_hex`, `lam_lo`, `lam_hi` identical |
| I3 `gate_A`, `gate_B` | `checks.csv` matrix-gate row `MATCH` and value identical to the committed value |
| I4 `export_hash_A`, `export_hash_B` | SHA-256 of regenerated `k0_export_w900_r60_h01.txt` = `1b14b1d4…181c` and of `k0_export_w300_r60_h01.txt` = `cf2ca27f…db01` (full recorded hashes) |
| I5 `nneg_sign_A`, `nneg_sign_B` | `bracket.csv` `n_neg_lo`, `n_neg_hi`, `signdetQ_lo`, `signdetQ_hi` identical to the committed values (600, 599, −1, 1) |
| I6 `outcome_A`, `outcome_B` | `bracket.csv` `outcome` identical (`CERTIFIED`) |
| I7 `location_A`, `location_B` | `bracket.csv` `statement` identical (holds the certified interval of the unique positive real eigenvalue) |
| I8 `dgeev_A`, `dgeev_B` | `bracket.csv` `dgeev_vs_location` identical (`OUTSIDE`), with `dgeev_mag`, `dgeev_type` identical |
| C1 `checks.csv` | byte-identical to the committed file |
| C2 `bracket.csv` | same header, same row count and order, every cell except T1 string-identical (Python `csv` parsing) |
| C3 `summary.txt` | same line count; every line identical after replacing the T2 token by `<T>` |

Per-item result: `IDENTICAL`, `DIFFERS` or `NOT-DETERMINED`. An item is `NOT-DETERMINED` (operational) if the phase that produces it timed out, was killed, exited non-zero, or left the needed output missing, or if a needed evaluation carries a `NOT RUN (operational)` note (certifier hard kill or worker exit failure), or if an export failed with no file written. Otherwise the comparison is made and the item is `IDENTICAL` or `DIFFERS`. A `NOT RUN:` note caused by a self-test FAIL, an end-point mismatch or a gate MISMATCH is not operational: the upstream item is `DIFFERS` and so are the dependent items.

## R4. Not binding (information only)

Hashes of `gate.json`, `peval_*.json`, `eval_*.json` (T3, T4, T6); the T1 and T2 values; runner stdout; phase wall times. These are reported beside the verdict, never folded into it.

## R5. Governing verdict (ordered rule; the first rule that applies decides)

1. If a PREREG integrity check failed, or the archive check (R1) fails before or after: **NOT-DETERMINED** (integrity). An archive check failure after the run is also reported as a task failure.
2. If any binding item (I1–I8) or comparison (C1–C3) is `DIFFERS`: **NOT-REPRODUCED**, whatever the state of the other items.
3. If any item is `NOT-DETERMINED`: **NOT-DETERMINED** (operational). A timeout or kill is never evidence about a bracket.
4. If all items are `IDENTICAL` and the regenerated `bracket.csv`, `checks.csv` and `summary.txt` are byte-identical to the committed files: **REPRODUCED-BYTE-IDENTICAL**.
5. Otherwise, with all items `IDENTICAL` and all differences confined to the sealed list T1–T6: **REPRODUCED-WITHIN-TOLERANCE**. The only "tolerance" is the exclusion of T1–T6. There is no numerical tolerance.

## R6. What the record will not claim

- Nothing about the continuum, other $(\omega,h,r_{\max})$, other $N$, nonlinear or dynamical stability, other model classes or the foundational hypothesis.
- The frozen step-3b `dgeev` magnitudes and types are inputs hard-coded in `certify_step3c.py`, not re-run. So B4K-31 (or any entry resting on the OUTSIDE classification) is reproduced only as a comparison of the new exact bracket against frozen numbers.
- The cluster-correspondence premise used by B4K-32 and B4K-33 is not addressed.
- The independent cross-provider re-implementation of step 3c is not re-adjudicated.
- No edit of the technical report, claims register, article or any publication file. A proposed §10.4 row G3 wording is given in `REPORT.md` for a later report task.
