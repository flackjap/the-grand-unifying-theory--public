// Reproducible 114-Realization N3 Sweep: Cutoff-Free I_raw(A:B), Matched I_SY(A:B),
// Mismatched-Cutoff Negative Control, and Full Quantum-State Positivity Diagnostics (Audit R1 & R3)
//
// Parameters (fixed physical geometry in flat M_2):
//   V_big = 1.0 (u, v in [-0.5, 0.5]^2), r_dia = 0.16, V_dia = 2 * r_dia^2 = 0.0512, gap = 0.05, alpha_uv = 0.12
//   Ensemble grid: N in {140, 220, 320, 440, 560} with M in {32, 32, 24, 16, 10} (total = 114 realizations)
//   Deterministic PRNG: std::mt19937_64 initialized with seed 2026112301ULL
//
// Outputs:
//   data/antigravity/n3_mutual_info_sweep_114.csv      (per-realization raw dataset)
//   data/antigravity/n3_mutual_info_sweep_summary.json (per-N aggregate statistics & R3 checks)
//
// Compile: g++ -O3 -std=c++17 sim/n3_mutual_info_sweep.cpp -o sim/n3_mutual_info_sweep
// Run:     ./sim/n3_mutual_info_sweep

#include <cmath>
#include <complex>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <random>
#include <string>
#include <vector>
#include <algorithm>

struct Mat {
    int n;
    std::vector<double> a;
    Mat(int n_ = 0) : n(n_), a(n_ * n_, 0.0) {}
    inline double& operator()(int i, int j) { return a[i * n + j]; }
    inline double operator()(int i, int j) const { return a[i * n + j]; }
};

// Tracks worst-case eigensolver diagnostics across ALL symmetric diagonalizations (Audit B1)
double g_max_eig_rel_res = 0.0;
double g_max_eig_ortho_err = 0.0;
long long g_eig_calls = 0;

void verify_eigensystem(const Mat& A, const std::vector<double>& d, const Mat& V) {
    int n = A.n;
    if (n == 0) return;
    ++g_eig_calls;
    for (double ev : d) {
        if (!std::isfinite(ev)) {
            std::cerr << "FATAL: Non-finite eigenvalue in eigen_sym_ql (n=" << n << ")\n";
            std::exit(2);
        }
    }
    double normA2 = 0.0, res2 = 0.0, ortho2 = 0.0;
    for (int i = 0; i < n; ++i)
        for (int j = 0; j < n; ++j) normA2 += A(i, j) * A(i, j);
    double denomA = std::max(1.0, std::sqrt(normA2));
    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < n; ++j) {
            double av = 0.0, vtv = 0.0;
            for (int k = 0; k < n; ++k) {
                av += A(i, k) * V(k, j);
                vtv += V(k, i) * V(k, j);
            }
            double r = av - V(i, j) * d[j];
            res2 += r * r;
            double o = vtv - ((i == j) ? 1.0 : 0.0);
            ortho2 += o * o;
        }
    }
    double rel_res = std::sqrt(res2) / denomA;
    double ortho_err = std::sqrt(ortho2) / std::max(1.0, std::sqrt(static_cast<double>(n)));
    g_max_eig_rel_res = std::max(g_max_eig_rel_res, rel_res);
    g_max_eig_ortho_err = std::max(g_max_eig_ortho_err, ortho_err);
    if (!std::isfinite(rel_res) || !std::isfinite(ortho_err) || rel_res >= 1e-11 || ortho_err >= 1e-11) {
        std::cerr << "FATAL: Eigensystem verification failed (n=" << n
                  << ", rel_res=" << rel_res << ", ortho_err=" << ortho_err << ")\n";
        std::exit(2);
    }
}

void eigen_sym_ql(Mat A, std::vector<double>& d, Mat& Z) {
    int n = A.n;
    d.assign(n, 0.0);
    std::vector<double> e(n, 0.0);
    Z = A;
    if (n == 0) return;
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
            if (++iter > 200) {
                std::cerr << "FATAL: eigen_sym_ql failed to converge within 200 iterations (n="
                          << n << ", l=" << l << ")\n";
                std::exit(2);
            }
            double g = (d[l + 1] - d[l]) / (2.0 * e[l]);
            double r = std::hypot(g, 1.0);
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
    verify_eigensystem(A, d, Z);
}

