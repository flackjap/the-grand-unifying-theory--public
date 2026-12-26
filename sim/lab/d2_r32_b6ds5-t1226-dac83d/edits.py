#!/usr/bin/env python3
"""D2 r32 + D1 r23 (t1226-dac83d): the corrected texts, held as data (PREREG §4), and their application.

    python3 -I sim/lab/d2_r32_b6ds5-t1226-dac83d/edits.py --root R --tr378 {APPLIED,DEFERRED} [--force-pre]

Refuses unless both drafts under R are at their pre-edit SHA-256 (PREREG §1). Appends the single D1 r23 section to
the register (every existing line is kept byte for byte). Replaces one exact segment of report line 378 only when
--tr378 APPLIED. The register closing paragraph states the line-378 disposition, so it has two fixed variants.
No solver, certificate tool or bound computation is run.
"""
import argparse, hashlib, sys
from pathlib import Path

TR, REG = "publication/2026-12/TECHNICAL_REPORT.md", "publication/2026-12/CLAIMS_REGISTER.md"
PRE_SHA = {TR: "e3f157c9103858f6ab676fb34f3b6664c139f58f792f3a95da936c457f5ebaa6",
           REG: "43d2afa6d5bedd2ac567444f8294b055fda7389aec61120cbb119a8972090c8b"}
PRE_LINES = {TR: 1154, REG: 1506}

S5A_REP = "`research/track-b/B6d-two-body-solver-control/alg-bound-s5a-t1226-4862d7/REPORT.md`"
S5B_REP = "`research/track-b/B6d-two-body-solver-control/alg-bound-s5b-t1226-994c1b/REPORT.md`"
S5A_B = "`data/lab/b6d/alg_bound_s5a-t1226-4862d7/bounds.csv`"
S5B_B = "`data/lab/b6d/alg_bound_s5b-t1226-994c1b/bounds.csv`"
S5B_R = "`data/lab/b6d/alg_bound_s5b-t1226-994c1b/repro.csv`"

# ---- technical report line 378: exactly one segment is replaced -------------------------------------------------
OLD378 = ("Finite-grid algebraic-error certificates exist for five cells only, P1 (`G_ref`, `R0=24`, two-centre, $\\lvert X_3-1\\rvert$), "
          "S1 (`G_h16`, `R0=24`, two-centre, $\\lvert X_3-1\\rvert$), S2 (`G_h32`, `R0=36`, origin, $X_2-1$), S3 (`G_h32`, `R0=36`, origin, "
          "$\\lvert X_3-1\\rvert$) and S4 (`G_r52`, `R0=36`, origin, $X_1-1$); for each, a certificate bounds the algebraic plus floating-point "
          "evaluation error of the committed discrete $\\sigma$ system below the verdict margin (figures: "
          "`data/lab/b6d/alg_bound_synthesis-t1225-35a8c1/recheck.csv`), conditional on per-cell premises (S1: A3–A6 of the stage-4b report, "
          "where A4, the uncertified `1e-10` F allowance, and A5, the inferred `G_h16` tool equivalence, are S1-specific; P1, S2, S3 and S4: "
          "the stage-1 report §3 mathematics, `Lemma 1` to `Proposition 4`, with its `premises 1–4`); for every other B6d solve the algebraic "
          "error is not bounded, including the three MODERATE uncertified cells (`G_h16` and `G_ref` at `R0=36`, origin, X2; `G_r80` at "
          "`R0=24`, two-centre, X3).")
