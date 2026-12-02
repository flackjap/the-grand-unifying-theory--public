// B2: independent radial solver for the stationary spherically symmetric M-FLS family
//
//   f'' + 2 f'/r = (sigma^2 - w^2) f,     sigma'' + 2 sigma'/r = 2 f^2 sigma,
//   f'(0) = sigma'(0) = 0,  f(inf) = 0,  sigma(inf) = 1
//
// (dimensionless units of docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md Sec. 3.3).
//
// Method (written independently for task B2; it does NOT reuse sim/e7_radial.cpp):
//  * Exact scaling symmetry: if (f, sigma, w) solves the system then so does
//    (L f(L r), L sigma(L r), L w).  We therefore solve an auxiliary ("hat") problem with
//    f_hat(0) = 1 and sigma_hat(0) = p (the family parameter p = sigma(0)/f(0)), shoot on
//    w_hat by bisection, read off A = sigma_hat(inf), and rescale with L = 1/A so that
//    sigma(inf) = 1.  This maps p in (0, inf) onto the physical branch.
//  * Integrator: adaptive embedded Dormand-Prince 5(4) (own implementation), or the same
//    5th-order formula with a fixed step (for step-size controls).  The integrals Q, E,
//    R_rms, C are carried as extra ODE components (quadrature-as-ODE).
//  * Start at r0 > 0 with the regular Taylor series; stop where f/f(0) < thr with f' < 0.
//    Tail beyond the cut radius r_c (LEADING-ORDER quadrature, see the note Sec. 3):
//      - sigma: source-free approximation sigma = A - C/r (the f^2 sigma source beyond r_c is
//        neglected); A = sigma + r sigma', C = r^2 sigma' read off at r_c.
//      - f: model profile f = f_c (r_c/r) exp(-kappa (r - r_c)), kappa^2 = A^2 - w^2.  The moments
//        int r^2 f^2 and int r^4 f^2 are EXACT for that profile; int r^2 f'^2 keeps only the
//        kappa^2 term (the omitted 2 kappa/r + 1/r^2 part is <= base (2 kappa/r_c + 1/r_c^2));
//        int r^2 sigma^2 f^2 and int r^2 sigma f^2 use sigma ~= A (leading order).
//  * Shooting classification: f <= 0 before decaying  -> w too large ("OVER");
//                             f' > 0 while f > 0      -> w too small ("UNDER");
//    r > r_max ("RMAX") or step collapse / step limit ("FAIL") are integration failures.  They
//    are NOT classified; they are counted (Sol::n_unclass) and make a solution invalid.
//
// Build:  clang++ -O2 -std=c++17 sim/lab/b2_mfls_branch.cpp -o b2_mfls_branch
// Modes (see research/track-b/B2_MFLS_BRANCH_CRITERIA.md for the exact commands):
//   selftest | point <p> | branch | refine [N] | match | conv | scan <p> | sn | lowp | subn
//
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <vector>
#include <algorithm>

static const double PI = 3.14159265358979323846;
enum { NV = 10 };
// y: 0 f, 1 f', 2 s, 3 s', 4 J_f2=int r^2 f^2, 5 J_r2f2=int r^4 f^2, 6 J_fp2=int r^2 f'^2,
//    7 J_sp2=int r^2 s'^2, 8 J_s2f2=int r^2 s^2 f^2, 9 J_sf2=int r^2 s f^2

struct Opts {
    double rtol = 1e-11;   // adaptive relative tolerance
    double thr = 1e-6;     // cut where f/f(0) < thr
    double r0fac = 1e-4;   // start radius factor
    double hfix = 0.0;     // >0: fixed step in hat units (overrides adaptive)
    int bisect_max = 200;  // max bisection iterations
    double btol = 0.0;     // relative bisection tolerance (0 = to machine precision)
    bool sn = false;       // Schroedinger-Newton system instead of M-FLS
};

enum Outcome { OVER = 1, UNDER = 2, CUT = 3, RMAX = 4, FAIL = 5 };
static long g_collapse = 0, g_rmax = 0, g_steplim = 0;  // diagnostics
static void report_diag() {
    std::fprintf(stderr, "[diag] step-size collapses=%ld, r_max hits=%ld, step-limit hits=%ld\n", g_collapse, g_rmax,
                 g_steplim);
}

static void rhs(double r, const double* y, double w, bool sn, double* d) {
    double f = y[0], fp = y[1], s = y[2], sp = y[3];
    d[0] = fp;
    d[2] = sp;
    if (!sn) {
        d[1] = (s * s - w * w) * f - 2.0 * fp / r;
        d[3] = 2.0 * f * f * s - 2.0 * sp / r;
    } else {
        // SN auxiliary: u'' + 2u'/r = (2 v - lam) u, v'' + 2v'/r = 2 u^2 (here s plays v, w plays lam)
        d[1] = (2.0 * s - w) * f - 2.0 * fp / r;
        d[3] = 2.0 * f * f - 2.0 * sp / r;
    }
    double r2 = r * r;
    d[4] = r2 * f * f;
    d[5] = r2 * r2 * f * f;
    d[6] = r2 * fp * fp;
    d[7] = r2 * sp * sp;
    d[8] = r2 * s * s * f * f;
    d[9] = r2 * s * f * f;
}

