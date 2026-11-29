// Phase H2 Numerical Suite (Open Problem O3b — Quantum-Geometry Interferometry / GQuEST):
//   Complete SI Noise-Budget & Discovery-Reach Model for Causal-Diamond Metric Fluctuations
//   (Verlinde-Zurek / Banks-Zurek / Pixellon) Across FOUR Real Experimental Platforms:
//     (1) LIGO O4 (L = 4000 m, Fabry-Perot finesse F = 450, f = 100 Hz)
//     (2) Fermilab Holometer (L = 40 m, simple Michelson cross-corr, f = 1-3 MHz)
//     (3) GQuEST Homodyne (L = 5 m, simple Michelson cross-corr, f = 10-20 MHz)
//     (4) GQuEST Single-Photon Counting (SPC, L = 5 m, SNSPD + filter cavity, f = 15 MHz)
//
//   Includes ALL real instrumental & environmental noise channels in SI units:
//     - Photon shot noise S_L^shot(f) with exact Michelson round-trip transfer sinc^(-2)(2*pi*f*L/c)
//     - Quantum radiation-pressure noise S_L^RP(f) (proves SQL is irrelevant at MHz!)
//     - Mirror coating Brownian thermal noise S_L^therm(f) (fused silica vs crystalline GaAs/AlGaAs!)
//     - Residual vacuum gas refractive-index phase noise S_L^gas(f) (exponentially suppressed at MHz!)
//     - SNSPD dark counts & carrier-leakage photon background for GQuEST SPC!
//
// Compile: g++ -O3 -std=c++17 sim/h2_gquest_interferometer.cpp -o sim/h2_gquest_interferometer
// Run:     ./sim/h2_gquest_interferometer

#include <cmath>
#include <cstdio>
#include <vector>
#include <string>
#include <algorithm>
#include <iostream>

constexpr double PI    = 3.14159265358979323846;
constexpr double G_N   = 6.67430e-11;      // m^3/(kg s^2)
constexpr double C_0   = 2.99792458e8;     // m/s
constexpr double HBAR  = 1.054571817e-34;  // J s
constexpr double K_B   = 1.380649e-23;     // J/K
constexpr double L_PL  = 1.616255e-35;     // sqrt(hbar*G/c^3) [m]

inline double sinc_val(double x) {
    return (std::abs(x) < 1e-8) ? (1.0 - x*x/6.0) : (std::sin(x) / x);
}

struct IfoConfig {
    std::string name;
    double L;           // arm length [m]
    double P_bs;        // optical power incident on beamsplitter [W]
    double lambda;      // laser wavelength [m]
    double eta_det;     // total optical + photodetection quantum efficiency
    double M_mir;       // mirror mass [kg]
    double T_mir;       // mirror temperature [K]
    double w0;          // laser beam waist radius on mirrors [m]
    double phi_coat;    // effective coating loss angle (d_coat/w0 * phi_mat)
    double P_gas;       // residual H2 gas pressure in beam tube [Pa]
    double f_opt;       // target operating frequency [Hz]
    double df_bw;       // detection bandwidth [Hz]
    double N_mir;       // effective number of uncorrelated mirror surfaces
    bool is_spc;        // true = GQuEST Single-Photon Counting (SNSPD); false = homodyne/cross-corr
    double R_dark;      // SNSPD dark-count + residual carrier leakage rate [s^-1] (if SPC)
    double finesse;     // Fabry-Perot finesse (1.0 for simple Michelson; 450 for LIGO)
};

struct NoiseBudget {
    double S_qg_a1;     // Verlinde-Zurek PSD at alpha_VZ = 1 [m^2/Hz]
    double S_shot;      // photon shot noise PSD [m^2/Hz]
    double S_rp;        // quantum radiation-pressure PSD [m^2/Hz]
    double S_therm;     // coating Brownian thermal noise PSD [m^2/Hz]
    double S_gas;       // residual H2 gas refractive-index PSD [m^2/Hz]
    double S_tot_inst;  // total instrumental PSD [m^2/Hz]
    double t_5sig_a1;   // integration time [s] for 5-sigma detection at alpha_VZ = 1
    double alpha_100h;  // minimum detectable alpha_VZ (5-sigma) in T = 100 hours!
    double Ndot_sig_a1; // signal photon rate [s^-1] at alpha_VZ = 1 (for SPC)
    double Ndot_bg_tot; // total background photon rate [s^-1] (dark + thermal photons!)
};

