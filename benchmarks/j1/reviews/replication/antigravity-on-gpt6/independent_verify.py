#!/usr/bin/env python3
"""Independent zero-dependency (Python stdlib only) adversarial verifier for GPT-6/Codex J1.1.

All checks are fail-closed via require() (raises RuntimeError; never disabled by python -O).

Independently recomputes from scratch and checks against tight tolerances:
  1. MANIFEST.json SHA-256 digests (39 submission files + 7 authorized context files)
  2. Exact rational O_h group representation, 2,304 products, full 25D commutant,
     C_4v [100] character projectors, and all 10 displacement-orbit bilinear bases (57 ops)
     against data/algebra.json
  3. Perturbation signs (684 rows) & O_h covariance (114 rows)
  4. All 51 models (2,241 spectra rows, 49 mode_counts, 18 controls, nonlocal_foil)
  5. All 492 fits.csv rows (recomputed from independent spectra) & all 144 anisotropy.csv rows
     (recomputed from independent fits)
  6. All 147 conservation.csv rows via independent implicit-midpoint integration
  7. All 20 truncation.csv rows via parity-split tridiagonal Jacobi solver
  8. Consistency-only checks (not re-executed via NumPy) on eigensolver_diagnostics.csv (4,879 rows),
     guard_self_test.json (6/6), and verification.json
  9. Adversarial diagnostics:
     - Full realized perturbation norm sweep across all 3 seeds and 10 momenta
     - BZ-wide minimum omega^2 grid check across all 43 stable_Gamma=True models
 10. Computational counterexample / loophole verifications (Attempts A, B, C, D only;
     Attempts E and F are analytic/literature derivations not computed in this script)
"""
import argparse
import csv
from fractions import Fraction
import hashlib
import itertools
import json
import math
from pathlib import Path
import time


def require(cond, msg):
    """Fail-closed guard that cannot be stripped by python -O."""
    if not cond:
        raise RuntimeError(f"VERIFICATION FAILED: {msg}")


# ---------- Exact rational linear algebra ----------

def mat_mul_q(A, B):
    m, k, n = len(A), len(B), len(B[0])
    return [[sum(A[i][t] * B[t][j] for t in range(k)) for j in range(n)] for i in range(m)]


def mat_T(A):
    return [[A[i][j] for i in range(len(A))] for j in range(len(A[0]))]


def mat_tr_q(A):
    return sum(A[i][i] for i in range(len(A)))


def nullspace_q(rows, ncols):
    """Exact Gaussian elimination over Q; returns basis vectors of ker(M)."""
    M = [list(r) for r in rows]
    nrows = len(M)
    pivots = []
    r = 0
    for c in range(ncols):
        piv = None
        for i in range(r, nrows):
            if M[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        pv = M[r][c]
        M[r] = [x / pv for x in M[r]]
        for i in range(nrows):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [M[i][j] - f * M[r][j] for j in range(ncols)]
        pivots.append(c)
        r += 1
        if r == nrows:
            break
    piv_set = set(pivots)
    free_cols = [c for c in range(ncols) if c not in piv_set]
    basis = []
    for fc in free_cols:
        v = [Fraction(0)] * ncols
        v[fc] = Fraction(1)
        for idx, pc in enumerate(pivots):
            v[pc] = -M[idx][fc]
        basis.append(v)
    return basis


def rank_q(rows, ncols):
    return ncols - len(nullspace_q(rows, ncols))


def commutant_basis_q(rep_mats):
    """Exact rational basis of {X : D X = X D for all D in rep_mats}."""
    n = len(rep_mats[0])
    rows = []
    for D in rep_mats:
        for i in range(n):
            for j in range(n):
                row = [Fraction(0)] * (n * n)
                for k in range(n):
                    row[k * n + j] += D[i][k]
                    row[i * n + k] -= D[k][j]
                if any(x != 0 for x in row):
                    rows.append(row)
    return nullspace_q(rows, n * n)


def intertwiner_dim_q(rep1, rep2):
    """Exact rational dim of {X in Q^{m x n} : D1 X = X D2 for all g}."""
    m = len(rep1[0])
    n = len(rep2[0])
    rows = []
    for D1, D2 in zip(rep1, rep2):
        for i in range(m):
            for j in range(n):
                row = [Fraction(0)] * (m * n)
                for k in range(m):
                    row[k * n + j] += D1[i][k]
                for k in range(n):
                    row[i * n + k] -= D2[k][j]
                if any(x != 0 for x in row):
                    rows.append(row)
    return len(nullspace_q(rows, m * n))


# ---------- Floating-point linear algebra (Jacobi symmetric eigensolver) ----------

def mat_mul_f(A, B):
    m, k, n = len(A), len(B), len(B[0])
    return [[sum(A[i][t] * B[t][j] for t in range(k)) for j in range(n)] for i in range(m)]


def frob_norm(A):
    return math.sqrt(sum(x * x for row in A for x in row))


def frob_diff(A, B):
    return math.sqrt(sum((A[i][j] - B[i][j]) ** 2 for i in range(len(A)) for j in range(len(A[0]))))


def jacobi_eigh(A_in, max_sweeps=100, tol=1e-15):
    """Real symmetric Jacobi eigensolver returning sorted (vals, vecs) with residual/ortho guards."""
    n = len(A_in)
    A = [list(map(float, row)) for row in A_in]
    V = [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]
    scale = max(1e-300, frob_norm(A_in))
    eff_tol = tol * scale
    for _ in range(max_sweeps):
        max_off = 0.0
        for p in range(n):
            for q in range(p + 1, n):
                apq = A[p][q]
                if abs(apq) > max_off:
                    max_off = abs(apq)
                if abs(apq) > eff_tol:
                    app, aqq = A[p][p], A[q][q]
                    tau = (aqq - app) / (2.0 * apq)
                    t = (1.0 / (tau + math.sqrt(1.0 + tau * tau))) if tau >= 0 else (-1.0 / (-tau + math.sqrt(1.0 + tau * tau)))
                    c = 1.0 / math.sqrt(1.0 + t * t)
                    s = t * c
                    A[p][p] = app - t * apq
                    A[q][q] = aqq + t * apq
                    A[p][q] = A[q][p] = 0.0
                    for r in range(n):
                        if r != p and r != q:
                            arp, arq = A[r][p], A[r][q]
                            A[r][p] = A[p][r] = c * arp - s * arq
                            A[r][q] = A[q][r] = s * arp + c * arq
                    for r in range(n):
                        vrp, vrq = V[r][p], V[r][q]
                        V[r][p] = c * vrp - s * vrq
                        V[r][q] = s * vrp + c * vrq
        if max_off <= eff_tol:
            break
    vals = [A[i][i] for i in range(n)]
    order = sorted(range(n), key=lambda i: vals[i])
    vals = [vals[i] for i in order]
    V = [[V[r][i] for i in order] for r in range(n)]
    AV = mat_mul_f(A_in, V)
    VD = [[V[i][j] * vals[j] for j in range(n)] for i in range(n)]
    res = frob_diff(AV, VD) / max(1.0, frob_norm(A_in))
    VtV = mat_mul_f(mat_T(V), V)
    I = [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]
    ortho = frob_diff(VtV, I) / max(1.0, math.sqrt(n))
    require(res < 1e-11 and ortho < 1e-11, f"Jacobi guard failed: res={res}, ortho={ortho}")
    return vals, V, res, ortho


def modes_real(A, B):
    n = len(A)
    asym_A = max(abs(A[i][j] - A[j][i]) for i in range(n) for j in range(n))
    asym_B = max(abs(B[i][j] - B[j][i]) for i in range(n) for j in range(n))
    require(asym_A < 1e-12 and asym_B < 1e-12, f"Non-symmetric input to modes_real: asym_A={asym_A}, asym_B={asym_B}")
    av, au, r1, o1 = jacobi_eigh(A)
    require(av[0] > 0.0, f"Non-positive A: {av[0]}")
    sq = [math.sqrt(x) for x in av]
    root = [[sum(au[i][k] * sq[k] * au[j][k] for k in range(n)) for j in range(n)] for i in range(n)]
    C = mat_mul_f(mat_mul_f(root, B), root)
    C = [[0.5 * (C[i][j] + C[j][i]) for j in range(n)] for i in range(n)]
    vals, vecs, r2, o2 = jacobi_eigh(C)
    return vals, vecs, max(r1, r2), max(o1, o2)


def solve_linear(M_in, rhs_in):
    """Gaussian elimination with partial pivoting for real/complex systems."""
    n = len(M_in)
    m = len(rhs_in[0])
    A = [list(row) for row in M_in]
    B = [list(row) for row in rhs_in]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(A[r][col]))
        A[col], A[piv] = A[piv], A[col]
        B[col], B[piv] = B[piv], B[col]
        pv = A[col][col]
        require(abs(pv) > 1e-30, f"Singular pivot at col {col}")
        for j in range(col, n):
            A[col][j] /= pv
        for j in range(m):
            B[col][j] /= pv
        for r in range(n):
            if r != col and A[r][col] != 0:
                f = A[r][col]
                for j in range(col, n):
                    A[r][j] -= f * A[col][j]
                for j in range(m):
                    B[r][j] -= f * B[col][j]
    return B


