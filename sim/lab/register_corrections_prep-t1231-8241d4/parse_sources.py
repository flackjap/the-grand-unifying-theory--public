#!/usr/bin/env python3
"""Task t1231-8241d4: parse the committed correction records for the eight item-2 register units (PREREG §1-§3).

    python3 -I sim/lab/register_corrections_prep-t1231-8241d4/parse_sources.py --root . --out edit_spec.csv [--consistency consistency.csv]

Reads only. Every old/new string is copied byte-for-byte from a committed record; this script types no wording.
Status per PREREG §2: LIVE / STALE / OVERLAP / AMBIGUOUS / NO-PROPOSAL (C1A-08: PROPOSED-UNREVIEWED label if applicable).
"""
import argparse, csv, hashlib, io, os, re, sys
sys.dont_write_bytecode = True

REG = "publication/2026-12/CLAIMS_REGISTER.md"
C2R3 = "research/track-c/C2-reference-verification/r3-t1227-31ebee/PROPOSED_CORRECTIONS.md"
VERD = "data/lab/prereview_defects_r2-t1228-1494b9/verdicts.csv"
ITEMS = "data/lab/known_defects_annex-t1230-774401/items.csv"
C1AX = "data/lab/c1a_b1_xverify-t1229-41a940/proposed_corrections.csv"
PERS = "data/lab/persistence_xverify-t1229-1943fd/verdicts.csv"
VALUE_MAP = {"PC-05a": ["2.2"]}  # PREREG §3 C5: the only new numeric token admitted in advance
UNITS = [("PC-01a", "B4K-22", 673), ("PC-04a", "B4K-24", 675), ("PC-05a", "B4K-28", 679), ("PC-08", "B4K-25", 676),
         ("L2V-CR:446", "B1-05", 446), ("C1N-04", "C1N-04", 724), ("R24-L1424", "r11/B6D-28", 1424), ("C1A-08", "C1A-08", 511)]
STATUS_WORDS = ["REVIEWED-CROSS-PROVIDER", "REVIEWED-SAME-PROVIDER", "UNREVIEWED"]


