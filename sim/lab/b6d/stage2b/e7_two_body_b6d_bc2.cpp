// Experiment E7 (Part 2, v2): Phase B1-B6 — Full 3D Axisymmetric Two-Body Interaction
//   Improvements from v1 diagnostic:
//   - Adiabatic local-background rescaling (exact scale-invariance matching to sigma_bg = 1 - C_other/R)
//     eliminates the O(C/R) initial breathing shock on psi while preserving exact conserved charges Q_A, Q_B!
//   - Extended static separation sweep up to R = 56 to reach weak-field limit C/R < 0.04 cleanly.
//   - Real-time 3+1D axisymmetric free-fall at R0 = 28 (zero tail overlap, zero boundary reflection)
//     with total field momentum P_z conservation check & core energy-weighted CoM tracking!
//
// Compile: g++ -O3 -std=c++17 sim/e7_two_body.cpp -o sim/e7_two_body
// Run:     ./sim/e7_two_body

#include <cmath>
#include <cstdio>
#include <vector>
#include <algorithm>
#include <iostream>
#include <string>
#include <chrono>    // [B6c] per-configuration wall time
#include <cstdlib>   // [B6c] argv parsing
#include <cstring>   // [B6c] argv parsing
#include <functional> // [B6d] per-iteration checkpoint hook (read-only on sigma)

constexpr double PI = 3.14159265358979323846;

struct RadialSoliton {
    double omega;
    double E_1d;
    double Q_1d;
    double C_1d;
    double R_rms;
    double dr;
    std::vector<double> r, f, s;

    double eval_f(double rv) const {
        if (rv >= r.back()) return 0.0;
        double idx_d = rv / dr;
        int idx = static_cast<int>(idx_d);
        if (idx >= static_cast<int>(r.size()) - 1) return 0.0;
        double t = idx_d - idx;
        return (1.0 - t) * f[idx] + t * f[idx + 1];
    }

    double eval_s(double rv) const {
        if (rv >= r.back()) return 1.0 - C_1d / rv;
        double idx_d = rv / dr;
        int idx = static_cast<int>(idx_d);
        if (idx >= static_cast<int>(r.size()) - 1) return 1.0 - C_1d / rv;
        double t = idx_d - idx;
        return (1.0 - t) * s[idx] + t * s[idx + 1];
    }
};

struct OdeState { double f, fp, s, sp; };

OdeState rhs_mfls(double r, const OdeState& y) {
    OdeState dy;
    dy.f = y.fp;
    dy.s = y.sp;
    if (r < 1e-12) {
        dy.fp = (y.s * y.s - 1.0) * y.f / 3.0;
        dy.sp = 2.0 * y.f * y.f * y.s / 3.0;
    } else {
        dy.fp = -2.0 * y.fp / r + (y.s * y.s - 1.0) * y.f;
        dy.sp = -2.0 * y.sp / r + 2.0 * y.f * y.f * y.s;
    }
    return dy;
}

int shoot_mfls(double sc, double f0, double dr, double rmax) {
    OdeState y{
        f0 + (sc * sc - 1.0) * f0 * dr * dr / 6.0,
        (sc * sc - 1.0) * f0 * dr / 3.0,
        sc + f0 * f0 * sc * dr * dr / 3.0,
        2.0 * f0 * f0 * sc * dr / 3.0
    };
    double r = dr;
    int nsteps = static_cast<int>(rmax / dr);
    for (int step = 1; step < nsteps; ++step) {
        OdeState k1 = rhs_mfls(r, y);
        OdeState y2{y.f + 0.5*dr*k1.f, y.fp + 0.5*dr*k1.fp, y.s + 0.5*dr*k1.s, y.sp + 0.5*dr*k1.sp};
        OdeState k2 = rhs_mfls(r + 0.5*dr, y2);
        OdeState y3{y.f + 0.5*dr*k2.f, y.fp + 0.5*dr*k2.fp, y.s + 0.5*dr*k2.s, y.sp + 0.5*dr*k2.sp};
        OdeState k3 = rhs_mfls(r + 0.5*dr, y3);
        OdeState y4{y.f + dr*k3.f, y.fp + dr*k3.fp, y.s + dr*k3.s, y.sp + dr*k3.sp};
        OdeState k4 = rhs_mfls(r + dr, y4);
        y.f  += (dr/6.0)*(k1.f  + 2*k2.f  + 2*k3.f  + k4.f);
        y.fp += (dr/6.0)*(k1.fp + 2*k2.fp + 2*k3.fp + k4.fp);
        y.s  += (dr/6.0)*(k1.s  + 2*k2.s  + 2*k3.s  + k4.s);
        y.sp += (dr/6.0)*(k1.sp + 2*k2.sp + 2*k3.sp + k4.sp);
        r += dr;
        if (!std::isfinite(y.f) || std::abs(y.f) > 1e6) return (y.f > 0) ? +1 : -1;
        if (y.f < 0.0) return -1;
        if (y.fp > 0.0) return +1;
    }
    return (y.fp > 0.0) ? +1 : -1;
}

RadialSoliton build_mfls(double sc) {
    double dr = 0.01, rmax = 120.0;
    double f_lo = 1e-4, f_hi = 0.5;
    while (shoot_mfls(sc, f_lo, dr, rmax) != -1) f_lo *= 0.5;
    while (shoot_mfls(sc, f_hi, dr, rmax) != +1) f_hi *= 2.0;
    for (int it = 0; it < 75; ++it) {
        double mid = 0.5 * (f_lo + f_hi);
        if (shoot_mfls(sc, mid, dr, rmax) < 0) f_lo = mid;
        else f_hi = mid;
    }
    double f0 = 0.5 * (f_lo + f_hi);

    std::vector<double> rv, fv, fpv, sv, spv;
    rv.push_back(0); fv.push_back(f0); fpv.push_back(0); sv.push_back(sc); spv.push_back(0);
    OdeState y{
        f0 + (sc * sc - 1.0) * f0 * dr * dr / 6.0,
        (sc * sc - 1.0) * f0 * dr / 3.0,
        sc + f0 * f0 * sc * dr * dr / 3.0,
        2.0 * f0 * f0 * sc * dr / 3.0
    };
    double r = dr;
    rv.push_back(r); fv.push_back(y.f); fpv.push_back(y.fp); sv.push_back(y.s); spv.push_back(y.sp);
    for (int step = 1; step < static_cast<int>(rmax / dr); ++step) {
        OdeState k1 = rhs_mfls(r, y);
        OdeState y2{y.f + 0.5*dr*k1.f, y.fp + 0.5*dr*k1.fp, y.s + 0.5*dr*k1.s, y.sp + 0.5*dr*k1.sp};
        OdeState k2 = rhs_mfls(r + 0.5*dr, y2);
        OdeState y3{y.f + 0.5*dr*k2.f, y.fp + 0.5*dr*k2.fp, y.s + 0.5*dr*k2.s, y.sp + 0.5*dr*k2.sp};
        OdeState k3 = rhs_mfls(r + 0.5*dr, y3);
        OdeState y4{y.f + dr*k3.f, y.fp + dr*k3.fp, y.s + dr*k3.s, y.sp + dr*k3.sp};
        OdeState k4 = rhs_mfls(r + dr, y4);
        y.f  += (dr/6.0)*(k1.f  + 2*k2.f  + 2*k3.f  + k4.f);
        y.fp += (dr/6.0)*(k1.fp + 2*k2.fp + 2*k3.fp + k4.fp);
        y.s  += (dr/6.0)*(k1.s  + 2*k2.s  + 2*k3.s  + k4.s);
        y.sp += (dr/6.0)*(k1.sp + 2*k2.sp + 2*k3.sp + k4.sp);
        r += dr;
        if (y.f < 0.0 || y.fp > 0.0) break;
        rv.push_back(r); fv.push_back(y.f); fpv.push_back(y.fp); sv.push_back(y.s); spv.push_back(y.sp);
        if (y.f < 1e-12 * f0) break;
    }

    double r_end = rv.back();
    double C_raw = r_end * r_end * spv.back();
    double s_inf = sv.back() + C_raw / r_end;

    RadialSoliton sol;
    sol.omega = 1.0 / s_inf;
    sol.C_1d = C_raw;
    sol.dr = dr * s_inf;
    int M = static_cast<int>(rv.size());
    sol.r.resize(M); sol.f.resize(M); sol.s.resize(M);
    double I_f2 = 0, I_r2f2 = 0, I_df = 0, I_ds = 0, I_int = 0;
    for (int i = 0; i < M; ++i) {
        sol.r[i] = rv[i] * s_inf;
        sol.f[i] = fv[i] / s_inf;
        sol.s[i] = sv[i] / s_inf;
    }
    for (int i = 0; i < M - 1; ++i) {
        double r1 = sol.r[i], r2 = sol.r[i+1];
        double f1 = sol.f[i], f2 = sol.f[i+1];
        double fp1 = fpv[i]/(s_inf*s_inf), fp2 = fpv[i+1]/(s_inf*s_inf);
        double s1 = sol.s[i], s2 = sol.s[i+1];
        double sp1 = spv[i]/(s_inf*s_inf), sp2 = spv[i+1]/(s_inf*s_inf);
        double w1 = 4*PI*r1*r1, w2 = 4*PI*r2*r2;
        I_f2   += 0.5 * sol.dr * (w1*f1*f1 + w2*f2*f2);
        I_r2f2 += 0.5 * sol.dr * (w1*r1*r1*f1*f1 + w2*r2*r2*f2*f2);
        I_df   += 0.5 * sol.dr * (w1*fp1*fp1 + w2*fp2*fp2);
        I_ds   += 0.5 * sol.dr * (w1*0.5*sp1*sp1 + w2*0.5*sp2*sp2);
        I_int  += 0.5 * sol.dr * (w1*s1*s1*f1*f1 + w2*s2*s2*f2*f2);
    }
    I_ds += 2.0 * PI * sol.C_1d * sol.C_1d / sol.r.back();
    sol.Q_1d = 2.0 * sol.omega * I_f2;
    sol.E_1d = sol.omega * sol.omega * I_f2 + I_df + I_ds + I_int;
    sol.R_rms = std::sqrt(I_r2f2 / I_f2);
    return sol;
}

