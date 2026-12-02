# B6c — Code changes in `sim/lab/b6c/e7_two_body_param.cpp` relative to `sim/e7_two_body.cpp`

The original `sim/e7_two_body.cpp` is **not modified**. The copy was made with `cp`, then edited. The full unified diff is archived as [`data/lab/b6c/raw/source_diff.patch`](../../../data/lab/b6c/raw/source_diff.patch) (`diff -u sim/e7_two_body.cpp sim/lab/b6c/e7_two_body_param.cpp`). It has seven hunks. Only **5 original lines** are removed or replaced, and each of them is listed below.

| SHA-256 | File |
|---|---|
| `c4cf1997df1e8a9ffb350c4b5a6ad8f586ed062dd1bcae4d12d8f97ae2b71b5e` | `sim/e7_two_body.cpp` (original; matches B6 record) |
| see `data/lab/b6c/raw/hashes.txt` | `sim/lab/b6c/e7_two_body_param.cpp`, `sim/lab/b6c/analyze.py` |

## Changes

| # | Original location | Change | Category | Reason | Effect on numerics |
|---|---|---|---|---|---|
| 1 | `tb:15–17` (includes) | Added `<chrono>`, `<cstdlib>`, `<cstring>` | run-matrix control | per-configuration wall time and argv parsing | none |
| 2 | `tb:254–256` (`solve_sigma_elliptic` signature) | Added a `SolverStats` struct and a trailing optional argument `SolverStats* stats = nullptr`. Default arguments `max_iter=5000` and `tol=1e-11` unchanged | diagnostics | report the final SOR max-update, the iteration count, and whether `tol` was reached (task: "sigma-solver final residual") | none; all existing callers keep their arguments, and `run_freefall_pde` passes no `stats` |
| 3 | `tb:298` (loop exit) | `if (max_res < tol && iter > 20) break;` became: record `iters`/`last_max_res`, then the **same** condition, setting `converged=true` before `break` | diagnostics | as #2 | none (exit condition identical) |
| 4 | `tb:302–304` (`TwoBodyMeas`) | Diagnostic fields appended after the five original fields: `F_raw`, `F_tail`, `Lr`, `z_mid`, energy components, `sbgA/B`, `w_ref`, `solver` | diagnostics | task: print $F_{\rm raw}$, tail term, $E$ components, solver residual | none; the aggregate initialisation of the first five fields is unchanged |
| 5 | `tb:357` (σ solve call in `measure_mfls_config`) | `solve_sigma_elliptic(g, psi2, sigma, m_sigma)` became `solve_sigma_elliptic(g, psi2, sigma, m_sigma, 5000, 1e-11, &sstats)` | diagnostics | capture solver stats | none: 5000 and 1e-11 are the previous defaults |
| 6 | `tb:414` (return) | `return {…}` became: build `out` with the **same five values**, fill the diagnostic fields, return `out`. The tail term is **recomputed** with the identical closed form into a separate print-only variable. The original `F_ext += …` statement (`tb:407`) is untouched, so that floating-point contraction of the original expression cannot change | diagnostics | print $F_{\rm raw}$ and $F_{\rm tail}$ separately | none on the original five fields |
| 7 | `tb:714` | `int main()` renamed to `int run_original_main()`; body byte-identical | run-matrix control | allow mode dispatch | none |
| 8 | end of file (new) | `print_row`, `run_sweep(id, Lrho, Lz, h, Rlist, pm)`, and a new `main(argc, argv)` with modes `full` (calls `run_original_main()`) and `sweep`. `run_sweep` uses only `build_mfls(0.60)` and `measure_mfls_config` exactly as in the original TEST 3A call: two-body `(S1, -R/2, &S1, +R/2, 0.0, +1, 0.0, true)`, single `(S1, 0.0, nullptr, 0.0, 0.0, +1, 0.0, false)`, and position-matched single `(S1, +R/2, nullptr, …, false)` | run-matrix control + grid sanity guards | parameterize $(L_\rho, L_z, h, R)$. Guards: abort (exit 3) if the midplane row is not at $z=0$; abort (exit 4) if the axial margin $L_z-R_{\max}/2<30$ | new code paths only |

No numerical kernel, tolerance, boundary condition, soliton construction or force/energy formula was changed.

## Verification of "no numerical change"

The reproduction guard (PLAN §6) ran the unmodified original and the copy in mode `full`. The two stdout files are byte-identical (`diff` exit 0, empty diff), and both are byte-identical to B6's archived `research/track-b/B6-derived-vs-assumed/raw_outputs/e7_two_body.out.txt`. This covers every printed digit of TEST 3A, 3B, 3C(i), 3C(ii) and 4. Details are in `REPORT.md` §2.
