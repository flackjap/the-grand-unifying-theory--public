// B4k step 2: LAPACK dgeev on the companion matrix of the EXPORTED floating pair (K_0^fl, G), for the floating-pair
// parity test of PREREG_STEP2.md §S5.  Reads an export file written by sim/lab/b4k/export_k0.cpp (hex floats, exact),
// assembles A = [[0, I], [-K, -G]] exactly as sim/lab/b4s/b4s_spectral.cpp companion_eigs() does (column-major, same
// entries), and calls dgeev with JOBVL = JOBVR = 'N' (as B4s).  As a non-binding diagnostic it repeats the computation
// on A^T (same exact spectrum, different rounding path).
// Output (text, one "key value" per line, per tag A / AT): the 4 eigenvalues of smallest modulus (%.17e), max Re and
// the Im at max Re, ||A||_1, eps*||A||_1, and the count / list of eigenvalues with WI == 0 exactly and WR > 0.
// Build: g++ -O2 -std=c++17 floating_split.cpp -o floating_split -framework Accelerate   (elsewhere -llapack -lblas)
// Usage: floating_split export.txt out.txt
#include <algorithm>
#include <chrono>
#include <cmath>
#include <complex>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <vector>

extern "C" void dgeev_(const char*, const char*, const int*, double*, const int*, double*, double*, double*, const int*,
                       double*, const int*, double*, const int*, int*);

struct Eig { double re, im; };

static std::vector<Eig> run_dgeev(std::vector<double> A, int m, double* secs) {
  std::vector<double> wr(m), wi(m);
  int one = 1, lw = -1, info = 0;
  double wq = 0, dum = 0;
  dgeev_("N", "N", &m, A.data(), &m, wr.data(), wi.data(), &dum, &one, &dum, &one, &wq, &lw, &info);
  lw = (int)wq;
  std::vector<double> work(lw);
  auto t0 = std::chrono::steady_clock::now();
  dgeev_("N", "N", &m, A.data(), &m, wr.data(), wi.data(), &dum, &one, &dum, &one, work.data(), &lw, &info);
  *secs = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
  if (info) { fprintf(stderr, "dgeev info %d\n", info); exit(3); }
  std::vector<Eig> e(m);
  for (int i = 0; i < m; i++) e[i] = {wr[i], wi[i]};
  return e;
}

static void report(FILE* o, const char* tag, const std::vector<Eig>& e, double normA1, double secs) {
  int m = (int)e.size();
  std::vector<int> idx(m);
  for (int i = 0; i < m; i++) idx[i] = i;
  std::sort(idx.begin(), idx.end(), [&](int x, int y) { return std::hypot(e[x].re, e[x].im) < std::hypot(e[y].re, e[y].im); });
  double maxre = -1e300, imat = 0;
  for (auto& z : e) if (z.re > maxre) { maxre = z.re; imat = z.im; }
  std::vector<double> posreal;
  for (auto& z : e) if (z.im == 0.0 && z.re > 0.0) posreal.push_back(z.re);
  std::sort(posreal.begin(), posreal.end());
  fprintf(o, "%s_dim %d\n%s_normA1 %.17e\n%s_eps_normA %.17e\n%s_dgeev_s %.3f\n", tag, m, tag, normA1, tag, 2.220446049250313e-16 * normA1, tag, secs);
  fprintf(o, "%s_max_re %.17e\n%s_im_at_max_re %.17e\n", tag, maxre, tag, imat);
  for (int k = 0; k < 4; k++) fprintf(o, "%s_z%d %.17e %.17e\n", tag, k, e[idx[k]].re, e[idx[k]].im);
  fprintf(o, "%s_n_posreal %zu\n", tag, posreal.size());
  fprintf(o, "%s_posreal_list", tag);
  for (size_t k = 0; k < posreal.size() && k < 20; k++) fprintf(o, " %.17e", posreal[k]);
  fprintf(o, "\n");
}

int main(int argc, char** argv) {
  if (argc < 3) { fprintf(stderr, "usage: floating_split export.txt out.txt\n"); return 1; }
  FILE* f = fopen(argv[1], "r");
  if (!f) { fprintf(stderr, "cannot open %s\n", argv[1]); return 1; }
  int n = -1;
  std::vector<double> K, G;
  char line[512];
  long nk = 0, ng = 0;
  while (fgets(line, sizeof line, f)) {
    char key[64];
    if (line[0] == '#') {
      int v;
      if (sscanf(line, "# n %d", &v) == 1 && strncmp(line, "# n ", 4) == 0) {
        n = v;
        K.assign((size_t)n * n, 0.0);
        G.assign((size_t)n * n, 0.0);
      }
      continue;
    }
    int i, j;
    char hex[128];
    if (sscanf(line, "%63s", key) != 1) continue;
    if ((key[0] == 'K' || key[0] == 'G') && key[1] == 0) {
      if (n < 0 || sscanf(line, "%*s %d %d %127s", &i, &j, hex) != 3) { fprintf(stderr, "bad line %s", line); return 2; }
      double v = strtod(hex, nullptr);  // exact for %a hex floats
      if (key[0] == 'K') { K[(size_t)j * n + i] = v; K[(size_t)i * n + j] = v; nk++; }
      else { G[(size_t)j * n + i] = v; ng++; }
    }
  }
  fclose(f);
  if (n <= 0 || nk == 0 || ng == 0) { fprintf(stderr, "export incomplete\n"); return 2; }
  int m = 2 * n;
  // A exactly as b4s_spectral.cpp companion_eigs(): column-major, A[col*m + row]
  std::vector<double> A((size_t)m * m, 0.0);
  for (int i = 0; i < n; i++) A[(size_t)(n + i) * m + i] = 1.0;
  for (int j = 0; j < n; j++)
    for (int i = 0; i < n; i++) {
      A[(size_t)j * m + (n + i)] = -K[(size_t)j * n + i];
      A[(size_t)(n + j) * m + (n + i)] = -G[(size_t)j * n + i];
    }
  double normA1 = 0;
  for (int j = 0; j < m; j++) { double cs = 0; for (int i = 0; i < m; i++) cs += std::fabs(A[(size_t)j * m + i]); normA1 = std::max(normA1, cs); }
  std::vector<double> AT((size_t)m * m);
  for (int j = 0; j < m; j++)
    for (int i = 0; i < m; i++) AT[(size_t)i * m + j] = A[(size_t)j * m + i];
  double sA = 0, sAT = 0;
  std::vector<Eig> eA = run_dgeev(A, m, &sA);
  std::vector<Eig> eAT = run_dgeev(AT, m, &sAT);
  FILE* o = fopen(argv[2], "w");
  if (!o) { fprintf(stderr, "cannot open %s\n", argv[2]); return 1; }
  fprintf(o, "# B4k step 2 floating_split: dgeev(JOBVL=JOBVR='N') on the companion matrix of the exported (K_0^fl, G)\n");
  fprintf(o, "n %d\nK_entries_read %ld\nG_entries_read %ld\n", n, nk, ng);
  report(o, "A", eA, normA1, sA);
  report(o, "AT", eAT, normA1, sAT);
  fclose(o);
  printf("FLOATING_SPLIT %s n=%d m=%d dgeev(A) %.2fs dgeev(A^T) %.2fs\n", argv[1], n, m, sA, sAT);
  return 0;
}
