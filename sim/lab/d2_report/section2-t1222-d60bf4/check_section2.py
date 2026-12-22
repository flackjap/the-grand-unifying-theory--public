#!/usr/bin/env python3
"""Checker for the standalone Section 2 draft (task t1222-d60bf4). Rules (PREREG §7):
L label, R register quoting, U unreg rows, A attribution completeness and class placement,
C conflicts present, Q CSV locators hold their quotes (r1), N N3 sentence, K reference keys, P premises in DERIVATION units,
H TR/register/article unchanged, S data hashes, G no generalisation to the foundational hypothesis.
Exit 0 = PASS, 1 = FAIL.  Run from the repository root.
"""
import argparse, csv, hashlib, json, re, sys
from pathlib import Path

KINDS = ["ESTABLISHED", "MODEL_ASSUMPTION", "DERIVATION", "CONDITIONAL_CONSTRUCTION", "NUMERICAL_OBSERVATION", "HYPOTHESIS", "OPEN_QUESTION"]
STATUSES = {"UNREVIEWED", "REVIEWED-SAME-PROVIDER", "REVIEWED-CROSS-PROVIDER", "RETRACTED"}
PRE = {"publication/2026-12/TECHNICAL_REPORT.md": "a2fb8c294bfe155396f300a988b34d9bbd36ea7284098f807d52279f0201124a",
       "publication/2026-12/CLAIMS_REGISTER.md": "c2b537924155aa61b3b669550b33a057d4096be4f8d568befe16f8ae0d88c1ab",
       "publication/2026-12/POPULAR_SCIENCE_ARTICLE.md": "e16d654b87a6990fbffe4775be5929512b41422ca10a8d928074afaa886a5172"}
