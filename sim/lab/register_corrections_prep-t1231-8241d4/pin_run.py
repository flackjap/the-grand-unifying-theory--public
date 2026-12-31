#!/usr/bin/env python3
"""Task t1231-8241d4: run committed checkers unchanged on two scratch roots and compare (PREREG §6 sweep, §7 rule).

    python3 -I sim/lab/register_corrections_prep-t1231-8241d4/pin_run.py --list LIST --head ROOT_H --edit ROOT_E --out FILE [--timeout 120]

LIST: one repo-relative script per line (python), optionally with arguments (@ROOT@ = that root). Each runs, cwd = root, `python3 -I -B`, in both roots.
Blocking = exit 0 in ROOT_H and exit != 0 in ROOT_E. A changed last line with equal exit codes is listed as CHANGED-OUTPUT.
Timeouts are reported as TIMEOUT (an operational outcome, not a pass).
"""
import argparse, shlex, subprocess, sys
from concurrent.futures import ThreadPoolExecutor


def run(root, rel, tmo):
    try:
        p = subprocess.run([sys.executable, "-I", "-B"] + [x.replace("@ROOT@", root) for x in shlex.split(rel)], cwd=root, capture_output=True, text=True, timeout=tmo,
                           env={"PATH": "/usr/bin:/bin:/usr/local/bin:/opt/homebrew/bin", "PYTHONDONTWRITEBYTECODE": "1"})
        out = (p.stdout.strip().splitlines() or p.stderr.strip().splitlines() or [""])[-1]
        return p.returncode, out[:160]
    except subprocess.TimeoutExpired:
        return "TIMEOUT", ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--list", required=True)
    ap.add_argument("--head", required=True)
    ap.add_argument("--edit", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--timeout", type=int, default=120)
    ap.add_argument("--label", default="edit")
    a = ap.parse_args()
    scripts = [l.strip() for l in open(a.list, encoding="utf-8") if l.strip() and not l.startswith("#")]
    jobs = [(r, s) for s in scripts for r in (a.head, a.edit)]
    with ThreadPoolExecutor(6) as ex:
        res = dict(zip(jobs, ex.map(lambda j: run(j[0], j[1], a.timeout), jobs)))
    lines, block = [], []
    for s in scripts:
        (eh, oh), (ee, oe) = res[(a.head, s)], res[(a.edit, s)]
        if eh == 0 and ee != 0:
            v = "BLOCKING"
            block.append(s)
        elif eh != ee:
            v = "EXIT-CHANGED"
        elif oh != oe:
            v = "CHANGED-OUTPUT"
        else:
            v = "SAME"
        lines.append("%s | head exit %s: %s | %s exit %s: %s | %s" % (s, eh, oh, a.label, ee, oe, v))
    with open(a.out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines) + "\n")
        fh.write("SWEEP: %d scripts; blocking (pass at head, fail with %s): %s\n" % (len(scripts), a.label, ", ".join(block) or "none"))
    print("SWEEP: %d scripts; blocking: %s" % (len(scripts), ", ".join(block) or "none"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
