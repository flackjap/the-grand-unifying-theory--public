# B4k steps 3a/3b re-execution (t1219-d21a87) — preregistration (FROZEN before any re-run)

Frozen 2026-12-19 by lab task t1219-d21a87 (author: Claude, research-author role), before either runner was started and before any re-run output existed. Its SHA-256 is recorded in `PREREG.sha256.txt` next to this file and in `REPORT.md`. No item, rule, compared field or excluded field is added, dropped or re-ruled after any re-run output is seen. An operational failure is recorded as NOT-DETERMINED (operational).

## E0. Question and scope (N3)

Question: when the committed runners `sh sim/lab/b4k/run_step3.sh` (step 3a) and `sh sim/lab/b4k/run_step3b.sh` (step 3b) are re-executed unchanged from source on this host, each in its own scratch working copy, do they regenerate the committed binding outputs in `data/lab/b4k/step3/` and `data/lab/b4k/step3b/`?

MODEL_ASSUMPTION (scope): the re-run concerns only the classical M-FLS $l=0$ finite Dirichlet-box matrices at the committed settings, on this host and toolchain. A reproduction or non-reproduction is a statement about a committed command and its output. It says nothing about continuum or nonlinear stability, says nothing about the foundational Dynamic-Space Hypothesis, and does not change any review status. No new physics, parameter, grid or claim is introduced.

Success condition: each step receives exactly one verdict from E4, produced mechanically by `compare.py`, and the controls in E6 behave as stated. Failure conditions: any rule below changed after output is seen; any committed file modified (E5 manifest); a runner run concurrently with the other.

## E1. Execution rules

