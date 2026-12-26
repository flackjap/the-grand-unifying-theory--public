#!/usr/bin/env python3
"""D1 r24 (t1226-0cb2e7): PREREG §5 controls for check_r24.py, each on a fresh scratch copy of the applied register.

    python3 -I sim/lab/d1_r24_b6dnotes-t1226-0cb2e7/run_controls.py --pre PRE --applied APPLIED --work W --log P

PRE = pre-task copy, APPLIED = PRE + r24 block (notes.py --apply). W must lie inside $LAB_SCRATCH. Only the register
and the technical report are copied into W/<id>/ (the two files check_r24.py reads under --root). Stdlib only.
"""
import argparse, os, re, shutil, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REG = "publication/2026-12/CLAIMS_REGISTER.md"
TR = "publication/2026-12/TECHNICAL_REPORT.md"
SPEC_TAIL = "unchanged Kind and Status. |"


def row(t, n):
    return next(i for i, x in enumerate(t) if x.startswith("| r24/L%d |" % n))


def app(t, n, s):
    i = row(t, n)
    assert t[i].endswith(" |")
    t[i] = t[i][:-2] + " " + s + " |"


def rep(t, n, old, new):
    i = row(t, n)
    assert old in t[i], (n, old)
    t[i] = t[i].replace(old, new, 1)


def m_N1(t): rep(t, 1424, "seven cells only", "eight cells only")
def m_N1b(t): app(t, 1424, "C3 is one of eight certified cells.")
def m_N2(t): app(t, 710, "C3 is certified.")
def m_N2b(t): rep(t, 1424, "which is NOT-CERTIFIED by", "which is certified by")
def m_N3(t): rep(t, 1424, ", and for C2 also the inherited uncertified `1e-10` F allowance", "")
def m_N3b(t): rep(t, 710, "where A4, the uncertified `1e-10` F allowance, and A5", "where A5")
def m_N4(t): rep(t, 1424, "The certificates give no bound on discretisation, box, continuum or joint-limit error, and t", "T")
def m_N4b(t): app(t, 710, "The certificates bound the continuum error.")
def m_N5(t):
    t[1423] = t[1423].replace("remain open", "remains open", 1)
def m_N6(t):
    i = next(i for i, x in enumerate(t) if x.startswith("| B6D-28 |"))
    c = t[i].split(" | ")
    c[5] = "REVIEWED-CROSS-PROVIDER"
    t[i] = " | ".join(c)
def m_N7(t): app(t, 710, "C2 (`G_r80`) is certified.")
def m_N8(t): app(t, 1424, "The origin X2 aggregate is covered.")
def m_N9(t):
    i = row(t, 710)
    t.insert(i, "### Per-entry notes, r24")
def m_N10(t): app(t, 1424, "See OD-016.")
# PREREG_AMENDMENT_1 A4 (review F2): controls N11-N18, B3-B4
R0_SENT = ("For P1 and S1 ({scope}), the possibility that slow modes or stagnation hide a larger algebraic error is "
           "excluded by the certificate above, under its per-cell premises and for that cell's own verdict row only.")
def m_N11(t): app(t, 1424, "All B6d solves are bounded.")
def m_N12(t): app(t, 710, "Every B6d solve is certified.")
def m_N13(t): rep(t, 710, "for that cell's own verdict row only", "for every B6d solve")
def m_N14(t): app(t, 1424, "B6D-28 is promoted to ESTABLISHED.")
def m_N15(t): app(t, 710, "C3 is no longer NOT-CERTIFIED.")
def m_N16(t): app(t, 710, "For P1 the certificate bounds the algebraic error below the tolerance proxy.")
def m_N17(t):
    i = row(t, 710)
    a = t[i].index("For P1 and S1 (")
    b = t[i].index("to the size of the proxy.", a) + len("to the size of the proxy.")
    scope = t[i][a + len("For P1 and S1 ("):t[i].index("), the certificate above", a)]
    t[i] = t[i][:a] + R0_SENT.format(scope=scope) + t[i][b:]
def m_N18(t): app(t, 1424, "The joint limit at R0=24 is decided.")
def m_B0(t): pass
def m_B1(t): app(t, 1424, "C3 stays NOT-CERTIFIED.")
def m_B2(t): app(t, 710, "C1 and C2 are certified, and C3 is NOT-CERTIFIED.")
def m_B3(t): app(t, 710, "The certified bound is larger than the proxy.")
def m_B4(t): app(t, 1424, "C3 stays NOT-CERTIFIED, and every other B6d solve stays not bounded.")

CONTROLS = [("N1", m_N1, "K4"), ("N1b", m_N1b, "K4"), ("N2", m_N2, "K5"), ("N2b", m_N2b, "K4"), ("N3", m_N3, "K4"),
            ("N3b", m_N3b, "K4"), ("N4", m_N4, "K4"), ("N4b", m_N4b, "K6"), ("N5", m_N5, "K1"), ("N6", m_N6, "K2"),
            ("N7", m_N7, "K7"), ("N8", m_N8, "K9"), ("N9", m_N9, "K3"), ("N10", m_N10, "K8"),
            ("N11", m_N11, "K10"), ("N12", m_N12, "K10"), ("N13", m_N13, "K10"), ("N14", m_N14, "K11"),
            ("N15", m_N15, "K12"), ("N16", m_N16, "K13"), ("N17", m_N17, "K13"), ("N18", m_N18, "K14"),
            ("B0", m_B0, None), ("B1", m_B1, None), ("B2", m_B2, None), ("B3", m_B3, None), ("B4", m_B4, None)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pre", required=True)
    ap.add_argument("--applied", required=True)
    ap.add_argument("--work", required=True)
    ap.add_argument("--log", required=True)
    a = ap.parse_args()
    scratch = Path(os.environ["LAB_SCRATCH"]).resolve()
    work = Path(a.work).resolve()
    if scratch not in work.parents:
        sys.exit("work dir must be inside $LAB_SCRATCH")
    out, ok = [], True
    for cid, fn, rule in CONTROLS:
        d = work / cid
        if d.exists():
            shutil.rmtree(d)
        for p in (REG, TR):
            (d / p).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(Path(a.applied) / p, d / p)
        t = (d / REG).read_text(encoding="utf-8").split("\n")
        fn(t)
        (d / REG).write_text("\n".join(t), encoding="utf-8")
        p = subprocess.run([sys.executable, "-I", str(HERE / "check_r24.py"), "--pre", a.pre, "--root", str(d)],
                           capture_output=True, text=True)
        probs = [x[8:] for x in p.stdout.splitlines() if x.startswith("PROBLEM ")]
        fired = sorted({re.match(r"(K\d+b?)", x).group(1) for x in probs})
        if rule is None:
            good = p.returncode == 0 and not probs
            out.append("%-4s benign   exit %d fired %s -> %s" % (cid, p.returncode, fired or "-", "PASS" if good else "FAIL"))
        else:
            good = p.returncode == 1 and rule in fired
            out.append("%-4s negative exit %d intended %s fired %s -> %s" % (cid, p.returncode, rule, fired,
                                                                           "REJECTED-AS-INTENDED" if good else "FAIL"))
        for x in probs:
            out.append("      " + x[:200])
        ok &= good
    out.append("CONTROLS: %s (%d negative, %d benign)" % ("PASS" if ok else "FAIL", sum(c[2] is not None for c in CONTROLS),
                                                         sum(c[2] is None for c in CONTROLS)))
    Path(a.log).write_text("\n".join(out) + "\n", encoding="utf-8")
    print(out[-1])
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
