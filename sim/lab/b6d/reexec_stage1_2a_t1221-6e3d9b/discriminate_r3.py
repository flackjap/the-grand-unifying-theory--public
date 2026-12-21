#!/usr/bin/env python3
"""Discrimination check for the r4 review-finding controls (section Z of checker.py), task t1221-2888a9 r3.

Runs checker.py section Z against two superseded comparators, both committed and SHA-256 pinned below:
  r3 = superseded/compare_r3.py (the compare.py of the t1221-2888a9 r2 submission, reviewed in findings R1-R3);
  r2 = superseded/compare_r2.py (the compare.py of the t1221-2888a9 r1 submission).
The r3 run shows that Z1, Z3 (R1) and Z4, Z5 (R2) discriminate. The r2 run shows the non-monotonicity of review
finding R3: r2 rejects the exact one-unit case Z6 that the sealed rule accepts (ADDENDUM-A3 sec. 1).

Usage (repository root):  python3 -I -B sim/lab/b6d/reexec_stage1_2a_t1221-6e3d9b/discriminate_r3.py
Writes: data/lab/b6d/reexec_stage1_2a-t1221-6e3d9b/z_controls_on_r3_r2.txt. Work files go to $LAB_SCRATCH only.
Exit 0 iff both copies have the pinned hashes and the Z outcomes are exactly the expected patterns below.
"""
import hashlib
import importlib.util
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "data/lab/b6d/reexec_stage1_2a-t1221-6e3d9b/z_controls_on_r3_r2.txt"
ALL = {"Z1", "Z2", "Z3", "Z4", "Z5", "Z6", "Z7"}
# Expected FAIL sets (written before the first run of this script):
#   r3: Z1, Z3 (28-digit Decimal context rounds the difference onto the unit; R1); Z4, Z5 (pilot rows filtered
#       before the width check; R2). Z2, Z6, Z7 pass (in-set inputs are accepted, two units are rejected).
#   r2: Z1, Z3 (float + 1e-12 accepts); Z4, Z5 (no pilot width check); Z6 (float subtraction overestimates the exact
#       one-unit difference at magnitude 1e5 beyond 1e-12, so r2 rejects an in-set input; R3). Z2, Z7 pass.
VERSIONS = (
    ("r3", "superseded/compare_r3.py", "459dbb5aef00f409bf4505309982342fecc8c6a82733f47ed8b64c85edb9595e",
     {"Z1", "Z3", "Z4", "Z5"}),
    ("r2", "superseded/compare_r2.py", "7749b2a0492f0a1a606d71ed9a4997871ac7f572669f182916def431309cb85e",
     {"Z1", "Z3", "Z4", "Z5", "Z6"}),
)


def run_version(tag, rel, want_sha, expect_fail, root):
    src = os.path.join(HERE, rel)
    got_sha = hashlib.sha256(open(src, "rb").read()).hexdigest()
    if got_sha != want_sha:
        return False, ["%s is not %s: sha256 %s" % (rel, tag, got_sha)]
    work = os.path.join(root, tag)
    os.makedirs(os.path.join(work, "copies"))
    shutil.copy(src, os.path.join(work, "compare.py"))
    shutil.copy(os.path.join(HERE, "checker.py"), os.path.join(work, "checker.py"))
    spec = importlib.util.spec_from_file_location("compare", os.path.join(work, "compare.py"))
    cmpmod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cmpmod)
    sys.modules["compare"] = cmpmod          # the checker copy's `import compare` resolves to this version
    spec = importlib.util.spec_from_file_location("checker_on_" + tag, os.path.join(work, "checker.py"))
    ck = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ck)
    del sys.modules["compare"]
    ck.SCR = os.path.join(work, "copies")
    ck.section_z()
    res = {}
    for line in ck.L:
        if line.startswith(("PASS  Z", "FAIL  Z")):
            res[line.split()[1]] = line.split()[0]
    ok = (ck.C is cmpmod and set(res) == ALL and {k for k, v in res.items() if v == "FAIL"} == expect_fail)
    head = ["--- checker.py section Z against comparator %s (%s, sha256 %s)" % (tag, rel, got_sha),
            "expected: FAIL %s; PASS %s" % (sorted(expect_fail), sorted(ALL - expect_fail))]
    return ok, head + ck.L + ["%s: %s" % (tag, "AS EXPECTED" if ok else "NOT AS EXPECTED")]


def main():
    root = os.path.join(os.environ.get("LAB_SCRATCH", "data/lab/scratch"), "reexec12a_t1221", "discriminate_r3")
    if os.path.exists(root):
        shutil.rmtree(root)
    os.makedirs(root)
    lines, ok_all = [], True
    for tag, rel, want, ef in VERSIONS:
        ok, out = run_version(tag, rel, want, ef, root)
        ok_all &= ok
        lines += out + [""]
    lines.append("DISCRIMINATION %s" % (
        "AS EXPECTED: r3 exhibits review findings R1-R2 (Z1, Z3, Z4, Z5); r2 additionally rejects the in-set "
        "one-unit case Z6 (finding R3: no monotonicity relative to the float implementation); r4 passes Z1-Z7"
        if ok_all else "NOT AS EXPECTED"))
    open(OUT, "w").write("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main())