// error scale per component
static void scales(const double* y, const double* yn, double rtol, double* sc) {
    auto m = [](double a, double b) { return std::max(std::fabs(a), std::fabs(b)); };
    double af = m(y[0], yn[0]), afp = m(y[1], yn[1]), as = m(y[2], yn[2]), asp = m(y[3], yn[3]);
    sc[0] = rtol * std::max(af, 1e-14);
    sc[1] = rtol * std::max(afp, af);
    sc[2] = rtol * std::max(as, 1e-300);
    sc[3] = rtol * std::max(asp, as);
    for (int i = 4; i < NV; ++i) sc[i] = rtol * std::max(m(y[i], yn[i]), 1e-300);
    for (int i = 0; i < NV; ++i) sc[i] = std::max(sc[i], 1e-300);  // avoid 0/0 when a component is identically 0
}

// One Dormand-Prince 5(4) step. Returns weighted RMS error norm.
static double dp_step(double r, const double* y, double h, double w, bool sn, double rtol, double* yout) {
    static const double c2 = 1.0 / 5, c3 = 3.0 / 10, c4 = 4.0 / 5, c5 = 8.0 / 9;
    static const double a21 = 1.0 / 5;
    static const double a31 = 3.0 / 40, a32 = 9.0 / 40;
    static const double a41 = 44.0 / 45, a42 = -56.0 / 15, a43 = 32.0 / 9;
    static const double a51 = 19372.0 / 6561, a52 = -25360.0 / 2187, a53 = 64448.0 / 6561, a54 = -212.0 / 729;
    static const double a61 = 9017.0 / 3168, a62 = -355.0 / 33, a63 = 46732.0 / 5247, a64 = 49.0 / 176,
                        a65 = -5103.0 / 18656;
    static const double b1 = 35.0 / 384, b3 = 500.0 / 1113, b4 = 125.0 / 192, b5 = -2187.0 / 6784, b6 = 11.0 / 84;
    static const double e1 = 71.0 / 57600, e3 = -71.0 / 16695, e4 = 71.0 / 1920, e5 = -17253.0 / 339200,
                        e6 = 22.0 / 525, e7 = -1.0 / 40;
    double k1[NV], k2[NV], k3[NV], k4[NV], k5[NV], k6[NV], k7[NV], t[NV];
    rhs(r, y, w, sn, k1);
    for (int i = 0; i < NV; ++i) t[i] = y[i] + h * a21 * k1[i];
    rhs(r + c2 * h, t, w, sn, k2);
    for (int i = 0; i < NV; ++i) t[i] = y[i] + h * (a31 * k1[i] + a32 * k2[i]);
    rhs(r + c3 * h, t, w, sn, k3);
    for (int i = 0; i < NV; ++i) t[i] = y[i] + h * (a41 * k1[i] + a42 * k2[i] + a43 * k3[i]);
    rhs(r + c4 * h, t, w, sn, k4);
    for (int i = 0; i < NV; ++i) t[i] = y[i] + h * (a51 * k1[i] + a52 * k2[i] + a53 * k3[i] + a54 * k4[i]);
    rhs(r + c5 * h, t, w, sn, k5);
    for (int i = 0; i < NV; ++i)
        t[i] = y[i] + h * (a61 * k1[i] + a62 * k2[i] + a63 * k3[i] + a64 * k4[i] + a65 * k5[i]);
    rhs(r + h, t, w, sn, k6);
    for (int i = 0; i < NV; ++i)
        yout[i] = y[i] + h * (b1 * k1[i] + b3 * k3[i] + b4 * k4[i] + b5 * k5[i] + b6 * k6[i]);
    rhs(r + h, yout, w, sn, k7);
    double sc[NV];
    scales(y, yout, rtol, sc);
    double err = 0.0;
    for (int i = 0; i < NV; ++i) {
        double e = h * (e1 * k1[i] + e3 * k3[i] + e4 * k4[i] + e5 * k5[i] + e6 * k6[i] + e7 * k7[i]);
        double q = e / sc[i];
        err += q * q;
    }
    return std::sqrt(err / NV);
}

struct Traj {
    Outcome out;
    double r;        // final radius (hat units)
    double y[NV];    // final state
    long nsteps;
    double fmin;     // smallest f/f0 reached
};

