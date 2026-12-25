// [S4A] Checkpointing copy (task t1225-e152b2) of sim/lab/b6d/alg_bound_t1224-4a0c60/algb.cpp; all additions are marked [S4A].
// B6d algebraic-error certificate tool (task t1224-4a0c60). PREREG: research/track-b/B6d-two-body-solver-control/
// alg-bound-t1224-4a0c60/PREREG.md.  The UNMODIFIED stage-2b solver source is textually included (its main is
// renamed by the preprocessor); its solve_sigma_elliptic, bc_alpha_lat/ax, g_bc, residual_sigma and build_mfls
// are called as they are. Build (scratch only): g++ -O3 -std=c++17 -Wall -I. algb.cpp -o $LAB_SCRATCH/algb/algb
//   (the include path is given with -DSOLVER_SRC; see README.md).
// Usage: algb Lrho Lz h kind(two|single0) R bc(two|origin)
// Output: KEY,value lines (parsed by run_algb.py). All bound arithmetic is in IEEE double with explicit
// gamma_n = n u/(1-n u) rounding allowances (u = 2^-53); this holds with or without fused multiply-add.
#define main b6d_solver_main_unused
#include SOLVER_SRC
#undef main
#include <random>
// ===================== [S4A] deterministic checkpoint/resume (task t1225-e152b2) =====================
// Additions only. Every sweep loop runs exactly the same floating-point operations as in algb.cpp; at an existing
// chunk boundary the loop state (exact doubles + counters) can be dumped and the process exits with code 75.
// A resumed process re-executes all cheap deterministic steps, substitutes the saved state of the iterative phases,
// and re-prints every record, so the stdout of the final segment is the complete output.
// Env: ALGB_CKPT=<file> (enable dump/resume), ALGB_DEADLINE_S=<s> (soft per-segment deadline), ALGB_THROUGHPUT=<N>.
#include <deque>
#include <fstream>
#include <sstream>
#ifndef ALGB_BUILD_ID
#define ALGB_BUILD_ID "unset"
#endif
namespace s4a {
struct Sha256 {   // FIPS 180-4
    uint32_t h[8] = {0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19};
    unsigned char buf[64]; size_t bl = 0; uint64_t tot = 0;
    static uint32_t ror(uint32_t x, int n) { return (x >> n) | (x << (32 - n)); }
    void block(const unsigned char* p) {
        static const uint32_t K[64] = {0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,
            0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,
            0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,
            0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,
            0x81c2c92e,0x92722c85,0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,
            0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,0x748f82ee,0x78a5636f,
            0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2};
        uint32_t w[64];
        for (int i = 0; i < 16; ++i) w[i] = (uint32_t)p[4*i] << 24 | (uint32_t)p[4*i+1] << 16 | (uint32_t)p[4*i+2] << 8 | p[4*i+3];
        for (int i = 16; i < 64; ++i) {
            uint32_t s0 = ror(w[i-15], 7) ^ ror(w[i-15], 18) ^ (w[i-15] >> 3), s1 = ror(w[i-2], 17) ^ ror(w[i-2], 19) ^ (w[i-2] >> 10);
            w[i] = w[i-16] + s0 + w[i-7] + s1; }
        uint32_t a = h[0], b = h[1], c = h[2], d = h[3], e = h[4], f = h[5], g = h[6], hh = h[7];
        for (int i = 0; i < 64; ++i) {
            uint32_t t1 = hh + (ror(e, 6) ^ ror(e, 11) ^ ror(e, 25)) + ((e & f) ^ (~e & g)) + K[i] + w[i];
            uint32_t t2 = (ror(a, 2) ^ ror(a, 13) ^ ror(a, 22)) + ((a & b) ^ (a & c) ^ (b & c));
            hh = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; }
        h[0] += a; h[1] += b; h[2] += c; h[3] += d; h[4] += e; h[5] += f; h[6] += g; h[7] += hh;
    }
    void add(const void* d, size_t n) { const unsigned char* p = (const unsigned char*)d; tot += n;
        while (n) { size_t k = std::min(n, 64 - bl); std::memcpy(buf + bl, p, k); bl += k; p += k; n -= k; if (bl == 64) { block(buf); bl = 0; } } }
    std::string hex() { uint64_t bits = tot * 8; unsigned char pad = 0x80; add(&pad, 1); unsigned char z = 0;
        while (bl != 56) add(&z, 1);
        for (int i = 7; i >= 0; --i) { unsigned char c = (unsigned char)(bits >> (8 * i)); add(&c, 1); }
        char o[65]; for (int i = 0; i < 8; ++i) std::snprintf(o + 8 * i, 9, "%08x", h[i]); return std::string(o, 64); }
};
struct Phase { int32_t kind = -1, done = 0; int64_t i0 = 0, i1 = 0; double d0 = 0; std::vector<double> x; bool resumed = false; };
static const char* KIND[] = {"regen", "barrier", "adjoint"};
[[noreturn]] static void refuse(const std::string& why) { std::fprintf(stderr, "CKPT_REFUSED,%s\n", why.c_str()); std::fflush(stdout); std::exit(3); }
struct Ckpt {
    std::string path, ident; double deadline = -1, wall_prev = 0; int32_t nseg = 1;
    std::chrono::steady_clock::time_point t0 = std::chrono::steady_clock::now();
    std::vector<Phase> loaded; std::deque<Phase> cur;
    double elapsed() const { return std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count(); }
    void init(int argc, char** argv) {
        std::ostringstream id; id << "algb_ckpt-v1|build=" << ALGB_BUILD_ID << "|args=";
        for (int i = 1; i < argc; ++i) id << argv[i] << (i + 1 < argc ? " " : "");
        id << "|gradcheck=" << (std::getenv("ALGB_GRADCHECK") ? 1 : 0);
        ident = id.str();
        if (const char* d = std::getenv("ALGB_DEADLINE_S")) deadline = std::atof(d);
        const char* p = std::getenv("ALGB_CKPT"); if (!p) return;
        path = p; std::ifstream f(path, std::ios::binary); if (!f) return;       // no file: fresh start
        std::string s((std::istreambuf_iterator<char>(f)), std::istreambuf_iterator<char>());
        size_t o = 0;
        auto need = [&](size_t n) { if (o + n > s.size()) refuse("truncated checkpoint (" + std::to_string(s.size()) + " bytes)"); };
        auto rd = [&](void* d, size_t n) { need(n); std::memcpy(d, s.data() + o, n); o += n; };
        char mg[8]; rd(mg, 8); if (std::memcmp(mg, "ALGBCKP1", 8) != 0) refuse("bad magic");
        uint64_t L; rd(&L, 8); need(L); std::string fid = s.substr(o, L); o += L;
        rd(&nseg, 4); rd(&wall_prev, 8); uint32_t np; rd(&np, 4); if (np > 64) refuse("malformed phase count");
        for (uint32_t k = 0; k < np; ++k) { Phase P; rd(&P.kind, 4); rd(&P.done, 4); rd(&P.i0, 8); rd(&P.i1, 8); rd(&P.d0, 8);
            uint64_t n; rd(&n, 8); if (n > (1ull << 28)) refuse("malformed vector length"); P.x.resize(n); rd(P.x.data(), 8 * n);
            if (P.kind < 0 || P.kind > 2) refuse("malformed phase kind"); loaded.push_back(P); }
        need(64); std::string stored = s.substr(o, 64); o += 64;
        if (o != s.size()) refuse("trailing bytes in checkpoint");
        Sha256 H; H.add(s.data(), o - 64); if (H.hex() != stored) refuse("checksum mismatch (stored " + stored.substr(0, 12) + "...)");
        if (fid != ident) refuse("identity mismatch: checkpoint '" + fid + "' vs run '" + ident + "'");
        for (size_t k = 0; k + 1 < loaded.size(); ++k) if (!loaded[k].done) refuse("non-final phase not done");
        ++nseg;
        std::fprintf(stderr, "CKPT_RESUME,seg=%d,phases=%zu,last_phase=%zu,last_kind=%s,last_done=%d,i0=%lld\n", nseg, loaded.size(),
                     loaded.size() - 1, loaded.empty() ? "none" : KIND[loaded.back().kind], loaded.empty() ? 0 : loaded.back().done,
                     loaded.empty() ? 0LL : (long long)loaded.back().i0);
    }
    Phase& enter(int kind, size_t n, int& p) {
        p = (int)cur.size();
        if ((size_t)p < loaded.size()) {
            const Phase& L = loaded[p];
            if (L.kind != kind) refuse("phase kind mismatch at phase " + std::to_string(p));
            if (L.x.size() != n) refuse("state length mismatch at phase " + std::to_string(p));
            cur.push_back(L); cur.back().resumed = true;
        } else { Phase P; P.kind = kind; cur.push_back(P); }
        return cur.back();
    }
    void done(int p) { cur[p].done = 1; }
    void save() {
        std::string s; auto wr = [&](const void* d, size_t n) { s.append((const char*)d, n); };
        wr("ALGBCKP1", 8); uint64_t L = ident.size(); wr(&L, 8); wr(ident.data(), L);
        double wall = wall_prev + elapsed(); wr(&nseg, 4); wr(&wall, 8); uint32_t np = (uint32_t)cur.size(); wr(&np, 4);
        for (auto& P : cur) { wr(&P.kind, 4); wr(&P.done, 4); wr(&P.i0, 8); wr(&P.i1, 8); wr(&P.d0, 8);
            uint64_t n = P.x.size(); wr(&n, 8); wr(P.x.data(), 8 * n); }
        Sha256 H; H.add(s.data(), s.size()); s += H.hex();
        std::string tmp = path + ".tmp";
        { std::ofstream f(tmp, std::ios::binary | std::ios::trunc); f.write(s.data(), (std::streamsize)s.size()); f.flush();
          if (!f) refuse("checkpoint write failed"); }
        if (std::rename(tmp.c_str(), path.c_str()) != 0) refuse("checkpoint rename failed");
    }
    // existing chunk boundary of phase p (its state is already stored in cur[p]): dump and exit 75 past the deadline
    void boundary(int p) {
        if (deadline < 0 || path.empty() || elapsed() < deadline) return;
        save();
        std::fprintf(stderr, "CKPT_SAVED,seg=%d,phase=%d,kind=%s,i0=%lld,i1=%lld,elapsed=%.2f\n", nseg, p, KIND[cur[p].kind],
                     (long long)cur[p].i0, (long long)cur[p].i1, elapsed());
        std::fflush(stdout); std::exit(75);
    }
    double wall() const { return wall_prev + elapsed(); }
};
static Ckpt CK;
}  // namespace s4a
// ===================== [S4A] end of checkpoint machinery =====================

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
        double alpha = bc_alpha_lat(h, m_sigma, g.rho(Nr - 1), g.z(j));
        int id = g.idx(Nr - 1, j);
        S.d[id] = 1.0 + alpha; S.b[id] = alpha; S.kind[id] = 1; off[id].push_back({g.idx(Nr - 2, j), -1.0});
    }
    for (int i = 0; i < Nr; ++i) {
        double r_b = g.rho(i);
        double a0 = bc_alpha_ax(h, m_sigma, r_b, g.z(0), false);
        int id0 = g.idx(i, 0);
        S.d[id0] = 1.0 + a0; S.b[id0] = a0; S.kind[id0] = 2; off[id0] = {{g.idx(i, 1), -1.0}};
        double a1 = bc_alpha_ax(h, m_sigma, r_b, g.z(Nz - 1), true);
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

// Verbatim field set-up of measure_mfls_ckpt (sim/lab/b6d/stage2b/e7_two_body_b6d_bc2.cpp)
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

struct Obs { double E_tot, F_raw, F_ext; };
// Verbatim observable formulas of measure_mfls_ckpt's evaluate block (E_tot, F_raw, F_ext only)
static Obs observe(const AxisymGrid& g, const Fields& Fd, const std::vector<double>& sigma,
                   const RadialSoliton& solA, double zA, const RadialSoliton* solB, double zB) {
    const int Nr = g.Nr, Nz = g.Nz; const double h = g.h, m_sigma = 0.0;
    const auto &re = Fd.re, &im = Fd.im, &ret = Fd.ret, &imt = Fd.imt, &psi2 = Fd.psi2;
    double E_psi_kin = 0, E_psi_grad = 0, E_int_pot = 0, E_sig_exact = 0;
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
    }
    double F_ext = F_raw;
    if (solB != nullptr && m_sigma == 0.0) {
        double Rsep = std::abs(zB - zA), Lr = (Nr - 1) * h, a = 0.25 * Rsep * Rsep;
        double CA = solA.C_1d, CB = solB->C_1d, w0 = Lr * Lr + a;
        F_ext += 0.5 * PI * ((CA * CA + CB * CB) * a / (w0 * w0) - (CA + CB) * (CA + CB) / w0);
    }
    double E_tot = E_psi_kin + E_psi_grad + E_int_pot + E_sig_exact;
    return {E_tot, F_raw, F_ext};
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
    int p; s4a::Phase& P = s4a::CK.enter(1, A.n, p); int c0 = 0;                       // [S4A]
    if (P.resumed) { v = P.x; sweeps = (int)P.i0; c0 = (int)P.i1; }                     // [S4A]
    if (P.resumed && P.done) { slack = barrier_slack(A, v, t, vmin, kf); return P.d0 != 0.0; }   // [S4A] same v -> same slack
    for (int c = c0; c < 80; ++c) {
        sor(A, rhs, v, 1.95, 500); sweeps += 500;
        slack = barrier_slack(A, v, t, vmin, kf);
        if (slack > 0 && vmin > 0) { P.x = v; P.i0 = sweeps; P.i1 = c + 1; P.d0 = 1.0; s4a::CK.done(p); return true; }   // [S4A]
        P.x = v; P.i0 = sweeps; P.i1 = c + 1; s4a::CK.boundary(p);                     // [S4A] chunk boundary
    }
    P.x = v; P.i0 = sweeps; P.i1 = 80; P.d0 = 0.0; s4a::CK.done(p);                    // [S4A]
    return false;
}

