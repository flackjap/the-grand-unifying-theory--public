#!/usr/bin/env python3
"""D2 r23 checker for the corrected §§7.9-7.12 of the technical report.

Rules C1-C9 as fixed in data/lab/d2_report/r23_s7/PREREG_R23.md §5.
Usage (from the repository root):
  python3 -I sim/lab/d2_report/r23_s7/check_r23.py [--report P] [--register P] [--article P] [--root P]
Exit 0 iff every rule passes. Each failure prints 'FAIL <diagnostic>: <detail>'.
"""
import argparse
import hashlib
import re
import sys
from pathlib import Path

KINDS = ("ESTABLISHED", "MODEL_ASSUMPTION", "DERIVATION", "CONDITIONAL_CONSTRUCTION",
         "NUMERICAL_OBSERVATION", "HYPOTHESIS", "OPEN_QUESTION")
STATUSES = ("UNREVIEWED", "REVIEWED-SAME-PROVIDER", "REVIEWED-CROSS-PROVIDER", "RETRACTED")

# Pre-edit state, PREREG_R23.md §2.
REGISTER_SHA = "c2b537924155aa61b3b669550b33a057d4096be4f8d568befe16f8ae0d88c1ab"
ARTICLE_SHA = "e16d654b87a6990fbffe4775be5929512b41422ca10a8d928074afaa886a5172"
PREFIX_SHA = "d9a975735bba140f5caa4c65efc06075a3027a060e255dd4ca6cde6018539335"  # lines 1-749
PREFIX_LINES = 749
SUFFIX_SHA = "ce0421d80ff505b1fe388a797f26b545b9a2c943ce0cf09d16c6e47b1ada3aca"  # END marker to EOF

START = "### 7.9 Operational failures"
S711 = "### 7.11 "
S712 = "### 7.12 "
END = "<!-- D2-SECTION-7-END -->"

OVERCLAIMS = ("attributed to the `dgeev` split type", "certified, not open",
              "certify the dependence on `dgeev`", "so it is not open")

TR = "publication/2026-12/TECHNICAL_REPORT.md"
# Locators named in the D2 r23 dispositions: (file, line, required token).
LOCATOR_TOKENS = [
    (TR, 53, "### 3.2 Model-assumptions register"),
    (TR, 295, "### 3.20 Model-assumptions register"),
    (TR, 366, "### 4.2 Model-assumptions register"),
    (TR, 535, "### 4.17 Model-assumptions register"),
    (TR, 76, "X2 validation against the unrestricted equations"),
    (TR, 80, "X4 symmetry-breaking"),
    (TR, 81, "X5 spontaneous formation"),
    (TR, 348, "[reg: B6-01;"), (TR, 349, "[reg: B6-02;"), (TR, 350, "[reg: B6-03;"),
    (TR, 351, "[reg: B6-04;"), (TR, 358, "[reg: B6-07;"), (TR, 359, "[reg: B6-07;"),
    (TR, 364, "[unreg: U4-1]"), (TR, 730, "[unreg: U7-5]"),
    (TR, 362, "[reg: B6-17; NUMERICAL_OBSERVATION; RETRACTED]"),
    (TR, 363, "[reg: B6-18; NUMERICAL_OBSERVATION; RETRACTED]"),
    (TR, 494, "[reg: C1A-27; DERIVATION; RETRACTED]"),
    (TR, 494, "[reg: C1A-26; DERIVATION; RETRACTED]"),
    (TR, 506, "[reg: C1A-30; NUMERICAL_OBSERVATION; RETRACTED]"),
    (TR, 513, "[reg: C1A-28; NUMERICAL_OBSERVATION; RETRACTED]"),
    (TR, 526, "[reg: C1A-25; DERIVATION; RETRACTED]"),
    (TR, 734, "[reg: B4S-27;"), (TR, 735, "[reg: B1-17;"), (TR, 737, "[unreg: U7-6]"),
    ("docs/research/OWNER_DECISIONS.md", 111,
     "B6b was rejected solely on the write-scope criterion, and its scientific content was not adjudicated"),
    ("docs/research/daily-reports/2026-12-02-lab-20261202-0859-5fff.md", 6, "Provisional, auto-generated"),
    ("docs/research/daily-reports/2026-12-02-lab-20261202-0859-5fff.md", 10, "One was rejected (B6b r1)"),
    ("docs/research/daily-reports/2026-12-02-lab-20261202-0859-5fff.md", 18, "The other is an open major finding"),
    ("docs/research/daily-reports/2026-12-02-lab-20261202-0859-5fff.md", 62, "B6b: REJECTED"),
    ("docs/lab/OPERATIONS_ASSESSMENT_2026-12-08.md", 76, "Failed or rejected"),
    ("docs/lab/OPERATIONS_ASSESSMENT_2026-12-08.md", 88, "None of these is a negative scientific finding."),
    ("research/track-b/B4s-linear-spectral/REPORT.md", 229, "- P1:"),
    ("research/track-b/B4s-linear-spectral/REPORT.md", 230, "- P2:"),
    ("research/track-b/B4s-linear-spectral/REPORT.md", 247, "**D7c [CC]"),
    ("research/track-b/B4s-linear-spectral/REPORT.md", 250, "conditional analytic construction"),
    ("data/lab/b4k/xp_verify_step3c/verdicts.csv", 5, "B4K-32,MISSING-PREMISE"),
]
# Register notes cited by name in the corrected rows: (note id, required token).
REGISTER_NOTES = [
    ("r12/drafts", "drop `dgeev` split-type attributions not in the Claim cells of B4K-08 and B4K-11"),
    ("r12/drafts", "label the B4K-32 count discrepancy as a DERIVATION"),
    ("S3C-4", "cluster-correspondence premise"),
    ("S3C-8", "The FAIL stays counted"),
    ("r12/B4K-08", "The rule (a) FAILs remain counted"),
]

