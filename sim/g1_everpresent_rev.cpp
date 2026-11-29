// Phase G1 Numerical Suite: Radiation-Suppressed (T^mu_mu / R-Coupled) & Late-Time Everpresent Lambda
//   vs Planck CMB (EDE < 2%, theta_* < 0.1%) & DESI 2024-2026 BAO + Pantheon+ SNe (w_0, w_a)!
//
//   Physical motivation from Phase F2:
//     Standard Everpresent Lambda failed Planck CMB (0/2000) because 3*H^2*sqrt(V_4) is O(1) at all eras.
//     In radiation domination (w = 1/3), T^mu_mu = -(rho - 3p) = 0 and Ricci scalar R = 0 vanish!
//     Note however that recombination z_CMB = 1090 is ALREADY matter-dominated (z_eq = 3442):
//       f_m(z_CMB) = rho_m / (rho_r + rho_m) = 0.759, f_m(z_CMB)^2 = 0.576!
//   We test FOUR physically distinct models against the EXACT same Planck + DESI/SNe filter:
//     (G1-0) Exact dimensionless scaling diagnostic of 3*H^2*sqrt(V_4) & f_m(a) across cosmic history
//     (G1-A) Linear matter-trace suppression f_m(a) * X_ou / sqrt(V_4) (slow gamma=0.04 & fast gamma=0.25)
//     (G1-B) Quadratic non-conformal suppression f_m(a)^2 * X_ou / sqrt(V_4) (slow & fast gamma)
//     (G1-D) Idealized late-time-only switch (Lambda = 0 for z > 10) to isolate late-time BAO/theta_* survival!
//     (G1-C) Model-independent ceiling on stochastic causal-set noise alpha_max superposed on Lambda_bare,
//            both unsuppressed and f_m^2-suppressed, plus induced CPL (w_0, w_a) vs DESI!
//
// Compile: g++ -O3 -std=c++17 sim/g1_everpresent_rev.cpp -o sim/g1_everpresent_rev
// Run:     ./sim/g1_everpresent_rev

#include <cmath>
#include <cstdio>
#include <vector>
#include <random>
#include <algorithm>
#include <iostream>

constexpr double PI    = 3.14159265358979323846;
constexpr double OM_M0 = 0.315;
constexpr double OM_R0 = 9.15e-5;
constexpr double OM_L0 = 1.0 - OM_M0 - OM_R0;
constexpr double Z_CMB = 1089.9;

struct RevCosmo {
    bool crashed;
    double Om_L0;
    double Om_L_cmb;
    double theta_star;
    double dL_rms_err;
    double H_rms_err;
    double w0_cpl, wa_cpl;
    bool valid_cpl;
    bool phantom_cross;
};

