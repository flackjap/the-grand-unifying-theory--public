// Issue #7 Housekeeping Replay:
//   Source-Matched Before-vs-After Replay of Historical Phase F1, H1, and I1 Simulations
//   Comparing the Historical Defective `tqli` Eigensolver (`if (r == 0.0 && m > l) continue;`,
//   silent `iter > 80` break) vs. the Corrected Guarded `tqli` Eigensolver (`bool broke`,
//   hard nonconvergence exit `iter > 200`, per-call residual & orthogonality < 1e-11).
//
// Historical Preservation Rule:
//   Original files sim/f1_sorkin_entanglement.cpp, sim/h1_curved_sj_bd.cpp, and
//   sim/i1_curved_mutual_info_and_defects.cpp remain 100% UNMODIFIED.
//   This standalone replay preserves the EXACT original PRNG seeds (2026112201ULL,
//   2026112208ULL, 2026112209ULL), RNG draw order, geometries, ensembles, and entropy
//   formulas, varying ONLY the symmetric eigensolver (plus the explicit I1-2A isolation arms).
//
// Compile: g++ -O3 -std=c++17 -Wall -Wextra sim/replay_f1_h1_i1_fixed_tqli.cpp -o sim/replay_f1_h1_i1_fixed_tqli
// Regenerate data: ./sim/replay_f1_h1_i1_fixed_tqli
// Regression check: ./sim/replay_f1_h1_i1_fixed_tqli --check --no-write
// Discriminating boundary self-test (must exit 0): ./sim/replay_f1_h1_i1_fixed_tqli --self-test-boundaries
// Single-field negative control (must exit 1): ./sim/replay_f1_h1_i1_fixed_tqli --self-test-fail

#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <filesystem>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <random>
#include <string>
#include <utility>
#include <vector>

namespace fs = std::filesystem;

static constexpr double PI = 3.14159265358979323846;

static std::ofstream open_checked_out(const fs::path& p) {
    std::ofstream out(p);
    if (!out.is_open()) {
        std::cerr << "[HARD I/O FAIL] Cannot open output file for writing: " << p << "\n";
        std::exit(1);
    }
    return out;
}

static void close_checked_out(std::ofstream& out, const fs::path& p) {
    out.flush();
    if (!out.good()) {
        std::cerr << "[HARD I/O FAIL] Write/flush failed for output file: " << p << "\n";
        std::exit(1);
    }
    out.close();
}

struct ReplayOutcome {
    // F1 (all 7 printed sub-diamond rows + 4 summary stats)
    double f1_sraw_old[7] = {}, f1_ssy_old[7] = {};
    double f1_c_old = 0, f1_c_fix = 0, f1_praw_old = 0, f1_praw_fix = 0;
    double f1_rest_old = 0, f1_boost_diff_old = 0, f1_boost_diff_fix = 0;
    double f1_max_per_real_diff = 0;
    // H1 (all 7 printed curved spacetime rows + 2 slopes)
    double h1_sraw_old[7] = {}, h1_ssy_old[7] = {};
    double h1_slope_sy_old = 0, h1_slope_sy_fix = 0, h1_slope_raw_old = 0, h1_slope_raw_fix = 0;
    double h1_max_per_real_diff = 0;
    // I1 (all 3 I1-1 rows x 5 cols, all 4 I1-2A rows, all 3 I1-2B rows)
    double i1_1_sy_old[3][3] = {}, i1_1_diff_sy_old[3] = {}, i1_1_diff_raw_old[3] = {};
    double i1_1_max_per_real_diff = 0;
    double i1_2a_raw_old[4] = {}, i1_2a_armA[4] = {}, i1_2a_armB[4] = {};
    double i1_2a_armC1[4] = {}, i1_2a_armC2[4] = {};
    int i1_2a_negA_total = 0, i1_2a_negB_total = 0, i1_2a_negC1_total = 0, i1_2a_negC2_total = 0;
    double i1_2b_m0_old[3] = {}, i1_2b_m3_old[3] = {};
    double i1_2b_max_per_real_diff = 0;
    // Solver stats
    long long f1_old_false_skips = 0, h1_old_false_skips = 0, i1_old_false_skips = 0;
    long long f1_fix_calls = 0, h1_fix_calls = 0, i1_fix_calls = 0;
    long long f1_fix_false_skips = 0, h1_fix_false_skips = 0, i1_fix_false_skips = 0;
    double i1_old_max_res = 0, max_fix_res = 0, max_fix_ortho = 0;
};

static int run_regression_assertions(const ReplayOutcome& o, int* out_passed = nullptr, int* out_failed = nullptr, bool quiet = false) {
    int passed = 0, failed = 0;
    auto check_fmt = [&](const char* name, const char* fmt, double actual, const char* expected_str) {
        char buf[64];
        std::snprintf(buf, sizeof(buf), fmt, actual);
        if (std::isfinite(actual) && std::string(buf) == expected_str) {
            ++passed;
        } else {
            ++failed;
            if (!quiet) {
                std::cerr << "  [FAIL] " << name << " | formatted=\"" << buf
                          << "\" expected=\"" << expected_str << "\" (raw="
                          << std::setprecision(17) << actual << ")\n";
            }
        }
    };
    auto check_true = [&](const char* name, bool cond, const std::string& detail = "") {
        if (cond) {
            ++passed;
        } else {
            ++failed;
            if (!quiet) {
                std::cerr << "  [FAIL] " << name << (detail.empty() ? "" : (" | " + detail)) << "\n";
            }
        }
    };

    // 1. Exact formatted-string baseline checks for the 63 pinned historical entropy/MI table values
    //    and selected summary values of the untouched original executables (sim/f1, sim/h1, sim/i1)
    //    at their exact printf precision (auxiliary columns such as SEs and mode counts are outside
    //    these 63 pinned string checks).
    const char* orig_f1_sraw[7] = {"3.2926", "7.4099", "14.2041", "23.2817", "34.9363", "46.3051", "40.9049"};
    const char* orig_f1_ssy[7]  = {"2.0475", "2.9189", "3.0415",  "3.2947",  "3.1084",  "2.4574",  "1.7472"};
    for (int k = 0; k < 7; ++k) {
        check_fmt("Orig F1 S_raw row", "%.4f", o.f1_sraw_old[k], orig_f1_sraw[k]);
        check_fmt("Orig F1 S_SY row",  "%.4f", o.f1_ssy_old[k],  orig_f1_ssy[k]);
    }
    check_fmt("Orig F1 p_raw",       "%.3f",  o.f1_praw_old,       "1.849");
    check_fmt("Orig F1 c_eff",       "%.3f",  o.f1_c_old,          "4.201");
    check_fmt("Orig F1 boost S_rest","%.10f", o.f1_rest_old,       "2.7764215833");
    check_fmt("Orig F1 boost diff",  "%.2e",  o.f1_boost_diff_old, "0.00e+00");

    const char* orig_h1_sraw[7] = {"32.8048", "32.7258", "32.4063", "32.7804", "32.2163", "32.7166", "32.2266"};
    const char* orig_h1_ssy[7]  = {"2.2055",  "2.2441",  "2.2360",  "2.2560",  "2.2632",  "2.2483",  "2.2909"};
    for (int k = 0; k < 7; ++k) {
        check_fmt("Orig H1 S_raw row", "%.4f", o.h1_sraw_old[k], orig_h1_sraw[k]);
        check_fmt("Orig H1 S_SY row",  "%.4f", o.h1_ssy_old[k],  orig_h1_ssy[k]);
    }
    check_fmt("Orig H1 slope_SY",  "%+.4f", o.h1_slope_sy_old,  "+0.0159");
    check_fmt("Orig H1 slope_raw", "%+.4f", o.h1_slope_raw_old, "-0.1057");

    const char* orig_i11_sy[3][3] = {
        {"2.0069", "2.0771", "2.1146"},
        {"2.0370", "2.0987", "2.0960"},
        {"1.9264", "1.9956", "1.9911"}
    };
    const char* orig_i11_dsy[3]  = {"+0.1077", "+0.0590", "+0.0646"};
    const char* orig_i11_draw[3] = {"+0.8139", "+0.4405", "+0.1243"};
    for (int m = 0; m < 3; ++m) {
        for (int c = 0; c < 3; ++c) {
            check_fmt("Orig I1-1 S_SY cell", "%.4f", o.i1_1_sy_old[m][c], orig_i11_sy[m][c]);
        }
        check_fmt("Orig I1-1 dS_SY(dS-AdS)",  "%+.4f", o.i1_1_diff_sy_old[m],  orig_i11_dsy[m]);
        check_fmt("Orig I1-1 dS_raw(dS-AdS)", "%+.4f", o.i1_1_diff_raw_old[m], orig_i11_draw[m]);
    }

    const char* orig_i12a_raw[4] = {"0.2688", "0.1936", "0.1278", "0.0951"};
    const char* orig_i12a_sy[4]  = {"0.1795", "-0.0055", "0.0514", "0.0841"};
    for (int k = 0; k < 4; ++k) {
        check_fmt("Orig I1-2A I_raw row", "%.4f", o.i1_2a_raw_old[k], orig_i12a_raw[k]);
        check_fmt("Orig I1-2A ArmA I_SY row", "%.4f", o.i1_2a_armA[k], orig_i12a_sy[k]);
    }

    const char* orig_i12b_m0[3] = {"0.1783", "0.1822", "0.2039"};
    const char* orig_i12b_m3[3] = {"0.1583", "0.1547", "0.1691"};
    for (int k = 0; k < 3; ++k) {
        check_fmt("Orig I1-2B I_raw m=0 row", "%.4f", o.i1_2b_m0_old[k], orig_i12b_m0[k]);
        check_fmt("Orig I1-2B I_raw m=3 row", "%.4f", o.i1_2b_m3_old[k], orig_i12b_m3[k]);
    }

    // 2. Per-realization exact double equality where defect did not fire
    check_true("F1 per-realization max|old-fix| == 0.0", o.f1_max_per_real_diff == 0.0);
    check_true("H1 per-realization max|old-fix| == 0.0", o.h1_max_per_real_diff == 0.0);
    check_true("I1-1 per-realization max|old-fix| == 0.0", o.i1_1_max_per_real_diff == 0.0);
    check_true("I1-2B per-realization max|old-fix| == 0.0", o.i1_2b_max_per_real_diff == 0.0);

    // 3. Solver bug telemetry & fixed-arm guards
    check_true("Old F1 r0_false_skips == 0", o.f1_old_false_skips == 0);
    check_true("Old H1 r0_false_skips == 0", o.h1_old_false_skips == 0);
    check_true("Old I1 r0_false_skips == 4", o.i1_old_false_skips == 4);
    check_true("Old I1 max_rel_res > 0.5 (defect active)", o.i1_old_max_res > 0.5);
    check_true("Fixed arms r0_false_skips == 0", (o.f1_fix_false_skips + o.h1_fix_false_skips + o.i1_fix_false_skips) == 0);
    check_true("Fixed arms max_rel_res < 1e-11", o.max_fix_res < 1e-11);
    check_true("Fixed arms max_ortho < 1e-11", o.max_fix_ortho < 1e-11);

    // 4. I1-2A causal isolation invariants (seed 2026112209ULL)
    check_true("I1-2A gap=0.05 ArmB reproduces ArmA (|ArmB-ArmA| < 1e-12)", std::abs(o.i1_2a_armB[1] - o.i1_2a_armA[1]) < 1e-12);
    check_fmt("I1-2A gap=0.05 ArmB printed string matches -0.0055", "%.4f", o.i1_2a_armB[1], "-0.0055");
    double d_g12 = o.i1_2a_armB[2] - o.i1_2a_armA[2];
    check_true("I1-2A gap=0.12 tqli bug shift in [1e-3, 2e-3]", d_g12 > 1e-3 && d_g12 < 2e-3);
    check_true("I1-2A mismatched arms have 23/128 negatives", o.i1_2a_negA_total == 23 && o.i1_2a_negB_total == 23);
    check_true("I1-2A matched ArmC1 has 0/128 negatives", o.i1_2a_negC1_total == 0);
    check_true("I1-2A matched ArmC2 has 0/128 negatives", o.i1_2a_negC2_total == 0);
    check_true("I1-2A matched ArmC1 strictly monotonically decays with gap",
               o.i1_2a_armC1[0] > o.i1_2a_armC1[1] && o.i1_2a_armC1[1] > o.i1_2a_armC1[2] && o.i1_2a_armC1[2] > o.i1_2a_armC1[3] && o.i1_2a_armC1[3] > 0.0);
    check_true("I1-2A matched ArmC2 strictly monotonically decays with gap",
               o.i1_2a_armC2[0] > o.i1_2a_armC2[1] && o.i1_2a_armC2[1] > o.i1_2a_armC2[2] && o.i1_2a_armC2[2] > o.i1_2a_armC2[3] && o.i1_2a_armC2[3] > 0.0);

    if (out_passed) *out_passed = passed;
    if (out_failed) *out_failed = failed;
    if (!quiet) {
        std::cout << "REPLAY REGRESSION CHECKS: " << passed << " passed, " << failed << " failed\n";
    }
    return failed;
}

