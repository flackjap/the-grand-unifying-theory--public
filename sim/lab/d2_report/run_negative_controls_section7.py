#!/usr/bin/env python3
"""Negative controls for check_section7.py (lab task D2 r5).

Writes deliberately corrupted copies of TECHNICAL_REPORT.md into
$LAB_SCRATCH/d2s7/ (default data/lab/scratch/d2s7/) and requires the checker to
exit non-zero on each, naming the expected rule. Also runs the positive control
(committed report) and the reconstruction chain: Section-7 reconstruction ->
check_section4_c1a.py -> its reconstruction -> check_section4_force.py -> its
reconstruction -> check_section3.py. Exit 0 only if every control behaves as expected.
"""
import os
import subprocess
import sys

REPORT = "publication/2026-12/TECHNICAL_REPORT.md"
D = "sim/lab/d2_report/"
CHK = D + "check_section7.py"
OUT = os.path.join(os.environ.get("LAB_SCRATCH", "data/lab/scratch"), "d2s7")

# (id, description, old, new, expected rule)
MUT = [
    ("N01", "wrong status (B6D-16 upgraded)", "1.9015%; under the origin-centred condition the same bound holds in all 12 cells. [reg: B6D-16; NUMERICAL_OBSERVATION; UNREVIEWED]",
     "1.9015%; under the origin-centred condition the same bound holds in all 12 cells. [reg: B6D-16; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER]", "R1"),
    ("N02", "wrong kind (B4K-15 as ESTABLISHED)", "nonlinear stability. [reg: B4K-15; DERIVATION; UNREVIEWED]",
     "nonlinear stability. [reg: B4K-15; ESTABLISHED; UNREVIEWED]", "R1"),
    ("N03", "wrong number (G_ref X3 value)", "`G_h16` 1.9263% and `G_ref` 1.9015%", "`G_h16` 1.9263% and `G_ref` 1.9105%", "V1"),
    ("N04", "missing label", "- **[DERIVATION]** Negative result: the generalized kernel", "- Negative result: the generalized kernel", "L1"),
    ("N05", "negative result generalized to the foundational hypothesis",
     "they do not establish that a stationary two-body force law fails",
     "they show that the foundational Dynamic-Space Hypothesis fails", "G5"),
    ("N06", "operational failure cited as evidence",
     "timed out twice (an identical re-run of an oversized task); this is not evidence for or against any claim.",
     "timed out twice (an identical re-run of an oversized task); this shows that the B4k computation is infeasible.", "O1"),
    ("N07", "N3 scope sentence missing",
     "it is not generalized to other model classes, and it bears neither for nor against the foundational Dynamic-Space Hypothesis",
     "it applies to this model class", "G4"),
    ("N08", "unreg citation without a row", "| U7-3 | **[NUMERICAL_OBSERVATION]**", "| U7-93 | **[NUMERICAL_OBSERVATION]**", "U1"),
    ("N09", "audit verdict without a fix", "NEEDS-QUALIFICATION. Fixed: §7.3 says", "NEEDS-QUALIFICATION. §7.3 says", "A1"),
    ("N10", "end marker removed", "<!-- D2-SECTION-7-END -->", "", "S0"),
    ("N11", "possible-artefact verdict without its dependence", "POSSIBLE-ARTEFACT. Dependence: the minK tolerance",
     "POSSIBLE-ARTEFACT. The minK tolerance", "A1"),
    ("N12", "byte changed outside the Section-7 block (Section 3)", "### 3.7 Retracted register entries", "### 3.7 Retracted register entry", "S0"),
    ("N13", "coverage item (e) heading removed", "### 7.6 (e) B6:", "### 7.6 B6:", "R4"),
    ("N14", "operational failure unit cites a register entry",
     "timed out twice (an identical re-run of an oversized task); this is not evidence for or against any claim. [unreg: U7-9]",
     "timed out twice (an identical re-run of an oversized task); this is not evidence for or against any claim. [unreg: U7-9] [reg: B4K-03; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER]", "O1"),
    # r1 additions (review findings F1 and F6)
    ("N15", "extra negative-result unit with no audit row",
     "Negative result (B2): on the coarse 77-gap pool the global form of the slope test fails, so the dense refinement is required. [reg: B2-20; NUMERICAL_OBSERVATION; UNREVIEWED]",
     "Negative result (B2): on the coarse 77-gap pool the global form of the slope test fails, so the dense refinement is required. [reg: B2-20; NUMERICAL_OBSERVATION; UNREVIEWED]\n"
     "- **[NUMERICAL_OBSERVATION]** Negative result (B2): the low-frequency extrapolation fails. [reg: B2-14; HYPOTHESIS; UNREVIEWED]", "A2"),
    ("N16", "generalization behind an unrelated negation ('not minor: they refute')",
     "which is not a negative result about the level itself. [unreg: U7-1]",
     "which is not a negative result about the level itself. [unreg: U7-1]\n"
     "- **[DERIVATION]** These failures are not minor: they refute the foundational hypothesis. [unreg: U7-1]", "G5"),
    ("N17", "paraphrased generalization without the keyword 'hypothesis'",
     "which is not a negative result about the level itself. [unreg: U7-1]",
     "which is not a negative result about the level itself. [unreg: U7-1]\n"
     "- **[DERIVATION]** Taken together, these failures mean that matter cannot be an excitation of space. [unreg: U7-1]", "G5"),
    ("N18", "count word and tally changed ('four of the five' -> 'all five')",
     "four of the five step-3a settings (step-3a tally `FAIL=4, PASS=1`)",
     "all five step-3a settings (step-3a tally `FAIL=5, PASS=0`)", "V1"),
    ("N19", "audit row of an imposed/inserted item (B6-23) removed",
     "| U7-42 | **[NUMERICAL_OBSERVATION]** Historical massive-mediator control", "| U7-99 | **[NUMERICAL_OBSERVATION]** Historical massive-mediator control", "A2"),
]


