#!/usr/bin/env python3
"""D2 r12 audit search (PREREG P2, P3, P5 steps S1 and S3). Read-only on the drafts and the register.

Run from the repository root:
  python3 -I data/lab/d2_report/section11/audit_search.py [--report PATH] [--outdir DIR]
Writes search_hits.csv and settled_scan.csv to --outdir (default: this directory).
--report defaults to the pre-task technical report reconstructed by removing the Section-11 block and
its header note from publication/2026-12/TECHNICAL_REPORT.md (PREREG P1: the audit reads the pre-task text).
"""
import csv, hashlib, os, re, sys
sys.dont_write_bytecode = True  # no __pycache__ next to imported modules

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "..", "sim", "lab", "d1_register"))
from check_register import split_row, KINDS  # noqa: E402

REG = "publication/2026-12/CLAIMS_REGISTER.md"
ART = "publication/2026-12/POPULAR_SCIENCE_ARTICLE.md"
REP = "publication/2026-12/TECHNICAL_REPORT.md"
FAM = ("B1", "B2", "B4S", "B4K", "B6", "B6C", "B6D", "C1A", "C1N")
PRE_SHA = "2e429e89653c9679e715b1d2c0af1fea88e384a1397527a707727c0e515b9552"
BEGIN, END = "<!-- D2-SECTION-11-BEGIN -->", "<!-- D2-SECTION-11-END -->"
NOTE = "> **Section 11, open problems"
ANSWERS = {  # PREREG P3, copied verbatim
    "B4K-19": (["B4K-32"], "FULL"), "B4K-20": (["B4K-22", "C1N-02"], "FULL"),
    "B6D-10": (["B6D-15", "B6D-16"], "FULL"), "B6C-17": (["B6D-18"], "FULL"), "B6-12": (["B6C-05"], "FULL"),
    "B4K-17": (["B4K-25", "B4K-26"], "CONDITIONAL"), "B4S-23": (["B4K-25", "B4K-22"], "CONDITIONAL"),
    "B4S-24": (["B4K-25"], "CONDITIONAL"), "B6C-15": (["B6D-08", "B6D-09"], "CONDITIONAL"),
    "B6C-16": (["B6D-08", "B6D-07", "B6D-09"], "CONDITIONAL"),
    "B6D-20": (["B6D-22", "B6D-23", "B6D-24"], "PARTIAL"), "B4K-27": (["B4K-36", "B4K-37", "B4K-38"], "PARTIAL"),
    "B2-22": (["B4K-24", "B4K-25"], "PARTIAL"), "B2-30": (["B4K-38"], "PARTIAL"), "B1-18": (["B2-01"], "PARTIAL"),
    "C1A-24": ([], "PARTIAL"),
}
SETTLED = re.compile(r"(?i)\b(proven|proved|proof|established|shown|resolved|settled|answered|demonstrat\w*|confirm\w*|"
                     r"guarantee\w*|is stable|are stable|novel|new result)\b")


def register(path=REG):
    """Extraction rule E (PREREG P2): first 7-cell row per ID with a valid kind."""
    reg = {}
    for line in open(path, encoding="utf-8"):
        m = re.match(r"^\| ([A-Z0-9]+-[0-9]+[a-z]?) \|", line)
        if not m or m.group(1) in reg:
            continue
        c = [x.strip() for x in split_row(line.rstrip("\n"))]
        if len(c) == 7 and c[2] in KINDS:
            reg[m.group(1)] = (c[2], c[5], c[1])
    return reg


def in_scope(reg):
    return [k for k, v in reg.items() if k.rsplit("-", 1)[0] in FAM and v[0] == "OPEN_QUESTION"]


def pre_task_report(path=REP):
    text = open(path, encoding="utf-8").read()
    if BEGIN in text:
        b0, b1 = text.index(BEGIN), text.index(END) + len(END) + 1
        text = text[:b0 - 1] + text[b1:]
    text = "".join(l for l in text.splitlines(True) if not l.startswith(NOTE))
    return text


RANGE = re.compile(r"\b([A-Z0-9]+)-(\d+)\s*(?:…|–|—|\.\.\.)\s*(?:([A-Z0-9]+)-)?(\d+)\b")


def cites(line, eid):
    fam, num = eid.rsplit("-", 1)
    if re.search(r"(?<![A-Z0-9-])%s(?![0-9])" % re.escape(eid), line):
        return True
    for m in RANGE.finditer(line):
        if m.group(1) == fam and (m.group(3) in (None, fam)) and int(m.group(2)) <= int(num) <= int(m.group(4)):
            return True
    return False


def main():
    rep = sys.argv[sys.argv.index("--report") + 1] if "--report" in sys.argv else None
    out = sys.argv[sys.argv.index("--outdir") + 1] if "--outdir" in sys.argv else HERE
    rtext = open(rep, encoding="utf-8").read() if rep else pre_task_report()
    sha = hashlib.sha256(rtext.encode("utf-8")).hexdigest()
    print("pre-task report sha256 %s (%s)" % (sha, "matches PREREG P1" if sha == PRE_SHA else "DIFFERS from PREREG P1"))
    docs = {"TR": rtext.splitlines(), "ART": open(ART, encoding="utf-8").read().splitlines()}
    reg = register()
    ids = in_scope(reg)
    print("extraction rule E: %d in-scope OPEN_QUESTION entries" % len(ids))
    with open(os.path.join(out, "search_hits.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["entry_id", "doc", "line", "mentions_answer", "settled_terms", "text_head"])
        for eid in ids:
            ans = ANSWERS.get(eid, ([], ""))[0]
            for doc, lines in docs.items():
                for i, l in enumerate(lines, 1):
                    if cites(l, eid):
                        ma = ";".join(a for a in ans if cites(l, a)) or "-"
                        st = ";".join(sorted({m.group(0).lower() for m in SETTLED.finditer(l)})) or "-"
                        w.writerow([eid, doc, i, ma, st, l[:160]])
    with open(os.path.join(out, "settled_scan.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["doc", "line", "terms", "inscope_open_ids_cited", "text_head"])
        n = 0
        for doc, lines in docs.items():
            for i, l in enumerate(lines, 1):
                t = sorted({m.group(0).lower() for m in SETTLED.finditer(l)})
                if t:
                    n += 1
                    w.writerow([doc, i, ";".join(t), ";".join(e for e in ids if cites(l, e)) or "-", l[:160]])
    print("settled-language scan: %d lines" % n)


if __name__ == "__main__":
    main()