// [S4A] solver regeneration in chunks of 1000 iterations with the unmodified solve_sigma_elliptic. Equivalence with one
// call (cap 1e6, tol 1e-11): the routine is memoryless across iterations except its stop test
// `max_res < tol && iter > 20` (local iter). The read-only hook records max_res per iteration; the first global
// iteration G with max_res < tol and G > 20 is located; if the chunk ran past it (possible only when the local
// index was <= 20), the chunk is redone from its start state with max_iter = local index + 1. Stats are global.
static void regen(const AxisymGrid& g, const std::vector<double>& psi2, std::vector<double>& sig, SolverStats& st) {
    const long long CAP = 1000000; const double TOL = 1e-11; const int CH = 1000;
    int p; s4a::Phase& P = s4a::CK.enter(0, sig.size(), p);
    long long k = 0;
    if (P.resumed) { sig = P.x; k = P.i0; }
    if (P.resumed && P.done) { st.iters = (int)P.i0; st.last_max_res = P.d0; st.converged = P.i1 != 0; return; }
    for (;;) {
        int m = (int)std::min<long long>(CH, CAP - k);
        std::vector<double> start = sig, hist;
        std::function<void(int, double)> hook = [&](int, double r) { hist.push_back(r); };
        SolverStats ls; solve_sigma_elliptic(g, psi2, sig, 0.0, m, TOL, &ls, &hook);
        long long ls_ = -1;
        for (size_t l = 0; l < hist.size(); ++l) if (hist[l] < TOL && k + (long long)l > 20) { ls_ = (long long)l; break; }
        if (ls_ >= 0) {
            if (ls_ + 1 != (long long)hist.size()) {       // ran past the uninterrupted stop: redo the chunk exactly
                sig = start; hist.clear(); solve_sigma_elliptic(g, psi2, sig, 0.0, (int)(ls_ + 1), TOL, &ls, &hook);
                if ((long long)hist.size() != ls_ + 1) s4a::refuse("regeneration redo length mismatch");
                std::fprintf(stderr, "CKPT_REGEN_REDO,k=%lld,local=%lld\n", k, ls_);
            }
            st.iters = (int)(k + ls_ + 1); st.last_max_res = hist[ls_]; st.converged = true; break;
        }
        k += (long long)hist.size();
        if (k >= CAP) { st.iters = (int)CAP; st.last_max_res = hist.back(); st.converged = false; break; }
        P.x = sig; P.i0 = k; s4a::CK.boundary(p);            // chunk boundary
    }
    P.x = sig; P.i0 = st.iters; P.i1 = st.converged ? 1 : 0; P.d0 = st.last_max_res; s4a::CK.done(p);
}

