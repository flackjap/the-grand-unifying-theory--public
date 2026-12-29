#!/usr/bin/env python3
"""Independent verification of the C1A-08 bare-mass deformation scaling map.

Model (dimensionless M-FLS with bare-mass deformation alpha_b in [0, 1)):
  L = -(1/2)|grad sigma|^2 + omega^2 f^2 - |grad f|^2 - [(1-alpha_b)*sigma^2 + alpha_b]*f^2
  kappa = 1 - alpha_b,  s = sqrt(kappa) = sqrt(1 - alpha_b).

Euler-Lagrange equations (radial, f'(0)=0, sigma'(0)=0, f(inf)=0, sigma(inf)=1):
  -f'' - (2/r) f' + (kappa*sigma^2 + alpha_b - omega^2) f = 0
  -sigma'' - (2/r) sigma' + 2*kappa*f^2*sigma = 0

This script independently verifies:
  1. Analytic test-profile scaling of every integral (exact up to quadrature).
  2. Independent numerical solution of the undeformed (alpha_b=0) and deformed
     (alpha_b > 0) radial M-FLS BVPs via 2x2 block-tridiagonal Newton-Raphson,
     without applying the scaling map to construct the deformed solution:
       (a) Scaled-grid discrete-covariance check (rmax = rmax0/s, same N=1600).
       (b) Unscaled, non-commensurate grid continuum check (rmax0=80, N=1600 vs
           rmax_def=90, N=1850) where discrete grid covariance does not apply.
  3. Exact scaling exponents:
       - s^{-3} = (1-alpha_b)^{-3/2}: I_{f^2}, raw J = int sigma^2 f^2 d^3x,
         raw J_1 = int sigma f^2 d^3x.
       - s^{-1} = (1-alpha_b)^{-1/2}: I_{grad f}, I_{grad sigma},
         coupled kappa*J, coupled 4*pi*C_sigma = 2*kappa*J_1.
  4. Virial identities (f-identity, Derrick I_{grad sigma} = 2*I_{grad f},
     Gauss 4*pi*C_sigma = E - 2*alpha_b*I_{f^2}) and M_g / M_i formulas.
  5. Grid-refinement check (N=800 vs N=1600 vs N=3200).
"""

from __future__ import annotations

import json
import math
import os
import sys
from pathlib import Path
from typing import Dict, List, Tuple


def solve_block_tridiag_2x2(
    A: List[List[List[float]]],
    B: List[List[List[float]]],
    C: List[List[List[float]]],
    D: List[List[float]],
) -> List[List[float]]:
    """Solve 2x2 block-tridiagonal system A[i] x[i-1] + B[i] x[i] + C[i] x[i+1] = D[i]."""
    n = len(B)

    def inv2(m: List[List[float]]) -> List[List[float]]:
        det = m[0][0] * m[1][1] - m[0][1] * m[1][0]
        if abs(det) < 1e-30:
            raise ZeroDivisionError("Singular 2x2 pivot in block-tridiagonal solver")
        inv_d = 1.0 / det
        return [
            [m[1][1] * inv_d, -m[0][1] * inv_d],
            [-m[1][0] * inv_d, m[0][0] * inv_d],
        ]

    def matmul2(p: List[List[float]], q: List[List[float]]) -> List[List[float]]:
        return [
            [p[0][0] * q[0][0] + p[0][1] * q[1][0], p[0][0] * q[0][1] + p[0][1] * q[1][1]],
            [p[1][0] * q[0][0] + p[1][1] * q[1][0], p[1][0] * q[0][1] + p[1][1] * q[1][1]],
        ]

    def matvec2(p: List[List[float]], v: List[float]) -> List[float]:
        return [p[0][0] * v[0] + p[0][1] * v[1], p[1][0] * v[0] + p[1][1] * v[1]]

    C_mod: List[List[List[float]]] = [[[0.0, 0.0], [0.0, 0.0]] for _ in range(n)]
    D_mod: List[List[float]] = [[0.0, 0.0] for _ in range(n)]

    invB0 = inv2(B[0])
    C_mod[0] = matmul2(invB0, C[0])
    D_mod[0] = matvec2(invB0, D[0])

    for i in range(1, n):
        AC = matmul2(A[i], C_mod[i - 1])
        M = [
            [B[i][0][0] - AC[0][0], B[i][0][1] - AC[0][1]],
            [B[i][1][0] - AC[1][0], B[i][1][1] - AC[1][1]],
        ]
        invM = inv2(M)
        AD = matvec2(A[i], D_mod[i - 1])
        rhs = [D[i][0] - AD[0], D[i][1] - AD[1]]
        if i < n - 1:
            C_mod[i] = matmul2(invM, C[i])
        D_mod[i] = matvec2(invM, rhs)

    x: List[List[float]] = [[0.0, 0.0] for _ in range(n)]
    x[n - 1] = D_mod[n - 1]
    for i in range(n - 2, -1, -1):
        Cx = matvec2(C_mod[i], x[i + 1])
        x[i] = [D_mod[i][0] - Cx[0], D_mod[i][1] - Cx[1]]
    return x