NEW378 = ("Finite-grid algebraic-error certificates exist for seven cells only, P1 (`G_ref`, `R0=24`, two-centre, $\\lvert X_3-1\\rvert$), "
          "S1 (`G_h16`, `R0=24`, two-centre, $\\lvert X_3-1\\rvert$), S2 (`G_h32`, `R0=36`, origin, $X_2-1$), S3 (`G_h32`, `R0=36`, origin, "
          "$\\lvert X_3-1\\rvert$), S4 (`G_r52`, `R0=36`, origin, $X_1-1$), C1 (`G_ref`, `R0=36`, origin, $X_2-1$) and C2 (`G_r80`, `R0=24`, "
          "two-centre, $\\lvert X_3-1\\rvert$); for each, a certificate bounds the algebraic plus floating-point evaluation error of the "
          "committed discrete $\\sigma$ system below the verdict margin (figures: `data/lab/b6d/alg_bound_synthesis-t1225-35a8c1/recheck.csv` "
          "for P1 and S1–S4, `data/lab/b6d/alg_bound_s5a-t1226-4862d7/bounds.csv` for C1 and C2, verdict BOUND-BELOW-MARGIN), conditional on "
          "per-cell premises (S1: A3–A6 of the stage-4b report, where A4, the uncertified `1e-10` F allowance, and A5, the inferred `G_h16` "
          "tool equivalence, are S1-specific; P1, S2, S3 and S4: the stage-1 report §3 mathematics, `Lemma 1` to `Proposition 4`, with its "
          "`premises 1–4`; C1 and C2: the stage-1 `Lemma 1`, `Corollary 2` and `Proposition 3`, re-checked per matrix in the stage-5a report, "
          "and for C2 also the inherited uncertified `1e-10` F allowance, with the stage-3 tolerance-proxy check not available for it); for "
          "every other B6d solve the algebraic error is not bounded, including the third MODERATE cell (`G_h16` at `R0=36`, origin, X2), "
          "which is NOT-CERTIFIED by the fail-closed reproduction rule of the stage-5b report (one `E_tot` string mismatch, no bound), so its "
          "committed verdict is neither confirmed nor contradicted, and the origin X2 aggregate (`stage2/verdict.csv:117`) stays not covered (`2/12`).")

# ---- register: the single appended D1 r23 section ---------------------------------------------------------------
HEADING = "### Per-entry notes, r23: B6d algebraic-error stage-5a and stage-5b outcomes (qualifications of existing entries)"
INTRO = ("Additive notes (D1 r23, 2026-12-26; UNREVIEWED until the cross-provider review of task t1226-dac83d). No existing line is "
         "changed, including the r22 block above, and no Claim, Kind, Status, Reviews, Scope, Source or label cell is changed; no promotion "
         "is applied. Each note below names one existing line and qualifies it by the r23 certificate state Q23. Where Q23 and an r22 "
         "clause differ, Q23 states the current certificate state; every other part of the r22 notes stands as written.")
Q23 = ("**Q23, r23 certificate state (DERIVATION; premises: the committed stage-5a and stage-5b records as recorded, " + S5A_REP +
       " §2, §3 and §7 with " + S5A_B + ", and " + S5B_REP + " §2 and §7 with " + S5B_B + " and " + S5B_R + "; not re-derived; status "
       "unchanged).** Finite-grid algebraic-error certificates exist for seven cells only. Five are P1 and S1–S4, as stated in the r22 "
       "notes and under their r22 per-cell premises. Two were certified BOUND-BELOW-MARGIN in record t1226-4862d7 (stage 5a): C1 "
       "(`G_ref`, R0=36, origin, $X_2-1$; `data/lab/b6d/stage2/verdict.csv:107`; $B_{\\rm tot}$ 1.583489e-03 pp against the margin "
       "1.339003465e-02 pp, $B_{\\rm tot}$/margin 0.118259) and C2 (`G_r80`, R0=24, two-centre, $\\lvert X_3-1\\rvert$; "
       "`data/lab/b6d/stage2b/verdict.csv:37`; $B_{\\rm tot}$ 1.835231e-03 pp against the margin 1.918827833e-02 pp, $B_{\\rm tot}$/margin "
       "0.0956433). The premises of C1 and C2 are Lemma 1, Corollary 2 and Proposition 3 of the stage-1 report, re-checked per matrix in "
       "stage 5a. C2 is in addition conditional on the inherited, uncertified force-evaluation allowance `F_EVAL_UNCERT = 1e-10` "
       "(stage-3 PREREG §4), and the stage-3 tolerance-proxy check (iv) was not available for C2. The third MODERATE cell, C3 (`G_h16`, "
       "R0=36, origin, X2; `data/lab/b6d/stage2/verdict.csv:113`), is NOT-CERTIFIED in record t1226-994c1b (stage 5b) by the fail-closed "
       "reproduction rule: one committed stopped-iterate string, E_tot, did not reproduce byte for byte, and no bound was obtained. The "
       "committed HOLDS verdict of C3 is neither confirmed nor contradicted by that outcome. The origin-centred X2 BOUND-HOLDS aggregate "
       "(`data/lab/b6d/stage2/verdict.csv:117`, 12 constituents) stays not covered, with 2/12 constituents certified (S2, C1). Each "
       "certificate concerns only its own verdict row and only the algebraic plus floating-point evaluation error of its committed discrete "
       "$\\sigma$ system of the B6d M-FLS constrained adiabatic two-body configuration; it gives no bound on discretisation, box, continuum "
       "or joint-limit error and transfers to no other cell. For every other B6d solve the algebraic error is not bounded. B6D-11, B6D-20 "
       "and B6D-28 stay partly answered, with unchanged Kind and Status, and the joint limit at R0=24 stays UNDECIDED (B6D-31).")