static ReplayOutcome make_known_good_outcome() {
    ReplayOutcome g{};
    const double f1_sr[7] = {3.292554868458442, 7.4099479036009726, 14.204113302074836, 23.281709359000622,
                             34.936280362940721, 46.305081641694059, 40.904930572098046};
    const double f1_sy[7] = {2.0475043477126915, 2.9188570165642713, 3.0414796005902125, 3.2947015850930383,
                             3.1083593637159495, 2.4574441581777711, 1.7472139984162591};
    for (int k = 0; k < 7; ++k) { g.f1_sraw_old[k] = f1_sr[k]; g.f1_ssy_old[k] = f1_sy[k]; }
    g.f1_c_old = g.f1_c_fix = 4.2010996301224148;
    g.f1_praw_old = g.f1_praw_fix = 1.849188314122767;
    g.f1_rest_old = 2.7764215833;
    g.f1_boost_diff_old = g.f1_boost_diff_fix = 0.0;
    g.f1_max_per_real_diff = 0.0;

    const double h1_sr[7] = {32.804848195266302, 32.725751028099566, 32.406292293366015, 32.780397742766525,
                             32.216259276371161, 32.716590479487998, 32.22659158696365};
    const double h1_sy[7] = {2.2055235726639264, 2.2441346598032594, 2.2360181745755514, 2.2559858001139159,
                             2.2631506967799626, 2.2482828978903915, 2.2908908931820511};
    for (int k = 0; k < 7; ++k) { g.h1_sraw_old[k] = h1_sr[k]; g.h1_ssy_old[k] = h1_sy[k]; }
    g.h1_slope_sy_old = g.h1_slope_sy_fix = 0.015860007702847203;
    g.h1_slope_raw_old = g.h1_slope_raw_fix = -0.10571802406656597;
    g.h1_max_per_real_diff = 0.0;

    const double i11_sy[3][3] = {
        {2.0069332424774635, 2.0770644742523792, 2.114609784473664},
        {2.0370481663406599, 2.0986885942874558, 2.096006740771688},
        {1.9264240605831602, 1.9956343423764682, 1.9910502077810175}
    };
    const double i11_dsy[3]  = {0.10767654199620047, 0.058958574431028143, 0.064626147197857309};
    const double i11_draw[3] = {0.81394353337267944, 0.44053297420703785,  0.12432593512415835};
    for (int m = 0; m < 3; ++m) {
        for (int c = 0; c < 3; ++c) g.i1_1_sy_old[m][c] = i11_sy[m][c];
        g.i1_1_diff_sy_old[m] = i11_dsy[m];
        g.i1_1_diff_raw_old[m] = i11_draw[m];
    }
    g.i1_1_max_per_real_diff = 0.0;

    const double i12a_raw[4] = {0.2688201531572082, 0.19360007606097238, 0.12783997152502219, 0.09509014953242298};
    const double i12a_A[4]   = {0.17947086717909877, -0.0055359407859610216, 0.051374644499898023, 0.084116694927775404};
    const double i12a_B[4]   = {0.17947086717909877, -0.0055359407859610216, 0.052731759045914497, 0.084116694927775404};
    const double i12a_C1[4]  = {0.1716902525765861,  0.11533836678091154,    0.062441415113937429, 0.037372560021310536};
    const double i12a_C2[4]  = {0.17408419449574317, 0.11617578966851048,    0.063548673576035788, 0.037292521900107276};
    for (int k = 0; k < 4; ++k) {
        g.i1_2a_raw_old[k] = i12a_raw[k]; g.i1_2a_armA[k] = i12a_A[k]; g.i1_2a_armB[k] = i12a_B[k];
        g.i1_2a_armC1[k] = i12a_C1[k]; g.i1_2a_armC2[k] = i12a_C2[k];
    }
    g.i1_2a_negA_total = 23; g.i1_2a_negB_total = 23; g.i1_2a_negC1_total = 0; g.i1_2a_negC2_total = 0;

    const double i12b_m0[3] = {0.17831698430407913, 0.18224919108880383, 0.20386759946687125};
    const double i12b_m3[3] = {0.15831363065068493, 0.15469782955768444, 0.16905447560750173};
    for (int k = 0; k < 3; ++k) { g.i1_2b_m0_old[k] = i12b_m0[k]; g.i1_2b_m3_old[k] = i12b_m3[k]; }
    g.i1_2b_max_per_real_diff = 0.0;

    g.f1_old_false_skips = 0; g.h1_old_false_skips = 0; g.i1_old_false_skips = 4;
    g.f1_fix_calls = 434; g.h1_fix_calls = 2352; g.i1_fix_calls = 7424;
    g.f1_fix_false_skips = 0; g.h1_fix_false_skips = 0; g.i1_fix_false_skips = 0;
    g.i1_old_max_res = 7.1762089054e-01;
    g.max_fix_res = 4.0682688538e-15;
    g.max_fix_ortho = 4.6567259879e-15;
    return g;
}

static int run_boundary_negative_self_tests() {
    std::cout << "[Boundary Self-Test] Verifying discriminating single-field display-boundary controls...\n";
    const ReplayOutcome good = make_known_good_outcome();
    int total_cases = 0, bad_cases = 0;
    auto verify_case = [&](const char* label, const ReplayOutcome& candidate, int expected_failures) {
        ++total_cases;
        int p = 0, f = 0;
        run_regression_assertions(candidate, &p, &f, /*quiet=*/true);
        if (f == expected_failures && (p + f) == 82) {
            std::cout << "  [PASS] " << label << " -> " << p << " passed, " << f
                      << " failed (expected " << expected_failures << ")\n";
        } else {
            ++bad_cases;
            std::cerr << "  [FAIL] " << label << " -> got " << p << " passed, " << f
                      << " failed (expected " << expected_failures << " failures out of 82)\n";
        }
    };

    // 0. Unmodified known-good fixture MUST pass all 82/82 assertions
    verify_case("Known-good baseline passes 82/82", good, 0);

    // 1. Sub-rounding perturbation preserving displayed string MUST still pass 82/82
    {
        ReplayOutcome c = good;
        c.f1_c_old = 4.20111; // still formats "4.201"
        verify_case("Sub-rounding perturbation preserving \"4.201\" passes 82/82", c, 0);
    }

    // 2-10. Targeted single-field mutations starting from the passing baseline
    {
        ReplayOutcome c = good;
        c.f1_c_old = 4.20155; // %.3f -> "4.202" != "4.201" (within loose 1e-3 tol)
        verify_case("Mutate ONLY f1_c_old (%.3f: \"4.202\" != \"4.201\")", c, 1);
    }
    {
        ReplayOutcome c = good;
        c.h1_ssy_old[0] = 2.20559; // %.4f -> "2.2056" != "2.2055"
        verify_case("Mutate ONLY h1_ssy_old[0] (%.4f: \"2.2056\" != \"2.2055\")", c, 1);
    }
    {
        ReplayOutcome c = good;
        c.h1_slope_sy_old = 0.01596; // %+.4f -> "+0.0160" != "+0.0159"
        verify_case("Mutate ONLY h1_slope_sy_old (%+.4f: \"+0.0160\" != \"+0.0159\")", c, 1);
    }
    {
        ReplayOutcome c = good;
        c.f1_rest_old = 2.7764215842; // %.10f -> "2.7764215842" != "2.7764215833"
        verify_case("Mutate ONLY f1_rest_old (%.10f last-digit shift)", c, 1);
    }
    {
        ReplayOutcome c = good;
        c.f1_boost_diff_old = 1.0e-12; // %.2e -> "1.00e-12" != "0.00e+00"
        verify_case("Mutate ONLY f1_boost_diff_old (%.2e: \"1.00e-12\" != \"0.00e+00\")", c, 1);
    }
    {
        ReplayOutcome c = good;
        c.i1_2a_armA[0] = 0.17956; // %.4f -> "0.1796" != "0.1795"
        verify_case("Mutate ONLY i1_2a_armA[0] (%.4f: \"0.1796\" != \"0.1795\")", c, 1);
    }
    {
        ReplayOutcome c = good;
        c.i1_2a_armA[1] = -0.00556; // %.4f -> "-0.0056" != "-0.0055"
        c.i1_2a_armB[1] = -0.00556; // keeps |ArmB-ArmA|<1e-12 true; trips both ArmA & ArmB string checks
        verify_case("Mutate I1-2A gap=0.05 ArmA=ArmB (%.4f: \"-0.0056\" != \"-0.0055\")", c, 2);
    }
    {
        ReplayOutcome c = good;
        c.i1_2a_negC1_total = 1; // invariant check
        verify_case("Mutate ONLY i1_2a_negC1_total (0 -> 1 invariant)", c, 1);
    }
    {
        ReplayOutcome c = good;
        c.f1_sraw_old[0] = std::numeric_limits<double>::quiet_NaN();
        verify_case("Mutate ONLY f1_sraw_old[0] to NaN", c, 1);
    }

    std::cout << "BOUNDARY SELF-TEST SUMMARY: " << (total_cases - bad_cases)
              << "/" << total_cases << " discriminating controls passed\n";
    return (bad_cases == 0) ? 0 : 1;
}

struct Mat {
    int n;
    std::vector<double> a;
    Mat(int n_ = 0) : n(n_), a(size_t(n_) * n_, 0.0) {}
    inline double& operator()(int i, int j) { return a[size_t(i) * n + j]; }
    inline double operator()(int i, int j) const { return a[size_t(i) * n + j]; }
};