LABEL_RE = re.compile(r"\*\*\[(%s)\]\*\*" % "|".join(KINDS))
ANYBOLD_RE = re.compile(r"\*\*\[[A-Z_]+\]\*\*")
TAG_RE = re.compile(r"\[reg: ([A-Z0-9]+-[0-9]+); ([A-Z_]+); ([A-Z-]+(?: · [A-Z-]+)?)\]")
TRLOC_RE = re.compile(r"`publication/2026-12/TECHNICAL_REPORT\.md:(\d+)(?:–(\d+))?`")
TRCONT_RE = re.compile(r"`:(\d+)(?:–(\d+))?`")

failures = []


def fail(code, msg):
    failures.append((code, msg))


def sha(data):
    return hashlib.sha256(data).hexdigest()


def register_entries(text):
    """First table row per ID that has a Kind cell followed by a Status cell."""
    out = {}
    for line in text.split("\n"):
        if not line.startswith("| "):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 6 or cells[0] in out:
            continue
        if not re.fullmatch(r"[A-Z0-9]+-[0-9]+", cells[0]):
            continue
        k = next((i for i in range(2, len(cells)) if cells[i] in KINDS), None)
        if k is None:
            continue
        s = next((i for i in range(k + 1, len(cells)) if cells[i].split(" · ")[0] in STATUSES), None)
        if s is None:
            continue
        out[cells[0]] = (cells[k], cells[s])
    return out


