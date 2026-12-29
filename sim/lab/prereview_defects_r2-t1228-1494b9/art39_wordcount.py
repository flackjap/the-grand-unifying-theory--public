#!/usr/bin/env python3
"""Review R0-F3 (PREREG_ADDENDUM_R1 A2): article body word count under check_article.py, on a SCRATCH COPY.

Runs the committed sim/lab/d3_article/check_article.py (unmodified) in --tree for three article states:
baseline, the r1 ART:39 correction (zero-net-word or shorter) and the r0 ART:39 correction (+11 words).
Restores the article and verifies SHA-256 equality. Writes art39_wordcount.txt to --out.
Usage: python3 -I art39_wordcount.py --tree $LAB_SCRATCH/probe/tree --out <dir>
"""
import argparse, hashlib, re, subprocess, sys
from pathlib import Path

ART = "publication/2026-12/POPULAR_SCIENCE_ARTICLE.md"
OLD = "Whether the explicit statement for this kind of Q-ball"
STATES = [
    ("baseline", None),
    ("r1 correction", "Whether the exact all-charge statement for these Q-balls"),
    ("r0 correction", "Whether the exact statement for this kind of Q-ball, valid for every charge and not only "
                      "for very large ones,"),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tree", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    tree = Path(a.tree).resolve()
    if "scratch" not in tree.parts:
        sys.exit("refusing: --tree must be a scratch copy")
    fp = tree / ART
    orig = fp.read_bytes()
    h0 = hashlib.sha256(orig).hexdigest()
    assert orig.decode("utf-8").count(OLD) == 1
    out = []
    try:
        for name, new in STATES:
            txt = orig.decode("utf-8")
            if new is not None:
                txt = txt.replace(OLD, new, 1)
            fp.write_bytes(txt.encode("utf-8"))
            p = subprocess.run([sys.executable, "-I", "sim/lab/d3_article/check_article.py"], cwd=tree,
                               capture_output=True, text=True, timeout=300)
            wc = re.search(r"body word count: (\d+)", p.stdout)
            out.append("%s: check_article exit %d; body word count %s (range 3000-5000)"
                       % (name, p.returncode, wc.group(1) if wc else "NOT FOUND"))
    finally:
        fp.write_bytes(orig)
    if hashlib.sha256(fp.read_bytes()).hexdigest() != h0:
        sys.exit("RESTORE FAILED")
    out.append("article restored with SHA-256 equality (%s..)" % h0[:12])
    (Path(a.out) / "art39_wordcount.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    main()
