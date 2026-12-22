#!/usr/bin/env python3
"""Checker for the standalone Section 1 draft (task t1222-d40302). Rules (PREREG §5):
X headings, L label, SC scope tag, Q verbatim quotes at locators, T translations, R register citations,
U unreg rows, C class IDs, P premises in DERIVATION units, E ESTABLISHED units, N N3 quote,
G forbidden verdict phrases, H publication files unchanged, S data hashes.
Exit 0 = PASS, 1 = FAIL. Run from the repository root:
    python3 -I sim/lab/d2_report/section1-t1222-d40302/check_section1.py
"""
import argparse, hashlib, re, sys
from pathlib import Path

ROOT = Path.cwd().resolve()
KINDS = ["ESTABLISHED", "MODEL_ASSUMPTION", "DERIVATION", "CONDITIONAL_CONSTRUCTION", "NUMERICAL_OBSERVATION", "HYPOTHESIS", "OPEN_QUESTION"]
STATUSES = {"UNREVIEWED", "REVIEWED-SAME-PROVIDER", "REVIEWED-CROSS-PROVIDER", "RETRACTED"}
PRE = {"publication/2026-12/TECHNICAL_REPORT.md": "5ce6df7ba3c0cc4fb72203b62360b80c744cf4551c0cba7feb9bedab540a11d4",
       "publication/2026-12/POPULAR_SCIENCE_ARTICLE.md": "e16d654b87a6990fbffe4775be5929512b41422ca10a8d928074afaa886a5172",
       "publication/2026-12/CLAIMS_REGISTER.md": "65b1d02d4ad682eae5eba6c4433db3cbfcd5147f923fd72a97619bc429bd485c",
       "publication/2026-12/REFERENCES.md": "09ad8f24df67c175520e7e443f7b7fe676502b0a0e4e81e2d6ec3f93fd88deb8"}
N3_TEXT = ("Positive and negative results are scoped to their stated assumptions, mathematical model class, numerical regime, "
           "and evidence. Even rigorous no-go theorems are conditional on their assumptions. A broader exclusion requires an "
           "explicit argument that the excluded class or assumptions cover the broader hypothesis.")
N3_LOC = "docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md:16"
SERBIAN = ("docs/Hipoteza_", "docs/Sinteza_")
TAG = re.compile(r"\[reg: ([A-Z0-9]+-[0-9]+); ([A-Z_]+); ([A-Z-]+)\]")
QUOTE = re.compile(r"⟦([^⟦⟧]*)⟧(\[loc: ([^\]:]+):(\d+)(?:-(\d+))?\])?")
ABBREV = {"e.g.", "i.e.", "cf.", "eq.", "eqs.", "ref.", "refs.", "sec.", "vs.", "al.", "fig.", "no.",
          "approx.", "resp.", "st.", "dr.", "prof.", "etc."}
G_H = re.compile(r"\b(?:foundational hypothesis|dynamic-space hypothesis|the hypothesis|space itself|foundational)\b", re.I)
VERB = (r"support(?:s|ed|ing)?|confirm(?:s|ed|ing|ation)?|validat(?:e|es|ed|ing)|refut(?:e|es|ed|ing)|rul(?:e|es|ed|ing) out|"
        r"exclud(?:e|es|ed|ing)|falsif(?:y|ies|ied|ying)|prov(?:e|es|ed|en|ing)|disprov(?:e|es|ed|en|ing)|"
        r"demonstrat(?:e|es|ed|ing)|establish(?:es|ed|ing)?")
G_V = re.compile(r"\b(?:" + VERB + r")\b", re.I)
G_NEG = re.compile(r"\b(?:not|no|cannot|nothing|neither|nor|never|without)\b", re.I)
G_DIRECT = re.compile(r"\b(?:" + VERB + r")\s+the\s+(?:foundational|dynamic-space)\s+hypothesis", re.I)
G_PASSIVE = re.compile(r"(?:foundational|dynamic-space)\s+hypothesis\s+(is|was|has been)\s+(not\s+)?(?:" + VERB + r")\b", re.I)
DIRECT_OK = ("not ", "cannot ", "does not ", "do not ", "did not ", "nor ")


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def split_sentences(line):
    out, start = [], 0
    for m in re.finditer(r"(?<=[.!?])\s+", line):
        before = line[start:m.start()].split()
        tok = before[-1] if before else ""
        if tok.lstrip("(*").lower() in ABBREV:
            continue
        out.append(line[start:m.start()])
        start = m.end()
    out.append(line[start:])
    return [s for s in out if s.strip()]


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


