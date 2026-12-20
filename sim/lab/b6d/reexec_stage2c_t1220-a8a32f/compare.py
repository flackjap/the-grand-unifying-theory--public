#!/usr/bin/env python3
"""Mechanical comparison of regenerated B6d stage-2c outputs (and the chain item) with the committed references
(task t1220-a8a32f). Implements PREREG.md P4-P6 exactly. Standard library only.

  python3 -I compare.py <ref2c_dir> <cand2c_dir> <ref2d_summary> <cand2d_summary> <log_dir> <runs.json>
Writes <log_dir>/cmp_<file>.txt per reference file, <log_dir>/cmp_chain.txt and <log_dir>/verdicts.csv.
Revision r1 (AMENDMENT-A1.md): verdicts.csv column `verdict` uses the task file's exclusion list (governing; pilot
`decision` binding); column `verdict_sealed_P4` keeps the sealed PREREG.md P4 rule. Header cells are always binding.
Revision r2 (AMENDMENT-A2.md): regenerated rerun_* timing rows are binding under both rules (A2.1); within-phase order
differences are listed per position (A2.2).
"""
import collections
import csv
import hashlib
import json
import os
import sys

FILES = ["tolerance.csv", "ladder.csv", "extrapolation.csv", "control.csv", "rescore.csv", "repro.csv",
         "pilot.csv", "ck_rows.csv", "summary.txt", "timing.csv", "rerun_check.csv", "manifest_check.csv"]
# producing phases per item (for INCOMPLETE); every solve phase feeds analyze-derived items
SOLVE = ["build", "repro", "pilot", "tol", "ladder S100_H20", "ladder S125_H25", "ladder S125_H20",
         "ladder S150_H25", "ladder S125_H16", "ladder S150_H20", "ladder S150_H16"]
ANA = SOLVE + ["repro-summary", "analyze", "analyze#2"]
PRODUCERS = {"tolerance.csv": ANA, "ladder.csv": ANA, "extrapolation.csv": ANA, "control.csv": ["analyze#2"],
             "rescore.csv": ANA, "repro.csv": ["build", "repro", "repro-summary"], "pilot.csv": ["build", "pilot"],
             "ck_rows.csv": SOLVE + ["stage-r1", "ckrows"],
             "summary.txt": ANA + ["stage-r1", "ckrows", "rerun-check"],
             "timing.csv": SOLVE, "rerun_check.csv": ANA + ["stage-r1", "ckrows", "rerun-check"],
             "manifest_check.csv": ["manifest"], "C": ANA + ["stage-r1", "ckrows", "rerun-check", "chain"]}
D0_SKIPS = {"ladder_S125_H16", "ladder_S150_H20", "ladder_S150_H16"}
CHAIN_LINES = ["X3 limit tc:", "X3 limit or:", "VERDICT X3 limit:", "VERDICT BC comparison:"]


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def rcsv(p):
    return list(csv.reader(open(p, newline="")))


# Amendment A1 (review r1, F1): the task file's explicit exclusion list governs the verdict. It excludes only
# wall_s, utc/start times, t_p_s, T_proj_s, used_s, compute-used lines and the summary 'Mode:' line, so the pilot.csv
# `decision` column is BINDING under the governing rule "task". Rule "prereg" is the sealed PREREG.md P4 (decision
# excluded); it is still computed and reported alongside. No other field class differs between the two rules.
PILOT_EXCL = {"task": ("utc", "t_p_s", "T_proj_s", "used_s"),
              "prereg": ("utc", "t_p_s", "T_proj_s", "used_s", "decision")}


def excluded_cell(fname, header, row, j, i=None, rule="task"):
    if i == 0:  # fix F3 (review r1): header cells are always binding (P4), never excluded by a column rule
        return False
    col = header[j] if j < len(header) else ""
    if fname == "ck_rows.csv":
        return col == "wall_s"
    if fname == "repro.csv":
        return bool(row) and row[0] == "SUMMARY" and j == 6
    if fname == "pilot.csv":
        return col in PILOT_EXCL[rule]
    return False


def cmp_cells(fname, R, C, rule="task"):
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
            key = "row %d (%s) col %s: committed %r regenerated %r" % (i, (r or c or ["?"])[0],
                                                                       hdr[j] if j < len(hdr) else j, a, b)
            (excl if excluded_cell(fname, hdr, r or c, j, i, rule) else bind).append(key)
    return bind, info, excl


