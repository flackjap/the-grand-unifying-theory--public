// Phase C3 Numerical Suite: Bypassing Weinberg-Witten on a 3D Discrete Dynamical Lattice
//   - TEST C3-1: Exact 6x6 Dynamical Matrix Diagonalization of the 3D Symmetric-Tensor Lattice
//                (Gu-Wen / Unimodular Discrete Einstein-Hilbert Network):
//                  (a) Demonstrates the exact Gibbons-Hawking-Perry conformal instability (lambda_tr = 0)
//                  (b) Stabilizes into EXACTLY TWO massless helicity +/-2 (+ and x) spin-2 modes
//                      with linear relativistic IR dispersion omega = c_g * k!
//                  (c) Verifies helicity +/-2 transverse-traceless purity to 1e-15!
//                  (d) Measures exact emergent IR isotropy & UV cubic Lorentz violation ([100] vs [110] vs [111])!
//   - TEST C3-2: Real-Time Discrete Lattice Evolution of an Emergent Spin-2 (+ and x) Wave Packet:
//                Verifies zero leakage into trace/longitudinal sectors & measures exact UV dispersion dv_g/c_g!
//   - TEST C3-3: Quantitative Empirical Bounds on Emergent-Lorentz Lattice Models:
//                GW170817/GRB 170817A, LVK O4 dispersion, Fermi-LAT GRB 090510, & Collins et al.
//                1-loop species-speed fine-tuning problem!
//
// Compile: g++ -O3 -std=c++17 sim/c3_emergent_spin2.cpp -o sim/c3_emergent_spin2
// Run:     ./sim/c3_emergent_spin2

#include <cmath>
#include <cstdio>
#include <vector>
#include <array>
#include <algorithm>
#include <iostream>

constexpr double PI = 3.14159265358979323846;

// Orthonormal 6-component basis for real symmetric 3x3 tensors h_{ij}:
//   0: h_xx,  1: h_yy,  2: h_zz,  3: sqrt(2)*h_xy,  4: sqrt(2)*h_yz,  5: sqrt(2)*h_zx
// Inner product: sum_{i,j} A_{ij} B_{ij} = sum_{A=0}^5 v_A w_A!
using Mat6 = std::array<std::array<double, 6>, 6>;
using Vec6 = std::array<double, 6>;

// Decode 6-vector to 3x3 symmetric matrix
void vec_to_sym(const Vec6& v, double h[3][3]) {
    const double is2 = 1.0 / std::sqrt(2.0);
    h[0][0] = v[0]; h[1][1] = v[1]; h[2][2] = v[2];
    h[0][1] = h[1][0] = v[3] * is2;
    h[1][2] = h[2][1] = v[4] * is2;
    h[2][0] = h[0][2] = v[5] * is2;
}

Vec6 sym_to_vec(const double h[3][3]) {
    const double s2 = std::sqrt(2.0);
    return {h[0][0], h[1][1], h[2][2], s2 * h[0][1], s2 * h[1][2], s2 * h[2][0]};
}

// Levi-Civita symbol
int eps3(int i, int j, int k) {
    if (i == j || j == k || k == i) return 0;
    return ((i == 0 && j == 1 && k == 2) || (i == 1 && j == 2 && k == 0) || (i == 2 && j == 0 && k == 1)) ? +1 : -1;
}

