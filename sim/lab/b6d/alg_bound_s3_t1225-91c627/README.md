# B6d algebraic-error certificate, stage 3 (task t1225-91c627)

- Preregistration: `research/track-b/B6d-two-body-solver-control/alg-bound-s3-t1225-91c627/PREREG.md` (hash and seal time in `PREREG.sha256.txt`). Report: `REPORT.md` in the same directory.
- No tool source is copied or changed. The tools are used **in place, unmodified**:
  - S3: `sim/lab/b6d/alg_bound_s2_t1225-03ddfb/algb2.cpp` and `qdiag.cpp` against `sim/lab/b6d/e7_two_body_b6d.cpp`;
  - S1: `sim/lab/b6d/alg_bound_t1224-4a0c60/algb.cpp` against `sim/lab/b6d/stage2b/e7_two_body_b6d_bc2.cpp`.
- `run.sh` (revision 1, review F2) is the foreground runner. It starts every process of one cell under its preregistered alarm (540 s for S3, 1200 s for S1), collects each process's own exit status with `wait PID`, and writes one line per process, `<name> exit=<status> start=<UTC> end=<UTC>`, to `stamps_<cell>.txt`. The `end` field is the time at which the runner collected the status, so it is an upper bound on the process end. For S1 it first evaluates the PREREG §6 gate from `T_END_UTC`, writes a `GATE` line, and starts nothing if fewer than 35 minutes remain (exit 3). The runner exits 0 only if every process exited 0.
- `combine.py` is the combiner.
  - S3: imports the unmodified stage-2 combiner `run_algb2.py`, drops `Q_tot` from its tool-REPRO field list and adds the comparison of the solver's own `Q_tot` (qdiag `CK` field 17), following PREREG §3.
  - S1: implements the stage-1 bound with the PREREG §4 gates, in exact rational arithmetic with outward rounding.
  - Revision 1 (review F1–F3), applied in the wrapper before the unchanged earlier logic sees a file:
    - Strict raw-record validation (`validate_cert`, `validate_qdiag`). It rejects duplicate keys, non-finite or non-numeric values, negative radii and counts, flags other than 0/1, CR bytes, σ ranges with min>max or a contradicting `in_0_1` flag, `normA_inv_LB>normA_inv_UB`, `v_min>v_max`, a printed DWR `rho` below `e_eta+rem_s+qbar` (the tool computes `rho=(e_eta+rem_s+qbar)(1+8u)`, `algb2.cpp:394`), and EVAL/REPRO/PREMISE/ASSEMBLY cross-record inconsistencies. A failure makes the cell NOT-CERTIFIED.
    - Exit-status enforcement (`stamps`). A non-zero exit, an alarm or a failed runtime gate gives NOT-RUN (operational), as PREREG §6 requires. Missing, duplicated, malformed, pre-seal or contradictory status records give NOT-CERTIFIED. A contradictory record is, for example, `exit=0` while the output is empty or lacks `WALL`.
    - `repro.csv` uses one 8-column schema: `cell, rule, committed_source, solve, field, committed, compared, match`. Every flag is re-checked against literal string equality. The margin row shows the `%.8g` string that `run_algb2.py:374` actually compares, not its `%.10g` display.
  - Revision 2 (second review, r2-F1 to r2-F3), applied in the same wrapper:
    - `abs_sum_checks`: `E_abs` must satisfy `E_abs >= |E_tot|`, and `F_abs >= |F_raw|`. This is the triangle inequality over the tool's own summands (`algb2.cpp:142-197`), with a 1e-6 relative allowance plus both half-units.
    - `control_consistency`: every MMS, MMS_DWR and GRADCHECK pass or negative-control flag of both tool formats is re-derived from its printed operands, in exact interval arithmetic over the serialization intervals, each side widened by 1e-9 relative at the comparison. A flag that the printed operands decide the other way makes the cell NOT-CERTIFIED.
    - `stamps`: invalid calendar values become evidence errors. The S1 gate is recomputed from the parsed `t_now` and `T_end`, with an allowance of 0.005 min plus 2 s for the two separate `date` calls in `run.sh:27-28`. `required` must be 35, and the gate must follow the seal and `S3 end`.
    - `main`: an exception in either cell gives NOT-CERTIFIED instead of a crash.
    - No certificate formula, threshold or verdict rule changed.
  - Revision 3 (third review, F1 and F2), applied in `validate_cert`:
    - Key schema (`SCHEMA`): every record's ordered key list must equal the list in the tool's printf, per format: `algb2` for S3 and `algb` for S1. Unknown record tags fail too. A missing operand (for example MMS `dE`), an extra key or a renamed key gives NOT-CERTIFIED.
    - Node counts (`_dims_checks`): REPRO `(Nr,Nz)` must equal the preregistered grid, 200×501 for S3 (G_h32) and 400×1001 for S1 (G_h16). EVAL `Nr` must equal REPRO `Nr`, and EVAL `N` and PREMISE `n` must both equal `Nr*Nz`. The tool defines `N=Nr*Nz` (`algb2.cpp:29,281-282`), and `run_algb2.py:280-286` uses it in the rounding allowance.
    - Barrier negative controls (`_neg_checks`): the predicates at `algb2.cpp:371-374` and `algb.cpp:339-342` are recomputed from the printed operands. NEG_a is `rejected=(min_slack<=0 || v_min<=0)` and NEG_c is `rejected=(min_slack<=0)`. Both are exact, because `%e` keeps the sign of a double. For NEG_b, `K` must equal `0.5*lower_bound` up to serialization; the flag must agree with `K<lower_bound` where the printed values decide it; and `lower_bound` must be the same string as BARRIER_NORM `normA_inv_LB`.
    - All 20 genuine stage-1, stage-2 and stage-3 tool files are accepted: those validated before, plus the four G_h16 S1 files under the S1 format and grid. Of those four, the three alarmed `S1_R2?.txt` files are empty.
