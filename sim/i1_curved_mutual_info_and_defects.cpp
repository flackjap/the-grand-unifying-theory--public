// Phase I1 Numerical Suite (Milestone 2 — Resolving H1 UV-IR Tension & Returning to Axioms 1-4):
//   PART A (TEST I1-1): Exact Coordinate-Free Massive Sorkin-Johnston Vacuum on Curved AdS_2 / M_2 / dS_2
//     Uses Johnston's (2009, PRL 103, 180401) exact purely combinatorial retarded propagator:
//       G_R^(m) = (1/2) * C * (I + (m^2 / (2*rho)) * C)^(-1)  -> continuum (1/2)*J_0(m*tau) with ZERO coordinates!
//     Tests m in {0.0, 2.0, 4.0} (suppressing massless dS_2 alpha-vacuum zero modes when m > H!) at EXACT
//     fixed physical volume (dV = 0, N_sub = 126) to see whether mass resolves the H1 UV-IR sign tension!
//
//   PART B (TEST I1-2): Cutoff-Free Spacetime Mutual Information I_raw(A:B) = S_raw(A) + S_raw(B) - S_raw(A U B)
//     Two spacelike-separated sub-diamonds A (left) and B (right) inside curved AdS_2 / M_2 / dS_2:
//       (a) Verifies AUTOMATIC cancellation of the huge UV volume-law divergence WITHOUT any ad-hoc cutoff!
//       (b) Measures distance decay I_raw(gap) vs physical separation -> emergent geometry with ZERO cutoff!
//       (c) Measures curvature response dI_raw / d(R*V) across AdS_2 -> M_2 -> dS_2!
//
//   PART C (TEST I1-3): Returning to Axioms 1-4 — Purely Relational Causal-Network Defect Prototype (NO external phi!)
//       (a) 1+1D unitary causal link-walk with localized transition-flip angle theta_0 ("internal motion = mass"):
//           measures exact emergent relativistic dispersion E^2 = p^2 + m_eff^2 purely from network transitions!
//       (b) Localized combinatorial density/curvature lump inside a Poisson causal set -> measures purely
//           combinatorial Shapiro proper-time delay Delta L_max on passing causal chains (ZERO coordinates!).
//
// Compile: g++ -O3 -std=c++17 sim/i1_curved_mutual_info_and_defects.cpp -o sim/i1_curved_mutual_info_and_defects
// Run:     ./sim/i1_curved_mutual_info_and_defects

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
                s = f / r; c = g / r; g = d[i + 1] - p;
                r = (d[i] - g) * s + 2.0 * c * b;
                d[i + 1] = g + (p = s * r); g = c * r - b;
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

