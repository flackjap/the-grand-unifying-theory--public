#!/usr/bin/env python3
"""Locator and verdict join for the pre-review defects ledger r2 (task t1228-1494b9, PREREG Q3, Q5, Q7).

  locate   : apply the sealed trigger rules (PREREG Q3) to the six targets -> locations.csv
  verdicts : join locations with the author's adjudications (verdicts.json); every location needs exactly one
             verdict and a verbatim anchor present on its line, else exit 1 -> verdicts.csv
  persist  : the 12-27 ledger's P6 rule, unchanged, over data/lab/prereview_defects-t1227-9a6c4f/ledger.csv
             -> persistence_1227.csv (with the PREREG Q7 'touched' flag; needs blockers.csv for rule (b))

Usage: python3 -I locate.py {locate|verdicts|persist} --root <tree> --out <dir> [--target-override REL=PATH]
"""
import argparse, csv, json, re, sys
from pathlib import Path

TARGETS = {
    "TR": "publication/2026-12/TECHNICAL_REPORT.md",
    "CR": "publication/2026-12/CLAIMS_REGISTER.md",
    "ART": "publication/2026-12/POPULAR_SCIENCE_ARTICLE.md",
    "S1": "research/track-d/D2-section1-t1222-d40302/SECTION1_DRAFT.md",
    "S2": "research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md",
    "S9": "research/track-d/D2-section9-t1218-fb2b1d/SECTION9_DRAFT.md",
}
# (literal, case_insensitive) triggers; regex triggers separately. Sealed in PREREG Q3.
FAMILIES = {
    "F-B1": ([("B1-05", 0), ("B1-19", 0), ("0.003%", 0), ("0.003\\%", 0),
              ("only at the endpoint", 0), ("only at the final time", 0)], []),
    "F-RANGE": ([("B2-12", 0), ("B2-13", 0), ("whole range", 1), ("entire range", 1), ("lower end", 1)],
                [re.compile(r"\[0\.22,\s*0\.95\]")]),
    "F-EXPL": ([("C1N-01", 0), ("C1A-21", 0), ("explicit relation", 1), ("explicit statement", 1)], []),
}
SRC_DIR = Path(__file__).resolve().parent


def triggers(line, fam):
    lits, regs = FAMILIES[fam]
    hit = [s for s, ci in lits if (s.lower() in line.lower() if ci else s in line)]
    hit += [r.pattern for r in regs if r.search(line)]
    return hit


def locate(root, overrides=None):
    rows = []
    for key, rel in TARGETS.items():
        p = Path(overrides.get(rel)) if overrides and rel in overrides else root / rel
        for i, line in enumerate(p.read_text(encoding="utf-8").split("\n"), 1):
            for fam in FAMILIES:
                h = triggers(line, fam)
                if h:
                    rows.append({"target": key, "path": rel, "line": i, "family": fam,
                                 "triggers": ";".join(h), "line_text_head": line[:160]})
    return rows


