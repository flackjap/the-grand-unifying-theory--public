#!/usr/bin/env python3
"""C1N-01 prior-art check: sealed screening rule (PREREG §5), shortlist, candidate validation.

usage:
  screen_and_tabulate.py screen   <raw_dir> <out_dir>
  screen_and_tabulate.py tabulate <raw_dir> <readings.json> <out_dir>
  screen_and_tabulate.py controls <raw_dir> <readings.json>
Reads only stored responses; issues no requests. Output is deterministic.
"""
import csv, hashlib, json, os, re, sys
import xml.etree.ElementTree as ET

SEEDS = ["1010.0030", "1805.11929"]
FWD = {"F1r": "1010.0030", "F2r": "1805.11929"}
KW = ["K%d" % i for i in range(1, 11)]
A = ["q-ball", "q ball", "qball", "non-topological soliton", "nontopological soliton", "friedberg"]
B = ["massless", "long-range", "long range", "without a potential", "without potential",
     "scalar charge", "coulomb"]
C = ["virial", "laue", "trace of the energy", "energy-momentum trace", "dilatation",
     "dilation current", "scale invarian", "pohozaev", "derrick", "scalar charge"]
VERDICTS = {"EXACT-ALL-Q", "GENERAL-THEOREM-COVERS", "LARGE-Q-ONLY", "RELATED-NOT-PRIOR-ART",
            "NOT-RELEVANT", "NOT-RETRIEVED"}
ATOM = "{http://www.w3.org/2005/Atom}"


def screen(title, abstract):
    t = (title + " " + abstract).lower()
    a = any(k in t for k in A); b = any(k in t for k in B)
    c = any(k in t for k in C); s = a or "soliton" in t
    if a and b:
        return ("INCLUDE-M", c)
    if c and s:
        return ("INCLUDE-G", c)
    return ("EXCLUDE", c)


def norm_arxiv(x):
    x = re.sub(r"^https?://arxiv.org/abs/", "", x or "")
    return re.sub(r"v\d+$", "", x)


def parse_inspire(path):
    d = json.load(open(path, "rb"))
    out = []
    for h in d["hits"]["hits"]:
        m = h["metadata"]
        ax = (m.get("arxiv_eprints") or [{}])[0].get("value", "")
        doi = (m.get("dois") or [{}])[0].get("value", "")
        out.append({"arxiv": ax, "doi": doi, "recid": str(m.get("control_number", "")),
                    "title": (m.get("titles") or [{}])[0].get("title", "").replace("\n", " "),
                    "abstract": (m.get("abstracts") or [{}])[0].get("value", "").replace("\n", " ")})
    return d["hits"]["total"], out


def parse_arxiv(path):
    root = ET.parse(path).getroot()
    out = []
    for e in root.findall(ATOM + "entry"):
        out.append({"arxiv": norm_arxiv(e.findtext(ATOM + "id", "")), "doi": "", "recid": "",
                    "title": " ".join(e.findtext(ATOM + "title", "").split()),
                    "abstract": " ".join(e.findtext(ATOM + "summary", "").split())})
    tot = root.findtext("{http://a9.com/-/spec/opensearch/1.1/}totalResults", "NA")
    return tot, out


def load(raw):
    recs, counts = {}, {}
    for q in list(FWD) + KW:
        p = os.path.join(raw, q + ".resp")
        api_inspire = q in FWD or q in ("K7", "K8", "K10")
        tot, rows = (parse_inspire if api_inspire else parse_arxiv)(p)
        counts[q] = (tot, len(rows))
        for r in rows:
            key = r["arxiv"] or ("doi:" + r["doi"] if r["doi"] else "recid:" + r["recid"])
            rec = recs.setdefault(key, dict(r, sources=set()))
            rec["sources"].add(q)
            if not rec["abstract"] and r["abstract"]:
                rec["abstract"] = r["abstract"]
    for r in recs.values():
        r["decision"], r["has_c"] = screen(r["title"], r["abstract"])
        r["n_seeds_cited"] = sum(1 for q in FWD if q in r["sources"])
    return recs, counts


def shortlist(recs):
    inc = [(k, r) for k, r in recs.items() if r["decision"] != "EXCLUDE" and norm_arxiv(k) not in SEEDS]
    def rank(kr):
        k, r = kr
        tier = 0 if (r["decision"] == "INCLUDE-M" and r["has_c"]) else (1 if r["decision"] == "INCLUDE-M" else 2)
        return (tier, -r["n_seeds_cited"], 0 if r["arxiv"] else 1, k)
    inc.sort(key=rank)
    sl = [("seed", s) for s in SEEDS] + [("screened", k) for k, _ in inc[:10]]
    over = [k for k, _ in inc[10:]]
    return sl, over