RadialSoliton build_coleman_qball(double omega) {
    auto rhs_c = [&](double r, double f, double fp) {
        double dU = (1.0 - omega * omega) * f - 2.0 * f * f * f + f * f * f * f * f;
        if (r < 1e-12) return dU / 3.0;
        return -2.0 * fp / r + dU;
    };
    auto shoot_c = [&](double f0) {
        double dr = 0.01, r = dr;
        double dU0 = (1.0 - omega*omega)*f0 - 2.0*f0*f0*f0 + f0*f0*f0*f0*f0;
        double f = f0 + dU0 * dr * dr / 6.0;
        double fp = dU0 * dr / 3.0;
        for (int step = 1; step < 5000; ++step) {
            double k1f = fp, k1p = rhs_c(r, f, fp);
            double k2f = fp + 0.5*dr*k1p, k2p = rhs_c(r + 0.5*dr, f + 0.5*dr*k1f, fp + 0.5*dr*k1p);
            double k3f = fp + 0.5*dr*k2p, k3p = rhs_c(r + 0.5*dr, f + 0.5*dr*k2f, fp + 0.5*dr*k2p);
            double k4f = fp + dr*k3p, k4p = rhs_c(r + dr, f + dr*k3f, fp + dr*k3p);
            f  += (dr/6.0)*(k1f + 2*k2f + 2*k3f + k4f);
            fp += (dr/6.0)*(k1p + 2*k2p + 2*k3p + k4p);
            r += dr;
            if (!std::isfinite(f) || std::abs(f) > 1e5) return (f > 0) ? +1 : -1;
            if (f < 0.0) return -1;
            if (fp > 0.0) return +1;
        }
        return (fp > 0.0) ? +1 : -1;
    };
    double f_lo = 0.1, f_hi = 1.4;
    int s_lo = shoot_c(f_lo);
    for (double probe = 0.15; probe < 1.5; probe += 0.05) {
        int s = shoot_c(probe);
        if (s != s_lo) { f_hi = probe; break; }
        f_lo = probe; s_lo = s;
    }
    for (int it = 0; it < 70; ++it) {
        double mid = 0.5 * (f_lo + f_hi);
        if (shoot_c(mid) == s_lo) f_lo = mid;
        else f_hi = mid;
    }
    double f0 = 0.5 * (f_lo + f_hi);
    RadialSoliton sol;
    sol.omega = omega; sol.C_1d = 0.0; sol.dr = 0.01;
    double dr = sol.dr;
    sol.r.push_back(0); sol.f.push_back(f0); sol.s.push_back(1.0);
    double dU0 = (1.0 - omega*omega)*f0 - 2.0*f0*f0*f0 + f0*f0*f0*f0*f0;
    double f = f0 + dU0 * dr * dr / 6.0, fp = dU0 * dr / 3.0, r = dr;
    std::vector<double> fpv{0.0, fp};
    sol.r.push_back(r); sol.f.push_back(f); sol.s.push_back(1.0);
    for (int step = 1; step < 5000; ++step) {
        double k1f = fp, k1p = rhs_c(r, f, fp);
        double k2f = fp + 0.5*dr*k1p, k2p = rhs_c(r + 0.5*dr, f + 0.5*dr*k1f, fp + 0.5*dr*k1p);
        double k3f = fp + 0.5*dr*k2p, k3p = rhs_c(r + 0.5*dr, f + 0.5*dr*k2f, fp + 0.5*dr*k2p);
        double k4f = fp + dr*k3p, k4p = rhs_c(r + dr, f + dr*k3f, fp + dr*k3p);
        f  += (dr/6.0)*(k1f + 2*k2f + 2*k3f + k4f);
        fp += (dr/6.0)*(k1p + 2*k2p + 2*k3p + k4p);
        r += dr;
        if (f < 0.0 || fp > 0.0) break;
        sol.r.push_back(r); sol.f.push_back(f); sol.s.push_back(1.0); fpv.push_back(fp);
        if (f < 1e-12 * f0) break;
    }
    double E = 0, f2sum = 0, r2f2 = 0;
    for (size_t i = 0; i + 1 < sol.r.size(); ++i) {
        double r1 = sol.r[i], r2 = sol.r[i+1], f1 = sol.f[i], f2 = sol.f[i+1], p1 = fpv[i], p2 = fpv[i+1];
        auto U = [](double x) { double x2 = x*x; return x2 - x2*x2 + (1.0/3.0)*x2*x2*x2; };
        double w1 = 4*PI*r1*r1, w2 = 4*PI*r2*r2;
        E += 0.5*dr*(w1*(omega*omega*f1*f1 + p1*p1 + U(f1)) + w2*(omega*omega*f2*f2 + p2*p2 + U(f2)));
        f2sum += 0.5*dr*(w1*f1*f1 + w2*f2*f2);
        r2f2  += 0.5*dr*(w1*r1*r1*f1*f1 + w2*r2*r2*f2*f2);
    }
    sol.E_1d = E; sol.Q_1d = 2.0 * omega * f2sum; sol.R_rms = std::sqrt(r2f2 / f2sum);
    return sol;
}

struct AxisymGrid {
    int Nr, Nz;
    double h, Lz;
    AxisymGrid(double Lrho, double Lz_, double h_) : h(h_), Lz(Lz_) {
        Nr = static_cast<int>(std::round(Lrho / h));
        Nz = static_cast<int>(std::round(2.0 * Lz / h)) + 1;
        Lz = 0.5 * (Nz - 1) * h;
    }
    inline double rho(int i) const { return (i + 0.5) * h; }
    inline double z(int j) const { return -Lz + j * h; }
    inline int idx(int i, int j) const { return i * Nz + j; }
};

// [B6d-2b] Runtime exterior boundary option for sigma (stage 2b). mode 0 = origin-centred Robin
// (stage-1/2a, the default; the original expressions are used verbatim); mode 1 = two-centre Robin,
// kappa = -d_n Phi / Phi with Phi = 1/r_A + 1/r_B (exact for sigma = 1 - C/r_A - C/r_B, any common C).
// Implemented as alpha = w_A alpha_A + w_B alpha_B, w_X = (1/r_X)/Phi, alpha_X = the original single-centre
// coefficient about centre X. For z_A == z_B this reduces bit-for-bit to the original (w = 0.5 exactly).
struct BCOption { int mode = 0; double zA = 0.0, zB = 0.0; };
static BCOption g_bc;
// lateral face (rho = r_b, height z_b)
static inline double bc_alpha_lat(double h, double m_sigma, double r_b, double z_b) {
    if (g_bc.mode == 0) {
        double R = std::hypot(r_b, z_b);
        return h * (1.0 / R + m_sigma) * (r_b / R);
    }
    double RA = std::hypot(r_b, z_b - g_bc.zA), RB = std::hypot(r_b, z_b - g_bc.zB);
    double aA = h * (1.0 / RA + m_sigma) * (r_b / RA), aB = h * (1.0 / RB + m_sigma) * (r_b / RB);
    double iA = 1.0 / RA, iB = 1.0 / RB, P = iA + iB;
    return (iA / P) * aA + (iB / P) * aB;
}
// axial face at height z_face; nX = distance from centre X to the face along the outward normal (> 0)
static inline double bc_alpha_ax(double h, double m_sigma, double r_b, double z_face, bool top) {
    if (g_bc.mode == 0) {
        double zz = std::abs(z_face), R = std::hypot(r_b, zz);
        return h * (1.0 / R + m_sigma) * (zz / R);
    }
    double nA = top ? z_face - g_bc.zA : g_bc.zA - z_face, nB = top ? z_face - g_bc.zB : g_bc.zB - z_face;
    double RA = std::hypot(r_b, nA), RB = std::hypot(r_b, nB);
    double aA = h * (1.0 / RA + m_sigma) * (nA / RA), aB = h * (1.0 / RB + m_sigma) * (nB / RB);
    double iA = 1.0 / RA, iB = 1.0 / RB, P = iA + iB;
    return (iA / P) * aA + (iB / P) * aB;
}

// [B6c] diagnostics only: final SOR max-update and iteration count (numerics unchanged)
struct SolverStats { int iters = -1; double last_max_res = -1.0; bool converged = false; };

void solve_sigma_elliptic(const AxisymGrid& g, const std::vector<double>& psi2,
                          std::vector<double>& sigma, double m_sigma = 0.0,
                          int max_iter = 5000, double tol = 1e-11,
                          SolverStats* stats = nullptr,
                          const std::function<void(int, double)>* hook = nullptr) {  // [B6d] read-only hook
    const int Nr = g.Nr, Nz = g.Nz;
    const double h = g.h, h2 = h * h, m2 = m_sigma * m_sigma;
    double rho_jac = 0.5 * (std::cos(PI / Nr) + std::cos(PI / Nz));
    double w_sor = std::min(1.95, 2.0 / (1.0 + std::sqrt(std::max(1e-8, 1.0 - rho_jac * rho_jac))));

    std::vector<double> cp(Nr), cm(Nr);
    for (int i = 0; i < Nr; ++i) {
        double r_i = g.rho(i);
        cp[i] = (i + 1.0) * h / r_i;
        cm[i] = (i * h) / r_i;
    }
    for (int iter = 0; iter < max_iter; ++iter) {
        double max_res = 0.0;
        for (int color = 0; color < 2; ++color) {
            for (int i = 0; i < Nr - 1; ++i) {
                double c_p = cp[i], c_m = cm[i];
                for (int j = 1 + ((i + color) & 1); j < Nz - 1; j += 2) {
                    int id = g.idx(i, j);
                    double s_im = (i == 0) ? 0.0 : sigma[g.idx(i - 1, j)];
                    double rhs_nbr = c_p * sigma[g.idx(i + 1, j)] + c_m * s_im
                                   + sigma[g.idx(i, j + 1)] + sigma[g.idx(i, j - 1)]
                                   + h2 * m2;
                    double diag = (c_p + c_m + 2.0) + h2 * (2.0 * psi2[id] + m2);
                    double diff = rhs_nbr / diag - sigma[id];
                    sigma[id] += w_sor * diff;
                    if (std::abs(diff) > max_res) max_res = std::abs(diff);
                }
            }
        }
        for (int j = 0; j < Nz; ++j) {   // [B6d-2b] coefficient via bc_alpha_lat (mode 0: original expression)
            double alpha = bc_alpha_lat(h, m_sigma, g.rho(Nr - 1), g.z(j));
            sigma[g.idx(Nr - 1, j)] = (sigma[g.idx(Nr - 2, j)] + alpha) / (1.0 + alpha);
        }
        for (int i = 0; i < Nr; ++i) {   // [B6d-2b] coefficients via bc_alpha_ax (mode 0: original expressions)
            double r_b = g.rho(i);
            double a0 = bc_alpha_ax(h, m_sigma, r_b, g.z(0), false);
            sigma[g.idx(i, 0)] = (sigma[g.idx(i, 1)] + a0) / (1.0 + a0);
            double a1 = bc_alpha_ax(h, m_sigma, r_b, g.z(Nz - 1), true);
            sigma[g.idx(i, Nz - 1)] = (sigma[g.idx(i, Nz - 2)] + a1) / (1.0 + a1);
        }
        if (stats) { stats->iters = iter + 1; stats->last_max_res = max_res; }
        if (hook) (*hook)(iter + 1, max_res);  // [B6d] records max_res history / evaluates checkpoints; never writes sigma
        if (max_res < tol && iter > 20) { if (stats) stats->converged = true; break; }
    }
}

struct TwoBodyMeas {
    double E_tot, Q_tot, Omega_tot, F_stress_ext, C_tot;
    // [B6c] extra printed diagnostics (appended; original five fields unchanged)
    double F_raw = 0, F_tail = 0, Lr = 0, z_mid = 0;
    double E_psi_kin = 0, E_psi_grad = 0, E_int_pot = 0, E_sig_exact = 0;
    double sbgA = 1, sbgB = 1, w_ref = 0;
    SolverStats solver;
};

