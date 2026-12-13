#!/usr/bin/env python3
"""Read-only checker for Section 10 (reproducibility instructions; lab task D2 r8).

Checks the block between <!-- D2-SECTION-10-BEGIN --> and <!-- D2-SECTION-10-END --> of
publication/2026-12/TECHNICAL_REPORT.md against CLAIMS_REGISTER.md, the audit evidence in
data/lab/d2_repro/ and the value map sim/lab/d2_report/value_map_section10.json. Writes nothing.

Rules (codes appear in failure messages):
  S0  markers exactly once, block after the Section-7 end marker; exactly one Section-10 header
      note; stripping block and note gives the pre-task SHA-256 of the report; register and
      article SHA-256 equal the value map (they are unchanged by D2 r8).
  L1  every statement unit (bullet line or table body row) has exactly one bold label of a valid kind.
  R1  every [reg: ID; KIND; STATUS] matches the register exactly (no status above the register);
      every unit outside the U10 table cites >= 1 reg or unreg; every cited U10 row exists.
  R3  'reviewed' / 'verified by review' / 'peer-reviewed' prose (outside citations) is forbidden,
      except the words UNREVIEWED and 'same-provider review' / 'cross-provider read' in editorial lines.
  H1  every 64-hex string in the block is a value-map hash whose file currently has that SHA-256;
      PREREG.md has the frozen SHA-256 recorded in PREREG.sha256.txt and quoted in the block.
  V1  every audit row R1..R6 quotes a verdict equal to data/lab/d2_repro/verdicts.csv and to the
      'VERDICT Rn:' line of the comparison log it names; the log file must exist.
  V2  verdict words are only the four pre-registered categories.
  V3  (revision r1) the timestamped confirmation run in data/lab/d2_repro/rev1/ has, for every item, a run record
      with the frozen PREREG hash checked at start, UTC start/end and no operational failure, and a verdict equal
      to the verdict of record and to its own comparison log.
Usage: python3 -I sim/lab/d2_report/check_section10.py [--report P] [--repro-dir D] [--register P]
Exit 0 = all rules pass, 1 = a rule fails.
"""
import csv, hashlib, json, os, re, sys

VM = "sim/lab/d2_report/value_map_section10.json"
LABELS = {"ESTABLISHED", "MODEL_ASSUMPTION", "DERIVATION", "CONDITIONAL_CONSTRUCTION", "NUMERICAL_OBSERVATION",
          "HYPOTHESIS", "OPEN_QUESTION"}
VERDICTS = ["REPRODUCED-BYTE-IDENTICAL", "REPRODUCED-WITHIN-TOLERANCE", "NOT-REPRODUCED", "NOT-DETERMINED"]
BEGIN, END = "<!-- D2-SECTION-10-BEGIN -->", "<!-- D2-SECTION-10-END -->"
NOTE_PREFIX = "> **Section 10, reproducibility instructions"


def sha_b(b):
    return hashlib.sha256(b).hexdigest()


def sha(p):
    return sha_b(open(p, "rb").read())


def arg(name, default):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


def register(path):
    reg = {}
    for line in open(path, encoding="utf-8"):
        m = re.match(r"^\| ([A-Z0-9]+-[0-9]+[a-z]?) \|", line)
        if not m:
            continue
        cells = [c.strip() for c in line.rstrip("\n").split("|")]
        if len(cells) >= 8 and m.group(1) not in reg:
            reg[m.group(1)] = (cells[3], cells[6])
    return reg


