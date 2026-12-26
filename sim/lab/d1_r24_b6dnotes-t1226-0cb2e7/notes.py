#!/usr/bin/env python3
"""D1 r24 (t1226-0cb2e7): classification of the search hits (PREREG §1-§2) and the r24 block (PREREG §3).

    python3 -I sim/lab/d1_r24_b6dnotes-t1226-0cb2e7/notes.py --pre PRE --hits search_hits.csv --emit DIR
        -> DIR/classification.csv, DIR/r24_block_proposed.md (the exact text appended after line 1530)
    python3 -I sim/lab/d1_r24_b6dnotes-t1226-0cb2e7/notes.py --pre PRE --hits search_hits.csv --apply ROOT
        -> appends the block to ROOT's register after checking ROOT's register equals PRE's (SHA-256)
Stdlib only. No solver, certificate or bound computation.
"""
import argparse, csv, hashlib, re, sys
from pathlib import Path

REG = "publication/2026-12/CLAIMS_REGISTER.md"
TR = "publication/2026-12/TECHNICAL_REPORT.md"
PRE_SHA = "ed82b8e32eaa6aa9269484e0df1cce256655b15f3c69f545d165a549f31d7184"
PRE_N = 1530
S7_SHA = "b5926f46660323c5d2833cb3a2aa1ee7eeaed650e99511b63b516f90617cf344"
S7_RX = re.compile(r"Finite-grid algebraic-error certificates exist for seven cells only.*?stays UNDECIDED \(B6D-31\)\.")
R22_BLOCK, R23_BLOCK = range(1486, 1507), range(1508, 1531)

# PREREG §1/§2: fixed per-line decisions for hits not decided by the structural parts of the rule.
TABLE = {
    240: ("NOT-CONTRADICTING", "r5 revision note: describes checks and wording of r5 notes; no B6d algebraic-error state claim"),
    321: ("NOT-CONTRADICTING", "other study (B4k tolerance readings)"),
    360: ("NOT-CONTRADICTING", "other study (B4s checker; C3 here is a B4s control, not the B6d cell C3)"),
    435: ("NOT-CONTRADICTING", "other study (B4k crosswalk row)"),
    436: ("NOT-CONTRADICTING", "crosswalk routing row (topic index to B6D-10 ... B6D-12, B6D-28); no state claim"),
    437: ("NOT-CONTRADICTING", "other study (C1n; C3 lattice)"),
    603: ("NOT-CONTRADICTING", "other study (B4s analyzer)"),
    631: ("NOT-CONTRADICTING", "other study (B4s withdrawn sentence)"),
    633: ("NOT-CONTRADICTING", "other study (B4s C3 pipeline control)"),
    635: ("NOT-CONTRADICTING", "other study (B4s C3 pipeline control)"),
    642: ("NOT-CONTRADICTING", "other study (B4k index verdict)"),
    643: ("NOT-CONTRADICTING", "other study (B4k index verdict)"),
    645: ("NOT-CONTRADICTING", "other study (B4k index verdict)"),
    648: ("NOT-CONTRADICTING", "other study (B4k index verdict)"),
    651: ("NOT-CONTRADICTING", "other study (B4k coverage)"),
    654: ("NOT-CONTRADICTING", "other study (B4k Jordan block)"),
    674: ("NOT-CONTRADICTING", "other study (B4k compactness premise)"),
    710: ("BORDERLINE", "B6D-27: tolerance-proxy statement (i) that says the proxy is not an algebraic-error bound and that "
                        "SOR stagnation or slow modes could hide a larger error (ii); named by no r22/r23 row (iii). Solve set of "
                        "the possibility clause: the proxy solves compared with 'the G_ref two-centre excess' (line text; cited "
                        "REPORT_STAGE2C.md:18, 0.0015 pp = the P1 margin, whose margin_source cites stage2c/tolerance.csv), i.e. "
                        "G_h16 and G_ref, origin and two-centre, R0=24 (tolerance.csv). Certified cells in it: P1 (G_ref, R0=24, "
                        "two-centre, |X3-1|) and S1 (G_h16, R0=24, two-centre, |X3-1|). PREREG §2 -> note required"),
    724: ("NOT-CONTRADICTING", "other study (C1n novelty matrix; C3 lattice)"),
    766: ("NOT-CONTRADICTING", "other study (B4s r2 revision list)"),
    768: ("NOT-CONTRADICTING", "other study (B4s disposition mapping)"),
    872: ("NOT-CONTRADICTING", "other study (B4s crosswalk)"),
    964: ("NOT-CONTRADICTING", "review-status transition row (B4k)"),
    966: ("NOT-CONTRADICTING", "review-status transition row (B4k)"),
    1035: ("NOT-CONTRADICTING", "review-status transition row (B4k)"),
    1038: ("NOT-CONTRADICTING", "review-status transition row (B4k)"),
    1161: ("NOT-CONTRADICTING", "review-status transition row (B6D-27) quoting a disposition 'This is a proxy, not a rigorous "
                                "algebraic-error bound' (true of the proxy); it states no larger-error possibility, so §2 (ii) "
                                "fails: not BORDERLINE"),
    1162: ("NOT-CONTRADICTING", "review-status transition row (B6D-28): says which questions no review disposition poses; no "
                                "state claim about the algebraic error"),
    1215: ("NOT-CONTRADICTING", "other study (B4k step-5 locator; C3 lower bound)"),
    1358: ("NOT-CONTRADICTING", "historical cross-verification row (B6D-16): 'the stopping rule supplies no algebraic error bound' "
                                "is true of the stopping rule; not a tolerance-proxy statement and no larger-error possibility, "
                                "so not BORDERLINE"),
    1388: ("NOT-CONTRADICTING", "other study (B6 Theorem C1 premise)"),
    1403: ("NOT-CONTRADICTING", "other study (B4k step 3c mechanism)"),
    1424: ("CONTRADICTING-UNQUALIFIED", "r11/B6D-28 cross-verification row: the open questions, including 'a rigorous "
                                        "algebraic-error bound', 'remain open' with no seven-cell exception (rule (a)); "
                                        "named by no r22/r23 row"),
    1453: ("NOT-CONTRADICTING", "other study (B4s re-execution)"),
}