// Exact Verlinde-Zurek causal-diamond length PSD [m^2/Hz], normalized so int_0^inf S_L(f) df = alpha_VZ * l_Pl * L
double S_L_verlinde_zurek(double f, double L, double alpha_vz) {
    double sc = sinc_val(2.0 * PI * f * L / C_0);
    return alpha_vz * (4.0 * L_PL * L * L / C_0) * sc * sc;
}

NoiseBudget evaluate_ifo(const IfoConfig& cfg, double f, double alpha_vz = 1.0) {
    double omega0 = 2.0 * PI * C_0 / cfg.lambda;
    double sc = sinc_val(2.0 * PI * f * cfg.L / C_0);
    double resp2 = std::max(1e-12, sc * sc);

    // 1. Signal: Verlinde-Zurek causal-diamond PSD [m^2/Hz]
    double S_qg = S_L_verlinde_zurek(f, cfg.L, alpha_vz);

    // 2. Quantum shot noise [m^2/Hz] (for Fabry-Perot LIGO, arm power gain ~(2*F/pi)^2 improves shot noise)
    double fp_gain = (cfg.finesse > 1.5) ? (2.0 * cfg.finesse / PI) : 1.0;
    double f_pole = (cfg.finesse > 1.5) ? (C_0 / (4.0 * cfg.finesse * cfg.L)) : 1e12;
    double fp_roll = 1.0 + (f / f_pole) * (f / f_pole);
    double S_shot = (HBAR * C_0 * cfg.lambda / (4.0 * PI * cfg.P_bs * cfg.eta_det))
                    * (fp_roll / (fp_gain * fp_gain)) / resp2;

    // 3. Quantum radiation-pressure noise [m^2/Hz]
    double P_arm = 0.5 * cfg.P_bs * fp_gain;
    double S_rp = (16.0 * HBAR * P_arm * omega0 / (cfg.M_mir * cfg.M_mir * C_0 * C_0 * std::pow(2.0 * PI * f, 4)))
                  * (4.0 / fp_roll); // 4 mirrors in Michelson arms

    // 4. Mirror coating Brownian thermal noise [m^2/Hz] (fused silica substrate Y = 72 GPa, sigma = 0.17)
    //    S_x^therm(f) = N_mir * (2 k_B T / (pi^(3/2) * f)) * ((1 - sigma^2) / (w0 * Y)) * phi_coat
    const double Y_sub = 7.2e10;  // Pa
    const double sig_p = 0.17;
    double S_therm = cfg.N_mir * (2.0 * K_B * cfg.T_mir / (std::pow(PI, 1.5) * f))
                     * ((1.0 - sig_p * sig_p) / (cfg.w0 * Y_sub)) * cfg.phi_coat;

    // 5. Residual H2 gas refractive-index phase noise [m^2/Hz] (Zucker & Whitcomb 1996)
    //    H2 molecular polarizability alpha_H2 = 8.0e-31 m^3 (SI: alpha_SI / (4*pi*eps_0) = 0.80 A^3), m_H2 = 3.347e-27 kg
    const double m_H2 = 3.347e-27;
    const double alpha_pol = 8.0e-31; // m^3
    double n_mol = cfg.P_gas / (K_B * 300.0);
    double v0 = std::sqrt(2.0 * K_B * 300.0 / m_H2);
    double expo = 2.0 * PI * f * cfg.w0 / v0;
    double S_gas = (expo < 300.0) ? ((4.0 * n_mol * std::pow(2.0 * PI * alpha_pol, 2) * cfg.L / (v0 * cfg.w0)) * std::exp(-expo)) : 0.0;

    double S_tot = S_shot + S_rp + S_therm + S_gas;

    // 6. Detection SNR, 5-sigma integration time (at alpha_VZ = 1), and 100-hour 5-sigma alpha_VZ reach!
    double t_5sig = 0.0, alpha_100h = 0.0, Ndot_sig = 0.0, Ndot_bg = 0.0;
    const double T_100h = 100.0 * 3600.0;

    if (!cfg.is_spc) {
        // Homodyne / Dual-Interferometer Cross-Correlation:
        //   SNR = (S_qg / S_tot) * sqrt(2 * df_bw * T)  (factor sqrt(2) for cross-corr of 2 IFOs; LIGO 2 detectors)
        //   Wait: if S_therm is uncorrelated between 2 co-located IFOs, S_tot = S_shot + S_rp + S_therm + S_gas!
        double ratio = S_qg / S_tot;
        t_5sig = 25.0 / (2.0 * cfg.df_bw * ratio * ratio);
        alpha_100h = (5.0 / std::sqrt(2.0 * cfg.df_bw * T_100h)) * (S_tot / S_qg);
    } else {
        // GQuEST Single-Photon Counting (McCuller 2022; Vermeulen et al. 2025 PRX 15, 011034):
        //   Photon rate per sideband from length noise PSD S_L: Ndot = 0.25 * df_bw * (S_L / S_shot)
        //   (includes thermal-noise sideband photons as real irreducible optical background!)
        Ndot_sig = 0.25 * cfg.df_bw * (S_qg / S_shot);
        double Ndot_therm = 0.25 * cfg.df_bw * ((S_therm + S_rp + S_gas) / S_shot);
        Ndot_bg = cfg.R_dark + Ndot_therm;
        // Poisson counting SNR = Ndot_sig * T / sqrt((Ndot_sig + Ndot_bg) * T) = 5
        //   => T = 25 * (Ndot_sig + Ndot_bg) / Ndot_sig^2
        t_5sig = 25.0 * (Ndot_sig + Ndot_bg) / (Ndot_sig * Ndot_sig);
        // Solve for alpha_min at T_100h: (a * N_s * T)^2 = 25 * (a * N_s + N_bg) * T
        //   => (N_s * T) * a^2 - 25 * a - 25 * (N_bg / N_s) = 0
        double A_q = Ndot_sig * T_100h;
        alpha_100h = (25.0 + std::sqrt(625.0 + 100.0 * A_q * (Ndot_bg / Ndot_sig))) / (2.0 * A_q);
    }

    return {S_qg, S_shot, S_rp, S_therm, S_gas, S_tot, t_5sig, alpha_100h, Ndot_sig, Ndot_bg};
}

