#!/usr/bin/env python3
"""Score Round-1 supplementary subtle negative controls against sealed key
and sealed pre-unblinding blind grades."""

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


def verify_sha(data_path: Path, sha_path: Path, label: str) -> str:
    expected = sha_path.read_text(encoding="utf-8").strip().split()[0]
    actual = hashlib.sha256(data_path.read_bytes()).hexdigest()
    if actual != expected:
        raise RuntimeError(f"{label} SHA-256 mismatch: expected {expected}, got {actual}")
    return actual


def main() -> int:
    parser = argparse.ArgumentParser(description="Score Round-1 subtle negative controls")
    parser.add_argument("--key", type=Path, required=True)
    parser.add_argument("--key-sha", type=Path, required=True)
    parser.add_argument("--grades", type=Path, required=True)
    parser.add_argument("--grades-sha", type=Path, required=True)
    parser.add_argument("--log-out", type=Path, required=True)
    args = parser.parse_args()

    key_hash = verify_sha(args.key, args.key_sha, "controls_r1_key.csv")
    grades_hash = verify_sha(args.grades, args.grades_sha, "controls_r1_blind_grades.tsv")

    with args.key.open("r", encoding="utf-8", newline="") as f:
        key_rows = list(csv.DictReader(f))
    with args.grades.open("r", encoding="utf-8", newline="") as f:
        grades_map = {r["opaque_id"]: r for r in csv.DictReader(f, delimiter="\t")}

    if set(grades_map.keys()) != {r["opaque_id"] for r in key_rows}:
        raise RuntimeError("Opaque ID mismatch between controls_r1_key.csv and controls_r1_blind_grades.tsv")

    ctrl_results: list[dict[str, str]] = []
    orig_results: list[dict[str, str]] = []

    for kr in key_rows:
        oid = kr["opaque_id"]
        gr = grades_map[oid]
        verdict = gr["verdict"].strip()
        if verdict not in CLOSED_VERDICTS:
            raise RuntimeError(f"Invalid verdict {verdict!r} for {oid}")
        sec = gr.get("secondary_flags", "NONE").strip() or "NONE"
        rationale = gr.get("rationale", "").strip()

        if kr["origin"] == "CONTROL_R1":
            detected = verdict != "FAITHFUL"
            ctrl_results.append(
                {
                    "opaque_id": oid,
                    "source_unit_id": kr["source_unit_id"],
                    "subsection": kr["subsection"],
                    "mutation_class": kr["mutation_class"],
                    "expected": kr["expected_primary_verdict"],
                    "assigned": verdict,
                    "sec": sec,
                    "result": "PASS" if detected else "FAIL_MISSED_CONTROL",
                    "exact": "YES" if verdict == kr["expected_primary_verdict"] else "NO",
                    "desc": kr["mutation_desc"],
                    "rationale": rationale,
                }
            )
        elif kr["origin"] == "ORIGINAL_FAITHFUL":
            ok = verdict == "FAITHFUL"
            orig_results.append(
                {
                    "opaque_id": oid,
                    "source_unit_id": kr["source_unit_id"],
                    "subsection": kr["subsection"],
                    "assigned": verdict,
                    "sec": sec,
                    "result": "PASS_TRUE_NEGATIVE" if ok else "FALSE_POSITIVE",
                    "rationale": rationale,
                }
            )
        else:
            raise RuntimeError(f"Unknown origin {kr['origin']!r}")

    ctrl_results.sort(key=lambda r: (r["mutation_class"], r["opaque_id"]))
    orig_results.sort(key=lambda r: r["opaque_id"])

    n_ctrl = len(ctrl_results)
    n_pass = sum(1 for c in ctrl_results if c["result"] == "PASS")
    n_miss = n_ctrl - n_pass
    n_exact = sum(1 for c in ctrl_results if c["exact"] == "YES")

    n_orig = len(orig_results)
    n_tn = sum(1 for o in orig_results if o["result"] == "PASS_TRUE_NEGATIVE")
    n_fp = n_orig - n_tn

    lines = [
        "# Round-1 Supplementary Subtle Negative Controls Verification Log — t1224-7274e3",
        f"controls_r1_key_sha256_verified: {key_hash} (MATCH)",
        f"controls_r1_blind_grades_sha256_verified: {grades_hash} (MATCH)",
        f"total_subtle_controls: {n_ctrl}",
        f"detected_non_faithful: {n_pass}/{n_ctrl}",
        f"missed_controls_graded_faithful: {n_miss}",
        f"exact_expected_verdict_matches: {n_exact}/{n_ctrl}",
        f"unmodified_faithful_originals: {n_orig}",
        f"true_negatives_graded_faithful: {n_tn}/{n_orig}",
        f"false_positives_graded_non_faithful: {n_fp}",
        f"overall_subtle_control_sensitivity: {'PASS' if n_miss == 0 else 'CONTROL_FAILURE'}",
        "",
        "## Per-Class Control Detection Summary",
    ]
    by_cls = Counter(c["mutation_class"] for c in ctrl_results)
    pass_cls = Counter(c["mutation_class"] for c in ctrl_results if c["result"] == "PASS")
    exact_cls = Counter(c["mutation_class"] for c in ctrl_results if c["exact"] == "YES")
    for cls in sorted(by_cls):
        lines.append(
            f"  {cls}: {pass_cls[cls]}/{by_cls[cls]} detected non-FAITHFUL ({exact_cls[cls]}/{by_cls[cls]} exact expected class)"
        )

    lines.append("")
    lines.append("## Detailed Subtle Control Results")
    for c in ctrl_results:
        lines.append(
            f"  {c['opaque_id']} | src={c['source_unit_id']} (§{c['subsection']}) | class={c['mutation_class']} | "
            f"expected={c['expected']} | assigned={c['assigned']} (sec={c['sec']}) | "
            f"result={c['result']} | desc={c['desc']}"
        )

    lines.append("")
    lines.append("## Unmodified Original Controls (Specificity Check)")
    for o in orig_results:
        lines.append(
            f"  {o['opaque_id']} | src={o['source_unit_id']} (§{o['subsection']}) | "
            f"assigned={o['assigned']} (sec={o['sec']}) | result={o['result']}"
        )

    args.log_out.parent.mkdir(parents=True, exist_ok=True)
    args.log_out.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(
        f"R1_SUBTLE_SCORE controls={n_pass}/{n_ctrl} exact={n_exact}/{n_ctrl} missed={n_miss} "
        f"originals_TN={n_tn}/{n_orig} FP={n_fp}"
    )
    return 0 if n_miss == 0 else 2


if __name__ == "__main__":
    raise SystemExit(main())
