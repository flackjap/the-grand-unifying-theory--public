#!/usr/bin/env python3
"""Additive adjudications for the D2 r30 re-run of the committed t1222-d40302 overreach detector.

The committed adjudications.json is keyed by line number, and earlier edits have shifted those lines, so
its keys no longer match. This script never edits a committed file. It
  1. runs the committed detector's scan() unchanged on the current report and article;
  2. carries over the committed adjudication for every hit whose (file, sentence) is byte-identical to a
     hit in data/lab/d2_report/section1-t1222-d40302/overreach_hits.csv, with a provenance note;
  3. requires a hand adjudication in MANUAL for any other hit.
It writes data/lab/d2_report/foundfix-t1224-90a972/adjudications_additive.json. Exit 0 only if every
current hit is adjudicated. Run from the repository root:
    python3 -I sim/lab/d2_report/foundfix-t1224-90a972/build_additive_adjudications.py
"""
import csv, importlib.util, json, sys
from pathlib import Path

sys.dont_write_bytecode = True

ORIG = Path("sim/lab/d2_report/section1-t1222-d40302/audit_overreach.py")
COMMITTED_HITS = Path("data/lab/d2_report/section1-t1222-d40302/overreach_hits.csv")
OUT = Path("data/lab/d2_report/foundfix-t1224-90a972/adjudications_additive.json")
MANUAL = {}  # no new sentence in the D2 r30 re-run


def main():
    spec = importlib.util.spec_from_file_location("audit_overreach", ORIG)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    hits, _ = mod.scan()
    old = {}
    with COMMITTED_HITS.open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            old[(r["file"], r["sentence"])] = r
    adj, new = {}, []
    for h in hits:
        o = old.get((h["file"], h["sentence"]))
        if h["hit_id"] in MANUAL:
            adj[h["hit_id"]] = MANUAL[h["hit_id"]]
        elif o is not None:
            adj[h["hit_id"]] = {"adjudication": o["adjudication"],
                                "reason": o["reason"] + " [D2 r30 carry-over: sentence byte-identical to committed hit "
                                          + o["hit_id"] + "; line moved by earlier edits, not by D2 r30.]"}
        else:
            new.append(h["hit_id"])
    OUT.write_text(json.dumps(adj, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print("hits: %d carried: %d manual: %d new-unadjudicated: %s" % (len(hits), len(adj) - len(MANUAL), len(MANUAL), new))
    return 1 if new else 0


if __name__ == "__main__":
    sys.exit(main())
