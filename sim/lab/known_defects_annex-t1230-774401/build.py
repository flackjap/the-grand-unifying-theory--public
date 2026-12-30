#!/usr/bin/env python3
"""Builder for the known-defects annex (task t1230-774401). See PREREG.md.

Reads only committed records and the drafts (read-only). Writes items.csv and a
needle spec for the independent tally. Usage:
  build.py --root ROOT --out OUTDIR [--items-override FILE]
ROOT is the repository root (or a mutated scratch copy for controls).
"""
import argparse, ast, csv, hashlib, os, sys

csv.field_size_limit(10**8)

ERROR_FOUND = ["L2V-CR:446", "V3S-ART:57", "L2V-ART:57", "L2V-TR:92", "L2V-TR:743",
               "N8-S2-L70", "N8-S2-L71", "N8-S2-L73"]
ADDED = {  # NEEDS-REWORDING items named in the readiness-matrix successor report
    "C1A08-REG": "N7-C1A08-REG",
    "S1-L46": "N8-S1-L46",
    "S2-L69": "N8-S2-L69",
}
EXPECTED = ERROR_FOUND + ["PC-08", "S9-OPEN8", "C1N-04-CELL"] + \
    ["N5-U0%s" % n for n in ("19", "20", "31", "32", "35", "44", "47", "48", "51")] + \
    ["DIV-3", "DIV-4", "R24-L1424", "DIV-1", "OD016-L440", "OD016-L445", "OD016-L477",
     "OD016-L683", "OD016-L793", "OD016-L1117"] + list(ADDED)
BLOCKERS = "data/lab/readiness_matrix_successor-t1230-5670ee/blockers.csv"
N78 = "data/lab/readiness_matrix_successor-t1230-5670ee/items_n78.csv"
EDITS_PY = "sim/lab/d2_r31_b6dalg-t1226-cf809a/edits.py"
LEDGER = "data/lab/prereview_defects-t1227-9a6c4f/ledger.csv"
R32 = "docs/lab/D2_R32_REPORT.md"          # OD016-RESTATE caveat (ADDENDUM_1 A1)
D1R25 = "research/track-d/D1-r25-records-c2r3-t1227-9152cc/REPORT.md"  # DIV scope caveat (A2)
DIV_CAVEAT_MARK = {"DIV-1": "TR:230 still cites", "DIV-3": "PC-04a/b/d deferred", "DIV-4": "PC-08 deferred"}

PINNED = {
    BLOCKERS: "5cb85afc491d84d1b0fd01c43d937e63789aec546f1c5d344da8653a4aa868b2",
    N78: "cc89d1e8eb9648c1300e130aea23f5f43b777ab7267d7d996d3bae6178fa57fb",
    "publication/2026-12/CLAIMS_REGISTER.md": "602c821b49537f62d34b6d32cff70240246e8f9a378ba46c081ae1b16a88ac68",
    "publication/2026-12/POPULAR_SCIENCE_ARTICLE.md": "409aa61ac79daa5fe374360601d1918ba044e07171992c91e8d8930cb308250e",
    "publication/2026-12/TECHNICAL_REPORT.md": "2ae5bb61cb4373e117b9a3b21bbf1cb996e5230bd0e01bd553d12044edc1d6e1",
}


def sha(b):
    if isinstance(b, str):
        b = b.encode("utf-8")
    return hashlib.sha256(b).hexdigest()


def read_rows(root, rel):
    with open(os.path.join(root, rel), newline="", encoding="utf-8") as fh:
        return list(csv.reader(fh))


def record_row(root, locator):
    """locator 'path:N' with N the 1-based physical CSV record number (header = 1)."""
    rel, n = locator.rsplit(":", 1)
    rows = read_rows(root, rel)
    n = int(n)
    if n < 2 or n > len(rows):
        raise KeyError("locator out of range: " + locator)
    return dict(zip(rows[0], rows[n - 1]))


def file_lines(root, rel):
    with open(os.path.join(root, rel), "rb") as fh:
        data = fh.read()
    return data.decode("utf-8").split("\n")


_OK_NODES = (ast.Expression, ast.Constant, ast.Name, ast.Load, ast.BinOp, ast.Add, ast.Mod, ast.Tuple,
             ast.Dict, ast.Lambda, ast.arguments, ast.arg, ast.Call, ast.Attribute, ast.Subscript, ast.Slice,
             ast.UnaryOp, ast.USub)


def _safe(node):
    for n in ast.walk(node):
        if not isinstance(n, _OK_NODES):
            return False
        if isinstance(n, ast.Attribute) and n.attr != "lower":
            return False
        if isinstance(n, ast.Call) and not (isinstance(n.func, ast.Attribute) or
                                            (isinstance(n.func, ast.Name) and n.func.id == "C")):
            return False
    return True


