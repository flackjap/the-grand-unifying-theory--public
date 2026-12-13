#!/usr/bin/env python3
"""Section 8 margin-versus-stated-budget audit (lab task D2 r9). Read-only arithmetic on committed files.

Reads the frozen item list and rule from data/lab/d2_report/section8/PREREG.md (after checking its SHA-256
against PREREG.sha256.txt), extracts every value, cutoff and budget figure from the named file:line (regex) or
CSV row/column, and applies the frozen classification rule. It runs no solver and produces no new physics number.

Usage (from the repository root):
  python3 -I sim/lab/d2_report/section8_margins.py            # print the table as CSV to stdout
  python3 -I sim/lab/d2_report/section8_margins.py --write    # also write data/lab/d2_report/section8/table.csv
  python3 -I sim/lab/d2_report/section8_margins.py --check    # exit 1 unless table.csv and posthoc.csv are reproduced exactly
  python3 -I sim/lab/d2_report/section8_margins.py --posthoc  # print the disclosed post-hoc side readings (POSTHOC.md)
Exit 1 on any locator that does not match (operational failure, never a label).
"""
import csv, hashlib, io, json, re, sys

D = "data/lab/d2_report/section8"
PRIMARY = {"G", "S", "P", "L", "F"}
COLS = ["id", "reg", "sections", "quantity", "registered_verdict", "value", "value_locator", "cutoff", "cutoff_locator",
        "margin", "budget_figures", "budget_primary", "label", "budget_all", "supplementary_label"]


class LocatorError(Exception):
    pass


def lines_of(path, cache={}):
    if path not in cache:
        cache[path] = open(path, encoding="utf-8").read().replace("−", "-").splitlines()
    return cache[path]


def grab(loc, ngroups=1):
    ln = lines_of(loc["f"])[loc["l"] - 1]
    m = re.search(loc["re"], ln)
    if not m:
        raise LocatorError("no match %s:%d %r" % (loc["f"], loc["l"], loc["re"]))
    if "literal" in loc:
        return [float(loc["literal"])]
    if loc.get("pow10"):  # captured decimal exponent e -> 10**e (post-hoc readings only)
        return [10.0 ** int(m.group(1))]
    # a sentence-final period captured by [0-9.]+ is stripped (disclosed parsing fix, D2_R9_REPORT.md)
    return [float(m.group(i + 1).rstrip(".")) * loc.get("scale", 1.0) for i in range(ngroups)]


def csvrow(path, conds):
    for r in csv.DictReader(open(path, encoding="utf-8")):
        if all(r[k] == v for k, v in zip(conds[0::2], conds[1::2])):
            return r
    raise LocatorError("no row %s %s" % (path, conds))


def budget(b, v):
    op = b["op"]
    if op == "num":
        return grab(b)[0], "%s:%d" % (b["f"], b["l"])
    if op == "rel":
        return grab(b)[0] * abs(v), "%s:%d (x|v|)" % (b["f"], b["l"])
    if op == "absdiff":
        a, c = grab(b, 2)
        return abs(a - c) * b.get("scale", 1.0), "%s:%d" % (b["f"], b["l"])
    if op == "csvdiff":
        r1, r2 = (csvrow(b["f"], c) for c in b["rows"])
        return abs(float(r1[b["col"]]) - float(r2[b["col"]])) * b.get("scale", 1.0), \
            "%s rows %s/%s col %s" % (b["f"], r1["grid"], r2["grid"], b["col"])
    if op == "c1a_hfloor":
        rows = [r for r in csv.DictReader(open(b["f"], encoding="utf-8")) if float(r["alpha_b"]) == 0.0]
        fine = [r for r in rows if abs(float(r["h"]) - 0.01) < 1e-12]
        if not fine:
            raise LocatorError("no h=0.01 rows in %s" % b["f"])
        top = max(fine, key=lambda r: abs(float(r[b["col"]])))
        # same omega and same box R as the h=0.01 row (disclosed disambiguation, D2_R9_REPORT.md)
        prev = [r for r in rows if r["omega"] == top["omega"] and r["R"] == top["R"] and abs(float(r["h"]) - 0.02) < 1e-12]
        if len(prev) != 1:
            raise LocatorError("no unique h=0.02 row at omega=%s" % top["omega"])
        return abs(float(top[b["col"]]) - float(prev[0][b["col"]])), \
            "%s omega=%s R=%s h=0.01 vs 0.02 col %s" % (b["f"], top["omega"], top["R"], b["col"])
    if op == "csvpair":  # post-hoc PH-D only (revision 2): |col(row1) - col(row2)| x scale, adjacent ladder rungs
        r1, r2 = (csvrow(b["f"], c) for c in b["rows"])
        return abs(float(r1[b["col"]]) - float(r2[b["col"]])) * b.get("scale", 1.0), "%s rows %s vs %s col %s" % (
            b["f"], "/".join(b["rows"][0][1::2]), "/".join(b["rows"][1][1::2]), b["col"])
    if op == "csvratiodiff":  # post-hoc PH-D only: |col(n1)/col(d1) - col(n2)/col(d2)| (residual-ratio rungs)
        n1, d1, n2, d2 = (float(csvrow(b["f"], c)[b["col"]]) for c in b["rows"])
        return abs(n1 / d1 - n2 / d2), "%s ratio rows %s vs %s col %s" % (
            b["f"], "/".join(b["rows"][0][1::2]) + ":" + "/".join(b["rows"][1][1::2]),
            "/".join(b["rows"][2][1::2]) + ":" + "/".join(b["rows"][3][1::2]), b["col"])
    if op == "csvminus":  # post-hoc readings only: col(row) minus a stated figure
        r = csvrow(b["f"], b["rows"])
        return float(r[b["col"]]) - grab(b["minus"])[0], "%s row %s col %s minus %s:%d" % (
            b["f"], "/".join(b["rows"][1::2]), b["col"], b["minus"]["f"], b["minus"]["l"])
    raise LocatorError("unknown op %s" % op)


