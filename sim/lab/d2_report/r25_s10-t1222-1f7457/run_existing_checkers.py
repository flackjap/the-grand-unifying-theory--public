#!/usr/bin/env python3
"""Run every existing committed draft checker unmodified, in a throw-away copy of the tree.

Usage: python3 -I -B run_existing_checkers.py <tree-copy-dir> <label>

The tree copy (made by the caller with rsync, excluding data/lab/scratch) isolates any file a
checker might write from the real workspace. Prints one summary line per checker: the exit code
and the last non-empty output line. Each checker gets a 60 s timeout. No checker is edited.
"""
import glob, os, subprocess, sys

CHECKERS_EXTRA = [
    "sim/lab/d1_register/check_register.py",
]


def checker_list(root):
    out = []
    for pat in ("sim/lab/d2_report/check_*.py", "sim/lab/d2_report/*/check_*.py"):
        out += sorted(os.path.relpath(p, root) for p in glob.glob(os.path.join(root, pat)))
    out = [p for p in out if "r25_s10-t1222-1f7457" not in p]  # this task's own checker is not "existing"
    return CHECKERS_EXTRA + out


def main():
    root, label = sys.argv[1], sys.argv[2]
    print(f"# existing checkers, run unmodified (python3 -I -B, cwd = tree copy, 60 s timeout): {label}")
    for rel in checker_list(root):
        try:
            p = subprocess.run([sys.executable, "-I", "-B", rel], cwd=root, capture_output=True,
                               text=True, timeout=60)
            lines = [l for l in (p.stdout + "\n" + p.stderr).splitlines() if l.strip()]
            last = lines[-1].strip() if lines else "(no output)"
            print(f"{rel}\texit={p.returncode}\t{last[:220]}")
        except subprocess.TimeoutExpired:
            print(f"{rel}\texit=TIMEOUT\t(60 s)")


if __name__ == "__main__":
    main()
