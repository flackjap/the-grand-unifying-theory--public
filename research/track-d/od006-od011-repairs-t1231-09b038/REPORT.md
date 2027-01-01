# REPORT — OD-006 LF-normalized stage-2b manifest and OD-011 dated C33 control repair (task t1231-09b038)

Repair date: 2026-12-31 (as named by the task; the workspace clock read 2027-01-01 07:05 UTC when the preregistration was hashed).
Preregistration: [`PREREG.md`](PREREG.md), SHA-256 `6c36d25750cf396e062c78205f481a5bc9e3b93ae89c5e8c8f19196896eb9f48` ([`PREREG.sha256.txt`](PREREG.sha256.txt)), hashed before the first classification run and not edited afterwards.

**Scope (N3), applies to everything below.** Part A is file-integrity provenance only: it says nothing about solver correctness, physical convergence or reproduction of any B6d result, and it does not change any B6d verdict, governance finding or register entry. Part B is about whether one negative control of the article checker `sim/lab/d3_article/check_article.py` discriminates. It says nothing about the truth of any article statement. No register, article, technical-report or REFERENCES.md text was edited. No claim status was promoted or relabelled. No physical model is introduced or assessed, so the §3 model-assumptions register is not applicable (every layer would read NOT APPLICABLE).

Labels: **NO** = NUMERICAL_OBSERVATION (the command that produces it is given), **DER** = DERIVATION (premises given), **HYP** = HYPOTHESIS, **OQ** = OPEN_QUESTION, **EST** = ESTABLISHED.

Commands (run from the repository root, Python 3.14.8):

```
python3 -I sim/lab/od006_od011_repairs-t1231-09b038/classify_stage2b.py          # (A1)
python3 -I sim/lab/od006_od011_repairs-t1231-09b038/run_lf_negative_controls.py  # (A2) also runs check_lf_manifest.py on the committed tree
python3 -I sim/lab/od006_od011_repairs-t1231-09b038/check_lf_manifest.py         # (A3)
python3 -I sim/lab/od006_od011_repairs-t1231-09b038/run_controls_c33_successor.py # (B1)
```

## Part A — OD-006 option A