// Adiabatic local-background rescaling:
// In a background modulus s_bg, an exact fixed-Q soliton has:
//   f_ad(r) = s_bg * f(s_bg * r),   omega_ad = s_bg * omega,   sigma_ad(r) = s_bg * s(s_bg * r)
// Note: C_ad = C_1d (dimensionless monopole length C scales as s_bg^0? Check: s_bg*(1 - C/(s_bg*r)) = s_bg - C/r -> EXACT!)
TwoBodyMeas measure_mfls_config(const AxisymGrid& g,
                                const RadialSoliton& solA, double zA,
                                const RadialSoliton* solB, double zB,
                                double dtheta, int signB,
                                double m_sigma = 0.0, bool adiabatic = true) {
    const int Nr = g.Nr, Nz = g.Nz;
    const double h = g.h;
    std::vector<double> re(Nr * Nz, 0.0), im(Nr * Nz, 0.0);
    std::vector<double> ret(Nr * Nz, 0.0), imt(Nr * Nz, 0.0);
    std::vector<double> psi2(Nr * Nz, 0.0), sigma(Nr * Nz, 1.0);

    double sbgA = 1.0, sbgB = 1.0;
    if (solB != nullptr && adiabatic && m_sigma == 0.0) {
        double Rsep = std::abs(zB - zA);
        sbgA = std::max(0.5, 1.0 - solB->C_1d / Rsep);
        sbgB = std::max(0.5, 1.0 - solA.C_1d / Rsep);
    }

    double cth = std::cos(dtheta), sth = std::sin(dtheta);
    for (int i = 0; i < Nr; ++i) {
        double r_i = g.rho(i);
        for (int j = 0; j < Nz; ++j) {
            double z_j = g.z(j);
            int id = g.idx(i, j);
            double rA = std::hypot(r_i, z_j - zA);
            double fA = sbgA * solA.eval_f(sbgA * rA);
            double wA = sbgA * solA.omega;
            double sA = sbgA * solA.eval_s(sbgA * rA);
            double pr = fA, pi_ = 0.0, ptr = 0.0, pti = -wA * fA;
            double s_init = sA;
            if (solB != nullptr) {
                double rB = std::hypot(r_i, z_j - zB);
                double fB = sbgB * solB->eval_f(sbgB * rB);
                double wB = sbgB * solB->omega;
                double sB = sbgB * solB->eval_s(sbgB * rB);
                pr  += fB * cth;
                pi_ += fB * sth;
                ptr += signB * wB * fB * sth;
                pti += -signB * wB * fB * cth;
                s_init = sA + sB - 0.5 * (sbgA + sbgB) + (1.0 - 0.5 * (sbgA + sbgB));
            }
            re[id] = pr; im[id] = pi_; ret[id] = ptr; imt[id] = pti;
            psi2[id] = pr * pr + pi_ * pi_;
            sigma[id] = std::clamp(s_init, 0.02, 1.0);
        }
    }

    SolverStats sstats;  // [B6c] diagnostics only
    solve_sigma_elliptic(g, psi2, sigma, m_sigma, 5000, 1e-11, &sstats);

    double E_psi_kin = 0, E_psi_grad = 0, E_int_pot = 0, E_sig_exact = 0, Q_tot = 0, C_int = 0;
    for (int i = 0; i < Nr - 1; ++i) {
        double r_i = g.rho(i);
        double dV = 2.0 * PI * r_i * h * h;
        for (int j = 1; j < Nz - 1; ++j) {
            int id = g.idx(i, j);
            double dr_re = (i == 0) ? (re[g.idx(1, j)] - re[id]) / h
                                    : (re[g.idx(i + 1, j)] - re[g.idx(i - 1, j)]) / (2.0 * h);
            double dr_im = (i == 0) ? (im[g.idx(1, j)] - im[id]) / h
                                    : (im[g.idx(i + 1, j)] - im[g.idx(i - 1, j)]) / (2.0 * h);
            double dz_re = (re[g.idx(i, j + 1)] - re[g.idx(i, j - 1)]) / (2.0 * h);
            double dz_im = (im[g.idx(i, j + 1)] - im[g.idx(i, j - 1)]) / (2.0 * h);

            E_psi_kin   += (ret[id] * ret[id] + imt[id] * imt[id]) * dV;
            E_psi_grad  += (dr_re * dr_re + dz_re * dz_re + dr_im * dr_im + dz_im * dz_im) * dV;
            E_int_pot   += sigma[id] * sigma[id] * psi2[id] * dV;
            E_sig_exact += (1.0 - sigma[id]) * psi2[id] * sigma[id] * dV;
            Q_tot       += -2.0 * (re[id] * imt[id] - im[id] * ret[id]) * dV;
            C_int       += 2.0 * psi2[id] * sigma[id] * dV;
        }
    }

    // Midplane stress-tensor force on upper half (z > 0) across z = 0
    int j_mid = (Nz - 1) / 2;
    double F_raw = 0.0;
    for (int i = 0; i < Nr - 1; ++i) {
        double r_i = g.rho(i), dS = 2.0 * PI * r_i * h;
        int id = g.idx(i, j_mid);
        double ds_r = (i == 0) ? (sigma[g.idx(1, j_mid)] - sigma[id]) / h
                               : (sigma[g.idx(i + 1, j_mid)] - sigma[g.idx(i - 1, j_mid)]) / (2.0 * h);
        double ds_z = (sigma[g.idx(i, j_mid + 1)] - sigma[g.idx(i, j_mid - 1)]) / (2.0 * h);
        double dre_r = (i == 0) ? (re[g.idx(1, j_mid)] - re[id]) / h
                                : (re[g.idx(i + 1, j_mid)] - re[g.idx(i - 1, j_mid)]) / (2.0 * h);
        double dim_r = (i == 0) ? (im[g.idx(1, j_mid)] - im[id]) / h
                                : (im[g.idx(i + 1, j_mid)] - im[g.idx(i - 1, j_mid)]) / (2.0 * h);
        double dre_z = (re[g.idx(i, j_mid + 1)] - re[g.idx(i, j_mid - 1)]) / (2.0 * h);
        double dim_z = (im[g.idx(i, j_mid + 1)] - im[g.idx(i, j_mid - 1)]) / (2.0 * h);

        double Tzz_sig = 0.5 * (ds_z * ds_z - ds_r * ds_r - m_sigma * m_sigma * (sigma[id] - 1.0) * (sigma[id] - 1.0));
        double Tzz_psi = (dre_z * dre_z + dim_z * dim_z) - (dre_r * dre_r + dim_r * dim_r)
                       + (ret[id] * ret[id] + imt[id] * imt[id]) - sigma[id] * sigma[id] * psi2[id];
        F_raw += (Tzz_sig + Tzz_psi) * dS;
    }

    double F_ext = F_raw;
    if (solB != nullptr && m_sigma == 0.0) {
        double Rsep = std::abs(zB - zA), Lr = (Nr - 1) * h, a = 0.25 * Rsep * Rsep;
        double CA = solA.C_1d, CB = solB->C_1d, w0 = Lr * Lr + a;
        F_ext += 0.5 * PI * ((CA * CA + CB * CB) * a / (w0 * w0) - (CA + CB) * (CA + CB) / w0);
    }

    double E_tot = E_psi_kin + E_psi_grad + E_int_pot + E_sig_exact;
    // Grand potential Omega = E - w_ref * Q (for equal solitons with signB=+1, matches fixed-Q interaction even at small R!)
    double w_ref = 0.5 * (sbgA * solA.omega + (solB ? sbgB * solB->omega : sbgA * solA.omega));
    double Omega_tot = E_tot - w_ref * Q_tot;
    TwoBodyMeas out{E_tot, Q_tot, Omega_tot, F_ext, C_int / (4.0 * PI)};
    // [B6c] diagnostics only (no effect on the five original fields)
    double F_tail_print = 0.0;
    if (solB != nullptr && m_sigma == 0.0) {   // same closed form as above, recomputed for printing only
        double Rsep = std::abs(zB - zA), Lr = (Nr - 1) * h, a = 0.25 * Rsep * Rsep;
        double CA = solA.C_1d, CB = solB->C_1d, w0 = Lr * Lr + a;
        F_tail_print = 0.5 * PI * ((CA * CA + CB * CB) * a / (w0 * w0) - (CA + CB) * (CA + CB) / w0);
    }
    out.F_raw = F_raw; out.F_tail = F_tail_print; out.Lr = (Nr - 1) * h; out.z_mid = g.z(j_mid);
    out.E_psi_kin = E_psi_kin; out.E_psi_grad = E_psi_grad; out.E_int_pot = E_int_pot; out.E_sig_exact = E_sig_exact;
    out.sbgA = sbgA; out.sbgB = sbgB; out.w_ref = w_ref; out.solver = sstats;
    return out;
}

// ============================================================================
// [B6d] Checkpointed variant of measure_mfls_config (new code; the original function above is untouched).
// Field set-up and all observables are copied verbatim from measure_mfls_config. The only differences:
//   (i)  max_iter / tol are arguments (B6c: fixed 5000 / 1e-11);
//   (ii) a read-only hook records the SOR max-update history and, at the requested checkpoint
//        iterations, evaluates every observable plus the true discrete sigma-equation residual.
// Because SOR is deterministic and the hook never writes sigma, the state at checkpoint n is identical
// to the final state of a separate run with max_iter = n (verified by the re-guard and the pilot).
// ============================================================================
struct CkptDiag {
    int n = 0;               // iterations performed
    double max_update = 0;   // SOR max |diff| of iteration n (B6c "solver_res")
    int converged = 0;       // max_update < tol && n > 21 (the B6c exit condition)
    double rho1 = -1, rho2 = -1; // contraction estimates (u_n/u_{n-M})^{1/M}, (u_{n-M}/u_{n-2M})^{1/M}
    int M = 0;
    double res_max = 0, res_l2 = 0, res_jac_max = 0; // true discrete residual (see residual_sigma)
    double sigma_err_est = -1;   // w_sor * u_n * rho1/(1-rho1) (geometric-tail estimate, max-norm)
    double w_sor = 0;
    double wall = 0;             // cumulative wall time of this configuration up to the checkpoint
};

