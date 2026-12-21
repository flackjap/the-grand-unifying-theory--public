#!/usr/bin/env python3
"""Discrimination check for the r2 review-finding controls (section X of checker.py), task t1221-2888a9 r1.

Runs checker.py section X against a SUPPLIED copy of the superseded comparator r1 (SHA-256 pinned below; r1 is
the compare.py of the t1221-2888a9 r0 patch and is not committed in this revision). It shows that the X controls
discriminate: the r1 comparator must fail the controls of the four reviewer-reported defects (X1-X7, X10) and pass
X8 (diagnostics was already exact for `cap`) and X9 (insensitivity).

Usage (repository root):  python3 -I -B sim/lab/b6d/reexec_stage1_2a_t1221-6e3d9b/discriminate_r1.py <r1 compare.py>
Writes: data/lab/b6d/reexec_stage1_2a-t1221-6e3d9b/x_controls_on_r1.txt. Work files go to $LAB_SCRATCH only.
Exit 0 iff the r1 copy has the pinned hash and the X outcomes are exactly the expected pattern.

Provenance limitation (t1221-2888a9 r2, review finding R4 of the r1 submission; ACCEPTED-AS-LIMITATION). The r1
source is NOT committed and is NOT in the reviewed snapshot, and no reversible delta to it exists. This script
therefore cannot be re-run independently, and its committed log x_controls_on_r1.txt is author-reported evidence
that has not been independently verified. Without an r1 copy the script exits 3 and names the missing input. Do not
confuse this with discriminate_r2.py: for the r2->r3 step, the superseded comparator is committed and hash-pinned
(superseded/compare_r2.py), so that step can be reproduced.
"""
import hashlib
import importlib.util
import os
import shutil
import sys

R1_SHA = "655562d6e05f463f641bd4e7b60ed8566b51b062e8b34f42f6c82bab6ddd9af9"
EXPECT_FAIL = {"X1", "X2", "X3", "X4", "X5", "X6", "X7", "X10"}
EXPECT_PASS = {"X8", "X9"}
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "data/lab/b6d/reexec_stage1_2a-t1221-6e3d9b/x_controls_on_r1.txt"


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else None
    if src is None or not os.path.isfile(src):
        print("r1 comparator not supplied or not found (%r). The r1 source (sha256 %s) is not committed; the "
              "historical discrimination in x_controls_on_r1.txt is author-reported and independently unverified "
              "(review R4 of t1221-2888a9 r1). Use discriminate_r2.py for the reproducible r2->r3 step." % (src, R1_SHA))
        return 3
    got_sha = hashlib.sha256(open(src, "rb").read()).hexdigest()
    if got_sha != R1_SHA:
        print("supplied comparator is not r1: sha256 %s" % got_sha)
        return 2
    work = os.path.join(os.environ.get("LAB_SCRATCH", "data/lab/scratch"), "reexec12a_t1221", "discriminate_r1")
    if os.path.exists(work):
        shutil.rmtree(work)
    os.makedirs(work)
    shutil.copy(src, os.path.join(work, "compare.py"))
    shutil.copy(os.path.join(HERE, "checker.py"), os.path.join(work, "checker.py"))
    sys.path.insert(0, work)
    spec = importlib.util.spec_from_file_location("checker_on_r1", os.path.join(work, "checker.py"))
    ck = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ck)
    import compare  # noqa: E402  (resolved to the r1 copy in `work`)
    ck.SCR = os.path.join(work, "copies")
    os.makedirs(ck.SCR)
    ck.section_x()
    res = {}
    for line in ck.L:
        if line.startswith(("PASS  X", "FAIL  X")):
            res[line.split()[1]] = line.split()[0]
    ok = (os.path.samefile(os.path.dirname(compare.__file__), work)
          and {k for k, v in res.items() if v == "FAIL"} == EXPECT_FAIL
          and {k for k, v in res.items() if v == "PASS"} == EXPECT_PASS)
    lines = ["checker.py section X run against comparator r1 (sha256 %s)" % got_sha,
             "expected: FAIL %s; PASS %s" % (sorted(EXPECT_FAIL), sorted(EXPECT_PASS)), ""] + ck.L + [
        "", "DISCRIMINATION %s" % ("AS EXPECTED: r1 exhibits the four reviewer-reported defects; r2 rejects them"
                                   if ok else "NOT AS EXPECTED")]
    open(OUT, "w").write("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
