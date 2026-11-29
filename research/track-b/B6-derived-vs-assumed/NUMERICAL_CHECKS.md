# B6 — Numerical checks (reproducibility record)

All runs use the **unmodified** simulation sources. Binaries were built into a scratch directory outside the repository tree (`.lab/tmp/b6build/`) and not committed. Raw stdout and timings are copied verbatim into [`raw_outputs/`](raw_outputs/).

## 1. Environment and source identity

| Item | Value |
|---|---|
| Platform | Darwin 25.6.0, arm64 |
| Compiler | `g++ --version` → Apple clang version 21.0.0 (clang-2100.3.34.2). It also prints a harmless `xcrun: error: couldn't create cache file …` sandbox warning |
| Python | 3.14.8 (standard library only; numpy is not installed and not used) |
| Flags | `-O3 -std=c++17` (as stated in each source header) |

SHA-256 of the files audited (`shasum -a 256`):

```
52234e530cee0fedf5e5c3a2415db8125b31bdfd5e294f6f7993c742b0a46e66  sim/e7_radial.cpp
c4cf1997df1e8a9ffb350c4b5a6ad8f586ed062dd1bcae4d12d8f97ae2b71b5e  sim/e7_two_body.cpp
3eabe996bb69b92a97e8776cfd187a7b00bb42be4ff4563b8e9baceccfae3b77  sim/c1_light_metric.cpp
2050b40badf976a55046964ed04f253db282be127d06cd5cb5f7109182db35a2  sim/c2_rotation_fd.cpp
25777b646e2299504b146f9d122ac75b14b3dd79233d45981d24761293b02fb8  docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md
392f2601128baf6a6608aa7d705efab947930cc2a98fb1d536df86e154e9a346  docs/Faza_C1_Efektivna_Metrika_i_Svetlost.md
021b51ba4d2ea01e4bf59bf0d6a938f50579f960304af33ffb8683b722c466fa  docs/Faza_C2_Rotacija_i_Gravitomagnetizam.md
cf3a01cc07e010e5421130d3d42499a40e11f00a26113cf73283bad4ba1b1bf8  docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md
```

## 2. Simulation runs (from the repository root)

```bash
B=.lab/tmp/b6build && mkdir -p $B
for f in e7_radial c1_light_metric c2_rotation_fd e7_two_body; do g++ -O3 -std=c++17 sim/$f.cpp -o $B/$f; done
/usr/bin/time -p $B/e7_radial       > $B/e7_radial.out   2> $B/e7_radial.time
/usr/bin/time -p $B/e7_two_body     > $B/e7_two_body.out 2> $B/e7_two_body.time
/usr/bin/time -p $B/c1_light_metric > $B/c1.out          2> $B/c1.time
/usr/bin/time -p $B/c2_rotation_fd  > $B/c2.out          2> $B/c2.time
```

| Program | Exit | Wall time (s) | Raw output | Agreement with the report tables |
|---|---|---|---|---|
| `e7_radial` | 0 | 0.64 | `raw_outputs/e7_radial.out.txt` | `AB:202–214` reproduced digit-for-digit (TEST 1, 1B, 2) |
| `e7_two_body` | 0 | 46.91 | `raw_outputs/e7_two_body.out.txt` | `AB:218–262` reproduced digit-for-digit (TEST 3A, 3B, 3C(i), 3C(ii), 4) |
| `c1_light_metric` | 0 | 18.15 | `raw_outputs/c1.out.txt` | `C1:160–214` reproduced digit-for-digit |
| `c2_rotation_fd` | 0 | 14.75 | `raw_outputs/c2.out.txt` | `C2:115–151` reproduced digit-for-digit |

No run failed or timed out.

Some values appear in the raw outputs but not in the reports. The audit uses them in its notes:
- TEST 3C(i): $E_{\rm int}(m_\sigma=0.15)=+1.856444$ at $R=12$ and $+0.085785$ at $R=16$ (positive), from `e7_two_body.out.txt`.
- C1-2: flat-space calibration offset `disp_offset = +0.9252`.
- C1-2: spin-2 deflection fit `0.9367 * b^(-1.0661)` (the GR reference line is `0.7200 * b^(-1.0000)`). *Revision r1 (review F2):* the two prefactors multiply different powers of $b$, so they are not comparable. The comparison at a common $b$ is the printed ratio column, 1.094/1.073/1.059/1.051 at $b=14/18/22/26$. From the fit, at $b=20$: $0.9367\cdot20^{-1.0661}/(0.72/20)\approx1.068$.

## 3. Arithmetic on reported numbers: exterior stress tail I-1

