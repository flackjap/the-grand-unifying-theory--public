#!/usr/bin/env python3
"""D2 r33-prep (t1226-c7633b): successor consistency check, PREREG §4 rules Q1-Q11, on a scratch-applied copy.

    python3 -I sim/lab/d2_r33p_b6d7cell-t1226-c7633b/check_r33p.py --pre PRE_ROOT --root APPLIED_ROOT [--log P]
    python3 -I sim/lab/d2_r33p_b6d7cell-t1226-c7633b/check_r33p.py --ratios OUT.csv     (PREREG §7, from the repo root)

PRE_ROOT is the unmodified pre-task copy, APPLIED_ROOT the copy after proposals.py --apply (or a control mutation of
it). The proposal set is read from data/lab/d2_r33p_b6d7cell-t1226-c7633b/proposals.json (cwd = repository root).
Exit 0 and 'RESULT: PASS' only if Q1-Q10 hold; Q11 (r31 G_r80 constraint) is informational. The log contains no
absolute path and no timestamp, so two runs on the same inputs are byte-identical. Stdlib only; read-only.
"""
import argparse, csv, hashlib, json, re, sys
from decimal import Decimal, ROUND_HALF_EVEN, getcontext
from fractions import Fraction
getcontext().prec = 40
from pathlib import Path

DATA = Path("data/lab/d2_r33p_b6d7cell-t1226-c7633b")
DRAFTS = ["publication/2026-12/TECHNICAL_REPORT.md", "publication/2026-12/CLAIMS_REGISTER.md",
          "publication/2026-12/POPULAR_SCIENCE_ARTICLE.md", "publication/2026-12/REFERENCES.md",
          "research/track-d/D2-section1-t1222-d40302/SECTION1_DRAFT.md",
          "research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md",
          "research/track-d/D2-section9-t1218-fb2b1d/SECTION9_DRAFT.md"]
REQ = ["P1", "S1", "S2", "S3", "S4", "C1 (", "C2 (", "BOUND-BELOW-MARGIN", "NOT-CERTIFIED", "neither confirmed nor contradicted",
       "not bounded", "stays not covered", "2/12", "no bound on discretisation, box, continuum or joint-limit error",
       "UNDECIDED (B6D-31)"]
REQ_HDR = ["C3", "NOT-CERTIFIED", "BOUND-BELOW-MARGIN", "not bounded", "stays not covered", "2/12"]
S1_COND = "A4, the uncertified `1e-10` F allowance"
C2_COND = "for C2 also the inherited uncertified `1e-10` F allowance"
C2_PROXY = "tolerance-proxy check not available"
TAG = re.compile(r"\[(?:reg|unreg|reg-unrev): [^\]]*\]")
LABEL = re.compile(r"\*\*\[[A-Z_]+\]\*\*")
CELL = re.compile(r"\b(P1|S[1-4]|C[1-3])\b|third MODERATE|(?i:all|the|each of the) three MODERATE cells|G_h16`? at `?R0=36")
POS = re.compile(r"(?<![A-Za-z-])(certified|certifies|covered|bounded)\b")
NEG = re.compile(r"\b(not|no|un|non|never|neither|nor)\b[^.;]{0,12}$|NOT-$|un$", re.I)
INCL = re.compile(r"\bso is\b|\bas well\b|\balso\b|\bboth\b|\ball three\b|\beach of the three\b", re.I)
VERD = re.compile(r"\b(confirmed|refuted|contradicted|disproved|validated)\b", re.I)
GEN = [re.compile(x, re.I) for x in (r"\beight cells\b", r"\ball (B6d )?(cells|solves)\b(?! other)",
                                       r"\bevery (other )?(B6d )?solve[^.;]*\b(is|are) bounded\b")]
BADID = re.compile(r"\b(P[2-9]|S[5-9]|C[4-9])\b")
LIMIT = [re.compile(x, re.I) for x in (r"(?<!no )\bbound(s|ed)? (on )?(the )?(discreti[sz]ation|box|continuum|joint-limit)",
                                         r"(?<!no )\bbounds? the (discreti[sz]ation|box|continuum|joint-limit)",
                                         r"\b(continuum|joint) limit (is|holds|is decided|is bounded)\b",
                                         r"\bphysical\b", r"Dynamic-Space", r"\bhypothesis\b")]
