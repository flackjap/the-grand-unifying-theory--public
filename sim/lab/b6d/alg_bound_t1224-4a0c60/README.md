# B6d algebraic-error certificate, stage 1 (task t1224-4a0c60)

- Preregistration: `research/track-b/B6d-two-body-solver-control/alg-bound-t1224-4a0c60/PREREG.md`, with its hash in `PREREG.sha256.txt`.
- Report: `research/track-b/B6d-two-body-solver-control/alg-bound-t1224-4a0c60/REPORT.md`.
- `algb.cpp` is the certificate tool. It textually `#include`s the **unmodified** stage-2b solver `sim/lab/b6d/stage2b/e7_two_body_b6d_bc2.cpp` (SHA-256 `6e55f910…72f5`), with `main` renamed by the preprocessor. It does the following:
  - regenerates σ̂ with the solver's own `solve_sigma_elliptic` (cap 1 000 000, tol 1e-11, two-centre `g_bc`);
  - evaluates E_tot, F_raw and F_ext with a verbatim copy of the solver's observable formulas;
  - assembles A from the solver's coefficient expressions and `bc_alpha_*`;
  - computes the residual with a rigorous γ_n rounding bound;
  - certifies a componentwise barrier v (A v ≥ r̄) and a norm barrier w (A w ≥ 1);
  - solves the adjoints for E_tot and F_ext and computes the DWR term plus its certified remainder;
  - runs controls (i)–(iii).
  With `ALGB_GRADCHECK=1` it only checks the functional identities J(σ+δ)−J(σ) = gᵀδ + q(δ).
- `run_algb.py` (standard library only) combines the tool outputs into `data/lab/b6d/alg_bound-t1224-4a0c60/{repro,premise_checks,controls,bounds}.csv`, following PREREG §3.5.

## Exact foreground commands (repository root; build products go to scratch only)

```bash
export LAB_SCRATCH=${LAB_SCRATCH:-$PWD/data/lab/scratch}; mkdir -p $LAB_SCRATCH/algb
g++ -O3 -std=c++17 -Wall -DSOLVER_SRC="\"$PWD/sim/lab/b6d/stage2b/e7_two_body_b6d_bc2.cpp\"" \
    sim/lab/b6d/alg_bound_t1224-4a0c60/algb.cpp -o $LAB_SCRATCH/algb/algb
cd $LAB_SCRATCH/algb && for R in 23 24 25; do ( /usr/bin/time -p ./algb 64 80 0.25 two $R two > P1_R$R.txt 2> P1_R$R.time ) & done; wait   # ~5 min
ALGB_GRADCHECK=1 ./algb 64 80 0.25 two 24 two > GRADCHECK_R24.txt; cd -                                                                 # ~5 s
python3 -I sim/lab/b6d/alg_bound_t1224-4a0c60/run_algb.py $LAB_SCRATCH/algb
```

The tool's arguments are `Lrho Lz h kind R bc`. The committed copies of the raw outputs are `data/lab/b6d/alg_bound-t1224-4a0c60/raw_*.txt`. `run_algb.py` can be pointed at that directory instead, after copying them to the `P1_R*.txt` names.
Toolchain used: Apple clang 21.0.0 (arm64-apple-darwin25.6.0), the default `-ffp-contract`, the same flags as the committed stage-2b build. The rounding allowances hold with or without fused multiply-add (see REPORT §3.4). **Deviation D4:** PREREG §3.6 says `-ffp-contract=off`, but that flag is deliberately *not* used. The solver is textually included, and building it with `-ffp-contract=off` changes the stopped iterate (n=17184 instead of 17185), which breaks the PREREG §5 bit-for-bit reproduction (REPORT §7, D4).

Revision 1 adds `MMS_DWR` lines (a direct test of the DWR functional bound, with a sign-flip negative control) and a `SIGMA_RANGE` line. `run_algb.py` writes LF-terminated CSVs.

Checksums (from the repository root; every path in `SHA256SUMS.txt` is repository-relative):

```bash
shasum -a 256 -c data/lab/b6d/alg_bound-t1224-4a0c60/SHA256SUMS.txt
```

Repository checks without in-tree build products (REPORT §7a):

```bash
S=$LAB_SCRATCH/repo_checks; mkdir -p $S
for b in verify_regressions replay_f1_h1_i1_fixed_tqli; do
  g++ -O3 -std=c++17 -Wall -Wextra -Wno-unused-variable -Wno-unused-but-set-variable -Wno-unused-parameter sim/$b.cpp -o $S/$b; done
$S/verify_regressions; $S/replay_f1_h1_i1_fixed_tqli --check --no-write; $S/replay_f1_h1_i1_fixed_tqli --self-test-boundaries
$S/replay_f1_h1_i1_fixed_tqli --self-test-fail; echo "exit $? (expected 1)"
PYTHONDONTWRITEBYTECODE=1 make stage0-verify
```
