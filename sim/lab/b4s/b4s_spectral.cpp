// B4s: linearized spectral stability of the M-FLS nodeless radial soliton, l = 0,1,2.
// Own implementation (no code taken from sim/e7_radial.cpp or sim/lab/b2_mfls_branch.cpp).
//
// Dimensionless M-FLS equations (Faza_A_B §3.2-3.3, B2 §1):
//   sigma_tt - Lap sigma + 2|psi|^2 sigma = 0,   psi_tt - Lap psi + sigma^2 psi = 0.
// Background psi = f(r) e^{-i w t}, sigma = s0(r), s0(inf) = 1.
// Co-rotating perturbation psi = e^{-iwt}(f + (U + iV)/sqrt2), sigma = s0 + W, each field = (rho(r)/r) Y_lm.
// Linearized radial system per l (M = I, G skew, K symmetric):
//   X'' + G X' + K X = 0,  X = (U, V, W)
//   K_UU = K_VV = D_l + s0^2 - w^2,  K_WW = D_l + 2 f^2,  K_UW = K_WU = 2 sqrt2 s0 f,
//   G_UV = +2w, G_VU = -2w,  D_l = -d^2/dr^2 + l(l+1)/r^2 acting on rho = r*field.
// Discretization: r_i = i h (i=1..N), r_max=(N+1)h, Dirichlet at r_max (odd ghost), parity ghost at r=0,
// symmetric 4th-order centred stencil.  Eigenproblem via companion A = [[0,I],[-K,-G]] and LAPACK dgeev.
//
// Build: g++ -O2 -std=c++17 b4s_spectral.cpp -o b4s_spectral -framework Accelerate   (macOS)
//    or: g++ -O2 -std=c++17 b4s_spectral.cpp -o b4s_spectral -llapack -lblas
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <vector>
#include <complex>
#include <algorithm>
#include <random>
#include <string>
#include <chrono>

typedef std::complex<double> cd;
extern "C" {
void dgeev_(const char*, const char*, const int*, double*, const int*, double*, double*, double*, const int*, double*,
            const int*, double*, const int*, int*);
void dsyev_(const char*, const char*, const int*, double*, const int*, double*, double*, const int*, int*);
void dgesv_(const int*, const int*, double*, const int*, int*, double*, const int*, int*);
void zgesv_(const int*, const int*, void*, const int*, int*, void*, const int*, int*);
}

static const double SQ2 = std::sqrt(2.0);

// ---------------------------------------------------------------- grid operator
struct Grid {
  int N; double h, R;
  std::vector<double> r;
  Grid(double h_, double R_) : h(h_), R(R_) {
    N = (int)std::lround(R / h) - 1;
    r.resize(N);
    for (int i = 0; i < N; i++) r[i] = (i + 1) * h;
  }
};
// -d2/dr2 with 4th-order stencil (1,-16,30,-16,1)/(12h^2); parity p0 = +-1 at origin (rho(-r)=p0*rho(r), rho(0)=0);
// odd reflection about r_max (rho(r_max)=0, rho(r_max+h) = -rho(r_max-h)).
static void buildD(const Grid& g, int parity, std::vector<double>& M, int ld, int off) {
  // writes into M (column-major, leading dim ld), block at (off,off)
  int N = g.N; double c = 1.0 / (12.0 * g.h * g.h);
  for (int i = 0; i < N; i++) {
    auto add = [&](int j, double v) { M[(size_t)(off + j) * ld + (off + i)] += v; };
    add(i, 30 * c);
    if (i - 1 >= 0) add(i - 1, -16 * c);
    if (i + 1 < N) add(i + 1, -16 * c);
    if (i - 2 >= 0) add(i - 2, 1 * c);
    if (i + 2 < N) add(i + 2, 1 * c);
    if (i == 0) add(0, parity * c);         // ghost rho_{-1} = parity*rho_1 ; rho_0 = 0
    if (i == N - 1) add(N - 1, -1.0 * c);   // ghost rho_{N+2} = -rho_N ; rho_{N+1} = 0
  }
}
static void applyD(const Grid& g, int parity, const double* x, double* y) {
  int N = g.N; double c = 1.0 / (12.0 * g.h * g.h);
  for (int i = 0; i < N; i++) {
    double xm1 = (i - 1 >= 0) ? x[i - 1] : 0.0;
    double xm2 = (i - 2 >= 0) ? x[i - 2] : (i == 1 ? 0.0 : parity * x[0]);
    double xp1 = (i + 1 < N) ? x[i + 1] : 0.0;
    double xp2 = (i + 2 < N) ? x[i + 2] : (i == N - 2 ? 0.0 : -x[N - 1]);
    y[i] = c * (xm2 - 16 * xm1 + 30 * x[i] - 16 * xp1 + xp2);
  }
}
// first derivative, 4th order, of an odd function rho (parity -1 at origin), Dirichlet-odd at r_max
static void deriv1(const Grid& g, int parity, const std::vector<double>& x, std::vector<double>& y, double xR_slope_ext = NAN) {
  int N = g.N; y.assign(N, 0);
  auto X = [&](int j) -> double {
    if (j >= 0 && j < N) return x[j];
    if (j == -1) return 0.0;
    if (j == -2) return parity * x[0];
    if (j == N) return std::isnan(xR_slope_ext) ? 0.0 : x[N - 1] + xR_slope_ext * g.h;
    return std::isnan(xR_slope_ext) ? -x[N - 1] : x[N - 1] + 2 * xR_slope_ext * g.h;
  };
  for (int i = 0; i < N; i++) y[i] = (X(i - 2) - 8 * X(i - 1) + 8 * X(i + 1) - X(i + 2)) / (12 * g.h);
}

// ---------------------------------------------------------------- background: shooting guess
struct Traj { std::vector<double> r, f, s, fp, sp; };
// hat problem f(0)=1, sigma(0)=p.  returns +1 OVER (f<0), -1 UNDER (f'>0), 0 = ran to rmax
static int shoot(double p, double w, double rmax, double dr, Traj* tr) {
  double r = 1e-3;
  double f = 1 + (p * p - w * w) * r * r / 6, fp = (p * p - w * w) * r / 3;
  double s = p * (1 + 2.0 * r * r / 6), sp = p * 2.0 * r / 3;
  auto rhs = [&](double rr, const double* y, double* d) {
    d[0] = y[1]; d[1] = -2 * y[1] / rr + (y[2] * y[2] - w * w) * y[0];
    d[2] = y[3]; d[3] = -2 * y[3] / rr + 2 * y[0] * y[0] * y[2];
  };
  if (tr) { tr->r.clear(); tr->f.clear(); tr->s.clear(); tr->fp.clear(); tr->sp.clear(); }
  double y[4] = {f, fp, s, sp}, k1[4], k2[4], k3[4], k4[4], t[4];
  while (r < rmax) {
    if (tr) { tr->r.push_back(r); tr->f.push_back(y[0]); tr->fp.push_back(y[1]); tr->s.push_back(y[2]); tr->sp.push_back(y[3]); }
    if (y[0] < 0) return 1;
    if (y[1] > 0 && r > 0.01) return -1;
    rhs(r, y, k1); for (int j = 0; j < 4; j++) t[j] = y[j] + 0.5 * dr * k1[j];
    rhs(r + 0.5 * dr, t, k2); for (int j = 0; j < 4; j++) t[j] = y[j] + 0.5 * dr * k2[j];
    rhs(r + 0.5 * dr, t, k3); for (int j = 0; j < 4; j++) t[j] = y[j] + dr * k3[j];
    rhs(r + dr, t, k4); for (int j = 0; j < 4; j++) y[j] += dr / 6 * (k1[j] + 2 * k2[j] + 2 * k3[j] + k4[j]);
    r += dr;
  }
  return 0;
}
struct HatSol { double what, A, C, rc; Traj tr; };
static HatSol hat_solve(double p, double dr) {
  double lo = 0, hi = 1;
  while (shoot(p, hi, 400, dr, nullptr) != 1) hi *= 2;
  for (int it = 0; it < 200 && hi - lo > 1e-12 * hi; it++) {  // guess only; Newton refines on the grid
    double m = 0.5 * (lo + hi);
    if (shoot(p, m, 400, dr, nullptr) == 1) hi = m; else lo = m;
  }
  HatSol hs; hs.what = lo; shoot(p, lo, 400, dr, &hs.tr);
  // cut at the minimum of f along the stored trajectory
  size_t k = 0; for (size_t i = 0; i < hs.tr.f.size(); i++) if (hs.tr.f[i] < hs.tr.f[k]) k = i;
  hs.rc = hs.tr.r[k]; hs.A = hs.tr.s[k] + hs.rc * hs.tr.sp[k]; hs.C = hs.rc * hs.rc * hs.tr.sp[k];
  hs.tr.r.resize(k + 1); hs.tr.f.resize(k + 1); hs.tr.s.resize(k + 1);
  return hs;
}