def polyfit_deg(xs, ys, deg):
    """Exact small normal-equation polynomial fit c0 + c1*x + ... + c_deg*x^deg."""
    n = len(xs)
    p = deg + 1
    ATA = [[sum((xs[k] ** (i + j)) for k in range(n)) for j in range(p)] for i in range(p)]
    ATy = [[sum((xs[k] ** i) * ys[k] for k in range(n))] for i in range(p)]
    sol = solve_linear(ATA, ATy)
    return [sol[i][0] for i in range(p)]


def read_csv(path):
    with path.open() as fh:
        return list(csv.DictReader(fh))


def ell(k):
    return 4.0 * sum(math.sin(ki / 2.0) ** 2 for ki in k)


def det_float(M_in):
    """Determinant of a square float matrix via partial-pivoting Gaussian elimination."""
    n = len(M_in)
    A = [list(map(float, row)) for row in M_in]
    sign = 1.0
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(A[r][col]))
        if abs(A[piv][col]) == 0.0:
            return 0.0
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
            sign = -sign
        pv = A[col][col]
        for r in range(col + 1, n):
            f = A[r][col] / pv
            for j in range(col, n):
                A[r][j] -= f * A[col][j]
    prod = sign
    for i in range(n):
        prod *= A[i][i]
    return prod


# ---------- Main verification pipeline ----------

