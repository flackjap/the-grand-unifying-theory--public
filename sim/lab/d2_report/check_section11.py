#!/usr/bin/env python3
"""Read-only checker for Section 11 (open problems; lab task D2 r12).

Checks the block between <!-- D2-SECTION-11-BEGIN --> and <!-- D2-SECTION-11-END --> of
publication/2026-12/TECHNICAL_REPORT.md against CLAIMS_REGISTER.md, the audit in data/lab/d2_report/section11/
and the value map sim/lab/d2_report/value_map_section11.json. Writes nothing. Rules are those of
data/lab/d2_report/section11/PREREG.md P7:

  S0  markers once each, block after the Section-10 end marker; exactly one '> **Section 11, open problems' header
      note; removing block and note gives the pre-task report SHA-256; register and article SHA-256 unchanged.
  L1  every statement unit (bullet or table body row) has exactly one bold label of the seven kinds.
  R1  every [reg: ID; KIND; STATUS] equals the register (extraction parse of PREREG P2); every unit outside the U11
      table cites >= 1 reg or unreg; every cited U11-n is a row of the U11 table.
  R2  every unit citing an OPEN_QUESTION entry is labelled OPEN_QUESTION.
  O1  no unit citing an OPEN_QUESTION entry or labelled OPEN_QUESTION uses un-negated settled-result language
      (negators since deviation D1 of revision r1: not, no [not "no longer"], nor, neither, never, un-)
      (proven, proved, established, shown, resolved, settled) or describes work in progress.
  A1  audit.csv: one row per extracted entry (same ID set and count), kind/status equal to the register, verdicts in
      the closed set, line references for OVERSTATED/STALE-OPEN rows, each such entry listed in the task report.
  A2  every in-scope OPEN_QUESTION entry is cited in Section 11.
  P0  PREREG.md has the SHA-256 recorded in PREREG.sha256.txt and in the value map.
  N3  an N3 scope line '- **[MODEL_ASSUMPTION]** N3 scope:' exists in the block.
  H0  the header note says UNREVIEWED.
Usage: python3 -I sim/lab/d2_report/check_section11.py [--report P] [--register P] [--article P] [--audit-dir D]
       [--task-report P]
Exit 0 = all rules pass, 1 = a rule fails.
"""
import csv, hashlib, json, os, re, sys
sys.dont_write_bytecode = True  # no __pycache__ next to imported modules

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "sim", "lab", "d1_register"))
from check_register import split_row, KINDS  # noqa: E402

VM = os.path.join(ROOT, "sim/lab/d2_report/value_map_section11.json")
BEGIN, END = "<!-- D2-SECTION-11-BEGIN -->", "<!-- D2-SECTION-11-END -->"
NOTE_PREFIX = "> **Section 11, open problems"
VERDICTS = {"CONSISTENT", "OVERSTATED", "STALE-OPEN", "NOT-CITED"}
SETTLED = re.compile(r"(?i)\b(proven|proved|established|shown|resolved|settled)\b")
# Negators (deviation D1, 2026-12-14, revision r1, review finding F3): an explicit list only. The frozen PREREG P7
# text allowed any 'un-' word, which let 'unconditionally proven' and 'under ... shown' pass; 'no' followed by
# 'longer' is not a negator ('no longer open, proven'). 'un-' covers the hyphenated 'un-proven'; the closed forms
# 'unproven', 'unresolved', 'unestablished', 'unsettled' never match SETTLED and need no exemption.
NEG = re.compile(r"(?i)^(not|no|nor|neither|never|un-)$")


def negated(body, start):
    """True if one of the three tokens before `start` is an explicit negator (not 'no longer')."""
    toks = re.findall(r"[\w'-]+", body[:start])[-3:]
    for k, w in enumerate(toks):
        if NEG.match(w):
            follow = toks[k + 1] if k + 1 < len(toks) else ""
            if w.lower() == "no" and follow.lower() == "longer":
                continue
            return True
    return False
WORK = re.compile(r"(?i)\b(in progress|under way|underway|being worked|is being|currently|ongoing|scheduled)\b")


