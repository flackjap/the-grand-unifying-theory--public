#!/usr/bin/env python3
"""Mechanical checker for D2 r26 / D1 r19 (task t1223-e49518), as specified in
research/track-d/D2-r26-s10fix-t1223-e49518/PREREG.md §5 (rules E1, E2, E3, S1, P, A, R, X).

Usage (repository root):
  python3 -I -B sim/lab/d2_report/r26_s10fix-t1223-e49518/check_r26.py \
      [--report PATH] [--register PATH] [--status-diff PATH]
Defaults: the workspace publication files. Output is deterministic; exit 0 iff no rule fails.
"""
import argparse, hashlib, json, os, re, sys

ROOT = os.getcwd()
TR = "publication/2026-12/TECHNICAL_REPORT.md"
REG = "publication/2026-12/CLAIMS_REGISTER.md"
BASE_TR = "2ae9776b175d888a8aad0279d9250eee42a881a6885601b9606dea6f11abd6a2"
BASE_REG = "0a78c128459d6f3e08d380a4897856be2de072deece8f982ba1a7c3c82592beb"
BASE_LINES = "data/lab/d2_report/r26_s10fix-t1223-e49518/base_lines.json"
LINES = (982, 991, 1003, 1004, 1022, 1038)
R17_PHRASE = "its review record is absent from this snapshot"
CLAIM_HEAD = "| ID | Claim | Kind | Scope | Source | Status | Reviews / PRs |"

REQ = {
    982: ["10 stage-2b solves", "20 checkpoint rows"],
    991: ["§10.2", "2026-12-13", "§10.4 row G6", "t1220-930aba"],
    1003: ["6e-R1", "ACCEPTED-AS-LIMITATION", "owner disposition requested", "recorded, not cured", "OPEN"],
    1004: ["`sim/lab/d2_section6/README.md` (steps 0–5)", "sim/lab/e2_xverify_t1222-755f26/", "2026-12-22",
           "docs/research/review-records/t1222-755f26/", "provenance only"],
    1022: ["not committed", "not compared directly", "one export", "expected"],
    1038: ["2026-12-22", "docs/research/review-records/t1222-755f26/", "provenance only"],
}
FORBID = {
    982: ["12 stage-2b solves"],
    991: ["were not re-run. [reg:"],
    1003: ["(accepted as a limitation)"],
    1004: ["replay of `sim/lab/e2_xverify_t1222-755f26/README.md` (steps 0–5)"],
    1022: ["differ only through the wall-time lines"],
    1038: ["no review record in this snapshot"],
}
R19_REQ = ["D1 r19", "2026-12-23", "t1223-e49518", R17_PHRASE, "UNREVIEWED", "no status"]
SIXE_R1_FORBID = re.compile(r"6e-R1[^|]*\b(resolved|cured by|owner accepted)\b")
TAG = re.compile(r"\[reg: [^\]]*\]")
# named in base text as a build product that the record states is absent (deviation D1 in REPORT.md)
BUILD_PRODUCTS = {"sim/verify_regressions"}
PATH = re.compile(r"`((?:sim|data|docs|research|publication|benchmarks|scripts|tools)/[^`\s]*)`")


