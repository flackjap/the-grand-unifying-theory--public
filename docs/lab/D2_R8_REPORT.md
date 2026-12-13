# D2 r8 — Technical-report Section 10 and a pre-registered re-execution audit

> **Track:** D · **Task:** D2 r8 (size-bounded, single section) · **Author:** Claude (Opus 5.5), research-author role · **Date:** 2026-12-13 · **Review status:** UNREVIEWED. A fresh-session same-provider review comes next; a cross-provider read is needed before release (OD-008, OD-009). No claim is promoted.

**Standing N3 scope.** MODEL_ASSUMPTION: everything reproduced here concerns only the classical M-FLS model and its implementations on the stated grids, boxes and boundary conditions. A reproduction or non-reproduction is a statement about a committed command, toolchain and output on one host. It says nothing about the foundational Dynamic-Space Hypothesis.

## 1. Question, success and failure conditions (fixed before any run)

**OPEN_QUESTION.** Do the committed short reproduction commands behind the draft-cited C1a, B2, B1, B4k and B6d claims still regenerate the committed outputs, byte for byte or within each artifact's own stated tolerance, when re-run from this snapshot in a scratch copy? Which draft-cited families have no command that runs within one bounded foreground command?

- Success: every item in the fixed list gets exactly one verdict from a frozen rule, with its command, wall time, toolchain and comparison log. Section 10 is inserted, the checker and negative controls pass, and the three repository checks pass.
- Failure: a committed file is modified; the preregistration changes after a run; an operational failure is reported as a non-reproduction; a NOT-REPRODUCED result is softened or generalized; a cap is exceeded.

## 2. Frozen preregistration

**MODEL_ASSUMPTION.** The text in §2.1 is a verbatim copy of `data/lab/d2_repro/PREREG.md`. Its SHA-256, `4b2656976449298e061ac7c5ddde11bb264cc832ceff942c1fa3120d4ce45770`, was recorded in `data/lab/d2_repro/PREREG.sha256.txt` at 09:24:55 UTC, before the first re-run, and the file was not changed afterwards. Check: `shasum -a 256 data/lab/d2_repro/PREREG.md`.

**Deviations.** None in items, commands, compared files or rules. One driver change was made after the runs: `run_audit.py compare` gained an information-only line listing the `bracket.csv` columns that differ in R5. It changes no verdict rule, and `compare` re-reads existing outputs without re-running anything. Also, `sys.dont_write_bytecode` was set before the first run so that the R6 import of the committed runner writes no `__pycache__` into `sim/`.

### 2.1 Preregistration text (verbatim)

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

## 3. Results

**NUMERICAL_OBSERVATION** (command: `python3 -I data/lab/d2_repro/run_audit.py run <item>` in the order R6, R4, R1, R3, R2, R5, then `python3 -I data/lab/d2_repro/run_audit.py compare`). The verdicts are in `data/lab/d2_repro/verdicts.csv`; the logs are `data/lab/d2_repro/cmp_R*.txt`.

| Item | Register | Verdict | Wall (s) | Key comparison |
|---|---|---|---|---|
| R1 C1a `run_all.sh` | C1A-03, C1A-04, C1A-09, C1A-33 | REPRODUCED-BYTE-IDENTICAL | 3.0 | 12/12 output hashes equal `data/lab/c1_virial/SHA256SUMS.txt`; 4/4 input hashes unchanged |
| R2 B2 `b2_run_all.sh` | B2-01…B2-05, B2-13, B2-15 | REPRODUCED-BYTE-IDENTICAL | 63.6 | 12/12 data files byte-identical; `b2_summary.txt` also identical (info) |
| R3 B1 TEST 1 | B1-01 | REPRODUCED-BYTE-IDENTICAL | 1.1 | `original.txt` byte-identical; equal to the C1a reference output (info) |
| R4 B4k step 1 | B4K-02, B4K-03 | REPRODUCED-WITHIN-TOLERANCE | 38.0 | 3/3 hashed files byte-identical; `summary.txt` identical except its `RUNTIME` line; batch A PASS; verdict UNCERTIFIED |
| R5 B4k step 2 | B4K-04 | REPRODUCED-WITHIN-TOLERANCE | 380.4 | verdict cells of 7/7 rows identical (7 × INDEX-ZERO-PROVEN); all other columns except `cert_seconds` identical |
| R6 B6d 2b solve `G_h32__two_37__two` | B6D-16, B6D-17 | REPRODUCED-WITHIN-TOLERANCE | 2.9 | 88/88 fields string-identical (`wall_s` excluded) |

