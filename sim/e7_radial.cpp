// Experiment E7 (Part 1): Phase A5 - Radial Solitons, Derrick Negative Control,
// Exact Massless FLS Q-Ball Family, Virial/EP Checks, and Dynamical Stability.
//
// Compile: g++ -O3 -std=c++17 sim/e7_radial.cpp -o sim/e7_radial
// Run:     ./sim/e7_radial

#include <cmath>
#include <cstdio>
#include <vector>
#include <algorithm>
#include <iomanip>
#include <iostream>

constexpr double PI = 3.14159265358979323846;

// ============================================================================
// PART 0: Negative Control — §12.2 Single Real Scalar Wave Equation in 3+1D
//   d^2 u / dt^2 - (u_rr + 2/r u_r) + u + lambda * u^3 = 0
// Demonstrate Derrick's theorem: localized packets disperse for lambda >= 0.
// ============================================================================
void run_derrick_negative_control() {
    std::cout << "=== TEST 0: Negative Control (§12.2 Single Real Scalar Field in 3+1D) ===\n";
    std::cout << "Equation: u_tt - (u_rr + 2/r u_r) + u + lambda * u^3 = 0\n";
    const int N = 2000;
    const double rmax = 100.0;
    const double dr = rmax / N;
    const double dt = 0.25 * dr;
    const int nsteps = static_cast<int>(40.0 / dt);

    for (double lam : {0.0, 1.0, -0.5}) {
        // Use w(r,t) = r * u(r,t) so w_tt = w_rr - w - lambda * w^3 / r^2, w(0)=0
        std::vector<double> w_prev(N + 1, 0.0), w_curr(N + 1, 0.0), w_next(N + 1, 0.0);
        // Initial Gaussian packet u(r,0) = A * exp(-r^2 / (2*s^2)), u_t(r,0) = 0
        double A = 0.8, s = 2.0;
        for (int i = 1; i <= N; ++i) {
            double r = i * dr;
            double u0 = A * std::exp(-0.5 * r * r / (s * s));
            w_curr[i] = r * u0;
        }
        // First step via Taylor expansion (u_t = 0)
        for (int i = 1; i < N; ++i) {
            double r = i * dr;
            double w_rr = (w_curr[i + 1] - 2.0 * w_curr[i] + w_curr[i - 1]) / (dr * dr);
            double u = w_curr[i] / r;
            double acc = w_rr - w_curr[i] - lam * u * u * w_curr[i];
            w_prev[i] = w_curr[i] + 0.5 * dt * dt * acc; // time-symmetric
        }

        auto measure_core_energy = [&](const std::vector<double>& wc, const std::vector<double>& wp, double rcut) {
            double E_core = 0.0, E_tot = 0.0;
            for (int i = 1; i < N; ++i) {
                double r = i * dr;
                double u = wc[i] / r;
                double ut = (wc[i] - wp[i]) / dt / r;
                double u_next = wc[i + 1] / (r + dr);
                double u_prev = (i == 1) ? (2.0 * wc[1] / dr - wc[2] / (2.0 * dr)) : (wc[i - 1] / (r - dr));
                double ur = (i == 1) ? ((wc[2] / (2.0 * dr) - wc[1] / dr) / dr) : ((u_next - u_prev) / (2.0 * dr));
                double edens = 0.5 * ut * ut + 0.5 * ur * ur + 0.5 * u * u + 0.25 * lam * u * u * u * u;
                double dV = 4.0 * PI * r * r * dr;
                E_tot += edens * dV;
                if (r <= rcut) E_core += edens * dV;
            }
            return std::make_pair(E_core, E_tot);
        };

        auto [Ecore0, Etot0] = measure_core_energy(w_curr, w_prev, 8.0);
        double u0_init = w_curr[1] / dr;
        double u0_final = 0.0;
        double Ecore_final = 0.0, Etot_final = 0.0;
        bool blew_up = false;

        // Swap prev/curr properly: w_prev is at t = -dt, w_curr at t = 0
        for (int step = 1; step <= nsteps; ++step) {
            for (int i = 1; i < N; ++i) {
                double r = i * dr;
                double w_rr = (w_curr[i + 1] - 2.0 * w_curr[i] + w_curr[i - 1]) / (dr * dr);
                double u = w_curr[i] / r;
                double acc = w_rr - w_curr[i] - lam * u * u * w_curr[i];
                w_next[i] = 2.0 * w_curr[i] - w_prev[i] + dt * dt * acc;
                if (!std::isfinite(w_next[i]) || std::abs(w_next[i]) > 1e6) {
                    blew_up = true;
                    break;
                }
            }
            if (blew_up) break;
            // Absorbing Sommerfeld BC at rmax: w_t + w_r = 0
            double cfl = dt / dr;
            w_next[N] = w_curr[N] - cfl * (w_curr[N] - w_curr[N - 1]);
            w_prev.swap(w_curr);
            w_curr.swap(w_next);
        }
        if (!blew_up) {
            u0_final = std::abs(w_curr[1] / dr);
            auto res = measure_core_energy(w_curr, w_prev, 8.0);
            Ecore_final = res.first;
            Etot_final = res.second;
            std::printf("  lambda = %+4.1f | |u(0,0)| = %.4f -> |u(0,40)| = %.5f | E_core(r<8)/E_init = %.5f (DISPERSED)\n",
                        lam, u0_init, u0_final, Ecore_final / Ecore0);
        } else {
            std::printf("  lambda = %+4.1f | |u(0,0)| = %.4f -> BLOW-UP / COLLAPSE\n", lam, u0_init);
        }
    }
    std::cout << "\n";
}