def edits_data(root):
    """Evaluate only whitelisted top-level string assignments of edits.py (never imported or run).
    Returns (TR_EDITS, TR_EDITS_EXTRA, {name: source line})."""
    src = open(os.path.join(root, EDITS_PY), encoding="utf-8").read()
    ns, lineno = {"__builtins__": {}}, {}
    for st in ast.parse(src).body:
        if not (isinstance(st, ast.Assign) and len(st.targets) == 1 and isinstance(st.targets[0], ast.Name)):
            continue
        if not _safe(st.value):
            continue
        try:
            ns[st.targets[0].id] = eval(compile(ast.Expression(st.value), EDITS_PY, "eval"), ns)
            lineno[st.targets[0].id] = st.lineno
        except Exception:  # names depending on non-whitelisted values are skipped
            pass
    return ns.get("TR_EDITS", {}), ns.get("TR_EDITS_EXTRA", {}), lineno


def unique_line(root, rel, mark):
    L = file_lines(root, rel)
    hits = [i + 1 for i, x in enumerate(L) if mark in x]
    if len(hits) != 1:
        raise ValueError("caveat marker not unique in %s: %r -> %s" % (rel, mark, hits))
    return hits[0], L[hits[0] - 1]


def persistence(lines, needle, recorded_line):
    hit_lines = [i + 1 for i, ln in enumerate(lines) if needle in ln]
    occ = sum(ln.count(needle) for ln in lines)
    if occ == 0:
        return "ABSENT", hit_lines
    if len(hit_lines) >= 2:
        return "AMBIGUOUS", hit_lines
    if occ >= 2:  # two occurrences on the same line
        return "AMBIGUOUS", hit_lines
    return ("PRESENT" if hit_lines[0] == recorded_line else "MOVED"), hit_lines


