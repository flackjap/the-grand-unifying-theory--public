# PREREG — B6d algebraic-error closure, stage 3 (task t1225-91c627)

Written and sealed **before** any S3 or S1 certificate (bound) evaluation in this task. The seal (SHA-256 and UTC time) is in `PREREG.sha256.txt`. Nothing below may be edited after sealing. Any departure is reported as a numbered deviation in `REPORT.md`.

## 0. Disclosure of non-blindness (required by the task)

Stage 2 (`data/lab/b6d/alg_bound_s2-t1225-03ddfb/bounds.csv`, row `S3-sens`) already computed, post hoc, a bound $B_{tot}=3.203089\times10^{-4}$ pp for S3 against a margin $8.169\times10^{-3}$ pp, using regenerated $Q_{tot}$ strings. Stage 2 also showed (`raw/qdiag.txt`) that the unmodified solver's own observable block prints the committed $Q_{tot}$ string for R=35, 36, 37. **The S3 rule below is therefore not blind to the likely outcome.** The value of this stage is a verdict under a rule fixed before this evaluation, not a blind discovery. S1 (G_h16) has never been evaluated by any certificate; its outcome is unknown to the author.

## 1. Question

For S3 and S1, is the certified algebraic-plus-evaluation error bound $B$ of the committed discrete σ systems below the cell's committed margin?

| Cell | Quantity | Grid / rows | Committed value | Threshold | Margin (committed) | Source |
|---|---|---|---|---|---|---|
| S3 | $100\lvert X_3-1\rvert$ | G_h32, R0=36, origin-centred rows | 1.8918307 % | 1.9 % | 0.0081693319 pp | `data/lab/b6d/stage2/verdict.csv:123` (signed row `:29`) |
| S1 | $100\lvert X_3-1\rvert$ | G_h16, R0=24, two-centre Robin rows | 1.9263 % (EXCEEDED) | 1.9 % | 0.0263 pp | `data/lab/b6d/stage2b/verdict.csv:34`; `data/lab/b6d/stage2c/tolerance.csv:4` (`X3_1e-11=1.0192630142`) |

## 2. Success / failure conditions (fixed now)

- Success: each of S3 and S1 receives exactly one verdict from §5, produced by committed scripts from committed raw outputs; the regression control (§7) rejects every corruption and reproduces the baseline verdicts; the PREREG hash is unchanged at the end.
- Failure: evaluation before the seal; any edit of this file after sealing; any loosening of §3/§4 after data are seen; any modification of the solvers, the stage-1/stage-2 tools or the committed data.

## 3. S3 — configuration and reproduction rule (route (a) of the stage-2 report §12)

**Tools, unmodified, referenced in place (not copied):**
- `sim/lab/b6d/alg_bound_s2_t1225-03ddfb/algb2.cpp` (SHA-256 `de89d8f0…2924`), built exactly as in its README against the unmodified solver `sim/lab/b6d/e7_two_body_b6d.cpp` (SHA-256 `2f876b86…b4a4`), `g++ -O3 -std=c++17 -Wall`, default `-ffp-contract`, binary in scratch.
- `sim/lab/b6d/alg_bound_s2_t1225-03ddfb/qdiag.cpp` (SHA-256 `ad84d2f7…0cfb`), same build.
- Runs: `algb2 64 80 0.32 two R` for R=35, 36, 37 (three-way parallel, foreground, `perl alarm 540` each); `ALGB_GRADCHECK=1 algb2 64 80 0.32 two 36`; `qdiag G_h32 64 80 0.32 R` for R=35, 36, 37.

**Combiner:** the stage-2 combiner `sim/lab/b6d/alg_bound_s2_t1225-03ddfb/run_algb2.py` (SHA-256 `41872d25…12f0`) is imported **unmodified** as a module by the new combiner. Its certificate, rational arithmetic, completeness, premise, control, GRADCHECK, committed-string and corner logic are used without change. The only change is the source of one compared string, implemented by overriding the module constant `FIELDS` (removing `Q_tot` from the tool-REPRO comparison) and adding the qdiag comparison below. The S4 and S2 cells, which the module also evaluates, are not part of this task and their rows are discarded.