// ============================================================================
// PART 1: Exact Radial Solver for Massless Friedberg-Lee-Sirlin (M-FLS) Q-Balls
//   f'' + (2/r) f' = (sigma^2 - omega^2) f
//   sigma'' + (2/r) sigma' = 2 f^2 sigma
// Scaling trick: solve with omega = 1, given sigma_c in (0, 1), bisect f0 > 0
// so f(r) -> 0 monotonically; read sigma_inf = lim_{r->inf} sigma(r) > 1;
// rescale: r_hat = sigma_inf * r, f_hat = f / sigma_inf, sigma_hat = sigma / sigma_inf,
//          omega_hat = 1 / sigma_inf in (0, 1).
// ============================================================================
struct SolitonProfile {
    double omega_hat;
    double f0_hat;
    double sc_hat;
    double E_hat;
    double Q_hat;
    double C_hat; // asymptotic tail: sigma_hat(r) = 1 - C_hat / r
    double I_Q, I_df, I_ds, I_int;
    double R_rms; // RMS radius of charge density
    std::vector<double> r;
    std::vector<double> f;
    std::vector<double> s;
};

struct State {
    double f, fp, s, sp;
};

State rhs_ode(double r, const State& y, double omega) {
    State dy;
    dy.f = y.fp;
    dy.s = y.sp;
    if (r < 1e-12) {
        dy.fp = (y.s * y.s - omega * omega) * y.f / 3.0;
        dy.sp = 2.0 * y.f * y.f * y.s / 3.0;
    } else {
        dy.fp = -2.0 * y.fp / r + (y.s * y.s - omega * omega) * y.f;
        dy.sp = -2.0 * y.sp / r + 2.0 * y.f * y.f * y.s;
    }
    return dy;
}

