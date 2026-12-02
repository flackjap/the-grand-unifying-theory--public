// C1a — Independent numerical check of the M-FLS virial identity 4*pi*C/E = 1
// (docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md §3.3), plus broken-premise
// and non-solution controls.
//
// INDEPENDENT IMPLEMENTATION. It does not reuse the shooting/RK4 code of
// sim/e7_radial.cpp. Method: fixed-omega boundary-value problem in the
// variables u = r f, v = r (sigma - 1), discretised with the 4th-order Numerov
// scheme on a uniform grid and solved by damped Newton iteration with a
// 2x2 block-tridiagonal linear solver; omega continuation from an initial
// guess. Integrals use composite Simpson quadrature with 4th-order
// finite-difference derivatives (gradients are computed from the profile,
// NOT by integrating the field equations by parts).
//
// Model (dimensionless, report §3.3, generalised by a bare-mass fraction ab):
//   f'' + (2/r) f' = (M(sigma) - w^2) f,   M(s) = (1-ab) s^2 + ab
//   s'' + (2/r) s' = 2 (1-ab) f^2 s
//   ab = 0 is the M-FLS model of the report; ab != 0 is TEST 1B's deformation.
// Boundary conditions: u(0)=v(0)=0; u(R)=0; v'(R)=0 (sigma = 1 - C/r outside
// the source, i.e. sigma(inf)=1 is IMPOSED by this BC).
//
// Build: c++ -O2 -std=c++17 -o sim/lab/c1_virial/build/c1_virial sim/lab/c1_virial/c1_virial.cpp
// Run:   sim/lab/c1_virial/build/c1_virial <mode> <outdir>  (modes: family, convergence, alpha, controls, boundary, msigma, tail, trace, compare, trace_deformed, all)

#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <vector>
#include <array>
#include <algorithm>

static const double PI = 3.14159265358979323846;

struct Sol {
    int N = 0;
    double h = 0, R = 0, w = 0, ab = 0, ms = 0;  // ms: sigma mass (broken-premise control only)
    std::vector<double> u, v;  // u = r f, v = r (sigma-1); size N+1, index 0..N, r_i = i h
    bool ok = false;
    int iters = 0;
    double resid = 0;
};

using Mat2 = std::array<double, 4>;  // row-major 2x2
using Vec2 = std::array<double, 2>;

static Mat2 mmul(const Mat2& a, const Mat2& b) {
    return {a[0] * b[0] + a[1] * b[2], a[0] * b[1] + a[1] * b[3],
            a[2] * b[0] + a[3] * b[2], a[2] * b[1] + a[3] * b[3]};
}
static Vec2 mvec(const Mat2& a, const Vec2& x) { return {a[0] * x[0] + a[1] * x[1], a[2] * x[0] + a[3] * x[1]}; }
static Mat2 minv(const Mat2& a) {
    double d = a[0] * a[3] - a[1] * a[2];
    return {a[3] / d, -a[1] / d, -a[2] / d, a[0] / d};
}
static Mat2 msub(const Mat2& a, const Mat2& b) { return {a[0] - b[0], a[1] - b[1], a[2] - b[2], a[3] - b[3]}; }

// Block-tridiagonal solve: A[i] X[i-1] + B[i] X[i] + C[i] X[i+1] = D[i], i=0..n-1
static std::vector<Vec2> block_thomas(std::vector<Mat2> A, std::vector<Mat2> B, std::vector<Mat2> C, std::vector<Vec2> D) {
    int n = (int)B.size();
    for (int i = 1; i < n; ++i) {
        Mat2 m = mmul(A[i], minv(B[i - 1]));
        B[i] = msub(B[i], mmul(m, C[i - 1]));
        Vec2 t = mvec(m, D[i - 1]);
        D[i] = {D[i][0] - t[0], D[i][1] - t[1]};
    }
    std::vector<Vec2> X(n);
    X[n - 1] = mvec(minv(B[n - 1]), D[n - 1]);
    for (int i = n - 2; i >= 0; --i) {
        Vec2 t = mvec(C[i], X[i + 1]);
        X[i] = mvec(minv(B[i]), Vec2{D[i][0] - t[0], D[i][1] - t[1]});
    }
    return X;
}

// Source terms and their Jacobians at node i (r = i h)
struct G { double gu, gv, guu, guv, gvu, gvv; };
static G gterms(double r, double u, double v, double w, double ab, double ms = 0.0) {
    G g{0, 0, 0, 0, 0, 0};
    if (r <= 0) return g;  // u(0)=v(0)=0 ⇒ both sources vanish at the origin
    double s = 1.0 + v / r;  // v = r (sigma - 1)
    double M = (1 - ab) * s * s + ab;
    g.gu = (M - w * w) * u;
    g.guu = M - w * w;
    g.guv = 2 * (1 - ab) * s * u / r;
    g.gv = 2 * (1 - ab) * u * u * (v + r) / (r * r);
    g.gvu = 4 * (1 - ab) * u * (v + r) / (r * r);
    g.gvv = 2 * (1 - ab) * u * u / (r * r);
    // optional sigma mass term (broken premise m_sigma != 0): (nabla^2 - ms^2)(sigma-1) = 2(1-ab) f^2 sigma
    g.gv += ms * ms * v;
    g.gvv += ms * ms;
    return g;
}

// Residual of the discrete system; returns max |F|
static double residual(const Sol& S, std::vector<Vec2>& F) {
    int N = S.N;
    double h = S.h;
    F.assign(N, {0, 0});
    std::vector<G> g(N + 1);
    for (int i = 0; i <= N; ++i) g[i] = gterms(i * h, S.u[i], S.v[i], S.w, S.ab, S.ms);
    double mx = 0;
    for (int i = 1; i <= N - 1; ++i) {
        double Fu = S.u[i + 1] - 2 * S.u[i] + S.u[i - 1] - h * h / 12.0 * (g[i + 1].gu + 10 * g[i].gu + g[i - 1].gu);
        double Fv = S.v[i + 1] - 2 * S.v[i] + S.v[i - 1] - h * h / 12.0 * (g[i + 1].gv + 10 * g[i].gv + g[i - 1].gv);
        F[i - 1] = {Fu, Fv};
        mx = std::max(mx, std::max(std::fabs(Fu), std::fabs(Fv)));
    }
    // BC row at node N
    double Bu = S.u[N];
    // ms=0: w'(R)=0 <=> sigma = 1 - C/r outside the source; ms>0: exact Yukawa tail w ~ exp(-ms r)
    double Bv = S.v[N] - std::exp(-S.ms * h) * S.v[N - 1];
    F[N - 1] = {Bu, Bv};
    mx = std::max(mx, std::max(std::fabs(Bu), std::fabs(Bv)));
    return mx;
}

