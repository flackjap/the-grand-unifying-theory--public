#!/usr/bin/env python3
"""Verify every quote, wording and cross-reference in verdicts.csv (PREREG §6),
and compute the pre-registered census outcome (PREREG §5).

Usage (from repository root):
  python3 -I sim/lab/article_provenance_census-t1230-f68ff6/quote_check.py \
     --units data/lab/article_provenance_census-t1230-f68ff6/units.csv \
     --verdicts data/lab/article_provenance_census-t1230-f68ff6/verdicts.csv \
     [--outcome data/lab/article_provenance_census-t1230-f68ff6/outcome.txt] [--self-test]
"""
import argparse, copy, csv, re, sys

ARTICLE = "publication/2026-12/POPULAR_SCIENCE_ARTICLE.md"
VERDICTS = ["CONSISTENT", "NEEDS-REWORDING", "MISSING-PREMISE", "ERROR-FOUND", "NOT-DETERMINED"]
DEFECTIVE = {"ERROR-FOUND", "MISSING-PREMISE"}
NEED_WORDING = DEFECTIVE | {"NEEDS-REWORDING"}
EXPECTED_TAGS = 33
_cache = {}


def lines_of(path):
    if path not in _cache:
        with open(path, encoding="utf-8") as fh:
            _cache[path] = fh.read().split("\n")
    return _cache[path]


def line_has(path, ln, text):
    try:
        ls = lines_of(path)
    except OSError:
        return False
    return 1 <= ln <= len(ls) and bool(text) and text in ls[ln - 1]


def is_subsequence(old, new):
    it = iter(new)
    return all(c in it for c in old)


def verify(units, verdicts):
    errs = []
    if sum(int(u["n_tags"]) for u in units) != EXPECTED_TAGS:
        errs.append("tag total != 33")
    umap = {u["unit_id"]: u for u in units}
    if sorted(umap) != sorted(v["unit_id"] for v in verdicts):
        errs.append("unit ids differ between units.csv and verdicts.csv")
    for v in verdicts:
        uid = v["unit_id"]
        u = umap.get(uid)
        if u is None:
            continue
        ln = int(v["article_line"])
        if v["article_quote"] != u["sentence"]:
            errs.append(f"{uid}: article_quote differs from extracted sentence")
        if not line_has(ARTICLE, ln, v["article_quote"]):
            errs.append(f"{uid}: article_quote not on {ARTICLE}:{ln}")
        if v["verdict"] not in VERDICTS:
            errs.append(f"{uid}: bad verdict {v['verdict']!r}")
        quoted_paths = set()
        for item in v["target_quotes"].split(" || "):
            m = re.match(r"^([^:|]+):(\d+)\|(.+)$", item, re.S)
            if not m:
                errs.append(f"{uid}: malformed target quote {item[:50]!r}")
                continue
            p, l, q = m.group(1), int(m.group(2)), m.group(3)
            if not line_has(p, l, q):
                errs.append(f"{uid}: quote not found at {p}:{l}: {q[:50]!r}")
            else:
                quoted_paths.add(p)
        for p in u["target_paths"].split(" || "):
            if p not in quoted_paths:
                errs.append(f"{uid}: no verified quote from cited target {p}")
        adv = v["advisory_wording"]
        if v["verdict"] in NEED_WORDING:
            if not adv or adv == v["article_quote"]:
                errs.append(f"{uid}: advisory wording missing or unchanged")
            elif not is_subsequence(v["article_quote"], adv):
                errs.append(f"{uid}: advisory wording is not insertion-only")
        elif adv:
            errs.append(f"{uid}: advisory wording present for {v['verdict']}")
        xr = v["cross_ref"]
        if v["verdict"] in DEFECTIVE:
            parts = [x.strip() for x in xr.split(";")]
            head = parts[0]
            if head != "NEW" and not head.startswith("ALREADY-LISTED:"):
                errs.append(f"{uid}: cross_ref must be NEW or ALREADY-LISTED:path:line")
            for ref in parts:
                m = re.match(r"^(?:ALREADY-LISTED|spot-audit):(.+):(\d+)$", ref)
                if ref == "NEW":
                    continue
                if not m or not line_has(m.group(1), int(m.group(2)),
                                         f"POPULAR_SCIENCE_ARTICLE.md:{ln}"):
                    errs.append(f"{uid}: cross_ref line does not cite article line {ln}: {ref}")
        elif xr:
            errs.append(f"{uid}: cross_ref present for non-defective unit")
    return errs


