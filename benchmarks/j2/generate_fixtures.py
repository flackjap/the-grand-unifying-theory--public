#!/usr/bin/env python3
"""Canonical language-neutral Stage 0 fixture generator & hardened SHA-256 verifier for Benchmark J2.

FROZEN v0.2 CONTRACT:
  - Strictly Stage 0 fixtures ONLY (event coordinates, exact causal-set memberships, and SHA-256 hashes).
  - Computes ZERO candidate physics observables (no SJ covariance, no entropy, no I_raw / I_SY).
  - Uses ONLY Python 3 standard library (`hashlib.sha256`), avoiding implementation-dependent PRNG streams.
  - Sole canonical coordinate quantization: 52-bit centered exact IEEE-754 binary64 (J2-O1):
      h = SHA256(UTF8(f"TGU-J2-v0.2|N={N}|rep={rep}|event={j}|axis={axis}"))
      q = int.from_bytes(h[:8], "big") >> 12    # integer in [0, 2^52 - 1]
      x = ldexp((2 * q + 1) - 2^52, -53)        # strictly in (-0.5, +0.5), ZERO rounding in binary64!
  - All validation checks use explicit runtime exceptions (NEVER Python `assert`), so validation
    remains strictly enforced under both `python3` and `python3 -O`.

Usage:
  python3 benchmarks/j2/generate_fixtures.py --verify              # verify manifest (203 entries) + 18 CSVs
  python3 -O benchmarks/j2/generate_fixtures.py --verify           # same check under optimized Python (-O)
  python3 benchmarks/j2/generate_fixtures.py --self-test-corrupt   # negative test: 1-byte corruption MUST fail
  python3 -O benchmarks/j2/generate_fixtures.py --self-test-corrupt
  python3 benchmarks/j2/generate_fixtures.py --write-repo          # regenerate committed CSVs + manifest
  python3 benchmarks/j2/generate_fixtures.py --write-all OUT_DIR   # materialize all 203 raw CSVs + verify
"""

import argparse
import hashlib
import json
import math
import shutil
import sys
import tempfile
from pathlib import Path

SEED_TAG = "TGU-J2-v0.2"
CANONICAL_BITS = 52
Q_MAX = (1 << CANONICAL_BITS) - 1
R_DIA = 0.15
GAPS = (0.08, 0.12)

# Core grid (N=200..2400) + High-N grid (N=3200, 4000) -> 200 total ensemble replicates
ENSEMBLE_GRID = [
    (200, 48, "core"),
    (400, 48, "core"),
    (800, 32, "core"),
    (1600, 24, "core"),
    (2400, 20, "core"),
    (3200, 16, "high_n"),
    (4000, 12, "high_n"),
]

# Directly committed cross-language paired fixtures (15 files covering every N in Core + High-N)
COMMITTED_PAIRED = {
    200: [0, 1, 2],
    400: [0, 1, 2],
    800: [0, 1, 2],
    1600: [0, 1, 2],
    2400: [0],
    3200: [0],
    4000: [0],
}


class FixtureVerificationError(RuntimeError):
    """Raised on any fixture, manifest, hash, format, or geometry check failure (immune to python -O)."""


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise FixtureVerificationError(msg)


def q_to_coord(q: int) -> float:
    require(0 <= q <= Q_MAX, f"Integer coordinate q={q} out of canonical 52-bit range [0, {Q_MAX}]")
    # Exact zero-rounding IEEE-754 binary64: |(2*q + 1) - 2^52| < 2^52 < 2^53
    return math.ldexp(float((2 * q + 1) - (1 << 52)), -53)


def coord_to_q(x: float) -> int:
    require(-0.5 < x < 0.5, f"Coordinate {x} outside (-0.5, 0.5)")
    q = int(round((x + 0.5) * (1 << 52) - 0.5))
    return max(0, min(Q_MAX, q))


def tx_to_uv(t: float, x: float) -> tuple[float, float]:
    inv_s2 = 1.0 / math.sqrt(2.0)
    return ((t - x) * inv_s2, (t + x) * inv_s2)


def uv_to_tx(u: float, v: float) -> tuple[float, float]:
    inv_s2 = 1.0 / math.sqrt(2.0)
    return ((u + v) * inv_s2, (v - u) * inv_s2)


def generate_ensemble_rows(N: int, rep: int) -> list[tuple[int, int, int]]:
    shift = 64 - CANONICAL_BITS
    rows = []
    for j in range(N):
        hu = hashlib.sha256(f"{SEED_TAG}|N={N}|rep={rep}|event={j}|axis=u".encode("utf-8")).digest()
        hv = hashlib.sha256(f"{SEED_TAG}|N={N}|rep={rep}|event={j}|axis=v".encode("utf-8")).digest()
        qu = int.from_bytes(hu[:8], "big") >> shift
        qv = int.from_bytes(hv[:8], "big") >> shift
        rows.append((j, qu, qv))
    return rows


