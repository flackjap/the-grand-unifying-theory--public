#!/usr/bin/env python3
"""Optional bounded confirmatory re-execution wrapper (W5) for 4 committed stage-2d gate solves.

Rebuilds sim/lab/b6d/stage2b/e7_two_body_b6d_bc2.cpp into $LAB_SCRATCH/xverify_stage2cd/bin/
and runs 4 foreground S125_H25 solves (single0 and two R=24 under bc=two and bc=origin),
each capped at 120 s (aggregate cap 300 s). Compares all 44 final-checkpoint fields
(cap through S1_C_1d excluding wall_s) against data/lab/b6d/stage2d/ck_rows.csv (and stage2c/ck_rows.csv).

Runnable with: python3 -I sim/lab/b6d/xverify_stage2cd_t1217-ccc35d/xverify_reexec.py
"""

import csv
import hashlib
import os
import subprocess
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
SOLVER_SRC = ROOT / "sim/lab/b6d/stage2b/e7_two_body_b6d_bc2.cpp"
EXPECTED_SOLVER_SHA_PREFIX = "6e55f910"
EXPECTED_SOLVER_SHA_SUFFIX = "72f5"
STAGE2D_CK = ROOT / "data/lab/b6d/stage2d/ck_rows.csv"
STAGE2C_CK = ROOT / "data/lab/b6d/stage2c/ck_rows.csv"
OUT_DIR = ROOT / "data/lab/b6d/xverify_stage2cd_t1217-ccc35d"
SCRATCH_BIN_DIR = Path(os.environ.get("LAB_SCRATCH", str(ROOT / "data/lab/scratch"))) / "xverify_stage2cd/bin"

PER_SOLVE_CAP_S = 120.0
AGGREGATE_CAP_S = 300.0

CK_FIELDS = [
    "cap", "kind", "id", "Lrho", "Lz_req", "h", "Nr", "Nz", "Lz_eff", "Lr", "z_mid",
    "R", "zA", "zB", "E_tot", "Q_tot", "Omega_tot", "F_ext", "C_tot", "F_raw", "F_tail",
    "E_psi_kin", "E_psi_grad", "E_int_pot", "E_sig_exact", "sbgA", "sbgB", "w_ref",
    "solver_iters", "solver_res", "solver_conv", "wall_s", "n", "max_update",
    "converged", "rho1", "rho2", "M", "res_max", "res_l2", "res_jac_max",
    "sigma_err_est", "w_sor",
]

JOBS = [
    ("S125_H25__single0_0__two__tol1e-11", "S125_H25", "80", "100", "0.25", "single0", "0", "bc=two"),
    ("S125_H25__two_24__two__tol1e-11", "S125_H25", "80", "100", "0.25", "two", "24", "bc=two"),
    ("S125_H25__single0_0__origin__tol1e-11", "S125_H25", "80", "100", "0.25", "single0", "0", "bc=origin"),
    ("S125_H25__two_24__origin__tol1e-11", "S125_H25", "80", "100", "0.25", "two", "24", "bc=origin"),
]


def load_ck_map(path: Path) -> dict:
    out = {}
    with open(path, newline="") as f:
        for r in csv.DictReader(f):
            out[r["job"]] = r
    return out


def parse_solver_stdout(stdout: str) -> dict:
    s1_omega = ""
    s1_c1d = ""
    final_ck = None
    for line in stdout.splitlines():
        if line.startswith("S1,"):
            parts = line.split(",")
            # Format (e7_two_body_b6d_bc2.cpp:1150): S1,omega,E_1d,Q_1d,C_1d,R_rms
            if len(parts) >= 5:
                s1_omega = parts[1]
                s1_c1d = parts[4]
        elif line.startswith("CK,"):
            vals = line.split(",")[1:]
            if len(vals) == len(CK_FIELDS):
                rec = dict(zip(CK_FIELDS, vals))
                if rec["cap"] == "1000000":
                    final_ck = rec
    if final_ck is None:
        raise RuntimeError("No final CK (cap=1000000) row found in solver stdout")
    final_ck["S1_omega"] = s1_omega
    final_ck["S1_C_1d"] = s1_c1d
    return final_ck