def spec_for(item, b, n78, root):
    """Return a dict of per-item fields drawn only from committed records."""
    if b is not None:
        src = b["source_record_line"]
        path, line = b["file_line"].rsplit(":", 1)
        cls = b["verdict_or_severity"]
    else:
        src = n78["source_record_line"]
        path = n78["target_file"]
        line = n78["locator"].lstrip("L")
        cls = "NEEDS-REWORDING"
    line = int(line)
    r = record_row(root, src)
    s = dict(item=item, cls=cls, target=path, line=line, src=src,
             needle=None, needle_field="", rec_sha="", corr="", corr_field="",
             reason="", reason_field="", locator_ok="", note="", corr_loc="", corr_type="",
             corr_old="", extra_old="", extra_new="", caveat="", caveat_loc="")
    srcfile = src.rsplit(":", 1)[0]
    if srcfile.endswith("prereview_defects_r2-t1228-1494b9/verdicts.csv"):
        s["locator_ok"] = str(r["path"] == path and int(r["line"]) == line)
        s["needle"], s["needle_field"] = r["anchor"], "anchor"
        s["corr"], s["corr_field"] = r["correction_new"], "correction_new"
        s["reason"], s["reason_field"] = r["basis"], "basis"
        s["corr_old"] = r["correction_old"]
        s["note"] = "record anchor (quoted_text) and record correction_old may differ in span; correction_old is the text replaced"
    elif srcfile.endswith("prereview_defects-t1227-9a6c4f/ledger.csv"):
        s["locator_ok"] = str(r["item_id"] == item and r["target_file"] == path
                              and int(r["target_line_recorded"]) == line)
        s["needle"], s["needle_field"] = r["check_string"], "check_string"
        s["rec_sha"] = r["check_string_sha256"]
        if r["new_string"]:
            s["corr"], s["corr_field"] = r["new_string"], "new_string"
            s["corr_old"] = r["check_string"]
        s["reason"] = r["description"] + " | source_wording: " + r["source_wording"]
        s["reason_field"] = "description+source_wording"
        s["note"] = "string_origin=" + r["string_origin"]
        org = r["string_origin"]
        if not r["new_string"] and "edits.py TR_EDITS[" in org:           # ADDENDUM_1 A1
            k = int(org.split("TR_EDITS[", 1)[1].split("]", 1)[0])
            tre, extra, ln = edits_data(root)
            if k not in tre or tre[k][0] != r["check_string"]:
                raise ValueError("edits.py TR_EDITS[%d] old != ledger check_string for %s" % (k, item))
            s["corr"], s["corr_old"] = tre[k][1], tre[k][0]
            s["corr_loc"], s["corr_type"] = "%s#TR_EDITS[%d][1]" % (EDITS_PY, k), "edits.py"
            if k in extra:
                s["extra_old"], s["extra_new"] = extra[k]
            cl, ct = unique_line(root, R32, "predate stage 5a/5b")
            s["caveat"], s["caveat_loc"] = ct, "%s:%d" % (R32, cl)
        m = org.split("PROPOSED_CORRECTIONS.md ", 1)[1].split(" old", 1)[0] if "PROPOSED_CORRECTIONS.md " in org else ""
        if not r["new_string"] and m and m != item:                          # ADDENDUM_1 A2
            rows = read_rows(root, LEDGER)
            hd = rows[0]
            cand = [(i + 1, dict(zip(hd, x))) for i, x in enumerate(rows) if i and dict(zip(hd, x))["item_id"] == m]
            cand = [(n, x) for n, x in cand if x["target_file"] == r["target_file"] and
                    x["target_line_recorded"] == r["target_line_recorded"] and
                    x["check_string_sha256"] == r["check_string_sha256"] and x["new_string"]]
            if len(cand) != 1:
                raise ValueError("PC cross-reference for %s -> %s not unique: %d" % (item, m, len(cand)))
            n, x = cand[0]
            s["corr"], s["corr_old"] = x["new_string"], x["check_string"]
            s["corr_loc"], s["corr_type"] = "%s:%d#new_string" % (LEDGER, n), "pc-cross-reference(" + m + ")"
            if item in DIV_CAVEAT_MARK:
                cl, ct = unique_line(root, D1R25, DIV_CAVEAT_MARK[item])
                s["caveat"], s["caveat_loc"] = ct.strip(), "%s:%d" % (D1R25, cl)
    elif srcfile.endswith("b2b1_xverify-t1228-a581a6/sentence_verdicts.csv"):
        s["locator_ok"] = str(int(r["line"]) == line and r["verdict"] == cls)
        s["corr"], s["corr_field"] = r["replacement"], "replacement"
        s["reason"], s["reason_field"] = r["topic"], "topic"
        s["note"] = "sentence ordinal " + r["ordinal"] + "; record gives no verbatim string"
    elif srcfile.endswith("s1s2_persistence_xverify-t1229-7a8fb1/verdicts.csv"):
        s["locator_ok"] = str(item.endswith(r["unit_id"]) and r["target_file"] == path
                              and int(r["current_line"]) == line)
        s["needle"], s["needle_field"] = r["quoted_text"], "quoted_text"
        s["rec_sha"] = r["quoted_text_sha256"]
        s["corr"], s["corr_field"] = r["proposed_wording"], "proposed_wording"
        s["reason"], s["reason_field"] = r["rationale"], "rationale"
    elif srcfile.endswith("persistence_xverify-t1229-1943fd/verdicts.csv"):
        s["locator_ok"] = str(r["target_id"] == item and r["target_file"] == path
                              and r["current_locator"] == "L%d" % line)
        s["needle"], s["needle_field"] = r["quoted_text"], "quoted_text"
        s["rec_sha"] = r["quoted_text_sha256"]
        s["corr"], s["corr_field"] = r["proposed_wording"], "proposed_wording"
        s["reason"], s["reason_field"] = r["rationale"], "rationale"
    elif srcfile.endswith("c1n04_xverify-t1228-9656a5/verdicts.csv"):
        s["locator_ok"] = str(r["target_id"] == item and r["source_locator"] == "%s:%d" % (path, line))
        s["corr"], s["corr_field"] = r["proposed_minimal_wording"], "proposed_minimal_wording"
        s["reason"], s["reason_field"] = r["evidence_pointers"], "evidence_pointers"
        s["note"] = "record gives no verbatim string"
    elif srcfile.endswith("d2_s11_xverify-t1224-9232a3/units.csv"):
        s["locator_ok"] = str(item.endswith(r["unit_id"]) and int(r["start_line"]) == line)
        s["rec_sha"] = r["unit_text_sha256"]
        s["reason"], s["reason_field"] = r["rationale"], "rationale"
        s["note"] = "record gives no verbatim string; unit_text_sha256 compared to the current line"
    else:
        raise ValueError("unknown source record " + src)
    return s


