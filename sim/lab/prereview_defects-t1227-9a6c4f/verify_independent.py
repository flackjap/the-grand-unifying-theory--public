#!/usr/bin/env python3
"""Independent second implementation (task t1227-9a6c4f). Shares no code with collect.py.

Re-extracts every check string from the supplementary sources with its own parsing (tokenize for
edits.py; delimiter splitting for PROPOSED_CORRECTIONS.md), re-verifies the source anchors, recounts
in the targets with re.finditer, applies PREREG P6, writes ledger_independent.csv, then compares with
ledger.csv column by column on the verdict-bearing columns and writes agreement.txt.

Usage: python3 -I sim/lab/prereview_defects-t1227-9a6c4f/verify_independent.py --root . \
          --out data/lab/prereview_defects-t1227-9a6c4f
"""
import argparse, ast, csv, hashlib, io, json, re, sys, tokenize
from pathlib import Path

SPEC = "sim/lab/prereview_defects-t1227-9a6c4f/items.json"
PCFILE = "research/track-c/C2-reference-verification/r3-t1227-31ebee/PROPOSED_CORRECTIONS.md"
EDITS = "sim/lab/d2_r31_b6dalg-t1226-cf809a/edits.py"
COMPARE = ["item_id", "source_anchor_verified", "check_string_sha256", "count_file", "count_at_recorded_line", "found_line", "new_count", "persistence"]


def txt(p):
    with open(p, "r", encoding="utf-8", newline="") as f:
        return f.read()


def pc_strings(text):
    table, active = {}, ()
    for row in text.split("\n"):
        s = row.lstrip()
        if s.startswith("- **PC-") and row.startswith("-"):
            active = tuple(tok.strip("*") for tok in s.split() if tok.startswith("**PC-"))
            for k in active:
                table[k] = {}
        elif (s.startswith("- old: ``") or s.startswith("- new: ``")) and active:
            field = s[2:5]
            body = s[len("- old: ``"):]
            body = body.rstrip()
            assert body.endswith("``")
            for k in active:
                table[k][field] = body[:-2]
    return table


def edits_strings(path):
    toks = [t for t in tokenize.generate_tokens(io.StringIO(txt(path)).readline)
            if t.type not in (tokenize.NL, tokenize.NEWLINE, tokenize.COMMENT, tokenize.INDENT, tokenize.DEDENT)]
    old, header = {}, None
    i = 0
    while i < len(toks):
        t = toks[i]
        if t.type == tokenize.NAME and t.string == "TR_EDITS" and toks[i + 1].string == "=" and toks[i + 2].string == "{":
            j = i + 3
            depth = 1
            while depth:
                if toks[j].type == tokenize.NUMBER and depth == 1 and toks[j + 1].string == ":" and toks[j + 2].string == "(":
                    k, parts = j + 3, []
                    while toks[k].type == tokenize.STRING:
                        parts.append(ast.literal_eval(toks[k].string))
                        k += 1
                    old[int(toks[j].string)] = "".join(parts)
                if toks[j].string in "({[":
                    depth += 1 if toks[j].type == tokenize.OP else 0
                if toks[j].string in ")}]":
                    depth -= 1 if toks[j].type == tokenize.OP else 0
                j += 1
            i = j
            continue
        if t.type == tokenize.NAME and t.string == "HEADER_NOTE" and toks[i + 1].string == "=" and toks[i + 2].string == "(" and t.start[1] == 0:
            k, parts = i + 3, []
            while toks[k].type == tokenize.STRING:
                parts.append(ast.literal_eval(toks[k].string))
                k += 1
            if toks[k].string == ")":
                header = "".join(parts)
        i += 1
    return old, header


def judge(role, body, line, needle):
    if needle is None:
        return ("", "", "", "NOT-STRING-CHECKABLE")
    n_all = sum(1 for _ in re.finditer(re.escape(needle), body))
    rows = body.split("\n")
    at = ""
    if line is not None:
        at = sum(1 for _ in re.finditer(re.escape(needle), rows[line - 1])) if 1 <= line <= len(rows) else 0
    where = ""
    if n_all == 1:
        hits = [idx for idx, r in enumerate(rows, start=1) if needle in r]
        where = hits[0] if hits else "multi-line"
    if role == "missing_new":
        return (n_all, at, where, {0: "PRESENT", 1: "ABSENT"}.get(n_all, "AMBIGUOUS"))
    if n_all == 0:
        res = "ABSENT"
    elif n_all >= 2:
        res = "AMBIGUOUS"
    elif line is None or at == 1:
        res = "PRESENT"
    else:
        res = "MOVED"
    return (n_all, at, where, res)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--root", default=".")
    p.add_argument("--out", required=True)
    o = p.parse_args()
    R = Path(o.root)
    D = Path(o.out)
    spec = json.loads(txt(R / SPEC))
    pcs = pc_strings(txt(R / PCFILE)) if (R / PCFILE).is_file() else {}
    eo, eh = edits_strings(R / EDITS) if (R / EDITS).is_file() else ({}, None)

    def pick(c):
        if not c:
            return None
        if "pc" in c:
            return pcs.get(c["pc"], {}).get(c["field"])
        if "edits_tr" in c:
            return eo.get(c["edits_tr"])
        if "edits_header" in c:
            return eh
        return c["literal"]

    recs = []
    for it in spec["items"]:
        sp = R / it["src"]
        ok = "NO"
        if sp.is_file():
            srows = txt(sp).split("\n")
            if 1 <= it["src_line"] <= len(srows) and srows[it["src_line"] - 1].find(it["anchor"]) >= 0:
                ok = "yes"
        body = txt(R / spec["targets"][it["target"]])
        needle = pick(it["check"])
        nw = pick(it["new"])
        a, b, c, v = judge(it["role"], body, it["line"], needle)
        recs.append({"item_id": it["id"], "source_anchor_verified": ok, "check_string_sha256": (hashlib.sha256(needle.encode("utf-8")).hexdigest() if needle else ""), "count_file": a, "count_at_recorded_line": b,
                     "found_line": c, "new_count": (body.count(nw) if nw else ""), "persistence": v})
    s = io.StringIO()
    wr = csv.DictWriter(s, fieldnames=COMPARE, lineterminator="\n")
    wr.writeheader()
    wr.writerows(recs)
    (D / "ledger_independent.csv").write_text(s.getvalue(), encoding="utf-8")

    primary = {r["item_id"]: r for r in csv.DictReader(io.StringIO(txt(D / "ledger.csv")))}
    diffs = []
    for r in recs:
        q = primary.get(r["item_id"])
        if q is None:
            diffs.append("%s: absent from ledger.csv" % r["item_id"])
            continue
        for k in COMPARE[1:]:
            if str(r[k]) != q[k]:
                diffs.append("%s: %s independent=%r collector=%r" % (r["item_id"], k, str(r[k]), q[k]))
    for k in primary:
        if k not in {r["item_id"] for r in recs}:
            diffs.append("%s: only in ledger.csv" % k)
    lines = ["rows compared: %d" % len(recs), "columns compared: %s" % ", ".join(COMPARE[1:])]
    lines += ["DISAGREE: " + d for d in diffs] if diffs else ["RESULT: AGREE (every row, every compared column)"]
    (D / "agreement.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 1 if diffs else 0


if __name__ == "__main__":
    sys.exit(main())
