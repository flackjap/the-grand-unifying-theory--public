#!/usr/bin/env python3
"""Read-only checker for the D2 r6 correction of the Section-4 force block and Section 7.

It runs the unchanged D2 r3 checker (check_section4_force.py) on the force block with
value_map_section4_force_r6.json, and the unchanged D2 r5 checker (check_section7.py)
on Section 7 with its own value map, in process, and keeps every failure except:
  - S0 of both (pre-task hashes of earlier tasks; replaced by S0R6 below);
  - U2 of the r3 checker (its premise, "stage 2b is not in the register", is obsolete
    since D1 r4; replaced by the stricter U2R6);
  - N1/N2 failures for a number that lies in a unit changed by r6 and passes NT6
    (NT6 is stricter: it checks every number of any digit count, see below).
New rules:
  S0R6  outside (header note line of Section 4 force part, force block, Section 7.2,
        and the Section-7 table rows listed in 's7_edit_rows') the report is
        byte-identical to the pre-task file: masked SHA-256 equals the value map's.
  U2R6  every non-OPEN_QUESTION unit in the force block that mentions the two-centre
        condition or stage 2b/2c/2d cites a register entry B6D-13 ... B6D-37 or a U4 row.
  F1    every unit (force block, Section 7) citing B6D-16 or B6D-17 contains 'finite-box'.
  F2    every sentence containing BOUND-FAILS or BOUNDARY-SENSITIVE contains 'finite-box'
        or lies in a unit that says 'finite-box results'; no sentence says the X3 bound
        fails/holds in the (joint) limit without a negation; no re-introduced
        'origin-centred only' B6C-12 qualifier (patterns in value map 'forbidden').
  F3    required citations (value map 'r6_required') present with verbatim tags;
        B6D-31 units contain 'UNDECIDED' or 'undecided', B6D-32 units 'BC-CONSISTENT-LIMIT'
        or 'consistent'.
  F4    the B6C-12 proposed-wording unit contains each phrase of 'b6c12_phrases'.
  F5    no 'not in the register' text in the force block; no citation of a retired U4 row.
  NT6   in every unit changed by r6 (line SHA-256 not among the pre-task unit hashes),
        every number (any digit count) and verdict token outside code spans and
        citations is either a standalone literal of the claim text of a register
        entry named in that unit (tag or bare ID), or lies inside a checked value-map
        capture of the r3 engine (which traces it to a committed data file).
Revision 1 (review findings R-01, R-03), all applied to every unit of the force block and Section 7:
  F2    widened: the limit pattern LIMIT_RX also matches fail/failed/hold/violated/persists/
        exceeded, a window of up to 60 (verb before) or 90 (verb after) characters, and
        decimal points inside the window ('1.9%' no longer ends it).
  F6    a sentence presenting a condition or outcome as correct/true/selected/preferred
        (SELECT_RX) must contain a negation (NEG_RX).
  F7    a sentence combining force-law/gravity/Newtonian/foundational/Dynamic-Space wording
        (BEAR_RX) with an affirming verb (AFFIRM_RX: supports, establishes, shows, implies,
        evidence, bears on, ...) must contain a negation.
  F8    a prose unit citing B6D-17 by tag, and an audit row citing B6D-17 with a 'D2 r6'
        clause, state the B6D-17 register-note restriction: '$X_3$ at $R_0=24$ only',
        B6D-36, and 'other $R_0$ were not tested'.
Exit 0 if no rule fails, 1 otherwise.
"""
import argparse
import contextlib
import hashlib
import importlib
import io
import json
import os
import re
import sys

sys.dont_write_bytecode = True  # importing the earlier checkers must not write __pycache__ into the repository
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
F4 = importlib.import_module("check_section4_force")
S7 = importlib.import_module("check_section7")