struct SolverStats {
    long long calls = 0;
    long long r_zero_bug_triggers = 0;  // historical `r == 0.0 && m > l` when loop finished normally OR broke
    long long r_zero_false_skips = 0;   // specifically when loop did NOT break (`!broke`) yet `r == 0.0`!
    long long r_zero_breaks = 0;        // when `if (r == 0.0) { ... break; }` fired inside loop
    long long iter_overflows = 0;       // historical silent `iter > 80` breaks
    double max_rel_res = 0.0;
    double max_ortho = 0.0;
    int max_iters = 0;
};

static void measure_eigen_quality(const Mat& A, const std::vector<double>& d, const Mat& Z,
                                  double& rel_res_out, double& ortho_out) {
    int n = A.n;
    if (n == 0) { rel_res_out = 0.0; ortho_out = 0.0; return; }
    double normA2 = 0.0, res2 = 0.0;
    for (int i = 0; i < n; ++i)
        for (int j = 0; j < n; ++j)
            normA2 += A(i, j) * A(i, j);
    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < n; ++j) {
            double az = 0.0;
            for (int k = 0; k < n; ++k) az += A(i, k) * Z(k, j);
            double diff = az - Z(i, j) * d[j];
            res2 += diff * diff;
        }
    }
    rel_res_out = std::sqrt(res2) / std::max(1.0, std::sqrt(normA2));

    double o2 = 0.0;
    for (int i = 0; i < n; ++i) {
        for (int j = i; j < n; ++j) {
            double dot = 0.0;
            for (int k = 0; k < n; ++k) dot += Z(k, i) * Z(k, j);
            double target = (i == j) ? 1.0 : 0.0;
            double diff = dot - target;
            o2 += (i == j) ? (diff * diff) : (2.0 * diff * diff);
        }
    }
    ortho_out = std::sqrt(o2) / std::max(1.0, std::sqrt(double(n)));
}

// Exact verbatim historical `tqli` (from f1:132, h1:122, i1:113) with passive instrumentation ONLY.
static void eigen_sym_ql_historical(const Mat& A, std::vector<double>& d, Mat& Z, SolverStats& st) {
    int n = A.n;
    d.assign(n, 0.0);
    std::vector<double> e(n, 0.0);
    Z = A;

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
                e[i] = scale * g;
                h -= f * g;
                Z(i, l) = f - g;
                f = 0.0;
                for (int j = 0; j <= l; ++j) {
                    Z(j, i) = Z(i, j) / h;
                    g = 0.0;
                    for (int k = 0; k <= j; ++k) g += Z(j, k) * Z(i, k);
                    for (int k = j + 1; k <= l; ++k) g += Z(k, j) * Z(i, k);
                    e[j] = g / h;
                    f += e[j] * Z(i, j);
                }
                double hh = f / (h + h);
                for (int j = 0; j <= l; ++j) {
                    f = Z(i, j);
                    e[j] = g = e[j] - hh * f;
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
            if (++iter > 80) { ++st.iter_overflows; break; }
            if (iter > st.max_iters) st.max_iters = iter;
            double g = (d[l + 1] - d[l]) / (2.0 * e[l]);
            double r = std::hypot(g, 1.0);
            g = d[m] - d[l] + e[l] / (g + ((g >= 0.0) ? std::abs(r) : -std::abs(r)));
            double s = 1.0, c = 1.0, p = 0.0;
            bool broke = false;
            for (int i = m - 1; i >= l; --i) {
                double f = s * e[i], b = c * e[i];
                e[i + 1] = r = std::hypot(f, g);
                if (r == 0.0) { d[i + 1] -= p; e[m] = 0.0; broke = true; ++st.r_zero_breaks; break; }
                s = f / r; c = g / r;
                g = d[i + 1] - p;
                r = (d[i] - g) * s + 2.0 * c * b;
                d[i + 1] = g + (p = s * r);
                g = c * r - b;
                for (int k = 0; k < n; ++k) {
                    f = Z(k, i + 1);
                    Z(k, i + 1) = s * Z(k, i) + c * f;
                    Z(k, i) = c * Z(k, i) - s * f;
                }
            }
            if (r == 0.0 && m > l) {
                ++st.r_zero_bug_triggers;
                if (!broke) ++st.r_zero_false_skips;
                continue;
            }
            d[l] -= p; e[l] = g; e[m] = 0.0;
        }
    }
    ++st.calls;
    double rr = 0.0, oo = 0.0;
    measure_eigen_quality(A, d, Z, rr, oo);
    st.max_rel_res = std::max(st.max_rel_res, rr);
    st.max_ortho = std::max(st.max_ortho, oo);
}

