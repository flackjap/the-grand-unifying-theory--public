# B6c small-box reproduction gap: pre-registered re-execution of G_r40, G_r52, G_z60 and a full seven-grid regeneration (task t1228-0df755)

**Date:** 2026-12-28 · **Role:** research author (claude) · **Review status:** same-provider (Claude) review only. Any later use in the drafts needs a cross-provider read.
**Pre-registration:** [`PREREG.md`](PREREG.md), SHA-256 `72b34fda…6c85`, hashed 2026-12-28T13:25:18Z ([`PREREG.sha256.txt`](PREREG.sha256.txt)). That is before the build (13:26:26Z) and before the first sweep (13:26:31Z). The PREREG had no amendments.
**Code:** `sim/lab/b6c/reexec_g6gap_t1228-0df755/` (`run.py`, `compare.py`, `controls.py`, `manifest.sh`; standard-library Python, run with `-I`).
**Data:** `data/lab/b6c/reexec_g6gap-t1228-0df755/`.

Labels: **[NUM]** NUMERICAL_OBSERVATION (with the command ID of §7), **[DER]** DERIVATION (with premises), **[MA]** MODEL_ASSUMPTION, **[OQ]** OPEN_QUESTION.

> **Scope of the whole record (N3, PREREG P8).** Every statement concerns only whether the committed finite outputs of the B6c implementation are regenerated on this host and toolchain when the committed, unmodified code is re-executed. That implementation (`sim/lab/b6c/e7_two_body_param.cpp`) computes the capped-solver (SOR `max_iter=5000`), origin-centred Robin-BC, constrained in-phase adiabatic superposition of M-FLS on axisymmetric finite-difference grids. The record says nothing about solver accuracy, converged solves, other boundary conditions (for example a two-centre exterior BC), continuum or joint box/grid limits, other hosts or toolchains, gravity, or the foundational Dynamic-Space Hypothesis. It changes no committed data, code, draft, register entry or review status. It does not apply anything to technical-report §10 or to the register: that is outside the task, and blocked by the open owner decision on the report hash pin.

---

## 1. Governing verdicts

| Item | Class | Verdict | Differing lines | Differing fields | Command |
|---|---|---|---|---|---|
| G_r40 (40/80/0.25) | governing | **REPRODUCED-WITHIN-TOLERANCE** | 20 of 25 | `wall_s` only | C4, C6 |
| G_r52 (52/80/0.25) | governing | **REPRODUCED-WITHIN-TOLERANCE** | 20 of 25 | `wall_s` only | C4, C6 |
| G_z60 (64/60/0.25) | governing | **REPRODUCED-WITHIN-TOLERANCE** | 20 of 25 | `wall_s` only | C4, C6 |
| FT-ALL (`force_table.csv`, `verdict.csv`, `convergence_h.csv`, all rows, from seven regenerated raws) | governing | **REPRODUCED-BYTE-IDENTICAL** | 0 | none | C5, C6 |
| G_h32 (64/80/0.32) | secondary | REPRODUCED-WITHIN-TOLERANCE | 39 of 44 | `wall_s` only | C4, C6 |
| G_r80 (80/80/0.25) | secondary | REPRODUCED-WITHIN-TOLERANCE | 20 of 25 | `wall_s` only | C4, C6 |
| G_ref (64/80/0.25) | secondary | REPRODUCED-WITHIN-TOLERANCE | 39 of 44 | `wall_s` only | C4, C6 |
| G_h16 (64/80/0.16) | secondary | REPRODUCED-WITHIN-TOLERANCE | 39 of 44 | `wall_s` only | C4, C6 |

Sources: `verdicts.csv` and `cmp_<item>.txt`. No item is NOT-REPRODUCED or NOT-DETERMINED. All six controls behaved as pre-registered (§4), so no verdict is voided.

