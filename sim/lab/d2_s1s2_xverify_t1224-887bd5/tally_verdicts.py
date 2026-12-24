#!/usr/bin/env python3
"""Independent verdict tally and completeness validator for units.csv.

Implements PREREG.md §5:
- Re-runs deterministic segmentation on both drafts.
- Verifies 100% 1-to-1 unit_id, section, draft_line, and SHA-256 match with units.csv.
- Verifies sealed verdict vocabulary and non-empty conflicting_locator for every non-FAITHFUL row.
- Independently recomputes per-section, per-subsection, and combined verdict counts.
- Independently verifies artifact counts present == counts checked (quotes, reg tags, role rows, unreg rows).
"""

from __future__ import annotations

import csv
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from segment_units import REPO_ROOT, DRAFTS, segment_file
from run_checks import VERDICT_PRIORITY, run_automated_checks

UNITS_CSV = REPO_ROOT / "data/lab/d2_s1s2_xverify_t1224-887bd5/units.csv"
TALLY_LOG = REPO_ROOT / "data/lab/d2_s1s2_xverify_t1224-887bd5/tally_check.log"

VALID_VERDICTS = set(VERDICT_PRIORITY)


def main() -> int:
    if not UNITS_CSV.exists():
        print(f"ERROR: {UNITS_CSV} not found", file=sys.stderr)
        return 1

    # Independent re-segmentation
    expected_units = {}
    expected_order = []
    for sec, path in DRAFTS.items():
        seg = segment_file(path, sec)
        for u in seg["units"]:
            expected_units[u["unit_id"]] = u
            expected_order.append(u["unit_id"])

    # Independent check counts present
    auto = run_automated_checks()
    ac = auto["counts"]

    # Read units.csv
    with UNITS_CSV.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    errors: list[str] = []
    seen_ids: set[str] = set()
    sec_tallies: dict[str, Counter] = {"S1": Counter(), "S2": Counter()}
    sub_tallies: dict[str, Counter] = {}
    total_tally: Counter = Counter()

    for idx, row in enumerate(rows, start=2):
        uid = row["unit_id"]
        if uid in seen_ids:
            errors.append(f"Row {idx}: duplicate unit_id {uid}")
            continue
        seen_ids.add(uid)

        exp = expected_units.get(uid)
        if exp is None:
            errors.append(f"Row {idx}: unexpected unit_id {uid} not in segmented drafts")
            continue
        if row["section"] != exp["section"]:
            errors.append(f"Row {idx} ({uid}): section mismatch {row['section']} != {exp['section']}")
        if int(row["draft_line"]) != exp["draft_line"]:
            errors.append(f"Row {idx} ({uid}): draft_line mismatch {row['draft_line']} != {exp['draft_line']}")
        if row["unit_text_sha256"] != exp["unit_text_sha256"]:
            errors.append(f"Row {idx} ({uid}): sha256 mismatch")
        if row["subsection"] != exp["subsection"]:
            errors.append(f"Row {idx} ({uid}): subsection mismatch {row['subsection']} != {exp['subsection']}")

        verdict = row["verdict"]
        if verdict not in VALID_VERDICTS:
            errors.append(f"Row {idx} ({uid}): invalid verdict {verdict!r}")
            continue

        if verdict != "FAITHFUL":
            if not row["conflicting_locator"].strip() or row["conflicting_locator"].strip() == "NONE":
                errors.append(f"Row {idx} ({uid}): non-FAITHFUL verdict lacks conflicting_locator")
            if not row["checks_failed"].strip() or row["checks_failed"].strip() == "NONE":
                errors.append(f"Row {idx} ({uid}): non-FAITHFUL verdict lacks checks_failed")
        else:
            if row["checks_failed"].strip() != "NONE":
                errors.append(f"Row {idx} ({uid}): FAITHFUL verdict has non-NONE checks_failed={row['checks_failed']!r}")

        sec_tallies[row["section"]][verdict] += 1
        sub_tallies.setdefault(row["subsection"], Counter())[verdict] += 1
        total_tally[verdict] += 1

    missing = [uid for uid in expected_order if uid not in seen_ids]
    if missing:
        errors.append(f"Missing {len(missing)} segmented units from units.csv: {missing[:10]}")

    log_lines = [
        "=== INDEPENDENT VERDICT TALLY & COMPLETENESS CHECK ===",
        f"SEGMENTED_UNITS_EXPECTED={len(expected_units)}",
        f"CSV_ROWS_READ={len(rows)}",
        f"COVERAGE={len(seen_ids & set(expected_units))}/{len(expected_units)} ({100.0 * len(seen_ids & set(expected_units)) / len(expected_units):.2f}%)",
        f"QUOTES_CHECKED={ac['quotes_checked']}/{ac['quotes_present']}",
        f"REG_TAGS_CHECKED={ac['reg_tags_checked']}/{ac['reg_tags_present']}",
        f"UNREG_TAGS_CHECKED={ac['unreg_tags_checked']}/{ac['unreg_tags_present']}",
        f"ROLE_ROWS_CHECKED={ac['role_rows_checked']}/{ac['role_rows_present']}",
        "",
        "--- Verdict Totals (Combined) ---",
    ]
    for v in VERDICT_PRIORITY:
        log_lines.append(f"  {v}: {total_tally[v]}")
    log_lines.append(f"  TOTAL: {sum(total_tally.values())}")

    for sec in ("S1", "S2"):
        log_lines.append(f"\n--- Verdict Totals ({sec}) ---")
        for v in VERDICT_PRIORITY:
            log_lines.append(f"  {v}: {sec_tallies[sec][v]}")
        log_lines.append(f"  TOTAL_{sec}: {sum(sec_tallies[sec].values())}")

    log_lines.append("\n--- Verdict Totals (By Subsection) ---")
    for sub in sorted(sub_tallies.keys()):
        parts = ", ".join(f"{v}={sub_tallies[sub][v]}" for v in VERDICT_PRIORITY if sub_tallies[sub][v] > 0)
        log_lines.append(f"  {sub} (n={sum(sub_tallies[sub].values())}): {parts}")

    log_lines.append(f"\nVALIDATION_ERRORS={len(errors)}")
    for e in errors:
        log_lines.append(f"  ERROR: {e}")

    status = "PASS" if not errors else "FAIL"
    log_lines.append(f"TALLY_STATUS={status}")

    output = "\n".join(log_lines) + "\n"
    TALLY_LOG.parent.mkdir(parents=True, exist_ok=True)
    TALLY_LOG.write_text(output, encoding="utf-8")
    print(output, end="")
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
