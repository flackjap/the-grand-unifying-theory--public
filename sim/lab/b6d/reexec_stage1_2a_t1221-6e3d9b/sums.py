#!/usr/bin/env python3
"""Write data/lab/b6d/reexec_stage1_2a-t1221-6e3d9b/SHA256SUMS.txt (task t1221-6e3d9b). Run from the repo root.

Sections: (A) committed inputs (solver, drivers, reference outputs) re-checked against the committed manifests
data/lab/b6d/SHA256SUMS.txt and data/lab/b6d/stage2/SHA256SUMS.txt; (B) regenerated outputs copied under regen/;
(C) raw logs that stay in scratch (phase logs and per-solve solver logs), paths relative to $LAB_SCRATCH.
r5 (task t1221-ce8775): `sums.py --record` replaces only section (D), the SHA-256 of every file of the three record
directories except SHA256SUMS.txt itself, and leaves sections (A)-(C) byte for byte. `sums.py --record-check` exits 0
iff section (D) lists exactly the current record files with equal hashes. The default mode is unchanged; it is not
re-run, because the section (C) scratch logs of t1221-6e3d9b no longer exist.
"""
import hashlib
import os
import sys

DATA = "data/lab/b6d/reexec_stage1_2a-t1221-6e3d9b"
SCR = os.environ.get("LAB_SCRATCH", "data/lab/scratch")
BASE = os.path.join(SCR, "reexec12a_t1221")


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def manifest(path, prefix):
    out = {}
    for l in open(path):
        h, f = l.split()
        out[f if "/" in f else prefix + f] = h
    return out


DIRS = ("research/track-b/B6d-two-body-solver-control/reexec-stage1-2a-t1221-6e3d9b", DATA,
        "sim/lab/b6d/reexec_stage1_2a_t1221-6e3d9b")
DHEAD = "# (D) record files (r5): SHA-256 of every file of the three record directories except this SHA256SUMS.txt"


def record_files():
    out = []
    for d in DIRS:
        for root, dirs, files in os.walk(d):
            dirs[:] = [x for x in dirs if x != "__pycache__"]
            out += [os.path.join(root, f) for f in files]
    return sorted(p for p in out if p != os.path.join(DATA, "SHA256SUMS.txt"))


def record(check):
    p = os.path.join(DATA, "SHA256SUMS.txt")
    lines = open(p).read().splitlines()
    k = lines.index(DHEAD) if DHEAD in lines else len(lines)
    if check:
        want = {l.split("  ", 1)[1]: l.split("  ", 1)[0] for l in lines[k + 1:]}
        got = {f: sha(f) for f in record_files()}
        bad = sorted(set(want) ^ set(got)) + sorted(f for f in want if f in got and want[f] != got[f])
        print("RECORD MANIFEST %s: %d files%s" % ("OK" if not bad and k < len(lines) else "MISMATCH", len(got),
                                                  " %s" % bad[:10] if bad else ""))
        return 0 if not bad and k < len(lines) else 1
    new = lines[:k] + [DHEAD] + ["%s  %s" % (sha(f), f) for f in record_files()]
    open(p, "w").write("\n".join(new) + "\n")
    print("section (D): %d record files" % (len(new) - k - 1))
    return 0


def main():
    if sys.argv[1:] in (["--record"], ["--record-check"]):
        return record(sys.argv[1] == "--record-check")
    L = ["# (A) committed inputs re-checked against committed manifests (status OK = hash equal)"]
    m = manifest("data/lab/b6d/SHA256SUMS.txt", "data/lab/b6d/")
    m.update(manifest("data/lab/b6d/stage2/SHA256SUMS.txt", "data/lab/b6d/stage2/"))
    bad = 0
    for f in sorted(m):
        if f.startswith("research/") or not os.path.exists(f):
            continue
        h = sha(f)
        st = "OK" if h == m[f] else "CHANGED"
        bad += st != "OK"
        L.append("%s  %s  %s" % (h, f, st))
    L.append("# (B) regenerated outputs (copied from the scratch working copies)")
    for sub in ("stage1", "stage2"):
        d = os.path.join(DATA, "regen", sub)
        for f in sorted(os.listdir(d)):
            L.append("%s  %s" % (sha(os.path.join(d, f)), os.path.join(d, f)))
    L.append("# (C) scratch raw logs (not committed; path relative to $LAB_SCRATCH)")
    n = 0
    for wc in ("wc1", "wc2"):
        for root, _, files in os.walk(os.path.join(BASE, wc, "data/lab/scratch")):
            for f in sorted(files):
                if f.endswith((".txt", ".log", ".jsonl", ".json")):
                    p = os.path.join(root, f)
                    L.append("%s  %s" % (sha(p), os.path.relpath(p, SCR)))
                    n += 1
    open(os.path.join(DATA, "SHA256SUMS.txt"), "w").write("\n".join(L) + "\n")
    print("committed inputs checked: %d changed; scratch logs hashed: %d" % (bad, n))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