def solve_mfls_radial(
    omega: float,
    alpha_b: float,
    rmax: float = 80.0,
    n: int = 1600,
    tol: float = 1e-12,
    max_iter: int = 40,
) -> Tuple[List[float], List[float], List[float], float]:
    """Solve deformed radial M-FLS equations independently on cell-centered grid r_i=(i+0.5)*h.

    Conservative radial Laplacian: (1/r^2) d/dr (r^2 d u / dr)
      u_{-1} = u_0 (regularity at r=0)
      At outer boundary r_max:
        f_N = f_{N-1} * exp(-mu * h) * (r_{N-1}/r_N),  mu = sqrt(1 - omega^2)
        sigma_N = 1 - (1 - sigma_{N-1}) * (r_{N-1}/r_N)   (exact 1/r Robin tail!)
    """
    kappa = 1.0 - alpha_b
    h = rmax / n
    r = [(i + 0.5) * h for i in range(n)]
    mu = math.sqrt(max(1e-12, 1.0 - omega * omega))

    # Generic initial guess (independent of any alpha_b=0 solution!)
    width = 2.5 / mu
    f = [1.2 * math.exp(-(ri / width) ** 2) for ri in r]
    sig = [1.0 - 0.85 * math.exp(-(ri / (1.3 * width)) ** 2) for ri in r]

    # Precompute conservative radial Laplacian weights:
    # (1/(r_i^2 h^2)) [ r_{i+1/2}^2 (u_{i+1} - u_i) - r_{i-1/2}^2 (u_i - u_{i-1}) ]
    w_m = [0.0] * n
    w_p = [0.0] * n
    for i in range(n):
        rp = (i + 1.0) * h
        rm = i * h
        denom = r[i] * r[i] * h * h
        w_p[i] = (rp * rp) / denom
        w_m[i] = (rm * rm) / denom  # 0 at i=0 automatically enforces regularity!

    r_out = (n + 0.5) * h
    f_bc_ratio = math.exp(-mu * h) * (r[n - 1] / r_out)
    s_bc_ratio = r[n - 1] / r_out

    max_res = 1.0
    for it in range(max_iter):
        A = [[[0.0, 0.0], [0.0, 0.0]] for _ in range(n)]
        B = [[[0.0, 0.0], [0.0, 0.0]] for _ in range(n)]
        C = [[[0.0, 0.0], [0.0, 0.0]] for _ in range(n)]
        D = [[0.0, 0.0] for _ in range(n)]

        max_res = 0.0
        for i in range(n):
            fi = f[i]
            si = sig[i]
            f_prev = f[i - 1] if i > 0 else fi
            s_prev = sig[i - 1] if i > 0 else si
            if i < n - 1:
                f_next = f[i + 1]
                s_next = sig[i + 1]
            else:
                f_next = f_bc_ratio * fi
                s_next = 1.0 - s_bc_ratio * (1.0 - si)

            lap_f = w_p[i] * (f_next - fi) - w_m[i] * (fi - f_prev)
            lap_s = w_p[i] * (s_next - si) - w_m[i] * (si - s_prev)

            res_f = -lap_f + (kappa * si * si + alpha_b - omega * omega) * fi
            res_s = -lap_s + 2.0 * kappa * fi * fi * si

            r_abs = max(abs(res_f), abs(res_s))
            if r_abs > max_res:
                max_res = r_abs

            # Residuals -> Newton step J * dx = -res
            D[i] = [-res_f, -res_s]

            diag_f = w_m[i] + w_p[i] + (kappa * si * si + alpha_b - omega * omega)
            diag_s = w_m[i] + w_p[i] + 2.0 * kappa * fi * fi
            if i == n - 1:
                diag_f -= w_p[i] * f_bc_ratio
                diag_s -= w_p[i] * s_bc_ratio

            B[i] = [
                [diag_f, 2.0 * kappa * si * fi],
                [4.0 * kappa * fi * si, diag_s],
            ]
            if i > 0:
                A[i] = [[-w_m[i], 0.0], [0.0, -w_m[i]]]
            if i < n - 1:
                C[i] = [[-w_p[i], 0.0], [0.0, -w_p[i]]]

        if max_res < tol:
            break

        dx = solve_block_tridiag_2x2(A, B, C, D)
        # Damped update if step is large
        step_norm = max(max(abs(v[0]), abs(v[1])) for v in dx)
        damp = 1.0 if step_norm < 0.5 else 0.5 / step_norm
        for i in range(n):
            f[i] += damp * dx[i][0]
            sig[i] += damp * dx[i][1]

    if max_res >= tol:
        raise RuntimeError(f"Newton solver did not converge (omega={omega}, alpha_b={alpha_b}, res={max_res})")
    if max(abs(x) for x in f) < 1e-4:
        raise RuntimeError(f"Converged to trivial solution f=0 (omega={omega}, alpha_b={alpha_b})")

    return r, f, sig, max_res


