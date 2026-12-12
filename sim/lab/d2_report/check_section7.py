#!/usr/bin/env python3
"""Read-only checker for Section 7 (negative results and their scope; lab task D2 r5).

Checks the block between <!-- D2-SECTION-7-BEGIN --> and <!-- D2-SECTION-7-END -->
of publication/2026-12/TECHNICAL_REPORT.md against CLAIMS_REGISTER.md and the
value map sim/lab/d2_report/value_map_section7.json. Writes nothing except an
optional log (--log) and an optional reconstructed pre-task copy (--reconstruct),
on which the unchanged checkers check_section4_c1a.py, check_section4_force.py
and check_section3.py can be chained (their S0 rules reject text after their own
end markers by design). Helper functions are imported from check_section4_c1a.py.

Rules (codes appear in failure messages):
  S0  Section-7 markers exactly once, after the C1a end marker, nothing after the
      Section-7 end marker; exactly one Section-7 header note; stripping block and
      note gives the pre-task SHA-256 (so Sections 3 and 4, the outline and the
      other header notes are byte-identical).
  L1  every statement unit (bullet line or table body row) has exactly one bold
      label, and the label is a valid kind.
  R1  every [reg: ID; KIND; STATUS] matches the register exactly; no malformed
      citation; every unit outside the U7 table cites >= 1 reg or unreg.
  R2  RETRACTED entries only in units saying '(RETRACTED, not asserted)'.
  R3  'reviewed' prose only in units whose citations are all REVIEWED-*;
      'eligible for the article' always preceded by 'not yet'.
  R4  every value-map 'required_ids' entry is cited; C1: every coverage item
      (a)-(g) has its heading and cites all of its ids.
  U1  every cited U7 row exists; every U7 row has a source with a file path and a
      line number or 'row(s)', and eligibility 'not yet eligible for the article';
      every non-audit U7 row is cited outside the tables.
  L2  no ESTABLISHED label on a unit citing only unreg rows or on a U7 row.
  B2  units (outside the audit table) citing an ID in 'qualifiers' contain each term.
  G1  novelty / evidence / confirmation / 'supports the hypothesis' tokens need a
      negation in a window before them.
  G5  no generalization: every sentence that names the foundational hypothesis
      ('foundational', 'Dynamic-Space', 'excitation of space', 'space itself'),
      'other model classes', 'all/any/every model', or uses refute/falsify/disprove/
      rule out/exclude/contradict/undermine/invalidate/count against together with
      'hypothesis', contains a scoping negation ('neither for nor against',
      'not a statement about', 'not generalized', 'says nothing about', 'does not
      bear on', 'not evidence for/against'); a bare 'not' elsewhere is not enough.
  A2  every register ID of a kind other than OPEN_QUESTION that is cited in a unit
      containing 'Negative result', or in a unit of §7.6, is cited in some row of
      the strongest-claims audit (§7.12).
  G4  N3 sentence: 'classical two-field M-FLS model on flat space',
      'not generalized to other model classes' and 'neither for nor against the
      foundational Dynamic-Space Hypothesis' in one unit.
  O1  operational failures: every unit of the operational-failures subsection says
      'not evidence for or against any claim' and cites no register entry; any
      other unit mentioning a timeout, rate limit or rejection must say 'not evidence'.
  A1  the audit table has exactly the value-map audit rows; each verdict is ROBUST,
      NEEDS-QUALIFICATION or POSSIBLE-ARTEFACT; NEEDS-QUALIFICATION rows say
      'Fixed:' and their value-map fix phrase occurs outside the audit table;
      POSSIBLE-ARTEFACT rows say 'Dependence:' and cite an OPEN_QUESTION entry;
      every value-map 'negative_results' ID is cited in some audit row.
  V1  every value-map literal occurs in the block and in its source (register text
      of the named entry, or the named file).
  N1  every decimal (mantissa >= 3 significant digits) in a unit, outside code
      spans and citations, lies inside a value-map literal occurrence.
Exit 0 if no rule fails, 1 otherwise.
"""
import argparse
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check_section4_c1a import (KINDS, LABEL_RE, NEG_RE, NUM_RE, REG_RE, cells, mask,  # noqa: E402
                                parse_register, sha, units)