static bool newton(Sol& S, int maxit = 60, double tol = 1e-13, bool verbose = false) {
    int N = S.N;
    double h = S.h;
    std::vector<Vec2> F;
    double res = residual(S, F);
    for (int it = 0; it < maxit; ++it) {
        std::vector<G> g(N + 1);
        for (int i = 0; i <= N; ++i) g[i] = gterms(i * h, S.u[i], S.v[i], S.w, S.ab, S.ms);
        // unknown blocks X_k = (u_{k+1}, v_{k+1}), k = 0..N-1
        std::vector<Mat2> A(N, {0, 0, 0, 0}), B(N, {0, 0, 0, 0}), C(N, {0, 0, 0, 0});
        const double c = h * h / 12.0;
        for (int i = 1; i <= N - 1; ++i) {
            int k = i - 1;
            auto blk = [&](int j, double delta, double wgt) -> Mat2 {
                return {delta - c * wgt * g[j].guu, -c * wgt * g[j].guv, -c * wgt * g[j].gvu, delta - c * wgt * g[j].gvv};
            };
            if (i - 1 >= 1) A[k] = blk(i - 1, 1.0, 1.0);
            B[k] = blk(i, -2.0, 10.0);
            C[k] = blk(i + 1, 1.0, 1.0);
        }
        A[N - 1] = {0, 0, 0, -std::exp(-S.ms * h)};
        B[N - 1] = {1, 0, 0, 1};
        std::vector<Vec2> D(N);
        for (int k = 0; k < N; ++k) D[k] = {-F[k][0], -F[k][1]};
        std::vector<Vec2> dX = block_thomas(A, B, C, D);
        // damped update
        double lam = 1.0;
        Sol T = S;
        double newres = 0;
        for (int tries = 0; tries < 30; ++tries) {
            for (int k = 0; k < N; ++k) {
                T.u[k + 1] = S.u[k + 1] + lam * dX[k][0];
                T.v[k + 1] = S.v[k + 1] + lam * dX[k][1];
            }
            newres = residual(T, F);
            if (newres < res) break;
            lam *= 0.5;
        }
        double prevres = res;
        S = T;
        res = newres;
        S.iters = it + 1;
        if (verbose) std::fprintf(stderr, "  newton it %d res %.3e lam %.3g\n", it, res, lam);
        // iterate to the round-off floor: stop when below tol AND no longer improving by >2x
        if (res < tol && res > 0.5 * prevres) break;
        if (res < 1e-17) break;
    }
    // final residual recomputed
    res = residual(S, F);
    S.resid = res;
    // nodeless check on f in the core and nontriviality
    bool nodeless = true;
    double umax = 0;
    for (int i = 1; i <= N; ++i) umax = std::max(umax, std::fabs(S.u[i]));
    for (int i = 1; i < N; ++i)
        if (S.u[i] < -1e-10 * umax) nodeless = false;
    // residual rows are h^2-scaled ODE residuals; require ODE residual < 1e-9
    S.ok = (res < 1e-9 * S.h * S.h) && nodeless && umax > 1e-6;
    return S.ok;
}

static Sol make_grid(double w, double ab, double h, double R) {
    Sol S;
    S.N = (int)std::lround(R / h);
    if (S.N % 2) S.N += 1;  // Simpson needs even N
    S.h = h;
    S.R = S.N * h;
    S.w = w;
    S.ab = ab;
    S.u.assign(S.N + 1, 0.0);
    S.v.assign(S.N + 1, 0.0);
    return S;
}

// Linear solve for v given u (sigma equation only; used for trial profiles and initial guesses)
static void solve_sigma_given_u(Sol& S) {
    int N = S.N;
    double h = S.h;
    // w'' = a (w + r), a = 2(1-ab)u^2/r^2, w = r(sigma-1); Numerov, unknowns w_1..w_N
    std::vector<double> a(N + 1, 0.0);
    for (int i = 1; i <= N; ++i) {
        double r = i * h;
        a[i] = 2 * (1 - S.ab) * S.u[i] * S.u[i] / (r * r);
    }
    const double c = h * h / 12.0;
    // unknowns v_1..v_N ; tridiagonal
    std::vector<double> lo(N, 0), di(N, 0), up(N, 0), rhs(N, 0);
    for (int i = 1; i <= N - 1; ++i) {
        int k = i - 1;
        if (i - 1 >= 1) lo[k] = 1 - c * a[i - 1];
        di[k] = -2 - 10 * c * a[i];
        up[k] = 1 - c * a[i + 1];
        rhs[k] = c * (a[i + 1] * (i + 1) * h + 10 * a[i] * i * h + a[i - 1] * (i - 1) * h);
    }
    lo[N - 1] = -1;
    di[N - 1] = 1;
    rhs[N - 1] = 0;
    for (int k = 1; k < N; ++k) {
        double m = lo[k] / di[k - 1];
        di[k] -= m * up[k - 1];
        rhs[k] -= m * rhs[k - 1];
    }
    std::vector<double> x(N);
    x[N - 1] = rhs[N - 1] / di[N - 1];
    for (int k = N - 2; k >= 0; --k) x[k] = (rhs[k] - up[k] * x[k + 1]) / di[k];
    S.v[0] = 0;
    for (int k = 0; k < N; ++k) S.v[k + 1] = x[k];
}

// Interpolate an old solution onto a new grid (initial guess), linear interp of f and sigma
static void interp_guess(const Sol& old, Sol& S) {
    for (int i = 0; i <= S.N; ++i) {
        double r = i * S.h;
        double f, s;
        if (r >= old.R) {
            f = 0;
            double C = -old.v[old.N];
            s = 1 - C / r;
        } else {
            double x = r / old.h;
            int j = std::min((int)x, old.N - 1);
            double t = x - j;
            auto fval = [&](int k) { return k == 0 ? (8 * old.u[1] - old.u[2]) / (6 * old.h) : old.u[k] / (k * old.h); };
            auto sval = [&](int k) { return 1.0 + (k == 0 ? (8 * old.v[1] - old.v[2]) / (6 * old.h) : old.v[k] / (k * old.h)); };
            f = (1 - t) * fval(j) + t * fval(j + 1);
            s = (1 - t) * sval(j) + t * sval(j + 1);
        }
        S.u[i] = r * f;
        S.v[i] = r * (s - 1.0);
    }
    S.u[0] = S.v[0] = 0;
    S.u[S.N] = 0;
}

// ---------------- Diagnostics ----------------
struct Diag {
    double w, ab, h, R;
    double f0, s0;
    double If2, IQ, Idf, Ids, Ids_trunc, Iint, Ebare, E;
    double C_flux_R, C_flux_half, C_flux_3q, C_fit, C_fit_a, C_fit_free, C_src;
    double V1, V2;  // identity residuals (relative to E)
    double ratio;   // 4 pi C_flux(R) / E
    double Rrms;
    double resid;
    int iters;
    // r1 additions (review F1): separate residuals that the single ratio combines
    double RG;      // Gauss residual 4 pi (C_flux - C_src)
    double Rphi;    // phi-multiplication residual  int 2(1-ab) f^2 sigma phi - 2 I_ds
    double psi_L2rel, sig_L2rel;  // pointwise field-equation residuals (relative L2 over r in [h, R-2h])
};

