// Phase H1 Numerical Suite (Open Problem O1 — Curved Spacetime Fusion of Exit 2 + Exit 3):
//   Curved-Spacetime Sorkin-Johnston (SJ) Vacuum, Spacetime Entanglement Entropy at EXACT Fixed Volume
//   (dV = 0, dN_sub = 0), and Coordinate-Free Benincasa-Dowker Curvature R_BD on 1+1D Poisson Causal Sets!
//
//   Geometry (EXACT constant-curvature, time- & space-symmetric global patches):
//     - Global 2D Anti-de Sitter (AdS_2, R = -2*H^2 < 0): Omega(x) = sec(H*x)
//     - Flat Minkowski (M_2, R = 0):                      Omega = 1
//     - Global 2D de Sitter (dS_2, R = +2*H^2 > 0):       Omega(tau) = sec(H*tau)
//   Exact closed-form physical 2-volume of diamond [-Delta, Delta]:
//     V(Delta, H) = -(4 / H^2) * ln(cos(H*Delta))  =>  Delta(V_0, H) = arccos(exp(-H^2 * V_0 / 4)) / H!
//   Every causal set is sprinkled strictly with physical curved volume density dV_g = Omega^2 du dv
//   at IDENTICAL V_big = 1.0 and IDENTICAL V_sub = 0.45 (enforcing exact dV = 0, dN_sub = 0!).
//
//   Tests (ALL observables computed PURELY from the coordinate-free causal matrix C_{xy}):
//     (H1-1) Smeared Benincasa-Dowker discrete Ricci scalar R_BD^(eps) (eps = 0.030, N = 1200, M = 60)
//     (H1-2) Longest-chain proper time T(R) at fixed V_sub: tests Gibbons-Solodukhin V_2(T) = (T^2/2)*(1 - R*T^2/48)!
//     (H1-3) Curved SJ vacuum & spacetime entanglement entropy S_SJ(R) (raw & covariantly truncated)
//            at EXACT fixed physical volume (N_big = 360, N_sub = 162, M = 48): directly measures
//            whether delta S_SJ(R)|_{dV=0} correlates with -R_BD * V_sub (Jacobson Entanglement Equilibrium)!
//
// Compile: g++ -O3 -std=c++17 sim/h1_curved_sj_bd.cpp -o sim/h1_curved_sj_bd
// Run:     ./sim/h1_curved_sj_bd

#include <cmath>
#include <cstdio>
#include <vector>
#include <random>
#include <algorithm>
#include <iostream>

constexpr double PI = 3.14159265358979323846;

struct Mat {
    int n;
    std::vector<double> a;
    Mat(int n_ = 0) : n(n_), a(n_ * n_, 0.0) {}
    inline double& operator()(int i, int j) { return a[i * n + j]; }
    inline double operator()(int i, int j) const { return a[i * n + j]; }
};

