#!/usr/bin/env python3
"""Read-only checker for the D2 r7 B4k block of technical-report Section 3 (lab task D2 r7).

It reads publication/2026-12/TECHNICAL_REPORT.md, publication/2026-12/CLAIMS_REGISTER.md,
the value map value_map_section3_b4k.json and the committed B4k data files the map names.
It writes nothing except the optional --log file. Rules:

  S   Byte identity outside the allowed regions: removing the delimited B4k block (and the
      blank line after it) and replacing each edited line by its recorded pre-task text
      ('line_edits' in the value map; each new text must occur exactly once) must give a
      file whose SHA-256 equals 'pre_task_report_sha256'.
  P   Placement: the block has one BEGIN and one END marker and lies between the Section-3
      END marker and the Section-4 force BEGIN marker.
  L   Every statement unit (bullet line or labelled table row in the block, and every edited
      bullet/row) has exactly one bold classification label; bullets open with it. Any other
      non-blank block line must be a heading, an '*Editorial:*' line, a marker or a table
      header/separator row (no unclassified prose).
  G   Every '[reg: ID; KIND; STATUS]' tag in the block and in the edited lines matches the
      register row of ID verbatim (kind and status); malformed '[reg:' citations fail.
  U   Every unit carries at least one register tag or an '[unreg: U3K-n]' citation of a row
      defined in the block's own tables.
  N   Every number token in the block (units, headings, editorial lines) and every number
      token added to an edited line is a token of the claim text of a register entry named in
      that line (by tag or bare ID), or a value-map data value verified against its file
      (rule D). Headings and editorial lines may use tokens of any entry cited in the block.
  D   Every value-map data value equals the named CSV cell, and every value-map count equals
      the count computed from the named CSV files.
  F   Forbidden phrases (value map 'forbidden', 'forbidden_unless_negated') are absent from
      the block and the edited lines (citations and code spans removed first).
  C   Content requirements of the task (value map 'required_tag_ids', 'unit_requirements',
      'edited_line_requirements', 'section_headings').
Exit 0 if no rule fails, 1 otherwise.
"""
import argparse
import csv
import hashlib
import json
import os
import re
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
KINDS = ["ESTABLISHED", "MODEL_ASSUMPTION", "DERIVATION", "CONDITIONAL_CONSTRUCTION",
         "NUMERICAL_OBSERVATION", "HYPOTHESIS", "OPEN_QUESTION"]
BEGIN = "<!-- D2-SECTION-3-B4K-BEGIN -->"
END = "<!-- D2-SECTION-3-B4K-END -->"
S3_END = "<!-- D2-SECTION-3-END -->"
S4_BEGIN = "<!-- D2-SECTION-4-FORCE-BEGIN -->"
LABEL_RX = re.compile(r"\*\*\[([A-Z_]+)\]\*\*")
TAG_RX = re.compile(r"\[reg: ([A-Z0-9]+-\d+); ([A-Z_]+); ([A-Z-]+)\]")
REGCITE_RX = re.compile(r"\[reg:[^\]]*\]")
UNREG_RX = re.compile(r"\[unreg: ([A-Z0-9-]+)\]")
ID_RX = re.compile(r"\b[A-Z][A-Za-z0-9]*-[A-Z]?\d+\b")
REGID_RX = re.compile(r"\b(?:B1|B2|B4S|B4K|B6|B6C|B6D|C1A|C1N)-\d+\b")
NUM_RX = re.compile(r"(?<![\w.\\])\d+(?:\.\d+)?(?:e[-+]?\d+)?(?!\w)")
NEG_RX = re.compile(r"\b(?:not|no|nothing|neither|nor|never|none)\b", re.I)


def tokens(text):
    return NUM_RX.findall(text)


def strip_for_numbers(text):
    t = re.sub(r"`[^`]*`", " ", text)
    t = REGCITE_RX.sub(" ", t)
    t = UNREG_RX.sub(" ", t)
    t = ID_RX.sub(" ", t)
    t = re.sub(r"\b\d{4}-\d{2}-\d{2}\b", " ", t)
    t = re.sub(r"§\d+(?:\.\d+)*", " ", t)
    t = re.sub(r"^#+\s+\d+(?:\.\d+)*", " ", t)
    t = re.sub(r"\bSections? \d+(?:, \d+)*(?:,? and \d+)?", " ", t)
    return t


