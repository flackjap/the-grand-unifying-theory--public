#!/usr/bin/env python3
"""Negative controls for check_section3_b4k.py (lab task D2 r7).

Each control applies one mutation to an in-memory copy of the report, writes it to a
temporary file under $TMPDIR (inside the lab scratch area), runs the checker on it and
requires exit code 1 with a failure of the expected rule. The unmutated report must pass.
Exit 0 only if the baseline passes and every control fails with its expected rule.
"""
import argparse
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
REPORT = os.path.join(ROOT, "publication/2026-12/TECHNICAL_REPORT.md")
CHECKER = os.path.join(HERE, "check_section3_b4k.py")

CONTROLS = [
    ("nc1_wrong_status", "status tag of B4K-29 raised to REVIEWED-CROSS-PROVIDER", "G",
     "between 3.536115e-08 and 3.608875e-08. All gates pass", None,
     ("[reg: B4K-29; NUMERICAL_OBSERVATION; REVIEWED-SAME-PROVIDER]\n- **[NUMERICAL_OBSERVATION]** Step 3c at (0.30",
      "[reg: B4K-29; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER]\n- **[NUMERICAL_OBSERVATION]** Step 3c at (0.30")),
    ("nc2_untraced_number", "bracket end point altered by one printed digit", "N",
     None, None, ("between 5.323091e-08 and 5.432230e-08", "between 5.323091e-08 and 5.432231e-08")),
    ("nc3_outside_edit", "one word changed in Section 4 (outside the allowed regions)", "S",
     None, None, ("## 4. Effective geometry and Newtonian limit", "## 4. Effective geometry and the Newtonian limit")),
    ("nc4_missing_label", "classification label removed from the Theorem T bullet", "L",
     None, None, ("- **[DERIVATION]** Theorem T. Premises:", "- Theorem T. Premises:")),
    ("nc5_forbidden_novel", "novelty claim inserted", "F",
     None, None, ("Theorem T is therefore not new as a theorem,", "Theorem T is therefore not new as a theorem, although the M-FLS application is novel,")),
    ("nc6_prospective_adopted", "prospective minK rule presented as adopted", "F",
     None, None, ("and the prospective rule is not adopted.", "and the prospective rule is adopted.")),
    ("nc7_fail_dropped_s74", "rule (a) FAIL withdrawn in the corrected Section 7.4 line (any change to a listed line breaks rule S)", "S",
     None, None, ("the FAIL stays counted as a FAIL and the tally is unchanged (§3.16).", "the FAIL is withdrawn from the tally (§3.16).")),
    ("nc9_fail_dropped_block", "rule (a) FAIL no longer counted in the block's step-3b tally unit", "C",
     None, None, ("3 PASS, and every FAIL stays counted.", "3 PASS, and the FAILs are dropped.")),
    ("nc8_stability_claim", "nonlinear stability claim inserted", "F",
     None, None, ("It is a linear spectral statement about eigenvalues only and implies nothing", "Hence nonlinear stability is proven. It is a linear spectral statement about eigenvalues only and implies nothing")),
]


def run(path):
    p = subprocess.run([sys.executable, "-I", CHECKER, "--report", path], capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--log", default=None)
    a = ap.parse_args()
    text = open(REPORT, encoding="utf-8").read()
    lines, allok = [], True
    rc, out = run(REPORT)
    lines.append("baseline (unmutated report): exit %d (%s)" % (rc, out.strip().splitlines()[-1]))
    if rc != 0:
        allok = False
    tmpdir = os.environ.get("TMPDIR") or tempfile.gettempdir()
    for name, desc, rule, _a, _b, (old, new) in CONTROLS:
        if text.count(old) != 1:
            lines.append("%s: SETUP-ERROR (anchor found %d times)" % (name, text.count(old)))
            allok = False
            continue
        fd, path = tempfile.mkstemp(prefix="nc_s3b4k_", suffix=".md", dir=tmpdir)
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(text.replace(old, new, 1))
        rc, out = run(path)
        os.unlink(path)
        failed_rules = set(l.split()[1] for l in out.splitlines() if l.startswith("FAIL "))
        good = rc == 1 and rule in failed_rules
        allok &= good
        lines.append("%s: %s; exit %d; failing rules %s; expected %s -> %s" % (
            name, desc, rc, ",".join(sorted(failed_rules)) or "-", rule, "OK" if good else "CONTROL FAILED"))
    lines.append("RESULT %s (%d controls)" % ("ALL CONTROLS DISCRIMINATE" if allok else "FAIL", len(CONTROLS)))
    s = "\n".join(lines) + "\n"
    sys.stdout.write(s)
    if a.log:
        os.makedirs(os.path.dirname(os.path.abspath(a.log)), exist_ok=True)
        open(a.log, "w", encoding="utf-8").write(s)
    return 0 if allok else 1


if __name__ == "__main__":
    sys.exit(main())
