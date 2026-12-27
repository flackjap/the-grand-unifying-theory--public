#!/usr/bin/env python3
"""Negative controls (PREREG P7) for the defects ledger, task t1227-9a6c4f.

Each control builds a fresh scratch copy (under --scratch) of every input named in the PREREG P8 table
plus the PREREG, its seal, the item spec and both scripts, applies one mutation, runs collect.py and
verify_independent.py on the copy, and checks the expected detection. Writes controls.csv.

Usage: python3 -I sim/lab/prereview_defects-t1227-9a6c4f/run_controls.py --root . \
          --scratch "$LAB_SCRATCH/controls" --out data/lab/prereview_defects-t1227-9a6c4f
"""
import argparse, csv, io, re, shutil, subprocess, sys
from pathlib import Path

HERE = "sim/lab/prereview_defects-t1227-9a6c4f"
PRE = "research/track-d/prereview-defects-t1227-9a6c4f/"
TR = "publication/2026-12/TECHNICAL_REPORT.md"
CR = "publication/2026-12/CLAIMS_REGISTER.md"
S9 = "research/track-d/D2-section9-t1218-fb2b1d/SECTION9_DRAFT.md"
PC08_OLD = "and no purely imaginary eigenvalue with nonpositive Krein signature, in $\\mathbf X$."
S9_OLD = "[[R:owner_decision_count:open=8]]"


def build(root, dst):
    if dst.exists():
        shutil.rmtree(dst)
    files = [PRE + "PREREG.md", PRE + "PREREG.sha256.txt", HERE + "/items.json", HERE + "/label_adjudication.json", HERE + "/collect.py", HERE + "/verify_independent.py"]
    for ln in (root / (PRE + "PREREG.md")).read_text(encoding="utf-8").split("\n"):
        m = re.fullmatch(r"[0-9a-f]{64}  (\S+)", ln)
        if m:
            files.append(m.group(1))
    for f in files:
        (dst / f).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(root / f, dst / f)


def edit(path, fn):
    t = path.read_text(encoding="utf-8")
    path.write_text(fn(t), encoding="utf-8")


def run(dst):
    out = dst / "_out"
    c = subprocess.run([sys.executable, "-I", str(dst / HERE / "collect.py"), "--root", str(dst), "--out", str(out)],
                       capture_output=True, text=True)
    v = None
    if (out / "ledger.csv").exists():
        v = subprocess.run([sys.executable, "-I", str(dst / HERE / "verify_independent.py"), "--root", str(dst), "--out", str(out)],
                           capture_output=True, text=True)
    led = {}
    if (out / "ledger.csv").exists():
        led = {r["item_id"]: r for r in csv.DictReader(io.StringIO((out / "ledger.csv").read_text(encoding="utf-8")))}
    ind = {}
    if (out / "ledger_independent.csv").exists():
        ind = {r["item_id"]: r for r in csv.DictReader(io.StringIO((out / "ledger_independent.csv").read_text(encoding="utf-8")))}
    return c, v, led, ind


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--scratch", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    root, sc = Path(a.root).resolve(), Path(a.scratch)
    results = []

    def control(name, mutate, item, expect, kind="verdict"):
        dst = sc / name
        build(root, dst)
        mutate(dst)
        c, v, led, ind = run(dst)
        if kind == "verdict":
            got = led.get(item, {}).get("persistence", "")
            got_i = ind.get(item, {}).get("persistence", "")
            ok = got == expect and got_i == expect
            detail = "collector=%s independent=%s collector_exit=%d" % (got, got_i, c.returncode)
        else:
            miss = [L for L in c.stdout.split("\n") if L.startswith("MISSING-ITEM:")]
            hit = any(item in L for L in miss)
            ok = c.returncode == 2 and hit
            got = got_i = "exit=%d; %d MISSING-ITEM lines" % (c.returncode, len(miss))
            detail = got + ("; names %s" % item if hit else "; does not name %s" % item)
        results.append([name, item, expect, got, got_i if kind == "verdict" else "n/a", "AS-EXPECTED" if ok else "NOT-AS-EXPECTED", detail])

    control("baseline", lambda d: None, "PC-08", "PRESENT")
    control("a_replace_old", lambda d: edit(d / CR, lambda t: t.replace(PC08_OLD, PC08_OLD.replace("no purely", "no strictly"))),
            "PC-08", "ABSENT")
    control("b_shift_line", lambda d: edit(d / TR, lambda t: "\n".join(t.split("\n")[:439] + ["<!-- control: inserted line -->"] + t.split("\n")[439:])),
            "OD016-L440", "MOVED")
    control("c_duplicate_old", lambda d: edit(d / S9, lambda t: t + "\nduplicate for control: " + S9_OLD + "\n"),
            "S9-OPEN8", "AMBIGUOUS")
    control("d_remove_record", lambda d: (d / "docs/lab/D2_R31_REPORT.md").unlink(),
            "OD016-L440", "missing-item report", kind="missing")

    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["control", "item", "expected", "collector", "independent", "outcome", "detail"])
    w.writerows(results)
    Path(a.out).mkdir(parents=True, exist_ok=True)  # review F8
    Path(a.out, "controls.csv").write_text(buf.getvalue(), encoding="utf-8")
    n_ok = sum(r[5] == "AS-EXPECTED" for r in results)
    print(buf.getvalue(), end="")
    print("CONTROLS: %d of %d as expected" % (n_ok, len(results)))
    return 0 if n_ok == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
