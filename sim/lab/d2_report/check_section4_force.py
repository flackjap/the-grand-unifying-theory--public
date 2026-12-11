#!/usr/bin/env python3
"""Read-only checker for the two-body scalar-force part of Section 4 (lab task D2 r3).

Checks the block between <!-- D2-SECTION-4-FORCE-BEGIN --> and
<!-- D2-SECTION-4-FORCE-END --> of publication/2026-12/TECHNICAL_REPORT.md
against CLAIMS_REGISTER.md and against committed data files (value map
sim/lab/d2_report/value_map_section4_force.json). It writes nothing except an
optional log (--log) and an optional reconstructed pre-task copy (--reconstruct).

Rules (codes appear in failure messages):
  S0  markers exactly once, block after the Section 3 end marker, exactly one
      header note line; stripping block + note gives the pre-task SHA-256.
  P1  the C1a editorial placeholder line is present.
  L1  every statement unit (bullet line or table row in the block) carries
      exactly one bold label, and that label is a valid kind.
  R1  every [reg: ID; KIND; STATUS] exists in the register with that exact
      kind and status; no malformed [reg: ...] citation.
  R2  RETRACTED entries appear only in units saying '(RETRACTED, not asserted)'.
  R3  no unit citing an UNREVIEWED entry or only unreg rows uses 'reviewed';
      no unit calls itself article-eligible.
  R4  every ID in value map 'required_ids' is cited in the block with its kind
      and status (covers B6-01 ... B6-04 and B6D-04 ... B6D-06 etc.).
  U1  every cited unreg row exists in the U4 tables; every U4 table row has a
      source with a file path and a line number or CSV column/row, and the
      eligibility 'not yet eligible for the article'.
  U2  a non-OPEN_QUESTION unit that mentions the two-centre condition or stage
      2b cites at least one unreg U4 row.
  B1  every unit citing B6C-12 or B6D-04 names the 'origin-centred' condition.
  G1  no sentence presents light bending, Shapiro, perihelion, the tensor
      coupling/sector or spin-two as derived; no sentence asserts a continuum
      force law, gravitational dynamics, evidence for/against the hypothesis,
      or a 'correct'/'true' exterior condition without a negation.
  V1  every value-map pattern matches the block at least once, and every match
      agrees with the value recomputed from its source.
  N1  every decimal number with >= 3 significant digits in a statement unit
      lies inside some value-map match.
  N2  in stage-2b units (units citing a value-map 'stage2b_ids' row, those U4
      table rows, and the audit rows U4-21 ... U4-27; statement and outcome
      cells only, code spans and citations masked) every number, including
      integers and low-digit numbers such as 1%, 1.9% and R0=24, and every
      verdict token (EXCEEDED, BOUND-FAILS, HOLDS, ...) lies inside a checked
      value-map capture.
  L2  no unit whose only citations are unreg rows carries ESTABLISHED.
  L3  every U4 table row's label equals the label of at least one citing unit.
  B2  every unit citing an ID in value-map 'qualifiers' contains each listed
      qualifier term (and each term occurs in its stated source).
  G1 uses a negation window anchored to the offending token (same clause,
     up to 40 characters before it), not a whole-sentence negation test.
  R3 also applies to editorial lines: 'eligible for the article' must be
     preceded by 'not yet' everywhere in the block.
  V1 source ops (r1): csv / regex / register as before; 'register_ctx' (the
     quoted literal inside a context template must occur in the register
     text); 'csv_match' (the row selected by captured key columns must exist,
     and captured numbers/strings must equal its columns); 'csv_set' (the set
     of captured strings equals the set of a column over the selected rows,
     and captured constants equal the column on every selected row).
Exit 0 if no rule fails, 1 otherwise.
"""
import argparse
import csv
import hashlib
import json
import os
import re
import sys

KINDS = ["ESTABLISHED", "MODEL_ASSUMPTION", "DERIVATION", "CONDITIONAL_CONSTRUCTION",
         "NUMERICAL_OBSERVATION", "HYPOTHESIS", "OPEN_QUESTION"]