// mode = 0: Planck LCDM reference (+ optional scaling diagnostic print)
// mode = 1: G1-A — Linear matter-trace suppression f_m(a) * X_ou / sqrt(V_4)
// mode = 2: G1-B — Quadratic non-conformal suppression f_m(a)^2 * X_ou / sqrt(V_4)
// mode = 3: G1-C (suppressed) — Lambda_bare + alpha_L * f_m(a)^2 * X_ou / (3*sqrt(V_4))
// mode = 4: G1-C (unsuppressed) — Lambda_bare + alpha_L * X_ou / (3*sqrt(V_4))
// mode = 5: G1-D — Idealized late-time causal-set switch (active only for z < 10, smooth tanh turn-on)
RevCosmo run_universe(int mode, double alpha_L, double gamma_ou, std::mt19937_64& rng,
                      const std::vector<double>* dL_ref, const std::vector<double>* H_ref,
                      std::vector<double>* dL_out = nullptr, std::vector<double>* H_out = nullptr,
                      bool print_diag = false) {
    const double lna_min = -12.0;
    const int N_steps = 400;
    const double dlna = (0.0 - lna_min) / N_steps;
    std::normal_distribution<double> gauss(0.0, 1.0);

    double a0 = std::exp(lna_min);
    double sR = std::sqrt(OM_R0);
    double eta = a0 / sR;
    double t0 = 0.5 * a0 * a0 / sR;
    // Exact radiation-era past lightcone 4-volume: V_4(t) = (8*pi/105) * t^4
    double V4_prev = (8.0 * PI / 105.0) * std::pow(t0, 4);
    double X_ou = (mode > 0) ? gauss(rng) : 0.0;

    std::vector<double> hist_eta; hist_eta.reserve(N_steps);
    std::vector<double> hist_a3dt; hist_a3dt.reserve(N_steps);

    const double R_b = 680.0;
    double r_s_cmb = (a0 / sR) / std::sqrt(3.0);
    double eta_cmb = 0.0;
    bool passed_cmb = false;
    double a_cmb = 1.0 / (1.0 + Z_CMB);
    double Om_L_cmb = 0.0;

    const std::vector<double> z_samples = {0.1, 0.3, 0.5, 0.7, 1.0, 1.5, 2.0};
    std::vector<double> eta_at_z(z_samples.size(), 0.0), H_at_z(z_samples.size(), 0.0);
    std::vector<bool> got_z(z_samples.size(), false);

    const std::vector<double> z_diag = {1e4, 3442.0, 1089.9, 100.0, 10.0, 1.0};
    std::vector<bool> got_diag(z_diag.size(), false);
    if (print_diag) {
        std::cout << "  [G1-0] Exact Dimensionless Scaling Along Planck LCDM Trajectory:\n";
        std::cout << "    Epoch (z)      a          f_m(a)    f_m(a)^2   3*H^2*sqrt(V_4)   Om_L_LCDM\n";
    }

    std::vector<double> rec_a, rec_rhoL;

    auto eval_rhoL = [&](double a, double V4, double X) {
        if (mode == 0) return OM_L0;
        double fm = (OM_M0 / (a*a*a)) / (OM_R0 / (a*a*a*a) + OM_M0 / (a*a*a));
        double supp = 1.0;
        if (mode == 1) supp = fm;
        else if (mode == 2 || mode == 3) supp = fm * fm;
        else if (mode == 4) supp = 1.0;
        else if (mode == 5) {
            // Smooth late-time switch turning on around z = 10 (a = 1/11 = 0.091)
            double a_sw = 1.0 / 11.0;
            supp = 0.5 * (1.0 + std::tanh(3.0 * std::log(a / a_sw)));
        }
        double fluct = (alpha_L / 3.0) * supp * (X / std::sqrt(V4));
        return (mode == 3 || mode == 4) ? (OM_L0 + fluct) : fluct;
    };

    double rho_L_cur = eval_rhoL(a0, V4_prev, X_ou);

    for (int step = 0; step < N_steps; ++step) {
        double lna = lna_min + step * dlna;
        double a = std::exp(lna);
        double a_mid = std::exp(lna + 0.5 * dlna);
        double z = 1.0 / a - 1.0;

        double H2 = OM_R0 / (a*a*a*a) + OM_M0 / (a*a*a) + rho_L_cur;
        if (H2 <= 1e-12) return {true, 0, 0, 0, 1e9, 1e9, 0, 0, false, false};
        double H = std::sqrt(H2);
        double Om_L = rho_L_cur / H2;

        if (print_diag) {
            for (size_t k = 0; k < z_diag.size(); ++k) {
                if (!got_diag[k] && z <= z_diag[k]) {
                    got_diag[k] = true;
                    double fm = (OM_M0 / (a*a*a)) / (OM_R0 / (a*a*a*a) + OM_M0 / (a*a*a));
                    std::printf("    z=%7.1f   %.3e   %.4f     %.4f        %.4f         %.3e\n",
                                z, a, fm, fm*fm, 3.0 * H2 * std::sqrt(V4_prev), Om_L);
                }
            }
        }

        if (!passed_cmb && a >= a_cmb) {
            passed_cmb = true;
            eta_cmb = eta;
            Om_L_cmb = std::abs(Om_L);
        }
        for (size_t k = 0; k < z_samples.size(); ++k) {
            if (!got_z[k] && a >= 1.0 / (1.0 + z_samples[k])) {
                got_z[k] = true;
                eta_at_z[k] = eta;
                H_at_z[k] = H;
            }
        }
        if (a >= 0.40) { rec_a.push_back(a); rec_rhoL.push_back(rho_L_cur); }

        double H_mid = std::sqrt(std::max(1e-12, OM_R0 / std::pow(a_mid, 4) + OM_M0 / std::pow(a_mid, 3) + rho_L_cur));
        double dt = dlna / H_mid;
        double deta = dlna / (a_mid * H_mid);
        double eta_mid = eta + 0.5 * deta;

        if (!passed_cmb) {
            double cs = 1.0 / std::sqrt(3.0 * (1.0 + R_b * a_mid));
            r_s_cmb += cs * deta;
        }
        hist_eta.push_back(eta_mid);
        hist_a3dt.push_back(a_mid * a_mid * a_mid * dt);
        eta += deta;

        double sum_v = 0.0;
        for (size_t j = 0; j < hist_eta.size(); ++j) {
            double de = eta - hist_eta[j];
            sum_v += hist_a3dt[j] * de * de * de;
        }
        double V4_new = (8.0 * PI / 105.0) * std::pow(t0, 4) + (4.0 * PI / 3.0) * sum_v;

        if (mode > 0) {
            double dlnV = std::max(0.0, std::log(V4_new / V4_prev));
            double decay = std::exp(-gamma_ou * dlnV);
            X_ou = decay * X_ou + std::sqrt(std::max(0.0, 1.0 - decay * decay)) * gauss(rng);
            rho_L_cur = eval_rhoL(std::exp(lna + dlna), V4_new, X_ou);
        }
        V4_prev = V4_new;
    }

    double H2_0 = OM_R0 + OM_M0 + rho_L_cur;
    if (H2_0 <= 1e-12) return {true, 0, 0, 0, 1e9, 1e9, 0, 0, false, false};
    double Om_L0 = rho_L_cur / H2_0;
    double H0_eff = std::sqrt(H2_0);
    double theta_star = r_s_cmb / (eta - eta_cmb);

    if (print_diag) {
        double fm0 = OM_M0 / (OM_R0 + OM_M0);
        std::printf("    z=    0.0   1.000e+00   %.4f     %.4f        %.4f         %.3e\n\n",
                    fm0, fm0*fm0, 3.0 * H2_0 * std::sqrt(V4_prev), Om_L0);
    }

    std::vector<double> dL(z_samples.size()), Hnorm(z_samples.size());
    for (size_t k = 0; k < z_samples.size(); ++k) {
        dL[k] = (1.0 + z_samples[k]) * (eta - eta_at_z[k]) * H0_eff;
        Hnorm[k] = H_at_z[k] / H0_eff;
    }
    if (dL_out) *dL_out = dL;
    if (H_out) *H_out = Hnorm;

    double dL_rms = 0.0, H_rms = 0.0;
    if (dL_ref && H_ref) {
        for (size_t k = 0; k < z_samples.size(); ++k) {
            double rd = (dL[k] - (*dL_ref)[k]) / (*dL_ref)[k];
            double rH = (Hnorm[k] - (*H_ref)[k]) / (*H_ref)[k];
            dL_rms += rd * rd; H_rms += rH * rH;
        }
        dL_rms = std::sqrt(dL_rms / z_samples.size());
        H_rms = std::sqrt(H_rms / z_samples.size());
    }

    // Fit effective CPL w(a) = w_0 + w_a*(1 - a) over a in [0.4, 1.0] (z in [0, 1.5])
    double w0 = -1.0, wa = 0.0;
    bool valid_cpl = false, crossed = false;
    bool all_pos = !rec_rhoL.empty();
    for (double v : rec_rhoL) if (v <= 1e-6) all_pos = false;
    if (all_pos && rho_L_cur > 1e-6) {
        double s11=0, s12=0, s22=0, b1=0, b2=0;
        for (size_t k = 0; k < rec_a.size(); ++k) {
            double a = rec_a[k];
            double y = std::log(rec_rhoL[k] / rho_L_cur);
            double x1 = -3.0 * std::log(a);
            double x2 = 3.0 * (a - 1.0 - std::log(a));
            s11 += x1*x1; s12 += x1*x2; s22 += x2*x2;
            b1 += x1*y; b2 += x2*y;
        }
        double det = s11*s22 - s12*s12;
        if (std::abs(det) > 1e-12) {
            double c1 = (s22*b1 - s12*b2) / det;
            double c2 = (s11*b2 - s12*b1) / det;
            w0 = c1 - 1.0;
            wa = c2;
            valid_cpl = true;
            double w_hi = w0 + wa * 0.5; // at z = 1 (a = 0.5)
            crossed = ((w0 > -1.0 && w_hi < -1.0) || (w0 < -1.0 && w_hi > -1.0));
        }
    }

    return {false, Om_L0, Om_L_cmb, theta_star, dL_rms, H_rms, w0, wa, valid_cpl, crossed};
}