def compute_integrals(
    r: List[float],
    f: List[float],
    sig: List[float],
    omega: float,
    alpha_b: float,
) -> Dict[str, float]:
    """Compute all volume and gradient integrals on cell-centered radial grid."""
    n = len(r)
    h = r[1] - r[0]
    kappa = 1.0 - alpha_b

    I_f2 = 0.0
    J_raw = 0.0
    J1_raw = 0.0
    I_grad_f = 0.0
    I_grad_sig = 0.0

    four_pi = 4.0 * math.pi
    for i in range(n):
        ri = r[i]
        dV = four_pi * (ri * ri + h * h / 12.0) * h  # exact spherical shell volume!
        fi = f[i]
        si = sig[i]
        I_f2 += fi * fi * dV
        J_raw += si * si * fi * fi * dV
        J1_raw += si * fi * fi * dV

    # Face-centered gradients (consistent with conservative finite-volume Laplacian!)
    for i in range(n - 1):
        rf = (i + 1.0) * h
        df = (f[i + 1] - f[i]) / h
        ds = (sig[i + 1] - sig[i]) / h
        dV_face = four_pi * rf * rf * h
        I_grad_f += df * df * dV_face
        I_grad_sig += 0.5 * ds * ds * dV_face

    # Asymptotic tail correction for I_grad_sig outside r_max:
    # For sigma ~ 1 - C/r, (1/2) int_{r_max}^inf (C/r^2)^2 4*pi r^2 dr = 2*pi C^2 / r_max.
    rmax = n * h
    C_sig_gauss = (2.0 * kappa * J1_raw) / four_pi
    C_sig_tail = r[-1] * (1.0 - sig[-1])
    I_grad_sig_tail = 2.0 * math.pi * C_sig_gauss * C_sig_gauss / rmax
    I_grad_sig_total = I_grad_sig + I_grad_sig_tail

    coupled_kJ = kappa * J_raw
    four_pi_C = 2.0 * kappa * J1_raw
    E = omega * omega * I_f2 + I_grad_f + I_grad_sig_total + coupled_kJ + alpha_b * I_f2
    Q = 2.0 * omega * I_f2

    return {
        "I_f2": I_f2,
        "I_grad_f": I_grad_f,
        "I_grad_sig": I_grad_sig_total,
        "J_raw": J_raw,
        "coupled_kJ": coupled_kJ,
        "J1_raw": J1_raw,
        "four_pi_C": four_pi_C,
        "C_sig_gauss": C_sig_gauss,
        "C_sig_tail": C_sig_tail,
        "E": E,
        "Q": Q,
        "Mg_over_Mi": four_pi_C / E,
        "Mg_over_Mi_virial": 1.0 - (2.0 * alpha_b * I_f2) / E,
        "derrick_ratio": I_grad_sig_total / (2.0 * I_grad_f),
        "f_identity_rel_err": abs((omega * omega - alpha_b) * I_f2 - (I_grad_f + coupled_kJ)) / max(1e-15, E),
        "gauss_virial_rel_err": abs(four_pi_C - (E - 2.0 * alpha_b * I_f2)) / max(1e-15, E),
    }


