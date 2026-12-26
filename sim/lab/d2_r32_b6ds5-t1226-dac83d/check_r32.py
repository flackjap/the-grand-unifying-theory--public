#!/usr/bin/env python3
"""D2 r32 + D1 r23 (t1226-dac83d) task checker, PREREG §6 rules R1-R9, with controls.

    python3 -I sim/lab/d2_r32_b6ds5-t1226-dac83d/check_r32.py [--root R] [--controls] [--log P]

Read-only on ROOT. --controls copies the drafts and frozen files into a scratch directory ($LAB_SCRATCH), applies each
mutation there and requires (i) each negative control K1-K18 to be rejected, (ii) the rule it targets to fire, and
(iii) each benign control B1-B2 to pass. Stdlib only; imports the wording data from edits.py and the register row parser
from the r31 checker (unmodified). Revision r1 (review findings F1-F3, deviation D2 in REPORT.md §3) decoupled R9/R6
from R4 on line 378, made the R6 clause split bracket-aware with owner attribution, and based R3 on the recorded
pre-edit status rows.
"""
import argparse, csv, hashlib, io, os, re, shutil, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.dont_write_bytecode = True
import edits as E  # noqa: E402
sys.path.insert(0, str(HERE.parent / "d2_r31_b6dalg-t1226-cf809a"))
import check_r31 as C31  # noqa: E402

TR, REG = E.TR, E.REG
FROZEN = dict(C31.FROZEN)
FROZEN.update({
    "data/lab/b6d/alg_bound_s5a-t1226-4862d7/bounds.csv": None, "data/lab/b6d/alg_bound_s5b-t1226-994c1b/bounds.csv": None,
    "data/lab/b6d/alg_bound_s5b-t1226-994c1b/repro.csv": None,
    "research/track-b/B6d-two-body-solver-control/alg-bound-s5a-t1226-4862d7/REPORT.md": None,
    "research/track-b/B6d-two-body-solver-control/alg-bound-s5b-t1226-994c1b/REPORT.md": None,
    "sim/lab/d2_r31_b6dalg-t1226-cf809a/check_r31.py": None, "sim/lab/d2_r31_b6dalg-t1226-cf809a/evidence.py": None,
    "sim/lab/d2_report/foundfix-t1224-90a972/line_diff.py": None})
SUMS = HERE.parents[2] / "data/lab/d2_r32_b6ds5-t1226-dac83d/frozen_sha256.txt"
BASE = HERE.parents[2] / "data/lab/d2_r32_b6ds5-t1226-dac83d/status_cells_before_after.csv"
BASE_SHA = "70f475bc0c2367f6fa199c9f7e380911188e055e814187ea68284f9897a55cf2"
TARGET_LINES = [1488] + list(range(1492, 1503)) + [1506]
Q23_REQ = ["0.118259", "0.0956433", "1e-10", "(iv) was not available", "NOT-CERTIFIED", "neither confirmed nor contradicted",
           "2/12", "partly answered", "UNDECIDED (B6D-31)", "no bound on discretisation, box, continuum or joint-limit error",
           "BOUND-BELOW-MARGIN", "1.583489e-03", "1.339003465e-02", "1.835231e-03", "1.918827833e-02"]
N378_REQ = ["seven cells", "C1 (`G_ref`, `R0=36`", "C2 (`G_r80`, `R0=24`", "NOT-CERTIFIED", "neither confirmed nor contradicted",
            "`1e-10`", "tolerance-proxy check not available", "`2/12`", "MODERATE", "UNDECIDED (B6D-31)",
            # revision r1: C2-specific form of the 1e-10 condition (the bare `1e-10` token also matches S1's A4)
            "for C2 also the inherited uncertified `1e-10` F allowance"]
POS = re.compile(r"(?<![A-Za-z])(certified|covered)\b", re.I)
VERD = re.compile(r"\b(confirmed|refuted|wrong|contradicted|validated)\b", re.I)


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode("utf-8")).hexdigest()


C3_MENTION = re.compile(r"\bC3\b|G_h16`?,? (at )?`?R0=36|third MODERATE|\b(?i:all|the|each of the) three MODERATE cells\b")
OTHER_CELL = re.compile(r"\b(?:C1|C2|P1|S[1-4])\b")
INCLUSIVE = re.compile(r"\b(?:so is|so was|as well|likewise|too|also|both|all three)\b", re.I)