def write_csv(path, rows, fields=None):
    fields = fields or list(rows[0].keys())
    with open(path, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fields, lineterminator="\n", extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def join_verdicts(root, locs, vfile):
    adj = json.loads(Path(vfile).read_text(encoding="utf-8"))
    by = {(a["path"], int(a["line"]), a["family"]): a for a in adj}
    out, errs = [], []
    for L in locs:
        k = (L["path"], int(L["line"]), L["family"])
        a = by.pop(k, None)
        if a is None:
            errs.append("no verdict for %s:%s %s" % k)
            continue
        line = (root / L["path"]).read_text(encoding="utf-8").split("\n")[int(L["line"]) - 1]
        if a["anchor"] not in line:
            errs.append("anchor not on line %s:%s %s" % k)
        if a["verdict"] not in ("HOLDS-AS-WORDED", "NEEDS-REWORDING", "ERROR-FOUND", "NOT-APPLICABLE"):
            errs.append("bad verdict %s:%s %s" % k)
        out.append({**{x: L[x] for x in ("target", "path", "line", "family", "triggers")},
                    "verdict": a["verdict"], "anchor": a["anchor"], "basis": a["basis"],
                    "t1228_verdict": a.get("t1228_verdict", ""), "correction_old": a.get("correction_old", ""),
                    "correction_new": a.get("correction_new", "")})
    errs += ["verdict without location %s:%s %s" % k for k in by]
    return out, errs


def p6(text, s, line_no):
    """12-27 ledger PREREG P6, unchanged: str.count over the whole file and over the recorded line."""
    lines = text.split("\n")
    c = text.count(s)
    if c == 0:
        return "ABSENT", c, ""
    if c > 1:
        return "AMBIGUOUS", c, ""
    found = [i + 1 for i, x in enumerate(lines) if s in x][0]
    if line_no is None:
        return "PRESENT", c, str(found)
    return ("PRESENT" if lines[line_no - 1].count(s) == 1 else "MOVED"), c, str(found)


def persist(root, out):
    led = list(csv.DictReader(open(root / "data/lab/prereview_defects-t1227-9a6c4f/ledger.csv", encoding="utf-8")))
    locs = {(r["path"], r["line"]) for r in csv.DictReader(open(out / "locations.csv", encoding="utf-8"))}
    live_ods = set()
    bp = out / "blockers.csv"
    if bp.exists():
        for r in csv.DictReader(open(bp, encoding="utf-8")):
            if r["outcome"] == "LIVE-BLOCK" and r["governing_od"].startswith("OD-"):
                live_ods.add(r["governing_od"])
    rows = []
    for r in led:
        tf, s, new, role = r["target_file"], r["check_string"], r["new_string"], r["role"]
        rl = int(r["target_line_recorded"]) if r["target_line_recorded"].isdigit() else None
        if r["persistence"] == "NOT-STRING-CHECKABLE" or not (root / tf).exists() or (not s and not new):
            v, c, f, nc = "NOT-STRING-CHECKABLE", "", "", ""
        else:
            text = (root / tf).read_text(encoding="utf-8")
            if role == "missing_new":
                nc = text.count(s)
                v, c, f = ("PRESENT" if nc == 0 else "ABSENT" if nc == 1 else "AMBIGUOUS"), "", ""
            else:
                v, c, f = p6(text, s, rl)
                nc = text.count(new) if new else ""
        touched = "a" if (tf, r["target_line_recorded"]) in locs else ("b" if r["blocking_od"] in live_ods else "no")
        rows.append({"item_id": r["item_id"], "target_file": tf, "target_line_recorded": r["target_line_recorded"],
                     "persistence_1227": r["persistence"], "persistence_now": v, "count_file": c,
                     "found_line": f, "new_count": nc, "blocking_od_1227": r["blocking_od"], "touched": touched,
                     "changed": int(v != r["persistence"])})
    write_csv(out / "persistence_1227.csv", rows)
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["locate", "verdicts", "persist"])
    ap.add_argument("--root", default=".")
    ap.add_argument("--out", required=True)
    ap.add_argument("--verdicts", default=str(SRC_DIR / "verdicts.json"))
    ap.add_argument("--target-override", action="append", default=[])
    a = ap.parse_args()
    root, out = Path(a.root), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    ov = dict(x.split("=", 1) for x in a.target_override)
    if a.mode == "locate":
        rows = locate(root, ov)
        write_csv(out / "locations.csv", rows)
        print("locations: %d" % len(rows))
    elif a.mode == "verdicts":
        locs = list(csv.DictReader(open(out / "locations.csv", encoding="utf-8")))
        rows, errs = join_verdicts(root, locs, a.verdicts)
        if rows:
            write_csv(out / "verdicts.csv", rows)
        for e in errs:
            print("ERROR", e)
        tally = {}
        for r in rows:
            tally[r["verdict"]] = tally.get(r["verdict"], 0) + 1
        print("verdicts:", json.dumps(tally, sort_keys=True))
        sys.exit(1 if errs else 0)
    else:
        rows = persist(root, out)
        print("12-27 items: %d; changed: %d; touched: %d" % (len(rows), sum(r["changed"] for r in rows),
                                                            sum(r["touched"] != "no" for r in rows)))


if __name__ == "__main__":
    main()