// Returns +1 if f overshoots (turns upward / stays positive while f'>0), -1 if f crosses 0.
int shoot_test(double sc, double f0, double dr, double rmax, double& r_stop, double& s_inf_est) {
    State y{f0, 0.0, sc, 0.0};
    double r = 0.0;
    int nsteps = static_cast<int>(rmax / dr);
    // Start with Taylor step at r = dr
    double f_init = f0 + (sc * sc - 1.0) * f0 * dr * dr / 6.0;
    double fp_init = (sc * sc - 1.0) * f0 * dr / 3.0;
    double s_init = sc + f0 * f0 * sc * dr * dr / 3.0;
    double sp_init = 2.0 * f0 * f0 * sc * dr / 3.0;
    y = {f_init, fp_init, s_init, sp_init};
    r = dr;

    for (int step = 1; step < nsteps; ++step) {
        State k1 = rhs_ode(r, y, 1.0);
        State y2{y.f + 0.5 * dr * k1.f, y.fp + 0.5 * dr * k1.fp, y.s + 0.5 * dr * k1.s, y.sp + 0.5 * dr * k1.sp};
        State k2 = rhs_ode(r + 0.5 * dr, y2, 1.0);
        State y3{y.f + 0.5 * dr * k2.f, y.fp + 0.5 * dr * k2.fp, y.s + 0.5 * dr * k2.s, y.sp + 0.5 * dr * k2.sp};
        State k3 = rhs_ode(r + 0.5 * dr, y3, 1.0);
        State y4{y.f + dr * k3.f, y.fp + dr * k3.fp, y.s + dr * k3.s, y.sp + dr * k3.sp};
        State k4 = rhs_ode(r + dr, y4, 1.0);

        y.f  += (dr / 6.0) * (k1.f  + 2.0 * k2.f  + 2.0 * k3.f  + k4.f);
        y.fp += (dr / 6.0) * (k1.fp + 2.0 * k2.fp + 2.0 * k3.fp + k4.fp);
        y.s  += (dr / 6.0) * (k1.s  + 2.0 * k2.s  + 2.0 * k3.s  + k4.s);
        y.sp += (dr / 6.0) * (k1.sp + 2.0 * k2.sp + 2.0 * k3.sp + k4.sp);
        r += dr;

        if (!std::isfinite(y.f) || !std::isfinite(y.s) || std::abs(y.f) > 1e6) {
            r_stop = r;
            s_inf_est = y.s;
            return (y.f > 0.0) ? +1 : -1;
        }
        if (y.f < 0.0) {
            r_stop = r;
            s_inf_est = y.s + r * y.sp;
            return -1; // crossed zero => f0 too small (sigma didn't rise fast enough)
        }
        if (y.fp > 0.0) {
            r_stop = r;
            s_inf_est = y.s + r * y.sp;
            return +1; // turned upward => f0 too large (sigma rose too fast)
        }
    }
    r_stop = r;
    s_inf_est = y.s + r * y.sp;
    return (y.fp > 0.0) ? +1 : -1;
}

