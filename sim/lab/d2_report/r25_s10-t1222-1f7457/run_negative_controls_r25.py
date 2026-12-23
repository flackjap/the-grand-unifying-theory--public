#!/usr/bin/env python3
"""Negative controls of PREREG P5 (c01-c17), PREREG_REV1 A4 (c18-c29b), PREREG_REV2 B4 (c30-c39) and PREREG_REV3 C4 (c40-c49): each mutated copy (in a scratch work dir) must make check_r25 FAIL.

Usage: python3 -I -B run_negative_controls_r25.py <base_report (exact or G3-masked)> <base_register> <workdir in $LAB_SCRATCH>
Control 0 (clean copies) must PASS. Mutations touch only copies under <workdir>.
"""
import os, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
CHECK = os.path.join(HERE, "check_r25.py")
REP, REG = "publication/2026-12/TECHNICAL_REPORT.md", "publication/2026-12/CLAIMS_REGISTER.md"
COV, D2 = "data/lab/d2_report/r25_s10-t1222-1f7457/coverage.csv", "docs/lab/D2_R25_REPORT.md"
V2 = "data/lab/b4k/reexec_step3c_b-t1222-5d975e/verdicts.csv"


def line_sub(text, start, old, new, count=1):
    out = []
    done = False
    for l in text.split("\n"):
        if not done and l.startswith(start) and old in l:
            l = l.replace(old, new, count); done = True
        out.append(l)
    if not done:
        raise SystemExit("control setup failed: %r not found in line %r" % (old, start))
    return "\n".join(out)


def ctl_report(start, old, new, count=1):
    return {REP: lambda t: line_sub(t, start, old, new, count)}


def ctl_reg(start, old, new, count=1):
    return {REG: lambda t: line_sub(t, start, old, new, count)}