SUP = ("The r22 clauses \"Finite-grid algebraic-error certificates exist for five cells only\" and \"including the three MODERATE "
       "uncertified cells (`G_h16` and `G_ref` at R0=36, origin, X2; `G_r80` at R0=24, two-centre, X3)\" are superseded by Q23: seven "
       "certified cells; C1 and C2 BOUND-BELOW-MARGIN under their premises, C2 conditional on the 1e-10 allowance and without the proxy "
       "check; C3 NOT-CERTIFIED, with its HOLDS verdict neither confirmed nor contradicted.")
ROWS = [
    ("r23/L1488", "`CLAIMS_REGISTER.md:1488` (r22 introduction)", "—",
     "\"the five finite-grid certificates\" is read as the five certificates P1 and S1–S4, which are five of the seven of Q23. The "
     "review-record sentence is unchanged; no review record of records t1226-4862d7 or t1226-994c1b is cited here."),
    ("r23/L1492", "`CLAIMS_REGISTER.md:1492` (r22/L323, on `CLAIMS_REGISTER.md:323`)", "B6D-09, B6D-11, B6D-05",
     SUP + " The B6D-05 part of the r22 note is unchanged: the test (a) row stays UNCERTIFIED and nothing bounds its capped side."),
    ("r23/L1493", "`CLAIMS_REGISTER.md:1493` (r22/B6D-09, on `CLAIMS_REGISTER.md:669`)", "B6D-09",
     SUP + " \"Converged\" stays a stopping rule, not an error bound."),
    ("r23/L1494", "`CLAIMS_REGISTER.md:1494` (r22/B6D-11, on `CLAIMS_REGISTER.md:671`)", "B6D-11",
     SUP + " B6D-11 stays partly answered; its Kind (OPEN_QUESTION) and Status are unchanged. It stays open for every converged "
     "$\\sigma$-solve outside the seven cells."),
    ("r23/L1495", "`CLAIMS_REGISTER.md:1495` (r22/B6D-16, on `CLAIMS_REGISTER.md:699`)", "B6D-16",
     SUP + " The r22 clause \"the cells `G_h32` and `G_r80` at R0=24 are uncertified\" is narrowed: `G_r80` at R0=24 (two-centre, "
     "$\\lvert X_3-1\\rvert$) is C2, a certified HOLDS constituent, which the BOUND-FAILS aggregate (`data/lab/b6d/stage2b/verdict.csv:40`) "
     "does not need; `G_h32` at R0=24 stays uncertified. The P1 and S1 statements, the aggregate and B6D-16 are unchanged."),
    ("r23/L1496", "`CLAIMS_REGISTER.md:1496` (r22/B6D-20, on `CLAIMS_REGISTER.md:703`)", "B6D-20",
     SUP + " B6D-20 stays partly answered for its first item, with unchanged Kind and Status; C2 adds a certified HOLDS cell and no "
     "excess, and the other two-centre solves outside the seven cells stay open."),
    ("r23/L1497", "`CLAIMS_REGISTER.md:1497` (r22/B6D-28, on `CLAIMS_REGISTER.md:711`)", "B6D-28",
     SUP + " B6D-28 stays partly answered, with unchanged Kind and Status; its other items are not touched."),
    ("r23/L1498", "`CLAIMS_REGISTER.md:1498` (r22/B6C-15, on `CLAIMS_REGISTER.md:985`)", "B6C-15, B6D-11",
     SUP + " The capped solves still carry no algebraic-error certificate; for the converged solves B6D-11 stays partly answered."),
    ("r23/L1499", "`CLAIMS_REGISTER.md:1499` (r22/B6C-16, on `CLAIMS_REGISTER.md:986`)", "B6C-16, B6D-11, B6D-12",
     SUP + " \"the algebraic error outside the five certified cells\" is read as outside the seven cells of Q23 (B6D-11, partly "
     "answered); the $F_{\\rm corr}$ order (B6D-12) is not touched."),
    ("r23/L1500", "`CLAIMS_REGISTER.md:1500` (r22/L1088, on `CLAIMS_REGISTER.md:1088`)", "B6D-28",
     SUP + " The crosswalk row stays read as partly answered (B6D-28)."),
    ("r23/L1501", "`CLAIMS_REGISTER.md:1501` (r22/B6D-16-r5, on `CLAIMS_REGISTER.md:1123`)", "B6D-16, B6D-27, B6D-28",
     SUP + " The finite-box reading of the FAIL verdict and the P1 and S1 statements are unchanged."),
    ("r23/L1502", "`CLAIMS_REGISTER.md:1502` (r22/B6D-20-r5, on `CLAIMS_REGISTER.md:1125`)", "B6D-20, B6D-27, B6D-28",
     SUP + " The P1 and S1 statement is unchanged; \"for the other cells the question stays open\" is read as: open for every cell "
     "outside the seven of Q23, with C2 certified for its own HOLDS verdict row only."),
]
ROW1506 = ("r23/L1506", "`CLAIMS_REGISTER.md:1506` (D1 r22 revision note)", "B6D-11, B6D-20, B6D-28, B6D-31",
           "\"the five finite-grid B6d algebraic-error certificates P1 and S1–S4\" and \"The three MODERATE uncertified cells ... stay "
           "open\" are superseded by Q23: two of the three MODERATE cells (C1, C2) are certified BOUND-BELOW-MARGIN and the third (C3) is "
           "NOT-CERTIFIED. The joint-limit inputs stay open, and the rest of that note stands.")
