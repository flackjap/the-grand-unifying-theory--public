#!/usr/bin/env python3
"""Build the additive adjudication file for the r29 re-run of the t1222-d40302 overreach scan.

The committed adjudications.json is keyed by TR:<line>:<sentence>/ART:<line>:<sentence>; the 2026-12-23
edits shifted TR lines, so its keys no longer match. This script (it never edits the committed file):
  1. runs the committed detector's scan() unchanged on the current TECHNICAL_REPORT.md / POPULAR_SCIENCE_ARTICLE.md;
  2. for every current hit whose (file, sentence text) is byte-identical to a hit in the committed
     data/lab/d2_report/section1-t1222-d40302/overreach_hits.csv, carries that committed adjudication and reason,
     appending a provenance note;
  3. lists every hit without an identical committed sentence as NEW; NEW hits must be adjudicated by hand under
     the original rule (PREREG §3 of t1222-d40302: OK / OVERREACH / AMBIGUOUS + reason) in MANUAL below.
Exit 0 only if every current hit is adjudicated. Run from the repository root:
    python3 -I sim/lab/d2_report/s1s2fix-t1224-14e4f8/build_additive_adjudications.py
"""
import csv, importlib.util, json, sys
from pathlib import Path

sys.dont_write_bytecode = True  # importing the committed detector must not write __pycache__ into its directory

HERE = Path(__file__).resolve().parent
ORIG = Path("sim/lab/d2_report/section1-t1222-d40302/audit_overreach.py")
COMMITTED_HITS = Path("data/lab/d2_report/section1-t1222-d40302/overreach_hits.csv")
OUT = HERE / "adjudications_additive.json"
MANUAL = {}  # hit_id -> {"adjudication": ..., "reason": ...}; empty: the r29 re-run found no new sentence


def main():
    spec = importlib.util.spec_from_file_location("audit_overreach", ORIG)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    hits, _ = mod.scan()
    old = {}
    for r in csv.DictReader(open(COMMITTED_HITS, encoding="utf-8")):
        old.setdefault((r["file"], r["sentence"]), r)
    adj, new = {}, []
    for h in hits:
        k = (h["file"], h["sentence"])
        if k in old:
            o = old[k]
            adj[h["hit_id"]] = {"adjudication": o["adjudication"],
                                "reason": o["reason"] + " [r29 t1224-14e4f8: carried from committed key %s; sentence text byte-identical; line re-read at the current snapshot]" % o["hit_id"]}
        elif h["hit_id"] in MANUAL:
            adj[h["hit_id"]] = MANUAL[h["hit_id"]]
        else:
            new.append(h["hit_id"])
    for h in hits:
        print("%s\t%s" % (h["hit_id"], "CARRIED" if (h["file"], h["sentence"]) in old else ("MANUAL" if h["hit_id"] in MANUAL else "NEW-UNADJUDICATED")))
    print("current hits: %d; carried: %d; manual: %d; unadjudicated: %d" % (len(hits), sum(1 for h in hits if (h["file"], h["sentence"]) in old), len(MANUAL), len(new)))
    if new:
        print("FAIL: unadjudicated new hits %s" % new)
        return 1
    OUT.write_text(json.dumps(adj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print("written %s" % OUT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
