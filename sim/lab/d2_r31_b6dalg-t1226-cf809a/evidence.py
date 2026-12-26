#!/usr/bin/env python3
"""D2 r31 (t1226-cf809a): write the line diff, register prefix check, status-cell table, frozen-file hashes and the
24-row disposition table. Read-only on the drafts. Run from the repository root:
    python3 -I sim/lab/d2_r31_b6dalg-t1226-cf809a/evidence.py --out data/lab/d2_r31_b6dalg-t1226-cf809a
"""
import argparse, csv, hashlib, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True
import check_r31 as C  # noqa: E402

B = "data/lab/b6d/"
P1 = ("P1", "stage2b/verdict.csv:28", "G_ref R0=24 two-centre |X3-1|", "1.9015", "1.9", "0.0015", "alg_bound-t1224-4a0c60/bounds.csv row P1", "5.873619e-04")
S1 = ("S1", "stage2b/verdict.csv:34", "G_h16 R0=24 two-centre |X3-1|", "1.9263 (Xhat 1.92630142414)", "1.9", "0.02630142414", "alg_bound_s4b-t1225-a6a97b/bounds.csv row S1", "8.464364e-03")
S2 = ("S2", "stage2/verdict.csv:110", "G_h32 R0=36 origin X2-1", "1.0891861", "1.1", "0.01081385678", "alg_bound_s2-t1225-03ddfb/bounds.csv row S2", "3.636080e-04")
S3 = ("S3", "stage2/verdict.csv:123", "G_h32 R0=36 origin |X3-1|", "1.8918307", "1.9", "0.008169331939", "alg_bound_s3-t1225-91c627/bounds.csv row S3", "3.203089e-04")
S4 = ("S4", "stage2/verdict.csv:195", "G_r52 R0=36 origin X1-1", "2.00649", "2", "0.006490025951", "alg_bound_s2-t1225-03ddfb/bounds.csv row S4", "4.494302e-04")
ALL5, EXC = [P1, S1, S2, S3, S4], [P1, S1]
T204 = ("test(a)", "stage2/verdict.csv:204 (FLIP capped=P converged=F); stage2/ladder.csv:43,58,59", "G_r52 R0=36 origin a3", "capped 0.019932041 / converged 0.0200649", "0.02", "n/a (UNCERTIFIED row)", "via S4 enclosure [2.0060619631, 2.0069394562] % (synthesis L7, converged side only)", "n/a")
CELLS = {378: ALL5, 440: EXC, 445: EXC, 477: EXC, 682: ALL5, 683: EXC, 793: EXC, 814: [S4, T204], 843: ALL5, 1107: ALL5,
         1115: ALL5, 1117: EXC, 1118: ALL5}
RCELLS = {323: ALL5 + [T204], 669: ALL5, 671: ALL5, 699: EXC, 703: EXC, 711: ALL5, 985: ALL5, 986: ALL5, 1088: ALL5, 1123: EXC, 1125: EXC}
MOD = ("MODERATE uncertified cells re-checked: stage2/verdict.csv:107 (G_ref R0=36 X2 1.08661 vs 1.1), :113 (G_h16 R0=36 X2 1.0881538 vs 1.1), "
       "stage2b/verdict.csv:37 (G_r80 R0=24 X3 1.8808 vs 1.9); joint limit stage2d UNDECIDED (B6D-31)")