struct Background {
  double w; Grid g; std::vector<double> a, s;  // a = r f, s = r sigma on grid
  std::vector<double> f, sg;                   // f, sigma
  double newton_res = 0; int newton_it = 0; double C = 0, Q = 0, f0 = 0, s0 = 0, p_shoot = 0; bool nodeless = true;
  Background(double w_, const Grid& g_) : w(w_), g(g_) {}
};

static double interp(const std::vector<double>& X, const std::vector<double>& Y, double x) {
  if (x <= X.front()) return Y.front();
  size_t j = std::upper_bound(X.begin(), X.end(), x) - X.begin();
  if (j >= X.size()) return Y.back();
  double t = (x - X[j - 1]) / (X[j] - X[j - 1]);
  return Y[j - 1] * (1 - t) + Y[j] * t;
}

// residual of the discrete stationary equations (a: Dirichlet odd ghosts; s: linear exterior s' = 1)
static void bg_residual(const Grid& g, double w, const std::vector<double>& a, const std::vector<double>& s, std::vector<double>& F) {
  int N = g.N; F.assign(2 * N, 0);
  std::vector<double> Da(N), Ds(N);
  applyD(g, -1, a.data(), Da.data());
  double c = 1.0 / (12 * g.h * g.h);
  for (int i = 0; i < N; i++) {  // s stencil with exterior ghosts s_{N+k} = s_N + k h
    auto S = [&](int j) -> double { if (j < 0) return (j == -1) ? 0.0 : -s[0]; if (j < N) return s[j]; return s[N - 1] + (j - (N - 1)) * g.h; };
    Ds[i] = c * (S(i - 2) - 16 * S(i - 1) + 30 * S(i) - 16 * S(i + 1) + S(i + 2));
  }
  for (int i = 0; i < N; i++) {
    double r = g.r[i], sig = s[i] / r, ff = a[i] / r;
    F[i] = Da[i] + (sig * sig - w * w) * a[i];
    F[N + i] = Ds[i] + 2 * ff * ff * s[i];
  }
}

static Background make_background(double w, const Grid& g, bool verbose) {
  Background B(w, g);
  // outer bisection on ln p so that omega_tilde(p) = w   (omega_tilde increasing in p; B2 §5.2)
  double dr = 2e-3;
  double lpl = std::log(1e-6), lph = std::log(1e4);
  HatSol hs;
  for (int it = 0; it < 60; it++) {
    double lp = 0.5 * (lpl + lph);
    hs = hat_solve(std::exp(lp), dr);
    double wt = hs.what / hs.A;
    if (wt < w) lpl = lp; else lph = lp;
    if (lph - lpl < 1e-6) break;
  }
  double p = std::exp(0.5 * (lpl + lph));
  hs = hat_solve(p, dr);
  B.p_shoot = p;
  double A = hs.A;
  int N = g.N; B.a.resize(N); B.s.resize(N);
  for (int i = 0; i < N; i++) {
    double rt = g.r[i], rh = rt / A;
    double fh, sh;
    if (rh <= hs.rc) { fh = interp(hs.tr.r, hs.tr.f, rh); sh = interp(hs.tr.r, hs.tr.s, rh); }
    else { fh = 0; sh = A - hs.C / rh; }
    B.a[i] = rt * fh / A; B.s[i] = rt * sh / A;
  }
  // Newton on the discrete system at fixed w
  std::vector<double> F, J((size_t)4 * N * N);
  int n2 = 2 * N;
  double c = 1.0 / (12 * g.h * g.h);
  for (int it = 0; it < 50; it++) {
    bg_residual(g, w, B.a, B.s, F);
    double res = 0; for (double v : F) res = std::max(res, std::fabs(v));
    B.newton_res = res; B.newton_it = it;
    if (verbose) fprintf(stderr, "  newton it %d res %.3e\n", it, res);
    if (res < 1e-12) break;
    std::fill(J.begin(), J.end(), 0.0);
    buildD(g, -1, J, n2, 0);
    // s block: same stencil but exterior linear ghosts: d/ds_N of ghost terms: s_{N+1}=s_N+h, s_{N+2}=s_N+2h
    buildD(g, -1, J, n2, N);
    // undo the odd outer ghost (-1 on last diag) for s, and add linear-exterior dependencies
    J[(size_t)(N + N - 1) * n2 + (N + N - 1)] -= -1.0 * c;          // remove odd ghost
    J[(size_t)(N + N - 1) * n2 + (N + N - 1)] += (-16 + 1) * c;     // row N: s_{N+1}, s_{N+2} depend on s_N
    J[(size_t)(N + N - 1) * n2 + (N + N - 2)] += (1) * c;           // row N-1: s_{N+1} = s_N + h
    for (int i = 0; i < N; i++) {
      double r = g.r[i], sig = B.s[i] / r, ff = B.a[i] / r;
      J[(size_t)i * n2 + i] += sig * sig - w * w;
      J[(size_t)(N + i) * n2 + i] += 2 * sig * ff;              // dF_a/ds = 2 s a / r^2
      J[(size_t)(N + i) * n2 + (N + i)] += 2 * ff * ff;         // dF_s/ds
      J[(size_t)i * n2 + (N + i)] += 4 * ff * sig;              // dF_s/da = 4 a s / r^2
    }
    std::vector<int> piv(n2); int one = 1, info;
    std::vector<double> rhs(F); for (double& v : rhs) v = -v;
    dgesv_(&n2, &one, J.data(), &n2, piv.data(), rhs.data(), &n2, &info);
    if (info) { fprintf(stderr, "dgesv info %d\n", info); exit(2); }
    double step = 0;
    for (int i = 0; i < N; i++) { B.a[i] += rhs[i]; B.s[i] += rhs[N + i]; step = std::max(step, std::max(std::fabs(rhs[i]), std::fabs(rhs[N + i]))); }
    if (step < 1e-13 && res < 1e-9) {  // converged to the rounding floor of the residual
      bg_residual(g, w, B.a, B.s, F); res = 0; for (double v : F) res = std::max(res, std::fabs(v));
      B.newton_res = res; B.newton_it = it + 1; break;
    }
  }
  B.f.resize(N); B.sg.resize(N);
  double q = 0;
  for (int i = 0; i < N; i++) { B.f[i] = B.a[i] / g.r[i]; B.sg[i] = B.s[i] / g.r[i]; q += B.a[i] * B.a[i] * g.h; if (B.a[i] <= 0) B.nodeless = false; }
  B.Q = 2 * w * 4 * M_PI * q;
  B.C = g.r[N - 1] - B.s[N - 1];
  B.f0 = (4 * B.f[0] - B.f[1]) / 3; B.s0 = (4 * B.sg[0] - B.sg[1]) / 3;
  return B;
}

