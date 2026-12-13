# D2 r8 re-execution audit — preregistration (FROZEN before any re-run)

Frozen 2026-12-13 by lab task D2 r8 (author: Claude, research-author role), before any re-run output was produced. Its SHA-256 is recorded in `data/lab/d2_repro/PREREG.sha256.txt` and in `docs/lab/D2_R8_REPORT.md`. No item is added, dropped or re-ruled after any re-run output is seen; an operational failure is recorded as NOT-DETERMINED (operational).

## P1. Scope (N3)

MODEL_ASSUMPTION: every re-run concerns only the classical M-FLS model and its implementations on the stated grids, boxes and boundary conditions. A reproduction or non-reproduction is a statement about a committed command, toolchain and output on this host, and says nothing about the foundational Dynamic-Space Hypothesis. No new physics computation, parameter, grid or claim is introduced.

## P2. Execution rules

- Each item runs in its own scratch working copy `$LAB_SCRATCH/d2r8/wc_<item>/`, holding copies of `sim/`, `data/lab/b4s/` and `docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md` from this snapshot, with the item's output directories absent (so every output is regenerated). The command is run with that copy as working directory. Committed files are never written.
- `TMPDIR` is set inside the working copy (clang needs a writable temporary directory). `VECLIB_MAXIMUM_THREADS=1` and `OMP_NUM_THREADS=1` are set where the script sets them itself; nothing else is changed.
- Hard per-command wall cap: 540 s (process killed at 540 s; verdict NOT-DETERMINED (operational)). Total compute cap: 1800 s of summed item wall time; an item whose start would put the summed wall time above 1800 s by its committed runtime is not run and gets NOT-DETERMINED (operational).
- Run order: R6, R4, R1, R3, R2, R5. Items run sequentially, never concurrently with each other.
- Driver: `python3 -I data/lab/d2_repro/run_audit.py run <item>` then `python3 -I data/lab/d2_repro/run_audit.py compare`.

## P3. Verdict categories

- REPRODUCED-BYTE-IDENTICAL: every compared file is byte-identical to the committed reference (SHA-256 equal).
- REPRODUCED-WITHIN-TOLERANCE: not every compared file is byte-identical, but every compared field meets the item's stated tolerance rule below.
- NOT-REPRODUCED: the command ran to completion (exit 0, within the cap) and at least one compared file or field fails the item's rule.
- NOT-DETERMINED (operational): timeout, compile error, missing library, nonzero exit, missing output or exceeded compute cap. Never evidence against a claim.

Half-printed-unit rule (HPU), used only where stated: the two files have the same number of lines and the same tokens after splitting on whitespace and commas; non-numeric tokens are identical; each numeric token of the re-run differs from the committed token by at most half a unit in the last printed digit of the committed token (for example 1.2345e-03 allows 5e-08).

## P4. Fixed item list

