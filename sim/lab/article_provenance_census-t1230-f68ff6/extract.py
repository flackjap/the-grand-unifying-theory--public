#!/usr/bin/env python3
"""Mechanical extraction of PROVENANCE-tagged sentence units (PREREG §3).

Usage (from repository root):
  python3 -I sim/lab/article_provenance_census-t1230-f68ff6/extract.py \
      --article publication/2026-12/POPULAR_SCIENCE_ARTICLE.md \
      --out data/lab/article_provenance_census-t1230-f68ff6/units.csv
"""
import argparse, csv, os, re, sys

TAG = re.compile(r"\[PROVENANCE: ([^\]]+)\]")
SPLIT = re.compile(r"(?<=[.?!])\s+(?=[A-Z*])")
EXPECTED = 33


def sentences(line):
    """Yield (start, end, text) spans of the line split by SPLIT."""
    pos = 0
    for m in SPLIT.finditer(line):
        yield pos, m.start(), line[pos:m.start()]
        pos = m.end()
    yield pos, len(line), line[pos:]


def parse_target(body):
    parts = body.split(" ", 1)
    return parts[0], (parts[1] if len(parts) > 1 else "")


def extract(article, root="."):
    with open(article, encoding="utf-8") as fh:
        lines = fh.read().split("\n")
    total = 0
    units = []
    for ln, line in enumerate(lines, 1):
        tags = list(TAG.finditer(line))
        total += len(tags)
        if not tags:
            continue
        covered = 0
        for s, e, text in sentences(line):
            inside = [t for t in tags if t.start() >= s and t.end() <= e]
            covered += len(inside)
            if inside:
                units.append((ln, text, [t.group(1) for t in inside]))
        if covered != len(tags):
            sys.exit(f"ABORT: line {ln}: {len(tags)} tags but {covered} assigned to sentences")
    rows = []
    for i, (ln, text, bodies) in enumerate(units, 1):
        paths, locs, exists = [], [], []
        for b in bodies:
            p, loc = parse_target(b)
            paths.append(p)
            locs.append(loc)
            exists.append("yes" if os.path.exists(os.path.join(root, p)) else "no")
        rows.append({
            "unit_id": f"P{i:02d}", "article_line": ln, "n_tags": len(bodies),
            "tag_bodies": " || ".join(bodies), "target_paths": " || ".join(paths),
            "locators": " || ".join(locs), "path_exists": " || ".join(exists),
            "sentence": text,
        })
    return total, rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--article", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    total, rows = extract(a.article)
    assigned = sum(r["n_tags"] for r in rows)
    if total != EXPECTED or assigned != total:
        sys.exit(f"ABORT: total tags {total}, assigned {assigned}, expected {EXPECTED}")
    with open(a.out, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    multi = sum(1 for r in rows if r["n_tags"] > 1)
    missing = sum(r["path_exists"].count("no") for r in rows)
    print(f"extract: {total} PROVENANCE tags, {assigned} assigned, {len(rows)} units "
          f"({multi} multi-tag), {missing} nonexistent target paths")


if __name__ == "__main__":
    main()