// 4th-order central second derivative with odd extension through r=0 (valid for i=1..N-2)
static double d2_4(const std::vector<double>& y, int i, double h) {
    auto Y = [&](int k) { return k >= 0 ? y[k] : -y[-k]; };
    return (-Y(i + 2) + 16 * Y(i + 1) - 30 * Y(i) + 16 * Y(i - 1) - Y(i - 2)) / (12 * h * h);
}

static std::vector<double> deriv4(const std::vector<double>& y, double h, bool odd) {
    int N = (int)y.size() - 1;
    std::vector<double> d(N + 1);
    auto Y = [&](int k) { return k >= 0 ? y[k] : (odd ? -y[-k] : y[-k]); };
    for (int i = 0; i <= N - 2; ++i) d[i] = (-Y(i + 2) + 8 * Y(i + 1) - 8 * Y(i - 1) + Y(i - 2)) / (12 * h);
    d[N - 1] = (3 * y[N] + 10 * y[N - 1] - 18 * y[N - 2] + 6 * y[N - 3] - y[N - 4]) / (12 * h);
    d[N] = (25 * y[N] - 48 * y[N - 1] + 36 * y[N - 2] - 16 * y[N - 3] + 3 * y[N - 4]) / (12 * h);
    return d;
}

static double simpson(const std::vector<double>& g, double h, int n) {  // integrate nodes 0..n (n even)
    double s = g[0] + g[n];
    for (int i = 1; i < n; ++i) s += (i % 2 ? 4.0 : 2.0) * g[i];
    return s * h / 3.0;
}

// Compute all integrals using nodes 0..n (n even, n<=N). If n<N the "truncated" functional is evaluated.
static Diag diagnose(const Sol& S, int n = -1) {
    int N = S.N;
    if (n < 0) n = N;
    double h = S.h, ab = S.ab, w = S.w;
    std::vector<double> du = deriv4(S.u, h, true), dv = deriv4(S.v, h, true);
    std::vector<double> gf2(N + 1), gdf(N + 1), gds(N + 1), gint(N + 1), gsrc(N + 1), gr2f2(N + 1);
    double f0 = (8 * S.u[1] - S.u[2]) / (6 * h);
    double s0 = 1.0 + (8 * S.v[1] - S.v[2]) / (6 * h);
    for (int i = 0; i <= N; ++i) {
        double r = i * h;
        double f = (i == 0) ? f0 : S.u[i] / r;
        double s = (i == 0) ? s0 : 1.0 + S.v[i] / r;
        double a = (i == 0) ? 0.0 : du[i] - S.u[i] / r;  // r f'
        double b = (i == 0) ? 0.0 : dv[i] - S.v[i] / r;  // r sigma'
        gf2[i] = 4 * PI * S.u[i] * S.u[i];
        gr2f2[i] = 4 * PI * r * r * S.u[i] * S.u[i];
        gdf[i] = 4 * PI * a * a;
        gds[i] = 2 * PI * b * b;  // (1/2) * 4 pi r^2 sigma'^2
        gint[i] = 4 * PI * s * s * S.u[i] * S.u[i];
        gsrc[i] = 4 * PI * 2 * (1 - ab) * S.u[i] * S.u[i] * s;  // 4 pi r^2 * 2(1-ab) f^2 sigma
        (void)f;
    }
    Diag D{};
    D.w = w; D.ab = ab; D.h = h; D.R = n * h; D.f0 = f0; D.s0 = s0;
    D.If2 = simpson(gf2, h, n);
    D.IQ = w * w * D.If2;
    D.Idf = simpson(gdf, h, n);
    D.Ids_trunc = simpson(gds, h, n);
    D.Iint = simpson(gint, h, n);
    D.Ebare = ab * D.If2;
    double Rn = n * h;
    auto Cflux = [&](int k) { double r = k * h; return r * dv[k] - S.v[k]; };  // r^2 sigma'
    D.C_flux_R = Cflux(n);
    D.C_flux_half = Cflux(n / 2);
    D.C_flux_3q = Cflux((3 * n) / 4);
    D.Ids = D.Ids_trunc + 2 * PI * D.C_flux_R * D.C_flux_R / Rn;  // analytic 1/r tail beyond Rn
    D.E = D.IQ + D.Idf + D.Ids + (1 - ab) * D.Iint + D.Ebare;
    // tail fits over [n/2, n]: sigma = 1 - C/r (one-parameter) and sigma = a - C/r (free a)
    double Sxx = 0, Sxy = 0, S1 = 0, Sx = 0, Sy = 0;
    for (int k = n / 2; k <= n; ++k) {
        double r = k * h, x = 1.0 / r, y = 1.0 + S.v[k] / r;  // sigma
        Sxx += x * x; Sxy += x * (1 - y);
        S1 += 1; Sx += x; Sy += y;
    }
    D.C_fit = Sxy / Sxx;
    {   // free-a fit: y = a - C x
        double Sxy2 = 0;
        for (int k = n / 2; k <= n; ++k) { double r = k * h, x = 1.0 / r, y = 1.0 + S.v[k] / r; Sxy2 += x * y; }
        double det = S1 * Sxx - Sx * Sx;
        double a = (Sy * Sxx - Sx * Sxy2) / det;
        double slope = (S1 * Sxy2 - Sx * Sy) / det;  // y = a + slope x
        D.C_fit_a = a;
        D.C_fit_free = -slope;
    }
    D.C_src = simpson(gsrc, h, n) / (4 * PI);
    D.V1 = (D.IQ - D.Idf - (1 - ab) * D.Iint - D.Ebare) / D.E;
    D.V2 = (D.Ids - 2 * D.Idf) / D.E;
    D.ratio = 4 * PI * D.C_flux_R / D.E;
    D.Rrms = std::sqrt(simpson(gr2f2, h, n) / D.If2);
    D.resid = S.resid;
    D.iters = S.iters;
    // separate residuals (review F1)
    {
        std::vector<double> gphi(N + 1);
        for (int i = 0; i <= N; ++i) {
            double r = i * h;
            double s = (i == 0) ? s0 : 1.0 + S.v[i] / r;
            double phi = 1.0 - s;
            gphi[i] = 4 * PI * 2 * (1 - ab) * S.u[i] * S.u[i] * s * phi;
        }
        D.RG = 4 * PI * (D.C_flux_R - D.C_src);
        D.Rphi = simpson(gphi, h, n) - 2 * D.Ids;
        double nu = 0, du2 = 0, nv = 0, dv2 = 0;
        for (int i = 1; i <= std::min(n, N - 2); ++i) {
            double r = i * h, s = 1.0 + S.v[i] / r;
            double Mm = (1 - ab) * s * s + ab - w * w;
            double ru = d2_4(S.u, i, h) - Mm * S.u[i];
            double src = 2 * (1 - ab) * S.u[i] * S.u[i] * s / r + S.ms * S.ms * S.v[i];
            double rv = d2_4(S.v, i, h) - src;
            nu += ru * ru; du2 += Mm * Mm * S.u[i] * S.u[i];
            nv += rv * rv; dv2 += src * src;
        }
        D.psi_L2rel = std::sqrt(nu / du2);
        D.sig_L2rel = std::sqrt(nv / dv2);
    }
    return D;
}

