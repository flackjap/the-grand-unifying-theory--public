# DIFF note: `e7_two_body_b6d_bc2.cpp` against `sim/lab/b6d/e7_two_body_b6d.cpp`

- Base: `sim/lab/b6d/e7_two_body_b6d.cpp`, SHA-256 `2f876b865049b993cee92ae9d850b0e8b1166885ff6dd5d979a71a28b558b4a4`. It is not modified. Its hash is re-checked by `run_stage2b.py build`, by the gate (`gate.csv`, `orig_src_sha_ok=1`) and by `SHA256SUMS.txt`.
- Copy: `sim/lab/b6d/stage2b/e7_two_body_b6d_bc2.cpp`, SHA-256 `6e55f910612c57df760b8f38812a2cd655e3d535ba852d752f883a68392f72f5`.
- Reproduce the diff with `diff -u sim/lab/b6d/e7_two_body_b6d.cpp sim/lab/b6d/stage2b/e7_two_body_b6d_bc2.cpp`. It is 113 lines of unified diff, in three hunks.

## Hunk 1: new code before `struct SolverStats`

- `struct BCOption { int mode; double zA, zB; }` and a file-static `g_bc`, default `mode = 0`.
- `bc_alpha_lat(h, m, r_b, z_b)` gives the Robin coefficient $\alpha=h\kappa$ on the lateral face.
- `bc_alpha_ax(h, m, r_b, z_face, top)` gives the same on the bottom and top faces.
- With `mode == 0`, both functions return the **original expressions verbatim**: `h * (1.0 / R + m_sigma) * (r_b / R)` and `h * (1.0 / R + m_sigma) * (|z| / R)`.
- With `mode == 1`, both return $\alpha=w_A\alpha_A+w_B\alpha_B$, with $w_X=(1/r_X)/(1/r_A+1/r_B)$. Here $\alpha_X$ is the same single-centre expression evaluated about centre $z_X$. The normal distance is $z_X-z_{\rm face}$ on the bottom face and $z_{\rm face}-z_X$ on the top face.
- For $z_A=z_B$, the two weights are exactly 0.5 in IEEE arithmetic ($x/(2x)$), and $\alpha_A=\alpha_B$. So mode 1 reproduces mode 0 bit for bit. Gate GB checks this.

## Hunk 2: the boundary block of `solve_sigma_elliptic`

The three inline coefficient computations are replaced by calls to `bc_alpha_lat` / `bc_alpha_ax`. The face loops, update formula `(s_{b-1} + a)/(1 + a)`, sweep order, corner handling (axial loop after lateral loop, over all `i`) and SOR interior are unchanged.

## Hunk 3: `main` and a new `run_bccheck`

- `one ... CK1,CK2,... bc=two|bc=origin` takes an optional 11th argument. `bc=two` sets `mode = 1`, with centres $(-R/2,+R/2)$ for `two` and $(0,0)$ for `single0`. It prints one extra line `BC,...` before the run. Without the 11th argument, the code path and the output are those of the original (gate GA).
- `bccheck ID Lrho Lz h R` performs no solve. It prints, for both modes, the maximum over each exterior face of $\lvert(\sigma_b-\sigma_{b-1})-\alpha(1-\sigma_b)\rvert$ for the analytic field $1-C/r_A-C/r_B$, with $C$ = S1 `C_1d`. The $\alpha$ functions are the ones the solver uses.

`measure_mfls_config` / `run_sweep` / `full` also call `solve_sigma_elliptic`. They never set `g_bc`, so they run in mode 0 and keep their original behaviour.
