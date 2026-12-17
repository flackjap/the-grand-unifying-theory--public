#!/usr/bin/env python3
"""Independent W4 read-only manifest verification for B6d stage 2c, stage 2d, and stage 2b (B6D-26).

Checks every manifested entry against delivered bytes: raw, LF-normalised (CRLF->LF), and CRLF-normalised (LF->CRLF).
Does not modify any original manifest.
Runnable with: python3 -I sim/lab/b6d/xverify_stage2cd_t1217-ccc35d/xverify_manifests.py
"""

import csv
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
OUT_DIR = ROOT / "data/lab/b6d/xverify_stage2cd_t1217-ccc35d"


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def parse_manifest(manifest_path: Path, base_dir: Path, max_lines=None):
    entries = []
    with open(manifest_path, "r", encoding="utf-8") as f:
        for i, line in enumerate(f):
            if max_lines is not None and i >= max_lines:
                break
            line = line.strip()
            if not line:
                continue
            parts = line.split(None, 1)
            digest, rel = parts[0], parts[1].strip()
            if rel.startswith("*"):
                rel = rel[1:]
            p = (base_dir / rel) if not (ROOT / rel).exists() else (ROOT / rel)
            # Prefer explicit base_dir when base_dir != ROOT and file exists there
            if base_dir != ROOT and (base_dir / rel).exists():
                p = base_dir / rel
            entries.append((digest, rel, p))
    return entries


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    manifests = [
        ("stage2c", ROOT / "data/lab/b6d/stage2c/SHA256SUMS.txt", ROOT / "data/lab/b6d/stage2c", None),
        ("stage2d", ROOT / "data/lab/b6d/stage2d/SHA256SUMS.txt", ROOT, None),
        ("stage2b_b6d26", ROOT / "data/lab/b6d/stage2b/SHA256SUMS.txt", ROOT / "data/lab/b6d/stage2b", 9),
    ]

    rows = []
    for tag, mpath, bdir, mlim in manifests:
        entries = parse_manifest(mpath, bdir, mlim)
        raw_ok = 0
        lf_ok = 0
        crlf_ok = 0
        for expected, rel, fpath in entries:
            exists = fpath.exists()
            if not exists:
                rows.append({
                    "manifest": tag, "entry": rel, "exists": 0,
                    "expected_sha256": expected, "raw_sha256": "", "lf_sha256": "", "crlf_sha256": "",
                    "crlf_count": "", "raw_match": 0, "lf_match": 0, "crlf_match": 0,
                })
                continue
            raw = fpath.read_bytes()
            crlf_cnt = raw.count(b"\r\n")
            lf_bytes = raw.replace(b"\r\n", b"\n")
            crlf_bytes = lf_bytes.replace(b"\n", b"\r\n")
            h_raw = sha256_bytes(raw)
            h_lf = sha256_bytes(lf_bytes)
            h_crlf = sha256_bytes(crlf_bytes)
            rm = int(h_raw == expected)
            lm = int(h_lf == expected)
            cm = int(h_crlf == expected)
            raw_ok += rm
            lf_ok += lm
            crlf_ok += cm
            rows.append({
                "manifest": tag, "entry": rel, "exists": 1,
                "expected_sha256": expected, "raw_sha256": h_raw, "lf_sha256": h_lf, "crlf_sha256": h_crlf,
                "crlf_count": crlf_cnt, "raw_match": rm, "lf_match": lm, "crlf_match": cm,
            })
        print(f"[{tag}] total={len(entries)} raw_match={raw_ok}/{len(entries)} lf_match={lf_ok}/{len(entries)} crlf_match={crlf_ok}/{len(entries)}")

    # Also verify PREREG_STAGE2C.sha256.txt, PREREG_STAGE2D.sha256.txt, and solver hash
    extra_checks = [
        ("prereg_stage2c", ROOT / "research/track-b/B6d-two-body-solver-control/PREREG_STAGE2C.sha256.txt",
         ROOT / "research/track-b/B6d-two-body-solver-control"),
        ("prereg_stage2d", ROOT / "research/track-b/B6d-two-body-solver-control/PREREG_STAGE2D.sha256.txt",
         ROOT / "research/track-b/B6d-two-body-solver-control"),
    ]
    for tag, mpath, bdir in extra_checks:
        entries = parse_manifest(mpath, bdir, None)
        for expected, rel, fpath in entries:
            raw = fpath.read_bytes()
            lf_bytes = raw.replace(b"\r\n", b"\n")
            crlf_bytes = lf_bytes.replace(b"\n", b"\r\n")
            h_raw, h_lf, h_crlf = sha256_bytes(raw), sha256_bytes(lf_bytes), sha256_bytes(crlf_bytes)
            rm, lm, cm = int(h_raw == expected), int(h_lf == expected), int(h_crlf == expected)
            rows.append({
                "manifest": tag, "entry": rel, "exists": 1,
                "expected_sha256": expected, "raw_sha256": h_raw, "lf_sha256": h_lf, "crlf_sha256": h_crlf,
                "crlf_count": raw.count(b"\r\n"), "raw_match": rm, "lf_match": lm, "crlf_match": cm,
            })
            print(f"[{tag}] {rel}: raw_match={rm} lf_match={lm}")

    out_csv = OUT_DIR / "manifest_check.csv"
    with open(out_csv, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


if __name__ == "__main__":
    main()
