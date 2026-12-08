// B4k step 1: discriminating synthetic control for the Hamiltonian-Krein count of gyroscopic pencils
//   X'' + G X' + K X = 0,  K = K^T (ker K = span Phi),  G = -G^T,
// predicted  k_r + 2 k_c + 2 k_i^-  =  n(K) - [S < 0],   S = <Phi, Phi + G X1>,  K X1 = -G Phi.
// Design, thresholds and pass rule: research/track-b/B4k-krein-index/PREREG.md §P2 (fixed before any run).
// Build: g++ -O2 -std=c++17 synthetic_control.cpp -o synthetic_control -framework Accelerate  (macOS)
//    or: g++ -O2 -std=c++17 synthetic_control.cpp -o synthetic_control -llapack -lblas
// Usage: synthetic_control <out.csv>     (prints summary lines to stdout)
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <complex>
#include <random>
#include <algorithm>
#include <string>

typedef std::complex<double> cd;
extern "C" {
void dgeev_(const char*, const char*, const int*, double*, const int*, double*, double*, double*, const int*, double*,
            const int*, double*, const int*, int*);
void dgeqrf_(const int*, const int*, double*, const int*, double*, double*, const int*, int*);
void dorgqr_(const int*, const int*, const int*, double*, const int*, const double*, double*, const int*, int*);
}

typedef std::vector<double> Mat;  // column-major n x n
static Mat randOrth(int n, std::mt19937_64& rng) {
  std::normal_distribution<double> nd;
  Mat Q((size_t)n * n); for (auto& v : Q) v = nd(rng);
  std::vector<double> tau(n); int lw = -1, info; double wq;
  dgeqrf_(&n, &n, Q.data(), &n, tau.data(), &wq, &lw, &info);
  lw = (int)wq; std::vector<double> work(std::max(lw, 1));
  dgeqrf_(&n, &n, Q.data(), &n, tau.data(), work.data(), &lw, &info);
  if (info) { fprintf(stderr, "dgeqrf %d\n", info); exit(2); }
  lw = -1; dorgqr_(&n, &n, &n, Q.data(), &n, tau.data(), &wq, &lw, &info);
  lw = (int)wq; work.assign(std::max(lw, 1), 0.0);
  dorgqr_(&n, &n, &n, Q.data(), &n, tau.data(), work.data(), &lw, &info);
  if (info) { fprintf(stderr, "dorgqr %d\n", info); exit(2); }
  return Q;
}
#define AT(M, n, i, j) (M)[(size_t)(j) * (n) + (i)]

struct Case {
  int idx, n, nneg, mixed, rejections; double gamma, c, S; int P;
  int zc = 0, kr = 0, kc = 0, kim = 0, amb = 0; std::string reason; double minKappa = 1e300, minSep = 1e300;
};

