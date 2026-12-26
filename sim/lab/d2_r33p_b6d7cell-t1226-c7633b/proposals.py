#!/usr/bin/env python3
"""D2 r33-prep (t1226-c7633b): the seven-cell restatement proposals, as data, and their scratch application.

    python3 -I sim/lab/d2_r33p_b6d7cell-t1226-c7633b/proposals.py --pre PRE_ROOT --emit DATA_DIR
    python3 -I sim/lab/d2_r33p_b6d7cell-t1226-c7633b/proposals.py --pre PRE_ROOT --apply ROOT

--emit writes proposals.json, dispositions.csv and targets.csv (PREREG §2/§3) from the pre-task copy PRE_ROOT.
--apply applies every RESTATED proposal to the copy ROOT, which must lie inside $LAB_SCRATCH (refused otherwise).
Each proposal replaces exact old substrings (each asserted to occur once) on one declared line whose SHA-256 must
equal the recorded pre-task line SHA-256; the header note is appended to report line 20. Stdlib only. Nothing here
edits the working tree, and no solver, certificate or bound computation is run.
"""
import argparse, csv, hashlib, json, os, sys
from pathlib import Path

TR = "publication/2026-12/TECHNICAL_REPORT.md"
REG = "publication/2026-12/CLAIMS_REGISTER.md"
ART = "publication/2026-12/POPULAR_SCIENCE_ARTICLE.md"
S2 = "research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md"
R31_PRE = "data/lab/d2_r31_b6dalg-t1226-cf809a/pretask_lines.json"
HITS = "data/lab/d2_r33p_b6d7cell-t1226-c7633b/search_hits.csv"

# --- wording source (PREREG §1): the verbatim seven-cell segment of the merged TECHNICAL_REPORT.md:378 ---------
STD_START = "Finite-grid algebraic-error certificates exist for seven cells only"
STD_END = "stays UNDECIDED (B6D-31)."
STD7_SHA = None  # filled from the pre-task line 378 at run time and recorded in proposals.json

SRC_CERT = ("data/lab/b6d/alg_bound-t1224-4a0c60/bounds.csv (P1); data/lab/b6d/alg_bound_s4b-t1225-a6a97b/bounds.csv (S1); "
            "data/lab/b6d/alg_bound_s2-t1225-03ddfb/bounds.csv (S2, S4); data/lab/b6d/alg_bound_s3-t1225-91c627/bounds.csv (S3); "
            "data/lab/b6d/alg_bound_s5a-t1226-4862d7/bounds.csv (C1, C2); data/lab/b6d/alg_bound_s5b-t1226-994c1b/bounds.csv (C3); "
            "data/lab/b6d/alg_bound_synthesis-t1225-35a8c1/recheck.csv; the seven REPORT.md files of these records; "
            "wording: TECHNICAL_REPORT.md:378 seven-cell segment (r32, t1226-dac83d)")
SRC_EXC = "; P1/S1 excess clause: r31 edits.py P1S1_TR and stage2b/verdict.csv:28, :34"
SRC_L7 = "; test (a) clause: r31 edits.py L7_TR (synthesis t1225-35a8c1 REPORT L7)"

P1S1 = "P1 at `G_ref`, S1 at `G_h16`"
L7 = ("the test (a) verdict row is not a certificate source and stays UNCERTIFIED; its converged side evaluates $X_1$ from the "
      "same committed `G_r52` origin solves (`data/lab/b6d/stage2/ladder.csv` lines `43` and `59`) that S4 encloses, so under "
      "the S4 premises the converged $X_1-1$ lies in `[2.0060619631, 2.0069394562]%`, above the `2%` threshold (DERIVATION, "
      "synthesis REPORT L7); nothing bounds the capped PASS side")


