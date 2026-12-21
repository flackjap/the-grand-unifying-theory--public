#!/usr/bin/env python3
"""D2 r23 negative controls for check_r23.py.

Usage (from the repository root):
  python3 -I sim/lab/d2_report/r23_s7/run_controls.py SCRATCH_DIR
Writes mutated copies of the edited report, register or article into SCRATCH_DIR
(use $LAB_SCRATCH; nothing there is evidence) and requires check_r23.py to reject
each one with the named diagnostic. Also runs the unmutated files as a positive
control. Exit 0 iff all outcomes are as expected.
"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CHECK = HERE / "check_r23.py"
REPORT = Path("publication/2026-12/TECHNICAL_REPORT.md")
REGISTER = Path("publication/2026-12/CLAIMS_REGISTER.md")
ARTICLE = Path("publication/2026-12/POPULAR_SCIENCE_ARTICLE.md")


def sub_line(text, prefix, old, new):
    lines = text.split("\n")
    hits = [i for i, l in enumerate(lines) if l.startswith(prefix)]
    assert hits, prefix
    i = hits[0]  # first match: the register's entry row precedes its later mapping rows
    assert old in lines[i], (prefix, old)
    lines[i] = lines[i].replace(old, new, 1)
    return "\n".join(lines)


def drop_line(text, prefix):
    lines = text.split("\n")
    hits = [i for i, l in enumerate(lines) if l.startswith(prefix)]
    assert len(hits) == 1, prefix
    del lines[hits[0]]
    return "\n".join(lines)


# (name, target file, mutation, expected diagnostic)
CONTROLS = [
    ("K01 register status cell of B4K-11 changed", "register",
     lambda t: sub_line(t, "| B4K-11 |", "| REVIEWED-CROSS-PROVIDER |", "| REVIEWED-SAME-PROVIDER |"),
     "C1-REGISTER-HASH"),
    ("K02 article: one byte appended", "article", lambda t: t + " ", "C1-ARTICLE-HASH"),
    ("K03 report: §7.4 line edited (outside §§7.9-7.12)", "report",
     lambda t: sub_line(t, "- **[NUMERICAL_OBSERVATION]** Post hoc and non-binding", "remain counted", "are counted"),
     "C2-PREFIX"),
    ("K04 report: §8 line edited (after the Section-7 end marker)", "report",
     lambda t: sub_line(t, "## 8. Numerical methods", "error budgets", "error-budgets"),
     "C2-SUFFIX"),
    ("K05 report: header line inserted at the top", "report",
     lambda t: t.replace("\n\n## Outline", "\n> **D2 r23 header.**\n\n## Outline", 1),
     "C2-PREFIX"),
    ("K06 report: second bold label in the §7.9 B6b bullet", "report",
     lambda t: sub_line(t, "- **[DERIVATION]** The B6b task", "The write-scope", "**[MODEL_ASSUMPTION]** The write-scope"),
     "C3-LABEL"),
    ("K07 report: §7.9 bullet without an opening label", "report",
     lambda t: sub_line(t, "- **[DERIVATION]** The B4k author invocations", "- **[DERIVATION]** The B4k", "- The B4k"),
     "C3-LABEL"),
    ("K08 report: B4K-08 tag status in U7-36 changed", "report",
     lambda t: sub_line(t, "| U7-36 |", "[reg: B4K-08; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER]",
                        "[reg: B4K-08; NUMERICAL_OBSERVATION; REVIEWED-SAME-PROVIDER]"),
     "C4-TAG"),
    ("K09 report: B4K-32 tag Kind in U7-47 changed", "report",
     lambda t: sub_line(t, "| U7-47 |", "[reg: B4K-32; DERIVATION;", "[reg: B4K-32; NUMERICAL_OBSERVATION;"),
     "C4-TAG"),
    ("K10 report: U7-23 relabelled DERIVATION (tags stay NUMERICAL_OBSERVATION)", "report",
     lambda t: sub_line(t, "| U7-23 |", "**[NUMERICAL_OBSERVATION]**", "**[DERIVATION]**"),
     "C5-KIND-MIX"),
    ("K11 report: B6-03 tag moved back into the U7-30 statement column", "report",
     lambda t: sub_line(t, "| U7-30 |", "REVIEWED-SAME-PROVIDER] |",
                        "REVIEWED-SAME-PROVIDER] [reg: B6-03; NUMERICAL_OBSERVATION; REVIEWED-SAME-PROVIDER] |"),
     "C5-KIND-MIX"),
    ("K12 report: overclaim reinserted in U7-23", "report",
     lambda t: sub_line(t, "| U7-23 |", "and no dependence on `dgeev` is called certified",
                        "so the dependence on `dgeev` is certified, not open"),
     "C6-OVERCLAIM"),
    ("K13 report: removed §7.4 attribution quoted again in U7-36", "report",
     lambda t: sub_line(t, "| U7-36 |", "No `dgeev` split-type attribution",
                        "§7.4 says \"the three N=399 FAILs are attributed to the `dgeev` split type, not to the exact pair\". No `dgeev` split-type attribution"),
     "C6-OVERCLAIM"),
    ("K14 report: cluster-correspondence premise removed from U7-47", "report",
     lambda t: sub_line(t, "| U7-47 |", "is conditional on the cluster-correspondence premise, which is not shown",
                        "holds"),
     "C7-PREMISE"),
    ("K15 report: split-off row U7-46 deleted", "report", lambda t: drop_line(t, "| U7-46 |"), "C8-UNITS"),
    ("K16 report: U7-6 locator reverted to the stale :69", "report",
     lambda t: sub_line(t, "| U7-6 |", "TECHNICAL_REPORT.md:81`", "TECHNICAL_REPORT.md:69`"),
     "C9-LOCATOR"),
    ("K17 register: r12/drafts note text altered", "register",
     lambda t: sub_line(t, "| r12/drafts |", "drop `dgeev` split-type attributions", "keep `dgeev` split-type attributions"),
     "C9-LOCATOR"),
]


def run(report, register, article):
    p = subprocess.run([sys.executable, "-I", str(CHECK), "--report", str(report),
                        "--register", str(register), "--article", str(article)],
                       capture_output=True, text=True)
    return p.returncode, p.stdout


def main():
    scratch = Path(sys.argv[1])
    scratch.mkdir(parents=True, exist_ok=True)
    base = {"report": REPORT.read_text(encoding="utf-8"),
            "register": REGISTER.read_text(encoding="utf-8"),
            "article": ARTICLE.read_text(encoding="utf-8")}
    bad = 0
    rc, out = run(REPORT, REGISTER, ARTICLE)
    ok = rc == 0
    bad += not ok
    print("%s K00 positive control (unmutated files): rc=%d" % ("OK  " if ok else "BAD ", rc))
    for name, target, mut, diag in CONTROLS:
        paths = {"report": REPORT, "register": REGISTER, "article": ARTICLE}
        mpath = scratch / ("%s_%s.md" % (name.split()[0], target))
        mpath.write_text(mut(base[target]), encoding="utf-8")
        paths[target] = mpath
        rc, out = run(paths["report"], paths["register"], paths["article"])
        hit = [l for l in out.split("\n") if l.startswith("FAIL %s:" % diag)]
        ok = rc != 0 and bool(hit)
        bad += not ok
        print("%s %s: rc=%d, expected %s, %s" % ("OK  " if ok else "BAD ", name, rc, diag,
                                                 ("named diagnostic: " + hit[0][:160]) if hit else "diagnostic NOT found"))
    n = len(CONTROLS)
    print("CONTROLS: %d negative controls, %d rejected with the named diagnostic; positive control %s"
          % (n, n - (bad if bad else 0), "PASS" if run(REPORT, REGISTER, ARTICLE)[0] == 0 else "FAIL"))
    print("RESULT:", "PASS" if bad == 0 else "FAIL (%d unexpected outcomes)" % bad)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
