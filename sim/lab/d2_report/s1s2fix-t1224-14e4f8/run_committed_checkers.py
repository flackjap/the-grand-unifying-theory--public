#!/usr/bin/env python3
"""Re-run the three committed draft checkers, unmodified, against the revised drafts (task t1224-14e4f8).

audit_section2.py writes assumption_attribution.csv, pairwise_comparison.csv and SHA256SUMS.txt in place in
data/lab/d2_report/section2-t1222-d60bf4/ (outside this task's scope). The runner therefore copies both committed
data directories into $LAB_SCRATCH/r29_committed_backup/ first, runs, then restores them and verifies every file
byte-identical to its pre-run SHA-256. The checker scripts themselves are hashed before and after.
Order: check_section1.py; check_section2.py (committed 2026-12-22 CSV); audit_section2.py; check_section2.py
(on the CSV just refreshed by audit_section2.py); restore. Every FAIL line is grouped by its rule letter.
Run from the repository root:
    python3 -I sim/lab/d2_report/s1s2fix-t1224-14e4f8/run_committed_checkers.py [--log P]
"""
import argparse, hashlib, os, re, shutil, subprocess, sys
from collections import Counter
from pathlib import Path

DATA = ["data/lab/d2_report/section1-t1222-d40302", "data/lab/d2_report/section2-t1222-d60bf4"]
SCRIPTS = ["sim/lab/d2_report/section1-t1222-d40302/check_section1.py", "sim/lab/d2_report/section2-t1222-d60bf4/check_section2.py",
           "sim/lab/d2_report/section2-t1222-d60bf4/audit_section2.py"]
RUNS = [("check_section1.py", SCRIPTS[0]), ("check_section2.py (committed 2026-12-22 CSV)", SCRIPTS[1]),
        ("audit_section2.py", SCRIPTS[2]), ("check_section2.py (CSV refreshed by audit_section2.py)", SCRIPTS[1])]


def tree(d):
    return {str(p.relative_to(d)): hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(Path(d).rglob("*")) if p.is_file()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--log", default=None)
    a = ap.parse_args()
    bk = Path(os.environ.get("LAB_SCRATCH", "data/lab/scratch")) / "r29_committed_backup"
    if bk.exists():
        shutil.rmtree(bk)
    before = {d: tree(d) for d in DATA}
    sbefore = {s: hashlib.sha256(Path(s).read_bytes()).hexdigest() for s in SCRIPTS}
    for d in DATA:
        shutil.copytree(d, bk / Path(d).name)
    out = ["run_committed_checkers.py (task t1224-14e4f8)"]
    try:
        for name, s in RUNS:
            p = subprocess.run([sys.executable, "-I", s], capture_output=True, text=True)
            lines = p.stdout.strip().split("\n")
            summ = [l for l in lines if l.startswith("RESULT")] or lines[-1:]
            # check_section1.py prints 'FAIL [R] msg'; check_section2.py prints 'FAIL R: msg'
            pat = re.compile(r"FAIL (?:\[([A-Z0-9-]+)\]|([A-Z0-9-]+):) ")
            rules = Counter((m.group(1) or m.group(2)) for m in map(pat.match, lines) if m)
            out.append("RUN %s | exit %d | %s | FAIL lines by rule: %s" % (name, p.returncode, summ[-1] if summ else "(no output)",
                                                                           dict(sorted(rules.items())) or "{}"))
            shown = Counter()
            for l in lines:
                m = pat.match(l)
                if m:  # at most 8 FAIL lines per rule are copied; the full count is in the per-rule tally above
                    r = m.group(1) or m.group(2)
                    shown[r] += 1
                    if shown[r] <= 8:
                        out.append("    " + l[:220])
                elif l.startswith("pairs=") or "attribution_rows" in l:
                    out.append("    " + l[:220])
    finally:
        for d in DATA:
            shutil.rmtree(d)
            shutil.copytree(bk / Path(d).name, d)
    after = {d: tree(d) for d in DATA}
    safter = {s: hashlib.sha256(Path(s).read_bytes()).hexdigest() for s in SCRIPTS}
    same = before == after and sbefore == safter
    for s in SCRIPTS:
        out.append("SCRIPT_SHA256 %s  %s (unchanged: %s)" % (safter[s], s, sbefore[s] == safter[s]))
    out.append("RESTORE: %s (%d files in the two committed data directories byte-identical to their pre-run SHA-256)" % (
        "OK" if same else "MISMATCH", sum(len(v) for v in after.values())))
    text = "\n".join(out) + "\n"
    sys.stdout.write(text)
    if a.log:
        Path(a.log).write_text(text, encoding="utf-8")
    return 0 if same else 1


if __name__ == "__main__":
    sys.exit(main())