WHY = {
    378: "general 'not bounded' sentence; five-cell qualification and MODERATE cells added; numeral-free wording (frozen number-tracing checkers); max_iter=5000, 1e-13 proxy and tags kept",
    440: "superseded clause replaced; P1/S1 below excess stated without new numerals (figures cited by file); MODERATE cells and premises added",
    445: "synthesis proposal said 'Answered'; changed to 'Partly answered' (B6D-11 stays OPEN_QUESTION); label kept",
    477: "audit-table outcome cell: superseded clause replaced, B6D-11 'partly answered'; earlier scope-search text kept",
    682: "five-cell qualification added; 'not bounded' kept for all other solves",
    683: "superseded clause replaced; the 0.0015 pp literal kept (frozen V1 rule of check_section7 needs it in the block); joint limit sentence kept",
    793: "superseded dependence clause replaced; POSSIBLE-ARTEFACT label kept (exterior condition and box dependence remain)",
    814: "L7 converged-side derivation stated with row UNCERTIFIED and capped side unbounded; enclosure in a code span",
    843: "Section-8 wording avoids un-negated 'certified'/'error bound' (frozen E1 rule); five-cell qualification added",
    1107: "proposal did not separate capped and converged solves; added 'the capped solves carry no algebraic-error certificate'",
    1115: "'partly answered' with five-cell qualification; label OPEN_QUESTION kept",
    1117: "synthesis proposal said 'answered'; changed to 'partly answered'; the B6D-22...B6D-24 clause kept verbatim",
    1118: "'partly answered' with five-cell qualification; OD-006 clause kept verbatim",
}
RWHY = "register line unchanged (hash-locked); qualification recorded as additive r22 note row naming this line; certificate figures given in the note"


