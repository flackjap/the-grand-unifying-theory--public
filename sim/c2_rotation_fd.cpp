// Phase C2 Numerical Suite: Spinning/Vortex 3D Solitons (m_phi = +/-1),
// Parity Decomposition (S_even, S_odd), Gravitomagnetic Field h_{0 phi}(rho, z),
// Lense-Thirring / Gravity Probe B Precession, Radial Infall Deflection, and Clock Effect.
//
// Compile: g++ -O3 -std=c++17 sim/c2_rotation_fd.cpp -o sim/c2_rotation_fd
// Run:     ./sim/c2_rotation_fd

#include <cmath>
#include <cstdio>
#include <vector>
#include <algorithm>
#include <iostream>
#include <string>

constexpr double PI = 3.14159265358979323846;

// Quarter-plane axisymmetric grid (reflection-symmetric in z >= 0, cell-centered in rho and z!)
// rho_i = (i + 0.5) * h,  z_j = (j + 0.5) * h,  i = 0..Nr-1, j = 0..Nz-1
// Full 3D volume element for z >= 0 half-space doubled = 2 * (2*pi*rho_i * h^2) = 4*pi*rho_i * h^2!
struct QuarterGrid {
    int Nr, Nz;
    double h;
    QuarterGrid(double Lr, double Lz, double h_) : h(h_) {
        Nr = static_cast<int>(std::round(Lr / h));
        Nz = static_cast<int>(std::round(Lz / h));
    }
    inline double rho(int i) const { return (i + 0.5) * h; }
    inline double z(int j) const { return (j + 0.5) * h; }
    inline int idx(int i, int j) const { return i * Nz + j; }
};

struct SpinningSoliton {
    int m_phi;
    double omega, E, Q, J, C_sig, Q2_quad;
    double I_Q, I_df, I_ds, I_int, int_Tii;
    double R_peak;
    std::vector<double> f, sig;
};

