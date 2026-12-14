#!/usr/bin/env python3
"""D2 r12: writes audit.csv from extraction rule E (PREREG P2), the S1 hits (search_hits.csv) and the author's
P4 verdicts below. The verdicts are the author's reading of the hit lines (PREREG P5 step S2); this script only
assembles them, so that line references and register kinds/statuses are copied mechanically.
Run from the repository root after audit_search.py:
  python3 -I data/lab/d2_report/section11/make_audit_csv.py
"""
import csv, os, sys
sys.dont_write_bytecode = True  # no __pycache__ next to imported modules

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from audit_search import register, in_scope, ANSWERS  # noqa: E402

# Non-default verdicts (every other cited entry is CONSISTENT, every uncited entry NOT-CITED).
VERDICT = {
    "B4K-17": ("STALE-OPEN", "TR:620 (§7.4) and ART:116 present the continuum l=0 count as fully open "
               "('do not answer' / 'remains an open question') without B4K-25's conditional answer on the line; "
               "TR:278 and ART:81/107 do state it"),
    "B4S-23": ("STALE-OPEN", "TR:155 (§3.8) asks whether the l=0 count is n(K0)-1=0 as fully open; the conditional "
               "continuum count B4K-25 (and the index theorem identified in B4K-22) is not mentioned on the line"),
    "B4S-24": ("STALE-OPEN", "TR:156 (§3.8) and ART:89 present the continuum zero-mode/Jordan structure as fully open; "
               "B4K-25 gives the generalized kernel span{(Phi,0),(X1,Phi)} under (A1)-(A3); not mentioned"),
}
REASON = {
    "B4K-19": "TR:250/614/719 cite B4K-32; TR:250 says 'answered in part', the register's own note wording "
              "(per-entry note: 'Answered in part by step 3c'); not fully open, not overstated",
    "B4K-20": "TR:220 states the answer B4K-22 (special case of a published theorem)",
    "B6D-10": "TR:432 states the finite-grid answer B6D-15/B6D-16",
    "B6C-17": "TR:432 states 'reduced, not removed' (B6D-18)",
    "B4K-27": "TR:280 and ART:81 state the partial step-5 reductions B4K-36..38; ART:107 states 'open'",
    "B6D-20": "cited as open (TR:430/434/595/702/928); P3 PARTIAL so STALE-OPEN cannot apply; see side finding SF-1 "
              "(TR:607/720/721 say the B6c tests were not re-scored under the two-centre condition, which B6D-22..24 did)",
    "C1A-24": "TR:544 states only the still-open parts, as the amended register cell does",
    "B2-22": "TR:157 presents the Hessian/GSS question as open; P3 PARTIAL (l=0 part only, conditional)",
    "B2-30": "TR:164 open; P3 PARTIAL",
    "B1-18": "TR:165 open; P3 PARTIAL (six rows only, B2-01)",
    "C1A-21": "TR:519 and ART:39 present it as open; C1N-01 'unknown whether novel' is not an answer",
}
NOTCITED = {
    "B6-12": "no draft line cites it; P3 FULL answer B6C-05 is itself cited (ART:65)",
    "B6C-15": "no draft line cites it; P3 CONDITIONAL answer B6D-08 with B6D-09",
    "B6C-16": "no draft line cites it; P3 CONDITIONAL answer B6D-08/B6D-07 with B6D-09",
}


# Erratum E1 (2026-12-14, revision r1, review finding F2). The frozen PREREG P3 map types these three answers FULL or
# CONDITIONAL, but the register's own per-entry notes say "Answered in part" (B4K-19) and "Partly answered"
# (B6C-15, B6C-16). Under the P3 definitions they are PARTIAL. PREREG stays frozen; only the descriptive answer_type
# column is corrected here. No verdict changes: B4K-19 stays CONSISTENT (its citing lines say "answered in part"),
# B6C-15 and B6C-16 stay NOT-CITED (no draft line cites them; PARTIAL cannot give STALE-OPEN either).
ERRATUM_TYPE = {"B4K-19": "PARTIAL", "B6C-15": "PARTIAL", "B6C-16": "PARTIAL"}
ERRATUM_NOTE = " [erratum E1 r1: frozen P3 typed this %s; register note says partly answered -> PARTIAL; verdict unchanged]"


def main():
    reg = register()
    ids = in_scope(reg)
    hits = {}
    for r in csv.DictReader(open(os.path.join(HERE, "search_hits.csv"), encoding="utf-8")):
        hits.setdefault(r["entry_id"], {"TR": [], "ART": []})[r["doc"]].append(r["line"])
    counts = {}
    with open(os.path.join(HERE, "audit.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["entry_id", "kind", "status", "verdict", "tr_lines", "article_lines", "answering_entries",
                    "answer_type", "reason"])
        for e in ids:
            h = hits.get(e, {"TR": [], "ART": []})
            ans, typ = ANSWERS.get(e, ([], "NONE"))
            if e in VERDICT:
                v, why = VERDICT[e]
            elif h["TR"] or h["ART"]:
                v, why = "CONSISTENT", REASON.get(e, "every citing line presents it as open, no unsupported answer")
            else:
                v, why = "NOT-CITED", NOTCITED.get(e, "no draft line cites it; S3 attaches no sentence")
            if e in ERRATUM_TYPE:
                why += ERRATUM_NOTE % typ
                typ = ERRATUM_TYPE[e]
            counts[v] = counts.get(v, 0) + 1
            w.writerow([e, reg[e][0], reg[e][1], v, ";".join(h["TR"]) or "-", ";".join(h["ART"]) or "-",
                        ";".join(ans) or "-", typ, why])
    print("audit.csv: %d rows (extraction rule E: %d); %s" % (sum(counts.values()), len(ids),
          ", ".join("%s %d" % kv for kv in sorted(counts.items()))))


if __name__ == "__main__":
    main()
