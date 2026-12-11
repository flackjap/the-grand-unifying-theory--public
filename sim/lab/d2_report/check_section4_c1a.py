#!/usr/bin/env python3
"""Read-only checker for the C1a part of Section 4 (lab task D2 r4).

Checks the block between <!-- D2-SECTION-4-C1A-BEGIN --> and
<!-- D2-SECTION-4-C1A-END --> of publication/2026-12/TECHNICAL_REPORT.md
against CLAIMS_REGISTER.md and committed data files (value map
sim/lab/d2_report/value_map_section4_c1a.json). Writes nothing except an
optional log (--log) and an optional reconstructed pre-task copy (--reconstruct),
on which the unchanged checkers check_section4_force.py and check_section3.py
can be run (their S0 rules reject any text after their own end markers by design).

Rules (codes appear in failure messages):
  S0  C1a markers exactly once, after the force end marker, nothing after the
      C1a end marker; exactly one C1a header note; stripping block + note and
      restoring the force note tail gives the pre-task SHA-256 (so Section 3,
      the force block and the outline are byte-identical).
  L1  every statement unit (bullet line or table body row) has exactly one bold
      label, and the label is a valid kind.
  R1  every [reg: ID; KIND; STATUS] matches the register exactly; no malformed
      citation; every unit outside the U-tables cites >= 1 reg or unreg.
  R2  RETRACTED entries only in units saying '(RETRACTED, not asserted)'.
  R3  'reviewed' prose only in units whose citations are all REVIEWED-*;
      'eligible for the article' always preceded by 'not yet'.
  R4  every value-map 'required_ids' entry is cited.
  U1  every cited U4C row exists; every U4C row has a source with a file path
      and a line number or CSV column/row, and eligibility 'not yet eligible
      for the article'; every non-audit U4C row is cited outside the tables.
  L2  no ESTABLISHED label on a unit citing only unreg rows or on a U4C row.
  B2  units (outside the audit table) citing an ID in 'qualifiers' contain each term.
  G1  novelty, evidence/confirmation, 'supports the hypothesis', 'test of
      gravity/gravitational dynamics' tokens need a negation in a window before them.
  G2  in a sentence mentioning the ratio (ratio, 4\\pi C/E, 1.000000), every
      'discriminat*' token needs a negation before it.
  G3  the historical bare-mass formula appears only with 'historical' and 'miss'.
  G4  an N3 sentence exists: 'classical two-field M-FLS model on flat space only'
      and 'neither for nor against the foundational'.
  A1  the audit table has exactly 5 rows with verdict SUPPORTED,
      NEEDS-QUALIFICATION or UNSUPPORTED and a file:line or column source;
      each non-SUPPORTED row says 'Fixed:' and its value-map fix phrase occurs
      in a unit outside the audit table.
  V1  every value-map pattern matches; every match agrees with its source.
  N1  every decimal (mantissa >= 3 significant digits) in a unit, outside code
      spans and citations, lies inside a checked value-map capture.
Exit 0 if no rule fails, 1 otherwise.
"""
import argparse
import csv
import hashlib
import json
import math
import os
import re
import sys

KINDS = ["ESTABLISHED", "MODEL_ASSUMPTION", "DERIVATION", "CONDITIONAL_CONSTRUCTION",
         "NUMERICAL_OBSERVATION", "HYPOTHESIS", "OPEN_QUESTION"]