def write_csv(path, header, rows):
    with open(path, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(header); w.writerows(rows)


def do_screen(raw, out):
    recs, counts = load(raw)
    rows = []
    for q, seed in FWD.items():
        for k in sorted(k for k, r in recs.items() if q in r["sources"]):
            r = recs[k]
            rows.append([seed, r["arxiv"], r["doi"], r["recid"], r["title"], r["decision"],
                         "C" if r["has_c"] else ""])
    write_csv(os.path.join(out, "citing_screen.csv"),
              ["seed_arxiv", "arxiv", "doi", "inspire_recid", "title", "screen_decision", "C_flag"], rows)
    rows = []
    for k in sorted(k for k, r in recs.items() if r["sources"] & set(KW)):
        r = recs[k]
        rows.append([";".join(sorted(r["sources"])), r["arxiv"], r["doi"], r["recid"], r["title"],
                     r["decision"], "C" if r["has_c"] else ""])
    write_csv(os.path.join(out, "keyword_screen.csv"),
              ["queries", "arxiv", "doi", "inspire_recid", "title", "screen_decision", "C_flag"], rows)
    sl, over = shortlist(recs)
    write_csv(os.path.join(out, "shortlist.csv"), ["slot", "kind", "key"],
              [[i + 1, kind, k] for i, (kind, k) in enumerate(sl)] +
              [["over-cap", "INCLUDED-NOT-CHECKED", k] for k in over])
    write_csv(os.path.join(out, "query_counts.csv"), ["query", "total_reported", "records_returned"],
              [[q, *counts[q]] for q in list(FWD) + KW])
    return recs


def sha_file(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest() if os.path.isfile(p) else ""


def validate(row, raw):
    """Return list of rejection reasons (empty = accepted)."""
    bad = []
    if row["verdict"] not in VERDICTS:
        bad.append("unknown verdict")
    if row["verified"]:
        h = row.get("retrieved_text_sha256", "")
        f = row.get("retrieved_file", "")
        if not h:
            bad.append("verified:true without retrieved-text hash")
        elif not f:
            bad.append("verified:true without retrieved-text file")
        elif sha_file(os.path.join(raw, f)) != h:
            bad.append("verified:true but hash does not match a stored retrieved text")
        if not row.get("locators_read"):
            bad.append("verified:true without equation/theorem locators")
    if row["statement_type"] == "large-Q" and row["verdict"] == "EXACT-ALL-Q":
        bad.append("large-Q statement labelled EXACT-ALL-Q")
    # r1 (review F4): each statement-bearing verdict requires the matching statement type.
    if row["verdict"] == "EXACT-ALL-Q" and row["statement_type"] != "exact":
        bad.append("EXACT-ALL-Q verdict requires statement_type 'exact'")
    if row["verdict"] == "GENERAL-THEOREM-COVERS" and row["statement_type"] != "general":
        bad.append("GENERAL-THEOREM-COVERS verdict requires statement_type 'general'")
    if row["verdict"] == "LARGE-Q-ONLY" and row["statement_type"] != "large-Q":
        bad.append("LARGE-Q-ONLY verdict requires statement_type 'large-Q'")
    if row["verdict"] in ("EXACT-ALL-Q", "GENERAL-THEOREM-COVERS"):
        if not row["verified"]:
            bad.append("PRIOR-ART-type verdict on unverified source")
        if row.get("premises_covered") != "all":
            bad.append("PRIOR-ART-type verdict without all R1 premises covered")
    return bad


def row_verdict(rows, complete):
    ok = [r for r in rows if not validate(r, RAW)]
    if any(r["verdict"] == "EXACT-ALL-Q" for r in ok): return "PRIOR-ART-EXACT"
    if any(r["verdict"] == "GENERAL-THEOREM-COVERS" for r in ok): return "SPECIAL-CASE-OF-PUBLISHED-GENERAL"
    if not complete: return "INCONCLUSIVE-SEARCH-INCOMPLETE"
    if any(r["verdict"] == "LARGE-Q-ONLY" and r["verified"] for r in ok): return "LARGE-Q-ONLY-CONFIRMED"
    return "NOT-FOUND-IN-BOUNDED-SEARCH"


RAW = ""


def slot_mismatch(R, raw):
    """r1: return a message if readings.json slots/keys differ from the regenerated shortlist."""
    sl, _ = shortlist(load(raw)[0])
    want = [(i + 1, k) for i, (_, k) in enumerate(sl)]
    got = [(r["slot"], r["key"]) for r in R["candidates"]]
    return "" if got == want else "readings slots/keys %r do not match shortlist %r" % (got, want)


def do_tabulate(raw, readings, out):
    global RAW; RAW = raw
    do_screen(raw, out)
    R = json.load(open(readings))
    msg = slot_mismatch(R, raw)
    if msg:  # r1 (review F4): readings must match the regenerated shortlist exactly
        raise SystemExit("REJECTED: " + msg)
    rows, rej = [], []
    for r in R["candidates"]:
        bad = validate(r, raw)
        if bad: rej.append((r["key"], bad))
        rows.append(r)
    if rej:
        raise SystemExit("REJECTED: %r" % rej)
    hdr = ["slot", "key", "authors", "title", "venue_arxiv_version", "year", "retrieved_file",
           "retrieved_text_sha256", "locators_read", "model_and_coupling", "statement_type",
           "premises_covered", "verified", "verdict", "note"]
    write_csv(os.path.join(out, "candidates.csv"), hdr,
              [[r.get(h, "") if h != "verified" else str(r["verified"]).lower() for h in hdr] for r in rows])
    v = row_verdict(rows, R["search_complete"])
    with open(os.path.join(out, "row_verdict.txt"), "w") as f:
        f.write("R1 row verdict: %s (search_complete=%s)\n" % (v, R["search_complete"]))
    return v


def do_controls(raw, readings):
    global RAW; RAW = raw
    R = json.load(open(readings))
    base = dict(R["candidates"][0])
    nc1 = dict(base, key="FABRICATED-NC1", verified=True, retrieved_text_sha256="", retrieved_file="")
    nc1b = dict(base, key="FABRICATED-NC1b", verified=True, retrieved_text_sha256="0" * 64)
    nc2 = dict(base, key="MISLABEL-NC2", statement_type="large-Q", verdict="EXACT-ALL-Q",
               premises_covered="all")
    # r1 additions (review F4 edge cases)
    nc3 = dict(base, key="MISLABEL-NC3", statement_type="none", verdict="EXACT-ALL-Q",
               premises_covered="all")
    nc4 = dict(base, key="MISLABEL-NC4", statement_type="large-Q", verdict="GENERAL-THEOREM-COVERS",
               premises_covered="all")
    nc5 = dict(base, key="FABRICATED-NC5", verified=True, retrieved_file="")
    cs = (nc1, nc1b, nc2, nc3, nc4, nc5)
    n = len(cs)
    res = []
    for c in cs:
        bad = validate(c, raw)
        res.append("%s: %s %s" % (c["key"], "REJECTED" if bad else "ACCEPTED(!)", bad))
        v = row_verdict([c], True)
        res.append("%s row verdict if injected alone: %s" % (c["key"], v))
    swapped = dict(R, candidates=[dict(c, key=R["candidates"][-1 - i]["key"])
                                  for i, c in enumerate(R["candidates"])])
    sm = slot_mismatch(swapped, raw)
    res.append("SWAPPED-KEYS-NC6 (readings keys reversed vs shortlist): %s" % ("REJECTED" if sm else "ACCEPTED(!)"))
    sm0 = slot_mismatch(R, raw)
    res.append("committed readings vs shortlist: %s" % ("MATCH" if not sm0 else "MISMATCH"))
    pos = validate(base, raw)
    res.append("positive control (genuine seed row %s): %s" % (base["key"], "ACCEPTED" if not pos else "REJECTED %r" % pos))
    allok = all("REJECTED" in res[2 * i] for i in range(n)) and not pos and bool(sm) and not sm0 and \
        all("PRIOR-ART" not in res[2 * i + 1] for i in range(n))
    res.append("CONTROLS: %s" % ("PASS" if allok else "FAIL"))
    print("\n".join(res))
    return 0 if allok else 1


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "screen": do_screen(sys.argv[2], sys.argv[3])
    elif cmd == "tabulate": print(do_tabulate(sys.argv[2], sys.argv[3], sys.argv[4]))
    elif cmd == "controls": sys.exit(do_controls(sys.argv[2], sys.argv[3]))