// Integrate from the origin.  p = sigma_hat(0) (or v(0)=0 for SN), f_hat(0)=1.
// stop_at_cut: stop when f < thr (with f' < 0).
static Traj integrate(double p, double w, const Opts& o, bool stop_at_cut, double scale_hint) {
    Traj T;
    double scale = std::max({1.0, std::fabs(w), std::fabs(p), scale_hint});
    double r = o.r0fac / scale;
    double y[NV];
    double r2 = r * r, r3 = r2 * r, r5 = r3 * r2;
    if (!o.sn) {
        double a = p * p - w * w;
        y[0] = 1.0 + a * r2 / 6.0;
        y[1] = a * r / 3.0;
        y[2] = p * (1.0 + r2 / 3.0);
        y[3] = 2.0 * p * r / 3.0;
        y[4] = r3 / 3.0;
        y[5] = r5 / 5.0;
        y[6] = a * a * r5 / 45.0;
        y[7] = 4.0 * p * p / 9.0 * r5 / 5.0;
        y[8] = p * p * r3 / 3.0;
        y[9] = p * r3 / 3.0;
    } else {
        double a = -w;  // u'' coefficient at origin: 2v(0) - lam = -lam
        y[0] = 1.0 + a * r2 / 6.0;
        y[1] = a * r / 3.0;
        y[2] = r2 / 3.0;  // v = r^2/3 (v(0)=0, v''+2v'/r = 2)
        y[3] = 2.0 * r / 3.0;
        y[4] = r3 / 3.0;
        y[5] = r5 / 5.0;
        y[6] = a * a * r5 / 45.0;
        y[7] = 4.0 / 9.0 * r5 / 5.0;
        y[8] = 0.0;
        y[9] = 0.0;
    }
    double h = (o.hfix > 0) ? o.hfix : 1e-3 / scale;
    double rmax = 1e5 / std::max(1e-3, std::min(1.0, scale));
    long n = 0;
    double fmin = 1.0;
    double yn[NV];
    while (true) {
        if (r > rmax) { T.out = RMAX; ++g_rmax; break; }
        double err = dp_step(r, y, h, w, o.sn, o.rtol, yn);
        if (o.hfix > 0 || err <= 1.0) {
            // accept
            if (yn[0] <= 0.0) { T.out = OVER; break; }
            if (yn[1] > 0.0 && yn[0] > 0.0) { T.out = UNDER; break; }
            r += h;
            std::memcpy(y, yn, sizeof(y));
            ++n;
            fmin = std::min(fmin, y[0]);
            if (stop_at_cut && y[0] < o.thr && y[1] < 0.0) { T.out = CUT; break; }
            if (o.hfix <= 0) {
                double fac = (err > 0) ? 0.9 * std::pow(err, -0.2) : 5.0;
                h *= std::min(5.0, std::max(0.2, fac));
            }
        } else {
            if (!(err == err)) { h *= 0.1; continue; }  // NaN guard
            double fac = 0.9 * std::pow(err, -0.2);
            h *= std::max(0.1, fac);
        }
        if (h < 1e-14 * std::max(r, 1e-300)) { T.out = FAIL; ++g_collapse; break; }  // step-size collapse guard
        if (n > 50000000) { T.out = FAIL; ++g_steplim; break; }
    }
    T.r = r;
    std::memcpy(T.y, y, sizeof(y));
    T.nsteps = n;
    T.fmin = fmin;
    return T;
}

struct Sol {
    double p, what, A, w, sigma0, f0, Q, E, EQ, Rrms, C, vir_C, vir_s, vir_Q;
    double IQ, Idf, Ids, Iint, rc_phys, fc, tailfrac;
    int cut_ok, nbis;
    int n_unclass;   // shooting integrations ending in RMAX or FAIL (not classifiable as OVER/UNDER)
    int final_out;   // Outcome of the final (cut) integration
    long nsteps;
};

static Sol solve(double p, const Opts& o) {
    Sol S{};
    S.p = p;
    S.n_unclass = 0;
    double lo = 0.0, hi = 1.0 + 2.0 * p;
    // ensure hi is OVER
    for (int k = 0; k < 200; ++k) {
        Traj t = integrate(p, hi, o, false, 0.0);
        if (t.out == OVER) break;
        if (t.out != UNDER) ++S.n_unclass;  // integration failure: counted, never silently classified
        lo = hi;
        hi *= 2.0;
    }
    int it = 0;
    for (; it < o.bisect_max; ++it) {
        double mid = 0.5 * (lo + hi);
        if (mid <= lo || mid >= hi) break;
        if (o.btol > 0 && (hi - lo) < o.btol * hi) break;
        Traj t = integrate(p, mid, o, false, 0.0);
        if (t.out == OVER) hi = mid;
        else {
            // UNDER moves lo.  RMAX/FAIL also move lo (so the bisection terminates) but are counted in
            // n_unclass, and any solution with n_unclass > 0 is reported as invalid.
            if (t.out != UNDER) ++S.n_unclass;
            lo = mid;
        }
    }
    S.nbis = it;
    double w = lo;  // UNDER side
    Traj t = integrate(p, w, o, true, 0.0);
    S.final_out = t.out;
    S.cut_ok = (t.out == CUT) ? 1 : 0;
    S.nsteps = t.nsteps;
    double r = t.r, *y = t.y;
    double A = y[2] + r * y[3];
    double C = r * r * y[3];
    double J[NV];
    std::memcpy(J, y, sizeof(J));
    // analytic tails beyond r_c (leading-order quadrature; see header comment)
    double kap2 = A * A - w * w;
    double kap = kap2 > 0 ? std::sqrt(kap2) : 0.0;
    double fc = y[0];
    double tf2 = 0.0;
    if (kap > 0) {
        double base = fc * fc * r * r / (2.0 * kap);           // int_{rc}^inf r^2 f^2 dr, exact for the profile
        tf2 = base;
        J[4] += base;
        J[5] += base * (r * r + r / kap + 0.5 / (kap * kap));  // int r^4 f^2, exact for the profile
        J[6] += kap * kap * base;                              // int r^2 f'^2, kappa^2 term only
        J[8] += A * A * base;                                  // sigma ~= A in the tail
        J[9] += A * base;
    }
    J[7] += C * C / r;
    S.tailfrac = tf2 / J[4];
    double Jf2 = 4 * PI * J[4], Jr2f2 = 4 * PI * J[5], Jfp2 = 4 * PI * J[6], Jsp2 = 4 * PI * J[7],
           Js2f2 = 4 * PI * J[8];
    S.what = w;
    S.A = A;
    S.w = w / A;
    S.sigma0 = p / A;
    S.f0 = 1.0 / A;
    S.Q = 2.0 * w * Jf2;
    S.IQ = w * w * Jf2 / A;
    S.Idf = Jfp2 / A;
    S.Ids = 0.5 * Jsp2 / A;
    S.Iint = Js2f2 / A;
    S.E = S.IQ + S.Idf + S.Ids + S.Iint;
    S.EQ = S.E / S.Q;
    S.Rrms = A * std::sqrt(Jr2f2 / Jf2);
    S.C = C;  // C_tilde = C_hat (scale invariant)
    S.vir_C = 4 * PI * S.C / S.E;
    S.vir_s = S.Ids / (2.0 * S.Idf);
    S.vir_Q = S.IQ / (S.Idf + S.Iint);
    S.rc_phys = r * A;
    S.fc = fc;
    return S;
}

