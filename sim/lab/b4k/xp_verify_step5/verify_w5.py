#!/usr/bin/env python3
"""Independent W5 numerical verification of B4k step 5 (B4K-42).

Separately written verification script using three independent methods:
  1. LAPACK dsyevr_ (MRRR algorithm, distinct from step5_eigs.py's dsyev_ QR).
  2. LAPACK dsytrf_ (Bunch-Kaufman pivoted symmetric indefinite factorization)
     for exact-pivoted inertia counts of K_0 - s I at the stated shift
     s = (lambda_6 + lambda_7)/2 and at s in {-1e-6, +1e-6}.
  3. Zero-LAPACK pure-Python banded LDL^T inertia count, banded shifted
     inverse iteration (for lambda_1, lambda_3), and direct Rayleigh quotient
     on the exported background vector a in the V block (for the phase mode
     lambda_2).

Compares against data/lab/b4k/step5/results.csv and writes a small comparison
CSV, summary.txt, and SHA256SUMS.txt into data/lab/b4k/xp_verify_step5/.

Usage (from repository root):
  python3 -I sim/lab/b4k/xp_verify_step5/verify_w5.py
  python3 -I sim/lab/b4k/xp_verify_step5/verify_w5.py --exports path40 [path60 path80]
"""

import argparse
import csv
import ctypes
import ctypes.util
import hashlib
import math
import os
import sys


TOL_EIG = 1e-10
TOL_RESID = 1e-9


