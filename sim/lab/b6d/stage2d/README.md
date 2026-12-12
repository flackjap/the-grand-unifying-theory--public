# B6d stage 2d: completion of the joint (L,h) ladder at R0=24 and finite-box error-order derivation

- Pre-registration (frozen before any build or solve): [`PREREG_STAGE2D.md`](../../../../research/track-b/B6d-two-body-solver-control/PREREG_STAGE2D.md), SHA-256 in `PREREG_STAGE2D.sha256.txt` (`436de593…0643`). The `build` phase asserts the hash and records it in the first row of `data/lab/b6d/stage2d/timing.csv`.
- Report: [`REPORT_STAGE2D.md`](../../../../research/track-b/B6d-two-body-solver-control/REPORT_STAGE2D.md).
- Solver: the unmodified stage-2b copy `sim/lab/b6d/stage2b/e7_two_body_b6d_bc2.cpp` (SHA-256 checked), built into `$LAB_SCRATCH/b6d2d/bin`.
- Frozen rule: `run_stage2d.py` **imports** `Xcell`, `extrapolate`, `verdicts`, `control`, `order_p`, `parse_raw` from `sim/lab/b6d/stage2c/run_stage2c.py`, which is not edited. Nothing is written to `data/lab/b6d/stage2c`.
- Standard library only. Run from the repository root with `python3 -I`.

## Exact order used (2026-12-12, invocation start 08:40:34Z)

```bash
export LAB_SCRATCH=${LAB_SCRATCH:-$PWD/data/lab/scratch}
shasum -a 256 PREREG_STAGE2D.md > PREREG_STAGE2D.sha256.txt     # in research/track-b/B6d-two-body-solver-control, 08:48:29Z
python3 -I sim/lab/b6d/stage2d/run_stage2d.py build      # asserts prereg + solver hashes, g++ -O3 -std=c++17 -Wall
python3 -I sim/lab/b6d/stage2d/run_stage2d.py derive     # sec. 8 numbers -> derivation.csv (no solve)
B6D2D_LEFT_MIN=<min left> python3 -I sim/lab/b6d/stage2d/run_stage2d.py gate      # S125_H25 x 2 conditions, 8 solves
B6D2D_LEFT_MIN=<min left> python3 -I sim/lab/b6d/stage2d/run_stage2d.py pilot     # S150_H16 two R=25 bc=two, GO rule
for g in S125_H16 S150_H20 S150_H16; do                                            # pre-registered order
  B6D2D_LEFT_MIN=<min left> python3 -I sim/lab/b6d/stage2d/run_stage2d.py ladder $g
done
python3 -I sim/lab/b6d/stage2d/run_stage2d.py ckrows     # final-checkpoint rows of all 32 stage-2d solves
python3 -I sim/lab/b6d/stage2d/run_stage2d.py analyze    # ladder, extrapolation, control, summary
python3 -I sim/lab/b6d/stage2d/run_stage2d.py sums       # SHA256SUMS.txt (LF)
```

`B6D2D_LEFT_MIN` was computed as `60 - (now - start)/60` minutes (52, 52, 51, 48, 44).

## Revision r1 (2026-12-12, after cross-provider review; no solve, no change to any scoring function)

- **`analyze` has two explicit modes (review F3).** The r0 driver silently fell back to the committed `ck_rows.csv`/`gate.csv`/`derivation.csv`/`timing.csv` when the fresh copies were absent from `B6D2D_OUT`. That fallback is removed.
  - `analyze` (fresh-run mode, default): all four stage-2d inputs are read **only** from `B6D2D_OUT` (default `data/lab/b6d/stage2d`, which is what the r0 run used). Missing input file → `ANALYZE ABORTED`, exit 3, nothing written. A missing or unconverged stage-2d cell → `NOT-RUN` listed in an `OPERATIONAL:` summary line, exit 4. Gate FAIL or control FAIL → verdicts `UNCERTIFIED (...)`, exit 1.
  - `analyze --archive` (archive-reproduction mode): the four stage-2d inputs are read from the committed `data/lab/b6d/stage2d/`. Outputs go to `B6D2D_OUT`.
  - The imported stage-2c `Xcell`, `extrapolate`, `verdicts`, `control` are called identically in both modes.
- **`correct` (review F1, F2):** a dated, post-review, **not pre-registered** correction of PREREG §8 → `derivation_correction.csv`. It needs `extrapolation.csv` in `B6D2D_OUT` (run `analyze` first). The frozen `derive` output `derivation.csv` is kept unchanged as the historical pre-registered record.
- `sums` now also lists `derivation_correction.csv`.