**Reproduction rule for S3 (binding).** Committed strings are those of `data/lab/b6d/stage2/ladder.csv` lines 37, 39, 41 (cap 1000000, G_h32, two, R=35, 36, 37).
1. $Q_{tot}$ (σ-independent, ψ-only): compared string = field 17 (1-based, comma-separated; position of `m.Q_tot` in the printf at `sim/lab/b6d/e7_two_body_b6d.cpp:1133`) of the **single** line beginning `CK,` in the qdiag output for that R, i.e. the unmodified solver's own `run_one` observable block at cap 1. That line must also have field 2 = `1`, field 3 = `two`, and field 13 equal to `%.4f` of R. Byte-for-byte equality with the committed `Q_tot` string is required. Missing qdiag file → S3 NOT-RUN (operational). Zero or more than one `CK,` line, a field-2/3/13 mismatch, or any byte mismatch → S3 NOT-CERTIFIED.
2. Every other string of the stage-2 rule — `E_tot, F_ext, F_raw, n, max_update, res_max, Lr, S1_omega, S1_C_1d` from the tool's `REPRO` line, and the cell-level signed estimator, |·| estimator and committed margin strings — keeps the stage-2 byte-match requirement, exactly as implemented in `run_algb2.py`.
3. The tool's own `Q_tot` string is recorded as an INFO row only (not gating). No tolerance matching is allowed anywhere. Any mismatch under rules 1–2 gives NOT-CERTIFIED.

**S3 bound:** exactly the stage-2 S3 computation (`cell_x("S3")` with committed $Q_{tot}$ strings, exact-rational boxes with half-unit widening, π enclosure, evaluation-rounding allowance from `EVAL`, Python term $64u\lvert\hat X\rvert$, corners, outward rounding). Gating GRADCHECK for S3: `GC_h32_two36` E and F, as in stage 2.

## 4. S1 — configuration and reproduction rule

**Tool, unmodified, referenced in place:** `sim/lab/b6d/alg_bound_t1224-4a0c60/algb.cpp` (SHA-256 `74c4f5d1…f04d`), built as in its README against the unmodified solver `sim/lab/b6d/stage2b/e7_two_body_b6d_bc2.cpp` (SHA-256 `6e55f910…72f5`), default `-ffp-contract`, binary in scratch.
Runs (one foreground command, four processes in parallel, `wait`): `algb 64 80 0.16 two R two` for R=23, 24, 25 and `ALGB_GRADCHECK=1 algb 64 80 0.16 two 24 two`, each under `perl -e "alarm 1200; exec @ARGV"`.

**Reproduction rule for S1 (stage-1 rule).** For R=23, 24, 25 the tool `REPRO` strings `E_tot, F_ext, F_raw, n, max_update, res_max` must equal byte-for-byte the committed strings of `data/lab/b6d/stage2b/ladder.csv` lines 45, 47, 49 (bc=two, G_h16, cap 1000000, kind two). The committed $Q_{tot}$, single-soliton $E_1,Q_1$ (line 43) and $S1\_omega$, $S1\_C\_1d$ strings are inputs (as in stage 1). Derived strings: `"%.10f" % X3(regenerated E,F; committed Q)` must equal `1.0192630142` (`stage2c/tolerance.csv:4`), `"%.4f" % (100|X̂-1|)` from committed strings must equal `1.9263` (`stage2b/verdict.csv:34`). The GRADCHECK file's `REPRO` line must equal the R=24 main-run `REPRO` line. Any mismatch → NOT-CERTIFIED.

**Completeness (gating, fail closed; stage-2 style applied to the stage-1 output format).** Each main file must contain exactly once: `REPRO, SIGMA_RANGE, PREMISE, ASSEMBLY, BARRIER_E, BARRIER_NORM, NEG_a_shifted_barrier, NEG_b_understated_norm, NEG_c_half_barrier, ADJOINT:E_tot, ADJOINT:F_ext, DWR:E_tot, DWR:F_ext, WALL`, `MMS` cases 0–2 and `MMS_DWR` cases 0–2 × {E_tot, F_ext}, and no other record. The GRADCHECK file: exactly one `REPRO` and one `GRADCHECK` record for each of amp=1e-04 and 1e-06, nothing else. A main file or the GRADCHECK file that is absent or lacks `WALL`/its records because the process did not finish (non-zero exit or alarm) → S1 NOT-RUN (operational). Any other incompleteness → NOT-CERTIFIED.

**Premises (gating; stage 1):** `unset_rows==0`, `offdiag_positive==0` (Z-matrix), `diag_nonpositive==0`, barrier `ok=1`, `slack_min>0`, `v_min>0`, norm barrier `ok=1` and `min_Aw>0`, `SIGMA_RANGE in_0_1=1`.

**Controls (gating):** (i) assembly `absdiff<=allow`; (ii) `MMS pass=1` for cases 0–2; (ii-DWR) `MMS_DWR pass=1`; (iii-DWR) where `NEG_sign_flip_discriminating=1`, `NEG_sign_flip_rejected=1` (otherwise recorded as LIMITATION, not a pass); (iii) NEG a/b/c `rejected=1`; (iv) proxy falsification test $B_{tot}\ge\lvert dX_3\rvert$ with $dX_3=$ `dX3_pp` of `stage2c/tolerance.csv:4` (the 1e-11→1e-13 change; a bound below it would be falsified).