- **[NUM] V1.** In each of the seven regenerated raw stdout files, every line is string-identical to the committed file except the `ROW` lines. On each `ROW` line the only differing field is `wall_s`, which is excluded by PREREG P3. That is 20 rows for PM 0 grids and 39 for PM 1 grids. Every other field of every line is identical, including all printed digits of `F_raw`, `F_tail`, `F_ext`, `E_tot`, `Q_tot`, the solver residual `solver_res` and `solver_iters`. The line counts are the same (25 or 44), as are the `S1`, `GRID`, `HEADER` and `DONE` lines. Commands C4, C6. *Scope:* this host and toolchain, these seven commands.
- **[NUM] V2.** analyze.py ran on a scratch copy with all seven committed `raw/G_*.txt` deleted and replaced by the regenerated files. Its `force_table.csv` (30 lines), `verdict.csv` (69 lines) and `convergence_h.csv` (35 lines) are byte-identical to the committed files. Commands C5, C6, `cmp_FT_ALL.txt`. *Scope:* as V1.
- **[NUM] V3 (secondary, no verdict weight).**
  - `configs.csv`: 133 differing lines, all in `wall_s` only; no binding mismatch.
  - `posthoc_box_extrapolation.csv`: byte-identical.
  - `timing.csv`: byte-identical. It is excluded; it is computed from the committed `.time.txt` / `.start.txt` files, which were left in place (PREREG P2).
  - analyze stdout: identical line by line to the committed `data/lab/b6c/analyze_stdout.txt` (131 lines). Its timing block comes from those same committed `.time.txt` files.

  Command C6. *Scope:* as V1.

## 2. B6C-12 failure-clause values: committed beside regenerated

From `failure_clause.csv` (command C6). Each cell is the full printed precision of the file named.

| Test | Point | Report figure | Source | Committed | Regenerated | Identical |
|---|---|---|---|---|---|---|
| (c) $D_1/F_{\rm corr}-1$ | G_r52, $R_0=36$ | −3.72% | `verdict.csv` value / pass_ | −0.0371643 / False | −0.0371643 / False | yes / yes |
| | | | `force_table.csv` `D1_Q_over_Fcorr` | 0.962835715 | 0.962835715 | yes |
| (c) $D_1/F_{\rm corr}-1$ | G_z60, $R_0=36$ | −2.39% | `verdict.csv` value / pass_ | −0.0239105 / False | −0.0239105 / False | yes / yes |
| | | | `force_table.csv` `D1_Q_over_Fcorr` | 0.9760894884 | 0.9760894884 | yes |
| (b) $F_{\rm raw}/F_{\rm mono,trunc}-1$ | G_r52, $R_0=36$ | +2.504% | `verdict.csv` value / pass_ | 0.025038 / False | 0.025038 / False | yes / yes |
| | | | `force_table.csv` `Fraw_over_Fmono` | 1.025037979 | 1.025037979 | yes |
| (a3) $F_{\rm corr}/F_N-1$ | G_r52, $R_0=36$ | 1.993% (maximum) | `verdict.csv` value / pass_ | 0.019932 / True | 0.019932 / True | yes / yes |
| | | | `force_table.csv` `Fcorr_over_FN` | 1.019932041 | 1.019932041 | yes |
| (a3) maximum over all 21 a3 rows | | at G_r52, 36 | `verdict.csv` | G_r52, 36, 0.019932 | G_r52, 36, 0.019932 | yes |

- **[NUM] F1.** All four failure-clause values, including their pass/fail flags and the location of the (a3) maximum, are string-identical at full printed precision in the tables regenerated from seven freshly computed raws. Command C6. *Scope:* as V1.
- **[DER] F2.** *Premises:* the rounding rule "nearest, to the digits printed in the B6c REPORT"; the cells of F1. *Statement:* rounding the regenerated cells gives −3.72% (−3.71643%), −2.39% (−2.39105%), +2.504% (2.5038%, i.e. +2.504% to three decimals) and 1.993% (1.9932%). These equal the B6c REPORT figures (B6c REPORT §0, §7). This is arithmetic only.

