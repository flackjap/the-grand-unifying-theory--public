# B4s spectra — pre-registered re-execution (task t1220-b1229c): PREREGISTRATION

Written and SHA-256-sealed (`PREREG.sha256.txt`) **before** any spectrum of this re-execution is computed.
Nothing in this file is changed after the first spectrum call. Anything learned later goes in `REPORT.md`, marked as post hoc.

## 0. Question

Re-execute the unmodified `sim/lab/b4s/b4s_spectral.cpp` (built with the `run_all.sh` compile line) and the unmodified
analyzer `sim/lab/b4s/b4s_analyze.py`, with the pre-registered B4s settings, on this host. Do the following reproduce?
(a) the 12 binding verdicts `verdict_preregistered` (B4S-01); (b) the 12 `verdict_tolerance_reading_only` readings
(B4S-02); (c) the threshold-level conclusion (B4S-03: every finest-setting `max_re` < 1e-3, `growing_test` = 0)?
Is the B4S-14 statement that binding verdicts "may move between INCONCLUSIVE and NO RESOLVED GROWING MODE" on a rerun
**observed** or **not observed** in these re-executions?

Contexts:
* **A (archived context, approximated):** LAPACK threads unpinned (no `VECLIB_MAXIMUM_THREADS`, `OMP_NUM_THREADS`,
  `OPENBLAS_NUM_THREADS` set), the four omega jobs running concurrently inside each chunk, as `run_all.sh` does.
  Machine load can't be reproduced. This is a stated limitation, not a finding.
* **B (pinned context):** identical, with `VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1`. The four
  omega jobs still run concurrently.

Reference (archive, read-only): `data/lab/b4s/{verdicts.csv, spectrum_summary.csv, spectrum_supplementary_h005.csv,
top_eigenvalues.csv}`. In the archive, all 12 cells are INCONCLUSIVE (strict reading), all 12 tolerance-only readings
are NO RESOLVED GROWING MODE, and `increase_strict` = 1 and `increase_tol1e6` = 0 in every cell.

## 1. Analyzer dependence (read before the first run)

Reading `b4s_analyze.py` (function `assemble`) shows that every column of `verdicts.csv` is computed only from
`spectrum_summary.csv`. The columns used are `max_re`, `loc_frac_rlt_half`, `spurious_floor`, `eps_normA`,
`n_neg_K_below_m1e-8` and `minK`. The raw C3/C4 control file is only **validated** (every pre-registered C3/C4 line must be
present with its full setting and finite numbers) and copied verbatim into `controls.txt`. `background.csv`,
`top_eigenvalues.csv` and the supplementary file are validated and enter `controls.txt` only. The task assumption therefore
holds: the verdict columns do not depend on control output.

Consequence (fixed now): the slow C3/C4 controls are **not** re-run in either context. The full analyzer run still needs
a raw controls file. It is built from the archived C3/C4 raw lines, copied verbatim from the section
`== C3 / C4 raw output ==` of `data/lab/b4s/controls.txt`, and preceded by a `###` line stating that they are **archived r0
lines, not recomputed**. The analyzer copies that line into each run's `controls.txt`. Each run's `controls.txt` is
therefore not evidence about C3/C4. One C4 call is timed in the pilot for the record only.

## 2. Execution protocol

1. Build: `g++ -O2 -std=c++17 sim/lab/b4s/b4s_spectral.cpp -o $LAB_SCRATCH/b4s_build/b4s_spectral -framework Accelerate`
   (the `run_all.sh` line). The output goes to the scratch area. Toolchain → `toolchain.txt`.
2. Pilot: time one `spec 0.30 0 0.1 60 0` call and one `c4 mfls 0.474 0 0.2 40 2000 0.01 1` call. Project the total.
3. Wrapper `sim/lab/b4s/reexec_t1220-b1229c/run_chunk.sh <ctx> <chunk>`. Chunks: `bg` (five background jobs concurrent:
   the four omegas plus 0.47403, exactly as in `run_all.sh`), `l0`, `l1`, `l2` (four omega jobs concurrent, each looping over
   the four settings in `run_all.sh` order), then `s0`, `s1`, `s2` (supplementary h = 0.05, r_max = 40, four omegas
   concurrent). Each chunk is one foreground command of at most about 8 minutes. Every binary call's exit status is checked.