BEGIN = "<!-- D2-SECTION-4-C1A-BEGIN -->"
END = "<!-- D2-SECTION-4-C1A-END -->"
FEND = "<!-- D2-SECTION-4-FORCE-END -->"
NOTE_RE = re.compile(r"^> \*\*Section 4, C1a virial-identity part, drafted .*UNREVIEWED\.\*\*.*$", re.M)
LABEL_RE = re.compile(r"\*\*\[([A-Za-z_]+)\]\*\*")
REG_RE = re.compile(r"\[reg: ([A-Z0-9]+-\d{2}); ([A-Z_]+); ([A-Z\- ·]+?)\]")
UNREG_RE = re.compile(r"\[unreg: (U4C-\d+)\]")
NEG_RE = re.compile(r"\b(not|no|neither|nor|never|cannot|without|none|unknown whether)\b", re.I)
NUM_RE = re.compile(r"(?<![\w.§])[+\-−]?\d+\.\d+(?:e[+\-−]?\d+)?")
ERR, LOG = [], []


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
        if re.match(r"^\| [A-Z0-9]+-\d{2} \|", line):
            c = cells(line)
            if len(c) >= 6 and c[2] in KINDS and c[0] not in reg:
                reg[c[0]] = {"text": c[1], "kind": c[2], "status": c[5]}
    return reg


def tofloat(s):
    return float(s.replace("−", "-").replace("+", ""))


def half_unit(q):
    q = q.replace("−", "-").lstrip("+-")
    mant, _, ex = q.partition("e")
    dec = len(mant.split(".")[1]) if "." in mant else 0
    return 0.5 * 10 ** (-dec) * (10 ** int(ex) if ex else 1)


def units(block):
    out = []
    for i, line in enumerate(block.split("\n")):
        s = line.strip()
        if s.startswith("- "):
            out.append((i, s))
        elif s.startswith("|") and not re.match(r"^\|[\s\-|]+\|$", s):
            if cells(s)[0] in ("Layer", "U-ID"):
                continue
            out.append((i, s))
    return out


def mask(s):
    for rx in (r"`[^`]*`", REG_RE.pattern, UNREG_RE.pattern):
        s = re.sub(rx, lambda m: " " * len(m.group(0)), s)
    return s


def sentences(s):
    return re.split(r"(?<=[.;:])\s+", s)


def neg_before(sent, pos, width):
    return bool(NEG_RE.search(sent[max(0, pos - width):pos]))


TOKENS = [(re.compile(r"\bnovel(ty)?\b(?! matrix)", re.I), 40, "novelty"),
          (re.compile(r"evidence (for|of)\b|\bconfirm(s|ed|ation)?\b|supports? the (foundational )?hypothesis", re.I), 60, "evidence"),
          (re.compile(r"test of gravit\w*|gravitational dynamics|tests? gravity", re.I), 40, "gravity test")]


def g_checks(where, text):
    for sent in sentences(mask(text)):
        for rx, w, what in TOKENS:
            for m in rx.finditer(sent):
                if not neg_before(sent, m.start(), w):
                    fail("G1", "%s: unnegated %s token %r in %r" % (where, what, m.group(0), sent[:110]))
    for sent in re.split(r"(?<=[.;])\s+", mask(text)):  # G2: colons do not end a sentence
        if re.search(r"ratio|4\\pi C/E|1\.000000", sent):
            for m in re.finditer(r"discriminat\w*", sent, re.I):
                if not neg_before(sent, m.start(), 60):
                    fail("G2", "%s: ratio described as discriminating: %r" % (where, sent[:110]))


def conv(src, root):
    rows = list(csv.DictReader(open(os.path.join(root, src["file"]), encoding="utf-8")))
    out = []
    for om in sorted({r["omega"] for r in rows}):
        r08 = [r for r in rows if r["omega"] == om and float(r["h"]) == 0.08]
        R = r08[0]["R"]
        d = {float(r["h"]): abs(float(r["dev_ratio"])) for r in rows if r["omega"] == om and r["R"] == R}
        out += [d[0.08] / d[0.04], d[0.04] / d[0.02]]
    return min(out) if src["agg"] == "min" else max(out)


