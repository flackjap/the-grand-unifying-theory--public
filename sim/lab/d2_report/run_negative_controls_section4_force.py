#!/usr/bin/env python3
"""Negative controls for check_section4_force.py (D2 r3).

Each control writes a mutated copy of the report into the scratch area
($LAB_SCRATCH/d2_s4f_negctl, default data/lab/scratch/d2_s4f_negctl), runs the
checker on it, and requires a non-zero exit and the expected rule code among
the failures. Committed files are only read.
Usage: python3 -I sim/lab/d2_report/run_negative_controls_section4_force.py --log data/lab/d2_report/section4_force/negative_controls.log
Exit 0 if every control fails as expected, 1 otherwise.
"""
import argparse
import os
import subprocess
import sys

REPORT = "publication/2026-12/TECHNICAL_REPORT.md"
CHECKER = "sim/lab/d2_report/check_section4_force.py"

CONTROLS = [
    ("C01 stage-2b number changed", "V1", "both at $R_0=24$: `G_h16` (1.9263%)", "both at $R_0=24$: `G_h16` (1.9363%)"),
    ("C02 status misquoted", "R1", "qualified in §4.6). [reg: B6C-12; CONDITIONAL_CONSTRUCTION; REVIEWED-SAME-PROVIDER]", "qualified in §4.6). [reg: B6C-12; CONDITIONAL_CONSTRUCTION; REVIEWED-CROSS-PROVIDER]"),
    ("C03 kind misquoted for B6-01", "R1", "[reg: B6-01; MODEL_ASSUMPTION; UNREVIEWED]", "[reg: B6-01; DERIVATION; UNREVIEWED]"),
    ("C04 exterior qualification dropped", "B1", "Proposed wording: \"Conditional on the origin-centred Robin exterior condition for", "Proposed wording: \"Conditional on the Robin exterior condition for"),
    ("C05 light bending called derived", "G1", "- **[NUMERICAL_OBSERVATION]** Prescribed, not derived: no light-bending,", "- **[NUMERICAL_OBSERVATION]** Light bending is derived from M-FLS. Also: no light-bending,"),
    ("C06 retracted entry asserted", "R2", "Withdrawn (RETRACTED, not asserted): the r0 comparison of a fitted", "Withdrawn: the r0 comparison of a fitted"),
    ("C07 second label in a unit", "L1", "- **[DERIVATION]** The functional form", "- **[DERIVATION]** **[HYPOTHESIS]** The functional form"),
    ("C08 'reviewed' on an UNREVIEWED unit", "R3", "Stage 2a, origin-centred condition: the three", "Stage 2a, origin-centred condition, reviewed: the three"),
    ("C09 unreg eligibility dropped", "U1", "REPORT_STAGE2B.md:23` | not yet eligible for the article |", "REPORT_STAGE2B.md:23` | eligible |"),
    ("C10 stage-2b statement without U4 citation", "U2", "the pre-registered verdict is BOUND-FAILS. [unreg: U4-8]", "the pre-registered verdict is BOUND-FAILS."),
    ("C11 text outside the block changed", "S0", "The other sections are still the outline below.", "The other sections are still the outline."),
    ("C12 C1a placeholder removed", "P1", "*Editorial:* Placeholder. The C1a virial-identity part of Section 4 will be drafted by a separate task.\n", ""),
    ("C13 unknown register ID", "R1", "[reg: B6D-12; OPEN_QUESTION; UNREVIEWED]", "[reg: B6D-99; OPEN_QUESTION; UNREVIEWED]"),
    ("C14 exterior condition designated correct", "G1", "Neither exterior condition is designated correct, and", "The two-centre condition is the correct condition, and"),
    ("C15 unheld number inserted", "N1", "the bounds are not conservative.", "the bounds are not conservative by 0.1234 pp."),
    ("C16 B6D-06 value changed", "V1", "(−3.8895%) and `G_z60`", "(−3.8795%) and `G_z60`"),
    # r1 controls (review findings F2/F3: reviewer mutations M1-M10 and low-digit/integer facts)
    ("C17 M1 'derived, not imposed'", "G1", "- **[NUMERICAL_OBSERVATION]** Prescribed, not derived: no light-bending,", "- **[NUMERICAL_OBSERVATION]** Light bending is derived from M-FLS, not imposed. No light-bending,"),
    ("C18 M2 'evidence for, not a proof'", "G1", "and they are evidence neither for nor against it.", "and they are evidence neither for nor against it. The scalar force is evidence for the hypothesis, not a proof."),
    ("C19 M3 X1 max location moved", "V1", "(maximum 0.4340%, `G_r80`, $R_0=24$), and", "(maximum 0.4340%, `G_ref`, $R_0=36$), and"),
    ("C20 M4 exceedances moved to R0=36", "V1", "binding cells, both at $R_0=24$:", "binding cells, both at $R_0=36$:"),
    ("C21 M5 X3 bound changed to 2.9%", "V1", "the $X_3$ bound of 1.9% is EXCEEDED", "the $X_3$ bound of 2.9% is EXCEEDED"),
    ("C22 M6 verdict flipped", "V1", "the pre-registered verdict is BOUND-FAILS.", "the pre-registered verdict is BOUND-HOLDS."),
    ("C23 M7 B6D-04 'capped solver only'", "B2", "in all 12 binding cells with converged $\\sigma$-solves, with maxima", "in all 12 binding cells with the capped solver only, with maxima"),
    ("C24 M8 editorial eligibility claim", "R3", "Every `[unreg: …]` statement is not yet eligible for the article.", "Every `[unreg: …]` statement is eligible for the article."),
    ("C25 M9 'removes the drift'", "G1", "it reduces but does not remove the drift.", "it removes the drift."),
    ("C26 M10 U4-12 relabelled ESTABLISHED", "L2", "| U4-12 | **[DERIVATION]**", "| U4-12 | **[ESTABLISHED]**"),
    ("C27 binding-cell total changed", "V1", "holds in 12 of 12 binding cells (maximum", "holds in 12 of 13 binding cells (maximum"),
    ("C28 unheld integer in a stage-2b unit", "N2", "(10 of 10 comparisons identical)", "(10 of 10 comparisons identical, 7 reruns)"),
    ("C29 Richardson value changed", "V1", "$p$-Richardson value +1.939%", "$p$-Richardson value +1.839%"),
    ("C30 h-refinement sequence reordered", "V1", "rises monotonically under $h$-refinement, 1.8707 → 1.9015 → 1.9263%", "rises monotonically under $h$-refinement, 1.9015 → 1.8707 → 1.9263%"),
    ("C31 exceeded grid swapped (4.6)", "V1", "is exceeded at $R_0=24$ on `G_h16` (1.9263%)", "is exceeded at $R_0=24$ on `G_h32` (1.9263%)"),
    ("C32 U4 row label differs from citing units", "L3", "| U4-15 | **[NUMERICAL_OBSERVATION]**", "| U4-15 | **[HYPOTHESIS]**"),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--log", default=None)
    a = ap.parse_args()
    scratch = os.path.join(os.environ.get("LAB_SCRATCH", "data/lab/scratch"), "d2_s4f_negctl")
    os.makedirs(scratch, exist_ok=True)
    base = open(REPORT, encoding="utf-8").read()
    out, bad = ["run_negative_controls_section4_force.py (D2 r3, revision r1)"], 0
    for name, rule, old, new in CONTROLS:
        if base.count(old) != 1:
            out.append("SETUP-ERROR %s: anchor found %d times" % (name, base.count(old)))
            bad += 1
            continue
        p = os.path.join(scratch, name.split()[0] + ".md")
        open(p, "w", encoding="utf-8").write(base.replace(old, new, 1))
        r = subprocess.run([sys.executable, "-I", CHECKER, "--report", p], capture_output=True, text=True)
        fails = [l for l in r.stdout.split("\n") if l.startswith("FAIL ")]
        rules = sorted({l.split()[1].rstrip(":") for l in fails})
        ok = r.returncode != 0 and rule in rules
        bad += 0 if ok else 1
        out.append("%s %s: exit %d, expected %s, rules %s" % ("OK  " if ok else "MISS", name, r.returncode, rule, ",".join(rules)))
    out.append("RESULT: %d of %d controls failed as expected" % (len(CONTROLS) - bad, len(CONTROLS)))
    s = "\n".join(out) + "\n"
    sys.stdout.write(s)
    if a.log:
        open(a.log, "w", encoding="utf-8").write(s)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
