#!/usr/bin/env python3
"""Run the three committed Section 1 / Section 2 checkers unmodified and log summary lines.

Guards data/lab/d2_report/section2-t1222-d60bf4/ with a scratch backup because
audit_section2.py writes pairwise_comparison.csv, assumption_attribution.csv, and
SHA256SUMS.txt into that directory (outside this task's scope_paths). Restores those
files byte-identically after recording both pre-audit and post-audit check_section2.py results.
"""

from __future__ import annotations

import hashlib
import shutil
import subprocess
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]
LOG_PATH = REPO_ROOT / "data/lab/d2_s1s2_xverify_t1224-887bd5/checkers.log"
S2_DATA = REPO_ROOT / "data/lab/d2_report/section2-t1222-d60bf4"
BACKUP_DIR = REPO_ROOT / "data/lab/scratch/backup_s2_data"


def hash_dir(d: Path) -> dict[str, str]:
    return {
        p.name: hashlib.sha256(p.read_bytes()).hexdigest()
        for p in sorted(d.iterdir())
        if p.is_file()
    }


def run_one(cmd: list[str]) -> tuple[int, str, str]:
    p = subprocess.run(cmd, cwd=REPO_ROOT, capture_output=True, text=True)
    return p.returncode, p.stdout, p.stderr


def main() -> int:
    if BACKUP_DIR.exists():
        shutil.rmtree(BACKUP_DIR)
    shutil.copytree(S2_DATA, BACKUP_DIR)
    before = hash_dir(S2_DATA)

    out: list[str] = []

    # 1. check_section1.py
    c1 = ["python3", "-I", "sim/lab/d2_report/section1-t1222-d40302/check_section1.py"]
    rc, stdout, stderr = run_one(c1)
    out.append("=== 1. check_section1.py ===")
    out.append(f"CMD: {' '.join(c1)}")
    out.append(f"EXIT_CODE: {rc}")
    out.append(stdout.rstrip())
    if stderr.strip():
        out.append("STDERR: " + stderr.rstrip())
    out.append("")

    # 2. check_section2.py BEFORE audit_section2.py (against committed 2026-12-22 data)
    c2_chk = ["python3", "-I", "sim/lab/d2_report/section2-t1222-d60bf4/check_section2.py"]
    rc, stdout, stderr = run_one(c2_chk)
    lines = stdout.strip().splitlines()
    h_fails = sum(1 for l in lines if l.startswith("FAIL H:"))
    q_fails = sum(1 for l in lines if l.startswith("FAIL Q:"))
    summary_line = lines[-1] if lines else ""
    out.append("=== 2. check_section2.py (pre-audit, on committed 2026-12-22 data) ===")
    out.append(f"CMD: {' '.join(c2_chk)}")
    out.append(f"EXIT_CODE: {rc}")
    out.append(f"FAIL_H_COUNT: {h_fails}; FAIL_Q_COUNT: {q_fails}")
    out.append(f"SUMMARY_LINE: {summary_line}")
    if stderr.strip():
        out.append("STDERR: " + stderr.rstrip())
    out.append("")

    # 3. audit_section2.py (regenerates pairwise_comparison.csv on live snapshot)
    c2_aud = ["python3", "-I", "sim/lab/d2_report/section2-t1222-d60bf4/audit_section2.py"]
    rc, stdout, stderr = run_one(c2_aud)
    out.append("=== 3. audit_section2.py ===")
    out.append(f"CMD: {' '.join(c2_aud)}")
    out.append(f"EXIT_CODE: {rc}")
    out.append(stdout.rstrip())
    if stderr.strip():
        out.append("STDERR: " + stderr.rstrip())
    out.append("")

    # 4. check_section2.py AFTER audit_section2.py (on refreshed live-snapshot data)
    rc, stdout, stderr = run_one(c2_chk)
    out.append("=== 4. check_section2.py (post-audit, on refreshed live-snapshot data) ===")
    out.append(f"CMD: {' '.join(c2_chk)}")
    out.append(f"EXIT_CODE: {rc}")
    out.append(stdout.rstrip())
    if stderr.strip():
        out.append("STDERR: " + stderr.rstrip())
    out.append("")

    # Restore data/lab/d2_report/section2-t1222-d60bf4 byte-identically
    after = hash_dir(S2_DATA)
    changed = sorted(k for k in set(before) | set(after) if before.get(k) != after.get(k))
    if changed:
        out.append(
            f"SCOPE_GUARD: audit_section2.py overwrote {changed} outside scope_paths; "
            "restored byte-identically from scratch backup."
        )
        for p in BACKUP_DIR.iterdir():
            if p.is_file():
                shutil.copy2(p, S2_DATA / p.name)
        for p in list(S2_DATA.iterdir()):
            if p.is_file() and p.name not in before:
                p.unlink()
        assert hash_dir(S2_DATA) == before, "Restore verification failed!"
    else:
        out.append("SCOPE_GUARD: 0 files modified outside scope_paths.")

    shutil.rmtree(BACKUP_DIR, ignore_errors=True)
    log = "\n".join(out) + "\n"
    LOG_PATH.write_text(log, encoding="utf-8")
    print(log, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
