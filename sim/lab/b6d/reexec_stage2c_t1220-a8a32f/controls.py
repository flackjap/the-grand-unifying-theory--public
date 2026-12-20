#!/usr/bin/env python3
"""Discriminating controls K0-K12 (PREREG.md P7), K13-K16 (AMENDMENT-A1.md A1.3) and K17-K20 (AMENDMENT-A2.md A2.4)
for compare.py (task t1220-a8a32f). Scratch copies only. K0-K12 check the governing verdict column; K13-K20 check both.

  python3 -I controls.py <scratch_dir> <runs.json> <controls.log>
Reads the committed data/lab/b6d/stage2c and data/lab/b6d/stage2d/summary.txt (never writes there).
Exit 0 iff every control gives its pre-registered result.
"""
import csv
import json
import os
import shutil
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compare  # noqa: E402

REF, REF2D = "data/lab/b6d/stage2c", "data/lab/b6d/stage2d/summary.txt"


def fresh(base, name, runs):
    d = os.path.join(base, name)
    if os.path.exists(d):
        shutil.rmtree(d)
    os.makedirs(os.path.join(d, "c"))
    for f in compare.FILES:
        shutil.copyfile(os.path.join(REF, f), os.path.join(d, "c", f))
    shutil.copyfile(REF2D, os.path.join(d, "chain_summary.txt"))
    shutil.copyfile(runs, os.path.join(d, "runs.json"))
    return d


def edit_csv(p, fn):
    rows = list(csv.reader(open(p, newline="")))
    fn(rows)
    with open(p, "w", newline="") as fh:
        csv.writer(fh, lineterminator="\n").writerows(rows)


def edit_lines(p, fn):
    L = open(p).read().splitlines()
    open(p, "w", newline="\n").write("\n".join(fn(L)) + "\n")


def tedit(d, fn):
    """Post-seal harness correction r2 (REPORT.md, 'Post-seal tool corrections' item 4): timing controls start from a
    D3-shaped candidate, i.e. the committed timing.csv with its reference-side r1 rerun_* rows removed (D3: the
    regenerated sequence has none). Under A2.1 a candidate that still carries the 38 committed rerun_* rows is flagged
    for those rows alone, which made K4/K6/K20 fail and K7/K17/K18 non-discriminating (controls_first_run_r2.log).
    K19 checks that this baseline alone does not flag."""
    def g(R):
        R[:] = [r for r in R if not r[0].startswith("rerun_")]
        fn(R)
    edit_csv(os.path.join(d, "c", "timing.csv"), g)


def bump(v):
    """alter the last digit of a numeric string"""
    k = [i for i, ch in enumerate(v.split("e")[0]) if ch.isdigit()][-1]
    return v[:k] + ("1" if v[k] != "1" else "2") + v[k + 1:]