// True residual of the discrete sigma equation solved by SOR, at the nodes SOR updates
// (0 <= i <= Nr-2, 1 <= j <= Nz-2); boundary nodes satisfy their Robin update exactly by construction.
//   r_ij = [c_p s_{i+1,j} + c_m s_{i-1,j} + s_{i,j+1} + s_{i,j-1} + h^2 m^2 - diag_ij s_ij] / h^2
//   (for m_sigma = 0: discrete Laplacian(sigma) - 2 |psi|^2 sigma)
//   res_max = max |r|,  res_l2 = sqrt( sum r^2 * 2 pi rho_i h^2 ),  res_jac_max = max |h^2 r / diag|
static void residual_sigma(const AxisymGrid& g, const std::vector<double>& psi2, const std::vector<double>& sigma,
                           double m_sigma, double& rmax, double& rl2, double& rjac) {
    const int Nr = g.Nr, Nz = g.Nz;
    const double h = g.h, h2 = h * h, m2 = m_sigma * m_sigma;
    rmax = 0; rjac = 0; double s2 = 0;
    for (int i = 0; i < Nr - 1; ++i) {
        double r_i = g.rho(i);
        double c_p = (i + 1.0) * h / r_i, c_m = (i * h) / r_i;
        for (int j = 1; j < Nz - 1; ++j) {
            int id = g.idx(i, j);
            double s_im = (i == 0) ? 0.0 : sigma[g.idx(i - 1, j)];
            double rhs_nbr = c_p * sigma[g.idx(i + 1, j)] + c_m * s_im
                           + sigma[g.idx(i, j + 1)] + sigma[g.idx(i, j - 1)] + h2 * m2;
            double diag = (c_p + c_m + 2.0) + h2 * (2.0 * psi2[id] + m2);
            double r = (rhs_nbr - diag * sigma[id]) / h2;
            rmax = std::max(rmax, std::abs(r));
            rjac = std::max(rjac, std::abs(h2 * r / diag));
            s2 += r * r * 2.0 * PI * r_i * h * h;
        }
    }
    rl2 = std::sqrt(s2);
}

void measure_mfls_ckpt(const AxisymGrid& g,
                       const RadialSoliton& solA, double zA,
                       const RadialSoliton* solB, double zB,
                       double dtheta, int signB, double m_sigma, bool adiabatic,
                       int max_iter, double tol, const std::vector<int>& ckpts,
                       const std::function<void(int cap, const TwoBodyMeas&, const CkptDiag&)>& emit) {
    auto t_start = std::chrono::steady_clock::now();
    const int Nr = g.Nr, Nz = g.Nz;
    const double h = g.h;
    std::vector<double> re(Nr * Nz, 0.0), im(Nr * Nz, 0.0);
    std::vector<double> ret(Nr * Nz, 0.0), imt(Nr * Nz, 0.0);
    std::vector<double> psi2(Nr * Nz, 0.0), sigma(Nr * Nz, 1.0);

    double sbgA = 1.0, sbgB = 1.0;
    if (solB != nullptr && adiabatic && m_sigma == 0.0) {
        double Rsep = std::abs(zB - zA);
        sbgA = std::max(0.5, 1.0 - solB->C_1d / Rsep);
        sbgB = std::max(0.5, 1.0 - solA.C_1d / Rsep);
    }

    double cth = std::cos(dtheta), sth = std::sin(dtheta);
    for (int i = 0; i < Nr; ++i) {
        double r_i = g.rho(i);
        for (int j = 0; j < Nz; ++j) {
            double z_j = g.z(j);
            int id = g.idx(i, j);
            double rA = std::hypot(r_i, z_j - zA);
            double fA = sbgA * solA.eval_f(sbgA * rA);
            double wA = sbgA * solA.omega;
            double sA = sbgA * solA.eval_s(sbgA * rA);
            double pr = fA, pi_ = 0.0, ptr = 0.0, pti = -wA * fA;
            double s_init = sA;
            if (solB != nullptr) {
                double rB = std::hypot(r_i, z_j - zB);
                double fB = sbgB * solB->eval_f(sbgB * rB);
                double wB = sbgB * solB->omega;
                double sB = sbgB * solB->eval_s(sbgB * rB);
                pr  += fB * cth;
                pi_ += fB * sth;
                ptr += signB * wB * fB * sth;
                pti += -signB * wB * fB * cth;
                s_init = sA + sB - 0.5 * (sbgA + sbgB) + (1.0 - 0.5 * (sbgA + sbgB));
            }
            re[id] = pr; im[id] = pi_; ret[id] = ptr; imt[id] = pti;
            psi2[id] = pr * pr + pi_ * pi_;
            sigma[id] = std::clamp(s_init, 0.02, 1.0);
        }
    }

    // Observables from the current sigma: verbatim copy of measure_mfls_config's post-solve block.
    auto evaluate = [&](const SolverStats& sstats) -> TwoBodyMeas {
    double E_psi_kin = 0, E_psi_grad = 0, E_int_pot = 0, E_sig_exact = 0, Q_tot = 0, C_int = 0;
    for (int i = 0; i < Nr - 1; ++i) {
        double r_i = g.rho(i);
        double dV = 2.0 * PI * r_i * h * h;
        for (int j = 1; j < Nz - 1; ++j) {
            int id = g.idx(i, j);
            double dr_re = (i == 0) ? (re[g.idx(1, j)] - re[id]) / h
                                    : (re[g.idx(i + 1, j)] - re[g.idx(i - 1, j)]) / (2.0 * h);
            double dr_im = (i == 0) ? (im[g.idx(1, j)] - im[id]) / h
                                    : (im[g.idx(i + 1, j)] - im[g.idx(i - 1, j)]) / (2.0 * h);
            double dz_re = (re[g.idx(i, j + 1)] - re[g.idx(i, j - 1)]) / (2.0 * h);
            double dz_im = (im[g.idx(i, j + 1)] - im[g.idx(i, j - 1)]) / (2.0 * h);

            E_psi_kin   += (ret[id] * ret[id] + imt[id] * imt[id]) * dV;
            E_psi_grad  += (dr_re * dr_re + dz_re * dz_re + dr_im * dr_im + dz_im * dz_im) * dV;
            E_int_pot   += sigma[id] * sigma[id] * psi2[id] * dV;
            E_sig_exact += (1.0 - sigma[id]) * psi2[id] * sigma[id] * dV;
            Q_tot       += -2.0 * (re[id] * imt[id] - im[id] * ret[id]) * dV;
            C_int       += 2.0 * psi2[id] * sigma[id] * dV;
        }
    }

    // Midplane stress-tensor force on upper half (z > 0) across z = 0
    int j_mid = (Nz - 1) / 2;
    double F_raw = 0.0;
    for (int i = 0; i < Nr - 1; ++i) {
        double r_i = g.rho(i), dS = 2.0 * PI * r_i * h;
        int id = g.idx(i, j_mid);
        double ds_r = (i == 0) ? (sigma[g.idx(1, j_mid)] - sigma[id]) / h
                               : (sigma[g.idx(i + 1, j_mid)] - sigma[g.idx(i - 1, j_mid)]) / (2.0 * h);
        double ds_z = (sigma[g.idx(i, j_mid + 1)] - sigma[g.idx(i, j_mid - 1)]) / (2.0 * h);
        double dre_r = (i == 0) ? (re[g.idx(1, j_mid)] - re[id]) / h
                                : (re[g.idx(i + 1, j_mid)] - re[g.idx(i - 1, j_mid)]) / (2.0 * h);
        double dim_r = (i == 0) ? (im[g.idx(1, j_mid)] - im[id]) / h
                                : (im[g.idx(i + 1, j_mid)] - im[g.idx(i - 1, j_mid)]) / (2.0 * h);
        double dre_z = (re[g.idx(i, j_mid + 1)] - re[g.idx(i, j_mid - 1)]) / (2.0 * h);
        double dim_z = (im[g.idx(i, j_mid + 1)] - im[g.idx(i, j_mid - 1)]) / (2.0 * h);

        double Tzz_sig = 0.5 * (ds_z * ds_z - ds_r * ds_r - m_sigma * m_sigma * (sigma[id] - 1.0) * (sigma[id] - 1.0));
        double Tzz_psi = (dre_z * dre_z + dim_z * dim_z) - (dre_r * dre_r + dim_r * dim_r)
                       + (ret[id] * ret[id] + imt[id] * imt[id]) - sigma[id] * sigma[id] * psi2[id];
        F_raw += (Tzz_sig + Tzz_psi) * dS;
    }

    double F_ext = F_raw;
    if (solB != nullptr && m_sigma == 0.0) {
        double Rsep = std::abs(zB - zA), Lr = (Nr - 1) * h, a = 0.25 * Rsep * Rsep;
        double CA = solA.C_1d, CB = solB->C_1d, w0 = Lr * Lr + a;
        F_ext += 0.5 * PI * ((CA * CA + CB * CB) * a / (w0 * w0) - (CA + CB) * (CA + CB) / w0);
    }

    double E_tot = E_psi_kin + E_psi_grad + E_int_pot + E_sig_exact;
    double w_ref = 0.5 * (sbgA * solA.omega + (solB ? sbgB * solB->omega : sbgA * solA.omega));
    double Omega_tot = E_tot - w_ref * Q_tot;
    TwoBodyMeas out{E_tot, Q_tot, Omega_tot, F_ext, C_int / (4.0 * PI)};
    double F_tail_print = 0.0;
    if (solB != nullptr && m_sigma == 0.0) {
        double Rsep = std::abs(zB - zA), Lr = (Nr - 1) * h, a = 0.25 * Rsep * Rsep;
        double CA = solA.C_1d, CB = solB->C_1d, w0 = Lr * Lr + a;
        F_tail_print = 0.5 * PI * ((CA * CA + CB * CB) * a / (w0 * w0) - (CA + CB) * (CA + CB) / w0);
    }
    out.F_raw = F_raw; out.F_tail = F_tail_print; out.Lr = (Nr - 1) * h; out.z_mid = g.z(j_mid);
    out.E_psi_kin = E_psi_kin; out.E_psi_grad = E_psi_grad; out.E_int_pot = E_int_pot; out.E_sig_exact = E_sig_exact;
    out.sbgA = sbgA; out.sbgB = sbgB; out.w_ref = w_ref; out.solver = sstats;
    return out;
    };

    // SOR relaxation factor, recomputed exactly as in solve_sigma_elliptic (printed only).
    double rho_jac = 0.5 * (std::cos(PI / Nr) + std::cos(PI / Nz));
    double w_sor = std::min(1.95, 2.0 / (1.0 + std::sqrt(std::max(1e-8, 1.0 - rho_jac * rho_jac))));

    std::vector<double> hist; hist.reserve(static_cast<size_t>(max_iter));
    std::vector<int> pending(ckpts);
    std::sort(pending.begin(), pending.end());
    auto make_diag = [&](int n, double u, bool conv) {
        CkptDiag d; d.n = n; d.max_update = u; d.converged = conv ? 1 : 0; d.w_sor = w_sor;
        int M = std::min(1000, n / 4); d.M = M;
        if (M >= 1 && n - 1 - 2 * M >= 0) {
            d.rho1 = std::pow(hist[n - 1] / hist[n - 1 - M], 1.0 / M);
            d.rho2 = std::pow(hist[n - 1 - M] / hist[n - 1 - 2 * M], 1.0 / M);
        }
        if (d.rho1 > 0 && d.rho1 < 1) d.sigma_err_est = w_sor * u * d.rho1 / (1.0 - d.rho1);
        residual_sigma(g, psi2, sigma, m_sigma, d.res_max, d.res_l2, d.res_jac_max);
        d.wall = std::chrono::duration<double>(std::chrono::steady_clock::now() - t_start).count();
        return d;
    };
    size_t next = 0;
    std::function<void(int, double)> hook = [&](int n, double u) {
        hist.push_back(u);
        bool conv = (u < tol && n > 21);
        while (next < pending.size() && pending[next] == n) {
            SolverStats st; st.iters = n; st.last_max_res = u; st.converged = conv;
            CkptDiag d = make_diag(n, u, conv);
            emit(pending[next], evaluate(st), d);
            ++next;
        }
    };
    SolverStats sstats;
    solve_sigma_elliptic(g, psi2, sigma, m_sigma, max_iter, tol, &sstats, &hook);
    // Checkpoints beyond the actual stopping iteration (tolerance reached earlier) get the final state.
    while (next < pending.size()) {
        CkptDiag d = make_diag(sstats.iters, sstats.last_max_res, sstats.converged);
        emit(pending[next], evaluate(sstats), d);
        ++next;
    }
}

