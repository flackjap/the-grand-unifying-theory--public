# B6d stage 2b: fresh re-execution audit — report

Date: 2026-12-14. Track B. Governed by [`PREREG.md`](PREREG.md) (SHA-256 `3ddf33ebd4fdd7a03528eb89cc9cd100b5a76d070d9c16dee0f2c3680c2cf035`,
recorded in [`PREREG.sha256.txt`](PREREG.sha256.txt)). Driver and comparison: `sim/lab/b6d/reexec_stage2b/reexec.py`
(standard library only, no solver code). Receipts: `data/lab/b6d/reexec_stage2b/`.

**N3 scope sentence.** This result holds for the committed stage-2b implementation of the classical M-FLS two-body
scalar (σ) model (`sim/lab/b6d/stage2b/e7_two_body_b6d_bc2.cpp`, committed driver `run_stage2b.py`) on the six stated
grids, boxes and two exterior boundary conditions, built with `g++ -O3 -std=c++17 -Wall` (Apple clang 21.0.0) and run
on one Darwin arm64 host; it is a statement about determinism and reproducibility of that pipeline there, and says
nothing about solver accuracy, any continuum or joint limit, gravitational dynamics or the foundational Dynamic-Space
Hypothesis.

## 1. Question, success and failure conditions (fixed before any run)

- **[OPEN_QUESTION]** Does a fresh re-run of the committed stage-2b pipeline (build, gate, control, pilot, ladders on
  six grids, collect, analyze), with `B6D2B_OUT` and `LAB_SCRATCH` in scratch, regenerate the committed receipts and
  verdicts `gate.csv`, `control.csv`, `pilot.csv`, `ladder.csv`, `verdict.csv`, `drift.csv`, `summary.txt`? In
  particular, does a fresh gate phase regenerate the gate receipt from raw solver output (V4 of the stage-2b
  cross-provider verification) and does a fresh solver re-execution regenerate the ladder and X3 BOUND-FAILS (V3)?
- **[MODEL_ASSUMPTION]** Success, failure and operational categories, compared fields, exclusions (timing fields
  only), the CRLF→LF normalization, caps (540 s per phase, 1200 s total) and the item list I1–I8 are those of
  `PREREG.md` P3–P6. The README statement that all solver outputs except `wall_s` are deterministic is the rule tested,
  not a premise.

## 2. Freeze and execution record

- **[NUMERICAL_OBSERVATION]** `PREREG.md` was hashed at 2026-12-14T11:12:50Z (command:
  `shasum -a 256 PREREG.md > PREREG.sha256.txt`). The first re-run phase started at 11:13:53Z; no re-run output
  existed before (the build phase refused to start unless the scratch output and raw directories were absent or
  empty). Every one of the 12 phase records in `data/lab/b6d/reexec_stage2b/runs.json` has `prereg_sha_ok = true` at
  start and the same hash at end. Limitation: the snapshot has no Git metadata, so the freeze evidence is this hash
  and the driver's own timestamped log, not a commit.
- **[NUMERICAL_OBSERVATION]** Source check before the build: the 5 repository-relative lines at the end of
  `data/lab/b6d/stage2b/SHA256SUMS.txt` (including `e7_two_body_b6d_bc2.cpp`, `run_stage2b.py` and the frozen
  `PREREG_STAGE2B.md`) all verify (`manifest_source_check: OK (5/5)` in `runs.json`).
- **[NUMERICAL_OBSERVATION]** Phases (command `REEXEC_INVOCATION_START_UTC=2026-12-14T11:10:00Z python3 -I sim/lab/b6d/reexec_stage2b/reexec.py run <phase>`,
  each phase one foreground subprocess with its own timeout; the shell grouped several phase commands per tool call,
  with every call far below 540 s):

| Phase | Start (UTC) | End (UTC) | Wall s | Exit | Killed | `B6D2B_INVOCATION_LEFT_MIN` | PREREG hash OK |
|---|---|---|---|---|---|---|---|
| build | 11:13:53 | 11:13:55 | 1.285 | 0 | no | — | yes |
| gate | 11:13:57 | 11:14:06 | 9.107 | 0 | no | — | yes |
| control | 11:14:06 | 11:14:07 | 0.065 | 0 | no | — | yes |
| pilot | 11:14:07 | 11:14:24 | 17.880 | 0 | no | — | yes |
| ladder_G_ref | 11:14:30 | 11:14:44 | 14.008 | 0 | no | 55 | yes |
| ladder_G_h32 | 11:14:44 | 11:14:50 | 6.262 | 0 | no | 55 | yes |
| ladder_G_r80 | 11:14:50 | 11:15:13 | 22.893 | 0 | no | 55 | yes |
| ladder_G_r52 | 11:15:13 | 11:15:24 | 10.517 | 0 | no | 54 | yes |
| ladder_G_z60 | 11:15:24 | 11:15:34 | 10.103 | 0 | no | 54 | yes |
| ladder_G_h16 | 11:15:36 | 11:17:20 | 103.832 | 0 | no | 54 | yes |
| collect | 11:17:20 | 11:17:20 | 0.066 | 0 | no | — | yes |
| analyze | 11:17:21 | 11:17:21 | 0.112 | 0 | no | — | yes |