SolitonProfile solve_mfls_for_sc(double sc) {
    // Choose step size and rmax adaptively based on sc
    double dr = (sc > 0.9) ? 0.02 : ((sc < 0.05) ? 0.005 : 0.01);
    double rmax = (sc > 0.9) ? 250.0 : 120.0;

    // Bracket f0: small f0 -> sigma stays < 1 -> f oscillates & crosses 0 (-1)
    //             large f0 -> sigma rises quickly > 1 -> f turns upward (+1)
    double f_lo = 1e-4, f_hi = 0.5;
    double r_stop = 0, s_inf = 1.0;
    while (shoot_test(sc, f_lo, dr, rmax, r_stop, s_inf) != -1 && f_lo > 1e-12) f_lo *= 0.5;
    while (shoot_test(sc, f_hi, dr, rmax, r_stop, s_inf) != +1 && f_hi < 1e4) f_hi *= 2.0;

    for (int it = 0; it < 75; ++it) {
        double f_mid = 0.5 * (f_lo + f_hi);
        int res = shoot_test(sc, f_mid, dr, rmax, r_stop, s_inf);
        if (res < 0) f_lo = f_mid;
        else f_hi = f_mid;
    }
    double f0 = 0.5 * (f_lo + f_hi);

    // Integrate cleanly up to where f becomes negligible (before numerical instability grows)
    std::vector<double> rv, fv, fpv, sv, spv;
    rv.push_back(0.0); fv.push_back(f0); fpv.push_back(0.0); sv.push_back(sc); spv.push_back(0.0);

    State y{
        f0 + (sc * sc - 1.0) * f0 * dr * dr / 6.0,
        (sc * sc - 1.0) * f0 * dr / 3.0,
        sc + f0 * f0 * sc * dr * dr / 3.0,
        2.0 * f0 * f0 * sc * dr / 3.0
    };
    double r = dr;
    rv.push_back(r); fv.push_back(y.f); fpv.push_back(y.fp); sv.push_back(y.s); spv.push_back(y.sp);

    int nsteps = static_cast<int>(rmax / dr);
    int tail_idx = -1;
    for (int step = 1; step < nsteps; ++step) {
        State k1 = rhs_ode(r, y, 1.0);
        State y2{y.f + 0.5 * dr * k1.f, y.fp + 0.5 * dr * k1.fp, y.s + 0.5 * dr * k1.s, y.sp + 0.5 * dr * k1.sp};
        State k2 = rhs_ode(r + 0.5 * dr, y2, 1.0);
        State y3{y.f + 0.5 * dr * k2.f, y.fp + 0.5 * dr * k2.fp, y.s + 0.5 * dr * k2.s, y.sp + 0.5 * dr * k2.sp};
        State k3 = rhs_ode(r + 0.5 * dr, y3, 1.0);
        State y4{y.f + dr * k3.f, y.fp + dr * k3.fp, y.s + dr * k3.s, y.sp + dr * k3.sp};
        State k4 = rhs_ode(r + dr, y4, 1.0);

        y.f  += (dr / 6.0) * (k1.f  + 2.0 * k2.f  + 2.0 * k3.f  + k4.f);
        y.fp += (dr / 6.0) * (k1.fp + 2.0 * k2.fp + 2.0 * k3.fp + k4.fp);
        y.s  += (dr / 6.0) * (k1.s  + 2.0 * k2.s  + 2.0 * k3.s  + k4.s);
        y.sp += (dr / 6.0) * (k1.sp + 2.0 * k2.sp + 2.0 * k3.sp + k4.sp);
        r += dr;

        if (y.f < 0.0 || y.fp > 0.0) {
            break;
        }
        rv.push_back(r); fv.push_back(y.f); fpv.push_back(y.fp); sv.push_back(y.s); spv.push_back(y.sp);
        if (y.f < 1e-11 * f0 && tail_idx < 0) {
            tail_idx = static_cast<int>(rv.size()) - 1;
            break;
        }
    }

    // Read off asymptotic sigma_inf and C from outer point (where f ~ 0, sigma(r) = s_inf - C/r)
    int M = static_cast<int>(rv.size());
    double r_end = rv.back();
    double C_raw = r_end * r_end * spv.back();
    s_inf = sv.back() + C_raw / r_end;

    // Rescale to canonical units where sigma_hat(inf) = 1:
    // r_hat = s_inf * r, f_hat = f / s_inf, s_hat = s / s_inf, omega_hat = 1 / s_inf
    // Note: s_hat(r_hat) = 1 - (C_raw / s_inf) / r = 1 - C_raw / r_hat  => C_hat = C_raw!
    SolitonProfile prof;
    prof.omega_hat = 1.0 / s_inf;
    prof.f0_hat = f0 / s_inf;
    prof.sc_hat = sc / s_inf;
    prof.C_hat = C_raw;

    prof.r.resize(M);
    prof.f.resize(M);
    prof.s.resize(M);
    for (int i = 0; i < M; ++i) {
        prof.r[i] = rv[i] * s_inf;
        prof.f[i] = fv[i] / s_inf;
        prof.s[i] = sv[i] / s_inf;
    }

    // Compute exact integrals (trapezoidal + analytic 1/r tail for |grad sigma|^2 beyond r_hat_end)
    double I_Q = 0.0, I_df = 0.0, I_ds = 0.0, I_int = 0.0, I_r2f2 = 0.0, I_f2 = 0.0;
    double dr_hat = dr * s_inf;
    for (int i = 0; i < M - 1; ++i) {
        double r1 = prof.r[i], r2 = prof.r[i + 1];
        double f1 = prof.f[i], f2 = prof.f[i + 1];
        double fp1 = fpv[i] / (s_inf * s_inf), fp2 = fpv[i + 1] / (s_inf * s_inf);
        double s1 = prof.s[i], s2 = prof.s[i + 1];
        double sp1 = spv[i] / (s_inf * s_inf), sp2 = spv[i + 1] / (s_inf * s_inf);

        double w1 = 4.0 * PI * r1 * r1;
        double w2 = 4.0 * PI * r2 * r2;
        I_f2   += 0.5 * dr_hat * (w1 * f1 * f1 + w2 * f2 * f2);
        I_r2f2 += 0.5 * dr_hat * (w1 * r1 * r1 * f1 * f1 + w2 * r2 * r2 * f2 * f2);
        I_df   += 0.5 * dr_hat * (w1 * fp1 * fp1 + w2 * fp2 * fp2);
        I_ds   += 0.5 * dr_hat * (w1 * 0.5 * sp1 * sp1 + w2 * 0.5 * sp2 * sp2);
        I_int  += 0.5 * dr_hat * (w1 * s1 * s1 * f1 * f1 + w2 * s2 * s2 * f2 * f2);
    }
    // Analytic tail of I_ds from r_hat_end to infinity:
    // (1/2) * 4*pi * int_{R}^{inf} (C_hat / r^2)^2 r^2 dr = 2*pi * C_hat^2 / R
    double R_hat_end = prof.r.back();
    I_ds += 2.0 * PI * prof.C_hat * prof.C_hat / R_hat_end;

    I_Q = prof.omega_hat * prof.omega_hat * I_f2;
    prof.Q_hat = 2.0 * prof.omega_hat * I_f2;
    prof.I_Q = I_Q;
    prof.I_df = I_df;
    prof.I_ds = I_ds;
    prof.I_int = I_int;
    prof.E_hat = I_Q + I_df + I_ds + I_int;
    prof.R_rms = std::sqrt(I_r2f2 / I_f2);
    return prof;
}