def sha_b(b):
    return hashlib.sha256(b).hexdigest()


def arg(name, default):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


def register(path, families):
    reg = {}
    for line in open(path, encoding="utf-8"):
        m = re.match(r"^\| ([A-Z0-9]+-[0-9]+[a-z]?) \|", line)
        if not m or m.group(1) in reg:
            continue
        c = [x.strip() for x in split_row(line.rstrip("\n"))]
        if len(c) == 7 and c[2] in KINDS:
            reg[m.group(1)] = (c[2], c[5])
    scope = [k for k, v in reg.items() if k.rsplit("-", 1)[0] in families and v[0] == "OPEN_QUESTION"]
    return reg, scope


def main():
    report = arg("--report", os.path.join(ROOT, "publication/2026-12/TECHNICAL_REPORT.md"))
    regp = arg("--register", os.path.join(ROOT, "publication/2026-12/CLAIMS_REGISTER.md"))
    artp = arg("--article", os.path.join(ROOT, "publication/2026-12/POPULAR_SCIENCE_ARTICLE.md"))
    adir = arg("--audit-dir", os.path.join(ROOT, "data/lab/d2_report/section11"))
    trep = arg("--task-report", os.path.join(ROOT, "docs/lab/D2_R12_REPORT.md"))
    vm = json.load(open(VM))
    fails = []
    text = open(report, encoding="utf-8").read()
    # S0
    if text.count(BEGIN) != 1 or text.count(END) != 1:
        print("FAIL S0 markers"); print("check_section11: FAIL"); return 1
    b0, b1 = text.index(BEGIN), text.index(END) + len(END) + 1
    block = text[b0:b1]
    if text.find("<!-- D2-SECTION-10-END -->") == -1 or text.find("<!-- D2-SECTION-10-END -->") > b0:
        fails.append("S0 block not after the Section-10 end marker")
    notes = [l for l in text.splitlines(True) if l.startswith(NOTE_PREFIX)]
    if len(notes) != 1:
        fails.append("S0 expected exactly one Section-11 header note, found %d" % len(notes))
    else:
        pre = (text[:b0 - 1] + text[b1:]).replace(notes[0], "", 1)
        if sha_b(pre.encode("utf-8")) != vm["pre_task_report_sha256"]:
            fails.append("S0 report outside Section 11 and its header note differs from the pre-task text")
        if "UNREVIEWED" not in notes[0]:
            fails.append("H0 header note does not say UNREVIEWED")
    for key, p in (("register_sha256", regp), ("article_sha256", artp)):
        if sha_b(open(p, "rb").read()) != vm[key]:
            fails.append("S0 %s changed (SHA-256 differs from the value map)" % os.path.basename(p))
    reg, scope = register(regp, set(vm["families"]))
    if len(scope) != vm["expected_in_scope_open_questions"]:
        fails.append("A1 extraction gives %d entries, value map records %d" % (len(scope), vm["expected_in_scope_open_questions"]))
    # units
    lines = block.splitlines()
    units, in_u11 = [], False
    for i, l in enumerate(lines):
        if l.startswith("### "):
            in_u11 = l.startswith("### 11.9")
        if l.startswith("- ") or (l.startswith("| ") and not l.startswith("| ---") and not l.startswith("| Row |")):
            units.append((i, l, in_u11 and l.startswith("| U11-")))
    u11_rows = {m.group(1) for _, l, u in units if u for m in [re.match(r"^\| (U11-\d+) \|", l)] if m}
    cited = set()
    for i, l, u in units:
        labs = re.findall(r"\*\*\[([A-Z_]+)\]\*\*", l)
        if len(labs) != 1 or labs[0] not in KINDS:
            fails.append("L1 block line %d: need exactly one valid bold label: %s" % (i, l[:70]))
        cites = re.findall(r"\[reg: ([^\]]*)\]", l)
        cites_oq = False
        for c in cites:
            parts = [x.strip() for x in c.split(";")]
            if len(parts) != 3:
                fails.append("R1 malformed citation %r" % c); continue
            if parts[0] not in reg:
                fails.append("R1 unknown register id %s" % parts[0]); continue
            cited.add(parts[0])
            if (parts[1], parts[2]) != reg[parts[0]]:
                fails.append("R1 %s cited as %s; %s, register says %s; %s" % ((parts[0], parts[1], parts[2]) + reg[parts[0]]))
            if reg[parts[0]][0] == "OPEN_QUESTION":
                cites_oq = True
        unreg = re.findall(r"\[unreg: (U11-\d+)\]", l)
        for r in unreg:
            if r not in u11_rows:
                fails.append("R1 cited row %s does not exist" % r)
        if not u and not cites and not unreg:
            fails.append("R1 block line %d cites nothing: %s" % (i, l[:70]))
        if cites_oq and labs != ["OPEN_QUESTION"]:
            fails.append("R2 block line %d cites an OPEN_QUESTION entry but is labelled %s" % (i, labs))
        if cites_oq or labs == ["OPEN_QUESTION"]:
            body = re.sub(r"\[reg: [^\]]*\]", "", l)
            for m in SETTLED.finditer(body):
                if not negated(body, m.start()):
                    fails.append("O1 block line %d applies settled-result language %r to an open item" % (i, m.group(0)))
            if WORK.search(body):
                fails.append("O1 block line %d describes work in progress: %r" % (i, WORK.search(body).group(0)))
    # A2
    for e in scope:
        if e not in cited:
            fails.append("A2 in-scope OPEN_QUESTION entry %s is not cited in Section 11" % e)
    # N3
    if not any(l.startswith("- **[MODEL_ASSUMPTION]** N3 scope:") for l in lines):
        fails.append("N3 scope line missing")
    # P0
    pp, ps = os.path.join(adir, "PREREG.md"), os.path.join(adir, "PREREG.sha256.txt")
    if not os.path.exists(pp) or not os.path.exists(ps):
        fails.append("P0 PREREG.md or PREREG.sha256.txt missing")
    else:
        h = sha_b(open(pp, "rb").read())
        if h != open(ps).read().split()[0] or h != vm["prereg_sha256"]:
            fails.append("P0 PREREG.md SHA-256 %s differs from the recorded frozen hash" % h[:12])
    # A1
    ap = os.path.join(adir, "audit.csv")
    rows = list(csv.DictReader(open(ap, encoding="utf-8"))) if os.path.exists(ap) else []
    ids = [r["entry_id"] for r in rows]
    if len(ids) != len(set(ids)):
        fails.append("A1 duplicate audit rows")
    if set(ids) != set(scope) or len(rows) != len(scope):
        fails.append("A1 audit rows %d / ID set differs from extraction (%d); missing %s, extra %s"
                     % (len(rows), len(scope), sorted(set(scope) - set(ids))[:5], sorted(set(ids) - set(scope))[:5]))
    tr_text = open(trep, encoding="utf-8").read() if os.path.exists(trep) else ""
    counts = {}
    for r in rows:
        e, v = r["entry_id"], r["verdict"]
        counts[v] = counts.get(v, 0) + 1
        if e in reg and (r["kind"], r["status"]) != reg[e]:
            fails.append("A1 %s kind/status in audit.csv differ from the register" % e)
        if v not in VERDICTS:
            fails.append("A1 %s verdict %r not in the pre-registered set" % (e, v))
        if v in ("OVERSTATED", "STALE-OPEN"):
            if (r["tr_lines"] == "-" and r["article_lines"] == "-") or not re.search(r"\b(TR|ART):\d+", r["reason"]):
                fails.append("A1 %s %s without exact draft line references" % (e, v))
            if not re.search(r"(?<![A-Z0-9-])%s(?![0-9])" % re.escape(e), tr_text):
                fails.append("A1 %s %s not listed in the task report" % (e, v))
    for f in fails:
        print("FAIL", f)
    print("check_section11: %d units, %d in-scope open entries, %d audit rows (%s), %d failures -> %s"
          % (len(units), len(scope), len(rows), ", ".join("%s %d" % kv for kv in sorted(counts.items())),
             len(fails), "FAIL" if fails else "PASS"))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
