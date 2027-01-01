#!/usr/bin/env python3
"""Task t0101-a1f6e1, PREREG §4: every [reg: ID; KIND; STATUS] tag on every edited line equals its unique register row.

    python3 -I regtags.py REPORT APPROVED_JSON REGISTER

Register rows = rows of the main claims table (header '| ID | Claim | Kind | Scope | Source | Status | Reviews / PRs |')
up to the next table header. Short-form tags [reg: ID] need only a unique row. Also reports, for old vs new text of
each edited line, the tag multiset, so a dropped or added tag is visible (informational).
"""
import json, re, sys

rep, appr, regf = sys.argv[1:4]
composed = sys.argv[4] if len(sys.argv) > 4 else None  # optional Part B composed_units.csv
L = open(rep, encoding="utf-8").read().split("\n")
rec = json.load(open(appr, encoding="utf-8"))
R = open(regf, encoding="utf-8").read().split("\n")
hdr = [i for i, l in enumerate(R) if re.match(r"\|\s*ID\s*\|\s*Claim\s*\|\s*Kind\s*\|\s*Scope\s*\|\s*Source\s*\|\s*Status\s*\|", l)]
assert len(hdr) == 1, "main table header not unique"


def split_row(line):
    # same cell rule as sim/lab/d1_register/check_register.py split_row (re-implemented here; that file is not
    # edited): split on | not inside $...$ or `...`, keeping backslash-| escapes
    cells, cur, in_math, in_code = [], "", False, False
    body = line.strip()
    body = body[1:] if body.startswith("|") else body
    body = body[:-1] if body.endswith("|") else body
    i = 0
    while i < len(body):
        ch = body[i]
        if ch == "\\" and i + 1 < len(body) and body[i + 1] == "|":
            cur += "\\|"
            i += 2
            continue
        if ch == "`" and not in_math:
            in_code = not in_code
        elif ch == "$" and not in_code:
            in_math = not in_math
        if ch == "|" and not in_math and not in_code:
            cells.append(cur)
            cur = ""
        else:
            cur += ch
        i += 1
    cells.append(cur)
    return [c.strip() for c in cells]


rows = {}
for l in R[hdr[0] + 2:]:
    if not l.startswith("|"):
        break
    c = split_row(l)
    rows.setdefault(c[0], []).append(c)
bad = n = 0
items = list(rec["lines"])
if composed:
    import csv
    for r in csv.DictReader(open(composed, encoding="utf-8", newline="")):
        items.append({"line": int(r["line"]), "new_string": r["new_line"], "old_string": r["old_line"]})
for x in items:
    ln = x["line"]
    tags = re.findall(r"\[reg: ([^\]]+)\]", L[ln - 1])
    old = re.findall(r"\[reg: ([^\]]+)\]", L[ln - 1].replace(x["new_string"], x["old_string"]))
    for t in [part for tg in tags for part in tg.split(" · ")]:
        n += 1
        p = [s.strip() for s in t.split(";")]
        rr = rows.get(p[0], [])
        if len(rr) != 1:
            print("FAIL line %d tag [%s]: %d register rows" % (ln, t, len(rr))); bad += 1; continue
        kind, status = rr[0][2], rr[0][5]
        if len(p) >= 3 and (p[1] != kind or p[2] != status):
            print("FAIL line %d tag [%s]: register Kind=%s Status=%s" % (ln, t, kind, status)); bad += 1
        else:
            print("ok   line %d [%s]" % (ln, t))
    if sorted(tags) != sorted(old):
        print("info line %d tags old->new: removed %s added %s" % (ln, sorted(set(old) - set(tags)), sorted(set(tags) - set(old))))
print("REGTAGS: %s (%d tags on %d edited lines, %d failures)" % ("PASS" if not bad else "FAIL", n, len(items), bad))
sys.exit(1 if bad else 0)