def sha(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def read(p):
    with open(p, encoding="utf-8", newline="") as f:
        return f.read()


def table_rows(lines):
    return [l for l in lines if l.startswith("|")]


def claim_map(lines):
    out, on = {}, False
    for l in lines:
        if l == CLAIM_HEAD:
            on = True
            continue
        if on:
            if not l.startswith("|"):
                break
            c = [x.strip() for x in l.strip().strip("|").split("|")]
            if c and set(c[0]) <= set("-: "):
                continue
            out[c[0]] = tuple(c[1:])
    return out


def paths_exist(text, where, fails):
    n = 0
    for p in sorted(set(PATH.findall(text))):
        if any(ch in p for ch in "*<>{}…$") or p in BUILD_PRODUCTS:
            continue
        n += 1
        if not os.path.exists(os.path.join(ROOT, p.rstrip("/"))) or (p.endswith("/") and not os.path.isdir(p)):
            fails.append("X: %s cites missing path %s" % (where, p))
    return n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--report", default=TR)
    ap.add_argument("--register", default=REG)
    ap.add_argument("--status-diff", default=None)
    a = ap.parse_args()
    base = json.loads(read(BASE_LINES))
    fails, info = [], []
    tr_txt, reg_txt = read(a.report), read(a.register)
    tr = tr_txt.split("\n")
    reg = reg_txt.split("\n")

    # E1
    recon = list(tr)  # a changed line count also changes the reconstructed hash
    for n in LINES:
        if n - 1 < len(recon):
            recon[n - 1] = base["report"][str(n)]
    if sha("\n".join(recon)) != BASE_TR:
        fails.append("E1: report differs from base outside lines %s (or line count changed)" % (LINES,))
    changed = [n for n in LINES if n - 1 < len(tr) and tr[n - 1] != base["report"][str(n)]]
    info.append("E1: changed pre-registered report lines: %s" % changed)

    # E2/E3
    h19 = [i for i, l in enumerate(reg) if l.startswith("## D1 r19 revision note")]
    h18 = [i for i, l in enumerate(reg) if l.startswith("## D1 r18 revision note")]
    i17 = [i for i, l in enumerate(reg) if l.startswith("**What r17 records.**")]
    r19_text, base_reg = "", None
    if len(h19) != 1 or len(h18) != 1 or h19[0] >= h18[0]:
        fails.append("E2: need exactly one D1 r19 header placed before the D1 r18 header (found %d)" % len(h19))
    else:
        r19_text = "\n".join(reg[h19[0]:h18[0]])
        base_reg = reg[:h19[0]] + reg[h18[0]:]
    if len(i17) != 1:
        fails.append("E3: r17 'What r17 records.' line not unique")
    else:
        l17 = reg[i17[0]]
        m = re.search(re.escape(R17_PHRASE) + r"( \[erratum 2026-12-23, D1 r19:[^\]]*\])", l17)
        if not m:
            fails.append("E3: r17 phrase not followed by the dated D1 r19 erratum pointer")
        elif base_reg is not None:
            k = i17[0] if i17[0] < h19[0] else i17[0] - (h18[0] - h19[0])
            base_reg[k] = l17.replace(m.group(1), "", 1)
            if base_reg[k] != base["register"]["42"]:
                fails.append("E3: original r17 text not intact")
    if base_reg is not None and sha("\n".join(base_reg)) != BASE_REG:
        fails.append("E2: register differs from base outside the r19 block and the r17 erratum")

    # S1
    b_reg = None
    b_rows_ok = True
    if base_reg is not None:
        b_reg = base_reg
    cm_new = claim_map(reg)
    # base claim map is reconstructed only from the stored base text of the register via E2; if E2 failed
    # we fall back to comparing against the candidate's own r19-stripped text (still flags cell edits via E2).
    ref = claim_map(b_reg) if b_reg is not None else {}
    diffs = []
    for k in sorted(set(cm_new) | set(ref)):
        if cm_new.get(k) != ref.get(k):
            names = ["Claim", "Kind", "Scope", "Source", "Status", "Reviews / PRs"]
            nv, rv = cm_new.get(k, ()), ref.get(k, ())
            for j, nm in enumerate(names):
                if (nv[j] if j < len(nv) else None) != (rv[j] if j < len(rv) else None):
                    diffs.append("%s\t%s" % (k, nm))
    if b_reg is not None and table_rows(reg) != table_rows(b_reg):
        b_rows_ok = False
    if b_reg is None:
        fails.append("S1: cannot reconstruct base register; cell comparison not possible")
    if diffs or not b_rows_ok:
        fails.append("S1: %d claim-table cell changes; table rows identical: %s" % (len(diffs), b_rows_ok))
    sd = ["# D1 r19 status diff: claim-table cells (ID, column) differing from the base register",
          "claim_rows_candidate=%d claim_rows_base=%d" % (len(cm_new), len(ref)),
          "table_rows_identical=%s" % b_rows_ok,
          "changed_cells=%d" % len(diffs)] + diffs
    if a.status_diff:
        with open(a.status_diff, "w", encoding="utf-8") as f:
            f.write("\n".join(sd) + "\n")
    info.append("S1: %d claim rows, %d changed cells, table rows identical: %s" % (len(cm_new), len(diffs), b_rows_ok))

    # P, A, R, X on the six lines
    npaths = 0
    for n in LINES:
        if n - 1 >= len(tr):
            fails.append("P: report line %d missing" % n)
            continue
        l, b = tr[n - 1], base["report"][str(n)]
        for s in REQ[n]:
            if s not in l:
                fails.append("P: line %d lacks required phrase %r" % (n, s))
        for s in FORBID[n]:
            if s in l:
                fails.append("P: line %d contains forbidden phrase %r" % (n, s))
        if "this snapshot" in l:
            fails.append("A: line %d contains an undated 'this snapshot' phrase" % n)
        if TAG.findall(l) != TAG.findall(b):
            fails.append("R: line %d register tags differ from the base tags" % n)
        for rv in ("REVIEWED-CROSS-PROVIDER", "REVIEWED-SAME-PROVIDER"):
            if l.count(rv) != b.count(rv):
                fails.append("R: line %d changes the count of %s" % (n, rv))
        npaths += paths_exist(l, "line %d" % n, fails)
    if SIXE_R1_FORBID.search(tr[1002] if len(tr) > 1002 else ""):
        fails.append("P: line 1003 states the 6e-R1 question resolved/cured/accepted")
    for s in R19_REQ:
        if s not in r19_text:
            fails.append("P: r19 note lacks required phrase %r" % s)
    npaths += paths_exist(r19_text, "r19 note", fails)
    try:
        b0 = tr.index("<!-- D2-SECTION-10-BEGIN -->")
        b1 = tr.index("<!-- D2-SECTION-10-END -->")
        for i in range(b0, b1):
            if "t1222-755f26" in tr[i] and "this snapshot" in tr[i]:
                fails.append("A: §10 line %d mentions t1222-755f26 with an undated 'this snapshot'" % (i + 1))
    except ValueError:
        fails.append("A: §10 markers not found")
    info.append("X: %d cited paths checked" % npaths)

    for s in info:
        print("info " + s)
    for s in sorted(fails):
        print("FAIL " + s)
    print("check_r26: %d failures -> %s" % (len(fails), "PASS" if not fails else "FAIL"))
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
