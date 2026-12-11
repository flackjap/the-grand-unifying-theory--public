#!/usr/bin/env python3
"""Negative controls for check_section4_c1a.py (lab task D2 r4).

Writes deliberately corrupted copies of TECHNICAL_REPORT.md into
$LAB_SCRATCH/d2s4c1a/ (default data/lab/scratch/d2s4c1a/) and requires the
checker to exit non-zero on each, naming the expected rule. Also runs the
positive control (committed report) and the chain: C1a reconstruction ->
check_section4_force.py -> its reconstruction -> check_section3.py.
Exit 0 only if every control behaves as expected.
"""
import os
import subprocess
import sys

REPORT = "publication/2026-12/TECHNICAL_REPORT.md"
CHK = "sim/lab/d2_report/check_section4_c1a.py"
OUT = os.path.join(os.environ.get("LAB_SCRATCH", "data/lab/scratch"), "d2s4c1a")

# (id, description, old, new, expected rule)
MUT = [
    ("N01", "wrong status (C1A-03 upgraded)", "[reg: C1A-03; NUMERICAL_OBSERVATION; UNREVIEWED]",
     "[reg: C1A-03; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER]", "R1"),
    ("N02", "wrong number (largest deviation)", "largest value 4.937e-12", "largest value 4.973e-12", "V1"),
    ("N03", "missing label (C1A-12 bullet)", "- **[DERIVATION]** Massive $\\sigma$", "- Massive $\\sigma$", "L1"),
    ("N04", "novelty claim", "and no novelty is claimed. [reg: C1A-02", "and the identity is novel. [reg: C1A-02", "G1"),
    ("N05", "printed ratio called discriminating", "it is not a discriminating test.", "it is a discriminating test.", "G2"),
    ("N06", "historical bare-mass formula not marked deficient", "miss the factor $1/(1-\\alpha_b)$", "include the factor $1/(1-\\alpha_b)$", "G3"),
    ("N07", "unreg reference to a missing row", "[unreg: U4C-4]", "[unreg: U4C-9]", "U1"),
    ("N08", "wrong kind (C1A-01 as ESTABLISHED)", "[reg: C1A-01; DERIVATION; REVIEWED-CROSS-PROVIDER]",
     "[reg: C1A-01; ESTABLISHED; REVIEWED-CROSS-PROVIDER]", "R1"),
    ("N09", "wrong number (bare-mass ratio)", "$M_g/M_i$ is 0.9562 at", "$M_g/M_i$ is 0.9566 at", "V1"),
    ("N10", "N3 scope sentence weakened", "it bears neither for nor against the foundational Dynamic-Space Hypothesis",
     "it supports the foundational Dynamic-Space Hypothesis", "G4"),
    ("N11", "audit verdict without a fix", "Fixed: §4.13 says", "§4.13 says", "A1"),
    ("N12", "end marker removed", "<!-- D2-SECTION-4-C1A-END -->", "", "S0"),
]


def run(args):
    p = subprocess.run([sys.executable, "-I"] + args, capture_output=True, text=True)
    return p.returncode, p.stdout


def main():
    os.makedirs(OUT, exist_ok=True)
    text = open(REPORT, encoding="utf-8").read()
    ok = True
    rc, out = run([CHK])
    print("P00 committed report: exit %d, %s" % (rc, out.strip().splitlines()[-1]))
    ok &= rc == 0
    r1 = os.path.join(OUT, "TR.recon_c1a.md")
    r2 = os.path.join(OUT, "TR.recon_force.md")
    rc, _ = run([CHK, "--reconstruct", r1])
    rc2, out2 = run(["sim/lab/d2_report/check_section4_force.py", "--report", r1, "--reconstruct", r2])
    rc3, out3 = run(["sim/lab/d2_report/check_section3.py", "--report", r2])
    print("P01 force checker on C1a-stripped copy: exit %d, %s" % (rc2, out2.strip().splitlines()[-1]))
    print("P02 Section 3 checker on force-stripped copy: exit %d, %s" % (rc3, out3.strip().splitlines()[-1]))
    ok &= rc == 0 and rc2 == 0 and rc3 == 0
    for mid, desc, old, new, rule in MUT:
        if text.count(old) < 1:
            print("%s %s: mutation target not found -> CONTROL BROKEN" % (mid, desc))
            ok = False
            continue
        path = os.path.join(OUT, "TR.%s.md" % mid)
        open(path, "w", encoding="utf-8").write(text.replace(old, new, 1))
        rc, out = run([CHK, "--report", path])
        hit = ("FAIL %s:" % rule) in out
        good = rc != 0 and hit
        ok &= good
        print("%s %s: exit %d, expected rule %s %s -> %s" % (mid, desc, rc, rule, "reported" if hit else "NOT reported",
                                                             "OK" if good else "CONTROL FAILED"))
    print("NEGATIVE CONTROLS: %s (%d mutations)" % ("ALL OK" if ok else "FAILURE", len(MUT)))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