BEGIN = F4.BEGIN
END = F4.END
B7, E7 = "<!-- D2-SECTION-7-BEGIN -->", "<!-- D2-SECTION-7-END -->"
NOTE_PREFIX = "> **Section 4, two-body scalar-force part, drafted"
ID_RE = re.compile(r"\b([A-Z0-9]{2,4}-\d{2})\b")
TOK_RE = re.compile(r"(?<![\w.\-{^\\§/])[+\-−]?\d+(?:\.\d+)?(?!\w)")
VERD_RE = re.compile(r"(?<![\w-])(BOUND-HOLDS|BOUND-FAILS|BOUNDARY-SENSITIVE|BC-CONSISTENT-LIMIT|NOT-EXTRAPOLABLE|"
                     r"UNDECIDED|EXCEEDED|HOLDS|SENSITIVE|REDUCED|SUPPORTED|NOT-SUPPORTED|PASS|FAIL|IDENTICAL)(?![\w-])")
ERR, LOG = [], []
# r6 revision 1 (review R-03). A "sentence character" may be a period only when a digit follows
# (so 1.9% does not end the window).
_SC = r"(?:[^.;]|\.(?=\d))"
_VERB = r"\b(?:fail(?:s|ed)?|hold(?:s)?|violated|persists?|exceeded|BOUND-FAILS|BOUND-HOLDS)\b"
_LIM = r"\bin the (?:joint )?(?:\$?\(L,h\)\$? )?limit\b"
LIMIT_RX = re.compile(r"(?i)" + _VERB + _SC + r"{0,60}" + _LIM + "|" + _LIM + _SC + r"{0,90}" + _VERB)
SELECT_RX = re.compile(r"(?i)\b(?:correct|true outcome|true value|is selected|preferred|physically (?:right|realistic|preferred))\b")
BEAR_RX = re.compile(r"(?i)\b(?:force law|gravitational|gravity|Newtonian|foundational|Dynamic-Space)\b")
NEG_RX = re.compile(r"(?i)\b(?:not|neither|nor|no|never|cannot|without|nothing|none)\b")
AFFIRM_RX = re.compile(r"(?i)\b(?:supports?|supporting|establish(?:es|ed)?|shows?|shown|demonstrat\w*|confirm\w*|impl(?:y|ies)|evidence|bears? on|reproduc\w*|is a (?:continuum )?force law|yields?|predicts?)\b")


def log(s=""):
    LOG.append(s)


def fail(rule, msg):
    ERR.append((rule, msg))
    log("FAIL %s: %s" % (rule, msg))