static Opts parse_opts(int argc, char** argv, int start) {
    Opts o;
    for (int i = start; i + 1 < argc; i += 2) {
        std::string k = argv[i];
        double v = std::atof(argv[i + 1]);
        if (k == "--rtol") o.rtol = v;
        else if (k == "--thr") o.thr = v;
        else if (k == "--r0fac") o.r0fac = v;
        else if (k == "--hfix") o.hfix = v;
        else if (k == "--btol") o.btol = v;
    }
    return o;
}

static void print_header(FILE* fp) {
    std::fprintf(fp,
                 "p,omega,sigma0,f0,Q,E,E_over_Q,R_rms,C_sigma,vir_4piC_over_E,vir_Ids_over_2Idf,"
                 "vir_IQ_over_Idf_plus_Iint,I_Q,I_df,I_ds,I_int,r_cut,f_cut_rel,tail_frac_f2,cut_ok,nbisect,"
                 "n_unclassified\n");
}
static void print_sol(FILE* fp, const Sol& S) {
    std::fprintf(fp,
                 "%.10e,%.12f,%.10e,%.10f,%.10f,%.10f,%.10f,%.8f,%.10f,%.12f,%.12f,%.12f,%.10f,%.10f,%.10f,%.10f,"
                 "%.4f,%.3e,%.3e,%d,%d,%d\n",
                 S.p, S.w, S.sigma0, S.f0, S.Q, S.E, S.EQ, S.Rrms, S.C, S.vir_C, S.vir_s, S.vir_Q, S.IQ, S.Idf,
                 S.Ids, S.Iint, S.rc_phys, S.fc, S.tailfrac, S.cut_ok, S.nbis, S.n_unclass);
}

struct Deriv {
    double dQdw, dEdw, resid, resid_rel, dwdlnp, dQdlnp;
    int cut_ok_p, cut_ok_m;  // did the two stencil solves (p e^{+delta}, p e^{-delta}) reach their cut?
    int unclass_pm;          // unclassified shooting integrations in the two stencil solves
};
// A point is "valid" only if the central solve and both stencil solves reached the cut and no shooting
// integration ended in RMAX/FAIL.  Precision summaries use valid points only.
static int is_valid(const Sol& S, const Deriv& D) {
    return (S.cut_ok && D.cut_ok_p && D.cut_ok_m && S.n_unclass == 0 && D.unclass_pm == 0) ? 1 : 0;
}
static Deriv local_deriv(double p, double delta, const Opts& o, const Sol& S0) {
    Sol Sp = solve(p * std::exp(delta), o);
    Sol Sm = solve(p * std::exp(-delta), o);
    Deriv D;
    D.cut_ok_p = Sp.cut_ok;
    D.cut_ok_m = Sm.cut_ok;
    D.unclass_pm = Sp.n_unclass + Sm.n_unclass;
    double dw = Sp.w - Sm.w;
    D.dQdw = (Sp.Q - Sm.Q) / dw;
    D.dEdw = (Sp.E - Sm.E) / dw;
    D.dwdlnp = dw / (2 * delta);
    D.dQdlnp = (Sp.Q - Sm.Q) / (2 * delta);
    // identity dE/dw = w dQ/dw, evaluated as derivatives w.r.t. ln p to avoid dividing by dw
    double dEdl = (Sp.E - Sm.E) / (2 * delta);
    double dQdl = D.dQdlnp;
    D.resid = D.dEdw - S0.w * D.dQdw;
    D.resid_rel = (dEdl - S0.w * dQdl) / std::fabs(dEdl);
    return D;
}