def main():
    report = arg("--report", "publication/2026-12/TECHNICAL_REPORT.md")
    repro = arg("--repro-dir", "data/lab/d2_repro")
    regp = arg("--register", "publication/2026-12/CLAIMS_REGISTER.md")
    vm = json.load(open(VM))
    fails = []
    text = open(report, encoding="utf-8").read()
    # S0
    if text.count(BEGIN) != 1 or text.count(END) != 1:
        print("FAIL S0 markers"); return 1
    b0, b1 = text.index(BEGIN), text.index(END) + len(END) + 1
    block = text[b0:b1]
    if text.find("<!-- D2-SECTION-7-END -->") > b0:
        fails.append("S0 block not after Section-7 end marker")
    notes = [l for l in text.splitlines(True) if l.startswith(NOTE_PREFIX)]
    if len(notes) != 1:
        fails.append("S0 expected exactly one Section-10 header note, found %d" % len(notes))
    else:
        pre = text[:b0 - 1] + text[b1:]
        pre = pre.replace(notes[0], "", 1)
        if sha_b(pre.encode("utf-8")) != vm["pre_task_report_sha256"]:
            fails.append("S0 report outside Section 10 and its note differs from the pre-task text")
        elif "--no-chain" not in sys.argv:
            # C1: chain the latest pre-existing section checker (D2 r7) on the reconstructed pre-task copy
            import subprocess, tempfile
            with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8") as fh:
                fh.write(pre)
            r = subprocess.run([sys.executable, "-I", "sim/lab/d2_report/check_section3_b4k.py", "--report", fh.name],
                               capture_output=True, text=True)
            os.unlink(fh.name)
            print("C1 chained check_section3_b4k.py on reconstructed pre-task copy: exit %d" % r.returncode)
            if r.returncode != 0:
                fails.append("C1 chained check_section3_b4k.py fails on the reconstructed pre-task copy")
    for k, p in (("register_sha256", regp), ("article_sha256", "publication/2026-12/POPULAR_SCIENCE_ARTICLE.md")):
        if os.path.exists(p) and sha(p) != vm[k] and "--register" not in sys.argv:
            fails.append("S0 %s changed" % p)
    reg = register(regp)
    lines = block.splitlines()
    units, in_u10 = [], False
    for i, l in enumerate(lines):
        if l.startswith("### "):
            in_u10 = l.startswith("### 10.5")
        if l.startswith("- ") or (l.startswith("| ") and not l.startswith("| ---") and not re.match(r"^\| (Item|Gap|Row) \|", l)):
            units.append((i, l, in_u10))
    u10_rows = {m.group(1) for _, l, u in units if u for m in [re.match(r"^\| (U10-\d+) \|", l)] if m}
    for i, l, u in units:
        # L1
        labs = re.findall(r"\*\*\[([A-Z_]+)\]\*\*", l)
        if len(labs) != 1 or labs[0] not in LABELS:
            fails.append("L1 line %d: need exactly one valid bold label: %s" % (i, l[:80]))
        # R1
        cites = re.findall(r"\[reg: ([^\]]*)\]", l)
        for c in cites:
            parts = [x.strip() for x in c.split(";")]
            if len(parts) != 3:
                fails.append("R1 malformed citation %r" % c); continue
            if parts[0] not in reg:
                fails.append("R1 unknown register id %s" % parts[0])
            elif (parts[1], parts[2]) != reg[parts[0]]:
                fails.append("R1 %s cited as %s; %s, register says %s; %s" % ((parts[0], parts[1], parts[2]) + reg[parts[0]]))
        unreg = re.findall(r"\[unreg: (U10-\d+)\]", l)
        for r in unreg:
            if r not in u10_rows:
                fails.append("R1 cited row %s does not exist" % r)
        if not u and not cites and not unreg:
            fails.append("R1 line %d cites nothing: %s" % (i, l[:80]))
    # R3: reviewed-wording above register status
    for i, l in enumerate(lines):
        s = re.sub(r"\[reg: [^\]]*\]", "", l)
        s = s.replace("UNREVIEWED", "")
        if re.search(r"(?i)\breviewed\b|verified by review|peer[- ]review|independently verified|cross-provider confirmed", s):
            fails.append("R3 line %d uses review wording above the register status: %s" % (i, l[:80]))
    # H1
    hashes = vm["hashes"]
    for h in set(re.findall(r"\b[0-9a-f]{64}\b", block)):
        if h not in hashes.values():
            fails.append("H1 hash %s… not in the value map" % h[:12])
    for p, h in hashes.items():
        if not os.path.exists(p) or sha(p) != h:
            fails.append("H1 %s does not have SHA-256 %s…" % (p, h[:12]))
        elif h not in block:
            fails.append("H1 hash of %s not quoted in the block" % p)
    pr = os.path.join(repro, "PREREG.sha256.txt")
    if not os.path.exists(pr) or open(pr).read().split()[0] != hashes.get("data/lab/d2_repro/PREREG.md"):
        fails.append("H1 PREREG.sha256.txt does not record the quoted PREREG hash")
    # V1/V2
    vpath = os.path.join(repro, "verdicts.csv")
    vrows = {r["item"]: r for r in csv.DictReader(open(vpath))} if os.path.exists(vpath) else {}
    for i, l, u in units:
        m = re.match(r"^\| (R\d) \|", l)
        if not m:
            continue
        item = m.group(1)
        cells = [c.strip() for c in l.split("|")]
        verdict = cells[4]
        logm = re.search(r"`data/lab/d2_repro/(cmp_R\d\.txt)`", cells[3])
        if verdict.split(" (")[0] not in VERDICTS:
            fails.append("V2 %s verdict %r is not a pre-registered category" % (item, verdict))
        if item not in vrows or vrows[item]["verdict"] != verdict:
            fails.append("V1 %s verdict %r not backed by verdicts.csv" % (item, verdict))
        lp = os.path.join(repro, logm.group(1)) if logm else None
        if not lp or not os.path.exists(lp):
            fails.append("V1 %s verdict not backed by an existing comparison log" % item)
        elif ("VERDICT %s: %s" % (item, verdict)) not in open(lp).read():
            fails.append("V1 %s comparison log %s does not end in VERDICT %s" % (item, lp, verdict))
    for item in vm["items"]:
        if not any(re.match(r"^\| %s \|" % item, l) for _, l, _ in units):
            fails.append("V1 audit row %s missing" % item)
    # V3 (revision r1, review F3): the timestamped confirmation run in <repro>/rev1 exists, every item record checked
    # the frozen PREREG hash at its start, carries UTC start/end and no operational failure, and its verdicts equal the
    # verdicts of record and the 'VERDICT Rn:' lines of its own comparison logs.
    rdir = os.path.join(repro, "rev1")
    try:
        runs = json.load(open(os.path.join(rdir, "runs.json")))
        rv = {r["item"]: r["verdict"] for r in csv.DictReader(open(os.path.join(rdir, "verdicts.csv")))}
    except (OSError, ValueError) as e:
        runs, rv = {}, {}
        fails.append("V3 confirmation-run records unreadable: %s" % e)
    for item in vm["items"]:
        r = runs.get(item)
        if not r or r.get("prereg_sha256_at_start") != vm["hashes"]["data/lab/d2_repro/PREREG.md"] \
                or not r.get("utc_start") or not r.get("utc_end") or r.get("opfail"):
            fails.append("V3 %s confirmation-run record missing, without timestamps, or with a different PREREG hash" % item)
        if rv.get(item) != vrows.get(item, {}).get("verdict"):
            fails.append("V3 %s confirmation verdict %r differs from the verdict of record" % (item, rv.get(item)))
        lp = os.path.join(rdir, "cmp_%s.txt" % item)
        if not os.path.exists(lp) or ("VERDICT %s: %s" % (item, rv.get(item))) not in open(lp).read():
            fails.append("V3 %s confirmation verdict not backed by its comparison log" % item)
    for f in fails:
        print("FAIL", f)
    print("check_section10: %d units, %d failures -> %s" % (len(units), len(fails), "FAIL" if fails else "PASS"))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