void eigen_sym_ql(Mat A, std::vector<double>& d, Mat& Z) {
    int n = A.n;
    d.assign(n, 0.0);
    std::vector<double> e(n, 0.0);
    Z = A;
    for (int i = n - 1; i >= 1; --i) {
        int l = i - 1;
        double h = 0.0, scale = 0.0;
        if (l > 0) {
            for (int k = 0; k <= l; ++k) scale += std::abs(Z(i, k));
            if (scale == 0.0) { e[i] = Z(i, l); }
            else {
                for (int k = 0; k <= l; ++k) { Z(i, k) /= scale; h += Z(i, k) * Z(i, k); }
                double f = Z(i, l);
                double g = (f >= 0.0) ? -std::sqrt(h) : std::sqrt(h);
                e[i] = scale * g;
                h -= f * g;
                Z(i, l) = f - g;
                f = 0.0;
                for (int j = 0; j <= l; ++j) {
                    Z(j, i) = Z(i, j) / h;
                    g = 0.0;
                    for (int k = 0; k <= j; ++k) g += Z(j, k) * Z(i, k);
                    for (int k = j + 1; k <= l; ++k) g += Z(k, j) * Z(i, k);
                    e[j] = g / h;
                    f += e[j] * Z(i, j);
                }
                double hh = f / (h + h);
                for (int j = 0; j <= l; ++j) {
                    f = Z(i, j);
                    e[j] = g = e[j] - hh * f;
                    for (int k = 0; k <= j; ++k) Z(j, k) -= (f * e[k] + g * Z(i, k));
                }
            }
        } else { e[i] = Z(i, l); }
        d[i] = h;
    }
    d[0] = 0.0; e[0] = 0.0;
    for (int i = 0; i < n; ++i) {
        int l = i;
        if (d[i] != 0.0) {
            for (int j = 0; j < l; ++j) {
                double g = 0.0;
                for (int k = 0; k < l; ++k) g += Z(i, k) * Z(k, j);
                for (int k = 0; k < l; ++k) Z(k, j) -= g * Z(k, i);
            }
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
            if (++iter > 80) break;
            double g = (d[l + 1] - d[l]) / (2.0 * e[l]);
            double r = std::hypot(g, 1.0);
            g = d[m] - d[l] + e[l] / (g + ((g >= 0.0) ? std::abs(r) : -std::abs(r)));
            double s = 1.0, c = 1.0, p = 0.0;
            for (int i = m - 1; i >= l; --i) {
                double f = s * e[i], b = c * e[i];
                e[i + 1] = r = std::hypot(f, g);
                if (r == 0.0) { d[i + 1] -= p; e[m] = 0.0; break; }
                s = f / r; c = g / r;
                g = d[i + 1] - p;
                r = (d[i] - g) * s + 2.0 * c * b;
                d[i + 1] = g + (p = s * r);
                g = c * r - b;
                for (int k = 0; k < n; ++k) {
                    f = Z(k, i + 1);
                    Z(k, i + 1) = s * Z(k, i) + c * f;
                    Z(k, i) = c * Z(k, i) - s * f;
                }
            }
            if (r == 0.0 && m > l) continue;
            d[l] -= p; e[l] = g; e[m] = 0.0;
        }
    }
}

double sorkin_spacetime_entropy(const Mat& R_sub, const Mat& D_sub, double lam_cut, int& n_kept) {
    int m = R_sub.n;
    if (m < 4) { n_kept = 0; return 0.0; }
    Mat DtD(m);
    for (int i = 0; i < m; ++i)
        for (int j = i; j < m; ++j) {
            double s = 0.0;
            for (int k = 0; k < m; ++k) s += D_sub(k, i) * D_sub(k, j);
            DtD(i, j) = DtD(j, i) = s;
        }
    std::vector<double> evD; Mat VD;
    eigen_sym_ql(DtD, evD, VD);

    std::vector<int> keep;
    double cut2 = lam_cut * lam_cut;
    for (int k = 0; k < m; ++k)
        if (evD[k] > std::max(1e-12, cut2)) keep.push_back(k);
    n_kept = static_cast<int>(keep.size());
    if (n_kept < 2) return 0.0;

    int p = n_kept;
    auto project = [&](const Mat& X) {
        std::vector<double> T(m * p, 0.0);
        for (int i = 0; i < m; ++i)
            for (int j = 0; j < p; ++j) {
                int kj = keep[j];
                double s = 0.0;
                for (int l = 0; l < m; ++l) s += X(i, l) * VD(l, kj);
                T[i * p + j] = s;
            }
        Mat Out(p);
        for (int i = 0; i < p; ++i) {
            int ki = keep[i];
            for (int j = 0; j < p; ++j) {
                double s = 0.0;
                for (int l = 0; l < m; ++l) s += VD(l, ki) * T[l * p + j];
                Out(i, j) = s;
            }
        }
        return Out;
    };
    Mat Rt = project(R_sub);
    Mat Dt = project(D_sub);

    std::vector<double> evR; Mat VR;
    eigen_sym_ql(Rt, evR, VR);
    Mat Rih(p);
    for (int i = 0; i < p; ++i)
        for (int j = i; j < p; ++j) {
            double s = 0.0;
            for (int k = 0; k < p; ++k)
                if (evR[k] > 1e-13) s += VR(i, k) * (1.0 / std::sqrt(evR[k])) * VR(j, k);
            Rih(i, j) = Rih(j, i) = s;
        }
    std::vector<double> tmp(p * p, 0.0);
    for (int i = 0; i < p; ++i)
        for (int k = 0; k < p; ++k) {
            double rik = Rih(i, k);
            for (int j = 0; j < p; ++j) tmp[i * p + j] += rik * Dt(k, j);
        }
    Mat B(p);
    for (int i = 0; i < p; ++i)
        for (int j = 0; j < p; ++j) {
            double s = 0.0;
            for (int k = 0; k < p; ++k) s += tmp[i * p + k] * Rih(k, j);
            B(i, j) = s;
        }
    Mat A(p);
    for (int i = 0; i < p; ++i)
        for (int j = i; j < p; ++j) {
            double s = 0.0;
            for (int k = 0; k < p; ++k) s += B(k, i) * B(k, j);
            A(i, j) = A(j, i) = s;
        }
    std::vector<double> evA; Mat VA;
    eigen_sym_ql(A, evA, VA);

    double S = 0.0;
    for (double mu : evA) {
        if (mu <= 1e-13) continue;
        double nu = 1.0 / std::sqrt(mu);
        if (nu <= 0.5 + 1e-11) continue;
        double vp = nu + 0.5, vm = nu - 0.5;
        S += 0.5 * (vp * std::log(vp) - vm * std::log(vm));
    }
    return S;
}