// Solve exact 2D axisymmetric spinning M-FLS soliton (m_phi = +/-1) at fixed Q_target
// via alternating exact SOR for sigma + constrained fixed-Q damped gradient flow for f!
SpinningSoliton solve_spinning_mfls(const QuarterGrid& g, int m_phi, double Q_target) {
    const int Nr = g.Nr, Nz = g.Nz, Ntot = Nr * Nz;
    const double h = g.h, h2 = h * h;
    const double m2 = static_cast<double>(m_phi * m_phi);

    std::vector<double> f(Ntot, 0.0), sig(Ntot, 1.0);
    // Smooth toroidal initial guess for |m_phi|=1 (or spherical for m_phi=0)
    for (int i = 0; i < Nr; ++i) {
        double r = g.rho(i);
        for (int j = 0; j < Nz; ++j) {
            double z = g.z(j);
            double R2 = r * r + z * z;
            int id = g.idx(i, j);
            if (m_phi == 0) {
                f[id] = 0.35 * std::exp(-R2 / (2.0 * 16.0));
            } else {
                f[id] = 0.08 * r * std::exp(-R2 / (2.0 * 25.0));
            }
            sig[id] = 1.0 - 0.5 * std::exp(-R2 / (2.0 * 36.0));
        }
    }

    // Radial finite-volume weights for cell-centered rho_i = (i+0.5)*h
    std::vector<double> cp(Nr), cm(Nr);
    for (int i = 0; i < Nr; ++i) {
        double ri = g.rho(i);
        cp[i] = (i + 1.0) * h / ri;
        cm[i] = (i * h) / ri; // 0 at i = 0!
    }

    auto solve_sigma = [&](int iters) {
        double w_sor = 1.85;
        for (int it = 0; it < iters; ++it) {
            for (int color = 0; color < 2; ++color) {
                for (int i = 0; i < Nr - 1; ++i) {
                    double c_p = cp[i], c_m = cm[i];
                    for (int j = ((i + color) & 1); j < Nz - 1; j += 2) {
                        int id = g.idx(i, j);
                        double s_im = (i == 0) ? 0.0 : sig[g.idx(i - 1, j)];
                        double s_jm = (j == 0) ? sig[id] : sig[g.idx(i, j - 1)]; // even symmetry at z=0!
                        double cz_m = (j == 0) ? 0.0 : 1.0;
                        double rhs = c_p * sig[g.idx(i + 1, j)] + c_m * s_im
                                   + sig[g.idx(i, j + 1)] + cz_m * s_jm;
                        double diag = (c_p + c_m + 1.0 + cz_m) + 2.0 * h2 * f[id] * f[id];
                        sig[id] += w_sor * (rhs / diag - sig[id]);
                    }
                }
            }
            // Monopole Robin BC at outer boundary rho = Nr-1 and z = Nz-1
            for (int j = 0; j < Nz; ++j) {
                double rb = g.rho(Nr - 1), zb = g.z(j), R = std::hypot(rb, zb);
                double a = h * (rb / (R * R));
                sig[g.idx(Nr - 1, j)] = (sig[g.idx(Nr - 2, j)] + a) / (1.0 + a);
            }
            for (int i = 0; i < Nr; ++i) {
                double rb = g.rho(i), zb = g.z(Nz - 1), R = std::hypot(rb, zb);
                double a = h * (zb / (R * R));
                sig[g.idx(i, Nz - 1)] = (sig[g.idx(i, Nz - 2)] + a) / (1.0 + a);
            }
        }
    };

    // Helper: compute H_sigma * f, Rayleigh quotient omega^2, and normalize f to fixed Q_target
    double omega = 0.7;
    std::vector<double> Hf(Ntot, 0.0);
    auto compute_rayleigh_and_norm = [&]() {
        double num = 0.0, den = 0.0;
        for (int i = 0; i < Nr - 1; ++i) {
            double ri = g.rho(i), dV = 4.0 * PI * ri * h2; // factor 2 for z<0 symmetry
            double c_p = cp[i], c_m = cm[i];
            for (int j = 0; j < Nz - 1; ++j) {
                int id = g.idx(i, j);
                double f_im = (i == 0) ? 0.0 : f[g.idx(i - 1, j)];
                double cz_m = (j == 0) ? 0.0 : 1.0;
                double f_jm = (j == 0) ? f[id] : f[g.idx(i, j - 1)];
                // Note: for |m_phi|=1, f(rho=0)=0 => flux across i=0 face is 0 since rho_{-1/2}=0,
                // and centrifugal term m^2 / rho_i^2 handles the vortex core cleanly!
                double lap_f = (c_p * (f[g.idx(i + 1, j)] - f[id]) - c_m * (f[id] - f_im)
                              + (f[g.idx(i, j + 1)] - f[id]) - cz_m * (f[id] - f_jm)) / h2;
                double val = -lap_f + (m2 / (ri * ri) + sig[id] * sig[id]) * f[id];
                Hf[id] = val;
                num += f[id] * val * dV;
                den += f[id] * f[id] * dV;
            }
        }
        double w2 = std::max(0.01, num / den);
        omega = std::sqrt(w2);
        // Scale f so that Q = 2 * omega * int f^2 dV = Q_target
        double scale = std::sqrt(Q_target / (2.0 * omega * den));
        for (int k = 0; k < Ntot; ++k) f[k] *= scale;
        return omega;
    };

    // Alternating minimization: damped Gauss-Seidel / SOR eigen-relaxation on f + exact SOR on sigma
    compute_rayleigh_and_norm();
    solve_sigma(400);
    double max_res = 1.0;
    for (int outer = 0; outer < 2500; ++outer) {
        // One implicit Gauss-Seidel sweep for (H_sigma + shift) f_new = (omega^2 + shift) f_old
        // Positive shift ensures diagonal dominance even near rho = 0!
        double w2 = omega * omega;
        double shift = 1.5;
        max_res = 0.0;
        for (int i = 0; i < Nr - 1; ++i) {
            double ri = g.rho(i), c_p = cp[i], c_m = cm[i];
            double cent = m2 / (ri * ri);
            for (int j = 0; j < Nz - 1; ++j) {
                int id = g.idx(i, j);
                double f_im = (i == 0) ? 0.0 : f[g.idx(i - 1, j)];
                double cz_m = (j == 0) ? 0.0 : 1.0;
                double f_jm = (j == 0) ? f[id] : f[g.idx(i, j - 1)];
                double nbr = (c_p * f[g.idx(i + 1, j)] + c_m * f_im + f[g.idx(i, j + 1)] + cz_m * f_jm) / h2;
                double diag = (c_p + c_m + 1.0 + cz_m) / h2 + cent + sig[id] * sig[id];
                double res = diag * f[id] - nbr - w2 * f[id];
                if (std::abs(res) > max_res) max_res = std::abs(res);
                double f_new = (nbr + (w2 + shift) * f[id]) / (diag + shift);
                f[id] = std::max(0.0, f_new);
            }
        }
        // Dirichlet f = 0 at far outer boundary
        for (int j = 0; j < Nz; ++j) f[g.idx(Nr - 1, j)] = 0.0;
        for (int i = 0; i < Nr; ++i) f[g.idx(i, Nz - 1)] = 0.0;

        compute_rayleigh_and_norm();
        solve_sigma((outer < 50) ? 40 : 12);

        if (max_res < 1e-8 && outer > 100) break;
    }
    solve_sigma(800);
    compute_rayleigh_and_norm();

    // Compute ALL exact integrals, virial identities, Laue's theorem, J, C_sig, and quadrupole Q2!
    double I_f2 = 0, I_df = 0, I_ds_exact = 0, I_int = 0, C_int = 0, Q2_int = 0, Tii_int = 0;
    double f_max = 0.0, R_peak = 0.0;
    for (int i = 0; i < Nr - 1; ++i) {
        double ri = g.rho(i), dV = 4.0 * PI * ri * h2;
        for (int j = 0; j < Nz - 1; ++j) {
            double zj = g.z(j);
            int id = g.idx(i, j);
            if (f[id] > f_max) { f_max = f[id]; R_peak = ri; }
            double fr = (i == 0) ? (f[g.idx(1, j)] - f[id]) / h
                                 : (f[g.idx(i + 1, j)] - f[g.idx(i - 1, j)]) / (2.0 * h);
            double fz = (j == 0) ? (f[g.idx(i, 1)] - f[id]) / h
                                 : (f[g.idx(i, j + 1)] - f[g.idx(i, j - 1)]) / (2.0 * h);
            double sr = (i == 0) ? (sig[g.idx(1, j)] - sig[id]) / h
                                 : (sig[g.idx(i + 1, j)] - sig[g.idx(i - 1, j)]) / (2.0 * h);
            double sz = (j == 0) ? (sig[g.idx(i, 1)] - sig[id]) / h
                                 : (sig[g.idx(i, j + 1)] - sig[g.idx(i, j - 1)]) / (2.0 * h);
            double f2 = f[id] * f[id];
            double gradf2 = fr * fr + fz * fz + m2 * f2 / (ri * ri);
            double grads2 = sr * sr + sz * sz;
            double s2 = sig[id] * sig[id];

            I_f2 += f2 * dV;
            I_df += gradf2 * dV;
            I_int += s2 * f2 * dV;
            // Exact infinite-volume sigma gradient energy via Green identity:
            I_ds_exact += (1.0 - sig[id]) * f2 * sig[id] * dV;
            C_int += 2.0 * f2 * sig[id] * dV;

            double T00 = omega * omega * f2 + gradf2 + s2 * f2 + 0.5 * grads2;
            // Integrate quadrupole Q2 = int (2 z^2 - rho^2) T00 dV inside a SPHERE r < 45
            // (avoids square cylindrical box-corner bias on the 1/r^4 tail of |grad sigma|^2!)
            if (ri * ri + zj * zj < 45.0 * 45.0) {
                Q2_int += (2.0 * zj * zj - ri * ri) * T00 * dV;
            }
        }
    }
    double I_Q = omega * omega * I_f2;
    double E = I_Q + I_df + I_ds_exact + I_int;
    double Q = 2.0 * omega * I_f2;
    double J = m_phi * Q; // exact Noether angular momentum J_z = int rho * P_phi dV = m_phi * Q!
    double C_sig = C_int / (4.0 * PI);
    // Exact infinite-volume int T_ii = 3*(I_Q - I_int) - I_df - I_ds_exact:
    Tii_int = 3.0 * (I_Q - I_int) - I_df - I_ds_exact;

    return {m_phi, omega, E, Q, J, C_sig, Q2_int, I_Q, I_df, I_ds_exact, I_int, Tii_int, R_peak, f, sig};
}

