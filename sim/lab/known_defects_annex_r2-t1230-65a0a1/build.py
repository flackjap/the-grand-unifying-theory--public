#!/usr/bin/env python3
"""Build the known-defects annex r2 outputs (task t1230-65a0a1).

Usage: python3 -I build.py <repo_root> <out_dir>
Reads only the pinned inputs (inputs.txt) plus adjudication.json next to this
script. Writes items.csv, verdicts.csv, concordance.csv, class_changes.csv,
nonblocking.csv, summary.txt and ANNEX_R2.md into <out_dir>. Deterministic:
no timestamps, no randomness, sorted iteration only.
Scope (N3): text and provenance bookkeeping only.
"""
import csv, hashlib, io, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(sys.argv[1])
OUT = os.path.abspath(sys.argv[2])
os.makedirs(OUT, exist_ok=True)

CATS = ["CONSISTENT", "NEEDS-REWORDING", "MISSING-PREMISE", "ERROR-FOUND", "NOT-DETERMINED"]
DEFECTIVE = {"ERROR-FOUND", "MISSING-PREMISE"}
LIVE = {"PRESENT", "MOVED"}

SPOT_SAMPLE = "data/lab/ready_rows_spotaudit-t1230-2578fc/sample.csv"
SPOT_VERD = "data/lab/ready_rows_spotaudit-t1230-2578fc/verdicts.csv"
CEN_UNITS = "data/lab/article_provenance_census-t1230-f68ff6/units.csv"
CEN_VERD = "data/lab/article_provenance_census-t1230-f68ff6/verdicts.csv"
MATRIX = "data/lab/readiness_matrix_successor-t1230-5670ee/matrix.csv"
ANNEX1_ITEMS = "data/lab/known_defects_annex-t1230-774401/items.csv"
ANNEX1_MD = "research/track-d/known-defects-annex-t1230-774401/ANNEX.md"
DRAFT = {"TR": "publication/2026-12/TECHNICAL_REPORT.md",
         "ART": "publication/2026-12/POPULAR_SCIENCE_ARTICLE.md"}
SPOT_UNITS = ["TR-03", "ART-02", "ART-04", "ART-05"]
CEN_DEF = ["P24", "P25", "P33"]
CEN_NR = ["P02", "P08", "P13", "P16", "P29", "P32"]


def rd(p):
    with open(os.path.join(ROOT, p), encoding="utf-8") as f:
        return f.read()


def lines(p):
    return rd(p).split("\n")


def rows(p):
    return list(csv.DictReader(io.StringIO(rd(p))))