def compare_records(rec: dict, ref: dict):
    cols = [c for c in CK_FIELDS if c != "wall_s"] + ["S1_omega", "S1_C_1d"]
    str_diffs = []
    max_rel = 0.0
    within_tol = True
    for c in cols:
        a, b = rec[c], ref[c]
        if a != b:
            str_diffs.append(f"{c}:{a}!={b}")
            try:
                fa, fb = float(a), float(b)
                if fb == 0.0:
                    err = abs(fa - fb)
                    if err > 1e-12:
                        within_tol = False
                else:
                    rel = abs(fa - fb) / abs(fb)
                    if rel > max_rel:
                        max_rel = rel
                    if rel > 1e-9:
                        within_tol = False
            except ValueError:
                within_tol = False
    return len(cols), str_diffs, max_rel, within_tol


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    SCRATCH_BIN_DIR.mkdir(parents=True, exist_ok=True)

    solver_sha = hashlib.sha256(SOLVER_SRC.read_bytes()).hexdigest()
    print(f"Solver SHA-256: {solver_sha}")
    assert solver_sha.startswith(EXPECTED_SOLVER_SHA_PREFIX) and solver_sha.endswith(EXPECTED_SOLVER_SHA_SUFFIX), \
        f"Unexpected solver hash: {solver_sha}"

    bin_path = SCRATCH_BIN_DIR / "e7_two_body_b6d_bc2"
    t0_build = time.monotonic()
    build_res = subprocess.run(
        ["g++", "-O3", "-std=c++17", "-Wall", str(SOLVER_SRC), "-o", str(bin_path)],
        capture_output=True, text=True, timeout=60,
    )
    build_s = time.monotonic() - t0_build
    print(f"Build exit={build_res.returncode} wall={build_s:.2f}s")
    if build_res.returncode != 0:
        print(build_res.stderr)
        raise SystemExit(1)

    ref2d = load_ck_map(STAGE2D_CK)
    ref2c = load_ck_map(STAGE2C_CK)

    rows = []
    agg_s = 0.0
    for job, gid, lr, lz, h, kind, R, bc_arg in JOBS:
        if agg_s >= AGGREGATE_CAP_S:
            rows.append({
                "job": job, "status": "NOT_CHECKED", "wall_s": "", "fields_compared": 0,
                "string_identical_2d": 0, "string_identical_2c": 0, "max_rel_diff_2d": "",
                "within_1e-9_2d": 0, "differing_fields_2d": "aggregate_cap_reached",
            })
            continue
        cmd = [str(bin_path), "one", gid, lr, lz, h, kind, R, "1000000", "1e-11", "5000,1000000", bc_arg]
        rem = min(PER_SOLVE_CAP_S, AGGREGATE_CAP_S - agg_s)
        t0 = time.monotonic()
        try:
            res = subprocess.run(cmd, capture_output=True, text=True, timeout=rem)
            dt = time.monotonic() - t0
            agg_s += dt
        except subprocess.TimeoutExpired:
            dt = time.monotonic() - t0
            agg_s += dt
            rows.append({
                "job": job, "status": "NOT_CHECKED", "wall_s": f"{dt:.2f}", "fields_compared": 0,
                "string_identical_2d": 0, "string_identical_2c": 0, "max_rel_diff_2d": "",
                "within_1e-9_2d": 0, "differing_fields_2d": "timeout",
            })
            continue
        if res.returncode != 0:
            rows.append({
                "job": job, "status": "NOT_CHECKED", "wall_s": f"{dt:.2f}", "fields_compared": 0,
                "string_identical_2d": 0, "string_identical_2c": 0, "max_rel_diff_2d": "",
                "within_1e-9_2d": 0, "differing_fields_2d": f"rc={res.returncode}",
            })
            continue

        rec = parse_solver_stdout(res.stdout)
        n2d, diff2d, mrel2d, ok2d = compare_records(rec, ref2d[job])
        n2c, diff2c, mrel2c, ok2c = compare_records(rec, ref2c[job])
        status = "IDENTICAL" if (len(diff2d) == 0 and len(diff2c) == 0) else ("WITHIN_TOL" if ok2d else "DIFF")
        print(f"  {job}: {status} wall={dt:.2f}s fields={n2d} diff2d={len(diff2d)} diff2c={len(diff2c)} max_rel={mrel2d:.3e}")
        rows.append({
            "job": job, "status": status, "wall_s": f"{dt:.2f}", "fields_compared": n2d,
            "string_identical_2d": int(len(diff2d) == 0), "string_identical_2c": int(len(diff2c) == 0),
            "max_rel_diff_2d": f"{mrel2d:.3e}", "within_1e-9_2d": int(ok2d),
            "differing_fields_2d": ";".join(diff2d),
        })

    print(f"Aggregate solve wall time: {agg_s:.2f}s (cap {AGGREGATE_CAP_S:.0f}s)")
    out_csv = OUT_DIR / "reexec.csv"
    with open(out_csv, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


if __name__ == "__main__":
    main()