// Branch grid in ln p.
static std::vector<double> branch_grid() {
    std::vector<double> lp;
    // deep low-p end (sigma(0) -> 0): p from 1e-200 to 1e-3, coarse in ln p
    double deep[] = {1e-200, 1e-150, 1e-100, 1e-80, 1e-60, 1e-50, 1e-40, 1e-30, 1e-25, 1e-20, 1e-16,
                     1e-13, 1e-10, 1e-8, 1e-7, 1e-6, 1e-5, 3e-5, 1e-4, 3e-4, 1e-3, 2e-3, 5e-3};
    for (double v : deep) lp.push_back(v);
    // main body: log-uniform from 1e-2 to 3e2 (filled densely)
    int N = 100;
    double a = std::log(1e-2), b = std::log(3e2);
    for (int i = 0; i <= N; ++i) lp.push_back(std::exp(a + (b - a) * i / N));
    // high-omega end (omega -> 1): log-uniform from p = 3e2 to 3e4 (24 more points)
    int M = 24;
    double c = std::log(3e2), e = std::log(3e4);
    for (int i = 1; i <= M; ++i) lp.push_back(std::exp(c + (e - c) * i / M));
    return lp;
}

static const char* BRANCH_HEADER =
    "p,omega,sigma0,f0,Q,E,E_over_Q,R_rms,C_sigma,vir_4piC_over_E,vir_Ids_over_2Idf,"
    "vir_IQ_over_Idf_plus_Iint,dQ_domega_local,dE_domega_local,dE_minus_w_dQ,"
    "dE_minus_w_dQ_rel,domega_dlnp,dQ_domega_grid,r_cut,cut_ok,nbisect,"
    "cut_ok_plus,cut_ok_minus,n_unclassified,valid\n";

static void print_branch_row(const Sol& S, const Deriv& D, double g) {
    std::printf("%.6e,%.12f,%.6e,%.10f,%.10f,%.10f,%.10f,%.8f,%.10f,%.12f,%.12f,%.12f,%.8f,%.8f,%.3e,%.3e,"
                "%.8e,%.8f,%.4f,%d,%d,%d,%d,%d,%d\n",
                S.p, S.w, S.sigma0, S.f0, S.Q, S.E, S.EQ, S.Rrms, S.C, S.vir_C, S.vir_s, S.vir_Q, D.dQdw, D.dEdw,
                D.resid, D.resid_rel, D.dwdlnp, g, S.rc_phys, S.cut_ok, S.nbis, D.cut_ok_p, D.cut_ok_m,
                S.n_unclass + D.unclass_pm, is_valid(S, D));
    std::fflush(stdout);
}

// Solve on a grid of p (increasing), with the local centered derivative and a grid-based nonuniform
// centered derivative dQ/dw (3-point Lagrange in omega) as an independent cross-check.
static void print_branch(const std::vector<double>& grid, double delta, const Opts& o) {
    std::vector<Sol> sols;
    std::vector<Deriv> ders;
    for (double p : grid) {
        Sol S = solve(p, o);
        Deriv D = local_deriv(p, delta, o, S);
        sols.push_back(S);
        ders.push_back(D);
    }
    std::printf("%s", BRANCH_HEADER);
    size_t n = sols.size();
    for (size_t i = 0; i < n; ++i) {
        double g = NAN;
        if (i > 0 && i + 1 < n) {
            double x0 = sols[i - 1].w, x1 = sols[i].w, x2 = sols[i + 1].w;
            double y0 = sols[i - 1].Q, y1 = sols[i].Q, y2 = sols[i + 1].Q;
            g = y0 * (x1 - x2) / ((x0 - x1) * (x0 - x2)) + y1 * (2 * x1 - x0 - x2) / ((x1 - x0) * (x1 - x2)) +
                y2 * (x1 - x0) / ((x2 - x0) * (x2 - x1));
        }
        print_branch_row(sols[i], ders[i], g);
    }
}

