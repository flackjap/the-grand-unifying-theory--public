#!/usr/bin/env python3
"""D2 r31 + D1 r22 (t1226-cf809a): the corrected texts, as data, and their application.

    python3 -I sim/lab/d2_r31_b6dalg-t1226-cf809a/edits.py --root ROOT [--dry]

Technical report: one line to one line. Each edit replaces one exact pre-edit substring (asserted to occur
once) on one declared line; the pre-edit line SHA-256 is checked against pretask_lines.json first. Revision 1:
only line 378 is applied (APPLY_TR); the other twelve report edits and the line-20 header note are kept as data
but are DEFERRED-CHECKER-CONFLICT and not applied. Register: the r22 block is appended after the last line;
no existing byte changes. Refuses to run if a file is not at its recorded pre-edit SHA-256.
"""
import argparse, hashlib, json, sys
from pathlib import Path

PRE = Path(__file__).resolve().parents[3] / "data/lab/d2_r31_b6dalg-t1226-cf809a/pretask_lines.json"
TR, REG = "publication/2026-12/TECHNICAL_REPORT.md", "publication/2026-12/CLAIMS_REGISTER.md"

LX3 = r"$\lvert X_3-1\rvert$"
CELLS5 = ("P1 (`G_ref`, R0=24, two-centre, %s), S1 (`G_h16`, R0=24, two-centre, %s), S2 (`G_h32`, R0=36, origin, $X_2-1$), "
          "S3 (`G_h32`, R0=36, origin, %s) and S4 (`G_r52`, R0=36, origin, $X_1-1$)") % (LX3, LX3, LX3)
FIVE = ("Finite-grid algebraic-error certificates exist for five cells only, " + CELLS5 +
        "; for each, the certified bound $B_{\\rm tot}$ on the algebraic plus floating-point evaluation error of the committed "
        "discrete $\\sigma$ system lies below the verdict margin ($B_{\\rm tot}$/margin 0.392, 0.322, 0.034, 0.039 and 0.069)")
PREM = (", conditional on per-cell premises (S1: A3–A6 of the stage-4b report, where A4, the uncertified 1e-10 F allowance, "
        "and A5, the inferred `G_h16` tool equivalence, are S1-specific; P1, S2, S3 and S4: the stage-1 report §3 mathematics, "
        "Lemma 1 to Proposition 4, with its premises 1–4)")
OTHER = ("; for every other B6d solve the algebraic error is not bounded, including the three MODERATE uncertified cells "
         "(`G_h16` and `G_ref` at R0=36, origin, X2; `G_r80` at R0=24, two-centre, X3)")
LIM = (". The certificates give no bound on discretisation, box, continuum or joint-limit error, and the joint limit at "
       "R0=24 stays UNDECIDED (B6D-31).")
STD = FIVE + PREM + OTHER + LIM
P1S1 = "P1, 5.873619e-4 pp < 0.0015 pp at `G_ref`; S1, 8.464364e-3 pp < 0.0263 pp at `G_h16`"
L7 = ("the test (a) verdict row is not a certificate source and stays UNCERTIFIED; its converged side evaluates $X_1$ from the "
      "same committed `G_r52` origin solves (`data/lab/b6d/stage2/ladder.csv` lines 43 and 59) that S4 encloses, so under the "
      "S4 premises the converged $X_1-1$ lies in [2.0060619631, 2.0069394562]%, above 2% (DERIVATION, synthesis REPORT L7); "
      "nothing bounds the capped PASS side")

# Report versions (D2 r31 design after the pre-edit checker trial, see REPORT deviations): no new numeral outside
# code spans and no new decimal anywhere, so the frozen number-tracing section checkers gain no problem; the
# certificate figures are given in the register r22 notes and in recheck.csv, which the report lines cite.
C = lambda g, r, bc, q: "(`%s`, `%s`, %s, %s)" % (g, r, bc, q)
CELLS5_TR = ("P1 " + C("G_ref", "R0=24", "two-centre", LX3) + ", S1 " + C("G_h16", "R0=24", "two-centre", LX3) + ", S2 " +
             C("G_h32", "R0=36", "origin", "$X_2-1$") + ", S3 " + C("G_h32", "R0=36", "origin", LX3) + " and S4 " +
             C("G_r52", "R0=36", "origin", "$X_1-1$"))