- **[NUMERICAL_OBSERVATION]** Summed phase wall time 196.1 s (cap 1200 s); longest phase 103.8 s (cap 540 s); no
  phase was skipped, killed or failed. The driver printed `GATE PASS (10 comparisons, 9.0s)`,
  `CONTROL K1 p_tc=2.0060 (p_or=1.0264) PASS | K2 ratio=23.852 PASS`, `PILOT … decision=GO`, and for every grid
  `failed/killed: []`; `collect` gave 120 rows with one S1 solution. The regenerated `timing.csv` has the same 74
  (phase, job) pairs as the committed one, all exits 0, none killed; its `__command__` sum is 193.3 s against 164.2 s
  committed (information only).
- **[NUMERICAL_OBSERVATION]** Not run, by preregistration: `posthoc.py` (it writes the committed path
  `data/lab/b6d/stage2b/posthoc.txt` and has no output override) and `sums` (writes a manifest).

## 3. Verdicts (`data/lab/b6d/reexec_stage2b/verdicts.csv`; command `python3 -I sim/lab/b6d/reexec_stage2b/reexec.py compare`)

| Item | File | Verdict | Evidence |
|---|---|---|---|
| I1 (V4) | `gate.csv` | REPRODUCED-BYTE-IDENTICAL | `cmp_gate_csv.txt`: LF-normalized bytes identical; regenerated SUMMARY PASS with 10 of 10 IDENTICAL rows |
| I2 | `control.csv` | REPRODUCED-BYTE-IDENTICAL | `cmp_control_csv.txt` |
| I3 | `pilot.csv` | REPRODUCED-WITHIN-TOLERANCE | `cmp_pilot_csv.txt`: only `utc`, `t_p_s`, `T_proj_s` differ (3 cells); `pilot_ok`, `converged`, `iters`, `decision` identical |
| I4 (V3) | `ladder.csv` | REPRODUCED-WITHIN-TOLERANCE | `cmp_ladder_csv.txt`: 121 rows each; 0 differing compared fields; `wall_s` differs in all 120 data rows (excluded) |
| I5 | `verdict.csv` | REPRODUCED-BYTE-IDENTICAL | `cmp_verdict_csv.txt` |
| I6 | `drift.csv` | REPRODUCED-BYTE-IDENTICAL | `cmp_drift_csv.txt` |
| I7 | `summary.txt` | REPRODUCED-BYTE-IDENTICAL | `cmp_summary_txt.txt`: identical even without normalization |
| I8 (binding) | 60 binding strings | REPRODUCED-BYTE-IDENTICAL | `cmp_binding.txt`: 60 of 60 SAME |

- **[DERIVATION]** Premises: the frozen rules of `PREREG.md` P5–P6 and the comparison logs above. Then: no item is
  NOT-REPRODUCED or NOT-DETERMINED; the largest relative difference of any non-excluded numeric field is 0 (no such
  field differs), so the README determinism statement held for this run.
- **[NUMERICAL_OBSERVATION]** I8 in detail (`cmp_binding.txt`): Q1 X1 BOUND-HOLDS max 0.4340 % at G_r80 R0=24, margin
  0.5660 pp; Q1 X2 BOUND-HOLDS max 0.4581 % at G_r80 R0=24, margin 0.6419 pp; Q1 X3 BOUND-FAILS max 1.9263 % at
  G_h16 R0=24, margin −0.0263 pp, cells `{'EXCEEDED': 2, 'HOLDS': 10}`; X3 EXCEEDED cells G_h16 R0=24 1.9263 and
  G_ref R0=24 1.9015 (that is 0.0263 pp and 0.0015 pp above 1.9 %); 36 of 36 Q3 cells SENSITIVE with identical
  printed Δ; X1, X2, X3 BOUNDARY-SENSITIVE; 12 of 12 binding drift classes REDUCED with identical spans and ratios;
  Q2 `B3 SUPPORTED`. All identical at printed precision to the committed files.