static void print_header(FILE* fp) {
    std::fprintf(fp, "omega,alpha_b,h,R,f0,sigma0,Rrms,Q,E,E_over_Q,C_flux,C_flux_half,C_flux_3q,C_fit,C_fit_free,C_fit_free_a,C_src,"
                     "ratio_4piC_over_E,dev_ratio,dev_Cfit,dev_Csrc,V1_ident1,V2_ident2,newton_iters,max_residual\n");
}
static void print_row(FILE* fp, const Diag& D) {
    double Q = 2 * D.w * D.If2;
    std::fprintf(fp, "%.6f,%.4f,%.5f,%.2f,%.10f,%.10f,%.8f,%.10f,%.12f,%.10f,%.12f,%.12f,%.12f,%.12f,%.12f,%.15f,%.12f,%.15f,%.3e,%.3e,%.3e,%.3e,%.3e,%d,%.2e\n",
                 D.w, D.ab, D.h, D.R, D.f0, D.s0, D.Rrms, Q, D.E, D.E / Q, D.C_flux_R, D.C_flux_half, D.C_flux_3q, D.C_fit,
                 D.C_fit_free, D.C_fit_a, D.C_src, D.ratio, D.ratio - 1, 4 * PI * D.C_fit / D.E - 1,
                 4 * PI * D.C_src / D.E - 1, D.V1, D.V2, D.iters, D.resid);
}

// ---------------- Branch construction by omega-continuation ----------------
static double Rdefault(double w) {
    double kappa = std::sqrt(1 - w * w);
    return std::max(48.0, std::ceil(40.0 / kappa / 8.0) * 8.0);
}

// Produce converged solution at omega_target, grid h, radius R, bare-mass ab.
// Path: initial guess at w=0.66 (Gaussian f, sigma from linear solve), then continuation in small steps.
static Sol solve_at(double w_target, double ab, double h, double R, bool verbose = false) {
    double hc = std::max(h, 0.04);  // continuation on a coarse grid, final solve on target grid
    double w0 = 0.66;
    Sol S = make_grid(w0, 0.0, hc, std::max(R, 64.0));
    for (int i = 0; i <= S.N; ++i) {
        double r = i * hc;
        S.u[i] = r * 0.32 * std::exp(-r * r / 26.0);
    }
    S.u[S.N] = 0;
    solve_sigma_given_u(S);
    if (!newton(S, 200, 1e-13, verbose)) {
        std::fprintf(stderr, "initial Newton failed (res=%.3e)\n", S.resid);
        std::exit(2);
    }
    // continuation in ab first (at w0, need w0^2 > ab), then in omega
    if (ab != 0) {
        int nst = 10;
        for (int k = 1; k <= nst; ++k) {
            S.ab = ab * k / nst;
            if (!newton(S, 100)) { std::fprintf(stderr, "ab continuation failed at ab=%g\n", S.ab); std::exit(2); }
        }
    }
    double dw = 0.01;
    while (std::fabs(S.w - w_target) > 1e-14) {
        double step = std::min(dw, std::fabs(w_target - S.w));
        Sol T = S;
        T.w = S.w + (w_target > S.w ? step : -step);
        // enlarge box when approaching omega -> 1
        double Rn = std::max(Rdefault(T.w), std::max(R, 64.0));
        if (Rn > T.R + 1e-9) {
            Sol U = make_grid(T.w, T.ab, hc, Rn);
            interp_guess(S, U);
            T = U;
        }
        if (!newton(T, 100)) {
            dw *= 0.5;
            if (dw < 1e-4) { std::fprintf(stderr, "continuation failed near w=%g\n", T.w); std::exit(2); }
            continue;
        }
        S = T;
    }
    // final grid
    Sol F = make_grid(w_target, ab, h, R);
    interp_guess(S, F);
    if (!newton(F, 100, 1e-13, verbose)) {
        std::fprintf(stderr, "final Newton failed at w=%g h=%g R=%g (res=%.3e)\n", w_target, h, R, F.resid);
    }
    return F;
}

// --------------- Modes ----------------
static const std::vector<double> OMEGAS = {0.30, 0.45, 0.60, 0.75, 0.90};

static void mode_family(const std::string& out) {
    FILE* fp = std::fopen(out.c_str(), "w");
    print_header(fp);
    for (double w : OMEGAS) {
        Sol S = solve_at(w, 0.0, 0.01, Rdefault(w));
        Diag D = diagnose(S);
        print_row(fp, D);
        std::printf("family w=%.2f ok=%d E=%.8f Q=%.8f 4piC/E-1=%.3e V1=%.2e V2=%.2e\n", w, S.ok, D.E, 2 * w * D.If2, D.ratio - 1, D.V1, D.V2);
    }
    std::fclose(fp);
}

static void mode_convergence(const std::string& out) {
    FILE* fp = std::fopen(out.c_str(), "w");
    print_header(fp);
    for (double w : OMEGAS) {
        double R0 = Rdefault(w);
        for (double h : {0.08, 0.04, 0.02, 0.01}) {
            Sol S = solve_at(w, 0.0, h, R0);
            Diag D = diagnose(S);
            print_row(fp, D);
            std::printf("conv w=%.2f h=%.3f R=%.0f ok=%d dev=%+.3e V1=%+.2e V2=%+.2e\n", w, h, D.R, S.ok, D.ratio - 1, D.V1, D.V2);
        }
        for (double fac : {0.75, 1.5, 2.0}) {
            Sol S = solve_at(w, 0.0, 0.02, std::round(R0 * fac / 2) * 2);
            Diag D = diagnose(S);
            print_row(fp, D);
            std::printf("trunc w=%.2f h=0.020 R=%.0f ok=%d dev=%+.3e V1=%+.2e V2=%+.2e\n", w, D.R, S.ok, D.ratio - 1, D.V1, D.V2);
        }
    }
    std::fclose(fp);
}

