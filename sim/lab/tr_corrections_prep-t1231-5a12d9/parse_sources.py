#!/usr/bin/env python3
"""Task t1231-5a12d9: parse the 26 technical-report correction units from their source records (PREREG §2–§4).

    python3 -I sim/lab/tr_corrections_prep-t1231-5a12d9/parse_sources.py --root ROOT --out OUT_CSV [--json OUT_JSON]

Reads only. Old and new strings come from the source records; nothing is retyped. Status is computed on the
report at ROOT (PREREG §4). Output is deterministic (sorted, fixed column order, LF line ends).
"""
import argparse, csv, hashlib, importlib.util, io, json, os, sys

sys.dont_write_bytecode = True
TR = "publication/2026-12/TECHNICAL_REPORT.md"
R31 = "sim/lab/d2_r31_b6dalg-t1226-cf809a/edits.py"
R31_PRE = "data/lab/d2_r31_b6dalg-t1226-cf809a/pretask_lines.json"
R31_DISP = "data/lab/d2_r31_b6dalg-t1226-cf809a/dispositions.csv"
A1 = "data/lab/known_defects_annex-t1230-774401/items.csv"
A2 = "data/lab/known_defects_annex_r2-t1230-65a0a1/items.csv"
C1N = "data/lab/c1n01_priorart-t1228-20156b/sentence_verdicts.csv"
S11P = "data/lab/s11_premise_fixes-t1230-d7fa2e/proposals.csv"
S11V = "data/lab/s11_premise_fixes-t1230-d7fa2e/verdicts.csv"
COLS = ["unit_id", "group", "source_path", "source_anchor", "recorded_line", "current_line", "old_string", "new_string",
        "old_sha256", "new_sha256", "occurrence_count", "status", "overlap_with", "source_hash_checks", "note"]