N3 = "N3 scope: model-specific results and failures say nothing about the foundational Dynamic-Space Hypothesis"
CLASS_HEAD = {"CL1": "### 2.2", "CL2": "### 2.3", "CL3": "### 2.4", "CL4": "### 2.5", "CL5": "### 2.6"}
BANNED = ["refutes the dynamic-space hypothesis", "falsifies the foundational", "rules out the foundational", "excludes the foundational"]
TAG = re.compile(r"\[reg: ([A-Z0-9]+-[0-9]+); ([A-Z_]+); ([A-Z-]+)\]")


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def entries(text):
    out = {}
    for line in text.split("\n"):
        if not line.startswith("| "):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 6 or cells[0] in out or not re.fullmatch(r"[A-Z0-9]+-[0-9]+", cells[0]):
            continue
        k = next((i for i in range(2, len(cells)) if cells[i] in KINDS), None)
        if k is None:
            continue
        s = next((i for i in range(k + 1, len(cells)) if cells[i] in STATUSES), None)
        if s is None:
            continue
        out[cells[0]] = (cells[k], cells[s])
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--draft", default="research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md")
    ap.add_argument("--register", default="publication/2026-12/CLAIMS_REGISTER.md")
    ap.add_argument("--report", default="publication/2026-12/TECHNICAL_REPORT.md")
    ap.add_argument("--references", default="publication/2026-12/REFERENCES.md")
    ap.add_argument("--data", default="data/lab/d2_report/section2-t1222-d60bf4")
    a = ap.parse_args()
    fails = []
    draft = Path(a.draft).read_text()
    reg = entries(Path(a.register).read_text())
    # H
    for p, h in PRE.items():
        q = {"publication/2026-12/TECHNICAL_REPORT.md": a.report, "publication/2026-12/CLAIMS_REGISTER.md": a.register}.get(p, p)
        if sha(q) != h:
            fails.append(("H", "%s differs from its pre-task SHA-256" % p))
    # S
    for line in (Path(a.data) / "SHA256SUMS.txt").read_text().split("\n"):
        if line.strip():
            h, name = line.split("  ", 1)
            if sha(Path(a.data) / name) != h:
                fails.append(("S", "%s hash mismatch" % name))
    # units
    units = [l for l in draft.split("\n") if l.startswith("- ") or (l.startswith("| ") and "**[" in l)]
    body = [l for l in draft.split("\n") if l.startswith("- ") or (l.startswith("| ") and not l.startswith("| Layer") and not l.startswith("| Row") and not l.startswith("|---"))]
    unreg_rows = {}
    for l in draft.split("\n"):
        m = re.match(r"\| (U2-\d+) \|", l)
        if m:
            unreg_rows[m.group(1)] = l
    for l in body:
        if re.match(r"\| U2-\d+ \|", l):
            continue
        labels = re.findall(r"\*\*\[([A-Z_]+)\]\*\*", l)
        if len(labels) != 1 or labels[0] not in KINDS:
            fails.append(("L", "unit needs exactly one valid label: %s" % l[:80]))
            continue
        if labels[0] == "DERIVATION" and "remises" not in l:
            fails.append(("P", "DERIVATION unit without premises: %s" % l[:80]))
        low = l.lower()
        for b in BANNED:
            if b in low:
                fails.append(("G", "generalisation phrase '%s'" % b))
    # R (tightened in revision r1, deviation D6: every '[reg: ...]' bracket must match TAG exactly)
    for br in re.findall(r"\[reg:[^\]]*\]", draft):
        if not TAG.fullmatch(br):
            fails.append(("R", "malformed register citation %s" % br[:80]))
    for rid, k, s in TAG.findall(draft):
        if rid not in reg:
            fails.append(("R", "%s not in register" % rid))
        elif reg[rid] != (k, s):
            fails.append(("R", "%s quoted %s; %s, register %s; %s" % (rid, k, s, reg[rid][0], reg[rid][1])))
    # U
    cited = set(re.findall(r"\[unreg: (U2-\d+)\]", draft))
    for u in sorted(cited - set(unreg_rows)):
        fails.append(("U", "%s cited without a row" % u))
    for u in sorted(set(unreg_rows) - cited):
        fails.append(("U", "row %s never cited" % u))
    # A
    ma = {i for i, ks in reg.items() if ks[0] == "MODEL_ASSUMPTION"}
    inv_attr = json.loads((Path(__file__).resolve().parent / "statements.json").read_text())["attribution"]
    rows = list(csv.DictReader(open(Path(a.data) / "assumption_attribution.csv")))
    seen = {}
    for r in rows:
        seen.setdefault(r["register_id"], []).append(r)
    for i in sorted(ma):
        if len(seen.get(i, [])) != 1:
            fails.append(("A", "%s has %d attribution rows" % (i, len(seen.get(i, [])))))
    # tightened in revision r1 (deviation D6): no row for a non-MODEL_ASSUMPTION id, Kind and
    # Status must equal the register, and the class must equal the frozen inventory's attribution
    for i, rs in seen.items():
        for r in rs:
            if i not in ma or r["kind"] != "MODEL_ASSUMPTION":
                fails.append(("A", "%s is not a MODEL_ASSUMPTION register row (kind %s)" % (i, r["kind"])))
            elif r["status"] != reg[i][1]:
                fails.append(("A", "%s status %s, register %s" % (i, r["status"], reg[i][1])))
            elif r["class"] != inv_attr.get(i, [None])[0]:
                fails.append(("A", "%s class %s differs from statements.json (%s)" % (i, r["class"], inv_attr.get(i, [None])[0])))
    for i, rs in seen.items():
        if i not in ma:
            continue
        r = rs[0]
        if r["class"] == "UNATTRIBUTED":
            if not r["reason"].strip() or i not in draft:
                fails.append(("A", "%s unattributed without reason or not named in the draft" % i))
            continue
        if r["class"] not in CLASS_HEAD:
            fails.append(("A", "%s has unknown class %s" % (i, r["class"])))
            continue
        start = draft.find(CLASS_HEAD[r["class"]])
        end = draft.find("\n### ", start + 1)
        if "reg: %s;" % i not in draft[start:end]:
            fails.append(("A", "%s (class %s) not in the %s register" % (i, r["class"], r["class"])))
    # C
    for r in csv.DictReader(open(Path(a.data) / "pairwise_comparison.csv")):
        if r["verdict"] != "CONFLICT":
            continue
        # tightened after NC04 (deviation D3 in REPORT.md): the pair ID must sit on a line
        # that says CONFLICT and carries both locators verbatim
        if not any(("CONFLICT" in l and r["pair_id"] in l and "`%s`" % r["a_locator"] in l and "`%s`" % r["b_locator"] in l)
                   for l in draft.split("\n")):
            fails.append(("C", "conflict %s not reported with both locators" % r["pair_id"]))
    # Q (added in revision r1, deviation D6, after review finding F1): every locator in the
    # pairwise CSV names a line of its file that contains the recorded quote verbatim
    cache = {}
    for r in csv.DictReader(open(Path(a.data) / "pairwise_comparison.csv")):
        for side in ("a", "b"):
            fn, ln = r[side + "_locator"].rsplit(":", 1)
            src = {"publication/2026-12/TECHNICAL_REPORT.md": a.report, "publication/2026-12/CLAIMS_REGISTER.md": a.register}.get(fn, fn)
            if src not in cache:
                cache[src] = Path(src).read_text().split("\n")
            lines = cache[src]
            if not ln.isdigit() or not (1 <= int(ln) <= len(lines)) or r[side + "_quote"] not in lines[int(ln) - 1]:
                fails.append(("Q", "%s %s_locator %s does not hold its quote" % (r["pair_id"], side, r[side + "_locator"])))
                continue
            sid = r[side + "_source"]
            if sid.startswith("REG:") and not lines[int(ln) - 1].startswith("| %s |" % sid[4:]):
                fails.append(("Q", "%s %s_locator %s is not the row of %s" % (r["pair_id"], side, r[side + "_locator"], sid)))
            if not sid.startswith("REG:"):
                sec = sid[3:] if sid.startswith("NS:") else sid[1:]
                head = next((j for j, l in enumerate(lines) if l.startswith("### %s " % sec)), None)
                nxt = next((j for j in range((head or 0) + 1, len(lines)) if re.match(r"#{2,3} ", lines[j])), len(lines))
                if head is None or not (head < int(ln) - 1 < nxt):
                    fails.append(("Q", "%s %s_locator %s is outside section %s" % (r["pair_id"], side, r[side + "_locator"], sid)))
    # N
    if N3 not in draft:
        fails.append(("N", "N3 sentence missing"))
    # K
    refs = Path(a.references).read_text()
    ok = set()
    for l in refs.split("\n"):
        c = [x.strip() for x in l.strip().strip("|").split("|")]
        if len(c) > 4 and "Content checked" in c[4]:
            ok.add(c[0])
    for key in re.findall(r"key `([A-Za-z0-9]+)`|\(key `([A-Za-z0-9]+)`", draft):
        k = key[0] or key[1]
        if k not in ok:
            fails.append(("K", "reference key %s is not a content-checked key" % k))
    for k in re.findall(r"`([A-Z][A-Za-z]+[0-9]{4})`", draft):
        if k not in ok:
            fails.append(("K", "reference key %s is not a content-checked key" % k))
    for c, m in fails:
        print("FAIL %s: %s" % (c, m))
    print("RESULT: %s (%d failures; rules %s)" % ("PASS" if not fails else "FAIL", len(fails), ",".join(sorted({c for c, _ in fails})) or "-"))
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
