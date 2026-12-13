#!/usr/bin/env python3
"""Negative controls for check_section10.py (lab task D2 r8). Each control mutates a scratch copy of the
report (or of data/lab/d2_repro) and requires the checker to exit 1; the unmodified report must exit 0.
Writes only to a temporary directory under $TMPDIR. Run from the repository root:
  python3 -I sim/lab/d2_report/run_negative_controls_section10.py
"""
import json, os, shutil, subprocess, sys, tempfile

REP = "publication/2026-12/TECHNICAL_REPORT.md"
CHK = [sys.executable, "-I", "sim/lab/d2_report/check_section10.py", "--no-chain"]


def run(extra):
    return subprocess.run(CHK + extra, capture_output=True, text=True).returncode


def main():
    tmp = tempfile.mkdtemp(prefix="nc10_")
    src = open(REP, encoding="utf-8").read()
    res = []

    def mutate(name, old, new):
        assert src.count(old) >= 1, name
        p = os.path.join(tmp, name + ".md")
        open(p, "w", encoding="utf-8").write(src.replace(old, new, 1))
        return ["--report", p]

    rc0 = run([])
    res.append(("positive control (unmodified)", rc0, 0))
    ctrls = [
        ("NC1 wrong hash", mutate("nc1", "0a391d87848b7eaa8a47531fc2e44aee181c7b90dc5936afa3ee00e865c8f159",
                                  "0a391d87848b7eaa8a47531fc2e44aee181c7b90dc5936afa3ee00e865c8f158")),
        ("NC2 verdict not backed by the comparison log",
         mutate("nc2", "| `data/lab/d2_repro/cmp_R2.txt` | REPRODUCED-BYTE-IDENTICAL |",
                "| `data/lab/d2_repro/cmp_R2.txt` | REPRODUCED-WITHIN-TOLERANCE |")),
        ("NC3 unlabelled line", mutate("nc3", "- **[NUMERICAL_OBSERVATION]** Total re-run wall-clock time",
                                       "- Total re-run wall-clock time")),
        ("NC4 'reviewed' wording above the register status",
         mutate("nc4", "and three reproduce within their pre-registered rules",
                "and three reproduce within their pre-registered rules, so these claims are now reviewed")),
        ("NC5 register status raised in a citation",
         mutate("nc5", "[reg: B1-01; NUMERICAL_OBSERVATION; UNREVIEWED] |",
                "[reg: B1-01; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] |")),
        ("NC6 verdict category not pre-registered",
         mutate("nc6", "| `data/lab/d2_repro/cmp_R3.txt` | REPRODUCED-BYTE-IDENTICAL |",
                "| `data/lab/d2_repro/cmp_R3.txt` | REPRODUCED |")),
        ("NC7 edit outside Section 10", mutate("nc7", "## 7. Negative results and their scope",
                                               "## 7. Negative results and their scopes")),
    ]
    d = os.path.join(tmp, "repro")
    shutil.copytree("data/lab/d2_repro", d)
    os.remove(os.path.join(d, "cmp_R4.txt"))
    ctrls.append(("NC8 comparison log missing", ["--repro-dir", d]))
    d9 = os.path.join(tmp, "repro9")
    shutil.copytree("data/lab/d2_repro", d9)
    rp = os.path.join(d9, "rev1", "runs.json")
    runs = json.load(open(rp))
    runs["R5"]["prereg_sha256_at_start"] = "0" * 64
    json.dump(runs, open(rp, "w"))
    ctrls.append(("NC9 confirmation run without the frozen PREREG hash", ["--repro-dir", d9]))
    for name, extra in ctrls:
        res.append((name, run(extra), 1))
    shutil.rmtree(tmp)
    ok = True
    for name, rc, want in res:
        good = rc == want
        ok &= good
        print("%-55s exit %d (want %d) %s" % (name, rc, want, "OK" if good else "UNEXPECTED"))
    print("negative controls section10: %s" % ("PASS" if ok else "FAIL"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