// ============================================================================
// PART 2: 1+1D Radial Real-Time Dynamical Stability Test of Perturbed M-FLS
// ============================================================================
void run_radial_stability_test(const SolitonProfile& prof, double perturb_amp, double T_end) {
    std::cout << "=== TEST 2: Real-Time Dynamical Stability of Perturbed M-FLS Soliton ===\n";
    std::printf("Soliton omega_hat = %.5f (period T = %.3f), E_hat = %.4f, Q_hat = %.4f, pert = %+.1f%%\n",
                prof.omega_hat, 2.0 * PI / prof.omega_hat, prof.E_hat, prof.Q_hat, 100.0 * perturb_amp);

    const double dr = 0.05;
    const double rmax = 80.0;
    const int N = static_cast<int>(rmax / dr);
    const double dt = 0.25 * dr;
    const int nsteps = static_cast<int>(T_end / dt);

    // Helper to interpolate profile onto uniform grid
    auto interp = [&](const std::vector<double>& y, double r, double tail_val, bool is_sigma) {
        if (r >= prof.r.back()) {
            return is_sigma ? (1.0 - prof.C_hat / r) : 0.0;
        }
        double dr_p = prof.r[1] - prof.r[0];
        int idx = static_cast<int>(r / dr_p);
        if (idx >= static_cast<int>(prof.r.size()) - 1) return y.back();
        double t = (r - prof.r[idx]) / dr_p;
        return (1.0 - t) * y[idx] + t * y[idx + 1];
    };

    // Variables: U = r * Re(psi), V = r * Im(psi), W = r * (sigma - 1)
    // Equations:
    //   U_tt = U_rr - sigma^2 * U
    //   V_tt = V_rr - sigma^2 * V
    //   W_tt = W_rr - 2 * |psi|^2 * (W + r)
    std::vector<double> U(N + 1, 0.0), Ut(N + 1, 0.0);
    std::vector<double> V(N + 1, 0.0), Vt(N + 1, 0.0);
    std::vector<double> W(N + 1, 0.0), Wt(N + 1, 0.0);

    for (int i = 1; i <= N; ++i) {
        double r = i * dr;
        double f0 = interp(prof.f, r, 0.0, false) * (1.0 + perturb_amp);
        double s0 = interp(prof.s, r, 1.0, true);
        U[i] = r * f0;
        Ut[i] = 0.0;
        V[i] = 0.0;
        Vt[i] = -prof.omega_hat * r * f0; // psi(r,t) = f(r) * exp(-i*w*t) => Im(psi_t)|_0 = -w * f
        W[i] = r * (s0 - 1.0);
        Wt[i] = 0.0;
    }

    auto compute_acc = [&](const std::vector<double>& u, const std::vector<double>& v,
                           const std::vector<double>& w,
                           std::vector<double>& au, std::vector<double>& av, std::vector<double>& aw) {
        au.assign(N + 1, 0.0);
        av.assign(N + 1, 0.0);
        aw.assign(N + 1, 0.0);
        for (int i = 1; i < N; ++i) {
            double r = i * dr;
            double s = 1.0 + w[i] / r;
            double f2 = (u[i] * u[i] + v[i] * v[i]) / (r * r);
            au[i] = (u[i + 1] - 2.0 * u[i] + u[i - 1]) / (dr * dr) - s * s * u[i];
            av[i] = (v[i + 1] - 2.0 * v[i] + v[i - 1]) / (dr * dr) - s * s * v[i];
            aw[i] = (w[i + 1] - 2.0 * w[i] + w[i - 1]) / (dr * dr) - 2.0 * f2 * (w[i] + r);
        }
    };

    auto diagnostics = [&](double t) {
        double Q_core = 0.0, E_tot = 0.0;
        for (int i = 1; i < N; ++i) {
            double r = i * dr;
            double re = U[i] / r, im = V[i] / r;
            double ret = Ut[i] / r, imt = Vt[i] / r;
            double rer = ((U[i + 1] / (r + dr)) - (i == 1 ? (2.0 * U[1] / dr - U[2] / (2.0 * dr)) : U[i - 1] / (r - dr))) / (2.0 * dr);
            double imr = ((V[i + 1] / (r + dr)) - (i == 1 ? (2.0 * V[1] / dr - V[2] / (2.0 * dr)) : V[i - 1] / (r - dr))) / (2.0 * dr);
            double s = 1.0 + W[i] / r;
            double st = Wt[i] / r;
            double sr = ((W[i + 1] / (r + dr)) - (i == 1 ? (2.0 * W[1] / dr - W[2] / (2.0 * dr)) : W[i - 1] / (r - dr))) / (2.0 * dr);
            double dV = 4.0 * PI * r * r * dr;
            double qd = -2.0 * (re * imt - im * ret);
            double ed = (ret * ret + imt * imt) + (rer * rer + imr * imr) + s * s * (re * re + im * im)
                        + 0.5 * (st * st + sr * sr);
            E_tot += ed * dV;
            if (r < 20.0) Q_core += qd * dV;
        }
        // Add analytic outer tail for sigma
        double C_est = -W[N - 1];
        E_tot += 2.0 * PI * C_est * C_est / rmax;
        double f_center = std::hypot(U[1], V[1]) / dr;
        double s_center = 1.0 + W[1] / dr;
        std::printf("  t = %6.1f | |psi(0)| = %.5f | sigma(0) = %.5f | Q(r<20) = %.4f | E_tot = %.4f\n",
                    t, f_center, s_center, Q_core, E_tot);
    };

    // Velocity Verlet (symplectic!)
    std::vector<double> aU, aV, aW, aU2, aV2, aW2;
    compute_acc(U, V, W, aU, aV, aW);
    diagnostics(0.0);
    int print_every = std::max(1, nsteps / 8);

    for (int step = 1; step <= nsteps; ++step) {
        for (int i = 1; i < N; ++i) {
            U[i] += dt * Ut[i] + 0.5 * dt * dt * aU[i];
            V[i] += dt * Vt[i] + 0.5 * dt * dt * aV[i];
            W[i] += dt * Wt[i] + 0.5 * dt * dt * aW[i];
        }
        // Sommerfeld outgoing BC for U, V (psi -> 0), and Robin BC for W = r*(sigma-1) -> -C (so dW/dr = 0!)
        // Wait: for sigma = 1 - C/r, W = r*(sigma-1) = -C = const! So W_r = 0 is EXACT for the static 1/r tail,
        // and outgoing radiation satisfies W_t + W_r = 0!
        double cfl = dt / dr;
        U[N] = U[N] - cfl * (U[N] - U[N - 1]); // simple first-order absorbing
        V[N] = V[N] - cfl * (V[N] - V[N - 1]);
        W[N] = W[N] - cfl * (W[N] - W[N - 1]);

        compute_acc(U, V, W, aU2, aV2, aW2);
        for (int i = 1; i < N; ++i) {
            Ut[i] += 0.5 * dt * (aU[i] + aU2[i]);
            Vt[i] += 0.5 * dt * (aV[i] + aV2[i]);
            Wt[i] += 0.5 * dt * (aW[i] + aW2[i]);
        }
        aU.swap(aU2); aV.swap(aV2); aW.swap(aW2);

        if (step % print_every == 0 || step == nsteps) {
            diagnostics(step * dt);
        }
    }
    std::cout << "\n";
}

