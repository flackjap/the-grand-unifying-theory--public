#!/usr/bin/env python3
"""Additive checker for task t1224-90a972 (D2 r30), PREREG §7 rules R1-R10. Stdlib only; read-only.

    python3 -I sim/lab/d2_report/foundfix-t1224-90a972/check_foundation_current.py [--report PATH] [--pretask] [--log PATH]

Default: check the revised report; exit 0 with 'RESULT: PASS' only if every rule holds.
--pretask: rebuild the pre-task text (via line_diff.rebuild_pretask) and report, per audit finding,
whether the checker reproduces it (the rule for that finding fails). Exit 0 if every applied finding
is reproduced. R10 (structure) is reported but not counted as a finding in that mode.
"""
import argparse, re, sys
from pathlib import Path

sys.dont_write_bytecode = True  # no __pycache__ in the committed directory
sys.path.insert(0, str(Path(__file__).resolve().parent))
import line_diff  # noqa: E402

REGISTER = "publication/2026-12/CLAIMS_REGISTER.md"
KINDS = {"ESTABLISHED", "MODEL_ASSUMPTION", "DERIVATION", "CONDITIONAL_CONSTRUCTION",
         "NUMERICAL_OBSERVATION", "HYPOTHESIS", "OPEN_QUESTION"}
LINES = sorted(line_diff.ALLOWED)
TAG = re.compile(r"\[reg: ([A-Z0-9]+-[A-Z0-9-]+); ([A-Z_]+); ([A-Z-]+)\]")
STEP45 = ("B4K-23", "B4K-25", "B4K-39")
# finding -> report line and the rule checks that carry it
FINDINGS = {"U001": 45, "U009": 60, "U010": 61, "U023": 79, "U042": 166, "U043": 167, "U055": 195,
            "U060": 200, "U081": 375, "U082": 376, "U083": 377, "U084": 378, "U085": 379,
            "U090": 461, "U091": 462, "U092": 463}


def register_rows():
    rows = {}
    for line in Path(REGISTER).read_text(encoding="utf-8").split("\n"):
        m = re.match(r"^\| ([A-Z0-9]+-[A-Z0-9-]+) \|", line)
        if not m:
            continue
        c = [x.strip() for x in line.split(" | ")]
        if len(c) >= 7 and c[2] in KINDS and m.group(1) not in rows:
            rows[m.group(1)] = (c[2], c[-2])
    return rows


def has(s, *subs):
    return all(x in s for x in subs)