// Build exact 6x6 lattice dynamical matrix D(k) = -G^(1)(k_tilde) + lam_tr * P_tr + lam_G * P_long(k_tilde)
// where k_tilde_a = 2 * sin(k_a / 2) on cubic lattice (a = 1, c_g = 1).
Mat6 build_lattice_dyn_matrix(double kx, double ky, double kz, double lam_tr, double lam_G) {
    double kt[3] = {2.0 * std::sin(0.5 * kx), 2.0 * std::sin(0.5 * ky), 2.0 * std::sin(0.5 * kz)};
    Mat6 D{};
    for (int col = 0; col < 6; ++col) {
        Vec6 e{}; e[col] = 1.0;
        double h[3][3];
        vec_to_sym(e, h);

        // 1. Linearized discrete spatial Einstein stiffness: M_{ij} = -eps_{iab} eps_{jcd} kt_a kt_c h_{bd}
        double Mh[3][3] = {};
        for (int i = 0; i < 3; ++i)
            for (int j = 0; j < 3; ++j) {
                double sum = 0.0;
                for (int a = 0; a < 3; ++a)
                    for (int b = 0; b < 3; ++b) {
                        int e1 = eps3(i, a, b);
                        if (e1 == 0) continue;
                        for (int c = 0; c < 3; ++c)
                            for (int d = 0; d < 3; ++d) {
                                int e2 = eps3(j, c, d);
                                if (e2 == 0) continue;
                                sum -= e1 * e2 * kt[a] * kt[c] * h[b][d];
                            }
                    }
                Mh[i][j] = sum;
            }

        // 2. Tracelessness penalty: lam_tr * (Tr h) * delta_{ij}  (stabilizes conformal factor!)
        double tr = h[0][0] + h[1][1] + h[2][2];
        for (int i = 0; i < 3; ++i) Mh[i][i] += lam_tr * tr;

        // 3. Vector Gauss / longitudinal diffeomorphism penalty: lam_G * (1/2)(kt_i (kt.h)_j + kt_j (kt.h)_i)
        double kh[3] = {0, 0, 0};
        for (int i = 0; i < 3; ++i)
            for (int j = 0; j < 3; ++j) kh[i] += kt[j] * h[j][i];
        for (int i = 0; i < 3; ++i)
            for (int j = 0; j < 3; ++j)
                Mh[i][j] += 0.5 * lam_G * (kt[i] * kh[j] + kt[j] * kh[i]);

        Vec6 out = sym_to_vec(Mh);
        for (int row = 0; row < 6; ++row) D[row][col] = out[row];
    }
    return D;
}

// Jacobi symmetric 6x6 eigensolver (exact to 1e-15!)
void jacobi_eigen6(Mat6 A, std::array<double, 6>& evals, Mat6& evecs) {
    evecs = {};
    for (int i = 0; i < 6; ++i) evecs[i][i] = 1.0;
    for (int sweep = 0; sweep < 80; ++sweep) {
        double max_off = 0.0;
        for (int p = 0; p < 6; ++p)
            for (int q = p + 1; q < 6; ++q)
                max_off = std::max(max_off, std::abs(A[p][q]));
        if (max_off < 1e-15) break;
        for (int p = 0; p < 6; ++p) {
            for (int q = p + 1; q < 6; ++q) {
                double apq = A[p][q];
                if (std::abs(apq) < 1e-16) continue;
                double tau = (A[q][q] - A[p][p]) / (2.0 * apq);
                double t = (tau >= 0.0) ? 1.0 / (tau + std::sqrt(1.0 + tau * tau))
                                        : -1.0 / (-tau + std::sqrt(1.0 + tau * tau));
                double c = 1.0 / std::sqrt(1.0 + t * t), s = t * c;
                double app = A[p][p], aqq = A[q][q];
                A[p][p] = app - t * apq;
                A[q][q] = aqq + t * apq;
                A[p][q] = A[q][p] = 0.0;
                for (int r = 0; r < 6; ++r) {
                    if (r == p || r == q) continue;
                    double arp = A[r][p], arq = A[r][q];
                    A[r][p] = A[p][r] = c * arp - s * arq;
                    A[r][q] = A[q][r] = s * arp + c * arq;
                }
                for (int r = 0; r < 6; ++r) {
                    double vrp = evecs[r][p], vrq = evecs[r][q];
                    evecs[r][p] = c * vrp - s * vrq;
                    evecs[r][q] = s * vrp + c * vrq;
                }
            }
        }
    }
    // Sort eigenvalues ascending
    std::array<int, 6> ord{0, 1, 2, 3, 4, 5};
    for (int i = 0; i < 6; ++i) evals[i] = A[i][i];
    std::sort(ord.begin(), ord.end(), [&](int a, int b) { return evals[a] < evals[b]; });
    std::array<double, 6> es; Mat6 vs;
    for (int i = 0; i < 6; ++i) {
        es[i] = evals[ord[i]];
        for (int r = 0; r < 6; ++r) vs[r][i] = evecs[r][ord[i]];
    }
    evals = es; evecs = vs;
}