def top_level_split(text):
    """Split at '.' or ';' followed by whitespace (or end), only at bracket depth 0 and outside `code` and $math$.
    Revision r1 (finding F2): the round-0 split broke "C3 (`G_h16`, R0=36, origin, X2; ...), is ..." at the inner ';'."""
    out, cur, depth, code, math = [], [], 0, False, False
    for i, ch in enumerate(text):
        cur.append(ch)
        if ch == "`" and not math:
            code = not code
        elif ch == "$" and not code:
            math = not math
        elif not code and not math:
            if ch in "([":
                depth += 1
            elif ch in ")]" and depth > 0:
                depth -= 1
            elif ch in ".;" and depth == 0 and (i + 1 == len(text) or text[i + 1].isspace()):
                out.append("".join(cur).strip()); cur = []
    if "".join(cur).strip():
        out.append("".join(cur).strip())
    return out


def c3_clauses(text):
    """top-level clauses that speak about C3 / G_h16 at R0=36, or about the three MODERATE cells collectively"""
    return [c for c in top_level_split(text) if C3_MENTION.search(c)]


def bad_c3(text, where):
    """R6. Deviation D1 (post-seal) as revised in r1 (deviation D2; findings F1, F2). Inside a top-level clause that
    mentions C3, each un-negated positive word ("certified", "covered"; the prefixes "not ", "NOT-" and "un" negate) is
    attributed to the nearest cell mention before it in the clause, or, if there is none, to the nearest one after it.
    The word is rejected if it is attributed to C3 (post-mention "C3 ... is certified", pre-mention "the certified cell
    C3"), or if the clause contains an inclusive marker ("so is", "as well", "also", "both", "all three", ...).
    The round-0 120-character post-mention window is removed. Verdict words stay clause-wide."""
    F = []
    for c in c3_clauses(text):
        ments = sorted([(m.start(), "C3") for m in C3_MENTION.finditer(c)] +
                       [(m.start(), m.group(0)) for m in OTHER_CELL.finditer(c)])
        for m in POS.finditer(c):
            pre = c[max(0, m.start() - 4):m.start()]
            if pre.lower() == "not " or pre.upper() == "NOT-":
                continue
            before = [x for x in ments if x[0] < m.start()]
            after = [x for x in ments if x[0] > m.start()]
            owner = before[-1][1] if before else (after[0][1] if after else None)
            if owner == "C3":
                F.append("R6 %s: positive %r attributed to C3: %s" % (where, m.group(0), c[:160]))
            elif INCLUSIVE.search(c):
                F.append("R6 %s: positive %r in a C3 clause with inclusive marker %r: %s"
                         % (where, m.group(0), INCLUSIVE.search(c).group(0), c[:160]))
        cc = c.replace("neither confirmed nor contradicted", "")
        if VERD.search(cc):
            F.append("R6 %s: C3 verdict characterised (%r): %s" % (where, VERD.search(cc).group(0), c[:160]))
    return F


def check(root):
    F = []
    tr = (root / TR).read_text(encoding="utf-8")
    reg = (root / REG).read_text(encoding="utf-8")
    RL = reg.split("\n")
    n0 = E.PRE_LINES[REG]
    prefix = "\n".join(RL[:n0]) + "\n"
    if sha(prefix) != E.PRE_SHA[REG]:
        F.append("R1: register first %d lines are not byte-identical to the pre-edit register" % n0)
    tail = RL[n0:]
    heads = [x for x in tail if x.startswith("#")]
    if heads != [E.HEADING]:
        F.append("R2: appended headings %r (need exactly the r23 heading)" % heads)
    if not tail or tail[0] != "" or len(tail) < 2 or tail[1] != E.HEADING:
        F.append("R2: the r23 block does not directly follow the r22 revision note")
    # R3, revision r1 (finding F3): compared with the recorded pre-edit status rows (status_cells_before_after.csv,
    # SHA-256 pinned in BASE_SHA), not with the after-state prefix, so R3 no longer depends on R1.
    a = C31.reg_rows(RL)
    if not BASE.exists() or sha(BASE.read_bytes()) != BASE_SHA:
        F.append("R3: recorded pre-edit status-row baseline missing or altered")
    else:
        b = {x["id"]: (int(x["line"]), x["kind"], x["status"], x["reviews_label"])
             for x in csv.DictReader(io.StringIO(BASE.read_text(encoding="utf-8")))}
        diff = [k for k in set(a) | set(b) if a.get(k) != b.get(k)]
        if diff:
            F.append("R3: entry rows / line / Kind / Status / Reviews cells differ from the pre-edit baseline: %s"
                     % ",".join(sorted(diff))[:200])
    # R4 report
    L = tr.split("\n")
    if len(L) != E.PRE_LINES[TR] + 1:
        F.append("R4: report line count %d, pre-edit %d" % (len(L) - 1, E.PRE_LINES[TR]))
    else:
        P = list(L)
        applied = E.NEW378 in L[377]
        if applied:
            P[377] = L[377].replace(E.NEW378, E.OLD378)
        if sha("\n".join(P)) != E.PRE_SHA[TR]:
            F.append("R4: report differs from the pre-edit text outside the declared segment of line 378")
        # R9 and R6 run on line 378 whatever its content. Revision r1 (finding F1): in round 0 they ran only when the
        # exact NEW378 string was present, so every mutation of NEW378 was caught by R4 alone.
        for t in N378_REQ:
            if t not in L[377]:
                F.append("R9: line 378 lacks %r" % t)
        F += bad_c3(L[377], "TR:378")
    blk = "\n".join(tail)
    q = [x for x in tail if x.startswith("**Q23")]
    if len(q) != 1:
        F.append("R5: %d Q23 statements (need 1)" % len(q))
    else:
        for t in Q23_REQ:
            if t not in q[0]:
                F.append("R5: Q23 lacks %r" % t)
        if "3/12" in blk or re.search(r"\b(?!2/12)\d+/12\b", blk.replace("2/12", "")):
            F.append("R5: aggregate coverage other than 2/12 stated")
    F += bad_c3(blk, "REG:r23")
    rows = [x for x in tail if x.startswith("| r23/")]
    for n in TARGET_LINES:
        hit = [r for r in rows if "`CLAIMS_REGISTER.md:%d`" % n in r]
        if len(hit) != 1:
            F.append("R7: target line %d named in %d r23 rows (need 1)" % (n, len(hit)))
    if len(rows) != len(TARGET_LINES):
        F.append("R7: %d r23 rows, expected %d" % (len(rows), len(TARGET_LINES)))
    # R8 frozen files
    if SUMS.exists():
        for line in SUMS.read_text(encoding="utf-8").split("\n"):
            if line.strip():
                h, p = line.split("  ", 1)
                if not (root / p).exists() or sha((root / p).read_bytes()) != h:
                    F.append("R8: %s changed" % p)
    else:
        F.append("R8: frozen_sha256.txt missing")
    return F


