#!/usr/bin/env python3
"""Fail-closed regression control for run_algb2.py (revision 2, review F2). Standard library only.

Usage (repository root):  python3 -I sim/lab/b6d/alg_bound_s2_t1225-03ddfb/regress_combiner.py RAWDIR WORKDIR
Copies RAWDIR into WORKDIR/<mutation>/ (WORKDIR must be in the scratch area), applies one corruption of the
evidence per copy, runs the combiner, and checks that every affected cell is NOT certified (verdict is not
BOUND-BELOW-MARGIN). The baseline (no mutation) must reproduce the committed verdicts. Exit 1 on any failure.
"""
import contextlib
import importlib.util
import io
import os
import shutil
import sys

sys.dont_write_bytecode = True      # no __pycache__ in the tree
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("run_algb2", os.path.join(HERE, "run_algb2.py"))
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)


def drop(pred):
    return lambda lines: [l for l in lines if not pred(l)]


def edit(pred, a, b):
    return lambda lines: [l.replace(a, b) if pred(l) else l for l in lines]


def dup(pred, a, b):
    return lambda lines: lines + [l.replace(a, b) for l in lines if pred(l)]


# (name, file, transform, cells that must not be certified)
MUT = [
    ("delete MMS_DWR J=F_raw records", "h32_two36.txt", drop(lambda l: l.startswith("MMS_DWR") and ",J=F_raw," in l), ["S2", "S3"]),
    ("delete MMS_DWR J=F_ext case 0", "r52_two36.txt", drop(lambda l: l.startswith("MMS_DWR,case=0,J=F_ext,")), ["S4"]),
    ("delete MMS case 2", "r52_single0.txt", drop(lambda l: l.startswith("MMS,case=2,")), ["S4"]),
    ("delete NEG_c line", "r52_single0.txt", drop(lambda l: l.startswith("NEG_c_half_barrier")), ["S4"]),
    ("duplicate DWR F_ext with smaller rho", "r52_two36.txt", dup(lambda l: l.startswith("DWR,F_ext,"), "rho=1.", "rho=0."), ["S4"]),
    ("unexpected record", "h32_two36.txt", lambda lines: lines + ["BOGUS,x=1\n"], ["S2", "S3"]),
    ("MMS_DWR F_raw case 1 pass=0", "h32_two36.txt", edit(lambda l: l.startswith("MMS_DWR,case=1,J=F_raw,"), "pass=1", "pass=0"), ["S2", "S3"]),
    ("GRADCHECK q_le_qbar=0", "GC_r52_two36.txt", edit(lambda l: l.startswith("GRADCHECK,amp=1e-04"), "q_le_qbar=1", "q_le_qbar=0"), ["S4"]),
    ("GRADCHECK passFraw=0", "GC_h32_two36.txt", edit(lambda l: l.startswith("GRADCHECK,amp=1e-06"), "passFraw=1", "passFraw=0"), ["S2", "S3"]),
    ("GRADCHECK passE=0 (single0)", "GC_r52_single0.txt", edit(lambda l: l.startswith("GRADCHECK,amp=1e-04"), "passE=1", "passE=0"), ["S4"]),
    ("GRADCHECK amp=1e-06 record deleted", "GC_h32_two36.txt", drop(lambda l: l.startswith("GRADCHECK,amp=1e-06")), ["S2", "S3"]),
    ("GRADCHECK file deleted", "GC_r52_two36.txt", lambda lines: None, ["S4"]),
    ("WALL deleted (crash)", "h32_two36.txt", drop(lambda l: l.startswith("WALL")), ["S2", "S3"]),
    ("Z-matrix premise fails", "r52_two36.txt", edit(lambda l: l.startswith("PREMISE"), "offdiag_positive=0", "offdiag_positive=1"), ["S4"]),
    ("barrier slack negative", "h32_two36.txt", edit(lambda l: l.startswith("BARRIER_E"), "slack_min=", "slack_min=-"), ["S2", "S3"]),
]


def run(rawdir, work):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        return C.main(rawdir, os.path.join(work, "out"))


def main(rawdir, workdir):
    failures = 0
    base = os.path.join(workdir, "baseline")
    shutil.rmtree(base, ignore_errors=True)
    shutil.copytree(rawdir, base)
    v0 = run(base, base)
    exp0 = {"S4": "BOUND-BELOW-MARGIN", "S3": "NOT-CERTIFIED", "S2": "BOUND-BELOW-MARGIN"}
    ok = all(v0.get(k) == e for k, e in exp0.items())
    failures += not ok
    print("baseline,%s,%s" % (";".join("%s=%s" % (k, v0.get(k)) for k in exp0), "PASS" if ok else "FAIL"))
    for i, (name, fn, tr, cells) in enumerate(MUT):
        d = os.path.join(workdir, "m%02d" % i)
        shutil.rmtree(d, ignore_errors=True)
        shutil.copytree(rawdir, d)
        path = os.path.join(d, fn)
        lines = open(path).readlines()
        new = tr(lines)
        if new is None:
            os.remove(path)
        else:
            changed = new != lines
            open(path, "w").writelines(new)
            if not changed:
                print("m%02d,%s,mutation did not change the file,FAIL" % (i, name)); failures += 1; continue
        try:
            v = run(d, d)
        except Exception as ex:     # a crash is also fail-closed, but is recorded separately
            print("m%02d,%s,combiner raised %r,FAIL" % (i, name, ex)); failures += 1; continue
        ok = all(v.get(c) in ("NOT-CERTIFIED", "NOT-RUN (operational)") for c in cells)
        failures += not ok
        print("m%02d,%s,%s,%s" % (i, name, ";".join("%s=%s" % (c, v.get(c)) for c in cells), "PASS (rejected)" if ok else "FAIL (certified)"))
    print("SUMMARY,%d mutations + baseline,%d failures" % (len(MUT), failures))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