def strip_for_phrases(text):
    t = re.sub(r"`[^`]*`", " ", text)
    t = REGCITE_RX.sub(" ", t)
    return UNREG_RX.sub(" ", t)


def load_register(path):
    reg = {}
    for line in open(path, encoding="utf-8"):
        if not line.startswith("| "):
            continue
        cells = [c.strip() for c in line.rstrip("\n").strip().strip("|").split(" | ")]
        if len(cells) < 7 or not re.fullmatch(r"[A-Z0-9]+-\d+", cells[0]) or cells[2] not in KINDS:
            continue
        if cells[0] not in reg:  # first occurrence = the main register table row
            reg[cells[0]] = {"claim": cells[1], "kind": cells[2], "status": cells[5]}
    return reg


def is_unit(line):
    if line.startswith("- "):
        return True
    return line.startswith("| ") and "**[" in line


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--report", default=os.path.join(ROOT, "publication/2026-12/TECHNICAL_REPORT.md"))
    ap.add_argument("--register", default=os.path.join(ROOT, "publication/2026-12/CLAIMS_REGISTER.md"))
    ap.add_argument("--value-map", default=os.path.join(HERE, "value_map_section3_b4k.json"))
    ap.add_argument("--log")
    a = ap.parse_args()
    out, fails = [], []

    def ok(rule, msg):
        out.append("ok   %s %s" % (rule, msg))

    def bad(rule, msg):
        fails.append(rule)
        out.append("FAIL %s %s" % (rule, msg))

    raw = open(a.report, "rb").read()
    text = raw.decode("utf-8")
    vm = json.load(open(a.value_map, encoding="utf-8"))
    reg = load_register(a.register)
    out.append("check_section3_b4k.py (D2 r7)")
    for p in (a.report, a.register, a.value_map):
        out.append("sha256 %s %s" % (os.path.relpath(p, ROOT), hashlib.sha256(open(p, "rb").read()).hexdigest()))
    lines = text.split("\n")

    # P
    nb, ne = lines.count(BEGIN), lines.count(END)
    if nb != 1 or ne != 1:
        bad("P", "expected one BEGIN and one END marker, found %d/%d" % (nb, ne))
        return finish(out, fails, a.log)
    bi, ei = lines.index(BEGIN), lines.index(END)
    try:
        s3e, s4b = lines.index(S3_END), lines.index(S4_BEGIN)
    except ValueError:
        s3e = s4b = -1
    if s3e < bi < ei < s4b and lines[bi - 1] == "" and lines[bi - 2] == S3_END:
        ok("P", "block at lines %d-%d, after the Section-3 END marker and before Section 4" % (bi + 1, ei + 1))
    else:
        bad("P", "block not placed between the Section-3 END and Section-4 force BEGIN markers")
    block = lines[bi:ei + 1]

    # S
    rest = lines[:bi] + lines[ei + 2:] if ei + 1 < len(lines) and lines[ei + 1] == "" else lines[:bi] + lines[ei + 1:]
    edited_idx = []
    s_ok = True
    for e in vm["line_edits"]:
        hits = [i for i, l in enumerate(rest) if l == e["new"]]
        if len(hits) != 1:
            bad("S", "edited line for pre-task line %d found %d times (expected once)" % (e["pre_task_line"], len(hits)))
            s_ok = False
            continue
        rest[hits[0]] = e["old"]
    recon = "\n".join(rest).encode("utf-8")
    h = hashlib.sha256(recon).hexdigest()
    if s_ok and h == vm["pre_task_report_sha256"]:
        ok("S", "outside the block and the %d listed lines the file is byte-identical to the pre-task file (sha256 %s)" % (len(vm["line_edits"]), h))
    else:
        bad("S", "reconstructed pre-task sha256 %s != %s (edit outside the allowed regions?)" % (h, vm["pre_task_report_sha256"]))
    edited = [e["new"] for e in vm["line_edits"]]
    edited_old = [e["old"] for e in vm["line_edits"]]

    # unit collection
    defined_unreg = set()
    for l in block:
        m = re.match(r"\| (U3K-[A-Z0-9]+) \|", l)
        if m:
            defined_unreg.add(m.group(1))
    block_units, other = [], []
    for l in block[1:-1]:
        if not l.strip():
            continue
        if is_unit(l):
            block_units.append(l)
        elif l.startswith("#") or l.startswith("*Editorial:*") or re.fullmatch(r"\|(?:-+\|)+", l) or l.startswith("| Layer |") or l.startswith("| U-ID |"):
            other.append(l)
        else:
            bad("L", "unclassified block line: %s" % l[:90])
    edited_units = [l for l in edited if is_unit(l)]
    all_units = block_units + edited_units

    # L
    nl = 0
    for u in all_units:
        labs = LABEL_RX.findall(u)
        if len(labs) != 1 or labs[0] not in KINDS:
            bad("L", "unit needs exactly one classification label, has %s: %s" % (labs, u[:90]))
        elif u.startswith("- ") and not u.startswith("- **[%s]**" % labs[0]):
            bad("L", "bullet does not open with its label: %s" % u[:90])
        else:
            nl += 1
    ok("L", "%d of %d units carry exactly one label (%d block units, %d edited units)" % (nl, len(all_units), len(block_units), len(edited_units)))

    # G
    ng = 0
    for l in block + edited:
        for m in REGCITE_RX.finditer(l):
            t = TAG_RX.fullmatch(m.group(0))
            if not t:
                bad("G", "malformed register citation %s" % m.group(0))
                continue
            rid, kind, status = t.groups()
            r = reg.get(rid)
            if r is None:
                bad("G", "%s not in the register" % rid)
            elif (kind, status) != (r["kind"], r["status"]):
                bad("G", "%s tagged %s; %s, register says %s; %s" % (rid, kind, status, r["kind"], r["status"]))
            else:
                ng += 1
    ok("G", "%d register tags match the register verbatim" % ng)

    # U
    for u in all_units:
        has_tag = bool(TAG_RX.search(u))
        unregs = UNREG_RX.findall(u)
        for x in unregs:
            if x.startswith("U3K-") and x not in defined_unreg:
                bad("U", "unreg citation %s has no row in the block" % x)
        if not has_tag and not any(x in defined_unreg for x in unregs) and not re.match(r"\| U3K-", u):
            bad("U", "unit has no register tag and no U3K row citation: %s" % u[:90])
    ok("U", "%d U3K rows defined" % len(defined_unreg))

    # D
    data_values = set()
    for d in vm.get("data_values", []):
        rows = list(csv.DictReader(open(os.path.join(ROOT, d["file"]), encoding="utf-8")))
        sel = [r for r in rows if r.get(d["key_col"]) == d["key"]]
        if len(sel) != 1 or sel[0].get(d["col"]) != d["value"]:
            bad("D", "%s %s=%s col %s != %s" % (d["file"], d["key_col"], d["key"], d["col"], d["value"]))
        else:
            data_values.add(d["value"])
            ok("D", "%s [%s=%s].%s = %s" % (d["file"], d["key_col"], d["key"], d["col"], d["value"]))
    for c in vm.get("data_counts", []):
        rows = []
        for f in c["files"]:
            rows += list(csv.DictReader(open(os.path.join(ROOT, f), encoding="utf-8")))
        n = sum(1 for r in rows if r.get(c["col"]) == c["equals"])
        if n != c["count"] or len(rows) != c["rows"]:
            bad("D", "count %s==%s over %s: %d of %d rows (expected %d of %d)" % (c["col"], c["equals"], c["files"], n, len(rows), c["count"], c["rows"]))
        else:
            ok("D", "count %s==%s: %d of %d rows" % (c["col"], c["equals"], n, len(rows)))

    # N
    block_ids = set(REGID_RX.findall("\n".join(block)))
    block_pool = set()
    for rid in block_ids:
        if rid in reg:
            block_pool |= set(tokens(reg[rid]["claim"]))

    def pool_for(line):
        p = set()
        for rid in REGID_RX.findall(line):
            if rid in reg:
                p |= set(tokens(reg[rid]["claim"]))
        return p

    ntok = 0
    for l in block[1:-1]:
        if not l.strip() or re.fullmatch(r"\|(?:-+\|)+", l):
            continue
        pool = pool_for(l) | data_values
        if not is_unit(l):
            pool |= block_pool
        for t in tokens(strip_for_numbers(l)):
            ntok += 1
            if t not in pool:
                bad("N", "untraced number %s in: %s" % (t, l[:90]))
    for new, old in zip(edited, edited_old):
        pool = pool_for(new) | data_values
        remaining = tokens(strip_for_numbers(old))
        for t in tokens(strip_for_numbers(new)):
            if t in remaining:
                remaining.remove(t)
                continue
            ntok += 1
            if t not in pool:
                bad("N", "untraced number %s added in edited line: %s" % (t, new[:90]))
    ok("N", "%d number tokens checked against register claim texts and %d value-map data values" % (ntok, len(data_values)))

    # F
    for l in block + edited:
        t = strip_for_phrases(l)
        for rx in vm["forbidden"]:
            m = re.search(rx, t, re.I)
            if m:
                bad("F", "forbidden phrase '%s' in: %s" % (m.group(0), l[:90]))
        for rx in vm["forbidden_unless_negated"]:
            for m in re.finditer(rx, t, re.I):
                if not NEG_RX.search(t[max(0, m.start() - 40):m.start()]):
                    bad("F", "un-negated phrase '%s' in: %s" % (m.group(0), l[:90]))
    ok("F", "%d + %d phrase patterns screened" % (len(vm["forbidden"]), len(vm["forbidden_unless_negated"])))

    # C
    tagged = set(m.group(1) for l in block for m in TAG_RX.finditer(l))
    missing = [i for i in vm["required_tag_ids"] if i not in tagged]
    if missing:
        bad("C", "register entries not cited by tag in the block: %s" % missing)
    else:
        ok("C", "all %d required entries cited by tag" % len(vm["required_tag_ids"]))
    for req in vm["unit_requirements"]:
        cands = [u for u in block_units if "[reg: %s;" % req["tag"] in u]
        if req.get("first_only"):
            cands = cands[:1]
        if not cands:
            bad("C", "no unit cites %s" % req["tag"])
        for u in cands:
            miss = [p for p in req["contains"] if p not in u]
            if miss:
                bad("C", "unit citing %s lacks %s" % (req["tag"], miss))
    for u in block_units:
        if "INDEX-ZERO-PROVEN" in u and "finite-matrix" not in u:
            bad("C", "INDEX-ZERO-PROVEN without the finite-matrix gloss: %s" % u[:90])
    for u in block_units + edited_units:
        if ("[reg: B4K-32;" in u or "B4K-10;" in u) and "counted" not in u:
            bad("C", "unit citing B4K-10/B4K-32 does not say the FAIL stays counted: %s" % u[:90])
    for e, req in zip(vm["line_edits"], vm["edited_line_requirements"]):
        miss = [p for p in req["contains"] if p not in e["new"]]
        bad_p = [p for p in req.get("absent", []) if p in e["new"]]
        if miss or bad_p:
            bad("C", "edited pre-task line %d lacks %s or contains %s" % (e["pre_task_line"], miss, bad_p))
    ok("C", "%d unit requirements, %d edited-line requirements" % (len(vm["unit_requirements"]), len(vm["edited_line_requirements"])))
    for hname in vm["section_headings"]:
        if not any(l.startswith("### ") and hname in l for l in block):
            bad("C", "missing subsection heading containing '%s'" % hname)
    return finish(out, fails, a.log)


def finish(out, fails, log):
    out.append("RESULT %s (%d failing checks; rules: %s)" % ("PASS" if not fails else "FAIL", len(fails), ",".join(sorted(set(fails))) or "-"))
    s = "\n".join(out) + "\n"
    sys.stdout.write(s)
    if log:
        os.makedirs(os.path.dirname(os.path.abspath(log)), exist_ok=True)
        open(log, "w", encoding="utf-8").write(s)
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
