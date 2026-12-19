#!/usr/bin/env python3
"""Discriminating controls for compare.py (PREREG.md P7 of reexec-stage2d-t1219-df340f). Scratch copies only.

  python3 -I controls.py <scratch_dir> <controls.log>
Reads the committed data/lab/b6d/stage2d (never writes there). Exit 0 iff every control behaves as pre-registered.
"""
import csv
import json
import os
import shutil
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compare  # noqa: E402

REF = "data/lab/b6d/stage2d"
PHASES = ["build", "derive", "gate", "pilot", "ladder S125_H16", "ladder S150_H20", "ladder S150_H16", "ckrows",
          "analyze"]


def fresh(base, name):
    d = os.path.join(base, name)
    if os.path.exists(d):
        shutil.rmtree(d)
    os.makedirs(d)
    for f in compare.FILES:
        shutil.copyfile(os.path.join(REF, f), os.path.join(d, f))
    runs = [{"phase": p, "exit": 0, "killed_at_cap": False} for p in PHASES]
    json.dump(runs, open(os.path.join(d, "runs.json"), "w"))
    return d


def edit_csv(p, fn):
    rows = list(csv.reader(open(p, newline="")))
    fn(rows)
    with open(p, "w", newline="") as fh:
        csv.writer(fh, lineterminator="\n").writerows(rows)


def main(base, logp):
    log, ok = [], True

    def run(name, d, expect, desc):
        nonlocal ok
        v, why = compare.compare(REF, d, os.path.join(d, "_logs"), os.path.join(d, "runs.json"))
        good = v == expect
        ok &= good
        log.append("%s | %s | expected %s | got %s | %s | %s" % (name, desc, expect, v, "OK" if good else "WRONG", why))

    # K0: every committed reference compared with itself
    run("K0", fresh(base, "K0"), "REPRODUCED-BYTE-IDENTICAL", "committed references vs unmodified copies")
    for f in compare.FILES:  # per-file self-identity
        same = compare.sha(os.path.join(REF, f)) == compare.sha(os.path.join(base, "K0", f))
        ok &= same
        log.append("K0.%s | self-compare sha256 | %s" % (f, "BYTE-IDENTICAL" if same else "DIFFERENT"))
    # K1: one ck_rows numeric cell (E_tot of the first data row, last digit)
    d = fresh(base, "K1")
    def k1(rows):
        j = rows[0].index("E_tot"); v = rows[1][j]; rows[1][j] = v[:-5] + ("7" if v[-5] != "7" else "8") + v[-4:]
    edit_csv(os.path.join(d, "ck_rows.csv"), k1)
    run("K1", d, "NOT-REPRODUCED", "ck_rows.csv E_tot row 1 one mantissa digit altered")
    # K2: extrapolation x_inf cell
    d = fresh(base, "K2")
    def k2(rows):
        j = rows[0].index("x_inf"); rows[1][j] = rows[1][j][:-1] + ("1" if rows[1][j][-1] != "1" else "2")
    edit_csv(os.path.join(d, "extrapolation.csv"), k2)
    run("K2", d, "NOT-REPRODUCED", "extrapolation.csv x_inf row 1 last digit altered")
    # K3: UNDECIDED verdict line changed
    d = fresh(base, "K3")
    p = os.path.join(d, "summary.txt")
    s = open(p).read()
    assert "VERDICT X3 limit: UNDECIDED\n" in s
    open(p, "w").write(s.replace("VERDICT X3 limit: UNDECIDED\n", "VERDICT X3 limit: BOUND-HOLDS-IN-LIMIT\n"))
    run("K3", d, "NOT-REPRODUCED", "summary.txt 'VERDICT X3 limit: UNDECIDED' changed")
    # K4: gate PASS -> FAIL
    d = fresh(base, "K4")
    def k4(rows):
        for r in rows:
            if r and r[0] == "SUMMARY":
                assert r[2] == "PASS"; r[2] = "FAIL"
    edit_csv(os.path.join(d, "gate.csv"), k4)
    run("K4", d, "NOT-REPRODUCED", "gate.csv SUMMARY PASS changed to FAIL")
    # K5: missing output file
    d = fresh(base, "K5")
    os.remove(os.path.join(d, "extrapolation.csv"))
    run("K5", d, "NOT-DETERMINED (operational)", "extrapolation.csv removed")
    # K6: timing-only change
    d = fresh(base, "K6")
    def k6t(rows):
        j = rows[0].index("wall_s")
        for r in rows[1:]:
            r[j] = "%.3f" % (float(r[j]) * 1.37)
    edit_csv(os.path.join(d, "timing.csv"), k6t)
    def k6c(rows):
        j = rows[0].index("wall_s")
        for r in rows[1:]:
            r[j] = r[j] + "1"
    edit_csv(os.path.join(d, "ck_rows.csv"), k6c)
    def k6g(rows):
        for r in rows:
            if r and r[0] == "SUMMARY":
                r[4] = "wall 29.9s"
    edit_csv(os.path.join(d, "gate.csv"), k6g)
    def k6p(rows):
        rows[1][0] = "2026-12-19T00:00:00Z"; rows[1][2] = "99.999"; rows[1][5] = "999.9"; rows[1][6] = "99.9"
    edit_csv(os.path.join(d, "pilot.csv"), k6p)
    p = os.path.join(d, "summary.txt")
    L = open(p).read().splitlines()
    L = [("Solve wall time used (gate + pilot + ladder commands): 1234.5 s of 1800 s"
          if l.startswith("Solve wall time used") else l) for l in L]
    open(p, "w").write("\n".join(L) + "\n")
    run("K6", d, "REPRODUCED-WITHIN-TOLERANCE", "timing-only change (timing.csv, ck_rows wall_s, gate wall text, "
        "pilot timing columns, summary wall line)")
    # K7: an operational phase failure in runs.json with otherwise identical files
    d = fresh(base, "K7")
    runs = json.load(open(os.path.join(d, "runs.json"))); runs[6]["exit"] = "killed-at-cap"
    runs[6]["killed_at_cap"] = True
    json.dump(runs, open(os.path.join(d, "runs.json"), "w"))
    run("K7", d, "NOT-DETERMINED (operational)", "ladder S150_H16 recorded as killed at cap")
    log.append("ALL CONTROLS AS PRE-REGISTERED: %s" % ("YES" if ok else "NO"))
    open(logp, "w").write("\n".join(log) + "\n")
    print("\n".join(log))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