def mutate(root, k):
    regp, trp = root / REG, root / TR
    reg, tr = regp.read_text(encoding="utf-8"), trp.read_text(encoding="utf-8")
    if k == "K1": reg = reg.replace("0.118259", "0.118295", 1)
    if k == "K2": reg = reg.replace("0.0956433", "0.0956343", 1)
    if k == "K3":
        reg = reg.replace("uncertified force-evaluation allowance `F_EVAL_UNCERT = 1e-10`", "force-evaluation allowance", 1)
    if k == "K3b": tr = tr.replace("and for C2 also the inherited uncertified `1e-10` F allowance, ", "", 1)
    if k == "K11": reg = reg.replace("transfers to no other cell.", "transfers to no other cell. C3 is certified as well.", 1)
    if k == "K12": reg = reg.replace("C3 NOT-CERTIFIED, with its HOLDS verdict neither confirmed nor contradicted.", "C3 NOT-CERTIFIED, so its HOLDS verdict is refuted.", 1)
    if k == "K13": tr = tr.replace("which is NOT-CERTIFIED by the fail-closed", "which is certified by the fail-closed", 1)
    if k == "K4": reg = reg.replace("is NOT-CERTIFIED in record t1226-994c1b", "is certified in record t1226-994c1b", 1)
    if k == "K5":
        L = reg.split("\n"); i = next(j for j, x in enumerate(L) if x.startswith("| B6D-11 |"))
        L[i] = L[i].replace("| OPEN_QUESTION |", "| NUMERICAL_OBSERVATION |", 1); reg = "\n".join(L)
    if k == "K6": reg = reg.replace("with 2/12 constituents certified", "with 3/12 constituents certified", 1)
    if k == "K7":
        L = reg.split("\n"); L[1488 - 1] = L[1488 - 1].replace("five finite-grid", "seven finite-grid", 1); reg = "\n".join(L)
    if k == "K8": reg = reg.replace("is neither confirmed nor contradicted by that outcome", "is confirmed by that outcome", 1)
    if k == "K9":
        L = tr.split("\n"); L[439] = L[439] + " "; tr = "\n".join(L)
    if k == "K10":
        L = reg.split("\n"); L = [x for x in L if not x.startswith("| r23/L1495 |")]; reg = "\n".join(L)
    # revision r1 controls (findings F2): reviewer counterexamples and further adversarial and benign variants
    if k == "K14": reg = reg.replace("is NOT-CERTIFIED in record t1226-994c1b", "is certified (not NOT-CERTIFIED) in record t1226-994c1b", 1)
    if k == "K15": reg = reg.replace("transfers to no other cell.", "transfers to no other cell. The certified cell C3 has a bound.", 1)
    if k == "K16": reg = reg.replace("transfers to no other cell.", "transfers to no other cell. C2 is certified and so is C3.", 1)
    if k == "K17": reg = reg.replace("transfers to no other cell.", "transfers to no other cell. All three MODERATE cells are certified.", 1)
    if k == "K18": tr = tr.replace("including the third MODERATE cell (`G_h16` at `R0=36`, origin, X2), which",
                                   "including the third MODERATE cell (`G_h16` at `R0=36`, origin, X2; certified), which", 1)
    if k == "B1": reg = reg.replace("transfers to no other cell.", "transfers to no other cell. C1 and C2 are certified, and C3 is NOT-CERTIFIED.", 1)
    if k == "B2": reg = reg.replace("transfers to no other cell.", "transfers to no other cell. C3 stays uncertified and not covered.", 1)
    reg0, tr0 = regp.read_text(encoding="utf-8"), trp.read_text(encoding="utf-8")
    if (reg, tr) == (reg0, tr0):
        raise SystemExit("control %s: mutation did not apply (vacuous control)" % k)
    regp.write_text(reg, encoding="utf-8"); trp.write_text(tr, encoding="utf-8")


