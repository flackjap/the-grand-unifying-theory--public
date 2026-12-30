#!/usr/bin/env python3
"""Independent primary-evidence checks for the 8 ERROR-FOUND items (PREREG §5).

Imports and copies no script of the records under check. Primary evidence:
  B1 items  : data/lab/b1/original.txt (archived printed TEST 2 run) and
              data/lab/b1/timeseries.csv + summary.csv (archived dense series).
  S2 items  : the cited source text (live TECHNICAL_REPORT.md / CLAIMS_REGISTER.md lines),
              plus a supplementary look at committed B6d solver output.
Usage: primary_checks.py --root ROOT --items ITEMS_CSV --out OUTDIR
"""
import argparse, csv, os, re, sys

csv.field_size_limit(10**8)
BOUND = 0.003  # percent, the historical bound quoted in the defective text
TR = "publication/2026-12/TECHNICAL_REPORT.md"
CR = "publication/2026-12/CLAIMS_REGISTER.md"
CMD = ("python3 -I sim/lab/known_defects_annex-t1230-774401/primary_checks.py --root . "
       "--items data/lab/known_defects_annex-t1230-774401/items.csv --out data/lab/known_defects_annex-t1230-774401")


def lines_of(root, rel):
    with open(os.path.join(root, rel), "rb") as fh:
        return fh.read().decode("utf-8").split("\n")


def b1_printed(root):
    """(t, Q) pairs from the TEST 2 block of the archived printed run."""
    pat = re.compile(r"^\s*t =\s*([0-9.]+) \|.*Q\(r<20\) = ([0-9.]+) \|")
    out, start = [], None
    for i, ln in enumerate(lines_of(root, "data/lab/b1/original.txt"), 1):
        m = pat.match(ln)
        if m:
            start = start or i
            out.append((float(m.group(1)), float(m.group(2)), i))
    return out


def b1_dense(root):
    series = {}
    with open(os.path.join(root, "data/lab/b1/timeseries.csv"), newline="") as fh:
        for r in csv.DictReader(fh):
            series.setdefault(r["case"], []).append((float(r["t"]), float(r["core_charge"])))
    amp = {}
    with open(os.path.join(root, "data/lab/b1/summary.csv"), newline="") as fh:
        for r in csv.DictReader(fh):
            amp[r["case"]] = float(r["amplitude"])
    return series, amp


def pct(series):
    q0 = series[0][1]
    return [(t, abs(q - q0) / q0 * 100.0) for t, q in series]


def b1_facts(root):
    pr = b1_printed(root)
    p = pct([(t, q) for t, q, _ in pr])
    f = {}
    f["printed_locator"] = "data/lab/b1/original.txt:%d-%d" % (pr[0][2], pr[-1][2])
    f["printed"] = ";".join("t=%g:%.5f%%" % x for x in p)
    f["end_below"] = p[-1][1] < BOUND
    f["interior_below"] = [t for t, v in p[1:-1] if v < BOUND]
    f["above"] = [t for t, v in p if v >= BOUND]
    f["max"] = max(v for _, v in p)
    f["pct"] = p
    series, amp = b1_dense(root)
    per = {}
    for case, s in sorted(series.items()):
        d = pct(s)
        per[case] = dict(amp=amp.get(case), end=d[-1][1], end_below=d[-1][1] < BOUND,
                         n_below_tpos=sum(1 for t, v in d[1:] if v < BOUND),
                         n_above=sum(1 for _, v in d if v >= BOUND), mx=max(v for _, v in d),
                         all=[v for _, v in d])
    f["dense"] = per
    return f


class NotDetermined(Exception):
    """Required primary evidence missing: verdict must be CORRECTION-NOT-DETERMINED (ADDENDUM_1 A3.2)."""


