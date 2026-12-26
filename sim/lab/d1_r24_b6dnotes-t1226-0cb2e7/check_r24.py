#!/usr/bin/env python3
"""D1 r24 (t1226-0cb2e7): task checker, PREREG §4 rules K1-K9 plus amendment-1 rules K4b, K10-K14, on a register with the r24 block appended.

    python3 -I sim/lab/d1_r24_b6dnotes-t1226-0cb2e7/check_r24.py --pre PRE --root ROOT [--log P]
    python3 -I sim/lab/d1_r24_b6dnotes-t1226-0cb2e7/check_r24.py --pre PRE --baseline OUT.csv   (writes K2 baseline)

Stdlib only; read-only. The log has no absolute path or timestamp, so two runs on the same input are byte-identical.
Exit 0 and 'RESULT: PASS' only if K1-K9 (PREREG §4) and K4b, K10-K14 (PREREG_AMENDMENT_1 A3) hold. Each problem line starts with its rule ID.
"""
import argparse, csv, hashlib, io, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parents[2] / "data/lab/d1_r24_b6dnotes-t1226-0cb2e7"
REG = "publication/2026-12/CLAIMS_REGISTER.md"
TR = "publication/2026-12/TECHNICAL_REPORT.md"
PRE_SHA = "ed82b8e32eaa6aa9269484e0df1cce256655b15f3c69f545d165a549f31d7184"
PRE_N = 1530
S7_SHA = "b5926f46660323c5d2833cb3a2aa1ee7eeaed650e99511b63b516f90617cf344"
BASE_SHA = None  # filled from status_baseline.sha256 (written once, before any edit)
KINDS = {"ESTABLISHED", "MODEL_ASSUMPTION", "DERIVATION", "CONDITIONAL_CONSTRUCTION", "NUMERICAL_OBSERVATION", "HYPOTHESIS",
         "OPEN_QUESTION", "RETRACTED"}
TITLE = "**Per-entry notes, r24: B6d seven-cell algebraic-error certificate state (qualifications of existing entries)**"
HEAD = ["| Item | Line qualified | Entries | Note |", "|---|---|---|---|"]
REQ = ["seven cells only", "P1 (", "S1 (", "S2 (", "S3 (", "S4 (", "C1 (", "C2 (", "BOUND-BELOW-MARGIN",
       "A4, the uncertified `1e-10` F allowance", "for C2 also the inherited uncertified `1e-10` F allowance",
       "tolerance-proxy check not available", "NOT-CERTIFIED", "neither confirmed nor contradicted",
       "for every other B6d solve the algebraic error is not bounded", "stays not covered (`2/12`)",
       "no bound on discretisation, box, continuum or joint-limit error", "UNDECIDED (B6D-31)"]
COUNT = re.compile(r"\b(one|two|three|four|five|six|eight|nine|ten|\d+) (finite-grid )?(certified )?cells\b", re.I)
CELL = re.compile(r"\b(P1|S[1-4]|C[1-3])\b|third MODERATE")
POS = re.compile(r"(?<![A-Za-z-])(certified|certifies|covered|bounded)\b")
NEG = re.compile(r"\b(not|no|un|non|never|neither|nor)\b[^.;]{0,12}$|NOT-$|un$", re.I)
VERD = re.compile(r"\b(confirmed|refuted|contradicted|validated)\b", re.I)
LIMIT = [re.compile(x, re.I) for x in (r"(?<!no )\bbound(s|ed)? (on )?(the )?(discreti[sz]ation|box|continuum|joint-limit)",
                                         r"\b(continuum|joint)[- ]limit (is|holds|is decided|is bounded)\b",
                                         r"physical", r"Dynamic-Space", r"hypothesis", r"foundational", r"gravity")]
# PREREG_AMENDMENT_1 A3 (review F2): added rules K4b, K10-K14. K1-K9 are unchanged.
REQ_BORDER = ["than the certified bound, which lies below the verdict margin", "for that cell's own verdict row only",
              "does not bound the algebraic error to the size of the proxy"]
CNEG = re.compile(r"\b(not|no|never|neither|nor)\b", re.I)
UNIV = re.compile(r"\b(all|every|each)\b", re.I)
UPOS = re.compile(r"(?<![A-Za-z-])(certified|certifies|bounded|covered)\b|BOUND-BELOW-MARGIN")
UB6D = re.compile(r"\b(all|every|each) (other )?B6d (solve|cell)s?\b", re.I)
PROMO = re.compile(r"(?<!no )\bpromot\w*", re.I)
KINDTOK = re.compile(r"\b(ESTABLISHED|MODEL_ASSUMPTION|DERIVATION|CONDITIONAL_CONSTRUCTION|NUMERICAL_OBSERVATION|HYPOTHESIS|"
                     r"OPEN_QUESTION|RETRACTED)\b|\bREVIEWED-\w+|\bUNREVIEWED\b|\b(is now|now reads|upgraded|re-?classified)\b")