def load_lapack():
    candidates = ["/System/Library/Frameworks/Accelerate.framework/Accelerate"]
    for name in ("lapack", "openblas"):
        p = ctypes.util.find_library(name)
        if p:
            candidates.append(p)
    for path in candidates:
        try:
            lib = ctypes.CDLL(path)
            _ = lib.dsyevr_
            _ = lib.dsytrf_
            return lib, path
        except (OSError, AttributeError):
            continue
    raise SystemExit("ERROR: no LAPACK library with dsyevr_ and dsytrf_ found")


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def parse_export(path):
    header = {}
    entries = []
    avec = {}
    with open(path, "r", encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("#"):
                parts = line[1:].split()
                if len(parts) == 2:
                    header[parts[0]] = parts[1]
                continue
            parts = line.split()
            if not parts:
                continue
            if parts[0] == "K":
                entries.append((int(parts[1]), int(parts[2]), float.fromhex(parts[3])))
            elif parts[0] == "a":
                avec[int(parts[1])] = float.fromhex(parts[2])
    n = int(header["n"])
    N = int(header["N"])
    a = [avec[i] for i in range(N)]
    return header, N, n, entries, a


def load_committed_csv(path):
    by_r = {}
    with open(path, "r", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        for row in reader:
            R = int(row["r_max"])
            by_r.setdefault(R, []).append(row)
    return by_r


def sparse_matvec(n, entries, x):
    y = [0.0] * n
    for i, j, v in entries:
        y[i] += v * x[j]
        if i != j:
            y[j] += v * x[i]
    return y


def lapack_dsyevr(lib, n, entries, num_eigs=7):
    """Compute lowest num_eigs eigenpairs via LAPACK dsyevr_ (MRRR)."""
    A = (ctypes.c_double * (n * n))()
    for i, j, v in entries:
        A[j * n + i] = v
        A[i * n + j] = v

    jobz = b"V"
    rng = b"I"
    uplo = b"U"
    nn = ctypes.c_int(n)
    lda = ctypes.c_int(n)
    vl = ctypes.c_double(0.0)
    vu = ctypes.c_double(0.0)
    il = ctypes.c_int(1)
    iu = ctypes.c_int(num_eigs)
    abstol = ctypes.c_double(0.0)
    m = ctypes.c_int(0)
    w = (ctypes.c_double * n)()
    Z = (ctypes.c_double * (n * num_eigs))()
    ldz = ctypes.c_int(n)
    isuppz = (ctypes.c_int * (2 * n))()
    work_q = (ctypes.c_double * 1)()
    lwork = ctypes.c_int(-1)
    iwork_q = (ctypes.c_int * 1)()
    liwork = ctypes.c_int(-1)
    info = ctypes.c_int(0)

    lib.dsyevr_(
        jobz, rng, uplo, ctypes.byref(nn), A, ctypes.byref(lda),
        ctypes.byref(vl), ctypes.byref(vu), ctypes.byref(il), ctypes.byref(iu),
        ctypes.byref(abstol), ctypes.byref(m), w, Z, ctypes.byref(ldz),
        isuppz, work_q, ctypes.byref(lwork), iwork_q, ctypes.byref(liwork),
        ctypes.byref(info),
    )
    if info.value != 0:
        raise SystemExit(f"dsyevr_ workspace query failed: info={info.value}")

    lwork = ctypes.c_int(max(1, int(work_q[0])))
    liwork = ctypes.c_int(max(1, int(iwork_q[0])))
    work = (ctypes.c_double * lwork.value)()
    iwork = (ctypes.c_int * liwork.value)()

    lib.dsyevr_(
        jobz, rng, uplo, ctypes.byref(nn), A, ctypes.byref(lda),
        ctypes.byref(vl), ctypes.byref(vu), ctypes.byref(il), ctypes.byref(iu),
        ctypes.byref(abstol), ctypes.byref(m), w, Z, ctypes.byref(ldz),
        isuppz, work, ctypes.byref(lwork), iwork, ctypes.byref(liwork),
        ctypes.byref(info),
    )
    if info.value != 0 or m.value != num_eigs:
        raise SystemExit(f"dsyevr_ failed: info={info.value}, m={m.value}")

    eigs = [w[k] for k in range(num_eigs)]
    vecs = [[Z[k * n + i] for i in range(n)] for k in range(num_eigs)]
    return eigs, vecs


def lapack_dsytrf_inertia(lib, n, entries, shift):
    """Pivoted Bunch-Kaufman factorization U D U^T of K - shift*I via dsytrf_."""
    A = (ctypes.c_double * (n * n))()
    for i, j, v in entries:
        A[j * n + i] = v
        A[i * n + j] = v
    for i in range(n):
        A[i * n + i] -= shift

    uplo = b"U"
    nn = ctypes.c_int(n)
    lda = ctypes.c_int(n)
    ipiv = (ctypes.c_int * n)()
    work_q = (ctypes.c_double * 1)()
    lwork = ctypes.c_int(-1)
    info = ctypes.c_int(0)

    lib.dsytrf_(
        uplo, ctypes.byref(nn), A, ctypes.byref(lda), ipiv,
        work_q, ctypes.byref(lwork), ctypes.byref(info),
    )
    if info.value != 0:
        raise SystemExit(f"dsytrf_ workspace query failed: info={info.value}")

    lwork = ctypes.c_int(max(1, int(work_q[0])))
    work = (ctypes.c_double * lwork.value)()
    lib.dsytrf_(
        uplo, ctypes.byref(nn), A, ctypes.byref(lda), ipiv,
        work, ctypes.byref(lwork), ctypes.byref(info),
    )
    if info.value < 0:
        raise SystemExit(f"dsytrf_ illegal argument: info={info.value}")

    # Extract eigenvalues of block-diagonal D (1x1 and 2x2 blocks, UPLO='U').
    # In LAPACK dsytrf_ with UPLO='U', ipiv is scanned from k = n-1 down to 0
    # (or equivalently forward: if ipiv[k] < 0, columns k and k+1 form a 2x2 block
    # with ipiv[k] == ipiv[k+1] < 0).
    neg = 0
    zero = 0
    pos = 0
    min_abs_eig = float("inf")
    k = 0
    while k < n:
        if ipiv[k] > 0:
            d = A[k * n + k]
            min_abs_eig = min(min_abs_eig, abs(d))
            if d < 0.0:
                neg += 1
            elif d > 0.0:
                pos += 1
            else:
                zero += 1
            k += 1
        else:
            # 2x2 block at (k, k+1) in upper triangle: [[a, b], [b, c]]
            a_val = A[k * n + k]
            b_val = A[(k + 1) * n + k]
            c_val = A[(k + 1) * n + (k + 1)]
            tr = a_val + c_val
            disc = math.hypot(a_val - c_val, 2.0 * b_val)
            e1 = 0.5 * (tr - disc)
            e2 = 0.5 * (tr + disc)
            for ev in (e1, e2):
                min_abs_eig = min(min_abs_eig, abs(ev))
                if ev < 0.0:
                    neg += 1
                elif ev > 0.0:
                    pos += 1
                else:
                    zero += 1
            k += 2
    return neg, zero, pos, min_abs_eig


def build_interleaved_band(N, n, entries):
    """Permute (U_i, V_i, W_i) interleaved so K is symmetric banded with bw <= 6."""
    bw = 0
    upper = {}
    for i, j, v in entries:
        pi = 3 * (i % N) + (i // N)
        pj = 3 * (j % N) + (j // N)
        if pi > pj:
            pi, pj = pj, pi
        bw = max(bw, pj - pi)
        upper[(pi, pj)] = upper.get((pi, pj), 0.0) + v
    band = [[0.0] * (bw + 1) for _ in range(n)]
    for (r, c), v in upper.items():
        band[r][c - r] = v
    return bw, band


def pure_python_banded_ldlt(n, bw, band, shift):
    """Zero-LAPACK banded LDL^T factorization of (K - shift*I) in interleaved order.

    Returns (neg, zero, pos, min_abs_pivot, L_band, D) for inertia & linear solves.
    """
    U = [row[:] for row in band]
    for k in range(n):
        U[k][0] -= shift
    D = [0.0] * n
    L_rows = [[0.0] * (bw + 1) for _ in range(n)]  # L_rows[k][off] = L[k+off, k]
    neg = zero = pos = 0
    min_abs = float("inf")
    for k in range(n):
        d = U[k][0]
        D[k] = d
        min_abs = min(min_abs, abs(d))
        if d < 0.0:
            neg += 1
        elif d > 0.0:
            pos += 1
        else:
            zero += 1
            raise ZeroDivisionError(f"Zero pivot at k={k} in unpivoted banded LDL^T")
        L_rows[k][0] = 1.0
        lim = min(bw, n - 1 - k)
        for off in range(1, lim + 1):
            u_kj = U[k][off]
            if u_kj == 0.0:
                continue
            mult = u_kj / d
            L_rows[k][off] = mult
            j = k + off
            for m_off in range(off, lim + 1):
                u_km = U[k][m_off]
                if u_km != 0.0:
                    U[j][m_off - off] -= mult * u_km
    return neg, zero, pos, min_abs, L_rows, D


def pure_python_banded_solve(n, bw, L_rows, D, rhs):
    """Solve (L D L^T) x = rhs in interleaved order."""
    y = rhs[:]
    for k in range(n):
        yk = y[k]
        if yk == 0.0:
            continue
        lim = min(bw, n - 1 - k)
        for off in range(1, lim + 1):
            lk = L_rows[k][off]
            if lk != 0.0:
                y[k + off] -= lk * yk
    z = [y[k] / D[k] for k in range(n)]
    x = z[:]
    for k in range(n - 1, -1, -1):
        lim = min(bw, n - 1 - k)
        acc = x[k]
        for off in range(1, lim + 1):
            lk = L_rows[k][off]
            if lk != 0.0:
                acc -= lk * x[k + off]
        x[k] = acc
    return x


def pure_python_shifted_inverse_iter(N, n, entries, bw, band, target_shift, iters=12):
    """Zero-LAPACK shifted inverse iteration around target_shift."""
    _, _, _, _, L_rows, D = pure_python_banded_ldlt(n, bw, band, target_shift)
    # Deterministic smooth non-orthogonal initial vector in interleaved order
    v = [math.sin(0.37 * (k + 1)) + 0.5 * math.cos(0.19 * (k + 1)) for k in range(n)]
    nv = math.sqrt(sum(t * t for t in v))
    v = [t / nv for t in v]
    for _ in range(iters):
        v = pure_python_banded_solve(n, bw, L_rows, D, v)
        nv = math.sqrt(sum(t * t for t in v))
        v = [t / nv for t in v]
    # Unpermute back to (U, V, W) block order
    x = [0.0] * n
    for i in range(n):
        pi = 3 * (i % N) + (i // N)
        x[i] = v[pi]
    Kx = sparse_matvec(n, entries, x)
    lam = sum(x[i] * Kx[i] for i in range(n))
    resid = math.sqrt(sum((Kx[i] - lam * x[i]) ** 2 for i in range(n)))
    wU = sum(t * t for t in x[:N])
    wV = sum(t * t for t in x[N:2 * N])
    wW = sum(t * t for t in x[2 * N:])
    return lam, resid, (wU, wV, wW)


def verify_phase_mode_rayleigh(N, n, entries, a):
    """Direct Rayleigh quotient and residual of the exported background vector a in V."""
    x = [0.0] * n
    na = math.sqrt(sum(t * t for t in a))
    for i in range(N):
        x[N + i] = a[i] / na
    Kx = sparse_matvec(n, entries, x)
    rq = sum(x[i] * Kx[i] for i in range(n))
    resid = math.sqrt(sum((Kx[i] - rq * x[i]) ** 2 for i in range(n)))
    return rq, resid


def main():
    parser = argparse.ArgumentParser(description="Independent W5 check of B4k step 5.")
    parser.add_argument(
        "--exports",
        nargs="+",
        default=["data/lab/b4k/k0_export_w0474_h02_r40.txt"],
        help="Exported K_0 matrix files to check (default: committed r_max=40 export).",
    )
    parser.add_argument(
        "--committed-csv",
        default="data/lab/b4k/step5/results.csv",
        help="Committed step-5 results.csv to compare against.",
    )
    parser.add_argument(
        "--outdir",
        default="data/lab/b4k/xp_verify_step5",
        help="Directory for comparison CSV, summary.txt, and SHA256SUMS.txt.",
    )
    args = parser.parse_args()

    lib, libpath = load_lapack()
    committed = load_committed_csv(args.committed_csv)
    os.makedirs(args.outdir, exist_ok=True)

    comp_rows = []
    summary_lines = [
        "W5 independent verification of B4k step 5 (B4K-42)",
        f"LAPACK library: {libpath} (methods: dsyevr_ MRRR + dsytrf_ Bunch-Kaufman)",
        "Pure-Python methods: banded LDL^T inertia + shifted inverse iteration + direct V-block Rayleigh quotient",
        f"Committed CSV: {args.committed_csv} (sha256={sha256_file(args.committed_csv)})",
        f"Tolerances: |delta_lambda| <= {TOL_EIG:.1e}, residual <= {TOL_RESID:.1e}, delta_inertia == 0",
        "",
    ]

    all_pass = True

    for export_path in args.exports:
        hdr, N, n, entries, a = parse_export(export_path)
        R = int(round(float(hdr["r_max"])))
        exp_sha = sha256_file(export_path)
        if R not in committed:
            raise SystemExit(f"ERROR: r_max={R} not found in {args.committed_csv}")
        ref_rows = committed[R]

        # Method 1: LAPACK dsyevr_ (MRRR)
        eigs, vecs = lapack_dsyevr(lib, n, entries, num_eigs=7)

        # Stated shift midway between lambda_6 and lambda_7
        s_mid = 0.5 * (eigs[5] + eigs[6])

        # Method 2: LAPACK dsytrf_ (Bunch-Kaufman pivoted LDL^T)
        bk_mid = lapack_dsytrf_inertia(lib, n, entries, s_mid)
        bk_m1e6 = lapack_dsytrf_inertia(lib, n, entries, -1e-6)
        bk_p1e6 = lapack_dsytrf_inertia(lib, n, entries, +1e-6)

        # Method 3: Zero-LAPACK pure-Python banded LDL^T + shifted inverse iteration + V-block RQ
        bw, band = build_interleaved_band(N, n, entries)
        py_mid = pure_python_banded_ldlt(n, bw, band, s_mid)[:4]
        py_m1e6 = pure_python_banded_ldlt(n, bw, band, -1e-6)[:4]
        py_p1e6 = pure_python_banded_ldlt(n, bw, band, +1e-6)[:4]

        py_lam1, py_res1, py_w1 = pure_python_shifted_inverse_iter(
            N, n, entries, bw, band, -0.115
        )
        py_lam3, py_res3, py_w3 = pure_python_shifted_inverse_iter(
            N, n, entries, bw, band, eigs[2] + 1e-4
        )
        rq_phase, resid_phase = verify_phase_mode_rayleigh(N, n, entries, a)

        summary_lines.append(
            f"=== r_max={R} (N={N}, n={n}, bw={bw}, export_sha256={exp_sha}) ==="
        )
        summary_lines.append(
            f"  Shift s=(l6+l7)/2 = {s_mid:.12e}:"
            f" dsytrf_ neg={bk_mid[0]} (zero={bk_mid[1]}, min|eig(D)|={bk_mid[3]:.2e});"
            f" pure-Py banded LDL^T neg={py_mid[0]} (min|piv|={py_mid[3]:.2e}); expected=6"
        )
        summary_lines.append(
            f"  Shift s=-1e-6: dsytrf_ neg={bk_m1e6[0]}, pure-Py neg={py_m1e6[0]} (expected=1)"
        )
        summary_lines.append(
            f"  Shift s=+1e-6: dsytrf_ neg={bk_p1e6[0]}, pure-Py neg={py_p1e6[0]} (expected=2)"
        )
        summary_lines.append(
            f"  Pure-Python inverse iteration (zero-LAPACK):"
            f" lambda_1={py_lam1:.15e} (resid={py_res1:.2e}, |diff vs CSV|={abs(py_lam1 - float(ref_rows[0]['lambda'])):.2e});"
            f" lambda_3={py_lam3:.15e} (resid={py_res3:.2e}, |diff vs CSV|={abs(py_lam3 - float(ref_rows[2]['lambda'])):.2e})"
        )
        summary_lines.append(
            f"  Direct V-block Rayleigh quotient on exported a (phase mode, zero-LAPACK):"
            f" rq={rq_phase:.15e}, resid={resid_phase:.2e},"
            f" |rq - dsyevr_l2|={abs(rq_phase - eigs[1]):.2e},"
            f" |rq - CSV_l2|={abs(rq_phase - float(ref_rows[1]['lambda'])):.2e}"
        )

        # Compare each of k=1..6 against committed results.csv
        max_diff_csv = 0.0
        max_resid_evr = 0.0
        for k in range(6):
            ref = ref_rows[k]
            lam_ref = float(ref["lambda"])
            lam_evr = eigs[k]
            x = vecs[k]
            nx = math.sqrt(sum(t * t for t in x))
            x = [t / nx for t in x]
            Kx = sparse_matvec(n, entries, x)
            resid_evr = math.sqrt(sum((Kx[i] - lam_evr * x[i]) ** 2 for i in range(n)))
            wU = sum(t * t for t in x[:N])
            wV = sum(t * t for t in x[N:2 * N])
            wW = sum(t * t for t in x[2 * N:])
            cls = "W" if wW >= 0.5 else ("V" if wV >= 0.5 else ("U" if wU >= 0.5 else "mixed"))
            diff = abs(lam_evr - lam_ref)
            max_diff_csv = max(max_diff_csv, diff)
            max_resid_evr = max(max_resid_evr, resid_evr)

            ok_k = (diff <= TOL_EIG) and (resid_evr <= TOL_RESID) and (cls == ref["class"])
            all_pass = all_pass and ok_k

            py_val_str = ""
            py_diff_str = ""
            if k == 0:
                py_val_str = f"{py_lam1:.15e}"
                py_diff_str = f"{abs(py_lam1 - lam_ref):.3e}"
                all_pass = all_pass and (abs(py_lam1 - lam_ref) <= TOL_EIG) and (py_res1 <= TOL_RESID)
            elif k == 1:
                py_val_str = f"{rq_phase:.15e}"
                py_diff_str = f"{abs(rq_phase - lam_ref):.3e}"
                all_pass = all_pass and (abs(rq_phase - lam_ref) <= TOL_EIG) and (resid_phase <= TOL_RESID)
            elif k == 2:
                py_val_str = f"{py_lam3:.15e}"
                py_diff_str = f"{abs(py_lam3 - lam_ref):.3e}"
                all_pass = all_pass and (abs(py_lam3 - lam_ref) <= TOL_EIG) and (py_res3 <= TOL_RESID)

            comp_rows.append(
                {
                    "r_max": R,
                    "N": N,
                    "n": n,
                    "k": k + 1,
                    "csv_lambda": f"{lam_ref:.15e}",
                    "dsyevr_lambda": f"{lam_evr:.15e}",
                    "abs_diff_dsyevr_csv": f"{diff:.3e}",
                    "dsyevr_resid": f"{resid_evr:.3e}",
                    "pure_py_lambda": py_val_str,
                    "abs_diff_py_csv": py_diff_str,
                    "wU": f"{wU:.6f}",
                    "wV": f"{wV:.6f}",
                    "wW": f"{wW:.6f}",
                    "class": cls,
                    "class_match": "PASS" if cls == ref["class"] else "FAIL",
                    "shift_s": f"{s_mid:.12e}" if k == 0 else "",
                    "dsytrf_neg_at_s": str(bk_mid[0]) if k == 0 else "",
                    "pure_py_neg_at_s": str(py_mid[0]) if k == 0 else "",
                }
            )
            summary_lines.append(
                f"  k={k+1}: csv={lam_ref: .15e}  dsyevr={lam_evr: .15e}"
                f"  |diff|={diff:.2e}  resid={resid_evr:.2e}  class={cls} (ref={ref['class']})"
            )

        inertia_ok = (
            bk_mid[0] == 6 and bk_mid[1] == 0
            and py_mid[0] == 6 and py_mid[1] == 0
            and bk_m1e6[0] == 1 and py_m1e6[0] == 1
            and bk_p1e6[0] == 2 and py_p1e6[0] == 2
        )
        all_pass = all_pass and inertia_ok
        summary_lines.append(
            f"  r_max={R} checks: max|dsyevr - CSV|={max_diff_csv:.2e} (tol {TOL_EIG:.1e}),"
            f" max_resid={max_resid_evr:.2e} (tol {TOL_RESID:.1e}),"
            f" inertia_exact_match={'PASS' if inertia_ok else 'FAIL'}"
        )
        summary_lines.append("")

    summary_lines.append(f"OVERALL W5 INDEPENDENT CHECK: {'PASS' if all_pass else 'FAIL'}")

    csv_path = os.path.join(args.outdir, "comparison.csv")
    fieldnames = [
        "r_max", "N", "n", "k", "csv_lambda", "dsyevr_lambda", "abs_diff_dsyevr_csv",
        "dsyevr_resid", "pure_py_lambda", "abs_diff_py_csv", "wU", "wV", "wW",
        "class", "class_match", "shift_s", "dsytrf_neg_at_s", "pure_py_neg_at_s",
    ]
    with open(csv_path, "w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(comp_rows)

    sum_path = os.path.join(args.outdir, "summary.txt")
    with open(sum_path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(summary_lines) + "\n")

    sha_path = os.path.join(args.outdir, "SHA256SUMS.txt")
    with open(sha_path, "w", encoding="utf-8") as fh:
        fh.write(f"{sha256_file(csv_path)}  comparison.csv\n")
        fh.write(f"{sha256_file(sum_path)}  summary.txt\n")

    print("\n".join(summary_lines))
    sys.exit(0 if all_pass else 1)


if __name__ == "__main__":
    main()