def check_quote(text, path, n, m, fails):
    p = (ROOT / path).resolve()
    if ROOT not in p.parents or not p.is_file():
        fails.append(("Q", "locator path not found: %s" % path))
        return
    lines = p.read_text(encoding="utf-8").split("\n")
    n, m = int(n), int(m) if m else int(n)
    if n < 1 or m > len(lines) or m < n:
        fails.append(("Q", "locator out of range: %s:%d-%d" % (path, n, m)))
        return
    hay = " ".join(lines[n - 1:m])
    if text not in hay:
        fails.append(("Q", "quote not verbatim at %s:%d: %s" % (path, n, text[:60])))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--draft", default="research/track-d/D2-section1-t1222-d40302/SECTION1_DRAFT.md")
    ap.add_argument("--register", default="publication/2026-12/CLAIMS_REGISTER.md")
    ap.add_argument("--report", default="publication/2026-12/TECHNICAL_REPORT.md")
    ap.add_argument("--section2", default="research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md")
    ap.add_argument("--data", default="data/lab/d2_report/section1-t1222-d40302")
    a = ap.parse_args()
    fails = []
    draft = Path(a.draft).read_text(encoding="utf-8")
    dlines = draft.split("\n")
    reg = entries(Path(a.register).read_text(encoding="utf-8"))
    # H
    subst = {"publication/2026-12/TECHNICAL_REPORT.md": a.report, "publication/2026-12/CLAIMS_REGISTER.md": a.register}
    for p, h in PRE.items():
        if sha(subst.get(p, p)) != h:
            fails.append(("H", "%s differs from its pre-task SHA-256" % p))
    # S
    sums = Path(a.data) / "SHA256SUMS.txt"
    if not sums.is_file():
        fails.append(("S", "SHA256SUMS.txt missing"))
    else:
        for line in sums.read_text().split("\n"):
            if line.strip() and not line.startswith("#"):
                h, name = line.split("  ", 1)
                f = Path(a.data) / name if not name.startswith(("publication/", "research/", "sim/")) else Path(name)
                if not f.is_file() or sha(f) != h:
                    fails.append(("S", "%s hash mismatch" % name))
    # X
    heads = [l[:7] for l in dlines if re.match(r"### 1\.[0-9]", l)]
    if heads != ["### 1.%d" % i for i in range(1, 8)]:
        fails.append(("X", "subsection headings are %s" % heads))
    # units
    units = [l for l in dlines if l.startswith("- ") or (l.startswith("| ") and "**[" in l)]
    rows = {}
    for l in dlines:
        mm = re.match(r"\| (U1-\d+) \|", l)
        if mm:
            if mm.group(1) in rows:
                fails.append(("U", "duplicate row %s" % mm.group(1)))
            rows[mm.group(1)] = l
    for l in units:
        labels = re.findall(r"\*\*\[([A-Z_]+)\]\*\*", l)
        if len(labels) != 1 or labels[0] not in KINDS:
            fails.append(("L", "unit needs exactly one valid label: %s" % l[:80]))
            continue
        if not re.search(r"\[scope: [^\]\s][^\]]*\]", l):
            fails.append(("SC", "unit without scope tag: %s" % l[:80]))
        if labels[0] == "DERIVATION" and "remises" not in l:
            fails.append(("P", "DERIVATION unit without premises: %s" % l[:80]))
        if labels[0] == "ESTABLISHED" and not any(reg.get(i, ("",))[0] == "ESTABLISHED" for i, _, _ in TAG.findall(l)):
            fails.append(("E", "ESTABLISHED unit without an ESTABLISHED register entry: %s" % l[:80]))
        # T
        locs = [q[2] for q in QUOTE.findall(l) if q[1]]
        if any(p.startswith(SERBIAN) for p in locs) and "[author's translation:" not in l:
            fails.append(("T", "Serbian quote without author's translation: %s" % l[:80]))
        # G (quotations exempt)
        bare = QUOTE.sub(" ", l)
        for s in split_sentences(bare):
            if G_H.search(s) and G_V.search(s) and not G_NEG.search(s):
                fails.append(("G", "verdict sentence without negation: %s" % s[:100]))
            for mm in G_DIRECT.finditer(s):
                pre = s[:mm.start()].lower()
                if not pre.endswith(DIRECT_OK):
                    fails.append(("G", "direct verdict phrase: %s" % mm.group(0)[:80]))
            for mm in G_PASSIVE.finditer(s):
                if not mm.group(2):
                    fails.append(("G", "passive verdict phrase: %s" % mm.group(0)[:80]))
    # Q
    if draft.count("⟦") != draft.count("⟧"):
        fails.append(("Q", "unbalanced quotation brackets"))
    for text, loc, path, n, m in QUOTE.findall(draft):
        if not loc:
            fails.append(("Q", "quotation without locator: %s" % text[:60]))
            continue
        check_quote(text, path, n, m, fails)
    for text, *_ in QUOTE.findall(draft):
        if "author's translation" in text:
            fails.append(("T", "translation inside a quotation"))
    # N
    if not any(t == N3_TEXT and "%s:%s" % (p, n) == N3_LOC for t, _, p, n, _ in QUOTE.findall(draft)):
        fails.append(("N", "N3 quotation with locator %s missing" % N3_LOC))
    # R
    for br in re.findall(r"\[reg:[^\]]*\]", draft):
        if not TAG.fullmatch(br):
            fails.append(("R", "malformed register citation %s" % br[:80]))
    for rid, k, s in TAG.findall(draft):
        if rid not in reg:
            fails.append(("R", "%s not in register" % rid))
        elif reg[rid] != (k, s):
            fails.append(("R", "%s quoted %s; %s, register %s; %s" % (rid, k, s, reg[rid][0], reg[rid][1])))
    # U
    cited = set(re.findall(r"\[unreg: (U1-\d+)\]", draft))
    for u in sorted(cited - set(rows)):
        fails.append(("U", "%s cited without a row" % u))
    for u in sorted(set(rows) - cited):
        fails.append(("U", "row %s never cited" % u))
    # C
    s2 = Path(a.section2).read_text(encoding="utf-8")
    classes = set(re.findall(r"^### 2\.\d+ (CL\d+) —", s2, re.M))
    for c in sorted(set(re.findall(r"\bCL\d+\b", draft))):
        if c not in classes:
            fails.append(("C", "%s is not a class of the Section 2 draft" % c))
    if fails:
        for r, msg in fails:
            print("FAIL [%s] %s" % (r, msg))
        print("RESULT: FAIL (%d)" % len(fails))
        return 1
    print("RESULT: PASS (%d units, %d quotations, %d register citations, %d unreg rows)" % (
        len(units), len(QUOTE.findall(draft)), len(TAG.findall(draft)), len(rows)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