void run_coleman_negative_control() {
    std::cout << "=== TEST 3C(ii): Negative Control — Single Complex Field Coleman Q-Ball (NO gapless sigma) ===\n";
    RadialSoliton qc = build_coleman_qball(0.85);
    std::printf("Coleman Q-ball (omega=%.2f): E_1d = %.4f, Q_1d = %.4f, R_rms = %.3f, kappa = %.4f\n",
                qc.omega, qc.E_1d, qc.Q_1d, qc.R_rms, std::sqrt(1.0 - qc.omega * qc.omega));
    AxisymGrid g(24.0, 32.0, 0.2);
    auto eval_coleman = [&](double R, double dtheta, bool single) {
        const int Nr = g.Nr, Nz = g.Nz; const double h = g.h;
        double cth = std::cos(dtheta), sth = std::sin(dtheta);
        std::vector<double> re(Nr * Nz, 0.0), im(Nr * Nz, 0.0);
        for (int i = 0; i < Nr; ++i) {
            double r_i = g.rho(i);
            for (int j = 0; j < Nz; ++j) {
                double z_j = g.z(j);
                double pr = qc.eval_f(std::hypot(r_i, z_j + 0.5 * R)), pi_ = 0.0;
                if (!single) {
                    double fB = qc.eval_f(std::hypot(r_i, z_j - 0.5 * R));
                    pr += fB * cth; pi_ += fB * sth;
                }
                int id = g.idx(i, j); re[id] = pr; im[id] = pi_;
            }
        }
        double Om = 0.0;
        for (int i = 0; i < Nr - 1; ++i) {
            double r_i = g.rho(i), dV = 2.0 * PI * r_i * h * h;
            for (int j = 1; j < Nz - 1; ++j) {
                int id = g.idx(i, j);
                double dre_r = (i == 0) ? (re[g.idx(1, j)] - re[id]) / h : (re[g.idx(i + 1, j)] - re[g.idx(i - 1, j)]) / (2.0 * h);
                double dim_r = (i == 0) ? (im[g.idx(1, j)] - im[id]) / h : (im[g.idx(i + 1, j)] - im[g.idx(i - 1, j)]) / (2.0 * h);
                double dre_z = (re[g.idx(i, j + 1)] - re[g.idx(i, j - 1)]) / (2.0 * h);
                double dim_z = (im[g.idx(i, j + 1)] - im[g.idx(i, j - 1)]) / (2.0 * h);
                double f2 = re[id] * re[id] + im[id] * im[id];
                double U = f2 - f2 * f2 + (1.0 / 3.0) * f2 * f2 * f2;
                Om += (dre_r*dre_r + dim_r*dim_r + dre_z*dre_z + dim_z*dim_z + U - qc.omega*qc.omega*f2) * dV;
            }
        }
        return Om;
    };
    double Om_s = eval_coleman(0.0, 0.0, true);
    std::cout << "     R   E_int(dtheta=0)   E_int(dtheta=pi)   Sign check\n";
    for (double R : {6.0, 8.0, 10.0, 12.0, 16.0, 20.0}) {
        double E0 = eval_coleman(R, 0.0, false) - 2.0 * Om_s;
        double Epi = eval_coleman(R, PI, false) - 2.0 * Om_s;
        std::printf("  %5.1f  %+15.6e  %+15.6e   %s\n", R, E0, Epi,
                    (E0 < 0 && Epi > 0) ? "ATTRACTIVE(0) vs REPULSIVE(pi)!" : "exponentially tiny");
    }
    std::cout << "\n";
}

// ============================================================================
// TEST 4: Full Real-Time 3+1D Hyperbolic PDE Free-Fall (with Adiabatic IC!)
// ============================================================================
struct FreeFallResult {
    double aA_meas, aB_meas, aRel_meas;
    double aA_pred, aB_pred, aRel_pred;
    double E_drift_rel, Pz_max;
};

