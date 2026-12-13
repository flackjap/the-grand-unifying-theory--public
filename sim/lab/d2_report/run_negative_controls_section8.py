#!/usr/bin/env python3
"""Negative controls for check_section8.py (lab task D2 r9). Each control corrupts a scratch copy of the report or
of table.csv and requires the checker to exit 1; the unmodified report must exit 0. Writes only under $TMPDIR.
  python3 -I sim/lab/d2_report/run_negative_controls_section8.py   (29 corruptions since revision 2)
"""
import os, shutil, subprocess, sys, tempfile

REP = "publication/2026-12/TECHNICAL_REPORT.md"
TAB = "data/lab/d2_report/section8/table.csv"
CHK = [sys.executable, "-I", "sim/lab/d2_report/check_section8.py", "--no-chain"]


def run(extra):
    return subprocess.run(CHK + extra, capture_output=True, text=True).returncode


def main():
    tmp = tempfile.mkdtemp(prefix="nc8_")
    src = open(REP, encoding="utf-8").read()
    tab = open(TAB, encoding="utf-8").read()

    def mut(name, old, new):
        assert src.count(old) >= 1, name
        p = os.path.join(tmp, name + ".md")
        open(p, "w", encoding="utf-8").write(src.replace(old, new, 1))
        return ["--report", p]

    def mtab(name, old, new):
        assert tab.count(old) >= 1, name
        p = os.path.join(tmp, name + ".csv")
        open(p, "w", encoding="utf-8").write(tab.replace(old, new, 1))
        return ["--table", p]

    def mline(name, prefix):  # delete the first line of the report that starts with prefix
        ls = src.splitlines(True)
        k = [j for j, x in enumerate(ls) if x.startswith(prefix)]
        assert k, name
        p = os.path.join(tmp, name + ".md")
        open(p, "w", encoding="utf-8").write("".join(ls[:k[0]] + ls[k[0] + 1:]))
        return ["--report", p]

    res = [("positive control (unmodified)", subprocess.run(CHK[:-1], capture_output=True, text=True).returncode, 0)]
    ctrls = [
        ("NC1 label softened (EXCEEDS->WITHIN) in table row I16",
         mut("nc1", "| 0.044 (S) | MARGIN-EXCEEDS-STATED-BUDGET | 1.1608 (X)", "| 0.044 (S) | MARGIN-WITHIN-STATED-BUDGET | 1.1608 (X)")),
        ("NC2 margin altered in row I24", mut("nc2", "| 1.9015 | 1.9 | 0.0015 |", "| 1.9015 | 1.9 | 0.0150 |")),
        ("NC3 invented budget for a NO-BUDGET item (I05)",
         mut("nc3", "| 1.09e-05 | — | NO-BUDGET-STATED |", "| 1.09e-05 | 1e-06 (P) | MARGIN-EXCEEDS-STATED-BUDGET |")),
        ("NC4 wrong PREREG hash", mut("nc4", "108fb1763352729b8af732b7ef1187ee84640b000ab2df8c53c7ed106f10193a",
                                      "108fb1763352729b8af732b7ef1187ee84640b000ab2df8c53c7ed106f10193b")),
        ("NC5 register status raised in a citation",
         mut("nc5", "[reg: B6D-16; NUMERICAL_OBSERVATION; UNREVIEWED] | stage 2b $X_3-1$, `G_h16`",
             "[reg: B6D-16; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] | stage 2b $X_3-1$, `G_h16`")),
        ("NC6 unlabelled bullet", mut("nc6", "- **[MODEL_ASSUMPTION]** All labels concern", "- All labels concern")),
        ("NC7 'reviewed' wording", mut("nc7", "This restates the registered BOUNDARY-SENSITIVE finding",
                                       "This reviewed result restates the registered BOUNDARY-SENSITIVE finding")),
        ("NC8 label count altered", mut("nc8", "Primary label counts: 4 MARGIN", "Primary label counts: 3 MARGIN")),
        ("NC9 edit outside Section 8 (Section 7 heading)",
         mut("nc9", "## 7. Negative results and their scope", "## 7. Negative results and their scopes")),
        ("NC10 header note without UNREVIEWED",
         mut("nc10", "threshold verdicts, drafted (lab task D2 r9, 2026-12-13) and UNREVIEWED;",
             "threshold verdicts, drafted (lab task D2 r9, 2026-12-13);")),
        ("NC11 non-category label", mut("nc11", "| 0.0303 (F) | MARGIN-WITHIN-STATED-BUDGET |", "| 0.0303 (F) | ROBUST |")),
        ("NC12 corrupted table.csv (label of I23 flipped)",
         mtab("nc12", "0.0248,MARGIN-EXCEEDS-STATED-BUDGET", "0.0248,MARGIN-WITHIN-STATED-BUDGET")),
        ("NC13 item row deleted (I29)", mut("nc13", "| I29 |", "| X29 |")),
        # revision 1 (review finding F4)
        ("NC14 budget-kind letter changed (I16 S->G)",
         mut("nc14", "| 0.044 (S) | MARGIN-EXCEEDS-STATED-BUDGET | 1.1608 (X)", "| 0.044 (G) | MARGIN-EXCEEDS-STATED-BUDGET | 1.1608 (X)")),
        ("NC15 N3 overreach sentence added",
         mut("nc15", "This restates the registered BOUNDARY-SENSITIVE finding",
             "This shows the Dynamic-Space Hypothesis fails. This restates the registered BOUNDARY-SENSITIVE finding")),
        ("NC16 cap effect called a certified error bound",
         mut("nc16", "That cap effect is an empirical solver difference, not an error bound.",
             "That cap effect is a certified error bound.")),
        ("NC17 post-hoc label altered (PH-B/I12)",
         mut("nc17", "| 6e-09 | 5e-09 | MARGIN-EXCEEDS-STATED-BUDGET |", "| 6e-09 | 5e-09 | MARGIN-WITHIN-STATED-BUDGET |")),
        ("NC18 post-hoc row deleted (PH-C/I29)", mut("nc18", "| PH-C/I29 |", "| PH-Z/I29 |")),
        ("NC19 post-hoc disclosure removed",
         mut("nc19", "Disclosed post-hoc side readings, not pre-registered:", "Additional readings:")),
        ("NC20 post-hoc reading silently replaces label of record (I14 row)",
         mut("nc20", "| 3.27e-08 | — | NO-BUDGET-STATED |", "| 3.27e-08 | 5e-08 (P) | MARGIN-WITHIN-STATED-BUDGET |")),
        # revision 2 (review finding R1-F2: the reviewer's five semantic corruptions, plus PH-D rows)
        ("NC21 refutation of B6D-16 added",
         mut("nc21", "Within the stated budget: the stage-2b FAIL at", "This audit refutes B6D-16. Within the stated budget: the stage-2b FAIL at")),
        ("NC22 error said bounded by the 1e-11 tolerance",
         mut("nc22", "That cap effect is an empirical solver difference, not an error bound.",
             "That cap effect is an empirical solver difference, not an error bound. The force-ratio error is bounded by the 1e-11 tolerance.")),
        ("NC23 N3 overreach without N1 trigger words",
         mut("nc23", "This restates the registered BOUNDARY-SENSITIVE finding",
             "These labels show that matter is not an excitation of space. This restates the registered BOUNDARY-SENSITIVE finding")),
        ("NC24 I16-I19 applicability caveat deleted", mline("nc24", "- **[MODEL_ASSUMPTION]** Applicability caveat on I16")),
        ("NC25 UNREVIEWED removed from the editorial line",
         mut("nc25", "The section is UNREVIEWED. It has had", "The section is final. It has had")),
        ("NC26 PH-D label altered (I21 EXCEEDS->WITHIN)",
         mut("nc26", "| 0.566 | 0.0146 | MARGIN-EXCEEDS-STATED-BUDGET |", "| 0.566 | 0.0146 | MARGIN-WITHIN-STATED-BUDGET |")),
        ("NC27 PH-A+D row deleted (I18)", mline("nc27", "| PH-A+D/I18 |")),
        ("NC28 NO-BUDGET scope caveat deleted (verified-absence wording)",
         mline("nc28", "- **[MODEL_ASSUMPTION]** Scope of NO-BUDGET-STATED")),
        ("NC29 generalisation beyond the model",
         mut("nc29", "Neither is refuted. Whether a solver figure", "This holds in general for any model. Whether a solver figure")),
    ]
    for name, extra in ctrls:
        res.append((name, run(extra), 1))
    shutil.rmtree(tmp)
    ok = True
    for name, rc, want in res:
        good = rc == want
        ok &= good
        print("%-58s exit %d (want %d) %s" % (name, rc, want, "OK" if good else "UNEXPECTED"))
    print("negative controls section8: %s" % ("PASS" if ok else "FAIL"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