def proposals(std):
    """(target_id, file, line, [(old, new), ...], sources, note). std = the verbatim seven-cell block."""
    low = std[0].lower() + std[1:-1]  # for use inside a parenthesis (814), as in r31
    return [
        ("T-R31-440", TR, 440, [("so the verdict is UNDECIDED (B6D-31); no rigorous algebraic-error bound exists.",
          "so the verdict is UNDECIDED (B6D-31). The two finite-grid excesses themselves are not artefacts of algebraic or "
          "evaluation error: under their per-cell premises the certified bound is below the excess (" + P1S1 + "). " + std)],
         SRC_CERT + SRC_EXC, ""),
        ("T-R31-445", TR, 445, [("Open: a rigorous bound on the algebraic error of the converged $\\sigma$-solves, which matters for the 0.0015 pp excess at `G_ref`; the stopping-tolerance change is a proxy, not such a bound.",
          "Partly answered: a rigorous bound on the algebraic error of the converged $\\sigma$-solves, which matters for the "
          "0.0015 pp excess at `G_ref`, exists for that cell and for the `G_h16` excess (" + P1S1 + "). " + std +
          " Open for every other converged $\\sigma$-solve; the stopping-tolerance change remains a proxy, not such a bound.")],
         SRC_CERT + SRC_EXC, ""),
        ("T-R31-477", TR, 477, [("the excesses are 0.0263 and 0.0015 pp; no algebraic error bound exists to compare them with (B6D-11); scope search:",
          "the excesses are 0.0263 and 0.0015 pp; update: under their per-cell premises the certified algebraic plus evaluation "
          "error bound is below both excesses (" + P1S1 + "), so these two finite-grid exceedances are not artefacts of algebraic "
          "or evaluation error (B6D-11 partly answered). " + std + " Earlier scope search:")],
         SRC_CERT + SRC_EXC, "r31 held text ended 'Earlier scope search:' before the kept ' scope search:', duplicating it; "
         "here the old substring includes ' scope search:' so the result reads 'Earlier scope search: post hoc ...'"),
        ("T-R31-682", TR, 682, [("not an error bound; the algebraic error is not bounded.",
          "not an error bound; the algebraic error is not bounded outside seven cells. " + std)], SRC_CERT, ""),
        ("T-R31-683", TR, 683, [("No rigorous bound on the algebraic solver error exists, so neither finite-grid excess above 1.9% (the 0.0015 pp excess at `G_ref` and the larger excess at `G_h16`) can be distinguished from algebraic solver error; the register names the `G_ref` excess as the case where a bound matters.",
          "Both finite-grid excesses above 1.9% are now distinguished from algebraic solver error, under their per-cell premises: "
          "the certified bound is below the 0.0015 pp excess at `G_ref`, the case the register names, and at `G_h16` (" + P1S1 +
          "). " + std)], SRC_CERT + SRC_EXC, ""),
        ("T-R31-793", TR, 793, [("Dependence: the exterior boundary condition (B6D-17), and solver error that is not bounded, so neither the 0.0015 pp `G_ref` excess nor the larger `G_h16` excess can be distinguished from algebraic solver error, and the box size (the gap shrinks with the box, B6D-33; joint limit UNDECIDED, B6D-31);",
          "Dependence: the exterior boundary condition (B6D-17) and the box size (the gap shrinks with the box, B6D-33; joint "
          "limit UNDECIDED, B6D-31). Algebraic solver error is excluded as the cause of the two finite-grid excesses, under "
          "their per-cell premises, because the certified bound is below each excess (" + P1S1 + "). " + std)],
         SRC_CERT + SRC_EXC, ""),
        ("T-R31-814", TR, 814, [("(the cell flips from capped PASS to converged FAIL, with algebraic error not bounded, B6D-11)",
          "(the cell flips from capped PASS to converged FAIL; the capped value has no algebraic-error bound, B6D-11; " + L7 +
          "; " + low + ")")], SRC_CERT + SRC_L7, ""),
        ("T-R31-843", TR, 843, [("This is a stopping rule, not an error bound, and a bound on the algebraic error is open.",
          "This is a stopping rule, not an error bound, and a bound on the algebraic error is open outside seven cells. " + std)],
         SRC_CERT, ""),
        ("T-R31-1107", TR, 1107, [("The algebraic $\\sigma$ error itself stays unbounded and open (B6D-11), as does the remaining $F_{\\rm corr}$ order (B6D-12); see §11.6.",
          "The capped solves carry no algebraic-error certificate. For the converged solves B6D-11 is partly answered: " + std +
          " The remaining $F_{\\rm corr}$ order stays open (B6D-12); see §11.6.")], SRC_CERT, ""),
        ("T-R31-1115", TR, 1115, [("A bound on the algebraic error of the converged $\\sigma$-solves.",
          "A bound on the algebraic error of the converged $\\sigma$-solves: partly answered. " + std +
          " Open for all other converged $\\sigma$-solves.")], SRC_CERT, ""),
        ("T-R31-1117", TR, 1117, [("the algebraic-error bound for the two-centre solves (it matters for the 0.0015 pp excess at `G_ref`),",
          "the algebraic-error bound for the two-centre solves (it matters for the 0.0015 pp excess at `G_ref`; partly answered: "
          + P1S1 + " and C2 at `G_r80`, all at `R0=24`; open for the other two-centre solves),"),
          ("the others stay open. [reg: B6D-20;", "the others stay open. " + std + " [reg: B6D-20;")], SRC_CERT + SRC_EXC, ""),
        ("T-R31-1118", TR, 1118, [("a rigorous residual-based algebraic-error bound.",
          "a rigorous residual-based algebraic-error bound, partly answered. " + std)], SRC_CERT, ""),
        ("T-S2-53", S2, 53, [("\"Converged\" means only that the SOR max-update fell below the tolerance; algebraic, discretisation and box errors are not controlled.",
          "\"Converged\" means only that the SOR max-update fell below the tolerance (a stopping rule, not an error bound); "
          "discretisation and box errors are not controlled. " + std)], SRC_CERT, "r31 REPORT follow-up; r32 REPORT §4"),
    ]


