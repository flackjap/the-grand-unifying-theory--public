#!/usr/bin/env python3
"""Negative controls for check_s1s2_current.py and line_diff.py (task t1224-14e4f8).

Each control copies the revised drafts (and, for NC12, the register) into $LAB_SCRATCH/r29_controls/<id>/, applies one
mutation to the copy, runs the named checker on the copy, and requires exit 1 with a FAIL line of the named rule.
A baseline on unmutated copies must PASS both checkers. The real drafts are never written.
Run from the repository root:
    python3 -I sim/lab/d2_report/s1s2fix-t1224-14e4f8/run_controls.py [--log data/lab/d2_report/s1s2fix-t1224-14e4f8/controls.log]
"""
import argparse, os, shutil, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
S1 = "research/track-d/D2-section1-t1222-d40302/SECTION1_DRAFT.md"
S2 = "research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md"
REG = "publication/2026-12/CLAIMS_REGISTER.md"
TR = "publication/2026-12/TECHNICAL_REPORT.md"
# id, description, file key, line, old, new, checker, rule
CONTROLS = [
    ("NC01", "corrupted quote (S1:10 'manifestacije' -> 'iluzije')", "s1", 10, "su manifestacije jedne", "su iluzije jedne", "check", "Q1"),
    ("NC02", "shifted locator (S1:42 TR :45 -> :46)", "s1", 42, TR + ":45]", TR + ":46]", "check", "Q1"),
    ("NC03", "wrong register Status in a tag (S1:42 B4S-42 UNREVIEWED -> REVIEWED-CROSS-PROVIDER)", "s1", 42,
     "[reg: B4S-42; MODEL_ASSUMPTION; UNREVIEWED]", "[reg: B4S-42; MODEL_ASSUMPTION; REVIEWED-CROSS-PROVIDER]", "check", "R"),
    ("NC04", "wrong register Kind in a tag (S2:23 C1A-34 MODEL_ASSUMPTION -> DERIVATION)", "s2", 23,
     "[reg: C1A-34; MODEL_ASSUMPTION; UNREVIEWED]", "[reg: C1A-34; DERIVATION; UNREVIEWED]", "check", "R"),
    ("NC05", "dropped role label (S2:62 '+ `COMPUTATIONAL` (...)' removed)", "s2", 62,
     " + `COMPUTATIONAL` (finite windows, fixed point counts)", "", "check", "N2"),
    ("NC06", "changed non-finding line (S2:20 'only $\\sigma$ relaxed' -> 'both fields relaxed')", "s2", 20,
     "only $\\sigma$ relaxed", "both fields relaxed", "diff", "D1"),
    ("NC07", "malformed Role(s) cell (S2:17 backticks removed from IMPOSED)", "s2", 17, "| `IMPOSED` |", "| IMPOSED |", "check", "RL"),
    ("NC08", "corrupted S2 quotation (S2:75 'all three tests' -> 'all two tests')", "s2", 75, "in all three tests", "in all two tests", "check", "Q2"),
    ("NC09", "S2 register locator on the wrong row (S2:69 REG :713 -> :714)", "s2", 69, REG + ":713`", REG + ":714`", "check", "Q2"),
    ("NC10", "label changed on a finding line (S2:62 MODEL_ASSUMPTION -> DERIVATION)", "s2", 62,
     "**[MODEL_ASSUMPTION]**", "**[DERIVATION]**", "diff", "D3"),
    ("NC11", "finding line reverted to its pre-task text (S2:74 TR :66 -> :65)", "s2", 74, TR + ":66`", TR + ":65`", "diff", "D1"),
    ("NC12", "live register Status corrupted in a register copy (B4S-42 row UNREVIEWED -> CONTESTED)", "reg", None,
     None, None, "check", "R"),
    ("NC13", "S1 basis cell reverted (S1:82 'TR line 45' -> 'TR line 44')", "s1", 82, "TR line 45 |", "TR line 44 |", "check", "B"),
]


def run(cmd):
    p = subprocess.run(cmd, capture_output=True, text=True)
    return p.returncode, p.stdout


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--log", default=None)
    a = ap.parse_args()
    base = Path(os.environ.get("LAB_SCRATCH", "data/lab/scratch")) / "r29_controls"
    if base.exists():
        shutil.rmtree(base)
    base.mkdir(parents=True)
    out, ok = ["run_controls.py (task t1224-14e4f8)"], True

    def checker(d, kind):
        if kind == "check":
            return run([sys.executable, "-I", str(HERE / "check_s1s2_current.py"), "--s1", str(d / "s1.md"), "--s2", str(d / "s2.md"),
                        "--register", str(d / "reg.md")])
        return run([sys.executable, "-I", str(HERE / "line_diff.py"), "--s1", str(d / "s1.md"), "--s2", str(d / "s2.md")])

    def prep(name):
        d = base / name
        d.mkdir()
        shutil.copy(S1, d / "s1.md"); shutil.copy(S2, d / "s2.md"); shutil.copy(REG, d / "reg.md")
        return d

    d = prep("BASELINE")
    for kind in ("check", "diff"):
        rc, so = checker(d, kind)
        res = so.strip().split("\n")[-1]
        out.append("BASELINE %s: exit %d, %s" % (kind, rc, res))
        ok &= rc == 0
    for cid, desc, key, ln, old, new, kind, rule in CONTROLS:
        d = prep(cid)
        f = d / ({"s1": "s1.md", "s2": "s2.md", "reg": "reg.md"}[key])
        L = f.read_text(encoding="utf-8").split("\n")
        if key == "reg":
            idx = next(i for i, l in enumerate(L) if l.startswith("| B4S-42 |"))
            assert L[idx].rstrip().endswith("| UNREVIEWED | — |") or "| UNREVIEWED |" in L[idx]
            L[idx] = L[idx].replace("| UNREVIEWED |", "| CONTESTED |", 1)
        else:
            assert L[ln - 1].count(old) == 1, (cid, old)
            L[ln - 1] = L[ln - 1].replace(old, new)
        f.write_text("\n".join(L), encoding="utf-8")
        rc, so = checker(d, kind)
        hit = [l for l in so.split("\n") if l.startswith("FAIL [%s]" % rule)]
        det = rc == 1 and bool(hit)
        ok &= det
        out.append("%s %s | checker=%s rule=%s | exit %d | %s | %s" % (cid, desc, kind, rule, rc, "DETECTED" if det else "NOT DETECTED",
                                                                       hit[0] if hit else so.strip().split("\n")[-1]))
    n = len(CONTROLS)
    nd = sum(1 for l in out if " | DETECTED | " in l)
    out.append("CONTROLS_SUMMARY: %d/%d DETECTED; baseline %s" % (nd, n, "PASS" if all("exit 0" in l for l in out if l.startswith("BASELINE")) else "FAIL"))
    out.append("RESULT: %s" % ("PASS" if ok else "FAIL"))
    text = "\n".join(out) + "\n"
    sys.stdout.write(text)
    if a.log:
        Path(a.log).write_text(text, encoding="utf-8")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