# control -> (description, rule code that must fire). Expected code None marks a benign control that must PASS.
CONTROLS = {"K1": ("wrong C1 ratio", "R5"), "K2": ("wrong C2 ratio", "R5"),
            "K3": ("C2 1e-10 condition removed (register)", "R5"),
            "K3b": ("C2 1e-10 condition removed (report line 378)", "R9"),
            "K4": ("C3 described as certified (Q23)", "R6"),
            "K5": ("register Status/Kind cell changed (B6D-11)", "R3"),
            "K6": ("aggregate coverage 2/12 -> 3/12", "R5"),
            "K7": ("register prefix line 1488 altered", "R1"), "K8": ("C3 verdict called confirmed", "R6"),
            "K9": ("report line 440 altered", "R4"), "K10": ("r23 row for line 1495 removed", "R7"),
            "K11": ("added sentence: C3 is certified", "R6"),
            "K12": ("C3 HOLDS verdict called refuted (r23 rows)", "R6"),
            "K13": ("line 378: C3 called certified", "R6"),
            "K14": ("Q23: C3 'is certified (not NOT-CERTIFIED)', NOT-CERTIFIED token kept", "R6"),
            "K15": ("Q23: pre-mention 'The certified cell C3'", "R6"),
            "K16": ("Q23: 'C2 is certified and so is C3'", "R6"),
            "K17": ("Q23: 'All three MODERATE cells are certified'", "R6"),
            "K18": ("line 378: 'certified' inside the C3 parenthesis", "R6"),
            "B1": ("benign: 'C1 and C2 are certified, and C3 is NOT-CERTIFIED'", None),
            "B2": ("benign: 'C3 stays uncertified and not covered'", None)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--controls", action="store_true")
    ap.add_argument("--log", default=None)
    a = ap.parse_args()
    root = Path(a.root).resolve()
    out = []
    F = check(root)
    out += ["FAIL " + f for f in F]
    out.append("RESULT: %s" % ("PASS" if not F else "FAIL (%d)" % len(F)))
    ok = not F
    if a.controls:
        base = Path(os.environ.get("LAB_SCRATCH", "data/lab/scratch")).resolve()
        nneg = sum(1 for v in CONTROLS.values() if v[1]); nben = len(CONTROLS) - nneg
        nrej = nhit = nbok = 0
        files = [TR, REG] + [l.split("  ", 1)[1] for l in SUMS.read_text(encoding="utf-8").split("\n") if l.strip()]
        for k, (desc, want) in CONTROLS.items():
            tmp = Path(tempfile.mkdtemp(dir=str(base)))
            for p in files:
                (tmp / p).parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(root / p, tmp / p)
            mutate(tmp, k)
            G = check(tmp)
            codes = sorted({g.split(":", 1)[0].split(" ", 1)[0] for g in G}, key=lambda c: (len(c), c))
            if want:
                nrej += bool(G); hit = want in codes; nhit += hit
                tgt = [g for g in G if g.startswith(want)]
                out.append("control %s (%s): %s; rules fired: %s; intended %s fired: %s; %s message: %s"
                           % (k, desc, "REJECTED" if G else "NOT REJECTED", ",".join(codes) or "-", want,
                              "YES" if hit else "NO", want, tgt[0][:170] if tgt else "-"))
            else:
                nbok += not G
                out.append("benign control %s (%s): %s; rules fired: %s"
                           % (k, desc, "PASSED (not rejected)" if not G else "FALSE POSITIVE", ",".join(codes) or "-"))
            shutil.rmtree(tmp)
        good = nrej == nneg and nhit == nneg and nbok == nben
        out.append("CONTROLS: %d/%d negative controls rejected; intended rule fired in %d/%d; benign controls passed %d/%d -> %s"
                   % (nrej, nneg, nhit, nneg, nbok, nben, "PASS" if good else "FAIL"))
        ok = ok and good
    text = "\n".join(out) + "\n"
    sys.stdout.write(text)
    if a.log:
        Path(a.log).write_text(text, encoding="utf-8")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