**GRADCHECK gate for S1 (preregistered tolerances; the stage-1 tool prints no derived allowance, so these are acceptance tolerances, not derived bounds).** For both amps: (E) $\lvert dE-gEd\rvert\le4\gamma_{N+24}\lvert E_{tot}\rvert+10^{-6}\lvert gEd\rvert$ with $N$ = `PREMISE n` and $E_{tot}$ the R=24 REPRO value; (F) `relF<=1e-6` and `q_le_qbar=1`; negative control (linear-only rejected): $\lvert q\rvert/\lvert dF\rvert>10^{-6}$. Any failure → NOT-CERTIFIED.

**S1 bound (stage-1 mathematics; exact rational evaluation with outward rounding).** Boxes: $E_R(\sigma^*)\in[c\pm r]$ with $c$ = committed $E_R$ string − `eta`, $r$ = `rho` widened by half a unit in its last digit + half units of the $E$ and `eta` strings + $\gamma_{N+24}\,\mathrm{up}(E_R)/(1-\gamma_{N+2})$ (E evaluation rounding; all summands nonnegative because $\hat\sigma\in[0,1]$, gated by `SIGMA_RANGE`), for R=23, 25; $F_{ext}(\sigma^*)$ at R=24 likewise with `DWR:F_ext` plus an **uncertified** F evaluation-rounding allowance of $10^{-10}$ absolute (MODEL_ASSUMPTION; ≈1000× the stage-1 estimate; stage-1 tool prints no absolute F sum). $X_3=f(E_{23},E_{25},F_{24})=\big(-(EQ_{25}-EQ_{23})/2\big)/F_{24}$, $EQ_R=(E_R-2E_1)-(1-C/R)\,\omega\,(Q_R-2Q_1)$, with $\omega,C,E_1,Q_1,Q_R$ the doubles of the committed strings. $\hat X$ = the stage-1 float evaluation from committed strings. $B_{alg}=100\max_{\text{corners}}\lvert f-\hat X\rvert$ (algebraic radii only), $B_{tot}=100\max_{\text{corners}}\lvert f-\hat X\rvert+100\cdot64u\lvert\hat X\rvert$ (all radii). Exact margin $=100(\hat X-1)-1.9$ (requires $\hat X>1$). The F box must not contain 0. Random interior-point monotonicity check (300 points) as in stage 2.

## 5. Verdict categories (unchanged from stages 1 and 2)

- **NOT-RUN (operational)**: a required run did not happen or did not finish. Not a verdict on the cell.
- **NOT-CERTIFIED**: any reproduction, completeness, premise, control or GRADCHECK failure. Not evidence that the committed finite-grid verdict is wrong.
- **BOUND-BELOW-MARGIN**: all gates pass and $B_{tot}<$ margin (and the outward-rounded enclosure lies strictly on the committed side of 1.9 %).
- **BOUND-EXCEEDS-MARGIN**: all gates pass and $B_{tot}\ge$ margin.

Published: $B$ rounded up, margin rounded down, enclosure rounded outward.

## 6. Runtime gate and order (binding)

- Invocation clock: $T_0$ = 2026-12-25T09:29:30Z (conservative; before the first command of the invocation, 09:30:10Z), budget 60 min, end $T_{end}$ = 10:29:30Z.
- S3 runs first (solves, GRADCHECK, qdiag, combiner, S3 regression control, PREREG hash check).
- S1 is started only if, at that moment, $T_{end}-t_{now}\ge35$ min, i.e. $t_{now}\le$ 09:54:30Z. Otherwise S1 = NOT-RUN (operational) with the gate arithmetic recorded in `runs.json`.
- A process that exits non-zero or hits its alarm → that cell NOT-RUN (operational). No background-and-poll jobs; no re-runs to obtain a different verdict (a re-run is allowed only for an operational failure before computation, e.g. an argument error, and is disclosed).

## 7. Regression control

`regress.py` copies the raw evidence into scratch, applies corruptions (deleted/duplicated/unexpected records, flipped pass flags, failed premises, missing WALL, missing GRADCHECK, altered qdiag $Q_{tot}$ string, duplicated/missing qdiag CK line, altered REPRO string) and requires every corrupted copy to be not certified for the affected cell, and the uncorrupted baseline to reproduce the verdicts in `bounds.csv`. Exit 1 on any failure.

## 8. Scope (N3)

The result concerns only the algebraic and floating-point evaluation error of these committed discrete σ systems of the M-FLS constrained adiabatic in-phase S1+S1 configuration. It says nothing about discretisation, box, continuum or joint-limit error, the choice of exterior condition, other models, or the Dynamic-Space Hypothesis.
