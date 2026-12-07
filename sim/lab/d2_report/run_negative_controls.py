#!/usr/bin/env python3
"""Negative controls for check_section3.py (D2 r2).

Each control writes a mutated copy of the report, the register or a data file
into the scratch area ($LAB_SCRATCH/d2_negctl, default data/lab/scratch/d2_negctl),
runs the checker on it, and requires (a) a non-zero exit status and (b) that the
expected rule code is among the failures. The committed files are only read.

Usage (repository root):
  python3 -I sim/lab/d2_report/run_negative_controls.py --log data/lab/d2_report/negative_controls.log
Exit 0 if every control fails as expected, 1 otherwise.
"""
import argparse
import os
import re
import shutil
import subprocess
import sys

REPORT = "publication/2026-12/TECHNICAL_REPORT.md"
REGISTER = "publication/2026-12/CLAIMS_REGISTER.md"
CHECKER = "sim/lab/d2_report/check_section3.py"


def sub_once(text, old, new):
    if old not in text:
        raise SystemExit("control set-up failed: %r not found" % old)
    return text.replace(old, new, 1)


def line_edit(text, marker, fn):
    lines = text.split("\n")
    hit = [i for i, l in enumerate(lines) if marker in l]
    if not hit:
        raise SystemExit("control set-up failed: marker %r not found" % marker)
    lines[hit[0]] = fn(lines[hit[0]])
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--log", default=None)
    a = ap.parse_args()
    scratch = os.path.join(os.environ.get("LAB_SCRATCH", "data/lab/scratch"), "d2_negctl")
    if os.path.isdir(scratch):
        shutil.rmtree(scratch)
    os.makedirs(scratch)
    rep = open(REPORT).read()
    reg = open(REGISTER).read()

    controls = []  # (name, expected rule, kind, payload)
    controls.append(("N1 unknown ID", "R1", "report",
                     sub_once(rep, "[reg: B1-03; ", "[reg: B1-93; ")))
    controls.append(("N2 status mismatch", "R2", "report",
                     sub_once(rep, "[reg: B4S-05; NUMERICAL_OBSERVATION; UNREVIEWED]",
                              "[reg: B4S-05; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER]")))
    controls.append(("N3 retracted claim asserted", "R3", "report",
                     line_edit(rep, "cannot decay completely into free",
                               lambda l: l + " [reg: B2-33; DERIVATION; RETRACTED]")))
    controls.append(("N4 numeric mismatch", "R10", "report",
                     sub_once(rep, "1.320615e-7", "1.320715e-7")))
    controls.append(("N5 unlabeled substantive sentence", "R5", "report",
                     line_edit(rep, "reproduces all 59 numeric table cells",
                               lambda l: l.replace("**[NUMERICAL_OBSERVATION]** ", "", 1))))
    controls.append(("N6 kind mismatch", "R2", "report",
                     sub_once(rep, "[reg: B2-14; HYPOTHESIS;", "[reg: B2-14; NUMERICAL_OBSERVATION;")))
    controls.append(("N7 'reviewed' on an UNREVIEWED entry", "R4", "report",
                     sub_once(rep, "finite-matrix statement with no continuum content.",
                              "finite-matrix statement with no continuum content, as reviewed.")))
    controls.append(("N8 stability overclaim", "R9", "report",
                     line_edit(rep, "against the pre-registered GROWING threshold",
                               lambda l: l.replace("threshold Re λ ≥ 1e-3.", "threshold Re λ ≥ 1e-3; hence the soliton is stable.", 1))))
    controls.append(("N9 retracted entry not listed", "R8", "report",
                     "\n".join(l for l in rep.split("\n") if "[reg: B2-36;" not in l)))
    controls.append(("N10 uncited substantive sentence", "R6", "report",
                     line_edit(rep, "printed period 13.255",
                               lambda l: re.sub(r" \[reg: [^\]]+\]", "", l))))
    controls.append(("N11 outline outside Section 3 edited", "S0", "report",
                     sub_once(rep, "11. Open problems", "11. Open problems and solved problems")))
    controls.append(("N12 register status changed (mutated register copy)", "R2", "register",
                     re.sub(r"(\| B4S-05 \|.*\| )UNREVIEWED( \| PN-B4S \|)", r"\1REVIEWED-SAME-PROVIDER\2", reg, count=1)))
    controls.append(("N13 label inconsistent with cited kind", "R7", "report",
                     line_edit(rep, "roughly like $c/\\ln(1/\\sigma_0)$",
                               lambda l: l.replace("**[HYPOTHESIS]**", "**[NUMERICAL_OBSERVATION]**", 1))))
    controls.append(("N14 corrupted data file (mutated data root copy)", "R10", "data", None))

    out = []
    bad = 0
    out.append("Negative controls for check_section3.py (D2 r2). Scratch: %s" % os.path.relpath(scratch))
    out.append("Each control must exit non-zero AND report its expected rule code.")
    out.append("")
    for i, (name, rule, kind, payload) in enumerate(controls, 1):
        d = os.path.join(scratch, "N%02d" % i)
        os.makedirs(d)
        args = [sys.executable, "-I", CHECKER]
        if kind == "report":
            p = os.path.join(d, "TECHNICAL_REPORT.md")
            open(p, "w").write(payload)
            args += ["--report", p]
        elif kind == "register":
            if payload == reg:
                raise SystemExit("control set-up failed: register mutation did not apply")
            p = os.path.join(d, "CLAIMS_REGISTER.md")
            open(p, "w").write(payload)
            args += ["--register", p]
        else:  # data: copy the data files the value map reads, corrupt one value
            for sub in ("data/lab/b1", "data/lab/b4s"):
                shutil.copytree(sub, os.path.join(d, sub))
            for fn in os.listdir("data/lab"):
                if fn.startswith("b2_") and os.path.isfile(os.path.join("data/lab", fn)):
                    shutil.copy(os.path.join("data/lab", fn), os.path.join(d, "data/lab", fn))
            vp = os.path.join(d, "data/lab/b4s/verdicts.csv")
            t = open(vp).read()
            if "1.320615e-07" not in t:
                raise SystemExit("control set-up failed: value not in verdicts.csv")
            open(vp, "w").write(t.replace("1.320615e-07", "1.420615e-07", 1))
            args += ["--root", d]
        r = subprocess.run(args, capture_output=True, text=True)
        rules = sorted(set(re.findall(r"^FAIL (\w+):", r.stdout, re.M)))
        ok = r.returncode != 0 and rule in rules
        if not ok:
            bad += 1
        first = [l for l in r.stdout.splitlines() if l.startswith("FAIL %s:" % rule)][:1]
        out.append("%s" % name)
        shown = ["python3"] + [os.path.relpath(x) if os.path.isabs(x) else x for x in args[1:]]
        out.append("  command: %s" % " ".join(shown))
        out.append("  exit code: %d   failing rules: %s   expected: %s   -> %s" % (r.returncode, ",".join(rules) or "-", rule, "OK (fails as expected)" if ok else "CONTROL DID NOT FAIL AS EXPECTED"))
        if first:
            out.append("  first %s message: %s" % (rule, first[0][:200]))
        out.append("")
    out.append("SUMMARY: %d controls, %d failed as expected, %d did not" % (len(controls), len(controls) - bad, bad))
    text = "\n".join(out) + "\n"
    sys.stdout.write(text)
    if a.log:
        open(a.log, "w").write(text)
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
