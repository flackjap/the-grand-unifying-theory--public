#!/usr/bin/env python3
"""Read-only checker for Section 8 (numerical methods, controls, error budgets; lab task D2 r9).

Rules (codes appear in failure messages):
  S0  markers exactly once, block between the Section-7 end and Section-10 begin markers; exactly one
      Section-8 header note stating UNREVIEWED and OD-008/OD-009; removing block and note gives the
      pre-task SHA-256 of the report; register and article SHA-256 unchanged.
  C1  check_section10.py (D2 r8) is chained on the reconstructed pre-task copy and must pass.
  L1  every statement unit (bullet or table body row) has exactly one valid bold label.
  R1  every [reg: ID; KIND; STATUS] equals the register; every unit outside 8.6 cites something; cited U8 rows exist.
  R3  no 'reviewed' / 'peer review' / 'independently verified' wording outside citations (UNREVIEWED allowed).
  H1  the quoted PREREG SHA-256 equals PREREG.sha256.txt and the current SHA-256 of PREREG.md.
  T1  section8_margins.py reproduces table.csv exactly (--check).
  T2  every table row I01..I29 quotes value, cutoff, margin, primary budget, label and supplementary label
      equal to table.csv; labels only from the three pre-registered categories; all items present.
  T3  the label counts quoted in 8.4 equal the counts of table.csv.
  Added in revision 1 (review finding F4):
  T2k the budget-kind letters quoted in the table equal the kind of the largest figure in table.csv.
  T4  every post-hoc row PH-x/Iyy equals posthoc.csv (reading, label of record, margin, budget, label); all present;
      the post-hoc disclosure sentence is present.
  N1  the foundational hypothesis is mentioned only inside scope disclaimers; no wording that a result refutes,
      confirms or excludes it (N3).
  E1  'certified', 'error bound', 'guaranteed' appear only negated (a stopping tolerance or solver difference is not
      an error bound, B6D-09).
  Added in revision 2 (review finding R1-F2); T4 now keys post-hoc rows by (reading, item), readings PH-A..PH-D, PH-A+D:
  V1  refutation wording (refute, falsify, disprove, invalidate, overturn) only when negated.
  E2  'bounded by', 'upper bound', 'error is at most/below/within', 'accurate to' only when negated (B6D-09).
  N2  scope-overreaching words (hypothesis, excitation of space, gravity, in general, any model, ...) only inside a
      scope disclaimer.
  K1  required caveats present (I16-I19 applicability, stopping rule not an error bound, NO-BUDGET scope, OD-005, ...).
  S1  the editorial line states UNREVIEWED, same-provider, OD-008 and OD-009.
Usage: python3 -I sim/lab/d2_report/check_section8.py [--report P] [--table P] [--posthoc P] [--no-chain]
Exit 0 = all rules pass, 1 = a rule fails.
"""
import csv, hashlib, json, os, re, subprocess, sys, tempfile

VM = "sim/lab/d2_report/value_map_section8.json"
LABELS = {"ESTABLISHED", "MODEL_ASSUMPTION", "DERIVATION", "CONDITIONAL_CONSTRUCTION", "NUMERICAL_OBSERVATION",
          "HYPOTHESIS", "OPEN_QUESTION"}
CATS = ["MARGIN-EXCEEDS-STATED-BUDGET", "MARGIN-WITHIN-STATED-BUDGET", "NO-BUDGET-STATED"]
BEGIN, END = "<!-- D2-SECTION-8-BEGIN -->", "<!-- D2-SECTION-8-END -->"
NOTE_PREFIX = "> **Section 8, numerical methods"


def sha_b(b):
    return hashlib.sha256(b).hexdigest()


def arg(name, default):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


def register(path):
    reg = {}
    for line in open(path, encoding="utf-8"):
        m = re.match(r"^\| ([A-Z0-9]+-[0-9]+[a-z]?) \|", line)
        if m:
            cells = [c.strip() for c in line.rstrip("\n").split("|")]
            if len(cells) >= 8 and m.group(1) not in reg:
                reg[m.group(1)] = (cells[3], cells[6])
    return reg


