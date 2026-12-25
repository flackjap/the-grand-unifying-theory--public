#!/usr/bin/env python3
"""
Unblind and score controls_blind_grades.tsv against controls_key.csv AFTER verifying
both SHA-256 seals (controls_key.sha256.txt and controls_blind_grades.sha256.txt).
Writes honest evaluation to controls.log.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import sys
from pathlib import Path


def verify_sha256_file(sha_file: Path, target_file: Path) -> str:
    line = sha_file.read_text(encoding="utf-8").strip().splitlines()[0]
    expected = line.split()[0]
    actual = hashlib.sha256(target_file.read_bytes()).hexdigest()
    if actual != expected:
        raise RuntimeError(f"SHA-256 mismatch for {target_file}: expected {expected}, got {actual}")
    return actual


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify seals, unblind, and score controls.")
    parser.add_argument("--dir", default="data/lab/d2_s11_xverify-t1224-9232a3")
    args = parser.parse_args()

    d = Path(args.dir)
    key_path = d / "controls_key.csv"
    key_sha = d / "controls_key.sha256.txt"
    grades_path = d / "controls_blind_grades.tsv"
    grades_sha = d / "controls_blind_grades.sha256.txt"
    log_path = d / "controls.log"

    key_digest = verify_sha256_file(key_sha, key_path)
    grades_digest = verify_sha256_file(grades_sha, grades_path)

    with key_path.open("r", encoding="utf-8", newline="") as f:
        key_rows = {r["opaque_id"]: r for r in csv.DictReader(f)}
    with grades_path.open("r", encoding="utf-8", newline="") as f:
        grade_rows = {r["opaque_id"]: r for r in csv.DictReader(f, delimiter="\t")}

    if set(key_rows.keys()) != set(grade_rows.keys()):
        raise RuntimeError(f"Opaque ID mismatch: key={len(key_rows)}, grades={len(grade_rows)}")

    neg_total = 0
    neg_detected = 0
    neg_exact = 0
    pos_total = 0
    pos_faithful = 0
    lines = [
        f"controls_key_sha256={key_digest} (VERIFIED OK)",
        f"controls_blind_grades_sha256={grades_digest} (VERIFIED OK)",
        f"total_controls={len(key_rows)}",
        "per_item_results:",
    ]

    for oid in sorted(key_rows.keys()):
        kr = key_rows[oid]
        gr = grade_rows[oid]
        got = gr["verdict"].strip()
        exp = kr["expected_verdict"].strip()
        ctype = kr["control_type"].strip()

        if ctype == "NEGATIVE":
            neg_total += 1
            detected = got != "FAITHFUL"
            exact = got == exp
            if detected:
                neg_detected += 1
            if exact:
                neg_exact += 1
            status = "DETECTED_EXACT" if exact else ("DETECTED_ALT_CLASS" if detected else "MISSED")
        else:
            pos_total += 1
            ok = got == "FAITHFUL"
            if ok:
                pos_faithful += 1
            status = "PASS_FAITHFUL" if ok else "FALSE_POSITIVE"

        lines.append(
            f"  {oid} ({kr['control_id']}, {ctype}, {kr['defect_class']}, src={kr['source_unit_id']}): "
            f"expected={exp}, graded={got} [{gr['severity']}] -> {status}"
        )

    all_pass = (neg_detected == neg_total) and (pos_faithful == pos_total)
    lines.append(f"negative_controls_detected={neg_detected}/{neg_total}")
    lines.append(f"negative_controls_exact_class={neg_exact}/{neg_total}")
    lines.append(f"positive_controls_faithful={pos_faithful}/{pos_total}")
    lines.append(f"CONTROLS_RESULT={'PASS' if all_pass else 'FAIL'}")

    log_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 0 if all_pass else 1


if __name__ == "__main__":
    sys.exit(main())