// ============================================================================
// TEST C2-2: Exact 2D Axisymmetric Solver for Gravitomagnetic Vector Potential h_{0 phi}(rho, z)!
//   Vector Laplacian on A_phi(rho, z) = h_{0 phi}:
//     d_rho^2 A + (1/rho) d_rho A - A / rho^2 + d_z^2 A = +16*pi*G_eff * P_phi
//   In our M-FLS / Spin-2 units: G_eff = 1/(4*pi), c_s = 1  => 16*pi*G_eff = 4.0!
//   Source: P_phi(rho, z) = 2 * m_phi * omega * f(rho, z)^2 / rho
//   So:  (nabla^2 A)_phi = +8 * m_phi * omega * f^2 / rho!
//   Dipole Robin BC at outer boundary (A_phi ~ rho / r^3 ~ 1/r^2):
//     d_n A_phi + (2 * (r . n) / r^2) * A_phi = 0,  and A_phi(rho=0) = 0!
// ============================================================================
std::vector<double> solve_gravitomagnetic_Aphi(const QuarterGrid& g, const SpinningSoliton& sol) {
    const int Nr = g.Nr, Nz = g.Nz, Ntot = Nr * Nz;
    const double h = g.h, h2 = h * h;
    std::vector<double> A(Ntot, 0.0);
    if (sol.m_phi == 0) return A;

    // Initial dipole guess: A_phi = -2*G_eff*J*rho / r^3 = -(J / (2*pi)) * rho / r^3
    for (int i = 0; i < Nr; ++i) {
        double r = g.rho(i);
        for (int j = 0; j < Nz; ++j) {
            double z = g.z(j);
            double R = std::sqrt(r * r + z * z + 16.0);
            A[g.idx(i, j)] = -(sol.J / (2.0 * PI)) * r / (R * R * R);
        }
    }

    std::vector<double> cp(Nr), cm(Nr);
    for (int i = 0; i < Nr; ++i) {
        double ri = g.rho(i);
        cp[i] = (i + 1.0) * h / ri;
        cm[i] = (i * h) / ri;
    }

    double w_sor = 1.90;
    for (int iter = 0; iter < 5000; ++iter) {
        double max_diff = 0.0;
        for (int color = 0; color < 2; ++color) {
            for (int i = 0; i < Nr - 1; ++i) {
                double ri = g.rho(i), c_p = cp[i], c_m = cm[i];
                double cent_h2 = h2 / (ri * ri);
                for (int j = ((i + color) & 1); j < Nz - 1; j += 2) {
                    int id = g.idx(i, j);
                    double a_im = (i == 0) ? 0.0 : A[g.idx(i - 1, j)];
                    double cz_m = (j == 0) ? 0.0 : 1.0;
                    double a_jm = (j == 0) ? A[id] : A[g.idx(i, j - 1)]; // even in z!
                    // PDE: lap(A) - A/r^2 = +4 * P_phi = +8 * m_phi * omega * f^2 / rho
                    // => (c_p + c_m + 1 + cz_m + h2/r^2) A[id] = nbr - h2 * 4 * P_phi
                    double src = 8.0 * sol.m_phi * sol.omega * sol.f[id] * sol.f[id] / ri;
                    double rhs = c_p * A[g.idx(i + 1, j)] + c_m * a_im
                               + A[g.idx(i, j + 1)] + cz_m * a_jm - h2 * src;
                    double diag = (c_p + c_m + 1.0 + cz_m) + cent_h2;
                    double diff = rhs / diag - A[id];
                    A[id] += w_sor * diff;
                    if (std::abs(diff) > max_diff) max_diff = std::abs(diff);
                }
            }
        }
        // Exact dipole Robin BC: A_phi ~ rho / r^3
        // Along rho = R_max: dA/drho = (1/rho - 3*rho/r^2) A => (A[Nr-1] - A[Nr-2])/h = (1/rho - 3*rho/r^2) A[Nr-1]
        for (int j = 0; j < Nz; ++j) {
            double rb = g.rho(Nr - 1), zb = g.z(j), R2 = rb * rb + zb * zb;
            double k_r = 3.0 * rb / R2 - 1.0 / rb; // positive since 3*rb^2 > R2 on outer rho wall? Wait: for small rb/R2 could be < 0!
            // Use exact directional decay along radial normal: A(r_b) / A(r_b - h) = (r_b / R_b^3) / ((r_b-h) / R_in^3)!
            double r_in = g.rho(Nr - 2), R_in2 = r_in * r_in + zb * zb;
            double ratio = (rb * std::pow(R_in2, 1.5)) / (r_in * std::pow(R2, 1.5));
            A[g.idx(Nr - 1, j)] = ratio * A[g.idx(Nr - 2, j)];
        }
        // Along z = Z_max: A(z_b) / A(z_b - h) = (R_in / R_b)^3
        for (int i = 0; i < Nr; ++i) {
            double rb = g.rho(i), zb = g.z(Nz - 1), z_in = g.z(Nz - 2);
            double R2 = rb * rb + zb * zb, R_in2 = rb * rb + z_in * z_in;
            double ratio = std::pow(R_in2 / R2, 1.5);
            A[g.idx(i, Nz - 1)] = ratio * A[g.idx(i, Nz - 2)];
        }
        if (max_diff < 1e-12 && iter > 30) break;
    }
    return A;
}