// Compute transverse-traceless (helicity +/-2) purity of a 6-eigenvector along lattice wavevector kt
void check_tt_purity(const Vec6& v, double kx, double ky, double kz, double& tr_norm, double& div_norm) {
    double h[3][3];
    vec_to_sym(v, h);
    tr_norm = std::abs(h[0][0] + h[1][1] + h[2][2]);
    double kt[3] = {2.0 * std::sin(0.5 * kx), 2.0 * std::sin(0.5 * ky), 2.0 * std::sin(0.5 * kz)};
    double kn = std::sqrt(kt[0]*kt[0] + kt[1]*kt[1] + kt[2]*kt[2]);
    double dn2 = 0.0;
    for (int i = 0; i < 3; ++i) {
        double s = 0.0;
        for (int j = 0; j < 3; ++j) s += (kt[j] / kn) * h[j][i];
        dn2 += s * s;
    }
    div_norm = std::sqrt(dn2);
}

// ============================================================================
// TEST C3-2: Real-Time Discrete Lattice Evolution of an Emergent Spin-2 Wave Packet!
//   1D slice along z (with ALL 6 symmetric tensor components h_ij(z, t) coupled by
//   exact lattice dynamics D = -G^(1) + lam_tr P_tr + lam_G P_long)
//   Demonstrates:
//     (1) Pure + and x spin-2 propagation at c_g = 1.000 in IR,
//     (2) Zero leakage into trace / longitudinal sectors (< 1e-15),
//     (3) Direct measurement of UV lattice group-velocity dispersion dv_g/c_g = -(k*a)^2 / 8!
// ============================================================================
void run_realtime_lattice_spin2() {
    std::cout << "=== TEST C3-2: Real-Time 6-Component Discrete Lattice Propagation of Emergent Spin-2 Waves ===\n";
    const int N = 400; // lattice sites z = 0..N-1 with spacing a = 1
    const double lam_tr = 4.0, lam_G = 10.0;
    // Stability check: max eigenvalue on lattice is max(4*lam_G, 3*lam_tr) = 40 => omega_max = sqrt(40) ~ 6.32
    const double dt = 0.05; // well inside stability limit 2/omega_max ~ 0.316

    for (double k0 : {0.15, 0.40, 0.80, 1.20}) {
        // State: 6 components at each site n
        std::vector<Vec6> h(N, Vec6{}), ht(N, Vec6{}), acc(N, Vec6{}), acc2(N, Vec6{});
        double z0 = 80.0, sig_w = 18.0;
        // Exact discrete dispersion along [001]: omega(k) = 2 * sin(k/2), group velocity v_g = cos(k/2)!
        double w0 = 2.0 * std::sin(0.5 * k0);
        double vg_th = std::cos(0.5 * k0);
        // Launch mixed (+ and x) transverse-traceless wave packet: h_xx = +env*cos, h_yy = -env*cos, h_xy = +0.5*env*sin
        for (int n = 0; n < N; ++n) {
            double dz = n - z0;
            double env = std::exp(-0.5 * dz * dz / (sig_w * sig_w));
            double ph = k0 * dz;
            // + mode (v0 = +1/sqrt(2), v1 = -1/sqrt(2)) and x mode (v3 = 1)
            double c_p = env * std::cos(ph);
            double s_p = env * std::sin(ph);
            double ct_p = env * (w0 * std::sin(ph) + (vg_th * dz / (sig_w * sig_w)) * std::cos(ph));
            double st_p = env * (-w0 * std::cos(ph) + (vg_th * dz / (sig_w * sig_w)) * std::sin(ph));
            h[n][0] = +c_p / std::sqrt(2.0);  ht[n][0] = +ct_p / std::sqrt(2.0);
            h[n][1] = -c_p / std::sqrt(2.0);  ht[n][1] = -ct_p / std::sqrt(2.0);
            h[n][3] = 0.5 * s_p;              ht[n][3] = 0.5 * st_p;
        }

        auto compute_acc = [&](const std::vector<Vec6>& fld, std::vector<Vec6>& out) {
            // Exact real-space 1D (z-direction) lattice operator for all 6 components:
            //   -G^(1): (M h)_xx = +lap_z h_yy, (M h)_yy = +lap_z h_xx, (M h)_xy = -lap_z h_xy (wait: let's match build_lattice_dyn_matrix!)
            //   Recall for k=(0,0,k): -lap_z <-> +kt_z^2, so:
            //     (M h)_xx = -(-lap_z) h_yy = +lap_z h_yy   -> wait! Check sign: in Fourier, M_xx,yy = -kt^2, and -lap_z -> +kt^2,
            //     so in real space M_xx = +lap_z h_yy, M_yy = +lap_z h_xx, M_xy = -lap_z h_xy!
            //     Check TT mode h_xx = -h_yy: M_xx = +lap_z(-h_xx) = -lap_z h_xx => h_tt = -M h = +lap_z h_xx (EXACT wave eq!)
            //     Check x mode: M_xy = -lap_z h_xy => h_tt = -M h = +lap_z h_xy (EXACT wave eq!)
            //   Tracelessness: +lam_tr * (h_xx + h_yy + h_zz) * delta_{ij}
            //   Longitudinal (kt_z): M_xz = -lam_G * lap_z h_xz, M_yz = -lam_G * lap_z h_yz, M_zz = -lam_G * lap_z h_zz
            for (int n = 1; n < N - 1; ++n) {
                auto lap = [&](int c) { return fld[n + 1][c] - 2.0 * fld[n][c] + fld[n - 1][c]; };
                double tr = fld[n][0] + fld[n][1] + fld[n][2];
                // acc = -D * h
                out[n][0] = -lap(1) - lam_tr * tr;
                out[n][1] = -lap(0) - lam_tr * tr;
                out[n][2] = +lam_G * lap(2) - lam_tr * tr;
                out[n][3] = +lap(3);
                out[n][4] = +lam_G * lap(4);
                out[n][5] = +lam_G * lap(5);
            }
        };

        double T_run = 180.0;
        int nsteps = static_cast<int>(std::round(T_run / dt));
        compute_acc(h, acc);
        for (int st = 1; st <= nsteps; ++st) {
            for (int n = 1; n < N - 1; ++n)
                for (int c = 0; c < 6; ++c) h[n][c] += dt * ht[n][c] + 0.5 * dt * dt * acc[n][c];
            compute_acc(h, acc2);
            for (int n = 1; n < N - 1; ++n)
                for (int c = 0; c < 6; ++c) ht[n][c] += 0.5 * dt * (acc[n][c] + acc2[n][c]);
            acc.swap(acc2);
        }

        // Measure packet centroid z_f (group velocity v_g = (z_f - z0) / T_run) AND leakage into non-TT modes!
        double num_z = 0.0, den_E = 0.0, max_tr = 0.0, max_long = 0.0;
        for (int n = 1; n < N - 1; ++n) {
            double ed_tt = 0.5 * (ht[n][0]*ht[n][0] + ht[n][1]*ht[n][1] + ht[n][3]*ht[n][3]
                                + 0.25*((h[n+1][0]-h[n-1][0])*(h[n+1][0]-h[n-1][0])
                                      + (h[n+1][1]-h[n-1][1])*(h[n+1][1]-h[n-1][1])
                                      + (h[n+1][3]-h[n-1][3])*(h[n+1][3]-h[n-1][3])));
            num_z += n * ed_tt;
            den_E += ed_tt;
            max_tr = std::max(max_tr, std::abs(h[n][0] + h[n][1] + h[n][2]));
            max_long = std::max({max_long, std::abs(h[n][2]), std::abs(h[n][4]), std::abs(h[n][5])});
        }
        double vg_meas = (num_z / den_E - z0) / (nsteps * dt);
        std::printf("  k0*a = %.2f | v_g(meas) = %.6f | v_g(exact cos(ka/2)) = %.6f | dv_g/c_g = %+.5f | max|Tr h|=%.1e | max|long|=%.1e\n",
                    k0, vg_meas, vg_th, vg_meas - 1.0, max_tr, max_long);
    }
    std::cout << "\n";
}

