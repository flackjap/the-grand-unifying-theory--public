#!/usr/bin/env python3
"""Mechanical comparison of regenerated B6d stage-2d outputs with the committed references (task t1219-df340f).

  python3 -I compare.py <ref_dir> <cand_dir> <log_dir> [<runs.json>]
Writes <log_dir>/cmp_<file>.txt per compared file and <log_dir>/verdicts.csv; prints the verdict.
The rules implement PREREG.md sections P4-P6 of reexec-stage2d-t1219-df340f exactly. Standard library only.
"""
import csv
import hashlib
import json
import os
import re
import sys

FILES = ["ck_rows.csv", "gate.csv", "ladder.csv", "extrapolation.csv", "control.csv", "derivation.csv",
         "pilot.csv", "summary.txt", "timing.csv"]
EXCLUDED_FILES = {"timing.csv"}                     # whole file excluded (wall times), compared for information
SUMMARY_BINDING = ["Reproduction gate", "Discriminating control", "X3 limit tc:", "X3 limit or:",
                   "VERDICT X3 limit:", "VERDICT BC comparison:", "Per-grid ", "  "]
SUMMARY_EXCLUDED = ["Solve wall time used"]
NUM = re.compile(r"^[+-]?(\d+\.?\d*|\.\d+)([eE][+-]?\d+)?$")


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def rcsv(p):
    return list(csv.reader(open(p, newline="")))


def hpu(a, b):
    """information only: b within half a unit of the last printed digit of a"""
    if not (NUM.match(a) and NUM.match(b)):
        return "non-numeric"
    m = a.lower().split("e")
    mant, ex = m[0], int(m[1]) if len(m) > 1 else 0
    dec = len(mant.split(".")[1]) if "." in mant else 0
    return "HPU-ok" if abs(float(a) - float(b)) <= 0.5 * 10 ** (ex - dec) * (1 + 1e-9) else "HPU-fail"


def excluded_cell(fname, header, row, j):
    col = header[j] if j < len(header) else ""
    if fname == "ck_rows.csv":
        return col == "wall_s"
    if fname == "gate.csv":
        return row and row[0] == "SUMMARY" and col == "differing_fields"   # 'wall 21.6s'
    if fname == "pilot.csv":
        return col in ("utc", "t_p_s", "T_proj_s", "used_s", "decision")
    return False


def info_cell(fname, row):
    return fname == "derivation.csv" and len(row) > 1 and row[1] == "quad_check"


def cmp_csv(fname, ref, cand, log):
    R, C = rcsv(ref), rcsv(cand)
    bind, info, excl = [], [], []
    if len(R) != len(C):
        bind.append("row count %d vs %d" % (len(R), len(C)))
    hdr = R[0] if R else []
    for i in range(max(len(R), len(C))):
        r = R[i] if i < len(R) else []
        c = C[i] if i < len(C) else []
        if len(r) != len(c):
            bind.append("row %d: %d vs %d cells" % (i, len(r), len(c)))
        for j in range(max(len(r), len(c))):
            a = r[j] if j < len(r) else "<absent>"
            b = c[j] if j < len(c) else "<absent>"
            if a == b:
                continue
            key = "row %d (%s) col %s: committed %r regenerated %r [%s]" % (
                i, r[0] if r else "?", hdr[j] if j < len(hdr) else j, a, b, hpu(a, b))
            if excluded_cell(fname, hdr, r, j):
                excl.append(key)
            elif info_cell(fname, r):
                info.append(key)
            else:
                bind.append(key)
    return bind, info, excl


def cmp_summary(ref, cand):
    R = open(ref).read().splitlines()
    C = open(cand).read().splitlines()
    bind, info, excl = [], [], []

    def cls(l):
        if any(l.startswith(p) for p in SUMMARY_EXCLUDED):
            return "excl"
        if any(l.startswith(p) for p in SUMMARY_BINDING) or l.startswith("OPERATIONAL"):
            return "bind"
        return "info"
    if len(R) != len(C):
        bind.append("line count %d vs %d" % (len(R), len(C)))
    for i in range(max(len(R), len(C))):
        a = R[i] if i < len(R) else "<absent>"
        b = C[i] if i < len(C) else "<absent>"
        if a == b:
            continue
        k = cls(a if a != "<absent>" else b)
        if k == "bind" or cls(b) == "bind":
            k = "bind"
        {"bind": bind, "info": info, "excl": excl}[k].append(
            "line %d: committed %r | regenerated %r" % (i + 1, a, b))
    return bind, info, excl