def sha(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def rows(root, rel):
    with open(os.path.join(root, rel), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def load_r31(root):
    spec = importlib.util.spec_from_file_location("r31_edits_data", os.path.join(root, R31))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)  # module level defines data only; main() is not called
    return m


def occurrences(text, s):
    out, i = [], text.find(s)
    while s and i >= 0:
        out.append((i, i + len(s)))
        i = text.find(s, i + 1)
    return out


def line_of(text, pos):
    return text.count("\n", 0, pos) + 1


def lines_of_span(text, a, b):
    return set(range(line_of(text, a), line_of(text, max(a, b - 1)) + 1))


def build_units(root, tr):
    U = []
    m = load_r31(root)
    pre = json.load(open(os.path.join(root, R31_PRE), encoding="utf-8"))
    disp = {r["line"]: r for r in rows(root, R31_DISP) if r["file"] == "TECHNICAL_REPORT.md"}
    for n in m.DEFERRED_TR:
        old, new = m.TR_EDITS[n]
        hc = {"r31_line_before": disp[str(n)]["sha256_line_before"], "r31_line_after": disp[str(n)]["sha256_line_after"],
              "r31_disposition": disp[str(n)]["disposition"], "r31_pretask_line_sha": sha(pre["TECHNICAL_REPORT.md"][str(n)])}
        note = ""
        if n in m.TR_EDITS_EXTRA:
            o2, n2 = m.TR_EDITS_EXTRA[n]
            p1, p2 = occurrences(tr, old), occurrences(tr, o2)
            hc["sub_old_counts"] = [len(p1), len(p2)]
            if len(p1) == 1 and len(p2) == 1 and p1[0][1] <= p2[0][0]:
                span = tr[p1[0][0]:p2[0][1]]
                assert span.count(old) == 1
                new_span = span.replace(old, new)
                assert new_span.count(o2) == 1
                old, new = span, new_span.replace(o2, n2)
                note = "two recorded sub-edits (TR_EDITS + TR_EDITS_EXTRA) merged into one span (PREREG §3)"
            else:
                note = "sub-edit not unique or out of order; old string = first sub-old only"
        U.append(dict(unit_id="OD016-L%d" % n, group="OD-016", source_path=R31,
                      source_anchor="TR_EDITS[%d]%s" % (n, "+TR_EDITS_EXTRA[%d]" % n if n in m.TR_EDITS_EXTRA else ""),
                      recorded_line=str(n), old=old, new=new, hc=hc, note=note))
    l20 = pre["TECHNICAL_REPORT.md"]["20"]
    U.append(dict(unit_id="OD016-HDR", group="OD-016", source_path=R31, source_anchor="HEADER_NOTE + pretask_lines.json[20]",
                  recorded_line="20", old=l20, new=l20 + m.HEADER_NOTE, hc={"r31_pretask_line_sha": sha(l20)},
                  note="append to the recorded line 20 (build() with APPLY_HEADER_NOTE)"))
    r2 = {r["unit_id"]: r for r in rows(root, A2)}["TR-03"]
    U.append(dict(unit_id="TR40", group="annex-r2", source_path=A2, source_anchor="unit_id=TR-03 (text, proposed_wording)",
                  recorded_line=r2["recorded_line"], old=r2["text"], new=r2["proposed_wording"],
                  hc={"text_sha256": r2["text_sha256"], "proposed_wording_sha256": r2["proposed_wording_sha256"]}, note=""))
    a1 = {r["item"]: r for r in rows(root, A1)}
    for k, uid in (("L2V-TR:92", "TR92"), ("L2V-TR:743", "TR743")):
        r = a1[k]
        U.append(dict(unit_id=uid, group="annex", source_path=A1, source_anchor="item=%s (correction_old, correction_text)" % k,
                      recorded_line=r["recorded_line"], old=r["correction_old"], new=r["correction_text"],
                      hc={"correction_old_sha256": r["correction_old_sha256"], "correction_sha256": r["correction_sha256"],
                          "annex_persistence": r["persistence"], "annex_found_lines": r["found_lines"]}, note=""))
    c = [r for r in rows(root, C1N) if r["location"] == TR + ":1125"]
    assert len(c) == 1
    c = c[0]
    new = c["proposed_minimal_wording"]
    L = tr.split("\n")
    hits = [i for i, s in enumerate(L) if sha(s + "\n") == c["line_sha256_of_sed_output_incl_LF"]]
    old, note = "", "rule R-1125: old string derived from the hash-matched line"
    if len(hits) == 1:
        s = L[hits[0]]
        w = new.split(" ")[0]
        a, b = s.find(w), s.find(" [reg:")
        if 0 <= a < b:
            old = s[a:b]
    else:
        note += "; recorded line hash matches %d lines" % len(hits)
    U.append(dict(unit_id="TR1125", group="C1N-01", source_path=C1N, source_anchor="location=%s:1125 (proposed_minimal_wording)" % TR,
                  recorded_line="1125", old=old, new=new,
                  hc={"line_sha256_incl_LF": c["line_sha256_of_sed_output_incl_LF"], "hash_matched_lines": [h + 1 for h in hits],
                      "verdict": c["verdict"]}, note=note))
    props = {r["unit_id"]: r for r in rows(root, S11P)}
    for v in rows(root, S11V):
        p = props.get(v["unit_id"])
        if p is None:
            U.append(dict(unit_id="S11-" + v["unit_id"], group="S11", source_path=S11V, source_anchor="unit_id=%s (no row in proposals.csv)" % v["unit_id"],
                          recorded_line=v["tr_line"], old=None, new=None, hc={"verdict": v["verdict"]},
                          note="source verdict %s; no proposed wording recorded" % v["verdict"]))
            continue
        U.append(dict(unit_id="S11-" + v["unit_id"], group="S11", source_path=S11P, source_anchor="unit_id=%s (old_text, new_text)" % v["unit_id"],
                      recorded_line=p["tr_line"], old=p["old_text"], new=p["new_text"], hc={"old_sha256": p["old_sha256"], "verdict": v["verdict"]},
                      note=""))
    return U


def classify(tr, U):
    spans = {u["unit_id"]: occurrences(tr, u["old"]) if u["old"] else [] for u in U}
    for u in U:
        occ = spans[u["unit_id"]]
        u["count"] = len(occ) if u["old"] is not None else ""
        mine = [(a, b, lines_of_span(tr, a, b)) for a, b in occ]
        partners = set()
        for v in U:
            if v is u:
                continue
            for a2, b2 in spans[v["unit_id"]]:
                l2 = lines_of_span(tr, a2, b2)
                for a, b, l1 in mine:
                    if (a < b2 and a2 < b) or (l1 & l2):
                        partners.add(v["unit_id"])
        u["partners"] = sorted(partners)
        u["cur_line"] = ";".join(str(line_of(tr, a)) for a, _ in occ)
        if u["old"] is None:
            u["status"] = "NO-PROPOSAL"
        elif len(occ) == 0:
            u["status"] = "STALE"
        elif len(occ) > 1:
            u["status"] = "AMBIGUOUS"
        elif partners:
            u["status"] = "OVERLAP"
        else:
            u["status"] = "LIVE"
        assert u["new"] is None or "\n" not in u["new"]
    return U


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--report", default=None, help="report to classify against (default ROOT/" + TR + ")")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    tr = open(a.report or os.path.join(a.root, TR), encoding="utf-8", newline="").read()
    U = classify(tr, build_units(a.root, tr))
    assert len(U) == 26, len(U)
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(COLS)
    for u in U:
        w.writerow([u["unit_id"], u["group"], u["source_path"], u["source_anchor"], u["recorded_line"], u["cur_line"],
                    "" if u["old"] is None else u["old"], "" if u["new"] is None else u["new"],
                    "" if u["old"] is None else sha(u["old"]), "" if u["new"] is None else sha(u["new"]),
                    u["count"], u["status"], ";".join(u["partners"]), json.dumps(u["hc"], sort_keys=True), u["note"]])
    open(a.out, "w", encoding="utf-8", newline="").write(buf.getvalue())
    st = {}
    for u in U:
        st[u["status"]] = st.get(u["status"], 0) + 1
    print("parse: units=%d %s report_sha256=%s" % (len(U), " ".join("%s=%d" % kv for kv in sorted(st.items())), sha(tr)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