- `regress.py` is the fail-closed regression control (PREREG §7). It has 80 mutations: 17 original, 26 from revision 1, 23 from revision 2 (m00–m65, numbering unchanged) and 14 from revision 3 (m66–m79, list `MUT3R3`). Some mutations require a named diagnostic in the reason column. It also tests the repro schema and the literal-equality flags, and it runs a validator smoke on the committed stage-1 raw files: 18 corruptions of the stage-1 formats, plus one genuine G_h16 file that must pass and one wrong-grid file that must fail.

## Exact commands (repository root; bash; build products only in scratch)

```bash
export LAB_SCRATCH=${LAB_SCRATCH:-$PWD/data/lab/scratch}; S=$LAB_SCRATCH/s3; mkdir -p $S/bin
g++ -O3 -std=c++17 -Wall -DSOLVER_SRC="\"$PWD/sim/lab/b6d/e7_two_body_b6d.cpp\"" sim/lab/b6d/alg_bound_s2_t1225-03ddfb/algb2.cpp -o $S/bin/algb2
g++ -O3 -std=c++17 -Wall -DSOLVER_SRC="\"$PWD/sim/lab/b6d/e7_two_body_b6d.cpp\"" sim/lab/b6d/alg_bound_s2_t1225-03ddfb/qdiag.cpp -o $S/bin/qdiag
g++ -O3 -std=c++17 -Wall -DSOLVER_SRC="\"$PWD/sim/lab/b6d/stage2b/e7_two_body_b6d_bc2.cpp\"" sim/lab/b6d/alg_bound_t1224-4a0c60/algb.cpp -o $S/bin/algb
# S3 (~1.6 min, foreground)
bash sim/lab/b6d/alg_bound_s3_t1225-91c627/run.sh s3 $S/bin $S/raw
# S1 (gate per PREREG s6; >20 min per certificate observed, needs a foreground window above 1200 s)
T_END_UTC=<invocation end, e.g. 2026-12-25T10:29:30Z> bash sim/lab/b6d/alg_bound_s3_t1225-91c627/run.sh s1 $S/bin $S/raw
python3 -I sim/lab/b6d/alg_bound_s3_t1225-91c627/combine.py $S/raw $S/out
```

**What a fresh run can be compared with (revision 3, review F3).** A fresh `run.sh s3` directory contains no S1 evidence. The combiner then reports S1 = NOT-CERTIFIED (`status file stamps_s1.txt missing`). Compare a fresh run with the committed files on the **S3 rows only**: the S3 row of `bounds.csv`, the S3 rows of `repro.csv` and `premise_checks.csv`, and the S3 rows of `controls.csv` apart from the WALL rows.

Do **not** copy the committed S1 status evidence (`stamps_s1.txt`, `S1_R2?.txt`, `GC_S1_R24.txt`) next to a fresh S3 run. The committed S1 gate line (`t_now=2026-12-25T09:37:40Z`) records a gate evaluated right after the committed S3 run ended. A genuinely later S3 run has a later `S3 end`, so the mixed directory fails the chronology check `combine.py` applies to the gate: the gate must follow `S3 end`. S1's reason then gains the diagnostic `gate evaluated before S3 ended`. That diagnostic is correct: the two sets of stamps come from different invocations. The check is kept on purpose.

**Full-file reproduction** of all four committed CSVs uses the complete original evidence set, `data/lab/b6d/alg_bound_s3-t1225-91c627/raw/`, unchanged and with its own timestamps (command below). Copying that whole directory to scratch and running the combiner on the copy gives the same result.

The committed `raw/stamps_s3.txt` and `raw/stamps_s1.txt` come from the sealed run, before `run.sh` existed. The command that wrote them is not recorded in the repository: the earlier README's commands did not produce them (review F2; REPORT §6, D5). `run.sh` writes the same line format. It was validated on a fresh S3 run in scratch (REPORT §6, D6).

Regenerate the committed CSVs from the committed raw outputs (no solver run):

```bash
D=data/lab/b6d/alg_bound_s3-t1225-91c627
python3 -I sim/lab/b6d/alg_bound_s3_t1225-91c627/combine.py $D/raw $D
python3 -I sim/lab/b6d/alg_bound_s3_t1225-91c627/regress.py $D/raw $D/bounds.csv $LAB_SCRATCH/regress > $D/combiner_regression.txt  # exit 0
shasum -a 256 -c $D/SHA256SUMS.txt
```

Toolchain: Apple clang 21.0.0 (arm64-apple-darwin25.6.0), default `-ffp-contract` (stage-1 deviation D4); Python 3.14.8 (`/opt/homebrew/bin/python3`, standard library).
