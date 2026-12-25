// B6d algebraic-error certificate tool, stage 2 (task t1225-03ddfb), adapted from the stage-1 tool
// sim/lab/b6d/alg_bound_t1224-4a0c60/algb.cpp. PREREG: research/track-b/B6d-two-body-solver-control/
// alg-bound-s2-t1225-03ddfb/PREREG.md.  The UNMODIFIED stage-2a solver source sim/lab/b6d/e7_two_body_b6d.cpp
// (SHA-256 2f876b86...b4a4; origin-centred exterior rows only) is textually included (its main is renamed by the
// preprocessor); its solve_sigma_elliptic, residual_sigma and build_mfls are called as they are.
// Changes vs stage 1: origin-centred exterior coefficients copied verbatim from solve_sigma_elliptic (the stage-2a
// solver has no bc_alpha_* / g_bc); no bc argument; Q_tot, S1 constants and evaluation-rounding sums printed;
// F_raw MMS_DWR / GRADCHECK columns added. Build: see README.md (-DSOLVER_SRC=...).
// Usage: algb2 Lrho Lz h kind(two|single0) R
// Output: KEY,value lines (parsed by run_algb.py). All bound arithmetic is in IEEE double with explicit
// gamma_n = n u/(1-n u) rounding allowances (u = 2^-53); this holds with or without fused multiply-add.
#define main b6d_solver_main_unused
#include SOLVER_SRC
#undef main
#include <random>

static const double U = std::ldexp(1.0, -53);
static double gam(double n) { return n * U / (1.0 - n * U); }

struct Sys {               // A sigma = b, all Nr*Nz nodes; off-diagonals stored as non-positive values
    int n = 0;
    std::vector<double> d, b;
    std::vector<int> rp, ci; std::vector<double> av;   // CSR of off-diagonals
    std::vector<int> kind;  // 0 interior, 1 lateral, 2 axial
};

static Sys assemble(const AxisymGrid& g, const std::vector<double>& psi2) {
    const int Nr = g.Nr, Nz = g.Nz; const double h = g.h, h2 = h * h, m2 = 0.0, m_sigma = 0.0;
    Sys S; S.n = Nr * Nz; S.d.assign(S.n, 0); S.b.assign(S.n, 0); S.kind.assign(S.n, -1);
    std::vector<std::vector<std::pair<int, double>>> off(S.n);
    for (int i = 0; i < Nr - 1; ++i) {
        double r_i = g.rho(i);
        double c_p = (i + 1.0) * h / r_i, c_m = (i * h) / r_i;   // verbatim residual_sigma / solver expressions
        for (int j = 1; j < Nz - 1; ++j) {
            int id = g.idx(i, j);
            double diag = (c_p + c_m + 2.0) + h2 * (2.0 * psi2[id] + m2);
            S.d[id] = diag; S.b[id] = h2 * m2; S.kind[id] = 0;
            off[id].push_back({g.idx(i + 1, j), -c_p});
            if (i > 0) off[id].push_back({g.idx(i - 1, j), -c_m});
            off[id].push_back({g.idx(i, j + 1), -1.0});
            off[id].push_back({g.idx(i, j - 1), -1.0});
        }
    }
    for (int j = 1; j < Nz - 1; ++j) {    // lateral rows (corners are overwritten by the axial loop)
        double r_b = g.rho(Nr - 1), z_b = g.z(j), R = std::hypot(r_b, z_b);   // verbatim solver expressions
        double alpha = h * (1.0 / R + m_sigma) * (r_b / R);
        int id = g.idx(Nr - 1, j);
        S.d[id] = 1.0 + alpha; S.b[id] = alpha; S.kind[id] = 1; off[id].push_back({g.idx(Nr - 2, j), -1.0});
    }
    for (int i = 0; i < Nr; ++i) {
        double r_b = g.rho(i);
        double z0 = std::abs(g.z(0)), R0 = std::hypot(r_b, z0), a0 = h * (1.0 / R0 + m_sigma) * (z0 / R0);   // verbatim
        int id0 = g.idx(i, 0);
        S.d[id0] = 1.0 + a0; S.b[id0] = a0; S.kind[id0] = 2; off[id0] = {{g.idx(i, 1), -1.0}};
        double z1 = std::abs(g.z(Nz - 1)), R1 = std::hypot(r_b, z1), a1 = h * (1.0 / R1 + m_sigma) * (z1 / R1);   // verbatim
        int id1 = g.idx(i, Nz - 1);
        S.d[id1] = 1.0 + a1; S.b[id1] = a1; S.kind[id1] = 2; off[id1] = {{g.idx(i, Nz - 2), -1.0}};
    }
    S.rp.assign(S.n + 1, 0);
    for (int k = 0; k < S.n; ++k) S.rp[k + 1] = S.rp[k] + (int)off[k].size();
    for (int k = 0; k < S.n; ++k) for (auto& p : off[k]) { S.ci.push_back(p.first); S.av.push_back(p.second); }
    return S;
}

static Sys transpose(const Sys& A) {
    Sys T; T.n = A.n; T.d = A.d; T.kind = A.kind; T.b.assign(A.n, 0);
    std::vector<std::vector<std::pair<int, double>>> off(A.n);
    for (int k = 0; k < A.n; ++k) for (int p = A.rp[k]; p < A.rp[k + 1]; ++p) off[A.ci[p]].push_back({k, A.av[p]});
    T.rp.assign(T.n + 1, 0);
    for (int k = 0; k < T.n; ++k) T.rp[k + 1] = T.rp[k] + (int)off[k].size();
    for (int k = 0; k < T.n; ++k) for (auto& p : off[k]) { T.ci.push_back(p.first); T.av.push_back(p.second); }
    return T;
}

