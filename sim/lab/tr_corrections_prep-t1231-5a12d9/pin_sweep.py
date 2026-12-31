#!/usr/bin/env python3
"""Task t1231-5a12d9, revision 1 (review finding F1): extended inventory of committed checkers that
break when the prepared (NOT APPLIED) package is applied.

Discovery rule (PREREG_ADDENDUM_2 §1, sealed before this script was first run):
  candidates = every file named check*.py in a directory under sim/ that holds at least one .py
  file containing the string "TECHNICAL_REPORT", excluding this task's own directory.
Each candidate is run UNCHANGED, with no arguments, from the root of two scratch copies of the tree:
  <scratch>/root_cur  : byte copy of the tree (current report, head 2ae5bb61...)
  <scratch>/root_dry  : the same copy with the report replaced by the dry-run copy.
Classification (from exit codes only):
  BREAKS-ON-APPLICATION  current exit 0, dry-run exit != 0
  PRE-EXISTING-FAIL      current exit != 0 (dry-run result recorded alongside)
  UNAFFECTED             both exit 0
  TIMEOUT                either side exceeded the per-checker limit
For each dry-run failure the 'reason' lines are the output lines present on the dry-run side and absent
on the current side (scratch paths normalised to <root>), first 6, each cut to 220 characters.
Nothing is written outside the scratch directory given on the command line, except --out.
"""
import argparse, csv, hashlib, os, shutil, subprocess, sys

TR = "publication/2026-12/TECHNICAL_REPORT.md"
SELF = "sim/lab/tr_corrections_prep-t1231-5a12d9"


def discover(root):
    dirs = set()
    for dp, dn, fn in os.walk(os.path.join(root, "sim")):
        dn.sort()
        rel = os.path.relpath(dp, root)
        if rel == SELF:
            continue
        for f in fn:
            if f.endswith(".py"):
                with open(os.path.join(dp, f), "rb") as fh:
                    if b"TECHNICAL_REPORT" in fh.read():
                        dirs.add(rel)
                        break
    cands = []
    for d in sorted(dirs):
        for f in sorted(os.listdir(os.path.join(root, d))):
            if f.startswith("check") and f.endswith(".py"):
                cands.append(os.path.join(d, f))
    return cands


def run(root, script, limit):
    try:
        p = subprocess.run([sys.executable, "-I", script], cwd=root, capture_output=True,
                           text=True, errors="replace", timeout=limit)
        out = (p.stdout + p.stderr).replace(os.path.realpath(root), "<root>").replace(root, "<root>")
        return p.returncode, out
    except subprocess.TimeoutExpired:
        return None, ""


def last_line(out):
    ls = [l.strip() for l in out.splitlines() if l.strip()]
    return ls[-1][:220] if ls else "(no output)"


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--post", required=True, help="dry-run copy of the report")
    ap.add_argument("--scratch", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--limit", type=int, default=300)
    a = ap.parse_args()
    root = os.path.abspath(a.root)
    sc = os.path.abspath(a.scratch)
    rc, rd = os.path.join(sc, "root_cur"), os.path.join(sc, "root_dry")
    for r in (rc, rd):
        shutil.rmtree(r, ignore_errors=True)
        subprocess.run(["rsync", "-a", "--exclude", "data/lab/scratch", "--exclude", ".lab",
                        root + "/", r + "/"], check=True)
    shutil.copyfile(a.post, os.path.join(rd, TR))
    cands = discover(root)
    lines = ["# Extended checker sweep (PREREG_ADDENDUM_2). Checkers run unchanged, no arguments, in scratch copies.",
             f"# current report sha256 {sha(os.path.join(rc, TR))}",
             f"# dry-run report sha256 {sha(os.path.join(rd, TR))}",
             f"# candidates {len(cands)}"]
    tally = {}
    for s in cands:
        e0, o0 = run(rc, s, a.limit)
        e1, o1 = run(rd, s, a.limit)
        if e0 is None or e1 is None:
            cls = "TIMEOUT"
        elif e0 == 0 and e1 != 0:
            cls = "BREAKS-ON-APPLICATION"
        elif e0 != 0:
            cls = "PRE-EXISTING-FAIL"
        else:
            cls = "UNAFFECTED"
        tally[cls] = tally.get(cls, 0) + 1
        lines.append(f"{cls} | {s} | current: exit {e0}; {last_line(o0)} | dry-run: exit {e1}; {last_line(o1)}")
        if cls in ("BREAKS-ON-APPLICATION", "PRE-EXISTING-FAIL") and e1 not in (0, None):
            base = set(l.strip() for l in o0.splitlines())
            new = [l.strip() for l in o1.splitlines() if l.strip() and l.strip() not in base]
            for l in new[:6]:
                lines.append(f"  dry-run-only: {l[:220]}")
            if len(new) > 6:
                lines.append(f"  dry-run-only: ... {len(new) - 6} more lines")
    lines.append("SWEEP: " + ", ".join(f"{k} {tally[k]}" for k in sorted(tally)))
    # Supplement (disclosed in REPORT §7, outside Rule P): the checker of the source record of five applicable
    # units needs positional arguments. It is run with the invocation documented in its own docstring and
    # committed run_all.sh; its output CSV goes to the scratch directory, never to its own data directory.
    s11 = "sim/lab/s11_premise_fixes-t1230-d7fa2e/check.py"
    d11 = "data/lab/s11_premise_fixes-t1230-d7fa2e"
    res = {}
    for side, r in (("current", rc), ("dry-run", rd)):
        outcsv = os.path.join(sc, f"s11_checks_{side}.csv")
        argv = [sys.executable, "-I", s11, ".", f"{d11}/verdicts.csv", f"{d11}/proposals.csv",
                f"{d11}/input_hashes_start_end.txt", outcsv]
        p = subprocess.run(argv, cwd=r, capture_output=True, text=True, errors="replace", timeout=a.limit)
        res[side] = (p.returncode, (p.stdout + p.stderr).replace(sc, "<scratch>"))
    lines.append(f"SUPPLEMENT | {s11} (documented arguments) | current: exit {res['current'][0]}; "
                 f"{last_line(res['current'][1])} | dry-run: exit {res['dry-run'][0]}; {last_line(res['dry-run'][1])}")
    base = set(l.strip() for l in res["current"][1].splitlines())
    for l in [l.strip() for l in res["dry-run"][1].splitlines() if l.strip() and l.strip() not in base]:
        lines.append(f"  dry-run-only: {l[:220]}")
    for side in ("current", "dry-run"):
        rows = list(csv.reader(open(os.path.join(sc, f"s11_checks_{side}.csv"), encoding="utf-8")))
        fails = [r for r in rows[1:] if len(r) >= 3 and r[2] == "FAIL"]
        lines.append(f"  {side} FAIL rows in its checks CSV: {len(fails)}")
        for r in fails:
            lines.append(f"    {r[0]} | {r[1]} | {(r[3] if len(r) > 3 else '')[:200]}")
    open(a.out, "w").write("\n".join(lines) + "\n")
    print("\n".join(l for l in lines if l.startswith(("SWEEP", "SUPPLEMENT"))))


if __name__ == "__main__":
    main()