// ---------------------------------------------------------------- linear operator
struct LinOp {
  int N, n;  // n = nf*N
  int nf;
  std::vector<double> K, G;  // n x n column-major
};
static LinOp build_mfls(const Background& B, int l) {
  const Grid& g = B.g; int N = g.N; LinOp L; L.N = N; L.nf = 3; L.n = 3 * N;
  int n = L.n; L.K.assign((size_t)n * n, 0); L.G.assign((size_t)n * n, 0);
  int par = (l % 2 == 0) ? -1 : 1;
  for (int b = 0; b < 3; b++) buildD(g, par, L.K, n, b * N);
  double w = B.w;
  for (int i = 0; i < N; i++) {
    double r = g.r[i], cen = l * (l + 1) / (r * r), sg = B.sg[i], f = B.f[i];
    L.K[(size_t)i * n + i] += cen + sg * sg - w * w;
    L.K[(size_t)(N + i) * n + (N + i)] += cen + sg * sg - w * w;
    L.K[(size_t)(2 * N + i) * n + (2 * N + i)] += cen + 2 * f * f;
    L.K[(size_t)(2 * N + i) * n + i] += 2 * SQ2 * sg * f;
    L.K[(size_t)i * n + (2 * N + i)] += 2 * SQ2 * sg * f;
    L.G[(size_t)(N + i) * n + i] = 2 * w;    // G_UV
    L.G[(size_t)i * n + (N + i)] = -2 * w;   // G_VU
  }
  return L;
}
// single-field static Klein-Gordon Hessian: -Lap + 1 - 3 phi^2 (positive control C3)
static LinOp build_kg(const Grid& g, const std::vector<double>& phi, int l) {
  int N = g.N; LinOp L; L.N = N; L.nf = 1; L.n = N;
  L.K.assign((size_t)N * N, 0); L.G.assign((size_t)N * N, 0);
  int par = (l % 2 == 0) ? -1 : 1;
  buildD(g, par, L.K, N, 0);
  for (int i = 0; i < N; i++) L.K[(size_t)i * N + i] += l * (l + 1) / (g.r[i] * g.r[i]) + 1 - 3 * phi[i] * phi[i];
  return L;
}

struct Spectrum { std::vector<cd> lam; double normA1 = 0; double secs = 0; };
static Spectrum companion_eigs(const LinOp& L) {
  int n = L.n, m = 2 * n;
  std::vector<double> A((size_t)m * m, 0.0);
  for (int i = 0; i < n; i++) A[(size_t)(n + i) * m + i] = 1.0;  // top-right I
  for (int j = 0; j < n; j++)
    for (int i = 0; i < n; i++) {
      A[(size_t)j * m + (n + i)] = -L.K[(size_t)j * n + i];
      A[(size_t)(n + j) * m + (n + i)] = -L.G[(size_t)j * n + i];
    }
  Spectrum S;
  for (int j = 0; j < m; j++) { double cs = 0; for (int i = 0; i < m; i++) cs += std::fabs(A[(size_t)j * m + i]); S.normA1 = std::max(S.normA1, cs); }
  std::vector<double> wr(m), wi(m); int one = 1, lw = -1, info; double wq, dum;
  dgeev_("N", "N", &m, A.data(), &m, wr.data(), wi.data(), &dum, &one, &dum, &one, &wq, &lw, &info);
  lw = (int)wq; std::vector<double> work(lw);
  auto t0 = std::chrono::steady_clock::now();
  dgeev_("N", "N", &m, A.data(), &m, wr.data(), wi.data(), &dum, &one, &dum, &one, work.data(), &lw, &info);
  S.secs = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
  if (info) { fprintf(stderr, "dgeev info %d\n", info); exit(3); }
  S.lam.resize(m); for (int i = 0; i < m; i++) S.lam[i] = cd(wr[i], wi[i]);
  return S;
}
static std::vector<double> sym_eigs(const LinOp& L) {
  int n = L.n; std::vector<double> K(L.K), ev(n); int lw = -1, info; double wq;
  dsyev_("N", "U", &n, K.data(), &n, ev.data(), &wq, &lw, &info);
  lw = (int)wq; std::vector<double> work(lw);
  dsyev_("N", "U", &n, K.data(), &n, ev.data(), work.data(), &lw, &info);
  if (info) { fprintf(stderr, "dsyev info %d\n", info); exit(4); }
  return ev;
}
// inverse iteration on T(lam) = lam^2 I + lam G + K ; returns configuration vector X
static std::vector<cd> qep_vector(const LinOp& L, cd lam, double* resid) {
  int n = L.n; cd mu = lam + cd(1e-9 * (1 + std::abs(lam)), 1e-9 * (1 + std::abs(lam)));
  std::vector<cd> T((size_t)n * n);
  for (size_t k = 0; k < (size_t)n * n; k++) T[k] = L.K[k] + mu * L.G[k];
  for (int i = 0; i < n; i++) T[(size_t)i * n + i] += mu * mu;
  std::vector<int> piv(n); int one = 1, info;
  std::vector<cd> X(n);
  std::mt19937_64 rng(12345); std::normal_distribution<double> nd;
  for (auto& x : X) x = cd(nd(rng), nd(rng));
  // factor once by solving repeatedly with a copy (simple; n <= ~2400)
  for (int it = 0; it < 3; it++) {
    std::vector<cd> Tc(T);
    zgesv_(&n, &one, Tc.data(), &n, piv.data(), X.data(), &n, &info);
    if (info) break;
    double nr = 0; for (auto& x : X) nr += std::norm(x); nr = std::sqrt(nr);
    for (auto& x : X) x /= nr;
  }
  // residual ||T(lam) X||
  double rs = 0;
  for (int i = 0; i < n; i++) {
    cd acc = lam * lam * X[i];
    for (int j = 0; j < n; j++) acc += (L.K[(size_t)j * n + i] + lam * L.G[(size_t)j * n + i]) * X[j];
    rs += std::norm(acc);
  }
  *resid = std::sqrt(rs);
  return X;
}
static double loc_fraction(const LinOp& L, const Grid& g, const std::vector<cd>& X) {
  double in = 0, tot = 0;
  for (int b = 0; b < L.nf; b++)
    for (int i = 0; i < L.N; i++) { double v = std::norm(X[(size_t)b * L.N + i]); tot += v; if (g.r[i] < g.R / 2) in += v; }
  return in / tot;
}