HEADER_NOTE = (" **D2 r33 seven-cell restatement (proposal package of lab task t1226-c7633b, to be applied by a later "
               "correction-only task once the owner decision on the r30 line-diff checker is made), correction only, no status, "
               "Kind, Reviews or label change, UNREVIEWED until the applying task's cross-provider review.** Lines 440, 445, 477, "
               "682, 683, 793, 814, 843, 1107, 1115, 1117 and 1118 are qualified, like line 378, to the seven finite-grid B6d "
               "algebraic-error certificates P1, S1–S4, C1 and C2 (verdict BOUND-BELOW-MARGIN under per-cell premises, with S1 "
               "conditional on A4, the uncertified `1e-10` F allowance, and for C2 also the inherited uncertified `1e-10` F "
               "allowance, with the stage-3 tolerance-proxy check not available for it). The third MODERATE cell, C3 (`G_h16` at "
               "`R0=36`, origin, X2), is NOT-CERTIFIED, so its committed verdict is neither confirmed nor contradicted; for every "
               "other B6d solve the algebraic error is not bounded; the origin X2 aggregate stays not covered (`2/12`). The "
               "certificates give no bound on discretisation, box, continuum or joint-limit error, and the joint limit at `R0=24` "
               "stays UNDECIDED (B6D-31). Register qualifications: its r22 and r23 per-entry notes. Record: "
               "`research/track-d/D2-r33p-b6d7cell-t1226-c7633b/REPORT.md`.")

# --- fresh-search classification (PREREG §2 rule; filled after the recorded search) -------------------------------
TR_TARGET_LINES = {440, 445, 477, 682, 683, 793, 814, 843, 1107, 1115, 1117, 1118}
REG_QUALIFIED = {323: "r22/L323 + r23/L1492", 669: "r22/B6D-09 + r23/L1493", 671: "r22/B6D-11 + r23/L1494",
                 699: "r22/B6D-16 + r23/L1495", 703: "r22/B6D-20 + r23/L1496", 711: "r22/B6D-28 + r23/L1497",
                 985: "r22/B6C-15 + r23/L1498", 986: "r22/B6C-16 + r23/L1499", 1088: "r22/L1088 + r23/L1500",
                 1123: "r22/B6D-16-r5 + r23/L1501", 1125: "r22/B6D-20-r5 + r23/L1502"}
