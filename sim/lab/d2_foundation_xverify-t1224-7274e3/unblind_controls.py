#!/usr/bin/env python3
"""Unblind semi-blind grading results against sealed controls_key.csv.

1. Verifies controls_key.csv SHA-256 against controls_key.sha256.txt (fail-closed).
2. Projects ORIGINAL items (in U001..U098 order) to units.csv and primary_trace.csv.
3. Evaluates all CONTROL items into controls.log (reporting every control honestly,
   including any miss where a control received FAITHFUL).
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import sys
from collections import Counter
from pathlib import Path

sys.dont_write_bytecode = True

CLOSED_VERDICTS = {
    "FAITHFUL",
    "TAG-MISMATCH",
    "OVERREACH-N3",
    "UNSUPPORTED",
    "MISSING-PREMISE",
    "STALE-OR-SUPERSEDED",
    "LOCATOR-OR-QUOTE-DEFECT",
    "AMBIGUOUS",
}


def verify_key_hash(key_path: Path, sha_path: Path) -> str:
    expected_line = sha_path.read_text(encoding="utf-8").strip()
    expected_hash = expected_line.split()[0]
    actual_hash = hashlib.sha256(key_path.read_bytes()).hexdigest()
    if actual_hash != expected_hash:
        raise RuntimeError(f"controls_key.csv SHA-256 mismatch: expected {expected_hash}, got {actual_hash}")
    return actual_hash


def main() -> int:
    parser = argparse.ArgumentParser(description="Unblind semi-blind grades and score negative controls")
    parser.add_argument("--extracted", type=Path, required=True)
    parser.add_argument("--key", type=Path, required=True)
    parser.add_argument("--key-sha", type=Path, required=True)
    parser.add_argument("--grades", type=Path, required=True)
    parser.add_argument("--units-out", type=Path, required=True)
    parser.add_argument("--trace-out", type=Path, required=True)
    parser.add_argument("--controls-log", type=Path, required=True)
    args = parser.parse_args()

    key_hash = verify_key_hash(args.key, args.key_sha)

    with args.extracted.open("r", encoding="utf-8", newline="") as f:
        extracted_map = {r["unit_id"]: r for r in csv.DictReader(f, delimiter="\t")}

    with args.key.open("r", encoding="utf-8", newline="") as f:
        key_rows = list(csv.DictReader(f))

    with args.grades.open("r", encoding="utf-8", newline="") as f:
        grades_map = {r["opaque_id"]: r for r in csv.DictReader(f, delimiter="\t")}

    if set(grades_map.keys()) != {r["opaque_id"] for r in key_rows}:
        raise RuntimeError("Opaque ID mismatch between controls_key.csv and blind_grades.tsv")

    originals: list[dict[str, str]] = []
    traces: list[dict[str, str]] = []
    controls_scored: list[dict[str, str]] = []

    for kr in key_rows:
        oid = kr["opaque_id"]
        gr = grades_map[oid]
        verdict = gr["verdict"]
        if verdict not in CLOSED_VERDICTS:
            raise RuntimeError(f"Invalid verdict {verdict!r} for {oid}")

        if kr["origin"] == "ORIGINAL":
            uid = kr["source_unit_id"]
            ex = extracted_map[uid]
            originals.append(
                {
                    "unit_id": uid,
                    "subsection": ex["subsection"],
                    "report_line": ex["line_no"],
                    "unit_type": ex["unit_type"],
                    "reg_tag_count": ex["reg_tag_count"],
                    "reg_tags": ex["reg_tags"],
                    "verdict": verdict,
                    "secondary_flags": gr["secondary_flags"],
                    "od_dependencies": gr["od_dependencies"],
                    "rationale": gr["rationale"],
                    "proposed_wording": gr["proposed_wording"],
                }
            )
            traces.append(
                {
                    "unit_id": uid,
                    "subsection": ex["subsection"],
                    "report_line": ex["line_no"],
                    "reg_tags_present": ex["reg_tags"],
                    "reg_rows_consulted": gr["reg_rows_consulted"],
                    "dated_notes_consulted": gr["dated_notes_consulted"],
                    "later_entries_checked": gr["later_entries_checked"],
                    "primary_sources": gr["primary_sources"],
                    "od_dependencies": gr["od_dependencies"],
                    "verdict": verdict,
                }
            )
        elif kr["origin"] == "CONTROL":
            detected = verdict != "FAITHFUL"
            controls_scored.append(
                {
                    "opaque_id": oid,
                    "source_unit_id": kr["source_unit_id"],
                    "subsection": kr["subsection"],
                    "mutation_class": kr["mutation_class"],
                    "expected_primary_verdict": kr["expected_primary_verdict"],
                    "assigned_verdict": verdict,
                    "secondary_flags": gr["secondary_flags"],
                    "detected_non_faithful": "PASS" if detected else "FAIL_MISSED_CONTROL",
                    "exact_class_match": "YES" if verdict == kr["expected_primary_verdict"] else "NO",
                    "mutation_desc": kr["mutation_desc"],
                }
            )
        else:
            raise RuntimeError(f"Unknown origin {kr['origin']!r}")

    originals.sort(key=lambda r: r["unit_id"])
    traces.sort(key=lambda r: r["unit_id"])
    controls_scored.sort(key=lambda r: (r["mutation_class"], r["opaque_id"]))

    args.units_out.parent.mkdir(parents=True, exist_ok=True)
    with args.units_out.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "unit_id",
                "subsection",
                "report_line",
                "unit_type",
                "reg_tag_count",
                "reg_tags",
                "verdict",
                "secondary_flags",
                "od_dependencies",
                "rationale",
                "proposed_wording",
            ],
            lineterminator="\n",
        )
        writer.writeheader()
        writer.writerows(originals)

    args.trace_out.parent.mkdir(parents=True, exist_ok=True)
    with args.trace_out.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "unit_id",
                "subsection",
                "report_line",
                "reg_tags_present",
                "reg_rows_consulted",
                "dated_notes_consulted",
                "later_entries_checked",
                "primary_sources",
                "od_dependencies",
                "verdict",
            ],
            lineterminator="\n",
        )
        writer.writeheader()
        writer.writerows(traces)

    n_total = len(controls_scored)
    n_pass = sum(1 for c in controls_scored if c["detected_non_faithful"] == "PASS")
    n_fail = n_total - n_pass
    n_exact = sum(1 for c in controls_scored if c["exact_class_match"] == "YES")

    log_lines = [
        "# Semi-Blind Negative Controls Verification Log — t1224-7274e3",
        f"controls_key_sha256_verified: {key_hash} (MATCH)",
        f"total_controls: {n_total}",
        f"detected_non_faithful: {n_pass}/{n_total}",
        f"missed_controls_graded_faithful: {n_fail}",
        f"exact_expected_verdict_matches: {n_exact}/{n_total}",
        f"overall_control_status: {'PASS' if n_fail == 0 else 'CONTROL_FAILURE'}",
        "",
        "## Per-Class Summary",
    ]
    by_class = Counter(c["mutation_class"] for c in controls_scored)
    pass_by_class = Counter(c["mutation_class"] for c in controls_scored if c["detected_non_faithful"] == "PASS")
    for cls in sorted(by_class):
        log_lines.append(f"  {cls}: {pass_by_class[cls]}/{by_class[cls]} detected non-FAITHFUL")

    log_lines.append("")
    log_lines.append("## Detailed Control Results")
    for c in controls_scored:
        log_lines.append(
            f"  {c['opaque_id']} | src={c['source_unit_id']} (§{c['subsection']}) | class={c['mutation_class']} | "
            f"expected={c['expected_primary_verdict']} | assigned={c['assigned_verdict']} (sec={c['secondary_flags']}) | "
            f"result={c['detected_non_faithful']} | desc={c['mutation_desc']}"
        )

    args.controls_log.parent.mkdir(parents=True, exist_ok=True)
    args.controls_log.write_text("\n".join(log_lines) + "\n", encoding="utf-8")

    print(f"UNBLIND_OK originals={len(originals)} controls={n_pass}/{n_total} exact={n_exact}/{n_total} missed={n_fail}")
    return 0 if n_fail == 0 else 2


if __name__ == "__main__":
    raise SystemExit(main())
