#!/usr/bin/env python3
"""
Verify byte-identical reproducibility of two independent runs of extract_units.py
and tally_verdicts.py (writing intermediate outputs in $LAB_SCRATCH) and record
SHA-256 digests and byte-equality status to run_compare.log.
"""

from __future__ import annotations

import argparse
import hashlib
import os
import subprocess
import sys
from pathlib import Path


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description="Compare two runs of extract_units.py and tally_verdicts.py.")
    parser.add_argument("--report", default="publication/2026-12/TECHNICAL_REPORT.md")
    parser.add_argument("--units-csv", default="data/lab/d2_s11_xverify-t1224-9232a3/units.csv")
    parser.add_argument("--trace-csv", default="data/lab/d2_s11_xverify-t1224-9232a3/primary_trace.csv")
    parser.add_argument("--out-log", default="data/lab/d2_s11_xverify-t1224-9232a3/run_compare.log")
    args = parser.parse_args()

    script_dir = Path(__file__).resolve().parent
    scratch_root = Path(os.environ.get("LAB_SCRATCH", "data/lab/scratch")) / "run_compare"
    scratch_root.mkdir(parents=True, exist_ok=True)

    outputs = {}
    for run in (1, 2):
        ext_out = scratch_root / f"extract_run{run}.tsv"
        cov_out = scratch_root / f"coverage_run{run}.log"
        tal_out = scratch_root / f"tally_run{run}.log"

        r1 = subprocess.run(
            [
                sys.executable,
                "-IB",
                str(script_dir / "extract_units.py"),
                "--report",
                args.report,
                "--out-tsv",
                str(ext_out),
                "--coverage-log",
                str(cov_out),
            ],
            check=True,
            capture_output=True,
            text=True,
        )
        r2 = subprocess.run(
            [
                sys.executable,
                "-IB",
                str(script_dir / "tally_verdicts.py"),
                "--report",
                args.report,
                "--units-csv",
                args.units_csv,
                "--trace-csv",
                args.trace_csv,
                "--out-log",
                str(tal_out),
            ],
            check=True,
            capture_output=True,
            text=True,
        )
        outputs[run] = {
            "extract": ext_out.read_bytes(),
            "coverage": cov_out.read_bytes(),
            "tally": tal_out.read_bytes(),
            "extract_stdout": r1.stdout.encode("utf-8"),
            "tally_stdout": r2.stdout.encode("utf-8"),
        }

    lines = []
    all_ok = True
    for key in ("extract", "coverage", "tally", "extract_stdout", "tally_stdout"):
        b1 = outputs[1][key]
        b2 = outputs[2][key]
        h1 = sha256_bytes(b1)
        h2 = sha256_bytes(b2)
        eq = b1 == b2
        if not eq:
            all_ok = False
        lines.append(f"{key}: run1_sha256={h1} run2_sha256={h2} byte_identical={eq}")

    lines.append(f"RUN_COMPARE_RESULT={'PASS' if all_ok else 'FAIL'}")
    out_path = Path(args.out_log)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