REG_R22_BLOCK = {1486, 1488, 1492, 1493, 1494, 1495, 1496, 1497, 1498, 1499, 1500, 1501, 1502, 1506}
NOT_CONTRA = {
    (TR, 378): "already states the seven-cell state (r32); wording source",
    (TR, 1004): "scope statement of a re-execution record ('nothing is stated about SOR algebraic error'); not a state claim",
    (TR, 1030): "scope statement of the stage-2b re-execution ('not established by the re-execution'); not a state claim",
    (REG, 436): "crosswalk routing row (topic index), no state claim",
    (REG, 710): "B6D-27: says the stopping-tolerance proxy is not an algebraic-error bound (true of the proxy; PREREG rule: proxy lines are NOT-CONTRADICTING). Borderline: 'could hide a larger error' is superseded for the certified cells; flagged in REPORT §5",
    (REG, 1358): "historical cross-verification row: 'the stopping rule supplies no algebraic error bound' (true of the stopping rule)",
    (REG, 1161): "review-status transition row", (REG, 1162): "review-status transition row",
}
OUT_OF_SCOPE = {(REG, 1424): "r11/B6D-28 cross-verification row: 'a rigorous algebraic-error bound ... remain open (VER:183)' reads as current and no r22/r23 note names it; CONTRADICTING under rule (a); register: no proposal in this task (follow-up)"}