| # | Statement | Label |
|---|---|---|
| A-1 | All 14 entries of `data/lab/b6d/stage2b/SHA256SUMS.txt` (SHA-256 `0283163182e9…4b45c98`) were classified. 7 are **RAW-MATCH**: `summary.txt`, `posthoc.txt`, and the five repo-relative sources/PREREG. 7 are **LINE-ENDING-ONLY**: `gate.csv`, `control.csv`, `pilot.csv`, `ladder.csv`, `verdict.csv`, `drift.csv`, `timing.csv`. 0 are **OTHER-DISCREPANCY**. Per-entry committed hash, manifest hash, CR/LF counts and CRLF-transform hash are in [`classification.csv`](../../../data/lab/b6d/stage2b_lf_manifest-t1231-09b038/classification.csv). | NO (A1) |
| A-2 | Every one of the 14 files has 0 CR bytes in the workspace. For each LINE-ENDING-ONLY file, the SHA-256 of `bytes.replace(LF, CRLF)` equals the manifest hash exactly. | NO (A1) |
| A-3 | The stop rule was not hit. The additive manifest [`SHA256SUMS_LF.txt`](../../../data/lab/b6d/stage2b_lf_manifest-t1231-09b038/SHA256SUMS_LF.txt) (SHA-256 `56012868e9ee…40bd9`) was written beside the untouched original. Its header gives the date 2026-12-31, the source path, the source SHA-256, the normalization rule, the path rule and the scope. | NO (A1) |
| A-4 | `check_lf_manifest.py` (SHA-256 `44ba0ad348d4d654d5aecb7ea267a39b41a7af774b6b6d8ce177018a58887fcd`, listed in `input_hashes.txt`) passes on the committed tree: `RESULT: PASS (0 failures)`, exit 0 ([`lf_check.log`](../../../data/lab/od006_od011_repairs-t1231-09b038/lf_check.log)). | NO (A2, A3) |
| A-5 | Controls on scratch copies ([`lf_negative_controls.log`](../../../data/lab/od006_od011_repairs-t1231-09b038/lf_negative_controls.log)). PA0s (unmodified copy): PASS. NA1 (one flipped byte in `pilot.csv`): FAIL at checks 4, 5, 6. NA2 (stray CR in `control.csv`): FAIL at checks 3–6. NA3 (mixed endings in `gate.csv`, 6 CRLF among 12 LF): FAIL at checks 3–6. NA4a (one hex digit changed in the original manifest copy): FAIL at checks 1 and 5. NA4b (one hex digit changed in the LF manifest copy): FAIL at checks 4 and 6. All outcomes were as preregistered. | NO (A2) |
| A-6 | The original manifest and the 14 files are byte-identical before and after all Part A and Part B runs (24 input files hashed, comparison `IDENTICAL`; [`input_hashes.txt`](../../../data/lab/od006_od011_repairs-t1231-09b038/input_hashes.txt)). The hashes of the 14 files recorded in `classification.csv` at classification time equal the "before" hashes. | NO (shasum -a 256, recorded in `input_hashes.txt`) |
| A-7 | The seven LINE-ENDING-ONLY files are exactly the seven CSVs. `run_stage2b.py` writes them with `csv.writer` on files opened with `newline=""` (lines 61–62, 181–182, 207–208), and Python's default `csv.excel.lineterminator` is `'\r\n'` (observed: `python3 -I -c "import csv; print(repr(csv.excel.lineterminator))"` → `'\r\n'`). Premises: the manifest was computed on the freshly written files; Python documents `Dialect.lineterminator` with default `'\r\n'` (Python Standard Library docs, `csv` module, "Dialects and Formatting Parameters", not retrieved in this session). Conclusion: the CSVs had CRLF bytes when they were hashed. | DER (premises stated) |
| A-8 | The LF bytes in the workspace come from line-ending normalization between generation and the committed snapshot (for example git text normalization). The mechanism cannot be seen in this snapshot: it is not a git repository and has no `.gitattributes`. | HYP |
| A-9 | Whether a checkout on another platform or with other git settings (for example `core.autocrlf=true` on Windows) would produce CRLF working-tree bytes, which would make `check_lf_manifest.py` fail (check 3) while the original manifest would match again. | OQ |
| A-10 | This result establishes that the committed stage-2b files differ from their manifest only by CRLF→LF normalization. It does not establish that the B6d solver is correct, that any stage-2b number is reproducible, or that any B6d verdict holds. | DER (premise: the checks compare bytes only) |

## Part B — OD-011 dated C33 repair

Synthetic key `SynthOD011Ctl`. Its row sits in **scratch copies** of REFERENCES.md only, placed directly after the last table row. Verified cell: `**Record only**, 2026-12-31 synthetic OD-011 control row, not a reference`. The checker rule is unchanged, and so is the original C33 expected text `Content checked`.