FreeFallResult run_freefall_pde(const std::string& label,
                                const RadialSoliton& solA, const RadialSoliton& solB,
                                double R0, double dtheta, int signB,
                                double Lrho, double Lz, double h, double T_end) {
    AxisymGrid g(Lrho, Lz, h);
    const int Nr = g.Nr, Nz = g.Nz, Ntot = Nr * Nz;
    const double h2 = h * h;
    const double dt = 0.32 * h;
    const int nsteps = static_cast<int>(std::round(T_end / dt));

    std::vector<double> re(Ntot, 0.0), im(Ntot, 0.0), sig(Ntot, 1.0);
    std::vector<double> ret(Ntot, 0.0), imt(Ntot, 0.0), sigt(Ntot, 0.0);
    std::vector<double> psi2(Ntot, 0.0);

    // Adiabatic local-background matching: eliminates O(C/R0) initial breathing shock!
    double sbgA = 1.0 - solB.C_1d / R0;
    double sbgB = 1.0 - solA.C_1d / R0;
    double zA0 = -0.5 * R0, zB0 = +0.5 * R0;
    double cth = std::cos(dtheta), sth = std::sin(dtheta);

    for (int i = 0; i < Nr; ++i) {
        double r_i = g.rho(i);
        for (int j = 0; j < Nz; ++j) {
            double z_j = g.z(j);
            int id = g.idx(i, j);
            double rA = std::hypot(r_i, z_j - zA0);
            double rB = std::hypot(r_i, z_j - zB0);
            double fA = sbgA * solA.eval_f(sbgA * rA);
            double wA = sbgA * solA.omega;
            double fB = sbgB * solB.eval_f(sbgB * rB);
            double wB = sbgB * solB.omega;
            re[id]  = fA + fB * cth;
            im[id]  = fB * sth;
            ret[id] = signB * wB * fB * sth;
            imt[id] = -wA * fA - signB * wB * fB * cth;
            psi2[id] = re[id] * re[id] + im[id] * im[id];
            double sA = sbgA * solA.eval_s(sbgA * rA);
            double sB = sbgB * solB.eval_s(sbgB * rB);
            sig[id] = std::clamp(sA + sB - 0.5 * (sbgA + sbgB) + (1.0 - 0.5 * (sbgA + sbgB)), 0.02, 1.0);
        }
    }
    solve_sigma_elliptic(g, psi2, sig, 0.0, 4000, 1e-11);

    std::vector<double> cp(Nr), cm(Nr);
    for (int i = 0; i < Nr; ++i) {
        double r_i = g.rho(i);
        cp[i] = (i + 1.0) * h / r_i;
        cm[i] = (i * h) / r_i;
    }

    std::vector<double> are(Ntot, 0.0), aim(Ntot, 0.0), asig(Ntot, 0.0);
    std::vector<double> are2(Ntot, 0.0), aim2(Ntot, 0.0), asig2(Ntot, 0.0);

    auto compute_acc = [&](const std::vector<double>& r_, const std::vector<double>& i_,
                           const std::vector<double>& s_,
                           std::vector<double>& ar, std::vector<double>& ai, std::vector<double>& as) {
        for (int i = 0; i < Nr - 1; ++i) {
            double c_p = cp[i], c_m = cm[i];
            for (int j = 1; j < Nz - 1; ++j) {
                int id = g.idx(i, j), idp = g.idx(i + 1, j), idm = (i == 0) ? id : g.idx(i - 1, j);
                double lr = (c_p * (r_[idp] - r_[id]) - c_m * (r_[id] - r_[idm]) + r_[id + 1] - 2.0 * r_[id] + r_[id - 1]) / h2;
                double li = (c_p * (i_[idp] - i_[id]) - c_m * (i_[id] - i_[idm]) + i_[id + 1] - 2.0 * i_[id] + i_[id - 1]) / h2;
                double ls = (c_p * (s_[idp] - s_[id]) - c_m * (s_[id] - s_[idm]) + s_[id + 1] - 2.0 * s_[id] + s_[id - 1]) / h2;
                double s2 = s_[id] * s_[id], p2 = r_[id] * r_[id] + i_[id] * i_[id];
                ar[id] = lr - s2 * r_[id];
                ai[id] = li - s2 * i_[id];
                as[id] = ls - 2.0 * p2 * s_[id];
            }
        }
    };

    auto apply_bc = [&](std::vector<double>& r_, std::vector<double>& i_, std::vector<double>& s_) {
        for (int j = 0; j < Nz; ++j) {
            double r_b = g.rho(Nr - 1), z_b = g.z(j), R = std::hypot(r_b, z_b), a = h * (r_b / (R * R));
            s_[g.idx(Nr - 1, j)] = (s_[g.idx(Nr - 2, j)] + a) / (1.0 + a);
            r_[g.idx(Nr - 1, j)] = 0.0; i_[g.idx(Nr - 1, j)] = 0.0;
        }
        for (int i = 0; i < Nr; ++i) {
            double r_b = g.rho(i);
            double z0 = std::abs(g.z(0)), R0b = std::hypot(r_b, z0), a0 = h * (z0 / (R0b * R0b));
            s_[g.idx(i, 0)] = (s_[g.idx(i, 1)] + a0) / (1.0 + a0);
            r_[g.idx(i, 0)] = 0.0; i_[g.idx(i, 0)] = 0.0;
            double z1 = std::abs(g.z(Nz - 1)), R1b = std::hypot(r_b, z1), a1 = h * (z1 / (R1b * R1b));
            s_[g.idx(i, Nz - 1)] = (s_[g.idx(i, Nz - 2)] + a1) / (1.0 + a1);
            r_[g.idx(i, Nz - 1)] = 0.0; i_[g.idx(i, Nz - 1)] = 0.0;
        }
    };

    auto measure_diag = [&](double zA_prev, double zB_prev, double& zA, double& zB, double& E_box, double& Pz_tot) {
        // Track energy-weighted core center of mass (within r < 10 around each soliton!) + total momentum P_z
        double numA = 0, denA = 0, numB = 0, denB = 0;
        E_box = 0; Pz_tot = 0;
        for (int i = 0; i < Nr - 1; ++i) {
            double r_i = g.rho(i), dV = 2.0 * PI * r_i * h * h;
            for (int j = 1; j < Nz - 1; ++j) {
                double z_j = g.z(j);
                int id = g.idx(i, j);
                double p2 = re[id] * re[id] + im[id] * im[id];
                double dre_r = (i == 0) ? (re[g.idx(1, j)] - re[id]) / h : (re[g.idx(i + 1, j)] - re[g.idx(i - 1, j)]) / (2.0 * h);
                double dim_r = (i == 0) ? (im[g.idx(1, j)] - im[id]) / h : (im[g.idx(i + 1, j)] - im[g.idx(i - 1, j)]) / (2.0 * h);
                double ds_r  = (i == 0) ? (sig[g.idx(1, j)] - sig[id]) / h : (sig[g.idx(i + 1, j)] - sig[g.idx(i - 1, j)]) / (2.0 * h);
                double dre_z = (re[g.idx(i, j + 1)] - re[g.idx(i, j - 1)]) / (2.0 * h);
                double dim_z = (im[g.idx(i, j + 1)] - im[g.idx(i, j - 1)]) / (2.0 * h);
                double ds_z  = (sig[g.idx(i, j + 1)] - sig[g.idx(i, j - 1)]) / (2.0 * h);
                double e_psi = (ret[id]*ret[id] + imt[id]*imt[id]) + (dre_r*dre_r + dim_r*dim_r + dre_z*dre_z + dim_z*dim_z)
                             + sig[id]*sig[id]*p2;
                double e_sig = 0.5 * (sigt[id]*sigt[id] + ds_r*ds_r + ds_z*ds_z);
                E_box += (e_psi + e_sig) * dV;
                double pz = -(sigt[id] * ds_z + 2.0 * (ret[id] * dre_z + imt[id] * dim_z));
                Pz_tot += pz * dV;

                if (std::hypot(r_i, z_j - zA_prev) < 11.0) { numA += z_j * e_psi * dV; denA += e_psi * dV; }
                if (std::hypot(r_i, z_j - zB_prev) < 11.0) { numB += z_j * e_psi * dV; denB += e_psi * dV; }
            }
        }
        zA = numA / denA;
        zB = numB / denB;
    };

    compute_acc(re, im, sig, are, aim, asig);

    std::vector<double> ts, zAs, zBs;
    double zA = zA0, zB = zB0, E0 = 0, Pz0 = 0, E_end = 0, Pz_max = 0;
    measure_diag(zA, zB, zA, zB, E0, Pz0);
    ts.push_back(0.0); zAs.push_back(zA); zBs.push_back(zB);

    int sample_every = std::max(1, nsteps / 28);
    for (int step = 1; step <= nsteps; ++step) {
        for (int i = 0; i < Nr - 1; ++i) {
            for (int j = 1; j < Nz - 1; ++j) {
                int id = g.idx(i, j);
                re[id]  += dt * ret[id]  + 0.5 * dt * dt * are[id];
                im[id]  += dt * imt[id]  + 0.5 * dt * dt * aim[id];
                sig[id] += dt * sigt[id] + 0.5 * dt * dt * asig[id];
            }
        }
        apply_bc(re, im, sig);
        compute_acc(re, im, sig, are2, aim2, asig2);
        for (int i = 0; i < Nr - 1; ++i) {
            for (int j = 1; j < Nz - 1; ++j) {
                int id = g.idx(i, j);
                ret[id]  += 0.5 * dt * (are[id]  + are2[id]);
                imt[id]  += 0.5 * dt * (aim[id]  + aim2[id]);
                sigt[id] += 0.5 * dt * (asig[id] + asig2[id]);
            }
        }
        are.swap(are2); aim.swap(aim2); asig.swap(asig2);

        if (step % sample_every == 0 || step == nsteps) {
            double Et, Pzt;
            measure_diag(zA, zB, zA, zB, Et, Pzt);
            ts.push_back(step * dt); zAs.push_back(zA); zBs.push_back(zB);
            E_end = Et;
            if (std::abs(Pzt) > Pz_max) Pz_max = std::abs(Pzt);
        }
    }

    auto fit_accel = [&](const std::vector<double>& y) {
        // Fit y(t) = c0 + c1*t + 0.5*a*t^2 over t in [2.0, T_end]
        double S0=0, S1=0, S2=0, S3=0, S4=0, Y0=0, Y1=0, Y2=0;
        for (size_t k = 0; k < ts.size(); ++k) {
            if (ts[k] < 2.0) continue;
            double t = ts[k], t2 = t*t;
            S0 += 1; S1 += t; S2 += t2; S3 += t2*t; S4 += t2*t2;
            Y0 += y[k]; Y1 += y[k]*t; Y2 += y[k]*t2;
        }
        double A[3][3] = {{S0,S1,S2},{S1,S2,S3},{S2,S3,S4}};
        double B[3] = {Y0,Y1,Y2};
        auto det3 = [](double M[3][3]) {
            return M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])
                 - M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])
                 + M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]);
        };
        double D = det3(A);
        double A2[3][3] = {{S0,S1,B[0]},{S1,S2,B[1]},{S2,S3,B[2]}};
        return 2.0 * det3(A2) / D;
    };

    double aA_meas = fit_accel(zAs);
    double aB_meas = fit_accel(zBs);
    std::vector<double> Rs(ts.size());
    for (size_t k = 0; k < ts.size(); ++k) Rs[k] = zBs[k] - zAs[k];
    double aRel_meas = fit_accel(Rs);

    // Compare against BOTH pure Newtonian ODE AND exact 1PN scalar-gravity geodesic ODE a = -grad(sigma)/sigma!
    std::vector<double> zAn(ts.size()), zBn(ts.size()), Rn(ts.size());
    std::vector<double> zAs1(ts.size()), zBs1(ts.size()), Rs1(ts.size());
    double za = zAs[0], zb = zBs[0], va = 0.0, vb = 0.0, tn = 0.0, dtn = 0.01;
    double za1 = zAs[0], zb1 = zBs[0], va1 = 0.0, vb1 = 0.0;
    double gA = solB.E_1d / (4.0 * PI), gB = solA.E_1d / (4.0 * PI);
    for (size_t k = 0; k < ts.size(); ++k) {
        while (tn < ts[k] - 1e-9) {
            // Pure Newton
            double R = zb - za;
            double aa1 = +gA / (R * R), ab1 = -gB / (R * R);
            za += dtn * va + 0.5 * dtn * dtn * aa1;
            zb += dtn * vb + 0.5 * dtn * dtn * ab1;
            double R2 = zb - za;
            double aa2 = +gA / (R2 * R2), ab2 = -gB / (R2 * R2);
            va += 0.5 * dtn * (aa1 + aa2);
            vb += 0.5 * dtn * (ab1 + ab2);

            // Exact M-FLS scalar geodesic: a_i = -grad(ln sigma) = (C_j / R^2) / (1 - C_j / R)
            double Rp = zb1 - za1;
            double ap1 = +(gA / (Rp * Rp)) / (1.0 - gA / Rp);
            double bp1 = -(gB / (Rp * Rp)) / (1.0 - gB / Rp);
            za1 += dtn * va1 + 0.5 * dtn * dtn * ap1;
            zb1 += dtn * vb1 + 0.5 * dtn * dtn * bp1;
            double Rp2 = zb1 - za1;
            double ap2 = +(gA / (Rp2 * Rp2)) / (1.0 - gA / Rp2);
            double bp2 = -(gB / (Rp2 * Rp2)) / (1.0 - gB / Rp2);
            va1 += 0.5 * dtn * (ap1 + ap2);
            vb1 += 0.5 * dtn * (bp1 + bp2);

            tn += dtn;
        }
        zAn[k] = za; zBn[k] = zb; Rn[k] = zb - za;
        zAs1[k] = za1; zBs1[k] = zb1; Rs1[k] = zb1 - za1;
    }
    double aA_pred = fit_accel(zAn), aB_pred = fit_accel(zBn), aRel_pred = fit_accel(Rn);
    double aA_1pn = fit_accel(zAs1), aB_1pn = fit_accel(zBs1), aRel_1pn = fit_accel(Rs1);
    double E_drift = std::abs(E_end - E0) / std::abs(E0);

    std::printf("  %-35s | R: %.3f->%.3f | aRel/N=%.4f | aRel/1PN=%.4f | dE/E=%.1e | |Pz|=%.2e\n",
                label.c_str(), Rs.front(), Rs.back(),
                aRel_meas / aRel_pred, aRel_meas / aRel_1pn, E_drift, Pz_max);

    if (label.find("In-phase") != std::string::npos || label.find("Unequal") != std::string::npos) {
        std::printf("    aA=%.5f (N:%.5f, 1PN:%.5f) | aB=%.5f (N:%.5f, 1PN:%.5f)\n",
                    aA_meas, aA_pred, aA_1pn, aB_meas, aB_pred, aB_1pn);
        std::cout << "    Trajectory samples (t, R_PDE vs R_Newton vs R_1PN_scalar):\n";
        for (size_t k = 0; k < ts.size(); k += 4) {
            std::printf("      t=%5.1f | zA=%+8.4f (1PN:%+8.4f) | zB=%+8.4f (1PN:%+8.4f) | R_PDE=%8.4f | R_1PN=%8.4f (err=%+.4f)\n",
                        ts[k], zAs[k], zAs1[k], zBs[k], zBs1[k], Rs[k], Rs1[k], Rs[k] - Rs1[k]);
        }
    }
    return {aA_meas, aB_meas, aRel_meas, aA_1pn, aB_1pn, aRel_1pn, E_drift, Pz_max};
}