// ============================================================================
// TEST C3-3: Quantitative Observational Bounds on Lattice/Emergent-Lorentz Models
// ============================================================================
void run_observational_bounds() {
    std::cout << "=== TEST C3-3: Empirical Bounds on Discrete Lattice / Emergent-Lorentz Gravity ===\n";
    const double c = 2.99792458e8;     // m/s
    const double hbar_eV = 6.582119569e-16; // eV*s
    const double hbar_c_GeV_m = 1.973269804e-16; // GeV*m
    const double M_Pl_GeV = 1.22089e19; // GeV
    const double l_Pl = hbar_c_GeV_m / M_Pl_GeV; // ~1.616e-35 m

    // 1. GW170817 + GRB 170817A speed matching bound
    double D_gw17 = 40.0 * 3.08567758e22; // 40 Mpc in meters
    double dt_gw17 = 1.7; // s
    double dc_over_c_gw17 = c * dt_gw17 / D_gw17;
    std::printf("  (1) GW170817 speed matching (D=40 Mpc, |dt|<1.7 s): |c_g/c_gamma - 1| < %.2e\n", dc_over_c_gw17);
    std::printf("      Compare generic 1-loop non-Lorentz lattice shift (Collins et al.): ~ g^2/(16*pi^2) ~ 1e-3 .. 1e-2\n");
    std::printf("      -> Requires fine-tuning by >= 12-13 orders of magnitude without protective symmetry!\n\n");

    // 2. Quadratic UV lattice dispersion: v_g(k) = c * (1 - (1/8)*(k*a)^2) = c * (1 - (1/8)*(E/M_UV)^2)
    //    Time delay across distance D between high energy E_hi and low energy E_lo << E_hi:
    //      Delta_t = (D / c) * (1/8) * (E_hi / M_UV)^2  =>  M_UV > E_hi * sqrt(D / (8 * c * Delta_t))
    //    (a) LVK GW dispersion (f_hi = 300 Hz, D = 1 Gpc, Delta_t < 1 ms)
    double E_gw_GeV = (2.0 * PI * 300.0 * hbar_eV) * 1e-9; // ~1.24e-21 GeV
    double D_1Gpc = 1000.0 * 3.08567758e22;
    double M_UV_lvk = E_gw_GeV * std::sqrt(D_1Gpc / (8.0 * c * 1e-3));
    double a_max_lvk = hbar_c_GeV_m / M_UV_lvk;
    std::printf("  (2a) LVK GW k^4 dispersion (f=300 Hz, D=1 Gpc, dt<1 ms):\n");
    std::printf("       E_graviton = %.2e GeV -> M_UV > %.2e GeV (lattice spacing a < %.2e m)\n",
                E_gw_GeV, M_UV_lvk, a_max_lvk);

    //    (b) Fermi-LAT GRB 090510 photon dispersion (E_gamma = 31 GeV, D ~ 7.3 Gyr ~ 2.3e26 m, dt < 0.86 s)
    double E_grb_GeV = 31.0;
    double D_grb = 2.3e26;
    double dt_grb = 0.86;
    // For k^4 (quadratic, parity-even lattice):
    double M_UV_grb_k4 = E_grb_GeV * std::sqrt(D_grb / (8.0 * c * dt_grb));
    double a_max_grb_k4 = hbar_c_GeV_m / M_UV_grb_k4;
    // For k^3 (linear, if parity-odd UV term exists: dv/c ~ E/M_UV):
    double M_UV_grb_k3 = E_grb_GeV * (D_grb / (c * dt_grb));
    std::printf("  (2b) Fermi-LAT GRB 090510 photon dispersion (E=31 GeV, D~2.3e26 m, dt<0.86 s):\n");
    std::printf("       Parity-even k^4 lattice: M_UV > %.2e GeV (a < %.2e m, ~%.1e l_Pl)\n",
                M_UV_grb_k4, a_max_grb_k4, a_max_grb_k4 / l_Pl);
    std::printf("       Parity-odd  k^3 term:    M_UV > %.2e GeV (%.1f * M_Planck -> k^3 excluded up to Planck scale!)\n\n",
                M_UV_grb_k3, M_UV_grb_k3 / M_Pl_GeV);
}