def runs_operational(runs_path):
    """returns list of operational problems (empty if every phase exited 0 within its cap)"""
    if not runs_path:
        return []
    if not os.path.exists(runs_path):
        return ["runs.json missing"]
    runs = json.load(open(runs_path))
    want = ["build", "derive", "gate", "pilot", "ladder S125_H16", "ladder S150_H20", "ladder S150_H16", "ckrows",
            "analyze"]
    probs = []
    if [r["phase"] for r in runs] != want:
        probs.append("phase list %s != pre-registered order" % [r["phase"] for r in runs])
    for r in runs:
        if r["killed_at_cap"] or r["exit"] != 0:
            probs.append("phase %s exit %s killed_at_cap %s" % (r["phase"], r["exit"], r["killed_at_cap"]))
    return probs


def gate_substantive_fail(cand):
    """P5 exception: gate.csv present, 8 comparison rows, none JOB-FAILED/MISSING, at least one DIFF"""
    p = os.path.join(cand, "gate.csv")
    if not os.path.exists(p):
        return False
    rows = [r for r in rcsv(p)[1:] if r and r[0] != "SUMMARY"]
    return len(rows) == 8 and all(r[2] in ("IDENTICAL", "DIFF") for r in rows) and any(r[2] == "DIFF" for r in rows)


def timing_operational(cand):
    p = os.path.join(cand, "timing.csv")
    if not os.path.exists(p):
        return []
    return ["timing.csv: %s %s exit=%s killed=%s" % (r["phase"], r["job"], r["exit"], r["killed"])
            for r in csv.DictReader(open(p)) if r["job"] == "__skipped__" or r["killed"] == "True"
            or r["exit"] != "0"]


def compare(ref, cand, logdir, runs_path=None):
    os.makedirs(logdir, exist_ok=True)
    rows = [["file", "present", "byte_identical", "n_binding_diff", "n_info_diff", "n_excluded_diff", "file_result"]]
    missing, allbyte, anybind = [], True, False
    for f in FILES:
        rp, cp = os.path.join(ref, f), os.path.join(cand, f)
        lines = ["compare %s: committed %s vs regenerated %s" % (f, rp, cp)]
        if not os.path.exists(cp):
            missing.append(f); allbyte = False
            lines.append("RESULT: MISSING (operational)")
            rows.append([f, 0, 0, "", "", "", "MISSING"])
            open(os.path.join(logdir, "cmp_" + f.replace(".", "_") + ".txt"), "w").write("\n".join(lines) + "\n")
            continue
        same = sha(rp) == sha(cp)
        lines.append("sha256 committed %s regenerated %s" % (sha(rp), sha(cp)))
        if same:
            b, i, e = [], [], []
        elif f in EXCLUDED_FILES:
            b, i, e = [], [], ["whole file excluded (wall times)"]
            b0, i0, e0 = cmp_csv(f, rp, cp, None)
            e += ["(info) " + x for x in b0 + i0 + e0][:200]
        elif f == "summary.txt":
            b, i, e = cmp_summary(rp, cp)
        else:
            b, i, e = cmp_csv(f, rp, cp, None)
        allbyte &= same
        anybind |= bool(b)
        res = "BYTE-IDENTICAL" if same else ("BINDING-DIFF" if b else "BINDING-IDENTICAL")
        lines += ["binding differences: %d" % len(b)] + ["  B " + x for x in b]
        lines += ["information-only differences: %d" % len(i)] + ["  I " + x for x in i]
        lines += ["excluded differences: %d" % len(e)] + ["  E " + x for x in e]
        lines.append("RESULT: " + res)
        rows.append([f, 1, int(same), len(b), len(i), len(e), res])
        open(os.path.join(logdir, "cmp_" + f.replace(".", "_") + ".txt"), "w").write("\n".join(lines) + "\n")
    ops = runs_operational(runs_path) + timing_operational(cand)
    if gate_substantive_fail(cand):
        verdict, why = "NOT-REPRODUCED", "reproduction gate DIFF on completed solves (P5 exception)"
    elif ops or missing:
        verdict, why = "NOT-DETERMINED (operational)", "; ".join(ops + ["missing " + m for m in missing])
    elif allbyte:
        verdict, why = "REPRODUCED-BYTE-IDENTICAL", "all compared files byte-identical"
    elif not anybind:
        verdict, why = "REPRODUCED-WITHIN-TOLERANCE", "all binding fields string-identical; only excluded/info differ"
    else:
        verdict, why = "NOT-REPRODUCED", "binding field difference(s)"
    rows.append(["VERDICT", "", "", "", "", "", verdict])
    rows.append(["REASON", "", "", "", "", "", why])
    with open(os.path.join(logdir, "verdicts.csv"), "w", newline="") as fh:
        csv.writer(fh, lineterminator="\n").writerows(rows)
    return verdict, why


if __name__ == "__main__":
    a = sys.argv[1:]
    v, w = compare(a[0], a[1], a[2], a[3] if len(a) > 3 else None)
    print("VERDICT:", v, "--", w)