def main():
    report = arg("--report", "publication/2026-12/TECHNICAL_REPORT.md")
    table = arg("--table", "data/lab/d2_report/section8/table.csv")
    vm = json.load(open(VM))
    fails = []
    text = open(report, encoding="utf-8").read()
    if text.count(BEGIN) != 1 or text.count(END) != 1:
        print("FAIL S0 markers"); return 1
    b0, b1 = text.index(BEGIN), text.index(END) + len(END) + 1
    block = text[b0:b1]
    if not (text.find("<!-- D2-SECTION-7-END -->") < b0 and b1 <= text.find("<!-- D2-SECTION-10-BEGIN -->")):
        fails.append("S0 block not between Section-7 end and Section-10 begin")
    notes = [l for l in text.splitlines(True) if l.startswith(NOTE_PREFIX)]
    if len(notes) != 1:
        fails.append("S0 expected exactly one Section-8 header note, found %d" % len(notes))
    else:
        if not all(w in notes[0] for w in ("UNREVIEWED", "OD-008", "OD-009")):
            fails.append("S0 header note lacks UNREVIEWED / OD-008 / OD-009")
        pre = (text[:b0 - 1] + text[b1:]).replace(notes[0], "", 1)
        if sha_b(pre.encode("utf-8")) != vm["pre_task_report_sha256"]:
            fails.append("S0 report outside Section 8 and its note differs from the pre-task text")
        elif "--no-chain" not in sys.argv:
            with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8") as fh:
                fh.write(pre)
            r = subprocess.run([sys.executable, "-I", "sim/lab/d2_report/check_section10.py", "--report", fh.name],
                               capture_output=True, text=True)
            os.unlink(fh.name)
            print("C1 chained check_section10.py on reconstructed pre-task copy: exit %d" % r.returncode)
            if r.returncode != 0:
                fails.append("C1 chained check_section10.py fails on the reconstructed pre-task copy")
    for k, p in (("register_sha256", "publication/2026-12/CLAIMS_REGISTER.md"),
                 ("article_sha256", "publication/2026-12/POPULAR_SCIENCE_ARTICLE.md")):
        if sha_b(open(p, "rb").read()) != vm[k]:
            fails.append("S0 %s changed" % p)
    reg = register("publication/2026-12/CLAIMS_REGISTER.md")
    lines = block.splitlines()
    units, in_u8 = [], False
    for i, l in enumerate(lines):
        if l.startswith("### "):
            in_u8 = l.startswith("### 8.6")
        if l.startswith("- ") or (l.startswith("| ") and not l.startswith("| ---") and not re.match(r"^\| (Item|Row) \|", l)):
            units.append((i, l, in_u8))
    u8 = {m.group(1) for _, l, u in units if u for m in [re.match(r"^\| (U8-\d+) \|", l)] if m}
    for i, l, u in units:
        labs = re.findall(r"\*\*\[([A-Z_]+)\]\*\*", l)
        if len(labs) != 1 or labs[0] not in LABELS:
            fails.append("L1 line %d: need exactly one valid bold label: %s" % (i, l[:80]))
        cites = re.findall(r"\[reg: ([^\]]*)\]", l)
        for c in cites:
            parts = [x.strip() for x in c.split(";")]
            if len(parts) != 3 or parts[0] not in reg:
                fails.append("R1 malformed or unknown citation %r" % c)
            elif (parts[1], parts[2]) != reg[parts[0]]:
                fails.append("R1 %s cited as %s; %s, register says %s; %s" % ((parts[0], parts[1], parts[2]) + reg[parts[0]]))
        unreg = re.findall(r"\[unreg: (U8-\d+)\]", l)
        for r in unreg:
            if r not in u8:
                fails.append("R1 cited row %s does not exist" % r)
        if not u and not cites and not unreg:
            fails.append("R1 line %d cites nothing: %s" % (i, l[:80]))
    for i, l in enumerate(lines):
        s = re.sub(r"\[reg: [^\]]*\]", "", l).replace("UNREVIEWED", "")
        if re.search(r"(?i)\breviewed\b|verified by review|peer[- ]review|independently verified|cross-provider confirmed", s):
            fails.append("R3 line %d uses review wording above the register status: %s" % (i, l[:80]))
    # H1
    want = open("data/lab/d2_report/section8/PREREG.sha256.txt").read().split()[0]
    if sha_b(open("data/lab/d2_report/section8/PREREG.md", "rb").read()) != want or want != vm["prereg_sha256"]:
        fails.append("H1 PREREG.md, PREREG.sha256.txt and the value map disagree")
    for h in set(re.findall(r"\b[0-9a-f]{64}\b", block)):
        if h != want:
            fails.append("H1 quoted hash %s… is not the PREREG hash" % h[:12])
    if want not in block:
        fails.append("H1 PREREG hash not quoted")
    # T1
    if table == "data/lab/d2_report/section8/table.csv":
        r = subprocess.run([sys.executable, "-I", "sim/lab/d2_report/section8_margins.py", "--check"],
                           capture_output=True, text=True)
        if r.returncode != 0:
            fails.append("T1 section8_margins.py does not reproduce table.csv")
    rows = {r["id"]: r for r in csv.DictReader(open(table, encoding="utf-8"))}
    # T2
    seen = set()
    for i, l, u in units:
        m = re.match(r"^\| (I\d\d) \|", l)
        if not m:
            continue
        it = m.group(1); seen.add(it)
        cells = [c.strip() for c in l.strip().strip("|").split(" | ")]
        if len(cells) != 9 or it not in rows:
            fails.append("T2 %s malformed row or unknown item" % it); continue
        t = rows[it]
        bp = cells[6].split(" (")[0]
        bs, ls = [x.strip() for x in cells[8].split("/")]
        bs = bs.split(" (")[0]
        got = (cells[3], cells[4], cells[5], bp, cells[7], bs, ls)
        exp = (t["value"], t["cutoff"], t["margin"], t["budget_primary"] or "—", t["label"], t["budget_all"] or "—",
               t["supplementary_label"])
        if got != exp:
            fails.append("T2 %s quotes %s, table.csv has %s" % (it, got, exp))
        # T2k: the budget-kind letters quoted must be those of the largest figure in table.csv (revision 1, F4)
        figs = [(k, float(x)) for k, x in re.findall(r"(?:^|; )([A-Z])=([0-9.e+-]+) \[", t["budget_figures"])]
        kp = [k for k, x in figs if k in "GSPLF" and t["budget_primary"] and x == max(y for kk, y in figs if kk in "GSPLF")]
        ka = [k for k, x in figs if t["budget_all"] and x == max(y for _, y in figs)]
        qp = re.findall(r"\(([A-Z])\)", cells[6])
        qa = re.findall(r"\(([A-Z])\)", cells[8])
        if (qp and (not kp or qp[0] != kp[0])) or (kp and not qp):
            fails.append("T2k %s primary budget kind %s, table.csv has %s" % (it, qp, kp[:1]))
        if qa and (not ka or qa[0] != ka[0]):
            fails.append("T2k %s supplementary budget kind %s, table.csv has %s" % (it, qa, ka[:1]))
        if cells[7] not in CATS or ls not in CATS:
            fails.append("T2 %s label not a pre-registered category" % it)
    for it in rows:
        if it not in seen:
            fails.append("T2 item %s missing from the section" % it)
    # T3
    cnt = {c: sum(1 for t in rows.values() if t["label"] == c) for c in CATS}
    m = re.search(r"Primary label counts: (\d+) MARGIN-EXCEEDS-STATED-BUDGET.*?, (\d+) MARGIN-WITHIN-STATED-BUDGET.*?and (\d+) NO-BUDGET-STATED", block)
    if not m or tuple(int(x) for x in m.groups()) != (cnt[CATS[0]], cnt[CATS[1]], cnt[CATS[2]]):
        fails.append("T3 quoted label counts differ from table.csv %s" % cnt)
    # T4: post-hoc side-reading rows equal posthoc.csv; frozen label column equals table.csv (revision 1, F1-F3)
    # revision 2: several readings per item (PH-A and PH-A+D), so rows are keyed by (reading, item)
    ph = {(r["reading"], r["id"]): r for r in csv.DictReader(open(arg("--posthoc", "data/lab/d2_report/section8/posthoc.csv"),
                                                                 encoding="utf-8"))}
    pseen = set()
    for i, l, u in units:
        m = re.match(r"^\| (PH-(?:A\+D|[ABCD]))/(I\d\d) \|", l)
        if not m:
            continue
        rd, it = m.groups(); pseen.add((rd, it))
        cells = [c.strip() for c in l.strip().strip("|").split(" | ")]
        if len(cells) != 6 or (rd, it) not in ph or it not in rows:
            fails.append("T4 %s/%s malformed post-hoc row or unknown item" % (rd, it)); continue
        p = ph[(rd, it)]
        got = (rd, cells[1], cells[2], cells[3], cells[4])
        exp = (p["reading"], rows[it]["label"], p["margin"], p["posthoc_budget_primary"] or "—", p["posthoc_label"])
        if got != exp:
            fails.append("T4 %s quotes %s, posthoc.csv/table.csv have %s" % (it, got, exp))
        if cells[4] not in CATS:
            fails.append("T4 %s post-hoc label not a pre-registered category" % it)
    for k in ph:
        if k not in pseen:
            fails.append("T4 post-hoc row %s/%s missing from the section" % k)
    if not re.search(r"post-hoc side readings, not pre-registered", block) or "labels of record" not in block:
        fails.append("T4 post-hoc disclosure sentence missing")
    # N1: N3 overreach. Mentions of the foundational hypothesis only inside scope disclaimers; no claim wording.
    for i, l in enumerate(lines):
        if re.search(r"(?i)dynamic[- ]space hypothesis|foundational hypothesis", l) and not re.search(
                r"(?i)nothing here concerns|not statements about|nothing in it is|does not concern", l):
            fails.append("N1 line %d mentions the foundational hypothesis outside a scope disclaimer: %s" % (i, l[:80]))
        if re.search(r"(?i)hypothesis (is )?(fails|failed|refuted|falsified|confirmed|supported|excluded|ruled out)"
                     r"|(refutes|falsifies|confirms|supports|excludes|rules out) the (dynamic|foundational)", l):
            fails.append("N1 line %d generalises a result to the hypothesis: %s" % (i, l[:80]))
    # E1: no 'error bound' / 'certified' wording for stated figures unless negated (B6D-09; stopping rule is not a bound)
    for i, l in enumerate(lines):
        s = re.sub(r"\[reg: [^\]]*\]", "", l)
        for mm in re.finditer(r"(?i)\b(certified|error bound|bounds? the error|guaranteed)\b", s):
            pre = s[max(0, mm.start() - 40):mm.start()]
            if not re.search(r"(?i)\bnot\b|\bno\b|\bnor\b", pre):
                fails.append("E1 line %d presents a figure as %r: %s" % (i, mm.group(1), l[:80]))
    # Revision 2 (review finding R1-F2): semantic corruptions the keyword rules missed.
    NEG = r"(?i)\b(not|no|nor|neither|never|none|nothing)\b"
    for i, l in enumerate(lines):
        s = re.sub(r"\[reg: [^\]]*\]", "", l)
        # V1: refutation wording only negated (a robustness label refutes nothing; registered verdicts unchanged)
        for mm in re.finditer(r"(?i)\b(refut\w*|falsif\w*|disprov\w*|invalidat\w*|overturn\w*|debunk\w*)", s):
            pre, post = s[max(0, mm.start() - 40):mm.start()], s[mm.end():mm.end() + 9]
            if not re.search(NEG, pre) and not re.match(r"(?i)\s+nothing", post):
                fails.append("V1 line %d states a refutation: %s" % (i, l[:80]))
        # E2: stopping tolerances / solver differences presented as bounding the error (B6D-09)
        for mm in re.finditer(r"(?i)\b(bounded by|is bounded|upper bound|bounds? (on|for) the (algebraic |numerical )?error"
                              r"|error (is |stays |remains )?(at most|below|under|less than|smaller than|within)"
                              r"|accurate to|precise to|correct to)\b", s):
            pre, post = s[max(0, mm.start() - 40):mm.start()], s[mm.end():mm.end() + 12]
            if not re.search(NEG, pre) and not re.search(r"(?i)\bis open\b", post):
                fails.append("E2 line %d presents a tolerance or figure as an error bound: %s" % (i, l[:80]))
        # N2: N3 overreach without the N1 trigger words; scope words only inside a scope disclaimer
        if re.search(r"(?i)\b(hypothes[ie]s|excitations? of space|space itself|matter is|nature of|physical reality|gravity"
                     r"|universe|in general|all models|any model|every model|model-independent|universally)\b", s) and \
                not re.search(r"(?i)nothing here concerns|not statements about|does not concern|not gravity|nothing in it", s):
            fails.append("N2 line %d uses scope-overreaching wording outside a disclaimer: %s" % (i, l[:80]))
    # K1: required caveats present (deleting one must fail)
    for need in ("Applicability caveat on I16–I19", "PREREG_STAGE2.md:107", "This is a stopping rule, not an error bound",
                 "Scope of NO-BUDGET-STATED", "not a verified absence", "neither is adopted (OD-005", "refutes nothing",
                 "Not swept, so absence not verified"):
        if need not in block:
            fails.append("K1 required caveat missing: %r" % need)
    # S1: the editorial line states UNREVIEWED, same-provider, OD-008 and OD-009
    ed = [l for l in lines if l.startswith("*Editorial:*")]
    if len(ed) != 1 or not all(w in ed[0] for w in ("UNREVIEWED", "same-provider", "OD-008", "OD-009")):
        fails.append("S1 editorial line missing or lacks UNREVIEWED / same-provider / OD-008 / OD-009")
    for f in fails:
        print("FAIL", f)
    print("check_section8: %d units, %d failures -> %s" % (len(units), len(fails), "FAIL" if fails else "PASS"))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
