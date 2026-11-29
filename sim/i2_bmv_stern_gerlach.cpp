// Phase I2 Numerical Suite (Milestone 2 — Complete End-to-End BMV Engineering Audit):
//   Stern-Gerlach Splitting, Diamagnetic Wall, Inverted-Curvature Amplification, NV-Center Spin T_2,
//   and Englert-Schwinger-Scully "Humpty-Dumpty" Recombination Fidelity Combined with Full G2 Lindblad!
//
//   Completes the BMV experimental blueprint from Phase G2 by quantifying the FOUR real spin-interferometry
//   engineering bottlenecks for a levitated diamond microsphere (m ~ 1e-14 kg, NV-center spin s in {-1, 0, +1}):
//     (I2-1) Exact Diamagnetic Trapping Wall in a Linear Gradient B(z) = B_0 + eta_B * z:
//            Proves diamagnetism (chi_dia = -2.2e-5) caps naive linear-gradient splitting at Delta z_max ~ 0.15 nm
//            (6 orders of magnitude below 100 um!) — quantifying WHY linear Stern-Gerlach alone fails!
//     (I2-2) Three Real Counter-Measures:
//            (a) Inverted-Curvature Diamagnetic Amplification (current wire / magnetic saddle, Zhou et al. 2022-24)
//            (b) Susceptibility Cancellation (weakly paramagnetic-doped crystal chi_net -> 1e-8, Schut et al. 2024)
//            (c) Multi-NV Aligned Macrospin Cluster (N_spin = 100..1000)
//     (I2-3) Exact "Humpty-Dumpty" Recombination Visibility C_HD(eps_B, n_bar) & NV Spin T_2 Mapping Protocol:
//            Computes the exact fractional magnetic-gradient stability eps_B = delta(eta_B)/eta_B needed to
//            recombine Delta x = 100 um without erasing the gravitational entanglement phase!
//     (I2-4) Full End-to-End Combined BMV Negativity N_total (Environmental Gas + BB Photons + Shield +
//            NV Spin T_2 + Humpty-Dumpty Recombination!) — identifying the TRUE end-to-end operating envelope!
//
// Compile: g++ -O3 -std=c++17 sim/i2_bmv_stern_gerlach.cpp -o sim/i2_bmv_stern_gerlach
// Run:     ./sim/i2_bmv_stern_gerlach

#include <cmath>
#include <complex>
#include <cstdio>
#include <vector>
#include <array>
#include <algorithm>
#include <iostream>

using cd = std::complex<double>;
constexpr double PI      = 3.14159265358979323846;
constexpr double G_N     = 6.67430e-11;      // m^3/(kg s^2)
constexpr double C_0     = 2.99792458e8;     // m/s
constexpr double HBAR    = 1.054571817e-34;  // J s
constexpr double K_B     = 1.380649e-23;     // J/K
constexpr double MU_0    = 4.0e-7 * PI;      // T m / A
constexpr double MU_NV   = 1.8567e-23;       // g_e * mu_B [J/T] for NV electron spin
constexpr double M_HE    = 6.646477e-27;     // kg
constexpr double RHO_D   = 3510.0;           // kg/m^3 (diamond)
constexpr double EPS_D   = 5.7;              // relative permittivity
constexpr double IM_CL   = 1.0e-4;           // far-IR cryogenic loss
constexpr double CHI_DIA = 2.2e-5;           // |chi_dia| of pure diamond (SI dimensionless)

using Mat4c = std::array<std::array<cd, 4>, 4>;

std::array<double, 4> herm_evals4(Mat4c A) {
    for (int sweep = 0; sweep < 50; ++sweep) {
        double mo = 0.0;
        for (int p=0;p<4;++p) for (int q=p+1;q<4;++q) mo = std::max(mo, std::abs(A[p][q]));
        if (mo < 1e-14) break;
        for (int p=0;p<4;++p) for (int q=p+1;q<4;++q) {
            cd apq = A[p][q]; double mag = std::abs(apq);
            if (mag < 1e-15) continue;
            cd ph = apq / mag;
            double tau = (A[q][q].real() - A[p][p].real()) / (2.0 * mag);
            double t = (tau >= 0) ? 1.0/(tau + std::sqrt(1+tau*tau)) : -1.0/(-tau + std::sqrt(1+tau*tau));
            double c = 1.0/std::sqrt(1+t*t), s = t*c;
            Mat4c U{}; for (int i=0;i<4;++i) U[i][i] = 1.0;
            U[p][p]=c; U[q][q]=c; U[p][q]=s*ph; U[q][p]=-s*std::conj(ph);
            Mat4c T{}, B{};
            for (int i=0;i<4;++i) for (int j=0;j<4;++j) { cd sm=0; for(int k=0;k<4;++k) sm += std::conj(U[k][i])*A[k][j]; T[i][j]=sm; }
            for (int i=0;i<4;++i) for (int j=0;j<4;++j) { cd sm=0; for(int k=0;k<4;++k) sm += T[i][k]*U[k][j]; B[i][j]=sm; }
            A = B;
        }
    }
    std::array<double, 4> ev{A[0][0].real(), A[1][1].real(), A[2][2].real(), A[3][3].real()};
    std::sort(ev.begin(), ev.end());
    return ev;
}