- Driver: `python3 -I sim/lab/b4k/reexec_step3ab_t1219-d21a87/run_step.py <step>`, `<step>` in `{3a, 3b}`, run from the repository root. It creates `$LAB_SCRATCH/reexec_t1219/wc_<step>/` holding copies of `sim/`, `data/lab/b4s/`, `data/lab/b4k/` (without the step's own output directory, so every output is regenerated; step 3b reads the committed `data/lab/b4k/step3/results.csv` as an input, exactly as when it was originally run) and `research/track-b/B4k-krein-index/`. Inside it, the driver runs `sh sim/lab/b4k/run_step3.sh` or `sh sim/lab/b4k/run_step3b.sh`, unchanged. `LAB_SCRATCH` and `TMPDIR` point inside the working copy. No `B4K3*` override variable is set. The runners set `VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1` themselves; nothing else is changed.
- Cap: 1200 s hard wall cap per runner (PREREG_STEP3/3B S6). The driver runs the runner in its own process group and kills the group at 1200 s. A killed run is NOT-DETERMINED (operational).
- Run order: 3a, then 3b, strictly sequentially. Each driver invocation is ONE background command; the author waits for its completion notification. No polling loop, no batch, no concurrency.
- Copied back to `data/lab/b4k/reexec_step3ab-t1219-d21a87/step<step>/`: `results.csv`, `checks.csv`, `summary.txt`, `bracket.csv`, (3b) `dual_tolerance.csv`, the runner's `SHA256SUMS.txt`, and the runner stdout (`runner_stdout.txt`). `runs.json` records UTC start and end, wall seconds, exit code, timeout flag and missing outputs. Export and dgeev files stay in scratch.

## E2. Compared files and binding fields

References are the committed files in `data/lab/b4k/step3/` (3a) and `data/lab/b4k/step3b/` (3b). "String-identical" means byte-equal cell text after CSV parsing (Python `csv` module) or byte-equal line text.

**B1 results.csv.** Same header, same number of rows, same row order. Per row, binding cells (string-identical): key cells `omega`, `r_max`, `h`, `N`, `setting_no`; the verdict/status/certification cells `status`, `verdict`, `P_certified`; the rule cells `rule_a`, `rule_a_prime`, `rule_b`, `rule_c_stored_vs_expected`, `rule_c_stored_vs_this_dgeev`; and `failed_binding_checks`.

**B2 summary.txt.** Binding lines (matched by prefix, compared string-identical after the masks stated here):
- the line beginning `PREREG_STEP3 SHA256` (3a) / `PREREG_STEP3B SHA256` (3b). A `CHANGED` line is itself a finding and a binding mismatch;
- every line beginning `GATE ` (3a: G1, G2 export SHA, G2 regression; 3b: synthetic control, G1, G2 export SHA, G2 regression, export reproduction). Mask: in the 3b line beginning `GATE export reproduction`, only the part before ` ; dgeev file SHA256` is binding (the step-3b re-export SHA-256 identity); the dgeev-file-hash remainder is information only (E3);
- the 3b line beginning `GATES G1/G2 done`, with the elapsed-time number in `at elapsed <n> s` masked;
- the line beginning `VERDICT TALLY`;
- every line whose text after leading spaces begins `RULE ` (rule (a) binding tally, (a') secondary, (b), (c) lines, including the indented 3a `RULE (b)` sub-lines);
- the line beginning `PENCIL SELF-TEST` (both lines; tooling-control gates).
The same set of binding lines must be present, in the same order.

**B3 checks.csv.** Same header, same number of rows, same row order. Per row, binding cells: `setting`, `omega`, `h`, `r_max`, `check`, `tolerance`, `result`, `role`. The `value` cell is information only (it holds floating diagnostics, including dgeev magnitudes).

**B4 bracket.csv.** Same header, same number of rows, same row order. Per row, binding cells: `setting`, `omega`, `r_max`, `N`, `n_K0fl`, `kind`, `lam_lo`, `lam_hi` (the exact bracket end points), `n_neg_lo`, `n_neg_hi`, `signdetQ_lo`, `signdetQ_hi`, `certified`; for 3b additionally `h`.

**B5 dual_tolerance.csv (3b only).** Same header, rows, order. Binding cells: `step`, `omega`, `h`, `r_max`, `N`, `verdict`, `holds_step1_rule`, `holds_prospective_rule`, `reading`, `minK3_step1_rule`, `n_K0fl`, `rule_a`, `stored_type`, `stored_n_neg_K`.

## E3. Excluded timing fields and information-only fields

Excluded (wall-time content; never compared for the verdict, enumerated here before any run):
- results.csv `cert_seconds`;
- bracket.csv `seconds_lo`, `seconds_hi`; (3b) `decision` (outcome of a wall-time projection gate);
- summary.txt lines beginning `PILOT ` (3a; pilot wall time, decision time, projection), `CERTIFY phase elapsed`, `RUNTIME `; the trailing `; cert wall <x> s` segment of each `PRESTATED OUTCOME` line; the `seconds <a>/<b>` segment of the 3b `BRACKET` line; the elapsed number in the 3b `GATES G1/G2 done` line;
- the runner's `SHA256SUMS.txt` hashes of `summary.txt` and of the dgeev scratch files (which contain wall-time lines; U10-6 precedent); export-file hashes in it are compared for information.

Information only (compared and every difference listed, but never binding): all other results.csv cells, including the dgeev-derived cells `dgeev_A_z0_re`, `dgeev_A_z0_im`, `dgeev_A_z1_re`, `dgeev_A_z1_im`, `dgeev_A_third_abs`, `obs_type_A`, `obs_mag_A`, `mag_ratio`, `n_posreal_A`, `max_re_A`, `obs_type_AT`, `n_posreal_AT`, `AT_vs_A`, `stored_max_re`, `prestated_outcome`; checks.csv `value`; bracket.csv `pred_mag`, `dgeev_mag`, `dgeev_outside_certified_interval` / `dgeev_type` / `dgeev_inside_certified_interval`, `statement`; dual_tolerance.csv `minK_delta`, `minK_tol_prosp`, `obs_type_A`, `minK2_run`, `minK2_stored`; all other summary.txt lines (SETTING, CONSISTENCY, FLOATING, PRESTATED OUTCOME without its wall segment, DIAG, BRACKET lines, header lines), compared after the E3 masks.

Rule for dgeev-derived cells (task requirement): every dgeev-derived results.csv cell listed above that differs from the committed value is listed explicitly with both values in `cmp_<step>.txt` and in the report, whichever way it goes, and the report states whether any binding tally (rule (a) FAIL/PASS, verdict tally) changed.

## E4. Verdict categories (same as `data/lab/d2_repro/PREREG.md` P3)

Per step, evaluated in this order:
1. NOT-DETERMINED (operational): the runner was killed at the cap, exited nonzero, or any of the E1 output files is missing. Never evidence against a claim (in particular never against B4K-06…B4K-11).
2. REPRODUCED-BYTE-IDENTICAL: every compared file (results.csv, checks.csv, summary.txt, bracket.csv, and for 3b dual_tolerance.csv) is byte-identical to the committed reference (SHA-256 equal).
3. REPRODUCED-WITHIN-TOLERANCE: not every compared file is byte-identical, but every binding field of E2 is identical under its rule.
4. NOT-REPRODUCED: the runner completed (exit 0, within the cap, all outputs present) and at least one binding field of E2 differs.

Expected a priori (stated, not used by the rules): byte identity of results.csv and summary.txt is essentially impossible because they contain wall times, so the best attainable verdict is WITHIN-TOLERANCE. The comparison additionally reports, for information, whether each file is identical outside the E3 excluded fields.

## E5. Integrity manifest

Before the first run and after the last run, `sh sim/lab/b4k/reexec_step3ab_t1219-d21a87/manifest.sh <out>` records SHA-256 of every file in `data/lab/b4k/step3/`, `data/lab/b4k/step3b/`, `sim/lab/b4k/*.py`, `sim/lab/b4k/*.sh`, `sim/lab/b4k/*.cpp`, `research/track-b/B4k-krein-index/PREREG_STEP3.md`, `PREREG_STEP3B.md`, and every file in `data/lab/b4s/`. The two manifests must be identical.

## E6. Comparison script and controls

- `python3 -I sim/lab/b4k/reexec_step3ab_t1219-d21a87/compare.py <step> <ref_dir> <rerun_dir> [runs.json]` prints the field-by-field log and the verdict; it writes nothing. Its output for the two steps is saved as `cmp_3a.txt`, `cmp_3b.txt`, and the verdicts as `verdicts.csv`.
- `python3 -I sim/lab/b4k/reexec_step3ab_t1219-d21a87/controls.py` runs on scratch copies only and writes `controls.log`:
  - positive controls: each committed reference compared with itself must give REPRODUCED-BYTE-IDENTICAL;
  - negative controls (each must be rejected, i.e. must NOT give a REPRODUCED verdict): (i) one flipped verdict cell (`INDEX-ZERO-PROVEN` to `INDEX-MISMATCH`); (ii) one flipped rule (a) cell (`FAIL` to `PASS` or the reverse); (iii) one bracket end point (`lam_hi`) altered in its last digit; (iv) one gate line altered (`-> PASS` to `-> FAIL` in GATE G1); also (v) a `RULE (a) binding` tally altered; (vi) a missing output file (must give NOT-DETERMINED); and (vii) a timing-only change (the `RUNTIME` line and one `cert_seconds` cell) which must be ACCEPTED as WITHIN-TOLERANCE (checks that excluded fields are really excluded). Each control is applied to both steps where the field exists.
- The comparison script and controls may be written or debugged after this file is sealed, but they must implement E2–E4 as written; the rules here are not changed.