TITLE = "**Per-entry notes, r24: B6d seven-cell algebraic-error certificate state (qualifications of existing entries)**"
INTRO = ("Additive notes (D1 r24, task t1226-0cb2e7, 2026-12-26; same-provider review only, no cross-provider review). No "
         "existing line is changed, including the r22 and r23 blocks above, and no Claim, Kind, Status, Reviews, Scope, Source "
         "or label cell is changed; no promotion is applied. Each note names one existing line and qualifies it by the "
         "seven-cell certificate state, quoted verbatim from `TECHNICAL_REPORT.md:378` (the same state as the r23 statement "
         "Q23). The qualified line stays as written; where it is a dated record, it stays correct as a record of its date.")
HEAD = ["| Item | Line qualified | Entries | Note |", "|---|---|---|---|"]
SPEC_1424 = ("The r11 row stays correct as a dated record: at r11, VER:183 stated the three open questions accurately, and a "
             "rigorous algebraic-error bound was then open. Read against the state above, that third question is partly "
             "answered for the seven cells only and stays open for every other B6d solve; C3 adds no bound. The F1 "
             "box-scaling and CRLF→LF conversion-site questions are not touched, and B6D-28 stays partly answered with "
             "unchanged Kind and Status.")
# PREREG_AMENDMENT_1 A1 (review F1): the r0 template said the certificate excludes "a larger algebraic error", which in
# line 710 reads as larger than the proxy; the certificate only excludes an error larger than the certified bound.
BORDER_T = ("The proxy statement stays correct as a statement about the stopping-tolerance proxy, which is not an "
            "algebraic-error bound, and for every solve of its scope outside the seven cells. For {cells} ({scope}), the "
            "certificate above excludes, under its per-cell premises and for that cell's own verdict row only, that slow "
            "modes or stagnation hide an algebraic error larger than the certified bound, which lies below the verdict "
            "margin; it does not bound the algebraic error to the size of the proxy. The line's other statements are not "
            "touched.")
# PREREG_AMENDMENT_1 A2 (review F5): solve set read through the cited report row.
BORDER_FILL = {710: ("P1 and S1", "the `G_ref` and `G_h16` two-centre `R0=24` solves of the proxy, read through the cited "
                                  "`REPORT_STAGE2C.md:18` row and its `data/lab/b6d/stage2c/tolerance.csv`")}
ENTRIES = {1424: "B6D-28", 710: "B6D-27"}
LABELS = {1424: "r11/B6D-28 cross-verification row", 710: "B6D-27"}


def sha(s):
    return hashlib.sha256(s if isinstance(s, bytes) else s.encode("utf-8")).hexdigest()