// ---------------------------------------------------------------- analysis helpers
struct SpecStats {
  double maxRe, imAtMax, floorF, epsA, c1neg_abs, c1neg_rel, c1conj, z1, z2, z3, specrad;
  cd lamMax;
};
static SpecStats analyze(const Spectrum& S) {
  SpecStats st{}; int m = S.lam.size();
  st.maxRe = -1e300; st.floorF = 0; st.specrad = 0;
  for (auto& l : S.lam) {
    if (l.real() > st.maxRe) { st.maxRe = l.real(); st.lamMax = l; }
    if (std::fabs(l.real()) < 1e-3) st.floorF = std::max(st.floorF, std::fabs(l.real()));
    st.specrad = std::max(st.specrad, std::abs(l));
  }
  st.imAtMax = std::fabs(st.lamMax.imag());
  st.epsA = 2.220446049250313e-16 * S.normA1;
  // C1: lambda -> -lambda and lambda -> conj(lambda)
  st.c1neg_abs = 0; st.c1conj = 0;
  std::vector<cd> s(S.lam);
  std::sort(s.begin(), s.end(), [](cd a, cd b) { return a.imag() < b.imag(); });
  auto nearest = [&](cd z) {
    // binary search on imag then scan a window
    double best = 1e300;
    size_t j = std::lower_bound(s.begin(), s.end(), z, [](cd a, cd b) { return a.imag() < b.imag(); }) - s.begin();
    for (long k = (long)j; k < (long)s.size(); k++) { if (s[k].imag() - z.imag() > best) break; best = std::min(best, std::abs(s[k] - z)); }
    for (long k = (long)j - 1; k >= 0; k--) { if (z.imag() - s[k].imag() > best) break; best = std::min(best, std::abs(s[k] - z)); }
    return best;
  };
  for (auto& l : S.lam) {
    st.c1neg_abs = std::max(st.c1neg_abs, nearest(-l));
    st.c1conj = std::max(st.c1conj, nearest(std::conj(l)));
  }
  st.c1neg_rel = st.c1neg_abs / st.specrad;
  std::vector<double> ab(m); for (int i = 0; i < m; i++) ab[i] = std::abs(S.lam[i]);
  std::sort(ab.begin(), ab.end());
  st.z1 = ab[0]; st.z2 = ab[1]; st.z3 = ab[2];
  return st;
}

// ---------------------------------------------------------------- modes
static void run_background(double w, double h, double R) {
  Grid g(h, R);
  Background B = make_background(w, g, false);
  // same-grid centred dQ/domega (delta = 1e-4), for the l=0 comparison with B2's VK-sign observations
  double dw = 1e-4;
  Background Bp = make_background(w + dw, g, false), Bm = make_background(w - dw, g, false);
  double dQ = (Bp.Q - Bm.Q) / (2 * dw);
  // premises of the l>=1 positivity argument (report §4): f' < 0 and sigma' > 0 at every grid node, sigma(0) < omega
  std::vector<double> ap, sp; deriv1(g, -1, B.a, ap); deriv1(g, -1, B.s, sp, 1.0);
  double maxfp = -1e300, minsp = 1e300;
  for (int i = 0; i < g.N; i++) {
    double r = g.r[i]; maxfp = std::max(maxfp, (ap[i] - B.a[i] / r) / r); minsp = std::min(minsp, (sp[i] - B.s[i] / r) / r);
  }
  printf("omega,h,r_max,N,p_shoot,newton_it,newton_res,nodeless,f0,sigma0,Q,C,E_virial_4piC,dQ_domega_same_grid,"
         "max_fprime_grid,min_sigmaprime_grid,sigma0_lt_omega\n");
  printf("%.6f,%.4f,%.1f,%d,%.12g,%d,%.3e,%d,%.8f,%.8f,%.8f,%.8f,%.8f,%.6f,%.3e,%.3e,%d\n", w, h, R, g.N, B.p_shoot, B.newton_it,
         B.newton_res, (int)B.nodeless, B.f0, B.s0, B.Q, B.C, 4 * M_PI * B.C, dQ, maxfp, minsp, (int)(B.s0 < w));
}

static void run_spectrum(double w, int l, double h, double R, bool header, FILE* topf) {
  Grid g(h, R);
  Background B = make_background(w, g, false);
  LinOp L = build_mfls(B, l);
  std::vector<double> kev = sym_eigs(L);
  int nneg = 0; for (double v : kev) if (v < 0) nneg++;
  Spectrum S = companion_eigs(L);
  SpecStats st = analyze(S);
  double vres = 0;
  std::vector<cd> X = qep_vector(L, st.lamMax, &vres);
  double loc = loc_fraction(L, g, X);
  // analytic symmetry-mode residuals ||K X||/||X||
  int N = g.N, n = L.n;
  std::vector<double> Xm(n, 0.0);
  if (l == 0) { for (int i = 0; i < N; i++) Xm[N + i] = SQ2 * B.a[i]; }               // phase: v = f  -> V = sqrt2 f
  if (l == 1) {                                                                        // translation: u = f', W = sigma'
    std::vector<double> ap, sp; deriv1(g, -1, B.a, ap); deriv1(g, -1, B.s, sp, 1.0);
    for (int i = 0; i < N; i++) { double r = g.r[i]; double fpr = (ap[i] - B.a[i] / r) / r, spr = (sp[i] - B.s[i] / r) / r;
      Xm[i] = SQ2 * r * fpr; Xm[2 * N + i] = r * spr; }
  }
  double modeRes = NAN, modeResIn = NAN;  // ||K X||/||X|| over all nodes, and over nodes with r < r_max/2
  if (l <= 1) {
    double nx = 0, nk = 0, nkin = 0;
    for (int i = 0; i < n; i++) {
      double acc = 0; for (int j = 0; j < n; j++) acc += L.K[(size_t)j * n + i] * Xm[j];
      nk += acc * acc; nx += Xm[i] * Xm[i]; if (g.r[i % N] < g.R / 2) nkin += acc * acc;
    }
    modeRes = std::sqrt(nk / nx); modeResIn = std::sqrt(nkin / nx);
  }
  int nnegSig = 0; for (double v : kev) if (v < -1e-8) nnegSig++;
  if (header)
    printf("omega,l,h,r_max,N,dim,max_re,im_at_max_re,spurious_floor,eps_normA,zero1_abs,zero2_abs,third_abs,"
           "symmode_resid_all,symmode_resid_rlt_half,loc_frac_rlt_half,evec_resid,n_neg_K,n_neg_K_below_m1e-8,minK,minK2,minK3,"
           "c1_neg_abs,c1_neg_rel,c1_conj,bg_newton_res,bg_Q,bg_C,dgeev_s\n");
  printf("%.3f,%d,%.3f,%.1f,%d,%d,%.6e,%.6e,%.3e,%.3e,%.6e,%.6e,%.6e,%.3e,%.3e,%.6f,%.2e,%d,%d,%.6e,%.6e,%.6e,%.3e,%.3e,%.3e,%.2e,%.8f,%.8f,%.1f\n",
         w, l, h, R, N, 2 * n, st.maxRe, st.imAtMax, st.floorF, st.epsA, st.z1, st.z2, st.z3, modeRes, modeResIn, loc, vres,
         nneg, nnegSig, kev[0], kev[1], kev[2], st.c1neg_abs, st.c1neg_rel, st.c1conj, B.newton_res, B.Q, B.C, S.secs);
  fflush(stdout);
  if (topf) {
    std::vector<cd> s(S.lam);
    std::sort(s.begin(), s.end(), [](cd a, cd b) { return a.real() > b.real() || (a.real() == b.real() && a.imag() > b.imag()); });
    for (int k = 0; k < 6 && k < (int)s.size(); k++) fprintf(topf, "%.3f,%d,%.3f,%.1f,%d,%.10e,%.10e\n", w, l, h, R, k, s[k].real(), s[k].imag());
    std::vector<cd> z(S.lam);
    std::sort(z.begin(), z.end(), [](cd a, cd b) { return std::abs(a) < std::abs(b); });
    for (int k = 0; k < 4; k++) fprintf(topf, "%.3f,%d,%.3f,%.1f,z%d,%.10e,%.10e\n", w, l, h, R, k, z[k].real(), z[k].imag());
    fflush(topf);
  }
}