def main(base, runs, logp):
    log, ok = [], True

    def run(name, d, item, expect, desc, all_items=False):
        nonlocal ok
        ov, rows = compare.compare(REF, os.path.join(d, "c"), REF2D, os.path.join(d, "chain_summary.txt"),
                                   os.path.join(d, "_logs"), os.path.join(d, "runs.json"))
        got = {r[0]: r[6] for r in rows[1:]}
        if all_items:
            good = all(got[k] == expect for k in compare.FILES + ["C"])
            g = "all items %s" % sorted(set(got[k] for k in compare.FILES + ["C"]))
        else:
            good = got[item] == expect
            g = got[item]
        ok &= good
        log.append("%s | %s | %s expected %s | got %s | overall %s | %s" % (name, desc, item, expect, g, ov,
                                                                            "OK" if good else "WRONG"))

    run("K0", fresh(base, "K0", runs), "all", "REPRODUCED-BYTE-IDENTICAL", "no manipulation", all_items=True)
    d = fresh(base, "K1", runs)
    edit_csv(os.path.join(d, "c", "ladder.csv"), lambda R: R[1].__setitem__(R[0].index("X3"),
                                                                             bump(R[1][R[0].index("X3")])))
    run("K1", d, "ladder.csv", "NOT-REPRODUCED", "one X3 digit in ladder.csv")
    d = fresh(base, "K2", runs)
    edit_csv(os.path.join(d, "c", "tolerance.csv"), lambda R: R.pop(3))
    run("K2", d, "tolerance.csv", "NOT-REPRODUCED", "one tolerance.csv row dropped")
    d = fresh(base, "K3", runs)
    edit_lines(os.path.join(d, "c", "summary.txt"),
               lambda L: [l.replace("NOT-EXTRAPOLABLE", "UNDECIDED") if l.startswith("VERDICT X3 limit:") else l
                          for l in L])
    run("K3", d, "summary.txt", "NOT-REPRODUCED", "VERDICT X3 limit line altered")
    d = fresh(base, "K4", runs)

    def k4(R):
        R[1][R[0].index("wall_s")] = "999.999"; R[1][R[0].index("start_utc")] = "2030-01-01T00:00:00Z"
    tedit(d, k4)
    run("K4", d, "timing.csv", "REPRODUCED-WITHIN-TOLERANCE", "wall_s and start_utc of one timing row (must not flag)")
    d = fresh(base, "K5", runs)
    edit_csv(os.path.join(d, "c", "pilot.csv"), lambda R: R[1].__setitem__(R[0].index("t_p_s"), "1.000"))
    run("K5", d, "pilot.csv", "REPRODUCED-WITHIN-TOLERANCE", "pilot t_p_s altered (must not flag)")
    d = fresh(base, "K6", runs)

    def k6(R):
        R[1], R[2] = R[2], R[1]
        assert R[1][0] == R[2][0] and R[1][1] != "__command__" and R[2][1] != "__command__"
    tedit(d, k6)
    run("K6", d, "timing.csv", "REPRODUCED-WITHIN-TOLERANCE", "two job rows of one phase swapped")
    d = fresh(base, "K7", runs)
    tedit(d, lambda R: R[1].__setitem__(R[0].index("exit"), "1"))
    run("K7", d, "timing.csv", "NOT-REPRODUCED", "exit of one non-rerun job row altered")
    d = fresh(base, "K8", runs)
    edit_csv(os.path.join(d, "c", "ck_rows.csv"), lambda R: R[1].__setitem__(R[0].index("E_tot"),
                                                                              bump(R[1][R[0].index("E_tot")])))
    run("K8", d, "ck_rows.csv", "NOT-REPRODUCED", "one E_tot digit in ck_rows.csv")
    d = fresh(base, "K9", runs)
    edit_csv(os.path.join(d, "c", "ck_rows.csv"), lambda R: R[1].__setitem__(R[0].index("wall_s"), "0.0001"))
    run("K9", d, "ck_rows.csv", "REPRODUCED-WITHIN-TOLERANCE", "ck_rows wall_s altered")
    d = fresh(base, "K10", runs)
    edit_lines(os.path.join(d, "chain_summary.txt"),
               lambda L: [l.replace("BC-CONSISTENT-LIMIT", "BC-INCONSISTENT-LIMIT")
                          if l.startswith("VERDICT BC comparison:") else l for l in L])
    run("K10", d, "C", "NOT-REPRODUCED", "chain VERDICT BC comparison line altered")
    d = fresh(base, "K11", runs)
    edit_lines(os.path.join(d, "c", "summary.txt"),
               lambda L: [l.replace("1366.4", "1.0") for l in L if not l.startswith("Mode: clean tree")])
    run("K11", d, "summary.txt", "REPRODUCED-WITHIN-TOLERANCE", "Mode line removed, Compute used altered")
    d = fresh(base, "K12", runs)
    R = json.load(open(os.path.join(d, "runs.json")))
    for r in R:
        if r["phase"] == "ladder S125_H20":
            r["exit"] = 1
    json.dump(R, open(os.path.join(d, "runs.json"), "w"))
    run("K12", d, "ladder.csv", "INCOMPLETE", "runs.json: ladder S125_H20 exit 1, files unmodified")
    # ---- Amendment A1 controls (review r1, F1/F3; registered in AMENDMENT-A1.md before this code was run) ----
    log.append("-- Amendment A1 controls (K13-K16) --")

    def run_p4(name, d, item, expect_gov, expect_p4, desc):
        nonlocal ok
        ov, rows = compare.compare(REF, os.path.join(d, "c"), REF2D, os.path.join(d, "chain_summary.txt"),
                                   os.path.join(d, "_logs"), os.path.join(d, "runs.json"))
        got = {r[0]: (r[6], r[8]) for r in rows[1:]}
        good = got[item] == (expect_gov, expect_p4)
        ok &= good
        log.append("%s | %s | %s expected governing %s / sealed-P4 %s | got %s / %s | overall %s | %s" % (
            name, desc, item, expect_gov, expect_p4, got[item][0], got[item][1], ov, "OK" if good else "WRONG"))

    d = fresh(base, "K13", runs)
    edit_csv(os.path.join(d, "c", "pilot.csv"), lambda R: R[0].__setitem__(R[0].index("decision"),
                                                                            "NO-GO (pilot failed)"))
    run_p4("K13", d, "pilot.csv", "NOT-REPRODUCED", "NOT-REPRODUCED", "pilot.csv decision header renamed")
    d = fresh(base, "K14", runs)
    edit_csv(os.path.join(d, "c", "ck_rows.csv"), lambda R: R[0].__setitem__(R[0].index("wall_s"), "wall_x"))
    run_p4("K14", d, "ck_rows.csv", "NOT-REPRODUCED", "NOT-REPRODUCED", "ck_rows.csv wall_s header renamed")
    d = fresh(base, "K15", runs)
    edit_csv(os.path.join(d, "c", "pilot.csv"), lambda R: R[1].__setitem__(
        R[0].index("decision"), "GO" if R[1][R[0].index("decision")] != "GO" else "PARTIAL-GO"))
    run_p4("K15", d, "pilot.csv", "NOT-REPRODUCED", "REPRODUCED-WITHIN-TOLERANCE", "pilot.csv decision cell altered")
    d = fresh(base, "K16", runs)
    edit_csv(os.path.join(d, "c", "pilot.csv"), lambda R: R[1].__setitem__(R[0].index("used_s"), "1.0"))
    run_p4("K16", d, "pilot.csv", "REPRODUCED-WITHIN-TOLERANCE", "REPRODUCED-WITHIN-TOLERANCE",
           "pilot.csv used_s altered (must not flag under either rule)")
    # ---- Amendment A2 controls (review of r1, F2/F3; registered in AMENDMENT-A2.md A2.4 before this code was run) ----
    log.append("-- Amendment A2 controls (K17-K20) --")
    d = fresh(base, "K17", runs)
    tedit(d, lambda R: R.append(["rerun_fake", "fake", "utc", "0", "1", "False"]))
    run_p4("K17", d, "timing.csv", "NOT-REPRODUCED", "NOT-REPRODUCED", "regenerated rerun_fake row, exit 1 (F2)")
    bl = [l for l in open(os.path.join(d, "_logs", "cmp_timing_csv.txt")).read().splitlines() if l.startswith("  B ")]
    k17 = len(bl) == 1 and "rerun_fake,fake,utc,0,1,False" in bl[0]
    ok &= k17
    log.append("K17-listing | the fake row is the only binding entry, with its values | got %d binding entries %s | %s"
               % (len(bl), bl, "OK" if k17 else "WRONG"))
    d = fresh(base, "K18", runs)
    tedit(d,
             lambda R: R.append(["rerun_fake", "fake", "utc", "0.000", "0", "False"]))
    run_p4("K18", d, "timing.csv", "NOT-REPRODUCED", "NOT-REPRODUCED", "regenerated rerun_fake row, exit 0 (F2)")
    d = fresh(base, "K19", runs)
    edit_csv(os.path.join(d, "c", "timing.csv"), lambda R: R.__setitem__(slice(None), [r for r in R
                                                                                        if not r[0].startswith("rerun_")]))
    run_p4("K19", d, "timing.csv", "REPRODUCED-WITHIN-TOLERANCE", "REPRODUCED-WITHIN-TOLERANCE",
           "committed rerun_* rows absent from candidate (reference-side exemption kept)")
    d = fresh(base, "K20", runs)
    sw = {}

    def k20(R):
        sw["a"], sw["b"] = R[1][1], R[2][1]
        R[1], R[2] = R[2], R[1]
        assert R[1][0] == R[2][0] and "__command__" not in (R[1][1], R[2][1])
    tedit(d, k20)
    run_p4("K20", d, "timing.csv", "REPRODUCED-WITHIN-TOLERANCE", "REPRODUCED-WITHIN-TOLERANCE",
           "K6 swap; verdict part (F3)")
    txt = [l for l in open(os.path.join(d, "_logs", "cmp_timing_csv.txt")).read().splitlines()
           if l.startswith("  I within-phase order")]
    listed = (len(txt) == 2 and "position 1 " in txt[0] and "position 2 " in txt[1]
              and ("committed (repro, %s) regenerated (repro, %s)" % (sw["a"], sw["b"])) in txt[0]
              and ("committed (repro, %s) regenerated (repro, %s)" % (sw["b"], sw["a"])) in txt[1])
    ok &= listed
    log.append("K20-listing | swapped positions 1,2 listed with both job ids (F3) | expected 2 entries naming %s, %s | "
               "got %d entries | %s" % (sw["a"], sw["b"], len(txt), "OK" if listed else "WRONG"))
    log.append("CONTROLS: %s" % ("ALL AS PRE-REGISTERED" if ok else "NOT AS PRE-REGISTERED"))
    open(logp, "w").write("\n".join(log) + "\n")
    print("\n".join(log))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:4]))