def cmp_timing(R, C):
    bind, info, excl = [], [], []
    if R[0] != C[0]:
        bind.append("header %r vs %r" % (R[0], C[0]))
    h = R[0]
    ix = [h.index(k) for k in ("phase", "job", "exit", "killed")]
    rr = [r for r in R[1:] if not r[0].startswith("rerun_")]
    info += ["committed r1 row (D3, not re-executed): %s" % ",".join(r) for r in R[1:] if r[0].startswith("rerun_")]
    cc = [r for r in C[1:] if not r[0].startswith("rerun_")]
    # fix F2 (review of r1; AMENDMENT-A2.md A2.1): the D3 exemption is reference-side only. D3 states that the
    # regenerated sequence has no rerun_* rows, so any regenerated rerun_* row is a binding difference (both rules).
    bind += ["unexpected regenerated rerun_* row (A2.1): %s" % ",".join(r) for r in C[1:] if r[0].startswith("rerun_")]
    seq = lambda rows: [p for k, p in enumerate(r[0] for r in rows) if k == 0 or rows[k - 1][0] != p]
    if seq(rr) != seq(cc):
        bind.append("phase sequence %s vs %s" % (seq(rr), seq(cc)))
    mr = collections.Counter(tuple(r[k] for k in ix) for r in rr)
    mc = collections.Counter(tuple(r[k] for k in ix) for r in cc)
    for k in sorted(set(mr) | set(mc)):
        if mr[k] != mc[k]:
            bind.append("(phase,job,exit,killed)=%s: committed count %d regenerated count %d" % (k, mr[k], mc[k]))
    # information: order within phase; excluded: timing cells
    ordr = [tuple(r[k] for k in ix) for r in rr]
    ordc = [tuple(r[k] for k in ix) for r in cc]
    if ordr != ordc and mr == mc:
        # fix F3 (review of r1; AMENDMENT-A2.md A2.2): one information-only entry per differing position
        for k, (x, y) in enumerate(zip(ordr, ordc)):
            if x != y:
                info.append("within-phase order (completion order; information only): position %d (1-based, "
                            "non-rerun rows) committed (%s, %s) regenerated (%s, %s)" % (k + 1, x[0], x[1], y[0], y[1]))
    key = lambda r: (r[0], r[1])
    dc = {key(r): r for r in cc}
    for r in rr:
        c = dc.get(key(r))
        if c is None:
            continue
        for col in ("start_utc", "wall_s"):
            j = h.index(col)
            if r[j] != c[j]:
                excl.append("%s/%s %s: committed %r regenerated %r" % (r[0], r[1], col, r[j], c[j]))
    return bind, info, excl


def summary_lines(p):
    return [l for l in open(p).read().splitlines()
            if not l.startswith("Mode: clean tree") and not l.startswith("Compute used")]


def cmp_summary(rp, cp):
    bind, info, excl = [], [], []
    for p, tag in ((rp, "committed"), (cp, "regenerated")):
        for l in open(p).read().splitlines():
            if l.startswith("Mode: clean tree") or l.startswith("Compute used"):
                excl.append("%s excluded line: %r" % (tag, l))
    R, C = summary_lines(rp), summary_lines(cp)
    if len(R) != len(C):
        bind.append("line count after exclusions %d vs %d" % (len(R), len(C)))
    for i in range(max(len(R), len(C))):
        a = R[i] if i < len(R) else "<absent>"
        b = C[i] if i < len(C) else "<absent>"
        if a != b:
            bind.append("line %d (after exclusions): committed %r | regenerated %r" % (i + 1, a, b))
    # excluded lines that are identical are not differences
    ex_r = [l for l in open(rp).read().splitlines() if l not in open(cp).read().splitlines()
            and (l.startswith("Mode: clean tree") or l.startswith("Compute used"))]
    ex_c = [l for l in open(cp).read().splitlines() if l not in open(rp).read().splitlines()
            and (l.startswith("Mode: clean tree") or l.startswith("Compute used"))]
    excl = ["committed only: %r" % l for l in ex_r] + ["regenerated only: %r" % l for l in ex_c]
    return bind, info, excl


def operational(runs_path, cand):
    runs = json.load(open(runs_path))
    st = {r["phase"]: r for r in runs if r["phase"] != "seal"}
    probs = {}
    for r in st.values():
        if r["killed_at_cap"] or r["exit"] != 0:
            probs[r["phase"]] = "phase %s exit %s killed_at_cap %s" % (r["phase"], r["exit"], r["killed_at_cap"])
    tp = os.path.join(cand, "timing.csv")
    if os.path.exists(tp):
        for r in csv.DictReader(open(tp)):
            ph = r["phase"].replace("ladder_", "ladder ")
            if r["job"] == "__skipped__" and r["phase"] not in D0_SKIPS:
                probs[ph] = "non-D0 skip %s" % r["phase"]
            elif r["killed"] == "True":  # fix F-K7: P5 lists driver-killed jobs, not non-zero job exits
                probs[ph] = "driver job %s/%s exit=%s killed=%s" % (r["phase"], r["job"], r["exit"], r["killed"])
    return st, probs


def item_verdict(same, bind, incomplete):
    # fix F-K12: an operational failure of a producing phase makes the item INCOMPLETE even if bytes match (P5, P7 K12)
    if same and not incomplete:
        return "REPRODUCED-BYTE-IDENTICAL"
    if bind and not incomplete:
        return "NOT-REPRODUCED"
    if incomplete:
        return "INCOMPLETE"
    return "REPRODUCED-WITHIN-TOLERANCE"