// ---- C3: cubic static Klein-Gordon  -Lap phi + phi - phi^3 = 0 ground state
static std::vector<double> kg_background(const Grid& g, double* phi0_out, double* res_out) {
  auto shoot1 = [&](double p0, double rmax) {
    double r = 1e-3, dr = 1e-3, y0 = p0 * (1 + (1 - p0 * p0) * r * r / 6), y1 = p0 * (1 - p0 * p0) * r / 3;
    while (r < rmax) {
      if (y0 < 0) return 1; if (y1 > 0 && r > 0.01) return -1;
      auto F = [&](double rr, double a, double b, double& da, double& db) { da = b; db = -2 * b / rr + a - a * a * a; };
      double a1, b1, a2, b2, a3, b3, a4, b4;
      F(r, y0, y1, a1, b1); F(r + dr / 2, y0 + dr / 2 * a1, y1 + dr / 2 * b1, a2, b2);
      F(r + dr / 2, y0 + dr / 2 * a2, y1 + dr / 2 * b2, a3, b3); F(r + dr, y0 + dr * a3, y1 + dr * b3, a4, b4);
      y0 += dr / 6 * (a1 + 2 * a2 + 2 * a3 + a4); y1 += dr / 6 * (b1 + 2 * b2 + 2 * b3 + b4); r += dr;
    }
    return 0;
  };
  double lo = 1.5, hi = 8;  // lo: UNDER, hi: OVER
  for (int it = 0; it < 60; it++) { double m = 0.5 * (lo + hi); if (shoot1(m, 60) == 1) hi = m; else lo = m; }
  *phi0_out = lo;
  // guess on grid by integrating at lo and cutting at the minimum
  int N = g.N; std::vector<double> a(N, 0.0);
  {
    double r = 1e-3, dr = 1e-3, p0 = lo, y0 = p0 * (1 + (1 - p0 * p0) * r * r / 6), y1 = p0 * (1 - p0 * p0) * r / 3;
    std::vector<double> R_, Y_;
    while (r < 60) { R_.push_back(r); Y_.push_back(y0); if (y1 > 0 && r > 0.01) break; if (y0 < 0) break;
      auto F = [&](double rr, double aa, double b, double& da, double& db) { da = b; db = -2 * b / rr + aa - aa * aa * aa; };
      double a1, b1, a2, b2, a3, b3, a4, b4;
      F(r, y0, y1, a1, b1); F(r + dr / 2, y0 + dr / 2 * a1, y1 + dr / 2 * b1, a2, b2);
      F(r + dr / 2, y0 + dr / 2 * a2, y1 + dr / 2 * b2, a3, b3); F(r + dr, y0 + dr * a3, y1 + dr * b3, a4, b4);
      y0 += dr / 6 * (a1 + 2 * a2 + 2 * a3 + a4); y1 += dr / 6 * (b1 + 2 * b2 + 2 * b3 + b4); r += dr; }
    for (int i = 0; i < N; i++) a[i] = (g.r[i] <= R_.back()) ? g.r[i] * interp(R_, Y_, g.r[i]) : 0.0;
  }
  // Newton on the discrete equation  D a + a - a^3/r^2 = 0
  double res = 0;
  for (int it = 0; it < 50; it++) {
    std::vector<double> Da(N), F(N); applyD(g, -1, a.data(), Da.data());
    res = 0; for (int i = 0; i < N; i++) { F[i] = Da[i] + a[i] - a[i] * a[i] * a[i] / (g.r[i] * g.r[i]); res = std::max(res, std::fabs(F[i])); }
    if (res < 1e-13) break;
    std::vector<double> J((size_t)N * N, 0.0); buildD(g, -1, J, N, 0);
    for (int i = 0; i < N; i++) J[(size_t)i * N + i] += 1 - 3 * a[i] * a[i] / (g.r[i] * g.r[i]);
    std::vector<int> piv(N); int one = 1, info; for (auto& v : F) v = -v;
    dgesv_(&N, &one, J.data(), &N, piv.data(), F.data(), &N, &info);
    for (int i = 0; i < N; i++) a[i] += F[i];
  }
  *res_out = res;
  std::vector<double> phi(N); for (int i = 0; i < N; i++) phi[i] = a[i] / g.r[i];
  return phi;
}
static void run_c3(double h, double R) {
  Grid g(h, R); double phi0, res;
  std::vector<double> phi = kg_background(g, &phi0, &res);
  for (int l = 0; l <= 1; l++) {
    LinOp L = build_kg(g, phi, l);
    std::vector<double> kev = sym_eigs(L);
    Spectrum S = companion_eigs(L);
    SpecStats st = analyze(S);
    double pred = kev[0] < 0 ? std::sqrt(-kev[0]) : 0.0;
    printf("C3 KG h=%.3f r_max=%.1f N=%d l=%d phi0_shoot=%.10f newton_res=%.2e mu_min(dsyev)=%.12e mu_2=%.6e "
           "sqrt(-mu_min)=%.12e  pipeline_maxRe(dgeev)=%.12e  rel_diff=%.3e  im_at_max=%.2e  C1_neg_rel=%.2e\n",
           h, R, g.N, l, phi0, res, kev[0], kev[1], pred, st.maxRe, pred > 0 ? std::fabs(st.maxRe - pred) / pred : NAN,
           st.imAtMax, st.c1neg_rel);
  }
}

// ---- C4: time integration of X'' + G X' + K X = 0 (RK4, matrix-free), log-norm growth fit
static void run_c4(const char* model, double w, int l, double h, double R, double T, double dt, unsigned seed, const char* tsfile) {
  Grid g(h, R); int N = g.N;
  Background* Bp = nullptr; std::vector<double> phi; int nf;
  std::vector<double> diagUU, diagWW, cpl, cen(N);
  int par = (l % 2 == 0) ? -1 : 1;
  for (int i = 0; i < N; i++) cen[i] = l * (l + 1) / (g.r[i] * g.r[i]);
  bool kg = std::string(model) == "kg";
  double spred = NAN;
  if (kg) { double p0, res; phi = kg_background(g, &p0, &res); nf = 1; w = 0;
    LinOp L = build_kg(g, phi, l); auto kev = sym_eigs(L); spred = kev[0] < 0 ? std::sqrt(-kev[0]) : 0; }
  else { Bp = new Background(make_background(w, g, false)); nf = 3;
    LinOp L = build_mfls(*Bp, l); Spectrum S = companion_eigs(L); spred = analyze(S).maxRe; }
  int n = nf * N;
  auto accel = [&](const std::vector<double>& X, const std::vector<double>& P, std::vector<double>& out) {
    out.assign(n, 0.0); std::vector<double> tmp(N);
    for (int b = 0; b < nf; b++) { applyD(g, par, X.data() + b * N, tmp.data()); for (int i = 0; i < N; i++) out[b * N + i] = -tmp[i] - cen[i] * X[b * N + i]; }
    if (kg) { for (int i = 0; i < N; i++) out[i] -= (1 - 3 * phi[i] * phi[i]) * X[i]; return; }
    const Background& B = *Bp;
    for (int i = 0; i < N; i++) {
      double sg = B.sg[i], f = B.f[i], m = sg * sg - w * w, c = 2 * SQ2 * sg * f;
      out[i] -= m * X[i] + c * X[2 * N + i] + 2 * w * P[N + i];
      out[N + i] -= m * X[N + i] - 2 * w * P[i];
      out[2 * N + i] -= 2 * f * f * X[2 * N + i] + c * X[i];
    }
  };
  std::mt19937_64 rng(seed); std::normal_distribution<double> nd;
  std::vector<double> X(n), P(n);
  for (int k = 0; k < n; k++) { X[k] = nd(rng); P[k] = nd(rng); }  // unsmoothed i.i.d. Gaussian data
  FILE* ts = tsfile ? fopen(tsfile, "w") : nullptr;
  if (ts) fprintf(ts, "t,log_norm\n");
  std::vector<double> tt, ln;
  int nsteps = (int)std::lround(T / dt), every = std::max(1, nsteps / 2000);
  std::vector<double> k1x, k1p, k2x, k2p, k3x, k3p, k4x, k4p, Xt(n), Pt(n);
  for (int s = 0; s <= nsteps; s++) {
    if (s % every == 0) {
      double nr = 0; for (int k = 0; k < n; k++) nr += X[k] * X[k] + P[k] * P[k];
      double t = s * dt; tt.push_back(t); ln.push_back(0.5 * std::log(nr));
      if (ts) fprintf(ts, "%.4f,%.10e\n", t, 0.5 * std::log(nr));
    }
    if (s == nsteps) break;
    k1x = P; accel(X, P, k1p);
    for (int k = 0; k < n; k++) { Xt[k] = X[k] + 0.5 * dt * k1x[k]; Pt[k] = P[k] + 0.5 * dt * k1p[k]; }
    k2x = Pt; accel(Xt, Pt, k2p);
    for (int k = 0; k < n; k++) { Xt[k] = X[k] + 0.5 * dt * k2x[k]; Pt[k] = P[k] + 0.5 * dt * k2p[k]; }
    k3x = Pt; accel(Xt, Pt, k3p);
    for (int k = 0; k < n; k++) { Xt[k] = X[k] + dt * k3x[k]; Pt[k] = P[k] + dt * k3p[k]; }
    k4x = Pt; accel(Xt, Pt, k4p);
    for (int k = 0; k < n; k++) { X[k] += dt / 6 * (k1x[k] + 2 * k2x[k] + 2 * k3x[k] + k4x[k]); P[k] += dt / 6 * (k1p[k] + 2 * k2p[k] + 2 * k3p[k] + k4p[k]); }
  }
  if (ts) fclose(ts);
  // least-squares slope of log-norm on [T/2, T]
  double sx = 0, sy = 0, sxx = 0, sxy = 0; int c = 0;
  for (size_t k = 0; k < tt.size(); k++) if (tt[k] >= T / 2) { sx += tt[k]; sy += ln[k]; sxx += tt[k] * tt[k]; sxy += tt[k] * ln[k]; c++; }
  double slope = (c * sxy - sx * sy) / (c * sxx - sx * sx);
  double slope_all; { double ax = 0, ay = 0, axx = 0, axy = 0; int cc = tt.size();
    for (size_t k = 0; k < tt.size(); k++) { ax += tt[k]; ay += ln[k]; axx += tt[k] * tt[k]; axy += tt[k] * ln[k]; }
    slope_all = (cc * axy - ax * ay) / (cc * axx - ax * ax); }
  printf("C4 model=%s omega=%.3f l=%d h=%.3f r_max=%.1f N=%d seed=%u T=%.1f dt=%.4f  fitted_growth[T/2,T]=%.6e  "
         "fitted_growth[0,T]=%.6e  log_norm(0)=%.4f log_norm(T)=%.4f  spectral_maxRe_same_setting=%.6e  resolvable_rate_scale_1/T=%.3e\n",
         model, w, l, h, R, N, seed, T, dt, slope, slope_all, ln.front(), ln.back(), spred, 1.0 / T);
  delete Bp;
}

