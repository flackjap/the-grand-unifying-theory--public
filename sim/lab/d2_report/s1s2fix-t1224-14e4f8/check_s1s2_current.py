#!/usr/bin/env python3
"""Additive current-snapshot checker for the revised Section 1 and Section 2 drafts (task t1224-14e4f8, D2 r29).

It never pins the publication files to a past hash; it records the SHA-256 of every input it reads.
Rules:
  Q1  every S1 quotation  ⟦text⟧[loc: path:line]  is a verbatim substring of that line of that file
  Q2  every S2 locator `path.md:N` (and a bare continuation ':N' in the same line, same file) names an existing line;
      every "double-quoted" string that follows a locator on the same line, before the next locator, is a verbatim
      substring of that locator's line; a register locator followed by ', ID' must point at the row of that ID
  B   the S1 §1.7 basis cells 'TR line 45' and 'TR §3.3, lines 75–84' name the lines they describe
  R   every [reg: ID; KIND; STATUS] tag in either draft equals the Kind and Status of the live register row of ID
      (first main-table row whose first cell is ID; an ID with two main-table rows that disagree is a failure)
  RL  every Role(s) cell of the §2.2–§2.6 register rows of S2 is well formed: '—', or role terms from the
      neutrality standard §2.1 vocabulary, each `BACKTICKED`, optionally followed by one '(qualifier)', joined by ' + '
  N2  a §2.2–§2.6 row whose Content names a finite window, box, grid, stopping rule or fixed point count, and whose
      Role(s) cell is not '—', must include `COMPUTATIONAL` (neutrality standard N2 and §2.1)
Exit 0 = PASS, 1 = FAIL. Run from the repository root:
    python3 -I sim/lab/d2_report/s1s2fix-t1224-14e4f8/check_s1s2_current.py [--s1 P] [--s2 P] [--register P] [--log P]
"""
import argparse, hashlib, re, sys
from pathlib import Path

KINDS = ["ESTABLISHED", "MODEL_ASSUMPTION", "DERIVATION", "CONDITIONAL_CONSTRUCTION", "NUMERICAL_OBSERVATION", "HYPOTHESIS", "OPEN_QUESTION"]
STATUSES = {"UNREVIEWED", "REVIEWED-SAME-PROVIDER", "REVIEWED-CROSS-PROVIDER", "CONTESTED", "RETRACTED"}
ROLES = ["IMPOSED", "INHERITED", "COMPUTATIONAL", "DERIVED", "EMPIRICAL", "UNKNOWN / NOT ESTABLISHED", "NOT APPLICABLE"]
TAG = re.compile(r"\[reg: ([A-Z0-9]+-[0-9]+); ([A-Z_]+); ([A-Z-]+)\]")
Q1 = re.compile(r"⟦([^⟦⟧]*)⟧\[loc: ([^\]:]+):(\d+)\]")
LOC = re.compile(r"`([A-Za-z0-9_./-]+\.md):(\d+)`|(?<![\w`$])(:)(\d+)\b")
DQ = re.compile(r'"([^"]+)"')
ROLE_TERM = r"`(?:%s)`(?: \([^()]*\))?" % "|".join(re.escape(r) for r in ROLES)
ROLE_CELL = re.compile(r"^(?:—|%s(?: \+ %s)*)$" % (ROLE_TERM, ROLE_TERM))
N2_WORDS = re.compile(r"finite window|\bbox(?:es)?\b|\bgrids?\b|stopping rule|fixed point counts", re.I)
SECTION2_DEFAULT = "research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


class Files:
    def __init__(self, overrides):
        self.cache, self.over, self.read = {}, overrides, {}

    def lines(self, path):
        real = self.over.get(path, path)
        if real not in self.cache:
            self.cache[real] = Path(real).read_text(encoding="utf-8").split("\n")
            self.read[path if path == real else "%s (as %s)" % (real, path)] = sha(real)
        return self.cache[real]