// [S4A] throughput mode: fixed sweep counts, timing only; prints no certificate quantity
static int throughput(const AxisymGrid& g, const Fields& Fd, int N);

int main(int argc, char** argv) {
    if (argc != 7) { std::fprintf(stderr, "usage: algb Lrho Lz h kind R bc\n"); return 2; }
    double Lrho = std::atof(argv[1]), Lz = std::atof(argv[2]), h = std::atof(argv[3]); bool two = std::strcmp(argv[4], "two") == 0;
    double R = std::atof(argv[5]); bool bctwo = std::strcmp(argv[6], "two") == 0;
    auto T0 = std::chrono::steady_clock::now(); (void)T0;
    s4a::CK.init(argc, argv);                                                          // [S4A]
    RadialSoliton S1 = build_mfls(0.60);
    AxisymGrid g(Lrho, Lz, h);
    double zA = two ? -0.5 * R : 0.0, zB = two ? 0.5 * R : 0.0;
    if (bctwo) { g_bc.mode = 1; g_bc.zA = zA; g_bc.zB = zB; }
    Fields Fd = two ? setup(g, S1, zA, &S1, zB, 0.0, +1, 0.0, true) : setup(g, S1, 0.0, nullptr, 0.0, 0.0, +1, 0.0, false);
    // ---- regenerate the stopped iterate with the unmodified solver routine
    if (const char* tp = std::getenv("ALGB_THROUGHPUT")) return throughput(g, Fd, std::atoi(tp));   // [S4A]
    SolverStats st; std::vector<double> sig = Fd.sigma;
    regen(g, Fd.psi2, sig, st);                    // [S4A] chunked; equals solve_sigma_elliptic(g, psi2, sig, 0.0, 1000000, 1e-11, &st)
    Obs o = two ? observe(g, Fd, sig, S1, zA, &S1, zB) : observe(g, Fd, sig, S1, 0.0, nullptr, 0.0);
    double rmax_s, rl2_s, rjac_s; residual_sigma(g, Fd.psi2, sig, 0.0, rmax_s, rl2_s, rjac_s);
    std::printf("REPRO,Nr=%d,Nz=%d,n=%d,max_update=%.6e,conv=%d,E_tot=%.15e,F_ext=%.15e,F_raw=%.15e,res_max=%.6e\n",
                g.Nr, g.Nz, st.iters, st.last_max_res, st.converged ? 1 : 0, o.E_tot, o.F_ext, o.F_raw, rmax_s);
    if (std::getenv("ALGB_GRADCHECK")) {   // functional identity check: J(s+d)-J(s) == g^T d + q(d) (q=0 for E)
        std::vector<double> gE, gEb, gF, gFb; grad_E(g, Fd, gE, gEb); grad_F(g, Fd, sig, gF, gFb);
        std::mt19937_64 rng(7); std::uniform_real_distribution<double> U01(-1.0, 1.0);
        const double hh = g.h; int jm = (g.Nz - 1) / 2;
        for (double amp : {1e-4, 1e-6}) {
            std::vector<double> d(sig.size()); for (auto& x : d) x = amp * U01(rng);
            std::vector<double> s2(sig.size()); for (size_t k = 0; k < sig.size(); ++k) s2[k] = sig[k] + d[k];
            Obs o2 = two ? observe(g, Fd, s2, S1, zA, &S1, zB) : observe(g, Fd, s2, S1, 0.0, nullptr, 0.0);
            double lE = 0, lF = 0, q = 0; for (size_t k = 0; k < sig.size(); ++k) { lE += gE[k] * d[k]; lF += gF[k] * d[k]; }
            for (int i = 0; i < g.Nr - 1; ++i) { double dS = 2.0 * PI * g.rho(i) * hh; int id = g.idx(i, jm);
                double dz = (d[g.idx(i, jm + 1)] - d[g.idx(i, jm - 1)]) / (2 * hh);
                double dr = (i == 0) ? (d[g.idx(1, jm)] - d[id]) / hh : (d[g.idx(i + 1, jm)] - d[g.idx(i - 1, jm)]) / (2 * hh);
                q += dS * (0.5 * dz * dz - 0.5 * dr * dr - Fd.psi2[id] * d[id] * d[id]); }
            double qa = qbar_F(g, Fd, std::vector<double>(sig.size(), amp));
            std::printf("GRADCHECK,amp=%.0e,dE=%.15e,gEd=%.15e,relE=%.3e,dF=%.15e,gFd_plus_q=%.15e,relF=%.3e,|q|=%.3e,qbar(amp)=%.3e,q_le_qbar=%d\n",
                        amp, o2.E_tot - o.E_tot, lE, std::abs((o2.E_tot - o.E_tot) - lE) / std::abs(lE),
                        o2.F_ext - o.F_ext, lF + q, std::abs((o2.F_ext - o.F_ext) - (lF + q)) / std::abs(lF + q), std::abs(q), qa, std::abs(q) <= qa ? 1 : 0);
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
        int p; s4a::Phase& P = s4a::CK.enter(2, A.n, p);                                 // [S4A]
        if (P.resumed) { z = P.x; asw = (int)P.i0; }                                    // [S4A]
        if (P.resumed && P.done) apply(AT, z, &gr, s, sab);                             // [S4A] same z -> same s~
        else for (;;) {
            sor(AT, gr, z, 1.9, 2000); asw += 2000;
            apply(AT, z, &gr, s, sab);   // s~ = A^T z - g
            std::vector<double> sbt(A.n); for (int k = 0; k < A.n; ++k) sbt[k] = std::abs(s[k]) + sab[k] + gb[k];
            if (dotabs_bound(sbt, v) < 1e-11 || asw >= 80000) break;
            P.x = z; P.i0 = asw; s4a::CK.boundary(p);                                   // [S4A] chunk boundary
        }
        P.x = z; P.i0 = asw; s4a::CK.done(p);                                           // [S4A]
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
            for (int which = 0; which < 2; ++which) {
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
                            "dJ_observe=%.6e\n", c, which == 0 ? "E_tot" : "F_ext", dJ, eta, dev, rho, errJ, q, qb,
                            ok ? 1 : 0, discr ? 1 : 0, flip_rej ? 1 : 0, (dev > (e_eta + rem_s) * (1 + 8 * U) + errJ) ? 1 : 0,
                            which == 0 ? o2.E_tot - o.E_tot : o2.F_ext - o.F_ext);
            }
        }
    }
    if (s4a::CK.cur.size() < s4a::CK.loaded.size()) s4a::refuse("checkpoint has more phases than the run");   // [S4A]
    std::printf("WALL,%.2f\n", s4a::CK.wall());   // [S4A] cumulative over segments (WALL is excluded from equivalence)
    return 0;
}