def label(m, figs):
    if not figs:
        return "", "NO-BUDGET-STATED"
    B = max(figs)
    return B, ("MARGIN-EXCEEDS-STATED-BUDGET" if m > B else "MARGIN-WITHIN-STATED-BUDGET")


def g(x):
    return "" if x == "" else "%.6g" % x


def load_prereg():
    raw = open(D + "/PREREG.md", "rb").read()
    want = open(D + "/PREREG.sha256.txt").read().split()[0]
    if hashlib.sha256(raw).hexdigest() != want:
        raise LocatorError("PREREG.md SHA-256 differs from PREREG.sha256.txt")
    return json.loads(re.search(r"```json\n(.*?)```", raw.decode("utf-8"), re.S).group(1))


def table(keep=None):
    items = load_prereg()
    if len(items) > 30:
        raise LocatorError("more than 30 items")
    out = []
    for it in items:
        v = grab(it["v"])[0]
        if it.get("absvalue"):
            v = abs(v)
        c = grab(it["c"])[0]
        m = abs(v - c)
        figs = []
        for b in it["b"]:
            val, loc = budget(b, v)
            figs.append((b["k"], val, loc, b["d"]))
        bp, lp = label(m, [f[1] for f in figs if f[0] in PRIMARY])
        ba, la = label(m, [f[1] for f in figs])
        if keep is not None:
            keep[it["id"]] = (v, c, m, figs)
        out.append({"id": it["id"], "reg": it["reg"], "sections": it["sec"], "quantity": it["q"],
                    "registered_verdict": it["verdict"], "value": g(v),
                    "value_locator": "%s:%d" % (it["v"]["f"], it["v"]["l"]), "cutoff": g(c),
                    "cutoff_locator": "%s:%d" % (it["c"]["f"], it["c"]["l"]), "margin": g(m),
                    "budget_figures": "; ".join("%s=%s [%s] (%s)" % (k, g(x), loc, d) for k, x, loc, d in figs) or "none stated",
                    "budget_primary": g(bp), "label": lp, "budget_all": g(ba), "supplementary_label": la})
    return out


PH_COLS = ["id", "reading", "frozen_label", "margin", "dropped_figures", "added_figures", "posthoc_budget_primary",
           "posthoc_label", "note"]


def posthoc():
    """Disclosed post-hoc side readings (POSTHOC.md, revisions 1 and 2). Never replaces the frozen labels of table.csv.
    Every JSON block of POSTHOC.md is read in order (revision 1 block: PH-A/B/C; revision 2 block: PH-A+D, PH-D)."""
    keep = {}
    frozen = {r["id"]: r for r in table(keep)}
    spec = [x for blk in re.findall(r"```json\n(.*?)```", open(D + "/POSTHOC.md", encoding="utf-8").read(), re.S)
            for x in json.loads(blk)]
    out = []
    for it in spec:
        v, c, m, figs = keep[it["id"]]
        a = it.get("anchor")  # revision 2: the ladder cell must be the cell the registered value was read from
        if a:
            x = float(csvrow(a["f"], a["row"])[a["col"]])
            if a.get("ratio"):
                x = x / float(csvrow(a["f"], a["ratio"])[a["col"]])
            x = abs(x) * a.get("scale", 1.0) + a.get("offset", 0.0)
            if abs(x - v) > a["atol"]:
                raise LocatorError("anchor mismatch for %s: csv %r vs value %r" % (it["id"], x, v))
        dropped = [f for f in figs if f[0] in it["drop_kinds"]]
        figs2 = [f for f in figs if f[0] not in it["drop_kinds"]]
        added = []
        for b in it["add"]:
            val, loc = budget(b, v)
            added.append((b["k"], val, loc, b["d"]))
        figs2 += added
        bp, lp = label(m, [f[1] for f in figs2 if f[0] in PRIMARY])
        fmt = lambda fs: "; ".join("%s=%s [%s] (%s)" % (k, g(x), loc, d) for k, x, loc, d in fs) or "none"
        out.append({"id": it["id"], "reading": it["reading"], "frozen_label": frozen[it["id"]]["label"], "margin": g(m),
                    "dropped_figures": fmt(dropped), "added_figures": fmt(added), "posthoc_budget_primary": g(bp),
                    "posthoc_label": lp, "note": it.get("note", "")})
    return out


def render(rows, cols=COLS):
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=cols, lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return buf.getvalue()


def main():
    try:
        text = render(table())
        ptext = render(posthoc(), PH_COLS)
    except (LocatorError, OSError, ValueError, KeyError) as e:
        print("OPERATIONAL FAILURE:", e, file=sys.stderr)
        return 1
    if "--check" in sys.argv:
        ok = open(D + "/table.csv", encoding="utf-8").read() == text
        pok = open(D + "/posthoc.csv", encoding="utf-8").read() == ptext
        print("section8_margins --check: %s (table.csv), %s (posthoc.csv)" % (
            "REPRODUCED" if ok else "MISMATCH", "REPRODUCED" if pok else "MISMATCH"))
        return 0 if ok and pok else 1
    if "--write" in sys.argv:  # table.csv (frozen rule) and posthoc.csv (disclosed side readings)
        open(D + "/table.csv", "w", encoding="utf-8").write(text)
        open(D + "/posthoc.csv", "w", encoding="utf-8").write(ptext)
    sys.stdout.write(ptext if "--posthoc" in sys.argv else text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