def run(args):
    p = subprocess.run([sys.executable, "-I"] + args, capture_output=True, text=True)
    return p.returncode, p.stdout


def last(out):
    s = out.strip().splitlines()
    return s[-1] if s else "(no output)"


def main():
    os.makedirs(OUT, exist_ok=True)
    text = open(REPORT, encoding="utf-8").read()
    ok = True
    rc, out = run([CHK])
    print("P00 committed report: exit %d, %s" % (rc, last(out)))
    ok &= rc == 0
    r7, rc1, rf, r3 = (os.path.join(OUT, n) for n in ("TR.recon_s7.md", "TR.recon_c1a.md", "TR.recon_force.md", "TR.recon_s3.md"))
    rc, _ = run([CHK, "--reconstruct", r7])
    ok &= rc == 0
    rca, outa = run([D + "check_section4_c1a.py", "--report", r7, "--reconstruct", rc1])
    rcf, outf = run([D + "check_section4_force.py", "--report", rc1, "--reconstruct", rf])
    rc3, out3 = run([D + "check_section3.py", "--report", rf])
    print("P01 C1a checker on Section-7-stripped copy: exit %d, %s" % (rca, last(outa)))
    print("P02 force checker on C1a-stripped copy: exit %d, %s" % (rcf, last(outf)))
    print("P03 Section 3 checker on force-stripped copy: exit %d, %s" % (rc3, last(out3)))
    ok &= rca == 0 and rcf == 0 and rc3 == 0
    b0 = text.index("<!-- D2-SECTION-7-BEGIN -->")
    b1 = text.index("<!-- D2-SECTION-7-END -->") + len("<!-- D2-SECTION-7-END -->")
    for mid, desc, old, new, rule in MUT:
        if text.count(old) < 1:
            print("%s %s: mutation target not found -> CONTROL BROKEN" % (mid, desc))
            ok = False
            continue
        # r1: every mutation except N12 must hit the Section-7 block, and its first occurrence must lie there
        if mid != "N12" and not (b0 <= text.index(old) < b1):
            print("%s %s: first mutation target lies outside the Section-7 block -> CONTROL BROKEN" % (mid, desc))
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