BEGIN = "<!-- D2-SECTION-7-BEGIN -->"
END = "<!-- D2-SECTION-7-END -->"
PREV_END = "<!-- D2-SECTION-4-C1A-END -->"
NOTE_RE = re.compile(r"^> \*\*Section 7, negative results and their scope .*UNREVIEWED\.\*\*$", re.M)
UNREG_RE = re.compile(r"\[unreg: (U7-\d+)\]")
OPS_HEAD = "### 7.9 Operational failures"
IMPOSED_HEAD = "### 7.6 "
ERR, LOG = [], []


def log(s=""):
    LOG.append(s)


def fail(rule, msg):
    ERR.append((rule, msg))
    log("FAIL %s: %s" % (rule, msg))


def sentences(s):
    return re.split(r"(?<=[.;])\s+", s)


def neg_before(sent, pos, width):
    return bool(NEG_RE.search(sent[max(0, pos - width):pos]))


TOKENS = [(re.compile(r"\bnovel(ty)?\b", re.I), 40, "novelty"),
          (re.compile(r"evidence (for|of|against)\b|\bconfirm(s|ed|ation)?\b|supports? the (foundational )?hypothesis", re.I), 60, "evidence"),
          (re.compile(r"test of gravit\w*|tests? gravity", re.I), 40, "gravity test")]
GEN = re.compile(r"foundational|Dynamic-Space|other model classes|\ball models?\b|\bany model\b|\bevery model\b"
                 r"|excitation of space|of space itself|excitations? of the vacuum", re.I)
REFUTE = re.compile(r"refut\w*|falsif\w*|disprov\w*|rules? out|ruled out|exclud\w*|contradict\w*|undermin\w*"
                    r"|invalidat\w*|count(s|ed)? against", re.I)
# G5 (r1): a bare negation word anywhere in the sentence is not enough; the sentence must
# carry one of these scoping phrases, which put the negation on the hypothesis phrase itself.
SCOPED_NEG = re.compile(r"neither for nor against|not a statement about|none is a statement about|"
                        r"is not generali[sz]ed|are not generali[sz]ed|not generali[sz]ed to|"
                        r"(says|implies|establishes|excludes) nothing about|does not bear on|do not bear on|"
                        r"not evidence (for|against)", re.I)
OPS = re.compile(r"timed? ?out|timeouts?|rate.limit|rejected|rejection", re.I)


