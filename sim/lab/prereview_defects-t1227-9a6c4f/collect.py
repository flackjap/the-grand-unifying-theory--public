#!/usr/bin/env python3
"""Collector for the pre-review known-defects ledger (task t1227-9a6c4f).

Read-only. Reads the sealed PREREG (corpus/target list in its P8 hash table), the item spec items.json,
the supplementary string sources and the target drafts; writes ledger.csv, label_hits.csv and an
input-hash file. Persistence rule: PREREG P6. Exit 0 on success, 2 if any item's source record is
missing or its anchor is not on the recorded line (missing-item report on stderr and in ledger).

Usage (repository root): python3 -I sim/lab/prereview_defects-t1227-9a6c4f/collect.py \
    --root . --out data/lab/prereview_defects-t1227-9a6c4f [--hashes-name input_hashes_start.txt]
"""
import argparse, ast, csv, hashlib, io, json, re, sys
from pathlib import Path

TASK = "t1227-9a6c4f"
PREREG = "research/track-d/prereview-defects-t1227-9a6c4f/PREREG.md"
PREREG_SHA = "research/track-d/prereview-defects-t1227-9a6c4f/PREREG.sha256.txt"
ITEMS = "sim/lab/prereview_defects-t1227-9a6c4f/items.json"
ADJ = "sim/lab/prereview_defects-t1227-9a6c4f/label_adjudication.json"
PC_SRC = "research/track-c/C2-reference-verification/r3-t1227-31ebee/PROPOSED_CORRECTIONS.md"
EDITS_SRC = "sim/lab/d2_r31_b6dalg-t1226-cf809a/edits.py"
LABEL_RE = re.compile(r"deferred|not applied|\bheld\b|unresolved|\bstale\b|divergen|literal defect|not discriminat", re.I)
NON_CORPUS_PREFIXES = ("publication/", "sim/", "docs/research/")
NON_CORPUS_NAMES = ("SECTION1_DRAFT.md", "SECTION2_DRAFT.md", "SECTION9_DRAFT.md", "PROPOSED_CORRECTIONS.md")


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def read_text(root, rel):
    return (root / rel).read_bytes().decode("utf-8")


def prereg_inputs(root):
    text = read_text(root, PREREG)
    files = []
    for ln in text.split("\n"):
        m = re.fullmatch(r"([0-9a-f]{64})  (\S+)", ln)
        if m:
            files.append((m.group(2), m.group(1)))
    return files


def parse_pc(text):
    """PC-id -> {'old':..., 'new':..., 'header': line}. A bullet line may name two ids (PC-05a ... PC-05b)."""
    out, cur = {}, []
    for ln in text.split("\n"):
        ids = re.findall(r"\*\*(PC-\d\d[a-z]?)\*\*", ln)
        if ln.startswith("- **PC-") and ids:
            cur = ids
            for i in ids:
                out[i] = {"header": ln}
            continue
        m = re.match(r"^\s+- (old|new): ``(.*)``\s*$", ln)
        if m and cur:
            for i in cur:
                out[i][m.group(1)] = m.group(2)
    return out


def parse_edits(text):
    tree = ast.parse(text)
    tr, header = {}, None
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            name = node.targets[0].id
            if name == "TR_EDITS" and isinstance(node.value, ast.Dict):
                for k, v in zip(node.value.keys, node.value.values):
                    old = v.elts[0]
                    assert isinstance(old, ast.Constant) and isinstance(old.value, str)
                    tr[k.value] = old.value
            elif name == "HEADER_NOTE" and isinstance(node.value, ast.Constant):
                header = node.value.value
    return tr, header