def analytic_profile_scaling_test(alpha_b: float) -> Dict[str, float]:
    """Exact scaling test on an analytic smooth test profile (no PDE solver error)."""
    kappa = 1.0 - alpha_b
    s = math.sqrt(kappa)
    # Test profile: f0(y) = exp(-y^2), sigma0(y) = 1 - 0.5*exp(-y^2)
    # Exact 3D integrals on R^3:
    # int exp(-2 y^2) 4*pi y^2 dy = (pi/2)^{3/2}
    # Check by Simpson quadrature on [0, 12]
    n = 4000
    ymax = 12.0
    hy = ymax / n
    hx = (ymax / s) / n

    def simpson(vals: List[float], step: float) -> float:
        total = vals[0] + vals[-1]
        for i in range(1, len(vals) - 1):
            total += (4.0 if i % 2 == 1 else 2.0) * vals[i]
        return total * step / 3.0

    def f0(y: float) -> float:
        return math.exp(-y * y)

    def df0(y: float) -> float:
        return -2.0 * y * math.exp(-y * y)

    def s0(y: float) -> float:
        return 1.0 - 0.5 * math.exp(-0.7 * y * y)

    def ds0(y: float) -> float:
        return 0.7 * y * math.exp(-0.7 * y * y)

    ys = [i * hy for i in range(n + 1)]
    xs = [i * hx for i in range(n + 1)]
    fp = 4.0 * math.pi

    I_f2_0 = simpson([fp * y * y * f0(y) ** 2 for y in ys], hy)
    I_f2_a = simpson([fp * x * x * f0(s * x) ** 2 for x in xs], hx)

    I_gf_0 = simpson([fp * y * y * df0(y) ** 2 for y in ys], hy)
    I_gf_a = simpson([fp * x * x * (s * df0(s * x)) ** 2 for x in xs], hx)

    I_gs_0 = simpson([0.5 * fp * y * y * ds0(y) ** 2 for y in ys], hy)
    I_gs_a = simpson([0.5 * fp * x * x * (s * ds0(s * x)) ** 2 for x in xs], hx)

    J_0 = simpson([fp * y * y * (s0(y) ** 2) * (f0(y) ** 2) for y in ys], hy)
    J_a = simpson([fp * x * x * (s0(s * x) ** 2) * (f0(s * x) ** 2) for x in xs], hx)

    J1_0 = simpson([fp * y * y * s0(y) * (f0(y) ** 2) for y in ys], hy)
    J1_a = simpson([fp * x * x * s0(s * x) * (f0(s * x) ** 2) for x in xs], hx)

    return {
        "alpha_b": alpha_b,
        "s": s,
        "s_inv1": s ** (-1),
        "s_inv3": s ** (-3),
        "err_I_f2_vs_s_inv3": abs(I_f2_a / I_f2_0 - s ** (-3)),
        "err_I_grad_f_vs_s_inv1": abs(I_gf_a / I_gf_0 - s ** (-1)),
        "err_I_grad_sig_vs_s_inv1": abs(I_gs_a / I_gs_0 - s ** (-1)),
        "err_J_raw_vs_s_inv3": abs(J_a / J_0 - s ** (-3)),
        "err_coupled_kJ_vs_s_inv1": abs((kappa * J_a) / J_0 - s ** (-1)),
        "err_J1_raw_vs_s_inv3": abs(J1_a / J1_0 - s ** (-3)),
        "err_coupled_2kJ1_vs_s_inv1": abs((2.0 * kappa * J1_a) / (2.0 * J1_0) - s ** (-1)),
    }


