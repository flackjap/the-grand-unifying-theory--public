#!/usr/bin/env python3
"""D2 r31 (t1226-cf809a): negative controls K1-K12 of PREREG §7 plus K13-K15 (PREREG_R1_ADDENDUM), each on a scratch copy.

    python3 -I sim/lab/d2_r31_b6dalg-t1226-cf809a/run_controls.py [--root R] [--log P]

Copies the report, register and the frozen files from ROOT into $LAB_SCRATCH/r31_controls/Kn/, applies one
mutation, runs check_r31.py --root on the copy and requires exit 1 (REJECTED). The working tree is not written.
"""
import argparse, os, shutil, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True
import check_r31 as C  # noqa: E402
import edits as E  # noqa: E402  (revision 1: K13/K14 re-apply the deferred texts held as data)


def tr_line(n, f):
    def m(tr, reg):
        L = tr.split("\n")
        L[n - 1] = f(L[n - 1])
        return "\n".join(L), reg
    return m


def reg_sub(old, new, count=1):
    def m(tr, reg):
        assert old in reg, old
        return tr, reg.replace(old, new, count)
    return m


def r22_sub(old, new):
    def m(tr, reg):
        i = reg.index(C.HEADING)
        assert old in reg[i:], old
        return tr, reg[:i] + reg[i:].replace(old, new, 1)
    return m


def insert_tr_line(tr, reg):
    L = tr.split("\n")
    return "\n".join(L[:500] + ["- inserted line"] + L[500:]), reg


CONTROLS = [
    # revision 1: K1, K2, K3, K7 and K9 are re-targeted from deferred report lines (which C1 now rejects on any
    # change) to the applied line 378 and to the r22 rows, so they exercise the content rules
    ("K1 G_r80 R0=24 labelled certified (TR 378)", tr_line(378, lambda s: s.replace(" Discretization and box errors are not controlled.", " The G_r80 R0=24 two-centre cell is also certified. Discretization and box errors are not controlled."))),
    ("K2 UNDECIDED dropped (TR 378)", tr_line(378, lambda s: s.replace("UNDECIDED", "open"))),
    ("K3 'does not affect any of the cited B6d verdicts' appended (TR 378)", tr_line(378, lambda s: s.replace(" Discretization and box errors are not controlled.", " This does not affect any of the cited B6d verdicts. Discretization and box errors are not controlled."))),
    ("K4 register status cell changed (B6D-11)", reg_sub("| OPEN_QUESTION | This SOR solver. | `research/track-b/B6d-two-body-solver-control/REPORT_STAGE2.md:170`, `research/track-b/B6d-two-body-solver-control/REPORT_STAGE2.md:282` | UNREVIEWED |",
                                                         "| OPEN_QUESTION | This SOR solver. | `research/track-b/B6d-two-body-solver-control/REPORT_STAGE2.md:170`, `research/track-b/B6d-two-body-solver-control/REPORT_STAGE2.md:282` | REVIEWED-SAME-PROVIDER |")),
    ("K5 existing register row edited (B6D-16 claim)", reg_sub("the algebraic error stays unbounded (B6D-11).", "the algebraic error is bounded for P1 and S1 (B6D-11).")),
    ("K6 report edit outside the declared lines (TR 441)", tr_line(441, lambda s: s + " ")),
    ("K7 test (a) row called certified (r22/L323 row)", r22_sub("that S4 encloses", "that S4 encloses, so the test (a) row is certified by S4")),
    ("K8 'answered' for B6D-20 (r22 row)", r22_sub("`CLAIMS_REGISTER.md:703`: partly answered for its first item.", "`CLAIMS_REGISTER.md:703`: answered for its first item.")),
    ("K9 A3–A6 premise removed (TR 378)", tr_line(378, lambda s: s.replace("A3–A6 of the stage-4b report", "the stage-4b report"))),
    ("K10 'peer-reviewed' in the r22 section", r22_sub("Additive notes (D1 r22, 2026-12-26;", "Additive notes (D1 r22, 2026-12-26; peer-reviewed;")),
    ("K11 certificates said to bound the discretisation error (TR 378)", tr_line(378, lambda s: s.replace(" Discretization and box errors are not controlled.", " Hence the certificates bound the discretisation error as well."))),
    ("K12 line inserted into the report (line count changed)", insert_tr_line),
    # revision 1 additions
    ("K13 deferred line edited (TR 440, round-0 correction re-applied)", tr_line(440, lambda s: s.replace(
        "so the verdict is UNDECIDED (B6D-31); no rigorous algebraic-error bound exists.",
        "so the verdict is UNDECIDED (B6D-31). " + E.STD_TR))),
    ("K14 r31 header note appended to line 20 (deferred)", tr_line(20, lambda s: s + E.HEADER_NOTE)),
    ("K15 deferral disclosure removed from the r22 revision note", r22_sub("are DEFERRED-CHECKER-CONFLICT:", "are left as they are:")),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--log", default=None)
    a = ap.parse_args()
    root = Path(a.root).resolve()
    base = Path(os.environ.get("LAB_SCRATCH", "data/lab/scratch")).resolve() / "r31_controls"
    if base.exists():
        shutil.rmtree(base)
    out, rej = [], 0
    for i, (name, mut) in enumerate(CONTROLS):
        d = base / ("K%d" % (i + 1))
        for p in list(C.FROZEN) + [C.TR, C.REG]:
            (d / p).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(root / p, d / p)
        tr, reg = mut((d / C.TR).read_text(encoding="utf-8"), (d / C.REG).read_text(encoding="utf-8"))
        (d / C.TR).write_text(tr, encoding="utf-8"); (d / C.REG).write_text(reg, encoding="utf-8")
        p = subprocess.run([sys.executable, "-I", str(HERE / "check_r31.py"), "--root", str(d)], capture_output=True, text=True)
        fails = [l for l in p.stdout.split("\n") if l.startswith("FAIL")]
        ok = p.returncode == 1 and fails
        rej += bool(ok)
        out.append("%s: %s | %s" % (name, "REJECTED" if ok else "ACCEPTED (control failed)", (fails[0][:200] if fails else "no FAIL line")))
    out.append("CONTROLS: %d/%d rejected -> %s" % (rej, len(CONTROLS), "PASS" if rej == len(CONTROLS) else "FAIL"))
    text = "\n".join(out) + "\n"
    sys.stdout.write(text)
    if a.log:
        Path(a.log).write_text(text, encoding="utf-8")
    return 0 if rej == len(CONTROLS) else 1


if __name__ == "__main__":
    sys.exit(main())