def b1_propositions(corr):
    """Fixed phrase table of PREREG_ADDENDUM_1 A3.1. Returns list of (name, arg)."""
    c = corr.lower()
    props = []
    if "at the endpoint" in c or "at the final time" in c:
        props.append(("end_below", None))
    if "but not at every sample" in c:
        props.append(("not_every", None))
    if "largest sampled excursion exceeded" in c:
        props.append(("max_exceeds", None))
    for m in re.finditer(r"(?:less than|below)\s+([0-9.]+)%", c):
        props.append(("bound_value", float(m.group(1))))
    if re.search(r"\balso\b", c):
        props.append(("also_controls", None))
    if re.search(r"\b(only|never|always)\b", c) or re.search(r"(?<!not )at every sample", c):
        props.append(("exclusive", None))
    named = {float(m.group(1)) for m in re.finditer(r"(?:less than|below)\s+([0-9.]+)%", c)}
    for m in re.finditer(r"([0-9]+(?:\.[0-9]+)?)\s*%", c):
        if float(m.group(1)) not in named:
            props.append(("number", m.group(1)))
    return props


def verdict_b1(item, corr, f):
    """Returns (verdict, values, locator). Every recognized proposition of the correction must hold."""
    loc = f["printed_locator"] + "; data/lab/b1/timeseries.csv (col core_charge); data/lab/b1/summary.csv (col amplitude)"
    pert = {c: v for c, v in f["dense"].items() if c != "baseline" and (v["amp"] or 0) > 0}
    if not pert:
        raise NotDetermined("no perturbed controls in summary.csv")
    allvals = [v for _, v in f["pct"]] + [x for v in pert.values() for x in v["all"]]
    props = b1_propositions(corr)
    res = []
    for name, arg in props:
        if name == "end_below":
            ok = f["end_below"]
        elif name == "not_every":
            ok = bool(f["above"])
        elif name == "max_exceeds":
            ok = f["max"] > BOUND
        elif name == "bound_value":
            ok = abs(arg - BOUND) < 1e-12
        elif name == "also_controls":
            ok = all(v["end_below"] and v["n_above"] > 0 for v in pert.values())
        elif name == "exclusive":  # 'only at the end' is contradicted when an interior sample is below the bound
            ok = not f["interior_below"] and all(v["n_below_tpos"] <= 1 for v in pert.values())
        elif name == "number":
            d = len(arg.split(".")[1]) if "." in arg else 0
            ok = abs(float(arg) - BOUND) < 1e-12 or any(round(x, d) == float(arg) for x in allvals)
        res.append((name, ok))
    contradicts_defect = bool(f["interior_below"]) and all(v["n_below_tpos"] > 1 for v in pert.values()) \
        if item == "L2V-TR:743" else bool(f["interior_below"]) or f["max"] > BOUND
    parts = ["%s:end=%.5f%%,n_below(t>0)=%d,n_at_or_above=%d,max=%.5f%%" % (
        c, v["end"], v["n_below_tpos"], v["n_above"], v["mx"]) for c, v in sorted(pert.items())]
    vals = ("printed |dQ|/Q0: %s; endpoint below bound=%s; printed samples at/above bound t=%s; "
            "printed interior samples below bound t=%s; printed max=%.5f%%; perturbed controls: %s; "
            "correction propositions=%s; defect contradicted=%s") % (
        f["printed"], f["end_below"], f["above"], f["interior_below"], f["max"], " | ".join(parts),
        ";".join("%s=%s" % x for x in res), contradicts_defect)
    if not res:
        return "CORRECTION-NOT-DETERMINED", vals, loc
    ok = all(x for _, x in res) and contradicts_defect
    return ("CORRECTION-CONFIRMED" if ok else "CORRECTION-DISPUTED"), vals, loc