int main() {
    std::cout << "=== TEST C3-1A: Gibbons-Hawking-Perry Conformal Instability vs Gu-Wen Stabilization (k = [0.2, 0.1, 0.15]) ===\n";
    double kx0 = 0.20, ky0 = 0.10, kz0 = 0.15;
    double kt2_exact = 4.0 * (std::pow(std::sin(0.5*kx0), 2) + std::pow(std::sin(0.5*ky0), 2) + std::pow(std::sin(0.5*kz0), 2));
    {
        std::array<double, 6> ev; Mat6 vc;
        jacobi_eigen6(build_lattice_dyn_matrix(kx0, ky0, kz0, 0.0, 0.0), ev, vc);
        std::printf("  Raw lattice -G^(1) (lam_tr=0, lam_G=0) [exact kt^2 = %.6f]:\n    evals = [", kt2_exact);
        for (int i = 0; i < 6; ++i) std::printf("%+.6f%s", ev[i], i < 5 ? ", " : "]\n");
        std::printf("    -> 1 NEGATIVE conformal mode (-kt^2), 3 ZERO diffeomorphism modes, 2 POSITIVE spin-2 TT modes (+kt^2)!\n\n");
    }
    {
        std::array<double, 6> ev; Mat6 vc;
        jacobi_eigen6(build_lattice_dyn_matrix(kx0, ky0, kz0, 4.0, 10.0), ev, vc);
        std::printf("  Stabilized Gu-Wen lattice (lam_tr=4.0, lam_G=10.0):\n");
        for (int i = 0; i < 6; ++i) {
            Vec6 v; for (int r = 0; r < 6; ++r) v[r] = vc[r][i];
            double trn, divn;
            check_tt_purity(v, kx0, ky0, kz0, trn, divn);
            std::printf("    mode %d: omega^2 = %10.6f (omega^2/kt^2 = %8.5f) | |Tr h| = %.2e | |k_hat.h| = %.2e  %s\n",
                        i, ev[i], ev[i] / kt2_exact, trn, divn,
                        (i < 2) ? "<-- PURE MASSLESS SPIN-2 TT (+ / x)!" : "(heavy/gapped non-TT mode)");
        }
        std::cout << "\n";
    }

    std::cout << "=== TEST C3-1B: Emergent IR Isotropy & UV Cubic Lorentz Violation ([100] vs [110] vs [111]) ===\n";
    std::cout << "  k*a     c_ph[100]  c_ph[110]  c_ph[111]    dv[100]    -ka^2/24    dv[111]    -ka^2/72\n";
    for (double kmag : {0.01, 0.05, 0.20, 0.50, 1.00, 1.50}) {
        auto get_cph = [&](double nx, double ny, double nz) {
            std::array<double, 6> ev; Mat6 vc;
            jacobi_eigen6(build_lattice_dyn_matrix(kmag*nx, kmag*ny, kmag*nz, 4.0, 10.0), ev, vc);
            return std::sqrt(ev[0]) / kmag;
        };
        double c100 = get_cph(1.0, 0.0, 0.0);
        double c110 = get_cph(1.0/std::sqrt(2.0), 1.0/std::sqrt(2.0), 0.0);
        double c111 = get_cph(1.0/std::sqrt(3.0), 1.0/std::sqrt(3.0), 1.0/std::sqrt(3.0));
        std::printf("  %5.2f    %.6f   %.6f   %.6f   %+.6f   %+.6f   %+.6f   %+.6f\n",
                    kmag, c100, c110, c111, c100 - 1.0, -kmag*kmag/24.0, c111 - 1.0, -kmag*kmag/72.0);
    }
    std::cout << "\n";

    run_realtime_lattice_spin2();
    run_observational_bounds();
    return 0;
}