REVERSAL = re.compile(r"\bno longer\b|\bceases? to\b|\b(is|are) lifted\b", re.I)
PROXYSZ = re.compile(r"\b(below|within|under|smaller than|less than|at most|no larger than|to the size of) (the )?"
                     r"(tolerance[- ])?proxy\b", re.I)
LARGER = re.compile(r"larger (algebraic )?error(?![^|]{0,40}than the certified bound)", re.I)
LIMIT2 = re.compile(r"\b(continuum|joint)[- ]limit\b[^.;]{0,40}?\b(is|are|was)\b[^.;]{0,12}\b(decided|bounded|established|"
                    r"resolved|settled|holds|certified)\b", re.I)


def unneg(c, m):
    return not CNEG.search(c[:m.start()])


R31POS = re.compile(r"(?<![a-z-])certified\b|\bcertifies\b|\bis covered\b", re.I)
CARRY = [re.compile(r"\bOD-0\d\d\b"), re.compile(r"peer[ -]review", re.I), re.compile(r"(?<!partly )\banswered\b", re.I),
         re.compile(r"DEFERRED-CHECKER-CONFLICT"), re.compile(r"\[(?:reg|unreg|reg-unrev): [^\]]*\]")]


def sha(s):
    return hashlib.sha256(s if isinstance(s, bytes) else s.encode("utf-8")).hexdigest()


def reg_rows(lines):
    rows = {}
    for i, l in enumerate(lines):
        m = re.match(r"^\| ([A-Z0-9]+-[A-Z0-9-]+) \|", l)
        if m:
            c = [x.strip() for x in l.strip().strip("|").split(" | ")]
            if len(c) == 7 and c[2] in KINDS:
                rows.setdefault(m.group(1), (i + 1, c[2], c[5], c[6], sha(l)))
    return rows


def baseline_text(lines):
    rows = reg_rows(lines)
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["id", "line", "kind", "status", "reviews_label", "row_sha256"])
    for k in sorted(rows):
        w.writerow([k] + list(rows[k]))
    return buf.getvalue()


def strip_code(s):
    return re.sub(r"`[^`]*`|\$[^$]*\$", "X", s)


def clauses(s):
    return [c for c in re.split(r"(?<=[.;])\s+", strip_code(s)) if c.strip()]