// y = A x - c (c may be null); ab[k] = gamma_8 * (|d x| + sum |a x| + |c|): rigorous bound on |fl(y_k) - y_k|
static void apply(const Sys& A, const std::vector<double>& x, const std::vector<double>* c,
                  std::vector<double>& y, std::vector<double>& ab) {
    y.assign(A.n, 0); ab.assign(A.n, 0); const double g8 = gam(8);
    for (int k = 0; k < A.n; ++k) {
        double s = A.d[k] * x[k], m = std::abs(A.d[k] * x[k]);
        for (int p = A.rp[k]; p < A.rp[k + 1]; ++p) { s += A.av[p] * x[A.ci[p]]; m += std::abs(A.av[p] * x[A.ci[p]]); }
        if (c) { s -= (*c)[k]; m += std::abs((*c)[k]); }
        // gamma_8 bounds the rounding of the (<=6-term) product-sum s; the computed m may itself be low by up to
        // gamma_6*m, which the gamma_8-vs-gamma_6 slack covers; the extra (1+2u) covers rounding of g8*m.
        y[k] = s; ab[k] = g8 * m * (1.0 + 2.0 * U);
    }
}

// SOR (lexicographic) for A x = t; any iterate is admissible (certificates are checked afterwards)
static void sor(const Sys& A, const std::vector<double>& t, std::vector<double>& x, double w, int iters) {
    for (int it = 0; it < iters; ++it)
        for (int k = 0; k < A.n; ++k) {
            double s = t[k];
            for (int p = A.rp[k]; p < A.rp[k + 1]; ++p) s -= A.av[p] * x[A.ci[p]];
            x[k] += w * (s / A.d[k] - x[k]);
        }
}

struct Fields { std::vector<double> re, im, ret, imt, psi2, sigma; };

// Verbatim field set-up of measure_mfls_ckpt (sim/lab/b6d/e7_two_body_b6d.cpp; identical in the stage-2b copy)
static Fields setup(const AxisymGrid& g, const RadialSoliton& solA, double zA, const RadialSoliton* solB, double zB,
                    double dtheta, int signB, double m_sigma, bool adiabatic) {
    const int Nr = g.Nr, Nz = g.Nz;
    Fields F; F.re.assign(Nr * Nz, 0.0); F.im = F.re; F.ret = F.re; F.imt = F.re; F.psi2 = F.re; F.sigma.assign(Nr * Nz, 1.0);
    double sbgA = 1.0, sbgB = 1.0;
    if (solB != nullptr && adiabatic && m_sigma == 0.0) {
        double Rsep = std::abs(zB - zA);
        sbgA = std::max(0.5, 1.0 - solB->C_1d / Rsep);
        sbgB = std::max(0.5, 1.0 - solA.C_1d / Rsep);
    }
    double cth = std::cos(dtheta), sth = std::sin(dtheta);
    for (int i = 0; i < Nr; ++i) {
        double r_i = g.rho(i);
        for (int j = 0; j < Nz; ++j) {
            double z_j = g.z(j);
            int id = g.idx(i, j);
            double rA = std::hypot(r_i, z_j - zA);
            double fA = sbgA * solA.eval_f(sbgA * rA);
            double wA = sbgA * solA.omega;
            double sA = sbgA * solA.eval_s(sbgA * rA);
            double pr = fA, pi_ = 0.0, ptr = 0.0, pti = -wA * fA;
            double s_init = sA;
            if (solB != nullptr) {
                double rB = std::hypot(r_i, z_j - zB);
                double fB = sbgB * solB->eval_f(sbgB * rB);
                double wB = sbgB * solB->omega;
                double sB = sbgB * solB->eval_s(sbgB * rB);
                pr  += fB * cth;
                pi_ += fB * sth;
                ptr += signB * wB * fB * sth;
                pti += -signB * wB * fB * cth;
                s_init = sA + sB - 0.5 * (sbgA + sbgB) + (1.0 - 0.5 * (sbgA + sbgB));
            }
            F.re[id] = pr; F.im[id] = pi_; F.ret[id] = ptr; F.imt[id] = pti;
            F.psi2[id] = pr * pr + pi_ * pi_;
            F.sigma[id] = std::clamp(s_init, 0.02, 1.0);
        }
    }
    return F;
}

