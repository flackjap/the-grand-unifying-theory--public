# AMENDMENT A3 to PREREG.md (task t1220-a8a32f, finishing task t1220-dcffc0, revision r3)

Written 2026-12-20T10:28Z, **after** revision r2 and its cross-provider review (findings F1–F3, verdict "revise"). Its SHA-256 is recorded in `REPORT.md` §1 and checked by `recompare_a2.sh` before any r3 tool output is used. (The patch file-count limit leaves room for one new file only, so this text carries no separate `.sha256.txt` file.) The r3 tool edits are made after this text is written.

`PREREG.md`, `AMENDMENT-A1.md` and `AMENDMENT-A2.md` are **not** edited, and their seals must still verify. A3 changes:
- no comparison rule, tolerance, exclusion class or control expectation;
- not the A1.1 governing rule;
- not `compare.py` or `controls.py`.

A3 runs no solver.

## A3.1 Per-job output coverage in `audit_r2.py` (review F1; information only)

**Defect.** `fed(job)` mixed per-job rows with 4-solve grid aggregates. As a result, "NO-PER-JOB-ROW" could never be assigned to a class-(a) job.

**r3 rule.** Each class-(a) job gets a `per_job_coverage` value:
- `PER-JOB-FULL`: it has its own row in `repro.csv` (42-field comparison result against the stage-2b reference) or in `ck_rows.csv` (all CK fields except `wall_s`);
- `PER-JOB-PILOT`: its only own row is the pilot fields `pilot`, `pilot_ok` and `iters` of `pilot.csv`;
- `AGGREGATE-ONLY`: no own row in any committed output; only `ladder.csv` or `tolerance.csv` rows it feeds.

Aggregate agreement is reported separately and is never counted as per-job agreement.

**Expected on the real data, stated before running** (the reviewer's independent count): 56 PER-JOB-FULL (24 repro plus 32 ck_rows), 1 PER-JOB-PILOT, and 16 AGGREGATE-ONLY (8 `S125_H20` tol 1e-11 plus 8 `G_h16` tol 1e-13). Class counts are unchanged: 73 / 0 / 23.

## A3.2 Aggregate attribution (review F3c; information only)

**Row mapping.** A job is mapped to the aggregate rows that the frozen `cmd_analyze()` computes from it:
- `ladder.csv[g,bc]` when the job is a CELL job (`single0` R=0, `two` R=23/24/25) at tol 1e-11 of grid g, or of its `ALIAS` source (`S100_H25` ← `G_ref`, `S100_H16` ← `G_h16`);
- `tolerance.csv[g,bc]` for CELL jobs of `G_ref`/`G_h16` at tol 1e-11 **and** tol 1e-13.

**Blank rows.** An aggregate row whose output fields are all empty in both files is listed as `blank-in-both`. It is not counted as a binding output fed. Example: `ladder.csv[S150_H16,two]`, fed by the pilot job only.

## A3.3 Counterfactual budget gate without D0 (review F2; information only)

`pilot_gate.txt` will report two things.

**(i) Evaluated at the D0-conditioned `used`.** The r2 sums 745.3 / 730.0 / 842.1 s were computed with `used` fixed at 612.4 s, which holds only because D0 skipped the preceding grids.

**(ii) The sequential gate without D0.** This assumes `B6D2C_LEFT_MIN ≥ 12` at every command. That is itself a property of the invocation, not of the solver.
- **S125_H16:** guaranteed to pass the budget branch.
- **S150_H20:** guaranteed to pass, because the command wall of S125_H16 is bounded by its cap `min(HARD_CAP_S=540, 1500 − used)` plus a polling slack.
- **S150_H16:** passes iff $w(\text{S125\_H16}) + w(\text{S150\_H20}) \le 1500 - 612.4 - 229.7$. This is **not determined**, because those walls were never measured.

Passing the gate means a command is *started*. It does not mean its jobs complete within the cap. Estimates that scale projections by the observed actual/projection ratios on this host are labelled as estimates, not results.

## A3.4 Script hygiene (review F3b)

In `finalize.sh` and `recompare_a1.sh`, the manifest `diff` is guarded so that `set -eu` does not abort the script before the mismatch report and the trailing steps. The exit status is still non-zero on any mismatch (A2.3 unchanged).

## A3.5 Acceptance (no relabelling)

- `verdicts.csv` must stay byte-identical to the r2 table (SHA-256 `9371c53055283af1cd11cf45c4b9df4de797322bd7d11ba21d5a857615b9ae25`).
- `controls.log` must still report `CONTROLS: ALL AS PRE-REGISTERED`.
- The governing overall verdict is expected to stay **NOT-REPRODUCED**.
- Any other change to the verdict table is a finding. It is not absorbed.