int run_original_main() {   // [B6c] renamed from main(); body unchanged
    RadialSoliton S1 = build_mfls(0.60); // omega=0.66397, E=25.359, C=2.018, R_rms=4.38
    RadialSoliton S2 = build_mfls(0.30); // omega=0.47403, E=43.658, C=3.474, R_rms=4.68
    std::printf("Reference Soliton S1: omega=%.5f, E=%.4f, Q=%.4f, C=%.5f, R_rms=%.3f\n",
                S1.omega, S1.E_1d, S1.Q_1d, S1.C_1d, S1.R_rms);
    std::printf("Reference Soliton S2: omega=%.5f, E=%.4f, Q=%.4f, C=%.5f, R_rms=%.3f\n\n",
                S2.omega, S2.E_1d, S2.Q_1d, S2.C_1d, S2.R_rms);

    // TEST 3A: Static/Quasi-static Two-Body Energy & Stress-Tensor Force (Adiabatic IC, large 64x80 box)
    std::cout << "=== TEST 3A: Two-Body Interaction E_int|_Q(R) & Stress-Tensor Force F_z(R) (S1 + S1, Adiabatic) ===\n";
    AxisymGrid g_main(64.0, 80.0, 0.25);
    TwoBodyMeas single1 = measure_mfls_config(g_main, S1, 0.0, nullptr, 0.0, 0.0, +1, 0.0, false);
    std::printf("Single S1 on 2D grid (h=0.25, Lr=64, Lz=80): E_2D = %.4f (1D exact = %.4f, err = %.3f%%)\n",
                single1.E_tot, S1.E_1d, 100.0 * std::abs(single1.E_tot - S1.E_1d) / S1.E_1d);

    std::vector<double> R_vals = {12.0, 16.0, 20.0, 24.0, 30.0, 36.0, 44.0};
    std::vector<double> E_in, F_in;
    std::cout << "     R   E_int|_Q(0)   E_int|_Q(pi)  E_int(anti-Q)   E_Newton      E_0/E_N     F_stress      F_Newton     F/F_N\n";
    for (double R : R_vals) {
        auto m0 = measure_mfls_config(g_main, S1, -0.5*R, &S1, +0.5*R, 0.0, +1, 0.0, true);
        auto mp = measure_mfls_config(g_main, S1, -0.5*R, &S1, +0.5*R, PI,  +1, 0.0, true);
        auto ma = measure_mfls_config(g_main, S1, -0.5*R, &S1, +0.5*R, 0.0, -1, 0.0, true);
        // Fixed-Q interaction energy: E_tot - 2*E_1 - omega_ad * (Q_tot - 2*Q_1)
        double w_ad = (1.0 - S1.C_1d / R) * S1.omega;
        double e0 = (m0.E_tot - 2.0 * single1.E_tot) - w_ad * (m0.Q_tot - 2.0 * single1.Q_tot);
        double ep = (mp.E_tot - 2.0 * single1.E_tot) - w_ad * (mp.Q_tot - 2.0 * single1.Q_tot);
        double ea = ma.E_tot - 2.0 * single1.E_tot;
        double eN = -(single1.E_tot * single1.E_tot) / (4.0 * PI * R);
        double fN = -(single1.E_tot * single1.E_tot) / (4.0 * PI * R * R);
        E_in.push_back(e0); F_in.push_back(m0.F_stress_ext);
        std::printf("  %5.1f   %+11.5f   %+11.5f   %+11.5f   %+11.5f    %7.4f   %+11.5f   %+11.5f   %7.4f\n",
                    R, e0, ep, ea, eN, e0 / eN, m0.F_stress_ext, fN, m0.F_stress_ext / fN);
    }

    auto fit_power = [&](const std::vector<double>& Y, int start_idx) {
        double sx=0, sy=0, sxx=0, sxy=0; int n=0;
        for (size_t k = start_idx; k < R_vals.size(); ++k) {
            double x = std::log(R_vals[k]), y = std::log(std::abs(Y[k]));
            sx += x; sy += y; sxx += x*x; sxy += x*y; ++n;
        }
        double p = -(n * sxy - sx * sy) / (n * sxx - sx * sx);
        double A = std::exp((sy + p * sx) / n);
        return std::make_pair(p, A);
    };
    auto [pE, AE] = fit_power(E_in, 3); // R in [24, 44]
    auto [pF, AF] = fit_power(F_in, 3);
    double A_pred = (single1.E_tot * single1.E_tot) / (4.0 * PI);
    std::printf("Power-law fit (weak-field regime R in [24, 44]):\n");
    std::printf("  |E_int(R)| = %.3f * R^(-%.4f)   [Newton prediction: %.3f * R^(-1.0000)]\n", AE, pE, A_pred);
    std::printf("  |F_z(R)|   = %.3f * R^(-%.4f)   [Newton prediction: %.3f * R^(-2.0000)]\n\n", AF, pF, A_pred);

    TwoBodyMeas single2 = measure_mfls_config(g_main, S2, 0.0, nullptr, 0.0, 0.0, +1, 0.0, false);
    auto m12 = measure_mfls_config(g_main, S2, -18.0, &S1, +18.0, 0.0, +1, 0.0, true);
    double e12 = m12.E_tot - single1.E_tot - single2.E_tot;
    double e12_N = -(single1.E_tot * single2.E_tot) / (4.0 * PI * 36.0);
    std::printf("Unequal-mass check S2+S1 at R=36: E_int = %+.5f vs Newton -E1*E2/(4pi*R) = %+.5f (ratio = %.4f)\n\n",
                e12, e12_N, e12 / e12_N);

    // TEST 3B: Resolution & Box-Size Convergence at R = 30
    std::cout << "=== TEST 3B: Resolution & Box-Size Convergence Check (Phase B6) at R = 30 ===\n";
    struct GridSpec { double Lr, Lz, h; const char* tag; };
    for (auto gs : {GridSpec{40, 52, 0.25, "Smaller box (40x52, h=0.25)"},
                    GridSpec{52, 68, 0.25, "Baseline    (52x68, h=0.25)"},
                    GridSpec{64, 80, 0.25, "Larger box  (64x80, h=0.25)"},
                    GridSpec{52, 68, 0.16, "Finer grid  (52x68, h=0.16)"}}) {
        AxisymGrid gg(gs.Lr, gs.Lz, gs.h);
        auto s1g = measure_mfls_config(gg, S1, 0.0, nullptr, 0.0, 0.0, +1, 0.0, false);
        auto m2g = measure_mfls_config(gg, S1, -15.0, &S1, +15.0, 0.0, +1, 0.0, true);
        double eint = m2g.E_tot - 2.0 * s1g.E_tot;
        double eN = -(s1g.E_tot * s1g.E_tot) / (4.0 * PI * 30.0);
        double fN = -(s1g.E_tot * s1g.E_tot) / (4.0 * PI * 900.0);
        std::printf("  %-30s | E1=%.4f | E_int=%+.5f (E/E_N=%.4f) | F_z=%+.5f (F/F_N=%.4f)\n",
                    gs.tag, s1g.E_tot, eint, eint / eN, m2g.F_stress_ext, m2g.F_stress_ext / fN);
    }
    std::cout << "\n";

    // TEST 3C(i): Finite Mediator Mass m_sigma = 0.15
    std::cout << "=== TEST 3C(i): Negative Control — Finite Mediator Mass m_sigma = 0.15 (Yukawa Screening) ===\n";
    double m_sig = 0.15;
    TwoBodyMeas single1_m = measure_mfls_config(g_main, S1, 0.0, nullptr, 0.0, 0.0, +1, m_sig, false);
    std::cout << "     R    E_int(m_s=0.15)    E_int(m_s=0)     Ratio (Yukawa suppression)   exp(-m_s*R)\n";
    for (size_t k = 0; k < R_vals.size(); ++k) {
        double R = R_vals[k];
        auto mm = measure_mfls_config(g_main, S1, -0.5*R, &S1, +0.5*R, 0.0, +1, m_sig, false);
        double em = mm.E_tot - 2.0 * single1_m.E_tot;
        std::printf("  %5.1f    %+13.6f    %+12.5f          %8.5f                  %8.5f\n",
                    R, em, E_in[k], em / E_in[k], std::exp(-m_sig * R));
    }
    std::cout << "\n";

    // TEST 3C(ii): Single-Field Coleman Q-ball
    run_coleman_negative_control();

    // TEST 4: Full Real-Time 3+1D Hyperbolic PDE Free-Fall at R0 = 28, T_end = 28 (zero boundary reflection!)
    std::cout << "=== TEST 4: Full Real-Time 3+1D Hyperbolic PDE Free-Fall (R0=28, Adiabatic IC, ZERO imposed gravity!) ===\n";
    double R0 = 28.0, T_end = 28.0;
    run_freefall_pde("S1+S1 In-phase (dtheta=0, h=0.25)",   S1, S1, R0, 0.0, +1, 48.0, 60.0, 0.25, T_end);
    run_freefall_pde("S1+S1 Out-of-phase (dtheta=pi)",      S1, S1, R0, PI,  +1, 48.0, 60.0, 0.25, T_end);
    run_freefall_pde("S1+anti-S1 (+Q and -Q)",              S1, S1, R0, 0.0, -1, 48.0, 60.0, 0.25, T_end);
    auto r_uneq = run_freefall_pde("S2+S1 Unequal mass (E2/E1=1.722)", S2, S1, R0, 0.0, +1, 48.0, 60.0, 0.25, T_end);
    std::printf("  -> Unequal mass momentum & EP check: |aB/aA| = %.4f (1PN pred = %.4f, Newton E2/E1 = %.4f), aB/aB_1PN = %.4f, aA/aA_1PN = %.4f\n",
                std::abs(r_uneq.aB_meas / r_uneq.aA_meas),
                std::abs(r_uneq.aB_pred / r_uneq.aA_pred),
                S2.E_1d / S1.E_1d,
                r_uneq.aB_meas / r_uneq.aB_pred, r_uneq.aA_meas / r_uneq.aA_pred);
    run_freefall_pde("S1+S1 Finer grid (dtheta=0, h=0.16)", S1, S1, R0, 0.0, +1, 48.0, 60.0, 0.16, T_end);

    return 0;
}

// ============================================================================
// [B6c] Run-matrix control (new). Uses only measure_mfls_config/build_mfls as is.
//   full                                  -> run_original_main() (reproduction guard)
//   sweep ID Lrho Lz h R1,R2,... PM       -> one grid; PM=1 adds position-matched singles
// ============================================================================
static void print_row(const char* kind, const char* id, double Lrho, double Lz_req, double h,
                      const AxisymGrid& g, double R, double zA, double zB,
                      const TwoBodyMeas& m, double wall) {
    std::printf("ROW,%s,%s,%.4f,%.4f,%.4f,%d,%d,%.10f,%.10f,%.10f,%.4f,%.4f,%.4f,"
                "%.15e,%.15e,%.15e,%.15e,%.15e,%.15e,%.15e,%.15e,%.15e,%.15e,%.15e,"
                "%.15e,%.15e,%.15e,%d,%.6e,%d,%.4f\n",
                kind, id, Lrho, Lz_req, h, g.Nr, g.Nz, g.Lz, m.Lr, m.z_mid, R, zA, zB,
                m.E_tot, m.Q_tot, m.Omega_tot, m.F_stress_ext, m.C_tot, m.F_raw, m.F_tail,
                m.E_psi_kin, m.E_psi_grad, m.E_int_pot, m.E_sig_exact,
                m.sbgA, m.sbgB, m.w_ref, m.solver.iters, m.solver.last_max_res,
                m.solver.converged ? 1 : 0, wall);
    std::fflush(stdout);
}

