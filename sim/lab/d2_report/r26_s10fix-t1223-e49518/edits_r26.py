#!/usr/bin/env python3
"""D2 r26 / D1 r19 edits (task t1223-e49518): exact old -> new substring replacements on the six
pre-registered Section-10 lines of the technical report, plus the D1 r19 note and r17 erratum pointer
in the claims register. Refuses to run unless both files are at their base SHA-256 (PREREG.md §2) and
every old substring occurs exactly once on its line.

Usage (repository root): python3 -I -B sim/lab/d2_report/r26_s10fix-t1223-e49518/edits_r26.py
"""
import hashlib, sys

TR = "publication/2026-12/TECHNICAL_REPORT.md"
REG = "publication/2026-12/CLAIMS_REGISTER.md"
BASE = {TR: "2ae9776b175d888a8aad0279d9250eee42a881a6885601b9606dea6f11abd6a2",
        REG: "0a78c128459d6f3e08d380a4897856be2de072deece8f982ba1a7c3c82592beb"}

RR = "`docs/research/review-records/t1222-755f26/`"

# (line number, old substring, new substring); several entries may target one line.
REPORT_EDITS = [
    (982, "R6 re-runs one of the 12 stage-2b solves of the G_h32 ladder at one separation",
          "R6 re-runs one of the 10 stage-2b solves (20 checkpoint rows) of the G_h32 ladder at one separation"),
    (991, "(`python3 sim/lab/b1/run.py`, `compare.py`) were not re-run. [reg:",
          "(`python3 sim/lab/b1/run.py`, `compare.py`) were not re-run in the §10.2 audit of 2026-12-13; "
          "their later re-execution by record t1220-930aba, on log evidence only, is reported in §10.4 row G6. [reg:"),
    (1003, "no review record of t1221-6e3d9b or t1221-2888a9 is in this snapshot",
           "no review record of t1221-6e3d9b or t1221-2888a9 is in the snapshot of 2026-12-23"),
    (1003, "built `sim/verify_regressions` in-tree (accepted as a limitation)",
           "built `sim/verify_regressions` in-tree (finding 6e-R1, severity critical: ACCEPTED-AS-LIMITATION; "
           "owner disposition requested; the record states the failure is recorded, not cured, and the "
           "6e-R1 owner question remains OPEN)"),
    (1004, "(row added in r24; no review record of that task is in this snapshot)",
           "(row added in r24; its review record was not in the r24 authoring snapshot of 2026-12-22; an "
           "accepting cross-provider review record of that audit is in " + RR + ", cited for provenance only: "
           "it reviews the audit, not register entries, and changes no status)"),
    (1004, "replay of `sim/lab/e2_xverify_t1222-755f26/README.md` (steps 0–5) recorded in",
           "replay of `sim/lab/d2_section6/README.md` (steps 0–5) by the driver "
           "`sim/lab/e2_xverify_t1222-755f26/run.py` (instructions in `sim/lab/e2_xverify_t1222-755f26/README.md`), recorded in"),
    (1022, "R5 `dgeev` scratch hashes differ only through the wall-time lines; printed columns unchanged; no evidence on B4S-14",
           "R5 `dgeev` scratch hashes differ; on the one export run twice in the post-hoc diagnostic only the "
           "wall-time lines `A_dgeev_s`, `AT_dgeev_s` differ and the other printed lines are unchanged, so the hash "
           "difference is expected from the wall-time lines alone (inference, as in §10.2); the reference `dgeev` "
           "files are not committed and were not compared directly; no evidence on B4S-14"),
    (1038, "replication partial; no review record in this snapshot",
           "replication partial; review record not in the r24 authoring snapshot of 2026-12-22, now in "
           + RR + " (provenance only; no status change)"),
]

R17_PHRASE = "its review record is absent from this snapshot"
R17_ERRATUM = (" [erratum 2026-12-23, D1 r19: this phrase is dated to the r17 authoring snapshot of 2026-12-22; "
               "see the D1 r19 revision note]")

R19_BLOCK = [
    "## D1 r19 revision note (task D1 r19 with D2 r26, task t1223-e49518, 2026-12-23; author: Claude, research-author role; UNREVIEWED)",
    "",
    "**What r19 records.** **[DERIVATION]** (premises: `data/lab/d2_report/r24_s6_s10-t1222-d23a88/recheck.log`, "
    "line `info review record t1222-755f26: ABSENT from snapshot`; the presence of "
    "`docs/research/review-records/t1222-755f26/r0-claude-inv543.json` in the snapshot of 2026-12-23; findings F4 and F6 "
    "of the cross-provider Section-10 audit t1223-96f0ef, `research/track-d/D2-s10-xverify-t1223-96f0ef/VERIFICATION.md` §4) "
    "A text correction of the dated D1 r17 revision note. Its phrase \"" + R17_PHRASE + "\" was true of the r17 "
    "authoring snapshot of 2026-12-22 and is stale in the snapshot of 2026-12-23, which contains an accepting "
    "cross-provider review record of the audit t1222-755f26 in `docs/research/review-records/t1222-755f26/`. "
    "Corrected reading: \"its review record was absent from the r17 authoring snapshot of 2026-12-22; it is in "
    "`docs/research/review-records/t1222-755f26/` in the snapshot of 2026-12-23 (provenance only)\". The r17 text "
    "is left intact with a bracketed dated erratum pointer to this note. That review record reviews the audit, "
    "not register entries. Dispositions: `docs/lab/D2_R26_REPORT.md`.",
    "",
    "**It changes no claim cell and no status.** No entry is added or deleted; no Claim, Kind, Scope, Source, "
    "Status or Reviews / PRs cell changes (`data/lab/d2_report/r26_s10fix-t1223-e49518/status_diff.txt`). Under "
    "the unchanged D1 status rule a review record of an audit promotes no entry. This note has not been reviewed.",
    "",
]


def sha(b):
    return hashlib.sha256(b).hexdigest()


def main():
    for p, h in BASE.items():
        if sha(open(p, "rb").read()) != h:
            sys.exit("refusing: %s is not at its base hash" % p)
    lines = open(TR, encoding="utf-8").read().split("\n")
    for n, old, new in REPORT_EDITS:
        if lines[n - 1].count(old) != 1:
            sys.exit("refusing: old text not unique on report line %d" % n)
        lines[n - 1] = lines[n - 1].replace(old, new)
    open(TR, "w", encoding="utf-8", newline="").write("\n".join(lines))
    reg = open(REG, encoding="utf-8").read().split("\n")
    i17 = [i for i, l in enumerate(reg) if l.startswith("**What r17 records.**")]
    i18 = [i for i, l in enumerate(reg) if l.startswith("## D1 r18 revision note")]
    if len(i17) != 1 or len(i18) != 1 or reg[i17[0]].count(R17_PHRASE) != 1:
        sys.exit("refusing: register anchors not unique")
    reg[i17[0]] = reg[i17[0]].replace(R17_PHRASE, R17_PHRASE + R17_ERRATUM)
    reg = reg[:i18[0]] + R19_BLOCK + reg[i18[0]:]
    open(REG, "w", encoding="utf-8", newline="").write("\n".join(reg))
    print("edits_r26: %d report substitutions, r17 erratum pointer, r19 block of %d lines" % (len(REPORT_EDITS), len(R19_BLOCK)))


if __name__ == "__main__":
    main()