CLOSE = {
    "APPLIED": ("**What r23 records (correction only; no status change).** The r23 notes above qualify 13 existing register lines "
                "(1488, 1492 to 1502, 1506) to the seven-cell certificate state Q23. No Kind, Status, Reviews, Scope, Claim or Source cell "
                "is changed and no promotion is applied. The companion D2 r32 edit corrects `TECHNICAL_REPORT.md:378` in place to the same "
                "state. The twelve technical-report lines left DEFERRED-CHECKER-CONFLICT by D2 r31 (440, 445, 477, 682, 683, 793, 814, "
                "843, 1107, 1115, 1117, 1118) are unchanged; their texts proposed in D2 r31 predate stage 5a and stage 5b, so any later "
                "application must first restate them to Q23. Report: `docs/lab/D2_R32_REPORT.md`."),
    "DEFERRED": ("**What r23 records (correction only; no status change).** The r23 notes above qualify 13 existing register lines "
                 "(1488, 1492 to 1502, 1506) to the seven-cell certificate state Q23. No Kind, Status, Reviews, Scope, Claim or Source "
                 "cell is changed and no promotion is applied. The companion D2 r32 edit of `TECHNICAL_REPORT.md:378` is "
                 "DEFERRED-CHECKER-CONFLICT, so that line still states the five-cell state and Q23 is the authoritative qualification. The "
                 "twelve technical-report lines left DEFERRED-CHECKER-CONFLICT by D2 r31 (440, 445, 477, 682, 683, 793, 814, 843, 1107, "
                 "1115, 1117, 1118) are unchanged; their texts proposed in D2 r31 predate stage 5a and stage 5b, so any later application "
                 "must first restate them to Q23. Report: `docs/lab/D2_R32_REPORT.md`."),
}


def block(disp):
    rows = ["| Item | Line qualified | Entries | Note |", "|---|---|---|---|"]
    for r in ROWS + [ROW1506]:
        rows.append("| %s | %s | %s | %s |" % r)
    return ["", HEADING, "", INTRO, "", Q23, ""] + rows + ["", CLOSE[disp]]


def sha(b):
    return hashlib.sha256(b).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True)
    ap.add_argument("--tr378", required=True, choices=["APPLIED", "DEFERRED"])
    a = ap.parse_args()
    root = Path(a.root)
    for p in (TR, REG):
        if sha((root / p).read_bytes()) != PRE_SHA[p]:
            sys.exit("REFUSED: %s is not at its pre-edit SHA-256" % p)
    if a.tr378 == "APPLIED":
        L = (root / TR).read_text(encoding="utf-8").split("\n")
        assert L[377].count(OLD378) == 1, "segment not found exactly once"
        L[377] = L[377].replace(OLD378, NEW378)
        (root / TR).write_text("\n".join(L), encoding="utf-8")
    reg = (root / REG).read_text(encoding="utf-8")
    assert reg.endswith("\n")
    (root / REG).write_text(reg + "\n".join(block(a.tr378)) + "\n", encoding="utf-8")
    print("edits applied: TR:378 %s; register r23 block appended (%d lines)" % (a.tr378, len(block(a.tr378))))


if __name__ == "__main__":
    main()
