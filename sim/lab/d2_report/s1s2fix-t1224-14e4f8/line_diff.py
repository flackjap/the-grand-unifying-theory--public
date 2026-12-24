#!/usr/bin/env python3
"""Line-level diff check for the r29 correction of the Section 1/2 drafts (task t1224-14e4f8).

Manifest mode (run once, on the pre-task drafts; their SHA-256 must equal the digests pinned by audit t1224-887bd5):
    python3 -I sim/lab/d2_report/s1s2fix-t1224-14e4f8/line_diff.py --write-manifest --orig1 S1_ORIG --orig2 S2_ORIG
  writes data/lab/d2_report/s1s2fix-t1224-14e4f8/orig_lines_manifest.json (per line: SHA-256 of the text, the bold labels,
  the [reg: ...] and [unreg: ...] tags, and for table rows the SHA-256 of each cell).
Check mode (default):
    python3 -I sim/lab/d2_report/s1s2fix-t1224-14e4f8/line_diff.py [--s1 P] [--s2 P] [--log P]
Rules: D1 the set of changed original lines equals exactly the finding lines plus the lockstep dependants;
D2 after the last original line exactly two lines are appended: one empty separator and one '*Editorial (revision r29' line;
D3 on every changed line the bold labels, [reg: ...] tags and [unreg: ...] tags are unchanged;
D4 on changed table rows only the expected cell changes (S2:54 Content, S2:62 Role(s), S1:82/83/87 Basis).
Exit 0 = PASS, 1 = FAIL.
"""
import argparse, hashlib, json, re, sys
from pathlib import Path

PIN = {"S1": "c7d6c63fd359dc3126c05e327ec3ebc0cd0c8b53731d1f7201d8e3f5332ea020",
       "S2": "86474fdc510286c7f1a132f15a2df3c9e8eb551173ce89a04c95b5e64264577e"}
FINDINGS = {"S1": [42, 43, 44, 45, 46, 47, 48, 49, 82, 83, 52, 63], "S2": [9, 54, 62, 69, 70, 71, 73, 74, 75]}
LOCKSTEP = {"S1": [41, 87], "S2": []}  # S1:41 quotes S2:9 verbatim; S1:87 (U1-13 basis) names the data file S1-L63 rests on
CELLS = {("S2", 54): {1}, ("S2", 62): {2}, ("S1", 82): {2}, ("S1", 83): {2}, ("S1", 87): {2}}
MANIFEST = Path("data/lab/d2_report/s1s2fix-t1224-14e4f8/orig_lines_manifest.json")
DEFAULT = {"S1": "research/track-d/D2-section1-t1222-d40302/SECTION1_DRAFT.md",
           "S2": "research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md"}


def h(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def describe(line):
    d = {"sha": h(line), "labels": re.findall(r"\*\*\[([A-Z_]+)\]\*\*", line),
         "reg": re.findall(r"\[reg:[^\]]*\]", line), "unreg": re.findall(r"\[unreg:[^\]]*\]", line)}
    if line.startswith("| "):
        d["cells"] = [h(c.strip()) for c in line.strip().strip("|").split("|")]
    return d


def lines_of(p):
    L = Path(p).read_text(encoding="utf-8").split("\n")
    assert L[-1] == "", "%s must end with a newline" % p
    return L[:-1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write-manifest", action="store_true")
    ap.add_argument("--orig1"); ap.add_argument("--orig2")
    ap.add_argument("--s1", default=DEFAULT["S1"]); ap.add_argument("--s2", default=DEFAULT["S2"])
    ap.add_argument("--manifest", default=str(MANIFEST))
    ap.add_argument("--log", default=None)
    a = ap.parse_args()
    if a.write_manifest:
        man = {}
        for k, p in (("S1", a.orig1), ("S2", a.orig2)):
            dig = hashlib.sha256(Path(p).read_bytes()).hexdigest()
            if dig != PIN[k]:
                print("FAIL: %s original %s has SHA-256 %s, not the audited %s" % (k, p, dig, PIN[k]))
                return 1
            man[k] = {"file_sha256": dig, "lines": [describe(l) for l in lines_of(p)]}
        Path(a.manifest).write_text(json.dumps(man, indent=0) + "\n", encoding="utf-8")
        print("manifest written: %s" % a.manifest)
        return 0
    man = json.loads(Path(a.manifest).read_text(encoding="utf-8"))
    fails, out = [], ["line_diff.py (task t1224-14e4f8)"]
    for k, p in (("S1", a.s1), ("S2", a.s2)):
        orig = man[k]["lines"]
        new = lines_of(p)
        out.append("%s original SHA-256 %s (%d lines); revised %s SHA-256 %s (%d lines)" % (
            k, man[k]["file_sha256"], len(orig), p, hashlib.sha256(Path(p).read_bytes()).hexdigest(), len(new)))
        allowed = set(FINDINGS[k]) | set(LOCKSTEP[k])
        n = min(len(orig), len(new))
        changed = [i + 1 for i in range(n) if describe(new[i])["sha"] != orig[i]["sha"]]
        out.append("%s changed original lines: %s" % (k, ",".join(map(str, changed))))
        for i in sorted(set(changed) - allowed):
            fails.append(("D1", "%s:%d changed but is neither a finding line nor a lockstep dependant" % (k, i)))
        for i in sorted(allowed - set(changed)):
            fails.append(("D1", "%s:%d is a finding/lockstep line but was not changed" % (k, i)))
        extra = new[len(orig):]
        if len(new) < len(orig):
            fails.append(("D2", "%s lost %d lines" % (k, len(orig) - len(new))))
        elif not (len(extra) == 2 and extra[0] == "" and extra[1].startswith("*Editorial (revision r29")):
            fails.append(("D2", "%s appended lines are not exactly [empty, editorial r29 line]: %d lines" % (k, len(extra))))
        for i in changed:
            o, d = orig[i - 1], describe(new[i - 1])
            for f in ("labels", "reg", "unreg"):
                if o[f] != d[f]:
                    fails.append(("D3", "%s:%d %s changed: %s -> %s" % (k, i, f, o[f], d[f])))
            if "cells" in o:
                if "cells" not in d or len(d["cells"]) != len(o["cells"]):
                    fails.append(("D4", "%s:%d table cell count changed" % (k, i)))
                    continue
                cc = {j for j in range(len(o["cells"])) if o["cells"][j] != d["cells"][j]}
                if cc != CELLS.get((k, i), set()):
                    fails.append(("D4", "%s:%d changed cells %s, expected %s" % (k, i, sorted(cc), sorted(CELLS.get((k, i), set())))))
    for r, m in fails:
        out.append("FAIL [%s] %s" % (r, m))
    out.append("RESULT: %s" % ("PASS" if not fails else "FAIL (%d; rules %s)" % (len(fails), ",".join(sorted({r for r, _ in fails})))))
    text = "\n".join(out) + "\n"
    sys.stdout.write(text)
    if a.log:
        Path(a.log).write_text(text, encoding="utf-8")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