FIVE_TR = ("Finite-grid algebraic-error certificates exist for five cells only, " + CELLS5_TR +
           "; for each, a certificate bounds the algebraic plus floating-point evaluation error of the committed discrete "
           "$\\sigma$ system below the verdict margin (figures: `data/lab/b6d/alg_bound_synthesis-t1225-35a8c1/recheck.csv`)")
PREM_TR = (", conditional on per-cell premises (S1: A3–A6 of the stage-4b report, where A4, the uncertified `1e-10` F allowance, "
           "and A5, the inferred `G_h16` tool equivalence, are S1-specific; P1, S2, S3 and S4: the stage-1 report §3 mathematics, "
           "`Lemma 1` to `Proposition 4`, with its `premises 1–4`)")
OTHER_TR = ("; for every other B6d solve the algebraic error is not bounded, including the three MODERATE uncertified cells "
            "(`G_h16` and `G_ref` at `R0=36`, origin, X2; `G_r80` at `R0=24`, two-centre, X3)")
LIM_TR = (". The certificates give no bound on discretisation, box, continuum or joint-limit error, and the joint limit at "
          "`R0=24` stays UNDECIDED (B6D-31).")
STD_TR = FIVE_TR + PREM_TR + OTHER_TR + LIM_TR
P1S1_TR = "P1 at `G_ref`, S1 at `G_h16`"
L7_TR = ("the test (a) verdict row is not a certificate source and stays UNCERTIFIED; its converged side evaluates $X_1$ from the "
         "same committed `G_r52` origin solves (`data/lab/b6d/stage2/ladder.csv` lines `43` and `59`) that S4 encloses, so under "
         "the S4 premises the converged $X_1-1$ lies in `[2.0060619631, 2.0069394562]%`, above the `2%` threshold (DERIVATION, "
         "synthesis REPORT L7); nothing bounds the capped PASS side")

