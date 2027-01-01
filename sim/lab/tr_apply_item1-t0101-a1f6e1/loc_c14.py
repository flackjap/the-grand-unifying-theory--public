#!/usr/bin/env python3
"""Task t0101-a1f6e1 revision 2 (PREREG_ADDENDUM_3 §3): localization for checker C14 (known_defects_annex_r2
build.py). It runs inside a checker clone AFTER the unchanged checker and does not modify anything.

For each TR unit that build.py looks up (SPOT_UNITS = TR-03, ART-02, ART-04, ART-05; only TR-03 is on the report),
it reports whether the unit's committed sentence_text occurs on any line of the clone's report, using the same
substring test as build.py persistence(), together with the recorded line.

    python3 -I loc_c14.py CLONE_ROOT
"""
import csv
import os
import sys

root = sys.argv[1]
TR = os.path.join(root, "publication/2026-12/TECHNICAL_REPORT.md")
SAMPLE = os.path.join(root, "data/lab/ready_rows_spotaudit-t1230-2578fc/sample.csv")
ls = open(TR, encoding="utf-8").read().split("\n")
for r in csv.DictReader(open(SAMPLE, encoding="utf-8", newline="")):
    if r["unit_id"] in ("TR-03",):
        hits = [i + 1 for i, l in enumerate(ls) if r["sentence_text"] in l]
        print("%s recorded_line=%s %s sentence_sha256=%s" % (
            r["unit_id"], r["line"],
            ("PRESENT at " + ";".join(map(str, hits))) if hits else "ABSENT",
            r["sentence_sha256"][:16]))