// Corrected guarded `tqli` eigensolver (bool broke, hard nonconvergence exit at iter > 200,
// and hard eigenpair residual & orthogonality guards < 1e-11).
static void eigen_sym_ql_fixed(const Mat& A, std::vector<double>& d, Mat& Z, SolverStats& st, const char* ctx) {
    int n = A.n;
    d.assign(n, 0.0);
    std::vector<double> e(n, 0.0);
    Z = A;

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
                e[i] = scale * g;
                h -= f * g;
                Z(i, l) = f - g;
                f = 0.0;
                for (int j = 0; j <= l; ++j) {
                    Z(j, i) = Z(i, j) / h;
                    g = 0.0;
                    for (int k = 0; k <= j; ++k) g += Z(j, k) * Z(i, k);
                    for (int k = j + 1; k <= l; ++k) g += Z(k, j) * Z(i, k);
                    e[j] = g / h;
                    f += e[j] * Z(i, j);
                }
                double hh = f / (h + h);
                for (int j = 0; j <= l; ++j) {
                    f = Z(i, j);
                    e[j] = g = e[j] - hh * f;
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
                std::cerr << "[HARD FAIL] eigen_sym_ql_fixed failed to converge in " << ctx
                          << " (l=" << l << ", m=" << m << ", n=" << n << ")\n";
                std::exit(1);
            }
            if (iter > st.max_iters) st.max_iters = iter;
            double g = (d[l + 1] - d[l]) / (2.0 * e[l]);
            double r = std::hypot(g, 1.0);
            g = d[m] - d[l] + e[l] / (g + ((g >= 0.0) ? std::abs(r) : -std::abs(r)));
            double s = 1.0, c = 1.0, p = 0.0;
            bool broke = false;
            for (int i = m - 1; i >= l; --i) {
                double f = s * e[i], b = c * e[i];
                e[i + 1] = r = std::hypot(f, g);
                if (r == 0.0) { d[i + 1] -= p; e[m] = 0.0; broke = true; ++st.r_zero_breaks; break; }
                s = f / r; c = g / r;
                g = d[i + 1] - p;
                r = (d[i] - g) * s + 2.0 * c * b;
                d[i + 1] = g + (p = s * r);
                g = c * r - b;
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
    ++st.calls;
    for (int i = 0; i < n; ++i) {
        if (!std::isfinite(d[i])) {
            std::cerr << "[HARD FAIL] non-finite eigenvalue in " << ctx << "\n";
            std::exit(1);
        }
    }
    double rr = 0.0, oo = 0.0;
    measure_eigen_quality(A, d, Z, rr, oo);
    st.max_rel_res = std::max(st.max_rel_res, rr);
    st.max_ortho = std::max(st.max_ortho, oo);
    if (!(rr < 1e-11) || !(oo < 1e-11)) {
        std::cerr << "[HARD FAIL] eigenpair guard failed in " << ctx
                  << " rel_res=" << rr << " ortho=" << oo << "\n";
        std::exit(1);
    }
}

static void solve_sym(const Mat& A, std::vector<double>& d, Mat& Z, bool fixed, SolverStats& st, const char* ctx) {
    if (fixed) eigen_sym_ql_fixed(A, d, Z, st, ctx);
    else eigen_sym_ql_historical(A, d, Z, st);
}

// Source-matched entropy for F1 / H1 (always projects DtD > max(1e-12, cut2); min_m = 2 for F1, 4 for H1)
static double sorkin_entropy_fh(const Mat& R_sub, const Mat& D_sub, double lam_cut, int min_m,
                                int& n_kept, bool fixed, SolverStats& st, const char* ctx) {
    int m = R_sub.n;
    if (m < min_m) { n_kept = 0; return 0.0; }
    Mat DtD(m);
    for (int i = 0; i < m; ++i)
        for (int j = i; j < m; ++j) {
            double s = 0.0;
            for (int k = 0; k < m; ++k) s += D_sub(k, i) * D_sub(k, j);
            DtD(i, j) = DtD(j, i) = s;
        }
    std::vector<double> evD; Mat VD;
    solve_sym(DtD, evD, VD, fixed, st, ctx);

    std::vector<int> keep;
    double cut2 = lam_cut * lam_cut;
    for (int k = 0; k < m; ++k)
        if (evD[k] > std::max(1e-12, cut2)) keep.push_back(k);
    n_kept = static_cast<int>(keep.size());
    if (n_kept < 2) return 0.0;

    int p = n_kept;
    auto project = [&](const Mat& X) {
        std::vector<double> T(size_t(m) * p, 0.0);
        for (int i = 0; i < m; ++i)
            for (int j = 0; j < p; ++j) {
                int kj = keep[j]; double s = 0.0;
                for (int l = 0; l < m; ++l) s += X(i, l) * VD(l, kj);
                T[size_t(i) * p + j] = s;
            }
        Mat Out(p);
        for (int i = 0; i < p; ++i) {
            int ki = keep[i];
            for (int j = 0; j < p; ++j) {
                double s = 0.0;
                for (int l = 0; l < m; ++l) s += VD(l, ki) * T[size_t(l) * p + j];
                Out(i, j) = s;
            }
        }
        return Out;
    };
    Mat Rt = project(R_sub);
    Mat Dt = project(D_sub);

    std::vector<double> evR; Mat VR;
    solve_sym(Rt, evR, VR, fixed, st, ctx);
    Mat Rih(p);
    for (int i = 0; i < p; ++i)
        for (int j = i; j < p; ++j) {
            double s = 0.0;
            for (int k = 0; k < p; ++k)
                if (evR[k] > 1e-13) s += VR(i, k) * (1.0 / std::sqrt(evR[k])) * VR(j, k);
            Rih(i, j) = Rih(j, i) = s;
        }
    std::vector<double> tmp(size_t(p) * p, 0.0);
    for (int i = 0; i < p; ++i)
        for (int k = 0; k < p; ++k) {
            double rik = Rih(i, k);
            for (int j = 0; j < p; ++j) tmp[size_t(i) * p + j] += rik * Dt(k, j);
        }
    Mat B(p);
    for (int i = 0; i < p; ++i)
        for (int j = 0; j < p; ++j) {
            double s = 0.0;
            for (int k = 0; k < p; ++k) s += tmp[size_t(i) * p + k] * Rih(k, j);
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
    solve_sym(A, evA, VA, fixed, st, ctx);

    double S = 0.0;
    for (double mu : evA) {
        if (mu <= 1e-13) continue;
        double nu = 1.0 / std::sqrt(mu);
        if (nu <= 0.5 + 1e-11) continue;
        double vp = nu + 0.5, vm = nu - 0.5;
        S += 0.5 * (vp * std::log(vp) - vm * std::log(vm));
    }
    return S;
}

// Source-matched entropy for I1 (verbatim branch `if (lam_cut > 0.0) ... else { Rt = R_sub; Dt = D_sub; }`)
static double sorkin_entropy_i1(const Mat& R_sub, const Mat& D_sub, double lam_cut,
                                bool fixed, SolverStats& st, const char* ctx) {
    int m = R_sub.n;
    if (m < 2) return 0.0;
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
        solve_sym(DtD, evD, VD, fixed, st, ctx);
        std::vector<int> keep;
        double cut2 = lam_cut * lam_cut;
        for (int k = 0; k < m; ++k) if (evD[k] > std::max(1e-12, cut2)) keep.push_back(k);
        p = static_cast<int>(keep.size());
        if (p < 2) return 0.0;
        auto project = [&](const Mat& X) {
            std::vector<double> T(size_t(m) * p, 0.0);
            for (int i = 0; i < m; ++i)
                for (int j = 0; j < p; ++j) {
                    int kj = keep[j]; double s = 0.0;
                    for (int l = 0; l < m; ++l) s += X(i, l) * VD(l, kj);
                    T[size_t(i) * p + j] = s;
                }
            Mat Out(p);
            for (int i = 0; i < p; ++i) {
                int ki = keep[i];
                for (int j = 0; j < p; ++j) {
                    double s = 0.0;
                    for (int l = 0; l < m; ++l) s += VD(l, ki) * T[size_t(l) * p + j];
                    Out(i, j) = s;
                }
            }
            return Out;
        };
        Rt = project(R_sub); Dt = project(D_sub);
    } else {
        Rt = R_sub; Dt = D_sub;
    }

    std::vector<double> evR; Mat VR;
    solve_sym(Rt, evR, VR, fixed, st, ctx);
    Mat Rih(p);
    for (int i = 0; i < p; ++i)
        for (int j = i; j < p; ++j) {
            double s = 0.0;
            for (int k = 0; k < p; ++k)
                if (evR[k] > 1e-13) s += VR(i, k) * (1.0 / std::sqrt(evR[k])) * VR(j, k);
            Rih(i, j) = Rih(j, i) = s;
        }
    std::vector<double> tmp(size_t(p) * p, 0.0);
    for (int i = 0; i < p; ++i)
        for (int k = 0; k < p; ++k) {
            double rik = Rih(i, k);
            for (int j = 0; j < p; ++j) tmp[size_t(i) * p + j] += rik * Dt(k, j);
        }
    Mat B(p);
    for (int i = 0; i < p; ++i)
        for (int j = 0; j < p; ++j) {
            double s = 0.0;
            for (int k = 0; k < p; ++k) s += tmp[size_t(i) * p + k] * Rih(k, j);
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
    solve_sym(A, evA, VA, fixed, st, ctx);

    double S = 0.0;
    for (double mu : evA) {
        if (mu <= 1e-13) continue;
        double nu = 1.0 / std::sqrt(mu);
        if (nu <= 0.5 + 1e-11) continue;
        double vp = nu + 0.5, vm = nu - 0.5;
        S += 0.5 * (vp * std::log(vp) - vm * std::log(vm));
    }
    return S;
}

static Mat build_R_from_Delta(const Mat& Delta, bool fixed, SolverStats& st, const char* ctx) {
    int N = Delta.n;
    Mat DtD(N);
    for (int i = 0; i < N; ++i)
        for (int j = i; j < N; ++j) {
            double s = 0.0;
            for (int k = 0; k < N; ++k) s += Delta(k, i) * Delta(k, j);
            DtD(i, j) = DtD(j, i) = s;
        }
    std::vector<double> ev; Mat V;
    solve_sym(DtD, ev, V, fixed, st, ctx);
    Mat R_sj(N);
    for (int i = 0; i < N; ++i)
        for (int j = i; j < N; ++j) {
            double s = 0.0;
            for (int k = 0; k < N; ++k)
                if (ev[k] > 1e-12) s += V(i, k) * std::sqrt(ev[k]) * V(j, k);
            R_sj(i, j) = R_sj(j, i) = 0.5 * s;
        }
    return R_sj;
}

static Mat build_massive_Delta(const std::vector<double>& u, const std::vector<double>& v, double mass, double rho) {
    int N = static_cast<int>(u.size());
    Mat C(N);
    for (int i = 0; i < N; ++i)
        for (int j = i + 1; j < N; ++j)
            if (u[i] < u[j] && v[i] < v[j]) C(i, j) = 1.0;
    double c_m = 0.5 * mass * mass / rho;
    Mat GR(N);
    for (int j = 1; j < N; ++j) {
        for (int i = j - 1; i >= 0; --i) {
            double val = 0.5 * C(i, j);
            if (c_m > 0.0 && C(i, j) > 0.0) {
                double s = 0.0;
                for (int k = i + 1; k < j; ++k)
                    if (C(i, k) > 0.0) s += GR(k, j);
                val -= c_m * s;
            }
            GR(i, j) = val;
        }
    }
    Mat Delta(N);
    for (int i = 0; i < N; ++i)
        for (int j = i + 1; j < N; ++j) {
            Delta(i, j) = GR(i, j);
            Delta(j, i) = -GR(i, j);
        }
    return Delta;
}

static Mat restrict_mat(const Mat& M, const std::vector<int>& idx) {
    int m = static_cast<int>(idx.size());
    Mat Out(m);
    for (int a = 0; a < m; ++a)
        for (int b = 0; b < m; ++b) Out(a, b) = M(idx[a], idx[b]);
    return Out;
}

static double diamond_L_for_volume(double V0, double H) {
    if (H < 1e-9) return 0.5 * std::sqrt(V0);
    return (std::acos(std::exp(-0.25 * H * H * V0)) / H) / std::sqrt(2.0);
}

int main(int argc, char** argv) {
    bool do_check = false;
    bool self_test_fail = false;
    bool self_test_boundaries = false;
    bool write_files = true;
    fs::path out_dir = "data/antigravity/replay_f1_h1_i1";

    for (int i = 1; i < argc; ++i) {
        std::string arg = argv[i];
        if (arg == "--check") { do_check = true; }
        else if (arg == "--no-write") { write_files = false; }
        else if (arg == "--self-test-fail") { self_test_fail = true; }
        else if (arg == "--self-test-boundaries") { self_test_boundaries = true; }
        else if (arg == "--out-dir" && i + 1 < argc) { out_dir = argv[++i]; }
        else {
            std::cerr << "Unknown argument: " << arg << "\n";
            return 1;
        }
    }

    if (self_test_boundaries) {
        return run_boundary_negative_self_tests();
    }

    if (self_test_fail) {
        std::cout << "[Negative Control] Starting from verified 82/82 passing baseline and mutating ONLY f1_c_old (4.201 -> 4.202)...\n";
        ReplayOutcome single_bad = make_known_good_outcome();
        int base_p = 0, base_f = 0;
        if (run_regression_assertions(single_bad, &base_p, &base_f, /*quiet=*/true) != 0) {
            std::cerr << "[INTERNAL ERROR] Known-good baseline failed (" << base_f << " failures) before mutation!\n";
            return 2;
        }
        single_bad.f1_c_old = 4.20155; // single-field 1-digit boundary shift: formats "4.202" != "4.201"
        int p = 0, f = 0;
        run_regression_assertions(single_bad, &p, &f, /*quiet=*/false);
        if (f != 1) {
            std::cerr << "[INTERNAL ERROR] Expected exactly 1 failure from single-field mutation, got " << f << "\n";
            return 2;
        }
        return 1; // exits specifically with status 1 on single-field boundary corruption
    }

    if (write_files) {
        std::error_code ec;
        fs::create_directories(out_dir, ec);
        if (ec) {
            std::cerr << "[HARD I/O FAIL] Cannot create output directory " << out_dir << ": " << ec.message() << "\n";
            return 1;
        }
    }

    ReplayOutcome ro;
    SolverStats st_f1_old, st_f1_fix;
    SolverStats st_h1_old, st_h1_fix;
    SolverStats st_i1_old, st_i1_fix;

    // =========================================================================
    // 1. REPLAY PHASE F1 (exact seed 2026112201ULL, N_big=500, N_ens=10)
    // =========================================================================
    std::cout << "=== [1/3] Replaying Phase F1 (seed 2026112201ULL, N_big=500, N_ens=10) ===\n";
    double f1_c_old = 0, f1_c_fix = 0, f1_praw_old = 0, f1_praw_fix = 0;
    double f1_boost_old = 0, f1_boost_fix = 0, f1_max_abs_diff = 0;
    {
        const int N_big = 500, N_ens = 10;
        const std::vector<double> r_fracs = {0.14, 0.20, 0.28, 0.38, 0.50, 0.68, 0.82};
        const double alpha_uv = 0.12;
        std::mt19937_64 rng(2026112201ULL);
        std::uniform_real_distribution<double> u_dist(-1.0, 1.0);

        std::vector<double> Sraw_o(r_fracs.size(), 0), Scut_o(r_fracs.size(), 0), nk_o(r_fracs.size(), 0);
        std::vector<double> Sraw_f(r_fracs.size(), 0), Scut_f(r_fracs.size(), 0), nk_f(r_fracs.size(), 0);
        std::vector<double> Nsub_sum(r_fracs.size(), 0);
        double rest_o = 0, boost_o = 0, rest_f = 0, boost_f = 0;

        for (int ens = 0; ens < N_ens; ++ens) {
            std::vector<double> u(N_big), v(N_big);
            for (int i = 0; i < N_big; ++i) { u[i] = u_dist(rng); v[i] = u_dist(rng); }
            Mat Delta(N_big);
            for (int i = 0; i < N_big; ++i)
                for (int j = 0; j < N_big; ++j)
                    if (u[i] < u[j] && v[i] < v[j]) { Delta(i, j) = +0.5; Delta(j, i) = -0.5; }
            Mat R_o = build_R_from_Delta(Delta, false, st_f1_old, "F1 global old");
            Mat R_f = build_R_from_Delta(Delta, true, st_f1_fix, "F1 global fix");

            for (size_t ri = 0; ri < r_fracs.size(); ++ri) {
                double rf = r_fracs[ri];
                std::vector<int> sub;
                for (int i = 0; i < N_big; ++i)
                    if (std::abs(u[i]) < rf && std::abs(v[i]) < rf) sub.push_back(i);
                int m = static_cast<int>(sub.size());
                Mat Ds = restrict_mat(Delta, sub);
                Mat Rso = restrict_mat(R_o, sub), Rsf = restrict_mat(R_f, sub);
                double lcut = alpha_uv * std::sqrt(double(m));
                int nkr_o = 0, nkc_o = 0, nkr_f = 0, nkc_f = 0;
                double sro = sorkin_entropy_fh(Rso, Ds, 0.0, 2, nkr_o, false, st_f1_old, "F1 raw old");
                double sco = sorkin_entropy_fh(Rso, Ds, lcut, 2, nkc_o, false, st_f1_old, "F1 cut old");
                double srf = sorkin_entropy_fh(Rsf, Ds, 0.0, 2, nkr_f, true, st_f1_fix, "F1 raw fix");
                double scf = sorkin_entropy_fh(Rsf, Ds, lcut, 2, nkc_f, true, st_f1_fix, "F1 cut fix");
                ro.f1_max_per_real_diff = std::max({ro.f1_max_per_real_diff, std::abs(srf - sro), std::abs(scf - sco)});
                Sraw_o[ri] += sro; Scut_o[ri] += sco; nk_o[ri] += nkc_o;
                Sraw_f[ri] += srf; Scut_f[ri] += scf; nk_f[ri] += nkc_f;
                Nsub_sum[ri] += m;

                if (ens == 0 && ri == 2) {
                    rest_o = sco; rest_f = scf;
                    std::vector<double> ub(N_big), vb(N_big);
                    for (int i = 0; i < N_big; ++i) { ub[i] = 2.0 * u[i]; vb[i] = 0.5 * v[i]; }
                    Mat Db(N_big);
                    for (int i = 0; i < N_big; ++i)
                        for (int j = 0; j < N_big; ++j)
                            if (ub[i] < ub[j] && vb[i] < vb[j]) { Db(i, j) = +0.5; Db(j, i) = -0.5; }
                    Mat Rbo = build_R_from_Delta(Db, false, st_f1_old, "F1 boost old");
                    Mat Rbf = build_R_from_Delta(Db, true, st_f1_fix, "F1 boost fix");
                    std::vector<int> subb;
                    for (int i = 0; i < N_big; ++i)
                        if (std::abs(ub[i]) < 2.0 * rf && std::abs(vb[i]) < 0.5 * rf) subb.push_back(i);
                    int nbo = 0, nbf = 0;
                    boost_o = sorkin_entropy_fh(restrict_mat(Rbo, subb), restrict_mat(Db, subb), lcut, 2, nbo, false, st_f1_old, "F1 boost sub old");
                    boost_f = sorkin_entropy_fh(restrict_mat(Rbf, subb), restrict_mat(Db, subb), lcut, 2, nbf, true, st_f1_fix, "F1 boost sub fix");
                }
            }
        }

        auto fit_c = [&](const std::vector<double>& Sc) {
            double sx=0, sy=0, sxx=0, sxy=0; int nf = static_cast<int>(r_fracs.size());
            for (int k = 0; k < nf; ++k) {
                double x = std::log(std::sin(PI * r_fracs[k])), y = Sc[k] / N_ens;
                sx += x; sy += y; sxx += x*x; sxy += x*y;
            }
            return 3.0 * (nf * sxy - sx * sy) / (nf * sxx - sx * sx);
        };
        auto fit_p = [&](const std::vector<double>& Sr) {
            double px=0, py=0, pxx=0, pxy=0; int np = 5;
            for (int k = 0; k < np; ++k) {
                double x = std::log(r_fracs[k]), y = std::log(Sr[k] / N_ens);
                px += x; py += y; pxx += x*x; pxy += x*y;
            }
            return (np * pxy - px * py) / (np * pxx - px * px);
        };
        f1_c_old = fit_c(Scut_o); f1_c_fix = fit_c(Scut_f);
        f1_praw_old = fit_p(Sraw_o); f1_praw_fix = fit_p(Sraw_f);
        f1_boost_old = std::abs(rest_o - boost_o); f1_boost_fix = std::abs(rest_f - boost_f);
        ro.f1_c_old = f1_c_old; ro.f1_c_fix = f1_c_fix;
        ro.f1_praw_old = f1_praw_old; ro.f1_praw_fix = f1_praw_fix;
        ro.f1_rest_old = rest_o; ro.f1_boost_diff_old = f1_boost_old; ro.f1_boost_diff_fix = f1_boost_fix;
        for (size_t k = 0; k < 7; ++k) {
            ro.f1_sraw_old[k] = Sraw_o[k] / N_ens;
            ro.f1_ssy_old[k] = Scut_o[k] / N_ens;
        }

        if (write_files) {
            fs::path fp = out_dir / "f1_before_vs_after.csv";
            auto fcsv = open_checked_out(fp);
            fcsv << "r_frac,mean_Nsub,S_raw_old,S_raw_fixed,diff_S_raw,S_SY_old,S_SY_fixed,diff_S_SY,modes_old,modes_fixed\n";
            fcsv << std::setprecision(17);
            for (size_t k = 0; k < r_fracs.size(); ++k) {
                double sro = Sraw_o[k] / N_ens, srf = Sraw_f[k] / N_ens;
                double sco = Scut_o[k] / N_ens, scf = Scut_f[k] / N_ens;
                f1_max_abs_diff = std::max({f1_max_abs_diff, std::abs(srf - sro), std::abs(scf - sco)});
                fcsv << r_fracs[k] << "," << (Nsub_sum[k] / N_ens) << ","
                     << sro << "," << srf << "," << (srf - sro) << ","
                     << sco << "," << scf << "," << (scf - sco) << ","
                     << (nk_o[k] / N_ens) << "," << (nk_f[k] / N_ens) << "\n";
            }
            close_checked_out(fcsv, fp);
        } else {
            for (size_t k = 0; k < r_fracs.size(); ++k) {
                f1_max_abs_diff = std::max({f1_max_abs_diff, std::abs(Sraw_f[k] - Sraw_o[k]) / N_ens, std::abs(Scut_f[k] - Scut_o[k]) / N_ens});
            }
        }
        std::printf("  F1: c_eff old=%.6f vs fixed=%.6f | p_raw old=%.6f vs fixed=%.6f | boost_diff old=%.2e vs fixed=%.2e | max|dS|=%.3e\n",
                    f1_c_old, f1_c_fix, f1_praw_old, f1_praw_fix, f1_boost_old, f1_boost_fix, f1_max_abs_diff);
        std::printf("  F1 solver stats OLD: calls=%lld, r0_breaks=%lld, r0_false_skips=%lld, iter>80=%lld, max_res=%.3e, max_ortho=%.3e\n",
                    st_f1_old.calls, st_f1_old.r_zero_breaks, st_f1_old.r_zero_false_skips, st_f1_old.iter_overflows, st_f1_old.max_rel_res, st_f1_old.max_ortho);
        std::printf("  F1 solver stats FIX: calls=%lld, r0_breaks=%lld, max_iter=%d, max_res=%.3e, max_ortho=%.3e\n\n",
                    st_f1_fix.calls, st_f1_fix.r_zero_breaks, st_f1_fix.max_iters, st_f1_fix.max_rel_res, st_f1_fix.max_ortho);
    }

    // =========================================================================
    // 2. REPLAY PHASE H1 (exact seed 2026112208ULL, advancing RNG through H1-1/H1-2 first!)
    // =========================================================================
    std::cout << "=== [2/3] Replaying Phase H1 (seed 2026112208ULL, H1-3: 7 spacetimes, N=360, N_sub=162, M=48) ===\n";
    double h1_slope_sy_old = 0, h1_slope_sy_fix = 0, h1_slope_raw_old = 0, h1_slope_raw_fix = 0, h1_max_abs_diff = 0;
    {
        const double V_big = 1.0, V_sub = 0.45;
        std::mt19937_64 rng(2026112208ULL);
        std::uniform_real_distribution<double> u01(0.0, 1.0);

        auto sprinkle_curved = [&](int N, double V0, double Vsub, int N_sub_fix, int mode_sign, double H,
                                   std::vector<double>& u, std::vector<double>& v, double& L_big, double& L_sub) {
            L_big = diamond_L_for_volume(V0, H);
            L_sub = diamond_L_for_volume(Vsub, H);
            double Delta = std::sqrt(2.0) * L_big;
            double w_max = (H < 1e-9 || mode_sign == 0) ? 1.0 : (1.0 / (std::cos(H * Delta) * std::cos(H * Delta)));
            u.clear(); v.clear(); u.reserve(N); v.reserve(N);
            auto draw_pt = [&](double& uu, double& vv) {
                while (true) {
                    uu = (2.0 * u01(rng) - 1.0) * L_big;
                    vv = (2.0 * u01(rng) - 1.0) * L_big;
                    double coord = (mode_sign > 0) ? ((uu + vv) / std::sqrt(2.0)) : ((vv - uu) / std::sqrt(2.0));
                    double c = (H < 1e-9 || mode_sign == 0) ? 1.0 : std::cos(H * coord);
                    if (u01(rng) * w_max <= 1.0 / (c * c)) return;
                }
            };
            if (N_sub_fix <= 0) {
                for (int i = 0; i < N; ++i) { double uu, vv; draw_pt(uu, vv); u.push_back(uu); v.push_back(vv); }
            } else {
                int n_in = 0, n_out = 0, N_ext = N - N_sub_fix;
                while (n_in < N_sub_fix || n_out < N_ext) {
                    double uu, vv; draw_pt(uu, vv);
                    bool inside = (std::abs(uu) < L_sub && std::abs(vv) < L_sub);
                    if (inside && n_in < N_sub_fix) { u.push_back(uu); v.push_back(vv); ++n_in; }
                    else if (!inside && n_out < N_ext) { u.push_back(uu); v.push_back(vv); ++n_out; }
                }
            }
        };

        struct GeomCase { const char* name; int sign; double H; };
        std::vector<GeomCase> cases = {
            {"AdS_2 (H=1.50)", -1, 1.50}, {"AdS_2 (H=1.20)", -1, 1.20}, {"AdS_2 (H=0.80)", -1, 0.80},
            {"Flat M_2 (H=0)",  0, 0.00},
            {"dS_2  (H=0.80)", +1, 0.80}, {"dS_2  (H=1.20)", +1, 1.20}, {"dS_2  (H=1.50)", +1, 1.50},
        };

        // Advance RNG identically through H1-1 / H1-2 (no eigensolver called in H1-1/H1-2!)
        for (const auto& gc : cases) {
            for (int ens = 0; ens < 60; ++ens) {
                std::vector<double> u, v; double Lb = 0, Ls = 0;
                sprinkle_curved(1200, V_big, V_sub, 0, gc.sign, gc.H, u, v, Lb, Ls);
            }
        }

        const int N_sj = 360, N_sub_fix = 162, M_sj = 48;
        const double alpha_uv = 0.12;
        std::vector<double> Sraw_o(7), Ssy_o(7), se_o(7), Sraw_f(7), Ssy_f(7), se_f(7);

        for (size_t ci = 0; ci < cases.size(); ++ci) {
            const auto& gc = cases[ci];
            double sro_acc=0, so=0, so2=0, srf_acc=0, sf=0, sf2=0;
            for (int ens = 0; ens < M_sj; ++ens) {
                std::vector<double> u, v; double Lb = 0, Ls = 0;
                sprinkle_curved(N_sj, V_big, V_sub, N_sub_fix, gc.sign, gc.H, u, v, Lb, Ls);
                Mat Delta(N_sj);
                for (int i = 0; i < N_sj; ++i)
                    for (int j = 0; j < N_sj; ++j)
                        if (u[i] < u[j] && v[i] < v[j]) { Delta(i, j) = +0.5; Delta(j, i) = -0.5; }
                Mat R_o = build_R_from_Delta(Delta, false, st_h1_old, "H1 global old");
                Mat R_f = build_R_from_Delta(Delta, true, st_h1_fix, "H1 global fix");

                std::vector<int> sub; sub.reserve(N_sub_fix);
                for (int i = 0; i < N_sj; ++i)
                    if (std::abs(u[i]) < Ls && std::abs(v[i]) < Ls) sub.push_back(i);
                int m = static_cast<int>(sub.size());
                Mat Ds = restrict_mat(Delta, sub);
                Mat Rso = restrict_mat(R_o, sub), Rsf = restrict_mat(R_f, sub);
                double lcut = alpha_uv * std::sqrt(double(m));
                int n1=0, n2=0, n3=0, n4=0;
                double sro = sorkin_entropy_fh(Rso, Ds, 0.0, 4, n1, false, st_h1_old, "H1 raw old");
                double sco = sorkin_entropy_fh(Rso, Ds, lcut, 4, n2, false, st_h1_old, "H1 cut old");
                double srf = sorkin_entropy_fh(Rsf, Ds, 0.0, 4, n3, true, st_h1_fix, "H1 raw fix");
                double scf = sorkin_entropy_fh(Rsf, Ds, lcut, 4, n4, true, st_h1_fix, "H1 cut fix");
                ro.h1_max_per_real_diff = std::max({ro.h1_max_per_real_diff, std::abs(srf - sro), std::abs(scf - sco)});
                sro_acc += sro; so += sco; so2 += sco * sco;
                srf_acc += srf; sf += scf; sf2 += scf * scf;
            }
            Sraw_o[ci] = sro_acc / M_sj; Ssy_o[ci] = so / M_sj;
            se_o[ci] = std::sqrt(std::max(0.0, so2 / M_sj - Ssy_o[ci]*Ssy_o[ci]) / M_sj);
            Sraw_f[ci] = srf_acc / M_sj; Ssy_f[ci] = sf / M_sj;
            se_f[ci] = std::sqrt(std::max(0.0, sf2 / M_sj - Ssy_f[ci]*Ssy_f[ci]) / M_sj);
        }

        auto slope_fn = [&](const std::vector<double>& Y) {
            double sx=0, sy=0, sxx=0, sxy=0; int nc = 7;
            for (int ci = 0; ci < nc; ++ci) {
                double RV = cases[ci].sign * 2.0 * cases[ci].H * cases[ci].H * V_sub;
                sx += RV; sy += Y[ci]; sxx += RV*RV; sxy += RV*Y[ci];
            }
            return (nc * sxy - sx * sy) / (nc * sxx - sx * sx);
        };
        h1_slope_sy_old = slope_fn(Ssy_o); h1_slope_sy_fix = slope_fn(Ssy_f);
        h1_slope_raw_old = slope_fn(Sraw_o); h1_slope_raw_fix = slope_fn(Sraw_f);
        ro.h1_slope_sy_old = h1_slope_sy_old; ro.h1_slope_sy_fix = h1_slope_sy_fix;
        ro.h1_slope_raw_old = h1_slope_raw_old; ro.h1_slope_raw_fix = h1_slope_raw_fix;
        for (size_t ci = 0; ci < 7; ++ci) {
            ro.h1_sraw_old[ci] = Sraw_o[ci];
            ro.h1_ssy_old[ci] = Ssy_o[ci];
        }

        if (write_files) {
            fs::path hp = out_dir / "h1_before_vs_after.csv";
            auto hcsv = open_checked_out(hp);
            hcsv << "spacetime,R_exact,R_Vsub,S_raw_old,S_raw_fixed,diff_S_raw,S_SY_old,S_SY_fixed,diff_S_SY,se_SY_old,se_SY_fixed\n";
            hcsv << std::setprecision(17);
            for (size_t ci = 0; ci < cases.size(); ++ci) {
                double Rex = cases[ci].sign * 2.0 * cases[ci].H * cases[ci].H;
                h1_max_abs_diff = std::max({h1_max_abs_diff, std::abs(Sraw_f[ci] - Sraw_o[ci]), std::abs(Ssy_f[ci] - Ssy_o[ci])});
                hcsv << "\"" << cases[ci].name << "\"," << Rex << "," << (Rex * V_sub) << ","
                     << Sraw_o[ci] << "," << Sraw_f[ci] << "," << (Sraw_f[ci] - Sraw_o[ci]) << ","
                     << Ssy_o[ci] << "," << Ssy_f[ci] << "," << (Ssy_f[ci] - Ssy_o[ci]) << ","
                     << se_o[ci] << "," << se_f[ci] << "\n";
            }
            close_checked_out(hcsv, hp);
        } else {
            for (size_t ci = 0; ci < cases.size(); ++ci) {
                h1_max_abs_diff = std::max({h1_max_abs_diff, std::abs(Sraw_f[ci] - Sraw_o[ci]), std::abs(Ssy_f[ci] - Ssy_o[ci])});
            }
        }
        std::printf("  H1: dS_SY/d(RV) old=%+.6f vs fixed=%+.6f | dS_raw/d(RV) old=%+.6f vs fixed=%+.6f | max|dS|=%.3e\n",
                    h1_slope_sy_old, h1_slope_sy_fix, h1_slope_raw_old, h1_slope_raw_fix, h1_max_abs_diff);
        std::printf("  H1 solver stats OLD: calls=%lld, r0_breaks=%lld, r0_false_skips=%lld, iter>80=%lld, max_res=%.3e, max_ortho=%.3e\n",
                    st_h1_old.calls, st_h1_old.r_zero_breaks, st_h1_old.r_zero_false_skips, st_h1_old.iter_overflows, st_h1_old.max_rel_res, st_h1_old.max_ortho);
        std::printf("  H1 solver stats FIX: calls=%lld, r0_breaks=%lld, max_iter=%d, max_res=%.3e, max_ortho=%.3e\n\n",
                    st_h1_fix.calls, st_h1_fix.r_zero_breaks, st_h1_fix.max_iters, st_h1_fix.max_rel_res, st_h1_fix.max_ortho);
    }

    // =========================================================================
    // 3. REPLAY PHASE I1 (exact seed 2026112209ULL: I1-1, I1-2A 3-arm isolation, I1-2B)
    // =========================================================================
    std::cout << "=== [3/3] Replaying Phase I1 (seed 2026112209ULL: I1-1, I1-2A isolation, I1-2B) ===\n";
    double i1_max_abs_diff = 0.0;
    double i1_2a_g05_A = 0, i1_2a_g05_B = 0, i1_2a_g05_C1 = 0, i1_2a_g05_C2 = 0;
    double i1_2a_g12_A = 0, i1_2a_g12_B = 0, i1_2a_g12_C1 = 0, i1_2a_g12_C2 = 0;
    double i1_2a_gap024_old_mis = 0, i1_2a_gap024_fix_mis = 0, i1_2a_gap024_fix_matA = 0, i1_2a_gap024_fix_matB = 0;
    {
        std::mt19937_64 rng(2026112209ULL);
        std::uniform_real_distribution<double> u01(0.0, 1.0);
        const double V_big = 1.0, V_sub = 0.45;
        const int N_big = 280, N_sub_fix = 126;
        const double rho = N_big / V_big;
        const int M_ens = 32;
        const double alpha_uv = 0.12;

        auto sprinkle = [&](int N, double V0, double Vsub, int Nsub_fix, int sign, double H,
                            std::vector<double>& u, std::vector<double>& v, double& L_big, double& L_sub) {
            L_big = diamond_L_for_volume(V0, H);
            L_sub = diamond_L_for_volume(Vsub, H);
            double Delta = std::sqrt(2.0) * L_big;
            double w_max = (H < 1e-9 || sign == 0) ? 1.0 : (1.0 / (std::cos(H * Delta) * std::cos(H * Delta)));
            std::vector<std::pair<double,double>> pts; pts.reserve(N);
            auto draw = [&](double& uu, double& vv) {
                while (true) {
                    uu = (2.0 * u01(rng) - 1.0) * L_big;
                    vv = (2.0 * u01(rng) - 1.0) * L_big;
                    double coord = (sign > 0) ? ((uu + vv) / std::sqrt(2.0)) : ((vv - uu) / std::sqrt(2.0));
                    double c = (H < 1e-9 || sign == 0) ? 1.0 : std::cos(H * coord);
                    if (u01(rng) * w_max <= 1.0 / (c * c)) return;
                }
            };
            if (Nsub_fix <= 0) {
                for (int i = 0; i < N; ++i) { double uu, vv; draw(uu, vv); pts.push_back({uu, vv}); }
            } else {
                int nin = 0, nout = 0, Next = N - Nsub_fix;
                while (nin < Nsub_fix || nout < Next) {
                    double uu, vv; draw(uu, vv);
                    bool inside = (std::abs(uu) < L_sub && std::abs(vv) < L_sub);
                    if (inside && nin < Nsub_fix) { pts.push_back({uu, vv}); ++nin; }
                    else if (!inside && nout < Next) { pts.push_back({uu, vv}); ++nout; }
                }
            }
            std::sort(pts.begin(), pts.end(), [](const auto& a, const auto& b){ return a.first < b.first; });
            u.resize(N); v.resize(N);
            for (int i = 0; i < N; ++i) { u[i] = pts[i].first; v[i] = pts[i].second; }
        };

        // --- I1-1 ---
        std::ofstream c1;
        fs::path c1p = out_dir / "i1_1_before_vs_after.csv";
        if (write_files) {
            c1 = open_checked_out(c1p);
            c1 << "mass,AdS_SY_old,AdS_SY_fix,Flat_SY_old,Flat_SY_fix,dS_SY_old,dS_SY_fix,dS_minus_AdS_SY_old,dS_minus_AdS_SY_fix,dS_minus_AdS_raw_old,dS_minus_AdS_raw_fix\n";
            c1 << std::setprecision(17);
        }
        const double masses_i1[3] = {0.0, 2.5, 5.0};
        for (int mi_idx = 0; mi_idx < 3; ++mi_idx) {
            double mass = masses_i1[mi_idx];
            double sy_o[3]={0,0,0}, sy_f[3]={0,0,0}, sr_o[3]={0,0,0}, sr_f[3]={0,0,0};
            const int signs[3] = {-1, 0, +1};
            const double Hs[3] = {1.50, 0.0, 1.50};
            for (int ci = 0; ci < 3; ++ci) {
                for (int e = 0; e < M_ens; ++e) {
                    std::vector<double> u, v; double Lb=0, Ls=0;
                    sprinkle(N_big, V_big, V_sub, N_sub_fix, signs[ci], Hs[ci], u, v, Lb, Ls);
                    Mat Delta = build_massive_Delta(u, v, mass, rho);
                    Mat R_o = build_R_from_Delta(Delta, false, st_i1_old, "I1-1 global old");
                    Mat R_f = build_R_from_Delta(Delta, true, st_i1_fix, "I1-1 global fix");
                    std::vector<int> sub;
                    for (int i = 0; i < N_big; ++i)
                        if (std::abs(u[i]) < Ls && std::abs(v[i]) < Ls) sub.push_back(i);
                    Mat Ds = restrict_mat(Delta, sub);
                    Mat Rso = restrict_mat(R_o, sub), Rsf = restrict_mat(R_f, sub);
                    double lcut = alpha_uv * std::sqrt(double(sub.size()));
                    double vsy_o = sorkin_entropy_i1(Rso, Ds, lcut, false, st_i1_old, "I1-1 sy old");
                    double vsr_o = sorkin_entropy_i1(Rso, Ds, 0.0, false, st_i1_old, "I1-1 raw old");
                    double vsy_f = sorkin_entropy_i1(Rsf, Ds, lcut, true, st_i1_fix, "I1-1 sy fix");
                    double vsr_f = sorkin_entropy_i1(Rsf, Ds, 0.0, true, st_i1_fix, "I1-1 raw fix");
                    ro.i1_1_max_per_real_diff = std::max({ro.i1_1_max_per_real_diff, std::abs(vsy_f - vsy_o), std::abs(vsr_f - vsr_o)});
                    sy_o[ci] += vsy_o; sr_o[ci] += vsr_o;
                    sy_f[ci] += vsy_f; sr_f[ci] += vsr_f;
                }
                sy_o[ci] /= M_ens; sr_o[ci] /= M_ens;
                sy_f[ci] /= M_ens; sr_f[ci] /= M_ens;
                i1_max_abs_diff = std::max({i1_max_abs_diff, std::abs(sy_f[ci]-sy_o[ci]), std::abs(sr_f[ci]-sr_o[ci])});
            }
            for (int ci = 0; ci < 3; ++ci) ro.i1_1_sy_old[mi_idx][ci] = sy_o[ci];
            ro.i1_1_diff_sy_old[mi_idx] = sy_o[2] - sy_o[0];
            ro.i1_1_diff_raw_old[mi_idx] = sr_o[2] - sr_o[0];
            if (write_files) {
                c1 << mass << "," << sy_o[0] << "," << sy_f[0] << "," << sy_o[1] << "," << sy_f[1] << ","
                   << sy_o[2] << "," << sy_f[2] << "," << (sy_o[2]-sy_o[0]) << "," << (sy_f[2]-sy_f[0]) << ","
                   << (sr_o[2]-sr_o[0]) << "," << (sr_f[2]-sr_f[0]) << "\n";
            }
            std::printf("  I1-1 m=%3.1f | dS_SY(dS-AdS) old=%+.6f vs fix=%+.6f | dS_raw old=%+.6f vs fix=%+.6f\n",
                        mass, sy_o[2]-sy_o[0], sy_f[2]-sy_f[0], sr_o[2]-sr_o[0], sr_f[2]-sr_f[0]);
        }
        if (write_files) close_checked_out(c1, c1p);

        // --- I1-2A: Direct 4-arm isolation on exact Phase I1 seed ---
        std::ofstream c2;
        fs::path c2p = out_dir / "i1_2a_isolation.csv";
        if (write_files) {
            c2 = open_checked_out(c2p);
            c2 << "gap,I_raw_old,I_raw_fix,raw_pos_old,raw_pos_fix,"
                  "armA_old_tqli_mismatched,armA_neg_count,"
                  "armB_fix_tqli_mismatched,armB_neg_count,"
                  "armC1_fix_tqli_matched_avgN,armC1_neg_count,"
                  "armC2_fix_tqli_matched_fixedVdia,armC2_neg_count\n";
            c2 << std::setprecision(17);
        }
        const int M_mi = 32;
        const double r_dia = 0.16;
        const double V_dia = 2.0 * r_dia * r_dia;
        const double gaps_i1[4] = {0.01, 0.05, 0.12, 0.24};
        for (int gidx = 0; gidx < 4; ++gidx) {
            double gap = gaps_i1[gidx];
            double ir_o=0, ir_f=0, aA=0, aB=0, aC1=0, aC2=0;
            int pos_o=0, pos_f=0, negA=0, negB=0, negC1=0, negC2=0;
            for (int e = 0; e < M_mi; ++e) {
                std::vector<double> u, v; double Lb=0, Ls=0;
                sprinkle(N_big, V_big, V_sub, 0, 0, 0.0, u, v, Lb, Ls);
                Mat Delta = build_massive_Delta(u, v, 0.0, rho);
                Mat R_o = build_R_from_Delta(Delta, false, st_i1_old, "I1-2A global old");
                Mat R_f = build_R_from_Delta(Delta, true, st_i1_fix, "I1-2A global fix");

                double xc = r_dia + 0.5 * gap;
                std::vector<int> idxA, idxB, idxAB;
                for (int i = 0; i < N_big; ++i) {
                    double tau = (u[i] + v[i]) / std::sqrt(2.0);
                    double x = (v[i] - u[i]) / std::sqrt(2.0);
                    bool inA = (std::abs(tau) + std::abs(x + xc) < r_dia);
                    bool inB = (std::abs(tau) + std::abs(x - xc) < r_dia);
                    if (inA) { idxA.push_back(i); idxAB.push_back(i); }
                    else if (inB) { idxB.push_back(i); idxAB.push_back(i); }
                }
                Mat DA = restrict_mat(Delta, idxA), DB = restrict_mat(Delta, idxB), DAB = restrict_mat(Delta, idxAB);
                Mat RAo = restrict_mat(R_o, idxA), RBo = restrict_mat(R_o, idxB), RABo = restrict_mat(R_o, idxAB);
                Mat RAf = restrict_mat(R_f, idxA), RBf = restrict_mat(R_f, idxB), RABf = restrict_mat(R_f, idxAB);

                double v_ro = sorkin_entropy_i1(RAo, DA, 0.0, false, st_i1_old, "I1-2A raw old")
                            + sorkin_entropy_i1(RBo, DB, 0.0, false, st_i1_old, "I1-2A raw old")
                            - sorkin_entropy_i1(RABo, DAB, 0.0, false, st_i1_old, "I1-2A raw old");
                double v_rf = sorkin_entropy_i1(RAf, DA, 0.0, true, st_i1_fix, "I1-2A raw fix")
                            + sorkin_entropy_i1(RBf, DB, 0.0, true, st_i1_fix, "I1-2A raw fix")
                            - sorkin_entropy_i1(RABf, DAB, 0.0, true, st_i1_fix, "I1-2A raw fix");
                if (v_ro >= -1e-7) ++pos_o;
                if (v_rf >= -1e-7) ++pos_f;
                ir_o += v_ro; ir_f += v_rf;

                // Historical mismatched cutoffs from original lines 390-392:
                double lcA = alpha_uv * std::sqrt(std::max(1.0, double(idxA.size())));
                double lcB = alpha_uv * std::sqrt(std::max(1.0, double(idxB.size())));
                double lcAB = alpha_uv * std::sqrt(std::max(1.0, 0.5 * (idxA.size() + idxB.size())));
                // Matched cutoffs: (C1) single scalar = lcAB identically on A, B, AB; (C2) fixed geometry = alpha_uv*sqrt(N_big*V_dia)
                double lc_mat_fixed = alpha_uv * std::sqrt(double(N_big) * V_dia);

                // Arm A: old tqli + historical mismatched cutoffs
                double vA = sorkin_entropy_i1(RAo, DA, lcA, false, st_i1_old, "I1-2A armA")
                          + sorkin_entropy_i1(RBo, DB, lcB, false, st_i1_old, "I1-2A armA")
                          - sorkin_entropy_i1(RABo, DAB, lcAB, false, st_i1_old, "I1-2A armA");
                // Arm B: fixed tqli + historical mismatched cutoffs
                double vB = sorkin_entropy_i1(RAf, DA, lcA, true, st_i1_fix, "I1-2A armB")
                          + sorkin_entropy_i1(RBf, DB, lcB, true, st_i1_fix, "I1-2A armB")
                          - sorkin_entropy_i1(RABf, DAB, lcAB, true, st_i1_fix, "I1-2A armB");
                // Arm C1: fixed tqli + single matched scalar cutoff (= lcAB for all 3 regions)
                double vC1 = sorkin_entropy_i1(RAf, DA, lcAB, true, st_i1_fix, "I1-2A armC1")
                           + sorkin_entropy_i1(RBf, DB, lcAB, true, st_i1_fix, "I1-2A armC1")
                           - sorkin_entropy_i1(RABf, DAB, lcAB, true, st_i1_fix, "I1-2A armC1");
                // Arm C2: fixed tqli + single matched geometric cutoff (= alpha * sqrt(N_big * V_dia) for all 3 regions)
                double vC2 = sorkin_entropy_i1(RAf, DA, lc_mat_fixed, true, st_i1_fix, "I1-2A armC2")
                           + sorkin_entropy_i1(RBf, DB, lc_mat_fixed, true, st_i1_fix, "I1-2A armC2")
                           - sorkin_entropy_i1(RABf, DAB, lc_mat_fixed, true, st_i1_fix, "I1-2A armC2");

                aA += vA; aB += vB; aC1 += vC1; aC2 += vC2;
                if (vA < -1e-7) ++negA;
                if (vB < -1e-7) ++negB;
                if (vC1 < -1e-7) ++negC1;
                if (vC2 < -1e-7) ++negC2;
            }
            ir_o /= M_mi; ir_f /= M_mi; aA /= M_mi; aB /= M_mi; aC1 /= M_mi; aC2 /= M_mi;
            i1_max_abs_diff = std::max({i1_max_abs_diff, std::abs(ir_f - ir_o), std::abs(aB - aA)});
            if (std::abs(gap - 0.05) < 1e-6) {
                i1_2a_g05_A = aA; i1_2a_g05_B = aB; i1_2a_g05_C1 = aC1; i1_2a_g05_C2 = aC2;
            }
            if (std::abs(gap - 0.12) < 1e-6) {
                i1_2a_g12_A = aA; i1_2a_g12_B = aB; i1_2a_g12_C1 = aC1; i1_2a_g12_C2 = aC2;
            }
            if (std::abs(gap - 0.24) < 1e-6) {
                i1_2a_gap024_old_mis = aA; i1_2a_gap024_fix_mis = aB;
                i1_2a_gap024_fix_matA = aC1; i1_2a_gap024_fix_matB = aC2;
            }
            ro.i1_2a_raw_old[gidx] = ir_o;
            ro.i1_2a_armA[gidx] = aA; ro.i1_2a_armB[gidx] = aB;
            ro.i1_2a_armC1[gidx] = aC1; ro.i1_2a_armC2[gidx] = aC2;
            ro.i1_2a_negA_total += negA; ro.i1_2a_negB_total += negB;
            ro.i1_2a_negC1_total += negC1; ro.i1_2a_negC2_total += negC2;
            if (write_files) {
                c2 << gap << "," << ir_o << "," << ir_f << "," << pos_o << "," << pos_f << ","
                   << aA << "," << negA << "," << aB << "," << negB << ","
                   << aC1 << "," << negC1 << "," << aC2 << "," << negC2 << "\n";
            }
            std::printf("  I1-2A gap=%.2f | I_raw old=%.5f fix=%.5f | ArmA(old+mis)=%+.5f(neg=%d) | ArmB(fix+mis)=%+.5f(neg=%d) | ArmC1(fix+matAvg)=%+.5f(neg=%d) | ArmC2(fix+matGeo)=%+.5f(neg=%d)\n",
                        gap, ir_o, ir_f, aA, negA, aB, negB, aC1, negC1, aC2, negC2);
        }
        if (write_files) close_checked_out(c2, c2p);

        // --- I1-2B ---
        std::ofstream c3;
        fs::path c3p = out_dir / "i1_2b_before_vs_after.csv";
        if (write_files) {
            c3 = open_checked_out(c3p);
            c3 << "spacetime,R_exact,I_raw_m0_old,I_raw_m0_fix,diff_m0,I_raw_m3_old,I_raw_m3_fix,diff_m3\n";
            c3 << std::setprecision(17);
        }
        const int signs3[3] = {-1, 0, +1};
        const double H3[3] = {1.40, 0.0, 1.40};
        const char* nm3[3] = {"AdS_2 (H=1.40)", "Flat M_2 (H=0)", "dS_2  (H=1.40)"};
        for (int ci = 0; ci < 3; ++ci) {
            double m0_o=0, m0_f=0, m3_o=0, m3_f=0;
            for (int e = 0; e < M_ens; ++e) {
                std::vector<double> u, v; double Lb=0, Ls=0;
                sprinkle(N_big, V_big, V_sub, 0, signs3[ci], H3[ci], u, v, Lb, Ls);
                Mat D0 = build_massive_Delta(u, v, 0.0, rho);
                Mat D3 = build_massive_Delta(u, v, 3.0, rho);
                Mat R0o = build_R_from_Delta(D0, false, st_i1_old, "I1-2B m0 old");
                Mat R0f = build_R_from_Delta(D0, true, st_i1_fix, "I1-2B m0 fix");
                Mat R3o = build_R_from_Delta(D3, false, st_i1_old, "I1-2B m3 old");
                Mat R3f = build_R_from_Delta(D3, true, st_i1_fix, "I1-2B m3 fix");

                double w_phys = 0.145, gap_phys = 0.030, xc = w_phys + 0.5 * gap_phys;
                auto x_phys = [&](double x) {
                    if (signs3[ci] == -1 && H3[ci] > 1e-6) {
                        double hx = std::min(1.45, std::abs(H3[ci] * x));
                        double xp = std::asinh(std::tan(hx)) / H3[ci];
                        return (x >= 0) ? xp : -xp;
                    }
                    return x;
                };
                auto tau_phys = [&](double tau) {
                    if (signs3[ci] == +1 && H3[ci] > 1e-6) {
                        double ht = std::min(1.45, std::abs(H3[ci] * tau));
                        double tp = std::asinh(std::tan(ht)) / H3[ci];
                        return (tau >= 0) ? tp : -tp;
                    }
                    return tau;
                };
                std::vector<int> idxA, idxB, idxAB;
                for (int i = 0; i < N_big; ++i) {
                    double tp = tau_phys((u[i] + v[i]) / std::sqrt(2.0));
                    double xp = x_phys((v[i] - u[i]) / std::sqrt(2.0));
                    bool inA = (std::abs(tp) + std::abs(xp + xc) < w_phys);
                    bool inB = (std::abs(tp) + std::abs(xp - xc) < w_phys);
                    if (inA) { idxA.push_back(i); idxAB.push_back(i); }
                    else if (inB) { idxB.push_back(i); idxAB.push_back(i); }
                }
                auto mi = [&](const Mat& R, const Mat& D, bool fx, SolverStats& st) {
                    return sorkin_entropy_i1(restrict_mat(R, idxA), restrict_mat(D, idxA), 0.0, fx, st, "I1-2B")
                         + sorkin_entropy_i1(restrict_mat(R, idxB), restrict_mat(D, idxB), 0.0, fx, st, "I1-2B")
                         - sorkin_entropy_i1(restrict_mat(R, idxAB), restrict_mat(D, idxAB), 0.0, fx, st, "I1-2B");
                };
                double vm0_o = mi(R0o, D0, false, st_i1_old);
                double vm0_f = mi(R0f, D0, true, st_i1_fix);
                double vm3_o = mi(R3o, D3, false, st_i1_old);
                double vm3_f = mi(R3f, D3, true, st_i1_fix);
                ro.i1_2b_max_per_real_diff = std::max({ro.i1_2b_max_per_real_diff, std::abs(vm0_f - vm0_o), std::abs(vm3_f - vm3_o)});
                m0_o += vm0_o; m0_f += vm0_f;
                m3_o += vm3_o; m3_f += vm3_f;
            }
            m0_o /= M_ens; m0_f /= M_ens; m3_o /= M_ens; m3_f /= M_ens;
            ro.i1_2b_m0_old[ci] = m0_o; ro.i1_2b_m3_old[ci] = m3_o;
            i1_max_abs_diff = std::max({i1_max_abs_diff, std::abs(m0_f - m0_o), std::abs(m3_f - m3_o)});
            double Rex = signs3[ci] * 2.0 * H3[ci] * H3[ci];
            if (write_files) {
                c3 << "\"" << nm3[ci] << "\"," << Rex << "," << m0_o << "," << m0_f << "," << (m0_f - m0_o)
                   << "," << m3_o << "," << m3_f << "," << (m3_f - m3_o) << "\n";
            }
            std::printf("  I1-2B %-14s | I_raw(m=0) old=%.5f fix=%.5f | I_raw(m=3) old=%.5f fix=%.5f\n",
                        nm3[ci], m0_o, m0_f, m3_o, m3_f);
        }
        if (write_files) close_checked_out(c3, c3p);
        std::printf("  I1 solver stats OLD: calls=%lld, r0_breaks=%lld, r0_false_skips=%lld, iter>80=%lld, max_res=%.3e, max_ortho=%.3e\n",
                    st_i1_old.calls, st_i1_old.r_zero_breaks, st_i1_old.r_zero_false_skips, st_i1_old.iter_overflows, st_i1_old.max_rel_res, st_i1_old.max_ortho);
        std::printf("  I1 solver stats FIX: calls=%lld, r0_breaks=%lld, max_iter=%d, max_res=%.3e, max_ortho=%.3e\n",
                    st_i1_fix.calls, st_i1_fix.r_zero_breaks, st_i1_fix.max_iters, st_i1_fix.max_rel_res, st_i1_fix.max_ortho);
    }

    ro.f1_old_false_skips = st_f1_old.r_zero_false_skips;
    ro.h1_old_false_skips = st_h1_old.r_zero_false_skips;
    ro.i1_old_false_skips = st_i1_old.r_zero_false_skips;
    ro.f1_fix_calls = st_f1_fix.calls;
    ro.h1_fix_calls = st_h1_fix.calls;
    ro.i1_fix_calls = st_i1_fix.calls;
    ro.f1_fix_false_skips = st_f1_fix.r_zero_false_skips;
    ro.h1_fix_false_skips = st_h1_fix.r_zero_false_skips;
    ro.i1_fix_false_skips = st_i1_fix.r_zero_false_skips;
    ro.i1_old_max_res = st_i1_old.max_rel_res;
    ro.max_fix_res = std::max({st_f1_fix.max_rel_res, st_h1_fix.max_rel_res, st_i1_fix.max_rel_res});
    ro.max_fix_ortho = std::max({st_f1_fix.max_ortho, st_h1_fix.max_ortho, st_i1_fix.max_ortho});

    if (write_files) {
        fs::path jp = out_dir / "replay_summary.json";
        auto jf = open_checked_out(jp);
        auto emit_st = [&](const SolverStats& s) {
            jf << "{\"calls\": " << s.calls
               << ", \"r_zero_breaks\": " << s.r_zero_breaks
               << ", \"r_zero_false_skips\": " << s.r_zero_false_skips
               << ", \"iter_overflows_gt80\": " << s.iter_overflows
               << ", \"max_iters\": " << s.max_iters
               << ", \"max_rel_res\": " << std::scientific << std::setprecision(10) << s.max_rel_res
               << ", \"max_ortho\": " << s.max_ortho << "}";
            jf << std::defaultfloat << std::setprecision(17);
        };
        jf << std::setprecision(17)
           << "{\n  \"issue\": 7,\n  \"serialization_precision\": \"setprecision(17) IEEE-754 binary64 round-trip\",\n"
           << "  \"F1\": {\n    \"seed\": 2026112201,\n    \"c_eff_old\": " << f1_c_old
           << ", \"c_eff_fixed\": " << f1_c_fix
           << ", \"p_raw_old\": " << f1_praw_old << ", \"p_raw_fixed\": " << f1_praw_fix
           << ", \"boost_diff_old\": " << std::scientific << f1_boost_old << ", \"boost_diff_fixed\": " << f1_boost_fix
           << ", \"max_abs_table_diff\": " << f1_max_abs_diff
           << ", \"max_per_realization_abs_diff\": " << ro.f1_max_per_real_diff << std::defaultfloat
           << ",\n    \"old_solver\": "; emit_st(st_f1_old);
        jf << ",\n    \"fixed_solver\": "; emit_st(st_f1_fix);
        jf << "\n  },\n  \"H1\": {\n    \"seed\": 2026112208,\n    \"slope_SY_old\": " << h1_slope_sy_old
           << ", \"slope_SY_fixed\": " << h1_slope_sy_fix
           << ", \"slope_raw_old\": " << h1_slope_raw_old << ", \"slope_raw_fixed\": " << h1_slope_raw_fix
           << ", \"max_abs_table_diff\": " << std::scientific << h1_max_abs_diff
           << ", \"max_per_realization_abs_diff\": " << ro.h1_max_per_real_diff << std::defaultfloat
           << ",\n    \"old_solver\": "; emit_st(st_h1_old);
        jf << ",\n    \"fixed_solver\": "; emit_st(st_h1_fix);
        jf << "\n  },\n  \"I1\": {\n    \"seed\": 2026112209,\n    \"max_abs_table_diff\": " << std::scientific << i1_max_abs_diff
           << ", \"I1_1_max_per_realization_abs_diff\": " << ro.i1_1_max_per_real_diff
           << ", \"I1_2B_max_per_realization_abs_diff\": " << ro.i1_2b_max_per_real_diff << std::defaultfloat
           << ",\n    \"I1_2A_gap005_isolation\": {\"armA_old_mismatched\": " << i1_2a_g05_A
           << ", \"armB_fix_mismatched\": " << i1_2a_g05_B
           << ", \"armC1_fix_matched_avgN\": " << i1_2a_g05_C1
           << ", \"armC2_fix_matched_fixedVdia\": " << i1_2a_g05_C2 << "}"
           << ",\n    \"I1_2A_gap012_isolation\": {\"armA_old_mismatched\": " << i1_2a_g12_A
           << ", \"armB_fix_mismatched\": " << i1_2a_g12_B
           << ", \"armC1_fix_matched_avgN\": " << i1_2a_g12_C1
           << ", \"armC2_fix_matched_fixedVdia\": " << i1_2a_g12_C2 << "}"
           << ",\n    \"I1_2A_gap024_isolation\": {\"armA_old_mismatched\": " << i1_2a_gap024_old_mis
           << ", \"armB_fix_mismatched\": " << i1_2a_gap024_fix_mis
           << ", \"armC1_fix_matched_avgN\": " << i1_2a_gap024_fix_matA
           << ", \"armC2_fix_matched_fixedVdia\": " << i1_2a_gap024_fix_matB << "}"
           << ",\n    \"old_solver\": "; emit_st(st_i1_old);
        jf << ",\n    \"fixed_solver\": "; emit_st(st_i1_fix);
        jf << "\n  }\n}\n";
        close_checked_out(jf, jp);
        std::cout << "\nAll replay CSV/JSON logs written cleanly to " << out_dir << "\n";
    }

    if (do_check) {
        return (run_regression_assertions(ro) == 0) ? 0 : 1;
    }
    return 0;
}