// alpha_b control. For omega_hat in the list, solve (i) alpha_b=0 at omega_hat and (ii) alpha_b=0.01
// directly at the physical frequency omega = sqrt(ab + (1-ab) omega_hat^2) (the report/code mapping).
static void mode_alpha(const std::string& out) {
    const double ab = 0.01;
    FILE* fp = std::fopen(out.c_str(), "w");
    std::fprintf(fp, "omega_hat,omega_phys,h,E0,If2_0,C0,E_ab,If2_ab,C_ab,ratio_direct,pred_derived_1_minus_2abIf2_over_E,"
                     "pred_report_formula,pred_corrected_mapping,direct_minus_derived,direct_minus_report,direct_minus_corrected,"
                     "map_check_C,map_check_E,map_check_If2_report_scaling,map_check_If2_corrected_scaling,V1_ab,V2_ab\n");
    std::vector<double> wh = {0.30, 0.37612, 0.45, 0.60, 0.75, 0.82982, 0.90};
    std::vector<double> rd, rr;
    for (double w_hat : wh) {
        double w_ph = std::sqrt(ab + (1 - ab) * w_hat * w_hat);
        for (double h : {0.02, 0.01}) {
            double R = Rdefault(w_hat);
            Sol S0 = solve_at(w_hat, 0.0, h, R);
            Sol S1 = solve_at(w_ph, ab, h, R);
            Diag D0 = diagnose(S0), D1 = diagnose(S1);
            double ratio = 4 * PI * D1.C_flux_R / D1.E;
            double pred_der = 1 - 2 * ab * D1.If2 / D1.E;
            double pred_rep = 1.0 / (1.0 + 2 * ab * D0.If2 / D0.E);
            double pred_cor = 1.0 / (1.0 + 2 * ab * D0.If2 / ((1 - ab) * D0.E));
            double s = std::sqrt(1 - ab);
            double mapC = D1.C_flux_R / (D0.C_flux_R / s) - 1;
            double mapE = D1.E / (D0.E / s + 2 * ab * D0.If2 / (s * s * s)) - 1;
            double mapI_rep = D1.If2 / (D0.If2 / (1 - ab)) - 1;
            double mapI_cor = D1.If2 / (D0.If2 / (s * s * s)) - 1;
            std::fprintf(fp, "%.5f,%.8f,%.3f,%.10f,%.10f,%.10f,%.10f,%.10f,%.10f,%.10f,%.10f,%.10f,%.10f,%.3e,%.3e,%.3e,%.3e,%.3e,%.3e,%.3e,%.3e,%.3e\n",
                         w_hat, w_ph, h, D0.E, D0.If2, D0.C_flux_R, D1.E, D1.If2, D1.C_flux_R, ratio, pred_der, pred_rep, pred_cor,
                         ratio - pred_der, ratio - pred_rep, ratio - pred_cor, mapC, mapE, mapI_rep, mapI_cor, D1.V1, D1.V2);
            std::printf("alpha w_hat=%.5f h=%.2f ratio=%.8f derived=%.8f report=%.8f corrected=%.8f (ok %d %d)\n", w_hat, h, ratio, pred_der, pred_rep,
                        pred_cor, S0.ok, S1.ok);
            if (h == 0.01) {
                if (std::fabs(w_hat - 0.37612) < 1e-9 || std::fabs(w_hat - 0.82982) < 1e-9) { rd.push_back(ratio); rr.push_back(pred_rep); }
            }
        }
    }
    if (rd.size() == 2) {
        double eta_d = 2 * std::fabs(rd[0] - rd[1]) / (rd[0] + rd[1]);
        double eta_r = 2 * std::fabs(rr[0] - rr[1]) / (rr[0] + rr[1]);
        std::fprintf(fp, "# eta(0.37612 vs 0.82982): direct=%.6e report_formula=%.6e\n", eta_d, eta_r);
        std::printf("eta direct=%.6e report_formula=%.6e\n", eta_d, eta_r);
    }
    std::fclose(fp);
}

// Non-solution controls.
// (b1) Gaussian trial f = A exp(-r^2/(2 s^2)); sigma solved EXACTLY from its own (linear) equation given f, so
//      Gauss 4 pi C = int 2 f^2 sigma holds; omega fixed by identity 1 (Rayleigh quotient), so only identity 2 is untested.
// (b2) Same, but omega arbitrary (=0.66) -> identities 1 and 2 both violated.
// (b3) True solution at w with f scaled by (1+eps), sigma re-solved, omega from Rayleigh quotient.
// (b4) True solution spatially dilated by lambda (f(r/lambda), sigma(r/lambda)) at fixed omega: violates f-eq & sigma-eq.
static void mode_controls(const std::string& out) {
    FILE* fp = std::fopen(out.c_str(), "w");
    std::fprintf(fp, "control,param,omega,E,C_flux,C_src,ratio_4piC_over_E,dev,predicted_dev_(Ids-2Idf+V1term)/E,V1,V2,"
                     "Gauss_resid_RG_over_E,phi_mult_resid_Rphi_over_E,bookkeeping_dev_minus_(RG+Rphi)/E-(V2-V1),psi_eq_L2rel,sigma_eq_L2rel\n");
    auto emit = [&](const char* name, double param, const Sol& S) {
        Diag D = diagnose(S);
        // exact algebra: with 4 pi C = 2 Iint + 2 Ids (sigma-eq exact, ab=0) and E = IQ+Idf+Ids+Iint:
        // 4 pi C - E = Ids - 2 Idf - (IQ - Idf - Iint)  =>  dev_pred = V2 - V1
        // In general (ab=0): (4 pi C_flux - E)/E = RG/E + Rphi/E + V2 - V1 identically (bookkeeping identity, not a test).
        double pred = D.V2 - D.V1;
        double book = (D.ratio - 1) - (D.RG + D.Rphi) / D.E - (D.V2 - D.V1);
        std::fprintf(fp, "%s,%.6g,%.10f,%.10f,%.10f,%.10f,%.16f,%+.6e,%+.6e,%+.3e,%+.3e,%+.3e,%+.3e,%+.3e,%.3e,%.3e\n", name, param, D.w, D.E, D.C_flux_R,
                     D.C_src, D.ratio, D.ratio - 1, pred, D.V1, D.V2, D.RG / D.E, D.Rphi / D.E, book, D.psi_L2rel, D.sig_L2rel);
        std::printf("%-22s param=%-8.4g w=%.6f 4piC/E-1=%+.4e predicted=%+.4e  V1=%+.2e V2=%+.2e RG/E=%+.1e Rphi/E=%+.1e psiL2=%.1e sigL2=%.1e\n", name,
                    param, D.w, D.ratio - 1, pred, D.V1, D.V2, D.RG / D.E, D.Rphi / D.E, D.psi_L2rel, D.sig_L2rel);
    };
    const double h = 0.01;
    for (double A : {0.2, 0.32, 0.45}) {
        for (double sw : {2.5, 3.6}) {
            Sol S = make_grid(0.66, 0.0, h, 64.0);
            for (int i = 0; i <= S.N; ++i) { double r = i * h; S.u[i] = r * A * std::exp(-r * r / (2 * sw * sw)); }
            S.u[S.N] = 0;
            solve_sigma_given_u(S);
            Diag D = diagnose(S);
            double w2 = (D.Idf + D.Iint) / D.If2;
            S.w = std::sqrt(w2);
            char nm[64]; std::snprintf(nm, sizeof nm, "b1_gauss_A%.2f_s%.1f", A, sw);
            emit(nm, A, S);
            S.w = 0.66;
            std::snprintf(nm, sizeof nm, "b2_gauss_A%.2f_s%.1f_w0.66", A, sw);
            emit(nm, A, S);
            // (b5) review F1: FALSE-POSITIVE construction. Same Gaussian and sigma; choose omega so that 4 pi C_flux = E exactly:
            //      E(w) = w^2 If2 + rest  =>  w^2 = (4 pi C_flux - rest) / If2. Then V1 = V2 != 0 while the ratio is 1.
            {
                Diag Dg = diagnose(S);
                double rest = Dg.E - Dg.w * Dg.w * Dg.If2;
                double w2t = (4 * PI * Dg.C_flux_R - rest) / Dg.If2;
                if (w2t > 0) {
                    S.w = std::sqrt(w2t);
                    std::snprintf(nm, sizeof nm, "b5_gauss_A%.2f_s%.1f_tuned", A, sw);
                    emit(nm, A, S);
                } else {
                    std::printf("b5 A=%.2f s=%.1f: tuning gives w^2=%.3e<=0, skipped\n", A, sw, w2t);
                    std::fprintf(fp, "# b5_gauss_A%.2f_s%.1f_tuned skipped: w^2=%.6e<=0\n", A, sw, w2t);
                }
            }
        }
    }
    for (double w : {0.45, 0.75}) {
        Sol T = solve_at(w, 0.0, h, Rdefault(w));
        emit("b0_true_solution", 0.0, T);
        for (double eps : {1e-1, 1e-2, 1e-3}) {
            Sol S = T;
            for (int i = 0; i <= S.N; ++i) S.u[i] *= (1 + eps);
            solve_sigma_given_u(S);
            Diag D = diagnose(S);
            S.w = std::sqrt((D.Idf + D.Iint) / D.If2);
            emit("b3_amp_scaled", eps, S);
        }
        for (double lam : {1.01, 1.1}) {
            Sol S = make_grid(w, 0.0, h, T.R);
            // dilate: f_l(r) = f(r/lam), sigma_l(r) = sigma(r/lam)
            Sol Tc = T;
            for (int i = 0; i <= S.N; ++i) {
                double r = i * h, x = r / lam / T.h;
                int j = std::min((int)x, T.N - 1);
                double t = x - j;
                auto fv = [&](int k) { return k == 0 ? (8 * T.u[1] - T.u[2]) / (6 * T.h) : T.u[k] / (k * T.h); };
                auto sv = [&](int k) { return 1.0 + (k == 0 ? (8 * T.v[1] - T.v[2]) / (6 * T.h) : T.v[k] / (k * T.h)); };
                // cubic-free linear interp is O(h^2); use h-fine grid so interpolation error ~1e-5 relative
                double f = (1 - t) * fv(j) + t * fv(j + 1);
                double s = (1 - t) * sv(j) + t * sv(j + 1);
                S.u[i] = r * f;
                S.v[i] = r * (s - 1.0);
            }
            emit("b4_dilated_no_resolve", lam, S);
        }
    }
    std::fclose(fp);
}