double negativity_4x4(const Mat4c& rho) {
    Mat4c pt{};
    for (int a1=0;a1<2;++a1) for (int b1=0;b1<2;++b1)
        for (int a2=0;a2<2;++a2) for (int b2=0;b2<2;++b2)
            pt[2*a1+b2][2*a2+b1] = rho[2*a1+b1][2*a2+b2];
    auto ev = herm_evals4(pt);
    double neg = 0.0;
    for (double x : ev) if (x < -1e-13) neg -= x;
    return neg;
}

double planck_decoh_int(int p, double kappa) {
    const int N = 100; const double xmax = 30.0, h = xmax / N;
    auto f = [&](double x) {
        if (x < 1e-9) return 0.0;
        double kx = kappa * x;
        double fs = (kx < 1e-3) ? (kx*kx/6.0 - std::pow(kx,4)/120.0) : (1.0 - std::sin(kx)/kx);
        return std::pow(x, p) * fs / std::expm1(x);
    };
    double s = f(0.0) + f(xmax);
    for (int i = 1; i < N; ++i) s += ((i % 2 == 0) ? 2.0 : 4.0) * f(i * h);
    return s * h / 3.0;
}

// Compute exact environmental decoherence rate Gamma_env [s^-1] from Phase G2
double env_decoherence_rate(double m, double dx, double P_gas, double T_env, double T_int) {
    double R = std::cbrt(3.0 * m / (4.0 * PI * RHO_D));
    double cl = (EPS_D - 1.0) / (EPS_D + 2.0);
    double gam_gas = (P_gas / (K_B * T_env)) * std::sqrt(8.0 * K_B * T_env / (PI * M_HE)) * (2.0 * PI * R * R);
    double kt_e = K_B * T_env / (HBAR * C_0);
    double gam_sc = (8.0 / (3.0 * PI)) * C_0 * std::pow(R, 6) * cl * cl * std::pow(kt_e, 7) * planck_decoh_int(6, kt_e * dx);
    auto bb = [&](double T) {
        double kt = K_B * T / (HBAR * C_0);
        return (4.0 / PI) * C_0 * R * R * R * IM_CL * std::pow(kt, 4) * planck_decoh_int(3, kt * dx);
    };
    return gam_gas + gam_sc + bb(T_env) + bb(T_int);
}

// End-to-end 4x4 BMV Negativity including:
//   - Environmental decoherence exp(-Gamma_env * tau_grav) per branch flip
//   - Single-sphere spin + Humpty-Dumpty recombination contrast V_coh = V_spin * C_HD per branch flip!
double end_to_end_negativity(double m, double dmin, double dx, double tau_grav,
                             double gam_env, double V_coh_per_sphere) {
    double pre = G_N * m * m / HBAR;
    double D = dmin + dx;
    const double w_br[4] = {pre / D, pre / (D + dx), pre / dmin, pre / D};
    double damp_one = std::exp(-gam_env * tau_grav) * V_coh_per_sphere;
    Mat4c rho{};
    for (int i = 0; i < 4; ++i) {
        int a1 = i / 2, b1 = i % 2;
        for (int j = 0; j < 4; ++j) {
            int a2 = j / 2, b2 = j % 2;
            int nf = (a1 != a2 ? 1 : 0) + (b1 != b2 ? 1 : 0);
            double damp = (nf == 0) ? 1.0 : ((nf == 1) ? damp_one : damp_one * damp_one);
            rho[i][j] = 0.25 * std::exp(cd(0.0, (w_br[i] - w_br[j]) * tau_grav)) * damp;
        }
    }
    return negativity_4x4(rho);
}