int main() {
    std::cout << "=== PHASE H2 (O3b): Realistic SI Noise Budget & Reach for Quantum-Geometry Interferometry (GQuEST) ===\n";
    std::printf("Fundamental Planck-time strain scale: 2*sqrt(l_Pl / c) = %.3e Hz^(-1/2) (at alpha_VZ = 1)\n\n",
                2.0 * std::sqrt(L_PL / C_0));

    // Define 5 realistic benchmark configurations spanning LIGO O4, Holometer, and GQuEST (Homodyne vs SPC, SiO2 vs Crystalline)
    std::vector<IfoConfig> cfgs = {
        // 1. LIGO O4 (4000 m, Fabry-Perot F=450, P_bs=5 kW, f=100 Hz, 40 kg mirrors, 5.5 cm beam, realistic S_h^1/2 ~ 3.5e-24)
        {"(1) LIGO O4 (4 km FP, 100 Hz)",
         4000.0, 5000.0, 1064e-9, 0.85, 40.0, 300.0, 0.055, 1.5e-8, 1e-7, 100.0, 100.0, 4.0, false, 0.0, 450.0},
        // 2. Fermilab Holometer (40 m simple Michelson, P_bs=2 kW, f=1.8 MHz, df=1.5 MHz)
        {"(2) Holometer (40 m Mich, 1.8 MHz)",
         40.0, 2000.0, 1064e-9, 0.85, 0.25, 300.0, 0.002, 5.0e-7, 1e-5, 1.8e6, 1.5e6, 2.0, false, 0.0, 1.0},
        // 3. GQuEST Homodyne Baseline (5 m Mich, P_bs=10 kW, 1550 nm, f=8 MHz optimal sweet spot, df=10 MHz)
        {"(3) GQuEST Homodyne (5 m, 8 MHz)",
         5.0, 10000.0, 1550e-9, 0.85, 0.10, 300.0, 0.002, 5.0e-8, 1e-6, 8.0e6, 10.0e6, 2.0, false, 0.0, 1.0},
        // 4. GQuEST SPC — Standard Silica Coatings (5 m, 10 kW, f=8 MHz, df_filt=20 kHz, dark=0.01/s)
        {"(4) GQuEST SPC Silica (5 m, 8 MHz)",
         5.0, 10000.0, 1550e-9, 0.85, 0.10, 300.0, 0.002, 5.0e-7, 1e-6, 8.0e6, 20.0e3, 2.0, true, 0.01, 1.0},
        // 5. GQuEST SPC — Low-Loss Crystalline Coatings (phi_eff=5e-8, w0=2 mm, dark=0.01/s, f=8 MHz)
        {"(5) GQuEST SPC Cryst. (5 m, 8 MHz)",
         5.0, 10000.0, 1550e-9, 0.85, 0.10, 300.0, 0.002, 5.0e-8, 1e-6, 8.0e6, 20.0e3, 2.0, true, 0.01, 1.0},
    };

    // TEST H2-1: Full SI Amplitude Spectral Density Budget [m / sqrt(Hz)] at each platform's operating frequency!
    std::cout << "=== TEST H2-1: Complete SI Length-Noise ASD Budget [m/sqrt(Hz)] & 5-Sigma Discovery Reach ===\n";
    std::cout << "  Platform                            f_op      S_QG^1/2   S_shot^1/2  S_RP^1/2   S_th^1/2   S_gas^1/2  | T_5sig(a=1)   alpha_min(100h)\n";
    for (const auto& c : cfgs) {
        auto b = evaluate_ifo(c, c.f_opt, 1.0);
        char tbuf[32];
        if (b.t_5sig_a1 < 1.0) std::snprintf(tbuf, sizeof(tbuf), "%6.2f ms", b.t_5sig_a1 * 1e3);
        else if (b.t_5sig_a1 < 3600.0) std::snprintf(tbuf, sizeof(tbuf), "%6.1f s ", b.t_5sig_a1);
        else if (b.t_5sig_a1 < 86400.0) std::snprintf(tbuf, sizeof(tbuf), "%6.1f h ", b.t_5sig_a1 / 3600.0);
        else std::snprintf(tbuf, sizeof(tbuf), "%6.1f d ", b.t_5sig_a1 / 86400.0);
        std::printf("  %-35s %7.2gHz  %.2e   %.2e   %.2e   %.2e   %.2e  | %10s     %.2e\n",
                    c.name.c_str(), c.f_opt, std::sqrt(b.S_qg_a1), std::sqrt(b.S_shot),
                    std::sqrt(b.S_rp), std::sqrt(b.S_therm), std::sqrt(b.S_gas), tbuf, b.alpha_100h);
    }

    // TEST H2-2: GQuEST Frequency Sweep (1 MHz to 30 MHz) — Signal Transfer vs Thermal Coating Floor & SPC Photon Rates!
    std::cout << "\n=== TEST H2-2: GQuEST SPC Frequency Sweep (L = 5 m, f_0 = c/(2L) = 30 MHz, Crystalline Coating) ===\n";
    std::cout << "  Freq (MHz)  S_QG^1/2 (m/rtHz)  S_h_QG^1/2 (Hz^-1/2)  S_th^1/2 (m/rtHz)  Ndot_sig(a=1)  Ndot_bg(tot)  T_5sig(a=1)  alpha_min(100h)\n";
    const auto& gq = cfgs[4];
    for (double fmhz : {1.0, 3.0, 5.0, 10.0, 15.0, 20.0, 25.0, 28.0}) {
        auto b = evaluate_ifo(gq, fmhz * 1e6, 1.0);
        std::printf("    %5.1f        %.3e          %.3e            %.3e          %.4f /s      %.4f /s     %7.1f s      %.2e\n",
                    fmhz, std::sqrt(b.S_qg_a1), std::sqrt(b.S_qg_a1) / gq.L, std::sqrt(b.S_therm),
                    b.Ndot_sig_a1, b.Ndot_bg_tot, b.t_5sig_a1, b.alpha_100h);
    }

    // TEST H2-3: Model Discrimination — Why LIGO Constrained Naive Flat-Spectrum VZ, Yet GQuEST Uniquely Tests
    //            Cavity-Averaged / High-l Pixellon Models!
    //   Compare standard Verlinde-Zurek (flat to DC) vs Cavity-Suppressed (1/F^2 in Fabry-Perot) vs MHz-Peaked (f/f_0)^2!
    std::cout << "\n=== TEST H2-3: 100-Hour 5-Sigma Reach on alpha_VZ Under Three Physical UV Spectral Models ===\n";
    std::cout << "  UV Spectral Model                          LIGO O4 (4 km)   Holometer (40 m)   GQuEST Homod (5 m)   GQuEST SPC (5 m)\n";
    auto b_ligo = evaluate_ifo(cfgs[0], cfgs[0].f_opt, 1.0);
    auto b_holo = evaluate_ifo(cfgs[1], cfgs[1].f_opt, 1.0);
    auto b_ghom = evaluate_ifo(cfgs[2], cfgs[2].f_opt, 1.0);
    auto b_gspc = evaluate_ifo(cfgs[4], cfgs[4].f_opt, 1.0);

    // Model I: Flat-to-DC causal-diamond sinc^2 (naive Verlinde-Zurek)
    std::printf("  (I)   Flat-to-DC sinc^2 (naive VZ)           %.2e          %.2e            %.2e           %.2e\n",
                b_ligo.alpha_100h, b_holo.alpha_100h, b_ghom.alpha_100h, b_gspc.alpha_100h);
    // Model II: Fabry-Perot storage-time suppression (uncorrelated per round-trip -> S_QG suppressed by 2*F/pi in FP!)
    double fp_supp = (2.0 * cfgs[0].finesse / PI); // ~286x suppression in LIGO arm cavity!
    std::printf("  (II)  Round-trip uncorrelated (FP / F)       %.2e          %.2e            %.2e           %.2e\n",
                b_ligo.alpha_100h * fp_supp, b_holo.alpha_100h, b_ghom.alpha_100h, b_gspc.alpha_100h);
    // Model III: Transverse/angular high-l Pixellon (peaked near f ~ f_0/2, IR suppressed as (f/f_0)^2!)
    auto ir_factor = [&](const IfoConfig& c) {
        double f0 = C_0 / (2.0 * c.L);
        double x = c.f_opt / f0;
        return 1.0 / std::min(1.0, 4.0 * x * x);
    };
    std::printf("  (III) IR-suppressed MHz-peaked (f/f_0)^2     %.2e          %.2e            %.2e           %.2e\n",
                b_ligo.alpha_100h * ir_factor(cfgs[0]), b_holo.alpha_100h * ir_factor(cfgs[1]),
                b_ghom.alpha_100h * ir_factor(cfgs[2]), b_gspc.alpha_100h * ir_factor(cfgs[4]));
    // Model IV: Combined FP cavity averaging + IR-suppressed Pixellon (where GQuEST uniquely dominates LIGO!)
    std::printf("  (IV)  Combined FP + IR-suppressed Pixellon   %.2e          %.2e            %.2e           %.2e\n\n",
                b_ligo.alpha_100h * fp_supp * ir_factor(cfgs[0]), b_holo.alpha_100h * ir_factor(cfgs[1]),
                b_ghom.alpha_100h * ir_factor(cfgs[2]), b_gspc.alpha_100h * ir_factor(cfgs[4]));

    // Print explicit GQuEST SPC speedup factor over GQuEST Homodyne (both at 8 MHz, same L=5m, P=10kW):
    std::printf("  Direct GQuEST SPC vs Broadband (10 MHz) Homodyne Speedup at alpha_VZ = 1:  %.1fx faster!\n",
                b_ghom.t_5sig_a1 / b_gspc.t_5sig_a1);
    std::printf("  Direct GQuEST SPC vs Same-Bandwidth (20 kHz) Homodyne Speedup at alpha=1:  %.0fx faster!\n\n",
                (b_ghom.t_5sig_a1 * (10.0e6 / 20.0e3)) / b_gspc.t_5sig_a1);
    return 0;
}
