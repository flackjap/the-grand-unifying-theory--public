// Standalone Analytic & Numerical Cross-Check Verifier (Audit A5 partial resolution; R1, R3, R4, A8)
//
// Scope notice (Audit R1):
//   This program is a fast (~2 s) STANDALONE cross-check with strict require_near() / require_true()
//   assertions exiting nonzero (1) on tolerance violation. It does NOT directly execute or wrap the
//   18 historical sim/*.cpp binaries (direct solver regression fixtures are planned separately).
//   For the full 114-realization N3 sweep (N = 140..560) and raw CSV/JSON outputs, run:
//     make n3-sweep   (sim/n3_mutual_info_sweep.cpp)
//
// Usage:
//   g++ -O3 -std=c++17 sim/verify_regressions.cpp -o sim/verify_regressions
//   ./sim/verify_regressions                  # runs all checks, returns 0 iff all pass
//   ./sim/verify_regressions --self-test-fail # intentionally triggers a failure (exits 1)

#include <cmath>
#include <complex>
#include <cstdio>
#include <cstring>
#include <vector>
#include <array>
#include <random>
#include <algorithm>
#include <iostream>
#include <string>

constexpr double PI = 3.14159265358979323846;

namespace {

int g_pass = 0;
int g_fail = 0;

void require_true(const std::string& name, bool cond, const std::string& detail = "") {
    if (cond) {
        ++g_pass;
        std::printf("  [PASS] %s%s%s\n", name.c_str(), detail.empty() ? "" : " | ", detail.c_str());
    } else {
        ++g_fail;
        std::printf("  [FAIL] %s%s%s\n", name.c_str(), detail.empty() ? "" : " | ", detail.c_str());
    }
}

void require_near(const std::string& name, double actual, double expected, double tol) {
    double err = std::abs(actual - expected);
    char buf[160];
    std::snprintf(buf, sizeof(buf), "actual=%.6g expected=%.6g |err|=%.2e tol=%.2e", actual, expected, err, tol);
    require_true(name, std::isfinite(actual) && err <= tol, buf);
}

// ----------------------------------------------------------------------------
// 1. C3 Spin-2 Lattice Eigenmodes & Extra Longitudinal Modes (Audit A4/A5)
// ----------------------------------------------------------------------------
using Mat6 = std::array<std::array<double, 6>, 6>;

Mat6 build_c3_dyn_matrix(double kx, double ky, double kz, double lam_tr, double lam_G) {
    double kt[3] = {2.0 * std::sin(0.5 * kx), 2.0 * std::sin(0.5 * ky), 2.0 * std::sin(0.5 * kz)};
    double kt2 = kt[0]*kt[0] + kt[1]*kt[1] + kt[2]*kt[2];
    const int idx_i[6] = {0, 1, 2, 0, 0, 1};
    const int idx_j[6] = {0, 1, 2, 1, 2, 2};
    const double wt[6] = {1.0, 1.0, 1.0, std::sqrt(2.0), std::sqrt(2.0), std::sqrt(2.0)};
    auto eval_op = [&](const double h[3][3], double out[3][3]) {
        double tr = h[0][0] + h[1][1] + h[2][2];
        double div[3] = {0, 0, 0};
        for (int a = 0; a < 3; ++a)
            for (int b = 0; b < 3; ++b) div[a] += kt[b] * h[b][a];
        double kkh = 0.0;
        for (int a = 0; a < 3; ++a) kkh += kt[a] * div[a];
        for (int a = 0; a < 3; ++a)
            for (int b = 0; b < 3; ++b) {
                double d_ab = (a == b) ? 1.0 : 0.0;
                double val = kt2 * h[a][b] - kt[a]*div[b] - kt[b]*div[a]
                           + kt[a]*kt[b]*tr + d_ab*(kkh - kt2*tr);
                val += lam_tr * tr * d_ab;
                val += 0.5 * lam_G * (kt[a]*div[b] + kt[b]*div[a]);
                out[a][b] = val;
            }
    };
    Mat6 M{};
    for (int col = 0; col < 6; ++col) {
        double h[3][3] = {};
        int ci = idx_i[col], cj = idx_j[col];
        h[ci][cj] = h[cj][ci] = 1.0 / wt[col];
        double out[3][3] = {};
        eval_op(h, out);
        for (int row = 0; row < 6; ++row)
            M[row][col] = wt[row] * out[idx_i[row]][idx_j[row]];
    }
    return M;
}

void jacobi_eigen6(Mat6 A, std::array<double, 6>& evals, Mat6& evecs) {
    evecs = {};
    for (int i = 0; i < 6; ++i) evecs[i][i] = 1.0;
    for (int it = 0; it < 120; ++it) {
        int p = 0, q = 1; double mx = 0.0;
        for (int i = 0; i < 6; ++i)
            for (int j = i + 1; j < 6; ++j)
                if (std::abs(A[i][j]) > mx) { mx = std::abs(A[i][j]); p = i; q = j; }
        if (mx < 1e-15) break;
        double tau = (A[q][q] - A[p][p]) / (2.0 * A[p][q]);
        double t = (tau >= 0.0) ? 1.0 / (tau + std::sqrt(1.0 + tau*tau)) : -1.0 / (-tau + std::sqrt(1.0 + tau*tau));
        double c = 1.0 / std::sqrt(1.0 + t*t), s = t * c;
        double app = A[p][p], aqq = A[q][q], apq = A[p][q];
        A[p][p] = c*c*app - 2*s*c*apq + s*s*aqq;
        A[q][q] = s*s*app + 2*s*c*apq + c*c*aqq;
        A[p][q] = A[q][p] = 0.0;
        for (int r = 0; r < 6; ++r) if (r != p && r != q) {
            double arp = A[r][p], arq = A[r][q];
            A[r][p] = A[p][r] = c*arp - s*arq;
            A[r][q] = A[q][r] = s*arp + c*arq;
        }
        for (int r = 0; r < 6; ++r) {
            double vrp = evecs[r][p], vrq = evecs[r][q];
            evecs[r][p] = c*vrp - s*vrq;
            evecs[r][q] = s*vrp + c*vrq;
        }
    }
    std::array<int, 6> ord = {0,1,2,3,4,5};
    std::sort(ord.begin(), ord.end(), [&](int a, int b){ return A[a][a] < A[b][b]; });
    Mat6 vs = evecs;
    for (int i = 0; i < 6; ++i) {
        evals[i] = A[ord[i]][ord[i]];
        for (int r = 0; r < 6; ++r) evecs[r][i] = vs[r][ord[i]];
    }
}

void check_c3_spin2() {
    std::cout << "[Suite 1] C3 Spin-2 Lattice Eigenmodes & Longitudinal Mode Audit (A4/A5)\n";
    double kx = 0.20, ky = 0.10, kz = 0.15;
    double kt2 = 4.0 * (std::pow(std::sin(0.5*kx), 2) + std::pow(std::sin(0.5*ky), 2) + std::pow(std::sin(0.5*kz), 2));
    std::array<double, 6> ev_raw, ev_stab; Mat6 vc_raw, vc_stab;
    jacobi_eigen6(build_c3_dyn_matrix(kx, ky, kz, 0.0, 0.0), ev_raw, vc_raw);
    require_near("C3 raw conformal mode (-kt^2)", ev_raw[0] / kt2, -1.0, 1e-10);
    require_near("C3 raw diffeomorphism zero mode", ev_raw[2], 0.0, 1e-12);
    require_near("C3 raw TT mode (+kt^2)", ev_raw[4] / kt2, +1.0, 1e-10);

    jacobi_eigen6(build_c3_dyn_matrix(kx, ky, kz, 4.0, 10.0), ev_stab, vc_stab);
    require_near("C3 stabilized TT mode 0 (omega^2/kt^2)", ev_stab[0] / kt2, 1.0, 1e-10);
    require_near("C3 stabilized TT mode 1 (omega^2/kt^2)", ev_stab[1] / kt2, 1.0, 1e-10);
    require_near("C3 un-gapped longitudinal vector mode 2 (5*kt^2)", ev_stab[2] / kt2, 5.0, 1e-6);
    require_near("C3 un-gapped longitudinal scalar mode 4 (6.1678*kt^2)", ev_stab[4] / kt2, 6.1678, 1e-3);
}

// ----------------------------------------------------------------------------
// 2. I0-1 Sine-Gordon Continuum Consistency & UV Dispersion Breaking (A1/A5)
// ----------------------------------------------------------------------------
void check_i0_sine_gordon() {
    std::cout << "[Suite 2] I0-1 Sine-Gordon Boost Consistency & UV Dispersion Breaking (A1/A5)\n";
    auto run_kink = [](double v, double beta_uv, double a_lat, double T_end, double& dE_rel, double& rms_w) {
        const int Nx = 800;
        const double Lx = 50.0, dx = Lx / Nx;
        double dt = 0.005;
        if (beta_uv > 0.0 && a_lat > 0.0) dt = std::min(dt, 0.25 * dx * dx / (std::sqrt(beta_uv) * a_lat));
        const int Nt = static_cast<int>(T_end / dt);
        const double gam = 1.0 / std::sqrt(1.0 - v * v);
        std::vector<double> phi(Nx), pi(Nx), acc(Nx);
        for (int i = 0; i < Nx; ++i) {
            double x = -0.5 * Lx + (i + 0.5) * dx;
            double xi = gam * (x + 6.0);
            phi[i] = 4.0 * std::atan(std::exp(xi));
            pi[i]  = -2.0 * v * gam / std::cosh(xi);
        }
        auto obs = [&](double& E_tot, double& w_out) {
            E_tot = 0.0; double xcm = 0.0;
            for (int i = 2; i < Nx - 2; ++i) {
                double x = -0.5 * Lx + (i + 0.5) * dx;
                double dpx = (phi[i+1] - phi[i-1]) / (2.0 * dx);
                double d2x = (phi[i+1] - 2.0*phi[i] + phi[i-1]) / (dx * dx);
                double ed = 0.5*pi[i]*pi[i] + 0.5*dpx*dpx + (1.0 - std::cos(phi[i])) + 0.5*beta_uv*a_lat*a_lat*d2x*d2x;
                E_tot += ed * dx; xcm += x * ed * dx;
            }
            xcm /= E_tot;
            double var = 0.0, wcore = 0.0;
            for (int i = 2; i < Nx - 2; ++i) {
                double x = -0.5 * Lx + (i + 0.5) * dx;
                if (std::abs(x - xcm) < 8.0) {
                    double dpx = (phi[i+1] - phi[i-1]) / (2.0 * dx);
                    double d2x = (phi[i+1] - 2.0*phi[i] + phi[i-1]) / (dx * dx);
                    double ed = 0.5*pi[i]*pi[i] + 0.5*dpx*dpx + (1.0 - std::cos(phi[i])) + 0.5*beta_uv*a_lat*a_lat*d2x*d2x;
                    var += (x - xcm)*(x - xcm)*ed*dx; wcore += ed*dx;
                }
            }
            w_out = std::sqrt(std::max(0.0, var / wcore));
        };
        auto rhs = [&]() {
            const double inv2 = 1.0/(dx*dx), inv4 = inv2*inv2, cuv = beta_uv*a_lat*a_lat;
            acc.assign(Nx, 0.0);
            for (int i = 2; i < Nx - 2; ++i) {
                double lap = (phi[i+1] - 2*phi[i] + phi[i-1]) * inv2;
                double bih = (phi[i+2] - 4*phi[i+1] + 6*phi[i] - 4*phi[i-1] + phi[i-2]) * inv4;
                acc[i] = lap - std::sin(phi[i]) - cuv * bih;
            }
        };
        double E0 = 0, W0 = 0, E1 = 0;
        obs(E0, W0);
        rhs();
        for (int st = 0; st < Nt; ++st) {
            for (int i = 2; i < Nx - 2; ++i) pi[i] += 0.5 * dt * acc[i];
            for (int i = 2; i < Nx - 2; ++i) phi[i] += dt * pi[i];
            rhs();
            for (int i = 2; i < Nx - 2; ++i) pi[i] += 0.5 * dt * acc[i];
        }
        obs(E1, rms_w);
        dE_rel = std::abs(E1 - E0) / E0;
    };
    double dE0, W0, dE6, W6, dE_uv0, W_uv0, dE_uv8, W_uv8;
    run_kink(0.0, 0.0, 0.0, 8.0, dE0, W0);
    run_kink(0.6, 0.0, 0.0, 8.0, dE6, W6);
    require_true("I0-1A symplectic energy conservation (v=0.6)", dE6 < 1e-5);
    require_near("I0-1A continuum SG contraction W(0.6)/W(0) = 1/gamma", W6 / W0, 0.8000, 0.003);

    run_kink(0.0, 1.0, 0.15, 6.0, dE_uv0, W_uv0);
    run_kink(0.8, 1.0, 0.15, 6.0, dE_uv8, W_uv8);
    double rel_err = std::abs((W_uv8 / W_uv0) - 0.6) / 0.6;
    require_true("I0-1B UV dispersion breaks Lorentz contraction (>5% at a=0.15)", rel_err > 0.05);
}

// ----------------------------------------------------------------------------
// 3. I0-2 Toy Loop Integral & A8 Asymmetric GW170817 RG Bounds
// ----------------------------------------------------------------------------
void check_i0_collins_and_a8() {
    std::cout << "[Suite 3] I0-2 Toy Loop Cutoff Integral & A8 Asymmetric GW170817 RG Bounds\n";
    const double Lam = 10000.0;
    const int Nu = 800;
    double u_max = std::asinh(Lam), du = u_max / Nu, sum_3d = 0.0;
    for (int i = 0; i <= Nu; ++i) {
        double u = i * du, wt = (i == 0 || i == Nu) ? 1.0 : ((i % 2 == 0) ? 2.0 : 4.0);
        double sh = std::sinh(u), ch = std::cosh(u);
        sum_3d += wt * (2.0 * sh*sh * (sh*sh / std::pow(ch, 5) - 1.0 / std::pow(ch, 3))) * ch;
    }
    double val_3d = sum_3d * du / 3.0;
    require_near("I0-2 3D spatial-cutoff toy integral -> -2/3 as Lam->inf", val_3d, -2.0 / 3.0, 1e-5);

    const int Nr = 200, Nt = 120;
    double du4 = u_max / Nr, dth = 0.5 * PI / Nt, sum_4d = 0.0;
    for (int ir = 0; ir <= Nr; ++ir) {
        double u = ir * du4, wr = (ir == 0 || ir == Nr) ? 1.0 : ((ir % 2 == 0) ? 2.0 : 4.0);
        double R = std::sinh(u), dR = std::cosh(u), den = std::pow(R*R + 1.0, 3), inn = 0.0;
        for (int it = 0; it <= Nt; ++it) {
            double th = it * dth, wth = (it == 0 || it == Nt) ? 1.0 : ((it % 2 == 0) ? 2.0 : 4.0);
            double st = std::sin(th), ct = std::cos(th), k = R * st, wE = R * ct;
            inn += wth * (16.0 / PI) * R*R*R * st*st * (k*k/3.0 - wE*wE) / den;
        }
        sum_4d += wr * (inn * dth / 3.0) * dR;
    }
    require_near("I0-2 4D O(4)-covariant cutoff vanishes identically", sum_4d * du4 / 3.0, 0.0, 1e-8);

    double t_1TeV = std::log(1.22e19 / 1000.0);
    require_near("A8 gamma_LV (lower bound 3.0e-15, dc0=0.1, 1 TeV)", std::log(0.10 / 3.0e-15) / t_1TeV, 0.8406, 2e-3);
    require_near("A8 gamma_LV (upper bound 7.0e-16, dc0=0.1, 1 TeV)", std::log(0.10 / 7.0e-16) / t_1TeV, 0.8799, 2e-3);
    require_near("A8 gamma_LV (zero-delay 4.1e-16, dc0=0.1, 1 TeV)", std::log(0.10 / 4.1e-16) / t_1TeV, 0.8944, 2e-3);
}

// ----------------------------------------------------------------------------
// 4. I1 / N3 Fast Smoke Subset + Mismatched Negative Control + R3 Positivity Checks
//    (Full 114-realization N=140..560 sweep is in sim/n3_mutual_info_sweep.cpp!)
// ----------------------------------------------------------------------------
struct Mat {
    int n; std::vector<double> a;
    Mat(int n_ = 0) : n(n_), a(n_ * n_, 0.0) {}
    inline double& operator()(int i, int j) { return a[i * n + j]; }
    inline double operator()(int i, int j) const { return a[i * n + j]; }
};

double g_max_eig_rel_res = 0.0;
double g_max_eig_ortho_err = 0.0;

void eigen_sym_ql(Mat A, std::vector<double>& d, Mat& Z) {
    int n = A.n; d.assign(n, 0.0); std::vector<double> e(n, 0.0); Z = A;
    if (n == 0) return;
    for (int i = n - 1; i >= 1; --i) {
        int l = i - 1; double h = 0.0, scale = 0.0;
        if (l > 0) {
            for (int k = 0; k <= l; ++k) scale += std::abs(Z(i, k));
            if (scale == 0.0) { e[i] = Z(i, l); }
            else {
                for (int k = 0; k <= l; ++k) { Z(i, k) /= scale; h += Z(i, k) * Z(i, k); }
                double f = Z(i, l), g = (f >= 0.0) ? -std::sqrt(h) : std::sqrt(h);
                e[i] = scale * g; h -= f * g; Z(i, l) = f - g; f = 0.0;
                for (int j = 0; j <= l; ++j) {
                    Z(j, i) = Z(i, j) / h; g = 0.0;
                    for (int k = 0; k <= j; ++k) g += Z(j, k) * Z(i, k);
                    for (int k = j + 1; k <= l; ++k) g += Z(k, j) * Z(i, k);
                    e[j] = g / h; f += e[j] * Z(i, j);
                }
                double hh = f / (h + h);
                for (int j = 0; j <= l; ++j) {
                    f = Z(i, j); e[j] = g = e[j] - hh * f;
                    for (int k = 0; k <= j; ++k) Z(j, k) -= (f * e[k] + g * Z(i, k));
                }
            }
        } else { e[i] = Z(i, l); }
        d[i] = h;
    }
    d[0] = 0.0; e[0] = 0.0;
    for (int i = 0; i < n; ++i) {
        int l = i;
        if (d[i] != 0.0)
            for (int j = 0; j < l; ++j) {
                double g = 0.0;
                for (int k = 0; k < l; ++k) g += Z(i, k) * Z(k, j);
                for (int k = 0; k < l; ++k) Z(k, j) -= g * Z(k, i);
            }
        d[i] = Z(i, i); Z(i, i) = 1.0;
        for (int j = 0; j < l; ++j) Z(j, i) = Z(i, j) = 0.0;
    }
    for (int i = 1; i < n; ++i) e[i - 1] = e[i];
    e[n - 1] = 0.0;
    for (int l = 0; l < n; ++l) {
        int iter = 0;
        while (true) {
            int m = l;
            for (; m < n - 1; ++m) {
                double dd = std::abs(d[m]) + std::abs(d[m + 1]);
                if (std::abs(e[m]) + dd == dd) break;
            }
            if (m == l) break;
            if (++iter > 200) {
                std::cerr << "FATAL: eigen_sym_ql nonconvergence (n=" << n << ", l=" << l << ")\n";
                std::exit(2);
            }
            double g = (d[l + 1] - d[l]) / (2.0 * e[l]), r = std::hypot(g, 1.0);
            g = d[m] - d[l] + e[l] / (g + ((g >= 0.0) ? std::abs(r) : -std::abs(r)));
            double s = 1.0, c = 1.0, p = 0.0;
            bool broke = false;
            for (int i = m - 1; i >= l; --i) {
                double f = s * e[i], b = c * e[i];
                e[i + 1] = r = std::hypot(f, g);
                if (r == 0.0) { d[i + 1] -= p; e[m] = 0.0; broke = true; break; }
                s = f / r; c = g / r; g = d[i + 1] - p;
                r = (d[i] - g) * s + 2.0 * c * b;
                d[i + 1] = g + (p = s * r); g = c * r - b;
                for (int k = 0; k < n; ++k) {
                    f = Z(k, i + 1);
                    Z(k, i + 1) = s * Z(k, i) + c * f;
                    Z(k, i) = c * Z(k, i) - s * f;
                }
            }
            if (broke) continue;
            d[l] -= p; e[l] = g; e[m] = 0.0;
        }
    }
    double normA2 = 0.0, res2 = 0.0, ortho2 = 0.0;
    for (int i = 0; i < n; ++i)
        for (int j = 0; j < n; ++j) normA2 += A(i, j) * A(i, j);
    double denomA = std::max(1.0, std::sqrt(normA2));
    for (int i = 0; i < n; ++i)
        for (int j = 0; j < n; ++j) {
            double av = 0.0, vtv = 0.0;
            for (int k = 0; k < n; ++k) { av += A(i, k) * Z(k, j); vtv += Z(k, i) * Z(k, j); }
            double rr = av - Z(i, j) * d[j]; res2 += rr * rr;
            double oo = vtv - ((i == j) ? 1.0 : 0.0); ortho2 += oo * oo;
        }
    double rel_res = std::sqrt(res2) / denomA;
    double ortho_err = std::sqrt(ortho2) / std::max(1.0, std::sqrt(static_cast<double>(n)));
    g_max_eig_rel_res = std::max(g_max_eig_rel_res, rel_res);
    g_max_eig_ortho_err = std::max(g_max_eig_ortho_err, ortho_err);
    if (!std::isfinite(rel_res) || !std::isfinite(ortho_err) || rel_res >= 1e-11 || ortho_err >= 1e-11) {
        std::cerr << "FATAL: eigen_sym_ql residual/orthogonality check failed (n=" << n
                  << ", rel_res=" << rel_res << ", ortho_err=" << ortho_err << ")\n";
        std::exit(2);
    }
}

double hermitian_w_min_eig(const Mat& R, const Mat& D) {
    int m = R.n; if (m == 0) return 0.0;
    Mat H(2 * m);
    for (int i = 0; i < m; ++i)
        for (int j = 0; j < m; ++j) {
            H(i, j) = H(i + m, j + m) = R(i, j);
            H(i, j + m) = -0.5 * D(i, j);
            H(i + m, j) = +0.5 * D(i, j);
        }
    std::vector<double> ev; Mat V; eigen_sym_ql(H, ev, V);
    return *std::min_element(ev.begin(), ev.end());
}

struct EntDiag { double S = 0.0; int rank = 0; double min_w = 0.0; Mat P; };

EntDiag sorkin_entropy_diag(const Mat& R_sub, const Mat& D_sub, double lam_cut, bool need_p = false) {
    EntDiag out; int m = R_sub.n; out.rank = m;
    if (need_p) { out.P = Mat(m); for (int i = 0; i < m; ++i) out.P(i, i) = 1.0; }
    if (m < 2) { out.min_w = hermitian_w_min_eig(R_sub, D_sub); return out; }
    Mat Rt, Dt; int p = m;
    if (lam_cut > 0.0) {
        Mat DtD(m);
        for (int i = 0; i < m; ++i) for (int j = i; j < m; ++j) {
            double s = 0.0; for (int k = 0; k < m; ++k) s += D_sub(k, i) * D_sub(k, j);
            DtD(i, j) = DtD(j, i) = s;
        }
        std::vector<double> evD; Mat VD; eigen_sym_ql(DtD, evD, VD);
        std::vector<int> keep; double cut2 = lam_cut * lam_cut;
        for (int k = 0; k < m; ++k) if (evD[k] > std::max(1e-12, cut2)) keep.push_back(k);
        p = static_cast<int>(keep.size()); out.rank = p;
        if (need_p) {
            out.P = Mat(m);
            for (int i = 0; i < m; ++i) for (int j = i; j < m; ++j) {
                double s = 0.0; for (int idx : keep) s += VD(i, idx) * VD(j, idx);
                out.P(i, j) = out.P(j, i) = s;
            }
        }
        if (p < 2) return out;
        auto proj = [&](const Mat& X) {
            std::vector<double> T(m * p, 0.0);
            for (int i = 0; i < m; ++i) for (int j = 0; j < p; ++j) {
                double s = 0.0; for (int l = 0; l < m; ++l) s += X(i, l) * VD(l, keep[j]);
                T[i * p + j] = s;
            }
            Mat Out(p);
            for (int i = 0; i < p; ++i) for (int j = 0; j < p; ++j) {
                double s = 0.0; for (int l = 0; l < m; ++l) s += VD(l, keep[i]) * T[l * p + j];
                Out(i, j) = s;
            }
            return Out;
        };
        Rt = proj(R_sub); Dt = proj(D_sub);
    } else { Rt = R_sub; Dt = D_sub; }
    out.min_w = hermitian_w_min_eig(Rt, Dt);
    std::vector<double> evR; Mat VR; eigen_sym_ql(Rt, evR, VR);
    Mat Rih(p);
    for (int i = 0; i < p; ++i) for (int j = i; j < p; ++j) {
        double s = 0.0;
        for (int k = 0; k < p; ++k) if (evR[k] > 1e-13) s += VR(i, k) * (1.0 / std::sqrt(evR[k])) * VR(j, k);
        Rih(i, j) = Rih(j, i) = s;
    }
    std::vector<double> tmp(p * p, 0.0);
    for (int i = 0; i < p; ++i) for (int k = 0; k < p; ++k)
        for (int j = 0; j < p; ++j) tmp[i * p + j] += Rih(i, k) * Dt(k, j);
    Mat B(p), A(p);
    for (int i = 0; i < p; ++i) for (int j = 0; j < p; ++j) {
        double s = 0.0; for (int k = 0; k < p; ++k) s += tmp[i * p + k] * Rih(k, j);
        B(i, j) = s;
    }
    for (int i = 0; i < p; ++i) for (int j = i; j < p; ++j) {
        double s = 0.0; for (int k = 0; k < p; ++k) s += B(k, i) * B(k, j);
        A(i, j) = A(j, i) = s;
    }
    std::vector<double> evA; Mat VA; eigen_sym_ql(A, evA, VA);
    double S = 0.0;
    for (double mu : evA) {
        if (mu <= 1e-13) continue;
        double nu = 1.0 / std::sqrt(mu);
        if (nu <= 0.5 + 1e-11) continue;
        double vp = nu + 0.5, vm = nu - 0.5;
        S += 0.5 * (vp * std::log(vp) - vm * std::log(vm));
    }
    out.S = S;
    return out;
}

Mat restrict_mat(const Mat& M, const std::vector<int>& idx) {
    int m = static_cast<int>(idx.size()); Mat Out(m);
    for (int a = 0; a < m; ++a) for (int b = 0; b < m; ++b) Out(a, b) = M(idx[a], idx[b]);
    return Out;
}

void check_n3_r1_r3() {
    std::cout << "[Suite 4] I1 / N3 Fast Cross-Check: Matched vs Mismatched Control & R3 State Positivity\n";
    std::mt19937_64 rng(2026112301ULL);
    std::uniform_real_distribution<double> u01(0.0, 1.0);
    const double r_dia = 0.16, gap = 0.05, xc = r_dia + 0.5 * gap, V_dia = 2.0 * r_dia * r_dia;

    int pos_raw = 0, pos_mat = 0, neg_mis = 0, rank_ok = 0;
    double max_block_err = 0.0, max_proj_err = 0.0, min_w_proj = 1e9;
    const int N = 140, M = 24;
    double lam_mat = 0.12 * std::sqrt(N * V_dia);

    for (int e = 0; e < M; ++e) {
        std::vector<std::pair<double,double>> pts(N);
        for (int i = 0; i < N; ++i) pts[i] = {u01(rng) - 0.5, u01(rng) - 0.5};
        std::sort(pts.begin(), pts.end());
        Mat D(N);
        for (int i = 0; i < N; ++i) for (int j = i + 1; j < N; ++j)
            if (pts[i].first < pts[j].first && pts[i].second < pts[j].second) { D(i,j)=0.5; D(j,i)=-0.5; }
        Mat DtD(N);
        for (int i = 0; i < N; ++i) for (int j = i; j < N; ++j) {
            double s = 0.0; for (int k = 0; k < N; ++k) s += D(k,i)*D(k,j);
            DtD(i,j) = DtD(j,i) = s;
        }
        std::vector<double> ev; Mat V; eigen_sym_ql(DtD, ev, V);
        Mat R(N);
        for (int i = 0; i < N; ++i) for (int j = i; j < N; ++j) {
            double s = 0.0; for (int k = 0; k < N; ++k) if (ev[k] > 1e-12) s += V(i,k)*std::sqrt(ev[k])*V(j,k);
            R(i,j) = R(j,i) = 0.5 * s;
        }
        std::vector<int> iA, iB, iAB;
        for (int i = 0; i < N; ++i) {
            double tau = (pts[i].first + pts[i].second) / std::sqrt(2.0);
            double x   = (pts[i].second - pts[i].first) / std::sqrt(2.0);
            if (std::abs(tau) + std::abs(x + xc) < r_dia) iA.push_back(i);
            else if (std::abs(tau) + std::abs(x - xc) < r_dia) iB.push_back(i);
        }
        iAB = iA; iAB.insert(iAB.end(), iB.begin(), iB.end());
        int nA = static_cast<int>(iA.size()), nB = static_cast<int>(iB.size());
        Mat RA = restrict_mat(R, iA), DA = restrict_mat(D, iA);
        Mat RB = restrict_mat(R, iB), DB = restrict_mat(D, iB);
        Mat RAB = restrict_mat(R, iAB), DAB = restrict_mat(D, iAB);

        double be2 = 0.0;
        for (int i = 0; i < nA; ++i) for (int j = 0; j < nB; ++j)
            be2 += DAB(i, nA + j)*DAB(i, nA + j) + DAB(nA + j, i)*DAB(nA + j, i);
        max_block_err = std::max(max_block_err, std::sqrt(be2));

        double ir = sorkin_entropy_diag(RA, DA, 0.0).S + sorkin_entropy_diag(RB, DB, 0.0).S - sorkin_entropy_diag(RAB, DAB, 0.0).S;
        auto dAm = sorkin_entropy_diag(RA, DA, lam_mat, true);
        auto dBm = sorkin_entropy_diag(RB, DB, lam_mat, true);
        auto dABm = sorkin_entropy_diag(RAB, DAB, lam_mat, true);
        double im = dAm.S + dBm.S - dABm.S;

        if (dABm.rank == dAm.rank + dBm.rank) ++rank_ok;
        double pe2 = 0.0;
        for (int i = 0; i < nA + nB; ++i) for (int j = 0; j < nA + nB; ++j) {
            double exp_p = (i < nA && j < nA) ? dAm.P(i, j) : ((i >= nA && j >= nA) ? dBm.P(i - nA, j - nA) : 0.0);
            double df = dABm.P(i, j) - exp_p; pe2 += df * df;
        }
        max_proj_err = std::max(max_proj_err, std::sqrt(pe2));
        min_w_proj = std::min(min_w_proj, dABm.min_w);

        double lcA = 0.12 * std::sqrt(std::max(1.0, (double)nA));
        double lcB = 0.12 * std::sqrt(std::max(1.0, (double)nB));
        double lcAB = 0.12 * std::sqrt(std::max(1.0, 0.5 * (nA + nB)));
        double imis = sorkin_entropy_diag(RA, DA, lcA).S + sorkin_entropy_diag(RB, DB, lcB).S - sorkin_entropy_diag(RAB, DAB, lcAB).S;

        if (ir >= -1e-7) ++pos_raw;
        if (im >= -1e-7) ++pos_mat;
        if (imis < -1e-4) ++neg_mis;
    }

    require_true("B1 eigensolver residual ||AV-Vd||/||A|| < 1e-11 across all calls", g_max_eig_rel_res < 1e-11);
    require_true("B1 eigensolver orthogonality ||V^TV-I||/sqrt(n) < 1e-11 across all calls", g_max_eig_ortho_err < 1e-11);
    require_true("R3 exact spacelike block-diagonality ||Delta_AB-(Delta_A+Delta_B)||_F < 1e-12", max_block_err < 1e-12);
    require_true("R3 matched projector direct-sum rank additivity (24/24)", rank_ok == M);
    require_true("R3 matched projector direct-sum norm ||P_AB-(P_A+P_B)||_F < 1e-10", max_proj_err < 1e-10);
    require_true("R3 projected Hermitian state positivity min_eig(W_AB_proj) >= -1e-9", min_w_proj >= -1e-9);
    require_true("R1/N3 I_raw and MATCHED I_SY nonnegative 24/24 on identical causets", pos_raw == M && pos_mat == M);
    require_true("R1 negative control: MISMATCHED cutoffs induce I_SY < -1e-4 on same causets", neg_mis > 0);
}

// ----------------------------------------------------------------------------
// 5. I2 / N4 / R4 Diamagnetic Cap, Wavepacket Stretch & Exact d ln(dx) / d ln(eta)
// ----------------------------------------------------------------------------
void check_i2_n4_r4_bmv() {
    std::cout << "[Suite 5] I2 / N4 / R4 Diamagnetic Wall, Wavepacket Stretch & Exact Correlated Gain\n";
    const double HBAR = 1.054571817e-34, MU_0 = 4.0e-7 * PI, MU_NV = 1.8567e-23;
    const double RHO_D = 3510.0, CHI_DIA = 2.2e-5, m0 = 1.0e-14, dx_target = 100.0e-6;
    double dz_cap = (4.0 * MU_NV * MU_0 * RHO_D) / (CHI_DIA * m0 * 1.0e4);
    require_near("I2-1 linear SG diamagnetic cap at 1e4 T/m [m]", dz_cap, 1.49e-10, 2e-12);

    const double w0_trap = 2.0 * PI * 1.0e4;
    const double sig0 = std::sqrt(HBAR / (2.0 * m0 * w0_trap));
    const double sigv = HBAR / (2.0 * m0 * sig0);
    const double k_dia = std::sqrt(CHI_DIA / (MU_0 * RHO_D));

    auto dx_of_eta = [&](double eta, double t) {
        double w = k_dia * eta;
        return (2.0 * MU_NV / (m0 * k_dia * k_dia * eta)) * (std::cosh(w * t) - 1.0);
    };

    for (auto cfg : {std::pair<double,double>{200.0, 9.8920}, {1500.0, 11.9070}}) {
        double eta_inv = cfg.first, expected_gain = cfg.second;
        double w_inv = k_dia * eta_inv;
        double z_scale = 2.0 * (MU_NV * eta_inv / m0) / (w_inv * w_inv);
        double t_sp = std::acosh(1.0 + dx_target / z_scale) / w_inv;
        double y = w_inv * t_sp;
        double sig_t = std::hypot(sig0 * std::cosh(y), (sigv / w_inv) * std::sinh(y));
        require_near("N4 inverted-saddle stretched sigma_z [um] (leading-order invariant)", sig_t * 1e6, 34.618, 0.05);

        // R4 exact analytical & central finite-difference verification of d ln(Delta x) / d ln(eta)
        double gain_analytic = y / std::tanh(0.5 * y) - 1.0;
        double eps = 1e-6;
        double gain_fd = (std::log(dx_of_eta(eta_inv * (1.0 + eps), t_sp))
                        - std::log(dx_of_eta(eta_inv * (1.0 - eps), t_sp))) / (2.0 * eps);
        require_near("R4 correlated gain y*coth(y/2)-1 vs finite difference", gain_fd, gain_analytic, 1e-6);
        require_near("R4 correlated gain value", gain_analytic, expected_gain, 5e-3);
    }
}

} // namespace

int main(int argc, char** argv) {
    bool self_test_fail = (argc > 1 && std::strcmp(argv[1], "--self-test-fail") == 0);
    std::cout << "=====================================================================\n";
    std::cout << "  DYNAMIC-SPACE GRAVITY — STANDALONE CROSS-CHECK VERIFIER (A5/R1-R4)\n";
    std::cout << "=====================================================================\n";

    check_c3_spin2();
    check_i0_sine_gordon();
    check_i0_collins_and_a8();
    check_n3_r1_r3();
    check_i2_n4_r4_bmv();

    if (self_test_fail) {
        std::cout << "[Self-Test] Verifying nonzero exit on deliberate tolerance failure:\n";
        require_near("Intentional failure check", 1.0, 2.0, 1e-6);
    }

    std::cout << "---------------------------------------------------------------------\n";
    std::printf("SUMMARY: %d passed, %d failed\n", g_pass, g_fail);
    return (g_fail == 0) ? 0 : 1;
}