struct Obs { double E_tot, F_raw, F_ext, Q_tot, E_abs, F_abs; };
// Verbatim observable formulas of measure_mfls_ckpt's evaluate block (E_tot, F_raw, F_ext only)
static Obs observe(const AxisymGrid& g, const Fields& Fd, const std::vector<double>& sigma,
                   const RadialSoliton& solA, double zA, const RadialSoliton* solB, double zB) {
    const int Nr = g.Nr, Nz = g.Nz; const double h = g.h, m_sigma = 0.0;
    const auto &re = Fd.re, &im = Fd.im, &ret = Fd.ret, &imt = Fd.imt, &psi2 = Fd.psi2;
    double E_psi_kin = 0, E_psi_grad = 0, E_int_pot = 0, E_sig_exact = 0, Q_tot = 0, E_abs = 0, F_abs = 0;
    for (int i = 0; i < Nr - 1; ++i) {
        double r_i = g.rho(i);
        double dV = 2.0 * PI * r_i * h * h;
        for (int j = 1; j < Nz - 1; ++j) {
            int id = g.idx(i, j);
            double dr_re = (i == 0) ? (re[g.idx(1, j)] - re[id]) / h
                                    : (re[g.idx(i + 1, j)] - re[g.idx(i - 1, j)]) / (2.0 * h);
            double dr_im = (i == 0) ? (im[g.idx(1, j)] - im[id]) / h
                                    : (im[g.idx(i + 1, j)] - im[g.idx(i - 1, j)]) / (2.0 * h);
            double dz_re = (re[g.idx(i, j + 1)] - re[g.idx(i, j - 1)]) / (2.0 * h);
            double dz_im = (im[g.idx(i, j + 1)] - im[g.idx(i, j - 1)]) / (2.0 * h);
            E_psi_kin   += (ret[id] * ret[id] + imt[id] * imt[id]) * dV;
            E_psi_grad  += (dr_re * dr_re + dz_re * dz_re + dr_im * dr_im + dz_im * dz_im) * dV;
            E_int_pot   += sigma[id] * sigma[id] * psi2[id] * dV;
            E_sig_exact += (1.0 - sigma[id]) * psi2[id] * sigma[id] * dV;
            Q_tot       += -2.0 * (re[id] * imt[id] - im[id] * ret[id]) * dV;   // verbatim; sigma-independent
            // evaluation-rounding magnitude (not part of the solver): sum of |summands|
            E_abs += std::abs((ret[id] * ret[id] + imt[id] * imt[id]) * dV)
                   + std::abs((dr_re * dr_re + dz_re * dz_re + dr_im * dr_im + dz_im * dz_im) * dV)
                   + std::abs(sigma[id] * sigma[id] * psi2[id] * dV) + std::abs((1.0 - sigma[id]) * psi2[id] * sigma[id] * dV);
        }
    }
    int j_mid = (Nz - 1) / 2;
    double F_raw = 0.0;
    for (int i = 0; i < Nr - 1; ++i) {
        double r_i = g.rho(i), dS = 2.0 * PI * r_i * h;
        int id = g.idx(i, j_mid);
        double ds_r = (i == 0) ? (sigma[g.idx(1, j_mid)] - sigma[id]) / h
                               : (sigma[g.idx(i + 1, j_mid)] - sigma[g.idx(i - 1, j_mid)]) / (2.0 * h);
        double ds_z = (sigma[g.idx(i, j_mid + 1)] - sigma[g.idx(i, j_mid - 1)]) / (2.0 * h);
        double dre_r = (i == 0) ? (re[g.idx(1, j_mid)] - re[id]) / h
                                : (re[g.idx(i + 1, j_mid)] - re[g.idx(i - 1, j_mid)]) / (2.0 * h);
        double dim_r = (i == 0) ? (im[g.idx(1, j_mid)] - im[id]) / h
                                : (im[g.idx(i + 1, j_mid)] - im[g.idx(i - 1, j_mid)]) / (2.0 * h);
        double dre_z = (re[g.idx(i, j_mid + 1)] - re[g.idx(i, j_mid - 1)]) / (2.0 * h);
        double dim_z = (im[g.idx(i, j_mid + 1)] - im[g.idx(i, j_mid - 1)]) / (2.0 * h);
        double Tzz_sig = 0.5 * (ds_z * ds_z - ds_r * ds_r - m_sigma * m_sigma * (sigma[id] - 1.0) * (sigma[id] - 1.0));
        double Tzz_psi = (dre_z * dre_z + dim_z * dim_z) - (dre_r * dre_r + dim_r * dim_r)
                       + (ret[id] * ret[id] + imt[id] * imt[id]) - sigma[id] * sigma[id] * psi2[id];
        F_raw += (Tzz_sig + Tzz_psi) * dS;
        F_abs += dS * (0.5 * (ds_z * ds_z + ds_r * ds_r) + (dre_z * dre_z + dim_z * dim_z) + (dre_r * dre_r + dim_r * dim_r)
                       + (ret[id] * ret[id] + imt[id] * imt[id]) + sigma[id] * sigma[id] * psi2[id]);
    }
    double F_ext = F_raw;
    if (solB != nullptr && m_sigma == 0.0) {
        double Rsep = std::abs(zB - zA), Lr = (Nr - 1) * h, a = 0.25 * Rsep * Rsep;
        double CA = solA.C_1d, CB = solB->C_1d, w0 = Lr * Lr + a;
        F_ext += 0.5 * PI * ((CA * CA + CB * CB) * a / (w0 * w0) - (CA + CB) * (CA + CB) / w0);
    }
    double E_tot = E_psi_kin + E_psi_grad + E_int_pot + E_sig_exact;
    return {E_tot, F_raw, F_ext, Q_tot, E_abs, F_abs};
}

