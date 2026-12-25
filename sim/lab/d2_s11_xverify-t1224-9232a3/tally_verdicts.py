#!/usr/bin/env python3
"""
Independent verifier and tally script for Section 11 audit (task t1224-9232a3).

Re-extracts units from TECHNICAL_REPORT.md using extract_units.py, validates 1-to-1
correspondence with units.csv and primary_trace.csv (count, order, subsection, line,
SHA-256), validates closed verdict/severity vocabularies and locator rules, and
recomputes all verdict and severity totals independently.
"""

from __future__ import annotations

import argparse
import collections
import csv
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_units import extract_units_from_lines  # noqa: E402

CLOSED_VERDICTS = {
    "FAITHFUL",
    "TAG-MISMATCH",
    "LOCATOR-DRIFT",
    "STALE-OPEN",
    "OVERSTATED",
    "MISSING-PREMISE",
    "AMBIGUOUS",
}
CLOSED_SEVERITIES = {"critical", "major", "minor", "none"}
DATE_OR_TASK_RE = re.compile(r"(?:2026-\d{2}-\d{2}|t\d{4}-[0-9a-f]{6})")


def main() -> int:
    parser = argparse.ArgumentParser(description="Independently validate and tally units.csv.")
    parser.add_argument("--report", default="publication/2026-12/TECHNICAL_REPORT.md")
    parser.add_argument("--units-csv", required=True)
    parser.add_argument("--trace-csv", required=True)
    parser.add_argument("--out-log", required=True)
    args = parser.parse_args()

    raw_lines = [ln.rstrip("\r\n") for ln in Path(args.report).read_text(encoding="utf-8").splitlines()]
    extracted, _, _ = extract_units_from_lines(raw_lines)

    with Path(args.units_csv).open("r", encoding="utf-8", newline="") as f:
        unit_rows = list(csv.DictReader(f))
    with Path(args.trace_csv).open("r", encoding="utf-8", newline="") as f:
        trace_rows = list(csv.DictReader(f))

    errors = []

    if len(unit_rows) != len(extracted):
        errors.append(f"Row count mismatch: units.csv has {len(unit_rows)}, extractor has {len(extracted)}")
    if len(trace_rows) != len(extracted):
        errors.append(f"Trace row count mismatch: primary_trace.csv has {len(trace_rows)}, extractor has {len(extracted)}")

    seen_ids = set()
    for ex, ur, tr in zip(extracted, unit_rows, trace_rows):
        uid = str(ex["unit_id"])
        if ur["unit_id"] in seen_ids:
            errors.append(f"Duplicate unit_id in units.csv: {ur['unit_id']}")
        seen_ids.add(ur["unit_id"])

        for key in ("unit_id", "subsection", "unit_type", "unit_text_sha256"):
            if str(ex[key]) != str(ur[key]):
                errors.append(f"{uid}: mismatch in {key} (extracted={ex[key]} vs csv={ur[key]})")
        for key in ("start_line", "end_line"):
            if int(ex[key]) != int(ur[key]):
                errors.append(f"{uid}: mismatch in {key} (extracted={ex[key]} vs csv={ur[key]})")

        if tr["unit_id"] != ur["unit_id"] or tr["verdict"] != ur["verdict"] or tr["severity"] != ur["severity"]:
            errors.append(f"{uid}: primary_trace.csv disagrees with units.csv")
        if not tr["primary_sources"].strip() or tr["primary_sources"].strip() == "NONE":
            errors.append(f"{uid}: missing primary_sources in primary_trace.csv")

        v = ur["verdict"]
        sev = ur["severity"]
        loc = ur["supporting_locator"].strip()
        if v not in CLOSED_VERDICTS:
            errors.append(f"{uid}: invalid verdict '{v}'")
        if sev not in CLOSED_SEVERITIES:
            errors.append(f"{uid}: invalid severity '{sev}'")
        if v == "FAITHFUL":
            if sev != "none":
                errors.append(f"{uid}: FAITHFUL must have severity=none, got '{sev}'")
        else:
            if sev == "none":
                errors.append(f"{uid}: non-FAITHFUL '{v}' must have critical/major/minor severity")
            if not loc:
                errors.append(f"{uid}: non-FAITHFUL '{v}' missing supporting_locator")
            if v == "STALE-OPEN" and not DATE_OR_TASK_RE.search(loc + " " + ur["rationale"]):
                errors.append(f"{uid}: STALE-OPEN must name later record date or task id")

    verdict_counts = collections.Counter(r["verdict"] for r in unit_rows)
    sev_counts = collections.Counter(r["severity"] for r in unit_rows if r["verdict"] != "FAITHFUL")
    sub_counts = collections.defaultdict(collections.Counter)
    for r in unit_rows:
        sub_counts[r["subsection"]][r["verdict"]] += 1

    lines = [
        f"extracted_units={len(extracted)}",
        f"units_csv_rows={len(unit_rows)}",
        f"primary_trace_rows={len(trace_rows)}",
        f"validation_errors={len(errors)}",
    ]
    for e in errors:
        lines.append(f"  ERROR: {e}")

    lines.append("verdict_totals:")
    for v in ["FAITHFUL", "OVERSTATED", "STALE-OPEN", "TAG-MISMATCH", "MISSING-PREMISE", "LOCATOR-DRIFT", "AMBIGUOUS"]:
        lines.append(f"  {v}={verdict_counts.get(v, 0)}")
    non_faithful = sum(c for v, c in verdict_counts.items() if v != "FAITHFUL")
    lines.append(f"  NON_FAITHFUL_TOTAL={non_faithful}")

    lines.append("non_faithful_severity_totals:")
    for s in ["critical", "major", "minor"]:
        lines.append(f"  {s}={sev_counts.get(s, 0)}")

    lines.append("per_subsection_totals:")
    for sub in sorted(sub_counts.keys()):
        parts = ", ".join(f"{k}:{v}" for k, v in sorted(sub_counts[sub].items()))
        lines.append(f"  {sub}: total={sum(sub_counts[sub].values())} ({parts})")

    lines.append("non_faithful_units:")
    for r in unit_rows:
        if r["verdict"] != "FAITHFUL":
            lines.append(
                f"  {r['unit_id']} (§{r['subsection']}, L{r['start_line']}): "
                f"{r['verdict']} [{r['severity']}] (sec={r['secondary_flags']}) | {r['supporting_locator']}"
            )

    lines.append(f"TALLY_RESULT={'PASS' if not errors else 'FAIL'}")

    out_path = Path(args.out_log)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