## 3. Run record

Commands C3 and C4, `runs.json`. Wall times are host observations, not evidence (PREREG P5).

| Item | Step | Start (UTC) | Wall (s) | Archived real (s) | Projected (s) | Exit | Timeout | Output SHA-256 (prefix) |
|---|---|---|---|---|---|---|---|---|
| inputs | SHA-256 check | 13:26:26Z | — | — | — | 0 | — | both match `hashes.txt` |
| B6c | build | 13:26:26Z | 1.13 | — | — | 0 | no | binary `ae991bb2…` (scratch, not committed) |
| G_r40 | sweep | 13:26:31Z | 13.94 | 113.9 | — | 0 | no | `21fc28c2…` |
| G_r52 | sweep | 13:26:45Z | 17.47 | 163.5 | 20.01 | 0 | no | `eeb8f699…` |
| G_z60 | sweep | 13:27:03Z | 16.15 | 142.9 | 17.49 | 0 | no | `db811c6d…` |
| G_h32 | sweep | 13:27:24Z | 25.63 | 230.0 | 28.15 | 0 | no | `4908f0c6…` |
| G_r80 | sweep | 13:27:50Z | 26.82 | 212.0 | 25.95 | 0 | no | `a30bc1df…` |
| G_ref | sweep | 13:28:17Z | 42.12 | 351.6 | 43.03 | 0 | no | `bce2f1da…` |
| G_h16 | sweep | 13:28:59Z | 120.63 | 823.0 | 100.73 | 0 | no | `ee5bf119…` |
| FT-ALL | analyze.py | 13:31:00Z | 0.05 | — | — | 0 | no | — |