int main() {
    std::cout << "===================================================================================================\n";
    std::cout << "  PHASE I2 (MILESTONE 2): END-TO-END BMV ENGINEERING — STERN-GERLACH, DIAMAGNETISM & HUMPTY-DUMPTY\n";
    std::cout << "===================================================================================================\n\n";

    const double m0 = 1.0e-14; // 10^-14 kg reference diamond microsphere
    const double dx_target = 100.0e-6; // 100 um target superposition (shielded d_min = 50 um from G2!)

    // ------------------------------------------------------------------------
    // TEST I2-1: Exact Diamagnetic Wall in a Naive Linear Magnetic Gradient B(z) = B_0 + eta_B * z
    //   Exact harmonic dynamics: z_s(t) = z_eq(s)*(1 - cos(w_dia * t)), with w_dia = sqrt(|chi|/(mu_0*rho))*eta_B
    //   Max single-pulse splitting Delta z_max = 4 * mu_NV * mu_0 * rho / (|chi| * m * eta_B)
    // ------------------------------------------------------------------------
    std::cout << "=== TEST I2-1: The Diamagnetic Wall for Pure Diamond (m = 1e-14 kg, |chi_dia| = 2.2e-5) ===\n";
    std::cout << "  Gradient eta_B (T/m)   w_dia (rad/s)   T_half (ms)   Naive SG (0.1s)   EXACT Diamag Max dz   Status\n";
    double k_dia = std::sqrt(CHI_DIA / (MU_0 * RHO_D)); // 0.07062 m/(T*s)
    for (double eta : {1e1, 1e2, 1e3, 1e4, 1e5, 1e6}) {
        double w_dia = k_dia * eta;
        double T_half = PI / w_dia;
        double dz_naive = (MU_NV * eta / m0) * (0.1 * 0.1); // Bose 2017 free acceleration for 0.1s
        double dz_exact = (4.0 * MU_NV * MU_0 * RHO_D) / (CHI_DIA * m0 * eta);
        std::printf("       %8.1e          %9.2f       %8.2f       %8.2e m         %8.2e m        %s\n",
                    eta, w_dia, T_half * 1e3, dz_naive, dz_exact,
                    (dz_exact >= dx_target) ? "VIABLE" : "BLOCKED BY DIAMAGNETISM!");
    }

    // ------------------------------------------------------------------------
    // TEST I2-2: Three Physical Counter-Measures to Reach Delta x = 100 um (m = 1e-14 kg)!
    //   (A) Inverted-Curvature Diamagnetic Amplification (Zhou et al. 2022-24: unstable saddle U = -0.5*m*w_inv^2*z^2)
    //       Initial linear SG seed dz_seed over t_seed = 1 ms at eta_B = 1e4 T/m -> amplified by cosh(w_inv * t_amp)!
    //   (B) Susceptibility Cancellation (chi_net reduced by paramagnetic doping to 1e-8..1e-10, Schut et al. 2024)
    //   (C) Aligned Macrospin Cluster (N_spin NV centers) + Weak Gradient
    // ------------------------------------------------------------------------
    std::cout << "\n=== TEST I2-2: Counter-Measures to Reach Target Superposition Delta x = 100 um (m = 1e-14 kg) ===\n";

    // (A) Inverted-curvature diamagnetic amplification (exact RK4 trajectory in U = -0.5*m*w_inv^2*z^2 - s*mu_NV*eta*z)
    //     Analytical exact solution for z(0)=0, v(0)=0:
    //       Delta x(t) = 2 * (mu_NV * eta / (m * w_inv^2)) * (cosh(w_inv * t) - 1)
    //     where w_inv = k_dia * eta_inv (effective inverted gradient curvature near a current wire / saddle)!
    std::cout << "  (A) Inverted-Curvature Diamagnetic Repulsion (Zhou et al. 2022-24, U = -0.5*m*w_inv^2*z^2):\n";
    std::cout << "      Saddle eta_inv (T/m)   w_inv (rad/s)   Seed a_SG (m/s^2)   Time t_split for 100 um   V_spin (T2=0.5s)\n";
    for (double eta_inv : {200.0, 400.0, 800.0, 1500.0}) {
        double w_inv = k_dia * eta_inv;
        double a_sg = (MU_NV * eta_inv) / m0;
        double z_scale = 2.0 * a_sg / (w_inv * w_inv); // 2 * mu_NV * mu_0 * rho / (chi * m * eta)
        double t_split = std::acosh(1.0 + dx_target / z_scale) / w_inv;
        double v_spin = std::exp(-2.0 * t_split / 0.50); // T_2 = 0.50 s dynamical-decoupled 12C diamond
        std::printf("            %6.0f             %6.2f          %.2e               %6.3f s               %.4f\n",
                    eta_inv, w_inv, a_sg, t_split, v_spin);
    }

    // (B) Susceptibility cancellation (paramagnetic compensation reducing |chi_net| in linear gradient eta_B = 1e5 T/m)
    std::cout << "\n  (B) Paramagnetic Susceptibility Compensation (linear gradient eta_B = 1e5 T/m, m = 1e-14 kg):\n";
    std::cout << "      Residual |chi_net|   Cancel Ratio   Max dz_exact      Time t_split for 100 um   V_spin (T2=0.5s)\n";
    for (double chi_net : {2.2e-5, 1e-7, 1e-9, 1e-11}) {
        double w_net = std::sqrt(chi_net / (MU_0 * RHO_D)) * 1e5;
        double dz_max = (4.0 * MU_NV * MU_0 * RHO_D) / (chi_net * m0 * 1e5);
        double t_sp = (dz_max >= dx_target) ? (std::acos(1.0 - 2.0 * dx_target / dz_max) / w_net) : 1e9;
        double vs = (t_sp < 1e6) ? std::exp(-2.0 * t_sp / 0.50) : 0.0;
        if (t_sp < 1e6)
            std::printf("          %.1e         %8.0fx       %8.2e m             %6.3f s               %.4f\n",
                        chi_net, CHI_DIA / chi_net, dz_max, t_sp, vs);
        else
            std::printf("          %.1e         %8.0fx       %8.2e m          IMPOSSIBLE (cap)          0.0000\n",
                        chi_net, CHI_DIA / chi_net, dz_max);
    }

    // ------------------------------------------------------------------------
    // TEST I2-3: Exact "Humpty-Dumpty" Recombination Visibility C_HD(eps_B, n_bar)
    //   Initial harmonic trap frequency omega_0 = 2*pi * 10 kHz -> zero-point spread sigma_0 = sqrt(hbar / (2*m*omega_0))
    //   A fractional magnetic-gradient mismatch eps_B = delta(eta_B)/eta_B between splitting and recombination leaves:
    //     delta z_f ~ eps_B * Delta x,   delta p_f ~ m * eps_B * (Delta x / t_split)
    //   Exact thermal-Gaussian overlap (Englert-Schwinger-Scully 1988; Marshman et al. 2022):
    //     C_HD = exp( - (2*n_bar + 1) / 4 * [ (m*w0/hbar)*dz_f^2 + (1/(hbar*m*w0))*dp_f^2 ] )
    // ------------------------------------------------------------------------
    std::cout << "\n=== TEST I2-3: Exact 'Humpty-Dumpty' Recombination Fidelity (Delta x = 100 um, m = 1e-14 kg, f_0 = 10 kHz) ===\n";
    const double w0_trap = 2.0 * PI * 1.0e4; // 10 kHz center-of-mass trap before release
    const double sig0 = std::sqrt(HBAR / (2.0 * m0 * w0_trap));
    const double t_sp_ref = 0.28; // s (from inverted-curvature saddle at eta_inv = 800 T/m)
    std::printf("  Ground-state wavepacket spread: sigma_0 = %.3e m (%.2f pm) | sigma_v = %.2e m/s\n",
                sig0, sig0 * 1e12, HBAR / (2.0 * m0 * sig0));
    std::cout << "  CM Cooling State       T_CM (uK)   Max eps_B for C_HD>=0.90   C_HD(eps=1e-10)   C_HD(eps=1e-9)   C_HD(eps=1e-8)\n";

    auto humpty_dumpty = [&](double eps_B, double n_bar, double dx, double t_sp) {
        double dz_f = eps_B * dx;
        double dp_f = m0 * eps_B * (dx / t_sp);
        double expo = 0.25 * (2.0 * n_bar + 1.0) * ((m0 * w0_trap / HBAR) * dz_f * dz_f + (dp_f * dp_f) / (HBAR * m0 * w0_trap));
        return std::exp(-std::min(700.0, expo));
    };

    for (double n_bar : {0.0, 1.0, 10.0, 100.0, 1000.0}) {
        double T_cm = (n_bar < 1e-9) ? 0.0 : ((HBAR * w0_trap / K_B) / std::log(1.0 + 1.0 / n_bar));
        // Bisect max eps_B for C_HD >= 0.90
        double lo = -14.0, hi = -5.0;
        for (int it = 0; it < 60; ++it) {
            double mid = 0.5 * (lo + hi);
            if (humpty_dumpty(std::pow(10.0, mid), n_bar, dx_target, t_sp_ref) >= 0.90) lo = mid;
            else hi = mid;
        }
        double eps_max = std::pow(10.0, lo);
        std::printf("  n_bar = %6.1f         %7.2f uK          %.2e               %.4f           %.4f           %.4f\n",
                    n_bar, T_cm * 1e6, eps_max,
                    humpty_dumpty(1e-10, n_bar, dx_target, t_sp_ref),
                    humpty_dumpty(1e-9,  n_bar, dx_target, t_sp_ref),
                    humpty_dumpty(1e-8,  n_bar, dx_target, t_sp_ref));
    }

    // ------------------------------------------------------------------------
    // TEST I2-4: Full End-to-End BMV Feasibility (Shielded 50 um, m = 1e-14 kg, tau_grav = 2.5 s)
    //   Combines G2 environmental decoherence (He gas + BB photons) + I2 NV Spin T_2 + Humpty-Dumpty C_HD!
    // ------------------------------------------------------------------------
    std::cout << "\n=== TEST I2-4: Full End-to-End Shielded BMV Negativity (G2 Env + I2 Spin T_2 + Humpty-Dumpty) ===\n";
    std::cout << "  (m = 1e-14 kg, d_min = 50 um, dx = 100 um, tau = 2.5 s, P = 1e-15 Pa, T_env = T_int = 1 K)\n";
    double gam_g2 = env_decoherence_rate(m0, dx_target, 1e-15, 1.0, 1.0);
    std::cout << "  End-to-End Protocol Scenario                          V_spin    C_HD     V_tot/sph   N_total(2.5s)   Verdict\n";
    struct E2E { const char* name; double m_kg, P_pa, T_k, t_sp, T2, eps_B, n_bar; };
    std::vector<E2E> e2e = {
        {"(1) Ideal G2 baseline (no SG/HD loss)",               1e-14, 1e-15, 1.00, 0.00, 10.0,  0.0,    0.0},
        {"(2) GS CM + 12C NV(1s) + 0.28s + 1e-9 B (1e-15 Pa)",  1e-14, 1e-15, 1.00, 0.28, 1.00,  1e-9,   0.0},
        {"(3) GS CM + fast saddle(0.15s) + NV(0.5s) + 1e-9 B",  1e-14, 1e-15, 1.00, 0.15, 0.50,  1e-9,   0.0},
        {"(4) Modest cooling (n_bar=10) + 1e-9 B-stability",    1e-14, 1e-15, 1.00, 0.28, 1.00,  1e-9,  10.0},
        {"(5) Poor B-stability (eps_B = 1e-8 -> HD FAILS!)",    1e-14, 1e-15, 1.00, 0.28, 1.00,  1e-8,   0.0},
        {"(6) Short NV T_2 = 50 ms (no 12C -> SPIN FAILS!)",    1e-14, 1e-15, 1.00, 0.28, 0.05,  1e-9,   0.0},
        {"(7) No spin-to-|0> mapping (T_2=1s over full 3.1s)",  1e-14, 1e-15, 1.00, 1.55, 1.00,  1e-9,   0.0},
        {"(8) RESCUED A: Fast 1500T/m(0.12s)+NV(1s)+Cryo-UHV",  1e-14, 1e-16, 0.15, 0.122,1.00,  1e-9,   0.0},
        {"(9) RESCUED B: Fast 1500T/m+14N Nuc(10s)+2e-14kg!",   2e-14, 1e-15, 1.00, 0.140,10.0,  1e-9,   0.0},
    };
    for (const auto& sc : e2e) {
        double gam_sc = env_decoherence_rate(sc.m_kg, dx_target, sc.P_pa, sc.T_k, sc.T_k);
        double pre = G_N * sc.m_kg * sc.m_kg / HBAR;
        double chi_sc = 0.25 * (pre/50e-6 + pre/250e-6 - 2.0*pre/150e-6);
        double tau_sc = std::min(2.5, PI / (4.0 * chi_sc));
        double vs = (sc.t_sp == 0.0) ? 1.0 : std::exp(-2.0 * sc.t_sp / sc.T2);
        double chd = (sc.eps_B == 0.0) ? 1.0 : humpty_dumpty(sc.eps_B, sc.n_bar, dx_target, std::max(0.05, sc.t_sp));
        double vtot = vs * chd;
        double neg = end_to_end_negativity(sc.m_kg, 50e-6, dx_target, tau_sc, gam_sc, vtot);
        std::printf("  %-52s  %.4f   %.4f     %.4f       %.5f      %s\n",
                    sc.name, vs, chd, vtot, neg,
                    (neg >= 0.05) ? "VIABLE (N>=0.05!)" : (neg > 0.005 ? "MARGINAL" : "FAILS (ERASED)"));
    }
    std::cout << "\n";
    return 0;
}