def gating(item, b, n78):
    if b is not None:
        g = b["unblock_per_records"]
        reading = b["od_reference_reading"]
        ods = b["od_ids_sealed_s5"]
    else:
        g = "source blocker field: " + n78["source_blocker_field"]
        reading = n78["od_reference_reading"]
        ods = n78["od_ids_sealed_s5"]
    if reading == "INDIRECT-PER-SOURCE":
        g = ("[INDIRECT: %s is an indirect, ID-level OD reference per the source; the source "
             "states no OPEN OD covers these lines directly] " % ods) + g
    return g, ods, reading


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--items-override", default="")
    a = ap.parse_args()
    root = a.root
    os.makedirs(a.out, exist_ok=True)
    errors = []
    for rel, h in sorted(PINNED.items()):
        with open(os.path.join(root, rel), "rb") as fh:
            got = sha(fh.read())
        if got != h:
            errors.append("PIN-MISMATCH %s %s != %s" % (rel, got, h))
    with open(os.path.join(root, BLOCKERS), newline="", encoding="utf-8") as fh:
        brows = {r["item"]: r for r in csv.DictReader(fh)}
    with open(os.path.join(root, N78), newline="", encoding="utf-8") as fh:
        nrows = {r["item"]: r for r in csv.DictReader(fh)}
    item_list = list(brows) + list(ADDED)
    if a.items_override:
        with open(a.items_override, encoding="utf-8") as fh:
            item_list = [x.strip() for x in fh if x.strip()]
    if sorted(item_list) != sorted(EXPECTED) or len(item_list) != 33:
        errors.append("ITEM-SET-MISMATCH n=%d missing=%s extra=%s" % (
            len(item_list), sorted(set(EXPECTED) - set(item_list)),
            sorted(set(item_list) - set(EXPECTED))))
    out_rows, spec_rows = [], []
    cache = {}
    for item in item_list:
        b = brows.get(item)
        n78 = nrows.get(ADDED.get(item, ""), None)
        if b is None and n78 is None:
            errors.append("NO-RECORD " + item)
            continue
        s = spec_for(item, b, n78, root)
        if s["target"] not in cache:
            cache[s["target"]] = file_lines(root, s["target"])
        lines = cache[s["target"]]
        if s["needle"]:
            needle_source = "record:" + s["needle_field"]
            needle = s["needle"]
        else:
            needle_source = "line-only"
            needle = lines[s["line"] - 1] if s["line"] <= len(lines) else ""
        pers, hits = persistence(lines, needle, s["line"]) if needle else ("ABSENT", [])
        nsha = sha(needle)
        rec_match = "" if not s["rec_sha"] else str(s["rec_sha"] == nsha)
        if s["locator_ok"] != "True":
            errors.append("LOCATOR-MISMATCH " + item + " " + s["src"])
        g, ods, reading = gating(item, b, n78)
        for o in (s["corr_old"], s["extra_old"]):
            if o and o not in lines[s["line"] - 1]:
                errors.append("CORRECTION-OLD-NOT-ON-LINE " + item)
        if s["corr"]:
            kind, ctext = "RECORDED-CORRECTION", s["corr"]
            cloc = s["corr_loc"] or (s["src"] + "#" + s["corr_field"])
        else:
            kind = "NO-RECORDED-CORRECTION"
            ctext = "no recorded correction"
            cloc = ""
        out_rows.append(dict(
            item=item, defect_class=s["cls"], error_found=str(item in ERROR_FOUND),
            target_file=s["target"], recorded_line=s["line"],
            found_lines=";".join(map(str, hits)), persistence=pers,
            needle_source=needle_source, quoted_text=needle, quoted_text_sha256=nsha,
            recorded_text_sha256=s["rec_sha"], recorded_hash_match=rec_match,
            source_record_line=s["src"], source_locator_verified=s["locator_ok"],
            correction_kind=kind, correction_source_type=(s["corr_type"] or ("record-field" if s["corr"] else "")),
            correction_locator=cloc, correction_text=ctext,
            correction_sha256=sha(s["corr"]) if s["corr"] else "",
            correction_old=s["corr_old"], correction_old_sha256=sha(s["corr_old"]) if s["corr_old"] else "",
            correction_old_on_line=(str(s["corr_old"] in lines[s["line"] - 1]) if s["corr_old"] else ""),
            extra_correction_old=s["extra_old"], extra_correction_text=s["extra_new"],
            extra_correction_old_on_line=(str(s["extra_old"] in lines[s["line"] - 1]) if s["extra_old"] else ""),
            correction_caveat=s["caveat"], correction_caveat_locator=s["caveat_loc"],
            reason_locator=s["src"] + "#" + s["reason_field"], reason_text=s["reason"],
            gating_as_recorded=g,
            gating_ends_without_terminal_punctuation=str(bool(g) and g.rstrip()[-1:] not in ".)]}'\"`;"),
            od_ids=ods, od_reference_reading=reading, note=s["note"]))
        spec_rows.append(dict(item=item, target=s["target"], line=s["line"],
                              needle_hex=needle.encode("utf-8").hex()))
    cols = list(out_rows[0].keys()) if out_rows else ["item"]
    with open(os.path.join(a.out, "items.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        for r in out_rows:
            w.writerow(r)
    with open(os.path.join(a.out, "needle_spec.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["item", "target", "line", "needle_hex"], lineterminator="\n")
        w.writeheader()
        for r in spec_rows:
            w.writerow(r)
    with open(os.path.join(a.out, "build_errors.txt"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(errors) + ("\n" if errors else ""))
    print("build: items=%d errors=%d" % (len(out_rows), len(errors)))
    for e in errors:
        print("  " + e)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
