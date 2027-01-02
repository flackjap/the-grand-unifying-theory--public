// B4k OQ5-1 stage 2a (t0102-eb990f): export the radial background (a = r f, s = r sigma) produced by the UNMODIFIED
// B4s solver make_background() (sim/lab/b4s/b4s_spectral.cpp, included verbatim; its main() renamed by the preprocessor).
// Output (text): "# key value" header, then "g r a s" per grid point as hex floats (%a: every double exactly).
// Build: g++ -O2 -std=c++17 export_bg.cpp -o export_bg -framework Accelerate   (or -llapack -lblas)
// Usage: export_bg omega h r_max out.txt
#define main b4s_original_main_unused
#include "../../b4s/b4s_spectral.cpp"
#undef main

int main(int argc, char** argv) {
  if (argc < 5) { fprintf(stderr, "usage: export_bg omega h r_max out.txt\n"); return 1; }
  double w = atof(argv[1]), h = atof(argv[2]), R = atof(argv[3]);
  Grid g(h, R);
  Background B = make_background(w, g, false);
  FILE* o = fopen(argv[4], "w");
  if (!o) { fprintf(stderr, "cannot open %s\n", argv[4]); return 1; }
  fprintf(o, "# omega %.17g\n# h %.17g\n# r_max %.17g\n# N %d\n", w, h, R, g.N);
  fprintf(o, "# newton_res %.6e\n# newton_it %d\n# nodeless %d\n# Q %.12f\n# C %.12f\n", B.newton_res, B.newton_it,
          (int)B.nodeless, B.Q, B.C);
  for (int i = 0; i < g.N; i++) fprintf(o, "g %a %a %a\n", g.r[i], B.a[i], B.s[i]);
  fclose(o);
  printf("BG omega=%.3f h=%.3f r_max=%.1f N=%d newton_res=%.3e it=%d nodeless=%d Q=%.10f C=%.10f\n", w, h, R, g.N,
         B.newton_res, B.newton_it, (int)B.nodeless, B.Q, B.C);
  return 0;
}