| # | Statement | Label |
|---|---|---|
| B-1 | **before**: the original `run_controls.py`, imported as a module with its `CONTROLS` and `main()` unmodified (only `OUT` and `SCRATCH` redirected), gives: baseline exit 0; 52 controls, 51 `REJECTED (ok)`; C33 `exit 0, expected failure ABSENT, 0 FAIL lines -> NOT DISCRIMINATING`; final line `ALL CONTROLS REJECTED: NO` ([`c33_before.txt`](../../../data/lab/od006_od011_repairs-t1231-09b038/c33_before.txt)). This reproduces the recorded state at the verdict level. | NO (B1) |
| B-2 | **Failed preregistered prediction.** The "before" output is **not** byte-identical to the recorded `data/lab/d3_article/controls.txt` (SHA-256 `77dec9de…` vs `9ab42094…`). The four differing lines are in [`c33_before_vs_recorded.diff`](../../../data/lab/od006_od011_repairs-t1231-09b038/c33_before_vs_recorded.diff): C09 now has 3 FAIL lines (recorded 2); C43 has 2 (recorded 1); the C13 word count is 8578 (recorded 8576); the C14 failure is at line 31 (recorded 33). | NO (B1; `diff data/lab/d3_article/controls.txt data/lab/od006_od011_repairs-t1231-09b038/c33_before.txt`) |
| B-3 | Post hoc (not preregistered): comparing per control (exit non-zero, expected failure present, verdict) plus the baseline and final lines gives 54 keys identical and 0 differing. On the current article the checker reports `body word count: 5000 (range 3000-5000)`, exactly at the upper bound. The extra FAIL lines in C09 and C43 are `word count 5001 outside [3000, 5000]`, and C09 also gets an allowlist failure. | NO (B1; `python3 -I sim/lab/d3_article/check_article.py`) |
| B-4 | The byte differences in B-2 arise because the article was edited (about two words added and two lines removed above line 31) after `controls.txt` was last written. The checker logic is not the cause. | HYP (consistent with B-2/B-3; the article's edit history is not visible in this snapshot) |
| B-5 | **C33R (after)**: the article with `[ESTABLISHED: SynthOD011Ctl]` in place of the `ref needed` anchor, checked with `--references` pointing to the Record-only copy, exits 1 with the single FAIL line `line 39: ESTABLISHED reference 'SynthOD011Ctl' is in REFERENCES.md but not at the "Content checked" level required for article use` → **REJECTED (ok)** ([`c33_after.txt`](../../../data/lab/od006_od011_repairs-t1231-09b038/c33_after.txt)). | NO (B1) |
| B-6 | **P1**: the unmodified article with the Record-only copy gives exit 0, `RESULT: PASS (0 failures)`. The synthetic row does not break the baseline. | NO (B1) |
| B-7 | **N1**: the C33R article with the row at `**Content checked**` gives exit 0 with no FAIL line. The level, not the key's novelty, drives the C33R rejection. | NO (B1) |
| B-8 | **N2**: the C33R article with the row deleted (the copy's bytes equal the original REFERENCES.md, SHA-256 `e297d239…`) exits 1 with `ESTABLISHED reference 'SynthOD011Ctl' is in neither REFERENCES.md nor a register cell` and no `Content checked` line. | NO (B1) |
| B-9 | `run_controls.py`, `check_article.py`, its three auxiliary lists, `controls.txt`, REFERENCES.md, the article and the register are byte-unchanged (hashes before and after in `input_hashes.txt`). No `__pycache__` was written (`sys.dont_write_bytecode`). The original C33 outcome (NOT DISCRIMINATING) stays recorded as it was. The repair is additive. | NO (shasum; `find … -name __pycache__` empty) |
| B-10 | Because the article body is at exactly 5000 words, any control that adds words now also triggers the word-count rule. Such controls still discriminate only because each one requires its own expected text. Whether the word-count margin should be addressed (for example in the original runner or the article) is for the owner. | OQ |
| B-11 | Whether the recorded `controls.txt` should be regenerated (this would be an edit to an original artifact, outside this task) or superseded by this successor's outputs is not decided here. | OQ |

## Deviations from the preregistration

- **D1.** The "before" input-hash capture failed on its first attempt because zsh did not word-split a file list. The read-only classifier (A1) had already run. The hashes were captured before every check and control run. The hashes of the 14 stage-2b files that A1 recorded in `classification.csv` equal those "before" hashes, and the before/after comparison is identical. No frozen file was opened for writing by any script in this task (all opens are `'rb'` or read mode; outputs go to scope paths or scratch).
- **D2.** The preregistered byte-identity prediction for "before" failed (B-2). The verdict-level comparison (B-3) was added after that and is labelled post hoc. The preregistered verdict line in `c33_after.txt` still reads `ALL PART B PREDICTIONS AS PREREGISTERED: NO`, and `run_controls_c33_successor.py` exits 1 for that reason. Every other Part B prediction (before-state verdicts, C33R, P1, N1, N2) held.
- **D3.** An extra output, `c33_before_vs_recorded.diff`, was written. It was not listed in the preregistration.

## Repository checks (this workspace; recorded by summary lines only)

- `make verify`: `SUMMARY: 30 passed, 0 failed` (exit 0)
- `make replay-check`: `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`, `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed`, expected-failure self-test PASS (exit 0)
- `make stage0-verify`: VERIFIED OK, both optimization levels (exit 0)
- Toolchain: Apple clang version 21.0.0, Python 3.14.8. The workspace is not a git checkout, so no head SHA is available. The two gitignored binaries built by these runs were deleted afterwards.