def outcome(verdicts):
    c = {k: 0 for k in VERDICTS}
    for v in verdicts:
        c[v["verdict"]] += 1
    ndef = c["ERROR-FOUND"] + c["MISSING-PREMISE"]
    res = "PROVENANCE-UNDERMINED" if ndef else "PROVENANCE-SUPPORTED"
    defect = [v for v in verdicts if v["verdict"] in DEFECTIVE]
    new = [v["unit_id"] for v in defect if v["cross_ref"].startswith("NEW")]
    new_not_spot = [v["unit_id"] for v in defect
                    if v["cross_ref"].startswith("NEW") and "spot-audit:" not in v["cross_ref"]]
    hyp = "CONFIRMED-FOR-THIS-POPULATION" if new else "NOT-CONFIRMED"
    border = [v["unit_id"] for v in verdicts if v["borderline"].startswith("yes")]
    out = [
        f"units: {len(verdicts)}; tags: {EXPECTED_TAGS}",
        "counts: " + ", ".join(f"{k}={c[k]}" for k in VERDICTS),
        f"defective (ERROR-FOUND + MISSING-PREMISE): {ndef} -> "
        + ", ".join(f"{v['unit_id']}(L{v['article_line']}:{v['verdict']})" for v in defect),
        f"needs-rewording (reported separately): "
        + ", ".join(v["unit_id"] for v in verdicts if v["verdict"] == "NEEDS-REWORDING"),
        f"census outcome (PREREG §5): {res}",
        f"defective units NEW vs annex and release-blocking list: {len(new)}/{ndef} ({', '.join(new)})",
        f"of which not listed in the 12-30 spot audit either: {', '.join(new_not_spot) or 'none'}",
        f"spot-audit hypothesis (PREREG §5 rule): {hyp}",
        f"borderline units (sensitivity in REPORT): {len(border)} ({', '.join(border)})",
        "not-determined > 3: " + ("yes (INCONCLUSIVE-AT-RISK)" if c["NOT-DETERMINED"] > 3 else "no"),
    ]
    return "\n".join(out) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--units", required=True)
    ap.add_argument("--verdicts", required=True)
    ap.add_argument("--outcome")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    units = list(csv.DictReader(open(a.units, encoding="utf-8")))
    verdicts = list(csv.DictReader(open(a.verdicts, encoding="utf-8")))
    errs = verify(units, verdicts)
    for e in errs:
        print("FAIL:", e, file=sys.stderr)
    nq = sum(len(v["target_quotes"].split(" || ")) for v in verdicts)
    nw = sum(1 for v in verdicts if v["advisory_wording"])
    if errs:
        print(f"quote_check: FAILED ({len(errs)} errors)")
        sys.exit(1)
    print(f"quote_check: OK — {len(verdicts)} article quotes, {nq} target quotes, "
          f"{nw} advisory wordings insertion-only, all cross-references verified")
    if a.self_test:
        m1 = copy.deepcopy(verdicts)
        m1[0]["target_quotes"] = m1[0]["target_quotes"].replace("Each entry", "Each entrY", 1)
        e1 = verify(units, m1)
        m2 = copy.deepcopy(verdicts)
        idx = next(i for i, v in enumerate(m2) if v["advisory_wording"])
        m2[idx]["advisory_wording"] = m2[idx]["advisory_wording"][1:]
        e2 = verify(units, m2)
        if not e1 or not e2:
            print(f"SELF-TEST FAILED: mutated quote errors={len(e1)}, mutated wording errors={len(e2)}")
            sys.exit(1)
        print(f"SELF-TEST PASSED: mutated target quote rejected ({e1[0]}); "
              f"mutated advisory wording rejected ({e2[0]})")
    text = outcome(verdicts)
    print(text, end="")
    if a.outcome:
        with open(a.outcome, "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