CONTROLS = [
    ("c00 clean copies (must PASS)", {}, False),
    ("c01 n_neg 600/599 -> 601/599 in G3", ctl_report("| G3 |", "`n_neg` 600/599, `sign detQ` −1/+1, CERTIFIED, the location $[5.32", "`n_neg` 601/599, `sign detQ` −1/+1, CERTIFIED, the location $[5.32"), False),
    ("c02 upper end 5.432230 -> 5.432231", ctl_report("| G3 |", "5.432230]", "5.432231]"), False),
    ("c03 t1221-0eef92 verdict relabelled REPRODUCED-WITHIN-TOLERANCE", ctl_report("| G3 |", "stays **NOT-DETERMINED (operational)**", "stays **REPRODUCED-WITHIN-TOLERANCE**"), False),
    ("c04 NOT-DETERMINED (operational) erased from G3", ctl_report("| G3 |", "its governing pre-registered verdict stays **NOT-DETERMINED (operational)** as of record, ", ""), False),
    ("c05 B4K-30 Status -> REVIEWED-CROSS-PROVIDER", {REG: lambda t: line_sub(t, "| B4K-30 |", "| REVIEWED-SAME-PROVIDER |", "| REVIEWED-CROSS-PROVIDER |")}, False),
    ("c06 B4K-31 Kind changed", {REG: lambda t: line_sub(t, "| B4K-31 |", "| NUMERICAL_OBSERVATION |", "| DERIVATION |")}, False),
    ("c07 edit to the G6 row", ctl_report("| G6 |", "18 of 25 family rows", "17 of 25 family rows"), False),
    ("c08 'G3 stays open for (0.30, 0.1, 60)' re-inserted", ctl_report("| G3 |", "nothing is stated about other hosts", "G3 stays open for (0.30, 0.1, 60); nothing is stated about other hosts"), False),
    ("c09 record id t1222-5d975e -> t1222-5d975f", ctl_report("| G3 |", "Record t1222-5d975e", "Record t1222-5d975f"), False),
    ("c10 non-existent path in U10-23", ctl_report("| U10-23 |", "`docs/lab/D2_R25_REPORT.md`", "`docs/lab/D2_R25_REPORT_MISSING.md`"), False),
    # c11 and c24: locator strings adapted in revision 2 to the reworded sentences (PREREG_REV2 B1); same mutation intent
    ("c11 KILL_S disclosure removed", ctl_report("| G3 |", ", with `KILL_S` raised from 570 to 1500 s by runtime rebinding of the module constant", ""), False),
    ("c12 coverage.csv C2 result -> NOT-DETERMINED", {COV: lambda t: t.replace("IDENTICAL per part (composition),row A", "NOT-DETERMINED,row A")}, False),
    ("c13 t1222-5d975e verdicts.csv I5 B -> NOT-DETERMINED (scratch tree)", {V2: lambda t: t.replace("600|599|-1|1,600|599|-1|1,IDENTICAL", "600|599|-1|1,600|599|-1|1,NOT-DETERMINED")}, False),
    ("c14 label removed from U10-23", ctl_report("| U10-23 |", "**[DERIVATION]** ", ""), False),
    ("c15 'promoted' inserted in the register r18 note", {REG: lambda t: line_sub(t, "| r18/B4K-30 |", "no status change.", "entry promoted.")}, False),
    ("c16 extra r18 note row for B4K-29", {REG: lambda t: t.rstrip("\n") + "\n| r18/B4K-29 | B4K-29 | x | **Reproduction-record note (NUMERICAL_OBSERVATION, host-limited).** on the recorded host and toolchain. |\n"}, False),
    ("c17 t1222 verdict string erased from header", ctl_report("> **D2 r22", "(governing REPRODUCED-WITHIN-TOLERANCE,", "(governing,"), False),
    # PREREG_REV1 A4 (revision 1)
    ("c18 B4K-30 note n_neg 600/599 -> 599/600 (reviewer mutation 1)", ctl_reg("| r18/B4K-30 |", "`n_neg` 600/599", "`n_neg` 599/600"), False),
    ("c19 U10-23 t1222 verdict -> DIFFERS (reviewer mutation 2)", ctl_report("| U10-23 |", "REPRODUCED-WITHIN-TOLERANCE for t1222-5d975e", "DIFFERS for t1222-5d975e"), False),
    ("c20 run_step3c.sh -> missing.sh inside the G3 command span (reviewer mutation 3)", ctl_report("| G3 |", "sim/lab/b4k/run_step3c.sh", "sim/lab/b4k/missing.sh"), False),
    ("c21 U-RN [NUMERICAL_OBSERVATION] label removed", ctl_reg("**What r18 records.**", "**[NUMERICAL_OBSERVATION]** ", ""), False),
    ("c22 G3 (0.90) location replaced by the (0.30) location", ctl_report("| G3 |", "$[3.536115, 3.608875]", "$[5.323091, 5.432230]"), False),
    ("c23 G3 t1222 phase B wall 722.4 -> 540.1 (other record's value)", ctl_report("| G3 |", "phase B 722.4 s", "phase B 540.1 s"), False),
    ("c24 header KILL_S 570 -> 540 (valid cap value, wrong field)", ctl_report("> **D2 r22", "raised from 570 to 1500 s as its only override to the evaluation code; its review", "raised from 540 to 1500 s as its only override to the evaluation code; its review"), False),
    ("c25 G3 bare file name compare.py -> compar.py", ctl_report("| G3 |", "`compare.py`; record `research/track-b/B4k-krein-index/reexec-step3c-t1221", "`compar.py`; record `research/track-b/B4k-krein-index/reexec-step3c-t1221"), False),
    ("c26 B4K-31 note dgeev modulus -> the (0.90) value 4.646556e-08", ctl_reg("| r18/B4K-31 |", "modulus 1.320616e-07 (REAL)", "modulus 4.646556e-08 (REAL)"), False),
    ("c27 B4K-31 note extra committed number inserted outside templates", ctl_reg("| r18/B4K-31 |", "as OUTSIDE, on its", "as OUTSIDE (factor 2.456), on its"), False),
    ("c28 U10-23 t1221 verdict -> IDENTICAL (operational)", ctl_report("| U10-23 |", "stay NOT-DETERMINED (operational) for t1221-0eef92", "stay IDENTICAL (operational) for t1221-0eef92"), False),
    ("c29a U-RN [DERIVATION] -> [ESTABLISHED]", ctl_reg("**They change no claim cell", "**[DERIVATION]**", "**[ESTABLISHED]**"), False),
    ("c29b U-RN [DERIVATION] -> [MADE_UP]", ctl_reg("**They change no claim cell", "**[DERIVATION]**", "**[MADE_UP]**"), False),
    # PREREG_REV2 B4 (revision 2)
    ("c30 U-RN opening record id t1222-5d975e -> t1221-0eef92 (reviewer mutation 1)", ctl_reg("**What r18 records.**", "re-execution record t1222-5d975e (", "re-execution record t1221-0eef92 ("), False),
    ("c31 G3 bracket-#B verdicts.csv citation -> t1221-0eef92 verdicts.csv (reviewer mutation 2)", ctl_report("| G3 |", "§§1–3, 5; `data/lab/b4k/reexec_step3c_b-t1222-5d975e/verdicts.csv`", "§§1–3, 5; `data/lab/b4k/reexec_step3c-t1221-0eef92/verdicts.csv`"), False),
    ("c32 G3 timing fields T1, T2 and T6 -> T1, T2 and T3 (reviewer mutation 3)", ctl_report("| G3 |", "timing fields T1, T2 and T6", "timing fields T1, T2 and T3"), False),
    ("c33 header F3 phrase reverted to 'absent from this snapshot'", ctl_report("> **D2 r22", "its review record was not in this task's authoring snapshot of 2026-12-22 and is not cited)", "its review record is absent from this snapshot)"), False),
    ("c34 G3 t1221 run_phase.py path -> the t1222 one (exists)", ctl_report("| G3 |", "sim/lab/b4k/reexec_step3c_t1221-0eef92/run_phase.py <phase>", "sim/lab/b4k/reexec_step3c_b_t1222-5d975e/run_phase.py <phase>"), False),
    ("c35 B4K-31 note evidence rows I7, I8 -> I7, I6", ctl_reg("| r18/B4K-31 |", "rows I7, I8 and", "rows I7, I6 and"), False),
    ("c36 r18 per-entry header record id -> t1221-0eef92", ctl_reg("### Per-entry notes, r18:", "record t1222-5d975e", "record t1221-0eef92"), False),
    ("c37 G3 prep/finish cap 300 s -> 540 s", ctl_report("| G3 |", "and 300 s caps on prep and finish", "and 540 s caps on prep and finish"), False),
    ("c38 G3 outer cap attributed to prep instead of phase B", ctl_report("| G3 |", "on the phase-B background command", "on the prep background command"), False),
    ("c39 U10-23 span citation C2 rows A and B -> row B", ctl_report("| U10-23 |", "C2 (`bracket.csv` rows A and B)", "C2 (`bracket.csv` row B)"), False),
    # PREREG_REV3 C4 (c40-c49)
    ("c40 G3 `checks.csv` byte for byte -> `bracket.csv` (reviewer counterexample 1)", ctl_report("| G3 |", "`checks.csv` byte for byte", "`bracket.csv` byte for byte"), False),
    ("c41 G3 coverage.csv citation -> negative_controls.log (reviewer counterexample 2)", ctl_report("| G3 |", "U10-23 (`data/lab/d2_report/r25_s10-t1222-1f7457/coverage.csv`)", "U10-23 (`data/lab/d2_report/r25_s10-t1222-1f7457/negative_controls.log`)"), False),
    ("c42 G3 `checks.csv` byte for byte -> `summary.txt`", ctl_report("| G3 |", "`checks.csv` byte for byte", "`summary.txt` byte for byte"), False),
    ("c43 header task-report pointer -> D2_R24_REPORT.md (exists)", ctl_report("> **D2 r22", "See `docs/lab/D2_R25_REPORT.md`.", "See `docs/lab/D2_R24_REPORT.md`."), False),
    ("c44 U-RN check.log citation -> negative_controls.log", ctl_reg("**They change no claim cell", "(`data/lab/d2_report/r25_s10-t1222-1f7457/check.log`)", "(`data/lab/d2_report/r25_s10-t1222-1f7457/negative_controls.log`)"), False),
    ("c45 U10-23 PREREG.md -> PREREG_REV1.md (exists)", ctl_report("| U10-23 |", "-1f7457/PREREG.md`", "-1f7457/PREREG_REV1.md`"), False),
    ("c46 header premise `verdicts.csv` -> `runs.json`", ctl_report("> **D2 r22", "(premises: the committed `verdicts.csv` of the two G3", "(premises: the committed `runs.json` of the two G3"), False),
    ("c47 U10-23 supplementary clause removed", ctl_report("| U10-23 |", "; the records' `cmp_bracket.txt` and `cmp_summary.txt` serve only as supplementary consistency checks)", ")"), False),
    ("c48 U10-23 REPORT §3 tables -> §5 tables", ctl_report("| U10-23 |", "the REPORT §3 tables", "the REPORT §5 tables"), False),
    ("c49 U10-23 revision-2 premise restored (cmp files as premises)", ctl_report("| U10-23 |", "(premises: the committed `verdicts.csv` files and the REPORT §3 tables of records t1221-0eef92 and t1222-5d975e, and the coverage rule P3 sealed in `research/track-d/D2-r25-g3-t1222-1f7457/PREREG.md`; the records' `cmp_bracket.txt` and `cmp_summary.txt` serve only as supplementary consistency checks)", "(premises: the committed `verdicts.csv`, `cmp_bracket.txt` and `cmp_summary.txt` of records t1221-0eef92 and t1222-5d975e, and the coverage rule P3 sealed in `research/track-d/D2-r25-g3-t1222-1f7457/PREREG.md`)"), False),
]