AGG = re.compile(r"aggregate[^.;]*?(?<!not )\b(is|are|now|fully)? ?covered\b", re.I)
R31_POS = re.compile(r"(?<![a-z])certified\b|\bcertifies\b|\bis covered\b", re.I)


def sha(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def strip_spans(s):
    """mask code spans and math so splitting and screening ignore their content (length kept)"""
    s = re.sub(r"`[^`]*`", lambda m: "`" + "x" * (len(m.group(0)) - 2) + "`" if "G_h16" not in m.group(0) else m.group(0), s)
    return re.sub(r"\$[^$]*\$", lambda m: "$" + "x" * (len(m.group(0)) - 2) + "$", s)


def top_clauses(s):
    """split at a top-level '.'/';' followed by space (outside brackets, code spans and math)"""
    m, out, depth, start = strip_spans(s), [], 0, 0
    for i, ch in enumerate(m):
        if ch in "([":
            depth += 1
        elif ch in ")]":
            depth = max(0, depth - 1)
        elif ch in ".;" and depth == 0 and (i + 1 == len(m) or m[i + 1] == " "):
            out.append(s[start:i + 1])
            start = i + 1
    out.append(s[start:])
    return [c for c in out if c.strip()]


def new_text(old_line, new_line):
    """the inserted text: new_line minus the longest common prefix and suffix with old_line"""
    p = 0
    while p < min(len(old_line), len(new_line)) and old_line[p] == new_line[p]:
        p += 1
    q = 0
    while q < min(len(old_line), len(new_line)) - p and old_line[-1 - q] == new_line[-1 - q]:
        q += 1
    # deviation D1 (post-seal implementation fix, REPORT §6): widen to whole words, so that a common character
    # suffix such as 'ed.' of 'controlled.' / 'covered.' cannot cut an inserted word (control N5b, first run)
    e = len(new_line) - q
    while p > 0 and new_line[p - 1] != " ":
        p -= 1
    while e < len(new_line) and new_line[e] != " ":
        e += 1
    return new_line[p:e]


def q3(line, where):
    bad = []
    for c in top_clauses(TAG.sub(" ", line)):
        cells = [(m.start(), "C3" if m.group(0).startswith(("third", "G_h16")) or "three MODERATE" in m.group(0) else m.group(1))
                 for m in CELL.finditer(c)]
        three = any("three MODERATE" in m.group(0) for m in CELL.finditer(c))
        for m in POS.finditer(c):
            if NEG.search(c[max(0, m.start() - 16):m.start()]):
                continue
            before = [x for x in cells if x[0] < m.start()]
            after = [x for x in cells if x[0] > m.start()]
            owner = before[-1][1] if before else (after[0][1] if after else None)
            if owner == "C3" or three:
                bad.append("Q3 %s: positive %r attributed to C3: %s" % (where, m.group(0), c.strip()[:140]))
            elif any(x[1] == "C3" for x in cells) and INCL.search(c):
                bad.append("Q3 %s: positive %r in a C3 clause with inclusive marker %r: %s"
                           % (where, m.group(0), INCL.search(c).group(0), c.strip()[:140]))
        if any(x[1] == "C3" for x in cells):
            for v in VERD.finditer(c):
                if "neither confirmed nor contradicted" in c and v.group(0).lower() in ("confirmed", "contradicted"):
                    continue
                bad.append("Q3 %s: C3 verdict characterised %r: %s" % (where, v.group(0), c.strip()[:140]))
    return bad


def check(pre_root, root, props):
    F, info = [], []
    pre_txt = {f: (Path(pre_root) / f).read_text(encoding="utf-8") for f in DRAFTS}
    post_txt = {f: (Path(root) / f).read_text(encoding="utf-8") for f in DRAFTS}
    decl = {}
    for p in props:
        decl.setdefault(p["file"], {})[p["line"]] = p
    # Q1 integrity
    for f in DRAFTS:
        A, B = pre_txt[f].split("\n"), post_txt[f].split("\n")
        if len(A) != len(B):
            F.append("Q1 %s: line count %d, pre-task %d" % (f, len(B), len(A)))
            continue
        changed = {i + 1 for i in range(len(A)) if A[i] != B[i]}
        dl = set(decl.get(f, {}))
        for n in sorted(changed - dl):
            F.append("Q1 %s: undeclared line %d changed" % (f, n))
        for n in sorted(dl - changed):
            F.append("Q1 %s: declared target line %d unchanged" % (f, n))
    # Q9 recorded pre-line hashes
    for p in props:
        A = pre_txt[p["file"]].split("\n")
        if sha(A[p["line"] - 1]) != p["pre_line_sha256"]:
            F.append("Q9 %s: recorded pre-line SHA-256 does not match pre-task line %d" % (p["target_id"], p["line"]))
    for p in props:
        f, n, tid = p["file"], p["line"], p["target_id"]
        A, B = pre_txt[f].split("\n"), post_txt[f].split("\n")
        if len(B) < n:
            continue
        old, new = A[n - 1], B[n - 1]
        if old == new:
            continue
        if new != p["new_line"]:
            info.append("%s: line %d differs from the proposal text" % (tid, n))
        ins = new_text(old, new)
        body = TAG.sub(" ", new)
        # Q2
        for t in (REQ_HDR if tid == "T-HDR" else REQ):
            if t not in (ins if tid == "T-HDR" else body):
                F.append("Q2 %s: required token missing: %r" % (tid, t))
        # Q3
        F.extend(q3(ins, tid))
        # Q4
        for rx in GEN:
            if rx.search(ins):
                F.append("Q4 %s: generalisation %r" % (tid, rx.search(ins).group(0)))
        if BADID.search(strip_spans(ins)):
            F.append("Q4 %s: certificate-like ID outside the seven cells and C3: %s" % (tid, BADID.search(strip_spans(ins)).group(0)))
        for c in top_clauses(ins):
            if "for every other B6d solve" in c and "not bounded" not in c:
                F.append("Q4 %s: 'for every other B6d solve' without 'not bounded': %s" % (tid, c.strip()[:120]))
        # Q5
        for rx in LIMIT:
            if rx.search(ins):
                F.append("Q5 %s: limit/physical/foundational claim %r" % (tid, rx.search(ins).group(0)))
        # Q6
        tgt = ins if tid == "T-HDR" else body
        for t in (S1_COND, C2_COND, C2_PROXY):
            if t not in tgt:
                F.append("Q6 %s: allowance/proxy condition missing: %r" % (tid, t))
        # Q7
        for c in top_clauses(ins):
            if AGG.search(c) and "stays not covered" not in c:
                F.append("Q7 %s: aggregate called covered: %s" % (tid, c.strip()[:120]))
        if "stays not covered" not in ins:
            F.append("Q7 %s: 'stays not covered' missing" % tid)
        # Q8
        if sorted(TAG.findall(old)) != sorted(TAG.findall(new)) or LABEL.findall(old) != LABEL.findall(new):
            F.append("Q8 %s: tags or labels changed" % tid)
        # Q11 informational
        nc = []
        for c in re.split(r"(?<=[.;])\s+", TAG.sub(" ", ins)):
            if R31_POS.search(c) and ("G_r80" in c or (re.search(r"G_h16|G_ref", c) and "R0=36" in c and "MODERATE" not in c)):
                nc.append(c[:100])
        info.append("Q11 %s: r31 G_r80/R0=36 'certified' constraint: %s" % (tid, "COMPLY" if not nc else "NOT-COMPLY %r" % nc))
    # Q10 in-tree drafts unchanged
    start = {}
    for ln in (DATA / "drafts_sha256_before_after.txt").read_text(encoding="utf-8").splitlines():
        if ln.startswith("start "):
            _, h, f = ln.split(None, 2)
            start[f] = h
    for f in DRAFTS:
        if f not in start:
            F.append("Q10 %s: no start SHA-256 recorded" % f)
        elif sha(Path(f).read_text(encoding="utf-8")) != start[f]:
            F.append("Q10 %s: in-tree draft differs from its start SHA-256" % f)
    return F, info


def ratios(out):
    rows = {}
    def rd(p):
        return list(csv.DictReader(open(p, encoding="utf-8")))
    src = {"P1": ("data/lab/b6d/alg_bound-t1224-4a0c60/bounds.csv", "P1 G_ref R0=24 bc=two", "margin_pp", "B_pp", "verdict"),
           "S1": ("data/lab/b6d/alg_bound_s4b-t1225-a6a97b/bounds.csv", "S1", "margin_pp_rounded_down", "B_tot_pp_rounded_up", "verdict"),
           "S2": ("data/lab/b6d/alg_bound_s2-t1225-03ddfb/bounds.csv", "S2", "margin_pp_rounded_down", "B_tot_pp_rounded_up", "verdict"),
           "S3": ("data/lab/b6d/alg_bound_s3-t1225-91c627/bounds.csv", "S3", "margin_pp_rounded_down", "B_tot_pp_rounded_up", "verdict"),
           "S4": ("data/lab/b6d/alg_bound_s2-t1225-03ddfb/bounds.csv", "S4", "margin_pp_rounded_down", "B_tot_pp_rounded_up", "verdict"),
           "C1": ("data/lab/b6d/alg_bound_s5a-t1226-4862d7/bounds.csv", "C1", "margin_pp_rounded_down", "B_tot_pp_rounded_up", "verdict"),
           "C2": ("data/lab/b6d/alg_bound_s5a-t1226-4862d7/bounds.csv", "C2", "margin_pp_rounded_down", "B_tot_pp_rounded_up", "verdict")}
    rec = {r["cell"]: r for r in rd("data/lab/b6d/alg_bound_synthesis-t1225-35a8c1/recheck.csv")}
    r32 = {r["cell"]: r for r in rd("data/lab/d2_r32_b6ds5-t1226-dac83d/ratio_recheck.csv")}
    lines, ok = [], True
    for cell, (p, key, mk, bk, vk) in src.items():
        r = [x for x in rd(p) if x["cell"] == key][0]
        B, m = Fraction(r[bk]), Fraction(r[mk])
        q = B / m
        ref = rec[cell]["ratio_B_over_m"] if cell in rec else r32[cell]["ratio_printed_stage5a_report"]
        refsrc = "synthesis recheck.csv" if cell in rec else "stage-5a REPORT via r32 ratio_recheck.csv"
        # PREREG_A1: round the exact ratio half-even to the reference's number of decimal places
        nd = len(ref.split(".")[1]) if "." in ref else 0
        match = (Decimal(q.numerator) / Decimal(q.denominator)).quantize(Decimal(1).scaleb(-nd), rounding=ROUND_HALF_EVEN) == Decimal(ref)
        good = match and B < m and r[vk] == "BOUND-BELOW-MARGIN"
        ok &= good
        lines.append([cell, p, r[bk], r[mk], "%d/%d" % (q.numerator, q.denominator), "%.6g" % float(q), ref, refsrc,
                      r[vk], "PASS" if good else "FAIL"])
    c3 = [x for x in rd("data/lab/b6d/alg_bound_s5b-t1226-994c1b/bounds.csv") if x["cell"] == "C3"][0]
    c3ok = c3["verdict"] == "NOT-CERTIFIED" and not c3["B_tot_pp_rounded_up"] and not c3["margin_pp_rounded_down"]
    ok &= c3ok
    lines.append(["C3", "data/lab/b6d/alg_bound_s5b-t1226-994c1b/bounds.csv", "", "", "", "", "", "", c3["verdict"],
                  "PASS" if c3ok else "FAIL"])
    with open(out, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["cell", "bounds_file", "B_tot_pp_string", "margin_pp_string", "ratio_exact", "ratio_%.6g", "ratio_reference",
                    "reference_source", "verdict", "result"])
        w.writerows(lines)
    print("RATIO_RECHECK: %s (7 certified cells + C3 NOT-CERTIFIED row)" % ("PASS" if ok else "FAIL"))
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pre")
    ap.add_argument("--root")
    ap.add_argument("--log", default=None)
    ap.add_argument("--ratios", default=None)
    a = ap.parse_args()
    if a.ratios:
        return ratios(a.ratios)
    props = json.loads((DATA / "proposals.json").read_text(encoding="utf-8"))["proposals"]
    F, info = check(a.pre, a.root, props)
    out = ["check_r33p: %d proposals, rules Q1-Q10 (Q11 informational)" % len(props)] + ["INFO " + x for x in info]
    out += ["PROBLEM " + x for x in F]
    out.append("RESULT: %s (%d problems)" % ("PASS" if not F else "FAIL", len(F)))
    text = "\n".join(out) + "\n"
    if a.log:
        Path(a.log).write_text(text, encoding="utf-8")
    print(out[-1])
    return 0 if not F else 1


if __name__ == "__main__":
    sys.exit(main())