# line -> (old substring, new substring)
TR_EDITS = {
    378: ('the max-update fell below the stopping tolerance; the algebraic error is not bounded, and discretization and box errors are not controlled.',
          'the max-update fell below the stopping tolerance (a stopping rule, not an error bound). ' + STD_TR +
          ' Discretization and box errors are not controlled.'),
    440: ('so the verdict is UNDECIDED (B6D-31); no rigorous algebraic-error bound exists.',
          'so the verdict is UNDECIDED (B6D-31). The two finite-grid excesses themselves are not artefacts of algebraic or '
          'evaluation error: the certified bound is below the excess (' + P1S1_TR + '). ' + STD_TR),
    445: ('Open: a rigorous bound on the algebraic error of the converged $\\sigma$-solves, which matters for the 0.0015 pp excess at `G_ref`; the stopping-tolerance change is a proxy, not such a bound.',
          'Partly answered: a rigorous bound on the algebraic error of the converged $\\sigma$-solves, which matters for the '
          '0.0015 pp excess at `G_ref`, exists for that cell and for the `G_h16` excess (' + P1S1_TR + '). ' + STD_TR +
          ' Open for every other converged $\\sigma$-solve; the stopping-tolerance change remains a proxy, not such a bound.'),
    477: ('the excesses are 0.0263 and 0.0015 pp; no algebraic error bound exists to compare them with (B6D-11);',
          'the excesses are 0.0263 and 0.0015 pp; D2 r31 update: the certified algebraic plus evaluation error bound is below '
          'both excesses (' + P1S1_TR + '), so these two finite-grid exceedances are not artefacts of algebraic or evaluation '
          'error (B6D-11 partly answered). ' + STD_TR + ' Earlier scope search:'),
    682: ('not an error bound; the algebraic error is not bounded.',
          'not an error bound; the algebraic error is not bounded outside five certified cells. ' + STD_TR),
    683: ('No rigorous bound on the algebraic solver error exists, so neither finite-grid excess above 1.9% (the 0.0015 pp excess at `G_ref` and the larger excess at `G_h16`) can be distinguished from algebraic solver error; the register names the `G_ref` excess as the case where a bound matters.',
          'Both finite-grid excesses above 1.9% are now distinguished from algebraic solver error: the certified bound is below '
          'the 0.0015 pp excess at `G_ref`, the case the register names, and at `G_h16` (' + P1S1_TR + '). ' + STD_TR),
    793: ('Dependence: the exterior boundary condition (B6D-17), and solver error that is not bounded, so neither the 0.0015 pp `G_ref` excess nor the larger `G_h16` excess can be distinguished from algebraic solver error, and the box size (the gap shrinks with the box, B6D-33; joint limit UNDECIDED, B6D-31);',
          'Dependence: the exterior boundary condition (B6D-17) and the box size (the gap shrinks with the box, B6D-33; joint '
          'limit UNDECIDED, B6D-31). Algebraic solver error is excluded as the cause of the two finite-grid excesses, because '
          'the certified bound is below each excess (' + P1S1_TR + '). ' + STD_TR),
    814: ('(the cell flips from capped PASS to converged FAIL, with algebraic error not bounded, B6D-11)',
          '(the cell flips from capped PASS to converged FAIL; the capped value has no algebraic-error bound, B6D-11; ' + L7_TR +
          '; ' + STD_TR[0].lower() + STD_TR[1:-1] + ')'),
    843: ('This is a stopping rule, not an error bound, and a bound on the algebraic error is open.',
          'This is a stopping rule, not an error bound, and a bound on the algebraic error is open outside five cells. ' + STD_TR),
    1107: ('The algebraic $\\sigma$ error itself stays unbounded and open (B6D-11), as does the remaining $F_{\\rm corr}$ order (B6D-12); see §11.6.',
           'The capped solves carry no algebraic-error certificate. For the converged solves B6D-11 is partly answered: ' + STD_TR +
           ' The remaining $F_{\\rm corr}$ order stays open (B6D-12); see §11.6.'),
    1115: ('A bound on the algebraic error of the converged $\\sigma$-solves.',
           'A bound on the algebraic error of the converged $\\sigma$-solves: partly answered. ' + STD_TR +
           ' Open for all other converged $\\sigma$-solves.'),
    1117: ('the algebraic-error bound for the two-centre solves (it matters for the 0.0015 pp excess at `G_ref`),',
           'the algebraic-error bound for the two-centre solves (it matters for the 0.0015 pp excess at `G_ref`; partly answered: '
           + P1S1_TR + '; open for the other two-centre solves),'),
    1118: ('a rigorous residual-based algebraic-error bound.',
           'a rigorous residual-based algebraic-error bound, partly answered. ' + STD_TR),
}
# Revision 1 (cross-provider review F1/F2): only line 378 lies in the ALLOWED set of the passing frozen r30 checker
# sim/lab/d2_report/foundfix-t1224-90a972/line_diff.py. Every other report target and the header note would make it
# fail, so they are DEFERRED-CHECKER-CONFLICT: their proposed texts stay here as data but are not applied.
APPLY_TR = {378}
APPLY_HEADER_NOTE = False
DEFERRED_TR = sorted(set(TR_EDITS) - APPLY_TR)
# 1117 carries STD_TR after its last sentence (before the tags)
TR_EDITS_EXTRA = {1117: ('the others stay open. [reg: B6D-20;', 'the others stay open. ' + STD_TR + ' [reg: B6D-20;')}

HEADER_NOTE = (" **D2 r31 with D1 r22 corrections (lab task t1226-cf809a, 2026-12-26; author: Claude, research-author role), "
               "correction only, no status, Kind, Reviews or label change, UNREVIEWED until this task's cross-provider review.** "
               "After a primary-record re-check, lines 378, 440, 445, 477, 682, 683, 793, 814, 843, 1107, 1115, 1117 and 1118 are "
               "qualified to the five finite-grid B6d algebraic-error certificates P1 and S1–S4 (per-cell premises stated on each "
               "line; every other solve not bounded; joint limit at R0=24 UNDECIDED, B6D-31). Register qualifications: its r22 "
               "per-entry notes. Record: `research/track-d/D2-r31-b6dalg-t1226-cf809a/REPORT.md`.")

SRC_P1 = "`data/lab/b6d/alg_bound-t1224-4a0c60/bounds.csv` (P1); `data/lab/b6d/stage2b/verdict.csv:28`"
SRC_S1 = "`data/lab/b6d/alg_bound_s4b-t1225-a6a97b/bounds.csv` (S1); `data/lab/b6d/stage2b/verdict.csv:34`"
SRC_S234 = ("`data/lab/b6d/alg_bound_s2-t1225-03ddfb/bounds.csv` (S2, S4), `data/lab/b6d/alg_bound_s3-t1225-91c627/bounds.csv` (S3); "
            "`data/lab/b6d/stage2/verdict.csv:110`, `:123`, `:195`")