BEGIN = "<!-- D2-SECTION-4-FORCE-BEGIN -->"
END = "<!-- D2-SECTION-4-FORCE-END -->"
END3 = "<!-- D2-SECTION-3-END -->"
NOTE_RE = re.compile(r"^> \*\*Section 4, two-body scalar-force part, drafted .*UNREVIEWED\.\*\*.*$", re.M)
LABEL_RE = re.compile(r"\*\*\[([A-Za-z_]+)\]\*\*")
REG_RE = re.compile(r"\[reg: ([A-Z0-9]+-\d{2}); ([A-Z_]+); ([A-Z\- ·]+?)\]")
REG_LOOSE_RE = re.compile(r"\[reg:")
UNREG_RE = re.compile(r"\[unreg: (U4-\d+)\]")
UNREG_LOOSE_RE = re.compile(r"\[unreg:")
NEG_RE = re.compile(r"\b(not|no|neither|nor|never|cannot|without|none|nothing)\b", re.I)
NUM_RE = re.compile(r"(?<![\w.])[+\-−]?\d+\.\d+")
ERR = []
LOG = []


def log(s=""):
    LOG.append(s)


def fail(rule, msg):
    ERR.append((rule, msg))
    log("FAIL %s: %s" % (rule, msg))


def sha(b):
    return hashlib.sha256(b).hexdigest()


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def parse_register(text):
    reg = {}
    for line in text.split("\n"):
        m = re.match(r"^\| ([A-Z0-9]+-\d{2}) \|", line)
        if not m:
            continue
        c = cells(line)
        if len(c) >= 6 and c[2] in KINDS + [""] and c[0] not in reg:
            reg[c[0]] = {"text": c[1], "kind": c[2], "status": c[5]}
    return reg


def tofloat(s):
    return float(s.replace("−", "-").replace("+", "").replace(",", ""))


def half_unit(q):
    q = q.replace("−", "-").lstrip("+-")
    return 0.5 * 10 ** (-(len(q.split(".")[1]))) if "." in q else 0.5


def eval_source(src, root, reg, files_read):
    op = src["op"]
    if op == "register":
        return None  # literal check handled by caller
    path = os.path.join(root, src["file"])
    files_read.add(src["file"])
    if op == "regex":
        txt = open(path, encoding="utf-8").read()
        found = re.findall(src["pattern"], txt)
        return tofloat(found[src.get("index", 0)])
    rows = list(csv.DictReader(open(path, encoding="utf-8")))
    for k, v in src.get("where", {}).items():
        rows = [r for r in rows if r.get(k) == v]
    for k, vs in src.get("where_in", {}).items():
        rows = [r for r in rows if r.get(k) in vs]
    agg = src.get("agg", "single")
    if agg == "count":
        return float(len(rows))
    vals = []
    for r in rows:
        x = r[src["col"]]
        if "extract" in src:
            x = re.search(src["extract"], x).group(1)
        vals.append(tofloat(x))
    if not vals:
        raise ValueError("no rows for %s" % json.dumps(src))
    sc, off = src.get("scale", 1.0), src.get("offset", 0.0)
    if agg == "single":
        if len(vals) != 1:
            raise ValueError("expected one row, got %d for %s" % (len(vals), json.dumps(src)))
        v = vals[0]
    elif agg == "max":
        v = max(vals)
    elif agg == "min":
        v = min(vals)
    elif agg == "absmax":
        v = max(abs(x) for x in vals)
    else:
        raise ValueError("unknown agg %s" % agg)
    return v * sc + off


def gsel(m, e):
    """Selected capture: 'group' n, or (group 0) the first capture group that matched."""
    g = e.get("group", 0)
    if g == 0:
        g = next(i for i in range(1, (m.re.groups or 0) + 1) if m.group(i) is not None)
    return m.group(g), m.span(g)