def compare(ref, cand, ref2d, cand2d, logdir, runs_path):
    os.makedirs(logdir, exist_ok=True)
    st, probs = operational(runs_path, cand)
    rows = [["item", "present", "byte_identical", "n_binding_diff", "n_info_diff", "n_excluded_diff", "verdict",
             "operational_note", "verdict_sealed_P4"]]
    verdicts = []
    for f in FILES + ["C"]:
        missing_phase = [p for p in PRODUCERS[f] if p not in st]
        opn = [probs[p] for p in PRODUCERS[f] if p in probs] + ["phase %s not run" % p for p in missing_phase]
        if f == "C":
            rp, cp = ref2d, cand2d
            name = "cmp_chain.txt"
        else:
            rp, cp = os.path.join(ref, f), os.path.join(cand, f)
            name = "cmp_" + f.replace(".", "_") + ".txt"
        lines = ["compare %s: committed %s vs regenerated %s" % (f, rp, cp)]
        if not os.path.exists(cp):
            v = "INCOMPLETE"
            lines.append("RESULT: %s (regenerated output missing; operational)" % v)
            rows.append([f, 0, 0, "", "", "", v, "; ".join(opn + ["missing output"]), v])
            verdicts.append((v, v))
            open(os.path.join(logdir, name), "w").write("\n".join(lines) + "\n")
            continue
        same = sha(rp) == sha(cp)
        lines.append("sha256 committed %s regenerated %s" % (sha(rp), sha(cp)))
        if f == "C":
            R, C = open(rp).read().splitlines(), open(cp).read().splitlines()
            b, i, e = [], [], []
            for pre in CHAIN_LINES:
                a = [l for l in R if l.startswith(pre)]
                c = [l for l in C if l.startswith(pre)]
                lines.append("binding line %r: committed %r regenerated %r -> %s" % (
                    pre, a, c, "IDENTICAL" if (a == c and len(a) == 1) else "DIFF"))
                if not (a == c and len(a) == 1):
                    b.append("line %r: committed %r regenerated %r" % (pre, a, c))
            if not same:
                for k in range(max(len(R), len(C))):
                    x = R[k] if k < len(R) else "<absent>"
                    y = C[k] if k < len(C) else "<absent>"
                    if x != y and not any(x.startswith(p) or y.startswith(p) for p in CHAIN_LINES):
                        i.append("line %d: committed %r | regenerated %r" % (k + 1, x, y))
            same = same and not b
        elif same:
            b, i, e = [], [], []
        elif f == "timing.csv":
            b, i, e = cmp_timing(rcsv(rp), rcsv(cp))
        elif f == "summary.txt":
            b, i, e = cmp_summary(rp, cp)
        else:
            b, i, e = cmp_cells(f, rcsv(rp), rcsv(cp), "task")
        # sealed PREREG.md P4 rule, reported alongside (differs from the governing task rule only for pilot.csv)
        bp, ep = b, e
        if not same and f not in ("C", "timing.csv", "summary.txt"):
            bp, _, ep = cmp_cells(f, rcsv(rp), rcsv(cp), "prereg")
        v = item_verdict(same, b, bool(opn))
        vp = item_verdict(same, bp, bool(opn))
        lines += ["classification rule: task-file exclusion list (governing, Amendment A1); "
                  "sealed PREREG.md P4 result reported at the end"]
        lines += ["binding differences: %d" % len(b)] + ["  B " + x for x in b]
        lines += ["information-only differences: %d" % len(i)] + ["  I " + x for x in i]
        lines += ["excluded differences: %d" % len(e)] + ["  E " + x for x in e]
        lines += ["operational: %s" % ("; ".join(opn) if opn else "none"), "RESULT: " + v]
        if (bp, ep) != (b, e):
            lines += ["sealed PREREG.md P4 rule (superseded for the verdict by A1): binding %d, excluded %d; "
                      "cells classified differently:" % (len(bp), len(ep))]
            lines += ["  P4-E (task rule B) " + x for x in b if x not in bp]
        lines += ["RESULT under sealed PREREG.md P4: " + vp]
        rows.append([f, 1, int(sha(rp) == sha(cp)), len(b), len(i), len(e), v, "; ".join(opn), vp])
        verdicts.append((v, vp))
        open(os.path.join(logdir, name), "w").write("\n".join(lines) + "\n")

    def overall(vs):
        for k in ("NOT-REPRODUCED", "INCOMPLETE", "REPRODUCED-WITHIN-TOLERANCE"):
            if k in vs:
                return k
        return "REPRODUCED-BYTE-IDENTICAL"
    ov = overall([v for v, _ in verdicts])
    ovp = overall([vp for _, vp in verdicts])
    rows.append(["OVERALL", "", "", "", "", "", ov, "deviations D0-D3 disclosed in PREREG.md P3; governing rule A1",
                 ovp])
    with open(os.path.join(logdir, "verdicts.csv"), "w", newline="") as fh:
        csv.writer(fh, lineterminator="\n").writerows(rows)
    return ov, rows


if __name__ == "__main__":
    a = sys.argv[1:]
    ov, rows = compare(*a[:6])
    for r in rows:
        print(",".join(str(x) for x in r))