def checks(L, reg):
    """Return a list of (rule, line, ok, message)."""
    r = []
    def add(rule, n, ok, msg):
        r.append((rule, n, bool(ok), msg))
    def ln(n):
        return L[n - 1] if n - 1 < len(L) else ""
    T42 = "[reg: B4S-42; MODEL_ASSUMPTION; UNREVIEWED]"
    # R1, R2: whole-file and per-line
    for n in (45, 60, 61, 195):
        add("R1", n, "[unreg: U-1]" not in ln(n), "no stale [unreg: U-1] tag")
    add("R1", 0, not any("[unreg: U-1]" in s for s in L), "no [unreg: U-1] anywhere")
    for n in (195, 200):
        add("R2", n, "CLAIMS_REGISTER.md:106" not in ln(n), "no drifted :106 locator")
    add("R2", 0, not any("CLAIMS_REGISTER.md:106" in s for s in L), "no :106 anywhere")
    # R3
    add("R3", 45, T42 in ln(45), "B4S-42 tag")
    add("R3", 60, T42 in ln(60), "B4S-42 tag")
    add("R3", 61, has(ln(61), T42, "[reg: B1-14;", "[unreg: U-2]"), "B4S-42, B1-14, U-2 tags")
    add("R3", 195, has(ln(195), "B4S-42", "CLAIMS_REGISTER.md:420"), "names B4S-42 and :420")
    add("R3", 200, "CLAIMS_REGISTER.md:420" in ln(200), "cites :420")
    # R4
    s = ln(79)
    add("R4", 79, "so the $l=0$ result rests on the non-symmetric eigensolver" not in s, "stale eigensolver clause absent")
    add("R4", 79, has(s, "archived `dsyev`", "13 B4k re-exports", "wrong near-kernel sign"), "dsyev caveat")
    add("R4", 79, has(s, "15 are INDEX-ZERO-PROVEN", "UNCERTIFIED", "(0.474,0.2,40)"), "15/1 coverage")
    add("R4", 79, has(s, "4 of the 15", "15 of 15", "OD-005"), "both minK readings and OD-005")
    add("R4", 79, has(s, "[reg: B4K-12;", "[reg: B4K-39;", "INCONCLUSIVE"), "B4K-12/B4K-39 tags, INCONCLUSIVE kept")
    # R5
    s = ln(166)
    add("R5", 166, s.startswith("- **[OPEN_QUESTION]**"), "label OPEN_QUESTION")
    add("R5", 166, all("[reg: %s;" % i in s for i in ("B4K-01", "B4K-12", "B4K-23", "B4K-25", "B4K-39", "B4S-23")), "required tags")
    add("R5", 166, has(s, "4 of the 15", "15 of 15", "OD-005", "conditional"), "both readings, conditional")
    s = ln(167)
    add("R5", 167, s.startswith("- **[OPEN_QUESTION]**"), "label OPEN_QUESTION")
    add("R5", 167, has(s, "[reg: B4K-25;", "[reg: B4K-28;", "[reg: B4S-24;", "conditional"), "B4K-25/B4K-28 tags, conditional")
    # R6: every tag on the listed lines matches the live register
    for n in LINES:
        for m in TAG.finditer(ln(n)):
            i, k, st = m.groups()
            row = reg.get(i)
            add("R6", n, row is not None and row == (k, st),
                "tag %s %s %s vs register %s" % (i, k, st, row))
    # R7: OD-005 both readings; no cross-provider prose for step-4/5 entries
    for n in LINES:
        s = ln(n)
        if re.search(r"\bof (the )?15\b", s):
            add("R7", n, has(s, "4 of the 15", "15 of 15"), "B4K-12 counts under both minK rules")
    for n in (79, 166, 167):
        prose = TAG.sub("", ln(n))
        bad = any(x in ln(n) for x in STEP45) and re.search(r"cross-provider", prose, re.I)
        add("R7", n, not bad, "no cross-provider wording for step-4/5 entries")
    # R8
    add("R8", 375, "0.20" in ln(375), "h=0.20 listed")
    s = ln(376)
    add("R8", 376, has(s, "40,52,64,80", "s(64,80)", "[reg: B6-05;") and "B6-19" not in s, "B6c box 40, scaled ladder, B6-05 not B6-19")
    add("R8", 377, has(ln(377), "2c and 2d", "[reg: B6D-19;"), "stages 2c/2d and B6D-19")
    add("R8", 378, has(ln(378), "max_iter=5000", "1e-13", "[reg: B6C-05;", "[reg: B6D-27;"), "cap, 1e-13 proxy, B6C-05, B6D-27")
    add("R8", 379, re.search(r"\bX1\b", ln(379)) is not None, "X1 present")
    # R9
    add("R9", 461, has(ln(461), "B6c-two-body-force-convergence/REPORT.md", "REPORT_STAGE2C.md", "REPORT_STAGE2D.md"), "B6c, 2c, 2d sources")
    add("R9", 462, has(ln(462), "B6c-two-body-force-convergence/REPORT.md:56", "REPORT_STAGE2C.md", "REPORT_STAGE2D.md"), "B6c:56, 2c, 2d sources")
    s = ln(463)
    add("R9", 463, has(s, "summary.txt:17`", "`:19`", "B6D-22", "B6D-23") and "summary.txt:17–19" not in s, "split locator, B6D-22/23 named")
    # R10 structure
    add("R10", 0, len(L) == 1154 and L[-1].startswith(line_diff.EDITORIAL_PREFIX) and L[-2] == "", "1154 lines, appended editorial")
    return r


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--report", default=line_diff.REPORT)
    ap.add_argument("--pretask", action="store_true")
    ap.add_argument("--log", default=None)
    a = ap.parse_args()
    text = Path(a.report).read_text(encoding="utf-8")
    if a.pretask:
        text = line_diff.rebuild_pretask(text, line_diff.load_pretask_record())
    L = text.split("\n")
    if L and L[-1] == "":
        L = L[:-1]
    reg = register_rows()
    res = checks(L, reg)
    out = ["register_rows_parsed: %d" % len(reg), "mode: %s" % ("pretask" if a.pretask else "revised")]
    for rule, n, ok, msg in res:
        out.append("%s %s L%d: %s" % ("ok  " if ok else "FAIL", rule, n, msg))
    nfail = sum(1 for x in res if not x[2])
    if a.pretask:
        allok = True
        for u, n in FINDINGS.items():
            fails = [x for x in res if x[1] == n and not x[2] and x[0] != "R10"]
            out.append("finding %s (L%d): %s" % (u, n, "REPRODUCED" if fails else "NOT-REPRODUCED"))
            allok &= bool(fails)
        out.append("PRETASK_REPRODUCTION: %s (%d/%d findings)" % ("PASS" if allok else "FAIL",
                   sum(1 for u, n in FINDINGS.items() if any(x[1] == n and not x[2] and x[0] != "R10" for x in res)), len(FINDINGS)))
        rc = 0 if allok else 1
    else:
        out.append("checks: %d  failed: %d" % (len(res), nfail))
        out.append("RESULT: %s" % ("PASS" if nfail == 0 else "FAIL"))
        rc = 0 if nfail == 0 else 1
    text = "\n".join(out) + "\n"
    if a.log:
        Path(a.log).write_text(text, encoding="utf-8")
    print(out[-1])
    return rc


if __name__ == "__main__":
    sys.exit(main())
