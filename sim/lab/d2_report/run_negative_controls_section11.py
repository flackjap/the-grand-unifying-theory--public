#!/usr/bin/env python3
"""Negative controls for check_section11.py (lab task D2 r12; PREREG P7 NC1-NC12, plus NC13-NC15 and positive control PC2 of deviation D1, revision r1). Each control mutates a scratch
copy (report, audit directory or article) and requires the checker to exit 1; the unmodified state must exit 0.
Writes only to a temporary directory under $TMPDIR. Run from the repository root:
  python3 -I sim/lab/d2_report/run_negative_controls_section11.py
"""
import os, shutil, subprocess, sys, tempfile

REP = "publication/2026-12/TECHNICAL_REPORT.md"
ART = "publication/2026-12/POPULAR_SCIENCE_ARTICLE.md"
AUD = "data/lab/d2_report/section11"
CHK = [sys.executable, "-I", "sim/lab/d2_report/check_section11.py"]


def run(extra):
    return subprocess.run(CHK + extra, capture_output=True, text=True).returncode


def main():
    tmp = tempfile.mkdtemp(prefix="nc11_")
    src = open(REP, encoding="utf-8").read()
    res = [("positive control (unmodified)", run([]), 0)]

    def mutate(name, old, new):
        assert src.count(old) >= 1, name
        p = os.path.join(tmp, name + ".md")
        open(p, "w", encoding="utf-8").write(src.replace(old, new, 1))
        return ["--report", p]

    def audit_copy(name, fn):
        d = os.path.join(tmp, name)
        shutil.copytree(AUD, d)
        fn(d)
        return ["--audit-dir", d]

    def edit_file(path, old, new):
        t = open(path, encoding="utf-8").read()
        assert old in t, (path, old)
        open(path, "w", encoding="utf-8").write(t.replace(old, new, 1))

    def drop_row(d):
        p = os.path.join(d, "audit.csv")
        lines = open(p, encoding="utf-8").read().splitlines(True)
        open(p, "w", encoding="utf-8").write("".join(l for l in lines if not l.startswith("B6D-12,")))

    s11 = src[src.index("<!-- D2-SECTION-11-BEGIN -->"):]
    # Section-11 mutations replace the first occurrence after the Section-11 begin marker only.
    def mutate_s11(name, old, new):
        assert old in s11, name
        p = os.path.join(tmp, name + ".md")
        i = src.index("<!-- D2-SECTION-11-BEGIN -->")
        open(p, "w", encoding="utf-8").write(src[:i] + s11.replace(old, new, 1))
        return ["--report", p]

    ctrls = [
        ("NC1 wrong status tag", mutate_s11("nc1", "[reg: B4S-24; OPEN_QUESTION; REVIEWED-CROSS-PROVIDER]",
                                           "[reg: B4S-24; OPEN_QUESTION; UNREVIEWED]")),
        ("NC2 wrong kind tag", mutate_s11("nc2", "[reg: B6-14; OPEN_QUESTION; UNREVIEWED]",
                                         "[reg: B6-14; HYPOTHESIS; UNREVIEWED]")),
        ("NC3 dropped audit row", audit_copy("nc3", drop_row)),
        ("NC4 edit outside Section 11", mutate("nc4", "## 7. Negative results and their scope",
                                              "## 7. Negative results and their scopes")),
        ("NC5 injected 'proven' on an open item",
         mutate_s11("nc5", "- **[OPEN_QUESTION]** The continuum outward radiated-energy fraction",
                    "- **[OPEN_QUESTION]** Now proven: the continuum outward radiated-energy fraction")),
        ("NC6 unlabelled unit", mutate_s11("nc6", "- **[OPEN_QUESTION]** Excited (noded) radial states and their criteria.",
                                          "- Excited (noded) radial states and their criteria.")),
        ("NC7 verdict outside the set",
         audit_copy("nc7", lambda d: edit_file(os.path.join(d, "audit.csv"), ",STALE-OPEN,", ",PARTLY-OPEN,"))),
        ("NC8 unknown U11 row cited", mutate_s11("nc8", "[unreg: U11-2]", "[unreg: U11-9]")),
        ("NC9 open entry missing from Section 11",
         mutate_s11("nc9", "- **[OPEN_QUESTION]** Why the deep-low-end slope sensitivity is about three orders of magnitude larger than in the interval. [reg: B2-31; OPEN_QUESTION; UNREVIEWED]\n", "")),
        ("NC10 PREREG edited after hashing",
         audit_copy("nc10", lambda d: edit_file(os.path.join(d, "PREREG.md"), "Verdict set (exactly one per entry)",
                                                "Verdict set (one or more per entry)"))),
        ("NC11 work-in-progress wording",
         mutate_s11("nc11", "- **[OPEN_QUESTION]** Excited (noded) radial states and their criteria.",
                    "- **[OPEN_QUESTION]** Excited (noded) radial states and their criteria, currently being worked on.")),
    ]
    ap = os.path.join(tmp, "article.md")
    t = open(ART, encoding="utf-8").read()
    open(ap, "w", encoding="utf-8").write(t.replace("Its continuum counterpart remains an open question",
                                                   "Its continuum counterpart is settled", 1))
    ctrls.append(("NC12 article edited", ["--article", ap]))
    # Deviation D1 (2026-12-14, revision r1, review finding F3): the reviewer's discriminating O1 mutations.
    b227 = "- **[OPEN_QUESTION]** Excited (noded) radial states and their criteria."
    ctrls += [
        ("NC13 'unconditionally proven' on an open item",
         mutate_s11("nc13", b227, b227[:-1] + "; this is unconditionally proven.")),
        ("NC14 'no longer open, proven' on an open item",
         mutate_s11("nc14", b227, b227[:-1] + ": no longer open, proven.")),
        ("NC15 'under premises shown to hold' on an open item",
         mutate_s11("nc15", b227, b227[:-1] + ", under premises shown to hold.")),
    ]
    for name, extra in ctrls:
        res.append((name, run(extra), 1))
    # Positive control for the negation exemption: a directly negated settled word must still pass.
    res.append(("PC2 negated 'not proven' on an open item (must pass)",
                run(mutate_s11("pc2", b227, b227[:-1] + "; not proven.")), 0))
    shutil.rmtree(tmp)
    ok = True
    for name, rc, want in res:
        good = rc == want
        ok &= good
        print("%-45s exit %d (want %d) %s" % (name, rc, want, "OK" if good else "UNEXPECTED"))
    print("negative controls section11: %d mutations, %s" % (len(res) - 2, "PASS (all caught, both positive controls pass)" if ok else "FAIL"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
