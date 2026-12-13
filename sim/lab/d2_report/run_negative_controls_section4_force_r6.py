#!/usr/bin/env python3
"""Negative controls for check_section4_force_r6.py (lab task D2 r6).

Each control applies one mutation to an in-memory copy of the report, writes it to a
temporary file (under $TMPDIR, inside the lab scratch area), runs the r6 checker on it
and requires exit code 1 and a failure of the expected rule. Logs go to --logdir.
Exit 0 only if every control exits 1 with its expected rule.
"""
import argparse
import os
import subprocess
import sys
import tempfile

REPORT = "publication/2026-12/TECHNICAL_REPORT.md"
CHECKER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "check_section4_force_r6.py")

CONTROLS = [
    ("nc1_bound_fails_limit", "re-inserted BOUND-FAILS as a limit result", ["F2"],
     "the pre-registered verdict is BOUND-FAILS, a finite-box result at the tested grids and not a limit result: in the joint $(L,h)$ limit at $R_0=24$ the bound is UNDECIDED under both conditions.",
     "the pre-registered verdict is BOUND-FAILS in the joint $(L,h)$ limit at $R_0=24$, a finite-box result confirmed."),
    ("nc2_status_raised", "status tag of B6D-31 raised to REVIEWED-CROSS-PROVIDER", ["INNER-R1", "F3"],
     "X3 limit verdict UNDECIDED at $R_0=24$: in the joint $(L,h)$ limit the B6C-12 bound $\\lvert X_3-1\\rvert\\le1.9\\%$ is neither shown to hold nor shown to fail, under either exterior condition; that both point estimates lie above 1.9% is not a failure verdict, and nothing is stated for other $R_0$. [reg: B6D-31; NUMERICAL_OBSERVATION; UNREVIEWED]",
     "X3 limit verdict UNDECIDED at $R_0=24$: in the joint $(L,h)$ limit the B6C-12 bound $\\lvert X_3-1\\rvert\\le1.9\\%$ is neither shown to hold nor shown to fail, under either exterior condition; that both point estimates lie above 1.9% is not a failure verdict, and nothing is stated for other $R_0$. [reg: B6D-31; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER]"),
    ("nc3_digit_altered", "number 1.9194 altered by one printed digit to 1.9195", ["NT6"],
     "two-centre $x^\\infty-1$ = 1.9194 pp", "two-centre $x^\\infty-1$ = 1.9195 pp"),
    ("nc4_origin_only", "re-introduced 'origin-centred only' B6C-12 qualifier", ["F2"],
     "these are finite-box results, not limit results, and in the joint limit",
     "so only the origin-centred version of the 1.9% bound holds on all four grids; these are finite-box results, not limit results, and in the joint limit"),
    ("nc5_s72_unqualified", "finite-box qualification removed from the Section 7.2 B6D-16 bullet", ["F1"],
     "Negative result on the tested finite grids (a finite-box result, not a limit result): under the two-centre",
     "Negative result: under the two-centre"),
    ("nc6_outside_edit", "edit outside the edited regions (Section 3 heading)", ["S0R6"],
     "### 3.1 Model and premises", "### 3.1 Model and its premises"),
    ("nc7_retired_unreg", "retired unreg row U4-8 cited again", ["F5"],
     "[reg: B6D-16; NUMERICAL_OBSERVATION; UNREVIEWED] [reg: B6D-31; NUMERICAL_OBSERVATION; UNREVIEWED]\n",
     "[reg: B6D-16; NUMERICAL_OBSERVATION; UNREVIEWED] [reg: B6D-31; NUMERICAL_OBSERVATION; UNREVIEWED] [unreg: U4-8]\n"),
    ("nc8_b6c12_conditional_origin", "B6C-12 wording conditioned on the origin-centred condition alone", ["F2", "F4"],
     "with the origin-centred Robin exterior condition for $\\sigma$ (one of two computational choices, neither selected)",
     "Conditional on the origin-centred Robin exterior condition for $\\sigma$"),
    # revision 1 (review R-03, R-01): the reviewer's uncaught mutations, and removal of the B6D-17 restriction
    ("nc9_shown_to_fail_limit", "'is shown to fail' in the joint limit (reviewer mutation m1)", ["F2"],
     "is neither shown to hold nor shown to fail, under either exterior condition; that both",
     "is shown to fail under the two-centre condition; that both"),
    ("nc10_persists_violated", "'persists in the limit, so the bound is violated' (reviewer mutation m5)", ["F2"],
     "it does not establish that the infinite-domain value is independent of the exterior condition, and it selects neither condition.",
     "the excess persists in the limit, so the bound is violated."),
    ("nc11_condition_selected", "an exterior condition called physically correct (reviewer mutation m2)", ["F6"],
     "A pass under one computational condition is not the true outcome.",
     "The two-centre one is the physically correct one."),
    ("nc12_force_law", "'supports a Newtonian gravitational force law' (reviewer mutation m7)", ["F7"],
     "it says nothing about whether a limit exists and is superseded by stage 2d.",
     "it is superseded by stage 2d, which supports a Newtonian gravitational force law."),
    ("nc13_b6d17_unrestricted", "B6D-17 restriction removed from the Section 4.5 Q3 bullet (review R-01)", ["F8"],
     "was measured for $X_3$ at $R_0=24$ only: $X_1$ and $X_2$ have no admissible limit (B6D-36), and other $R_0$ were not tested. [reg: B6D-17;",
     "applies to all three quantities. [reg: B6D-17;"),
    # revision 1 (review R-05): the restored data-file captures are live (grid names are not NT6 tokens)
    ("nc14_datafile_grid", "location of the stage-2b X2 maximum altered from G_r80 to G_h16", ["INNER-V1"],
     "holds in 12 of 12 (maximum 0.4581%, `G_r80`, $R_0=24$)",
     "holds in 12 of 12 (maximum 0.4581%, `G_h16`, $R_0=24$)"),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--logdir", default="data/lab/d2_report/section4_force_r6")
    a = ap.parse_args()
    text = open(REPORT, encoding="utf-8").read()
    os.makedirs(a.logdir, exist_ok=True)
    summary = []
    bad = 0
    for name, desc, rules, old, new in CONTROLS:
        n = text.count(old)
        if n != 1:
            summary.append("%s: SETUP ERROR (anchor found %d times)" % (name, n))
            bad += 1
            continue
        mutated = text.replace(old, new)
        fd, path = tempfile.mkstemp(suffix=".md")
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(mutated)
        p = subprocess.run([sys.executable, "-I", "-B", CHECKER, "--report", path], capture_output=True, text=True)
        os.unlink(path)
        fails = [l for l in p.stdout.splitlines() if l.startswith("FAIL ")]
        hit = [r for r in rules if any(l.startswith("FAIL %s:" % r) for l in fails)]
        ok = p.returncode == 1 and len(hit) == len(rules)
        if not ok:
            bad += 1
        with open(os.path.join(a.logdir, "negcontrol_%s.log" % name), "w", encoding="utf-8") as f:
            f.write("control: %s\nmutation: %r -> %r\nexit: %d\nexpected rules: %s\n" % (desc, old[:160], new[:160], p.returncode, rules))
            f.write("\n".join(fails) + "\n")
            f.write(p.stdout.splitlines()[-1] + "\n")
        summary.append("%s: exit %d, expected %s, hit %s -> %s" % (name, p.returncode, rules, hit, "OK" if ok else "NOT CAUGHT"))
    summary.append("NEGATIVE CONTROLS: %d of %d caught" % (len(CONTROLS) - bad, len(CONTROLS)))
    out = "\n".join(summary) + "\n"
    sys.stdout.write(out)
    open(os.path.join(a.logdir, "negative_controls.log"), "w", encoding="utf-8").write(out)
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