// Broken premise m_sigma != 0: add -(1/2) m_s^2 (sigma-1)^2 to the Lagrangian. Derived prediction (AUDIT.md §3.3):
// no 1/r tail (C_inf = 0) and Sigma := int 2 f^2 sigma = E - m_s^2 int (sigma-1)^2 = E - 2 I_m.
static void mode_msigma(const std::string& out) {
    FILE* fp = std::fopen(out.c_str(), "w");
    std::fprintf(fp, "omega,m_sigma,h,R,E,I_m,Sigma_src,Sigma_over_E,pred_1_minus_2Im_over_E,diff,r2dsigma_at_R,4pi_r2dsigma_at_R_over_E,V1,Ids_minus_2Idf_plus_3Im_over_E\n");
    const double w = 0.60, h = 0.01, R = 56.0;
    Sol S = solve_at(w, 0.0, h, R);
    double mcur = 0.0;
    for (double mt : {0.0, 0.02, 0.05, 0.10, 0.30}) {
        while (mcur < mt - 1e-15) {
            mcur = std::min(mt, mcur + 0.01);
            S.ms = mcur;
            if (!newton(S, 100)) { std::fprintf(stderr, "m_sigma continuation failed at %g\n", mcur); std::exit(2); }
        }
        Diag D = diagnose(S);
        double m = S.ms;
        // sigma-mass energy and tails beyond R for the exact Yukawa tail w = W exp(-m (r-R))
        std::vector<double> gm(S.N + 1);
        for (int i = 0; i <= S.N; ++i) gm[i] = 2 * PI * m * m * S.v[i] * S.v[i];
        double Im = simpson(gm, h, S.N);
        double W = S.v[S.N];
        double Ids = D.Ids_trunc;
        if (m > 0) {
            Im += PI * m * W * W;
            int nt = 200000; double L = 60.0 / m, ht = L / nt; double acc = 0;
            for (int k = 0; k <= nt; ++k) {
                double r = R + k * ht, e = std::exp(-2 * m * (r - R)), val = W * W * e * (m + 1 / r) * (m + 1 / r);
                acc += (k == 0 || k == nt ? 1 : (k % 2 ? 4 : 2)) * val;
            }
            Ids += 2 * PI * acc * ht / 3.0;
        } else {
            Ids += 2 * PI * W * W / R;  // C = -W
        }
        double E = D.IQ + D.Idf + Ids + D.Iint + Im;
        double Sig = 4 * PI * D.C_src;
        double pred = 1 - 2 * Im / E;
        double flux = D.C_flux_R;
        double V1 = (D.IQ - D.Idf - D.Iint) / E;
        double V2m = (Ids - 2 * D.Idf + 3 * Im) / E;  // derived: I_ds = 2 I_df - 3 I_m
        std::fprintf(fp, "%.3f,%.3f,%.3f,%.1f,%.10f,%.10e,%.10f,%.12f,%.12f,%.3e,%.6e,%.6e,%.3e,%.3e\n", w, m, h, R, E, Im, Sig, Sig / E, pred,
                     Sig / E - pred, flux, 4 * PI * flux / E, V1, V2m);
        std::printf("msigma m=%.2f ok=%d E=%.8f Sigma/E=%.10f pred=%.10f diff=%+.2e 4pi r^2 s'(R)/E=%.3e V1=%.1e V2m=%.1e\n", m, S.ok, E, Sig / E,
                    pred, Sig / E - pred, 4 * PI * flux / E, V1, V2m);
    }
    std::fclose(fp);
}

