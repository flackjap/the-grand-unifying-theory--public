# D2 r19 revision 4: sealed addendum (continue_from t1218-82f25d; response to review R19-R3-01 to R19-R3-04)

Date: 2026-12-19. Author: Claude (research-author role). This addendum is sealed before any revision-4 change to the wrapper, the fault-control runner, the logs or the report. `PREREG_R19.md` and `PREREG_R19_REV1.md` to `PREREG_R19_REV3.md`, with their seals, are kept unchanged. The seal time is the author's own record, not independent evidence.

Scope of revision 4: verification tooling and records only. The drafts (`TECHNICAL_REPORT.md`, `CLAIMS_REGISTER.md`), `edits_r19.py`, `apply_r19.py`, `check_r19.py`, `run_r19_controls.py`, `pinned_line_sha256.json`, `check_pass.log`, `controls.log` and the historical `existing_checkers_before_after.txt` are not changed. The six scientific dispositions are not changed, except for the classification wording of the G-62 row in the report table (R19-R3-03).

## A. Pre-run observation (before this seal; scratch only)

In this snapshot, `check_register.py --brief` reports `RESULT: FAIL (9 problems)` on both the pinned drafts and the current drafts. All nine problems are "review records of task … are not accounted for in the mapping file". The historical baseline recorded `FAIL (5 problems)`. A scratch copy holding the reconstructed pinned drafts, with the four record directories `docs/research/review-records/t1218-51f576`, `t1218-812684`, `t1218-b8f3c4` and `t1218-b9a6ae` deleted, gave summary lines byte-identical to the recorded historical "before" block. This observation was made before the seal and is disclosed here, because it motivates the design in §B.1.

## B. Findings and planned resolution

1. **R19-R3-01 (snapshot-dependent baseline).** Keep `existing_checkers_before_after.txt` unchanged as the historical record. Add `existing_checkers_snapshot_r4.txt`. It records, for this snapshot: the summary lines on the pinned drafts; the nine `check_register.py` FAIL lines; and the list of the four record directories that are absent from the historical baseline. The wrapper then requires all of the following, each as a byte comparison:
   - (a) the pinned drafts and the current drafts give identical summary lines in the same snapshot. This is the regression test of the draft edits;
   - (b) both give identical FAIL lines, equal to the recorded nine;
   - (c) the pinned-draft summaries equal the recorded snapshot block;
   - (d) a third scratch copy (pinned drafts, with the four declared record directories deleted) gives summary lines equal to the historical "before" block;
   - (e) its FAIL lines equal the recorded nine minus the four lines that name the declared directories.

   This separates changes in the available review records from regressions caused by the draft edits. No comparison is removed or loosened: the historical block is still matched byte for byte, by (d).
2. **R19-R3-02 (fail-open census).**
   - Manifest generation writes the file list to a file and checks the exit status of `find`, `sort` and `xargs shasum` explicitly. It then requires the number of hash lines to equal the number of listed files, and the hashed paths to equal the listed paths in order. Any failure aborts with exit 3.
   - The comparison captures the exit status of `diff`: 0 means identical, 1 means differences, anything else aborts with exit 3. It cross-checks the result with `cmp` (0 or 1, anything else aborts), and aborts if the two tools disagree.
   - New fault controls:
     - F4: `diff` stub exits 2, `make` stub exits 0. The wrapper must exit 3 with a manifest-comparison ABORT.
     - F5a and F5b: a `shasum` stub omits `./Makefile`, exiting 1 (F5a) or 0 (F5b). The wrapper must exit 3 with a manifest ABORT and 0 `make` calls.
     - F6: a `make` stub writes a stray file into the source root under test. The wrapper must exit 1 and report 1 net difference.
     - F0, the positive control: under the `make` stub exiting 0 and no other stub, the wrapper must exit 0.
   - F0, F4, F5 and F6 run on a restricted scratch copy of the workspace, never on the real workspace.
3. **R19-R3-04 (F3 unreproducible).** The revision-2 wrapper (SHA-256 `f9c4cc5d…c42f`) is not present in this workspace, and it cannot be reconstructed byte for byte from durable inputs. Its F3 line in the revision-3 `faultcontrol.log` is therefore declared historical and not reproducible. F3 is redefined. The revision-3 wrapper (SHA-256 `e31013ed…85b0`, saved before any revision-4 change) is committed as a marked non-production fixture, `fixtures/isolated_verify_rev3_FIXTURE_fails_open.sh`. It runs under the F4 stubs on a scratch copy without the four declared record directories, and must exit 0. This shows that F4 discriminates the revision-3 fail-open behaviour. If a fixture is missing or has the wrong hash, the runner prints `FAULTCONTROL RESULT: INCOMPLETE` and exits 4. There is no SKIPPED path to PASS.
4. **R19-R3-03.** In the G-62 row of report §11.2, replace "unchanged" with "NUMERICAL_OBSERVATION, unchanged".

## C. Success and failure conditions (revision 4)

Success requires all of the following:
- `check_r19.py` PASS and 297 of 297 statuses, with output identical to `check_pass.log`;
- controls identical to `controls.log` (22 of 22 rejected);
- the wrapper exits 0, with (a) to (e) passing and the three mandatory checks passing in the scratch copy;
- the fault-control runner reports F0, F1, F2, F3, F4, F5a, F5b and F6 PASS;
- `shasum -c SHA256SUMS.txt` passes.

Failure: any of these fails; any status or draft byte changes; any existing threshold changes; or any durable write lands outside `scope_paths`.

## D. Planned durable changes

- `sim/lab/d2_report/r19_b4s_s4/`: `isolated_verify.sh`, `isolated_verify_faultcontrol.sh`, `fixtures/isolated_verify_rev3_FIXTURE_fails_open.sh` (new).
- `data/lab/d2_report/r19_b4s_s4/`: `PREREG_R19_REV4.md` and `.sha256` (new), `existing_checkers_snapshot_r4.txt` (new), `isolated_verify.log`, `faultcontrol.log`, `SHA256SUMS.txt`.
- `docs/lab/D2_R19_REPORT.md`.

Any deviation from this list is recorded in the report.
