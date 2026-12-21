#!/usr/bin/env python3
"""Discrimination check for the r5 review-finding controls (section W of checker.py), task t1221-ce8775.

Runs checker.py section W against the superseded comparator r4 (superseded/compare_r4.py, the compare.py of the
t1221-2888a9 r3 submission reviewed in findings R1-R2, SHA-256 pinned below). Each W control records
verdicts_ok (the item and governing verdicts are the expected ones) and diag_ok (the r5 diagnostic is named).

Usage (repository root):  python3 -I -B sim/lab/b6d/reexec_stage1_2a_t1221-6e3d9b/discriminate_r4.py
Writes its full log to $LAB_SCRATCH/reexec12a_t1221/discriminate_r4/w_controls_on_r4.txt (not committed, to keep
the patch within the file limit) and prints the expected and observed patterns. Work files go to $LAB_SCRATCH only.
Exit 0 iff the copy has the pinned hash and the W outcomes are exactly the expected patterns below.
"""
import hashlib
import importlib.util
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
R4 = ("superseded/compare_r4.py", "d6f7708fd0a8799a86bcb273e6377ba6f434c2a0ccd23c7ada0d68ef5a0c88a3")
ALL = {"W%d" % i for i in range(20)}
# Expected patterns on r4 (written before the first run of this script):
#   wrong verdict (false pass, or NOT-EXECUTED where the sealed rule gives a value verdict):
#     W1-W3, W6, W7, W9, W11, W13 (absent or falsy fields read as clean through r.get() defaults: false pass);
#     W10 (non-string stdout_tail element raises TypeError outside the comparison try-block);
#     W14 (sealed digest unavailable: the hash test is skipped, false pass);
#     W15-W18 (Fraction(str) raises ValueError beyond the int-string digit limit: NOT-EXECUTED, finding R2).
#   correct failing verdict but not the r5 diagnostic: W4 ("exit None"), W5 ("prereg hash differs"),
#     W8 ('false' is truthy: "killed at cap"), W12 ("exit '0'").
#   pass: W0 (complete records), W19 (tokens of at most 62 characters lie inside Fraction's domain).
WRONG_VERDICT = {"W1", "W2", "W3", "W6", "W7", "W9", "W10", "W11", "W13", "W14", "W15", "W16", "W17", "W18"}
DIAG_ONLY = {"W4", "W5", "W8", "W12"}


def main():
    root = os.path.join(os.environ.get("LAB_SCRATCH", "data/lab/scratch"), "reexec12a_t1221", "discriminate_r4")
    if os.path.exists(root):
        shutil.rmtree(root)
    os.makedirs(os.path.join(root, "copies"))
    src = os.path.join(HERE, R4[0])
    got_sha = hashlib.sha256(open(src, "rb").read()).hexdigest()
    if got_sha != R4[1]:
        print("%s is not r4: sha256 %s" % (R4[0], got_sha))
        return 1
    shutil.copy(src, os.path.join(root, "compare.py"))
    shutil.copy(os.path.join(HERE, "checker.py"), os.path.join(root, "checker.py"))
    spec = importlib.util.spec_from_file_location("compare", os.path.join(root, "compare.py"))
    cmpmod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cmpmod)
    sys.modules["compare"] = cmpmod          # the checker copy's `import compare` resolves to r4
    spec = importlib.util.spec_from_file_location("checker_on_r4", os.path.join(root, "checker.py"))
    ck = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ck)
    del sys.modules["compare"]
    ck.SCR = os.path.join(root, "copies")
    ck.section_w()
    res, i = {}, 0
    while i < len(ck.L):
        line = ck.L[i]
        if line.startswith(("PASS  W", "FAIL  W")):
            info = ck.L[i + 1].strip()
            res[line.split()[1]] = (line.split()[0], "verdicts_ok=True" in info, "diag_ok=True" in info)
        i += 1
    passed = {k for k, v in res.items() if v[0] == "PASS"}
    wrong = {k for k, v in res.items() if v[0] == "FAIL" and not v[1]}
    diag_only = {k for k, v in res.items() if v[0] == "FAIL" and v[1] and not v[2]}
    ok = (ck.C is cmpmod and set(res) == ALL and wrong == WRONG_VERDICT and diag_only == DIAG_ONLY
          and passed == ALL - WRONG_VERDICT - DIAG_ONLY)
    lines = ["--- checker.py section W against comparator r4 (%s, sha256 %s)" % (R4[0], got_sha),
             "expected: wrong verdict %s; failing verdict without the r5 diagnostic %s; PASS %s" % (
                 sorted(WRONG_VERDICT, key=lambda s: int(s[1:])), sorted(DIAG_ONLY, key=lambda s: int(s[1:])),
                 sorted(ALL - WRONG_VERDICT - DIAG_ONLY, key=lambda s: int(s[1:]))),
             "observed: wrong verdict %s; failing verdict without the r5 diagnostic %s; PASS %s" % (
                 sorted(wrong, key=lambda s: int(s[1:])), sorted(diag_only, key=lambda s: int(s[1:])),
                 sorted(passed, key=lambda s: int(s[1:])))]
    lines += [l[:600] for l in ck.L]
    lines.append("DISCRIMINATION %s" % (
        "AS EXPECTED: r4 credits receipts with absent or falsy fields as clean (R1) and returns NOT-EXECUTED for "
        "unit-rule tokens beyond the int-string digit limit (R2); r5 passes W0-W19 (checker_log.txt)"
        if ok else "NOT AS EXPECTED"))
    open(os.path.join(root, "w_controls_on_r4.txt"), "w").write("\n".join(lines) + "\n")
    print("\n".join(lines[:3] + lines[-1:]))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
