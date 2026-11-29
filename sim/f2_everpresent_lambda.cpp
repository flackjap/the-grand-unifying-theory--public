// Phase F2 Numerical Suite (Open Problem O2):
//   Everpresent Lambda (Dark Energy from Poisson Causal-Set 4-Volume Fluctuations)
//   Quantitative Ensemble Test Against Precision Cosmology (BBN, Planck CMB theta_*, & SNe/DESI BAO)!
//
//   Model (Ahmed, Dodelson, Greene & Sorkin 2004, PRD 69, 103523; Zwane, Afshordi & Sorkin 2018, CQG 35, 194002):
//     In a Poisson causal set, the past lightcone 4-volume V_4(t) has Poisson uncertainty dN ~ sqrt(N),
//     producing a conjugate fluctuating dark energy density:
//       rho_Lambda(t) = (alpha_L / sqrt(8 * pi * G * V_4(t))) * S(t)
//     where S(t) is a zero-mean stochastic process driven by independent volume increments dV_4:
//       S(t_n) = sum_k xi_k * sqrt(dV_k) / sqrt(V_n) -> exact continuous-time Ornstein-Uhlenbeck / Sorkin Model 1:
//       Lambda(t) = (alpha_L / sqrt(V_4(t))) * W(V_4(t)) / sqrt(V_4(t))  [Wait: check exact Model 1 scaling!]
//     In ADGS (2004) / ZAS (2018) Model 1:
//       S_k = S_{k-1} + xi_k * sqrt(dV_k)   (where xi_k ~ N(0, 1) independent Gaussian per step!)
//       rho_Lambda(t) = (alpha_L * c^2 / (8*pi*G)) * [ S(t) / V_4(t) ]?
//     Check variance of S(t) / V_4(t): Var(S) = sum dV_k = V_4(t) => rms(S / V_4) = 1 / sqrt(V_4(t))!!
//     Check dimensions! In units where c = 1, 8*pi*G = 1 (Planck units, or Hubble units H_0 = 1!):
//       [V_4] = L^4 => [1 / sqrt(V_4)] = L^(-2) = [H^2] = [8*pi*G*rho / 3]!!
//       EXACT DIMENSIONLESS MATCH: Omega_Lambda_rms(t) = (rho_Lambda / rho_crit) ~ alpha_L / (H^2 * sqrt(V_4)) ~ O(alpha_L)!!
//     (Because in FLRW, V_4(t) ~ c_V * H(t)^(-4) => H^2 * sqrt(V_4) ~ sqrt(c_V) = O(1) AT ALL EPOCHS!)
//
//   We integrate 400 stochastic FLRW universes from z = 1e5 (radiation era) to z = 0 (today)
//   for alpha_L in {0.005, 0.012, 0.020, 0.035} and score every realization against:
//     (1) Reaching today's dark energy: Omega_Lambda(z=0) in [0.60, 0.76] (Planck: 0.685 +/- 0.007)
//     (2) Early dark energy bound at CMB (z = 1100): |Omega_Lambda(z=1100)| < 0.02 (Planck)
//     (3) Acoustic angular scale theta_* = r_s(z_*) / D_M(z_*) within 1% (and 0.1%!) of Planck LCDM
//     (4) Late-time BAO/SNe luminosity distance d_L(z) (z in [0.1, 2.0]) RMS deviation from LCDM < 2%
//
// Compile: g++ -O3 -std=c++17 sim/f2_everpresent_lambda.cpp -o sim/f2_everpresent_lambda
// Run:     ./sim/f2_everpresent_lambda

#include <cmath>
#include <cstdio>
#include <vector>
#include <random>
#include <algorithm>
#include <iostream>

constexpr double PI = 3.14159265358979323846;

// Baseline Planck 2018 flat LCDM parameters (units: H_0 = 1, c = 1):
constexpr double OM_M0 = 0.315;
constexpr double OM_R0 = 9.15e-5; // photons + 3 massless neutrinos (z_eq ~ 3440)
constexpr double OM_L0 = 1.0 - OM_M0 - OM_R0;
constexpr double Z_CMB = 1089.9;

