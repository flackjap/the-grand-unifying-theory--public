// B4k step 1: export the l=0 matrices K_0 and G exactly as assembled by the UNMODIFIED B4s code, at one setting.
// The B4s source is included verbatim (its main() is renamed by the preprocessor); make_background() and build_mfls()
// are the B4s functions themselves, so no re-implementation of the discretization is involved.
// Output (text): header lines "# key value" with consistency quantities, then one line per nonzero entry,
//   K i j <hexfloat>   (0-based, i <= j, upper triangle)   G i j <hexfloat>   (all nonzeros)   a i <hexfloat>
// Hex floats (%a) transfer every double exactly.  Index layout (B4s): U = 0..N-1, V = N..2N-1, W = 2N..3N-1.
// Build: g++ -O2 -std=c++17 export_k0.cpp -o export_k0 -framework Accelerate     (run from sim/lab/b4k or pass -I)
// Usage: export_k0 omega h r_max out.txt
#define main b4s_original_main_unused
#include "../b4s/b4s_spectral.cpp"
#undef main

int main(int argc, char** argv) {
  if (argc < 5) { fprintf(stderr, "usage: export_k0 omega h r_max out.txt\n"); return 1; }
  double w = atof(argv[1]), h = atof(argv[2]), R = atof(argv[3]);
  Grid g(h, R);
  Background B = make_background(w, g, false);
  LinOp L = build_mfls(B, 0);
  int n = L.n, N = g.N;
  // exact symmetry / skewness of the assembled doubles
  long asym = 0, gskew = 0, nnzK = 0, nnzG = 0, offband = 0;
  for (int i = 0; i < n; i++)
    for (int j = 0; j < n; j++) {
      double kij = L.K[(size_t)j * n + i], kji = L.K[(size_t)i * n + j];
      double gij = L.G[(size_t)j * n + i], gji = L.G[(size_t)i * n + j];
      if (kij != kji) asym++;
      if (gij != -gji) gskew++;
      if (kij != 0) {
        nnzK++;
        int bi = i / N, bj = j / N, ii = i % N, jj = j % N;
        bool inband = (bi == bj && std::abs(ii - jj) <= 2) || ((bi == 0 && bj == 2) || (bi == 2 && bj == 0)) && ii == jj;
        if (!inband) offband++;
      }
      if (gij != 0) nnzG++;
    }
  std::vector<double> kev = sym_eigs(L);
  FILE* o = fopen(argv[4], "w");
  if (!o) { fprintf(stderr, "cannot open %s\n", argv[4]); return 1; }
  fprintf(o, "# B4k export of B4s K_0, G (l=0) via unmodified sim/lab/b4s/b4s_spectral.cpp\n");
  fprintf(o, "# omega %.17g\n# h %.17g\n# r_max %.17g\n# N %d\n# n %d\n", w, h, R, N, n);
  fprintf(o, "# bg_Q %.10f\n# bg_C %.10f\n# bg_newton_res %.3e\n", B.Q, B.C, B.newton_res);
  fprintf(o, "# dsyev_minK %.9e\n# dsyev_minK2 %.9e\n# dsyev_minK3 %.9e\n", kev[0], kev[1], kev[2]);
  fprintf(o, "# K_asym_entries %ld\n# G_nonskew_entries %ld\n# K_nnz %ld\n# G_nnz %ld\n# K_offband_nnz %ld\n", asym, gskew, nnzK, nnzG, offband);
  for (int i = 0; i < n; i++)
    for (int j = i; j < n; j++) { double v = L.K[(size_t)j * n + i]; if (v != 0) fprintf(o, "K %d %d %a\n", i, j, v); }
  for (int i = 0; i < n; i++)
    for (int j = 0; j < n; j++) { double v = L.G[(size_t)j * n + i]; if (v != 0) fprintf(o, "G %d %d %a\n", i, j, v); }
  for (int i = 0; i < N; i++) fprintf(o, "a %d %a\n", i, B.a[i]);
  fclose(o);
  printf("EXPORT omega=%.3f h=%.3f r_max=%.1f N=%d n=%d K_nnz=%ld G_nnz=%ld K_asym=%ld G_nonskew=%ld K_offband=%ld bg_Q=%.8f bg_C=%.8f "
         "dsyev_minK=%.6e dsyev_minK2=%.6e dsyev_minK3=%.6e\n", w, h, R, N, n, nnzK, nnzG, asym, gskew, offband, B.Q, B.C, kev[0], kev[1], kev[2]);
  return (asym == 0 && gskew == 0 && offband == 0) ? 0 : 9;
}
