#!/usr/bin/env python3
"""Task t0101-a1f6e1: summarize checker_prepost.sh outputs into checker_prepost.csv (PREREG §4) and ENFORCE the
checker-specific expectations of PREREG_ADDENDUM_3 §1-§2 (exit 1 on any deviation).

    python3 -I summarize_checkers.py SCRATCH_DIR OUT_CSV

A row is OK only if ALL hold:
  (a) PRE exit and POST exit equal the exact expected values in SIG;
  (b) every required PRE signature occurs in the PRE output, and every required POST signature occurs in the POST
      output or its captured child-log localization (a missing diagnostic therefore fails);
  (c) every '<Name>Error:' / '<Name>Exception:' line on either side names an exception allowed for that side;
  (d) no forbidden execution-error text occurs on either side (output or child log);
  (e) R1 only: PRE and POST FAIL lines each equal the pinned five-identifier register baseline exactly.
"""
import csv
import re
import sys

X, OUT = sys.argv[1:3]
PRE_HASH = "2ae5bb61cb4373e117b9a3b21bbf1cb996e5230bd0e01bd553d12044edc1d6e1"
POST_HASH = "4f8262c8e64d8fe1d587d94e35dd9cd3b569ec10230a8a9946d94588e801db2c"
TRP = "publication/2026-12/TECHNICAL_REPORT.md"
L = re.escape
REG_BASELINE = ["FAIL: review records of task %s are not accounted for in the mapping file" % t
                for t in ("t1231-5a12d9", "t1231-8241d4", "t1231-97a785", "t1231-ac7673", "t1231-d878d3")]
# id: (pre_exit, post_exit, [PRE regexes], [POST regexes], allowed exceptions PRE, allowed exceptions POST)
SIG = {
    "C01": ("0", "1", [], [L("LINE_DIFF: FAIL")], set(), set()),
    "C02": ("0", "1", [], [L("FAIL: technical report differs from its pre-task state")], set(), set()),
    "C03": ("0", "1", [], [L("PIN-MISMATCH %s %s != %s" % (TRP, POST_HASH, PRE_HASH))], set(), set()),
    "C04": ("0", "1", [], [L("ERROR: input hash mismatch for %s: actual=%s expected=%s" % (TRP, POST_HASH, PRE_HASH))],
            set(), set()),
    "C05": ("0", "1", [], [L("input hash mismatch for %s: actual=%s" % (TRP, POST_HASH[:16]))], set(), set()),
    "C06": ("0", "1", [], [L("check: FAIL 141/160"), r"N5-U019,[^\n]*FAIL[^\n]*1076", r"N5-U020,[^\n]*FAIL[^\n]*1077"],
            set(), set()),
    "C07": ("0", "1", [], [L("TR-03: draft_quote not found verbatim on %s:40" % TRP)], set(), set()),
    "C08": ("0", "1", [], [L("< TR-03,TR,TR:36:3")], set(), set()),
    "C09": ("0", "1", [], [L("validation_errors=9")], set(), {"CalledProcessError"}),
    "C10": ("0", "1", [], [L("TALLY CHECK: DISAGREE"), r"per-ID total DIFF B4K-23 tally=\S+ inventory=\S+",
                           r"per-ID total DIFF B6D-31 tally=\S+ inventory=\S+"], set(), set()),
    "C11": ("0", "1", [], [L("AssertionError: pre-file is not the recorded head")], set(), {"AssertionError"}),
    "C12": ("0", "1", [], [L("AssertionError: pre-file is not the recorded head")], set(), {"AssertionError"}),
    "C13": ("0", "1", [], [L("INPUT HASH MISMATCH before build")], set(), set()),
    "C14": ("0", "1", [], [L("IndexError: list index out of range"), r"build\.py\", line 16[89]\b",
                           r"TR-03 recorded_line=\S+ ABSENT"], set(), {"IndexError"}),
    "G1": ("1", "1", [L("targets checked: 12; RESULT: FAIL (3)")],
           [L("targets checked: 12; RESULT: FAIL (4)"),
            L("FAIL C1: report differs from the pre-edit text outside the declared lines")], set(), set()),
    "G2": ("1", "1", [L("RESULT: FAIL (3)")],
           [L("RESULT: FAIL (4)"), L("FAIL R4: report differs from the pre-edit text outside the declared segment")],
           set(), set()),
    "G3": ("1", "1", [L("RESULT: FAIL (1 error(s))")],
           [L("RESULT: FAIL (2 error(s))"), L("on-disk SHA-256 changed for %s (%s != %s)" % (TRP, PRE_HASH, POST_HASH))],
           set(), set()),
    "G4": ("1", "1", [L("AssertionError: TECHNICAL_REPORT.md hash mismatch: " + PRE_HASH)],
           [L("AssertionError: TECHNICAL_REPORT.md hash mismatch: " + POST_HASH)], {"AssertionError"}, {"AssertionError"}),
    "R1": ("1", "1", [L("RESULT: FAIL (5 problems)")], [L("RESULT: FAIL (5 problems)")], set(), set()),
}
FORBIDDEN = ["command not found", "No such file or directory", "Permission denied", "ModuleNotFoundError",
             "ImportError", "SyntaxError", "Killed", "Segmentation fault"]
