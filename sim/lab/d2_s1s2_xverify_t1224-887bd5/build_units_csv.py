#!/usr/bin/env python3
"""Generate the adjudicated per-unit verdict table data/lab/d2_s1s2_xverify_t1224-887bd5/units.csv.

Combines deterministic segmentation (segment_units.py) and automated check metadata
(run_checks.py) with the auditor's sealed per-unit adjudications.
"""

from __future__ import annotations

import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from segment_units import REPO_ROOT, DRAFTS, segment_file
from run_checks import run_automated_checks

OUT_CSV = REPO_ROOT / "data/lab/d2_s1s2_xverify_t1224-887bd5/units.csv"

# Explicit per-unit adjudications for all non-FAITHFUL units (blind to author REPORT.md and review records).
# Every unit not listed here passed all applicable checks (C1-C7) and received verdict FAITHFUL.
ADJUDICATIONS: dict[str, dict[str, str]] = {
    # --- Section 1 ---
    "S1-L42": {
        "checks_failed": "C1-QUOTE-LOC",
        "verdict": "LOCATOR-OR-QUOTE-DEFECT",
        "conflicting_locator": "publication/2026-12/TECHNICAL_REPORT.md:44 (blank; quote at :45)",
        "notes": "Stale +1 TR locator after D2 r27 header line insertion (2026-12-23); quote verbatim at :45; reg tag B4S-42 valid.",
    },
    "S1-L43": {
        "checks_failed": "C1-QUOTE-LOC",
        "verdict": "LOCATOR-OR-QUOTE-DEFECT",
        "conflicting_locator": "publication/2026-12/TECHNICAL_REPORT.md:74 (table separator; quote at :75)",
        "notes": "Stale +1 TR locator after D2 r27; quote verbatim at :75; reg tag B1-14 valid.",
    },
    "S1-L44": {
        "checks_failed": "C1-QUOTE-LOC",
        "verdict": "LOCATOR-OR-QUOTE-DEFECT",
        "conflicting_locator": "publication/2026-12/TECHNICAL_REPORT.md:75 (X0 row; quote at :76)",
        "notes": "Stale +1 TR locator after D2 r27; quote verbatim at :76; reg tags B1-01 and B2-01 valid.",
    },
    "S1-L45": {
        "checks_failed": "C1-QUOTE-LOC",
        "verdict": "LOCATOR-OR-QUOTE-DEFECT",
        "conflicting_locator": "publication/2026-12/TECHNICAL_REPORT.md:76 (X1 row; quote at :77)",
        "notes": "Stale +1 TR locator after D2 r27; quote verbatim at :77; reg tag B4S-27 valid.",
    },
    "S1-L46": {
        "checks_failed": "C1-QUOTE-LOC",
        "verdict": "LOCATOR-OR-QUOTE-DEFECT",
        "conflicting_locator": "publication/2026-12/TECHNICAL_REPORT.md:77-79 (shifted +1; quotes at :78-80)",
        "notes": "All three TR locators (:77, :78, :79) stale +1 after D2 r27; quotes verbatim at :78, :79, :80; reg tags B2-02, B4S-01, B1-04 valid.",
    },
    "S1-L47": {
        "checks_failed": "C1-QUOTE-LOC",
        "verdict": "LOCATOR-OR-QUOTE-DEFECT",
        "conflicting_locator": "publication/2026-12/TECHNICAL_REPORT.md:80 (X3 dynamical row; quote at :81)",
        "notes": "Stale +1 TR locator after D2 r27; quote verbatim at :81; reg tags B1-17 and B2-26 valid.",
    },
    "S1-L48": {
        "checks_failed": "C1-QUOTE-LOC",
        "verdict": "LOCATOR-OR-QUOTE-DEFECT",
        "conflicting_locator": "publication/2026-12/TECHNICAL_REPORT.md:81 (X4 row; quote at :82)",
        "notes": "Stale +1 TR locator after D2 r27; quote verbatim at :82.",
    },
    "S1-L49": {
        "checks_failed": "C1-QUOTE-LOC",
        "verdict": "LOCATOR-OR-QUOTE-DEFECT",
        "conflicting_locator": "publication/2026-12/TECHNICAL_REPORT.md:83 (blank; quote at :84)",
        "notes": "Stale +1 TR locator after D2 r27; quote verbatim at :84; reg tag B4S-13 valid.",
    },
    "S1-L52": {
        "checks_failed": "C7-SUBSTANCE",
        "verdict": "AMBIGUOUS",
        "conflicting_locator": "docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md:177; publication/2026-12/TECHNICAL_REPORT.md:27,1138",
        "notes": "Post-colon list borrows v1.0 §12.1 wording and omits neutrality standard §5 row 2 (Regular discrete microscopic structures & local Hamiltonians); does not distinguish drafted TR sections from undrafted Outline §5 (J1.1/Track A).",
    },
    "S1-L63": {
        "checks_failed": "C7-SUBSTANCE",
        "verdict": "AMBIGUOUS",
        "conflicting_locator": "data/lab/d2_report/section1-t1222-d40302/SHA256SUMS.txt:4-5 vs live TECHNICAL_REPORT.md and POPULAR_SCIENCE_ARTICLE.md",
        "notes": "Prose says 'in the current technical report and article', whereas the pinned SHA-256 values in SHA256SUMS.txt (5ce6df7b..., e16d654b...) are from 2026-12-22 and differ from the live 2026-12-24 files (679336d0..., 13eb381e...); scope tag properly pins SHA256SUMS.txt.",
    },
    "S1-L82": {
        "checks_failed": "C1-QUOTE-LOC",
        "verdict": "LOCATOR-OR-QUOTE-DEFECT",
        "conflicting_locator": "publication/2026-12/TECHNICAL_REPORT.md:44 (blank; statement at :45)",
        "notes": "Unregistered table row U1-8 Basis cell cites stale 'TR line 44' (now line 45 after D2 r27).",
    },
    "S1-L83": {
        "checks_failed": "C1-QUOTE-LOC",
        "verdict": "LOCATOR-OR-QUOTE-DEFECT",
        "conflicting_locator": "publication/2026-12/TECHNICAL_REPORT.md:74-83 (shifted +1; §3.3 rows and result line at :75-84)",
        "notes": "Unregistered table row U1-9 Basis cell cites stale 'TR §3.3, lines 74-83' (now lines 75-84 after D2 r27).",
    },
    # --- Section 2 ---
    "S2-L09": {
        "checks_failed": "C6-XREF;C7-SUBSTANCE",
        "verdict": "AMBIGUOUS",
        "conflicting_locator": "research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md:55; publication/2026-12/TECHNICAL_REPORT.md:59,544-547",
        "notes": "CL4 definition enumerates B1, B2, B4s, B4k, B6c and B6d, omitting C1a although §2.5 (S2-L55) includes §4.17 (C1a) under CL4; also groups RK4/Dormand-Prince shooting solvers (B1, B2) under 'finite-difference'.",
    },
    "S2-L54": {
        "checks_failed": "C7-SUBSTANCE",
        "verdict": "AMBIGUOUS",
        "conflicting_locator": "publication/2026-12/CLAIMS_REGISTER.md:702; publication/2026-12/TECHNICAL_REPORT.md:377",
        "notes": "Compresses B6D-19 ('Neither condition is presented as the correct one, and none is selected') and TR §4.2 ('neither is designated the correct one') to 'neither is the correct one'.",
    },
    "S2-L62": {
        "checks_failed": "C4-ROLE",
        "verdict": "ROLE-MISCLASSIFIED",
        "conflicting_locator": "publication/2026-12/TECHNICAL_REPORT.md:601,603; docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md:14",
        "notes": "Bundles finite windows and fixed point counts under Role(s) IMPOSED + INHERITED only, omitting COMPUTATIONAL contrary to TR §6.1 (:601 IMPOSED/COMPUTATIONAL; :603 COMPUTATIONAL) and neutrality standard N2.",
    },
    "S2-L69": {
        "checks_failed": "C1-QUOTE-LOC",
        "verdict": "LOCATOR-OR-QUOTE-DEFECT",
        "conflicting_locator": "publication/2026-12/TECHNICAL_REPORT.md:376 (actual :377); publication/2026-12/CLAIMS_REGISTER.md:678 (actual :713)",
        "notes": "Stale locators (+1 in TR after D2 r27, +35 in CLAIMS_REGISTER.md after D1 r19/r20); quoted excerpts verbatim at actual lines; reg tag B6D-30 valid.",
    },
    "S2-L70": {
        "checks_failed": "C1-QUOTE-LOC",
        "verdict": "LOCATOR-OR-QUOTE-DEFECT",
        "conflicting_locator": "publication/2026-12/TECHNICAL_REPORT.md:374 (actual :375); publication/2026-12/CLAIMS_REGISTER.md:677 (actual :712)",
        "notes": "Stale locators (+1 in TR, +35 in CLAIMS_REGISTER.md); quoted excerpts verbatim at actual lines; reg tag B6D-29 valid.",
    },
    "S2-L71": {
        "checks_failed": "C1-QUOTE-LOC",
        "verdict": "LOCATOR-OR-QUOTE-DEFECT",
        "conflicting_locator": "publication/2026-12/TECHNICAL_REPORT.md:375 (actual :376); publication/2026-12/CLAIMS_REGISTER.md:677 (actual :712)",
        "notes": "Stale locators (+1 in TR, +35 in CLAIMS_REGISTER.md); quoted excerpts verbatim at actual lines; reg tag B6D-29 valid.",
    },
    "S2-L73": {
        "checks_failed": "C1-QUOTE-LOC",
        "verdict": "LOCATOR-OR-QUOTE-DEFECT",
        "conflicting_locator": "publication/2026-12/TECHNICAL_REPORT.md:368,376 (actual :369,377); publication/2026-12/CLAIMS_REGISTER.md:670,673,675,528 (actual :705,708,710,563)",
        "notes": "Six stale locators (+1 in TR, +35 in CLAIMS_REGISTER.md); quoted excerpts verbatim at actual lines; reg tags B6D-22 and B6D-25 valid.",
    },
    "S2-L74": {
        "checks_failed": "C1-QUOTE-LOC",
        "verdict": "LOCATOR-OR-QUOTE-DEFECT",
        "conflicting_locator": "publication/2026-12/TECHNICAL_REPORT.md:65 (actual :66)",
        "notes": "Stale +1 TR locator (:65 is Other numerical choices, quote at :66); neutrality standard :100 still exact.",
    },
    "S2-L75": {
        "checks_failed": "C1-QUOTE-LOC",
        "verdict": "LOCATOR-OR-QUOTE-DEFECT",
        "conflicting_locator": "publication/2026-12/TECHNICAL_REPORT.md:600 (actual :601); publication/2026-12/CLAIMS_REGISTER.md:702 (actual :737)",
        "notes": "Stale locators (+1 in TR, +35 in CLAIMS_REGISTER.md); neutrality standard :132 still exact; reg tag E2S-09 valid.",
    },
}


