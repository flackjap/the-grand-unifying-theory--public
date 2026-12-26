#!/usr/bin/env python3
"""D1 r24 (t1226-0cb2e7): register-wide search, PREREG §3 (patterns F1-F10). Read-only. Stdlib only.

    python3 -I sim/lab/d1_r24_b6dnotes-t1226-0cb2e7/search.py --root ROOT --out search_hits.csv
"""
import argparse, csv, hashlib, re

REG = "publication/2026-12/CLAIMS_REGISTER.md"
PATTERNS = [  # F1-F8 verbatim from sim/lab/d2_r33p_b6d7cell-t1226-c7633b/search.py; F9-F10 PREREG §3
    ("F1", r"algebraic[- ](solver )?(σ |\$\\sigma\$ )?error"),
    ("F2", r"not bounded|unbounded|no (rigorous )?(algebraic[- ]error )?bound"),
    ("F3", r"MODERATE"),
    ("F4", r"\bfive\b[^.;|]{0,40}\b(cert|cells?\b|finite-grid)"),
    ("F5", r"not controlled"),
    ("F6", r"NOT-CERTIFIED|uncertified"),
    ("F7", r"\bC3\b|G_h16`?,? (at )?`?R0=36"),
    ("F8", r"\"?[Cc]onverged\"? (means|is|there is) (only )?(that|a stopping)"),
    ("F9", r"could hide|may hide|slow modes|stagnation|proxy, not an? "),
    ("F10", r"(bound|certificat)[^|]{0,120}remain(s)? open|remain(s)? open[^|]{0,120}(bound|certificat)"),
]


def sha(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def search(root, upto=None):
    rows = []
    lines = open(root.rstrip("/") + "/" + REG, encoding="utf-8").read().split("\n")
    for i, line in enumerate(lines, 1):
        if upto and i > upto:
            break
        hits = [pid for pid, rx in PATTERNS if re.search(rx, line, re.I)]
        if hits:
            rows.append([i, "+".join(hits), sha(line), line[:160]])
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--out", required=True)
    ap.add_argument("--upto", type=int, default=None)
    a = ap.parse_args()
    rows = search(a.root, a.upto)
    with open(a.out, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["line", "patterns", "sha256_line", "text_160"])
        w.writerows(rows)
    print("%s: %d hit lines" % (REG, len(rows)))


if __name__ == "__main__":
    main()