- **[NUM] T1.** The summed sweep wall time is 262.76 s, against a 1500 s total cap. No command came near the 540 s per-command cap, and the drop rule did not fire. The sweeps ran sequentially in the pre-registered order: the three gap grids first. Command C4.
- The build compiler wrote an `xcrun` cache warning to stderr (it could not create a cache file outside the sandbox). The build exited 0. This is an operational note and has no effect on any verdict.
- **[MA] G_r80 R list (disclosed in PREREG P3, before any run).** The G_r80 command uses the reordered R list of B6c REPORT §10 C2b / PLAN A3 (22…38 then 18…21). This matches the row order of the committed raw. The task text lists the standard R list for all grids.
- **[NUM] I1 (integrity).** `manifest_before.txt` (47 files under `data/lab/b6c/` and `sim/lab/b6c/`, excluding this task's two subdirectories) and `manifest_after.txt` are identical; both have SHA-256 `89e95766…51a7`. Commands C2, C8. The input hashes of `e7_two_body_param.cpp` (`cc94f457…a868`) and `analyze.py` (`aa2e95b9…478fc`) match `data/lab/b6c/raw/hashes.txt` (command C1). analyze.py in the scratch copy had the same hash (`runs.json`).

## 4. Discriminating controls

Command C7, `controls.log`, using the same comparator functions on scratch copies.

| # | Control | Expected | Observed | |
|---|---|---|---|---|
| 1 | Unaltered copy of the regenerated G_r52 raw vs committed | the same as item G_r52 (a REPRODUCED-* verdict) | REPRODUCED-WITHIN-TOLERANCE | OK |
| 2 | 16th significant digit of `F_raw` at G_r52, `ROW,two`, R=36: `-3.221081258776268e-02` → `…269e-02` | NOT-REPRODUCED | NOT-REPRODUCED (1 line, field `F_raw`) | OK |
| 3 | `wall_s` at the same line, 7.9236 → 8.9236 | REPRODUCED-WITHIN-TOLERANCE | REPRODUCED-WITHIN-TOLERANCE | OK |
| 4 | Committed G_r52 raw vs itself | REPRODUCED-BYTE-IDENTICAL | REPRODUCED-BYTE-IDENTICAL | OK |
| 5 | `verdict.csv` row `c,G_r52,36` value: −0.0371643 → −0.0371644 | NOT-REPRODUCED | NOT-REPRODUCED (1 line, field `value`) | OK |
| 6 | Committed FT tables vs themselves | REPRODUCED-BYTE-IDENTICAL | REPRODUCED-BYTE-IDENTICAL | OK |

- **[NUM] K1.** 6 of 6 controls behaved as pre-registered. The comparator therefore separates a one-ulp-scale change in a binding field from a timing-only change, and no verdict is voided. Command C7.

## 5. What this closes and what it does not

- **[DER] D1.** *Premises:* V1, V2, F1, K1, I1; the G6 record's OPEN_QUESTION (`research/track-b/repro-g6-t1220-930aba/REPORT.md:149`) that the G_r40, G_r52 and G_z60 B6c grids were not re-run; and the G6 driver (`sim/lab/repro_g6_t1220-930aba/run.py`, `ft` step), which replaced only the four re-run raws before running analyze.py and so fed it the committed raws of these three grids. *Statement:* the reproduction gap recorded there is closed **for this host and toolchain**. The three grids behind the B6C-12 failure clause for $L_\rho=52$ and $L_z=60$ regenerate every binding field. A full regeneration of all seven grids, with no committed raw stdout used as input, reproduces the committed `force_table.csv`, `verdict.csv` and `convergence_h.csv` byte for byte.
- **[MA] D2.** Reproduction is evidence only that the committed numbers are what the committed code prints. It is **not** evidence that those numbers are accurate. The σ-SOR still stops at its 5000-iteration cap in every solve (B6c REPORT §6.4 V1). The regenerated `solver_iters`/`solver_res` fields are identical, so the cap behaviour is reproduced too, not removed. The B6C-12 failure clause remains a statement about capped, origin-centred-BC, finite-box finite outputs.

**Not covered** (each remains as stated in its source):
- **[OQ] N1.** Converged solves and the size of the σ error from the SOR cap (B6c OQ1).
- **[OQ] N2.** Solver accuracy in general, and whether the $R_0=36$ box residual survives a converged solver.
- **[OQ] N3.** Other boundary conditions, for example the two-centre exterior BC (B6c OQ2), and continuum or joint box/grid limits (B6c OQ4).
- **[OQ] N4.** Other hosts, compilers, flags or Python versions. Every run here used the same platform family and toolchain as the archived runs (`toolchain.txt`). Cross-platform bit-identity is not tested.
- **[OQ] N5.** The status of any register entry, including B6C-12, and the wording of technical-report §10. Both are outside this task, and the §10 change is blocked by the open owner decision on the report hash pin.
- Nothing here bears on gravity or the foundational hypothesis.

### Model-assumptions register (neutrality standard §3) — assessed, not introduced

This record introduces no model. It re-executes the B6c construction, whose register is B6c REPORT §3. The register is restated here only as far as it bounds this record's scope.

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Two coupled continuous fields (σ, ψ) of M-FLS | `IMPOSED` | B6c REPORT §3 |
| Mathematical model | M-FLS energy functional; constrained in-phase adiabatic ψ superposition, only σ relaxed | `IMPOSED` (constrained ansatz, not a stationary two-body solution) | B6c REPORT §3, P1 |
| Discretization | Axisymmetric cylindrical FD, $h\in\{0.16,0.25,0.32\}$ | `COMPUTATIONAL` | B6c REPORT §3 |
| Regulator / cutoff | Finite box $L_\rho\in\{40,52,64,80\}$, $L_z\in\{60,80\}$; analytic exterior tail | `COMPUTATIONAL` | B6c REPORT §3 |
| Boundary conditions | Origin-centred Robin/monopole | `COMPUTATIONAL` | B6c REPORT §3 |
| Other numerical choices | Red-black SOR capped at 5000 iterations (cap hit in all solves); double precision; Apple clang 21.0.0 `-O3 -std=c++17 -Wall`; Python 3.14.8 | `COMPUTATIONAL` | B6c REPORT §3, §6.4; `toolchain.txt` |
| Excitation ladder X0–X5 | Unchanged from B6c REPORT §3; this record tests none of them | — | — |
| Geometric facets | Unchanged from B6c REPORT §3 | — | — |
| Result type | Reproducibility record (re-execution) of a conditional construction's finite outputs | | |
| Scope sentence (N3) | "The committed B6c raw outputs of all seven grids and the derived force, verdict and h-convergence tables are regenerated, all binding fields identical, by the committed B6c code on Darwin arm64 with Apple clang 21.0.0 and Python 3.14.8; nothing follows about accuracy, convergence, other BCs, other hosts, gravity or the foundational hypothesis." | | |

## 6. Repository checks

Run in a scratch copy of the tree (`$LAB_SCRATCH/treecopy`). The copy was taken after all code and data of this task were in place, before this REPORT.md and `SHA256SUMS.txt` were written; those two files are not inputs to any check. Recorded by summary line only.

- `make verify`: SUMMARY: 30 passed, 0 failed (exit 0).
- `make replay-check`: REPLAY REGRESSION CHECKS: 82 passed, 0 failed; BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed (exit 0).
- `make stage0-verify`: VERIFIED OK, both optimization levels (exit 0).

## 7. Commands (from the repository root unless stated; all exit 0)

| ID | Command |
|---|---|
| C0 | `shasum -a 256 research/track-b/B6c-two-body-force-convergence/reexec-g6gap-t1228-0df755/PREREG.md` → `PREREG.sha256.txt` (13:25:18Z) |
| C1 | `python3 -I sim/lab/b6c/reexec_g6gap_t1228-0df755/run.py check` |
| C2 | `sh sim/lab/b6c/reexec_g6gap_t1228-0df755/manifest.sh > data/lab/b6c/reexec_g6gap-t1228-0df755/manifest_before.txt` |
| C3 | `python3 -I sim/lab/b6c/reexec_g6gap_t1228-0df755/run.py build` |
| C4 | `python3 -I sim/lab/b6c/reexec_g6gap_t1228-0df755/run.py grid <ID>` for G_r40, G_r52, G_z60, G_h32, G_r80, G_ref, G_h16 (in that order) |
| C5 | `python3 -I sim/lab/b6c/reexec_g6gap_t1228-0df755/run.py ft` |
| C6 | `python3 -I sim/lab/b6c/reexec_g6gap_t1228-0df755/compare.py` |
| C7 | `python3 -I sim/lab/b6c/reexec_g6gap_t1228-0df755/controls.py` |
| C8 | `sh sim/lab/b6c/reexec_g6gap_t1228-0df755/manifest.sh > data/lab/b6c/reexec_g6gap-t1228-0df755/manifest_after.txt` and `cmp` against `manifest_before.txt` (exit 0) |
| C9 | In `$LAB_SCRATCH/treecopy`: `make verify`, `make replay-check`, `make stage0-verify` |

`$LAB_SCRATCH` is the sanctioned scratch area. Nothing in it is evidence; the comparison logs, verdicts and hashes are committed in `data/lab/b6c/reexec_g6gap-t1228-0df755/` (`SHA256SUMS.txt`).

## 8. References

Repository documents only, all read in this session. No external literature is cited, and no novelty is claimed.
- `research/track-b/B6c-two-body-force-convergence/REPORT.md` §0, §3, §6.4, §7, §9, §10 (C2b commands, failure-clause figures).
- `data/lab/b6c/raw/hashes.txt` (input hashes, archived toolchain); `data/lab/b6c/timing.csv` (archived wall times).
- `research/track-b/repro-g6-t1220-930aba/PREREG.md` (binding and excluded-field rules, controls) and `sim/lab/repro_g6_t1220-930aba/{run.py,compare.py}`. These were read for their comparison logic and not edited.
- `docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md` §3 (register template), N3.
