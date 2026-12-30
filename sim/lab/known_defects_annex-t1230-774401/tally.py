#!/usr/bin/env python3
"""Independent tally (PREREG §6). Shares no code with build.py.
Reads the needle spec (item, target, raw needle bytes, recorded line), scans raw bytes for
line boundaries itself, and re-reads the class from blockers.csv with its own parser.
Usage: tally.py ROOT SPEC_CSV OUT_CSV
"""
import csv, hashlib, sys

def line_starts(buf):
    starts, i = [0], buf.find(b"\n")
    while i != -1:
        starts.append(i + 1)
        i = buf.find(b"\n", i + 1)
    return starts

def line_of(starts, pos):
    lo, hi = 0, len(starts) - 1
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if starts[mid] <= pos:
            lo = mid
        else:
            hi = mid - 1
    return lo + 1

def main(root, spec, out):
    cls = {}
    with open(root + "/data/lab/readiness_matrix_successor-t1230-5670ee/blockers.csv", "rb") as fh:
        rdr = csv.reader(fh.read().decode("utf-8").splitlines(True))
        hdr = next(rdr)
        ci, vi = hdr.index("item"), hdr.index("verdict_or_severity")
        for row in rdr:
            cls[row[ci]] = row[vi]
    # ADDENDUM_1 A4: the 3 added items take their class from items_n78.csv (column 'tier'); no default class.
    with open(root + "/data/lab/readiness_matrix_successor-t1230-5670ee/items_n78.csv", "rb") as fh:
        rdr = csv.reader(fh.read().decode("utf-8").splitlines(True))
        hdr = next(rdr)
        n78 = [(row[hdr.index("item")], row[hdr.index("tier")]) for row in rdr]

    def n78_class(item):
        hit = [t for k, t in n78 if k.endswith("-" + item)]
        return hit[0] if len(hit) == 1 else "MISSING-RECORD"
    res = []
    with open(spec, newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            needle = bytes.fromhex(r["needle_hex"])
            with open(root + "/" + r["target"], "rb") as g:
                buf = g.read()
            st = line_starts(buf)
            hits, p = [], buf.find(needle) if needle else -1
            while p != -1:
                hits.append(line_of(st, p))
                p = buf.find(needle, p + 1)
            if not hits:
                v = "ABSENT"
            elif len(hits) > 1:
                v = "AMBIGUOUS"
            else:
                v = "PRESENT" if hits[0] == int(r["line"]) else "MOVED"
            res.append((r["item"], v, hashlib.sha256(needle).hexdigest(),
                        cls.get(r["item"]) or n78_class(r["item"])))
    with open(out, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["item", "persistence", "quoted_text_sha256", "defect_class"])
        w.writerows(res)
    print("tally: items=%d" % len(res))

if __name__ == "__main__":
    main(*sys.argv[1:4])