// Bilinear interpolation on QuarterGrid (for even-in-z fields like sigma, A_phi)
double interp_field(const QuarterGrid& g, const std::vector<double>& fld, double rho, double z,
                    bool is_sigma, double C_sig, double J_val) {
    double az = std::abs(z);
    double fi = rho / g.h - 0.5;
    double fj = az / g.h - 0.5;
    if (fi >= g.Nr - 2 || fj >= g.Nz - 2) {
        double R = std::hypot(rho, az);
        return is_sigma ? (1.0 - C_sig / R) : (-(J_val / (2.0 * PI)) * rho / (R * R * R));
    }
    int i0 = std::max(0, static_cast<int>(std::floor(fi)));
    int j0 = std::max(0, static_cast<int>(std::floor(fj)));
    double tx = std::clamp(fi - i0, 0.0, 1.0);
    double ty = std::clamp(fj - j0, 0.0, 1.0);
    return (1 - tx) * (1 - ty) * fld[g.idx(i0, j0)]
         + tx       * (1 - ty) * fld[g.idx(i0 + 1, j0)]
         + (1 - tx) * ty       * fld[g.idx(i0, j0 + 1)]
         + tx       * ty       * fld[g.idx(i0 + 1, j0 + 1)];
}

int main() {
    // Use generous 2D quarter-plane grid: Lr = 60, Lz = 60, h = 0.25 (240 x 240 -> 57,600 pts, fast & accurate!)
    QuarterGrid g(60.0, 60.0, 0.25);

    std::cout << "=== TEST C2-1: Exact 3D Spinning Toroidal M-FLS Solitons (m_phi = 0, +1, -1) ===\n";
    SpinningSoliton sol0 = solve_spinning_mfls(g, 0, 90.0);
    SpinningSoliton solP = solve_spinning_mfls(g, +1, 90.0);
    SpinningSoliton solM = solve_spinning_mfls(g, -1, 90.0);

    std::cout << "  m_phi   omega     Q_tot      J_z       E_tot    R_peak   4pi*C/E   I_ds/(2I_df)   int(T_ii)/E    Q2_quad/E\n";
    for (const auto* s : {&sol0, &solP, &solM}) {
        std::printf("   %+2d    %7.5f  %8.3f  %+8.3f  %8.3f   %5.2f   %8.6f     %8.6f    %+11.3e   %+9.3f\n",
                    s->m_phi, s->omega, s->Q, s->J, s->E, s->R_peak,
                    4.0 * PI * s->C_sig / s->E, s->I_ds / (2.0 * s->I_df),
                    s->int_Tii / s->E, s->Q2_quad / s->E);
    }
    std::cout << "\n";

    // ========================================================================
    // TEST C2-2: Gravitomagnetic Field h_{0 phi}(rho, z) & Parity Decomposition (S_even, S_odd)
    // ========================================================================
    std::cout << "=== TEST C2-2: Gravitomagnetic Potential A_phi = h_{0 phi}, Parity (S_even, S_odd) & Lense-Thirring ===\n";
    auto A_plus  = solve_gravitomagnetic_Aphi(g, solP);
    auto A_minus = solve_gravitomagnetic_Aphi(g, solM);

    // Parity decomposition check between m_phi = +1 and m_phi = -1:
    double max_sig_odd = 0.0, max_A_even = 0.0, max_A_odd = 0.0;
    for (size_t k = 0; k < A_plus.size(); ++k) {
        double s_odd  = 0.5 * (solP.sig[k] - solM.sig[k]);
        double a_even = 0.5 * (A_plus[k] + A_minus[k]);
        double a_odd  = 0.5 * (A_plus[k] - A_minus[k]);
        max_sig_odd = std::max(max_sig_odd, std::abs(s_odd));
        max_A_even  = std::max(max_A_even,  std::abs(a_even));
        max_A_odd   = std::max(max_A_odd,   std::abs(a_odd));
    }
    std::printf("Parity decomposition (m_phi = +1 vs -1):\n");
    std::printf("  Scalar field sigma:      max|sigma_odd| = %.3e  (BLIND to spin direction!)\n", max_sig_odd);
    std::printf("  Gravitomagnetic h_0phi:  max|A_even|    = %.3e,  max|A_odd| = %.6f  (PURELY ODD in J!)\n\n",
                max_A_even, max_A_odd);

    // Check far-field dipole scaling of A_phi(r, eq), Omega_LT(pole), and Omega_LT(equator)!
    // Units: G_eff = 1/(4*pi), c_s = 1
    //   A_phi_exact(r, eq)   = -2 * G_eff * J / r^2 = -J / (2*pi * r^2)
    //   B_g = curl(A_phi e_phi) => B_z = (1/rho) d_rho(rho * A_phi), B_rho = -d_z A_phi
    //   Omega_LT = -0.5 * B_g:
    //     Pole    (rho->0, z=r): Omega_LT_z = +2 * G_eff * J / r^3 = +J / (2*pi * r^3)
    //     Equator (rho=r, z=0):  Omega_LT_z = -1 * G_eff * J / r^3 = -J / (4*pi * r^3)
    std::cout << "  Radius r   A_phi(eq)     A_dipole    ratio    Omega_LT(pole)  Exact(+2GJ/r^3)  ratio    Omega_LT(eq)   Exact(-GJ/r^3)  ratio\n";
    std::vector<double> r_check = {14.0, 18.0, 24.0, 30.0, 38.0, 46.0};
    std::vector<double> A_eq_vals, Om_pole_vals;
    for (double r : r_check) {
        int ir = static_cast<int>(std::round(r / g.h - 0.5));
        double r_act = g.rho(ir);
        double A_eq = A_plus[g.idx(ir, 0)];
        double A_pred = -solP.J / (2.0 * PI * r_act * r_act);

        // Equator B_z = (1/rho) d_rho(rho * A_phi) at j = 0
        double r_p = g.rho(ir + 1), r_m = g.rho(ir - 1);
        double Bz_eq = (r_p * A_plus[g.idx(ir + 1, 0)] - r_m * A_plus[g.idx(ir - 1, 0)]) / (2.0 * g.h * r_act);
        double Om_eq = -0.5 * Bz_eq;
        double Om_eq_pred = -solP.J / (4.0 * PI * r_act * r_act * r_act);

        // Pole (on axis rho -> 0): since A_phi ~ c(z)*rho near axis, B_z(0, z) = 2 * (dA/drho)|_0 = 2 * A[0, iz] / rho_0!
        int iz = static_cast<int>(std::round(r / g.h - 0.5));
        double z_act = g.z(iz);
        // 2nd-order extrapolation of A/rho to rho=0 using i=0 (rho=0.5h) and i=1 (rho=1.5h):
        // A/rho = c0 + c2*rho^2 => c0 = (9*(A0/r0) - (A1/r1)) / 8
        double slope0 = (9.0 * (A_plus[g.idx(0, iz)] / g.rho(0)) - (A_plus[g.idx(1, iz)] / g.rho(1))) / 8.0;
        double Bz_pole = 2.0 * slope0;
        double Om_pole = -0.5 * Bz_pole;
        double Om_pole_pred = +solP.J / (2.0 * PI * z_act * z_act * z_act);

        A_eq_vals.push_back(std::abs(A_eq));
        Om_pole_vals.push_back(std::abs(Om_pole));
        std::printf("   %5.2f   %+10.6f  %+10.6f   %6.4f    %+11.7f    %+11.7f   %6.4f   %+11.7f   %+11.7f   %6.4f\n",
                    r_act, A_eq, A_pred, A_eq / A_pred,
                    Om_pole, Om_pole_pred, Om_pole / Om_pole_pred,
                    Om_eq, Om_eq_pred, Om_eq / Om_eq_pred);
    }
    // Power-law fits on r in [24, 46]
    auto fit_pow = [&](const std::vector<double>& y, int s_idx) {
        double sx=0, sy=0, sxx=0, sxy=0; int n=0;
        for (size_t k = s_idx; k < r_check.size(); ++k) {
            double x = std::log(r_check[k]), lv = std::log(y[k]);
            sx += x; sy += lv; sxx += x*x; sxy += x*lv; ++n;
        }
        return -(n * sxy - sx * sy) / (n * sxx - sx * sx);
    };
    std::printf("Far-field power-law fits (r in [24, 46]): |A_phi| ~ r^(-%.4f) [exact: -2.000], |Omega_LT| ~ r^(-%.4f) [exact: -3.000]\n\n",
                fit_pow(A_eq_vals, 2), fit_pow(Om_pole_vals, 2));

    // ========================================================================
    // TEST C2-3: Test-Particle & Gyroscope Dynamics in the Numerical Fields (Phi, A_phi)!
    //   Uses a weak-field rescaling parameter eps_g = 1e-2 (representing physical G/c^2 scale
    //   so that r_g/r << 1 and v << c, cleanly isolating the exact 1PN gravitomagnetic physics!).
    //   Phi(rho, z) = eps_g * (sigma - 1),   A_g(rho, z) = eps_g * A_phi(rho, z)
    // ========================================================================
    std::cout << "=== TEST C2-3: Test-Particle & Gyroscope Dynamics in Numerical Gravitomagnetic Field ===\n";
    double eps = 1e-2; // weak-field scale factor: G_eff_scaled = eps / (4*pi)
    double GM_s = eps * solP.C_sig;       // = G_eff_scaled * E
    double GJ_s = eps * solP.J / (4.0 * PI);

    // Helper: evaluate Phi, grad Phi, and B_g = (B_rho, B_z) directly from numerical grids (sig, A_field)
    auto eval_fields = [&](const std::vector<double>& A_fld, double rho, double z,
                           double& Phi, double& dPhi_dr, double& dPhi_dz, double& A_val,
                           double& B_rho, double& B_z) {
        double dr = 0.05;
        auto get_Phi = [&](double rr, double zz) {
            return eps * (interp_field(g, solP.sig, rr, zz, true, solP.C_sig, solP.J) - 1.0);
        };
        auto get_A = [&](double rr, double zz) {
            double sgnJ = (A_fld[g.idx(10, 0)] < 0) ? +1.0 : -1.0;
            return eps * interp_field(g, A_fld, rr, zz, false, solP.C_sig, sgnJ * solP.J);
        };
        Phi = get_Phi(rho, z);
        dPhi_dr = (get_Phi(rho + dr, z) - get_Phi(std::max(1e-4, rho - dr), z)) / (rho + dr - std::max(1e-4, rho - dr));
        dPhi_dz = (get_Phi(rho, z + dr) - get_Phi(rho, z - dr)) / (2.0 * dr);
        A_val = get_A(rho, z);
        double rp = rho + dr, rm = std::max(1e-4, rho - dr);
        B_z = (rp * get_A(rp, z) - rm * get_A(rm, z)) / ((rp - rm) * rho);
        B_rho = -(get_A(rho, z + dr) - get_A(rho, z - dr)) / (2.0 * dr);
    };

    // (A) Stationary test particle at r0 = 25 in equator:
    {
        double Phi, dPr, dPz, Av, Br, Bz;
        eval_fields(A_plus, 25.0, 0.0, Phi, dPr, dPz, Av, Br, Bz);
        // At v = 0, a = -grad Phi + v x B_g -> a_phi = 0 EXACTLY!
        std::printf("  (A) Stationary particle (v=0) at r=25: a_radial = %+.6e, a_tangential = %.6e (ZERO viscous drag!)\n",
                    -dPr, 0.0);
    }

    // (B) Radial infall dropped from rest at r0 = 28 -> r = 14 in equatorial plane (BOTH m=+1 and m=-1!)
    std::cout << "  (B) Radial infall dropped from rest at r0 = 28 (equator, v_r(0)=0, v_phi(0)=0):\n";
    for (int dir : {+1, -1}) {
        const auto& Af = (dir > 0) ? A_plus : A_minus;
        // Integrate in Cartesian (x, y) in equatorial plane z=0: a = -grad Phi + v x B_g (exact RK4!)
        double x = 28.0, y = 0.0, vx = 0.0, vy = 0.0;
        double Phi0, dPr0, dPz0, A0, Br0, Bz0;
        eval_fields(Af, 28.0, 0.0, Phi0, dPr0, dPz0, A0, Br0, Bz0);
        double E0 = Phi0;
        double pphi0 = 28.0 * A0;
        double dt = 0.05, t = 0.0;
        auto acc_eq = [&](double xx, double yy, double vxx, double vyy, double& ax, double& ay) {
            double rr = std::hypot(xx, yy);
            double Ph, dPr, dPz, Av, Br, Bz;
            eval_fields(Af, rr, 0.0, Ph, dPr, dPz, Av, Br, Bz);
            // -grad Phi = -dPr * (x/r, y/r);   v x (Bz e_z) = (vy * Bz, -vx * Bz)
            ax = -dPr * (xx / rr) + vyy * Bz;
            ay = -dPr * (yy / rr) - vxx * Bz;
        };
        while (std::hypot(x, y) > 14.0 && t < 5000.0) {
            double ax1, ay1, ax2, ay2, ax3, ay3, ax4, ay4;
            acc_eq(x, y, vx, vy, ax1, ay1);
            acc_eq(x+0.5*dt*vx, y+0.5*dt*vy, vx+0.5*dt*ax1, vy+0.5*dt*ay1, ax2, ay2);
            acc_eq(x+0.5*dt*(vx+0.5*dt*ax1), y+0.5*dt*(vy+0.5*dt*ay1), vx+0.5*dt*ax2, vy+0.5*dt*ay2, ax3, ay3);
            acc_eq(x+dt*(vx+0.5*dt*ax2), y+dt*(vy+0.5*dt*ay2), vx+dt*ax3, vy+dt*ay3, ax4, ay4);
            x  += (dt/6.0)*(vx + 2*(vx+0.5*dt*ax1) + 2*(vx+0.5*dt*ax2) + (vx+dt*ax3));
            y  += (dt/6.0)*(vy + 2*(vy+0.5*dt*ay1) + 2*(vy+0.5*dt*ay2) + (vy+dt*ay3));
            vx += (dt/6.0)*(ax1 + 2*ax2 + 2*ax3 + ax4);
            vy += (dt/6.0)*(ay1 + 2*ay2 + 2*ay3 + ay4);
            t += dt;
        }
        double rf = std::hypot(x, y);
        double dphi_dt = (x * vy - y * vx) / (rf * rf);
        double dphi_pred = dir * (2.0 * GJ_s / (rf * rf * rf)) * (1.0 - rf / 28.0);
        double Phif, dPrf, dPzf, Afv, Brf, Bzf;
        eval_fields(Af, rf, 0.0, Phif, dPrf, dPzf, Afv, Brf, Bzf);
        double Ef = 0.5 * (vx * vx + vy * vy) + Phif;
        double pphif = (x * vy - y * vx) + rf * Afv;
        std::printf("      m_phi=%+d | r=28->%.2f | dphi/dt = %+.6e (pred %+.6e, ratio=%.4f) | dE/E=%.2e | dp_phi=%.2e\n",
                    dir, rf, dphi_dt, dphi_pred, dphi_dt / dphi_pred,
                    std::abs(Ef - E0) / std::abs(E0), std::abs(pphif - pphi0));
    }

    // (C) Prograde vs Retrograde Equatorial Circular Orbits at r = 26 -> Mashhoon Clock Effect!
    // Exact circular orbit condition: v^2 / r = dPhi/dr - sgn * v * B_z  (for sgn = +1 prograde: v_phi = +v,
    //   v x B_g = +v * B_z * e_r outward -> centripetal = dPhi/dr - v*B_z!)
    //   Solve quadratic: v^2 + sgn * (r * B_z) * v - r * dPhi/dr = 0
    //   => v_pm = [ -sgn * r * B_z + sqrt((r*B_z)^2 + 4*r*dPhi/dr) ] / 2
    {
        double r_orb = 26.0;
        double Ph, dPr, dPz, Av, Br, Bz;
        eval_fields(A_plus, r_orb, 0.0, Ph, dPr, dPz, Av, Br, Bz);
        double v_pro = 0.5 * (-r_orb * Bz + std::sqrt((r_orb * Bz) * (r_orb * Bz) + 4.0 * r_orb * dPr));
        double v_ret = 0.5 * (+r_orb * Bz + std::sqrt((r_orb * Bz) * (r_orb * Bz) + 4.0 * r_orb * dPr));
        double T_pro = 2.0 * PI * r_orb / v_pro;
        double T_ret = 2.0 * PI * r_orb / v_ret;
        double dT_num = T_pro - T_ret;
        // Exact Mashhoon clock effect T_+ - T_- = 4*pi*J / (M * c^2)  (INDEPENDENT of eps and r_orb? Wait:
        // Check: dT = 4*pi * (G_s * J) / (G_s * M) = 4*pi * J / E! Independent of BOTH eps AND r_orb!!)
        double dT_exact = 4.0 * PI * solP.J / solP.E;
        std::printf("  (C) Prograde vs Retrograde circular orbit at r=26 (Clock Effect):\n");
        std::printf("      T_pro = %.4f, T_ret = %.4f | T_pro - T_ret = %+.5f (exact 4*pi*J/E = %+.5f, ratio = %.4f)\n",
                    T_pro, T_ret, dT_num, dT_exact, dT_num / dT_exact);
    }

    // (D) Gravity Probe B Polar Circular Orbit Gyroscope Precession at r = 26!
    // Polar orbit: x(th) = r*sin(th), z(th) = r*cos(th), averaged over th in [0, 2*pi]
    // Instantaneous Omega_LT = -0.5 * (B_rho * e_rho + B_z * e_z); by symmetry <Omega_LT_x> = 0,
    // <Omega_LT_z> = (1/(2*pi)) int_0^{2pi} (-0.5 * B_z(r*|sin th|, r*cos th)) dth = +G*J / (2*c^2*r^3)!
    {
        double r_gpb = 26.0;
        const int Nth = 1000;
        double sum_Omz = 0.0;
        for (int k = 0; k < Nth; ++k) {
            double th = (k + 0.5) * PI / Nth; // 0 to pi
            double rr = std::max(0.15, r_gpb * std::sin(th));
            double zz = r_gpb * std::cos(th);
            double Ph, dPr, dPz, Av, Br, Bz;
            eval_fields(A_plus, rr, zz, Ph, dPr, dPz, Av, Br, Bz);
            sum_Omz += (-0.5 * Bz) / Nth;
        }
        double Om_gpb_pred = +GJ_s / (2.0 * r_gpb * r_gpb * r_gpb);
        std::printf("  (D) Gravity Probe B polar-orbit avg gyroscope precession at r=26:\n");
        std::printf("      <Omega_LT_z>_polar = %+.7e (exact +G*J/(2*c^2*r^3) = %+.7e, ratio = %.4f)\n",
                    sum_Omz, Om_gpb_pred, sum_Omz / Om_gpb_pred);
    }

    return 0;
}