int main(int argc, char** argv) {
  if (argc < 2) { fprintf(stderr, "usage: synthetic_control out.csv\n"); return 1; }
  FILE* out = fopen(argv[1], "w");
  if (!out) { fprintf(stderr, "cannot open %s\n", argv[1]); return 1; }
  fprintf(out, "batch,case,n,n_neg_K,mixed,gamma,c,premise_rejections,S,S_sign,predicted_P,zero_cluster,k_r,k_c,k_i_minus,count,"
               "min_abs_kappa,min_imag_sep,ambiguous,reason,outcome,W1_match,W2_match,W3_match\n");
  const double gammas[3] = {0.3, 1.0, 2.5};
  const double gammasB[4] = {0.3, 1.0, 2.5, 6.0};
  for (int batch = 0; batch < 2; batch++) {  // batch 0 = "A": pre-registered, binding; batch 1 = "B": post-hoc supplementary
  int nMatch = 0, nMis = 0, nAmb = 0, nSpos = 0, nSneg = 0, nP0 = 0, nP1real = 0, nKc = 0, nKi = 0, nRejTot = 0;
  int w1mis = 0, w2mis = 0, w3mis = 0, nP0Sneg = 0;
  for (int ci = 0; ci < 240; ci++) {
    Case cs; cs.idx = ci; cs.n = 4 + (ci % 37); cs.mixed = ci % 2; cs.rejections = 0;
    if (batch == 0) { cs.nneg = ci % 4; cs.gamma = gammas[ci % 3]; }
    else { cs.nneg = 1 + (ci % 3); cs.gamma = gammasB[(ci / 3) % 4]; }
    int n = cs.n, m = n - 1;
    std::mt19937_64 rng((batch == 0 ? 20261208ULL : 30261208ULL) + ci);
    std::uniform_real_distribution<double> U01(0.0, 1.0);
    std::normal_distribution<double> nd;
    Mat K, G; double S = 0;
    for (;;) {
      std::vector<double> d(m);
      for (int k = 0; k < m; k++) d[k] = (k < cs.nneg) ? -(0.2 + 1.8 * U01(rng)) : (0.2 + 2.8 * U01(rng));
      Mat Q = randOrth(m, rng);
      K.assign((size_t)n * n, 0.0);
      for (int i = 0; i < m; i++) for (int j = 0; j < m; j++) { double s = 0; for (int k = 0; k < m; k++) s += AT(Q, m, i, k) * d[k] * AT(Q, m, j, k); AT(K, n, i, j) = s; }
      for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) { double s = 0.5 * (AT(K, n, i, j) + AT(K, n, j, i)); AT(K, n, i, j) = s; AT(K, n, j, i) = s; }
      G.assign((size_t)n * n, 0.0);
      Mat R((size_t)n * n); for (auto& v : R) v = nd(rng);
      for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) AT(G, n, i, j) = cs.gamma * (AT(R, n, i, j) - AT(R, n, j, i));
      cs.c = std::exp(std::log(0.1) + U01(rng) * std::log(100.0));
      if (batch == 0) { for (int i = 0; i < n; i++) { AT(G, n, i, n - 1) *= cs.c; AT(G, n, n - 1, i) *= cs.c; } }
      else {  // batch B: g = c * (sum over negative eigendirections z_k Q[:,k]) + 0.1 * gamma * Gaussian; usually S < 0
        cs.c = 1.0 + 9.0 * U01(rng);
        std::vector<double> g(m, 0.0);
        for (int k = 0; k < cs.nneg; k++) { double z = nd(rng); for (int j = 0; j < m; j++) g[j] += cs.c * z * AT(Q, m, j, k); }
        for (int j = 0; j < m; j++) g[j] += 0.1 * cs.gamma * nd(rng);
        for (int j = 0; j < m; j++) { AT(G, n, j, n - 1) = g[j]; AT(G, n, n - 1, j) = -g[j]; }
        AT(G, n, n - 1, n - 1) = 0.0;
      }
      // S = 1 + g^T K'^{-1} g,  g_j = G_{j,n-1} (j < n-1),  K'^{-1} = Q diag(1/d) Q^T
      S = 1.0; double maxd = 0, mind = 1e300;
      for (int k = 0; k < m; k++) { double y = 0; for (int j = 0; j < m; j++) y += AT(Q, m, j, k) * AT(G, n, j, n - 1); S += y * y / d[k];
        maxd = std::max(maxd, std::fabs(d[k])); mind = std::min(mind, std::fabs(d[k])); }
      if (std::fabs(S) < 0.05 || maxd / mind > 1e6) { cs.rejections++; continue; }
      break;
    }
    cs.S = S; cs.P = cs.nneg - (S < 0 ? 1 : 0);
    if (cs.mixed) {  // orthogonal change of basis (K,G) -> (P^T K P, P^T G P); exact sym/skew restored
      Mat Pm = randOrth(n, rng), T((size_t)n * n), K2((size_t)n * n), G2((size_t)n * n);
      auto conj = [&](const Mat& M, Mat& Rm) {
        for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) { double s = 0; for (int k = 0; k < n; k++) s += AT(M, n, i, k) * AT(Pm, n, k, j); AT(T, n, i, j) = s; }
        for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) { double s = 0; for (int k = 0; k < n; k++) s += AT(Pm, n, k, i) * AT(T, n, k, j); AT(Rm, n, i, j) = s; }
      };
      conj(K, K2); conj(G, G2);
      for (int i = 0; i < n; i++) { AT(G2, n, i, i) = 0; for (int j = i + 1; j < n; j++) {
        double s = 0.5 * (AT(K2, n, i, j) + AT(K2, n, j, i)); AT(K2, n, i, j) = s; AT(K2, n, j, i) = s;
        double g = 0.5 * (AT(G2, n, i, j) - AT(G2, n, j, i)); AT(G2, n, i, j) = g; AT(G2, n, j, i) = -g; } }
      K = K2; G = G2;
    }
    double normKF = 0; for (double v : K) normKF += v * v; normKF = std::sqrt(normKF);
    // companion A = [[0, I], [-K, -G]]
    int N2 = 2 * n; Mat A((size_t)N2 * N2, 0.0);
    for (int i = 0; i < n; i++) AT(A, N2, i, n + i) = 1.0;
    for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) { AT(A, N2, n + i, j) = -AT(K, n, i, j); AT(A, N2, n + i, n + j) = -AT(G, n, i, j); }
    std::vector<double> wr(N2), wi(N2), VR((size_t)N2 * N2); int one = 1, lw = -1, info; double wq, dum;
    dgeev_("N", "V", &N2, A.data(), &N2, wr.data(), wi.data(), &dum, &one, VR.data(), &N2, &wq, &lw, &info);
    lw = (int)wq; std::vector<double> work(lw);
    dgeev_("N", "V", &N2, A.data(), &N2, wr.data(), wi.data(), &dum, &one, VR.data(), &N2, work.data(), &lw, &info);
    if (info) { fprintf(stderr, "dgeev info %d case %d\n", info, ci); return 3; }
    std::vector<double> imagPos;
    for (int k = 0; k < N2; k++) {
      cd lam(wr[k], wi[k]); double ab = std::abs(lam);
      if (ab <= 1e-5) { cs.zc++; continue; }
      if (ab < 1e-3) { cs.amb = 1; cs.reason += "band;"; continue; }
      double re = lam.real(), im = lam.imag();
      if (std::fabs(re) <= 1e-9) {
        if (im <= 0) continue;
        imagPos.push_back(im);
        // eigenvector for wi>0: columns k (real), k+1 (imag)
        std::vector<cd> X(n);
        for (int i = 0; i < n; i++) X[i] = cd(AT(VR, N2, i, k), (k + 1 < N2) ? AT(VR, N2, i, k + 1) : 0.0);
        double x2 = 0; for (auto& x : X) x2 += std::norm(x);
        cd xKx = 0; for (int i = 0; i < n; i++) { cd acc = 0; for (int j = 0; j < n; j++) acc += AT(K, n, i, j) * X[j]; xKx += std::conj(X[i]) * acc; }
        double E = ab * ab * x2 + xKx.real(), kap = E / (ab * ab * x2 + normKF * x2);
        cs.minKappa = std::min(cs.minKappa, std::fabs(kap));
        if (std::fabs(kap) < 1e-6) { cs.amb = 1; cs.reason += "krein;"; }
        else if (kap < 0) cs.kim++;
      } else if (std::fabs(re) < 1e-6) { cs.amb = 1; cs.reason += "re_band;"; }
      else if (re > 0) {
        if (std::fabs(im) <= 1e-9) cs.kr++;
        else if (im >= 1e-6) cs.kc++;
        else if (std::fabs(im) < 1e-6 && std::fabs(im) > 1e-9) { cs.amb = 1; cs.reason += "im_band;"; }
      }
    }
    std::sort(imagPos.begin(), imagPos.end());
    for (size_t k = 1; k < imagPos.size(); k++) cs.minSep = std::min(cs.minSep, imagPos[k] - imagPos[k - 1]);
    if (cs.minSep < 1e-6) { cs.amb = 1; cs.reason += "imag_sep;"; }
    int count = cs.kr + 2 * cs.kc + 2 * cs.kim;
    std::string outc;
    if (cs.amb) { outc = "AMBIGUOUS"; nAmb++; }
    else if (cs.zc == 2 && count == cs.P) { outc = "MATCH"; nMatch++; }
    else { outc = "MISMATCH"; nMis++; if (cs.zc != 2) cs.reason += "zero_cluster;"; }
    int W1 = cs.nneg - (S > 0 ? 1 : 0), W2 = cs.nneg, W3 = cs.nneg - 1;
    int m1 = (count == W1), m2 = (count == W2), m3 = (count == W3);
    if (!cs.amb && cs.zc == 2) { if (!m1) w1mis++; if (!m2) w2mis++; if (!m3) w3mis++; }
    if (!cs.amb) {
      if (S > 0) nSpos++; else nSneg++;
      if (cs.P == 0) nP0++;
      if (cs.P == 0 && S < 0) nP0Sneg++;
      if (cs.P == 1 && cs.kr == 1 && outc == "MATCH") nP1real++;
      if (cs.kc >= 1) nKc++;
      if (cs.kim >= 1) nKi++;
    }
    nRejTot += cs.rejections;
    fprintf(out, "%s,%d,%d,%d,%d,%.1f,%.6f,%d,%.6e,%d,%d,%d,%d,%d,%d,%d,%.3e,%.3e,%d,%s,%s,%d,%d,%d\n", batch == 0 ? "A" : "B", ci, n, cs.nneg, cs.mixed, cs.gamma,
            cs.c, cs.rejections, S, S > 0 ? 1 : -1, cs.P, cs.zc, cs.kr, cs.kc, cs.kim, count, cs.minKappa > 1e299 ? -1.0 : cs.minKappa,
            cs.minSep > 1e299 ? -1.0 : cs.minSep, cs.amb, cs.reason.empty() ? "-" : cs.reason.c_str(), outc.c_str(), m1, m2, m3);
  }
  const char* bn = batch == 0 ? "A(preregistered,binding)" : "B(post-hoc,supplementary)";
  bool coverage = nSpos > 0 && nSneg > 0 && nP0 > 0 && nP1real > 0 && nKc > 0;
  bool discr = w1mis > 0 && w2mis > 0 && w3mis > 0;
  printf("SYNTHETIC batch %s cases=240 match=%d mismatch=%d ambiguous=%d premise_rejections=%d\n", bn, nMatch, nMis, nAmb, nRejTot);
  printf("SYNTHETIC batch %s coverage: S>0=%d S<0=%d P=0=%d (of which S<0: %d) P=1_real_pair=%d k_c>=1=%d k_i^->=1=%d -> %s\n", bn, nSpos, nSneg,
         nP0, nP0Sneg, nP1real, nKc, nKi, coverage ? "SUFFICIENT" : "INSUFFICIENT");
  printf("SYNTHETIC batch %s wrong-rule mismatches: W1(n-[S>0])=%d W2(n)=%d W3(n-1)=%d -> %s\n", bn, w1mis, w2mis, w3mis,
         discr ? "DISCRIMINATING" : "NOT-DISCRIMINATING");
  printf("SYNTHETIC batch %s result: %s\n", bn, (nMis == 0 && coverage && discr) ? "PASS" : "FAIL");
  }
  fclose(out);
  return 0;
}