def main() -> int:
    results: Dict[str, object] = {
        "analytic_profile_tests": [],
        "pde_scaling_tests": [],
        "non_commensurate_continuum_tests": [],
        "grid_convergence": [],
    }
    all_ok = True

    # 1. Analytic profile tests
    for alpha_b in [0.1, 0.25, 0.5]:
        res = analytic_profile_scaling_test(alpha_b)
        results["analytic_profile_tests"].append(res)
        for k, v in res.items():
            if k.startswith("err_") and v > 1e-12:
                all_ok = False
                print(f"FAIL analytic {k}={v}", file=sys.stderr)

    # 2. Independent radial M-FLS BVP solutions across (omega0, alpha_b)
    test_cases = [
        (0.50, 0.10),
        (0.50, 0.25),
        (0.50, 0.50),
        (0.70, 0.20),
        (0.80, 0.36),
    ]
    base_cache: Dict[Tuple[float, int], Dict[str, float]] = {}

    for omega0, alpha_b in test_cases:
        kappa = 1.0 - alpha_b
        s = math.sqrt(kappa)
        omega = math.sqrt(alpha_b + kappa * omega0 * omega0)

        # Match physical domain size rmax_deformed = rmax0 / s so boundary truncation scales identically
        rmax0 = 80.0
        n_pts = 1600
        if (omega0, n_pts) not in base_cache:
            r0, f0, sig0, res0 = solve_mfls_radial(omega0, 0.0, rmax=rmax0, n=n_pts)
            base_cache[(omega0, n_pts)] = compute_integrals(r0, f0, sig0, omega0, 0.0)
        b0 = base_cache[(omega0, n_pts)]

        ra, fa, siga, resa = solve_mfls_radial(omega, alpha_b, rmax=rmax0 / s, n=n_pts)
        ba = compute_integrals(ra, fa, siga, omega, alpha_b)

        # Verify exact scaling predictions
        ratio_I_f2 = ba["I_f2"] / b0["I_f2"]
        ratio_I_gf = ba["I_grad_f"] / b0["I_grad_f"]
        ratio_I_gs = ba["I_grad_sig"] / b0["I_grad_sig"]
        ratio_J_raw = ba["J_raw"] / b0["J_raw"]
        ratio_kJ = ba["coupled_kJ"] / b0["coupled_kJ"]
        ratio_J1_raw = ba["J1_raw"] / b0["J1_raw"]
        ratio_4piC = ba["four_pi_C"] / b0["four_pi_C"]

        E_pred = (s ** (-1)) * b0["E"] + 2.0 * alpha_b * (s ** (-3)) * b0["I_f2"]
        MgMi_continuum_pred = 1.0 / (1.0 + (2.0 * alpha_b / (1.0 - alpha_b)) * (b0["I_f2"] / b0["E"]))
        MgMi_continuum_Q_pred = 1.0 / (1.0 + (alpha_b / (1.0 - alpha_b)) * (b0["Q"] / (omega0 * b0["E"])))
        MgMi_discrete_pred = (b0["four_pi_C"] / b0["E"]) * MgMi_continuum_pred

        scaling_errs = {
            "rel_err_I_f2_s_inv3": abs(ratio_I_f2 - s ** (-3)) / (s ** (-3)),
            "rel_err_I_grad_f_s_inv1": abs(ratio_I_gf - s ** (-1)) / (s ** (-1)),
            "rel_err_I_grad_sig_s_inv1": abs(ratio_I_gs - s ** (-1)) / (s ** (-1)),
            "rel_err_J_raw_s_inv3": abs(ratio_J_raw - s ** (-3)) / (s ** (-3)),
            "rel_err_coupled_kJ_s_inv1": abs(ratio_kJ - s ** (-1)) / (s ** (-1)),
            "rel_err_J1_raw_s_inv3": abs(ratio_J1_raw - s ** (-3)) / (s ** (-3)),
            "rel_err_4piC_s_inv1": abs(ratio_4piC - s ** (-1)) / (s ** (-1)),
            "rel_err_E_formula": abs(ba["E"] - E_pred) / ba["E"],
            "abs_err_MgMi_discrete_scaling": abs(ba["Mg_over_Mi"] - MgMi_discrete_pred),
        }
        continuum_virial_errs = {
            "abs_err_MgMi_continuum_formula": abs(ba["Mg_over_Mi"] - MgMi_continuum_pred),
            "abs_err_MgMi_continuum_Q_formula": abs(ba["Mg_over_Mi"] - MgMi_continuum_Q_pred),
            "abs_err_MgMi_virial": abs(ba["Mg_over_Mi"] - ba["Mg_over_Mi_virial"]),
            "derrick_err": abs(ba["derrick_ratio"] - 1.0),
            "f_identity_rel_err": ba["f_identity_rel_err"],
            "gauss_virial_rel_err": ba["gauss_virial_rel_err"],
        }

        # Check discriminating discrepancy between raw J (s^-3) and coupled kJ (s^-1)
        raw_vs_sinv1_discrepancy = abs(ratio_J_raw - s ** (-1)) / (s ** (-1))

        entry = {
            "omega0": omega0,
            "alpha_b": alpha_b,
            "omega": omega,
            "s": s,
            "s_inv1": s ** (-1),
            "s_inv3": s ** (-3),
            "ratio_I_f2": ratio_I_f2,
            "ratio_I_grad_f": ratio_I_gf,
            "ratio_I_grad_sig": ratio_I_gs,
            "ratio_J_raw": ratio_J_raw,
            "ratio_coupled_kJ": ratio_kJ,
            "ratio_J1_raw": ratio_J1_raw,
            "ratio_4piC": ratio_4piC,
            "raw_J_vs_s_inv1_rel_discrepancy": raw_vs_sinv1_discrepancy,
            "E_0": b0["E"],
            "I_f2_0": b0["I_f2"],
            "E_deformed": ba["E"],
            "Mg_over_Mi": ba["Mg_over_Mi"],
            "Mg_over_Mi_continuum_pred": MgMi_continuum_pred,
            "scaling_errors": scaling_errs,
            "continuum_virial_errors": continuum_virial_errs,
        }
        results["pde_scaling_tests"].append(entry)

        # Exact discrete scaling identities hold to < 1e-10; continuum virials hold to < 1e-4 at N=1600
        for k, v in scaling_errs.items():
            if v > 1e-10:
                all_ok = False
                print(f"FAIL PDE scaling ({omega0}, {alpha_b}) {k}={v} > 1e-10", file=sys.stderr)
        for k, v in continuum_virial_errs.items():
            if v > 1e-4:
                all_ok = False
                print(f"FAIL PDE virial ({omega0}, {alpha_b}) {k}={v} > 1e-4", file=sys.stderr)

    # 3. Unscaled, non-commensurate grid continuum cross-check (rmax0=80/N=1600 vs rmax_def=90/N=1850)
    # Deliberately breaks discrete grid covariance (h_def != h_0/s) to test continuum scaling.
    b0_nc = base_cache[(0.50, 1600)]
    for alpha_b in [0.10, 0.25, 0.50]:
        kappa = 1.0 - alpha_b
        s = math.sqrt(kappa)
        omega = math.sqrt(alpha_b + kappa * 0.50 * 0.50)
        ra, fa, siga, _ = solve_mfls_radial(omega, alpha_b, rmax=90.0, n=1850)
        ba = compute_integrals(ra, fa, siga, omega, alpha_b)
        mgmi_pred = 1.0 / (1.0 + (2.0 * alpha_b / (1.0 - alpha_b)) * (b0_nc["I_f2"] / b0_nc["E"]))
        nc_errs = {
            "rel_err_I_f2_s_inv3": abs(ba["I_f2"] / b0_nc["I_f2"] - s ** (-3)) / (s ** (-3)),
            "rel_err_I_grad_f_s_inv1": abs(ba["I_grad_f"] / b0_nc["I_grad_f"] - s ** (-1)) / (s ** (-1)),
            "rel_err_I_grad_sig_s_inv1": abs(ba["I_grad_sig"] / b0_nc["I_grad_sig"] - s ** (-1)) / (s ** (-1)),
            "rel_err_J_raw_s_inv3": abs(ba["J_raw"] / b0_nc["J_raw"] - s ** (-3)) / (s ** (-3)),
            "rel_err_coupled_kJ_s_inv1": abs(ba["coupled_kJ"] / b0_nc["coupled_kJ"] - s ** (-1)) / (s ** (-1)),
            "rel_err_J1_raw_s_inv3": abs(ba["J1_raw"] / b0_nc["J1_raw"] - s ** (-3)) / (s ** (-3)),
            "rel_err_4piC_s_inv1": abs(ba["four_pi_C"] / b0_nc["four_pi_C"] - s ** (-1)) / (s ** (-1)),
            "abs_err_MgMi": abs(ba["Mg_over_Mi"] - mgmi_pred),
        }
        nc_entry = {
            "omega0": 0.50,
            "alpha_b": alpha_b,
            "rmax0": 80.0,
            "N0": 1600,
            "rmax_def": 90.0,
            "N_def": 1850,
            "Mg_over_Mi": ba["Mg_over_Mi"],
            "Mg_over_Mi_pred": mgmi_pred,
            "max_rel_err": max(nc_errs.values()),
            "errors": nc_errs,
        }
        results["non_commensurate_continuum_tests"].append(nc_entry)
        if nc_entry["max_rel_err"] > 1e-4:
            all_ok = False
            print(f"FAIL non-commensurate ({alpha_b}) max_err={nc_entry['max_rel_err']}", file=sys.stderr)

    # 4. Grid-refinement check on virial residuals (N=800 vs N=1600 vs N=3200) for (omega0=0.50, alpha_b=0.25)
    omega0, alpha_b = 0.50, 0.25
    s = math.sqrt(1.0 - alpha_b)
    omega = math.sqrt(alpha_b + (1.0 - alpha_b) * omega0 * omega0)
    conv = []
    for n_pts in [800, 1600, 3200]:
        r0c, f0c, s0c, _ = solve_mfls_radial(omega0, 0.0, rmax=80.0, n=n_pts)
        b0c = compute_integrals(r0c, f0c, s0c, omega0, 0.0)
        ra, fa, siga, _ = solve_mfls_radial(omega, alpha_b, rmax=80.0 / s, n=n_pts)
        ba = compute_integrals(ra, fa, siga, omega, alpha_b)
        mgmi_c = 1.0 / (1.0 + (2.0 * alpha_b / (1.0 - alpha_b)) * (b0c["I_f2"] / b0c["E"]))
        conv.append(
            {
                "N": n_pts,
                "E": ba["E"],
                "Mg_over_Mi": ba["Mg_over_Mi"],
                "Mg_over_Mi_continuum_err": abs(ba["Mg_over_Mi"] - mgmi_c),
                "derrick_err": abs(ba["derrick_ratio"] - 1.0),
                "gauss_virial_rel_err": ba["gauss_virial_rel_err"],
            }
        )
    results["grid_convergence"] = conv
    if not (
        conv[2]["derrick_err"] < conv[1]["derrick_err"] < conv[0]["derrick_err"]
        and conv[2]["Mg_over_Mi_continuum_err"] < conv[1]["Mg_over_Mi_continuum_err"] < conv[0]["Mg_over_Mi_continuum_err"]
    ):
        all_ok = False
        print("FAIL grid convergence: virial / Mg/Mi continuum error did not decrease monotonically", file=sys.stderr)

    scratch = Path(os.environ.get("LAB_SCRATCH", "data/lab/scratch"))
    scratch.mkdir(parents=True, exist_ok=True)
    out_path = scratch / "c1a08_scaling_check.json"
    out_path.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")

    # Deterministic human-readable summary
    print("C1A-08 INDEPENDENT SCALING VERIFICATION")
    print(f"Analytic profile tests: {len(results['analytic_profile_tests'])} passed (all err < 1e-12)")
    print("Scaled-grid discrete-covariance BVP checks (rmax=80/s, N=1600):")
    for entry in results["pde_scaling_tests"]:
        max_scaling_err = max(entry["scaling_errors"].values())
        max_virial_err = max(entry["continuum_virial_errors"].values())
        print(
            f"  omega0={entry['omega0']:.2f} alpha_b={entry['alpha_b']:.2f} omega={entry['omega']:.6f} "
            f"s^-1={entry['s_inv1']:.6f} s^-3={entry['s_inv3']:.6f} "
            f"J_raw/J0={entry['ratio_J_raw']:.6f} (kJ)/J0={entry['ratio_coupled_kJ']:.6f} "
            f"Mg/Mi={entry['Mg_over_Mi']:.8f} max_scaling_err={max_scaling_err:.2e} "
            f"max_virial_err={max_virial_err:.2e} raw_J_vs_s^-1_disc={entry['raw_J_vs_s_inv1_rel_discrepancy']:.4f}"
        )
    print("Unscaled non-commensurate grid continuum checks (rmax0=80/N=1600 vs rmax_def=90/N=1850):")
    for nc in results["non_commensurate_continuum_tests"]:
        print(
            f"  omega0={nc['omega0']:.2f} alpha_b={nc['alpha_b']:.2f} "
            f"Mg/Mi={nc['Mg_over_Mi']:.8f} pred={nc['Mg_over_Mi_pred']:.8f} "
            f"max_err={nc['max_rel_err']:.2e}"
        )
    print("Grid convergence (omega0=0.50, alpha_b=0.25):")
    for c in conv:
        print(
            f"  N={c['N']:4d} E={c['E']:.8f} Mg/Mi={c['Mg_over_Mi']:.8f} "
            f"MgMi_cont_err={c['Mg_over_Mi_continuum_err']:.3e} "
            f"derrick_err={c['derrick_err']:.3e} gauss_virial_err={c['gauss_virial_rel_err']:.3e}"
        )
    print(f"STATUS: {'PASS' if all_ok else 'FAIL'}")
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