def verdict(role, text, line_no, s):
    """Return (count_file, count_at_line, found_line, verdict) under PREREG P6."""
    if s is None:
        return "", "", "", "NOT-STRING-CHECKABLE"
    lines = text.split("\n")
    cf = text.count(s)
    cl = ""
    if line_no is not None:
        cl = lines[line_no - 1].count(s) if 0 < line_no <= len(lines) else 0
    found = ""
    if cf == 1:
        found = next(i + 1 for i, L in enumerate(lines) if s in L) if any(s in L for L in lines) else "multi-line"
    if role == "missing_new":
        v = "PRESENT" if cf == 0 else ("ABSENT" if cf == 1 else "AMBIGUOUS")
        return cf, cl, found, v
    if cf == 0:
        return cf, cl, found, "ABSENT"
    if cf > 1:
        return cf, cl, found, "AMBIGUOUS"
    if line_no is None:
        return cf, cl, found, "PRESENT"
    return cf, cl, found, ("PRESENT" if cl == 1 else "MOVED")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--out", required=True)
    ap.add_argument("--hashes-name", default="input_hashes_start.txt")
    a = ap.parse_args()
    root = Path(a.root)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    problems = []

    # PREREG seal check
    seal = read_text(root, PREREG_SHA).split()[0]
    prereg_ok = sha256_bytes((root / PREREG).read_bytes()) == seal

    # input hashes (all files named in PREREG P8, plus items.json)
    inputs = prereg_inputs(root)
    hl = []
    for rel, sealed in inputs:
        p = root / rel
        if p.exists():
            h = sha256_bytes(p.read_bytes())
            hl.append("%s  %s  %s" % (h, rel, "SAME-AS-SEAL" if h == sealed else "CHANGED-SINCE-SEAL"))
        else:
            hl.append("%s  %s  %s" % ("-" * 64, rel, "MISSING"))
            problems.append("input missing: %s" % rel)
    hl.append("%s  %s  %s" % (sha256_bytes((root / ITEMS).read_bytes()), ITEMS, "ITEM-SPEC"))
    hl.append("%s  %s  %s" % (sha256_bytes((root / ADJ).read_bytes()), ADJ, "LABEL-ADJUDICATION"))
    hl.append("PREREG seal check: %s" % ("OK" if prereg_ok else "MISMATCH"))
    (out / a.hashes_name).write_text("\n".join(hl) + "\n", encoding="utf-8")

    spec = json.loads(read_text(root, ITEMS))
    targets = spec["targets"]
    pc = parse_pc(read_text(root, PC_SRC)) if (root / PC_SRC).exists() else {}
    tr_old, header = parse_edits(read_text(root, EDITS_SRC)) if (root / EDITS_SRC).exists() else ({}, None)

    def resolve(ch):
        if ch is None:
            return None, ""
        if "pc" in ch:
            return pc.get(ch["pc"], {}).get(ch["field"]), "recorded(PROPOSED_CORRECTIONS.md %s %s)" % (ch["pc"], ch["field"])
        if "edits_tr" in ch:
            return tr_old.get(ch["edits_tr"]), "recorded(edits.py TR_EDITS[%d] old)" % ch["edits_tr"]
        if "edits_header" in ch:
            return header, "recorded(edits.py HEADER_NOTE)"
        return ch["literal"], ch["origin"]

    rows, missing = [], []
    for it in spec["items"]:
        src = root / it["src"]
        anchor_ok = False
        if src.exists():
            sl = read_text(root, it["src"]).split("\n")
            anchor_ok = 0 < it["src_line"] <= len(sl) and it["anchor"] in sl[it["src_line"] - 1]
        if not anchor_ok:
            missing.append("%s: source %s:%d %s" % (it["id"], it["src"], it["src_line"],
                                                    "anchor not on line" if src.exists() else "record missing"))
        s, origin = resolve(it["check"])
        n, norigin = resolve(it["new"])
        if it["check"] is not None and s is None:
            problems.append("%s: check string not resolvable" % it["id"])
        tpath = targets[it["target"]]
        ttext = read_text(root, tpath)
        cf, cl, found, v = verdict(it["role"], ttext, it["line"], s)
        rows.append({
            "item_id": it["id"], "group": it["group"],
            "source_record": "%s:%d" % (it["src"], it["src_line"]), "source_anchor_verified": "yes" if anchor_ok else "NO",
            "target_file": tpath, "target_line_recorded": it["line"] if it["line"] is not None else "none",
            "string_origin": origin if s is not None else "none (description only)", "role": it["role"],
            "check_string": s if s is not None else "", "check_string_sha256": sha256_bytes(s.encode()) if s else "",
            "new_string": n if n is not None else "", "count_file": cf, "count_at_recorded_line": cl,
            "found_line": found, "new_count": ttext.count(n) if n else "",
            "persistence": v, "severity": it["sev"], "applicability": it["app"], "blocking_od": it["od"],
            "source_wording": it["wording"], "description": it["desc"],
            # PREREG_AMENDMENT_2 columns
            "live": "no (ABSENT)" if v == "ABSENT" else "yes",
            "od_basis": it.get("od_basis", ""), "blocker_evidence": it.get("blocker", ""),
        })
    have = {r["item_id"] for r in rows if r["source_anchor_verified"] == "yes"}
    for e in spec["expected_named_items"]:
        if e not in have:
            missing.append("expected named item without verified source: %s" % e)

    cols = list(rows[0].keys())
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=cols, lineterminator="\n")
    w.writeheader()
    for r in rows:
        w.writerow(r)
    (out / "ledger.csv").write_text(buf.getvalue(), encoding="utf-8")

    # label hits over the label-qualifying corpus C
    src_index = {}
    for it in spec["items"]:
        src_index.setdefault((it["src"], it["src_line"]), []).append(it["id"])
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["corpus_file", "line", "disposition", "text_excerpt"])
    adj = json.loads(read_text(root, ADJ))
    used = set()
    nh = nad = 0
    for rel, _ in inputs:
        if rel.startswith(NON_CORPUS_PREFIXES) or rel.endswith(NON_CORPUS_NAMES) or not (root / rel).exists():
            continue
        for i, L in enumerate(read_text(root, rel).split("\n"), 1):
            if LABEL_RE.search(L):
                key = "%s:%d" % (rel, i)
                if (rel, i) in src_index:
                    d = "ITEM-SOURCE:" + ";".join(src_index[(rel, i)])
                elif key in adj:
                    d = adj[key]
                    used.add(key)
                else:
                    d = "NOT-ADJUDICATED"
                nh += 1
                nad += d == "NOT-ADJUDICATED"
                w.writerow([rel, i, d, L.strip()[:200]])
    (out / "label_hits.csv").write_text(buf.getvalue(), encoding="utf-8")
    for k in sorted(set(adj) - used):
        problems.append("adjudication key matches no label hit: %s" % k)

    tally = {}
    for r in rows:
        for k in ("severity", "persistence", "applicability"):
            tally.setdefault((k, r[k]), 0)
            tally[(k, r[k])] += 1
    print("items: %d" % len(rows))
    for (k, v), c in sorted(tally.items()):
        print("%s %s %d" % (k, v, c))
    # PREREG_AMENDMENT_2: live counts (persistence != ABSENT) and distinct text locations
    live = [r for r in rows if r["live"] == "yes"]
    lt = {}
    for r in live:
        for k in ("severity", "applicability", "blocking_od"):
            lt[(k, r[k])] = lt.get((k, r[k]), 0) + 1
    print("live items (persistence != ABSENT): %d" % len(live))
    for (k, v), c in sorted(lt.items()):
        print("live %s %s %d" % (k, v, c))
    locs = {(r["target_file"], r["found_line"] or r["target_line_recorded"], r["check_string_sha256"])
            for r in live if r["check_string_sha256"]}
    nsc = sum(1 for r in live if not r["check_string_sha256"])
    print("distinct string-checked text locations among live items: %d (plus %d description-only items)" % (len(locs), nsc))
    print("label hits: %d (NOT-ADJUDICATED %d)" % (nh, nad))
    print("PREREG seal: %s" % ("OK" if prereg_ok else "MISMATCH"))
    for p in problems:
        print("PROBLEM: " + p)
    for m in missing:
        print("MISSING-ITEM: " + m)
    if missing or problems or not prereg_ok:
        print("RESULT: FAIL")
        return 2
    print("RESULT: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