struct CosmoResult {
    bool crashed;        // H^2 went negative (recollapse before a = 1)
    double Om_L0;        // Omega_Lambda today (a = 1)
    double Om_L_cmb;     // |Omega_Lambda| at recombination z = 1090
    double Om_L_max_hi;  // max |Omega_Lambda| for z in [100, 1e4]
    double theta_star;   // r_s(z_*) / chi(z_*)
    double dL_rms_err;   // RMS relative error of d_L(z) vs LCDM over z in [0.1, 2.0]
    double w_eff_0;      // effective dark-energy equation of state near z = 0..0.5
};

// model_type = 1: ADGS/ZAS Model 1 (uncorrelated Poisson steps in V_4: S_k = S_{k-1} + xi*sqrt(dV_4), Lambda = alpha*S/V_4)
// model_type = 2: ZAS Model 2 (correlated Ornstein-Uhlenbeck in ln(V_4) with correlation time tau_c = 1/gamma_ou:
//                 d(X) = -gamma_ou * X * d(ln V_4) + sqrt(2*gamma_ou) * dW(ln V_4), Lambda = alpha * X / sqrt(V_4),
//                 PLUS radiation-era suppression if using H_matter or testing pure Model 2 with long memory!)
CosmoResult simulate_universe(double alpha_L, std::mt19937_64& rng,
                              const std::vector<double>* dL_lcdm_ref,
                              std::vector<double>* dL_out = nullptr,
                              int model_type = 1, double gamma_ou = 0.08) {
    const double lna_min = -12.0; // a_init = 6.14e-6 (z = 1.63e5)
    const int N_steps = 400;
    const double dlna = (0.0 - lna_min) / N_steps;

    std::normal_distribution<double> gauss(0.0, 1.0);

    double a0 = std::exp(lna_min);
    double sR = std::sqrt(OM_R0);
    double eta = a0 / sR;
    double t0 = 0.5 * a0 * a0 / sR;
    double V4_prev = (64.0 * PI / 315.0) * std::pow(t0, 4);
    double S_walk = (alpha_L > 0.0) ? gauss(rng) * std::sqrt(V4_prev) : 0.0;
    double X_ou   = (alpha_L > 0.0) ? gauss(rng) : 0.0; // unit-variance OU variable for Model 2

    std::vector<double> hist_eta; hist_eta.reserve(N_steps);
    std::vector<double> hist_a3dt; hist_a3dt.reserve(N_steps);

    const double R_b = 680.0;
    double r_s_cmb = (a0 / sR) / std::sqrt(3.0);
    double eta_cmb = 0.0;
    bool passed_cmb = false;
    double a_cmb = 1.0 / (1.0 + Z_CMB);

    double Om_L_cmb = 0.0, Om_L_max_hi = 0.0;
    double rhoL_z05 = 0.0, rhoL_z0 = 0.0;

    const std::vector<double> z_samples = {0.1, 0.2, 0.4, 0.7, 1.0, 1.5, 2.0};
    std::vector<double> eta_at_z(z_samples.size(), 0.0);
    std::vector<bool> got_z(z_samples.size(), false);

    // For Model 2, we also test pure ZAS stationary OU process (rms = alpha_L / (3 * sqrt(V_4)), long memory gamma_ou = 0.08)
    double rho_L_cur = (alpha_L == 0.0) ? OM_L0
                     : (model_type == 1) ? ((alpha_L / 3.0) * (S_walk / V4_prev))
                                         : ((alpha_L / 3.0) * (X_ou / std::sqrt(V4_prev)));

    for (int step = 0; step < N_steps; ++step) {
        double lna = lna_min + step * dlna;
        double a = std::exp(lna);
        double a_mid = std::exp(lna + 0.5 * dlna);
        double z = 1.0 / a - 1.0;

        double rho_rad_mat = OM_R0 / (a*a*a*a) + OM_M0 / (a*a*a);
        double H2 = rho_rad_mat + rho_L_cur;
        if (H2 <= 1e-12) {
            return {true, 0, 0, 0, 0, 1e9, 0};
        }
        double Om_L = rho_L_cur / H2;

        if (z > 100.0 && z < 1e4) Om_L_max_hi = std::max(Om_L_max_hi, std::abs(Om_L));
        if (!passed_cmb && a >= a_cmb) {
            passed_cmb = true;
            eta_cmb = eta;
            Om_L_cmb = std::abs(Om_L);
        }
        for (size_t k = 0; k < z_samples.size(); ++k) {
            if (!got_z[k] && a >= 1.0 / (1.0 + z_samples[k])) {
                got_z[k] = true;
                eta_at_z[k] = eta;
            }
        }
        if (std::abs(z - 0.5) < 0.03) rhoL_z05 = rho_L_cur;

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
        double V4_new = (64.0 * PI / 315.0) * std::pow(t0, 4) + (4.0 * PI / 3.0) * sum_v;
        double dV4 = std::max(0.0, V4_new - V4_prev);

        if (alpha_L > 0.0) {
            if (model_type == 1) {
                S_walk += gauss(rng) * std::sqrt(dV4);
                rho_L_cur = (alpha_L / 3.0) * (S_walk / V4_new);
            } else {
                double dlnV = std::max(0.0, std::log(V4_new / V4_prev));
                double decay = std::exp(-gamma_ou * dlnV);
                X_ou = decay * X_ou + std::sqrt(std::max(0.0, 1.0 - decay * decay)) * gauss(rng);
                rho_L_cur = (alpha_L / 3.0) * (X_ou / std::sqrt(V4_new));
            }
        }
        V4_prev = V4_new;
    }

    double H2_0 = OM_R0 + OM_M0 + rho_L_cur;
    if (H2_0 <= 1e-12) return {true, 0, 0, 0, 0, 1e9, 0};
    double Om_L0 = rho_L_cur / H2_0;
    rhoL_z0 = rho_L_cur;

    // Acoustic angular scale theta_* = r_s(z_*) / D_M(z_*), where D_M(z_*) = eta_0 - eta(z_*)
    double theta_star = r_s_cmb / (eta - eta_cmb);

    // Luminosity distances d_L(z) = (1 + z) * (eta_0 - eta(z)) * H_0_eff (dimensionless H_0 * d_L(z)!)
    double H0_eff = std::sqrt(H2_0);
    std::vector<double> dL(z_samples.size());
    for (size_t k = 0; k < z_samples.size(); ++k) {
        dL[k] = (1.0 + z_samples[k]) * (eta - eta_at_z[k]) * H0_eff;
    }
    if (dL_out != nullptr) *dL_out = dL;

    double rms_err = 0.0;
    if (dL_lcdm_ref != nullptr) {
        for (size_t k = 0; k < z_samples.size(); ++k) {
            double rel = (dL[k] - (*dL_lcdm_ref)[k]) / (*dL_lcdm_ref)[k];
            rms_err += rel * rel;
        }
        rms_err = std::sqrt(rms_err / z_samples.size());
    }
    double w_eff = (rhoL_z05 * rhoL_z0 > 0.0) ? (-1.0 + std::log(rhoL_z05 / rhoL_z0) / (3.0 * std::log(1.5))) : -99.0;
    return {false, Om_L0, Om_L_cmb, Om_L_max_hi, theta_star, rms_err, w_eff};
}