def build_reference_fixtures() -> dict[str, dict]:
    """Three mandatory small hand-worked / singular regression fixtures (no physics results computed)."""
    def from_tx(tx_list: list[tuple[float, float]]) -> list[tuple[int, int, int]]:
        rows = []
        for idx, (t, x) in enumerate(tx_list):
            u, v = tx_to_uv(t, x)
            rows.append((idx, coord_to_q(u), coord_to_q(v)))
        return rows

    ref_min_6 = from_tx([
        (-0.45,  0.00),  # 0: common past of A and B
        (-0.05, -0.20),  # 1: in A (past)
        (+0.05, -0.20),  # 2: in A (future of 1)
        (-0.05, +0.20),  # 3: in B (past)
        (+0.05, +0.20),  # 4: in B (future of 3)
        (+0.45,  0.00),  # 5: common future of A and B
    ])

    ref_sp_12 = from_tx([
        (-0.48, -0.10), (-0.48, +0.10),
        (-0.08, -0.21), (-0.02, -0.18), (+0.03, -0.22), (+0.08, -0.19),
        (-0.08, +0.21), (-0.02, +0.18), (+0.03, +0.22), (+0.08, +0.19),
        (+0.48, -0.10), (+0.48, +0.10),
    ])

    ref_sing_8 = from_tx([
        (-0.45,  0.00),  # 0: bulk past
        (-0.04, -0.20),  # 1: in A (past of 2)
        (+0.04, -0.20),  # 2: in A (future of 1)
        ( 0.00, -0.27),  # 3: in A, spacelike to 1 and 2 -> isolated kernel mode
        ( 0.00, +0.17),  # 4: in B, spacelike to 5
        ( 0.00, +0.23),  # 5: in B, spacelike to 4 -> Delta_B == 0 (rank-deficient)
        (+0.45, -0.05),  # 6: bulk future
        (+0.45, +0.05),  # 7: bulk future
    ])

    return {
        "ref_minimal_6.csv": {
            "description": "6-event hand-worked fixture: 1 common past, 1 timelike pair in A, 1 timelike pair in B, 1 common future",
            "rows": ref_min_6,
        },
        "ref_spacelike_12.csv": {
            "description": "12-event small multi-link fixture: 4 events in A, 4 events in B, 4 bulk past/future context events",
            "rows": ref_sp_12,
        },
        "ref_singular_8.csv": {
            "description": "8-event singular/rank-deficient fixture: isolated kernel event in A (rank 2 of 3) and zero-link B (Delta_B = 0, rank 0 of 2)",
            "rows": ref_sing_8,
        },
    }


def serialize_csv(rows: list[tuple[int, int, int]]) -> bytes:
    lines = ["event_id,q_u,q_v"]
    for eid, qu, qv in rows:
        lines.append(f"{eid},{qu},{qv}")
    return ("\n".join(lines) + "\n").encode("utf-8")


def parse_and_validate_csv(raw: bytes, expected_n: int, fname: str) -> list[tuple[int, int, int]]:
    require(b"\r" not in raw, f"{fname}: CRLF line endings forbidden (LF-only UTF-8 required)")
    require(raw.endswith(b"\n"), f"{fname}: missing trailing LF newline")
    text = raw.decode("utf-8")
    lines = text.split("\n")[:-1]
    require(len(lines) == expected_n + 1, f"{fname}: expected {expected_n + 1} lines, got {len(lines)}")
    require(lines[0] == "event_id,q_u,q_v", f"{fname}: invalid CSV header {lines[0]!r}")
    rows: list[tuple[int, int, int]] = []
    for idx, line in enumerate(lines[1:]):
        parts = line.split(",")
        require(len(parts) == 3, f"{fname}: line {idx + 2} does not have 3 columns")
        try:
            eid, qu, qv = int(parts[0]), int(parts[1]), int(parts[2])
        except ValueError as exc:
            raise FixtureVerificationError(f"{fname}: non-integer entry on line {idx + 2}") from exc
        require(eid == idx, f"{fname}: expected ascending event_id={idx}, got {eid}")
        require(0 <= qu <= Q_MAX and 0 <= qv <= Q_MAX, f"{fname}: q out of 52-bit range on line {idx + 2}")
        rows.append((eid, qu, qv))
    return rows