// psi-tail check (AUDIT.md §4): with sigma = 1 - C/r, u = r f obeys u'' = (kappa^2 - 2C/r + C^2/r^2) u, so
// u ~ r^{C/kappa} exp(-kappa r) (Coulomb-type prefactor). Local exponent p(r) = r (u'/u + kappa) -> C/kappa.
static void mode_tail(const std::string& out) {
    FILE* fp = std::fopen(out.c_str(), "w");
    std::fprintf(fp, "omega,kappa,C,C_over_kappa,r,u,p_local\n");
    for (double w : {0.30, 0.60, 0.90}) {
        double R = Rdefault(w);
        Sol S = solve_at(w, 0.0, 0.01, R);
        Diag D = diagnose(S);
        double kappa = std::sqrt(1 - w * w), C = D.C_flux_R;
        std::vector<double> du = deriv4(S.u, S.h, true);
        for (double frac : {0.2, 0.3, 0.4, 0.5}) {
            int i = (int)std::lround(frac * S.N);
            double r = i * S.h;
            double p = r * (du[i] / S.u[i] + kappa);
            std::fprintf(fp, "%.2f,%.6f,%.8f,%.6f,%.2f,%.6e,%.6f\n", w, kappa, C, C / kappa, r, S.u[i], p);
            std::printf("tail w=%.2f r=%.1f u=%.3e p_local=%.4f  C/kappa=%.4f\n", w, r, S.u[i], p, C / kappa);
        }
    }
    std::fclose(fp);
}

// Finite-R (truncated) Pohozaev check: evaluate the integrals on [0,R'] WITHOUT the analytic tail and
// compare the Derrick defect with the boundary flux -2 pi C^2 / R' derived in AUDIT.md §2.3.
static void mode_boundary(const std::string& out) {
    FILE* fp = std::fopen(out.c_str(), "w");
    std::fprintf(fp, "omega,Rprime,C,D_trunc=Idf+Ids_trunc-3(IQ-Iint),pred_-2piC2_over_R,pred_report_-4piC2_over_R,D_minus_pred,Ids_tail_2piC2_over_R\n");
    for (double w : {0.45, 0.75}) {
        double R = Rdefault(w);
        Sol S = solve_at(w, 0.0, 0.01, R);
        for (double frac : {0.25, 0.375, 0.5, 0.75, 1.0}) {
            int n = (int)std::lround(frac * S.N);
            if (n % 2) n += 1;
            if (n > S.N) n = S.N;
            Diag D = diagnose(S, n);
            double Dtr = D.Idf + D.Ids_trunc - 3 * (D.IQ - D.Iint);
            double C = D.C_flux_R;
            double pr = -2 * PI * C * C / D.R;
            std::fprintf(fp, "%.4f,%.3f,%.10f,%.10e,%.10e,%.10e,%.3e,%.10e\n", w, D.R, C, Dtr, pr, 2 * pr, Dtr - pr, -pr);
            std::printf("boundary w=%.2f R'=%.2f D_trunc=%+.8e  -2piC^2/R'=%+.8e  diff=%+.2e\n", w, D.R, Dtr, pr, Dtr - pr);
        }
    }
    std::fclose(fp);
}

// Local (pointwise) trace-source check (AUDIT.md §2.6, review F3). Static, s = sigma_inf = 1, ab = ms = 0.
// Canonical trace (mostly-plus metric):  T = 2 w^2 f^2 - 2 f'^2 - sigma'^2 - 4 sigma^2 f^2   (static).
// Memo (author) form:     s Lap(sigma) = -T - (1/2) Lap(phi^2) - Lap(f^2)
// Review-F3 form:         s Lap(sigma) = -T + (1/2) Lap(phi^2) + Lap(f^2)
// All Laplacians are taken by 4th-order finite differences of r*g (Lap g = (r g)''/r), NOT via the field equations.
static void mode_trace(const std::string& out) {
    FILE* fp = std::fopen(out.c_str(), "w");
    std::fprintf(fp, "omega,h,r,Lap_sigma,minus_T,Lap_f2,Lap_phi2,resid_memo_form,resid_reviewF3_form,rel_memo,rel_reviewF3\n");
    for (double w : {0.45, 0.75}) {
        for (double h : {0.02, 0.01}) {
            Sol S = solve_at(w, 0.0, h, Rdefault(w));
            int N = S.N;
            std::vector<double> du = deriv4(S.u, h, true), dv = deriv4(S.v, h, true);
            std::vector<double> rf2(N + 1, 0.0), rphi2(N + 1, 0.0);
            for (int i = 1; i <= N; ++i) {
                double r = i * h;
                rf2[i] = S.u[i] * S.u[i] / r;    // r f^2   (odd in r)
                rphi2[i] = S.v[i] * S.v[i] / r;  // r phi^2 (odd in r), phi = -v/r
            }
            for (double rr : {0.5, 1.0, 2.0, 4.0, 8.0, 12.0}) {
                int i = (int)std::lround(rr / h);
                double r = i * h;
                double f = S.u[i] / r, s = 1.0 + S.v[i] / r;
                double fpr = (du[i] - f) / r, sp = (dv[i] - S.v[i] / r) / r;
                double T = 2 * w * w * f * f - 2 * fpr * fpr - sp * sp - 4 * s * s * f * f;
                double lap_s = d2_4(S.v, i, h) / r;
                double lap_f2 = d2_4(rf2, i, h) / r;
                double lap_p2 = d2_4(rphi2, i, h) / r;
                double res_m = lap_s - (-T - 0.5 * lap_p2 - lap_f2);
                double res_r = lap_s - (-T + 0.5 * lap_p2 + lap_f2);
                double sc = std::fabs(lap_s) + std::fabs(T) + std::fabs(lap_f2) + 0.5 * std::fabs(lap_p2);
                std::fprintf(fp, "%.2f,%.3f,%.2f,%+.10e,%+.10e,%+.10e,%+.10e,%+.3e,%+.3e,%.3e,%.3e\n", w, h, r, lap_s, -T, lap_f2, lap_p2, res_m, res_r,
                             std::fabs(res_m) / sc, std::fabs(res_r) / sc);
                std::printf("trace w=%.2f h=%.2f r=%5.2f Lap(sigma)=%+.6e resid_memo=%+.2e resid_F3=%+.2e\n", w, h, r, lap_s, res_m, res_r);
            }
        }
    }
    std::fclose(fp);
}