// ---- r1 (revision) check D5: discrete Jordan-chain solvability scalar of the l=0 phase mode on the Dirichlet box.
// Solves K_0 X1 = -G Phi on the discrete (Dirichlet) K_0 and reports S_dir = 4 pi h sum Phi.(Phi + G X1), compared with
// dQ/domega at fixed sigma(inf)=1 (background family of this solver) and with the fixed-sigma(r_max) prediction
// S_R = Q'/(1 + omega C'/r_max) of REPORT §2.6 (D5b).  Also: the fixed-sigma(inf) candidate X1_inf = -(sqrt2 a', 0, s')
// (omega-derivatives by central differences) and its residual in the last W row (where it violates Dirichlet).
static void run_d5(double w, double h, double R, bool header) {
  Grid g(h, R); int N = g.N;
  Background B = make_background(w, g, false);
  double dw = 1e-4;
  Background Bp = make_background(w + dw, g, false), Bm = make_background(w - dw, g, false);
  double dQ = (Bp.Q - Bm.Q) / (2 * dw), dC = (Bp.C - Bm.C) / (2 * dw);
  LinOp L = build_mfls(B, 0); int n = L.n;
  std::vector<double> Phi(n, 0.0), rhs(n, 0.0);
  for (int i = 0; i < N; i++) Phi[N + i] = SQ2 * B.a[i];
  double pp = 0; for (double v : Phi) pp += v * v;
  for (int i = 0; i < n; i++) { double acc = 0; for (int j = 0; j < n; j++) acc += L.G[(size_t)j * n + i] * Phi[j]; rhs[i] = -acc; }
  double rhsPhi = 0; for (int i = 0; i < n; i++) rhsPhi += rhs[i] * Phi[i];
  // (K_0 + Phi Phi^T / |Phi|^2) X = rhs : rhs is orthogonal to Phi and Phi spans the (numerical) kernel, so X solves K_0 X = rhs, X.Phi = 0
  std::vector<double> M(L.K);
  for (int j = 0; j < n; j++) for (int i = 0; i < n; i++) M[(size_t)j * n + i] += Phi[i] * Phi[j] / pp;
  std::vector<double> X(rhs); std::vector<int> piv(n); int one = 1, info;
  dgesv_(&n, &one, M.data(), &n, piv.data(), X.data(), &n, &info);
  if (info) { fprintf(stderr, "dgesv info %d\n", info); exit(5); }
  auto Kmul = [&](const std::vector<double>& x, std::vector<double>& y) {
    y.assign(n, 0.0); for (int j = 0; j < n; j++) { double xj = x[j]; if (xj == 0) continue; for (int i = 0; i < n; i++) y[i] += L.K[(size_t)j * n + i] * xj; } };
  auto scalar = [&](const std::vector<double>& x) {
    double s = 0; for (int i = 0; i < n; i++) { double gx = 0; for (int j = 0; j < n; j++) gx += L.G[(size_t)j * n + i] * x[j]; s += Phi[i] * (Phi[i] + gx); }
    return 4 * M_PI * h * s; };
  std::vector<double> y; Kmul(X, y);
  double res = 0, rn = 0; for (int i = 0; i < n; i++) { res += (y[i] - rhs[i]) * (y[i] - rhs[i]); rn += rhs[i] * rhs[i]; }
  double XPhi = 0; for (int i = 0; i < n; i++) XPhi += X[i] * Phi[i];
  double Sdir = scalar(X);
  // fixed-sigma(inf) candidate from omega-differentiation of this solver's background family
  std::vector<double> Xi(n, 0.0);
  for (int i = 0; i < N; i++) { Xi[i] = -SQ2 * (Bp.a[i] - Bm.a[i]) / (2 * dw); Xi[2 * N + i] = -(Bp.s[i] - Bm.s[i]) / (2 * dw); }
  double Sinf = scalar(Xi);
  Kmul(Xi, y);
  double resIn = 0, lastW = std::fabs(y[3 * N - 1] - rhs[3 * N - 1]);
  for (int i = 0; i < n; i++) if (g.r[i % N] < R / 2) resIn += (y[i] - rhs[i]) * (y[i] - rhs[i]);
  double dsN = (Bp.s[N - 1] - Bm.s[N - 1]) / (2 * dw);   // omega-derivative of r*sigma at the last interior node
  double SR = dQ / (1 + w * dC / R);
  std::vector<double> kev = sym_eigs(L);
  std::vector<double> ak(kev); for (auto& v : ak) v = std::fabs(v); std::sort(ak.begin(), ak.end());
  if (header)
    printf("omega,h,r_max,N,dQ_domega_fixed_sigma_inf,dC_domega,dE_domega_over_omega_dQ,S_dir,rel_S_dir_vs_dQ,S_pred_fixed_sigma_R,"
           "rel_S_dir_vs_S_pred,S_from_X1_fixed_sigma_inf,rel_S_inf_vs_dQ,solve_rel_resid,X1_dot_Phi,rhs_dot_Phi,"
           "X1inf_resid_interior_rlt_half,X1inf_resid_last_W_row,d_omega_rsigma_last_node,K0_absev_1,K0_absev_2,n_neg_K0\n");
  int nneg = 0; for (double v : kev) if (v < -1e-8) nneg++;
  printf("%.3f,%.3f,%.1f,%d,%.6f,%.6f,%.8f,%.6f,%.4e,%.6f,%.4e,%.6f,%.3e,%.2e,%.2e,%.2e,%.3e,%.3e,%.6f,%.3e,%.3e,%d\n",
         w, h, R, N, dQ, dC, 4 * M_PI * dC / (w * dQ), Sdir, (Sdir - dQ) / dQ, SR, (Sdir - SR) / SR, Sinf, (Sinf - dQ) / dQ,
         std::sqrt(res / rn), XPhi, rhsPhi, std::sqrt(resIn), lastW, dsN, ak[0], ak[1], nneg);
}