// Compute exact minimum eigenvalue of Hermitian matrix W = R + (i/2) * Delta
// via its exact 2m x 2m real symmetric block representation [[R, -0.5*Delta], [0.5*Delta, R]]
// (every eigenvalue of W appears with multiplicity 2 in the 2m x 2m real symmetric block matrix).
double hermitian_w_min_eig(const Mat& R, const Mat& Delta) {
    int m = R.n;
    if (m == 0) return 0.0;
    Mat H(2 * m);
    for (int i = 0; i < m; ++i) {
        for (int j = 0; j < m; ++j) {
            H(i, j) = R(i, j);
            H(i + m, j + m) = R(i, j);
            H(i, j + m) = -0.5 * Delta(i, j);
            H(i + m, j) = +0.5 * Delta(i, j);
        }
    }
    std::vector<double> ev;
    Mat V;
    eigen_sym_ql(H, ev, V);
    return *std::min_element(ev.begin(), ev.end());
}

struct EntropyDiag {
    double S = 0.0;
    int retained_rank = 0;
    double min_w_eig = 0.0;
    double min_nu = 1e9;
    Mat P; // m x m orthogonal projector onto retained spectral subspace (if lam_cut > 0)
};

EntropyDiag sorkin_entropy_diag(const Mat& R_sub, const Mat& D_sub, double lam_cut, bool need_proj = false) {
    EntropyDiag out;
    int m = R_sub.n;
    out.retained_rank = m;
    if (need_proj) {
        out.P = Mat(m);
        for (int i = 0; i < m; ++i) out.P(i, i) = 1.0;
    }
    if (m < 2) {
        out.min_w_eig = hermitian_w_min_eig(R_sub, D_sub);
        return out;
    }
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
        for (int k = 0; k < m; ++k)
            if (evD[k] > std::max(1e-12, cut2)) keep.push_back(k);
        p = static_cast<int>(keep.size());
        out.retained_rank = p;
        if (need_proj) {
            out.P = Mat(m);
            for (int i = 0; i < m; ++i)
                for (int j = i; j < m; ++j) {
                    double s = 0.0;
                    for (int idx : keep) s += VD(i, idx) * VD(j, idx);
                    out.P(i, j) = out.P(j, i) = s;
                }
        }
        if (p < 2) {
            out.min_w_eig = 0.0;
            return out;
        }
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
        Rt = project(R_sub);
        Dt = project(D_sub);
    } else {
        Rt = R_sub;
        Dt = D_sub;
    }

    out.min_w_eig = hermitian_w_min_eig(Rt, Dt);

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
        if (nu < out.min_nu) out.min_nu = nu;
        if (nu <= 0.5 + 1e-11) continue;
        double vp = nu + 0.5, vm = nu - 0.5;
        S += 0.5 * (vp * std::log(vp) - vm * std::log(vm));
    }
    out.S = S;
    return out;
}