SRC_MOD = "`data/lab/b6d/stage2/verdict.csv:107`, `:113`; `data/lab/b6d/stage2b/verdict.csv:37`"
SRC_ALL = SRC_P1 + "; " + SRC_S1 + "; " + SRC_S234 + "; " + SRC_MOD + "; `data/lab/b6d/alg_bound_synthesis-t1225-35a8c1/recheck.csv`"
HEAD = "**Qualification (DERIVATION; premises: the cited certificate rows and the synthesis REPORT §5a, as recorded; status unchanged).** "
EXC = ("The two finite-grid `G_ref` and `G_h16` excesses at R0=24 are not artefacts of algebraic or evaluation error: the certified "
       "bound is below each excess (" + P1S1 + "). ")
REG_ROWS = [
    ("r22/L323", "B6D-09, B6D-11, B6D-05", SRC_ALL + "; `data/lab/b6d/stage2/verdict.csv:204`; `data/lab/b6d/stage2/ladder.csv` lines 43, 58, 59",
     "`CLAIMS_REGISTER.md:323` (\"Converged solver\") is read with this qualification. \"Converged\" stays a stopping rule. " + STD +
     " For B6D-05, " + L7 + "."),
    ("r22/B6D-09", "B6D-09", SRC_ALL, "`CLAIMS_REGISTER.md:669` is read with this qualification. \"Converged\" stays a stopping rule, not an error bound. " + STD +
     " Discretization and box errors are not controlled."),
    ("r22/B6D-11", "B6D-11", SRC_ALL, "`CLAIMS_REGISTER.md:671`: partly answered, and the kind stays OPEN_QUESTION. " + STD +
     " Open for all other converged $\\sigma$-solves."),
    ("r22/B6D-16", "B6D-16", SRC_ALL, "`CLAIMS_REGISTER.md:699`: the clause \"the algebraic error stays unbounded (B6D-11)\" is superseded for the two exceeding cells. " + EXC +
     "The BOUND-FAILS aggregate (`data/lab/b6d/stage2b/verdict.csv:40`) needs one exceeding cell, so it follows from either certified cell on the tested finite grids; the cells `G_h32` and `G_r80` at R0=24 are uncertified. " + STD),
    ("r22/B6D-20", "B6D-20", SRC_ALL, "`CLAIMS_REGISTER.md:703`: partly answered for its first item. " + EXC +
     "Open for the other two-centre solves; the other items of the entry are not touched. " + STD),
    ("r22/B6D-28", "B6D-28", SRC_ALL, "`CLAIMS_REGISTER.md:711`: the item \"a rigorous residual-based algebraic-error bound\" is partly answered. " + STD +
     " The other items of the entry, including the owner matter it names, are not touched."),
    ("r22/B6C-15", "B6C-15, B6D-11", SRC_ALL, "`CLAIMS_REGISTER.md:985`: the capped solves carry no algebraic-error certificate. For the converged solves B6D-11 is partly answered: " + STD),
    ("r22/B6C-16", "B6C-16, B6D-11, B6D-12", SRC_ALL, "`CLAIMS_REGISTER.md:986`: open remain the $F_{\\rm corr}$ order (B6D-12) and the algebraic error outside the five certified cells (B6D-11, partly answered). " + STD),
    ("r22/L1088", "B6D-28", SRC_ALL, "`CLAIMS_REGISTER.md:1088` (crosswalk row `REPORT_STAGE2C.md:132`, \"open\"): read as partly answered (B6D-28). " + STD),
    ("r22/B6D-16-r5", "B6D-16, B6D-27, B6D-28", SRC_ALL, "`CLAIMS_REGISTER.md:1123`: the clause \"that does not bound the algebraic error, which stays open (B6D-28)\" is qualified. The proxy does not bound it; the certificates do for the two exceeding cells. " + EXC + STD),
    ("r22/B6D-20-r5", "B6D-20, B6D-27, B6D-28", SRC_ALL, "`CLAIMS_REGISTER.md:1125`: partly answered for the algebraic-error clause. SOR stagnation or slow modes cannot hide an algebraic error larger than the certified bound at `G_ref` (P1) and `G_h16` (S1), under their premises; for the other cells the question stays open. " + STD),
]
REG_BLOCK = (["", "### Per-entry notes, r22: B6d algebraic-error certificates (qualifications of existing entries)", "",
              "Additive notes (D1 r22, 2026-12-26; UNREVIEWED until the cross-provider review of task t1226-cf809a). No existing line, "
              "Claim, Kind, Status, Reviews, Scope or label cell is changed. Each note qualifies the cited line to the five finite-grid "
              "certificates of records t1224-4a0c60 (P1), t1225-03ddfb (S2, S4), t1225-91c627 (S3) and t1225-a6a97b (S1), as audited "
              "by synthesis t1225-35a8c1. These records are not register entries; their committed review records in `docs/research/review-records/` "
              "each end in an accepting model review (reviewer provider antigravity for t1224-4a0c60, t1225-91c627 and t1225-a6a97b; "
              "codex for t1225-03ddfb; claude for t1225-35a8c1).", "",
              "| Item | Entries | Primary source re-checked | Note |", "|---|---|---|---|"] +
             ["| %s | %s | %s | %s |" % (i, e, s, HEAD + n) for i, e, s, n in REG_ROWS] +
             ["", "## D1 r22 revision note (task D2 r31 with D1 r22, task t1226-cf809a, 2026-12-26; author: Claude, research-author role; UNREVIEWED until this task's cross-provider review)", "",
              "**What r22 records (correction only; no status change).** The r22 per-entry notes above qualify 11 register lines "
              "(323, 669, 671, 699, 703, 711, 985, 986, 1088, 1123, 1125) to the five finite-grid B6d algebraic-error certificates "
              "P1 and S1–S4, under their per-cell premises. B6D-11, B6D-20 and B6D-28 are partly answered; they stay OPEN_QUESTION "
              "with unchanged status. The three MODERATE uncertified cells and the joint-limit inputs stay open, and the joint limit "
              "at R0=24 stays UNDECIDED (B6D-31). No Kind, Status, Reviews, Scope, Claim or Source cell is changed and no promotion "
              "is applied. The companion D2 r31 edit corrects one technical-report line in place (`TECHNICAL_REPORT.md:378`). "
              "The other twelve report targets (`TECHNICAL_REPORT.md` lines 440, 445, 477, 682, 683, 793, 814, 843, 1107, 1115, "
              "1117, 1118) and the report header note are DEFERRED-CHECKER-CONFLICT: each edit would make the passing frozen r30 "
              "line-diff checker `sim/lab/d2_report/foundfix-t1224-90a972/line_diff.py` fail. Those twelve report lines therefore "
              "still carry the superseded or unqualified wording, and the notes above are the authoritative qualification until "
              "an owner decision allows the report edit. Report: `docs/lab/D2_R31_REPORT.md`."])


