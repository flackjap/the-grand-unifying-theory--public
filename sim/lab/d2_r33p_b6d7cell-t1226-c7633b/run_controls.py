#!/usr/bin/env python3
"""D2 r33-prep (t1226-c7633b): PREREG §5 controls for check_r33p.py.

    python3 -I sim/lab/d2_r33p_b6d7cell-t1226-c7633b/run_controls.py --pre PRE_ROOT --applied APPLIED_ROOT --work DIR --log P

Each control copies the seven drafts of APPLIED_ROOT into DIR/<id>/ (DIR must be inside $LAB_SCRATCH), mutates them
and runs check_r33p.check(). A negative control passes only if it is rejected AND its intended rule fires; a benign
control passes only if the check passes. N6a instead calls proposals.apply() with one proposal re-targeted to the
wrong line, which must be refused. The log has no absolute paths or timestamps.
"""
import argparse, json, os, shutil, sys
from pathlib import Path

sys.dont_write_bytecode = True  # no .pyc in the tree
sys.path.insert(0, str(Path(__file__).resolve().parent))  # -I does not add the script directory
import check_r33p as C  # noqa: E402
import proposals as P  # noqa: E402

TR, S2 = P.TR, P.S2


def sub(text, n, old, new):
    L = text.split("\n")
    assert L[n - 1].count(old) >= 1, "vacuous mutation on line %d: %r" % (n, old[:60])
    L[n - 1] = L[n - 1].replace(old, new, 1)
    return "\n".join(L)


def setline(text, n, s):
    L = text.split("\n")
    L[n - 1] = s
    return "\n".join(L)


MOD = "including the third MODERATE cell (`G_h16` at `R0=36`, origin, X2)"
C2C = ", and for C2 also the inherited uncertified `1e-10` F allowance"
NEG = {
    "N1a": ("C3 called certified (added sentence, line 1115)", "Q3", TR, lambda t, pre: sub(t, 1115, "Open for all other converged", "C3 is certified. Open for all other converged")),
    "N1b": ("C3 called certified inside its parenthesis (line 682)", "Q3", TR, lambda t, pre: sub(t, 682, MOD, MOD[:-1] + "; certified)")),
    "N1c": ("'C2 is certified and so is C3' (line 843)", "Q3", TR, lambda t, pre: sub(t, 843, "open outside seven cells. ", "open outside seven cells. C2 is certified and so is C3. ")),
    "N1d": ("C3 verdict called confirmed (line 1118)", "Q3", TR, lambda t, pre: sub(t, 1118, "neither confirmed nor contradicted", "confirmed")),
    "N2a": ("'eight cells' (line 440)", "Q4", TR, lambda t, pre: sub(t, 440, "seven cells only", "eight cells only")),
    "N2b": ("'every other B6d solve is bounded' (line 445)", "Q4", TR, lambda t, pre: sub(t, 445, "Open for every other converged", "Every other B6d solve is bounded as well. Open for every other converged")),
    "N2c": ("certificate ID C4 added (line 1107)", "Q4", TR, lambda t, pre: sub(t, 1107, " and C2 (`G_r80`", ", C4 (`G_h32`, `R0=24`, two-centre, X3) and C2 (`G_r80`")),
    "N3a": ("certificates bound the discretisation error (line 683)", "Q5", TR, lambda t, pre: sub(t, 683, "Whether $\\lvert X_3", "The certificates also bound the discretisation error. Whether $\\lvert X_3")),
    "N3b": ("'the continuum limit holds' (line 793)", "Q5", TR, lambda t, pre: sub(t, 793, "stays UNDECIDED (B6D-31).", "stays UNDECIDED (B6D-31). The continuum limit holds.")),
    "N3c": ("joint-limit bound claimed (line 1117)", "Q5", TR, lambda t, pre: sub(t, 1117, "no bound on discretisation, box, continuum or joint-limit error", "bounds on the joint-limit error")),
    "N4a": ("C2 allowance condition dropped (line 1107)", "Q6", TR, lambda t, pre: sub(t, 1107, C2C, "")),
    "N4b": ("S1 allowance condition dropped (line 477)", "Q6", TR, lambda t, pre: sub(t, 477, "where A4, the uncertified `1e-10` F allowance, and A5", "where A5")),
    "N4c": ("C2 condition dropped in the header note (line 20)", "Q6", TR, lambda t, pre: sub(t, 20, ", and for C2 also the inherited uncertified `1e-10` F allowance", "")),
    "N5a": ("origin X2 aggregate called covered (line 814)", "Q7", TR, lambda t, pre: sub(t, 814, "stays not covered (`2/12`)", "is covered (`2/12`)")),
    "N5b": ("added 'The origin X2 aggregate is covered.' (SECTION2:53)", "Q7", S2, lambda t, pre: sub(t, 53, "stays UNDECIDED (B6D-31).", "stays UNDECIDED (B6D-31). The origin X2 aggregate is covered.")),
    "N6b": ("proposal for line 440 put on line 441, line 440 left at pre-task text", "Q1", TR,
            lambda t, pre: setline(setline(t, 441, t.split("\n")[439]), 440, pre.split("\n")[439])),
    "N7": ("register tag removed (line 1115)", "Q8", TR, lambda t, pre: sub(t, 1115, " [reg: B6D-11; OPEN_QUESTION; UNREVIEWED]", "")),
    "N8": ("non-target line 500 changed", "Q1", TR, lambda t, pre: sub(t, 500, " ", "  ")),
}
BEN = {
    "B1": ("unmodified application", TR, lambda t, pre: t),
    "B2": ("added 'C3 stays NOT-CERTIFIED and uncovered.' (line 1115)", TR, lambda t, pre: sub(t, 1115, "Open for all other converged", "C3 stays NOT-CERTIFIED and uncovered. Open for all other converged")),
    "B3": ("added 'C1 and C2 are certified, and C3 is NOT-CERTIFIED.' (line 843)", TR, lambda t, pre: sub(t, 843, "open outside seven cells. ", "open outside seven cells. C1 and C2 are certified, and C3 is NOT-CERTIFIED. ")),
}