def sha(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def rd(root, p):
    with open(os.path.join(root, p), encoding="utf-8", newline="") as fh:
        return fh.read()


def c2r3_bullets(text):
    """{unit: (old, new, line_no_in_record)} from '- **PC-xx**' bullets followed by '  - old: ``..``' / '  - new: ``..``'."""
    out, L = {}, text.split("\n")
    for i, l in enumerate(L):
        m = re.match(r"^- \*\*(PC-\d+[a-z]?)\*\*", l)
        if not m:
            continue
        old = new = None
        for j in range(i + 1, min(i + 4, len(L))):
            mo = re.match(r"^  - (old|new): ``(.*)``$", L[j])
            if mo and mo.group(1) == "old":
                old = mo.group(2)
            elif mo:
                new = mo.group(2)
        out[m.group(1)] = (old, new, i + 1)
    return out


def csv_rows(text):
    return list(csv.DictReader(io.StringIO(text)))


def cells(line):
    parts = line.split(" | ")
    return parts if len(parts) == 7 else None


_CR = None


def numtoks(s):
    """PREREG_ADDENDUM_1: the register's own number tokenizer, extract_tokens of the committed check_register.py (read-only)."""
    global _CR
    if _CR is None:
        import importlib.util as u
        p = os.path.join(ROOT_DIR, "sim", "lab", "d1_register", "check_register.py")
        spec = u.spec_from_file_location("check_register_ro", p)
        _CR = u.module_from_spec(spec)
        spec.loader.exec_module(_CR)
    return _CR.extract_tokens(s)


ROOT_DIR = "."


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--out", required=True)
    ap.add_argument("--consistency")
    a = ap.parse_args()
    global ROOT_DIR
    ROOT_DIR = a.root
    reg = rd(a.root, REG)
    RL = reg.split("\n")
    pcs = c2r3_bullets(rd(a.root, C2R3))
    verd = csv_rows(rd(a.root, VERD))
    items = {r["item"]: r for r in csv_rows(rd(a.root, ITEMS))}
    c1ax = csv_rows(rd(a.root, C1AX))
    pers = {r["target_id"]: r for r in csv_rows(rd(a.root, PERS))}
    rows, cons = [], []

    for unit, entry, ln in UNITS:
        line = RL[ln - 1]
        r = dict(unit=unit, entry=entry, line=ln, source_anchor="", xcheck_anchor="", old="", new="",
                 old_line_sha256=sha(line), new_line_sha256="", old_cell_sha256="", new_cell_sha256="",
                 status="", applicable="no", label="", note="")
        cand = []  # (anchor, old, new)
        if unit.startswith("PC-"):
            o, n, k = pcs.get(unit, (None, None, None))
            if o is not None and n is not None:
                cand.append(("%s:%d" % (C2R3, k), o, n))
            x = items.get(unit) or items.get({"PC-04a": "DIV-3"}.get(unit, ""))
            if x and x["correction_old"]:
                cand.append(("%s#item=%s" % (ITEMS, x["item"]), x["correction_old"], x["correction_text"]))
        elif unit == "L2V-CR:446":
            for i, v in enumerate(verd):
                if v["path"] == REG and v["line"] == "446" and v["correction_old"]:
                    cand.append(("%s:row%d(line=446)" % (VERD, i + 2), v["correction_old"], v["correction_new"]))
            x = items.get(unit)
            if x and x["correction_old"]:
                cand.append(("%s#item=%s" % (ITEMS, unit), x["correction_old"], x["correction_text"]))
        elif unit == "C1N-04":
            x = items["C1N-04-CELL"]
            r["source_anchor"] = "%s#item=C1N-04-CELL -> %s" % (ITEMS, x["correction_locator"])
            r["status"] = "AMBIGUOUS"
            r["note"] = ("recorded wording exists (%s, defect class %s) but no exact old span is recorded "
                         "(correction_old empty; text begins %r); PREREG §2 AMBIGUOUS"
                         % (x["correction_kind"], x["defect_class"], x["correction_text"][:45]))
        elif unit == "R24-L1424":
            x = items["R24-L1424"]
            r["source_anchor"] = "%s#item=R24-L1424; docs/lab/D1_R24_REPORT.md" % ITEMS
            r["status"] = "NO-PROPOSAL"
            r["note"] = ("items.csv correction_kind=%s, persistence=%s (found lines %s); the D1 r24 prepared block "
                         "(data/lab/d1_r24_b6dnotes-t1226-0cb2e7/r24_block_proposed.md, row r24/L1424) is an additive note "
                         "row insertion, not a replacement of line 1424, so it is outside this cell-diff package"
                         % (x["correction_kind"], x["persistence"], x["found_lines"]))
        elif unit == "C1A-08":
            c = cells(line)
            claim = c[1]
            r["old_cell_sha256"] = sha(claim)
            for i, v in enumerate(c1ax):
                if v["target_file"] == REG and v["line"] == "511":
                    cand.append(("%s:row%d" % (C1AX, i + 2), claim if v["old_sha256"] == sha(claim) else None, v["proposed_text"]))
            p = pers.get("C1A08-REG")
            if p:
                cand.append(("%s#target_id=C1A08-REG#proposed_wording" % PERS,
                             claim if p["quoted_text_sha256"] == sha(claim) else None, p["proposed_wording"]))

        if cand:
            r["source_anchor"] = cand[0][0]
            r["xcheck_anchor"] = ";".join(c_[0] for c_ in cand[1:])
            olds, news = {c_[1] for c_ in cand}, {c_[2] for c_ in cand}
            cons.append((unit, "C2 records agree on old", len(olds) == 1))
            cons.append((unit, "C2 records agree on new", len(news) == 1))
            o, n = cand[0][1], cand[0][2]
            r["old"], r["new"] = o or "", n or ""
            if len(olds) != 1 or len(news) != 1:
                r["status"] = "AMBIGUOUS"
                r["note"] = "%d distinct recorded new strings (%s); PREREG §3 C2" % (
                    len(news), "; ".join("%s new sha256 %s" % (c_[0], sha(c_[2])[:12]) for c_ in cand))
            elif o is None:
                r["status"] = "STALE"
                r["note"] = "recorded old/quoted text hash does not match the current cell"
            else:
                cnt_file, cnt_line = reg.count(o), line.count(o)
                cons.append((unit, "C1 old occurs once in file and on line", cnt_file == 1 and cnt_line == 1))
                if cnt_line == 0 or (n in line and o not in line):
                    r["status"] = "STALE"
                elif cnt_file != 1:
                    r["status"] = "AMBIGUOUS"
                    r["note"] = "old occurs %d times in register" % cnt_file
                else:
                    r["status"] = "LIVE"
            if r["status"] == "LIVE":
                newline = line.replace(o, n, 1)
                c0, c1 = cells(line), cells(newline)
                ok3 = c0 is not None and c1 is not None and all(c0[k] == c1[k] for k in (0, 2, 3, 4, 5, 6))
                cons.append((unit, "C3 only the Claim cell changes", ok3))
                ok4 = all(line.count(w) == newline.count(w) for w in STATUS_WORDS)
                cons.append((unit, "C4 no status word added or removed", ok4))
                extra = sorted(set(numtoks(n)) - set(numtoks(o)))
                ok5 = set(extra) <= set(VALUE_MAP.get(unit, []))
                cons.append((unit, "C5 new numeric tokens %s within value map %s" % (extra or "[]", VALUE_MAP.get(unit, [])), ok5))
                r["new_line_sha256"] = sha(newline)
                r["old_cell_sha256"], r["new_cell_sha256"] = sha(c0[1]), sha(c1[1])
                if ok3 and ok4 and ok5:
                    r["applicable"] = "yes"
                else:
                    r["status"] = "AMBIGUOUS"
                    r["note"] = "failed consistency rule C3/C4/C5"
        if unit == "C1A-08":
            r["label"] = "PROPOSED-UNREVIEWED"
        rows.append(r)

    # OVERLAP rule: two applicable units on one line
    by_line = {}
    for r in rows:
        if r["applicable"] == "yes":
            by_line.setdefault(r["line"], []).append(r)
    for ln, rs in by_line.items():
        if len(rs) > 1:
            for r in rs:
                r["status"], r["applicable"] = "OVERLAP", "no"
    cons.append(("ALL", "no two applicable units share a line", all(len(v) == 1 for v in by_line.values())))

    cols = list(rows[0].keys())
    with open(a.out, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow(r)
    if a.consistency:
        with open(a.consistency, "w", encoding="utf-8", newline="") as fh:
            w = csv.writer(fh, lineterminator="\n")
            w.writerow(["unit", "rule", "result"])
            for u, rule, ok in cons:
                w.writerow([u, rule, "PASS" if ok else "FAIL"])
    for r in rows:
        print("%-11s L%-5d %-12s applicable=%s %s" % (r["unit"], r["line"], r["status"], r["applicable"], r["label"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