| Item | Command (in the scratch working copy) | Register entries | Compared files | Comparison rule |
|---|---|---|---|---|
| R1 | `sh sim/lab/c1_virial/run_all.sh` | C1A-03, C1A-04, C1A-09, C1A-33 | the 12 output files listed under `## outputs` in `data/lab/c1_virial/SHA256SUMS.txt` | Byte identity against the committed hashes (the C1a audit itself claims byte identity). Any mismatch is NOT-REPRODUCED; an HPU diff of a mismatched file is logged for information only and does not change the verdict. The 4 input hashes are re-checked for information. |
| R2 | `sh sim/lab/b2_run_all.sh` | B2-01, B2-02, B2-03, B2-04, B2-05, B2-13, B2-15 | the 12 data files of the B2 report §11: `b2_selftest.txt`, `b2_mfls_branch.csv`, `b2_branch_thr1e-7.csv`, `b2_refine.csv`, `b2_source_match.csv`, `b2_convergence.csv`, `b2_lowp.csv`, `b2_subnormal.csv`, `b2_sn_limit.txt`, `b2_prec.csv`, `b2_scan.csv`, `b2_diag.txt` | Byte identity against the committed files in `data/lab/` (the B2 report §11 claims byte identity). Mismatch handled as for R1. `b2_summary.txt` is compared for information only. |
| R3 | `c++ -std=c++17 -O3 sim/e7_radial.cpp -o <wc>/original && <wc>/original > <wc>/original.txt` (B1 TEST 1, `research/track-b/B1-e7-reproduction/REPORT.md` §Reproduction, first two commands) | B1-01 | `original.txt` against `data/lab/b1/original.txt` | Byte identity; otherwise HPU over the whole file (B1 compared table cells at the printed precision, it did not claim byte identity). |
| R4 | `B4K_OUT=<wc>/out B4K_BUILD=<wc>/build sh sim/lab/b4k/run_step1.sh` | B4K-02, B4K-03 | `synthetic_control.csv`, `k0_export_w0474_h02_r40.txt`, `inertia_w0474_h02_r40.txt` against `data/lab/b4k/SHA256SUMS.txt`; `summary.txt` line by line against `data/lab/b4k/summary.txt` | The three files by byte identity, else HPU. `summary.txt`: every line except the single wall-time line beginning `RUNTIME ` must be string-identical (its committed hash contains wall time, so it is not compared by hash). All lines identical including RUNTIME and all hashes equal gives BYTE-IDENTICAL; all equal except the RUNTIME line (and the three files byte-identical or HPU) gives WITHIN-TOLERANCE. |
| R5 | `B4K2_OUT=<wc>/out B4K2_SCRATCH=<wc>/scr sh sim/lab/b4k/run_step2.sh` | B4K-04 (cited as B4K-04/B4K-06; B4K-06 is the step-3a h=0.1 verdict, which step 2 does not regenerate, so R5 bears on B4K-04 only and B4K-06 is listed as a reproduction gap) | `results.csv` against `data/lab/b4k/step2/results.csv` | Binding: the verdict cells `status`, `verdict`, `P_certified`, `rule_a`, `rule_a_prime`, `rule_b`, `rule_c_stored_vs_expected`, `rule_c_stored_vs_this_dgeev`, `AT_vs_A`, `failed_binding_checks` of all 7 rows string-identical. `results.csv` byte-identical gives BYTE-IDENTICAL; binding cells identical otherwise gives WITHIN-TOLERANCE; any binding cell different gives NOT-REPRODUCED. Information only: all other columns except `cert_seconds` (string equality, then HPU); `checks.csv`, `bracket.csv` hashes; `summary.txt` lines except `RUNTIME` and `CERTIFY phase elapsed`; scratch export and dgeev hashes against `data/lab/b4k/step2/SHA256SUMS.txt`. |
| R6 | build `g++ -O3 -std=c++17 -Wall -o <wc>/e7bc2 sim/lab/b6d/stage2b/e7_two_body_b6d_bc2.cpp`, then `<wc>/e7bc2 one G_h32 64 80 0.32 two 37 1000000 1e-11 5000,1000000 bc=two` (the argument vector of `args("G_h32","two",37,"two")` in `sim/lab/b6d/stage2b/run_stage2b.py`) | B6D-16, B6D-17 (the G_h32, $R_0=36$ binding cell; also an input of B6C-12's two-centre re-scoring) | the two `CK` rows (caps 5000 and 1000000) and the `S1` line, against the rows `bc=two, id=G_h32, kind=two, R=37.0000` of `data/lab/b6d/stage2b/ladder.csv` | Chosen as the cheapest binding-grid stage-2b ladder solve by committed `wall_s` (1.657 s in `data/lab/b6d/stage2b/timing.csv`; projection far below 400 s). Every CK field except `wall_s`, plus `S1_omega` and `S1_C_1d`, compared as strings. All identical gives WITHIN-TOLERANCE (no file is byte-compared; `wall_s` excluded); any field different gives NOT-REPRODUCED, with the largest relative difference logged for information. |

## P5. Gaps (not re-run, listed in Section 10 as reproduction gaps, not failures)

B4k step 3/3a/3b/3c (including B4K-06), the B6d stage 2b–2d ladders as a whole, B6c ladders, the B4s spectra, the B1 TEST 2 grid and boundary controls, and every other draft-cited family not in P4.