def sha(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def masked(text, vm):
    """Pre/post-comparable text: edited regions replaced by fixed placeholders."""
    lines = text.split("\n")
    out, k = [], 0
    in72 = False
    while k < len(lines):
        l = lines[k]
        if l.startswith(NOTE_PREFIX):
            out.append("<NOTE4F>")
        elif l == BEGIN:
            while lines[k] != END:
                k += 1
            out.append("<FORCE>")
        elif l.startswith("### 7.2 "):
            in72 = True
            out.append("<S72>")
        elif in72 and l.startswith("### 7.3 "):
            in72 = False
            out.append(l)
        elif in72:
            pass
        elif l.startswith("| U7-") and l.split("|")[1].strip() in vm["s7_edit_rows"]:
            out.append("<ROW %s>" % l.split("|")[1].strip())
        else:
            out.append(l)
        k += 1
    return "\n".join(out)


def run_inner(mod, argv):
    """Run an unchanged checker's main() in process; return its failure list."""
    mod.ERR.clear()
    mod.LOG.clear()
    old = sys.argv
    sys.argv = [mod.__file__] + argv
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            mod.main()
    finally:
        sys.argv = old
    return list(mod.ERR)


def block_of(text, b, e):
    return text[text.index(b):text.index(e) + len(e)]


def unit_lines(block):
    return [(i, s) for i, s in F4.units(block)]


def mask_code_cites(s):
    for rx in (r"`[^`]*`", F4.REG_RE.pattern, F4.UNREG_RE.pattern, r"\[unreg: U7-\d+\]"):
        s = re.sub(rx, lambda m: " " * len(m.group(0)), s)
    return s


def standalone_in(tok, text):
    t = tok.replace("−", "-").lstrip("+")
    alts = {t, t.lstrip("-"), t.replace("-", "−")}
    for a in alts:
        if re.search(r"(?<![\d.])" + re.escape(a) + r"(?![\d])(?!\.\d)", text):
            return True
    return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--report", default="publication/2026-12/TECHNICAL_REPORT.md")
    ap.add_argument("--register", default="publication/2026-12/CLAIMS_REGISTER.md")
    ap.add_argument("--value-map", default="sim/lab/d2_report/value_map_section4_force_r6.json")
    ap.add_argument("--pretask", default=None, help="optional pre-task report: recompute its masked hash and unit hashes")
    ap.add_argument("--log", default=None)
    a = ap.parse_args()
    text = open(a.report, encoding="utf-8").read()
    regtext = open(a.register, encoding="utf-8").read()
    vm = json.load(open(a.value_map, encoding="utf-8"))
    reg = F4.parse_register(regtext)
    log("check_section4_force_r6.py (D2 r6)")
    log("report %s sha256 %s" % (a.report, sha(text)))
    log("register %s sha256 %s" % (a.register, sha(regtext)))
    log("value map %s sha256 %s" % (a.value_map, sha(open(a.value_map, encoding="utf-8").read())))

    if a.pretask:
        pt = open(a.pretask, encoding="utf-8").read()
        log("pretask sha256 %s (value map %s)" % (sha(pt), vm["pre_task_report_sha256"]))
        if sha(pt) != vm["pre_task_report_sha256"]:
            fail("S0R6", "supplied pre-task file is not the recorded pre-task report")
        if sha(masked(pt, vm)) != vm["pre_task_masked_sha256"]:
            fail("S0R6", "recorded masked hash does not match the supplied pre-task file")
    # S0R6
    if text.count(BEGIN) != 1 or text.count(END) != 1 or text.count(B7) != 1 or text.count(E7) != 1:
        fail("S0R6", "markers not unique")
        return finish(a)
    nnote = sum(1 for l in text.split("\n") if l.startswith(NOTE_PREFIX))
    if nnote != 1:
        fail("S0R6", "force header note lines: %d" % nnote)
    h = sha(masked(text, vm))
    log("S0R6 masked sha256 %s (pre-task %s)" % (h, vm["pre_task_masked_sha256"]))
    if h != vm["pre_task_masked_sha256"]:
        fail("S0R6", "text outside the edited regions differs from the pre-task report")

    # inner checkers
    inner4 = run_inner(F4, ["--report", a.report, "--register", a.register, "--value-map", a.value_map])
    inner7 = run_inner(S7, ["--report", a.report, "--register", a.register])
    fblock = block_of(text, BEGIN, END)
    s7block = block_of(text, B7, E7)
    pre_hashes = set(vm["pre_task_unit_sha256"])
    changed = {}
    for name, blk in (("force", fblock), ("s7", s7block)):
        for i, s in unit_lines(blk):
            if sha(s) not in pre_hashes:
                changed[(name, i)] = s
    log("units changed by r6: force %d, s7 %d" % (sum(1 for k in changed if k[0] == "force"),
                                                  sum(1 for k in changed if k[0] == "s7")))
    # value-map captures of the r3 engine (covered spans), recomputed for NT6
    covered = []
    for e in json.load(open(a.value_map, encoding="utf-8"))["values"]:
        for m in re.finditer(e["pattern"], fblock):
            for g in range(1, (m.re.groups or 0) + 1):
                if m.group(g) is not None:
                    covered.append(m.span(g))
    nt_ok = set()
    nt_fail = 0
    for (name, i), s in sorted(changed.items()):
        blk = fblock if name == "force" else s7block
        lines = blk.split("\n")
        start = sum(len(x) + 1 for x in lines[:i])
        ids = set(ID_RE.findall(s))
        srcs = " ".join(reg[x]["text"] for x in ids if x in reg)
        body = mask_code_cites(lines[i])
        if body.startswith("|"):
            # in table rows only the statement and outcome/verdict cells are prose
            bars = [k for k, ch in enumerate(body) if ch == "|"]
            keep = {1, 3}
            b2 = list(body)
            for k in range(len(bars) - 1):
                if k not in keep:
                    for q in range(bars[k], bars[k + 1]):
                        b2[q] = " "
            body = "".join(b2)
        for rx, what in ((TOK_RE, "number"), (VERD_RE, "verdict token")):
            for m in rx.finditer(body):
                tok = m.group(0)
                p0, p1 = start + m.start(), start + m.end()
                inspan = name == "force" and any(s0 <= p0 + (1 if tok[0] in "+-−" else 0) and p1 <= s1 for s0, s1 in covered)
                if standalone_in(tok, srcs) if what == "number" else (tok in srcs):
                    nt_ok.add((name, i, tok))
                elif inspan:
                    nt_ok.add((name, i, tok))
                else:
                    nt_fail += 1
                    fail("NT6", "%s line %d: %s %s is neither a literal of a register entry named in the unit (%s) nor a checked data-file capture"
                         % (name, i + 1, what, tok, ",".join(sorted(ids)) or "none"))
    log("NT6 tokens traced: %d" % len(nt_ok))

    def superseded(rule, msg, blkname):
        if rule == "S0" or (rule == "U2" and blkname == "force"):
            return True
        if rule in ("N1", "N2"):
            m = re.search(r"block line (\d+): number (\S+)", msg)
            if m:
                key = (blkname, int(m.group(1)) - 1, m.group(2))
                return key in nt_ok
        if rule == "V1" and blkname == "force" and "pattern not found" in msg:
            return False
        return False
    for blkname, errs in (("force", inner4), ("s7", inner7)):
        kept = [(r, m) for r, m in errs if not superseded(r, m, blkname)]
        log("inner %s checker: %d failures, %d superseded by r6 rules, %d kept"
            % ("D2 r3 force" if blkname == "force" else "D2 r5 section7", len(errs), len(errs) - len(kept), len(kept)))
        bd = {}
        for r, m in errs:
            if (r, m) not in kept:
                bd[r] = bd.get(r, 0) + 1
        log("  superseded by rule: %s" % ", ".join("%s %d" % (r, n) for r, n in sorted(bd.items())))
        for r, m in kept:
            fail("INNER-" + r, "%s: %s" % (blkname, m))

    # U2R6, F1..F5 over the force block and Section 7
    retired = set(vm["retired_unreg"])
    for name, blk in (("force", fblock), ("s7", s7block)):
        for i, s in unit_lines(blk):
            where = "%s line %d" % (name, i + 1)
            regs = F4.REG_RE.findall(s)
            rids = {r for r, _, _ in regs}
            body = F4.strip_cites(s)
            labels = F4.LABEL_RE.findall(s)
            kind = labels[0] if labels else ""
            if name == "force" and kind != "OPEN_QUESTION" and re.search(r"two-centre|stage[ -]2[bcd]", body, re.I):
                okc = any(re.match(r"B6D-(1[3-9]|2\d|3[0-7])$", r) for r in rids) or F4.UNREG_RE.search(s)
                is_tab = s.startswith("|") and (F4.cells(s)[0] in ("Boundary conditions",) or re.match(r"^U4-\d+$", F4.cells(s)[0]))
                if not okc and not is_tab:
                    fail("U2R6", "%s: two-centre/stage-2b/2c/2d statement without a B6D-13 … B6D-37 or U4 citation" % where)
            if rids & {"B6D-16", "B6D-17"} and "finite-box" not in body:
                fail("F1", "%s: B6D-16/B6D-17 cited without the finite-box qualification" % where)
            for sent in F4.sentences(body):
                if re.search(r"BOUND-FAILS|BOUNDARY-SENSITIVE", sent) and "finite-box" not in sent and "finite-box result" not in body:
                    fail("F2", "%s: BOUND-FAILS/BOUNDARY-SENSITIVE without the finite-box qualification: %r" % (where, sent[:100]))
                for m in re.finditer(LIMIT_RX, sent):
                    cl = sent[:m.start()]
                    win = re.split(r"[,;:]", cl)[-1] + sent[m.start():m.end()]  # same clause, before and including the match
                    if not re.search(r"\b(not|neither|nor|no|whether|undecided)\b", win, re.I):
                        fail("F2", "%s: X3 bound asserted to fail or hold in the limit: %r" % (where, sent[:120]))
                # r6 revision 1 (review R-03): condition selection and force-law/gravity/hypothesis wording
                if re.search(SELECT_RX, sent) and not re.search(NEG_RX, sent):
                    fail("F6", "%s: an exterior condition (or outcome) presented as correct/true/selected without a negation: %r" % (where, sent[:120]))
                if re.search(BEAR_RX, sent) and re.search(AFFIRM_RX, sent) and not re.search(NEG_RX, sent):
                    fail("F7", "%s: force-law/gravity/hypothesis wording without a negation: %r" % (where, sent[:120]))
            # r6 revision 1 (review R-01): units citing B6D-17 by tag state the B6D-17 register-note restriction
            if "B6D-17" in rids and not s.startswith("|"):
                if not ("$X_3$ at $R_0=24$ only" in body and "B6D-36" in s and "other $R_0$ were not tested" in body):
                    fail("F8", "%s: B6D-17 cited without the restriction of its register note (X3 at R0=24 only; B6D-36; other R0 not tested)" % where)
            if "B6D-17" in rids and s.startswith("|") and "D2 r6" in s:
                if not ("$X_3$ at $R_0=24$ only" in s and "B6D-36" in s and "other $R_0$ were not tested" in s):
                    fail("F8", "%s: audit row citing B6D-17 has a D2 r6 clause without the B6D-17 register-note restriction" % where)
            for pat in vm["forbidden"]:
                if re.search(pat, s):
                    fail("F2", "%s: forbidden superseded wording %r" % (where, pat))
            if "B6D-31" in rids and not re.search(r"UNDECIDED|undecided", body):
                fail("F3", "%s: B6D-31 cited without UNDECIDED" % where)
            if "B6D-32" in rids and not re.search(r"BC-CONSISTENT-LIMIT|consistent", body):
                fail("F3", "%s: B6D-32 cited without BC-CONSISTENT-LIMIT/consistent" % where)
            if name == "force" and "Proposed wording" in s:
                for ph in vm["b6c12_phrases"]:
                    if ph not in s:
                        fail("F4", "%s: B6C-12 wording lacks %r" % (where, ph))
            for u in F4.UNREG_RE.findall(s):
                if u in retired:
                    fail("F5", "%s: retired unreg row %s cited" % (where, u))
    if "not in the register" in fblock:
        fail("F5", "force block still says 'not in the register'")
    allregs = {}
    for blk in (fblock, s7block):
        for rid, k, st in F4.REG_RE.findall(blk):
            allregs.setdefault(rid, set()).add((k, st))
    for rid in vm["r6_required"]:
        if rid not in allregs:
            fail("F3", "required register ID %s not cited" % rid)
        elif allregs[rid] != {(reg[rid]["kind"], reg[rid]["status"])}:
            fail("F3", "%s cited as %s, register %s/%s" % (rid, sorted(allregs[rid]), reg[rid]["kind"], reg[rid]["status"]))
        else:
            log("ok  F3 %s; %s; %s" % (rid, reg[rid]["kind"], reg[rid]["status"]))
    return finish(a)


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