### 3.1 Outcome for the stage-2b cross-provider verification items and for G4

- **[NUMERICAL_OBSERVATION]** V4 (fresh gate comparison, left NOT_CHECKED in
  `research/track-b/B6d-two-body-solver-control/xverify-stage2b/VERIFICATION.md`): **REPRODUCED** on this host
  (I1, REPRODUCED-BYTE-IDENTICAL). The GA rows were produced by comparing fresh `bc=origin` raw output with the
  committed `data/lab/b6d/stage2/ladder.csv` (option off reproduces the stage-2a G_ref rows), and the GB rows by
  comparing fresh `single0 bc=two` with fresh `single0 bc=origin` output; all 10 are IDENTICAL and the receipt is PASS.
- **[NUMERICAL_OBSERVATION]** V3 (fresh solver re-execution, left NOT_CHECKED): **REPRODUCED** on this host (I4
  REPRODUCED-WITHIN-TOLERANCE, exclusion `wall_s` only, plus I8 REPRODUCED-BYTE-IDENTICAL). The V3 subset of the
  verification protocol (single0 and R = 23, 24, 25 on G_ref and G_h16 at both checkpoints, then X3) is contained in
  I4/I8 and compared with zero numeric tolerance, stricter than that protocol's relative 1e-9.
- **[NUMERICAL_OBSERVATION]** X3 BOUND-FAILS and its two exceedance cells (0.0263 pp and 0.0015 pp above the 1.9 %
  bound) were regenerated exactly at printed precision.
- **[NUMERICAL_OBSERVATION]** Gap G4 of technical report §10.4 (stage-2b ladder as a whole): closed for
  reproducibility on this host and toolchain (all of I1–I8 REPRODUCED-*).