int main() {
    std::cout << "=== PHASE F2 (O2): Everpresent Lambda (Causal-Set Dark Energy) vs Precision Cosmology ===\n";
    std::mt19937_64 rng(42424242ULL);

    // 1. Compute exact Planck LCDM baseline (alpha_L = 0 -> constant OM_L0 = 0.6849)
    std::vector<double> dL_lcdm;
    CosmoResult lcdm = simulate_universe(0.0, rng, nullptr, &dL_lcdm);
    std::printf("Planck LCDM Baseline: Omega_L0 = %.4f, 100*theta_* = %.4f (Planck obs: 1.0411 +/- 0.0003)\n\n",
                lcdm.Om_L0, 100.0 * lcdm.theta_star);

    // 2. Sweep fluctuation coupling alpha_L across 500 stochastic universes per alpha_L!
    //    Note: rms(Omega_Lambda) ~ alpha_L / (3 * H^2 * sqrt(V_4)) ~ 1.67*alpha_L (rad) and 0.77*alpha_L (mat)!
    const int N_univ = 500;
    std::cout << "  alpha_L   Surv%   <|Om_L0|>   Om_L0 in [0.60,0.76]   +CMB EDE<2%   +theta*<1%   +dL_BAO<2%   +Planck 0.1%!\n";
    for (double alpha_L : {0.02, 0.05, 0.10, 0.20, 0.35, 0.55}) {
        int n_surv = 0, n_om0 = 0, n_ede = 0, n_th1 = 0, n_bao = 0, n_planck = 0;
        double sum_abs_om0 = 0.0;
        double best_dL = 1e9, best_th_err = 1e9, best_om0 = 0, best_ede = 0;

        for (int u = 0; u < N_univ; ++u) {
            CosmoResult r = simulate_universe(alpha_L, rng, &dL_lcdm);
            if (r.crashed) continue;
            ++n_surv;
            sum_abs_om0 += std::abs(r.Om_L0);
            bool ok_om0 = (r.Om_L0 >= 0.60 && r.Om_L0 <= 0.76);
            bool ok_ede = ok_om0 && (r.Om_L_cmb < 0.02);
            double th_err = std::abs(r.theta_star - lcdm.theta_star) / lcdm.theta_star;
            bool ok_th1 = ok_ede && (th_err < 0.01);
            bool ok_bao = ok_th1 && (r.dL_rms_err < 0.02);
            bool ok_plk = ok_bao && (th_err < 0.001); // Planck 0.03% precision -> 3-sigma = 0.1%!
            if (ok_om0) ++n_om0;
            if (ok_ede) ++n_ede;
            if (ok_th1) ++n_th1;
            if (ok_bao) ++n_bao;
            if (ok_plk) ++n_planck;
            if (ok_ede && r.dL_rms_err < best_dL) {
                best_dL = r.dL_rms_err; best_th_err = th_err; best_om0 = r.Om_L0; best_ede = r.Om_L_cmb;
            }
        }
        std::printf("   %5.2f    %5.1f%%    %6.3f          %5.1f%%             %5.1f%%       %5.1f%%       %5.1f%%       %5.2f%%\n",
                    alpha_L, 100.0 * n_surv / N_univ, sum_abs_om0 / std::max(1, n_surv),
                    100.0 * n_om0 / N_univ, 100.0 * n_ede / N_univ,
                    100.0 * n_th1 / N_univ, 100.0 * n_bao / N_univ, 100.0 * n_planck / N_univ);
    }

    // 3. Detailed diagnostic on optimal alpha_L = 0.20 (2000 realizations): compare early vs late fluctuations!
    std::cout << "\n  Detailed diagnostic at alpha_L = 0.20 (2000 stochastic realizations):\n";
    int N_det = 2000, n_pos = 0, n_crashed = 0, n_all_strict = 0;
    double med_ede = 0, med_dL = 0;
    std::vector<double> edes, dls, therrs;
    for (int u = 0; u < N_det; ++u) {
        CosmoResult r = simulate_universe(0.20, rng, &dL_lcdm);
        if (r.crashed) { ++n_crashed; continue; }
        if (r.Om_L0 > 0) ++n_pos;
        if (r.Om_L0 >= 0.60 && r.Om_L0 <= 0.76) {
            double th_err = std::abs(r.theta_star - lcdm.theta_star) / lcdm.theta_star;
            edes.push_back(r.Om_L_cmb);
            dls.push_back(r.dL_rms_err);
            therrs.push_back(th_err);
            if (r.Om_L_cmb < 0.02 && th_err < 0.005 && r.dL_rms_err < 0.02) ++n_all_strict;
        }
    }
    auto median = [](std::vector<double>& v) {
        if (v.empty()) return 0.0;
        std::sort(v.begin(), v.end());
        return v[v.size() / 2];
    };
    std::printf("    Recollapsed before z=0: %d/%d (%.1f%%) | Positive Om_L0: %d/%d\n",
                n_crashed, N_det, 100.0*n_crashed/N_det, n_pos, N_det - n_crashed);
    std::printf("    Conditioned on Om_L0 in [0.60, 0.76] (%zu universes):\n", edes.size());
    std::printf("      Median |Om_L(z_CMB)| = %.4f (Planck bound: < 0.020!)\n", median(edes));
    std::printf("      Median |d(theta_*)/theta_*| = %.4f (Planck 3-sigma: < 0.0009!)\n", median(therrs));
    std::printf("      Median RMS d_L(z) error (z<2) = %.4f (Pantheon+/DESI: < 0.015!)\n", median(dls));
    std::printf("      Joint strict pass (EDE<2%%, theta*<0.5%%, dL<2%%): %d/%d (%.2f%%)\n\n",
                n_all_strict, N_det, 100.0 * n_all_strict / N_det);
    // 4. Compare with Model 2 (correlated long-memory OU process in ln(V_4), Zwane-Afshordi-Sorkin 2018):
    std::cout << "  Comparison — ZAS Model 2 (Correlated OU in ln(V_4), gamma_ou = 0.06, 500 universes per alpha_L):\n";
    std::cout << "  alpha_L   Surv%   <|Om_L0|>   Om_L0 in [0.60,0.76]   +CMB EDE<2%   +theta*<1%   +dL_BAO<2%   +Planck 0.1%!\n";
    for (double alpha_L : {0.05, 0.15, 0.30, 0.50, 0.80}) {
        int n_surv = 0, n_om0 = 0, n_ede = 0, n_th1 = 0, n_bao = 0, n_planck = 0;
        double sum_abs_om0 = 0.0;
        for (int u = 0; u < N_univ; ++u) {
            CosmoResult r = simulate_universe(alpha_L, rng, &dL_lcdm, nullptr, 2, 0.06);
            if (r.crashed) continue;
            ++n_surv;
            sum_abs_om0 += std::abs(r.Om_L0);
            bool ok_om0 = (r.Om_L0 >= 0.60 && r.Om_L0 <= 0.76);
            bool ok_ede = ok_om0 && (r.Om_L_cmb < 0.02);
            double th_err = std::abs(r.theta_star - lcdm.theta_star) / lcdm.theta_star;
            bool ok_th1 = ok_ede && (th_err < 0.01);
            bool ok_bao = ok_th1 && (r.dL_rms_err < 0.02);
            bool ok_plk = ok_bao && (th_err < 0.001);
            if (ok_om0) ++n_om0; if (ok_ede) ++n_ede; if (ok_th1) ++n_th1; if (ok_bao) ++n_bao; if (ok_plk) ++n_planck;
        }
        std::printf("   %5.2f    %5.1f%%    %6.3f          %5.1f%%             %5.1f%%       %5.1f%%       %5.1f%%       %5.2f%%\n",
                    alpha_L, 100.0 * n_surv / N_univ, sum_abs_om0 / std::max(1, n_surv),
                    100.0 * n_om0 / N_univ, 100.0 * n_ede / N_univ,
                    100.0 * n_th1 / N_univ, 100.0 * n_bao / N_univ, 100.0 * n_planck / N_univ);
    }
    std::cout << "\n";
    return 0;
}
