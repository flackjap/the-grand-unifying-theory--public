#!/usr/bin/env python3
"""D2 r33-prep (t1226-c7633b): the one recorded fresh search of PREREG §2 (T-FRESH). Read-only. Stdlib only.

    python3 -I sim/lab/d2_r33p_b6d7cell-t1226-c7633b/search.py --root ROOT --out data/lab/d2_r33p_b6d7cell-t1226-c7633b/search_hits.csv

Writes every hit line (file, line, patterns, line SHA-256, first 160 characters). Classification of the hits is
done in proposals.py (CLASSIFY table), by the fixed rule of PREREG §2, after this search is recorded.
"""
import argparse, csv, hashlib, re
from pathlib import Path

FILES = ["publication/2026-12/TECHNICAL_REPORT.md", "publication/2026-12/CLAIMS_REGISTER.md",
         "publication/2026-12/POPULAR_SCIENCE_ARTICLE.md",
         "research/track-d/D2-section1-t1222-d40302/SECTION1_DRAFT.md",
         "research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md",
         "research/track-d/D2-section9-t1218-fb2b1d/SECTION9_DRAFT.md"]
PATTERNS = [  # PREREG §2, verbatim
    ("F1", r"algebraic[- ](solver )?(σ |\$\\sigma\$ )?error"),
    ("F2", r"not bounded|unbounded|no (rigorous )?(algebraic[- ]error )?bound"),
    ("F3", r"MODERATE"),
    ("F4", r"\bfive\b[^.;|]{0,40}\b(cert|cells?\b|finite-grid)"),
    ("F5", r"not controlled"),
    ("F6", r"NOT-CERTIFIED|uncertified"),
    ("F7", r"\bC3\b|G_h16`?,? (at )?`?R0=36"),
    ("F8", r"\"?[Cc]onverged\"? (means|is|there is) (only )?(that|a stopping)"),
]


def sha(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def search(root):
    rows = []
    for f in FILES:
        for i, line in enumerate((Path(root) / f).read_text(encoding="utf-8").split("\n"), 1):
            hits = [pid for pid, rx in PATTERNS if re.search(rx, line, re.I)]
            if hits:
                rows.append([f, i, "+".join(hits), sha(line), line[:160]])
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    rows = search(a.root)
    for f in FILES:
        print("%s: %d hit lines" % (f, sum(r[0] == f for r in rows)))
    if a.out:
        with open(a.out, "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh, lineterminator="\n")
            w.writerow(["file", "line", "patterns", "sha256_line", "text_160"])
            w.writerows(rows)


if __name__ == "__main__":
    main()