def eval_num(src, root):
    path = os.path.join(root, src["file"])
    if src["op"] == "regex":
        return tofloat(re.search(src["regex"], open(path, encoding="utf-8").read()).group(1))
    if src["op"] == "conv":
        return conv(src, root)
    rows = list(csv.DictReader(open(path, encoding="utf-8")))
    for k, v in src.get("where", {}).items():
        rows = [r for r in rows if r.get(k) == v]
    for k, v in src.get("where_prefix", {}).items():
        rows = [r for r in rows if (r.get(k) or "").startswith(v)]
    vals = [tofloat(r[src["col"]]) for r in rows]
    if not vals:
        raise ValueError("no rows")
    agg = src.get("agg", "single")
    if agg == "single":
        if len(vals) != 1:
            raise ValueError("expected one row, got %d" % len(vals))
        v = vals[0]
    else:
        v = {"max": max(vals), "min": min(vals), "absmax": max(map(abs, vals)), "absmin": min(map(abs, vals))}[agg]
    return v + src.get("offset", 0.0)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--report", default="publication/2026-12/TECHNICAL_REPORT.md")
    ap.add_argument("--register", default="publication/2026-12/CLAIMS_REGISTER.md")
    ap.add_argument("--value-map", default="sim/lab/d2_report/value_map_section4_c1a.json")
    ap.add_argument("--root", default=".")
    ap.add_argument("--log", default=None)
    ap.add_argument("--reconstruct", default=None)
    a = ap.parse_args()
    raw = open(a.report, "rb").read()
    text = raw.decode("utf-8")
    regtext = open(a.register, encoding="utf-8").read()
    vm = json.load(open(a.value_map, encoding="utf-8"))
    reg = parse_register(regtext)
    log("check_section4_c1a.py (D2 r4)")
    log("report sha256 %s" % sha(raw))
    log("register sha256 %s (%d entries parsed)" % (sha(regtext.encode("utf-8")), len(reg)))

    # S0
    block = ""
    if text.count(BEGIN) != 1 or text.count(END) != 1:
        fail("S0", "markers: BEGIN x%d, END x%d" % (text.count(BEGIN), text.count(END)))
    else:
        ib, ie = text.index(BEGIN), text.index(END)
        if not (FEND in text and text.index(FEND) < ib < ie):
            fail("S0", "C1a block not after the force end marker, or markers out of order")
        block = text[ib:ie + len(END)]
        if text[ie + len(END):] != "\n":
            fail("S0", "text after the C1a end marker")
        notes = NOTE_RE.findall(text)
        if len(notes) != 1:
            fail("S0", "C1a header notes: %d (expected 1)" % len(notes))
        else:
            new, old = vm["header_restore"]
            st = text.replace("\n" + block + "\n", "", 1).replace(notes[0] + "\n", "", 1)
            if st.count(new) != 1:
                fail("S0", "force header note tail not found exactly once")
            st = st.replace(new, old, 1)
            h = sha(st.encode("utf-8"))
            log("reconstructed pre-task sha256 %s (expected %s)" % (h, vm["pre_task_sha256"]))
            if h != vm["pre_task_sha256"]:
                fail("S0", "stripping the C1a block and note does not give the pre-task file")
            elif a.reconstruct:
                open(a.reconstruct, "w", encoding="utf-8").write(st)
    if not block:
        return finish(a)

    lines = block.split("\n")
    starts, off = [], 0
    for l in lines:
        starts.append(off)
        off += len(l) + 1
    us = units(block)
    log("statement units: %d" % len(us))
    urows, audit_rows = {}, {}
    for ln, s in us:
        c = cells(s) if s.startswith("|") else []
        if c and re.match(r"^U4C-\d+$", c[0]):
            (audit_rows if c[0] in vm["audit_ids"] else urows)[c[0]] = (ln, c)
    for i, l in enumerate(lines):
        for m in re.finditer(r"eligible for the article", l):
            if not l[:m.start()].endswith("not yet "):
                fail("R3", "block line %d: article eligibility asserted" % (i + 1))
        if not l.strip().startswith("|") or l.strip().startswith("| U4C") or True:
            if l.startswith("#") or l.startswith("*Editorial"):
                g_checks("block line %d" % (i + 1), l)
    cited = {}
    cited_outside = set()
    labels_of = {}
    for ln, s in us:
        where = "block line %d" % (ln + 1)
        c = cells(s) if s.startswith("|") else []
        is_urow = bool(c) and c[0] in urows
        is_audit = bool(c) and c[0] in audit_rows
        labs = LABEL_RE.findall(s)
        if len(labs) != 1:
            fail("L1", "%s: %d labels" % (where, len(labs)))
        elif labs[0] not in KINDS:
            fail("L1", "%s: invalid label %s" % (where, labs[0]))
        kind = labs[0] if len(labs) == 1 else ""
        regs = REG_RE.findall(s)
        unregs = UNREG_RE.findall(s)
        if s.count("[reg:") != len(regs):
            fail("R1", "%s: malformed reg citation" % where)
        if s.count("[unreg:") != len(unregs):
            fail("U1", "%s: malformed unreg citation" % where)
        if not is_urow and not regs and not unregs:
            fail("R1", "%s: no register or unreg citation" % where)
        stats = []
        for rid, k, st in regs:
            cited.setdefault(rid, set()).add((k, st))
            if rid not in reg:
                fail("R1", "%s: %s not in register" % (where, rid))
                continue
            if (reg[rid]["kind"], reg[rid]["status"]) != (k, st):
                fail("R1", "%s: %s quoted %s/%s, register %s/%s" % (where, rid, k, st, reg[rid]["kind"], reg[rid]["status"]))
            stats.append(reg[rid]["status"])
            if reg[rid]["status"] == "RETRACTED" and "(RETRACTED, not asserted)" not in s:
                fail("R2", "%s: RETRACTED %s cited without '(RETRACTED, not asserted)'" % (where, rid))
        for u in unregs:
            if u not in urows and u not in audit_rows:
                fail("U1", "%s: unreg %s has no U4C row" % (where, u))
            if not is_urow and not is_audit:
                cited_outside.add(u)
                labels_of.setdefault(u, set()).add(kind)
        body = mask(s)
        if re.search(r"\breviewed\b", body, re.I) and (not stats or any(not x.startswith("REVIEWED") for x in stats)):
            fail("R3", "%s: 'reviewed' in a unit citing a non-reviewed entry or only unreg rows" % where)
        if kind == "ESTABLISHED" and (is_urow or (unregs and not regs)):
            fail("L2", "%s: ESTABLISHED on an unregistered statement" % where)
        if not is_audit:
            for rid, terms in vm["qualifiers"].items():
                if any(r == rid for r, _, _ in regs):
                    for t in terms:
                        if t not in s:
                            fail("B2", "%s: %s cited without the qualifier %r" % (where, rid, t))
        g_checks(where, s)
        if "2\\alpha_b\\hat I_{f^2}/\\hat E)" in s and not ("historical" in s and "miss" in s):
            fail("G3", "%s: historical bare-mass formula not marked as historical and deficient" % where)
    for rid in vm["required_ids"]:
        if rid not in cited:
            fail("R4", "required register ID %s not cited" % rid)
    for uid, (ln, c) in list(urows.items()) + list(audit_rows.items()):
        src = c[2] if len(c) > 2 else ""
        if not (re.search(r"`[\w./\-]+\.(md|csv|txt|py|cpp)", src) and re.search(r":\d+|\bcols?\b|\brows?\b", src)):
            fail("U1", "%s: source lacks a file path with a line or CSV column/row" % uid)
        if c[-1] != "not yet eligible for the article":
            fail("U1", "%s: eligibility is %r" % (uid, c[-1]))
    for uid in urows:
        if uid not in cited_outside:
            fail("U1", "%s: U4C row not cited by any statement unit" % uid)
        rl = LABEL_RE.findall(urows[uid][1][1])
        if uid in labels_of and rl and rl[0] not in labels_of[uid]:
            fail("U1", "%s: row label %s differs from every citing unit's label %s" % (uid, rl[0], sorted(labels_of[uid])))
    # A1
    if sorted(audit_rows) != sorted(vm["audit_ids"]) or len(audit_rows) != 5:
        fail("A1", "audit rows %s, expected %s" % (sorted(audit_rows), vm["audit_ids"]))
    nonaudit = "\n".join(s for ln, s in us if not (s.startswith("|") and cells(s)[0] in audit_rows))
    for uid, (ln, c) in audit_rows.items():
        v = c[3] if len(c) > 3 else ""
        m = re.match(r"(SUPPORTED|NEEDS-QUALIFICATION|UNSUPPORTED)\b", v)
        if not m:
            fail("A1", "%s: verdict missing" % uid)
            continue
        if not re.search(r"`[\w./\-]+\.(md|csv)`?(:\d+|\s*\((cols?|rows?)|\s+rows?)", c[2]) and not re.search(r":\d+", c[2]):
            fail("A1", "%s: no file:line or column source" % uid)
        if m.group(1) != "SUPPORTED":
            if "Fixed:" not in v:
                fail("A1", "%s: %s without 'Fixed:'" % (uid, m.group(1)))
            fx = vm["audit_fixes"].get(uid)
            if not fx or fx not in nonaudit:
                fail("A1", "%s: fix phrase not found in the block outside the audit table" % uid)
    if not any("classical two-field M-FLS model on flat space only" in s and "neither for nor against the foundational" in s for _, s in us):
        fail("G4", "N3 scope sentence missing")

    # V1 / N1
    covered = []
    files = set()
    for e in vm["values"]:
        ms = list(re.finditer(e["pattern"], block))
        if not ms:
            fail("V1", "%s: pattern not found" % e["id"])
            continue
        src = e["source"]
        for m in ms:
            g = next(i for i in range(1, m.re.groups + 1) if m.group(i) is not None)
            q, sp = m.group(g), m.span(g)
            covered.append(sp)
            if src["op"] == "register":
                lit = src.get("ctx", "{}").replace("{}", q.split("e")[0] if src.get("strip_exp") else q)
                if lit not in reg.get(src["id"], {"text": ""})["text"]:
                    fail("V1", "%s: %r not in register text of %s" % (e["id"], lit, src["id"]))
                continue
            if src["op"] == "file_literal":
                files.add(src["file"])
                lit = src.get("ctx", "{}").replace("{}", q)
                if lit not in open(os.path.join(a.root, src["file"]), encoding="utf-8").read():
                    fail("V1", "%s: %r not in %s" % (e["id"], lit, src["file"]))
                continue
            try:
                files.add(src["file"])
                d = eval_num(src, a.root)
            except Exception as ex:  # noqa
                fail("V1", "%s: source error %s" % (e["id"], ex))
                continue
            qv = tofloat(q)
            ok = d <= qv if e.get("mode") == "upper" else abs(d - qv) <= half_unit(q) * (1 + 1e-9)
            if not ok:
                fail("V1", "%s: quoted %s, source %.10g" % (e["id"], q, d))
        log("V1 %-28s x%d" % (e["id"], len(ms)))
    for ln, s in us:
        t = mask(lines[ln])
        for m in NUM_RE.finditer(t):
            mant = m.group(0).lstrip("+-−").split("e")[0].replace(".", "").lstrip("0")
            if len(mant) < 3:
                continue
            p0, p1 = starts[ln] + m.start(), starts[ln] + m.end()
            sign = 1 if m.group(0)[0] in "+-−" else 0
            if not any(s0 <= p0 + sign and p1 <= s1 for s0, s1 in covered) and not any(s0 <= p0 and p1 <= s1 for s0, s1 in covered):
                fail("N1", "block line %d: number %s not held by the value map" % (ln + 1, m.group(0)))
    for f in sorted(files):
        log("data %s sha256 %s" % (f, sha(open(os.path.join(a.root, f), "rb").read())))
    return finish(a)


def finish(a):
    log("RESULT: %s" % ("FAIL (%d failures; rules %s)" % (len(ERR), ",".join(sorted({r for r, _ in ERR}))) if ERR else "PASS (0 failures)"))
    out = "\n".join(LOG) + "\n"
    sys.stdout.write(out)
    if a.log:
        open(a.log, "w", encoding="utf-8").write(out)
    return 1 if ERR else 0


if __name__ == "__main__":
    sys.exit(main())