double median_vec(std::vector<double> v) {
    if (v.empty()) return 0.0;
    std::sort(v.begin(), v.end());
    return v[v.size() / 2];
}

int main() {
    std::cout << "=== PHASE G1: Radiation-Suppressed & Late-Time Everpresent Lambda vs Planck + DESI ===\n";
    std::mt19937_64 rng(2026112207ULL);
    std::vector<double> dL_ref, H_ref;
    RevCosmo lcdm = run_universe(0, 0.0, 0.0, rng, nullptr, nullptr, &dL_ref, &H_ref, true);
    std::printf("Planck LCDM Baseline: Omega_L0 = %.4f, 100*theta_* = %.4f\n\n", lcdm.Om_L0, 100.0 * lcdm.theta_star);

    auto sweep_model = [&](int mode, const char* title, double gamma_ou, const std::vector<double>& alphas, int N_u) {
        std::cout << title << "\n";
        std::cout << "  alpha_L   Surv%  OmL[.6,.76] +EDE<2% +th<1% +dL<2% +Plk.1% | Cond.Med(EDE, th*, dL)   | <w_0>   <w_a>  Cross%\n";
        for (double al : alphas) {
            int ns=0, nom=0, nede=0, nth1=0, nbao=0, nplk=0, ncpl=0, ncross=0;
            double sw0=0, swa=0;
            std::vector<double> v_ede, v_th, v_dl;
            for (int u = 0; u < N_u; ++u) {
                RevCosmo r = run_universe(mode, al, gamma_ou, rng, &dL_ref, &H_ref);
                if (r.crashed) continue;
                ++ns;
                bool ok_om = (r.Om_L0 >= 0.60 && r.Om_L0 <= 0.76);
                double th_err = std::abs(r.theta_star - lcdm.theta_star) / lcdm.theta_star;
                if (ok_om) {
                    ++nom;
                    v_ede.push_back(r.Om_L_cmb);
                    v_th.push_back(th_err);
                    v_dl.push_back(r.dL_rms_err);
                    if (r.valid_cpl) {
                        ++ncpl; sw0 += r.w0_cpl; swa += r.wa_cpl;
                        if (r.phantom_cross) ++ncross;
                    }
                }
                bool ok_ede = ok_om && (r.Om_L_cmb < 0.02);
                bool ok_th1 = ok_ede && (th_err < 0.01);
                bool ok_bao = ok_th1 && (r.dL_rms_err < 0.02 && r.H_rms_err < 0.03);
                bool ok_plk = ok_bao && (th_err < 0.001);
                if (ok_ede) ++nede; if (ok_th1) ++nth1; if (ok_bao) ++nbao; if (ok_plk) ++nplk;
            }
            if (nom > 0 && ncpl > 0) {
                std::printf("   %5.2f   %5.1f%%    %5.1f%%    %5.2f%%  %5.2f%% %5.2f%% %6.2f%% | (%5.2f%%,%5.1f%%,%5.1f%%) | %+6.2f  %+6.2f  %5.1f%%\n",
                            al, 100.0*ns/N_u, 100.0*nom/N_u, 100.0*nede/N_u, 100.0*nth1/N_u,
                            100.0*nbao/N_u, 100.0*nplk/N_u,
                            100.0*median_vec(v_ede), 100.0*median_vec(v_th), 100.0*median_vec(v_dl),
                            sw0/ncpl, swa/ncpl, 100.0*ncross/ncpl);
            } else {
                std::printf("   %5.2f   %5.1f%%    %5.1f%%    %5.2f%%  %5.2f%% %5.2f%% %6.2f%% |          --             |    --      --      --\n",
                            al, 100.0*ns/N_u, 100.0*nom/N_u, 100.0*nede/N_u, 100.0*nth1/N_u,
                            100.0*nbao/N_u, 100.0*nplk/N_u);
            }
        }
        std::cout << "\n";
    };

    // G1-A: Linear trace suppression f_m(a) — slow (gamma=0.04) and fast (gamma=0.25)
    sweep_model(1, "  [G1-A1] Linear f_m(a) Suppression, Slow Memory (gamma_ou=0.04, N=2000):",
                0.04, {0.15, 0.30, 0.50, 0.80}, 2000);
    sweep_model(1, "  [G1-A2] Linear f_m(a) Suppression, Fast Decorrelation (gamma_ou=0.25, N=2000):",
                0.25, {0.20, 0.40, 0.70, 1.00}, 2000);

    // G1-B: Quadratic non-conformal suppression f_m(a)^2 — slow and fast
    sweep_model(2, "  [G1-B] Quadratic f_m(a)^2 Suppression, Fast Decorrelation (gamma_ou=0.25, N=2000):",
                0.25, {0.25, 0.50, 0.80, 1.20}, 2000);

    // G1-D: Idealized Late-Time-Only Switch (Lambda=0 for z>10!) to test if CMB EDE was the only obstruction!
    sweep_model(5, "  [G1-D] Idealized Late-Time Switch (Lambda=0 for z>10, gamma_ou=0.08, N=2000):",
                0.08, {0.30, 0.60, 1.00, 1.50}, 2000);

    // G1-C: Model-independent upper bound on stochastic causal-set noise alpha_max superposed on Lambda_bare!
    auto sweep_ceiling = [&](int mode, const char* title) {
        std::cout << title << "\n";
        std::cout << "  alpha_noise   RMS |dth*/th*|  RMS d_L err  RMS H(z) err  Pass Planck+DESI% | RMS(w0+1) RMS(wa)  Cross%\n";
        for (double al : {0.0005, 0.001, 0.002, 0.005, 0.010, 0.020, 0.050}) {
            double sth=0, sdl=0, sh=0, sw0=0, swa=0;
            int npass=0, ncpl=0, ncross=0;
            const int N_c = 1000;
            for (int u = 0; u < N_c; ++u) {
                RevCosmo r = run_universe(mode, al, 0.06, rng, &dL_ref, &H_ref);
                double te = std::abs(r.theta_star - lcdm.theta_star) / lcdm.theta_star;
                sth += te * te; sdl += r.dL_rms_err * r.dL_rms_err; sh += r.H_rms_err * r.H_rms_err;
                if (te < 0.001 && r.dL_rms_err < 0.015 && r.Om_L_cmb < 0.02) ++npass;
                if (r.valid_cpl) {
                    ++ncpl;
                    sw0 += (r.w0_cpl + 1.0) * (r.w0_cpl + 1.0);
                    swa += r.wa_cpl * r.wa_cpl;
                    if (r.phantom_cross) ++ncross;
                }
            }
            std::printf("    %7.4f       %7.4f%%      %6.3f%%      %6.3f%%          %5.1f%%       |  %6.3f   %6.3f   %5.1f%%\n",
                        al, 100.0*std::sqrt(sth/N_c), 100.0*std::sqrt(sdl/N_c), 100.0*std::sqrt(sh/N_c),
                        100.0*npass/N_c, std::sqrt(sw0/std::max(1,ncpl)), std::sqrt(swa/std::max(1,ncpl)),
                        100.0*ncross/std::max(1,ncpl));
        }
        std::cout << "\n";
    };

    sweep_ceiling(4, "  [G1-C1] Model-Independent Ceiling — Unsuppressed Noise (Lambda_bare + alpha*X/(3*sqrt(V4)), N=1000):");
    sweep_ceiling(3, "  [G1-C2] Model-Independent Ceiling — f_m^2-Suppressed Noise (Lambda_bare + alpha*f_m^2*X/(3*sqrt(V4)), N=1000):");

    return 0;
}