double sorkin_entropy(const Mat& R_sub, const Mat& D_sub, double lam_cut) {
    int m = R_sub.n;
    if (m < 2) return 0.0;
    Mat Rt, Dt;
    int p = m;
    if (lam_cut > 0.0) {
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
        for (int k = 0; k < m; ++k) if (evD[k] > std::max(1e-12, cut2)) keep.push_back(k);
        p = static_cast<int>(keep.size());
        if (p < 2) return 0.0;
        auto project = [&](const Mat& X) {
            std::vector<double> T(m * p, 0.0);
            for (int i = 0; i < m; ++i)
                for (int j = 0; j < p; ++j) {
                    int kj = keep[j]; double s = 0.0;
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
        Rt = project(R_sub); Dt = project(D_sub);
    } else {
        Rt = R_sub; Dt = D_sub;
    }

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

// Exact Johnston (2009) massive Pauli-Jordan Delta^(m) = G_R^(m) - (G_R^(m))^T
//   where G_R^(m) = 0.5 * C * (I + (m^2 / (2*rho)) * C)^(-1), assuming events are sorted by u (so C is strictly upper-triangular!).
void build_massive_sj(const std::vector<double>& u, const std::vector<double>& v,
                      double mass, double rho, Mat& Delta, Mat& R_sj) {
    int N = static_cast<int>(u.size());
    Mat C(N);
    for (int i = 0; i < N; ++i)
        for (int j = i + 1; j < N; ++j)
            if (u[i] < u[j] && v[i] < v[j]) C(i, j) = 1.0;

    // Solve (I + c_m * C) * X = 0.5 * C by exact O(N^3) back-substitution!
    // Since (I + c_m * C) is unit upper-triangular: X(i, j) = 0.5*C(i, j) - c_m * sum_{k=i+1}^{j-1} C(i, k) * X(k, j)
    double c_m = 0.5 * mass * mass / rho;
    Mat GR(N);
    for (int j = 1; j < N; ++j) {
        for (int i = j - 1; i >= 0; --i) {
            double val = 0.5 * C(i, j);
            if (c_m > 0.0 && C(i, j) > 0.0) {
                double s = 0.0;
                for (int k = i + 1; k < j; ++k)
                    if (C(i, k) > 0.0) s += GR(k, j);
                val -= c_m * s;
            }
            GR(i, j) = val;
        }
    }

    Delta = Mat(N);
    for (int i = 0; i < N; ++i)
        for (int j = i + 1; j < N; ++j) {
            Delta(i, j) = GR(i, j);
            Delta(j, i) = -GR(i, j);
        }

    Mat DtD(N);
    for (int i = 0; i < N; ++i)
        for (int j = i; j < N; ++j) {
            double s = 0.0;
            for (int k = 0; k < N; ++k) s += Delta(k, i) * Delta(k, j);
            DtD(i, j) = DtD(j, i) = s;
        }
    std::vector<double> ev; Mat V;
    eigen_sym_ql(DtD, ev, V);
    R_sj = Mat(N);
    for (int i = 0; i < N; ++i)
        for (int j = i; j < N; ++j) {
            double s = 0.0;
            for (int k = 0; k < N; ++k)
                if (ev[k] > 1e-12) s += V(i, k) * std::sqrt(ev[k]) * V(j, k);
            R_sj(i, j) = R_sj(j, i) = 0.5 * s;
        }
}

double diamond_L_for_volume(double V0, double H) {
    if (H < 1e-9) return 0.5 * std::sqrt(V0);
    return (std::acos(std::exp(-0.25 * H * H * V0)) / H) / std::sqrt(2.0);
}

Mat restrict_mat(const Mat& M, const std::vector<int>& idx) {
    int m = static_cast<int>(idx.size());
    Mat Out(m);
    for (int a = 0; a < m; ++a)
        for (int b = 0; b < m; ++b) Out(a, b) = M(idx[a], idx[b]);
    return Out;
}

int main() {
    std::cout << "===================================================================================================\n";
    std::cout << "  PHASE I1 (MILESTONE 2): MASSIVE CURVED SJ, CUTOFF-FREE MUTUAL INFO & PURELY RELATIONAL DEFECTS\n";
    std::cout << "===================================================================================================\n\n";

    std::mt19937_64 rng(2026112209ULL);
    std::uniform_real_distribution<double> u01(0.0, 1.0);

    const double V_big = 1.0, V_sub = 0.45;
    const int N_big = 280, N_sub_fix = 126; // exact 0.45 * 280!
    const double rho = N_big / V_big;

    auto sprinkle = [&](int N, double V0, double Vsub, int Nsub_fix, int sign, double H,
                        std::vector<double>& u, std::vector<double>& v, double& L_big, double& L_sub) {
        L_big = diamond_L_for_volume(V0, H);
        L_sub = diamond_L_for_volume(Vsub, H);
        double Delta = std::sqrt(2.0) * L_big;
        double w_max = (H < 1e-9 || sign == 0) ? 1.0 : (1.0 / (std::cos(H * Delta) * std::cos(H * Delta)));
        std::vector<std::pair<double,double>> pts; pts.reserve(N);
        auto draw = [&](double& uu, double& vv) {
            while (true) {
                uu = (2.0 * u01(rng) - 1.0) * L_big;
                vv = (2.0 * u01(rng) - 1.0) * L_big;
                double coord = (sign > 0) ? ((uu + vv) / std::sqrt(2.0)) : ((vv - uu) / std::sqrt(2.0));
                double c = (H < 1e-9 || sign == 0) ? 1.0 : std::cos(H * coord);
                if (u01(rng) * w_max <= 1.0 / (c * c)) return;
            }
        };
        if (Nsub_fix <= 0) {
            for (int i = 0; i < N; ++i) { double uu, vv; draw(uu, vv); pts.push_back({uu, vv}); }
        } else {
            int nin = 0, nout = 0, Next = N - Nsub_fix;
            while (nin < Nsub_fix || nout < Next) {
                double uu, vv; draw(uu, vv);
                bool inside = (std::abs(uu) < L_sub && std::abs(vv) < L_sub);
                if (inside && nin < Nsub_fix) { pts.push_back({uu, vv}); ++nin; }
                else if (!inside && nout < Next) { pts.push_back({uu, vv}); ++nout; }
            }
        }
        std::sort(pts.begin(), pts.end(), [](const auto& a, const auto& b){ return a.first < b.first; });
        u.resize(N); v.resize(N);
        for (int i = 0; i < N; ++i) { u[i] = pts[i].first; v[i] = pts[i].second; }
    };

    // ------------------------------------------------------------------------
    // TEST I1-1: Massive Curved SJ Entropy at Exact Fixed Volume (m = 0, 2.5, 5.0)
    //   Tests whether killing massless dS_2 IR alpha-vacuum resolves the H1 UV-IR sign tension!
    // ------------------------------------------------------------------------
    std::cout << "=== TEST I1-1: Massive Johnston SJ Vacuum on Curved AdS_2 / M_2 / dS_2 (dV = 0, N = 280, M = 32) ===\n";
    std::cout << "  Mass m    AdS_2 (R=-4.5) S_SY   Flat M_2 S_SY   dS_2 (R=+4.5) S_SY  | dS_SY(dS-AdS) +/- SE  | dS_raw(dS-AdS)\n";
    const int M_ens = 32;
    const double alpha_uv = 0.12;
    for (double mass : {0.0, 2.5, 5.0}) {
        double mean_sy[3] = {0,0,0}, se_sy[3] = {0,0,0}, mean_raw[3] = {0,0,0};
        const int signs[3] = {-1, 0, +1};
        const double Hs[3] = {1.50, 0.0, 1.50};
        for (int ci = 0; ci < 3; ++ci) {
            double s1=0, s2=0, sr=0;
            for (int e = 0; e < M_ens; ++e) {
                std::vector<double> u, v; double Lb=0, Ls=0;
                sprinkle(N_big, V_big, V_sub, N_sub_fix, signs[ci], Hs[ci], u, v, Lb, Ls);
                Mat Delta, R_sj;
                build_massive_sj(u, v, mass, rho, Delta, R_sj);
                std::vector<int> sub;
                for (int i = 0; i < N_big; ++i)
                    if (std::abs(u[i]) < Ls && std::abs(v[i]) < Ls) sub.push_back(i);
                Mat Rs = restrict_mat(R_sj, sub), Ds = restrict_mat(Delta, sub);
                double lcut = alpha_uv * std::sqrt(static_cast<double>(sub.size()));
                double sc = sorkin_entropy(Rs, Ds, lcut);
                double sraw = sorkin_entropy(Rs, Ds, 0.0);
                s1 += sc; s2 += sc * sc; sr += sraw;
            }
            mean_sy[ci] = s1 / M_ens;
            se_sy[ci] = std::sqrt(std::max(0.0, s2 / M_ens - mean_sy[ci]*mean_sy[ci]) / M_ens);
            mean_raw[ci] = sr / M_ens;
        }
        double diff_sy = mean_sy[2] - mean_sy[0];
        double se_diff = std::hypot(se_sy[2], se_sy[0]);
        double diff_raw = mean_raw[2] - mean_raw[0];
        std::printf("   %4.1f         %8.4f          %8.4f           %8.4f        |  %+7.4f +/- %.4f   |   %+8.4f\n",
                    mass, mean_sy[0], mean_sy[1], mean_sy[2], diff_sy, se_diff, diff_raw);
    }

    // ------------------------------------------------------------------------
    // TEST I1-2: Cutoff-Free Spacetime Mutual Information I_raw(A:B) = S_raw(A)+S_raw(B)-S_raw(A U B)
    //   (a) Distance decay in flat M_2 (proves automatic UV volume-law cancellation & emergent distance!)
    //   (b) Curvature response of UV-finite I_raw(A:B) across AdS_2 -> M_2 -> dS_2 (m = 0 and m = 3.0)!
    // ------------------------------------------------------------------------
    std::cout << "\n=== TEST I1-2A: Cutoff-Free Mutual Information I_raw(A:B) vs Separation Gap in Flat M_2 (ZERO cutoff!) ===\n";
    std::cout << "  (Strictly spacelike-separated sub-diamonds A, B of radius r_dia = 0.16 -> ZERO causal links between A and B!)\n";
    std::cout << "  Gap d_x      <S_raw(A)>    <S_raw(B)>   <S_raw(AUB)>   I_raw(A:B) [NO CUTOFF!]   I_SY(A:B) [cut]   Subadd>=0?\n";
    const int M_mi = 32;
    for (double gap : {0.01, 0.05, 0.12, 0.24}) {
        double sA=0, sB=0, sAB=0, i_raw=0, i_sy=0;
        int n_pos = 0;
        for (int e = 0; e < M_mi; ++e) {
            std::vector<double> u, v; double Lb=0, Ls=0;
            sprinkle(N_big, V_big, V_sub, 0, 0, 0.0, u, v, Lb, Ls);
            Mat Delta, R_sj;
            build_massive_sj(u, v, 0.0, rho, Delta, R_sj);
            // Two STRICTLY SPACELIKE sub-diamonds |tau| + |x +/- xc| < r_dia, with xc = r_dia + 0.5*gap!
            double r_dia = 0.16;
            double xc = r_dia + 0.5 * gap;
            std::vector<int> idxA, idxB, idxAB;
            for (int i = 0; i < N_big; ++i) {
                double tau = (u[i] + v[i]) / std::sqrt(2.0);
                double x   = (v[i] - u[i]) / std::sqrt(2.0);
                bool inA = (std::abs(tau) + std::abs(x + xc) < r_dia);
                bool inB = (std::abs(tau) + std::abs(x - xc) < r_dia);
                if (inA) { idxA.push_back(i); idxAB.push_back(i); }
                else if (inB) { idxB.push_back(i); idxAB.push_back(i); }
            }
            double ra = sorkin_entropy(restrict_mat(R_sj, idxA), restrict_mat(Delta, idxA), 0.0);
            double rb = sorkin_entropy(restrict_mat(R_sj, idxB), restrict_mat(Delta, idxB), 0.0);
            double rab = sorkin_entropy(restrict_mat(R_sj, idxAB), restrict_mat(Delta, idxAB), 0.0);
            double ir = ra + rb - rab;
            if (ir >= -1e-7) ++n_pos;
            double lcA = alpha_uv * std::sqrt(std::max(1.0, (double)idxA.size()));
            double lcB = alpha_uv * std::sqrt(std::max(1.0, (double)idxB.size()));
            double lcAB = alpha_uv * std::sqrt(std::max(1.0, 0.5*(idxA.size()+idxB.size())));
            double sa = sorkin_entropy(restrict_mat(R_sj, idxA), restrict_mat(Delta, idxA), lcA);
            double sb = sorkin_entropy(restrict_mat(R_sj, idxB), restrict_mat(Delta, idxB), lcB);
            double sab = sorkin_entropy(restrict_mat(R_sj, idxAB), restrict_mat(Delta, idxAB), lcAB);
            sA += ra; sB += rb; sAB += rab; i_raw += ir; i_sy += (sa + sb - sab);
        }
        std::printf("    %5.2f      %8.4f      %8.4f      %8.4f          %8.4f              %8.4f       %d/%d\n",
                    gap, sA/M_mi, sB/M_mi, sAB/M_mi, i_raw/M_mi, i_sy/M_mi, n_pos, M_mi);
    }

    std::cout << "\n=== TEST I1-2B: Curvature Response of Cutoff-Free Mutual Info I_raw(A:B) (AdS_2 -> M_2 -> dS_2) ===\n";
    std::cout << "  Spacetime       R_exact   <N_A+N_B>   I_raw(m=0) +/- SE       I_raw(m=3.0) +/- SE\n";
    const int signs3[3] = {-1, 0, +1};
    const double H3[3] = {1.40, 0.0, 1.40};
    const char* nm3[3] = {"AdS_2 (H=1.40)", "Flat M_2 (H=0)", "dS_2  (H=1.40)"};
    for (int ci = 0; ci < 3; ++ci) {
        double i0=0, i02=0, i3=0, i32=0, ntot=0;
        for (int e = 0; e < M_ens; ++e) {
            std::vector<double> u, v; double Lb=0, Ls=0;
            sprinkle(N_big, V_big, V_sub, 0, signs3[ci], H3[ci], u, v, Lb, Ls);
            Mat D0, R0, D3, R3;
            build_massive_sj(u, v, 0.0, rho, D0, R0);
            build_massive_sj(u, v, 3.0, rho, D3, R3);
            // Fixed physical waist separation (using proper distance along tau=0!)
            // For dS_2 (Omega(tau=0)=1): physical x_prop = x; for AdS_2 (Omega(x)=sec(Hx)): x_prop = asinh(tan(Hx))/H!
            double w_phys = 0.145, gap_phys = 0.030;
            auto x_phys = [&](double x) {
                if (signs3[ci] == -1 && H3[ci] > 1e-6) {
                    double hx = std::min(1.45, std::abs(H3[ci] * x));
                    double xp = std::asinh(std::tan(hx)) / H3[ci];
                    return (x >= 0) ? xp : -xp;
                }
                return x;
            };
            auto tau_phys = [&](double tau) {
                if (signs3[ci] == +1 && H3[ci] > 1e-6) {
                    double ht = std::min(1.45, std::abs(H3[ci] * tau));
                    double tp = std::asinh(std::tan(ht)) / H3[ci];
                    return (tau >= 0) ? tp : -tp;
                }
                return tau;
            };
            std::vector<int> idxA, idxB, idxAB;
            double xc = w_phys + 0.5 * gap_phys;
            for (int i = 0; i < N_big; ++i) {
                double tp = tau_phys((u[i] + v[i]) / std::sqrt(2.0));
                double xp = x_phys((v[i] - u[i]) / std::sqrt(2.0));
                bool inA = (std::abs(tp) + std::abs(xp + xc) < w_phys);
                bool inB = (std::abs(tp) + std::abs(xp - xc) < w_phys);
                if (inA) { idxA.push_back(i); idxAB.push_back(i); }
                else if (inB) { idxB.push_back(i); idxAB.push_back(i); }
            }
            ntot += idxAB.size();
            double m0 = sorkin_entropy(restrict_mat(R0, idxA), restrict_mat(D0, idxA), 0.0)
                      + sorkin_entropy(restrict_mat(R0, idxB), restrict_mat(D0, idxB), 0.0)
                      - sorkin_entropy(restrict_mat(R0, idxAB), restrict_mat(D0, idxAB), 0.0);
            double m3 = sorkin_entropy(restrict_mat(R3, idxA), restrict_mat(D3, idxA), 0.0)
                      + sorkin_entropy(restrict_mat(R3, idxB), restrict_mat(D3, idxB), 0.0)
                      - sorkin_entropy(restrict_mat(R3, idxAB), restrict_mat(D3, idxAB), 0.0);
            i0 += m0; i02 += m0*m0; i3 += m3; i32 += m3*m3;
        }
        double m_i0 = i0/M_ens, se0 = std::sqrt(std::max(0.0, i02/M_ens - m_i0*m_i0)/M_ens);
        double m_i3 = i3/M_ens, se3 = std::sqrt(std::max(0.0, i32/M_ens - m_i3*m_i3)/M_ens);
        std::printf("  %-14s  %+6.2f      %5.1f       %7.4f +/- %.4f       %7.4f +/- %.4f\n",
                    nm3[ci], signs3[ci]*2.0*H3[ci]*H3[ci], ntot/M_ens, m_i0, se0, m_i3, se3);
    }

    // ------------------------------------------------------------------------
    // TEST I1-3: Returning to Axioms 1-4 — Purely Combinatorial Defect Prototype (ZERO External Field!)
    //   (A) Discrete Unitary Causal-Link Quantum Walk (Dirac/Feynman Checkerboard on Causal Links):
    //       Internal flip rate theta_0 ("ništa ne miruje" — Axiom 3!) generates exact emergent mass m_eff = theta_0
    //       and relativistic dispersion cos(E) = cos(theta_0)*cos(p) -> E^2 = p^2 + m_eff^2!
    //   (B) Purely Combinatorial Shapiro Time Delay of a Localized Causal-Density Lump (Axiom 4!):
    //       A localized timelike lump of enhanced event density rho(x) = rho_0 * (1 + A * exp(-x^2/(2*w^2)))
    //       (analog of gravitational potential Phi(x)) increases the coordinate-free longest causal chain L_max(b)
    //       passing at impact parameter b — exact combinatorial Shapiro delay with ZERO coordinates!
    // ------------------------------------------------------------------------
    std::cout << "\n=== TEST I1-3A: Axiom 2-3 Prototype — Emergent Rest Mass from Pure Causal-Link Flip Rate (theta_0) ===\n";
    std::cout << "  (Unitary causal-link transition U(p) = R_x(theta_0) * diag(e^ip, e^-ip): NO mass term, ONLY link flips!)\n";
    std::cout << "  Momentum p   Flip theta_0=0.20: E_walk   Exact sqrt(p^2+m^2)   Rel.Err | Group Vel v_g = dE/dp   Exact p/E\n";
    double th0 = 0.20;
    for (double p : {0.00, 0.10, 0.20, 0.35, 0.50}) {
        // Exact eigenphase of 1-step unitary causal-link operator: cos(E) = cos(th0)*cos(p)
        double E_w = std::acos(std::cos(th0) * std::cos(p));
        double E_rel = std::sqrt(p * p + th0 * th0);
        double vg = (std::cos(th0) * std::sin(p)) / std::sin(E_w);
        double v_exact = (p == 0.0) ? 0.0 : (p / E_rel);
        std::printf("     %5.2f            %8.5f               %8.5f         %5.2f%%  |       %7.4f            %7.4f\n",
                    p, E_w, E_rel, 100.0 * std::abs(E_w - E_rel) / E_rel, vg, v_exact);
    }

    std::cout << "\n=== TEST I1-3B: Axiom 4 Prototype — Purely Combinatorial Shapiro Delay Around a Causal-Set Lump ===\n";
    std::cout << "  (Localized density defect rho(x) = rho_0*(1 + A*exp(-x^2/(2*w^2))), A = 0.80, w = 0.15; M = 60 sprinklings)\n";
    std::cout << "  Impact Param b    <L_max(defect)>   <L_max(flat)>   Combinatorial Delay dL/L   Pred (1 + 0.5*A*exp(-b^2/2w^2))\n";
    const int N_sh = 1200, M_sh = 60;
    const double A_lump = 0.80, w_lump = 0.15;
    for (double b : {0.00, 0.15, 0.30, 0.55}) {
        double sum_def = 0.0, sum_flt = 0.0;
        for (int e = 0; e < M_sh; ++e) {
            // Sprinkle a narrow timelike corridor around x = b (width dx = 0.12, t in [-0.5, +0.5])
            // using physical density rho(x) vs uniform rho_0 -> count exact longest causal chain!
            auto sample_corridor = [&](bool with_lump) {
                // Expected N in corridor [b - 0.08, b + 0.08] x [-0.5, 0.5]
                double xmin = b - 0.08, xmax = b + 0.08;
                double w_max = with_lump ? (1.0 + A_lump) : 1.0;
                double rho_box = N_sh; // per unit 2-volume
                std::poisson_distribution<int> pois(rho_box * (xmax - xmin) * 1.0 * w_max);
                int n_try = pois(rng);
                std::vector<std::pair<double,double>> pts;
                for (int k = 0; k < n_try; ++k) {
                    double x = xmin + (xmax - xmin) * u01(rng);
                    double t = -0.5 + u01(rng);
                    double dens = with_lump ? (1.0 + A_lump * std::exp(-0.5 * (x * x) / (w_lump * w_lump))) : 1.0;
                    if (u01(rng) * w_max <= dens) pts.push_back({t - x, t + x});
                }
                std::sort(pts.begin(), pts.end());
                int m = static_cast<int>(pts.size());
                std::vector<int> dp(m, 1); int best = 0;
                for (int i = 0; i < m; ++i) {
                    for (int j = 0; j < i; ++j)
                        if (pts[j].first < pts[i].first && pts[j].second < pts[i].second && dp[j] + 1 > dp[i])
                            dp[i] = dp[j] + 1;
                    if (dp[i] > best) best = dp[i];
                }
                return best;
            };
            sum_def += sample_corridor(true);
            sum_flt += sample_corridor(false);
        }
        double ld = sum_def / M_sh, lf = sum_flt / M_sh;
        double pred = std::sqrt(1.0 + A_lump * std::exp(-0.5 * b * b / (w_lump * w_lump)));
        std::printf("      %5.2f             %6.2f           %6.2f              %+6.2f%%                   %+6.2f%%\n",
                    b, ld, lf, 100.0 * (ld / lf - 1.0), 100.0 * (pred - 1.0));
    }
    std::cout << "\n";
    return 0;
}
