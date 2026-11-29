# Benchmark J2 — Language-Neutral Shared Input Fixtures (`FROZEN v0.2`)

> **Status: `FROZEN v0.2`** (sole canonical 52-bit exact IEEE-754 binary64 quantization; zero candidate physics outputs included).  
> **Scope Boundary:** These fixtures pre-register **2D flat-space Benchmark J2** only; they do **NOT** pre-register 4D physics (`Gate J2-D`). Freezing fixtures does **NOT** authorize Stage 1 execution without owner go-ahead.

## Contents

- **Canonical generator & hardened verifier:** [`../generate_fixtures.py`](../generate_fixtures.py) (pure Python 3 standard library using `hashlib.sha256`; zero third-party dependencies, zero `assert`-based checks so validation cannot be bypassed with `python3 -O`).
- **3 committed hand-worked / singular regression fixtures:**
  - `ref_minimal_6.csv` — 6 events: 1 common past, 1 timelike pair in $A$, 1 timelike pair in $B$, 1 common future (strictly spacelike $A, B$ with nontrivial global $A$–$B$ correlations).
  - `ref_spacelike_12.csv` — 12 events: 4 in $A$, 4 in $B$, 4 bulk past/future context events.
  - `ref_singular_8.csv` — 8 events: isolated kernel event in $A$ (rank 2 of 3) and zero-link $B$ ($\Delta_B = 0$, rank-deficient) for kernel-quotient testing.
- **15 committed cross-language paired CSVs** (`paired_N{N}_rep{rep}.csv`): `rep = 0, 1, 2` for $N \in \{200, 400, 800, 1600\}$ plus `rep = 0` for $N \in \{2400, 3200, 4000\}$ (covering every $N$ in both Core and High-$N$ grids for point-by-point `Gate J2-A.5` cross-checks).
- **Full 203-entry SHA-256 manifest:** [`manifest.json`](./manifest.json) pinning exact raw-byte SHA-256, byte length, and geometric counts (`N_A`, `N_B`, causal pairs, `cross_causal_pairs_AB == 0`) for all 3 reference fixtures and all 200 ensemble replicates (`N = 200..4000`).

## Exact Parsing & Coordinate Conversion Contract (Sole Canonical 52-Bit Format)

Every fixture file is canonical UTF-8 CSV with LF (`\n`) line endings and ascending `event_id`:
```csv
event_id,q_u,q_v
0,<uint52>,<uint52>
...
```

Both Python and C++ convert 52-bit unsigned integers `q` ($0 \le q \le 2^{52} - 1$) independently to IEEE-754 binary64:
- **Python:** `math.ldexp(float((2 * q + 1) - (1 << 52)), -53)`
- **C++17:** `std::ldexp(static_cast<double>(static_cast<int64_t>(2ULL * q + 1ULL) - (1LL << 52)), -53)`

Because $|(2q + 1) - 2^{52}| < 2^{52} < 2^{53}$, every coordinate is represented **with zero rounding error** and is bit-for-bit identical across Python, C++, compilers, and hardware. Before constructing $\Delta$, sort events canonically by `(q_u, q_v, event_id)`.

## Validation & Negative-Control Commands

```bash
# 1. Verify all 203 manifest entries & 18 committed CSVs (both normal and -O Python)
python3 benchmarks/j2/generate_fixtures.py --verify
python3 -O benchmarks/j2/generate_fixtures.py --verify

# 2. Negative control: 1-byte corruption of a copied fixture MUST fail (normal and -O)
python3 benchmarks/j2/generate_fixtures.py --self-test-corrupt
python3 -O benchmarks/j2/generate_fixtures.py --self-test-corrupt

# 3. Materialize & bit-for-bit verify all 203 raw CSVs in a local scratch directory outside git
python3 benchmarks/j2/generate_fixtures.py --write-all /tmp/j2_all_fixtures
```
