# D2 r19 revision 3: sealed addendum (continue_from t1218-82f25d; response to review R19-R2-01 to R19-R2-04)

Date: 2026-12-18. Author: Claude (research-author role). This addendum is sealed before any revision-3 change to the drafts, the edit table, the checker, the controls or the wrapper. `PREREG_R19.md`, `PREREG_R19_REV1.md`, `PREREG_R19_REV2.md` and their seals are kept unchanged. The seal time is the author's own record, not independent evidence.

Seal disclosure: the first attempt to write this file (11:47:10Z) failed because the sandbox refused the shell here-document temp file. The seal command then hashed an empty file (`e3b0c442…b855`, the SHA-256 of zero bytes). The file was rewritten with this content and resealed. No other revision-3 change happened in between.

## A. Findings and planned resolution

1. **R19-R2-02 (scope; handled first because it changes the deliverable).**
   - Return the technical report to the task's six audited units (pinned lines 123, 124, 126, 129, 208 and 387) plus the header line.
   - Remove the `X3-74` edit (pinned line 74, §3.3) from `edits_r19.py`, and restore line 74 byte for byte to its pinned text.
   - Drop the X3 clause from the report header line and from the r13 register note.
   - Keep the X3 wording only as the constant `X3_DEFERRED`, as a follow-up that needs separate authorization.
   - Checker change: `check_r19.py` gains (i) a fixed task-unit set `TASK_UNITS = {123,124,126,129,208,387}`, independent of `edits_r19.ALLOWED_LINES`, which every declared edit line must belong to; and (ii) a diagnostic that the current report line at pinned line 74 hashes to its pinned value.
   - Controls: C07 is redefined as "apply the deferred X3 text to §3.3 line 74", and C18 as "one-character edit on §3.3 line 74". A new control, C22, runs a copy of the checker against an edit table that re-declares X3-74, together with an X3-edited draft. All three must be REJECTED. C22 must be rejected even though exact reconstruction succeeds.
2. **R19-R2-01 (fail-open wrapper).** Rewrite `isolated_verify.sh` with `set -eu`.
   - The wrapper aborts with a nonzero exit on any of these: failure to create the scratch area; a copy failure; a reconstruction failure or pin mismatch; any failed `cd`; an active directory that is not the intended scratch copy (checked with `pwd -P`) or that equals the source root.
   - Before every `make`, the wrapper re-asserts that it is in the scratch copy.
   - Failures of the mandatory checks, the manifest comparisons, the task check and the controls are accumulated, and the final exit is nonzero.
   - New scratch-only fault-injection control `isolated_verify_faultcontrol.sh`, with three cases:
     - (F1) An `rsync` stub returning 1 and a recording `make` stub. The wrapper exit must be nonzero, and `make` must never be invoked.
     - (F2) A real copy and a recording `make` stub returning 2. The wrapper exit must be nonzero, and every recorded `make` directory must be the scratch copy, never the source root.
     - (F3) A positive demonstration that the control discriminates: the revision-2 wrapper is reconstructed verbatim in scratch and run under the F1 stubs. The old wrapper must exit 0 or invoke `make` in the mock root.
3. **R19-R2-04 (unrestricted traversal).**
   - The copy and the census exclude `.git/`, `.lab/`, `data/lab/scratch/`, any directory named `submissions`, and any path whose name starts with `stage1`.
   - If any `benchmarks/*/submissions` directory exists in the source, the wrapper refuses to run.
   - The census result is reported as "zero net file changes between the two snapshots", not as proof that no transient write occurred.
4. **R19-R2-03 (deviation record).** Add a dated deviation record for revision 2 in `D2_R19_REPORT.md` §12. It covers:
   - the scratch path `$LAB_SCRATCH/r19_iso`, used instead of the planned path;
   - `isolated_verify.sh` and `isolated_verify.log`, delivered instead of `write_scope_audit.txt`;
   - the logs that were not refreshed;
   - the distinction between direct `python3 -I -B` invocations and the `python3` / `python3 -O` invocations made by `make stage0-verify`, which rely only on `PYTHONDONTWRITEBYTECODE=1`.

## B. Success and failure conditions (revision 3)

Success requires all of the following:
- `check_r19.py` reports RESULT PASS, with exact reconstruction to both pins and 297 of 297 statuses.
- The diff against the pinned report touches only pinned lines 123, 124, 126, 129, 208 and 387, plus the header.
- All controls are rejected, and the base passes.
- F1 and F2 meet their requirements, and F3 shows that the old wrapper fails open.
- `make verify`, `make replay-check` and `make stage0-verify` pass in the scratch copy.
- The existing-checker summaries on the current drafts equal the recorded "before" block.
- `pinned_line_sha256.json` is unchanged.

Failure: any of the above fails; any status changes; any threshold of an existing check changes; or anything is written outside `scope_paths` other than to `$LAB_SCRATCH`.

## C. Planned durable changes

- `publication/2026-12/TECHNICAL_REPORT.md`: line 74 restored, header line.
- `publication/2026-12/CLAIMS_REGISTER.md`: the clause in the r13 note.
- `sim/lab/d2_report/r19_b4s_s4/`: `edits_r19.py`, `check_r19.py`, `run_r19_controls.py`, `isolated_verify.sh`, `isolated_verify_faultcontrol.sh`.
- `data/lab/d2_report/r19_b4s_s4/`: `PREREG_R19_REV3.md` and `.sha256`, `check_pass.log`, `controls.log`, `existing_checkers_before_after.txt`, `isolated_verify.log`, `faultcontrol.log`, `SHA256SUMS.txt`.
- `docs/lab/D2_R19_REPORT.md`.

Any deviation from this list is recorded in the report.
