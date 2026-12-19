# B4k steps 3a and 3b: preregistered re-execution (task t1219-d21a87)

Author: Claude (research-author role), 2026-12-19, revision 1 (continuation of the partial first attempt; addresses review findings F1–F6). Timing note: this revision's structured result was forced at about 12:12Z, while step 3b was running, and it reported 3b as not determined. The step-3b run then finished (12:22:56Z). After that, `finalize.sh` and the three make checks were run without changing any rule, and §4.2–§6 below were written. Where they differ from the earlier structured result, §4.2–§6 supersede it. Same-provider work. It has not been cross-provider reviewed. This report does not edit the technical-report drafts or the claim register. Mapping the result into report Section 10 (gaps G1, G2) is a separate later task.

**Scope sentence (N3).** Every result in this report holds for the committed B4k step-3a and step-3b commands (classical M-FLS, $l=0$, finite Dirichlet-box matrices at $h=0.1$, $r_{\max}\in\{40,60\}$, the committed B4s background inputs), re-executed unchanged on this host and toolchain. It is a statement about whether a committed command regenerates its committed output. It is not a statement about continuum or nonlinear stability, it does not change any review status, and it says nothing about the foundational Dynamic-Space Hypothesis.

**Result.** NUMERICAL_OBSERVATION (source: `data/lab/b4k/reexec_step3ab-t1219-d21a87/verdicts.csv`; scope: as in the scope sentence):
- Step 3a: **REPRODUCED-WITHIN-TOLERANCE**.
- Step 3b: **REPRODUCED-WITHIN-TOLERANCE**.
- Binding mismatches: 0 in each step.
- dgeev-derived results.csv cells that differ: 0.
- No binding tally changed.

This closes the *execution* part of gaps G1 and G2 on this host. It is not a review-status change, and it is not a continuum or stability result.

Labelling convention: each paragraph or bullet carries one classification label and a scope in parentheses. Lines that only give a file path or a command are pointers to evidence, not claims.

## 1. Question, success and failure conditions (fixed before any run)

OPEN_QUESTION (as posed; scope: the two committed runners on this host): when `sh sim/lab/b4k/run_step3.sh` and `sh sim/lab/b4k/run_step3b.sh` are re-executed from source, each in its own scratch working copy, do they regenerate the committed binding outputs in `data/lab/b4k/step3/` and `data/lab/b4k/step3b/`? Those outputs are the 8 INDEX-ZERO-PROVEN verdicts at $h=0.1$, the binding floating-pair rule (a) tallies (3a: FAIL=4, PASS=1; 3b: FAIL=1, PASS=2), the gate results and the exact bracket end points. They underlie register entries B4K-06…B4K-11, which the technical-report draft lists as reproduction gaps G1 and G2.