4. Assembly `assemble.sh <ctx>` concatenates the per-omega files in the `run_all.sh` order. The header comes from
   `bg 0.474 0.2 40` and `spec 0.474 2 0.2 40 1`. It then runs `python3 -I sim/lab/b4s/b4s_analyze.py --validate` and the
   full analyzer, with the raw controls file of §1. Both must exit 0, and `verdicts.csv` is written into
   `data/lab/b4s/reexec-t1220-b1229c/run_<ctx>/`.
5. Order: pilot → run A → (run B if the time rule allows) → comparison → negative controls → manifest after → report.
   **Time rule / fallback:** run B starts only if, when run A ends, (elapsed invocation time) + 1.2 × (run A wall time) is
   at most 40 min. Otherwise B is recorded as NOT RUN (an operational decision, not a finding).
6. A failed, timed-out or unfinished chunk makes that run **INCOMPLETE**. An INCOMPLETE run gets no reproduction category
   and is no evidence for or against B4S-01…03 or B4S-14.

## 3. Comparison rules (implemented in `compare.py`, frozen here)

All comparisons are made against the archived files. Labels:

**R1 — binding verdict reproduction (per (omega, l) cell, 12 cells).** IDENTICAL if all six fields
`verdict_preregistered`, `verdict_tolerance_reading_only`, `finest_below_thr`, `increase_tol1e6`, `increase_strict` and
`growing_test` of the run's `verdicts.csv` are string-equal to the archive. Otherwise MOVED, and the moved fields and the four
strict-reading `max_re_*` values of that cell (run and archive) are recorded. Run category: **BINDING-VERDICTS-REPRODUCED**
(12/12 IDENTICAL) or **BINDING-VERDICTS-MOVED (k/12: cells)**. B4S-14 movement is **OBSERVED** in a run iff some cell's
`verdict_preregistered` or `verdict_tolerance_reading_only` differs from the archive, and **NOT OBSERVED** otherwise.

**R2 — physics-level reproduction.** PHYSICS-REPRODUCED iff all of the following hold. Otherwise PHYSICS-MISMATCH, with every
failing field listed.
* R2a: `n_neg_K_below_m1e-8` is string-identical in all 48 rows of `spectrum_summary.csv` and all 12 rows of
  `spectrum_supplementary_h005.csv`, and `n_neg_K_sig_all_settings` is identical in all 12 rows of `verdicts.csv`.
* R2b: `minK_finest` (verdicts.csv) and the `minK` column (all 60 rows) satisfy
  |new − arch| ≤ ½·u + 1e-8·|arch|, where u is one unit in the last printed digit of the **archived** string. For
  `minK_finest`, u is taken from the archived `spectrum_summary.csv` string of the finest row, because verdicts.csv reprints
  the same value.
* R2c: the non-cluster |λ| columns agree under the same tolerance in all 60 rows: `third_abs` (all l), and `zero1_abs` and
  `zero2_abs` for l = 1 and l = 2. For l = 0, `zero1_abs` and `zero2_abs` are the rounding-split zero cluster. They are
  descriptive only.
* R2d (threshold): no `max_re` in the 60 rows, no `max_re_*` column of `verdicts.csv` and no `re` value of
  `top_eigenvalues.csv` reaches 1e-3 (the GROWING threshold). A value ≥ 1e-3 is reported as **GROWING-THRESHOLD CROSSED**,
  and the run is PHYSICS-MISMATCH.

**R3 — descriptive only (no pass/fail).** String-identity counts of `max_re` (48 + 12 rows), `spurious_floor`, the l = 0
`zero1_abs`, `top_eigenvalues.csv` rows, `background.csv` rows, and the byte identity of each file.