```bash
cd research/track-b/B6-derived-vs-assumed && python3 -I tail_correction.py
```

Exit 0, under 0.1 s. Output in `raw_outputs/tail_correction.out.txt`. The script evaluates the closed-form term that `tb:404–408` adds to the midplane stress integral, using $C_1=2.018$ and $E_1=25.359$ (`AB:218`) and $L_r=(N_r-1)h$ from the grid definitions (`tb:244–247`, `tb:405`). It then subtracts that term from the reported $F_z$. This is **not** a new simulation. Small differences (≤ 1 in the 4th digit) from the code's own unprinted $F_{\rm raw}$ are possible, because $C_1$ and $E_1$ enter rounded.

Verbatim output (revision r1: the script now also prints the exact-monopole control requested in review finding F1):

```
TEST 3A (Lrho=64, h=0.25, Lr_eff=63.75)
   R    F_rep      tail      tail/F_rep   F_raw     F_rep/F_N  F_raw/F_N
    12   -0.22927   -0.00621     2.71%     -0.22306    0.6451     0.6277
    16   -0.21264   -0.00615     2.89%     -0.20649    1.0637     1.0330
    20   -0.13291   -0.00607     4.57%     -0.12684    1.0389     0.9914
    24   -0.08947   -0.00598     6.68%     -0.08349    1.0070     0.9398
    30   -0.05703   -0.00581    10.19%     -0.05122    1.0030     0.9008
    36   -0.03985   -0.00562    14.09%     -0.03423    1.0092     0.8670
    44   -0.02698   -0.00533    19.74%     -0.02165    1.0207     0.8192
Power-law fit R in [24,44]: reported |F| = 47.74 R^-1.9773 ; on-grid part only |F_raw| = 98.63 R^-2.2246 ; Newton 51.17 R^-2

TEST 3B (R = 30)
  Lrho=40 h=0.25 Lr_eff=39.75 | F/F_N reported 1.0254 | tail/F_N = +0.2338 | on-grid F_raw/F_N = 0.7916
  Lrho=52 h=0.25 Lr_eff=51.75 | F/F_N reported 1.0092 | tail/F_N = +0.1490 | on-grid F_raw/F_N = 0.8602
  Lrho=64 h=0.25 Lr_eff=63.75 | F/F_N reported 1.0030 | tail/F_N = +0.1022 | on-grid F_raw/F_N = 0.9008
  Lrho=52 h=0.16 Lr_eff=51.84 | F/F_N reported 1.0091 | tail/F_N = +0.1485 | on-grid F_raw/F_N = 0.8606

CONTROL (exact two-monopole sigma on z=0, same truncation Lr)
  full-plane monopole force / F_N at R=30: 0.999995  [(4 pi C/E)^2 = 0.999995]
   R    F_mono_grid   F_raw(obs)   F_raw/F_mono_grid   F_mono_grid/F_N
    12    -0.34916     -0.22306        0.6388             0.9825
    16    -0.19375     -0.20649        1.0658             0.9692
    20    -0.12186     -0.12684        1.0408             0.9525
    24    -0.08287     -0.08349        1.0076             0.9327
    30    -0.05105     -0.05122        1.0033             0.8978
    36    -0.03387     -0.03423        1.0107             0.8578
    44    -0.02111     -0.02165        1.0259             0.7985
Power-law fit R in [24,44]: exact-monopole truncated on-grid |F| = 108.27 R^-2.2548 ; observed on-grid R^-2.2246
TEST 3B control at R = 30:
  Lrho=40 h=0.25 | monopole on-grid/F_N = 0.7662 | observed on-grid/F_N = 0.7916 | obs/mono = 1.0332
  Lrho=52 h=0.25 | monopole on-grid/F_N = 0.8510 | observed on-grid/F_N = 0.8602 | obs/mono = 1.0108
  Lrho=64 h=0.25 | monopole on-grid/F_N = 0.8978 | observed on-grid/F_N = 0.9008 | obs/mono = 1.0033
  Lrho=52 h=0.16 | monopole on-grid/F_N = 0.8515 | observed on-grid/F_N = 0.8606 | obs/mono = 1.0107
```