int run_sweep(const char* id, double Lrho, double Lz, double h, const std::vector<double>& Rs, bool pm) {
    RadialSoliton S1 = build_mfls(0.60);
    std::printf("S1,%.17g,%.17g,%.17g,%.17g,%.17g\n", S1.omega, S1.E_1d, S1.Q_1d, S1.C_1d, S1.R_rms);
    AxisymGrid g(Lrho, Lz, h);
    double zmid = g.z((g.Nz - 1) / 2);
    double Rmax = *std::max_element(Rs.begin(), Rs.end());
    std::printf("GRID,%s,Lrho=%.4f,Lz_req=%.4f,h=%.4f,Nr=%d,Nz=%d,Lz_eff=%.10f,Lr=%.10f,zmid=%.3e,margin=%.4f\n",
                id, Lrho, Lz, h, g.Nr, g.Nz, g.Lz, (g.Nr - 1) * h, zmid, g.Lz - 0.5 * Rmax);
    if (std::abs(zmid) > 1e-12) { std::printf("GUARD_FAIL midplane z=%.3e\n", zmid); return 3; }
    if (g.Lz - 0.5 * Rmax < 30.0) { std::printf("GUARD_FAIL axial margin %.4f < 30\n", g.Lz - 0.5 * Rmax); return 4; }
    std::printf("HEADER,kind,id,Lrho,Lz_req,h,Nr,Nz,Lz_eff,Lr,z_mid,R,zA,zB,E_tot,Q_tot,Omega_tot,F_ext,C_tot,"
                "F_raw,F_tail,E_psi_kin,E_psi_grad,E_int_pot,E_sig_exact,sbgA,sbgB,w_ref,"
                "solver_iters,solver_res,solver_conv,wall_s\n");
    using clk = std::chrono::steady_clock;
    {
        auto t0 = clk::now();
        auto m = measure_mfls_config(g, S1, 0.0, nullptr, 0.0, 0.0, +1, 0.0, false);
        double w = std::chrono::duration<double>(clk::now() - t0).count();
        print_row("single0", id, Lrho, Lz, h, g, 0.0, 0.0, 0.0, m, w);
    }
    for (double R : Rs) {
        auto t0 = clk::now();
        auto m = measure_mfls_config(g, S1, -0.5 * R, &S1, +0.5 * R, 0.0, +1, 0.0, true);
        double w = std::chrono::duration<double>(clk::now() - t0).count();
        print_row("two", id, Lrho, Lz, h, g, R, -0.5 * R, +0.5 * R, m, w);
        if (pm) {
            auto t1 = clk::now();
            auto s = measure_mfls_config(g, S1, +0.5 * R, nullptr, 0.0, 0.0, +1, 0.0, false);
            double w1 = std::chrono::duration<double>(clk::now() - t1).count();
            print_row("singlepm", id, Lrho, Lz, h, g, R, +0.5 * R, 0.0, s, w1);
        }
    }
    std::printf("DONE,%s\n", id);
    return 0;
}

// [B6d] one configuration, checkpointed:  one ID Lrho Lz h KIND R MAXITER TOL CK1,CK2,...
//   KIND = single0 (single soliton at z=0) | two (in-phase S1+S1 at -R/2, +R/2, adiabatic), exactly as run_sweep.
//   Each checkpoint prints "CK,<cap>," + the B6c print_row payload (identical format) + diagnostics.
int run_one(const char* id, double Lrho, double Lz, double h, const char* kind, double R,
            int max_iter, double tol, const std::vector<int>& ck) {
    RadialSoliton S1 = build_mfls(0.60);
    std::printf("S1,%.17g,%.17g,%.17g,%.17g,%.17g\n", S1.omega, S1.E_1d, S1.Q_1d, S1.C_1d, S1.R_rms);
    AxisymGrid g(Lrho, Lz, h);
    double zmid = g.z((g.Nz - 1) / 2);
    std::printf("GRID,%s,Lrho=%.4f,Lz_req=%.4f,h=%.4f,Nr=%d,Nz=%d,Lz_eff=%.10f,Lr=%.10f,zmid=%.3e,margin=%.4f\n",
                id, Lrho, Lz, h, g.Nr, g.Nz, g.Lz, (g.Nr - 1) * h, zmid, g.Lz - 0.5 * R);
    if (std::abs(zmid) > 1e-12) { std::printf("GUARD_FAIL midplane z=%.3e\n", zmid); return 3; }
    if (g.Lz - 0.5 * R < 30.0) { std::printf("GUARD_FAIL axial margin %.4f < 30\n", g.Lz - 0.5 * R); return 4; }
    std::printf("RUN,kind=%s,R=%.4f,max_iter=%d,tol=%.3e\n", kind, R, max_iter, tol);
    std::fflush(stdout);
    bool two = std::strcmp(kind, "two") == 0;
    if (!two && std::strcmp(kind, "single0") != 0) { std::printf("BAD_KIND\n"); return 5; }
    double zA = two ? -0.5 * R : 0.0, zB = two ? 0.5 * R : 0.0;
    auto emit = [&](int cap, const TwoBodyMeas& m, const CkptDiag& d) {
        std::printf("CK,%d,%s,%s,%.4f,%.4f,%.4f,%d,%d,%.10f,%.10f,%.10f,%.4f,%.4f,%.4f,"
                    "%.15e,%.15e,%.15e,%.15e,%.15e,%.15e,%.15e,%.15e,%.15e,%.15e,%.15e,"
                    "%.15e,%.15e,%.15e,%d,%.6e,%d,%.4f,"
                    "%d,%.6e,%d,%.10f,%.10f,%d,%.6e,%.6e,%.6e,%.6e,%.6f\n",
                    cap, two ? "two" : "single0", id, Lrho, Lz, h, g.Nr, g.Nz, g.Lz, m.Lr, m.z_mid,
                    two ? R : 0.0, zA, zB,
                    m.E_tot, m.Q_tot, m.Omega_tot, m.F_stress_ext, m.C_tot, m.F_raw, m.F_tail,
                    m.E_psi_kin, m.E_psi_grad, m.E_int_pot, m.E_sig_exact,
                    m.sbgA, m.sbgB, m.w_ref, m.solver.iters, m.solver.last_max_res,
                    m.solver.converged ? 1 : 0, d.wall,
                    d.n, d.max_update, d.converged, d.rho1, d.rho2, d.M, d.res_max, d.res_l2, d.res_jac_max,
                    d.sigma_err_est, d.w_sor);
        std::fflush(stdout);
    };
    if (two) measure_mfls_ckpt(g, S1, zA, &S1, zB, 0.0, +1, 0.0, true, max_iter, tol, ck, emit);
    else     measure_mfls_ckpt(g, S1, 0.0, nullptr, 0.0, 0.0, +1, 0.0, false, max_iter, tol, ck, emit);
    std::printf("DONE,%s\n", id);
    return 0;
}

// [B6d-2b] discriminating control (no solve): residual of both discrete boundary operators applied to the
// analytic field sigma = 1 - C/r_A - C/r_B, C = S1 C_1d, centres at -R/2, +R/2.
//   rho_X(b) = (sigma_b - sigma_{b-1}) - alpha_X(b) (1 - sigma_b)   on all three exterior faces.
int run_bccheck(const char* id, double Lrho, double Lz, double h, double R) {
    RadialSoliton S1 = build_mfls(0.60);
    double C = S1.C_1d, zA = -0.5 * R, zB = 0.5 * R;
    AxisymGrid g(Lrho, Lz, h);
    auto sig = [&](double r, double z) { return 1.0 - C / std::hypot(r, z - zA) - C / std::hypot(r, z - zB); };
    for (int mode = 0; mode < 2; ++mode) {
        g_bc.mode = mode; g_bc.zA = zA; g_bc.zB = zB;
        double mx[3] = {0, 0, 0};
        for (int j = 0; j < g.Nz; ++j) {
            double rb = g.rho(g.Nr - 1), z = g.z(j), sb = sig(rb, z), sm = sig(g.rho(g.Nr - 2), z);
            double a = bc_alpha_lat(h, 0.0, rb, z);
            mx[0] = std::max(mx[0], std::abs((sb - sm) - a * (1.0 - sb)));
        }
        for (int i = 0; i < g.Nr; ++i) {
            double rb = g.rho(i);
            double z0 = g.z(0), s0 = sig(rb, z0), s1 = sig(rb, g.z(1));
            double a0 = bc_alpha_ax(h, 0.0, rb, z0, false);
            mx[1] = std::max(mx[1], std::abs((s0 - s1) - a0 * (1.0 - s0)));
            double zt = g.z(g.Nz - 1), st = sig(rb, zt), st1 = sig(rb, g.z(g.Nz - 2));
            double a1 = bc_alpha_ax(h, 0.0, rb, zt, true);
            mx[2] = std::max(mx[2], std::abs((st - st1) - a1 * (1.0 - st)));
        }
        std::printf("BCCHECK,%s,%g,%g,%g,%d,%d,%g,%.17g,%s,%.6e,%.6e,%.6e,%.6e\n", id, Lrho, Lz, h, g.Nr, g.Nz, R, C,
                    mode == 0 ? "origin" : "two", mx[0], mx[1], mx[2], std::max(mx[0], std::max(mx[1], mx[2])));
    }
    g_bc = BCOption{};
    return 0;
}

int main(int argc, char** argv) {
    if (argc >= 2 && std::strcmp(argv[1], "full") == 0) return run_original_main();
    if (argc == 7 && std::strcmp(argv[1], "bccheck") == 0)
        return run_bccheck(argv[2], std::atof(argv[3]), std::atof(argv[4]), std::atof(argv[5]), std::atof(argv[6]));
    if (argc == 12 && std::strcmp(argv[1], "one") == 0) {   // [B6d-2b] 11th argument: bc=origin | bc=two
        if (std::strcmp(argv[11], "bc=two") == 0) {
            bool two = std::strcmp(argv[6], "two") == 0; double R = std::atof(argv[7]);
            g_bc.mode = 1; g_bc.zA = two ? -0.5 * R : 0.0; g_bc.zB = two ? 0.5 * R : 0.0;
        } else if (std::strcmp(argv[11], "bc=origin") != 0) { std::fprintf(stderr, "bad bc option\n"); return 2; }
        std::printf("BC,%s,zA=%.4f,zB=%.4f\n", g_bc.mode ? "two" : "origin", g_bc.zA, g_bc.zB);
        argc = 11;
    }
    if (argc == 11 && std::strcmp(argv[1], "one") == 0) {
        std::vector<int> ck;
        std::string list = argv[10];
        size_t pos = 0;
        while (pos < list.size()) {
            size_t c = list.find(',', pos);
            if (c == std::string::npos) c = list.size();
            ck.push_back(std::atoi(list.substr(pos, c - pos).c_str()));
            pos = c + 1;
        }
        return run_one(argv[2], std::atof(argv[3]), std::atof(argv[4]), std::atof(argv[5]), argv[6],
                       std::atof(argv[7]), std::atoi(argv[8]), std::atof(argv[9]), ck);
    }
    if (argc == 8 && std::strcmp(argv[1], "sweep") == 0) {
        std::vector<double> Rs;
        std::string list = argv[6];
        size_t pos = 0;
        while (pos < list.size()) {
            size_t c = list.find(',', pos);
            if (c == std::string::npos) c = list.size();
            Rs.push_back(std::atof(list.substr(pos, c - pos).c_str()));
            pos = c + 1;
        }
        return run_sweep(argv[2], std::atof(argv[3]), std::atof(argv[4]), std::atof(argv[5]), Rs,
                         std::atoi(argv[7]) != 0);
    }
    std::fprintf(stderr, "usage: %s full | sweep ID Lrho Lz h R1,R2,... PM | one ID Lrho Lz h KIND R MAXITER TOL CK1,CK2,...\n", argv[0]);
    return 2;
}