// r2 (review R1): pointwise check of the DEFORMED on-shell trace (static, sigma_inf = 1).
// For L = -1/2 (d sigma)^2 - |d psi|^2 - U (mostly-plus), the EOM are Box sigma = dU/dsigma, Box psi = dU/dpsi*, and
//   T = -1/2 Box sigma^2 - Box|psi|^2 + sigma dU/dsigma + 2 Re(psi* dU/dpsi*) - 4 U   (on shell).
//   alpha_b:  U = [(1-ab) sigma^2 + ab] |psi|^2      ->  correction  -2 ab f^2          (memo §3.1)
//   m_sigma:  U = sigma^2 |psi|^2 + 1/2 ms^2 phi^2   ->  correction  -ms^2 phi (1+phi)  (memo §3.2)
// Review R1 proposes the opposite sign of both corrections. T is evaluated from the profile directly as
//   T = 2 w^2 f^2 - 2 f'^2 - sigma'^2 - 4 U,
// and the Laplacians of sigma^2 and f^2 are 4th-order finite differences of r*g (no field equations used).
// Note r sigma^2 = r + 2 v + v^2 / r with v = r (sigma - 1), and (r)'' = 0.
static void mode_trace_deformed(const std::string& out) {
    FILE* fp = std::fopen(out.c_str(), "w");
    std::fprintf(fp, "case,param,omega,h,r,T,base_-half_Lap_sigma2_-Lap_f2,corr_memo,resid_memo_form,resid_reviewR1_form,rel_memo,rel_reviewR1\n");
    struct Case { const char* name; double param; double w; double R; };
    const double ab0 = 0.01;
    std::vector<Case> cases = {
        {"alpha_b", ab0, std::sqrt(ab0 + (1 - ab0) * 0.45 * 0.45), Rdefault(0.45)},
        {"alpha_b", ab0, std::sqrt(ab0 + (1 - ab0) * 0.75 * 0.75), Rdefault(0.75)},
        {"m_sigma", 0.10, 0.60, 56.0},
        {"m_sigma", 0.30, 0.60, 56.0},
    };
    for (const Case& c : cases) {
        bool isab = std::string(c.name) == "alpha_b";
        for (double h : {0.02, 0.01}) {
            Sol S;
            if (isab) {
                S = solve_at(c.w, c.param, h, c.R);
            } else {
                S = solve_at(c.w, 0.0, h, c.R);
                double mcur = 0.0;
                while (mcur < c.param - 1e-15) {
                    mcur = std::min(c.param, mcur + 0.01);
                    S.ms = mcur;
                    if (!newton(S, 100)) { std::fprintf(stderr, "m_sigma continuation failed at %g\n", mcur); std::exit(2); }
                }
            }
            int N = S.N;
            double ab = S.ab, ms = S.ms, w = S.w;
            std::vector<double> du = deriv4(S.u, h, true), dv = deriv4(S.v, h, true);
            std::vector<double> rf2(N + 1, 0.0), q(N + 1, 0.0);
            for (int i = 1; i <= N; ++i) {
                double r = i * h;
                rf2[i] = S.u[i] * S.u[i] / r;            // r f^2
                q[i] = 2 * S.v[i] + S.v[i] * S.v[i] / r;  // r sigma^2 - r
            }
            for (double rr : {0.5, 1.0, 2.0, 4.0, 8.0, 12.0}) {
                int i = (int)std::lround(rr / h);
                double r = i * h;
                double f = S.u[i] / r, s = 1.0 + S.v[i] / r, phi = -S.v[i] / r;
                double fpr = (du[i] - f) / r, sp = (dv[i] - S.v[i] / r) / r;
                double U = ((1 - ab) * s * s + ab) * f * f + 0.5 * ms * ms * phi * phi;
                double T = 2 * w * w * f * f - 2 * fpr * fpr - sp * sp - 4 * U;
                double lap_s2 = d2_4(q, i, h) / r;
                double lap_f2 = d2_4(rf2, i, h) / r;
                double base = -0.5 * lap_s2 - lap_f2;
                double corr = isab ? -2 * ab * f * f : -ms * ms * phi * (1 + phi);
                double res_m = T - (base + corr);
                double res_r = T - (base - corr);
                double sc = std::fabs(T) + 0.5 * std::fabs(lap_s2) + std::fabs(lap_f2) + std::fabs(corr);
                std::fprintf(fp, "%s,%.2f,%.8f,%.3f,%.2f,%+.10e,%+.10e,%+.10e,%+.3e,%+.3e,%.3e,%.3e\n", c.name, c.param, w, h, r, T, base, corr, res_m,
                             res_r, std::fabs(res_m) / sc, std::fabs(res_r) / sc);
                std::printf("trace_def %s=%.2f w=%.5f h=%.2f r=%5.2f T=%+.6e corr=%+.3e resid_memo=%+.2e resid_R1=%+.2e\n", c.name, c.param, w, h, r, T,
                            corr, res_m, res_r);
            }
        }
    }
    std::fclose(fp);
}

int main(int argc, char** argv) {
    std::string mode = argc > 1 ? argv[1] : "all";
    std::string dir = argc > 2 ? argv[2] : "data/lab/c1_virial";
    if (mode == "family" || mode == "all") mode_family(dir + "/family.csv");
    if (mode == "convergence" || mode == "all") mode_convergence(dir + "/convergence.csv");
    if (mode == "alpha" || mode == "all") mode_alpha(dir + "/alpha_b_control.csv");
    if (mode == "controls" || mode == "all") mode_controls(dir + "/nonsolution_controls.csv");
    if (mode == "boundary" || mode == "all") mode_boundary(dir + "/boundary_term.csv");
    if (mode == "msigma" || mode == "all") mode_msigma(dir + "/msigma_control.csv");
    if (mode == "tail" || mode == "all") mode_tail(dir + "/psi_tail.csv");
    if (mode == "trace" || mode == "all") mode_trace(dir + "/trace_local.csv");
    if (mode == "compare" || mode == "all") {
        // Same-problem cross-check against the report table §4.1 (omega values printed there, 5 decimals)
        FILE* fp = std::fopen((dir + "/compare_report_table.csv").c_str(), "w");
        print_header(fp);
        for (double w : {0.37612, 0.47403, 0.66397, 0.82982, 0.94858}) {
            Sol S = solve_at(w, 0.0, 0.01, Rdefault(w));
            Diag D = diagnose(S);
            print_row(fp, D);
            std::printf("compare w=%.5f f0=%.4f s0=%.4f Rrms=%.3f Q=%.2f E=%.2f E/Q=%.4f C=%.4f\n", w, D.f0, D.s0, D.Rrms, 2 * w * D.If2, D.E,
                        D.E / (2 * w * D.If2), D.C_flux_R);
        }
        std::fclose(fp);
    }
    if (mode == "trace_deformed" || mode == "all") mode_trace_deformed(dir + "/trace_deformed.csv");
    if (mode == "debug") {
        Sol S = solve_at(argc > 3 ? std::atof(argv[3]) : 0.66, 0.0, 0.04, 64.0, true);
        Diag D = diagnose(S);
        std::printf("ok=%d iters=%d res=%.2e f0=%.6f s0=%.6f E=%.8f Q=%.8f C=%.8f ratio-1=%.3e\n", S.ok, S.iters, S.resid, D.f0, D.s0, D.E,
                    2 * D.w * D.If2, D.C_flux_R, D.ratio - 1);
    }
    return 0;
}