- **NUMERICAL_OBSERVATION.** Total wall time was 489.0 s (cap 1800 s); the largest single command took 380.4 s (cap 540 s). No operational failure occurred.
- **NUMERICAL_OBSERVATION (information only).** In R5, the seven scratch `dgeev_*.txt` outputs differ in SHA-256 from `data/lab/b4k/step2/SHA256SUMS.txt`. The seven `k0_export_*.txt`, `synthetic_control.csv` and `checks.csv` are byte-identical. `bracket.csv` differs only in `seconds_lo` and `seconds_hi`. All `dgeev`-derived `results.csv` columns are identical at their printed precision. *(Revision r1: the r0 sentence "the differing digits cannot be located" was wrong; see the next item.)*
- **DERIVATION (revision r1, replaces the r0 B4S-14 derivation; review F1).** Premises: (i) the `dgeev_*.txt` files contain the wall-time lines `A_dgeev_s` and `AT_dgeev_s` (`research/track-b/B4k-krein-index/REPORT_STEP2.md` lines 289 and 308); (ii) post-hoc diagnostic `data/lab/d2_repro/rev1/diag_dgeev.txt` (`D2R8_REV=rev1 python3 -I data/lab/d2_repro/run_audit.py diag_dgeev`): the `floating_split` binary, built as `run_step2.sh` builds it, run twice on the confirmation-run export `k0_export_w300_r40.txt`, and the confirmation-run R5 output differ pairwise only on lines 8 (`A_dgeev_s`) and/or 20 (`AT_dgeev_s`); with those two lines removed all three files have the same SHA-256 `5c98c918…97e3`. Conclusion: the `dgeev` hash difference is expected from the wall-time lines alone. The committed reference eigenvalue lines cannot be compared directly because the files are not committed; the `dgeev`-derived `results.csv` columns are identical at their printed precision. This audit gives no evidence for or against B4S-14, and the r0 citation of B4S-14 is withdrawn.
- **NUMERICAL_OBSERVATION.** Coverage limits. R6 is a spot check of one of the 12 G_h32 stage-2b solves, not a reproduction of the B6D-16/B6D-17 verdicts. R5 does not regenerate the step-3a $h=0.1$ verdicts of B4K-06, so B4K-06 is a gap (G1).

### 3.1 Revision r1: timestamped confirmation run (review F3)

- **NUMERICAL_OBSERVATION.** The r0 per-item run records (`$LAB_SCRATCH/d2r8/runs.json`) were left in scratch and are not available in the revision workspace, so the r0 order "PREREG hash, then runs" cannot be audited from committed evidence. This is disclosed, not repaired.
- **NUMERICAL_OBSERVATION.** Instead, the same six frozen items, commands and rules were re-executed once as a confirmation run, `D2R8_REV=rev1 python3 -I data/lab/d2_repro/run_audit.py run <item>` (order R6, R3, R1, R4, R2, R5), then `… compare`. Each record checks the PREREG SHA-256 (`4b265697…5770`) at its start and refuses to run otherwise, and stores UTC start/end. Window: 2026-12-13T10:14:50Z to 10:23:27Z. Wall times: R6 3.4 s, R3 1.1 s, R1 2.9 s, R4 38.3 s, R2 63.5 s, R5 404.7 s; total 513.9 s, 1002.9 s cumulative with r0 (cap 1800 s wall-clock); largest command 404.7 s (cap 540 s). Verdicts: identical to r0 for all six items. Evidence: `data/lab/d2_repro/rev1/{runs.json,verdicts.csv,cmp_R1.txt…cmp_R6.txt,toolchain.txt}`; checker rule V3 and negative control NC9.
- **NUMERICAL_OBSERVATION.** A before/after SHA-256 manifest of all files under `data sim publication docs research benchmarks` (scratch excluded; 666 files) showed no committed file changed by the confirmation run; the only differences were the new files under `data/lab/d2_repro/rev1/`.
- **MODEL_ASSUMPTION (procedural).** The confirmation run is a second execution of the frozen preregistration; the verdicts of record stay those of r0 (`data/lab/d2_repro/verdicts.csv`). Had a confirmation verdict differed, it would have been reported as a discrepancy, not substituted. No item, command or rule changed. The driver gained the `D2R8_REV` mode, timestamps, the start-time PREREG check, the redacted `runs.json` export and the information-only `diag_dgeev` subcommand.
- **MODEL_ASSUMPTION (procedural, review F4).** Both caps are wall-clock caps. R5 runs up to 4 certification workers (`certify_step2.py`, `WORKERS = 4`), so its CPU time is larger than its wall time.

**Negative results.** None of the six items was NOT-REPRODUCED. "Reproduced" here means only that the committed command regenerates the committed output on this host and toolchain. It is not a check of the claims' correctness, and it does not raise any register status.

## 4. Reproduction gaps

**OPEN_QUESTION.** These were not re-run, and they are gaps, not failures:

- G1: B4k step 3a, the five $h=0.1$ settings (0.474,40), (0.30,40), (0.90,40), (0.70,40), (0.474,60) (`run_step3.sh`, 643 s); B4K-06, B4K-07, B4K-08. *(r1 correction, review F2: r0 said "four … settings" and tied B4K-06 to step 3b.)*
- G2: step 3b at (0.30/0.70/0.90, 0.1, 60) and the (0.474, 0.1, 60) bracket (`run_step3b.sh`, 700 s); B4K-09, B4K-10, B4K-11.
- G3: step 3c (runtime not extracted).
- G4: the B6d stage-2b ladder (summed command wall 164 s): bounded within the 540 s cap but not on the fixed list; a cheap follow-up target (B6D-16, B6D-17). *(r1 split, review F5.)*
- G5: the B4s spectra (`run_all.sh`, 11–13 min; not bit-reproducible by its own statement).
- G6: the B6c ladders behind B6C-12, the B1 TEST 2 controls, and every other draft-cited family not in §3.
- G7: the B6d stage-2c and stage-2d ladders (summed command wall 1366 s and 964 s; above the cap), including B6D-31.
- R6 and R3 were tested only with the committed `-O3` flags; string identity under other flags or compilers is not established (review F6).

See Section 10.4 of the technical report.

## 5. Report edits and checks

- `publication/2026-12/TECHNICAL_REPORT.md`: the Section 10 block between the new `D2-SECTION-10` markers, appended after Section 7's end marker, plus one header status line. Stripping both gives SHA-256 `7078522246f4385e19d7e6da910f28dd7a3b14c18228e888441d664cd89111b1`, the pre-task report, as checked by `check_section10.py` rule S0. `CLAIMS_REGISTER.md` and `POPULAR_SCIENCE_ARTICLE.md` were not touched; their hashes are pinned in `sim/lab/d2_report/value_map_section10.json`.
- `python3 -I sim/lab/d2_report/check_section10.py`: PASS (r1: 40 units, 0 failures; r0: 35 units; the chained `check_section3_b4k.py` passes on the reconstructed pre-task copy). r1 added rule V3 (confirmation-run records).
- `python3 -I sim/lab/d2_report/run_negative_controls_section10.py`: PASS. The unmodified report exits 0, and 9/9 mutations exit 1 (r1 added NC9: a confirmation-run record with a wrong PREREG hash; NC3 was retargeted to the reworded "wall-clock" line).
- **NUMERICAL_OBSERVATION (pre-existing, not caused by this task).** `check_section3.py`, `check_section4_c1a.py`, `check_section4_force_r6.py` and `check_section7.py` already fail on the reconstructed pre-task copy, because they pin the whole report and later tasks edited it. `check_section3_b4k.py` passed on the pre-task copy and fails on the new report only through its whole-file pin, so `check_section10.py` chains it on the reconstruction. None of these checkers was edited.
- Repository checks on the working tree, by summary line only:
  - make verify: `SUMMARY: 30 passed, 0 failed`.
  - make replay-check: `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`; boundary self-test 11/11 discriminating controls passed; the `--self-test-fail` control exited 1 as required.
  - stage0-verify: VERIFIED OK at both optimization levels.

  All three exited 0. These checks ran on the working tree, not on a clean checkout of a commit; the snapshot has no git metadata.

## 6. Model-assumptions register (audit scope only; no model is introduced)

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Not assessed; the audit re-executes code only | NOT APPLICABLE | this report §1 |
| Mathematical model | Classical M-FLS (radial single-soliton; axisymmetric two-body) as implemented in the cited scripts | `IMPOSED` (by the audited artifacts) | the artifacts' own registers |
| Discretization | As committed in each script (unchanged) | `COMPUTATIONAL` | `PREREG.md` P4 |
| Regulator / cutoff | As committed (boxes, outer cuts) | `COMPUTATIONAL` | idem |
| Boundary conditions | As committed (e.g. two-centre exterior condition in R6) | `COMPUTATIONAL` | idem |
| Other numerical choices | Apple clang 21.0.0, Python 3.14.8, Accelerate LAPACK with 1 thread, Darwin 25.6.0 arm64 | `COMPUTATIONAL` | `data/lab/d2_repro/toolchain.txt` |
| Excitation ladder X0–X5 | Not assessed; unchanged from the audited entries | NOT APPLICABLE | — |
| Geometric facets | Not assessed | NOT APPLICABLE | — |
| Result type | Re-execution (reproducibility) audit | — | — |
| Scope sentence (N3) | "These reproduction verdicts hold for the six committed commands on this host and toolchain at this snapshot; they say nothing about other commands, other hosts, the correctness of the claims, or the foundational hypothesis." | | |