def analyze_geometry(rows: list[tuple[int, int, int]]) -> dict:
    """Compute purely geometric membership & causal-link counts (NO quantum state or entropy)."""
    coords = [(eid, q_to_coord(qu), q_to_coord(qv)) for eid, qu, qv in rows]
    geom = {}
    for g in GAPS:
        xc = R_DIA + 0.5 * g
        inA, inB = [], []
        for _, u, v in coords:
            t, x = uv_to_tx(u, v)
            if abs(t) + abs(x + xc) < R_DIA:
                inA.append((u, v))
            elif abs(t) + abs(x - xc) < R_DIA:
                inB.append((u, v))
        cross_links = 0
        for ua, va in inA:
            for ub, vb in inB:
                if (ua < ub and va < vb) or (ub < ua and vb < va):
                    cross_links += 1
        require(cross_links == 0, f"Spacelike separation violated (g={g}, cross_links={cross_links})")
        links_A = sum(
            1 for i, (u1, v1) in enumerate(inA) for u2, v2 in inA[i + 1:]
            if (u1 < u2 and v1 < v2) or (u2 < u1 and v2 < v1)
        )
        links_B = sum(
            1 for i, (u1, v1) in enumerate(inB) for u2, v2 in inB[i + 1:]
            if (u1 < u2 and v1 < v2) or (u2 < u1 and v2 < v1)
        )
        geom[f"g_{g:.2f}"] = {
            "N_A": len(inA),
            "N_B": len(inB),
            "causal_pairs_A": links_A,
            "causal_pairs_B": links_B,
            "cross_causal_pairs_AB": cross_links,
        }
    return geom


def build_manifest(write_repo_dir: Path | None = None, write_all_dir: Path | None = None) -> dict:
    manifest = {
        "schema_version": "TGU-J2-fixtures-v0.2",
        "status": "FROZEN_v0.2",
        "seed_tag": SEED_TAG,
        "quantization_bits": CANONICAL_BITS,
        "coord_formula": "x = ldexp((2*q + 1) - 2^52, -53) where q = uint64_be(SHA256[:8]) >> 12",
        "geometry": {"V_big": 1.0, "r_dia": R_DIA, "V_dia": 2.0 * R_DIA * R_DIA, "gaps": list(GAPS)},
        "reference_fixtures": [],
        "ensemble_fixtures": [],
    }

    refs = build_reference_fixtures()
    for fname, info in refs.items():
        raw = serialize_csv(info["rows"])
        sha = hashlib.sha256(raw).hexdigest()
        entry = {
            "filename": fname,
            "committed_in_repo": True,
            "N": len(info["rows"]),
            "bytes": len(raw),
            "sha256": sha,
            "description": info["description"],
            "geometry": analyze_geometry(info["rows"]),
        }
        manifest["reference_fixtures"].append(entry)
        if write_repo_dir is not None:
            (write_repo_dir / fname).write_bytes(raw)
        if write_all_dir is not None:
            (write_all_dir / fname).write_bytes(raw)

    for N, M, tier in ENSEMBLE_GRID:
        for rep in range(M):
            fname = f"paired_N{N:04d}_rep{rep:03d}.csv"
            rows = generate_ensemble_rows(N, rep)
            raw = serialize_csv(rows)
            sha = hashlib.sha256(raw).hexdigest()
            is_committed = rep in COMMITTED_PAIRED.get(N, [])
            entry = {
                "filename": fname,
                "tier": tier,
                "committed_in_repo": is_committed,
                "N": N,
                "rep": rep,
                "bytes": len(raw),
                "sha256": sha,
                "geometry": analyze_geometry(rows),
            }
            manifest["ensemble_fixtures"].append(entry)
            if write_repo_dir is not None and is_committed:
                (write_repo_dir / fname).write_bytes(raw)
            if write_all_dir is not None:
                (write_all_dir / fname).write_bytes(raw)

    return manifest


