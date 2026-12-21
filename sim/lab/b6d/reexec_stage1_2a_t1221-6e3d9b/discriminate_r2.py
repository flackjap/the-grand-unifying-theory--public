#!/usr/bin/env python3
"""Discrimination check for the r3 review-finding controls (section Y of checker.py), task t1221-2888a9 r2.

Runs checker.py section Y against the superseded comparator r2. r2 is committed in this revision as
superseded/compare_r2.py, and its SHA-256 is pinned below. It is the compare.py of the t1221-2888a9 r1 submission.
(Review finding R4 of that submission: r1 was not committed, so it could not be audited. r2 is committed so that this
step can be audited.) The run shows which Y controls discriminate, that is, which ones the r2 comparator fails.

Usage (repository root):  python3 -I -B sim/lab/b6d/reexec_stage1_2a_t1221-6e3d9b/discriminate_r2.py
Writes: data/lab/b6d/reexec_stage1_2a-t1221-6e3d9b/y_controls_on_r2.txt. Work files go to $LAB_SCRATCH only.
Exit 0 iff the r2 copy has the pinned hash and the Y outcomes are exactly the expected pattern below.
"""
import hashlib
import importlib.util
import os
import shutil
import sys

R2_SHA = "7749b2a0492f0a1a606d71ed9a4997871ac7f572669f182916def431309cb85e"
# Expected on r2 (reviewer-reported defects R1-R3 plus the extra cases they imply):
#   Y1, Y3 extra cell accepted (R1); Y2 short row -> IndexError -> NOT-EXECUTED instead of NOT-REPRODUCED, and
#   S2-Xbounds is not checked for width (R1); Y4, Y6 '#' placeholder accepted (R2); Y5 deleted token rejected by r2
#   only through its '#' skeleton, so the named token-count diagnostic is absent (diagnostic-level); Y8, Y12 float
#   allowance accepts a beyond-boundary token (R3).
# Expected to pass on r2 too (regression and boundary controls): Y7, Y9, Y10, Y11.
EXPECT_FAIL = {"Y1", "Y2", "Y3", "Y4", "Y5", "Y6", "Y8", "Y12"}
EXPECT_PASS = {"Y7", "Y9", "Y10", "Y11"}
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "superseded", "compare_r2.py")
OUT = "data/lab/b6d/reexec_stage1_2a-t1221-6e3d9b/y_controls_on_r2.txt"


def main():
    got_sha = hashlib.sha256(open(SRC, "rb").read()).hexdigest()
    if got_sha != R2_SHA:
        print("superseded/compare_r2.py is not r2: sha256 %s" % got_sha)
        return 2
    work = os.path.join(os.environ.get("LAB_SCRATCH", "data/lab/scratch"), "reexec12a_t1221", "discriminate_r2")
    if os.path.exists(work):
        shutil.rmtree(work)
    os.makedirs(work)
    shutil.copy(SRC, os.path.join(work, "compare.py"))
    shutil.copy(os.path.join(HERE, "checker.py"), os.path.join(work, "checker.py"))
    sys.path.insert(0, work)
    spec = importlib.util.spec_from_file_location("checker_on_r2", os.path.join(work, "checker.py"))
    ck = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ck)
    import compare  # noqa: E402  (resolved to the r2 copy in `work`)
    ck.SCR = os.path.join(work, "copies")
    os.makedirs(ck.SCR)
    ck.section_y()
    res = {}
    for line in ck.L:
        if line.startswith(("PASS  Y", "FAIL  Y")):
            res[line.split()[1]] = line.split()[0]
    ok = (os.path.samefile(os.path.dirname(compare.__file__), work)
          and {k for k, v in res.items() if v == "FAIL"} == EXPECT_FAIL
          and {k for k, v in res.items() if v == "PASS"} == EXPECT_PASS)
    lines = ["checker.py section Y run against comparator r2 (superseded/compare_r2.py, sha256 %s)" % got_sha,
             "expected: FAIL %s; PASS %s" % (sorted(EXPECT_FAIL), sorted(EXPECT_PASS)), ""] + ck.L + [
        "", "DISCRIMINATION %s" % ("AS EXPECTED: r2 exhibits the reviewer-reported defects R1-R3; r3 rejects them"
                                   if ok else "NOT AS EXPECTED")]
    open(OUT, "w").write("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