void build_sj_massless(const std::vector<double>& u, const std::vector<double>& v, Mat& Delta, Mat& R_sj) {
    int N = static_cast<int>(u.size());
    Delta = Mat(N);
    for (int i = 0; i < N; ++i)
        for (int j = i + 1; j < N; ++j)
            if (u[i] < u[j] && v[i] < v[j]) { Delta(i, j) = 0.5; Delta(j, i) = -0.5; }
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

Mat restrict_mat(const Mat& M, const std::vector<int>& idx) {
    int m = static_cast<int>(idx.size());
    Mat Out(m);
    for (int a = 0; a < m; ++a)
        for (int b = 0; b < m; ++b) Out(a, b) = M(idx[a], idx[b]);
    return Out;
}

int main() {
    const unsigned long long SEED = 2026112301ULL;
    std::mt19937_64 rng(SEED);
    std::uniform_real_distribution<double> u01(0.0, 1.0);

    const double L_big = 0.5;
    const double r_dia = 0.16;
    const double gap = 0.05;
    const double xc = r_dia + 0.5 * gap;
    const double alpha_uv = 0.12;
    const double V_dia = 2.0 * r_dia * r_dia;

    const std::vector<std::pair<int, int>> grid = {
        {140, 32}, {220, 32}, {320, 24}, {440, 16}, {560, 10}
    };

    std::ofstream csv("data/antigravity/n3_mutual_info_sweep_114.csv");
    if (!csv) {
        std::cerr << "ERROR: Could not open data/antigravity/n3_mutual_info_sweep_114.csv for writing.\n";
        return 1;
    }
    csv << "N,realization,N_A,N_B,S_raw_A,S_raw_B,S_raw_AB,I_raw,"
        << "I_SY_matched,I_SY_mismatched,rank_A,rank_B,rank_AB,rank_diff,"
        << "delta_block_err,proj_direct_sum_err,min_w_eig_raw_AB,min_w_eig_proj_AB,min_nu_raw_AB,min_nu_proj_AB\n";
    csv << std::setprecision(10);

    std::ofstream js("data/antigravity/n3_mutual_info_sweep_summary.json");
    if (!js) {
        std::cerr << "ERROR: Could not open data/antigravity/n3_mutual_info_sweep_summary.json for writing.\n";
        return 1;
    }

    std::cout << "=== N3 REPRODUCIBLE 114-REALIZATION SWEEP (seed=" << SEED << ", mt19937_64) ===\n";
    std::cout << "  N_big   M   <S_raw(A)>   I_raw +/- SE      pos/M | I_SY(mism)  pos/M | I_SY(MATCH) pos/M | max|P_err|  min_eig(W_proj)\n";

    js << "{\n"
       << "  \"prng\": \"std::mt19937_64\",\n"
       << "  \"seed\": " << SEED << ",\n"
       << "  \"geometry\": {\"V_big\": 1.0, \"r_dia\": " << r_dia << ", \"V_dia\": " << V_dia
       << ", \"gap\": " << gap << ", \"alpha_uv\": " << alpha_uv << "},\n"
       << "  \"ensembles\": [\n";

    int total_runs = 0, total_pos_raw = 0, total_pos_mat = 0, total_pos_mis = 0;
    int total_rank_ok = 0;
    double global_max_block_err = 0.0, global_max_proj_err = 0.0;
    double global_min_w_raw = 1e9, global_min_w_proj = 1e9, global_min_nu_proj = 1e9;

    for (size_t gi = 0; gi < grid.size(); ++gi) {
        int N = grid[gi].first, M = grid[gi].second;
        double sA_sum = 0, ir_sum = 0, ir2_sum = 0;
        double imis_sum = 0, imat_sum = 0, imat2_sum = 0;
        int pos_raw = 0, pos_mis = 0, pos_mat = 0;
        double max_proj_err = 0.0, min_w_proj_N = 1e9;
        double lam_matched = alpha_uv * std::sqrt(N * V_dia);

        for (int e = 0; e < M; ++e) {
            std::vector<std::pair<double,double>> pts(N);
            for (int i = 0; i < N; ++i)
                pts[i] = {(2.0 * u01(rng) - 1.0) * L_big, (2.0 * u01(rng) - 1.0) * L_big};
            std::sort(pts.begin(), pts.end());
            std::vector<double> u(N), v(N);
            for (int i = 0; i < N; ++i) { u[i] = pts[i].first; v[i] = pts[i].second; }

            Mat D, R;
            build_sj_massless(u, v, D, R);

            std::vector<int> idxA, idxB, idxAB;
            for (int i = 0; i < N; ++i) {
                double tau = (u[i] + v[i]) / std::sqrt(2.0);
                double x   = (v[i] - u[i]) / std::sqrt(2.0);
                if (std::abs(tau) + std::abs(x + xc) < r_dia) idxA.push_back(i);
                else if (std::abs(tau) + std::abs(x - xc) < r_dia) idxB.push_back(i);
            }
            // Order idxAB = [idxA..., idxB...] so direct-sum comparison is explicit!
            idxAB = idxA;
            idxAB.insert(idxAB.end(), idxB.begin(), idxB.end());
            int nA = static_cast<int>(idxA.size());
            int nB = static_cast<int>(idxB.size());

            Mat RA = restrict_mat(R, idxA), DA = restrict_mat(D, idxA);
            Mat RB = restrict_mat(R, idxB), DB = restrict_mat(D, idxB);
            Mat RAB = restrict_mat(R, idxAB), DAB = restrict_mat(D, idxAB);

            // R3 check: exact block-diagonality ||Delta_AB - (Delta_A (+) Delta_B)||_F
            double block_err2 = 0.0;
            for (int i = 0; i < nA; ++i)
                for (int j = 0; j < nB; ++j) {
                    double v1 = DAB(i, nA + j), v2 = DAB(nA + j, i);
                    block_err2 += v1 * v1 + v2 * v2;
                }
            double block_err = std::sqrt(block_err2);

            auto dA0 = sorkin_entropy_diag(RA, DA, 0.0, false);
            auto dB0 = sorkin_entropy_diag(RB, DB, 0.0, false);
            auto dAB0 = sorkin_entropy_diag(RAB, DAB, 0.0, false);
            double ir = dA0.S + dB0.S - dAB0.S;

            // Matched single cutoff across A, B, A U B with projector direct-sum check
            auto dAm = sorkin_entropy_diag(RA, DA, lam_matched, true);
            auto dBm = sorkin_entropy_diag(RB, DB, lam_matched, true);
            auto dABm = sorkin_entropy_diag(RAB, DAB, lam_matched, true);
            double imat = dAm.S + dBm.S - dABm.S;

            int rank_diff = dABm.retained_rank - (dAm.retained_rank + dBm.retained_rank);
            double proj_err2 = 0.0;
            for (int i = 0; i < nA + nB; ++i) {
                for (int j = 0; j < nA + nB; ++j) {
                    double expected = 0.0;
                    if (i < nA && j < nA) expected = dAm.P(i, j);
                    else if (i >= nA && j >= nA) expected = dBm.P(i - nA, j - nA);
                    double diff = dABm.P(i, j) - expected;
                    proj_err2 += diff * diff;
                }
            }
            double proj_err = std::sqrt(proj_err2);

            // Deliberate mismatched-cutoff negative control (reproducing Phase I1 bug)
            double lcA = alpha_uv * std::sqrt(std::max(1.0, static_cast<double>(nA)));
            double lcB = alpha_uv * std::sqrt(std::max(1.0, static_cast<double>(nB)));
            double lcAB = alpha_uv * std::sqrt(std::max(1.0, 0.5 * (nA + nB)));
            double imis = sorkin_entropy_diag(RA, DA, lcA).S
                        + sorkin_entropy_diag(RB, DB, lcB).S
                        - sorkin_entropy_diag(RAB, DAB, lcAB).S;

            if (ir >= -1e-7) { ++pos_raw; ++total_pos_raw; }
            if (imat >= -1e-7) { ++pos_mat; ++total_pos_mat; }
            if (imis >= -1e-7) { ++pos_mis; ++total_pos_mis; }
            if (rank_diff == 0) ++total_rank_ok;
            ++total_runs;

            sA_sum += dA0.S;
            ir_sum += ir; ir2_sum += ir * ir;
            imis_sum += imis;
            imat_sum += imat; imat2_sum += imat * imat;
            max_proj_err = std::max(max_proj_err, proj_err);
            min_w_proj_N = std::min(min_w_proj_N, dABm.min_w_eig);
            global_max_block_err = std::max(global_max_block_err, block_err);
            global_max_proj_err = std::max(global_max_proj_err, proj_err);
            global_min_w_raw = std::min(global_min_w_raw, dAB0.min_w_eig);
            global_min_w_proj = std::min(global_min_w_proj, dABm.min_w_eig);
            if (dABm.min_nu < 1e8) global_min_nu_proj = std::min(global_min_nu_proj, dABm.min_nu);

            csv << N << "," << e << "," << nA << "," << nB << ","
                << dA0.S << "," << dB0.S << "," << dAB0.S << "," << ir << ","
                << imat << "," << imis << ","
                << dAm.retained_rank << "," << dBm.retained_rank << "," << dABm.retained_rank << "," << rank_diff << ","
                << block_err << "," << proj_err << ","
                << dAB0.min_w_eig << "," << dABm.min_w_eig << ","
                << (dAB0.min_nu < 1e8 ? dAB0.min_nu : -1.0) << ","
                << (dABm.min_nu < 1e8 ? dABm.min_nu : -1.0) << "\n";
        }

        double ir_mean = ir_sum / M;
        double ir_se = std::sqrt(std::max(0.0, ir2_sum / M - ir_mean * ir_mean) / M);
        double imat_mean = imat_sum / M;
        double imat_se = std::sqrt(std::max(0.0, imat2_sum / M - imat_mean * imat_mean) / M);

        std::printf("  %5d  %3d   %9.4f    %7.4f +/- %.4f  %2d/%2d | %+9.5f   %2d/%2d | %+9.5f   %2d/%2d |  %.2e    %+.2e\n",
                    N, M, sA_sum / M, ir_mean, ir_se, pos_raw, M,
                    imis_sum / M, pos_mis, M, imat_mean, pos_mat, M, max_proj_err, min_w_proj_N);

        js << std::fixed << std::setprecision(6)
           << "    {\"N\": " << N << ", \"M\": " << M
           << ", \"S_raw_A_mean\": " << (sA_sum / M)
           << ", \"I_raw_mean\": " << ir_mean << ", \"I_raw_se\": " << ir_se
           << ", \"I_raw_pos\": " << pos_raw
           << ", \"I_SY_mismatched_mean\": " << (imis_sum / M) << ", \"I_SY_mismatched_pos\": " << pos_mis
           << ", \"I_SY_matched_mean\": " << imat_mean << ", \"I_SY_matched_se\": " << imat_se
           << ", \"I_SY_matched_pos\": " << pos_mat
           << ", \"max_proj_direct_sum_err\": " << std::scientific << max_proj_err
           << ", \"min_w_eig_proj\": " << min_w_proj_N << "}"
           << (gi + 1 < grid.size() ? "," : "") << "\n";
    }

    js << "  ],\n"
       << "  \"totals\": {\n"
       << "    \"realizations\": " << total_runs << ",\n"
       << "    \"I_raw_nonnegative\": " << total_pos_raw << ",\n"
       << "    \"I_SY_matched_nonnegative\": " << total_pos_mat << ",\n"
       << "    \"I_SY_mismatched_nonnegative\": " << total_pos_mis << ",\n"
       << "    \"rank_additive_exact\": " << total_rank_ok << ",\n"
       << "    \"global_max_delta_block_err\": " << std::scientific << global_max_block_err << ",\n"
       << "    \"global_max_proj_direct_sum_err\": " << global_max_proj_err << ",\n"
       << "    \"global_min_w_eig_raw\": " << global_min_w_raw << ",\n"
       << "    \"global_min_w_eig_proj\": " << global_min_w_proj << ",\n"
       << "    \"global_min_symplectic_nu_proj\": " << global_min_nu_proj << ",\n"
       << "    \"eigensolver_calls_verified\": " << g_eig_calls << ",\n"
       << "    \"global_max_eig_rel_res\": " << g_max_eig_rel_res << ",\n"
       << "    \"global_max_eig_ortho_err\": " << g_max_eig_ortho_err << "\n"
       << "  }\n}\n";

    std::cout << "-------------------------------------------------------------------------------------------------------------\n";
    std::printf("TOTALS (%d realizations): I_raw>=0: %d/%d | I_SY_matched>=0: %d/%d | I_SY_mismatched>=0: %d/%d (neg control!)\n",
                total_runs, total_pos_raw, total_runs, total_pos_mat, total_runs, total_pos_mis, total_runs);
    std::printf("R3 STATE/PROJECTOR CHECKS: rank_additive=%d/%d | max|Delta_block|=%.2e | max|P_AB-(P_A+P_B)|=%.2e | min_eig(W_proj)=%+.2e | min_nu=%.6f\n",
                total_rank_ok, total_runs, global_max_block_err, global_max_proj_err, global_min_w_proj, global_min_nu_proj);
    std::printf("B1 EIGENSOLVER GUARDS (%lld calls): max||AV-Vd||/||A||=%.2e | max||V^TV-I||/sqrt(n)=%.2e\n",
                g_eig_calls, g_max_eig_rel_res, g_max_eig_ortho_err);

    bool ok = (total_pos_raw == total_runs) && (total_pos_mat == total_runs)
           && (total_pos_mis < total_runs) // negative control MUST detect violations!
           && (total_rank_ok == total_runs)
           && (global_max_block_err < 1e-12)
           && (global_max_proj_err < 1e-10)
           && (global_min_w_raw > -1e-9)
           && (global_min_w_proj > -1e-9)
           && (global_min_nu_proj >= 0.5 - 1e-7)
           && (g_max_eig_rel_res < 1e-11)
           && (g_max_eig_ortho_err < 1e-11);
    return ok ? 0 : 1;
}