The negative controls are run on scratch copies of the archive and must be caught by `compare.py`: (i) one binding verdict
flipped → MOVED; (ii) `n_neg_K_below_m1e-8` altered in one row → PHYSICS-MISMATCH; (iii) one `max_re` value set to 2e-3 →
GROWING-THRESHOLD CROSSED; (iv) an unmodified copy → 12/12 IDENTICAL and PHYSICS-REPRODUCED.

## 4. Structural prediction (DERIVATION, then per-cell HYPOTHESES to be scored)

**Premises.**
* P1 (task-given, consistent with the archive's `eps_normA` column: 2.97e-14 at h = 0.2 and 1.19e-13 at h = 0.1 for
  l = 0): in a cell whose max Re λ sits at the spurious floor, of order ε_mach‖A‖, the floor grows by a factor of about 4 from
  h = 0.2 to h = 0.1, because ‖A‖ is dominated by the h⁻² finite-difference Laplacian.
* P2 (task-given): in l = 0 cells, max Re λ is set by the split of the zero cluster. The phase mode and its generalized
  partner form a 2×2 Jordan block at λ = 0. A rounding perturbation of size δ splits it into ±√(cδ). Whether the pair lies
  on the real or the imaginary axis depends on the sign of the rounding-determined product cδ. If the split is real, max Re λ
  is about |zero1_abs| (1e-8…1e-6 in the archive). If it is imaginary, max Re λ is at the floor (< 1e-12).
* P3 (archive observation): in l = 1 and l = 2 cells, `zero1_abs` is 1e-3…1e-1. No rounding-split cluster is present, and
  every archived `max_re` is below 1e-12.

**Derivation.** With P1 and P3, in l ∈ {1, 2} cells max_re(h = 0.1, R) is about 4 times max_re(h = 0.2, R) (up to O(1)
prefactor scatter) at both R. So `increase_strict` = 1 is structurally forced, and `increase_tol1e6` = 0 is forced too,
because every value is far below 1e-6. Then INCONCLUSIVE is forced, and NO RESOLVED GROWING MODE under the tolerance-only
reading. With P2, in l = 0 cells the floor-or-split class of each of the four settings is rounding-determined. A
strict-reading increase at a given R fails if the h = 0.2 split is real and the h = 0.1 value is at the floor, or if
both are real and the split shrinks. `increase_strict` = 0 needs this at both R. It is possible, so the l = 0 strict flags
are **rounding-fragile** rather than forced. Under an *additional, untested* MODEL_ASSUMPTION of independent fair-coin split
directions, P(`increase_strict` = 0) per l = 0 cell lies between 1/16 and 1/4, depending on how often the split shrinks.
`increase_tol1e6` = 0 still holds, because splits are ≪ 1e-6 (premise: archived splits ≤ 3.3e-7).

**Per-cell HYPOTHESES (scored against every completed run, never reworded):**
* **H12 (cells (ω, l) with l ∈ {1, 2}, ω ∈ {0.30, 0.474, 0.70, 0.90}; 8 cells):** in every completed run, all four
  `max_re` < 1e-12, `increase_strict` = 1, and both R comparisons are strict increases. Per cell: CONFIRMED or
  CONTRADICTED. The verdict stays INCONCLUSIVE, with tolerance-only NO RESOLVED GROWING MODE.
* **H0a (l = 0 cells; 4 cells):** at each of the four settings, `max_re` < 1e-12 (floor class) or
  |max_re / zero1_abs − 1| < 1e-3 (split class). Per cell: CONFIRMED or CONTRADICTED.
* **H0b (l = 0 cells):** the class pattern and `increase_strict` are rounding-fragile. Scored descriptively per cell: "class
  pattern differs from the archive" (fragility observed) or "identical" (fragility not observed in this rerun). Not observing
  it does not contradict H0b, and observing it does not by itself imply a verdict move.
* Corollary prediction: any B4S-14 movement in these reruns can only occur in an l = 0 cell, through `increase_strict`
  going to 0. A movement in an l ∈ {1, 2} cell contradicts H12.

## 5. Scope fixed in advance (N3)

The conclusions are limited to this host, this toolchain, contexts A and B as executed, and one rerun per context. Nothing
is said about nonlinear stability, the continuum limit, other models or the foundational hypothesis.