- **[MODEL_ASSUMPTION]** This report changes no register entry or status. B6D-13 and B6D-16 keep their register
  status `UNREVIEWED`; whether the verification verdicts recorded in the register notes are updated is not decided
  here (a verification report is not a review record under the register's status rule, and `OD-006` is open).

### 3.2 Information only (no verdict use)

- **[NUMERICAL_OBSERVATION]** `data/lab/b6d/reexec_stage2b/manifest_info.csv`: the regenerated raw (CRLF) bytes of
  `gate.csv`, `control.csv`, `verdict.csv` and `drift.csv` have exactly the SHA-256 listed in the first 9 lines of
  `data/lab/b6d/stage2b/SHA256SUMS.txt`, while the committed LF copies do not; `summary.txt` (written without CRLF)
  matches both. `pilot.csv` and `ladder.csv` differ from the manifest through timing fields (and `timing.csv` was
  not compared). This is consistent with the line-ending derivation registered as B6D-26 but does not resolve the open
  owner decision on the manifest, and no manifest was edited.
- **[NUMERICAL_OBSERVATION]** Discriminating control of the comparison code (not pre-registered; command
  `python3 -I sim/lab/b6d/reexec_stage2b/reexec.py selftest`, output `data/lab/b6d/reexec_stage2b/selftest.txt`):
  on scratch copies of the regenerated files, a last-digit change of one `E_tot` cell in `ladder.csv` gives I4
  NOT-REPRODUCED; changing `1.9263` to `1.9264` in `verdict.csv` gives I5 and I8 NOT-REPRODUCED; changes to the
  excluded `t_p_s` and `wall_s` fields leave I3/I4 REPRODUCED-WITHIN-TOLERANCE; the unmutated copy reproduces the
  verdicts of record. SELFTEST SUMMARY: PASS.

## 4. Deviations and disclosures

- **[NUMERICAL_OBSERVATION]** No item, rule, cap or category was changed after the freeze; PREREG hash unchanged at
  every phase start and end and at comparison time (logged in each `cmp_*.txt`).
- **[NUMERICAL_OBSERVATION]** After the first `compare` run, the comparison logs printed the absolute scratch path; the
  display was changed to `$LAB_SCRATCH/…` and `compare` re-run on the same regenerated files. Verdicts identical
  (both runs: I1, I2, I5–I8 REPRODUCED-BYTE-IDENTICAL; I3, I4 REPRODUCED-WITHIN-TOLERANCE). The `selftest` mode was
  added after the run; it has no verdict use.
- **[NUMERICAL_OBSERVATION]** The committed `data/lab/b6d/stage2b/` files are unchanged: after the run, the manifest
  check gives the same pattern as before (summary.txt, posthoc.txt OK; 7 LF-converted CSVs FAILED; last 5 lines OK),
  and the committed LF bytes equal the LF-normalized regenerated bytes for the byte-identical items.

## 5. What this re-run does not establish

- **[OPEN_QUESTION]** Solver accuracy and the algebraic error of the converged solves remain open (B6D-20): bitwise
  repetition of a deterministic computation says nothing about its error. The 0.0015 pp excess at G_ref is
  regenerated, not validated.
- **[OPEN_QUESTION]** The joint $(L,h)$ limit at $R_0=24$ stays UNDECIDED (B6D-30, B6D-31); no continuum statement
  follows from a finite-grid reproduction.
- **[OPEN_QUESTION]** No exterior condition is selected (B6D-19): both remain computational choices.
- **[OPEN_QUESTION]** Reproducibility on other hosts, compilers, optimization levels or library versions is not
  tested; only `-O3` with Apple clang 21.0.0 on Darwin 25.6.0 arm64.
- **[MODEL_ASSUMPTION]** The reproduction is not validation of the X3 bound, of the force law, of either boundary
  condition, or of the Dynamic-Space Hypothesis, and promotes no register entry; promotion stays subject to the open
  owner decisions.

## 6. Model-assumptions register (neutrality standard §3)

### Model assumptions register — M-FLS two-body σ solve, stage 2b (`sim/lab/b6d/stage2b/`, assessed only for reproducibility)
| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | None asserted; a classical two-field M-FLS model with soliton-like S1 solutions, used as a computational test bed | `IMPOSED` (model choice) | `research/track-b/B6d-two-body-solver-control/REPORT_STAGE2B.md` |
| Mathematical model | Constrained in-phase S1+S1 superposition with only σ relaxed; estimators X1, X2, X3 as in PREREG_STAGE2 §6 | `IMPOSED` | `sim/lab/b6d/stage2b/run_stage2b.py` (`X`) |
| Discretization | Axisymmetric (ρ, z) finite differences on grids G_ref, G_h32, G_h16, G_r80, G_r52, G_z60 | `NUMERICAL` | `GRIDS` in `run_stage2b.py` |
| Regulator / cutoff | Finite box $L_\rho\in\{52,64,80\}$, $L_z\in\{60,80\}$; SOR tolerance 1e-11, cap 1 000 000 iterations | `NUMERICAL` | `run_stage2b.py` |
| Boundary conditions | Origin-centred Robin (stage 2a reference) and two-centre Robin (`bc=two`); both computational (B6D-19) | `NUMERICAL`, not selected | `DIFF_NOTE.md`, register B6D-19 |
| Other numerical choices | `g++ -O3 -std=c++17 -Wall`, Apple clang 21.0.0, 4 concurrent workers, CRLF→LF comparison convention | `NUMERICAL` / audit convention | `toolchain.txt`, `PREREG.md` P5 |
| Excitation ladder X0–X5 | Not assessed by this audit (no existence, stability or formation claim is made) | — | — |
| Geometric facets | dimensionality: 3D axisymmetric · topology: trivial · adjacency: lattice stencil · background: flat · effective metric: none | `IMPOSED` | stage-2b source |
| Result type | Reproducibility record of a committed computation (no existence, stability or construction claim) | — | this report |
| Scope sentence (N3) | "This result holds for the committed stage-2b M-FLS two-body σ pipeline under its frozen estimators and two computational exterior conditions on six finite grids, with one compiler and flag set on one host; it concerns determinism only." | | |

## 7. Commands

```bash
shasum -a 256 PREREG.md > PREREG.sha256.txt          # in research/track-b/B6d-two-body-solver-control/reexec-stage2b/
export REEXEC_INVOCATION_START_UTC=2026-12-14T11:10:00Z
for ph in build gate control pilot ladder_G_ref ladder_G_h32 ladder_G_r80 ladder_G_r52 ladder_G_z60 ladder_G_h16 collect analyze; do
  python3 -I sim/lab/b6d/reexec_stage2b/reexec.py run $ph
done
python3 -I sim/lab/b6d/reexec_stage2b/reexec.py compare
python3 -I sim/lab/b6d/reexec_stage2b/reexec.py selftest > data/lab/b6d/reexec_stage2b/selftest.txt
```

A repeat needs a fresh scratch area (remove `$LAB_SCRATCH/b6d2b_reexec`) and a fresh `runs.json`.