// ---- r2 (revision) check D5c: fixed-wall discrete continuation (review finding B4S-R1-02).
// The discrete stationary equations are solved by Newton with the sigma ghost rule replaced by an odd reflection about a
// FIXED wall value cw at r_max:  s_{N+1} = cw, s_{N+2} = 2 cw - s_N  (s = r sigma; a = r f keeps its Dirichlet ghosts).
// With cw = s_N + h this rule is satisfied by the base (linear-exterior, sigma(inf)=1) solution, whose ghosts are
// s_N + h, s_N + 2h, so both families pass through the same discrete background.  The Jacobian of the fixed-wall family
// in (a, s) is exactly the (U, W) block of K_0 with Dirichlet ghosts (after U = sqrt2 a-scaling), so its omega-derivative
// gives X1 = -(sqrt2 da/dw, 0, ds/dw) solving the discrete K_0 X1 = -G Phi, and S_dir = dQ_disc/dw along this family.
static void bg_residual_wall(const Grid& g, double w, const std::vector<double>& a, const std::vector<double>& s, double cw,
                             std::vector<double>& F) {
  int N = g.N; F.assign(2 * N, 0);
  std::vector<double> Da(N);
  applyD(g, -1, a.data(), Da.data());
  double c = 1.0 / (12 * g.h * g.h);
  auto S = [&](int j) -> double { if (j < 0) return (j == -1) ? 0.0 : -s[0]; if (j < N) return s[j]; return (j == N) ? cw : 2 * cw - s[N - 1]; };
  for (int i = 0; i < N; i++) {
    double Ds = c * (S(i - 2) - 16 * S(i - 1) + 30 * S(i) - 16 * S(i + 1) + S(i + 2));
    double r = g.r[i], sig = s[i] / r, ff = a[i] / r;
    F[i] = Da[i] + (sig * sig - w * w) * a[i];
    F[N + i] = Ds + 2 * ff * ff * s[i];
  }
}
static double maxabs(const std::vector<double>& F) { double m = 0; for (double v : F) m = std::max(m, std::fabs(v)); return m; }
static double newton_wall(const Grid& g, double w, double cw, std::vector<double>& a, std::vector<double>& s) {
  int N = g.N, n2 = 2 * N; std::vector<double> F, J((size_t)n2 * n2);
  double res = 0;
  for (int it = 0; it < 50; it++) {
    bg_residual_wall(g, w, a, s, cw, F); res = maxabs(F);
    if (res < 1e-12) break;
    std::fill(J.begin(), J.end(), 0.0);
    buildD(g, -1, J, n2, 0);
    buildD(g, -1, J, n2, N);   // odd reflection about the fixed wall value: same derivative structure as Dirichlet
    for (int i = 0; i < N; i++) {
      double r = g.r[i], sig = s[i] / r, ff = a[i] / r;
      J[(size_t)i * n2 + i] += sig * sig - w * w;
      J[(size_t)(N + i) * n2 + i] += 2 * sig * ff;
      J[(size_t)(N + i) * n2 + (N + i)] += 2 * ff * ff;
      J[(size_t)i * n2 + (N + i)] += 4 * ff * sig;
    }
    std::vector<int> piv(n2); int one = 1, info;
    std::vector<double> d(F); for (double& v : d) v = -v;
    dgesv_(&n2, &one, J.data(), &n2, piv.data(), d.data(), &n2, &info);
    if (info) { fprintf(stderr, "dgesv info %d (fixed-wall Newton)\n", info); exit(6); }
    double step = 0;
    for (int i = 0; i < N; i++) { a[i] += d[i]; s[i] += d[N + i]; step = std::max(step, std::max(std::fabs(d[i]), std::fabs(d[N + i]))); }
    if (step < 1e-13 && res < 1e-9) { bg_residual_wall(g, w, a, s, cw, F); res = maxabs(F); break; }
  }
  if (!(res < 1e-9)) { fprintf(stderr, "fixed-wall Newton did not converge (res %.3e)\n", res); exit(7); }
  return res;
}
static double Qdisc(const Grid& g, double w, const std::vector<double>& a) {
  double q = 0; for (int i = 0; i < g.N; i++) q += a[i] * a[i] * g.h; return 2 * w * 4 * M_PI * q;
}
static void run_fw(double w, double h, double R, bool header) {
  Grid g(h, R); int N = g.N;
  Background B = make_background(w, g, false);
  double cw = B.s[N - 1] + h;   // wall value of the base solution's linear exterior ghost s_{N+1}
  std::vector<double> F; bg_residual_wall(g, w, B.a, B.s, cw, F); double base_wall_res = maxabs(F);
  // fixed-wall continuation at two step sizes
  double dws[2] = {1e-5, 1e-4}, dQfw[2] = {0, 0}, nres = 0;
  std::vector<double> Xfw;  // X1 from the 1e-5 step
  for (int k = 0; k < 2; k++) {
    std::vector<double> ap(B.a), sp(B.s), am(B.a), sm(B.s);
    nres = std::max(nres, newton_wall(g, w + dws[k], cw, ap, sp));
    nres = std::max(nres, newton_wall(g, w - dws[k], cw, am, sm));
    dQfw[k] = (Qdisc(g, w + dws[k], ap) - Qdisc(g, w - dws[k], am)) / (2 * dws[k]);
    if (k == 0) {
      Xfw.assign(3 * N, 0.0);
      for (int i = 0; i < N; i++) { Xfw[i] = -SQ2 * (ap[i] - am[i]) / (2 * dws[k]); Xfw[2 * N + i] = -(sp[i] - sm[i]) / (2 * dws[k]); }
    }
  }
  // direct discrete solvability scalar (same construction as run_d5)
  LinOp L = build_mfls(B, 0); int n = L.n;
  std::vector<double> Phi(n, 0.0), rhs(n, 0.0);
  for (int i = 0; i < N; i++) Phi[N + i] = SQ2 * B.a[i];
  double pp = 0; for (double v : Phi) pp += v * v;
  for (int i = 0; i < n; i++) { double acc = 0; for (int j = 0; j < n; j++) acc += L.G[(size_t)j * n + i] * Phi[j]; rhs[i] = -acc; }
  std::vector<double> M(L.K);
  for (int j = 0; j < n; j++) for (int i = 0; i < n; i++) M[(size_t)j * n + i] += Phi[i] * Phi[j] / pp;
  std::vector<double> X(rhs); std::vector<int> piv(n); int one = 1, info;
  dgesv_(&n, &one, M.data(), &n, piv.data(), X.data(), &n, &info);
  if (info) { fprintf(stderr, "dgesv info %d\n", info); exit(5); }
  auto scalar = [&](const std::vector<double>& x) {
    double s = 0; for (int i = 0; i < n; i++) { double gx = 0; for (int j = 0; j < n; j++) gx += L.G[(size_t)j * n + i] * x[j]; s += Phi[i] * (Phi[i] + gx); }
    return 4 * M_PI * h * s; };
  double Sdir = scalar(X), Sfw = scalar(Xfw);
  // residual of the fixed-wall X1 in the discrete Dirichlet system K_0 X = -G Phi (all rows, and the last W row)
  double rr = 0, rn = 0, lastW = 0;
  for (int i = 0; i < n; i++) { double acc = 0; for (int j = 0; j < n; j++) acc += L.K[(size_t)j * n + i] * Xfw[j];
    rr += (acc - rhs[i]) * (acc - rhs[i]); rn += rhs[i] * rhs[i]; if (i == 3 * N - 1) lastW = std::fabs(acc - rhs[i]); }
  // sigma(inf)=1 family derivatives (as in run_d5) and box-radius derivatives at fixed omega, sigma(inf)=1
  double Qx4, Cx4, Qx, Cx;
  { double dw = 1e-4;   // as in run_d5 (r1)
    Background Bp = make_background(w + dw, g, false), Bm = make_background(w - dw, g, false);
    Qx4 = (Bp.Q - Bm.Q) / (2 * dw); Cx4 = (Bp.C - Bm.C) / (2 * dw); }
  { double dw = 1e-5;
    Background Bp = make_background(w + dw, g, false), Bm = make_background(w - dw, g, false);
    Qx = (Bp.Q - Bm.Q) / (2 * dw); Cx = (Bp.C - Bm.C) / (2 * dw); }
  Grid gp(h, R + h), gm(h, R - h);
  Background BRp = make_background(w, gp, false), BRm = make_background(w, gm, false);
  double QL = (BRp.Q - BRm.Q) / (2 * h), CL = (BRp.C - BRm.C) / (2 * h);
  double Sapp4 = Qx4 / (1 + w * Cx4 / R), Sapp = Qx / (1 + w * Cx / R);
  double Sful = (Qx * (1 - CL) + QL * Cx) / (1 - CL + w * Cx / R);
  if (header)
    printf("omega,h,r_max,N,base_wall_resid,fw_newton_res_max,S_dir,dQdisc_dw_fixed_wall_d1e-5,rel_vs_S_dir,dQdisc_dw_fixed_wall_d1e-4,"
           "rel_vs_S_dir,S_from_X1fw,X1fw_rel_resid_all_rows,X1fw_resid_last_W_row,dQ_dw_sigma_inf_dw1e-5,dC_dw_sigma_inf_dw1e-5,"
           "dQ_dR,dC_dR,S_R_approx_dw1e-4,rel_S_dir_vs_approx_dw1e-4,S_R_approx_dw1e-5,rel_S_dir_vs_approx_dw1e-5,"
           "S_R_with_box_terms,rel_S_dir_vs_box_terms\n");
  printf("%.3f,%.3f,%.1f,%d,%.2e,%.2e,%.6f,%.6f,%.3e,%.6f,%.3e,%.6f,%.3e,%.3e,%.6f,%.6f,%.3e,%.3e,%.6f,%.3e,%.6f,%.3e,%.6f,%.3e\n",
         w, h, R, N, base_wall_res, nres, Sdir, dQfw[0], (dQfw[0] - Sdir) / Sdir, dQfw[1], (dQfw[1] - Sdir) / Sdir, Sfw,
         std::sqrt(rr / rn), lastW, Qx, Cx, QL, CL, Sapp4, (Sdir - Sapp4) / Sapp4, Sapp, (Sdir - Sapp) / Sapp, Sful,
         (Sdir - Sful) / Sful);
  fflush(stdout);
}