def check(pre, root):
    F = []
    P = (Path(pre) / REG).read_text(encoding="utf-8")
    if sha(P) != PRE_SHA:
        F.append("K1: PRE register is not the pre-task register")
    PL = P.split("\n")
    RL = (Path(root) / REG).read_text(encoding="utf-8").split("\n")
    # K1 prefix
    if RL[:PRE_N] != PL[:PRE_N]:
        bad = [i + 1 for i in range(min(PRE_N, len(RL))) if RL[i] != PL[i]][:10]
        F.append("K1: register first %d lines differ from the pre-task register (lines %s)" % (PRE_N, bad))
    blk = RL[PRE_N:]
    if blk and blk[-1] == "":
        blk = blk[:-1]
    # K2 status cells
    base = (DATA / "status_baseline.csv").read_text(encoding="utf-8")
    want = (DATA / "status_baseline.sha256").read_text(encoding="utf-8").split()[0]
    if sha(base) != want:
        F.append("K2: status baseline altered")
    cur = baseline_text(RL)
    if cur != base:
        b = {r["id"]: r for r in csv.DictReader(io.StringIO(base))}
        a = {r["id"]: r for r in csv.DictReader(io.StringIO(cur))}
        diff = sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k))
        F.append("K2: entry rows / Kind / Status / Reviews / row text differ from baseline: %s" % ",".join(diff)[:200])
    if len(reg_rows(RL)) != 297:
        F.append("K2: %d entry rows (need 297)" % len(reg_rows(RL)))
    if len(RL) < 297 or RL[296] != PL[296]:
        F.append("K2: line 297 changed")
    # K3 structure
    tg = sorted(int(r["line"]) for r in csv.DictReader(open(DATA / "classification.csv", encoding="utf-8"))
                if r["r24_action"] == "NOTE-r24")
    if len(blk) < 7 or blk[0] != "" or blk[1] != TITLE or blk[2] != "" or blk[4] != "" or blk[5:7] != HEAD:
        F.append("K3: block does not start with empty line, title, intro and table header")
    if any(x.startswith("#") for x in blk):
        F.append("K3: block contains a heading line")
    rows = [x for x in blk if x.startswith("| r24/")]
    if len(rows) != len(tg):
        F.append("K3: %d r24 rows, need %d" % (len(rows), len(tg)))
    for n in tg:
        hit = [r for r in rows if r.startswith("| r24/L%d | `CLAIMS_REGISTER.md:%d` " % (n, n))]
        if len(hit) != 1 or sum(r.count("CLAIMS_REGISTER.md:%d`" % n) for r in rows) != 1:
            F.append("K3: target line %d not named by exactly one r24 row" % n)
    # K4 seven-cell content
    s7 = re.search(r"Finite-grid algebraic-error certificates exist for seven cells only.*?stays UNDECIDED \(B6D-31\)\.",
                   (Path(pre) / TR).read_text(encoding="utf-8").split("\n")[377]).group(0)
    if sha(s7) != S7_SHA:
        F.append("K4: S7 source segment changed")
    for r in rows:
        rid = r.split(" | ")[0].strip("| ")
        if s7 not in r:
            F.append("K4 %s: seven-cell block S7 not verbatim" % rid)
        for t in REQ:
            if t not in r:
                F.append("K4 %s: required token missing: %r" % (rid, t))
        if rid == "r24/L1424" and "dated record" not in r:
            F.append("K4 %s: 'dated record' missing" % rid)
    text = "\n".join(blk)
    outside = text.replace(s7, " ")
    for m in COUNT.finditer(outside):
        F.append("K4: cell count other than the S7 statement: %r" % m.group(0))
    for m in re.finditer(r"\b\d+/12\b", text):
        if m.group(0) != "2/12":
            F.append("K4: aggregate count %r" % m.group(0))
    # K5 C3, K7 G_r80, K9 aggregate: clause-level on text outside S7
    for c in clauses(outside):
        for m in POS.finditer(c):
            pre_c = c[:m.start()]
            if NEG.search(pre_c):
                continue
            cells = list(CELL.finditer(pre_c)) or list(CELL.finditer(c[m.end():]))
            owner = cells[-1].group(0) if cells and cells[-1].start() < m.start() else (cells[0].group(0) if cells else None)
            if owner in ("C3", "third MODERATE"):
                F.append("K5: positive %r attributed to C3: %s" % (m.group(0), c[:140]))
        if CELL.search(c) and any(x.group(0) in ("C3", "third MODERATE") for x in CELL.finditer(c)):
            cc = c.replace("neither confirmed nor contradicted", "")
            if VERD.search(cc):
                F.append("K5: C3 verdict characterised %r: %s" % (VERD.search(cc).group(0), c[:140]))
        if re.search(r"aggregate", c, re.I) and re.search(r"(?<!not )\bcovered\b", c):
            F.append("K9: aggregate called covered: %s" % c[:140])
    for c in re.split(r"(?<=[.;])\s+", outside):
        if "G_r80" in c and R31POS.search(c) and not re.search(r"\bnot certified\b", c, re.I):
            F.append("K7: 'certified' wording with G_r80: %s" % c[:140])
    # K4b BORDERLINE-row tokens (amendment 1)
    for r in rows:
        rid = r.split(" | ")[0].strip("| ")
        if rid != "r24/L1424":
            for t in REQ_BORDER:
                if t not in r:
                    F.append("K4b %s: required BORDERLINE token missing: %r" % (rid, t))
    # K10-K14 (amendment 1), clause-level on text outside S7
    for c in clauses(outside):
        if UNIV.search(c):
            for m in UPOS.finditer(c):
                if unneg(c, m):
                    F.append("K10: universal positive %r: %s" % (m.group(0), c[:140]))
        for m in UB6D.finditer(c):
            if "not bounded" not in c and "stays open" not in c:
                F.append("K10: universal B6d scope %r: %s" % (m.group(0), c[:140]))
        for rx, k in ((PROMO, "K11"), (KINDTOK, "K11"), (REVERSAL, "K12"), (LARGER, "K13")):
            for m in rx.finditer(c):
                F.append("%s: forbidden %r: %s" % (k, m.group(0), c[:140]))
        for rx, k in ((PROXYSZ, "K13"), (LIMIT2, "K14")):
            for m in rx.finditer(c):
                if unneg(c, m):
                    F.append("%s: forbidden %r: %s" % (k, m.group(0), c[:140]))
    # K6 limits/scope
    for rx in LIMIT:
        for m in rx.finditer(strip_code(outside)):
            F.append("K6: limit/physical/foundational wording %r" % m.group(0))
    # K8 carry-over
    for rx in CARRY:
        for m in rx.finditer(text):
            F.append("K8: forbidden %r" % m.group(0))
    return F


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pre", required=True)
    ap.add_argument("--root")
    ap.add_argument("--log")
    ap.add_argument("--baseline")
    a = ap.parse_args()
    if a.baseline:
        P = (Path(a.pre) / REG).read_text(encoding="utf-8")
        assert sha(P) == PRE_SHA
        t = baseline_text(P.split("\n"))
        Path(a.baseline).write_text(t, encoding="utf-8")
        Path(a.baseline).with_suffix(".sha256").write_text("%s  status_baseline.csv\n" % sha(t), encoding="utf-8")
        print("baseline: %d rows" % (t.count("\n") - 1))
        return 0
    F = check(a.pre, a.root)
    out = ["check_r24: rules K1-K9, K4b, K10-K14 (PREREG + amendment 1)"] + ["PROBLEM " + f for f in F] + ["RESULT: %s (%d problems)" % ("PASS" if not F else "FAIL", len(F))]
    t = "\n".join(out) + "\n"
    if a.log:
        Path(a.log).write_text(t, encoding="utf-8")
    sys.stdout.write(t)
    return 0 if not F else 1


if __name__ == "__main__":
    sys.exit(main())