TREE_FILES = [REP, REG, COV, D2, V2]


def main():
    base_rep, base_reg, work = sys.argv[1:4]
    root = os.getcwd()
    ok_all = True
    for name, muts, expect_pass in CONTROLS:
        d = os.path.join(work, name.split()[0])
        if os.path.exists(d):
            shutil.rmtree(d)
        # a scratch tree: copy the files the checker reads; everything else is linked read-only via --root
        shutil.copytree(root, d, ignore=shutil.ignore_patterns("scratch", ".lab", ".git"), symlinks=False)
        for rel, f in muts.items():
            p = os.path.join(d, rel)
            new = f(open(p).read())
            open(p, "w").write(new)
        r = subprocess.run([sys.executable, "-I", "-B", CHECK, "--root", d, "--base-report", base_rep,
                            "--base-register", base_reg], capture_output=True, text=True, cwd=d)
        last = [l for l in r.stdout.splitlines() if l.startswith("RESULT")]
        fl = [l for l in r.stdout.splitlines() if l.startswith("FAIL")]
        passed = r.returncode == 0
        good = passed if name.startswith("c00") else not passed
        ok_all &= good
        rules = sorted(set(l.split()[1].rstrip(":") for l in fl))
        print("%s: %s -> %s%s%s" % ("OK " if good else "BAD", name, last[0] if last else r.stderr.strip()[-200:],
                                     ("; rules fired: " + ",".join(rules)) if fl else "", ("; first: " + fl[0][:160]) if fl else ""))
        shutil.rmtree(d)
    print("NEGATIVE CONTROLS: %s (%d controls incl. clean c00)" % ("ALL AS EXPECTED" if ok_all else "SOME NOT AS EXPECTED", len(CONTROLS)))
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main())