def verify_directory(fixtures_dir: Path, require_all_203_files: bool = False) -> tuple[int, int, str]:
    manifest_path = fixtures_dir / "manifest.json"
    require(manifest_path.is_file(), f"Missing manifest: {manifest_path}")
    raw_manifest = manifest_path.read_bytes()
    manifest_sha = hashlib.sha256(raw_manifest).hexdigest()
    stored = json.loads(raw_manifest.decode("utf-8"))

    require(stored.get("quantization_bits") == CANONICAL_BITS, "Manifest quantization_bits is not canonical 52")
    require(stored.get("seed_tag") == SEED_TAG, f"Manifest seed_tag mismatch: {stored.get('seed_tag')}")

    rebuilt = build_manifest()
    require(stored == rebuilt, "Stored manifest does not match deterministic SHA-256 regeneration!")

    total_entries = len(stored["reference_fixtures"]) + len(stored["ensemble_fixtures"])
    require(total_entries == 203, f"Expected 203 manifest entries, found {total_entries}")

    checked_files = 0
    for group in ("reference_fixtures", "ensemble_fixtures"):
        for item in stored[group]:
            must_exist = require_all_203_files or item["committed_in_repo"]
            if not must_exist:
                continue
            fpath = fixtures_dir / item["filename"]
            require(fpath.is_file(), f"Missing fixture file on disk: {fpath}")
            raw = fpath.read_bytes()
            require(len(raw) == item["bytes"], f"{item['filename']}: byte length {len(raw)} != {item['bytes']}")
            actual_sha = hashlib.sha256(raw).hexdigest()
            require(actual_sha == item["sha256"], f"{item['filename']}: SHA-256 {actual_sha} != {item['sha256']}")
            parsed = parse_and_validate_csv(raw, item["N"], item["filename"])
            geom = analyze_geometry(parsed)
            require(geom == item["geometry"], f"{item['filename']}: recomputed geometry != manifest geometry")
            checked_files += 1

    return total_entries, checked_files, manifest_sha


def run_self_test_corrupt(fixtures_dir: Path) -> None:
    """Negative verification test: corrupting 1 byte in a copied fixture MUST fail (even under python3 -O)."""
    with tempfile.TemporaryDirectory(prefix="j2_corrupt_test_") as tmp:
        tmp_dir = Path(tmp)
        shutil.copytree(fixtures_dir, tmp_dir / "fixtures")
        target = tmp_dir / "fixtures" / "paired_N0200_rep000.csv"
        data = bytearray(target.read_bytes())
        # Flip one digit in the last coordinate row (preserving length, corrupting content & SHA-256)
        idx = len(data) - 2
        data[idx] = ord("0") if data[idx] != ord("0") else ord("1")
        target.write_bytes(bytes(data))

        try:
            verify_directory(tmp_dir / "fixtures", require_all_203_files=False)
        except FixtureVerificationError as exc:
            print(f"NEGATIVE CONTROL PASS (optimize={int(not __debug__)}): corrupted copy rejected -> {exc}")
            return
        raise FixtureVerificationError("NEGATIVE CONTROL FAILED: verifier accepted a 1-byte corrupted fixture!")


def main() -> None:
    ap = argparse.ArgumentParser(description="FROZEN v0.2 Stage 0 J2 canonical fixture generator & hardened verifier")
    ap.add_argument("--write-repo", action="store_true", help="Write 3 ref + 15 paired CSVs + 203-entry manifest to benchmarks/j2/fixtures/")
    ap.add_argument("--write-all", type=Path, default=None, help="Write ALL 203 raw CSVs + manifest to specified directory and verify them")
    ap.add_argument("--verify", action="store_true", help="Verify all 203 manifest entries and all 18 committed raw CSVs")
    ap.add_argument("--self-test-corrupt", action="store_true", help="Negative test: corrupt 1 byte of a copied fixture and assert failure")
    args = ap.parse_args()

    fixtures_dir = Path(__file__).resolve().parent / "fixtures"
    try:
        if args.write_repo:
            fixtures_dir.mkdir(parents=True, exist_ok=True)
            m = build_manifest(write_repo_dir=fixtures_dir)
            (fixtures_dir / "manifest.json").write_text(json.dumps(m, indent=2) + "\n", encoding="utf-8")
            print(f"Wrote 3 reference + 15 paired CSVs and 203-entry FROZEN v0.2 manifest to {fixtures_dir}")
        if args.write_all is not None:
            args.write_all.mkdir(parents=True, exist_ok=True)
            m = build_manifest(write_all_dir=args.write_all)
            (args.write_all / "manifest.json").write_text(json.dumps(m, indent=2) + "\n", encoding="utf-8")
            total, checked, msha = verify_directory(args.write_all, require_all_203_files=True)
            print(f"WROTE & VERIFIED ALL {checked}/{total} raw CSVs in {args.write_all} (manifest sha256={msha})")
        if args.verify:
            total, checked, msha = verify_directory(fixtures_dir, require_all_203_files=False)
            print(f"VERIFIED OK (optimize={int(not __debug__)}): {total} manifest entries & {checked} committed CSVs match bit-for-bit (manifest sha256={msha})")
        if args.self_test_corrupt:
            run_self_test_corrupt(fixtures_dir)
    except FixtureVerificationError as exc:
        print(f"VERIFICATION FAILED: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