Reading (revised in r1 after review finding F1; classification only):
- The on-grid part of the force is a truncated midplane integral over $\rho\le L_r$. It is not expected to equal $F_N$ by itself, **and it is not expected to scale as $R^{-2}$ either**: an exact $1/R^2$ force truncated at the same $L_r$ is not a power law.
- **Discriminating control.** For $\sigma=1-C/r_A-C/r_B$ exactly on $z=0$, the full-plane integral is $\texttt{tail}(R,L_r{=}0)=-4\pi C^2/R^2$ (ratio to $F_N$: 0.999995 = $(4\pi C/E)^2$), so the monopole on-grid baseline is $\texttt{tail}(R,0)-\texttt{tail}(R,L_r)$. It fits $R^{-2.2548}$ on $R\in[24,44]$, against the observed on-grid $R^{-2.2246}$. The observed/baseline ratio is 1.0076, 1.0033, 1.0107 at $R=24,30,36$ (1.0259 at $R=44$). At $R=12,16,20$ the ratio is 0.64, 1.07, 1.04; there the soliton cores ($R_{\rm rms}=4.38$ for this soliton, `raw_outputs/e7_radial.out.txt` TEST 1, row $\tilde E=25.359$) are close enough that the pure-monopole baseline is not expected to apply, so these rows are not a test of it. In TEST 3B at $R=30$ the ratio is 1.0332, 1.0108, 1.0033 for $L_\rho=40,52,64$, i.e. the reported $F/F_N-1$ (0.0254, 0.0092, 0.0030) is essentially the on-grid deviation from the monopole baseline, and it shrinks with box size.
- Conclusion: the on-grid computation is consistent, at about 1% for $R=24$–36, with a $1/R^2$ monopole-pair force inside the box. The inserted exterior term is a correct analytic **truncation correction** derived from the model's exterior monopole solution (`tb:403–408`). The previous reading (that the on-grid $R^{-2.225}$ undercuts the $1/R^2$ law) was wrong and is withdrawn.
- Remaining caveat: the reported $F_z$, like the Robin BCs (K1), assumes the monopole exterior form beyond the box. For $E_{\rm int}$ no such term is used (Green identity `tb:375`).
- This control was first written by the reviewer (their scratch script, not in this workspace). It was re-implemented independently here as the CONTROL section of `tail_correction.py`, and reproduces the reviewer's numbers.

## 4. Arithmetic: C2 initial dipole guess vs solved field (I-10)

```bash
python3 -I -c "
for r,s in [(14.12,1.0222),(24.12,1.0077),(38.12,1.0031),(46.12,1.0021)]:
    g=r**3/(r*r+16)**1.5
    print('r=%.2f guess/dipole=%.4f solved/dipole=%.4f solved/guess=%.4f'%(r,g,s,s/g))
"
```

Exit 0. Output:

```
r=14.12 guess/dipole=0.8907 solved/dipole=1.0222 solved/guess=1.1477
r=24.12 guess/dipole=0.9601 solved/dipole=1.0077 solved/guess=1.0496
r=38.12 guess/dipole=0.9837 solved/dipole=1.0031 solved/guess=1.0197
r=46.12 guess/dipole=0.9888 solved/dipole=1.0021 solved/guess=1.0134
```

The equatorial initial guess (`c2:242–243`, softened by $+16$ in $R^2$) is compared with the solved ratios printed at `c2:394–397` (`raw_outputs/c2.out.txt`). The solved field differs from the guess by 1.3–15%. So the SOR moved away from the inserted dipole. The final residual is not printed (OQ-4).

## 5. CSV generation

```bash
cd research/track-b/B6-derived-vs-assumed && python3 -I make_claims_csv.py
```

Exit 0; "wrote 35 rows". Validated with `csv.DictReader`: 35 rows, no DERIVED row with empty premises, no row with empty report or code reference.

*Revision r1 (review F5):* the generator now passes `lineterminator="\n"` to `csv.writer`, so a re-run reproduces the committed LF-terminated `CLAIMS_TABLE.csv` byte for byte (0 CRLF sequences after regeneration).

## 6. Revision r1 log

- Review F1: CONTROL section added to `tail_correction.py`; output re-recorded in `raw_outputs/tail_correction.out.txt` (`python3 -I tail_correction.py`, exit 0, under 0.1 s). The first part of the output (TEST 3A/3B arithmetic) is unchanged from r0.
- Review F2: prefactor comparison dropped (§2 above, AUDIT OQ-7).
- Review F3: C1-01 and AB-13 annotated "DERIVATION as stated in source; steps not independently re-derived in B6".
- Review F4: the APS abstract page for Friedberg–Lee–Sirlin (DOI 10.1103/PhysRevD.13.2739) was retrieved in this session. It confirms the title, the authors, *Phys. Rev. D* **13**, issue 10, start page 2739, and the publication date 15 May 1976. The end page was not shown and is not confirmed.
- The simulations were not re-run in r1. The sources are unchanged (hashes in §1 re-checked), and the reviewer reproduced all four raw outputs byte for byte.
