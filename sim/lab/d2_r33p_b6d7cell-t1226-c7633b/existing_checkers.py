#!/usr/bin/env python3
"""D2 r33-prep (t1226-c7633b): PREREG §6 existing-checker impact, before vs scratch-applied copy.

    python3 -I sim/lab/d2_r33p_b6d7cell-t1226-c7633b/existing_checkers.py --before BEFORE --after AFTER --log P

Runs each listed checker unmodified, with cwd = the copy root, on the unmodified copy BEFORE and on the copy AFTER
(BEFORE plus proposals.py --apply). Records exit code and the output lines, with the copy root path replaced by
ROOT, and states per checker SAME / CHANGED. Both copies lie in $LAB_SCRATCH; no checker file is modified.
"""
import argparse, hashlib, subprocess, sys
from pathlib import Path

INVOCATIONS = [
    ("r30 line_diff", ["sim/lab/d2_report/foundfix-t1224-90a972/line_diff.py", "--log", "r33p_line_diff.log"]),
    ("r31 check_r31", ["sim/lab/d2_r31_b6dalg-t1226-cf809a/check_r31.py", "--root", "."]),
    ("r31 check_r31 --pretask", ["sim/lab/d2_r31_b6dalg-t1226-cf809a/check_r31.py", "--root", ".", "--pretask"]),
    ("r32 check_r32", ["sim/lab/d2_r32_b6ds5-t1226-dac83d/check_r32.py", "--root", "."]),
]


def run(root, args):
    root = Path(root).resolve()
    p = subprocess.run([sys.executable, "-I"] + args, cwd=root, capture_output=True, text=True, timeout=600)
    txt = p.stdout + p.stderr
    if "--log" in args:  # r30 line_diff prints only its verdict; its problem lines are in its own log (kept inside the copy)
        lg = (root / args[args.index("--log") + 1]).read_text(encoding="utf-8")
        txt += "\n" + "\n".join("[log] " + ln for ln in lg.splitlines() if not ln.startswith(("--- L", "+++ L")))
    txt = txt.replace(str(root), "ROOT")
    return p.returncode, [ln for ln in txt.splitlines() if ln.strip()]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--before", required=True)
    ap.add_argument("--after", required=True)
    ap.add_argument("--log", required=True)
    a = ap.parse_args()
    out, summary = [], []
    for name, args in INVOCATIONS:
        rb, lb = run(a.before, args)
        ra, la = run(a.after, args)
        same = rb == ra and lb == la
        summary.append("%-26s before exit %d, after exit %d: %s" % (name, rb, ra, "SAME" if same else "CHANGED"))
        for tag, r, L in (("BEFORE", rb, lb), ("AFTER", ra, la)):
            out.append("=== %s [%s] exit %d, %d output lines, sha256 %s" % (name, tag, r, len(L),
                       hashlib.sha256("\n".join(L).encode("utf-8")).hexdigest()[:16]))
            out.extend("  " + ln[:400] for ln in L)
    text = "\n".join(["SUMMARY (exit codes and normalised output, before = unmodified copy, after = scratch-applied copy)"]
                     + summary + [""] + out) + "\n"
    Path(a.log).write_text(text, encoding="utf-8")
    print("\n".join(summary))
    return 0


if __name__ == "__main__":
    sys.exit(main())