def register_note(text, note_id):
    for line in text.split("\n"):
        if line.startswith("| %s |" % note_id):
            return line
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--report", default=TR)
    ap.add_argument("--register", default="publication/2026-12/CLAIMS_REGISTER.md")
    ap.add_argument("--article", default="publication/2026-12/POPULAR_SCIENCE_ARTICLE.md")
    a = ap.parse_args()
    root = Path(a.root)
    rep_b = Path(a.report).read_bytes()
    reg_b = Path(a.register).read_bytes()
    art_b = Path(a.article).read_bytes()

    # C1
    if sha(reg_b) != REGISTER_SHA:
        fail("C1-REGISTER-HASH", "register differs from the pre-edit SHA-256")
    if sha(art_b) != ARTICLE_SHA:
        fail("C1-ARTICLE-HASH", "article differs from the pre-edit SHA-256")

    text = rep_b.decode("utf-8")
    lines = text.split("\n")
    # C2
    prefix = "".join(l + "\n" for l in lines[:PREFIX_LINES]).encode("utf-8")
    if sha(prefix) != PREFIX_SHA:
        fail("C2-PREFIX", "report lines 1-%d differ from the pre-edit file" % PREFIX_LINES)
    try:
        lo = next(i for i, l in enumerate(lines) if l.startswith(START))
        hi = next(i for i, l in enumerate(lines) if l.startswith(END))
        i11 = next(i for i in range(lo, hi) if lines[i].startswith(S711))
        i12 = next(i for i in range(lo, hi) if lines[i].startswith(S712))
    except StopIteration:
        fail("C2-STRUCTURE", "section markers of §§7.9-7.12 not found")
        return report()
    if lo != PREFIX_LINES:
        fail("C2-PREFIX", "'### 7.9' is at line %d, expected %d" % (lo + 1, PREFIX_LINES + 1))
    if sha("\n".join(lines[hi:]).encode("utf-8")) != SUFFIX_SHA:
        fail("C2-SUFFIX", "report text from the Section-7 end marker to EOF differs from the pre-edit file")

    reg_text = reg_b.decode("utf-8")
    entries = register_entries(reg_text)
    ids711, ids712 = [], []
    for i in range(lo, hi):
        l = lines[i]
        n = i + 1
        is_bullet = l.startswith("- ")
        is_row = l.startswith("| U7-")
        if not (is_bullet or is_row):
            if ANYBOLD_RE.search(l) and not l.startswith("*Editorial:*") and not l.startswith("|---"):
                fail("C3-LABEL", "line %d: bold label outside a statement unit" % n)
            continue
        # C3
        bolds = ANYBOLD_RE.findall(l)
        good = LABEL_RE.findall(l)
        if len(bolds) != 1 or len(good) != 1:
            fail("C3-LABEL", "line %d: %d bold labels (%d valid), expected exactly one" % (n, len(bolds), len(good)))
            continue
        label = good[0]
        if is_bullet:
            if not l.startswith("- **[%s]** " % label):
                fail("C3-LABEL", "line %d: bullet does not open with its label" % n)
            stmt = l
        else:
            cells = l.split(" | ")
            uid = cells[0][2:].strip()
            (ids711 if i < i12 else ids712).append(uid)
            if not cells[1].startswith("**[%s]** " % label):
                fail("C3-LABEL", "line %d (%s): statement column does not open with its label" % (n, uid))
            stmt = cells[1]
            # C5
            if i > i12:
                for tid, tk, _ in TAG_RE.findall(stmt):
                    if tk != label:
                        fail("C5-KIND-MIX", "line %d (%s): statement-column tag %s has Kind %s under label %s"
                             % (n, uid, tid, tk, label))
        # C4
        for tid, tk, ts in TAG_RE.findall(l):
            if tid not in entries:
                fail("C4-TAG", "line %d: %s not found in the register" % (n, tid))
            elif entries[tid] != (tk, ts):
                fail("C4-TAG", "line %d: [reg: %s; %s; %s] but register has %s; %s"
                     % (n, tid, tk, ts, entries[tid][0], entries[tid][1]))
        # C6
        for ph in OVERCLAIMS:
            if ph in l:
                fail("C6-OVERCLAIM", "line %d: overclaim phrase %r" % (n, ph))
        # C7
        if "split-type" in l and "cluster-correspondence premise" not in l and "cluster correspondence" not in l:
            fail("C7-PREMISE", "line %d: split-type wording without the cluster-correspondence premise" % n)
        # C9 (generic: report locators must hit non-blank lines)
        if is_row:
            for m in TRLOC_RE.finditer(l):
                a1 = int(m.group(1))
                b1 = int(m.group(2) or a1)
                rest = l[m.end():l.find(" | ", m.end()) if " | " in l[m.end():] else len(l)]
                spans = [(a1, b1)] + [(int(x), int(y or x)) for x, y in TRCONT_RE.findall(rest)]
                for s0, s1 in spans:
                    for k in range(s0, s1 + 1):
                        if k > len(lines) or not lines[k - 1].strip():
                            fail("C9-LOCATOR", "line %d: TECHNICAL_REPORT.md:%d is blank or missing" % (n, k))
    # C8
    exp11 = ["U7-%d" % k for k in range(1, 18)]
    exp12 = ["U7-%d" % k for k in range(20, 48)]
    if sorted(ids711) != sorted(exp11) or len(set(ids711)) != len(ids711):
        fail("C8-UNITS", "§7.11 rows %s, expected U7-1..U7-17 once each" % ids711)
    if sorted(ids712) != sorted(exp12) or len(set(ids712)) != len(ids712):
        fail("C8-UNITS", "§7.12 rows %s, expected U7-20..U7-47 once each" % ids712)
    # C9 (disposition locators)
    cache = {}
    for f, ln, tok in LOCATOR_TOKENS:
        if f == TR:
            src = lines
        else:
            if f not in cache:
                cache[f] = (root / f).read_text(encoding="utf-8").split("\n")
            src = cache[f]
        if ln > len(src) or tok not in src[ln - 1]:
            fail("C9-LOCATOR", "%s:%d lacks %r" % (f, ln, tok))
    for nid, tok in REGISTER_NOTES:
        row = register_note(reg_text, nid)
        if row is None or tok not in row:
            fail("C9-LOCATOR", "register note %s lacks %r" % (nid, tok))
    return report()


def report():
    for code, msg in failures:
        print("FAIL %s: %s" % (code, msg))
    if failures:
        print("RESULT: FAIL (%d failures; rules %s)" % (len(failures), ",".join(sorted({c for c, _ in failures}))))
        return 1
    print("RESULT: PASS (rules C1-C9; §§7.9-7.12 of the technical report)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
