# Independent W5 Verification Scripts (`B4K-42`)

This directory contains the independently written Python verification script for item W5 of `research/track-b/B4k-krein-index/xp-verify-step5/PROTOCOL.md`.

## Exact commands (run from repository root)

1. **Independent check of the committed `r_max = 40` exported matrix** (reads only committed files `data/lab/b4k/k0_export_w0474_h02_r40.txt` and `data/lab/b4k/step5/results.csv`; writes `data/lab/b4k/xp_verify_step5/{comparison.csv,summary.txt,SHA256SUMS.txt}`):

```sh
python3 -I sim/lab/b4k/xp_verify_step5/verify_w5.py
```

2. **Re-run of the unmodified step-5 pipeline into `$LAB_SCRATCH` (without modifying committed files) and full 3-box (`r_max = 40, 60, 80`) independent check:**

```sh
B4K5_OUT="${LAB_SCRATCH:-data/lab/scratch}/xp_verify_step5/rerun_out" \
B4K5_SCRATCH="${LAB_SCRATCH:-data/lab/scratch}/xp_verify_step5/rerun_scr" \
  sh sim/lab/b4k/run_step5.sh

python3 -I sim/lab/b4k/xp_verify_step5/verify_w5.py \
  --exports \
    "${LAB_SCRATCH:-data/lab/scratch}/xp_verify_step5/rerun_scr/k0_export_w0474_h02_r40.txt" \
    "${LAB_SCRATCH:-data/lab/scratch}/xp_verify_step5/rerun_scr/k0_export_w0474_h02_r60.txt" \
    "${LAB_SCRATCH:-data/lab/scratch}/xp_verify_step5/rerun_scr/k0_export_w0474_h02_r80.txt" \
  --outdir "${LAB_SCRATCH:-data/lab/scratch}/xp_verify_step5/test_all"
```

## Independent methods implemented in `verify_w5.py`

- **LAPACK `dsyevr_` (MRRR)** via `ctypes` (distinct from `dsyev_` QR iteration used in `sim/lab/b4k/step5_eigs.py`): computes the lowest 7 eigenpairs, 2-norm residuals $\|K_0 x - \lambda x\|_2$, and channel weights $(w_U, w_V, w_W)$.
- **LAPACK `dsytrf_` (Bunch–Kaufman pivoted $UDU^\top$)** via `ctypes`: computes the exact-pivoted inertia of $K_0 - s I$ at the stated midpoint shift $s = (\lambda_6 + \lambda_7)/2$ as well as at $s = -10^{-6}$ and $s = +10^{-6}$.
- **Zero-LAPACK pure-Python routines**: interleaved banded $LDL^\top$ inertia count (half-bandwidth 6) with minimum pivot monitoring; banded shifted inverse iteration for $\lambda_1$ and $\lambda_3$; and direct Rayleigh quotient and residual on the exported discrete background vector $a$ in the $V$ block for the phase mode $\lambda_2$.
