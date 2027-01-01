#!/usr/bin/env python3
"""Task t0101-a1f6e1: rebuild the Part A file from the Part B report using the committed composed_units.csv
(old_line per Part B line; each new_line must match the on-disk line). Used by run_all.sh for idempotent re-runs.

    python3 -I unapply_b.py REPORT COMPOSED_CSV OUT
"""
import csv, hashlib, sys

rep, comp, out = sys.argv[1:4]
L = open(rep, encoding="utf-8").read().split("\n")
for r in csv.DictReader(open(comp, encoding="utf-8", newline="")):
    n = int(r["line"])
    if L[n - 1] != r["new_line"] or hashlib.sha256(r["old_line"].encode()).hexdigest() != r["old_line_sha256"]:
        raise SystemExit("FAIL line %d does not match the composed record" % n)
    L[n - 1] = r["old_line"]
b = "\n".join(L).encode("utf-8")
open(out, "wb").write(b)
print("unapply_b: Part A file sha256 %s" % hashlib.sha256(b).hexdigest())