# S2 checks: (file, line, substring, expected_presence, provenance field). ADDENDUM_1 A3.3: every substring
# must occur verbatim in the item's OWN recorded correction ('corr'), quoted defective text ('defect') or
# record rationale ('reason'); no other item's text is pooled.
S2_CLAIMS = {
    "N8-S2-L70": [
        (TR, 375, r"$h\in\{0.25,0.20,0.16\}$ on the B6d stage-2c/2d $(L,h)$ ladder", True, "corr"),
        (CR, 712, r"$h\in\{0.25,0.20,0.16\}$", True, "corr"),
        (TR, 375, r"$h\in\{0.32,0.25,0.16\}$", True, "corr"),
    ],
    "N8-S2-L71": [
        (TR, 376, r"stage-2c/2d ladder $(L_\rho,L_z)=s(64,80)$ with $s\in\{1,1.25,1.5\}$, up to $(96,120)$", True, "corr"),
        (CR, 712, r"on the nine grids $(L_\rho,L_z)=s(64,80)$, $s\in\{1,1.25,1.5\}$", True, "corr"),
        (TR, 0, r"Finite box $L_\rho\in\{52,64,80\}$, $L_z\in\{60,80\}$", False, "defect"),
    ],
    "N8-S2-L73": [
        (TR, 369, r"`sim/lab/b6d/`", True, "corr"),
        (TR, 369, r"`sim/lab/b6d/stage2b/`", True, "corr"),
        # ADDENDUM_2: 'still names only `sim/lab/b6d/` and `sim/lab/b6d/stage2b/`' is checked as set equality of
        # the backticked sim/lab/b6d paths on TR:369 (replaces A3.4's stage2c/stage2d absence substrings).
        (TR, 369, ("`sim/lab/b6d/`", "`sim/lab/b6d/stage2b/`"), "ONLY", "corr"),
        (TR, 375, r"stage-2c/2d $(L,h)$ ladder", True, "corr"),
        (TR, 376, r"40,52,64,80", True, "reason"),
        (TR, 377, r"stages 2c and 2d", True, "corr"),
        (CR, 705, r"B6c tests re-scored under the two-centre condition on the committed stage `2b` data", True, "defect"),
        (CR, 708, r"3 of 9 pre-registered grids not run under the budget rule", True, "defect"),
        (CR, 710, r"the S125_H20 ladder solves", True, "defect"),
        (CR, 563, r"G_r40", True, "defect"),
        (CR, 563, r"B6C-03", True, "corr"),
    ],
}
LADDER2D = "data/lab/b6d/stage2d/ladder.csv"
CK2D = "data/lab/b6d/stage2d/ck_rows.csv"
LADDER2C = "data/lab/b6d/stage2c/ladder.csv"
B6C = "data/lab/b6c/configs.csv"


def need_rows(root, rel, cols):
    p = os.path.join(root, rel)
    if not os.path.exists(p):
        raise NotDetermined("missing primary file " + rel)
    with open(p, newline="") as fh:
        rows = list(csv.DictReader(fh))
    if not rows or any(c not in rows[0] for c in cols):
        raise NotDetermined("missing columns %s in %s" % (cols, rel))
    return rows


def solver_checks(item, root):
    """Committed solver output. Returns (list of (label, ok), locators). Raises NotDetermined if absent."""
    out, locs = [], []
    lad = need_rows(root, LADDER2D, ["grid", "s", "h", "bc", "conv"])
    locs.append(LADDER2D + " (cols grid,s,h,bc,conv)")
    grids = {r["grid"] for r in lad}
    cells = {(r["grid"], r["bc"]) for r in lad}
    hs = {float(r["h"]) for r in lad}
    ss = {float(r["s"]) for r in lad}
    bcs = {r["bc"] for r in lad}
    conv = all(r["conv"] == "1" for r in lad)
    out.append(("stage2d ladder: %d grids x %d bcs, all conv=%s, h=%s, s=%s" % (
        len(grids), len(bcs), conv, sorted(hs), sorted(ss)),
        len(grids) == 9 and len(cells) == 18 and len(bcs) == 2 and conv))
    if item == "N8-S2-L70":
        out.append(("stage2d h set == {0.16,0.2,0.25}", hs == {0.16, 0.2, 0.25}))
    if item == "N8-S2-L71":
        ck = need_rows(root, CK2D, ["Lrho", "Lz_req"])
        locs.append(CK2D + " (cols Lrho,Lz_req)")
        lr = {float(r["Lrho"]) for r in ck}
        lz = {float(r["Lz_req"]) for r in ck}
        out.append(("stage2d s set == {1,1.25,1.5}", ss == {1.0, 1.25, 1.5}))
        out.append(("ck_rows Lrho=%s Lz=%s: 96 in Lrho, {100,120} in Lz" % (sorted(lr), sorted(lz)),
                    96.0 in lr and {100.0, 120.0} <= lz))
    if item == "N8-S2-L73":
        s125 = [r for r in lad if r["grid"] == "S125_H20"]
        out.append(("stage2d S125_H20 s=1.25 h=0.2 (n=%d)" % len(s125),
                    bool(s125) and all(float(r["s"]) == 1.25 and float(r["h"]) == 0.2 for r in s125)))
        c = need_rows(root, LADDER2C, ["grid", "bc"])
        locs.append(LADDER2C + " (cols grid,bc)")
        cb = {r["bc"] for r in c if r["grid"] == "S125_H20"}
        out.append(("stage2c S125_H20 bcs=%s" % sorted(cb), len(cb) >= 2))
        g = need_rows(root, B6C, ["grid", "Lrho"])
        locs.append(B6C + " (cols grid,Lrho)")
        lr40 = {r["Lrho"] for r in g if r["grid"] == "G_r40"}
        out.append(("b6c G_r40 Lrho=%s" % sorted(lr40), lr40 == {"40"}))
    return out, locs