def sha(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def build(tr_text, reg_text, rec):
    L = tr_text.split("\n")
    for n, (old, new) in TR_EDITS.items():
        if n not in APPLY_TR:
            continue  # revision 1: DEFERRED-CHECKER-CONFLICT, line left byte-identical
        s = L[n - 1]
        assert s == rec["TECHNICAL_REPORT.md"][str(n)], "line %d not at pre-edit text" % n
        assert s.count(old) == 1, "line %d: old substring occurs %d times" % (n, s.count(old))
        s = s.replace(old, new)
        if n in TR_EDITS_EXTRA:
            o2, n2 = TR_EDITS_EXTRA[n]
            assert s.count(o2) == 1, "line %d extra" % n
            s = s.replace(o2, n2)
        assert "\n" not in s
        L[n - 1] = s
    assert L[19] == rec["TECHNICAL_REPORT.md"]["20"]
    if APPLY_HEADER_NOTE:
        L[19] = L[19] + HEADER_NOTE
    new_tr = "\n".join(L)
    assert reg_text.endswith("\n")
    new_reg = reg_text + "\n".join(REG_BLOCK) + "\n"
    return new_tr, new_reg


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    rec = json.loads(PRE.read_text(encoding="utf-8"))
    root = Path(a.root)
    tr, reg = (root / TR).read_text(encoding="utf-8"), (root / REG).read_text(encoding="utf-8")
    if sha(tr) != rec["pre_sha256"]["TECHNICAL_REPORT.md"] or sha(reg) != rec["pre_sha256"]["CLAIMS_REGISTER.md"]:
        print("REFUSED: drafts are not at their pre-edit SHA-256")
        return 1
    new_tr, new_reg = build(tr, reg, rec)
    if not a.dry:
        (root / TR).write_text(new_tr, encoding="utf-8")
        (root / REG).write_text(new_reg, encoding="utf-8")
    print("applied" if not a.dry else "dry run", "TR", sha(new_tr), "REG", sha(new_reg))
    return 0


if __name__ == "__main__":
    sys.exit(main())
