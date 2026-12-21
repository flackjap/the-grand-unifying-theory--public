#!/usr/bin/env python3
"""Discriminating controls for compare.py (PREREG sec. 7), task t1221-6e3d9b.

Standard library only. Run from the repository root with python3 -I after compare.py.
Perturbed copies of the regenerated files are written ONLY to $LAB_SCRATCH/reexec12a_t1221/controls/;
the result is written to data/lab/b6d/reexec_stage1_2a-t1221-6e3d9b/controls.txt.
"""
import csv
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compare as C  # noqa: E402

SCR = os.path.join(os.environ.get("LAB_SCRATCH", "data/lab/scratch"), "reexec12a_t1221", "controls")


def perturb_csv(src, dst, match, col, factor):
    rows = list(csv.reader(open(src, newline="")))
    h = rows[0]
    hit = 0
    old = new = None
    for r in rows[1:]:
        d = dict(zip(h, r))
        if match(d):
            i = h.index(col)
            old = r[i]
            new = "%.15e" % (float(old) * factor)
            r[i] = new
            hit += 1
    assert hit == 1, hit
    with open(dst, "w", newline="") as f:
        csv.writer(f, lineterminator="\n").writerows(rows)
    return old, new


def main():
    if os.path.exists(SCR):
        shutil.rmtree(SCR)
    os.makedirs(SCR)
    R1, R2 = os.path.join(C.REGEN, "stage1"), os.path.join(C.REGEN, "stage2")
    L = ["B6d stage 1 / 2a re-execution: discriminating controls (sim/lab/b6d/reexec_stage1_2a_t1221-6e3d9b/"
         "controls.py)", "perturbed copies live in $LAB_SCRATCH only; comparison functions are those of compare.py", ""]
    allok = True

    def rec(name, expect, got, info):
        nonlocal allok
        ok = got == expect
        allok &= ok
        L.append("%s  %s" % ("PASS" if ok else "FAIL", name))
        L.append("      expected %s, got %s | %s" % (expect, got, info))

    # C1 stage 1 ladder
    p = os.path.join(SCR, "s1_ladder_C1.csv")
    o, n = perturb_csv(os.path.join(R1, "ladder.csv"), p,
                       lambda d: d["phase"] == "ladder" and d["kind"] == "two" and float(d["R"]) == 30.0
                       and int(d["cap"]) == 1000000, "F_ext", 1 + 1e-6)
    v, det = C.csv_item(p, os.path.join(C.REF1, "ladder.csv"), drop=("wall_s",))
    rec("C1 stage-1 ladder.csv, ladder/two/R=30/cap=1e6 F_ext x(1+1e-6) -> S1-ladder", C.NR, v,
        "F_ext %s -> %s; %s" % (o, n, det[-1]))
    # C2 stage 2a ladder, X2/X3 maximising cell
    match = lambda d: d["id"] == "G_h32" and d["kind"] == "two" and float(d["R"]) == 36.0 and int(d["cap"]) == 1000000
    p2 = os.path.join(SCR, "s2_ladder_C2.csv")
    o, n = perturb_csv(os.path.join(R2, "ladder.csv"), p2, match, "F_ext", 1 + 1e-5)
    v, det = C.csv_item(p2, os.path.join(C.REF2, "ladder.csv"), drop=("wall_s",))
    rec("C2a stage-2a ladder.csv, G_h32/two/R=36/cap=1e6 F_ext x(1+1e-5) -> S2-ladder", C.NR, v,
        "F_ext %s -> %s; %s" % (o, n, det[-1]))
    v, det = C.xbounds_item(p2, os.path.join(C.REF2, "ladder.csv"), os.path.join(C.REF2, "summary.txt"))
    x3 = [d for d in det if d.startswith("X3:")][0]
    rec("C2b same perturbed ladder -> S2-Xbounds (X3 margin 0.0082 pp cell)", C.NR, v,
        x3.split("|")[0].strip() + " | failing checks: " + "; ".join(det[3:]))
    # C3 insensitivity
    p3 = os.path.join(SCR, "s2_ladder_C3.csv")
    o, n = perturb_csv(os.path.join(R2, "ladder.csv"), p3, match, "F_ext", 1 + 1e-13)
    v, det = C.csv_item(p3, os.path.join(C.REF2, "ladder.csv"), drop=("wall_s",))
    rec("C3 same cell F_ext x(1+1e-13) (inside class-P tolerance) -> S2-ladder", C.RWT, v,
        "F_ext %s -> %s (string changed: %s); %s" % (o, n, o != n, det[-1]))
    # C4 summary margin
    p4 = os.path.join(SCR, "s2_summary_C4.txt")
    t = open(os.path.join(R2, "summary.txt")).read()
    assert t.count("margin 0.0082 pp") == 1
    open(p4, "w").write(t.replace("margin 0.0082 pp", "margin 0.0092 pp"))
    v, det = C.summary_item(p4, os.path.join(C.REF2, "summary.txt"))
    rec("C4 summary.txt X3 'margin 0.0082 pp' -> 'margin 0.0092 pp' -> S2-summary", C.NR, v, "; ".join(det))
    # C5 (additional, not pre-registered): one no-flip label turned into FLIP
    p5 = os.path.join(SCR, "s2_summary_C5.txt")
    lines = t.splitlines(True)
    i = next(k for k, l in enumerate(lines) if l.startswith("  c    G_h32            R0=36 no-flip"))
    lines[i] = lines[i].replace("no-flip", "FLIP")
    open(p5, "w").write("".join(lines))
    v, det = C.noflip_item(p5, os.path.join(C.REF2, "summary.txt"))
    rec("C5 (additional, not pre-registered) no-flip table: test c G_h32 R0=36 'no-flip' -> 'FLIP' -> S2-noflip",
        C.NR, v, det[-1])
    L.append("")
    L.append("ALL CONTROLS %s" % ("BEHAVED AS STATED" if allok else "NOT ALL AS STATED"))
    open(os.path.join(C.DATA, "controls.txt"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))
    return 0 if allok else 1


if __name__ == "__main__":
    sys.exit(main())
