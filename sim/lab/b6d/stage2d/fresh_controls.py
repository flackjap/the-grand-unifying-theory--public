#!/usr/bin/env python3
"""B6d stage 2d, revision r2: fail-closed negative controls of `run_stage2d.py analyze` in fresh-run mode
(review findings F2 and F4 of t1212-65899e, plus the r1 controls). No solve.

Each case copies the four committed stage-2d inputs (gate.csv, ck_rows.csv, timing.csv, derivation.csv) into its own
directory under $LAB_SCRATCH/b6d2d_controls/, applies ONE stated mutation, runs
    B6D2D_OUT=<dir> python3 -IB sim/lab/b6d/stage2d/run_stage2d.py analyze
and compares the exit status (and a required output marker) with the expected one. Writes
data/lab/b6d/stage2d/fresh_controls.csv (LF). Exit 0 only if every case behaves as expected.
Run from the repository root:  python3 -IB sim/lab/b6d/stage2d/fresh_controls.py
"""
import csv
import os
import shutil
import subprocess
import sys

ROOT = os.getcwd()
SCRATCH = os.environ.get("LAB_SCRATCH", os.path.join(ROOT, "data/lab/scratch"))
BASE = os.path.join(SCRATCH, "b6d2d_controls")
SRC = "data/lab/b6d/stage2d"
DRV = "sim/lab/b6d/stage2d/run_stage2d.py"
INPUTS = ("gate.csv", "ck_rows.csv", "timing.csv", "derivation.csv")
TARGET = "S150_H16__two_25__two__tol1e-11"   # a completed, converged stage-2d solve (the pilot)


def rows(p):
    return list(csv.reader(open(p)))


def wrows(p, rr):
    with open(p, "w", newline="") as f:
        csv.writer(f, lineterminator="\n").writerows(rr)


def set_field(d, job, field, value):
    rr = rows(os.path.join(d, "ck_rows.csv"))
    k = rr[0].index(field)
    hit = [r for r in rr[1:] if r[0] == job]
    assert len(hit) == 1
    hit[0][k] = value
    wrows(os.path.join(d, "ck_rows.csv"), rr)


def drop_row(d, job):
    rr = rows(os.path.join(d, "ck_rows.csv"))
    wrows(os.path.join(d, "ck_rows.csv"), [r for r in rr if r[0] != job])


def gate_summary_only(d):
    wrows(os.path.join(d, "gate.csv"), [["SUMMARY", "", "PASS"]])


def gate_header_summary_only(d):
    rr = rows(os.path.join(d, "gate.csv"))
    wrows(os.path.join(d, "gate.csv"), [rr[0], rr[-1]])


def gate_one_row_diff(d):
    rr = rows(os.path.join(d, "gate.csv"))
    rr[3][2], rr[3][4] = "DIFF", "E_tot"
    wrows(os.path.join(d, "gate.csv"), rr)


def gate_one_row_dropped(d):
    rr = rows(os.path.join(d, "gate.csv"))
    wrows(os.path.join(d, "gate.csv"), rr[:2] + rr[3:])


def gate_summary_fail(d):
    rr = rows(os.path.join(d, "gate.csv"))
    rr[-1][2] = "FAIL"
    wrows(os.path.join(d, "gate.csv"), rr)


def rm(name):
    return lambda d: os.remove(os.path.join(d, name))


# (case, mutation, expected exit, marker that must appear in stdout)
CASES = [
    ("complete_inputs", None, 0, "VERDICT X3 limit: UNDECIDED"),
    ("empty_dir", "all", 3, "ANALYZE ABORTED"),
    ("no_ck_rows", rm("ck_rows.csv"), 3, "ANALYZE ABORTED"),
    ("one_solve_row_removed", lambda d: drop_row(d, TARGET), 4, "S150_H16/two"),
    ("converged_set_0_one_row (F2)", lambda d: set_field(d, TARGET, "converged", "0"), 4,
     "S150_H16/two:NOT-CONVERGED"),
    ("done_set_0_one_row", lambda d: set_field(d, TARGET, "done", "0"), 4, "S150_H16/two"),
    ("gate_single_SUMMARY_PASS_line (F4)", gate_summary_only, 1, "gate not certified"),
    ("gate_header_plus_SUMMARY_PASS (F4)", gate_header_summary_only, 1, "gate not certified"),
    ("gate_one_row_DIFF_SUMMARY_PASS (F4)", gate_one_row_diff, 1, "gate not certified"),
    ("gate_one_row_dropped_SUMMARY_PASS (F4)", gate_one_row_dropped, 1, "gate not certified"),
    ("gate_SUMMARY_FAIL", gate_summary_fail, 1, "UNCERTIFIED"),
]


def main():
    shutil.rmtree(BASE, ignore_errors=True)
    out = [["case", "expected_exit", "exit", "marker", "marker_found", "result"]]
    ok_all = True
    for i, (name, mut, want, marker) in enumerate(CASES):
        d = os.path.join(BASE, "c%02d" % i)
        os.makedirs(d)
        if mut != "all":
            for f in INPUTS:
                shutil.copyfile(os.path.join(SRC, f), os.path.join(d, f))
            if mut is not None:
                mut(d)
        env = dict(os.environ, B6D2D_OUT=d, LAB_SCRATCH=SCRATCH)
        p = subprocess.run([sys.executable, "-IB", DRV, "analyze"], env=env, capture_output=True, text=True)
        found = marker in p.stdout
        ok = p.returncode == want and found
        ok_all &= ok
        out.append([name, want, p.returncode, marker, int(found), "PASS" if ok else "FAIL"])
    out.append(["SUMMARY", "", "", "", "", "PASS" if ok_all else "FAIL"])
    wrows(os.path.join(SRC, "fresh_controls.csv"), out)
    for r in out:
        print(",".join(str(x) for x in r))
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main())