double diamond_L_for_volume(double V0, double H) {
    if (H < 1e-9) return 0.5 * std::sqrt(V0);
    double Delta = std::acos(std::exp(-0.25 * H * H * V0)) / H;
    return Delta / std::sqrt(2.0);
}

int longest_chain(const std::vector<double>& u, const std::vector<double>& v, const std::vector<int>& idx) {
    int m = static_cast<int>(idx.size());
    if (m == 0) return 0;
    std::vector<int> ord = idx;
    std::sort(ord.begin(), ord.end(), [&](int a, int b) { return u[a] < u[b]; });
    std::vector<int> dp(m, 1);
    int best = 1;
    for (int i = 0; i < m; ++i) {
        for (int j = 0; j < i; ++j) {
            if (u[ord[j]] < u[ord[i]] && v[ord[j]] < v[ord[i]]) {
                if (dp[j] + 1 > dp[i]) dp[i] = dp[j] + 1;
            }
        }
        if (dp[i] > best) best = dp[i];
    }
    return best;
}

int main() {
    std::cout << "=== PHASE H1 (O1): Curved-Spacetime SJ Entanglement & Benincasa-Dowker Curvature on Poisson Causal Sets ===\n";

    const double V_big = 1.0;
    const double V_sub = 0.45;
    std::mt19937_64 rng(2026112208ULL);
    std::uniform_real_distribution<double> u01(0.0, 1.0);

    // Sprinkle with EXACT physical volume measure dV_g = Omega^2 du dv.
    // If N_sub_fix > 0, enforces exact dV_sub = 0 (exactly N_sub_fix events in V_sub and N - N_sub_fix in V_big \ V_sub,
    // preserving exact uniform physical density rho = N / V_big with zero binomial N_sub noise!).
    auto sprinkle_curved = [&](int N, double V0, double Vsub, int N_sub_fix, int mode_sign, double H,
                               std::vector<double>& u, std::vector<double>& v, double& L_big, double& L_sub) {
        L_big = diamond_L_for_volume(V0, H);
        L_sub = diamond_L_for_volume(Vsub, H);
        double Delta = std::sqrt(2.0) * L_big;
        double w_max = (H < 1e-9 || mode_sign == 0) ? 1.0 : (1.0 / (std::cos(H * Delta) * std::cos(H * Delta)));
        u.clear(); v.clear(); u.reserve(N); v.reserve(N);

        auto draw_pt = [&](double& uu, double& vv) {
            while (true) {
                uu = (2.0 * u01(rng) - 1.0) * L_big;
                vv = (2.0 * u01(rng) - 1.0) * L_big;
                double coord = (mode_sign > 0) ? ((uu + vv) / std::sqrt(2.0)) : ((vv - uu) / std::sqrt(2.0));
                double c = (H < 1e-9 || mode_sign == 0) ? 1.0 : std::cos(H * coord);
                if (u01(rng) * w_max <= 1.0 / (c * c)) return;
            }
        };

        if (N_sub_fix <= 0) {
            for (int i = 0; i < N; ++i) {
                double uu, vv; draw_pt(uu, vv); u.push_back(uu); v.push_back(vv);
            }
        } else {
            int n_in = 0, n_out = 0, N_ext = N - N_sub_fix;
            while (n_in < N_sub_fix || n_out < N_ext) {
                double uu, vv; draw_pt(uu, vv);
                bool inside = (std::abs(uu) < L_sub && std::abs(vv) < L_sub);
                if (inside && n_in < N_sub_fix) { u.push_back(uu); v.push_back(vv); ++n_in; }
                else if (!inside && n_out < N_ext) { u.push_back(uu); v.push_back(vv); ++n_out; }
            }
        }
    };

    struct GeomCase { const char* name; int sign; double H; };
    std::vector<GeomCase> cases = {
        {"AdS_2 (H=1.50)", -1, 1.50},
        {"AdS_2 (H=1.20)", -1, 1.20},
        {"AdS_2 (H=0.80)", -1, 0.80},
        {"Flat M_2 (H=0)",  0, 0.00},
        {"dS_2  (H=0.80)", +1, 0.80},
        {"dS_2  (H=1.20)", +1, 1.20},
        {"dS_2  (H=1.50)", +1, 1.50},
    };

    // TEST H1-1 & H1-2: Benincasa-Dowker R_BD^(eps) (eps = 0.030, N = 1200, M = 60) & Longest-Chain Proper Time T(R)
    std::cout << "\n=== TEST H1-1 & H1-2: Coordinate-Free Benincasa-Dowker Curvature R_BD^(eps) & Proper Time T(R) ===\n";
    std::cout << "  (N = 1200 events, V_big = 1.0, V_sub = 0.45, M = 60 sprinklings; BD smearing eps = 0.030)\n";
    std::cout << "  Spacetime        R_exact   <R_BD^(eps)>  +/- SE    <L_max(V_sub)>  T_est/T_flat  Pred 1+R*V/48\n";

    const int N_bd = 1200;
    const double rho_bd = N_bd / V_big;
    const double eps_bd = 0.030;
    const int M_bd = 60;
    double Lmax_flat_ref = 0.0;
    struct BdSummary { double R_ex, R_bd, R_se, Lmax; };
    std::vector<BdSummary> bd_res;

    for (const auto& gc : cases) {
        double R_exact = gc.sign * 2.0 * gc.H * gc.H;
        double sum_R = 0.0, sum_R2 = 0.0, sum_Lmax = 0.0;

        for (int ens = 0; ens < M_bd; ++ens) {
            std::vector<double> u, v; double L_big = 0.0, L_sub = 0.0;
            sprinkle_curved(N_bd, V_big, V_sub, 0, gc.sign, gc.H, u, v, L_big, L_sub);

            std::vector<int> ord(N_bd);
            for (int i = 0; i < N_bd; ++i) ord[i] = i;
            std::sort(ord.begin(), ord.end(), [&](int a, int b) { return u[a] < u[b]; });
            std::vector<double> us(N_bd), vs(N_bd);
            for (int i = 0; i < N_bd; ++i) { us[i] = u[ord[i]]; vs[i] = v[ord[i]]; }

            double R_ens = 0.0; int n_probes = 0;
            for (int x = 0; x < N_bd; ++x) {
                if (us[x] < 0.20 * L_big || us[x] > 0.75 * L_big) continue;
                if (vs[x] < 0.20 * L_big || vs[x] > 0.75 * L_big) continue;
                std::vector<int> past;
                for (int y = 0; y < x; ++y)
                    if (vs[y] < vs[x]) past.push_back(y);
                int np = static_cast<int>(past.size());
                double sum_f2 = 0.0;
                for (int a = 0; a < np; ++a) {
                    double vy = vs[past[a]];
                    int n_int = 0;
                    for (int b = a + 1; b < np; ++b)
                        if (vs[past[b]] > vy) ++n_int;
                    if (n_int < 350) {
                        double p1 = std::pow(1.0 - eps_bd, n_int);
                        double ratio = eps_bd / (1.0 - eps_bd);
                        sum_f2 += p1 * (1.0 - 2.0 * ratio * n_int + 0.5 * ratio * ratio * n_int * (n_int - 1));
                    }
                }
                R_ens += 4.0 * eps_bd * rho_bd * (0.5 - eps_bd * sum_f2);
                ++n_probes;
            }
            if (n_probes > 0) R_ens /= n_probes;
            sum_R += R_ens; sum_R2 += R_ens * R_ens;

            std::vector<int> sub_idx;
            for (int i = 0; i < N_bd; ++i)
                if (std::abs(us[i]) < L_sub && std::abs(vs[i]) < L_sub) sub_idx.push_back(i);
            sum_Lmax += longest_chain(us, vs, sub_idx);
        }
        double mean_R = sum_R / M_bd;
        double se_R = std::sqrt(std::max(0.0, sum_R2 / M_bd - mean_R * mean_R) / M_bd);
        double mean_L = sum_Lmax / M_bd;
        if (gc.sign == 0) Lmax_flat_ref = mean_L;
        bd_res.push_back({R_exact, mean_R, se_R, mean_L});
    }
    for (size_t k = 0; k < cases.size(); ++k) {
        double pred_T = 1.0 + bd_res[k].R_ex * V_sub / 48.0;
        std::printf("  %-15s  %+6.3f     %+7.3f  +/- %5.3f      %6.2f         %.4f        %.4f\n",
                    cases[k].name, bd_res[k].R_ex, bd_res[k].R_bd, bd_res[k].R_se,
                    bd_res[k].Lmax, bd_res[k].Lmax / Lmax_flat_ref, pred_T);
    }

    // TEST H1-3: Curved-Spacetime SJ Vacuum & Spacetime Entanglement Entropy at EXACT Fixed Volume (dV = 0, N_sub = 162)!
    std::cout << "\n=== TEST H1-3: Curved-Spacetime SJ Entanglement Entropy at EXACT Fixed Physical Volume (N_sub = 162) ===\n";
    std::cout << "  (N_big = 360 in V_big = 1.0, N_sub = 162 fixed in V_sub = 0.45 -> EXACT dV = 0; M = 48 sprinklings!)\n";
    std::cout << "  Spacetime        R_exact   R*V_sub   <modes>   S_raw(NO cut)   S_SY(cut)   dS_SY vs Flat  +/- SE     dS_raw vs Flat\n";

    const int N_sj = 360;
    const int N_sub_fix = 162; // exact 0.45 * 360!
    const int M_sj = 48;
    const double alpha_uv = 0.12;
    std::vector<double> mean_Sraw(cases.size()), se_Sraw(cases.size()), mean_Ssy(cases.size()), se_Ssy(cases.size()), mean_nk(cases.size());

    for (size_t ci = 0; ci < cases.size(); ++ci) {
        const auto& gc = cases[ci];
        double s_raw = 0, s_raw2 = 0, s_sy = 0, s_sy2 = 0, s_nk = 0;

        for (int ens = 0; ens < M_sj; ++ens) {
            std::vector<double> u, v; double L_big = 0.0, L_sub = 0.0;
            sprinkle_curved(N_sj, V_big, V_sub, N_sub_fix, gc.sign, gc.H, u, v, L_big, L_sub);

            Mat Delta(N_sj);
            for (int i = 0; i < N_sj; ++i)
                for (int j = 0; j < N_sj; ++j)
                    if (u[i] < u[j] && v[i] < v[j]) { Delta(i, j) = +0.5; Delta(j, i) = -0.5; }

            Mat DtD(N_sj);
            for (int i = 0; i < N_sj; ++i)
                for (int j = i; j < N_sj; ++j) {
                    double s = 0.0;
                    for (int k = 0; k < N_sj; ++k) s += Delta(k, i) * Delta(k, j);
                    DtD(i, j) = DtD(j, i) = s;
                }
            std::vector<double> ev; Mat V;
            eigen_sym_ql(DtD, ev, V);
            Mat R_sj(N_sj);
            for (int i = 0; i < N_sj; ++i)
                for (int j = i; j < N_sj; ++j) {
                    double s = 0.0;
                    for (int k = 0; k < N_sj; ++k)
                        if (ev[k] > 1e-12) s += V(i, k) * std::sqrt(ev[k]) * V(j, k);
                    R_sj(i, j) = R_sj(j, i) = 0.5 * s;
                }

            std::vector<int> sub; sub.reserve(N_sub_fix);
            for (int i = 0; i < N_sj; ++i)
                if (std::abs(u[i]) < L_sub && std::abs(v[i]) < L_sub) sub.push_back(i);
            int m = static_cast<int>(sub.size());
            Mat R_sub(m), D_sub(m);
            for (int a = 0; a < m; ++a)
                for (int b = 0; b < m; ++b) {
                    R_sub(a, b) = R_sj(sub[a], sub[b]);
                    D_sub(a, b) = Delta(sub[a], sub[b]);
                }
            int nk_raw = 0, nk_cut = 0;
            double lam_cut = alpha_uv * std::sqrt(static_cast<double>(m));
            double sr = sorkin_spacetime_entropy(R_sub, D_sub, 0.0, nk_raw);
            double sc = sorkin_spacetime_entropy(R_sub, D_sub, lam_cut, nk_cut);
            s_raw += sr; s_raw2 += sr * sr;
            s_sy  += sc; s_sy2  += sc * sc;
            s_nk  += nk_cut;
        }
        mean_Sraw[ci] = s_raw / M_sj;
        se_Sraw[ci]   = std::sqrt(std::max(0.0, s_raw2 / M_sj - mean_Sraw[ci] * mean_Sraw[ci]) / M_sj);
        mean_Ssy[ci]  = s_sy / M_sj;
        se_Ssy[ci]    = std::sqrt(std::max(0.0, s_sy2 / M_sj - mean_Ssy[ci] * mean_Ssy[ci]) / M_sj);
        mean_nk[ci]   = s_nk / M_sj;
    }

    double S_flat = mean_Ssy[3], S_raw_flat = mean_Sraw[3];
    double sx=0, sy=0, sxx=0, sxy=0, syr=0, sxyr=0;
    for (size_t ci = 0; ci < cases.size(); ++ci) {
        double R_ex = cases[ci].sign * 2.0 * cases[ci].H * cases[ci].H;
        double RV = R_ex * V_sub;
        double dS_meas = mean_Ssy[ci] - S_flat;
        double se_diff = (ci == 3) ? 0.0 : std::hypot(se_Ssy[ci], se_Ssy[3]);
        double dSr = mean_Sraw[ci] - S_raw_flat;
        std::printf("  %-15s  %+6.3f    %+6.3f    %5.1f       %7.4f       %7.4f      %+7.4f    +/- %.4f     %+7.4f\n",
                    cases[ci].name, R_ex, RV, mean_nk[ci], mean_Sraw[ci], mean_Ssy[ci], dS_meas, se_diff, dSr);
        sx += RV; sy += mean_Ssy[ci]; sxx += RV * RV; sxy += RV * mean_Ssy[ci];
        syr += mean_Sraw[ci]; sxyr += RV * mean_Sraw[ci];
    }
    int n_c = static_cast<int>(cases.size());
    double slope_sy  = (n_c * sxy  - sx * sy)  / (n_c * sxx - sx * sx);
    double slope_raw = (n_c * sxyr - sx * syr) / (n_c * sxx - sx * sx);

    auto pearson = [&](const std::vector<double>& X, const std::vector<double>& Y) {
        double mx=0, my=0;
        for (int i=0;i<n_c;++i) { mx += X[i]; my += Y[i]; }
        mx /= n_c; my /= n_c;
        double cxy=0, cxx=0, cyy=0;
        for (int i=0;i<n_c;++i) { cxy += (X[i]-mx)*(Y[i]-my); cxx += (X[i]-mx)*(X[i]-mx); cyy += (Y[i]-my)*(Y[i]-my); }
        return cxy / std::sqrt(std::max(1e-18, cxx * cyy));
    };
    std::vector<double> R_ex_vec(n_c), R_bd_vec(n_c);
    for (int i=0;i<n_c;++i) { R_ex_vec[i] = bd_res[i].R_ex; R_bd_vec[i] = bd_res[i].R_bd; }
    std::printf("\n  1. Benincasa-Dowker R_BD^(eps) vs R_exact Pearson correlation: r = %+.4f\n", pearson(R_ex_vec, R_bd_vec));
    std::printf("  2. Truncated S_SY slope dS_SY / d(R*V_sub) = %+.4f  (Pearson vs R_exact: r = %+.4f | vs R_BD: r = %+.4f)\n",
                slope_sy, pearson(R_ex_vec, mean_Ssy), pearson(R_bd_vec, mean_Ssy));
    std::printf("  3. Untruncated S_raw slope dS_raw / d(R*V_sub) = %+.4f  (Pearson vs R_exact: r = %+.4f | vs R_BD: r = %+.4f)\n\n",
                slope_raw, pearson(R_ex_vec, mean_Sraw), pearson(R_bd_vec, mean_Sraw));
    return 0;
}