def units(block):
    """Statement units: bullet lines and table body rows; returns (lineno, text)."""
    out = []
    for i, line in enumerate(block.split("\n")):
        s = line.strip()
        if s.startswith("- "):
            out.append((i, s))
        elif s.startswith("|") and not re.match(r"^\|[\s\-|]+\|$", s):
            c = cells(s)
            if c and c[0] in ("Layer", "U-ID"):
                continue
            out.append((i, s))
    return out


def strip_cites(s):
    return UNREG_RE.sub("", REG_RE.sub("", s))


def sentences(s):
    return re.split(r"(?<=[.;:])\s+", s)


GR_RE = re.compile(r"light[ -]bending|shapiro|perihelion|tensor[ -](coupling|sector)|spin-two|\bGR\b", re.I)
DERIV_RE = re.compile(r"\bderived\b|\bderives\b|follows from M-FLS|emerges? from|\bis a result of M-FLS", re.I)
OVER_RE = re.compile(r"continuum force law|gravitational dynamics|evidence (for|against)|supports? the (foundational )?hypothesis"
                     r"|\bremoves? (the )?(box )?drift", re.I)


def negated_before(sent, pos, width):
    """Negation word within 'width' characters before pos (token-anchored window)."""
    return bool(NEG_RE.search(sent[max(0, pos - width):pos]))