def sha(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


DEFER = ("isolate_edits.log: CONFLICT; sim/lab/d2_report/foundfix-t1224-90a972/line_diff.py (PASS before) would fail: "
         "line not in its ALLOWED set, so rebuild_pretask raises 'rebuilt pre-task text does not match the recorded SHA-256' "
         "(see historical_checks.txt); task rule: left unedited")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    o = Path(a.out)
    rec = json.loads(C.PRE.read_text(encoding="utf-8"))
    tr = Path(C.TR).read_text(encoding="utf-8").split("\n")
    reg_text = Path(C.REG).read_text(encoding="utf-8")
    reg = reg_text.split("\n")
    n0 = rec["pre_line_count"]["CLAIMS_REGISTER.md"]
    # line_diff.txt
    out = ["Technical report line diff (task t1226-cf809a). Pre-edit SHA-256 %s, after %s; lines %d -> %d." % (
        rec["pre_sha256"]["TECHNICAL_REPORT.md"], sha("\n".join(tr)), rec["pre_line_count"]["TECHNICAL_REPORT.md"], len(tr) - 1)]
    pre = list(tr)
    for k, v in rec["TECHNICAL_REPORT.md"].items():
        pre[int(k) - 1] = v
    changed = [i + 1 for i in range(len(tr)) if tr[i] != pre[i]]
    out.append("rebuilt pre-edit SHA-256: %s (%s)" % (sha("\n".join(pre)), "MATCH" if sha("\n".join(pre)) == rec["pre_sha256"]["TECHNICAL_REPORT.md"] else "MISMATCH"))
    out.append("changed lines: %s" % ",".join(map(str, changed)))
    out.append("declared targets: %s; revision 1 applies %s; DEFERRED-CHECKER-CONFLICT (must be unchanged): 20 (header note), %s" % (
        ",".join(map(str, C.TR_LINES)), ",".join(map(str, sorted(C.APPLIED_TR))), ",".join(map(str, C.DEFERRED_TR))))
    out.append("LINE_DIFF_R31: %s" % ("PASS" if changed == sorted(C.APPLIED_TR) else "FAIL"))
    for n in changed:
        out += ["", "--- L%d before: %s" % (n, pre[n - 1]), "+++ L%d after:  %s" % (n, tr[n - 1])]
    (o / "line_diff.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
    # register_prefix_check.txt
    prefix = "\n".join(reg[:n0]) + "\n"
    ok = sha(prefix) == rec["pre_sha256"]["CLAIMS_REGISTER.md"]
    tail = reg[n0:]
    (o / "register_prefix_check.txt").write_text("\n".join([
        "Register prefix check (task t1226-cf809a).",
        "pre-edit register: %d lines, SHA-256 %s" % (n0, rec["pre_sha256"]["CLAIMS_REGISTER.md"]),
        "after: %d lines, SHA-256 %s" % (len(reg) - 1, sha(reg_text)),
        "first %d lines of the after-register: SHA-256 %s -> %s" % (n0, sha(prefix), "BYTE-IDENTICAL" if ok else "DIFFERS"),
        "appended lines: %d; first appended non-empty line: %s" % (len(tail) - 1, next(x for x in tail if x)),
        "r22 note rows: %d; D1 r22 revision note present: %s" % (sum(x.startswith("| r22/") for x in tail), any(x.startswith("## D1 r22 revision note") for x in tail)),
        "REGISTER_PREFIX: %s" % ("PASS" if ok else "FAIL")]) + "\n", encoding="utf-8")
    # status cells
    rb, ra = C.reg_rows(prefix.split("\n")), C.reg_rows(reg)
    with open(o / "status_cells_before_after.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["id", "line_before", "line_after", "kind_before", "kind_after", "status_before", "status_after", "reviews_label_before", "reviews_label_after", "identical"])
        for k in rb:
            x, y = rb[k], ra.get(k, (None,) * 4)
            w.writerow([k, x[0], y[0], x[1], y[1], x[2], y[2], x[3], y[3], x[1:] == y[1:]])
    nid = sum(rb[k][1:] == ra.get(k, (None,) * 4)[1:] for k in rb)
    print("status rows: %d before, %d after, identical %d" % (len(rb), len(ra), nid))
    # drafts sha
    lines = ["file | pre-edit SHA-256 (PREREG §1) | after SHA-256 | unchanged"]
    allp = dict(C.FROZEN)
    allp[C.TR] = rec["pre_sha256"]["TECHNICAL_REPORT.md"]; allp[C.REG] = rec["pre_sha256"]["CLAIMS_REGISTER.md"]
    for p, h in sorted(allp.items()):
        hh = hashlib.sha256(Path(p).read_bytes()).hexdigest()
        lines.append("%s | %s | %s | %s" % (p, h, hh, h == hh))
    (o / "drafts_sha256_before_after.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    # dispositions
    inv = {(r["file"], r["line"]): r for r in csv.DictReader(open(B + "alg_bound_synthesis-t1225-35a8c1/inventory.csv", encoding="utf-8"))}
    rows22 = {n: next(r for r in tail if r.startswith("| r22/") and "CLAIMS_REGISTER.md:%d`" % n in r) for n in C.REG_LINES}
    with open(o / "dispositions.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["file", "line", "register_ids", "synthesis_class", "disposition", "cells", "values_pct", "thresholds_pct", "margins_pp",
                    "B_tot_pp", "certificate_source_rows", "verdict_rows", "moderate_and_joint_limit_recheck", "reason_for_modification",
                    "sha256_line_before", "sha256_line_after", "sha256_r22_note_row", "conflict_check"])
        for (fn, ln), r in sorted(inv.items(), key=lambda x: (x[0][0] != "TECHNICAL_REPORT.md", int(x[0][1]))):
            if r["classification"] == "STILL-CORRECT":
                continue
            n = int(ln)
            cs = CELLS[n] if fn == "TECHNICAL_REPORT.md" else RCELLS[n]
            if fn == "TECHNICAL_REPORT.md":
                b, aft, note, why = rec["TECHNICAL_REPORT.md"][ln], tr[n - 1], "", WHY[n]
                if n in C.DEFERRED_TR:
                    disp, cc = "DEFERRED-CHECKER-CONFLICT", DEFER
                    why = "NOT APPLIED (line byte-identical). Proposed text, held in edits.py TR_EDITS, would be: " + why
                else:
                    disp, cc = "APPLIED-MODIFIED", "isolate_edits.log EDIT %d: NO-CONFLICT (line in the r30 ALLOWED set)" % n
            else:
                b = aft = reg[n - 1]
                note, why = sha(rows22[n]), RWHY
                disp, cc = "APPLIED-MODIFIED", "isolate_edits.log EDIT register: NO-CONFLICT"
            w.writerow([fn, n, r["register_ids"], r["classification"], disp, "; ".join(c[0] + ": " + c[2] for c in cs),
                        "; ".join(c[3] for c in cs), "; ".join(c[4] for c in cs), "; ".join(c[5] for c in cs), "; ".join(c[7] for c in cs),
                        "; ".join(c[6] for c in cs), "; ".join(c[1] for c in cs), MOD, why, sha(b), sha(aft), note, cc])
    print("dispositions written")


if __name__ == "__main__":
    main()