def g_checks(where, text):
    for sent in sentences(mask(text)):
        for rx, w, what in TOKENS:
            for m in rx.finditer(sent):
                if not neg_before(sent, m.start(), w):
                    fail("G1", "%s: unnegated %s token %r in %r" % (where, what, m.group(0), sent[:110]))
        gen = GEN.search(sent) or (REFUTE.search(sent) and re.search(r"hypothes", sent, re.I))
        if gen and not SCOPED_NEG.search(sent):
            fail("G5", "%s: generalization without a scoping negation: %r" % (where, sent[:120]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--report", default="publication/2026-12/TECHNICAL_REPORT.md")
    ap.add_argument("--register", default="publication/2026-12/CLAIMS_REGISTER.md")
    ap.add_argument("--value-map", default="sim/lab/d2_report/value_map_section7.json")
    ap.add_argument("--root", default=".")
    ap.add_argument("--log", default=None)
    ap.add_argument("--reconstruct", default=None)
    a = ap.parse_args()
    raw = open(a.report, "rb").read()
    text = raw.decode("utf-8")
    regtext = open(a.register, encoding="utf-8").read()
    vm = json.load(open(a.value_map, encoding="utf-8"))
    reg = parse_register(regtext)
    log("check_section7.py (D2 r5)")
    log("report sha256 %s" % sha(raw))
    log("register sha256 %s (%d entries parsed)" % (sha(regtext.encode("utf-8")), len(reg)))

    block = ""
    if text.count(BEGIN) != 1 or text.count(END) != 1:
        fail("S0", "markers: BEGIN x%d, END x%d" % (text.count(BEGIN), text.count(END)))
    else:
        ib, ie = text.index(BEGIN), text.index(END)
        if not (PREV_END in text and text.index(PREV_END) < ib < ie):
            fail("S0", "Section-7 block not after the C1a end marker, or markers out of order")
        block = text[ib:ie + len(END)]
        if text[ie + len(END):] != "\n":
            fail("S0", "text after the Section-7 end marker")
        notes = NOTE_RE.findall(text)
        if len(notes) != 1:
            fail("S0", "Section-7 header notes: %d (expected 1)" % len(notes))
        else:
            st = text.replace("\n" + block + "\n", "", 1).replace(notes[0] + "\n", "", 1)
            h = sha(st.encode("utf-8"))
            log("reconstructed pre-task sha256 %s (expected %s)" % (h, vm["pre_task_sha256"]))
            if h != vm["pre_task_sha256"]:
                fail("S0", "stripping the Section-7 block and note does not give the pre-task file")
            elif a.reconstruct:
                open(a.reconstruct, "w", encoding="utf-8").write(st)
    if not block:
        return finish(a)

    lines = block.split("\n")
    starts, off = [], 0
    for l in lines:
        starts.append(off)
        off += len(l) + 1
    ops_lines, imposed_lines = set(), set()
    in_ops = in_imp = False
    for i, l in enumerate(lines):
        if l.startswith("### "):
            in_ops = l.startswith(OPS_HEAD)
            in_imp = l.startswith(IMPOSED_HEAD)
        elif in_ops:
            ops_lines.add(i)
        elif in_imp:
            imposed_lines.add(i)
    us = units(block)
    log("statement units: %d" % len(us))
    urows, audit_rows = {}, {}
    for ln, s in us:
        c = cells(s) if s.startswith("|") else []
        if c and re.match(r"^U7-\d+$", c[0]):
            (audit_rows if c[0] in vm["audit_ids"] else urows)[c[0]] = (ln, c)
    for i, l in enumerate(lines):
        for m in re.finditer(r"eligible for the article", l):
            if not l[:m.start()].endswith("not yet "):
                fail("R3", "block line %d: article eligibility asserted" % (i + 1))
        if l.startswith("#") or l.startswith("*Editorial"):
            g_checks("block line %d" % (i + 1), l)
    cited, cited_outside, labels_of = {}, set(), {}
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
                fail("U1", "%s: unreg %s has no U7 row" % (where, u))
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
        # O1
        if ln in ops_lines:
            if "not evidence for or against any claim" not in s:
                fail("O1", "%s: operational-failure unit lacks 'not evidence for or against any claim'" % where)
            if regs:
                fail("O1", "%s: operational-failure unit cites a register entry" % where)
        elif not is_urow and OPS.search(mask(s)) and "not evidence" not in s:
            fail("O1", "%s: timeout/rejection mentioned outside the operational subsection without 'not evidence'" % where)
    if not any(ln in ops_lines for ln, _ in us):
        fail("O1", "operational-failures subsection missing or empty")
    for rid in vm["required_ids"]:
        if rid not in cited:
            fail("R4", "required register ID %s not cited" % rid)
    for item, spec in vm["coverage"].items():
        if not re.search(r"^### 7\.\d+ " + re.escape(item) + " ", block, re.M):
            fail("R4", "coverage item %s: heading missing" % item)
        for rid in spec:
            if rid not in cited:
                fail("R4", "coverage item %s: %s not cited" % (item, rid))
    for uid, (ln, c) in list(urows.items()) + list(audit_rows.items()):
        src = c[2] if len(c) > 2 else ""
        if not (re.search(r"`[\w./\-]+\.(md|csv|txt|py|json)", src) and re.search(r":\d+|\brows?\b", src)):
            fail("U1", "%s: source lacks a file path with a line number or row" % uid)
        if c[-1] != "not yet eligible for the article":
            fail("U1", "%s: eligibility is %r" % (uid, c[-1]))
        if LABEL_RE.findall(c[1] if len(c) > 1 else "") == ["ESTABLISHED"]:
            fail("L2", "%s: ESTABLISHED on a U7 row" % uid)
    for uid in urows:
        if uid not in cited_outside:
            fail("U1", "%s: U7 row not cited by any statement unit" % uid)
        rl = LABEL_RE.findall(urows[uid][1][1])
        if uid in labels_of and rl and rl[0] not in labels_of[uid]:
            fail("U1", "%s: row label %s differs from every citing unit's label %s" % (uid, rl[0], sorted(labels_of[uid])))
    # A1
    if sorted(audit_rows) != sorted(vm["audit_ids"]):
        fail("A1", "audit rows %s, expected %s" % (sorted(audit_rows), vm["audit_ids"]))
    nonaudit = "\n".join(s for ln, s in us if not (s.startswith("|") and cells(s)[0] in audit_rows))
    audited = set()
    for uid, (ln, c) in audit_rows.items():
        audited |= {r for r, _, _ in REG_RE.findall(c[1])}
        v = c[3] if len(c) > 3 else ""
        m = re.match(r"(ROBUST|NEEDS-QUALIFICATION|POSSIBLE-ARTEFACT)\b", v)
        if not m:
            fail("A1", "%s: verdict missing" % uid)
            continue
        if m.group(1) == "NEEDS-QUALIFICATION":
            if "Fixed:" not in v:
                fail("A1", "%s: NEEDS-QUALIFICATION without 'Fixed:'" % uid)
            fx = vm["audit_fixes"].get(uid)
            if not fx or fx not in nonaudit:
                fail("A1", "%s: fix phrase not found in the block outside the audit table" % uid)
        if m.group(1) == "POSSIBLE-ARTEFACT":
            if "Dependence:" not in v:
                fail("A1", "%s: POSSIBLE-ARTEFACT without 'Dependence:'" % uid)
            if not any(k == "OPEN_QUESTION" for _, k, _ in REG_RE.findall(v)):
                fail("A1", "%s: POSSIBLE-ARTEFACT without an OPEN_QUESTION citation" % uid)
    for rid in vm["negative_results"]:
        if rid not in audited:
            fail("A1", "negative result %s has no audit row" % rid)
    # A2: every negative-result unit (outside the tables) is audited, independently of the value map
    n_neg = 0
    for ln, s in us:
        if s.startswith("|"):
            continue
        if "Negative result" in s or ln in imposed_lines:
            n_neg += 1
            for rid, k, _ in REG_RE.findall(s):
                if k != "OPEN_QUESTION" and rid not in audited:
                    fail("A2", "block line %d: %s cited in a negative-result unit but not in the audit table" % (ln + 1, rid))
    log("A2 negative-result units checked: %d; register IDs in audit rows: %d" % (n_neg, len(audited)))
    if not any("classical two-field M-FLS model on flat space" in s and "not generalized to other model classes" in s
               and "neither for nor against the foundational Dynamic-Space Hypothesis" in s for _, s in us):
        fail("G4", "N3 scope sentence missing")
    # V1 / N1
    covered = []
    for e in vm["values"]:
        lit = e["literal"]
        occ = [m.span() for m in re.finditer(re.escape(lit), block)]
        if not occ:
            fail("V1", "%s: literal %r not in the block" % (e["id"], lit))
            continue
        covered += occ
        if "register" in e:
            if lit not in reg.get(e["register"], {"text": ""})["text"]:
                fail("V1", "%s: %r not in register text of %s" % (e["id"], lit, e["register"]))
        else:
            if lit not in open(os.path.join(a.root, e["file"]), encoding="utf-8").read():
                fail("V1", "%s: %r not in %s" % (e["id"], lit, e["file"]))
        log("V1 %-26s x%d" % (e["id"], len(occ)))
    for ln, s in us:
        t = mask(lines[ln])
        for m in NUM_RE.finditer(t):
            mant = m.group(0).lstrip("+-−").split("e")[0].replace(".", "").lstrip("0")
            if len(mant) < 3:
                continue
            p0, p1 = starts[ln] + m.start(), starts[ln] + m.end()
            if not any(s0 <= p0 + 1 and p1 <= s1 for s0, s1 in covered):
                fail("N1", "block line %d: number %s not held by the value map" % (ln + 1, m.group(0)))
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