NUMERICAL_OBSERVATION (command: `shasum -a 256 research/track-b/B4k-krein-index/reexec-step3ab-t1219-d21a87/PREREG.md`; scope: this task's procedure): the preregistration [`PREREG.md`](PREREG.md) fixes the items, commands, compared files, binding fields, excluded timing fields, the 1200 s cap, the run order and the verdict rules. Its SHA-256 is `02f5cc1d1e97b301fd619ffb450c03e79cdd173d17f441ad485520fb8c4f9ffe`, recorded in [`PREREG.sha256.txt`](PREREG.sha256.txt). The hash was recomputed and matched before step 3b was started (12:11Z) and again at the end of this revision. The seal time 2026-12-19T11:48:55Z is self-attested. It precedes the step-3a start at 11:49:01Z recorded in `runs.json`.

MODEL_ASSUMPTION (scope: this task's procedure): success means each step gets exactly one verdict from the preregistered categories, derived mechanically by `compare.py`; the positive controls pass; the negative controls are rejected; and the before/after integrity manifests are identical. Failure means any of the following: a runner started before sealing; a rule changed after output was seen; a committed file modified; the runners run concurrently; a runner over its cap without being recorded as operational.

## 2. Method (as executed)

MODEL_ASSUMPTION (scope: this task): the committed runners, certify scripts, C++ sources, the frozen PREREG_STEP3/PREREG_STEP3B files and the `data/lab/b4s/` inputs are used unmodified. Each runner checks its own frozen preregistration SHA-256.

- CONDITIONAL_CONSTRUCTION (scope: tooling of this task; holds if the driver code is as committed): the driver is `sim/lab/b4k/reexec_step3ab_t1219-d21a87/run_step.py <step>`. It builds a fresh working copy `$LAB_SCRATCH/reexec_t1219/wc_<step>/` containing `sim/`, `data/lab/b4s/`, `data/lab/b4k/` (without the step's own output directory) and `research/track-b/B4k-krein-index/`. It runs the committed runner there with `LAB_SCRATCH` and `TMPDIR` inside the copy, in its own process group, with a hard kill at 1200 s. It then copies the regenerated outputs and the runner stdout back and records the run in `runs.json`.
- NUMERICAL_OBSERVATION (source: `runs.json`; scope: this task's execution record): step 3a ran first (first invocation, 11:49:01Z–11:58:36Z). Step 3b ran in this revision as one background command (`run_step.py 3b`, 1200 s cap), from 12:11:10Z to 12:22:56Z. It started 12.6 minutes after 3a had ended, so the two runners never ran concurrently. The author waited for its completion notification, and there were no polling loops.
- CONDITIONAL_CONSTRUCTION (scope: tooling of this task): `compare.py` implements PREREG E2–E4. `controls.py` implements E6 on scratch copies. `finalize.sh` writes `cmp_3a.txt`, `cmp_3b.txt`, `verdicts.csv`, `controls.log`, the after-manifest and `SHA256SUMS.txt`. `manifest.sh` writes the integrity manifests (E5).
- NUMERICAL_OBSERVATION (commands: `sh sim/lab/b4k/reexec_step3ab_t1219-d21a87/finalize.sh`, `make verify`, `make replay-check`, `make stage0-verify`; scope: this task's procedure on this working tree): `finalize.sh` ran after step 3b had ended (12:22:56Z). The three make checks ran after that (finished 12:28Z). Results are in §5 and §6.

## 3. History of the attempt (superseded interim status)

NUMERICAL_OBSERVATION (scope: the execution history of this task; self-attested): the first invocation sealed the preregistration, wrote the before-manifest, ran the controls and started step 3a. It was forced to submit at 11:51:26Z, while step 3a was still certifying. At that point the report said that neither step had a verdict. That interim status is **superseded** by §4. After the forced submission, step 3a finished (11:58:36Z) and its preregistered comparison was run with no rule change. Step 3b, `finalize.sh` and the make checks were not reached in the first invocation. This revision performs them.

## 4. Results

### 4.1 Step 3a (gap G1)

NUMERICAL_OBSERVATION (command: `python3 -I sim/lab/b4k/reexec_step3ab_t1219-d21a87/compare.py 3a data/lab/b4k/step3 data/lab/b4k/reexec_step3ab-t1219-d21a87/step3a data/lab/b4k/reexec_step3ab-t1219-d21a87/runs.json` → `cmp_3a.txt`; scope: the committed step-3a command on this host and toolchain, one re-run; a command-reproduction statement only):

- **Step 3a verdict: REPRODUCED-WITHIN-TOLERANCE.** Run record: start 11:49:01Z, end 11:58:36Z, wall time 574.4 s, exit 0, not killed, no outputs missing. Binding mismatches: 0, over results.csv, checks.csv, bracket.csv and the 14 binding summary.txt lines.
- What reproduced: all 5 step-3a verdicts are INDEX-ZERO-PROVEN, and all 5 rows are at $h=0.1$ (four at $r_{\max}=40$ with $\omega\in\{0.3,0.474,0.7,0.9\}$, one at $r_{\max}=60$ with $\omega=0.474$). The RULE (a) binding tally is FAIL=4, PASS=1. The G1 and G2 gate lines match. All four bracket rows match string-identically, including the exact end points `lam_lo` and `lam_hi`.
- `checks.csv` is byte-identical to the committed file. `results.csv`, `bracket.csv` and `summary.txt` differ only in preregistered excluded timing fields: `cert_seconds`, `seconds_lo`/`seconds_hi`, and the PILOT, CERTIFY-elapsed and RUNTIME lines. Information-only cells and lines that differ: 0.
- dgeev-derived results.csv cells that differ from the committed value: **0**. This includes `obs_type_A`, `obs_type_AT` and `AT_vs_A`. No binding tally changed. On this run, the rounding-sensitive dgeev(A^T)-vs-dgeev(A) type differences recorded in the committed summary reproduced exactly.

NUMERICAL_OBSERVATION (source: review `.lab/REVIEW.json`, reviewer's own scratch re-run of step 3a, 605.5 s, exit 0; scope: same host and toolchain, same-provider fresh session): an independent second execution of step 3a by the reviewer also gave REPRODUCED-WITHIN-TOLERANCE, with 0 binding, information-only or dgeev differences. That run's outputs are not committed here. It is cited only as the reviewer's report.

### 4.2 Step 3b (gap G2)

NUMERICAL_OBSERVATION (command: `python3 -I sim/lab/b4k/reexec_step3ab_t1219-d21a87/compare.py 3b data/lab/b4k/step3b data/lab/b4k/reexec_step3ab-t1219-d21a87/step3b data/lab/b4k/reexec_step3ab-t1219-d21a87/runs.json`, run by `finalize.sh` → `cmp_3b.txt`; scope: the committed step-3b command on this host and toolchain, one re-run; a command-reproduction statement only):

- **Step 3b verdict: REPRODUCED-WITHIN-TOLERANCE.** Run record: start 12:11:10Z, end 12:22:56Z, wall time 705.7 s (committed run: 700 s), exit 0, not killed, no outputs missing. The run printed `PREREG_STEP3B SHA256 … UNCHANGED`. Binding mismatches: 0, over results.csv, checks.csv, bracket.csv, dual_tolerance.csv and the 15 binding summary.txt lines.
- What reproduced:
  - VERDICT TALLY: INDEX-ZERO-PROVEN=3, INDEX-MISMATCH=0, UNCERTIFIED=0. The three rows are $\omega\in\{0.3,0.7,0.9\}$, $h=0.1$, $r_{\max}=60$, $N=599$.
  - RULE (a) binding: FAIL=1, PASS=2. The (a′), (b) and (c) lines also match.
  - All five gates match: the synthetic control, G1, the G2 export SHA, the G2 regression, and the export-reproduction SHA-256 identity of the re-export at (0.474, 0.1, 60).
  - The bracket row at (0.474, 0.1, 60) matches string-identically, including `lam_lo` and `lam_hi` (summary: $[6.126356\times10^{-8}, 6.251503\times10^{-8}]$).
- `dual_tolerance.csv` is byte-identical. `results.csv`, `bracket.csv` and `summary.txt` differ only in preregistered excluded timing fields: `cert_seconds` in rows 1–3, `seconds_lo`/`seconds_hi`, and the CERTIFY-elapsed and RUNTIME lines. The bracket `decision` cell is excluded, but it was identical anyway.
- `checks.csv` is not byte-identical because of one information-only `value` cell (row 109, check REPRO). It is the SHA-256 of the dgeev scratch file: committed `bd60f38d…`, re-run `d3d36610…`. PREREG E3 classes this hash as information only because the dgeev file contains wall-time lines (U10-6 precedent). The committed step-3b run likewise recorded its dgeev-file hash as differing from step 3a's (`DIFFER (secondary)`). No other information-only cell or line differs.

NUMERICAL_OBSERVATION (source: `compare.py` lines 75–76 and `cmp_3b.txt`; scope: comparison tooling of this task): there is a tooling deviation, disclosed here. For the summary line `GATE export reproduction`, `compare.py` drops the dgeev-file-hash remainder instead of comparing and listing it as PREREG E3 requires. The tool is NOT changed after seeing output. The omitted difference is listed here by hand from the two summary files:
- committed: `dgeev file SHA256 bd60f38df564a2b8 vs step-3a fa36d167c6766e72 -> DIFFER (secondary)`;
- re-run: `dgeev file SHA256 d3d36610c9eaa6fd vs step-3a fa36d167c6766e72 -> DIFFER (secondary)`.

It is the same quantity as checks.csv row 109 and is not binding, so the verdict is unaffected.

### 4.3 dgeev-derived cells (task requirement)

NUMERICAL_OBSERVATION (source: `cmp_3a.txt`; scope: step 3a, one re-run): in step 3a, 0 dgeev-derived cells differ from the committed values.

NUMERICAL_OBSERVATION (source: `cmp_3b.txt`, "dgeev-derived results.csv cells that differ from the committed value: 0"; scope: step 3b, one re-run): in step 3b, 0 dgeev-derived results.csv cells differ. This covers the `dgeev_A_*` eigenvalue cells, `obs_type_A`, `obs_type_AT` and `AT_vs_A`.

Consequently, no binding tally changed in either step. The rule (a) tallies stay 3a FAIL=4/PASS=1 and 3b FAIL=1/PASS=2, and the verdict tallies stay INDEX-ZERO-PROVEN 5 + 3 = 8.

HYPOTHESIS (scope: this host): the only dgeev-related differences are the scratch-file hashes (§4.2). Since the dgeev cells themselves agree, those hashes probably differ only because the scratch files contain wall-time lines. This was not checked by diffing the scratch files.

OPEN_QUESTION (scope: other hosts/toolchains): two same-host 3a runs and one 3b run do not establish whether the rounding-sensitive dgeev types are robust across hosts or LAPACK builds.

## 5. Controls and integrity

NUMERICAL_OBSERVATION (command: `python3 -I sim/lab/b4k/reexec_step3ab_t1219-d21a87/controls.py`, first invocation, exit 0; scope: comparison tooling only): all 18 controls behaved as preregistered, and the reviewer re-ran them with the same 18/18 result.
- Self-comparison gave BYTE-IDENTICAL.
- A flipped verdict, a flipped rule (a) cell, a `lam_hi` last-digit change, an altered GATE G1 line and an altered RULE (a) tally each gave NOT-REPRODUCED.
- A missing file gave NOT-DETERMINED.
- A timing-only change gave WITHIN-TOLERANCE.

NUMERICAL_OBSERVATION (command: `sh sim/lab/b4k/reexec_step3ab_t1219-d21a87/manifest.sh $LAB_SCRATCH/manifest_pre3b.txt`, then `cmp` with `manifest_before.txt`, at 12:11Z; scope: the E5 files): just before 3b started, the 37-file manifest was identical to the before-manifest.

NUMERICAL_OBSERVATION (command: `sh sim/lab/b4k/reexec_step3ab_t1219-d21a87/finalize.sh`, exit 0, after the 3b run; scope: E5 files and comparison tooling):
- `controls.log` ends `CONTROLS: ALL AS EXPECTED` (18/18; controls exit 0).
- `manifest_check.txt` reads `MANIFEST before/after: IDENTICAL (37 files)`, so no committed file under `data/lab/b4k/step3/`, `data/lab/b4k/step3b/`, `sim/lab/b4k/*.py|*.sh|*.cpp`, PREREG_STEP3/3B or `data/lab/b4s/` changed.
- `verdicts.csv`: 3a REPRODUCED-WITHIN-TOLERANCE, 3b REPRODUCED-WITHIN-TOLERANCE.
- `SHA256SUMS.txt` covers the output directory.

## 6. Repository checks

NUMERICAL_OBSERVATION (commands as listed, run after both runners and `finalize.sh`, all exit 0; scope: repository regression checks on this working tree, which is not a git checkout):
- make verify: `SUMMARY: 30 passed, 0 failed`
- make replay-check: `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`; the discriminating self-test-fail control was rejected as required (1/82 failed under corruption)
- make stage0-verify: VERIFIED OK, both optimization levels

## 7. Operational notes

- NUMERICAL_OBSERVATION (source: `step3a/runner_stdout.txt`; scope: this host's sandboxed compile step): during compilation, the runner stdout shows `xcrun: error: couldn't create cache file …` lines. They come from the sandbox and are not caused by `TMPDIR`. The build and the synthetic control proceeded anyway (batch A PASS), and the re-run printed `PREREG_STEP3 SHA256 … UNCHANGED`, GATE G1 PASS and G2 PASS. The warning has no effect on any compared output, since all binding fields reproduced.
- NUMERICAL_OBSERVATION (scope: this task's tooling history; self-attested): after the seal, `controls.py` gained `sys.dont_write_bytecode = True`, so it writes no `__pycache__` into `sim/`. PREREG E6 explicitly allows post-seal debugging of the tooling. No rule, compared field or excluded field changed.
- NUMERICAL_OBSERVATION (scope: governance of this task; self-reported in the first invocation, for owner adjudication): **write outside scope_paths.** In the first invocation, a stray command `sh manifest.sh /tmp/x` wrote one manifest file (SHA-256 hashes of committed files only) to `/tmp/x`. That location is outside the workspace, outside `scope_paths` and outside the sanctioned `$LAB_SCRATCH`. The file is not part of the patch and carries no evidence. The content is harmless, but formally the write matches the task failure criterion "Writes outside scope_paths". The owner should adjudicate it. In this revision, all intermediate writes went to `$LAB_SCRATCH` only.
- MODEL_ASSUMPTION (scope: PREREG E3 as sealed; responds to review F6): E3 excludes the whole 3a `PILOT` line, including its GO/NO-GO word, as a wall-time field, and likewise the 3b bracket.csv `decision` cell. A flip of that decision would therefore not be caught by itself as a binding mismatch. It would show up indirectly in binding fields, since a NO-GO changes which settings are certified (`status`, `verdict` and `P_certified` cells, and the VERDICT TALLY line). In the step-3a re-run the decision word was unchanged (GO), as shown in `cmp_3a.txt`.

## 8. Model-assumptions register (neutrality standard §3)

### Model assumptions register — B4k steps 3a/3b re-execution (`sim/lab/b4k/run_step3.sh`, `run_step3b.sh`; this report)
| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Not assessed here. The re-run concerns a committed computation on the classical two-field M-FLS model; no ontological claim is made or tested. | NOT APPLICABLE (to this re-execution) | PREREG E0 |
| Mathematical model | Linearized $l=0$ Krein/pencil matrices $K$, $G$ of the M-FLS soliton (step-1/2 export), as committed | `IMPOSED` (in the committed B4k model); unchanged here | `sim/lab/b4k/export_k0.cpp`, PREREG_STEP3/3B |
| Discretization | Finite-difference radial grid, $h=0.1$, $N=399$ ($r_{\max}=40$) or $N=599$ ($r_{\max}=60$) | `COMPUTATIONAL` | committed `results.csv` |
| Regulator / cutoff | Finite box $r_{\max}\in\{40,60\}$ | `COMPUTATIONAL` | idem |
| Boundary conditions | Dirichlet at $r_{\max}$ | `COMPUTATIONAL` | idem |
| Other numerical choices | Exact rational (Bareiss) inertia certification; LAPACK `dgeev` (Accelerate, single-threaded) for the floating-pair diagnostic and rule (a); compiler Apple clang 21.0.0, `-O2`; Python 3.14.8; Apple M2 | `COMPUTATIONAL` | `toolchain.txt`; runners |
| Excitation ladder X0–X5 | X0: stationary spherically symmetric soliton background ($l=0$ sector) imposed · X1: background taken from committed B4s inputs, not re-established here · X2: NOT ESTABLISHED IN THIS WORK · X3: this task re-checks only a finite-matrix index certificate; it is NOT a stability result · X4, X5: NOT APPLICABLE / NOT ESTABLISHED | mixed | PREREG E0 |
| Geometric facets | dimensionality: 3D reduced to radial, `IMPOSED` · topology: ball with Dirichlet boundary, `COMPUTATIONAL` · background metric: flat, `IMPOSED` (inherited from the M-FLS model) · effective metric: not assessed | mixed | |
| Result type | Reproduction audit of a committed computation (neither existence, stability nor formation) | | |
| Scope sentence (N3) | "This result holds for the committed B4k step-3a/3b commands (M-FLS, $l=0$, $h=0.1$, finite Dirichlet boxes) re-executed unchanged on this host and toolchain; it is a statement about command reproduction only." | | |

## 9. Commands (from the repository root)

```sh
shasum -a 256 research/track-b/B4k-krein-index/reexec-step3ab-t1219-d21a87/PREREG.md       # seal check
sh sim/lab/b4k/reexec_step3ab_t1219-d21a87/manifest.sh data/lab/b4k/reexec_step3ab-t1219-d21a87/manifest_before.txt
python3 -I sim/lab/b4k/reexec_step3ab_t1219-d21a87/run_step.py 3a    # one background command, 1200 s cap
python3 -I sim/lab/b4k/reexec_step3ab_t1219-d21a87/run_step.py 3b    # one background command, after 3a finished
sh sim/lab/b4k/reexec_step3ab_t1219-d21a87/finalize.sh               # cmp_3a/3b, verdicts.csv, controls.log, manifest_after, SHA256SUMS
make verify ; make replay-check ; make stage0-verify
```
