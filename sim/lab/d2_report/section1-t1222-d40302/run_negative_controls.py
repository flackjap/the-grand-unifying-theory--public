#!/usr/bin/env python3
"""Pre-registered negative controls NC01-NC20 for check_section1.py (task t1222-d40302, PREREG §6).
Each control mutates a copy in a temporary directory and must make the checker exit non-zero with the
named rule. The unmodified draft must pass. Run from the repository root:
    python3 -I sim/lab/d2_report/section1-t1222-d40302/run_negative_controls.py
Exit 0 = baseline passes and every control is rejected with its rule; 1 otherwise.
"""
import re, shutil, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
CHECK = HERE / "check_section1.py"
DRAFT = Path("research/track-d/D2-section1-t1222-d40302/SECTION1_DRAFT.md")
DATA = Path("data/lab/d2_report/section1-t1222-d40302")
REPORT = Path("publication/2026-12/TECHNICAL_REPORT.md")


def sub1(text, old, new):
    assert old in text, "mutation anchor missing: %r" % old[:60]
    return text.replace(old, new, 1)


def add_unit(text, unit):
    anchor = "### 1.6"
    return sub1(text, anchor, unit + "\n\n" + anchor)


def first_unit(text, prefix):
    for l in text.split("\n"):
        if l.startswith(prefix):
            return l
    raise AssertionError(prefix)


def mutations(t):
    m = {}
    u = first_unit(t, "- **[MODEL_ASSUMPTION]** N1")
    m["NC01"] = ("L", {"draft": sub1(t, u, u.replace("**[MODEL_ASSUMPTION]** ", "", 1))})
    m["NC02"] = ("L", {"draft": sub1(t, u, u.replace("**[MODEL_ASSUMPTION]**", "**[MODEL_ASSUMPTION]** **[HYPOTHESIS]**", 1))})
    m["NC03"] = ("Q", {"draft": sub1(t, "manifestacije jedne fundamentalne", "manifestacije jedne fundamentalnе")})  # Cyrillic e
    m["NC04"] = ("Q", {"draft": sub1(t, "istrazivacki_dosije.md:76]", "istrazivacki_dosije.md:77]")})
    m["NC05"] = ("R", {"draft": sub1(t, "[reg: B1-14; MODEL_ASSUMPTION; UNREVIEWED]", "[reg: B1-14; MODEL_ASSUMPTION; REVIEWED-CROSS-PROVIDER]")})
    m["NC06"] = ("R", {"draft": sub1(t, "[reg: B1-14; MODEL_ASSUMPTION; UNREVIEWED]", "[reg: B1-999; MODEL_ASSUMPTION; UNREVIEWED]")})
    m["NC07"] = ("U", {"draft": sub1(t, "[unreg: U1-1]", "[unreg: U1-1] [unreg: U1-99]")})
    m["NC08"] = ("U", {"draft": t.rstrip("\n") + "\n| U1-98 | Orphan row | none |\n"})
    m["NC09"] = ("G", {"draft": add_unit(t, "- **[NUMERICAL_OBSERVATION]** The B6d stage-2d failure refutes the foundational hypothesis. [scope: CL1] [unreg: U1-1]")})
    m["NC10"] = ("G", {"draft": add_unit(t, "- **[NUMERICAL_OBSERVATION]** These results support the Dynamic-Space Hypothesis. [scope: CL1] [unreg: U1-1]")})
    v = first_unit(t, "- **[HYPOTHESIS]** Axiom 1")
    m["NC11"] = ("T", {"draft": sub1(t, v, re.sub(r" \[author's translation: [^\]]*\]", "", v))})
    m["NC12"] = ("SC", {"draft": sub1(t, u, re.sub(r" \[scope: [^\]]*\]", "", u))})
    m["NC13"] = ("X", {"draft": sub1(t, "### 1.4 ", "#### 1.4 ")})
    m["NC14"] = ("C", {"draft": add_unit(t, "- **[MODEL_ASSUMPTION]** CL6 is a further class. [scope: none] [unreg: U1-8]")})
    m["NC15"] = ("H", {"report_mutate": True})
    m["NC16"] = ("S", {"data_mutate": True})
    d = first_unit(t, "- **[DERIVATION]**")
    m["NC17"] = ("P", {"draft": sub1(t, d, d.replace("Premises: ", "", 1))})
    m["NC18"] = ("Q", {"draft": add_unit(t, "- **[HYPOTHESIS]** ⟦Axiom 1. Space and matter are manifestations of one fundamental physical structure.⟧[loc: docs/Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md:76] [author's translation: none] [scope: x] [unreg: U1-1]")})
    m["NC19"] = ("G", {"draft": add_unit(t, "- **[DERIVATION]** Premises: C1A-01. The foundational hypothesis is confirmed by the C1a identity. [scope: CL1] [unreg: U1-1]")})
    n3 = re.search(r"⟦Positive and negative results[^⟧]*⟧\[loc: [^\]]*\]", t).group(0)
    m["NC20"] = ("N", {"draft": sub1(t, n3, "(N3 text omitted)")})
    return m


def run(draft, report=None, data=None):
    cmd = [sys.executable, "-I", str(CHECK), "--draft", str(draft)]
    if report:
        cmd += ["--report", str(report)]
    if data:
        cmd += ["--data", str(data)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    return r.returncode, r.stdout


def main():
    text = DRAFT.read_text(encoding="utf-8")
    out, ok = [], True
    rc, so = run(DRAFT)
    out.append("BASELINE exit=%d %s" % (rc, so.strip().split("\n")[-1]))
    ok &= rc == 0
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        for nc, (rule, spec) in sorted(mutations(text).items()):
            d, rep, dat = DRAFT, None, None
            if "draft" in spec:
                d = td / (nc + ".md")
                d.write_text(spec["draft"], encoding="utf-8")
            if spec.get("report_mutate"):
                rep = td / (nc + "_TR.md")
                b = bytearray(REPORT.read_bytes())
                b[100] = (b[100] + 1) % 256
                rep.write_bytes(bytes(b))
            if spec.get("data_mutate"):
                dat = td / (nc + "_data")
                shutil.copytree(DATA, dat)
                p = dat / "overreach_totals.csv"
                p.write_text(p.read_text() + "x\n")
            rc, so = run(d, rep, dat)
            rules = sorted(set(re.findall(r"FAIL \[([A-Z]+)\]", so)))
            rejected = rc != 0 and rule in rules
            ok &= rejected
            out.append("%s expect=%s exit=%d rules=%s -> %s" % (nc, rule, rc, ",".join(rules), "REJECTED" if rejected else "NOT REJECTED"))
    out.append("SUMMARY: %s" % ("all controls rejected with the named rule; baseline PASS" if ok else "FAILURE"))
    print("\n".join(out))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