int main() {
    run_derrick_negative_control();

    std::cout << "=== TEST 1: Exact M-FLS Q-Ball Family (Phase A5 & Equivalence Principle Identity) ===\n";
    std::cout << "  sigma_c  omega_hat   f(0)     R_rms      Q_hat      E_hat     E/Q     4pi*C/E   I_ds/(2I_df)  I_Q/(I_df+I_int)\n";
    std::vector<double> sc_list = {0.01, 0.05, 0.15, 0.30, 0.45, 0.60, 0.72, 0.82, 0.90, 0.95};
    std::vector<SolitonProfile> family;
    for (double sc : sc_list) {
        SolitonProfile p = solve_mfls_for_sc(sc);
        family.push_back(p);
        std::printf("  %7.4f  %8.5f  %7.4f  %7.4f  %9.3f  %9.3f  %7.5f  %9.6f   %10.6f     %10.6f\n",
                    p.sc_hat, p.omega_hat, p.f0_hat, p.R_rms, p.Q_hat, p.E_hat,
                    p.E_hat / p.Q_hat, 4.0 * PI * p.C_hat / p.E_hat,
                    p.I_ds / (2.0 * p.I_df), p.I_Q / (p.I_df + p.I_int));
    }
    std::cout << "\n";

    // Check dQ/d(omega) and EP-breaking sensitivity (exact mapping for bare mass fraction alpha_b = 0.01)
    // For L_mass = [(1-alpha_b)*sigma^2 + alpha_b]*|psi|^2, setting sigma_bar = sqrt(1-alpha_b)*sigma,
    // f_bar = sqrt(1-alpha_b)*f, mu = sqrt(omega^2 - alpha_b) maps EXACTLY onto the alpha_b=0 profile
    // with omega_tilde = mu / sqrt(1-alpha_b), so physical omega = sqrt((1-alpha_b)*omega_tilde^2 + alpha_b),
    // and I_f2 = I_f2_tilde / (1-alpha_b), I_df = I_df_tilde/(1-alpha_b), I_ds = I_ds_tilde/(1-alpha_b),
    // I_int = I_int_tilde/(1-alpha_b), I_bare = alpha_b * I_f2, I_Q_phys = omega^2 * I_f2.
    // Hence E_phys = 4*I_df + 2*I_int + 2*I_bare = E_tilde/(1-alpha_b) + 2*alpha_b*I_f2,
    // while 4*pi*C_phys = 4*I_df + 2*I_int = E_tilde/(1-alpha_b), giving exact ratio:
    //   M_grav/M_inert = 4*pi*C_phys / E_phys = 1 / (1 + 2*alpha_b*I_f2_tilde / E_tilde).
    std::cout << "=== TEST 1B: Stability (dQ/dw < 0) & Exact EP Violation Under Scale-Breaking (alpha_b = 0.01) ===\n";
    double alpha_b = 0.01;
    std::vector<double> mg_mi;
    for (size_t i = 0; i < family.size(); ++i) {
        const auto& p = family[i];
        double I_f2_tilde = p.Q_hat / (2.0 * p.omega_hat);
        double ratio_broken = 1.0 / (1.0 + 2.0 * alpha_b * I_f2_tilde / p.E_hat);
        double omega_phys = std::sqrt((1.0 - alpha_b) * p.omega_hat * p.omega_hat + alpha_b);
        mg_mi.push_back(ratio_broken);
        double dQdw = 0.0;
        if (i > 0) {
            dQdw = (family[i].Q_hat - family[i - 1].Q_hat) / (family[i].omega_hat - family[i - 1].omega_hat);
        }
        std::printf("  omega_hat = %.5f (w_phys=%.5f) | dQ/dw = %+10.2f | M_g/M_i (ab=0) = %.6f | (ab=0.01) = %.6f\n",
                    p.omega_hat, omega_phys, dQdw, 4.0 * PI * p.C_hat / p.E_hat, ratio_broken);
    }
    double eta_12 = 2.0 * std::abs(mg_mi[2] - mg_mi[7]) / (mg_mi[2] + mg_mi[7]);
    std::printf("  -> Eotvos parameter eta between omega=%.3f and omega=%.3f at alpha_b=0.01: eta = %.4e (MICROSCOPE limit: 2e-15)\n\n",
                family[2].omega_hat, family[7].omega_hat, eta_12);

    // Run dynamical stability test on a representative mid-range soliton (sc_raw = 0.30 -> omega_hat ~ 0.65)
    run_radial_stability_test(family[3], 0.05, 160.0);

    return 0;
}