def sha(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def by_unit(p):
    d = {}
    for r in rows(p):
        if r["unit_id"] in d:
            sys.exit("duplicate unit_id %s in %s" % (r["unit_id"], p))
        d[r["unit_id"]] = r
    return d


def persistence(doc, text, rec_line):
    ls = lines(DRAFT[doc])
    hits = [i + 1 for i, l in enumerate(ls) if text in l]
    occ = sum(l.count(text) for l in ls)
    if not hits:
        return "ABSENT", hits
    if occ > 1:
        return "AMBIGUOUS", hits
    return ("PRESENT" if hits[0] == rec_line else "MOVED"), hits


def tokens(cells):
    found = set()
    for c in cells:
        found |= set(re.findall(r"OD-\d+", c))
        found |= set(re.findall(r"checker:[^\s;|,]+", c))
    return sorted(found)


def mech_checker(doc, line, row):
    """PREREG Addendum 1 A2."""
    ls = lines(DRAFT[doc])
    if doc == "TR":
        for i in range(int(row["line_start"]) - 1, int(row["line_end"])):
            m = re.search(r"\*Editorial:\* Machine check: `([^`]+)`", ls[i])
            if m:
                return "MECHANICAL: %s (named at %s:%d)" % (m.group(1), DRAFT[doc], i + 1)
        return "NONE-IDENTIFIED"
    for i, l in enumerate(ls):
        m = re.search(r"Tag syntax and eligibility rules: `([^`]+)`", l)
        if m:
            rp = m.group(1)
            rl = lines(rp)
            inblk = False
            seen_cmd = False
            for j, x in enumerate(rl):
                if x.startswith("## Commands"):
                    seen_cmd = True
                elif seen_cmd and x.startswith("```bash"):
                    inblk = True
                elif inblk:
                    cmd = x.split("#")[0].strip()
                    return "MECHANICAL: %s (pointer at %s:%d; command at %s:%d)" % (
                        cmd, DRAFT[doc], i + 1, rp, j + 1)
    return "NONE-IDENTIFIED"


def main():
    adj = json.loads(open(os.path.join(HERE, "adjudication.json"), encoding="utf-8").read())
    spot_s, spot_v = by_unit(SPOT_SAMPLE), by_unit(SPOT_VERD)
    cen_u, cen_v = by_unit(CEN_UNITS), by_unit(CEN_VERD)
    matrix = rows(MATRIX)
    annex_items = rows(ANNEX1_ITEMS)
    annex_md = rd(ANNEX1_MD)

    units = []
    for u in SPOT_UNITS:
        s, v = spot_s[u], spot_v[u]
        note = adj["unit_source_notes"][u]
        units.append(dict(unit_id=u, source_task="t1230-2578fc", doc=s["doc"],
                          text=s["sentence_text"], recorded_line=int(s["line"]),
                          recorded_sha=s["sentence_sha256"], source_row=s["row_id"],
                          text_locator="%s#unit_id=%s:sentence_text" % (SPOT_SAMPLE, u),
                          recorded_verdict=v["verdict"],
                          verdict_locator="%s#unit_id=%s:verdict" % (SPOT_VERD, u),
                          recorded_borderline=note["recorded_borderline"],
                          recorded_adjacent=note["recorded_adjacent"],
                          borderline_locator=("%s:%d" % (note["locator"], note["line"])) if note["locator"] else "",
                          borderline_quote=note["quote"],
                          wording=v["proposed_wording"],
                          wording_locator="%s#unit_id=%s:proposed_wording" % (SPOT_VERD, u),
                          gating_cells=tokens(v.values())))
    for u in CEN_DEF:
        s, v = cen_u[u], cen_v[u]
        bl = v["borderline"]
        m = re.match(r"yes \(vs ([A-Z-]+)\)", bl)
        units.append(dict(unit_id=u, source_task="t1230-f68ff6", doc="ART",
                          text=s["sentence"], recorded_line=int(s["article_line"]),
                          recorded_sha="", source_row="",
                          text_locator="%s#unit_id=%s:sentence" % (CEN_UNITS, u),
                          recorded_verdict=v["verdict"],
                          verdict_locator="%s#unit_id=%s:verdict" % (CEN_VERD, u),
                          recorded_borderline="yes" if m else ("no" if bl in ("", "no") else bl),
                          recorded_adjacent=m.group(1) if m else "",
                          borderline_locator=("%s#unit_id=%s:borderline" % (CEN_VERD, u)) if m else "",
                          borderline_quote=bl if m else "",
                          wording=v["advisory_wording"],
                          wording_locator="%s#unit_id=%s:advisory_wording" % (CEN_VERD, u),
                          gating_cells=tokens(v.values())))

    for x in units:
        p, hits = persistence(x["doc"], x["text"], x["recorded_line"])
        x["persistence"], x["current_lines"] = p, hits
        x["text_sha"] = sha(x["text"])
        x["sha_match"] = ("n/a (none recorded)" if not x["recorded_sha"]
                          else ("yes" if x["recorded_sha"] == x["text_sha"] else "NO"))
        x["location"] = "%s:%d" % (x["doc"], hits[0]) if len(hits) == 1 else (
            "ABSENT" if not hits else "AMBIGUOUS:" + ";".join(map(str, hits)))
        rws = [r for r in matrix if r["doc"] == x["doc"] and len(hits) == 1
               and int(r["line_start"]) <= hits[0] <= int(r["line_end"])]
        x["matrix_rows"] = rws
        base = os.path.basename(DRAFT[x["doc"]])
        x["in_annex_items"] = any(os.path.basename(a["target_file"]) == base and len(hits) == 1
                                  and str(hits[0]) in a["found_lines"].split(";") for a in annex_items)
        x["in_annex_md"] = x["text"][:80] in annex_md

    locs = sorted({x["location"] for x in units},
                  key=lambda k: (k.split(":")[0] != "TR", int(k.split(":")[1]) if k.split(":")[1].isdigit() else 0))
    if set(locs) != set(adj["locations"]):
        sys.exit("location set %s differs from adjudication keys %s" % (locs, sorted(adj["locations"])))

    # items.csv
    with open(os.path.join(OUT, "items.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["unit_id", "source_task", "location", "draft", "recorded_line", "current_lines",
                    "persistence", "text", "text_sha256", "recorded_sha256", "sha_match", "text_locator",
                    "matrix_row", "matrix_class", "recorded_verdict", "verdict_locator",
                    "recorded_borderline", "recorded_adjacent", "borderline_locator", "borderline_quote",
                    "proposed_wording", "proposed_wording_sha256", "proposed_wording_locator",
                    "gating_recorded", "in_774401_items", "in_774401_annex_md"])
        for x in units:
            mr = x["matrix_rows"]
            rec = x["gating_cells"] + ["matrix:%s:blocker=%s;od_section=%s;od_id=%s" % (
                r["row_id"], r["blocker"], r["od_section_blocks"], r["od_id_blocks"]) for r in mr]
            w.writerow([x["unit_id"], x["source_task"], x["location"], DRAFT[x["doc"]], x["recorded_line"],
                        ";".join(map(str, x["current_lines"])), x["persistence"], x["text"], x["text_sha"],
                        x["recorded_sha"], x["sha_match"], x["text_locator"],
                        ";".join(r["row_id"] for r in mr), ";".join(r["readiness_class"] for r in mr),
                        x["recorded_verdict"], x["verdict_locator"], x["recorded_borderline"],
                        x["recorded_adjacent"], x["borderline_locator"], x["borderline_quote"],
                        x["wording"], sha(x["wording"]) if x["wording"] else "", x["wording_locator"],
                        " | ".join(rec), "yes" if x["in_annex_items"] else "no",
                        "yes" if x["in_annex_md"] else "no"])

    # verdicts.csv (one row per distinct location)
    L = {}
    for k in locs:
        us = [x for x in units if x["location"] == k]
        a = adj["locations"][k]
        doc, ln = k.split(":")
        text = lines(DRAFT[doc])[int(ln) - 1]
        texts = sorted({x["text"] for x in us})
        pers = sorted({x["persistence"] for x in us})
        extra = ""
        if "article_hash_after_r4" in a:
            cur = hashlib.sha256(open(os.path.join(ROOT, DRAFT["ART"]), "rb").read()).hexdigest()
            extra = "live article SHA-256 %s %s post-r4 hash %s" % (
                cur, "==" if cur == a["article_hash_after_r4"] else "!=", a["article_hash_after_r4"])
        L[k] = dict(units=[x["unit_id"] for x in us], persistence=pers[0] if len(pers) == 1 else "AMBIGUOUS",
                    texts=texts, verdict=a["verdict"], borderline=a["borderline"], adjacent=a["adjacent"],
                    quotes=a["quotes"], absence=a["absence"], rationale=a["rationale"], extra=extra,
                    rows=us[0]["matrix_rows"], gating=mech_checker(doc, int(ln), us[0]["matrix_rows"][0]),
                    us=us)
    with open(os.path.join(OUT, "verdicts.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["location", "units", "persistence", "defective_text", "defective_text_sha256",
                    "reradj_verdict", "borderline", "adjacent_reading", "quotes_json", "absence_json",
                    "mechanical_observation", "gating_checker_mechanical", "gating_od", "rationale"])
        for k in locs:
            d = L[k]
            ods = sorted({t for x in d["us"] for t in x["gating_cells"] if t.startswith("OD-")})
            for t in d["texts"]:
                w.writerow([k, ";".join(d["units"]), d["persistence"], t, sha(t), d["verdict"], d["borderline"],
                            d["adjacent"], json.dumps(d["quotes"], ensure_ascii=False),
                            json.dumps(d["absence"], ensure_ascii=False), d["extra"], d["gating"],
                            ";".join(ods) if ods else "NONE-RECORDED-IN-INPUTS", d["rationale"]])

    def isdef(v):
        return v in DEFECTIVE

    # concordance.csv
    with open(os.path.join(OUT, "concordance.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["location", "spot_unit", "spot_verdict", "census_unit", "census_verdict",
                    "audit_class_agreement", "audit_defectiveness_agreement", "reradj_verdict",
                    "reradj_vs_spot_class", "reradj_vs_spot_defectiveness",
                    "reradj_vs_census_class", "reradj_vs_census_defectiveness", "overlap"])
        for k in locs:
            d = L[k]
            sp = [x for x in d["us"] if x["source_task"] == "t1230-2578fc"]
            ce = [x for x in d["us"] if x["source_task"] == "t1230-f68ff6"]
            sv = sp[0]["recorded_verdict"] if sp else ""
            cv = ce[0]["recorded_verdict"] if ce else ""
            ag = lambda a, b: ("AGREE" if a == b else "DISAGREE") if a and b else "n/a"
            agd = lambda a, b: ("AGREE" if isdef(a) == isdef(b) else "DISAGREE") if a and b else "n/a"
            w.writerow([k, sp[0]["unit_id"] if sp else "", sv, ce[0]["unit_id"] if ce else "", cv,
                        ag(sv, cv), agd(sv, cv), d["verdict"], ag(d["verdict"], sv), agd(d["verdict"], sv),
                        ag(d["verdict"], cv), agd(d["verdict"], cv), "yes" if sp and ce else "no"])

    # class_changes.csv
    rowmap = {}
    for k in locs:
        for r in L[k]["rows"]:
            rowmap.setdefault(r["row_id"], (r, []))[1].append(k)
    BLOCK = "BLOCKED-BY-LIVE-ERROR"

    def readings(k):
        d = L[k]
        src = [x["recorded_verdict"] for x in d["us"]]
        src_adj = [x["recorded_adjacent"] for x in d["us"] if x["recorded_adjacent"]]
        return dict(reradj=[d["verdict"]], reradj_adjacent=[d["adjacent"] or d["verdict"]],
                    source=src, source_adjacent=[x["recorded_adjacent"] or x["recorded_verdict"] for x in d["us"]],
                    all=[d["verdict"]] + ([d["adjacent"]] if d["adjacent"] else []) + src + src_adj)

    with open(os.path.join(OUT, "class_changes.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["row_id", "old_class", "locations", "proposed_class", "class_reradj",
                    "class_reradj_adjacent", "class_source", "class_source_adjacent", "class_lenient",
                    "changed", "reason"])
        for rid in sorted(rowmap):
            r, ks = rowmap[rid]
            old = r["readiness_class"]
            ready = old.startswith("READY")

            def cls(pred):
                hit = [k for k in ks if L[k]["persistence"] in LIVE and pred(k)]
                return (BLOCK if (ready and hit) else old), hit
            prop, hitp = cls(lambda k: isdef(L[k]["verdict"]) or any(isdef(v) for v in readings(k)["source"]))
            c1, _ = cls(lambda k: isdef(L[k]["verdict"]))
            c2, _ = cls(lambda k: any(isdef(v) for v in readings(k)["reradj_adjacent"]))
            c3, _ = cls(lambda k: any(isdef(v) for v in readings(k)["source"]))
            c4, _ = cls(lambda k: any(isdef(v) for v in readings(k)["source_adjacent"]))
            c5, _ = cls(lambda k: all(isdef(v) for v in readings(k)["all"]))
            reason = "; ".join("%s live (%s): reradj %s (adjacent %s); source %s" % (
                k, L[k]["persistence"], L[k]["verdict"], L[k]["adjacent"] or "-",
                ", ".join("%s=%s%s" % (x["unit_id"], x["recorded_verdict"],
                                       (" [adj %s]" % x["recorded_adjacent"]) if x["recorded_adjacent"] else "")
                          for x in L[k]["us"])) for k in ks)
            w.writerow([rid, old, ";".join(ks), prop, c1, c2, c3, c4, c5,
                        "yes" if prop != old else "no", reason])

    # nonblocking.csv
    with open(os.path.join(OUT, "nonblocking.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["unit_id", "recorded_verdict", "recorded_line", "current_lines", "persistence",
                    "text_sha256", "text_locator"])
        for u in CEN_NR:
            s, v = cen_u[u], cen_v[u]
            p, hits = persistence("ART", s["sentence"], int(s["article_line"]))
            w.writerow([u, v["verdict"], s["article_line"], ";".join(map(str, hits)), p, sha(s["sentence"]),
                        "%s#unit_id=%s:sentence" % (CEN_UNITS, u)])

    # summary.txt
    cnt = {c: sum(1 for k in locs if L[k]["verdict"] == c) for c in CATS}
    with open(os.path.join(OUT, "summary.txt"), "w", encoding="utf-8") as f:
        f.write("units: %d; distinct locations: %d (%s)\n" % (len(units), len(locs), ", ".join(locs)))
        f.write("persistence: %s\n" % ", ".join("%s=%s" % (k, L[k]["persistence"]) for k in locs))
        f.write("reradj verdicts: %s\n" % ", ".join("%s=%d" % (c, cnt[c]) for c in CATS))
        f.write("reradj defective locations: %d of %d\n" % (sum(isdef(L[k]["verdict"]) for k in locs), len(locs)))
        f.write("units in t1230-774401 annex (items or text): %d\n" % sum(
            1 for x in units if x["in_annex_items"] or x["in_annex_md"]))
        f.write("scope (N3): text and provenance bookkeeping only; no bearing on physics, any model class, "
                "or the foundational hypothesis\n")

    render_annex(OUT, locs, L, units)


def md(s):
    return s.replace("|", "\\|")


def render_annex(out, locs, L, units):
    rdr = lambda n: list(csv.DictReader(open(os.path.join(out, n), encoding="utf-8")))
    conc, cc, nb = rdr("concordance.csv"), rdr("class_changes.csv"), rdr("nonblocking.csv")
    o = []
    o.append("# Known-defects annex — successor r2 (2026-12-30, task t1230-65a0a1)\n")
    o.append("> **Generated** by `sim/lab/known_defects_annex_r2-t1230-65a0a1/build.py`; do not edit by hand. "
             "This annex sits **beside** the unchanged t1230-774401 annex and adds to it. It applies no correction. "
             "Review status: **same-provider** (Claude author, Claude reviewer). "
             "Scope (N3): draft text and provenance bookkeeping only. Nothing here bears on physics, any model class, "
             "or the foundational hypothesis.\n")
    o.append("Rules: `PREREG.md` (sealed), `PREREG_ADDENDUM_1.md` and `PREREG_ADDENDUM_2.md` (post-review, dated; "
             "changes no verdict or category). Quote roles: *sentence* = the draft line; *cited* = a file the defective "
             "sentence itself cites (bound mechanically, `quote_check.py` V3b); *context* = an uncited file. "
             "Verdict categories: "
             "CONSISTENT, NEEDS-REWORDING, MISSING-PREMISE, ERROR-FOUND, NOT-DETERMINED. "
             "The proposed wording is copied verbatim from the source record named in its locator. "
             "This task writes no correction text.\n")
    o.append("## 1. Entries (one per distinct live location)\n")
    for i, k in enumerate(locs, 1):
        d = L[k]
        o.append("### E%d — `%s` (units: %s)\n" % (i, k, ", ".join(d["units"])))
        for t in d["texts"]:
            o.append("- **Defective text** (SHA-256 `%s`):\n\n  > %s\n" % (sha(t), t))
        o.append("- **Persistence:** %s (current line %s of `%s`)." % (
            d["persistence"], k.split(":")[1], DRAFT[k.split(":")[0]]))
        o.append("- **Readiness row (12-30 matrix):** %s." % ", ".join(
            "`%s` (%s)" % (r["row_id"], r["readiness_class"]) for r in d["rows"]))
        for x in d["us"]:
            b = ""
            if x["recorded_borderline"] == "yes":
                b = "; recorded borderline, adjacent reading %s (`%s`)" % (x["recorded_adjacent"], x["borderline_locator"])
            o.append("- **Source class, %s (%s):** %s (`%s`)%s." % (
                x["unit_id"], x["source_task"], x["recorded_verdict"], x["verdict_locator"], b))
        o.append("- **Re-adjudication (this task):** **%s**; borderline: %s; adjacent reading: %s." % (
            d["verdict"], d["borderline"], d["adjacent"] or "-"))
        o.append("- **Primary-source quotes** (machine-checked by `quote_check.py`):")
        for p, ln, q, role in d["quotes"]:
            o.append("  - `%s:%d` (%s): \"%s\"" % (p, ln, role, q))
        for p, s, n in d["absence"]:
            o.append("  - absence check: `%s` contains \"%s\" (case-insensitive) %d times" % (p, s, n))
        if d["extra"]:
            o.append("- **Mechanical observation:** %s." % d["extra"])
        o.append("- **Reasoning:** %s" % d["rationale"])
        for x in d["us"]:
            o.append("- **Proposed wording, copied verbatim from `%s`:**\n\n  > %s\n" % (
                x["wording_locator"], x["wording"] or "(none recorded)"))
        ods = sorted({t for x in d["us"] for t in x["gating_cells"] if t.startswith("OD-")})
        o.append("- **Gating:** recorded owner decision: %s; recorded checker: %s; matrix row blocker: %s; "
                 "checker (mechanical, Addendum 1 A2): %s.\n" % (
                     ";".join(ods) or "NONE-RECORDED-IN-INPUTS",
                     ";".join(t for x in d["us"] for t in x["gating_cells"] if t.startswith("checker:")) or "none recorded",
                     ", ".join("%s=%s" % (r["row_id"], r["blocker"]) for r in d["rows"]), d["gating"]))
    o.append("## 2. Inter-audit concordance\n")
    o.append("| Location | Spot audit | Census | Audits: class / defective | Re-adj. | Re-adj. vs spot: class / defective | Re-adj. vs census: class / defective |")
    o.append("|---|---|---|---|---|---|---|")
    for r in conc:
        o.append("| `%s` | %s %s | %s %s | %s / %s | %s | %s / %s | %s / %s |" % (
            r["location"], r["spot_unit"] or "-", r["spot_verdict"], r["census_unit"] or "-", r["census_verdict"],
            r["audit_class_agreement"], r["audit_defectiveness_agreement"], r["reradj_verdict"],
            r["reradj_vs_spot_class"], r["reradj_vs_spot_defectiveness"],
            r["reradj_vs_census_class"], r["reradj_vs_census_defectiveness"]))
    o.append("\nDisagreements are reported, not resolved. No source verdict is changed.\n")
    o.append("## 3. Readiness-row class changes (proposed, not applied)\n")
    o.append("| Row | Old class | Locations | Proposed (conservative) | Re-adj. | Re-adj. adjacent | Source | Source adjacent | Lenient | Reason |")
    o.append("|---|---|---|---|---|---|---|---|---|---|")
    for r in cc:
        o.append("| `%s` | %s | %s | **%s** | %s | %s | %s | %s | %s | %s |" % (
            r["row_id"], r["old_class"], r["locations"], r["proposed_class"], r["class_reradj"],
            r["class_reradj_adjacent"], r["class_source"], r["class_source_adjacent"], r["class_lenient"],
            md(r["reason"])))
    o.append("\nThe conservative class is `BLOCKED-BY-LIVE-ERROR` if the location is live and the re-adjudication or "
             "any source audit reads it as defective. 'Lenient' means defective only if every reading (re-adjudication, "
             "its adjacent reading, each source verdict and each source adjacent reading) is defective. "
             "The 12-30 matrix rule set was not re-run (PREREG §8). The class name `BLOCKED-BY-LIVE-ERROR` is borrowed "
             "from the matrix vocabulary **by analogy** (Addendum 2 B2). Its governing rule in the matrix was neither "
             "inspected nor re-run. Every existing matrix row in that class carries a non-empty blocker, and some have "
             "no live ERROR-FOUND/MISSING-PREMISE verdict, whereas all four rows here have blocker `none`. "
             "The matrix rule might therefore assign a different class.\n")
    o.append("## 4. Non-blocking census NEEDS-REWORDING units (persistence check only)\n")
    o.append("| Unit | Recorded verdict | Recorded line | Current line(s) | Persistence | Text SHA-256 |")
    o.append("|---|---|---|---|---|---|")
    for r in nb:
        o.append("| %s | %s | %s | %s | %s | `%s` |" % (r["unit_id"], r["recorded_verdict"], r["recorded_line"],
                                                      r["current_lines"], r["persistence"], r["text_sha256"]))
    o.append("")
    with open(os.path.join(out, "ANNEX_R2.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(o))


if __name__ == "__main__":
    main()
