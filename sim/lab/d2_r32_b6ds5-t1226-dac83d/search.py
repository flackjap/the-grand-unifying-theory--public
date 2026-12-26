#!/usr/bin/env python3
"""D2 r32 + D1 r23 (t1226-dac83d): recorded target search (PREREG §2). Read-only. Stdlib only.

    python3 -I sim/lab/d2_r32_b6ds5-t1226-dac83d/search.py [--root R] [--out data/lab/d2_r32_b6ds5-t1226-dac83d/targets.csv]

Searches the three publication drafts, line by line, with the fixed patterns P1-P7 below and writes every hit with
its classification. The classification rule is fixed in TARGETS / NOT_TARGET_REASON (PREREG §2): a hit is a TARGET
if the line states the certificate state of the three MODERATE cells, the five-cell certificate list, 'awaiting
stage 5b', or the uncertified status of G_ref R0=36 origin X2, G_r80 R0=24 two-centre X3 or G_h16 R0=36 origin X2.
"""
import argparse, csv, hashlib, re
from pathlib import Path

FILES = ["publication/2026-12/CLAIMS_REGISTER.md", "publication/2026-12/TECHNICAL_REPORT.md",
         "publication/2026-12/POPULAR_SCIENCE_ARTICLE.md"]
PATTERNS = [
    ("P1", r"MODERATE"),
    ("P2", r"\bfive\b[^.;]{0,40}\b(cert|cells?\b|finite-grid)"),
    ("P3", r"(?i)awaiting stage[ -]?5b|stage[ -]5[ab]\b|\bs5[ab]\b|4862d7|994c1b"),
    ("P4", r"G_r80`?,? (at )?`?R0=24`?,? two-centre"),
    ("P5", r"G_ref`?,? (at )?`?R0=36`?,? origin|G_h16`? and `?G_ref`? at `?R0=36"),
    ("P6", r"G_h16`?,? (at )?`?R0=36`?,? origin|G_h16`? and `?G_ref`? at `?R0=36"),
    ("P7", r"(?i)P1,? (and )?S1[–-]S4|P1 and S1[–-]S4"),
]


NOT_TARGET = {("publication/2026-12/CLAIMS_REGISTER.md", 240): "P2 matches the r5 revision note phrase 'five auxiliary B6C-12 cells'; not a B6d algebraic-error certificate statement"}


def sha(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    root = Path(a.root)
    rows = []
    for f in FILES:
        for i, line in enumerate((root / f).read_text(encoding="utf-8").split("\n"), 1):
            hits = [pid for pid, rx in PATTERNS if re.search(rx, line)]
            if hits:
                cls = "NOT-TARGET: " + NOT_TARGET[(f, i)] if (f, i) in NOT_TARGET else "TARGET"
                rows.append([f, i, "+".join(hits), sha(line), cls, line])
    for f in FILES:
        n = sum(r[0] == f for r in rows)
        print("%s: %d hit lines" % (f, n))
    for r in rows:
        print("%s:%d [%s] %s | %s" % (r[0].split("/")[-1], r[1], r[2], r[4][:12], r[5][:90]))
    if a.out:
        with open(a.out, "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh, lineterminator="\n")
            w.writerow(["file", "line", "patterns", "sha256_line", "classification", "current_text"])
            w.writerows(rows)


if __name__ == "__main__":
    main()