// Gradient of E_tot (exactly affine in sigma: s^2 p + (1-s) p s = s p) and of F_raw at sigma (quadratic).
// gb = rounding allowance on each computed gradient entry. 'Quadratic bound' qbar(v) for F only.
static void grad_E(const AxisymGrid& g, const Fields& Fd, std::vector<double>& gr, std::vector<double>& gb) {
    gr.assign(g.Nr * g.Nz, 0); gb.assign(gr.size(), 0);
    for (int i = 0; i < g.Nr - 1; ++i) { double dV = 2.0 * PI * g.rho(i) * g.h * g.h;
        for (int j = 1; j < g.Nz - 1; ++j) { int id = g.idx(i, j); gr[id] = Fd.psi2[id] * dV; gb[id] = gam(6) * std::abs(gr[id]); } }
}
static void grad_F(const AxisymGrid& g, const Fields& Fd, const std::vector<double>& s,
                   std::vector<double>& gr, std::vector<double>& gb) {
    gr.assign(g.Nr * g.Nz, 0); gb.assign(gr.size(), 0);
    const double h = g.h; int jm = (g.Nz - 1) / 2;
    auto add = [&](int id, double val) { gr[id] += val; gb[id] += gam(12) * std::abs(val); };
    for (int i = 0; i < g.Nr - 1; ++i) {
        double dS = 2.0 * PI * g.rho(i) * h; int id = g.idx(i, jm);
        double dsz = (s[g.idx(i, jm + 1)] - s[g.idx(i, jm - 1)]) / (2.0 * h);
        add(g.idx(i, jm + 1), dS * dsz / (2.0 * h)); add(g.idx(i, jm - 1), -dS * dsz / (2.0 * h));
        if (i == 0) { double dsr = (s[g.idx(1, jm)] - s[id]) / h;
            add(g.idx(1, jm), -dS * dsr / h); add(id, dS * dsr / h); }
        else { double dsr = (s[g.idx(i + 1, jm)] - s[g.idx(i - 1, jm)]) / (2.0 * h);
            add(g.idx(i + 1, jm), -dS * dsr / (2.0 * h)); add(g.idx(i - 1, jm), dS * dsr / (2.0 * h)); }
        add(id, -2.0 * s[id] * Fd.psi2[id] * dS);
    }
    for (auto& x : gb) x = x * (1.0 + gam(4)) + 0.0;
}
// |q(e)| <= qbar for all |e| <= v componentwise; q(e) = sum dS [0.5(dz e)^2 - 0.5(dr e)^2 - psi2 e^2]
static double qbar_F(const AxisymGrid& g, const Fields& Fd, const std::vector<double>& v) {
    const double h = g.h; int jm = (g.Nz - 1) / 2; double q = 0;
    for (int i = 0; i < g.Nr - 1; ++i) {
        double dS = 2.0 * PI * g.rho(i) * h; int id = g.idx(i, jm);
        double dz = (v[g.idx(i, jm + 1)] + v[g.idx(i, jm - 1)]) / (2.0 * h);
        double dr = (i == 0) ? (v[g.idx(1, jm)] + v[id]) / h : (v[g.idx(i + 1, jm)] + v[g.idx(i - 1, jm)]) / (2.0 * h);
        q += dS * (0.5 * dz * dz + 0.5 * dr * dr + Fd.psi2[id] * v[id] * v[id]);
    }
    return q * (1.0 + gam(2.0 * g.Nr + 20));
}
static double dotabs_bound(const std::vector<double>& a, const std::vector<double>& b) {  // sum |a||b| (1+gamma_N)
    double s = 0; for (size_t k = 0; k < a.size(); ++k) s += std::abs(a[k] * b[k]);
    return s * (1.0 + gam((double)a.size() + 2));
}

// Componentwise barrier certificate: returns min over k of [(Av)_k - ab_k - t_k] (>0 required) and min v
static double barrier_slack(const Sys& A, const std::vector<double>& v, const std::vector<double>& t, double& vmin, int& kfail) {
    std::vector<double> y, ab; apply(A, v, nullptr, y, ab);
    double m = 1e300; vmin = 1e300; kfail = -1;
    for (int k = 0; k < A.n; ++k) { double sl = (y[k] - ab[k]) - t[k]; if (sl < m) { m = sl; kfail = k; } vmin = std::min(vmin, v[k]); }
    return m;
}

// Build a barrier v with A v >= t (t >= 0) by SOR on A v = 1.25 t + floor; check every 'chunk' sweeps
static bool make_barrier(const Sys& A, const std::vector<double>& t, std::vector<double>& v, int& sweeps, double& slack, double& vmin) {
    double tmax = 0; for (double x : t) tmax = std::max(tmax, x);
    std::vector<double> rhs(A.n); for (int k = 0; k < A.n; ++k) rhs[k] = 1.25 * t[k] + 0.02 * tmax;
    v.assign(A.n, 0.0); sweeps = 0; int kf;
    for (int c = 0; c < 80; ++c) {
        sor(A, rhs, v, 1.95, 500); sweeps += 500;
        slack = barrier_slack(A, v, t, vmin, kf);
        if (slack > 0 && vmin > 0) return true;
    }
    return false;
}