def main() -> int:
    auto = run_automated_checks()
    rows = []

    for sec in ("S1", "S2"):
        seg = segment_file(DRAFTS[sec], sec)
        auto_by_id = {u["unit_id"]: u for u in auto["sections"][sec]["units"]}
        for u in seg["units"]:
            uid = u["unit_id"]
            au = auto_by_id[uid]
            checks_applied = list(au["checks_applied"])
            # Also ensure C1-QUOTE-LOC is marked on §1.7 rows that cite explicit line numbers
            if u["unit_type"] == "unreg_row" and "line" in u["text"]:
                if "C1-QUOTE-LOC" not in checks_applied:
                    checks_applied.append("C1-QUOTE-LOC")
            checks_applied_str = ";".join(sorted(set(checks_applied)))

            adj = ADJUDICATIONS.get(uid)
            if adj is not None:
                checks_failed = adj["checks_failed"]
                verdict = adj["verdict"]
                conflicting_locator = adj["conflicting_locator"]
                notes = adj["notes"]
            else:
                # Safety invariant: automated harness must not disagree with FAITHFUL
                if au["auto_verdict"] != "FAITHFUL":
                    raise RuntimeError(
                        f"Invariant violation: {uid} marked FAITHFUL but automated check flagged {au['auto_verdict']}: {au['failures']}"
                    )
                checks_failed = "NONE"
                verdict = "FAITHFUL"
                conflicting_locator = "NONE"
                notes = "All applicable checks pass against live primary sources and register."

            rows.append(
                {
                    "unit_id": uid,
                    "section": sec,
                    "subsection": u["subsection"],
                    "draft_line": u["draft_line"],
                    "unit_type": u["unit_type"],
                    "unit_text_sha256": u["unit_text_sha256"],
                    "checks_applied": checks_applied_str,
                    "checks_failed": checks_failed,
                    "verdict": verdict,
                    "conflicting_locator": conflicting_locator,
                    "notes": notes,
                }
            )

    OUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = [
        "unit_id",
        "section",
        "subsection",
        "draft_line",
        "unit_type",
        "unit_text_sha256",
        "checks_applied",
        "checks_failed",
        "verdict",
        "conflicting_locator",
        "notes",
    ]
    with OUT_CSV.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)

    print(f"Wrote {len(rows)} rows to {OUT_CSV.relative_to(REPO_ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