def verdict_s2(item, rec, root):
    ok, parts, locs = True, [], []
    pools = {"corr": rec["correction_text"], "defect": rec["quoted_text"], "reason": rec["reason_text"]}
    for f, ln, sub, expect, origin in S2_CLAIMS[item]:
        if expect == "ONLY":
            if not all(x in pools[origin] for x in sub):
                ok = False
                parts.append("PROVENANCE-FAIL(%s):%s" % (origin, sub))
                continue
            if not os.path.exists(os.path.join(root, f)):
                raise NotDetermined("missing " + f)
            named = set(re.findall(r"`sim/lab/b6d/[^`]*`", lines_of(root, f)[ln - 1]))
            got = named == set(sub)
            locs.append("%s:%d" % (f, ln))
            parts.append("%s:%d names only %s: named=%s -> %s" % (os.path.basename(f), ln, list(sub), sorted(named), got))
            ok = ok and got
            continue
        if sub not in pools[origin]:
            ok = False
            parts.append("PROVENANCE-FAIL(%s):%s" % (origin, sub))
            continue
        if not os.path.exists(os.path.join(root, f)):
            raise NotDetermined("missing " + f)
        L = lines_of(root, f)
        if ln:
            got = sub in L[ln - 1]
            locs.append("%s:%d" % (f, ln))
        else:
            got = any(sub in x for x in L)
            locs.append("%s (whole file)" % f)
        parts.append("%s:%s %r expect=%s got=%s" % (os.path.basename(f), ln or "*", sub[:40], expect, got))
        ok = ok and (got == expect)
    sv, sl = solver_checks(item, root)
    for label, good in sv:
        parts.append("solver: %s -> %s" % (label, good))
        ok = ok and good
    locs += sl
    return ("CORRECTION-CONFIRMED" if ok else "CORRECTION-DISPUTED"), " | ".join(parts), "; ".join(locs)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True)
    ap.add_argument("--items", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    with open(a.items, newline="", encoding="utf-8") as fh:
        rec = {r["item"]: r for r in csv.DictReader(fh)}
    targets = [i for i, r in rec.items() if r["error_found"] == "True"]
    rows = []
    f = None
    for item in targets:
        r = rec[item]
        if r["correction_kind"] != "RECORDED-CORRECTION":
            rows.append(dict(item=item, verdict="CORRECTION-NOT-DETERMINED", proposed_correction=r["correction_text"],
                             primary_values="no recorded correction", primary_locator="", command=CMD))
            continue
        try:
            if item.startswith("N8-S2"):
                v, vals, loc = verdict_s2(item, r, a.root)
            else:
                f = f or b1_facts(a.root)
                v, vals, loc = verdict_b1(item, r["correction_text"], f)
        except NotDetermined as e:
            v, vals, loc = "CORRECTION-NOT-DETERMINED", "required primary evidence absent: %s" % (e,), ""
        except (OSError, KeyError, ValueError, IndexError) as e:
            v, vals, loc = "CORRECTION-NOT-DETERMINED", "operational failure: %r" % (e,), ""
        rows.append(dict(item=item, verdict=v, proposed_correction=r["correction_text"],
                         primary_values=vals, primary_locator=loc, command=CMD))
    os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(a.out, "primary_checks.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()), lineterminator="\n")
        w.writeheader()
        for x in rows:
            w.writerow(x)
    for x in rows:
        print("primary: %s %s" % (x["item"], x["verdict"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
