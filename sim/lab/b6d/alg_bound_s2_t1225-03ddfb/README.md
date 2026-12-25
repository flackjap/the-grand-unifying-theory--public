# B6d algebraic-error certificate, stage 2 (task t1225-03ddfb)

- Preregistration: `research/track-b/B6d-two-body-solver-control/alg-bound-s2-t1225-03ddfb/PREREG.md` (hash and seal time in `PREREG.sha256.txt`).
- Report: `research/track-b/B6d-two-body-solver-control/alg-bound-s2-t1225-03ddfb/REPORT.md`.
- `algb2.cpp` is the certificate tool. It is the stage-1 tool `sim/lab/b6d/alg_bound_t1224-4a0c60/algb.cpp`, adapted. It textually `#include`s the **unmodified** stage-2a solver `sim/lab/b6d/e7_two_body_b6d.cpp` (SHA-256 `2f876b86…b4a4`, the source named in `sim/lab/b6d/stage2/run_stage2.py:72` and `REPORT_STAGE2.md:219`), with `main` renamed by the preprocessor. The changes from stage 1 are:
  - the exterior rows use the origin-centred coefficients, copied verbatim from that solver's `solve_sigma_elliptic` (it has no `bc_alpha_*`/`g_bc`);
  - there is no `bc` argument;
  - it prints `Q_tot`, the S1 constants and an `EVAL` line (sums of absolute summands, for the evaluation-rounding allowance);
  - it adds `F_raw` to `MMS_DWR` and `GRADCHECK`.
- `run_algb2.py` (standard library only) combines the tool outputs into `repro.csv`, `premise_checks.csv`, `controls.csv` and `bounds.csv`, following PREREG §§4–6. Since revision 1 (review F1–F3):
  - all certificate arithmetic is exact rational, with every serialized input widened by half a unit in its last digit and π given by a rational enclosure;
  - published bounds and upper endpoints are rounded up, and lower endpoints and margins down;
  - each mandatory record must appear exactly once, and the combiner fails closed otherwise;
  - GRADCHECK pass flags are gating;
  - the signed estimator and the committed margins are checked.
- `regress_combiner.py` (revision 1, F2) is the fail-closed regression control. It corrupts copies of the raw evidence in a scratch directory and checks that every affected cell is not certified.
- Revision 1 changed `algb2.cpp` only in its `ALGB_GRADCHECK` branch (derived rounding allowance, `pass*` flags, the exactly applied perturbation) and in one comment. The main-path output is unchanged; h32_two36 was re-run to confirm this byte for byte, apart from WALL.
- `qdiag.cpp` is a diagnostic for deviation D2 only. It prints the solver's own `Q_tot` (cap-1 run of the unmodified `run_one`) next to a separately compiled copy of the `Q_tot` line, with and without contraction.

## Exact foreground commands (repository root; build products only in scratch; use bash: zsh does not word-split `$J`)

```bash
export LAB_SCRATCH=${LAB_SCRATCH:-$PWD/data/lab/scratch}; mkdir -p $LAB_SCRATCH/algb2
g++ -O3 -std=c++17 -Wall -DSOLVER_SRC="\"$PWD/sim/lab/b6d/e7_two_body_b6d.cpp\"" \
    sim/lab/b6d/alg_bound_s2_t1225-03ddfb/algb2.cpp -o $LAB_SCRATCH/algb2/algb2
cd $LAB_SCRATCH/algb2
bash -c 'for J in "r52_single0 52 80 0.25 single0 0" "r52_two36 52 80 0.25 two 36"; do set -- $J;
  ( perl -e "alarm 540; exec @ARGV" ./algb2 $2 $3 $4 $5 $6 > $1.txt ) & done; wait'          # S4, ~2.6 min
bash -c 'for J in "h32_two35 64 80 0.32 two 35" "h32_two36 64 80 0.32 two 36" "h32_two37 64 80 0.32 two 37"; do set -- $J;
  ( perl -e "alarm 540; exec @ARGV" ./algb2 $2 $3 $4 $5 $6 > $1.txt ) & done; wait'          # S3/S2, ~1.6 min
ALGB_GRADCHECK=1 ./algb2 52 80 0.25 two 36 > GC_r52_two36.txt
ALGB_GRADCHECK=1 ./algb2 52 80 0.25 single0 0 > GC_r52_single0.txt
ALGB_GRADCHECK=1 ./algb2 64 80 0.32 two 36 > GC_h32_two36.txt
cd -
python3 -I sim/lab/b6d/alg_bound_s2_t1225-03ddfb/run_algb2.py $LAB_SCRATCH/algb2 $LAB_SCRATCH/algb2/out
```

The committed raw outputs are in `data/lab/b6d/alg_bound_s2-t1225-03ddfb/raw/`. You can regenerate the committed CSVs from them without running the tool:

```bash
python3 -I sim/lab/b6d/alg_bound_s2_t1225-03ddfb/run_algb2.py data/lab/b6d/alg_bound_s2-t1225-03ddfb/raw data/lab/b6d/alg_bound_s2-t1225-03ddfb
```

Diagnostic for D2 (a few seconds):

```bash
g++ -O3 -std=c++17 -Wall -DSOLVER_SRC="\"$PWD/sim/lab/b6d/e7_two_body_b6d.cpp\"" sim/lab/b6d/alg_bound_s2_t1225-03ddfb/qdiag.cpp -o $LAB_SCRATCH/algb2/qdiag
for R in 35 36 37; do echo "R=$R"; $LAB_SCRATCH/algb2/qdiag G_h32 64 80 0.32 $R | grep "^CK\|COPY" | awk -F, '{ if ($1=="CK") print "SOLVER_Q_tot="$17; else print $0}'; done
```

Fail-closed regression control (revision 1; well under a minute; WORKDIR must be in the scratch area):

```bash
python3 -I sim/lab/b6d/alg_bound_s2_t1225-03ddfb/regress_combiner.py data/lab/b6d/alg_bound_s2-t1225-03ddfb/raw $LAB_SCRATCH/regress \
    > data/lab/b6d/alg_bound_s2-t1225-03ddfb/raw/combiner_regression.txt   # exit 0 required; last line SUMMARY,...,0 failures
```

Toolchain: Apple clang 21.0.0 (arm64-apple-darwin25.6.0) and Python 3.14.8 (`/opt/homebrew/bin/python3`, standard library). Use the same interpreter for `make stage0-verify`: the macOS default Python 3.9.6 fails before verification on the frozen generator's Python 3.10+ syntax. The build uses the default `-ffp-contract`, the same as the committed stage-2a build (stage-1 deviation D4 explains why).

Checksums (all paths repository-relative): `shasum -a 256 -c data/lab/b6d/alg_bound_s2-t1225-03ddfb/SHA256SUMS.txt`.