// [S4A] throughput: N regeneration iterations (unmodified routine), N SOR sweeps on A and on A^T (omega as in the
// barrier/adjoint loops) with a unit right-hand side. Prints only phase, node count, sweep count and seconds.
static int throughput(const AxisymGrid& g, const Fields& Fd, int N) {
    auto now = [] { return std::chrono::steady_clock::now(); };
    auto sec = [](std::chrono::steady_clock::time_point a, std::chrono::steady_clock::time_point b) { return std::chrono::duration<double>(b - a).count(); };
    std::vector<double> s = Fd.sigma; SolverStats ls;
    auto t0 = now(); solve_sigma_elliptic(g, Fd.psi2, s, 0.0, N, 1e-11, &ls); auto t1 = now();
    std::printf("THROUGHPUT,phase=regen,nodes=%d,sweeps=%d,seconds=%.3f\n", g.Nr * g.Nz, ls.iters, sec(t0, t1));
    Sys A = assemble(g, Fd.psi2); Sys AT = transpose(A); std::vector<double> one(A.n, 1.0), x(A.n, 0.0), y(A.n, 0.0);
    t0 = now(); sor(A, one, x, 1.95, N); t1 = now();
    std::printf("THROUGHPUT,phase=sor_A_w1.95,nodes=%d,sweeps=%d,seconds=%.3f\n", A.n, N, sec(t0, t1));
    t0 = now(); sor(AT, one, y, 1.9, N); t1 = now();
    std::printf("THROUGHPUT,phase=sor_AT_w1.9,nodes=%d,sweeps=%d,seconds=%.3f\n", A.n, N, sec(t0, t1));
    return 0;
}