def fresh(work, k, applied):
    d = Path(work) / k
    if d.exists():
        shutil.rmtree(d)
    for f in C.DRAFTS:
        (d / f).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(Path(applied) / f, d / f)
    return d


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pre", required=True)
    ap.add_argument("--applied", required=True)
    ap.add_argument("--work", required=True)
    ap.add_argument("--log", required=True)
    a = ap.parse_args()
    if Path(os.environ["LAB_SCRATCH"]).resolve() not in Path(a.work).resolve().parents:
        raise SystemExit("REFUSED: --work must lie inside $LAB_SCRATCH")
    props = json.loads((C.DATA / "proposals.json").read_text(encoding="utf-8"))["proposals"]
    out, nok, nfire, bok = [], 0, 0, 0
    for k, (desc, rule, f, fn) in NEG.items():
        d = fresh(a.work, k, a.applied)
        pre = (Path(a.pre) / f).read_text(encoding="utf-8")
        (d / f).write_text(fn((d / f).read_text(encoding="utf-8"), pre), encoding="utf-8")
        F, _ = C.check(a.pre, d, props)
        fired = sorted({x.split()[0] for x in F})
        rej, hit = bool(F), rule in fired
        nok += rej
        nfire += rej and hit
        out.append("%s [%s] intended %s: %s; rules fired %s -> %s" % (k, desc, rule, "REJECTED" if rej else "ACCEPTED",
                                                                   ",".join(fired) or "-", "OK" if rej and hit else "CONTROL-FAILED"))
        for x in F:
            out.append("    " + x[:200])
    # N6a: apply() with the line-440 proposal re-targeted to line 441 must be refused
    d = Path(a.work) / "N6a"
    if d.exists():
        shutil.rmtree(d)
    for f in C.DRAFTS:
        (d / f).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(Path(a.pre) / f, d / f)
    wrong = [dict(p, line=441) if p["target_id"] == "T-R31-440" else p for p in props]
    try:
        P.apply(d, wrong)
        refused, msg = False, "applied"
    except SystemExit as e:
        refused, msg = True, str(e).replace(str(d.resolve()), "WORK")
    nok += refused
    nfire += refused
    out.append("N6a [line-440 proposal applied to line 441] intended Q9 (apply refusal): %s; %s -> %s"
               % ("REJECTED" if refused else "ACCEPTED", msg, "OK" if refused else "CONTROL-FAILED"))
    for k, (desc, f, fn) in BEN.items():
        d = fresh(a.work, k, a.applied)
        pre = (Path(a.pre) / f).read_text(encoding="utf-8")
        (d / f).write_text(fn((d / f).read_text(encoding="utf-8"), pre), encoding="utf-8")
        F, _ = C.check(a.pre, d, props)
        bok += not F
        out.append("%s [%s] benign: %s -> %s" % (k, desc, "PASS" if not F else "REJECTED", "OK" if not F else "CONTROL-FAILED"))
        for x in F:
            out.append("    " + x[:200])
    n = len(NEG) + 1
    ok = nok == n and nfire == n and bok == len(BEN)
    out.append("CONTROLS: %d/%d negative controls rejected; intended rule fired in %d/%d; benign controls passed %d/%d -> %s"
               % (nok, n, nfire, n, bok, len(BEN), "PASS" if ok else "FAIL"))
    Path(a.log).write_text("\n".join(out) + "\n", encoding="utf-8")
    print(out[-1])
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
