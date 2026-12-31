# PREREG addendum 2 — extended checker inventory (task t1231-5a12d9, revision 1)

*Dated 2026-12-31. Written in revision 1, in response to review finding F1. Sealed in `PREREG_ADDENDUM_2.sha256.txt` before `pin_sweep.py` was first run.* It adds one inventory step to PREREG §8. It changes no status category, no consistency rule, no applicable unit, no control and no part of the sealed PREREG or Addendum 1. It cannot change the edit specification, the dry run or the successor check, because it only runs existing checkers and records their results.

**Why.** The sealed PREREG §8 found checkers by the literal head digest in scripts under `sim/`. The review showed that this misses checkers that pin the report through hash manifests under `data/`. Two of these, the t1230-d7fa2e `check.py` and the t1229-1943fd `check.py`, pass at the current head and fail on the dry-run copy. The sealed §8 also covers "any other committed script found to pin the report's hash". This addendum replaces "found by literal digest" with a mechanical rule that the result cannot influence.

**Rule P (extended sweep).**
1. *Candidates.* Take every file named `check*.py` in any directory under `sim/` that holds at least one `.py` file containing the string `TECHNICAL_REPORT`. Exclude this task's own directory. The list is sorted.
2. *Execution.* Each candidate runs unchanged, with no arguments, from the root of two scratch copies of the tree. One copy holds the current report. In the other, the report is replaced by the dry-run copy. Each run has a 300 s time limit. Every output stays in the scratch area.
3. *Classification by exit code.* BREAKS-ON-APPLICATION means current exit 0 and dry-run exit ≠ 0. PRE-EXISTING-FAIL means current exit ≠ 0. UNAFFECTED means both exit 0. TIMEOUT means a run exceeded its limit.
4. *Recording.* For each candidate the record holds the classification and both summary lines. For each dry-run failure it also holds the output lines that appear only on the dry-run side. The author then reads those lines and attributes each BREAKS-ON-APPLICATION result to one of two causes: a *pin* (a hash or recorded text of an earlier report state), or *content liveness* (a check that a recorded old text is still present, which applying the package removes on purpose).
5. A candidate that exits non-zero for a reason that has nothing to do with the report is recorded as found. Examples are a missing argument or a missing input. It is not re-run with guessed arguments.
6. The three checkers of the sealed §8 are still run exactly as before, and their record (`pinning_checkers_before_dryrun.txt`) keeps its format. The sweep result goes to `data/lab/tr_corrections_prep-t1231-5a12d9/checker_sweep.txt`.

Rule P is a recording step. It changes no verdict, and none of its results is fixed.