def sha(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def std_block(pre_root):
    s = (Path(pre_root) / TR).read_text(encoding="utf-8").split("\n")[377]
    assert s.count(STD_START) == 1 and s.count(STD_END) == 1
    return s[s.index(STD_START): s.index(STD_END) + len(STD_END)]


def classify_hit(f, n):
    if f == TR and n in TR_TARGET_LINES:
        return "TARGET", "T-R31"
    if f == S2 and n == 53:
        return "TARGET", "T-S2"
    if (f, n) in NOT_CONTRA:
        return "NOT-CONTRADICTING", NOT_CONTRA[(f, n)]
    if (f, n) in OUT_OF_SCOPE:
        return "CONTRADICTING", OUT_OF_SCOPE[(f, n)]
    if f == REG and n in REG_QUALIFIED:
        return "CONTRADICTING-QUALIFIED", "qualified by appended notes " + REG_QUALIFIED[n]
    if f == REG and n in REG_R22_BLOCK:
        return "CONTRADICTING-QUALIFIED", "r22 block (five-cell text) qualified by r23 notes / Q23 (r32)"
    if f == REG and n >= 1508:
        return "NOT-CONTRADICTING", "r23 block: states the seven-cell state"
    return "NOT-CONTRADICTING", "other study or topic (B4s/B4k/C1n/C3 control/B6C-12/status rows); no B6d algebraic-error state claim"


def build(pre_root):
    std = std_block(pre_root)
    out = []
    files = {}
    for tid, f, n, subs, src, note in proposals(std):
        if f not in files:
            files[f] = (Path(pre_root) / f).read_text(encoding="utf-8").split("\n")
        pre = files[f][n - 1]
        s = pre
        for old, new in subs:
            assert s.count(old) == 1, "%s: old substring occurs %d times" % (tid, s.count(old))
            s = s.replace(old, new)
        assert "\n" not in s
        out.append({"target_id": tid, "file": f, "line": n, "pre_line_sha256": sha(pre),
                    "substitutions": [{"old": o, "new": w} for o, w in subs], "new_line_sha256": sha(s),
                    "new_line": s, "sources": src, "note": note})
    l20 = (Path(pre_root) / TR).read_text(encoding="utf-8").split("\n")[19]
    out.append({"target_id": "T-HDR", "file": TR, "line": 20, "pre_line_sha256": sha(l20),
                "substitutions": [{"append": HEADER_NOTE}], "new_line_sha256": sha(l20 + HEADER_NOTE),
                "new_line": l20 + HEADER_NOTE, "sources": SRC_CERT,
                "note": "restates r31 edits.py HEADER_NOTE (five-cell, line 378 included); appended to line 20 as r31 designed"})
    return std, out


def apply(root, props):
    root = Path(root).resolve()
    scratch = Path(os.environ.get("LAB_SCRATCH", "/nonexistent")).resolve()
    if scratch not in root.parents:
        raise SystemExit("REFUSED: --apply root must lie inside $LAB_SCRATCH")
    texts = {}
    for p in props:
        texts.setdefault(p["file"], (root / p["file"]).read_text(encoding="utf-8").split("\n"))
    for p in props:
        L = texts[p["file"]]
        s = L[p["line"] - 1]
        if sha(s) != p["pre_line_sha256"]:
            raise SystemExit("REFUSED: %s line %d is not at its recorded pre-task SHA-256" % (p["file"], p["line"]))
        for sub in p["substitutions"]:
            if "append" in sub:
                s = s + sub["append"]
            else:
                assert s.count(sub["old"]) == 1
                s = s.replace(sub["old"], sub["new"])
        assert sha(s) == p["new_line_sha256"]
        L[p["line"] - 1] = s
    for f, L in texts.items():
        (root / f).write_text("\n".join(L), encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pre", required=True)
    ap.add_argument("--emit", default=None)
    ap.add_argument("--apply", default=None)
    a = ap.parse_args()
    std, props = build(a.pre)
    # r31 pretask check: the twelve T-R31 lines and line 20 equal the r31 recorded pre-edit lines
    rec = json.loads((Path(a.pre) / R31_PRE).read_text(encoding="utf-8"))
    L = (Path(a.pre) / TR).read_text(encoding="utf-8").split("\n")
    for k, v in rec["TECHNICAL_REPORT.md"].items():
        if int(k) != 378:
            assert L[int(k) - 1] == v, "line %s differs from the r31 recorded pre-edit line" % k
    if a.emit:
        d = Path(a.emit)
        (d / "proposals.json").write_text(json.dumps({"task": "t1226-c7633b", "std7_block": std, "std7_sha256": sha(std),
                                                      "proposals": props}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        with open(d / "dispositions.csv", "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh, lineterminator="\n")
            w.writerow(["target_id", "file", "line", "origin", "disposition", "pre_line_sha256", "new_line_sha256",
                        "replacement_text", "sources", "note"])
            for p in props:
                rep = " || ".join(s.get("new", "APPEND: " + s.get("append", "")) for s in p["substitutions"])
                w.writerow([p["target_id"], p["file"], p["line"], p["target_id"].rsplit("-", 1)[0] if p["target_id"] != "T-HDR" else "T-HDR",
                            "RESTATED", p["pre_line_sha256"], p["new_line_sha256"], rep, p["sources"], p["note"]])
            hits = list(csv.reader(open(Path(a.pre) / HITS, encoding="utf-8")))[1:] if (Path(a.pre) / HITS).exists() else \
                list(csv.reader(open(HITS, encoding="utf-8")))[1:]
            for f, n, pats, h, txt in hits:
                cls, why = classify_hit(f, int(n))
                if cls == "CONTRADICTING-QUALIFIED":
                    w.writerow(["T-FRESH-%s-%s" % (f.split("/")[-1].split(".")[0], n), f, n, "T-FRESH", "NO-CHANGE-NEEDED", h, "", "", "", why])
                elif cls == "CONTRADICTING":
                    w.writerow(["T-FRESH-%s-%s" % (f.split("/")[-1].split(".")[0], n), f, n, "T-FRESH", "OUT-OF-SCOPE", h, "", "", "", why])
        with open(d / "targets.csv", "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh, lineterminator="\n")
            w.writerow(["file", "line", "patterns", "sha256_line", "classification", "reason"])
            for f, n, pats, h, txt in hits:
                cls, why = classify_hit(f, int(n))
                w.writerow([f, n, pats, h, cls, why])
            w.writerow([TR, 20, "(T-HDR, not a search hit)", sha(L[19]), "TARGET", "r31 held header note, restated"])
        print("emitted %d RESTATED proposals; std7 %s" % (len(props), sha(std)))
    if a.apply:
        apply(a.apply, props)
        print("applied %d proposals to scratch copy" % len(props))
    return 0


if __name__ == "__main__":
    sys.exit(main())