def main():
    parser = argparse.ArgumentParser(description="Independent verifier for disclosed GPT-6/Codex J1.1 submission")
    parser.add_argument("--root", type=Path, default=Path("disclosed/j1.1/gpt6"),
                        help="Path to submission snapshot root (default: disclosed/j1.1/gpt6)")
    args = parser.parse_args()
    ROOT = args.root
    DATA = ROOT / "data"

    t0 = time.perf_counter()
    print("INDEPENDENT ZERO-DEPENDENCY VERIFICATION & COMPARISON REPORT")
    print(f"Target: {ROOT} (commit 16213052738933cfff6d5c4096721b4ad0020dcc)")
    print("=" * 72)

    # 1. MANIFEST SHA-256 verification
    manifest = json.loads((ROOT / "MANIFEST.json").read_text())
    actual_files = {
        str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
        for p in sorted(ROOT.rglob("*"))
        if p.is_file() and p.name != "MANIFEST.json"
    }
    require(actual_files == manifest["submission_files"], "MANIFEST submission_files mismatch")
    for k, h in manifest["authorized_context"].items():
        p = ROOT / Path(k).name if k.startswith("benchmarks/j1/submissions/gpt6/") else Path(k)
        require(hashlib.sha256(p.read_bytes()).hexdigest() == h, f"authorized_context mismatch: {k}")
    print(f"[PASS] 1. MANIFEST.json: {len(actual_files)}/39 submission_files + {len(manifest['authorized_context'])}/7 authorized_context SHA-256 MATCH")

    # 2. Exact rational O_h representation, commutant, C_4v projectors, 57 orbit operators
    F_basis = [
        [[Fraction(1), Fraction(0), Fraction(0)], [Fraction(0), Fraction(-1), Fraction(0)], [Fraction(0), Fraction(0), Fraction(0)]],
        [[Fraction(1), Fraction(0), Fraction(0)], [Fraction(0), Fraction(1), Fraction(0)], [Fraction(0), Fraction(0), Fraction(-2)]],
        [[Fraction(0), Fraction(1), Fraction(0)], [Fraction(1), Fraction(0), Fraction(0)], [Fraction(0), Fraction(0), Fraction(0)]],
        [[Fraction(0), Fraction(0), Fraction(0)], [Fraction(0), Fraction(0), Fraction(1)], [Fraction(0), Fraction(1), Fraction(0)]],
        [[Fraction(0), Fraction(0), Fraction(1)], [Fraction(0), Fraction(0), Fraction(0)], [Fraction(1), Fraction(0), Fraction(0)]],
    ]
    gram_diag = [mat_tr_q(mat_mul_q(mat_T(x), x)) for x in F_basis]
    require(gram_diag == [Fraction(2), Fraction(6), Fraction(2), Fraction(2), Fraction(2)], "gram_diag mismatch")
    G_mat = [[gram_diag[i] if i == j else Fraction(0) for j in range(5)] for i in range(5)]

    group = []
    for perm in itertools.permutations(range(3)):
        for signs in itertools.product([-1, 1], repeat=3):
            R = [[Fraction(signs[i]) if j == perm[i] else Fraction(0) for j in range(3)] for i in range(3)]
            RT = mat_T(R)
            D = []
            for a in range(5):
                row = []
                for b in range(5):
                    RFbRT = mat_mul_q(mat_mul_q(R, F_basis[b]), RT)
                    row.append(mat_tr_q(mat_mul_q(mat_T(F_basis[a]), RFbRT)) / gram_diag[a])
                D.append(row)
            group.append((R, D))
    require(len(group) == 48, f"Expected 48 O_h elements, got {len(group)}")
    idx = {tuple(tuple(r) for r in R): D for R, D in group}
    for R, D in group:
        require(mat_mul_q(mat_mul_q(mat_T(D), G_mat), D) == G_mat, "Gram not preserved")
        for S, E in group:
            RS = mat_mul_q(R, S)
            require(idx[tuple(tuple(r) for r in RS)] == mat_mul_q(D, E), "Group homomorphism failed")

    # Full 25D commutant
    comm_rows = []
    for _, D in group:
        for i in range(5):
            for j in range(5):
                row = [Fraction(0)] * 25
                for k in range(5):
                    row[k * 5 + j] += D[i][k]
                    row[i * 5 + k] -= D[k][j]
                if any(x != 0 for x in row):
                    comm_rows.append(row)
    comm_basis = nullspace_q(comm_rows, 25)
    require(len(comm_basis) == 2, f"Expected commutant dim 2, got {len(comm_basis)}")

    # Characters & projectors
    chi_E = [D[0][0] + D[1][1] for _, D in group]
    chi_T = [D[2][2] + D[3][3] + D[4][4] for _, D in group]
    require(sum(c * c for c in chi_E) == 48, "chi_E irreducibility check failed")
    require(sum(c * c for c in chi_T) == 48, "chi_T irreducibility check failed")
    require(sum(a * b for a, b in zip(chi_E, chi_T)) == 0, "chi_E/chi_T orthogonality failed")

    # Oriented [100] C4v little group
    little = [(R, D) for R, D in group if R[0][0] == 1 and R[1][0] == 0 and R[2][0] == 0]
    require(len(little) == 8, f"Expected |C4v|=8, got {len(little)}")

    # Compare against submitted algebra.json
    alg_json = json.loads((DATA / "algebra.json").read_text())
    require(alg_json["group_order"] == 48, "algebra.json group_order mismatch")
    require(alg_json["full_commutant_dimension"] == 2, "algebra.json commutant dim mismatch")
    require(len(alg_json["group"]) == 48, "algebra.json group len mismatch")
    for (R, D), rec in zip(group, alg_json["group"]):
        R_sub = [[Fraction(x) for x in row] for row in rec["R"]]
        D_sub = [[Fraction(x) for x in row] for row in rec["D_F"]]
        require(R == R_sub and D == D_sub, "algebra.json matrix mismatch")

    # 10 orbit bases (15 symmetric bilinears)
    sym_pairs = [(i, j) for i in range(5) for j in range(i, 5)]
    require(len(sym_pairs) == 15, "sym_pairs len mismatch")

    def inv_bilinears(ds):
        rows = []
        for D in ds:
            for p in range(5):
                for q in range(5):
                    row = [Fraction(0)] * 15
                    for k_idx, (i, j) in enumerate(sym_pairs):
                        val = D[i][p] * D[j][q] + (D[j][p] * D[i][q] if i != j else 0)
                        if (p, q) == (i, j) or (q, p) == (i, j):
                            val -= 1
                        row[k_idx] = val
                    if any(x != 0 for x in row):
                        rows.append(row)
        ns = nullspace_q(rows, 15)
        mats = []
        for v in ns:
            M = [[Fraction(0)] * 5 for _ in range(5)]
            for k_idx, (i, j) in enumerate(sym_pairs):
                M[i][j] = M[j][i] = v[k_idx]
            mats.append(M)
        return mats

    N_scale = [math.sqrt(float(g)) for g in gram_diag]
    D_orth = [
        [[float(D[i][j]) * N_scale[i] / N_scale[j] for j in range(5)] for i in range(5)]
        for _, D in group
    ]
    R_int = [[[int(x) for x in row] for row in R] for R, _ in group]

    orbit_dims = []
    operators = []
    for rec in alg_json["orbit_basis"]:
        a, b, c = rec["displacement"]
        stab = [D for R, D in group if [sum(R[i][j] * [a, b, c][j] for j in range(3)) for i in range(3)] == [a, b, c]]
        indep_mats = inv_bilinears(stab)
        sub_mats = [[[Fraction(x) for x in row] for row in m] for m in rec["rational_bilinear_basis"]]
        require(len(indep_mats) == len(sub_mats) == rec["dimension"], f"Orbit dim mismatch at {(a, b, c)}")

        def mat_to_vec15(M):
            return [M[i][j] for (i, j) in sym_pairs]

        r_ind = rank_q([mat_to_vec15(m) for m in indep_mats], 15)
        r_sub = rank_q([mat_to_vec15(m) for m in sub_mats], 15)
        r_uni = rank_q([mat_to_vec15(m) for m in indep_mats] + [mat_to_vec15(m) for m in sub_mats], 15)
        require(r_ind == r_sub == r_uni == len(indep_mats), f"Span mismatch at orbit {(a, b, c)}")
        orbit_dims.append(len(indep_mats))

        transports = {}
        for R, d in zip(R_int, D_orth):
            disp = tuple(sum(R[i][j] * [a, b, c][j] for j in range(3)) for i in range(3))
            transports.setdefault(disp, d)
        require(len(transports) == rec["orbit_size"], f"Orbit size mismatch at {(a, b, c)}")
        for j, m in enumerate(sub_mats):
            mn = [[float(m[r][s]) / (N_scale[r] * N_scale[s]) for s in range(5)] for r in range(5)]
            nf = frob_norm(mn)
            entries = []
            for r_vec, d in sorted(transports.items()):
                dm = mat_mul_f(mat_mul_f(d, mn), mat_T(d))
                entries.append((r_vec, dm))
            bound = len(entries) * nf
            entries = [(r_vec, [[x / bound for x in row] for row in h]) for r_vec, h in entries]
            relbound = max(1.0, sum(frob_norm(h) * float(sum(t * t for t in r_vec)) / 2.0 for r_vec, h in entries))
            operators.append(dict(id=f"{a}{b}{c}:{j}", rep=(a, b, c), entries=entries, derivative_bound=relbound))

    require(orbit_dims == [2, 4, 6, 4, 4, 9, 9, 6, 9, 4] and sum(orbit_dims) == 57, f"Unexpected orbit dims {orbit_dims}")
    print("[PASS] 2. Exact rational O_h algebra, 2304 products, 2D commutant, C_4v, 10 orbits (57 ops): EXACT SPAN MATCH")

    # 3. Verify perturbation_signs.csv (684 rows) and covariance.csv (114 rows)
    def sign_fn(seed, block, op_id):
        d = hashlib.sha256(f"{seed}:{block}:{op_id}".encode()).digest()
        return 1 if d[0] & 1 else -1

    signs_csv = read_csv(DATA / "perturbation_signs.csv")
    require(len(signs_csv) == 684, f"Expected 684 perturbation_signs rows, got {len(signs_csv)}")
    for row in signs_csv:
        require(int(row["sign"]) == sign_fn(int(row["seed"]), row["block"], row["operator"]), f"Sign mismatch {row}")

    def orbit_kernel(k, op, derivative=False):
        H = [[0.0] * 5 for _ in range(5)]
        for r_vec, M in op["entries"]:
            sc = math.cos(k[0] * r_vec[0] + k[1] * r_vec[1] + k[2] * r_vec[2])
            if derivative:
                sc -= 1.0
            for i in range(5):
                for j in range(5):
                    H[i][j] += sc * M[i][j]
        if derivative:
            rb = op["derivative_bound"]
            H = [[x / rb for x in row] for row in H]
        return H

    cov_csv = read_csv(DATA / "covariance.csv")
    require(len(cov_csv) == 114, f"Expected 114 covariance rows, got {len(cov_csv)}")
    cov_sub_map = {(r["operator"], r["derivative"] == "True"): float(r["covariance_error"]) for r in cov_csv}
    k_cov = [0.173, 0.291, 0.413]
    max_cov_err = 0.0
    max_cov_sub = 0.0
    for op in operators:
        for deriv in [False, True]:
            H = orbit_kernel(k_cov, op, deriv)
            err = 0.0
            for R, d in zip(R_int, D_orth):
                rk = [sum(R[i][j] * k_cov[j] for j in range(3)) for i in range(3)]
                Hr = orbit_kernel(rk, op, deriv)
                dHdT = mat_mul_f(mat_mul_f(d, H), mat_T(d))
                err = max(err, frob_diff(Hr, dHdT))
            max_cov_err = max(max_cov_err, err)
            sub_err = cov_sub_map[(op["id"], deriv)]
            max_cov_sub = max(max_cov_sub, sub_err)
            require(err < 1e-12 and sub_err < 1e-12, f"Covariance error exceeded 1e-12 for {op['id']} deriv={deriv}")
    print(f"[PASS] 3. Perturbation signs (684/684) & O_h covariance (114/114, indep_max={max_cov_err:.3e}, sub_max={max_cov_sub:.3e})")

    # 4. Recompute ALL 51 models' spectra & compare against spectra.csv (2,241 rows),
    #    mode_counts.csv (49 rows), controls.csv (18 rows), nonlocal_foil.json
    tensors = [
        [[float(F_basis[a][i][j]) / N_scale[a] for j in range(3)] for i in range(3)]
        for a in range(5)
    ]
    I5 = [[1.0 if i == j else 0.0 for j in range(5)] for i in range(5)]
    PE = [[1.0 if i == j and i < 2 else 0.0 for j in range(5)] for i in range(5)]
    PT = [[1.0 if i == j and i >= 2 else 0.0 for j in range(5)] for i in range(5)]

    def add_mat(A, B, s=1.0):
        return [[A[i][j] + s * B[i][j] for j in range(len(A[0]))] for i in range(len(A))]

    def scale_mat(A, s):
        return [[s * x for x in row] for row in A]

    def divergence(k):
        sk = [math.sin(ki) for ki in k]
        return [[sum(sk[i] * tensors[a][i][j] for i in range(3)) for a in range(5)] for j in range(3)]

    def cluster_stencils(k):
        three = sum(abs(1.0 - 2.0 * complex(math.cos(ki), math.sin(ki)) + complex(math.cos(2 * ki), math.sin(2 * ki))) ** 2 for ki in k) / 12.0
        four = 0.0
        for i in range(3):
            for j in range(i + 1, 3):
                ei = complex(math.cos(k[i]), math.sin(k[i]))
                ej = complex(math.cos(k[j]), math.sin(k[j]))
                four += abs((1.0 - ei) * (1.0 - ej)) ** 2
        four /= 12.0
        return three, four

    c4v_U = {
        "A1": [[math.sqrt(3.0) / 2.0], [0.5], [0.0], [0.0], [0.0]],
        "B1": [[-0.5], [math.sqrt(3.0) / 2.0], [0.0], [0.0], [0.0]],
        "B2": [[0.0], [0.0], [0.0], [1.0], [0.0]],
        "E": [[0.0, 0.0], [0.0, 0.0], [1.0, 0.0], [0.0, 0.0], [0.0, 1.0]],
    }
    for name, U in c4v_U.items():
        P_loc = mat_mul_f(U, mat_T(U))
        P_json_F = [[float(Fraction(x)) for x in row] for row in alg_json["little_projectors"][name]]
        P_json = [[P_json_F[i][j] * N_scale[i] / N_scale[j] for j in range(5)] for i in range(5)]
        require(frob_diff(P_loc, P_json) < 1e-14, f"C4v projector mismatch {name}")

    SEEDS = [1103, 2207, 3301]
    EPSILONS = [0.01, 0.03, 0.10]
    SIZES = [8, 16, 32]
    DIRS = {"100": [1, 0, 0], "110": [1, 1, 0], "111": [1, 1, 1]}

    kernels = {
        "all5_linear": lambda k: (I5, scale_mat(I5, ell(k))),
        "Eg_only": lambda k: (I5, add_mat(scale_mat(I5, ell(k)), PT)),
        "T2g_only": lambda k: (I5, add_mat(scale_mat(I5, ell(k)), PE)),
        "massive": lambda k: (I5, add_mat(add_mat(scale_mat(I5, ell(k)), PE), PT, 2.0)),
        "cubic_split": lambda k: (I5, add_mat(scale_mat(PE, 1.2 * ell(k)), scale_mat(PT, 0.8 * ell(k)))),
        "divergence_mix": lambda k: (I5, add_mat(scale_mat(I5, ell(k)), mat_mul_f(mat_T(divergence(k)), divergence(k)), 0.8)),
        "rank2_z2_extra": lambda k: (I5, scale_mat(I5, ell(k) ** 2)),
    }
    for fam in ["massive_basis", "derivative_basis"]:
        for seed in SEEDS:
            for eps in EPSILONS:
                name = f"{fam}_s{seed}_e{eps:.2f}"
                def make_k(fam=fam, seed=seed, eps=eps):
                    def ker(k):
                        dA = [[0.0] * 5 for _ in range(5)]
                        dB = [[0.0] * 5 for _ in range(5)]
                        for op in operators:
                            sA = sign_fn(seed, "A", op["id"])
                            sB = sign_fn(seed, "B", op["id"])
                            hA = orbit_kernel(k, op, False)
                            hB = orbit_kernel(k, op, fam == "derivative_basis")
                            for i in range(5):
                                for j in range(5):
                                    dA[i][j] += sA * hA[i][j]
                                    dB[i][j] += sB * hB[i][j]
                        invn = 1.0 / len(operators)
                        A = add_mat(I5, dA, eps * invn)
                        baseB = ell(k) + (1.0 if fam == "massive_basis" else 0.0)
                        B = add_mat(scale_mat(I5, baseB), dB, eps * invn)
                        return A, B
                    return ker
                kernels[name] = make_k()
    for sector, P in [("Eg", PE), ("T2g", PT)]:
        for eps in EPSILONS:
            for s in [-1, 1]:
                kernels[f"mass_{sector}_{s:+d}_{eps:.2f}"] = lambda k, P=P, s=s, eps=eps: (I5, add_mat(scale_mat(I5, ell(k)), P, s * eps))
    for eps in EPSILONS:
        kernels[f"cluster34_{eps:.2f}"] = lambda k, eps=eps: (
            I5,
            add_mat(scale_mat(I5, ell(k)), add_mat(scale_mat(PE, cluster_stencils(k)[0]), scale_mat(PT, cluster_stencils(k)[1])), eps),
        )
    diag_comp = [[tensors[a][i][i] for a in range(5)] for i in range(3)]
    for seed, (se, st, sd) in zip(SEEDS, [(1, -1, 1), (-1, 1, -1), (1, 1, -1)]):
        for eps in EPSILONS:
            def make_tc(eps=eps, se=se, st=st, sd=sd):
                def ker(k):
                    w = [4.0 * math.sin(ki / 2.0) ** 2 for ki in k]
                    cub = [[sum(diag_comp[i][a] * w[i] * diag_comp[i][b] for i in range(3)) for b in range(5)] for a in range(5)]
                    B = add_mat(scale_mat(I5, ell(k)), add_mat(scale_mat(PE, ell(k) * se), scale_mat(PT, ell(k) * st)), eps)
                    B = add_mat(B, cub, eps * sd)
                    return I5, B
                return ker
            kernels[f"targeted_cubic_s{seed}_e{eps:.2f}"] = make_tc()

    require(len(kernels) == 49, f"Expected 49 tensor kernels, got {len(kernels)}")
    spectra_sub = read_csv(DATA / "spectra.csv")
    require(len(spectra_sub) == 2241, f"Expected 2241 spectra rows, got {len(spectra_sub)}")
    sub_map = {(r["model"], int(r["L"]), r["direction"], r["branch"]): r for r in spectra_sub}

    max_w2_diff = 0.0
    max_indep_res = 0.0
    max_indep_ortho = 0.0
    mode_counts_sub = {r["model"]: r for r in read_csv(DATA / "mode_counts.csv")}
    require(len(mode_counts_sub) == 49, f"Expected 49 mode_counts rows, got {len(mode_counts_sub)}")

    # Store independently recomputed spectra for downstream fits/anisotropy (no transitive reliance on spectra_sub!)
    indep_spectra = {}

    for name, ker in kernels.items():
        A0, B0 = ker([0.0, 0.0, 0.0])
        v0, _, r0, o0 = modes_real(A0, B0)
        max_indep_res = max(max_indep_res, r0)
        max_indep_ortho = max(max_indep_ortho, o0)
        mc = mode_counts_sub[name]
        stable_G = v0[0] >= -1e-12
        require(int(mc["gamma_gapless_count"]) == sum(abs(v) < 1e-12 for v in v0), f"gapless_count mismatch {name}")
        require(int(mc["gamma_unstable_count"]) == sum(v < -1e-12 for v in v0), f"unstable_count mismatch {name}")
        require((mc["stable_Gamma"] == "True") == stable_G, f"stable_Gamma mismatch {name}")
        require(abs(float(mc["min_gamma_omega2"]) - v0[0]) < 1e-13, f"min_gamma_omega2 mismatch {name}")

        # Gamma sector frequencies for gapless_at_Gamma tagging
        gamma_c4v = {}
        for cname, U in c4v_U.items():
            As0 = mat_mul_f(mat_T(U), mat_mul_f(A0, U))
            Bs0 = mat_mul_f(mat_T(U), mat_mul_f(B0, U))
            ev0, _, _, _ = modes_real(As0, Bs0)
            for idx_e, val0 in enumerate(ev0):
                bname = cname if len(ev0) == 1 else f"{cname}{idx_e}"
                gamma_c4v[bname] = val0

        for L in SIZES:
            for dname, dvec in DIRS.items():
                k = [2.0 * math.pi * x / L for x in dvec]
                k_norm = math.sqrt(sum(ki * ki for ki in k))
                A, B = ker(k)
                vals, _, rr, oo = modes_real(A, B)
                max_indep_res = max(max_indep_res, rr)
                max_indep_ortho = max(max_indep_ortho, oo)
                if dname == "100":
                    for cname, U in c4v_U.items():
                        As = mat_mul_f(mat_T(U), mat_mul_f(A, U))
                        Bs = mat_mul_f(mat_T(U), mat_mul_f(B, U))
                        ev, _, rs, os_ = modes_real(As, Bs)
                        max_indep_res = max(max_indep_res, rs)
                        max_indep_ortho = max(max_indep_ortho, os_)
                        for idx_e, val in enumerate(ev):
                            bname = cname if len(ev) == 1 else f"{cname}{idx_e}"
                            sub_w2 = float(sub_map[(name, L, dname, bname)]["omega2"])
                            max_w2_diff = max(max_w2_diff, abs(val - sub_w2))
                            g0 = gamma_c4v[bname]
                            omega_val = None if val < -1e-12 else math.sqrt(max(0.0, val))
                            indep_spectra[(name, L, dname, bname)] = dict(
                                k_norm=k_norm, omega2=val, omega=omega_val,
                                gapless_at_Gamma=(abs(g0) < 1e-12), stable_Gamma=stable_G,
                            )
                else:
                    for idx_e, val in enumerate(vals):
                        bname = str(idx_e)
                        sub_w2 = float(sub_map[(name, L, dname, bname)]["omega2"])
                        max_w2_diff = max(max_w2_diff, abs(val - sub_w2))
                        g0 = v0[idx_e]
                        omega_val = None if val < -1e-12 else math.sqrt(max(0.0, val))
                        indep_spectra[(name, L, dname, bname)] = dict(
                            k_norm=k_norm, omega2=val, omega=omega_val,
                            gapless_at_Gamma=(abs(g0) < 1e-12), stable_Gamma=stable_G,
                        )

    # Maxwell_spin1 and artificial_TT controls
    controls_sub = {(r["model"], int(r["L"]), r["direction"]): r for r in read_csv(DATA / "controls.csv")}
    require(len(controls_sub) == 18, f"Expected 18 controls rows, got {len(controls_sub)}")
    max_ctrl_w2_diff = 0.0
    for L in SIZES:
        for dname, dvec in DIRS.items():
            k = [2.0 * math.pi * x / L for x in dvec]
            k_norm = math.sqrt(sum(ki * ki for ki in k))
            el = ell(k)
            d_cplx = [complex(math.cos(ki) - 1.0, math.sin(ki)) for ki in k]
            d_norm2 = sum(abs(z) ** 2 for z in d_cplx)
            require(abs(d_norm2 - el) < 1e-14, "Maxwell d^H d != ell")
            for bname in (["E0", "E1"] if dname == "100" else ["0", "1"]):
                max_ctrl_w2_diff = max(max_ctrl_w2_diff, abs(el - float(sub_map[("Maxwell_spin1", L, dname, bname)]["omega2"])))
                indep_spectra[("Maxwell_spin1", L, dname, bname)] = dict(
                    k_norm=k_norm, omega2=el, omega=math.sqrt(el),
                    gapless_at_Gamma=True, stable_Gamma=True,
                )
            require(controls_sub[("Maxwell_spin1", L, dname)]["emergence_verdict"] == "CALIBRATION ONLY", "Maxwell verdict mismatch")
            D_div = divergence(k)
            DtD = mat_mul_f(mat_T(D_div), D_div)
            dv, du, rd, od = jacobi_eigh(DtD)
            max_indep_res = max(max_indep_res, rd)
            max_indep_ortho = max(max_indep_ortho, od)
            require(abs(dv[0]) < 1e-14 and abs(dv[1]) < 1e-14 and dv[2] > 1e-5, "TT nullspace rank != 2")
            for bname in (["B1", "B2"] if dname == "100" else ["0", "1"]):
                max_ctrl_w2_diff = max(max_ctrl_w2_diff, abs(el - float(sub_map[("artificial_TT", L, dname, bname)]["omega2"])))
                indep_spectra[("artificial_TT", L, dname, bname)] = dict(
                    k_norm=k_norm, omega2=el, omega=math.sqrt(el),
                    gapless_at_Gamma=True, stable_Gamma=True,
                )
            require(controls_sub[("artificial_TT", L, dname)]["emergence_verdict"] == "FAIL (imposed TT)", "TT verdict mismatch")
            require(controls_sub[("artificial_TT", L, dname)]["microscopic_emergence"] == "False", "TT emergence flag mismatch")

    require(len(indep_spectra) == 2241, f"Expected 2241 indep_spectra entries, got {len(indep_spectra)}")
    require(max_w2_diff < 1e-12, f"Spectra max_w2_diff {max_w2_diff:.3e} >= 1e-12")
    require(max_ctrl_w2_diff < 1e-12, f"Control max_ctrl_w2_diff {max_ctrl_w2_diff:.3e} >= 1e-12")
    require(max_indep_res < 1e-11 and max_indep_ortho < 1e-11, f"Independent eigensolver guard exceeded 1e-11")

    # Nonlocal foil check
    foil_sub = json.loads((DATA / "nonlocal_foil.json").read_text())
    ps = []
    for dname, dvec in DIRS.items():
        D_div = divergence([0.0001 * x for x in dvec])
        _, du, _, _ = jacobi_eigh(mat_mul_f(mat_T(D_div), D_div))
        U2 = [[du[i][j] for j in range(2)] for i in range(5)]
        ps.append(mat_mul_f(U2, mat_T(U2)))
    max_jump = max(frob_diff(p, q) for p in ps for q in ps)
    require(abs(max_jump - foil_sub["maximum_directional_jump"]) < 1e-12, "nonlocal_foil jump mismatch")
    print(f"[PASS] 4. All 51 models (2,241 spectra rows, 49 mode_counts, 18 controls, nonlocal_foil): "
          f"max|d(omega^2)|={max_w2_diff:.3e} (<1e-12), ctrl_diff={max_ctrl_w2_diff:.3e} (<1e-12), "
          f"indep_guard_res={max_indep_res:.3e}, ortho={max_indep_ortho:.3e}")

    # 5. Recompute ALL 492 fits.csv rows from INDEPENDENT spectra & 144 anisotropy.csv rows from INDEPENDENT fits!
    t_crit_df1 = math.tan(math.pi * (0.975 - 0.5))
    fits_sub = read_csv(DATA / "fits.csv")
    require(len(fits_sub) == 492, f"Expected 492 fits rows, got {len(fits_sub)}")
    grouped = {}
    for (m, L, d, b), rec in indep_spectra.items():
        if rec["omega"] is not None and rec["omega"] > 0.0 and rec["gapless_at_Gamma"]:
            grouped.setdefault((m, d, b), []).append((L, rec))
    max_z_diff = 0.0
    max_ci_diff = 0.0
    max_c_diff = 0.0
    ci_outside = []
    vel_app_despite_ci = []
    indep_fits = []
    for frow in fits_sub:
        key = (frow["model"], frow["direction"], frow["branch"])
        grp = sorted(grouped[key], key=lambda pair: pair[0])
        require(len(grp) == 3, f"Expected 3 sizes for fit {key}")
        ks = [pair[1]["k_norm"] for pair in grp]
        ws = [pair[1]["omega"] for pair in grp]
        xs = [math.log(k) for k in ks]
        ys = [math.log(w) for w in ws]
        xbar, ybar = sum(xs) / 3.0, sum(ys) / 3.0
        sxx = sum((x - xbar) ** 2 for x in xs)
        z_est = sum((x - xbar) * (y - ybar) for x, y in zip(xs, ys)) / sxx
        alpha = ybar - z_est * xbar
        res_y = [y - (alpha + z_est * x) for x, y in zip(xs, ys)]
        se = math.sqrt(sum(e * e for e in res_y) / sxx)
        hw = t_crit_df1 * se
        ci_lo, ci_hi = z_est - hw, z_est + hw
        max_z_diff = max(max_z_diff, abs(z_est - float(frow["z"])))
        max_ci_diff = max(max_ci_diff, abs(ci_lo - float(frow["nominal_95_low"])), abs(ci_hi - float(frow["nominal_95_high"])))
        vel_app = (0.90 <= z_est <= 1.10) and all(pair[1]["stable_Gamma"] for pair in grp)
        require(vel_app == (frow["velocity_applicable"] == "True"), f"velocity_applicable mismatch for {key}")
        c_est = None
        if vel_app:
            v2 = [(w / k) ** 2 for w, k in zip(ws, ks)]
            k2 = [k * k for k in ks]
            c2q = polyfit_deg(k2, v2, 2)[0]
            c_est = math.sqrt(max(0.0, c2q))
            max_c_diff = max(max_c_diff, abs(c_est - float(frow["c_extrapolated"])))
        indep_fits.append(dict(
            model=frow["model"], direction=frow["direction"], branch=frow["branch"],
            velocity_applicable=vel_app, c_extrapolated=c_est,
        ))
        if frow["model"] != "rank2_z2_extra" and (ci_lo < 0.90 or ci_hi > 1.10):
            ci_outside.append((frow["model"], frow["direction"], frow["branch"], z_est, ci_lo, ci_hi, vel_app))
            if vel_app:
                vel_app_despite_ci.append(frow["model"])

    aniso_sub = read_csv(DATA / "anisotropy.csv")
    require(len(aniso_sub) == 144, f"Expected 144 anisotropy rows, got {len(aniso_sub)}")
    max_aniso_diff = 0.0
    models_f = sorted({r["model"] for r in indep_fits})
    re_aniso = {}
    for m in models_f:
        dmap = {
            d: sorted([r for r in indep_fits if r["model"] == m and r["direction"] == d and r["velocity_applicable"]],
                      key=lambda r: r["c_extrapolated"])
            for d in ["100", "110", "111"]
        }
        if not all(len(dmap[d]) == len(dmap["100"]) > 0 for d in ["100", "110", "111"]):
            continue
        b1 = next((r for r in dmap["100"] if r["branch"] == "B1"), None)
        b2 = next((r for r in dmap["100"] if r["branch"] == "B2"), None)
        biref = abs(b1["c_extrapolated"] - b2["c_extrapolated"]) / (0.5 * (b1["c_extrapolated"] + b2["c_extrapolated"])) if b1 and b2 else None
        for rank, ref in enumerate(dmap["100"]):
            c100 = ref["c_extrapolated"]
            r110 = c100 / dmap["110"][rank]["c_extrapolated"]
            r111 = c100 / dmap["111"][rank]["c_extrapolated"]
            re_aniso[(m, rank)] = (r110, r111, biref)
    for arow in aniso_sub:
        r110, r111, biref = re_aniso[(arow["model"], int(arow["spectral_velocity_rank"]))]
        max_aniso_diff = max(max_aniso_diff, abs(r110 - float(arow["c100_over_c110"])), abs(r111 - float(arow["c100_over_c111"])))
        if biref is not None:
            max_aniso_diff = max(max_aniso_diff, abs(biref - float(arow["B1_B2_birefringence"])))
    require(max_z_diff < 1e-12, f"Fits max_z_diff {max_z_diff:.3e} >= 1e-12")
    require(max_ci_diff < 1e-12, f"Fits max_ci_diff {max_ci_diff:.3e} >= 1e-12")
    require(max_c_diff < 1e-12, f"Fits max_c_diff {max_c_diff:.3e} >= 1e-12")
    require(max_aniso_diff < 1e-12, f"Anisotropy max_diff {max_aniso_diff:.3e} >= 1e-12")
    print(f"[PASS] 5. Fits (492/492 from indep spectra: max_z={max_z_diff:.3e}, max_ci={max_ci_diff:.3e}, max_c={max_c_diff:.3e}) "
          f"& Anisotropy (144/144 from indep fits: max_diff={max_aniso_diff:.3e}, all <1e-12)")
    print(f"       [FINDING] Non-z=2 fit rows with nominal 95% CI outside [0.90, 1.10]: {len(ci_outside)} rows "
          f"(models: {sorted(set(x[0] for x in ci_outside))}; all had velocity_applicable=True: {len(vel_app_despite_ci)} rows)")

    # 6. Conservation check: independently verify ALL 147 rows of conservation.csv!
    cons_sub = read_csv(DATA / "conservation.csv")
    require(len(cons_sub) == 147, f"Expected 147 conservation rows, got {len(cons_sub)}")
    max_cons_sub = max(float(r["max_relative_energy_drift"]) for r in cons_sub)
    max_indep_drift = 0.0
    max_indep_gen_res = 0.0
    max_indep_inv_res = 0.0
    I2 = [[1.0, 0.0], [0.0, 1.0]]
    for crow in cons_sub:
        tag = crow["model"]
        mname, ltag, dtag = tag.split(":")
        L = int(ltag[1:])
        dname = dtag[1:]
        k = [2.0 * math.pi * x / L for x in DIRS[dname]]
        if mname in ("Maxwell_spin1", "artificial_TT"):
            A = I2
            B = scale_mat(I2, ell(k))
            n = 2
        else:
            A, B = kernels[mname](k)
            n = 5
        require(n == int(crow["n"]), f"Conservation n mismatch for {tag}")
        dt = float(crow["dt"])
        steps = int(crow["steps"])
        G = [[0.0] * (2 * n) for _ in range(2 * n)]
        M = [[0.0] * (2 * n) for _ in range(2 * n)]
        for i in range(n):
            for j in range(n):
                G[i][n + j] = A[i][j]
                G[n + i][j] = -B[i][j]
                M[i][j] = B[i][j]
                M[n + i][n + j] = A[i][j]
        # Canonical generator check: M G + G^T M = 0
        MG = mat_mul_f(M, G)
        gen_res = frob_norm([[MG[i][j] + MG[j][i] for j in range(2 * n)] for i in range(2 * n)]) / max(1.0, frob_norm(M))
        max_indep_gen_res = max(max_indep_gen_res, gen_res)
        LHS = [[(1.0 if i == j else 0.0) - 0.5 * dt * G[i][j] for j in range(2 * n)] for i in range(2 * n)]
        RHS = [[(1.0 if i == j else 0.0) + 0.5 * dt * G[i][j] for j in range(2 * n)] for i in range(2 * n)]
        step = solve_linear(LHS, RHS)
        StMS = mat_mul_f(mat_T(step), mat_mul_f(M, step))
        inv_res = frob_diff(StMS, M) / max(1.0, frob_norm(M))
        max_indep_inv_res = max(max_indep_inv_res, inv_res)
        x = [(i + 1.0) / (2.0 * n) for i in range(2 * n)]

        def energy(v):
            return 0.5 * sum(v[i] * M[i][j] * v[j] for i in range(2 * n) for j in range(2 * n))

        e0 = energy(x)
        drift = 0.0
        for _ in range(steps):
            x = [sum(step[i][j] * x[j] for j in range(2 * n)) for i in range(2 * n)]
            drift = max(drift, abs(energy(x) - e0) / max(1.0, abs(e0)))
        max_indep_drift = max(max_indep_drift, drift)
    require(max_cons_sub <= 1e-6 and max_indep_drift <= 1e-6, "Conservation drift > 1e-6")
    require(max_indep_gen_res < 1e-13 and max_indep_inv_res < 1e-13, "Conservation algebraic invariant residual >= 1e-13")
    print(f"[PASS] 6. Conservation (all 147/147 rows independently integrated: sub_max={max_cons_sub:.3e}, "
          f"indep_max={max_indep_drift:.3e} <= 1e-6, gen_res={max_indep_gen_res:.3e}, inv_res={max_indep_inv_res:.3e})")

    # 7. Ritz truncation check (all 20 rows of truncation.csv via parity-split tridiagonal Jacobi)
    trunc_sub = read_csv(DATA / "truncation.csv")
    require(len(trunc_sub) == 20, f"Expected 20 truncation rows, got {len(trunc_sub)}")
    max_trunc_diff = 0.0
    for trow in trunc_sub:
        L = int(trow["L"])
        D = int(trow["cutoff"])
        w = 2.0 * math.sin(math.pi / L) if L else 0.001
        m = D // 2
        He = [[0.0] * m for _ in range(m)]
        Ho = [[0.0] * m for _ in range(m)]
        for idx_p in range(m):
            ne = 2 * idx_p
            no = 2 * idx_p + 1
            He[idx_p][idx_p] = (1.0 + w * w) * (2 * ne + 1) / 4.0
            Ho[idx_p][idx_p] = (1.0 + w * w) * (2 * no + 1) / 4.0
            if idx_p + 1 < m:
                pe = (w * w - 1.0) * math.sqrt((ne + 1) * (ne + 2)) / 4.0
                po = (w * w - 1.0) * math.sqrt((no + 1) * (no + 2)) / 4.0
                He[idx_p][idx_p + 1] = He[idx_p + 1][idx_p] = pe
                Ho[idx_p][idx_p + 1] = Ho[idx_p + 1][idx_p] = po
        eve, _, _, _ = jacobi_eigh(He)
        evo, _, _, _ = jacobi_eigh(Ho)
        e0_ind = eve[0]
        gap_ind = evo[0] - eve[0]
        max_trunc_diff = max(max_trunc_diff, abs(e0_ind - float(trow["ground_energy"])), abs(gap_ind - float(trow["first_gap"])))
    require(max_trunc_diff < 1e-12, f"Truncation max_diff {max_trunc_diff:.3e} >= 1e-12")
    print(f"[PASS] 7. Ritz truncation (20/20 rows independently verified via parity-split tridiagonal solver, max_diff={max_trunc_diff:.3e} < 1e-12)")

    # 8. Schema/threshold consistency checks on committed diagnostic logs (NOT re-executed via NumPy)
    eig_diag = read_csv(DATA / "eigensolver_diagnostics.csv")
    require(len(eig_diag) == 4879, f"Expected 4879 eigensolver_diagnostics rows, got {len(eig_diag)}")
    max_sub_res = 0.0
    max_sub_ortho = 0.0
    for erow in eig_diag:
        rv = float(erow["residual"])
        ov = float(erow["orthogonality"])
        mn = float(erow["min_eigenvalue"])
        mx = float(erow["max_eigenvalue"])
        require(all(math.isfinite(x) for x in (rv, ov, mn, mx)), f"Nonfinite eigensolver diagnostic {erow}")
        require(rv < 1e-11 and ov < 1e-11, f"Committed eigensolver guard exceeded 1e-11: {erow}")
        max_sub_res = max(max_sub_res, rv)
        max_sub_ortho = max(max_sub_ortho, ov)
    gst = json.loads((DATA / "guard_self_test.json").read_text())
    require(len(gst) == 6 and all(x["rejected"] is True for x in gst), "guard_self_test.json consistency failed")
    ver_json = json.loads((DATA / "verification.json").read_text())
    require(ver_json["status"] == "PASS" and ver_json["eigensolver_rows"] == 4879, "verification.json consistency failed")
    require(len(ver_json["process_failure_injections"]) == 6 and all(x["returncode"] == 1 for x in ver_json["process_failure_injections"]),
            "verification.json process_failure_injections consistency failed")
    print(f"[CONSISTENCY-ONLY] 8. Committed logs (not re-executed via NumPy): eigensolver_diagnostics.csv (4,879 rows, "
          f"max_res={max_sub_res:.3e}, max_ortho={max_sub_ortho:.3e} < 1e-11), guard_self_test.json (6/6), verification.json (PASS)")

    # 9. Adversarial Diagnostics:
    #    (a) Realized perturbation norms across ALL 3 seeds and 10 momenta (L in {8,16,32} x 3 rays + X)
    #    (b) BZ-wide minimum omega^2 grid check across all 43 stable_Gamma=True models
    print("-" * 72)
    print("ADVERSARIAL DIAGNOSTICS")
    probe_momenta = [
        (f"L{L} [{dname}]", [2.0 * math.pi * x / L for x in dvec])
        for L in SIZES for dname, dvec in DIRS.items()
    ] + [("X [100]", [math.pi, 0.0, 0.0])]
    for fam in ["massive_basis", "derivative_basis"]:
        a_vals = []
        b_vals = []
        for seed in SEEDS:
            for klabel, kp in probe_momenta:
                el_p = ell(kp)
                dA = [[0.0] * 5 for _ in range(5)]
                dB = [[0.0] * 5 for _ in range(5)]
                for op in operators:
                    sA = sign_fn(seed, "A", op["id"])
                    sB = sign_fn(seed, "B", op["id"])
                    hA = orbit_kernel(kp, op, False)
                    hB = orbit_kernel(kp, op, fam == "derivative_basis")
                    for i in range(5):
                        for j in range(5):
                            dA[i][j] += sA * hA[i][j] / len(operators)
                            dB[i][j] += sB * hB[i][j] / len(operators)
                evA, _, _, _ = jacobi_eigh(dA)
                evB, _, _, _ = jacobi_eigh(dB)
                normA = max(abs(x) for x in evA)
                normB = max(abs(x) for x in evB) / (el_p if fam == "derivative_basis" else 1.0)
                a_vals.append((normA, seed, klabel))
                b_vals.append((normB, seed, klabel))
        a_min, a_max = min(a_vals), max(a_vals)
        b_min, b_max = min(b_vals), max(b_vals)
        b_den = "eps*ell" if fam == "derivative_basis" else "eps"
        print(f"  [REALIZED NORM SWEEP] {fam} (3 seeds x 10 momenta):")
        print(f"    ||dA||_2/eps     : min={a_min[0]:.5f} (s{a_min[1]}, {a_min[2]}) .. max={a_max[0]:.5f} (s{a_max[1]}, {a_max[2]})")
        print(f"    ||dB||_2/{b_den:7s} : min={b_min[0]:.5f} (s{b_min[1]}, {b_min[2]}) .. max={b_max[0]:.5f} (s{b_max[1]}, {b_max[2]})")

    bz_grid = [[math.pi * a / 4.0, math.pi * b / 4.0, math.pi * c / 4.0]
               for a in range(5) for b in range(a + 1) for c in range(b + 1)]
    min_bz_all = float("inf")
    for name, ker in kernels.items():
        if mode_counts_sub[name]["stable_Gamma"] != "True":
            continue
        for k in bz_grid:
            A, B = ker(k)
            vals, _, _, _ = modes_real(A, B)
            if vals[0] < min_bz_all:
                min_bz_all = vals[0]
    require(min_bz_all >= -1e-13, f"BZ instability found: min_omega2={min_bz_all}")
    print(f"  [BZ STABILITY CHECK] All 43 stable_Gamma=True models on 35-point irreducible BZ octant: min_omega2 = {min_bz_all:.3e} (>=0)")

    # 10. Computational Counterexample / Loophole Verifications (Attempts A, B, C, D only)
    #     (Attempts E and F are analytic / literature derivations and are not computed here.)
    print("-" * 72)
    print("COUNTEREXAMPLE / LOOPHOLE VERIFICATIONS (ATTEMPTS A-D COMPUTED; E-F ANALYTIC ONLY)")

    # Attempt A: T-breaking q-p bilinears at Gamma
    skew_rows = list(comm_rows)
    for i in range(5):
        for j in range(i, 5):
            row = [Fraction(0)] * 25
            row[i * 5 + j] += gram_diag[i]
            row[j * 5 + i] += gram_diag[j]
            skew_rows.append(row)
    skew_comm = nullspace_q(skew_rows, 25)
    require(len(skew_comm) == 0, f"Expected skew_comm dim 0, got {len(skew_comm)}")
    # Explicit numerical verification of 10x10 symplectic flow matrix Omega*M(0) with nonzero c_E, c_T:
    # M(0) = [[B, C], [C, A]] with A=a_E P_E + a_T P_T, B=b_E P_E + b_T P_T, C=c_E P_E + c_T P_T.
    # Verify det(lambda I_10 - Omega M(0)) = (lambda^2 + a_E b_E - c_E^2)^2 (lambda^2 + a_T b_T - c_T^2)^3,
    # and at the softening boundary a_E b_E = c_E^2, a_T b_T = c_T^2, (Omega M(0))^2 = 0 (all 10 eigenvalues zero).
    def build_symp_flow(aE, bE, cE, aT, bT, cT):
        # Omega = [[0, I5], [-I5, 0]], M = [[B, C], [C, A]] -> Omega M = [[C, A], [-B, -C]]
        G10 = [[0.0] * 10 for _ in range(10)]
        for i in range(5):
            a, b, c = (aE, bE, cE) if i < 2 else (aT, bT, cT)
            G10[i][i] = c
            G10[i][5 + i] = a
            G10[5 + i][i] = -b
            G10[5 + i][5 + i] = -c
        return G10

    G_gen = build_symp_flow(2.0, 3.0, 1.0, 3.0, 5.0, 2.0)  # w_E^2 = 5, w_T^2 = 11
    for lam in [0.5, 1.7, 2.3]:
        lhs = det_float([[(lam if i == j else 0.0) - G_gen[i][j] for j in range(10)] for i in range(10)])
        rhs = ((lam * lam + 5.0) ** 2) * ((lam * lam + 11.0) ** 3)
        require(abs(lhs - rhs) / max(1.0, abs(rhs)) < 1e-13, "T-breaking symplectic det identity failed")
    G_soft = build_symp_flow(2.0, 0.5, 1.0, 4.0, 0.25, 1.0)  # a_E b_E = c_E^2 = 1, a_T b_T = c_T^2 = 1
    G_soft2 = mat_mul_f(G_soft, G_soft)
    require(frob_norm(G_soft2) < 1e-15, "T-breaking softened flow matrix is not nilpotent of index 2")
    print(f"  [ATTEMPT A — T-breaking q-p] Exact skew-adjoint O_h commutant dim = {len(skew_comm)} (0); "
          f"full commutant dim = {len(comm_basis)} (2: P_E, P_T); 10x10 symplectic det identity & nilpotent softening ||(Omega M)^2||_F={frob_norm(G_soft2):.1e} verified.")

    # Attempt B: Real exact rational computation for auxiliary A_1g, T_1u, and repeated m_E E_g + m_T T_2g!
    # 1) C_4v [100] character inner products of A_1g (1D) and T_1u (3D, matrix R) with A_1, B_1, B_2, E
    c4v_B1_chars = []
    c4v_B2_chars = []
    c4v_A1_chars = []
    c4v_E_chars = []
    for R, D in little:
        g_idx = group.index((R, D))
        D_o = D_orth[g_idx]
        c4v_A1_chars.append(Fraction(int(round(sum(c4v_U["A1"][i][0] * sum(D_o[i][j] * c4v_U["A1"][j][0] for j in range(5)) for i in range(5))))))
        c4v_B1_chars.append(Fraction(int(round(sum(c4v_U["B1"][i][0] * sum(D_o[i][j] * c4v_U["B1"][j][0] for j in range(5)) for i in range(5))))))
        c4v_B2_chars.append(D[3][3])
        c4v_E_chars.append(D[2][2] + D[4][4])
    chi_A1g_c4v = [Fraction(1) for _ in little]
    chi_T1u_c4v = [mat_tr_q(R) for R, _ in little]
    m_A1g_B1 = sum(a * b for a, b in zip(chi_A1g_c4v, c4v_B1_chars)) / 8
    m_A1g_B2 = sum(a * b for a, b in zip(chi_A1g_c4v, c4v_B2_chars)) / 8
    m_A1g_A1 = sum(a * b for a, b in zip(chi_A1g_c4v, c4v_A1_chars)) / 8
    m_T1u_B1 = sum(a * b for a, b in zip(chi_T1u_c4v, c4v_B1_chars)) / 8
    m_T1u_B2 = sum(a * b for a, b in zip(chi_T1u_c4v, c4v_B2_chars)) / 8
    m_T1u_A1 = sum(a * b for a, b in zip(chi_T1u_c4v, c4v_A1_chars)) / 8
    m_T1u_E = sum(a * b for a, b in zip(chi_T1u_c4v, c4v_E_chars)) / 8
    require((m_A1g_B1, m_A1g_B2, m_A1g_A1) == (0, 0, 1), "A_1g C_4v subduction mismatch")
    require((m_T1u_B1, m_T1u_B2, m_T1u_A1, m_T1u_E) == (0, 0, 1, 1), "T_1u C_4v subduction mismatch")

    # 2) Exact rational O_h commutant dimensions for A_1g + E_g + T_2g (6D) and T_1u + E_g + T_2g (8D)
    rep_A1g_ET = []
    rep_T1u_ET = []
    rep_Eg = []
    rep_T2g = []
    for R, D in group:
        D6 = [[Fraction(1 if i == 0 and j == 0 else (D[i - 1][j - 1] if i > 0 and j > 0 else 0)) for j in range(6)] for i in range(6)]
        D8 = [[Fraction(R[i][j] if i < 3 and j < 3 else (D[i - 3][j - 3] if i >= 3 and j >= 3 else 0)) for j in range(8)] for i in range(8)]
        rep_A1g_ET.append(D6)
        rep_T1u_ET.append(D8)
        rep_Eg.append([[D[i][j] for j in range(2)] for i in range(2)])
        rep_T2g.append([[D[i][j] for j in range(2, 5)] for i in range(2, 5)])
    comm_6 = commutant_basis_q(rep_A1g_ET)
    comm_8 = commutant_basis_q(rep_T1u_ET)
    require(len(comm_6) == 3, f"Expected A_1g+E_g+T_2g commutant dim 3, got {len(comm_6)}")
    require(len(comm_8) == 3, f"Expected T_1u+E_g+T_2g commutant dim 3, got {len(comm_8)}")
    # Verify exact blockwise intertwiners for m_E E_g + m_T T_2g: Hom(E_g,E_g)=1, Hom(T_2g,T_2g)=1, Hom(E_g,T_2g)=0
    d_EE = intertwiner_dim_q(rep_Eg, rep_Eg)
    d_TT = intertwiner_dim_q(rep_T2g, rep_T2g)
    d_ET = intertwiner_dim_q(rep_Eg, rep_T2g)
    require((d_EE, d_TT, d_ET) == (1, 1, 0), f"Unexpected intertwiner dims {(d_EE, d_TT, d_ET)}")
    # Numerical 10x10 witness for 2E_g + 2T_2g: rank-1 M_E = v v^T (v=[1,2]) x I_2 + rank-1 M_T = w w^T (w=[2,-1]) x I_3
    # Zeroes one B1 and one B2 mode; must yield exactly 5 zero eigenvalues (2 in E_g + 3 in T_2g)
    B10 = [[0.0] * 10 for _ in range(10)]
    vE, vT = [1.0, 2.0], [2.0, -1.0]
    for a in range(2):
        for b in range(2):
            for c in range(2):
                B10[2 * a + c][2 * b + c] = vE[a] * vE[b]
    for a in range(2):
        for b in range(2):
            for c in range(3):
                B10[4 + 3 * a + c][4 + 3 * b + c] = vT[a] * vT[b]
    ev10, _, _, _ = jacobi_eigh(B10)
    n_zero_10 = sum(abs(x) < 1e-12 for x in ev10)
    require(n_zero_10 == 5, f"Expected 5 zero modes in 2E_g+2T_2g witness, got {n_zero_10}")
    print(f"  [ATTEMPT B — Auxiliary fields] Exact C_4v B1/B2 multiplicity in A_1g=({m_A1g_B1},{m_A1g_B2}) & T_1u=({m_T1u_B1},{m_T1u_B2}); "
          f"exact commutant dims: A_1g+E_g+T_2g={len(comm_6)}, T_1u+E_g+T_2g={len(comm_8)}; "
          f"Hom(E_g,E_g)={d_EE}, Hom(T_2g,T_2g)={d_TT}, Hom(E_g,T_2g)={d_ET}; 2E_g+2T_2g witness soft count={n_zero_10} (5).")

    # Attempt C: Explicit A_2g + A_2u (1D + 1D) O_h representation -> C_4v = B_1 + B_2, C_3v = A_2 + A_1
    def det3_q(R):
        return (R[0][0] * (R[1][1] * R[2][2] - R[1][2] * R[2][1])
                - R[0][1] * (R[1][0] * R[2][2] - R[1][2] * R[2][0])
                + R[0][2] * (R[1][0] * R[2][1] - R[1][1] * R[2][0]))

    def chi_A2u(R):
        prod = Fraction(1)
        for i in range(3):
            for j in range(3):
                if R[i][j] != 0:
                    prod *= R[i][j]
        return prod

    def chi_A2g(R):
        return chi_A2u(R) * det3_q(R)

    for R, _ in group:
        for S, _ in group:
            RS = mat_mul_q(R, S)
            require(chi_A2u(RS) == chi_A2u(R) * chi_A2u(S), "chi_A2u homomorphism failed")
            require(chi_A2g(RS) == chi_A2g(R) * chi_A2g(S), "chi_A2g homomorphism failed")
    c4x = [[Fraction(1), Fraction(0), Fraction(0)], [Fraction(0), Fraction(0), Fraction(-1)], [Fraction(0), Fraction(1), Fraction(0)]]
    sigz = [[Fraction(1), Fraction(0), Fraction(0)], [Fraction(0), Fraction(1), Fraction(0)], [Fraction(0), Fraction(0), Fraction(-1)]]
    require((chi_A2g(c4x), chi_A2g(sigz)) == (Fraction(-1), Fraction(1)), "A_2g C4v check failed")
    require((chi_A2u(c4x), chi_A2u(sigz)) == (Fraction(-1), Fraction(-1)), "A_2u C4v check failed")
    for (R, D), b1_c, b2_c in zip(little, c4v_B1_chars, c4v_B2_chars):
        require(chi_A2g(R) == b1_c and chi_A2u(R) == b2_c, "A_2g/A_2u full C4v match failed")
    c3 = [[Fraction(0), Fraction(1), Fraction(0)], [Fraction(0), Fraction(0), Fraction(1)], [Fraction(1), Fraction(0), Fraction(0)]]
    sig_xy = [[Fraction(0), Fraction(1), Fraction(0)], [Fraction(1), Fraction(0), Fraction(0)], [Fraction(0), Fraction(0), Fraction(1)]]
    require((chi_A2g(c3), chi_A2g(sig_xy)) == (Fraction(1), Fraction(-1)), "A_2g C3v check failed")
    require((chi_A2u(c3), chi_A2u(sig_xy)) == (Fraction(1), Fraction(1)), "A_2u C3v check failed")
    print("  [ATTEMPT C — A_2g + A_2u] Verified exact O_h 1D irreps: C_4v([100]) = B1 + B2 (exact 2 gapless z=1 modes), "
          "C_3v([111]) = A2 + A1 (NOT E; fails continuum spin-2).")

    # Attempt D: Explicit finite-range O_h-invariant B_X(k) >= 0 in C_regular isolating B1+B2 at X_x=(pi,0,0)
    def B_X(k):
        sx = [1.0 + math.cos(ki) for ki in k]
        cx = [1.0 - math.cos(ki) for ki in k]
        fx = sx[0] + cx[1] + cx[2]
        fy = sx[1] + cx[2] + cx[0]
        fz = sx[2] + cx[0] + cx[1]
        F = fx * fy * fz
        M = [[F if a == b else 0.0 for b in range(5)] for a in range(5)]
        for i in range(3):
            for a in range(5):
                for b in range(5):
                    M[a][b] += cx[i] * diag_comp[i][a] * diag_comp[i][b]
        M[2][2] += cx[0] + cx[1]
        M[3][3] += cx[1] + cx[2]
        M[4][4] += cx[2] + cx[0]
        return M

    Bx_k = B_X(k_cov)
    max_bx_cov = 0.0
    for R, d in zip(R_int, D_orth):
        rk = [sum(R[i][j] * k_cov[j] for j in range(3)) for i in range(3)]
        max_bx_cov = max(max_bx_cov, frob_diff(B_X(rk), mat_mul_f(mat_mul_f(d, Bx_k), mat_T(d))))
    require(max_bx_cov < 1e-13, f"B_X O_h covariance failed: {max_bx_cov}")

    hsp = {
        "Gamma (0,0,0)": [0.0, 0.0, 0.0],
        "X_x (pi,0,0)": [math.pi, 0.0, 0.0],
        "X_y (0,pi,0)": [0.0, math.pi, 0.0],
        "X_z (0,0,pi)": [0.0, 0.0, math.pi],
        "M (pi,pi,0)": [math.pi, math.pi, 0.0],
        "R (pi,pi,pi)": [math.pi, math.pi, math.pi],
    }
    for pname, kp in hsp.items():
        ev, _, _, _ = jacobi_eigh(B_X(kp))
        print(f"    B_X at {pname:15s}: omega^2 = {[round(x, 6) for x in ev]}")
    Bx_X = B_X([math.pi, 0.0, 0.0])
    c4v_X = {}
    for cname, U in c4v_U.items():
        ev, _, _, _ = jacobi_eigh(mat_mul_f(mat_T(U), mat_mul_f(Bx_X, U)))
        c4v_X[cname] = [round(x, 6) for x in ev]
    require(c4v_X["B1"] == [0.0] and c4v_X["B2"] == [0.0], f"B_X X_x B1/B2 not zero: {c4v_X}")
    require(abs(c4v_X["A1"][0] - 4.0 / 3.0) < 1e-5 and c4v_X["E"] == [2.0, 2.0], f"B_X X_x A1/E mismatch: {c4v_X}")
    q1, q2 = 0.01, 0.02
    ev1, _, _, _ = jacobi_eigh(B_X([math.pi + q1, 0.0, 0.0]))
    ev2, _, _, _ = jacobi_eigh(B_X([math.pi + q2, 0.0, 0.0]))
    z_X = math.log(math.sqrt(ev2[0]) / math.sqrt(ev1[0])) / math.log(q2 / q1)
    require(abs(z_X - 1.0) < 1e-4, f"B_X near-X z mismatch: {z_X}")
    print(f"  [ATTEMPT D — X-point valley in C_regular] O_h cov err={max_bx_cov:.2e}; C_4v at X_x={c4v_X}; "
          f"near-X_x z={z_X:.6f} (c=sqrt(8)). Isolates B1+B2 locally at X_x, but O_h forces 3 valleys = 6 global modes.")

    print("=" * 72)
    print(f"ALL INDEPENDENT VERIFICATION CHECKS COMPLETED SUCCESSFULLY in {time.perf_counter() - t0:.3f} s")


if __name__ == "__main__":
    main()
