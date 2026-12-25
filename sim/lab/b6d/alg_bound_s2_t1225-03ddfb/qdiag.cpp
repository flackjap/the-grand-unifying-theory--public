// Diagnostic for deviation D2 (REPORT.md): which Q_tot string does the UNMODIFIED stage-2a solver's own
// observable block print, and which does a separately compiled copy of the Q_tot line print?
// Q_tot is sigma-independent, so a cap-1 run of the solver's own 'one' path suffices.
// Build: g++ -O3 -std=c++17 -Wall -DSOLVER_SRC=... qdiag.cpp   (see README.md)
#define main b6d_solver_main_unused
#include SOLVER_SRC
#undef main
int main(int argc, char** argv) {
    if (argc != 6) { std::fprintf(stderr, "usage: qdiag id Lrho Lz h R\n"); return 2; }
    double Lrho = std::atof(argv[2]), Lz = std::atof(argv[3]), h = std::atof(argv[4]), R = std::atof(argv[5]);
    run_one(argv[1], Lrho, Lz, h, "two", R, 1, 1e-11, std::vector<int>{1});   // solver's own CK line (Q_tot = field 16)
    // copy of the field set-up (psi only) and of the Q_tot line, as in algb2.cpp setup()/observe()
    RadialSoliton S1 = build_mfls(0.60);
    AxisymGrid g(Lrho, Lz, h);
    const int Nr = g.Nr, Nz = g.Nz; double zA = -0.5 * R, zB = 0.5 * R;
    double Rsep = std::abs(zB - zA), sbgA = std::max(0.5, 1.0 - S1.C_1d / Rsep), sbgB = std::max(0.5, 1.0 - S1.C_1d / Rsep);
    double cth = std::cos(0.0), sth = std::sin(0.0); int signB = +1;
    double Q_tot = 0.0, Q_noFMA = 0.0;
    for (int i = 0; i < Nr - 1; ++i) {
        double r_i = g.rho(i), dV = 2.0 * PI * r_i * h * h;
        for (int j = 1; j < Nz - 1; ++j) {
            double z_j = g.z(j);
            double rA = std::hypot(r_i, z_j - zA), fA = sbgA * S1.eval_f(sbgA * rA), wA = sbgA * S1.omega;
            double rB = std::hypot(r_i, z_j - zB), fB = sbgB * S1.eval_f(sbgB * rB), wB = sbgB * S1.omega;
            double re = fA + fB * cth, im = 0.0 + fB * sth, ret = 0.0 + signB * wB * fB * sth, imt = -wA * fA + -signB * wB * fB * cth;
            Q_tot += -2.0 * (re * imt - im * ret) * dV;
            volatile double p1 = re * imt, p2 = im * ret; double d = p1 - p2; volatile double t = -2.0 * d; volatile double t2 = t * dV;
            Q_noFMA += t2;
        }
    }
    std::printf("COPY_Q_tot=%.15e\nCOPY_Q_tot_noFMA=%.15e\n", Q_tot, Q_noFMA);
    return 0;
}