EXC = re.compile(r"(?:^|\s|\.)([A-Za-z_][A-Za-z0-9_]*(?:Error|Exception)):")
FAILRE = re.compile(r"FAIL|ERROR|Error|MISMATCH|mismatch|not found|not on draft|Traceback|assert|DISAGREE|differ", re.I)


def rd(p):
    try:
        return open(p, encoding="utf-8", errors="replace").read()
    except OSError:
        return ""


def last(t):
    ls = [l.strip() for l in t.splitlines() if l.strip()]
    return ls[-1][:240] if ls else ""


def fails_of(t):
    return [l.strip() for l in t.splitlines() if l.startswith("FAIL")]


rows, bad = [], []
for line in open(X + "/cases.txt", encoding="utf-8"):
    cid, cmd = line.rstrip("\n").split("|", 1)
    pre, post = rd("%s/%s-pre.txt" % (X, cid)), rd("%s/%s-post.txt" % (X, cid))
    lpre, lpost = rd("%s/%s-pre.loc" % (X, cid)), rd("%s/%s-post.loc" % (X, cid))
    ep, eq = rd("%s/%s-pre.exit" % (X, cid)).strip(), rd("%s/%s-post.exit" % (X, cid)).strip()
    base = set(l.strip() for l in pre.splitlines())
    only = [l.strip() for l in post.splitlines() if l.strip() and l.strip() not in base]
    fl = [l for l in only if FAILRE.search(l)] or only
    pin = " || ".join(l[:220] for l in fl[:3]) if fl else ("(no output difference)" if ep == eq else "")
    loc = " || ".join(l.strip() for l in lpost.splitlines() if l.strip())
    why = []
    if cid not in SIG:
        why.append("no expectation recorded")
    else:
        xp, xq, spre, spost, apre, apost = SIG[cid]
        if ep != xp:
            why.append("pre exit %s != %s" % (ep or "missing", xp))
        if eq != xq:
            why.append("post exit %s != %s" % (eq or "missing", xq))
        for s in spre:
            if not re.search(s, pre):
                why.append("pre signature missing: %s" % s[:60])
        for s in spost:
            if not re.search(s, post + "\n" + lpost):
                why.append("post signature missing: %s" % s[:60])
        for side, txt, allowed in (("pre", pre + "\n" + lpre, apre), ("post", post + "\n" + lpost, apost)):
            for e in sorted(set(EXC.findall(txt))):
                if e not in allowed:
                    why.append("%s unexpected exception %s" % (side, e))
            for f in FORBIDDEN:
                if f in txt:
                    why.append("%s execution error text '%s'" % (side, f))
        if cid == "R1":
            for side, txt in (("pre", pre), ("post", post)):
                if fails_of(txt) != REG_BASELINE:
                    why.append("%s FAIL lines != pinned five-identifier register baseline" % side)
    res = "OK" if not why else "UNEXPECTED: " + "; ".join(why)
    if why:
        bad.append(cid)
    rows.append([cid, cmd, ep, eq, last(pre), last(post), pin, loc, res])
with open(OUT, "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["checker", "invocation", "pre_exit", "post_exit", "pre_last_line", "post_last_line",
                "post_only_lines_localized", "child_log_localization_post", "expectation"])
    w.writerows(rows)
for r in rows:
    print("%s pre=%s post=%s %s | pre: %s | post-only: %s" % (r[0], r[2], r[3], r[8][:200], r[4][:100], r[6][:160]))
print("CHECKER_EXPECTATIONS: %s" % ("OK (%d checkers)" % len(rows) if not bad else "FAILED: " + " ".join(bad)))
sys.exit(0 if not bad else 1)