## Clean-tree check (writes nothing into the repository)

Reproduced with Python 3.14.8 (`python3`) and Python 3.9.6 (`/usr/bin/python3`). All outputs are byte-identical under both, except the last row of `derivation.csv` (`quad_check`, a floating-point round-off diagnostic: 3.886e-15 pp under 3.14.8, 7.772e-16 pp under 3.9.6; both far below the 1e-6 pp threshold). The committed files were produced with Python 3.14.8.

```bash
D="$LAB_SCRATCH/clean_out_2d"; rm -rf "$D"; mkdir -p "$D"
B6D2D_OUT="$D" python3 -I sim/lab/b6d/stage2d/run_stage2d.py analyze --archive
B6D2D_OUT="$D" python3 -I sim/lab/b6d/stage2d/run_stage2d.py derive
B6D2D_OUT="$D" python3 -I sim/lab/b6d/stage2d/run_stage2d.py correct
for f in ladder.csv extrapolation.csv control.csv summary.txt derivation.csv derivation_correction.csv; do
  cmp "$D/$f" "data/lab/b6d/stage2d/$f" && echo "$f identical"; done
cmp data/lab/b6d/stage2d/control.csv data/lab/b6d/stage2c/control.csv && echo "control identical to stage 2c"
(cd data/lab/b6d/stage2d && shasum -a 256 -c SHA256SUMS.txt)
```

Fresh-run negative controls (r1; scratch only). Each directory holds copies of the committed inputs, modified as stated:

| control | `analyze` result | exit |
|---|---|---|
| empty `B6D2D_OUT` | ABORTED, missing gate/ck_rows/timing/derivation, nothing scored | 3 |
| gate PASS, no `ck_rows.csv` | ABORTED, missing ck_rows.csv | 3 |
| gate SUMMARY edited to FAIL | UNCERTIFIED (NOT-EXTRAPOLABLE), UNCERTIFIED (BC-NOT-DETERMINED), 6 cells NOT-RUN because the gate failed | 1 |
| one solve row removed (`S150_H16__two_25__two`) | NOT-EXTRAPOLABLE with `OPERATIONAL:` line naming S150_H16/two | 4 |
| all four inputs present | UNDECIDED, BC-CONSISTENT-LIMIT (0.032); outputs byte-identical to committed | 0 |

The six reused grids come from the committed `data/lab/b6d/stage2c/ladder.csv`, and $u_{\rm alg}$ from the committed `data/lab/b6d/stage2c/tolerance.csv`, in both modes.

## Revision r2 (2026-12-12, task t1212-999423; no solve, no change to any imported scoring function)

- `analyze`: an unconverged ladder cell is listed as `NOT-CONVERGED` on the `OPERATIONAL:` line, exit 4 (r1-review F2). The gate is certified only by `gate_valid` (8 expected IDENTICAL rows with 43 fields + one SUMMARY PASS); `gate` exits 1 on FAIL (F4). Three descriptive `summary.txt` lines reworded (F5); verdict lines unchanged.
- `flux` -> `flux_check.csv`: quadrature check of the weighted Robin flux identity (REPORT_STAGE2D sec. 6.3).
- `fresh_controls.py` -> `fresh_controls.csv`: 11 fail-closed fresh-run controls (expected exits 0/3/4/1), all PASS.
- `sums` writes repository-root paths: from the root, `shasum -a 256 -c data/lab/b6d/stage2d/SHA256SUMS.txt`.
- Repository checks were run in `$LAB_SCRATCH/repo_copy`, never in the workspace tree.

```bash
export LAB_SCRATCH=${LAB_SCRATCH:-$PWD/data/lab/scratch}; D=$LAB_SCRATCH/work/clean; rm -rf "$D"; mkdir -p "$D"
for ph in "analyze --archive" derive correct flux; do eval B6D2D_OUT="$D" python3 -IB sim/lab/b6d/stage2d/run_stage2d.py $ph; done
for f in ladder.csv extrapolation.csv control.csv summary.txt derivation.csv derivation_correction.csv flux_check.csv; do cmp "$D/$f" "data/lab/b6d/stage2d/$f" && echo "$f identical"; done
python3 -IB sim/lab/b6d/stage2d/fresh_controls.py   # rewrites fresh_controls.csv (same bytes), exit 0
shasum -a 256 -c data/lab/b6d/stage2d/SHA256SUMS.txt
```