int main(int argc, char** argv) {
    if (argc != 6) { std::fprintf(stderr, "usage: algb2 Lrho Lz h kind R\n"); return 2; }
    double Lrho = std::atof(argv[1]), Lz = std::atof(argv[2]), h = std::atof(argv[3]); bool two = std::strcmp(argv[4], "two") == 0;
    double R = std::atof(argv[5]);
    auto T0 = std::chrono::steady_clock::now();
    RadialSoliton S1 = build_mfls(0.60);
    AxisymGrid g(Lrho, Lz, h);
    double zA = two ? -0.5 * R : 0.0, zB = two ? 0.5 * R : 0.0;
    Fields Fd = two ? setup(g, S1, zA, &S1, zB, 0.0, +1, 0.0, true) : setup(g, S1, 0.0, nullptr, 0.0, 0.0, +1, 0.0, false);
    // ---- regenerate the stopped iterate with the unmodified solver routine
    SolverStats st; std::vector<double> sig = Fd.sigma;
    solve_sigma_elliptic(g, Fd.psi2, sig, 0.0, 1000000, 1e-11, &st);
    Obs o = two ? observe(g, Fd, sig, S1, zA, &S1, zB) : observe(g, Fd, sig, S1, 0.0, nullptr, 0.0);
    double rmax_s, rl2_s, rjac_s; residual_sigma(g, Fd.psi2, sig, 0.0, rmax_s, rl2_s, rjac_s);
    std::printf("REPRO,Nr=%d,Nz=%d,n=%d,max_update=%.6e,conv=%d,E_tot=%.15e,F_ext=%.15e,F_raw=%.15e,res_max=%.6e,Q_tot=%.15e,Lr=%.10f,S1_omega=%.17g,S1_C_1d=%.17g\n",
                g.Nr, g.Nz, st.iters, st.last_max_res, st.converged ? 1 : 0, o.E_tot, o.F_ext, o.F_raw, rmax_s, o.Q_tot,
                (g.Nr - 1) * h, S1.omega, S1.C_1d);
    std::printf("EVAL,E_tot=%.17e,F_ext=%.17e,F_raw=%.17e,E_abs=%.17e,F_abs=%.17e,Nr=%d,N=%d\n", o.E_tot, o.F_ext, o.F_raw,
                o.E_abs, o.F_abs, g.Nr, g.Nr * g.Nz);
    if (std::getenv("ALGB_GRADCHECK")) {   // functional identity check: J(s+d)-J(s) == g^T d + q(d) (q=0 for E)
        std::vector<double> gE, gEb, gF, gFb; grad_E(g, Fd, gE, gEb); grad_F(g, Fd, sig, gF, gFb);
        std::mt19937_64 rng(7); std::uniform_real_distribution<double> U01(-1.0, 1.0);
        const double hh = g.h; int jm = (g.Nz - 1) / 2;
        for (double amp : {1e-4, 1e-6}) {
            // revision 2 (review F2): the perturbation actually applied is d = fl(sig + d0) - sig, which is exact
            // (Sterbenz: sig >= 0.37 >> amp), so the identity is tested for the d that was really applied.
            std::vector<double> d0(sig.size()); for (auto& x : d0) x = amp * U01(rng);
            std::vector<double> s2(sig.size()), d(sig.size()), ad(sig.size());
            for (size_t k = 0; k < sig.size(); ++k) { s2[k] = sig[k] + d0[k]; d[k] = s2[k] - sig[k]; ad[k] = std::abs(d[k]); }
            Obs o2 = two ? observe(g, Fd, s2, S1, zA, &S1, zB) : observe(g, Fd, s2, S1, 0.0, nullptr, 0.0);
            double lE = 0, lF = 0, q = 0, qabs = 0; for (size_t k = 0; k < sig.size(); ++k) { lE += gE[k] * d[k]; lF += gF[k] * d[k]; }
            for (int i = 0; i < g.Nr - 1; ++i) { double dS = 2.0 * PI * g.rho(i) * hh; int id = g.idx(i, jm);
                double dz = (d[g.idx(i, jm + 1)] - d[g.idx(i, jm - 1)]) / (2 * hh);
                double dr = (i == 0) ? (d[g.idx(1, jm)] - d[id]) / hh : (d[g.idx(i + 1, jm)] - d[g.idx(i - 1, jm)]) / (2 * hh);
                q += dS * (0.5 * dz * dz - 0.5 * dr * dr - Fd.psi2[id] * d[id] * d[id]);
                qabs += dS * (0.5 * dz * dz + 0.5 * dr * dr + Fd.psi2[id] * d[id] * d[id]); }
            double qa = qbar_F(g, Fd, ad);
            const double N = (double)sig.size(), Nr = g.Nr;
            double dE = o2.E_tot - o.E_tot, dF = o2.F_ext - o.F_ext, dFr = o2.F_raw - o.F_raw;
            // Derived rounding allowance (REPORT section 3 and deviation D8), not a tuned tolerance: evaluation of J at both points,
            // the subtraction, gradient-entry rounding gb, the dot product and (F) the quadratic term.
            double aE = (gam(N + 24) * (o.E_abs + o2.E_abs) / (1.0 - gam(N + 2)) + U * std::abs(dE)
                         + dotabs_bound(gEb, ad) + gam(N + 2) * dotabs_bound(gE, ad) + U * std::abs(lE)) * (1 + 8 * U);
            double aFr = (gam(Nr + 48) * (o.F_abs + o2.F_abs) / (1.0 - gam(N + 2)) + U * std::abs(dFr)
                          + dotabs_bound(gFb, ad) + gam(N + 2) * dotabs_bound(gF, ad) + gam(2.0 * Nr + 40) * qabs
                          + 2 * U * (std::abs(lF) + std::abs(q))) * (1 + 8 * U);
            double aF = aFr + 40 * U * std::abs(o.F_ext - o.F_raw) * (1 + 8 * U);
            double devE = std::abs(dE - lE), devF = std::abs(dF - (lF + q)), devFr = std::abs(dFr - (lF + q));
            std::printf("GRADCHECK,amp=%.0e,dE=%.15e,gEd=%.15e,relE=%.3e,dF=%.15e,gFd_plus_q=%.15e,relF=%.3e,|q|=%.3e,qbar(amp)=%.3e,q_le_qbar=%d,dFraw=%.15e,relFraw=%.3e,lin_only_relF=%.3e,"
                        "devE=%.3e,allowE=%.3e,passE=%d,devF=%.3e,allowF=%.3e,passF=%d,devFraw=%.3e,allowFraw=%.3e,passFraw=%d,NEG_lin_only_rejected=%d\n",
                        amp, dE, lE, devE / std::abs(lE),
                        dF, lF + q, devF / std::abs(lF + q), std::abs(q), qa, std::abs(q) <= qa ? 1 : 0,
                        dFr, devFr / std::abs(lF + q), std::abs(dF - lF) / std::abs(lF + q),
                        devE, aE, devE <= aE ? 1 : 0, devF, aF, devF <= aF ? 1 : 0, devFr, aFr, devFr <= aFr ? 1 : 0,
                        std::abs(dF - lF) > aF ? 1 : 0);
        }
        return 0;
    }
    { double smin = 1e300, smax = -1e300; for (double x : sig) { smin = std::min(smin, x); smax = std::max(smax, x); }
      std::printf("SIGMA_RANGE,min=%.6e,max=%.6e,in_0_1=%d\n", smin, smax, (smin >= 0.0 && smax <= 1.0) ? 1 : 0); }
    // ---- assemble, premises
    Sys A = assemble(g, Fd.psi2);
    int nZfail = 0, nDfail = 0, unset = 0; double minrow = 1e300, minrow_int = 1e300;
    for (int k = 0; k < A.n; ++k) {
        if (A.kind[k] < 0) ++unset;
        if (!(A.d[k] > 0)) ++nDfail;
        double rs = A.d[k];
        for (int p = A.rp[k]; p < A.rp[k + 1]; ++p) { if (!(A.av[p] <= 0)) ++nZfail; rs += A.av[p]; }
        minrow = std::min(minrow, rs); if (A.kind[k] == 0) minrow_int = std::min(minrow_int, rs);
    }
    std::printf("PREMISE,n=%d,unset_rows=%d,offdiag_positive=%d,diag_nonpositive=%d,min_rowsum=%.6e,min_rowsum_interior=%.6e\n",
                A.n, unset, nZfail, nDfail, minrow, minrow_int);
    // ---- residual with rigorous rounding bound: rbar >= |A sig - b| (exact)
    std::vector<double> r, ab; apply(A, sig, &A.b, r, ab);
    std::vector<double> rbar(A.n); double rmax_int = 0, rmax_bnd = 0, abmax = 0;
    for (int k = 0; k < A.n; ++k) {
        // A is assembled in the same translation unit, from the same expressions and flags, as the solver, so the
        // stored A equals the solver's A and the certificate is for that stored A. coef is a redundant extra
        // allowance (it only enlarges rbar), retained from revision 0.
        double coef = 2.0 * U * std::abs(A.d[k] * sig[k]);
        rbar[k] = (std::abs(r[k]) + ab[k] + coef) * (1.0 + 4.0 * U);
        abmax = std::max(abmax, ab[k] + coef);
        if (A.kind[k] == 0) rmax_int = std::max(rmax_int, std::abs(r[k])); else rmax_bnd = std::max(rmax_bnd, std::abs(r[k]));
    }
    double rbmax = 0; for (double x : rbar) rbmax = std::max(rbmax, x);
    // assembly control: interior residual / h^2 vs solver's residual_sigma res_max
    double mine = rmax_int / (h * h);
    std::printf("ASSEMBLY,res_max_solver=%.17e,res_max_tool=%.17e,absdiff=%.3e,allow=%.3e,boundary_res_max=%.3e,rbar_max=%.6e,round_max=%.3e\n",
                rmax_s, mine, std::abs(mine - rmax_s), abmax / (h * h) + 1e-12 * rmax_s, rmax_bnd, rbmax, abmax);
    // ---- barrier for the error: A v >= rbar
    std::vector<double> v; int sw; double slack, vmin;
    bool okv = make_barrier(A, rbar, v, sw, slack, vmin);
    double vmax = 0; for (double x : v) vmax = std::max(vmax, x);
    std::printf("BARRIER_E,ok=%d,sweeps=%d,slack_min=%.6e,v_min=%.6e,v_max=%.6e\n", okv, sw, slack, vmin, vmax);
    // ---- norm barrier: A w >= 1  ->  ||A^-1||_inf <= max w / min(Aw)
    std::vector<double> one(A.n, 1.0), w; int sw2; double sl2, wmin;
    bool okw = make_barrier(A, one, w, sw2, sl2, wmin);
    double wmax = 0; for (double x : w) wmax = std::max(wmax, x);
    std::vector<double> Aw, abw; apply(A, w, nullptr, Aw, abw); double minAw = 1e300;
    for (int k = 0; k < A.n; ++k) minAw = std::min(minAw, Aw[k] - abw[k]);
    double normUB = wmax / minAw * (1 + 4 * U);
    double normLB = wmax / ([&] { double m = 0; for (int k = 0; k < A.n; ++k) m = std::max(m, Aw[k] + abw[k]); return m; }()) * (1 - 4 * U);
    std::printf("BARRIER_NORM,ok=%d,sweeps=%d,min_Aw=%.6e,w_max=%.6e,normA_inv_UB=%.6e,normA_inv_LB=%.6e,maxnorm_err_bound=%.6e\n",
                okw, sw2, minAw, wmax, normUB, normLB, normUB * rbmax);
    // ---- negative controls (iii)
    { std::vector<double> vb = v; double c = 0; for (double x : v) c = std::max(c, x); for (auto& x : vb) x -= 0.5 * c;
      double vm; int kf; double sl = barrier_slack(A, vb, std::vector<double>(A.n, 0.0), vm, kf);
      std::printf("NEG_a_shifted_barrier,rejected=%d,min_slack=%.3e,v_min=%.3e\n", (sl <= 0 || vm <= 0) ? 1 : 0, sl, vm); }
    { double K = 0.5 * normLB; std::printf("NEG_b_understated_norm,K=%.6e,lower_bound=%.6e,rejected=%d\n", K, normLB, K < normLB ? 1 : 0); }
    { std::vector<double> vh = v; for (auto& x : vh) x *= 0.5; double vm; int kf; double sl = barrier_slack(A, vh, rbar, vm, kf);
      std::printf("NEG_c_half_barrier,rejected=%d,min_slack=%.3e\n", sl <= 0 ? 1 : 0, sl); }
    // ---- functionals: DWR linear term + certified remainder
    Sys AT = transpose(A);
    struct DwrOut { double eta, rho; std::vector<double> z, sb; };
    auto dwr = [&](const char* name, const std::vector<double>& gr, const std::vector<double>& gb, double qb) {
        // adjoint: SOR on A^T in chunks until the certified s-remainder is < 1e-11 or 80000 sweeps (any z is admissible)
        std::vector<double> z(A.n, 0.0), s, sab; int asw = 0;
        for (;;) {
            sor(AT, gr, z, 1.9, 2000); asw += 2000;
            apply(AT, z, &gr, s, sab);   // s~ = A^T z - g
            std::vector<double> sbt(A.n); for (int k = 0; k < A.n; ++k) sbt[k] = std::abs(s[k]) + sab[k] + gb[k];
            if (dotabs_bound(sbt, v) < 1e-11 || asw >= 80000) break;
        }
        std::printf("ADJOINT,%s,sweeps=%d\n", name, asw);
        double eta = 0; for (int k = 0; k < A.n; ++k) eta += z[k] * r[k];
        // |z^T r_exact - fl(z^T r~)| <= sum|z|(|r~ - r| bound) + gamma_N sum |z r~|
        std::vector<double> rerr(A.n); for (int k = 0; k < A.n; ++k) rerr[k] = rbar[k] - std::abs(r[k]);
        double e_eta = dotabs_bound(z, rerr) + gam(A.n + 2) * dotabs_bound(z, r);
        std::vector<double> sb(A.n); double smax = 0; for (int k = 0; k < A.n; ++k) { sb[k] = (std::abs(s[k]) + sab[k] + gb[k]) * (1.0 + 4.0 * U); smax = std::max(smax, sb[k]); }
        double rem_s = dotabs_bound(sb, v);
        double rho = (e_eta + rem_s + qb) * (1 + 8 * U);
        double crude = dotabs_bound(gr, v) + qb;   // |g^T e| <= |g|^T v (no adjoint), for reference
        std::printf("DWR,%s,eta=%.17e,rho=%.6e,e_eta=%.3e,rem_s=%.3e,qbar=%.3e,s_max=%.3e,crude_bound=%.6e\n", name, eta, rho, e_eta, rem_s, qb, smax, crude);
        return DwrOut{eta, rho, z, sb};
    };
    std::vector<double> gE, gEb, gF, gFb; grad_E(g, Fd, gE, gEb); grad_F(g, Fd, sig, gF, gFb);
    double qF = qbar_F(g, Fd, v);
    DwrOut dE_ = dwr("E_tot", gE, gEb, 0.0);
    DwrOut dF_ = dwr("F_ext", gF, gFb, qF);
    // ---- manufactured-solution control (ii): sigma_m = sig, b_m = A sigma_m (computed), iterate sigma_m + delta
    {
        std::vector<double> bm, abm; apply(A, sig, nullptr, bm, abm);   // b_m = fl(A sig); exact A sig = bm + err, |err|<=abm
        std::mt19937_64 rng(1); std::uniform_real_distribution<double> U01(-1.0, 1.0);
        for (int c = 0; c < 3; ++c) {
            std::vector<double> del(A.n, 0.0);
            for (int i = 0; i < g.Nr; ++i) for (int j = 0; j < g.Nz; ++j) {
                int id = g.idx(i, j); double x = g.rho(i) / (g.Nr * h), zz = (g.z(j) + g.Lz) / (2 * g.Lz);
                if (c == 0) del[id] = 1e-7 * std::sin(PI * x) * std::sin(PI * zz);
                else if (c == 1) del[id] = 1e-9 * U01(rng);
                else del[id] = (std::abs(i - 10) < 3 && std::abs(j - (g.Nz - 1) / 2) < 3) ? 1e-6 : 0.0;
            }
            std::vector<double> st2(A.n); for (int k = 0; k < A.n; ++k) st2[k] = sig[k] + del[k];
            std::vector<double> rr, ar; apply(A, st2, &bm, rr, ar);
            std::vector<double> rb(A.n); for (int k = 0; k < A.n; ++k) rb[k] = (std::abs(rr[k]) + ar[k] + abm[k]) * (1 + 4 * U);
            std::vector<double> vm; int s3; double sl3, vmn; bool ok3 = make_barrier(A, rb, vm, s3, sl3, vmn);
            // actual error e = st2 - sig (exact up to the rounding of st2's construction, bounded below)
            int viol = 0; double worst = 0;
            for (int k = 0; k < A.n; ++k) { double ek = std::abs(st2[k] - sig[k]); if (ek > vm[k]) ++viol; worst = std::max(worst, ek / std::max(vm[k], 1e-300)); }
            Obs o2 = two ? observe(g, Fd, st2, S1, zA, &S1, zB) : observe(g, Fd, st2, S1, 0.0, nullptr, 0.0);
            double dE = std::abs(o2.E_tot - o.E_tot), dF = std::abs(o2.F_ext - o.F_ext);
            double bE = dotabs_bound(gE, vm) + 1e-12 * std::abs(o.E_tot), bF = dotabs_bound(gF, vm) + qbar_F(g, Fd, vm) + 1e-12 * (std::abs(o.F_raw) + 1.0);
            std::printf("MMS,case=%d,barrier_ok=%d,viol=%d,max_e_over_v=%.4f,dE=%.3e,bound_E=%.3e,dF=%.3e,bound_F=%.3e,pass=%d\n",
                        c, ok3, viol, worst, dE, bE, dF, bF, (ok3 && viol == 0 && dE <= bE && dF <= bF) ? 1 : 0);
            // (ii-DWR) direct test of the decisive DWR bound on the same manufactured problem (revision 1, F4).
            // Exact solution sig, iterate st2, exact residual r = A(st2 - sig); computed rr with
            // |rr - r| <= ar + abm <= rb - |rr|.  Exact identity, linearised at sig: J(st2) - J(sig) = g(sig)^T e + q(e),
            // e = st2 - sig (q = 0 for E), and g^T e = z^T A e - s~^T e with s~ = A^T z - g.  Hence
            // |J(st2) - J(sig) - fl(z^T rr)| <= e_eta + sum sb |e| + qbar(vm) <= rho_mms   (uses |e| <= vm).
            // The exact difference is evaluated without cancellation from e (st2 - sig is exact by Sterbenz' lemma)
            // with the exact affine/quadratic formulas, with an explicit rounding allowance errJ.
            std::vector<double> e(A.n); for (int k = 0; k < A.n; ++k) e[k] = st2[k] - sig[k];
            std::vector<double> rerr(A.n); for (int k = 0; k < A.n; ++k) rerr[k] = rb[k] - std::abs(rr[k]);
            auto qdir = [&](double& qabs) { const double hh = g.h; int jm = (g.Nz - 1) / 2; double q = 0; qabs = 0;
                for (int i = 0; i < g.Nr - 1; ++i) { double dS = 2.0 * PI * g.rho(i) * hh; int id = g.idx(i, jm);
                    double dz = (e[g.idx(i, jm + 1)] - e[g.idx(i, jm - 1)]) / (2 * hh);
                    double dr = (i == 0) ? (e[g.idx(1, jm)] - e[id]) / hh : (e[g.idx(i + 1, jm)] - e[g.idx(i - 1, jm)]) / (2 * hh);
                    q += dS * (0.5 * dz * dz - 0.5 * dr * dr - Fd.psi2[id] * e[id] * e[id]);
                    qabs += dS * (0.5 * dz * dz + 0.5 * dr * dr + Fd.psi2[id] * e[id] * e[id]); }
                return q; };
            for (int which = 0; which < 3; ++which) {
                const DwrOut& D = which == 0 ? dE_ : dF_;
                const std::vector<double>& gr = which == 0 ? gE : gF;
                const std::vector<double>& gbv = which == 0 ? gEb : gFb;
                double lin = 0; for (int k = 0; k < A.n; ++k) lin += gr[k] * e[k];
                double qabs = 0, q = which == 0 ? 0.0 : qdir(qabs);
                double dJ = lin + q;
                double errJ = (dotabs_bound(gbv, e) + gam(A.n + 2) * dotabs_bound(gr, e) + gam(2.0 * g.Nr + 40) * qabs
                               + 2.0 * U * std::abs(dJ)) * (1 + 4 * U);
                double eta = 0; for (int k = 0; k < A.n; ++k) eta += D.z[k] * rr[k];
                double e_eta = dotabs_bound(D.z, rerr) + gam(A.n + 2) * dotabs_bound(D.z, rr);
                double rem_s = dotabs_bound(D.sb, vm);
                double qb = which == 0 ? 0.0 : qbar_F(g, Fd, vm);
                double rho = (e_eta + rem_s + qb) * (1 + 8 * U);
                double dev = std::abs(dJ - eta), devflip = std::abs(dJ + eta);
                bool ok = ok3 && dev <= rho + errJ;
                bool discr = std::abs(eta) > rho + errJ;    // a sign flip is decidable only when |eta| > rho + errJ
                bool flip_rej = devflip > rho + errJ;
                std::printf("MMS_DWR,case=%d,J=%s,dJ=%.6e,eta=%.6e,absdev=%.3e,rho=%.3e,errJ=%.3e,q=%.3e,qbar=%.3e,"
                            "pass=%d,NEG_sign_flip_discriminating=%d,NEG_sign_flip_rejected=%d,NEG_drop_qbar_rejected=%d,"
                            "dJ_observe=%.6e\n", c, which == 0 ? "E_tot" : (which == 1 ? "F_ext" : "F_raw"), dJ, eta, dev, rho, errJ, q, qb,
                            ok ? 1 : 0, discr ? 1 : 0, flip_rej ? 1 : 0, (dev > (e_eta + rem_s) * (1 + 8 * U) + errJ) ? 1 : 0,
                            which == 0 ? o2.E_tot - o.E_tot : (which == 1 ? o2.F_ext - o.F_ext : o2.F_raw - o.F_raw));
            }
        }
    }
    std::printf("WALL,%.2f\n", std::chrono::duration<double>(std::chrono::steady_clock::now() - T0).count());
    return 0;
}