// ---- r1 (revision) check of an individual mode: eigenvalue nearest to i*mu_target, its eigenvector's field weights,
// localization and energy sign  E = mu^2 |X|^2 + <X, K X>  (Krein-type signature of the +-i mu pair; D6 energy)
static void run_mode(double w, int l, double h, double R, double mu_target, bool header) {
  Grid g(h, R); int N = g.N;
  Background B = make_background(w, g, false);
  LinOp L = build_mfls(B, l); int n = L.n;
  Spectrum S = companion_eigs(L);
  cd best = S.lam[0]; for (auto& z : S.lam) if (std::abs(z - cd(0, mu_target)) < std::abs(best - cd(0, mu_target))) best = z;
  std::vector<double> ab; for (auto& z : S.lam) if (z.imag() > 0) ab.push_back(z.imag());
  std::sort(ab.begin(), ab.end());
  int rank = 0; for (double v : ab) if (v < best.imag() - 1e-12) rank++;
  double vres = 0; std::vector<cd> X = qep_vector(L, best, &vres);
  double wt[3] = {0, 0, 0}, tot = 0;
  for (int b = 0; b < 3; b++) for (int i = 0; i < N; i++) { wt[b] += std::norm(X[(size_t)b * N + i]); }
  tot = wt[0] + wt[1] + wt[2];
  double loc = loc_fraction(L, g, X);
  cd xKx = 0; for (int i = 0; i < n; i++) { cd acc = 0; for (int j = 0; j < n; j++) acc += L.K[(size_t)j * n + i] * X[j]; xKx += std::conj(X[i]) * acc; }
  double mu = best.imag(), En = mu * mu * 1.0 + xKx.real();  // |X| = 1
  if (header) printf("omega,l,h,r_max,N,lambda_re,lambda_im,rank_among_positive_im,lowest_positive_im,evec_resid,weight_U,weight_V,weight_W,loc_frac_rlt_half,energy_mu2_plus_xKx\n");
  printf("%.3f,%d,%.3f,%.1f,%d,%.3e,%.8f,%d,%.8f,%.2e,%.4f,%.4f,%.4f,%.4f,%.6e\n", w, l, h, R, N, best.real(), mu, rank, ab[0], vres,
         wt[0] / tot, wt[1] / tot, wt[2] / tot, loc, En);
}

int main(int argc, char** argv) {
  if (argc < 2) { fprintf(stderr, "usage: bg w h R | spec w l h R [header] [topfile] | c3 h R | c4 model w l h R T dt seed [tsfile]"
                                  " | d5 w h R [header] | mode w l h R mu_target [header] | fw w h R [header]\n"); return 1; }
  std::string mode = argv[1];
  if (mode == "bg") run_background(atof(argv[2]), atof(argv[3]), atof(argv[4]));
  else if (mode == "spec") {
    FILE* topf = nullptr;
    if (argc > 7) topf = fopen(argv[7], "a");
    run_spectrum(atof(argv[2]), atoi(argv[3]), atof(argv[4]), atof(argv[5]), argc > 6 && atoi(argv[6]) == 1, topf);
    if (topf) fclose(topf);
  } else if (mode == "c3") run_c3(atof(argv[2]), atof(argv[3]));
  else if (mode == "c4") run_c4(argv[2], atof(argv[3]), atoi(argv[4]), atof(argv[5]), atof(argv[6]), atof(argv[7]), atof(argv[8]),
                                (unsigned)atoi(argv[9]), argc > 10 ? argv[10] : nullptr);
  else if (mode == "d5") run_d5(atof(argv[2]), atof(argv[3]), atof(argv[4]), argc > 5 && atoi(argv[5]) == 1);
  else if (mode == "fw") run_fw(atof(argv[2]), atof(argv[3]), atof(argv[4]), argc > 5 && atoi(argv[5]) == 1);
  else if (mode == "mode") run_mode(atof(argv[2]), atoi(argv[3]), atof(argv[4]), atof(argv[5]), atof(argv[6]), argc > 7 && atoi(argv[7]) == 1);
  else { fprintf(stderr, "unknown mode\n"); return 1; }
  return 0;
}
