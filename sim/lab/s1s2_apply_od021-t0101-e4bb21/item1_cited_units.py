#!/usr/bin/env python3
"""Which Section 1/2 units cite a report line changed by the item-1 task t0101-a1f6e1? (PREREG section 7)

    python3 -I sim/lab/s1s2_apply_od021-t0101-e4bb21/item1_cited_units.py [--s1 P] [--s2 P] [--out CSV]

Line level: every report-line citation (`TECHNICAL_REPORT.md:N`, bare ':N' continuations, [loc: ...:N], 'TR line N',
'TR §x, lines A-B') is intersected with the 20 changed lines of data/lab/tr_apply_item1-t0101-a1f6e1/approved.json
(the live line must carry its new_line_sha256). Section level (secondary): every draft line that names a report section
containing a changed line. Verdicts are the author's reading of the live text (ADJ below), stated with reasons; the
script fails if a hit has no adjudication or an adjudication has no hit. No draft line is edited here.
"""
import argparse, csv, json, re, sys
from pathlib import Path

sys.dont_write_bytecode = True  # no __pycache__ in the patch
sys.path.insert(0, str(Path(__file__).resolve().parent))
import spec  # noqa: E402
from common import DATA, h  # noqa: E402

APPROVED = "data/lab/tr_apply_item1-t0101-a1f6e1/approved.json"
LOCS = [re.compile(r"TECHNICAL_REPORT\.md:(\d+)"), re.compile(r"TR line (\d+)")]
RANGE = re.compile(r"TR §[0-9.]+, lines (\d+)[–-](\d+)")
CONT = re.compile(r"(?<![\w`$]):(\d+)\b")
SEC = re.compile(r"§§?\s?((?:\d+(?:\.\d+)?)(?:(?:, | and )\d+(?:\.\d+)?)*)")
# author adjudication of every hit (key: draft short name, line, level) -> (verdict, reason)
ADJ = {
    ("S1", 52, "section"): ("FAITHFUL",
        "S1:52 is a coverage statement over the drafted report sections 3, 4, 6, 7, 8, 10 and 11 (no model outside CL1-CL5). "
        "The item-1 edits to lines 40, 92, 440, 445, 477, 682, 683, 743, 793, 814, 843, 1076, 1077, 1091, 1092, 1095, 1110, "
        "1115, 1118 and 1125 qualify B1, B6d, B4k and C1a statements (article eligibility rule, core-charge wording, "
        "algebraic-error certificates, BJK/Krein wording, R0 scope, the 4 pi C sigma_inf = E attribution); none adds a "
        "model from another admissible family, so the coverage statement still holds."),
    ("S2", 67, "section"): ("FAITHFUL",
        "Mechanical match only: the bare '§4' in S2:67 is 'the neutrality standard §4', not a report section. The report "
        "sections S2:67 names (3.2, 3.20, 4.2, 4.17, 6.1, 7.10) contain none of the 20 changed lines, so the audit "
        "description is unaffected by the item-1 edits."),
    ("S2", 72, "section"): ("FAITHFUL",
        "S2:72 cites report section 7.2 only as the place where stage-2d results (B6D-29 ... B6D-37) are cited. The item-1 "
        "edits to lines 682 and 683 add finite-grid algebraic-error certificate qualifications to section 7.2; section 7.2 "
        "still cites the stage-2d results (B6D-30 ... B6D-37 occur in lines 673-685), and S2:72 states nothing about the "
        "certificate question. The pointer is unchanged by this task's lockstep edit of S2:72."),
}


def sections(tr):
    """line number -> list of enclosing section numbers (e.g. ['7', '7.2'])"""
    cur, top, res = None, None, {}
    for n, line in enumerate(tr, 1):
        m = re.match(r"^(#{2,3}) (\d+)(?:\.(\d+[a-z]?))?[ .]", line)
        if m:
            if m.group(1) == "##":
                top, cur = m.group(2), None
            else:
                top, cur = m.group(2), "%s.%s" % (m.group(2), m.group(3)) if m.group(3) else None
        res[n] = [x for x in (top, cur) if x]
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--s1", default=spec.S1); ap.add_argument("--s2", default=spec.S2)
    ap.add_argument("--out", default=str(DATA / "item1_cited_units.csv"))
    a = ap.parse_args()
    appr = json.loads(Path(APPROVED).read_text(encoding="utf-8"))
    tr = Path(spec.TR).read_text(encoding="utf-8").split("\n")
    changed = {}
    for v in appr["lines"]:
        n = int(v["line"])
        if h(tr[n - 1]) != v["new_line_sha256"]:
            print("FAIL: live TR:%d is not the item-1 new line" % n); return 1
        changed[n] = v
    secmap = sections(tr)
    chsec = {}
    for n in changed:
        for s in secmap[n]:
            chsec.setdefault(s, []).append(n)
    hits, nref = [], 0
    for short, p in (("S1", a.s1), ("S2", a.s2)):
        for ln, line in enumerate(Path(p).read_text(encoding="utf-8").split("\n"), 1):
            refs = set()
            for rx in LOCS:
                refs |= {int(x) for x in rx.findall(line)}
            for m in RANGE.finditer(line):
                refs |= set(range(int(m.group(1)), int(m.group(2)) + 1))
            if "TECHNICAL_REPORT.md" in line:
                refs |= {int(x) for x in CONT.findall(line)}
            nref += len(refs)
            for r in sorted(refs & set(changed)):
                hits.append((short, ln, "line", "TR:%d" % r))
            secs = set()
            for m in SEC.finditer(line):
                secs |= set(re.split(r", | and ", m.group(1)))
            for s in sorted(secs & set(chsec)):
                hits.append((short, ln, "section", "§%s (changed lines %s)" % (s, ",".join(map(str, sorted(chsec[s]))))))
    fails = []
    keys = {(s, l, lev) for s, l, lev, _ in hits}
    for k in keys - set(ADJ):
        fails.append("hit without adjudication: %s" % (k,))
    for k in set(ADJ) - keys:
        fails.append("adjudication without hit: %s" % (k,))
    with open(a.out, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["draft", "line", "level", "cited", "verdict", "reason", "edited_by_this_task"])
        for s, l, lev, c in hits:
            v, why = ADJ.get((s, l, lev), ("MISSING", ""))
            ed = "yes (lockstep S2-L72; cited clause kept verbatim)" if (s, l) == ("S2", 72) else "no"
            w.writerow([s, l, lev, c, v, why, ed])
    line_hits = sum(1 for x in hits if x[2] == "line")
    print("item1_cited_units: changed TR lines %d (all live = new_line_sha256); report-line references in drafts %d; "
          "line-level hits %d; section-level hits %d" % (len(changed), nref, line_hits, len(hits) - line_hits))
    for x in fails:
        print("FAIL " + x)
    print("ITEM1_CITED: %s" % ("PASS" if not fails else "FAIL (%d)" % len(fails)))
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