int main(int argc, char** argv) {
    std::atexit(report_diag);
    if (argc < 2) {
        std::fprintf(stderr, "usage: %s selftest|point p|branch|refine [N]|match|conv|prec|scan p [N wfac]|sn|lowp|subn [--rtol x --thr x ...]\n",
                     argv[0]);
        return 1;
    }
    std::string mode = argv[1];
    if (mode == "selftest") {
        // sigma = 0 (p = 0) => f = sin(w r)/(w r): check integrator + series start
        Opts o = parse_opts(argc, argv, 2);
        double w = 1.0;
        // integrate to r = 3 (before the zero at pi) using a modified call: use cut with thr large
        Opts o2 = o;
        o2.thr = std::sin(3.0) / 3.0;  // f(3)
        Traj t = integrate(0.0, w, o2, true, 0.0);
        double r = t.r;
        double fex = std::sin(r) / r, fpex = (r * std::cos(r) - std::sin(r)) / (r * r);
        double Jex = r / 2.0 - std::sin(2 * r) / 4.0;
        std::printf("selftest rtol=%.1e r=%.6f f=%.15f exact=%.15f relerr=%.2e | f'=%.15f exact=%.15f | "
                    "J_f2=%.15f exact=%.15f relerr=%.2e steps=%ld\n",
                    o.rtol, r, t.y[0], fex, std::fabs(t.y[0] / fex - 1), t.y[1], fpex, t.y[4], Jex,
                    std::fabs(t.y[4] / Jex - 1), t.nsteps);
        return 0;
    }
    if (mode == "point") {
        double p = std::atof(argv[2]);
        Opts o = parse_opts(argc, argv, 3);
        Sol S = solve(p, o);
        print_header(stdout);
        print_sol(stdout, S);
        return 0;
    }
    if (mode == "branch" || mode == "refine" || mode == "lowp") {
        // branch: 148-point grid over the whole branch; refine: N log-uniform points in p in [3e-3, 20]
        // (omega ~ 0.21..0.95, the source interval); lowp: p = 10^-k, k = 2..300 (sigma(0) -> 0).
        int argstart = 2;
        int Nref = 600;
        if (mode == "refine" && argc > 2 && argv[2][0] != '-') { Nref = std::atoi(argv[2]); argstart = 3; }
        Opts o = parse_opts(argc, argv, argstart);
        double delta = 1e-3;
        for (int i = argstart; i + 1 < argc; i += 2)
            if (std::string(argv[i]) == "--delta") delta = std::atof(argv[i + 1]);
        std::vector<double> grid;
        if (mode == "branch") grid = branch_grid();
        else if (mode == "refine") {
            double a = std::log(3e-3), b = std::log(20.0);
            for (int i = 0; i < Nref; ++i) grid.push_back(std::exp(a + (b - a) * i / (Nref - 1)));
        } else {
            for (int k = 2; k <= 300; k += (k < 20 ? 1 : (k < 100 ? 10 : 50))) grid.push_back(std::pow(10.0, -k));
            std::reverse(grid.begin(), grid.end());  // increasing p, i.e. increasing omega
        }
        print_branch(grid, delta, o);
        return 0;
    }
    if (mode == "subn") {
        // Subnormal / near-underflow control at the deep low-omega end (finite test only): sigma_hat(0) = p is
        // below or near the smallest normal double (2.2e-308).  Precision near the origin is reduced.
        double ps[] = {1e-300, 1e-304, 1e-306, 1e-308, 1e-310, 1e-312};
        double rt[] = {1e-10, 1e-11, 1e-12};
        std::printf("rtol,%s", BRANCH_HEADER);
        for (double r : rt) {
            Opts o;
            o.rtol = r;
            for (double p : ps) {
                Sol S = solve(p, o);
                Deriv D = local_deriv(p, 1e-3, o, S);
                std::printf("%.0e,", r);
                print_branch_row(S, D, NAN);
            }
        }
        return 0;
    }
    if (mode == "match") {
        // find p such that omega(p) equals each source-table omega; omega(p) is increasing (checked in branch)
        Opts o = parse_opts(argc, argv, 2);
        double targets[] = {0.21853, 0.37612, 0.47403, 0.66397, 0.82982, 0.94858};
        std::printf("omega_target,p,omega,sigma0,f0,R_rms,Q,E,E_over_Q,vir_4piC_over_E,vir_Ids_over_2Idf,"
                    "dQ_domega_local,dE_minus_w_dQ_rel,valid\n");
        for (double wt : targets) {
            double a = std::log(1e-12), b = std::log(1e4);
            for (int it = 0; it < 80; ++it) {
                double m = 0.5 * (a + b);
                Sol S = solve(std::exp(m), o);
                if (S.w < wt) a = m;
                else b = m;
            }
            double p = std::exp(0.5 * (a + b));
            Sol S = solve(p, o);
            Deriv D = local_deriv(p, 1e-3, o, S);
            std::printf("%.5f,%.10e,%.8f,%.6f,%.6f,%.5f,%.5f,%.5f,%.6f,%.9f,%.9f,%.4f,%.2e,%d\n", wt, p, S.w,
                        S.sigma0, S.f0, S.Rrms, S.Q, S.E, S.EQ, S.vir_C, S.vir_s, D.dQdw, D.resid_rel,
                        is_valid(S, D));
            std::fflush(stdout);
        }
        return 0;
    }
    if (mode == "conv") {
        // convergence controls at representative p values
        double ps[] = {1e-40, 1e-6, 3.7e-3, 0.0909, 0.4, 2.1, 15.0, 300.0};
        struct Set { const char* name; double rtol, thr, r0fac, hfix, btol, delta; };
        std::vector<Set> sets = {
            {"base", 1e-11, 1e-6, 1e-4, 0, 0, 1e-3},
            {"rtol1e-8", 1e-8, 1e-6, 1e-4, 0, 0, 1e-3},
            {"rtol1e-9", 1e-9, 1e-6, 1e-4, 0, 0, 1e-3},
            {"rtol1e-10", 1e-10, 1e-6, 1e-4, 0, 0, 1e-3},
            {"rtol1e-12", 1e-12, 1e-6, 1e-4, 0, 0, 1e-3},
            {"thr1e-3", 1e-11, 1e-3, 1e-4, 0, 0, 1e-3},
            {"thr1e-4", 1e-11, 1e-4, 1e-4, 0, 0, 1e-3},
            {"thr1e-5", 1e-11, 1e-5, 1e-4, 0, 0, 1e-3},
            {"thr1e-7", 1e-11, 1e-7, 1e-4, 0, 0, 1e-3},
            {"r0fac1e-3", 1e-11, 1e-6, 1e-3, 0, 0, 1e-3},
            {"r0fac1e-6", 1e-11, 1e-6, 1e-6, 0, 0, 1e-3},
            {"btol1e-6", 1e-11, 1e-6, 1e-4, 0, 1e-6, 1e-3},
            {"btol1e-10", 1e-11, 1e-6, 1e-4, 0, 1e-10, 1e-3},
            {"delta1e-2", 1e-11, 1e-6, 1e-4, 0, 0, 1e-2},
            {"delta1e-4", 1e-11, 1e-6, 1e-4, 0, 0, 1e-4},
        };
        std::printf("p,setting,omega,Q,E,E_over_Q,dQ_domega,dE_minus_w_dQ_rel,vir_4piC_over_E,vir_Ids_over_2Idf,"
                    "r_cut,cut_ok,cut_ok_plus,cut_ok_minus,n_unclassified,valid\n");
        for (double p : ps) {
            for (auto& st : sets) {
                Opts o;
                o.rtol = st.rtol; o.thr = st.thr; o.r0fac = st.r0fac; o.hfix = st.hfix; o.btol = st.btol;
                Sol S = solve(p, o);
                Deriv D = local_deriv(p, st.delta, o, S);
                std::printf("%.4e,%s,%.12f,%.10f,%.10f,%.10f,%.8f,%.2e,%.12f,%.12f,%.3f,%d,%d,%d,%d,%d\n", p, st.name,
                            S.w, S.Q, S.E, S.EQ, D.dQdw, D.resid_rel, S.vir_C, S.vir_s, S.rc_phys, S.cut_ok,
                            D.cut_ok_p, D.cut_ok_m, S.n_unclass + D.unclass_pm, is_valid(S, D));
                std::fflush(stdout);
            }
            // fixed-step controls: step in hat units chosen relative to the base cut radius
            Opts ob;
            Sol Sb = solve(p, ob);
            double rch = Sb.rc_phys / Sb.A;
            for (int k : {400, 800, 1600, 3200}) {
                Opts o;
                o.hfix = rch / k;
                Sol S = solve(p, o);
                Deriv D = local_deriv(p, 1e-3, o, S);
                std::printf("%.4e,hfix_rc/%d,%.12f,%.10f,%.10f,%.10f,%.8f,%.2e,%.12f,%.12f,%.3f,%d,%d,%d,%d,%d\n", p,
                            k, S.w, S.Q, S.E, S.EQ, D.dQdw, D.resid_rel, S.vir_C, S.vir_s, S.rc_phys, S.cut_ok,
                            D.cut_ok_p, D.cut_ok_m, S.n_unclass + D.unclass_pm, is_valid(S, D));
                std::fflush(stdout);
            }
        }
        return 0;
    }
    if (mode == "prec") {
        // r2 precision control (review B2-R1-01, -02, -05).  For each p: base settings and four variations
        // (rtol 1e-12; thr 3e-7; delta 3e-4; all three together).  Rows tagged "endpoint" are the exact
        // interval ends omega = 0.22 and 0.95 (p found by bisection at base settings, then held fixed for all
        // settings so the comparison is at equal p).  Also archives tail_frac_f2 / f_cut_rel / cut_ok so the
        // tail-fraction statement is tied to the cut status.  Empirical changes only, NOT certified bounds.
        struct Set { const char* name; double rtol, thr, delta; };
        std::vector<Set> sets = {{"base", 1e-11, 1e-6, 1e-3},
                                 {"rtol1e-12", 1e-12, 1e-6, 1e-3},
                                 {"thr3e-7", 1e-11, 3e-7, 1e-3},
                                 {"delta3e-4", 1e-11, 1e-6, 3e-4},
                                 {"tight", 1e-12, 3e-7, 3e-4}};
        std::vector<std::pair<std::string, double>> pts;
        for (double wt : {0.22, 0.95}) {
            Opts o;
            double a = std::log(1e-12), b = std::log(1e4);
            for (int it = 0; it < 90; ++it) {
                double m = 0.5 * (a + b);
                Sol S = solve(std::exp(m), o);
                if (S.w < wt) a = m;
                else b = m;
            }
            pts.push_back({wt < 0.5 ? "endpoint_0.22" : "endpoint_0.95", std::exp(0.5 * (a + b))});
        }
        for (double p : {1e-312, 1e-300, 1e-200, 1e-100, 1e-40, 1e-10, 1e-4, 1e-3, 3e-3, 0.0909, 0.1, 2.1, 20.0,
                         30.0, 300.0, 3e4})
            pts.push_back({"grid", p});
        std::printf("tag,p,setting,omega,Q,E,E_over_Q,dQ_domega,domega_dlnp,dE_minus_w_dQ_rel,r_cut,f_cut_rel,"
                    "tail_frac_f2,cut_ok,cut_ok_plus,cut_ok_minus,n_unclassified,valid\n");
        for (auto& pt : pts) {
            for (auto& st : sets) {
                Opts o;
                o.rtol = st.rtol; o.thr = st.thr;
                Sol S = solve(pt.second, o);
                Deriv D = local_deriv(pt.second, st.delta, o, S);
                std::printf("%s,%.12e,%s,%.15f,%.12f,%.12f,%.15f,%.10e,%.10e,%.3e,%.4f,%.3e,%.3e,%d,%d,%d,%d,%d\n",
                            pt.first.c_str(), pt.second, st.name, S.w, S.Q, S.E, S.EQ, D.dQdw, D.dwdlnp,
                            D.resid_rel, S.rc_phys, S.fc, S.tailfrac, S.cut_ok, D.cut_ok_p, D.cut_ok_m,
                            S.n_unclass + D.unclass_pm, is_valid(S, D));
                std::fflush(stdout);
            }
        }
        return 0;
    }
    if (mode == "scan") {
        // count ground-state (nodeless) solutions at fixed p by scanning w_hat
        double p = std::atof(argv[2]);
        int N = (argc > 3) ? std::atoi(argv[3]) : 4000;
        double wfac = (argc > 4) ? std::atof(argv[4]) : 3.0;  // window: w_hat in (0, wfac * w_hat*]
        Opts o;
        Sol S = solve(p, o);
        double wmax = std::max(wfac * S.what, 2.0 * S.A);  // window always reaches beyond sigma_hat(inf)
        // Transition counts are numerical observations at this resolution: sign changes of the shooting
        // outcome closer together than wmax/N, or outside (0, wmax], are not detected.
        int prev = 0, n_uo = 0, n_ou = 0, n_unc = 0;
        double wfirst = NAN;
        for (int i = 1; i <= N; ++i) {
            double w = wmax * i / N;
            Traj t = integrate(p, w, o, false, 0.0);
            if (t.out != OVER && t.out != UNDER) { ++n_unc; continue; }  // unclassified: skipped and counted
            int c = (t.out == OVER) ? 1 : 2;
            if (prev == 2 && c == 1) { ++n_uo; if (std::isnan(wfirst)) wfirst = w; }
            if (prev == 1 && c == 2) ++n_ou;
            prev = c;
        }
        std::printf("%.6e,%.10f,%.10f,%.10f,%g,%d,%d,%d,%.10f,%d\n", p, S.w, S.what, S.A, wfac, N, n_uo, n_ou, wfirst,
                    n_unc);
        return 0;
    }
    if (mode == "sn") {
        // Schroedinger-Newton ground state: u'' + 2u'/r = (1 - 2 s) u, s'' + 2 s'/r = -2 u^2, s(inf)=0.
        // auxiliary: u(0)=1, v = s(0) - s (v(0)=0): u'' = (2v - lam) u, v'' = 2u^2; shoot lam.
        Opts o = parse_opts(argc, argv, 2);
        o.sn = true;
        double lo = 0.0, hi = 1.0;
        for (int k = 0; k < 100; ++k) {
            Traj t = integrate(0.0, hi, o, false, 0.0);
            if (t.out == OVER) break;
            lo = hi; hi *= 2;
        }
        for (int it = 0; it < 200; ++it) {
            double mid = 0.5 * (lo + hi);
            if (mid <= lo || mid >= hi) break;
            Traj t = integrate(0.0, mid, o, false, 0.0);
            if (t.out == OVER) hi = mid; else lo = mid;
        }
        Traj t = integrate(0.0, lo, o, true, 0.0);
        double r = t.r;
        double vinf = t.y[2] + r * t.y[3];
        double a = 2.0 * vinf - lo;  // u'' = (a - 2 s) u
        double kap = std::sqrt(a);
        double base = t.y[0] * t.y[0] * r * r / (2 * kap);
        double N0 = 4 * PI * (t.y[4] + base), T0 = 4 * PI * (t.y[6] + kap * kap * base);
        double mu = 1.0 / std::sqrt(a);
        double N = mu * N0, Tn = mu * mu * mu * T0;
        std::printf("SN ground state: lam=%.12f a=%.12f N=int u^2=%.10f T=int|grad u|^2=%.10f T/N=%.10f "
                    "u(0)=%.10f s(0)=%.10f cut_ok=%d\n",
                    lo, a, N, Tn, Tn / N, mu * mu, mu * mu * vinf, t.out == CUT);
        std::printf("Predicted weak-field limits: Q/eps -> 2N = %.8f ; (1-E/Q)/eps^2 -> 1/2 - T/N = %.8f\n", 2 * N,
                    0.5 - Tn / N);
        return 0;
    }
    std::fprintf(stderr, "unknown mode\n");
    return 1;
}
