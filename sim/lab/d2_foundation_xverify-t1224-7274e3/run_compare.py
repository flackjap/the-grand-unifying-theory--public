#!/usr/bin/env python3
"""Determinism verifier: runs extraction and tally twice into scratch subdirs
and asserts byte-for-byte identity, writing run_compare.log.
"""

from __future__ import annotations

import argparse
import hashlib
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify two runs of extraction and tally are byte-identical")
    parser.add_argument("--report", type=Path, default=Path("publication/2026-12/TECHNICAL_REPORT.md"))
    parser.add_argument("--units", type=Path, required=True)
    parser.add_argument("--scratch-dir", type=Path, default=Path("data/lab/scratch/determinism"))
    parser.add_argument("--log-out", type=Path, required=True)
    args = parser.parse_args()

    script_dir = Path(__file__).resolve().parent
    extract_script = script_dir / "extract_units.py"
    tally_script = script_dir / "tally_verdicts.py"

    r1 = args.scratch_dir / "run1"
    r2 = args.scratch_dir / "run2"
    r1.mkdir(parents=True, exist_ok=True)
    r2.mkdir(parents=True, exist_ok=True)

    for out_dir in (r1, r2):
        subprocess.run(
            [sys.executable, "-IB", str(extract_script), "--report", str(args.report), "--out-dir", str(out_dir)],
            check=True,
            capture_output=True,
            text=True,
        )
        subprocess.run(
            [sys.executable, "-IB", str(tally_script), "--units", str(args.units), "--out", str(out_dir / "tally_check.log")],
            check=True,
            capture_output=True,
            text=True,
        )

    targets = [
        "extracted_units.tsv",
        "non_matching_lines.tsv",
        "subsection_summary.tsv",
        "tally_check.log",
    ]
    all_ok = True
    log_lines = [
        "# Byte-Identity Determinism Verification Log — t1224-7274e3",
        f"extract_script: {extract_script.relative_to(Path.cwd()).as_posix()}",
        f"tally_script: {tally_script.relative_to(Path.cwd()).as_posix()}",
        "",
        "## Two-Run Byte Comparison",
    ]
    for name in targets:
        p1 = r1 / name
        p2 = r2 / name
        b1 = p1.read_bytes()
        b2 = p2.read_bytes()
        h1 = sha256_file(p1)
        h2 = sha256_file(p2)
        same = (b1 == b2) and (h1 == h2)
        all_ok &= same
        log_lines.append(
            f"  {name}: bytes={len(b1)} sha256_run1={h1} sha256_run2={h2} match={'BYTE_IDENTICAL' if same else 'DIFFERS'}"
        )

    # Also compare run1 tally_check.log against committed data/lab/.../tally_check.log if present
    committed_tally = args.units.parent / "tally_check.log"
    if committed_tally.exists():
        hc = sha256_file(committed_tally)
        h1 = sha256_file(r1 / "tally_check.log")
        same_c = committed_tally.read_bytes() == (r1 / "tally_check.log").read_bytes()
        all_ok &= same_c
        log_lines.append(
            f"  committed_vs_run1_tally_check.log: sha256_committed={hc} sha256_run1={h1} match={'BYTE_IDENTICAL' if same_c else 'DIFFERS'}"
        )

    log_lines.append("")
    log_lines.append(f"determinism_status: {'PASS' if all_ok else 'FAIL'}")

    args.log_out.parent.mkdir(parents=True, exist_ok=True)
    args.log_out.write_text("\n".join(log_lines) + "\n", encoding="utf-8")

    print(f"RUN_COMPARE={'PASS' if all_ok else 'FAIL'}")
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