def register_rows(lines):
    rows = {}
    for n, line in enumerate(lines, 1):
        if not line.startswith("| "):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not cells or not re.fullmatch(r"[A-Z0-9]+-[0-9]+", cells[0]):
            continue
        k = next((i for i in range(2, len(cells)) if cells[i] in KINDS), None)
        if k is None:
            continue
        s = next((i for i in range(k + 1, len(cells)) if cells[i] in STATUSES), None)
        if s is None:
            continue
        rows.setdefault(cells[0], []).append((n, cells[k], cells[s]))
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--s1", default="research/track-d/D2-section1-t1222-d40302/SECTION1_DRAFT.md")
    ap.add_argument("--s2", default=SECTION2_DEFAULT)
    ap.add_argument("--register", default="publication/2026-12/CLAIMS_REGISTER.md")
    ap.add_argument("--report", default="publication/2026-12/TECHNICAL_REPORT.md")
    ap.add_argument("--log", default=None)
    a = ap.parse_args()
    over = {"publication/2026-12/CLAIMS_REGISTER.md": a.register, "publication/2026-12/TECHNICAL_REPORT.md": a.report,
            SECTION2_DEFAULT: a.s2}
    F = Files(over)
    fails, counts = [], {k: 0 for k in ("Q1", "Q2-loc", "Q2-quote", "Q2-id", "B", "R", "RL", "N2")}
    s1 = F.lines(a.s1) if a.s1 not in over else F.lines(a.s1)
    s2 = F.lines(SECTION2_DEFAULT)
    # Q1
    for n, line in enumerate(s1, 1):
        for m in Q1.finditer(line):
            counts["Q1"] += 1
            path, ln = m.group(2), int(m.group(3))
            src = F.lines(path)
            if ln < 1 or ln > len(src) or m.group(1) not in src[ln - 1]:
                fails.append(("Q1", "S1:%d quote not verbatim at %s:%d: %.60s" % (n, path, ln, m.group(1))))
    # Q2 (S2 bullets only; tables carry no locators)
    regpath = "publication/2026-12/CLAIMS_REGISTER.md"
    for n, line in enumerate(s2, 1):
        if not line.startswith("- "):
            continue
        toks = []
        for m in LOC.finditer(line):
            toks.append((m.start(), m.end(), m.group(1), m.group(2) or m.group(4)))
        cur = None
        for i, (st, en, path, ln) in enumerate(toks):
            if path is None:
                if cur is None:
                    continue
                path = cur
            cur = path
            ln = int(ln)
            src = F.lines(path)
            counts["Q2-loc"] += 1
            if ln < 1 or ln > len(src) or not src[ln - 1].strip():
                fails.append(("Q2", "S2:%d locator %s:%d is missing or blank" % (n, path, ln)))
                continue
            seg = line[en: toks[i + 1][0] if i + 1 < len(toks) else len(line)]
            if path == regpath:
                mid = re.match(r"`?,? *(?:\()?([A-Z][A-Z0-9]*-[0-9]+)\b", seg)
                if mid:
                    counts["Q2-id"] += 1
                    if not src[ln - 1].startswith("| %s |" % mid.group(1)):
                        fails.append(("Q2", "S2:%d %s:%d is not the row of %s" % (n, path, ln, mid.group(1))))
            for q in DQ.finditer(seg):
                counts["Q2-quote"] += 1
                if q.group(1) not in src[ln - 1]:
                    fails.append(("Q2", "S2:%d quote not verbatim at %s:%d: %.60s" % (n, path, ln, q.group(1))))
    # B
    tr = F.lines("publication/2026-12/TECHNICAL_REPORT.md")
    for n, line in enumerate(s1, 1):
        if line.startswith("| U1-8 |"):
            counts["B"] += 1
            m = re.search(r"TR line (\d+) \|", line)
            if not m or "one candidate model class, not the foundational Dynamic-Space Hypothesis" not in tr[int(m.group(1)) - 1]:
                fails.append(("B", "S1:%d U1-8 TR line does not hold the CL1 candidate-class statement" % n))
        if line.startswith("| U1-9 |"):
            counts["B"] += 1
            m = re.search(r"TR §3\.3, lines (\d+)–(\d+) \|", line)
            ok = bool(m) and tr[int(m.group(1)) - 1].startswith("| X0 ansatz |") and "Result type" in tr[int(m.group(2)) - 1]
            if not ok:
                fails.append(("B", "S1:%d U1-9 range does not span the X0 row to the result-type line" % n))
    # R
    rows = register_rows(F.lines(regpath))
    for name, txt in (("S1", s1), ("S2", s2)):
        for n, line in enumerate(txt, 1):
            for br in re.findall(r"\[reg:[^\]]*\]", line):
                counts["R"] += 1
                m = TAG.fullmatch(br)
                if not m:
                    fails.append(("R", "%s:%d malformed tag %s" % (name, n, br)))
                    continue
                rid, k, s = m.groups()
                r = rows.get(rid)
                if not r:
                    fails.append(("R", "%s:%d %s not in register" % (name, n, rid)))
                elif len({(x[1], x[2]) for x in r}) != 1:
                    fails.append(("R", "%s:%d %s has disagreeing register rows %s" % (name, n, rid, r)))
                elif (r[0][1], r[0][2]) != (k, s):
                    fails.append(("R", "%s:%d %s tagged %s; %s, register %s; %s (line %d)" % (name, n, rid, k, s, r[0][1], r[0][2], r[0][0])))
    # RL, N2
    sec = None
    for n, line in enumerate(s2, 1):
        if line.startswith("### "):
            sec = line[4:7]
        if sec not in ("2.2", "2.3", "2.4", "2.5", "2.6") or not line.startswith("| ") or line.startswith("| Layer") or line.startswith("|---"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        counts["RL"] += 1
        if len(cells) != 4:
            fails.append(("RL", "S2:%d register row has %d cells" % (n, len(cells))))
            continue
        role = cells[2]
        if not ROLE_CELL.fullmatch(role):
            fails.append(("RL", "S2:%d Role(s) cell malformed: %s" % (n, role)))
        if role != "—" and N2_WORDS.search(cells[1]):
            counts["N2"] += 1
            if "`COMPUTATIONAL`" not in role:
                fails.append(("N2", "S2:%d Content names a computational choice but Role(s) lacks COMPUTATIONAL: %s" % (n, role)))
    out = []
    out.append("check_s1s2_current.py (task t1224-14e4f8)")
    out.append("COUNTS: " + " ".join("%s=%d" % kv for kv in counts.items()))
    for p, h in sorted(F.read.items()):
        out.append("INPUT_SHA256 %s  %s" % (h, p))
    for r, msg in fails:
        out.append("FAIL [%s] %s" % (r, msg))
    out.append("RESULT: %s" % ("PASS" if not fails else "FAIL (%d; rules %s)" % (len(fails), ",".join(sorted({r for r, _ in fails})))))
    text = "\n".join(out) + "\n"
    sys.stdout.write(text)
    if a.log:
        Path(a.log).write_text(text, encoding="utf-8")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