def named_lines(L):
    named = {}
    for i, l in enumerate(L, 1):
        if i in R22_BLOCK or i in R23_BLOCK:
            for m in re.finditer(r"CLAIMS_REGISTER\.md:(\d+)`", l):
                if l.startswith("| r22/") or l.startswith("| r23/"):
                    named.setdefault(int(m.group(1)), []).append(l.split(" | ")[0].strip("| "))
    return named


def classify(pre, hits):
    L = (Path(pre) / REG).read_text(encoding="utf-8").split("\n")
    named = named_lines(L)
    out = []
    for h in csv.DictReader(open(hits, encoding="utf-8")):
        n = int(h["line"])
        if sha(L[n - 1]) != h["sha256_line"]:
            sys.exit("hit %d: line SHA-256 mismatch" % n)
        if n in R23_BLOCK:
            lab, why = "NOT-CONTRADICTING", "r23 block: the seven-cell statement Q23 and its notes"
        elif n in R22_BLOCK:
            lab, why = "QUALIFIED-ALREADY", "r22 block (five-cell text, rule (b)) qualified by the r23 block and Q23" + (
                " (row %s)" % "+".join(named[n]) if n in named else "")
        elif n in named:
            lab, why = "QUALIFIED-ALREADY", "named by appended note rows " + " + ".join(named[n])
            if n in TABLE:
                sys.exit("line %d both named and in TABLE" % n)
        elif n in TABLE:
            lab, why = TABLE[n]
        else:
            sys.exit("hit %d not decided by the rule or the fixed table" % n)
        note = "NOTE-r24" if lab == "CONTRADICTING-UNQUALIFIED" or (lab == "BORDERLINE" and n in BORDER_FILL) else (
            "LEAVE" if lab != "BORDERLINE" else "LEAVE-BORDERLINE")
        out.append([n, h["patterns"], h["sha256_line"], lab, note, why])
    return out, L


def block(pre, rows):
    s7 = S7_RX.search((Path(pre) / TR).read_text(encoding="utf-8").split("\n")[377]).group(0)
    assert sha(s7) == S7_SHA, "S7 segment of TECHNICAL_REPORT.md:378 changed"
    tg = [r[0] for r in rows if r[4] == "NOTE-r24"]
    B = ["", TITLE, "", INTRO, ""] + HEAD
    for n in sorted(tg):
        spec = SPEC_1424 if n == 1424 else BORDER_T.format(cells=BORDER_FILL[n][0], scope=BORDER_FILL[n][1])
        B.append("| r24/L%d | `CLAIMS_REGISTER.md:%d` (%s) | %s | Current certificate state: %s %s |"
                 % (n, n, LABELS[n], ENTRIES[n], s7, spec))
    lst = " and ".join(str(n) for n in sorted(tg))
    B += ["", "**What r24 records (correction only; no status change).** The r24 notes above qualify %d existing register "
          "line(s) (%s) to the seven-cell certificate state. No Kind, Status, Reviews, Scope, Claim, Source or label cell is "
          "changed and no promotion is applied. Search, classification and checks: "
          "`research/track-d/D1-r24-b6dnotes-t1226-0cb2e7/REPORT.md`. Report: `docs/lab/D1_R24_REPORT.md`." % (len(tg), lst)]
    return "\n".join(B) + "\n", tg


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pre", required=True)
    ap.add_argument("--hits", required=True)
    ap.add_argument("--emit")
    ap.add_argument("--apply")
    a = ap.parse_args()
    if sha((Path(a.pre) / REG).read_bytes()) != PRE_SHA:
        sys.exit("PRE register is not the pre-task register")
    rows, L = classify(a.pre, a.hits)
    text, tg = block(a.pre, rows)
    if a.emit:
        d = Path(a.emit)
        with open(d / "classification.csv", "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh, lineterminator="\n")
            w.writerow(["line", "patterns", "sha256_line", "label", "r24_action", "reason"])
            w.writerows(rows)
        (d / "r24_block_proposed.md").write_text(text, encoding="utf-8")
        cnt = {}
        for r in rows:
            cnt[r[3]] = cnt.get(r[3], 0) + 1
        print("hits %d; %s; note targets %s; block sha256 %s" % (len(rows), ", ".join(
            "%s %d" % kv for kv in sorted(cnt.items())), tg, sha(text)))
    if a.apply:
        p = Path(a.apply) / REG
        cur = p.read_bytes()
        if sha(cur) != PRE_SHA:
            sys.exit("target register is not the pre-task register; refusing")
        p.write_text(cur.decode("utf-8") + text, encoding="utf-8")
        print("applied r24 block to %s (%d lines appended)" % (a.apply, text.count("\n")))


if __name__ == "__main__":
    main()