def g1_sentence(where, sent):
    sent = re.sub(r"`[^`]*`", "``", sent)  # code spans (file paths, grid names) are not prose
    if GR_RE.search(sent):
        for m in DERIV_RE.finditer(sent):
            if not negated_before(sent, m.start(), 40):
                fail("G1", "%s: imposed/prescribed result presented as derived: %r" % (where, sent[:120]))
                break
    for m in OVER_RE.finditer(sent):
        if not negated_before(sent, m.start(), 60):
            fail("G1", "%s: scope overstatement: %r" % (where, sent[:120]))
            break
    mc = re.search(r"\b(correct|true|physical)\b[^.]{0,40}\bcondition\b|\bcondition\b[^.]{0,40}\b(is|as) (the )?(correct|true|physical)\b", sent, re.I)
    if mc and not NEG_RE.search(sent[max(0, mc.start() - 40):mc.end()]):
        fail("G1", "%s: an exterior condition designated correct: %r" % (where, sent[:120]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--report", default="publication/2026-12/TECHNICAL_REPORT.md")
    ap.add_argument("--register", default="publication/2026-12/CLAIMS_REGISTER.md")
    ap.add_argument("--value-map", default="sim/lab/d2_report/value_map_section4_force.json")
    ap.add_argument("--root", default=".")
    ap.add_argument("--log", default=None)
    ap.add_argument("--reconstruct", default=None, help="write the block-stripped copy here")
    a = ap.parse_args()
    raw = open(a.report, "rb").read()
    text = raw.decode("utf-8")
    regtext = open(a.register, encoding="utf-8").read()
    vm = json.load(open(a.value_map, encoding="utf-8"))
    reg = parse_register(regtext)
    files_read = set()
    log("check_section4_force.py (D2 r3)")
    log("report %s sha256 %s" % (a.report, sha(raw)))
    log("register %s sha256 %s" % (a.register, sha(regtext.encode("utf-8"))))
    log("value map %s sha256 %s" % (a.value_map, sha(open(a.value_map, "rb").read())))

    # S0
    nb, ne = text.count(BEGIN), text.count(END)
    notes = NOTE_RE.findall(text)
    block = ""
    if nb != 1 or ne != 1:
        fail("S0", "markers: BEGIN x%d, END x%d" % (nb, ne))
    else:
        ib, ie = text.index(BEGIN), text.index(END)
        if not (text.find(END3) != -1 and text.index(END3) < ib < ie):
            fail("S0", "block not after the Section 3 end marker or markers out of order")
        block = text[ib:ie + len(END)]
        if len(notes) != 1:
            fail("S0", "header note lines: %d (expected 1)" % len(notes))
        else:
            stripped = text.replace(notes[0] + "\n", "", 1)
            stripped = stripped.replace("\n" + block + "\n", "", 1)
            h = sha(stripped.encode("utf-8"))
            log("reconstructed pre-task copy sha256 %s (expected %s)" % (h, vm["pre_task_sha256"]))
            if h != vm["pre_task_sha256"]:
                fail("S0", "stripping block and note does not give the pre-task file")
            if a.reconstruct:
                open(a.reconstruct, "w", encoding="utf-8").write(stripped)
    if not block:
        return finish(a)
    if "C1a virial-identity part of Section 4 will be drafted by a separate task" not in block:
        fail("P1", "C1a placeholder line missing")

    us = units(block)
    log("statement units: %d" % len(us))
    unreg_rows = {}
    for ln, s in us:
        c = cells(s) if s.startswith("|") else []
        if c and re.match(r"^U4-\d+$", c[0]):
            unreg_rows[c[0]] = c
    cited_ids = {}
    unit_labels = {}
    for i, l in enumerate(block.split("\n")):
        if re.search(r"eligible for the article", l):
            for m in re.finditer(r"eligible for the article", l):
                if not l[:m.start()].endswith("not yet "):
                    fail("R3", "block line %d: article eligibility asserted" % (i + 1))
        if re.search(r"article-eligible", l):
            fail("R3", "block line %d: 'article-eligible'" % (i + 1))
    for ln, s in us:
        where = "block line %d" % (ln + 1)
        labels = LABEL_RE.findall(s)
        if len(labels) != 1:
            fail("L1", "%s: %d labels" % (where, len(labels)))
        elif labels[0] not in KINDS:
            fail("L1", "%s: invalid label %s" % (where, labels[0]))
        kind_u = labels[0] if labels else ""
        regs = REG_RE.findall(s)
        if len(REG_LOOSE_RE.findall(s)) != len(regs):
            fail("R1", "%s: malformed reg citation" % where)
        if len(UNREG_LOOSE_RE.findall(s)) != len(UNREG_RE.findall(s)):
            fail("U1", "%s: malformed unreg citation" % where)
        statuses = []
        for rid, k, st in regs:
            cited_ids.setdefault(rid, set()).add((k, st))
            if rid not in reg:
                fail("R1", "%s: %s not in register" % (where, rid))
                continue
            if reg[rid]["kind"] != k or reg[rid]["status"] != st:
                fail("R1", "%s: %s quoted %s/%s, register %s/%s" % (where, rid, k, st, reg[rid]["kind"], reg[rid]["status"]))
            statuses.append(reg[rid]["status"])
            if reg[rid]["status"] == "RETRACTED" and "(RETRACTED, not asserted)" not in s:
                fail("R2", "%s: RETRACTED %s cited without '(RETRACTED, not asserted)'" % (where, rid))
        unregs = UNREG_RE.findall(s)
        for u in unregs:
            if u not in unreg_rows:
                fail("U1", "%s: unreg %s has no U4 table row" % (where, u))
        body = strip_cites(s)
        only_unreg = not regs
        if re.search(r"\breviewed\b", body, re.I) and (only_unreg or any(x.startswith("UNREVIEWED") for x in statuses)):
            fail("R3", "%s: 'reviewed' in a unit citing UNREVIEWED or only unreg" % where)
        if re.search(r"(?<!not yet )eligible for the article|article-eligible", body) and not re.search(r"not yet eligible for the article", body):
            fail("R3", "%s: unit claims article eligibility" % where)
        is_urow = s.startswith("|") and re.match(r"^U4-\d+$", cells(s)[0] or "")
        if kind_u != "OPEN_QUESTION" and not is_urow and re.search(r"two-centre|stage[ -]2b", body, re.I) and not unregs:
            if not (s.startswith("|") and cells(s)[0] in ("Boundary conditions",)):
                fail("U2", "%s: two-centre/stage-2b statement without an unreg U4 citation" % where)
        if any(rid in ("B6C-12", "B6D-04") for rid, _, _ in regs) and "origin-centred" not in body:
            fail("B1", "%s: B6C-12/B6D-04 cited without the origin-centred qualification" % where)
        if regs == [] and unregs and kind_u == "ESTABLISHED":
            fail("L2", "%s: ESTABLISHED label on a unit citing only unreg rows" % where)
        for rid, terms in vm.get("qualifiers", {}).items():
            if any(r == rid for r, _, _ in regs):
                for t in terms["terms"]:
                    if t not in body:
                        fail("B2", "%s: %s cited without the qualifier %r" % (where, rid, t))
        if kind_u != "OPEN_QUESTION":
            for sent in sentences(body):
                g1_sentence(where, sent)
        for uid in unregs:
            unit_labels.setdefault(uid, set()).add(kind_u)
    for uid, c in unreg_rows.items():
        src = c[2] if len(c) > 2 else ""
        if not (re.search(r"`[\w./\-]+\.(md|csv|txt)", src) and re.search(r":\d+|\bcols?\b|\brows?\b", src)):
            fail("U1", "%s: source lacks a file path with line or CSV column/row" % uid)
        if c[-1] != "not yet eligible for the article":
            fail("U1", "%s: eligibility is %r" % (uid, c[-1]))
        rl = LABEL_RE.findall(c[1]) if len(c) > 1 else []
        if uid in unit_labels and rl and rl[0] not in unit_labels[uid]:
            fail("L3", "%s: row label %s differs from every citing unit's label %s" % (uid, rl[0], sorted(unit_labels[uid])))
        if rl and rl[0] == "ESTABLISHED":
            fail("L2", "%s: an unregistered U4 row labelled ESTABLISHED" % uid)
    for rid in vm["required_ids"]:
        if rid not in cited_ids:
            fail("R4", "required register ID %s not cited" % rid)

    # V1 / N1
    unit_spans = []
    off = 0
    lines = block.split("\n")
    starts = []
    for l in lines:
        starts.append(off)
        off += len(l) + 1
    unit_lines = {ln for ln, _ in us}
    covered = []
    for e in vm["values"]:
        ms = list(re.finditer(e["pattern"], block))
        if not ms:
            fail("V1", "%s: pattern not found" % e["id"])
            continue
        if e["source"]["op"] in ("csv_match", "csv_set", "register_ctx", "file_ctx"):
            v1_structured(e, ms, a.root, reg, files_read, covered)
            continue
        if e["source"]["op"] == "register":
            ent = reg.get(e["source"]["id"], {"text": ""})
            for m in ms:
                q, sp = gsel(m, e)
                covered.append(sp)
                if q not in ent["text"]:
                    fail("V1", "%s: %r not in register text of %s" % (e["id"], q, e["source"]["id"]))
            log("ok  %-34s register %s literal" % (e["id"], e["source"]["id"]))
            continue
        try:
            d = eval_source(e["source"], a.root, reg, files_read)
        except Exception as ex:  # noqa
            fail("V1", "%s: source error %s" % (e["id"], ex))
            continue
        for m in ms:
            q, sp = gsel(m, e)
            covered.append(sp)
            qv = tofloat(q)
            mode = e.get("mode", "round")
            ok = (qv == d) if mode == "eq" else (abs(d - qv) <= half_unit(q) + 1e-12)
            if not ok:
                fail("V1", "%s: quoted %s, source %.10g (%s)" % (e["id"], q, d, mode))
        log("ok  %-34s quoted %-9s source %.10g x%d" % (e["id"], gsel(ms[0], e)[0], d, len(ms)))
    for ln in sorted(unit_lines):
        for m in NUM_RE.finditer(lines[ln]):
            digits = m.group(0).lstrip("+-−").replace(".", "").lstrip("0")
            if len(digits) < 3:
                continue
            p0 = starts[ln] + m.start()
            p1 = starts[ln] + m.end()
            sign = 1 if m.group(0)[0] in "+-−" else 0
            if not any(s0 <= p0 + sign and p1 <= s1 for s0, s1 in covered):
                fail("N1", "block line %d: number %s not held by the value map" % (ln + 1, m.group(0)))
    n2_check(block, lines, starts, us, vm, covered)
    for f in sorted(files_read):
        log("data %s sha256 %s" % (f, sha(open(os.path.join(a.root, f), "rb").read())))
    return finish(a)


def _rows(src, root, files_read):
    files_read.add(src["file"])
    rows = list(csv.DictReader(open(os.path.join(root, src["file"]), encoding="utf-8")))
    for k, v in src.get("where", {}).items():
        rows = [r for r in rows if r.get(k) == v]
    for k, vs in src.get("where_in", {}).items():
        rows = [r for r in rows if r.get(k) in vs]
    return rows


def v1_structured(e, ms, root, reg, files_read, covered):
    """V1 for ops register_ctx, csv_match and csv_set (r1). Every checked capture is added to 'covered'."""
    src = e["source"]
    op = src["op"]
    nbad = len(ERR)
    if op == "register_ctx":
        ent = reg.get(src["id"], {"text": ""})
        for m in ms:
            for g, ctx in src["checks"]:
                covered.append(m.span(g))
                if ctx.replace("{}", m.group(g)) not in ent["text"]:
                    fail("V1", "%s: %r not in register text of %s" % (e["id"], ctx.replace("{}", m.group(g)), src["id"]))
        if len(ERR) == nbad:
            log("ok  %-34s register %s context x%d" % (e["id"], src["id"], len(ms)))
        return
    if op == "file_ctx":
        files_read.add(src["file"])
        txt = open(os.path.join(root, src["file"]), encoding="utf-8").read()
        for m in ms:
            for g, tmpl in src["checks"]:
                gs = g if isinstance(g, list) else [g]
                for x in gs:
                    covered.append(m.span(x))
                rx = tmpl % tuple(re.escape(m.group(x).replace("−", "-")) for x in gs)
                if not re.search(rx, txt):
                    fail("V1", "%s: %r not found in %s" % (e["id"], rx, src["file"]))
        if len(ERR) == nbad:
            log("ok  %-34s file_ctx %s x%d" % (e["id"], src["file"], len(ms)))
        return
    try:
        rows = _rows(src, root, files_read)
    except Exception as ex:  # noqa
        fail("V1", "%s: source error %s" % (e["id"], ex))
        return
    sc = src.get("scale", 1.0)
    for m in ms:
        if op == "csv_match":
            sel = rows
            if "pick" in src:
                how, col = src["pick"].split(":")
                f = (lambda r: abs(tofloat(r[col]))) if how == "argabsmax" else (lambda r: tofloat(r[col]))
                sel = [max(sel, key=f)] if sel else []
            for col, g in src.get("key_groups", {}).items():
                covered.append(m.span(g))
                sel = [r for r in sel if r.get(col) == m.group(g)]
            if len(sel) != 1:
                fail("V1", "%s: %d source rows match %r" % (e["id"], len(sel), m.group(0)[:80]))
                continue
            r = sel[0]
            for g, col in src.get("num_groups", {}).items():
                q = m.group(int(g))
                covered.append(m.span(int(g)))
                rv = re.search(src["extract"], r[col]).group(1) if "extract" in src else r[col]
                if abs(tofloat(rv) * sc - tofloat(q)) > half_unit(q) + 1e-12:
                    fail("V1", "%s: quoted %s, source %s=%s" % (e["id"], q, col, r[col]))
            for g, col in src.get("str_groups", {}).items():
                covered.append(m.span(int(g)))
                if m.group(int(g)) != r[col]:
                    fail("V1", "%s: quoted %r, source %s=%r" % (e["id"], m.group(int(g)), col, r[col]))
        else:  # csv_set
            if not rows:
                fail("V1", "%s: no source rows" % e["id"])
                continue
            for col, gs in src.get("set_groups", {}).items():
                for g in gs:
                    covered.append(m.span(g))
                got = {m.group(g) for g in gs}
                if got != {r[col] for r in rows}:
                    fail("V1", "%s: quoted set %s, source %s set %s" % (e["id"], sorted(got), col, sorted({r[col] for r in rows})))
            for col, gs in src.get("const_groups", {}).items():
                for g in gs:
                    covered.append(m.span(g))
                    bad = sorted({r[col] for r in rows if r[col] != m.group(g)})
                    if bad:
                        fail("V1", "%s: quoted %s=%r, source rows have %s" % (e["id"], col, m.group(g), bad))
            for g in src.get("count_groups", []):
                covered.append(m.span(g))
                if int(m.group(g)) != len(rows):
                    fail("V1", "%s: quoted count %s, source count %d" % (e["id"], m.group(g), len(rows)))
            for g, val in src.get("literal_groups", {}).items():
                # a literal that must equal a fixed value of the selected rows' column (e.g. a threshold)
                covered.append(m.span(int(g)))
                col = val
                vals = {tofloat(r[col]) for r in rows}
                if vals != {tofloat(m.group(int(g)))}:
                    fail("V1", "%s: quoted %s, source %s values %s" % (e["id"], m.group(int(g)), col, sorted(vals)))
    if len(ERR) == nbad:
        log("ok  %-34s %s %s x%d" % (e["id"], op, src["file"], len(ms)))


NUM2_RE = re.compile(r"(?<![\w.\-{^\\§/])[+\-−]?\d+(?:\.\d+)?(?!\w)")
VERD_RE = re.compile(r"(?<![\w-])(BOUND-HOLDS|BOUND-FAILS|BOUNDARY-SENSITIVE|EXCEEDED|HOLDS|SENSITIVE|REDUCED|INCREASED|"
                     r"UNCHANGED|SUPPORTED|NOT-SUPPORTED|PASS|FAIL|IDENTICAL)(?![\w-])")


def _mask_line(line, keep_cells):
    """Blank (same length) everything except the kept table cells, code spans and citations."""
    out = list(line)
    if line.strip().startswith("|"):
        bars = [i for i, ch in enumerate(line) if ch == "|"]
        for k in range(len(bars) - 1):
            if k not in keep_cells:
                for i in range(bars[k], bars[k + 1]):
                    out[i] = " "
    t = "".join(out)
    for rx in (r"`[^`]*`", REG_RE.pattern, UNREG_RE.pattern):
        t = re.sub(rx, lambda m: " " * len(m.group(0)), t)
    return t


def n2_check(block, lines, starts, us, vm, covered):
    """N2: every number (any digit count) and verdict token in a stage-2b unit lies in a checked value-map capture."""
    s2 = set(vm.get("stage2b_ids", []))
    audit = set(vm.get("audit_ids", []))
    n_units = 0
    for ln, s in us:
        c = cells(s) if s.startswith("|") else []
        rid = c[0] if c else ""
        if rid in s2:
            keep = {1}
        elif rid in audit:
            keep = {1, 3}
        elif not c and set(UNREG_RE.findall(s)) & s2:
            keep = set()
        else:
            continue
        n_units += 1
        t = _mask_line(lines[ln], keep)
        for rx, what in ((NUM2_RE, "number"), (VERD_RE, "verdict token")):
            for m in rx.finditer(t):
                p0, p1 = starts[ln] + m.start(), starts[ln] + m.end()
                sign = 1 if m.group(0)[0] in "+-−" else 0
                if not any(s0 <= p0 + sign and p1 <= s1 for s0, s1 in covered) and \
                        not any(s0 <= p0 and p1 <= s1 for s0, s1 in covered):
                    fail("N2", "block line %d: %s %s in a stage-2b unit not held by the value map" % (ln + 1, what, m.group(0)))
    log("N2 stage-2b units checked: %d" % n_units)


def finish(a):
    if ERR:
        log("RESULT: FAIL (%d failures; rules %s)" % (len(ERR), ",".join(sorted({r for r, _ in ERR}))))
    else:
        log("RESULT: PASS (0 failures)")
    out = "\n".join(LOG) + "\n"
    sys.stdout.write(out)
    if a.log:
        os.makedirs(os.path.dirname(a.log), exist_ok=True)
        open(a.log, "w", encoding="utf-8").write(out)
    return 1 if ERR else 0


if __name__ == "__main__":
    sys.exit(main())
