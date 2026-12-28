# C1N-04 Independent Cross-Provider Verification Report

**Task:** `t1228-9656a5` (Track C)  
**Preregistration:** `research/track-c/C1N04-xverify-t1228-9656a5/PREREG.md`  
**Preregistration SHA-256 (sealed before any script or run):** `b82729e689d41232be5dacb205209bdf69df224abd9d795bef9493834f031b91` (`PREREG.sha256.txt`; verified unchanged, zero post-seal amendments).  
**Reproducibility script:** `bash sim/lab/c1n04_xverify-t1228-9656a5/reproduce.sh`

> **N3 Scope (`MODEL_ASSUMPTION`):** Every finding in this report concerns C3's implemented cubic-lattice symmetric-tensor construction (`sim/c3_emergent_spin2.cpp`) with its imposed penalties $\lambda_{\mathrm{tr}}=4, \lambda_G=10$ and recorded outputs (`docs/Faza_C3_Weinberg_Witten_i_Emergentni_Spin2.md`) only. Nothing here generalizes to discrete lattice models in general, to explicitly Gauss-law-projected (Gu–Wen-type) constructions, to physical viability, or to the foundational Dynamic-Space Hypothesis. No register status is promoted and no draft or historical file is edited.

---

## 1. Executive Summary and Per-Item Verdict Table (V1–V5)

**`DERIVATION` (from V1–V4; premises: `sim/c3_emergent_spin2.cpp:32–97, 173–253, 305–326`, `docs/Faza_C3_Weinberg_Witten_i_Emergentni_Spin2.md:123–156`, `PREREG.md` §§2–4):** Separating (a) the general-data property of C3's unprojected update rule, (b) the behavior of the TT-initialised wave-packet simulation C3 actually ran, and (c) the spectrum of the unprojected penalised operator resolves the ambiguity in `C1N-04` and identifies a concrete factual error in Sentence 2 of `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md:71`:

1. **(a) Update rule on general initial data (`DERIVATION`):** C3's unprojected penalised Velocity-Verlet update rule (`sim/c3_emergent_spin2.cpp:202–235`) does **not** preserve the constraint surface $\Delta_i E_{ij} = 0$ for general initial data on that surface. The `NOVELTY_MATRIX.md` §12.3 counterexample $h = \mathrm{diag}(1,1,0)$, $E=0$ is **confirmed** in exact rational arithmetic: $(D h)_{zz} = +8$ (stiffness) and $(-D h)_{zz} = -8$ (acceleration), independent of $s = \tilde k_z^2$. For any non-constant transverse-trace profile (Fourier $\tilde k_z \neq 0$ or real-space bump), step 1 generates strictly nonzero $E_{zz}$ and $\Delta_z E_{zz}$.
2. **(b) Executed simulation (`DERIVATION` + `NUMERICAL_OBSERVATION`):** The wave-packet simulation C3 actually ran (`TEST C3-2`, `:173–253`) **never left the constraint surface**. The transverse-traceless subspace $V_{\mathrm{TT}}$ is an exact invariant subspace of both $D_{\mathrm{pkt}}$ and Velocity-Verlet (exact zero $4\times 2$ coupling block in $\mathbb{Q}[s]$), and C3's initializer places all sites strictly inside $V_{\mathrm{TT}}$. Recompiling and running unmodified `sim/c3_emergent_spin2.cpp` in `$LAB_SCRATCH` reproduces all 8 printed leakage fields (`max|Tr h| = 0.0e+00`, `max|long| = 0.0e+00`) as `IDENTICAL` to `docs/Faza_C3_...md:149–156`. The run stayed on the surface by subspace invariance, not because the penalties enforced $\Delta_i E_{ij} = 0$.
3. **(c) Spectral status and 3D Brillouin-zone sign (`DERIVATION`):** In the spectrum of the unprojected penalised operator ($\lambda_{\mathrm{tr}}=4, \lambda_G=10$), the three longitudinal modes are **present as gapless propagating modes** ($\omega^2 = 5s$ doubly degenerate in `build_lattice_dyn_matrix` / $10s$ in `compute_acc`, and $\omega_4^2 = \frac{19}{3}s + O(s^2)$), while the fourth non-TT mode (trace-dominated mode 5) is **gapped** ($\omega_5^2 \to 3\lambda_{\mathrm{tr}} = 12$). Furthermore, an exact **certified** algebraic proof over the full 3D cubic Brillouin zone ($s = \tilde k^2 \in [0, 12]$) shows that $\det B(s) = s(76 - 10s)$ changes sign at $s = 38/5 = 7.6$, making $\omega_4^2(s) < 0$ (tachyonic) for all $38/5 < s \le 12$ (minimum $60 - 4\sqrt{258} \approx -4.2495$ at $(\pi,\pi,\pi)$), whereas on the 1D $z$-slice ($s \in [0, 4]$) all eigenvalues remain $\ge 0$.
4. **(d) V5 verdicts (`DERIVATION` under preregistered precedence):** `C1N-04-CELL` $\to$ **`MISSING-PREMISE`**; `ART-S1` $\to$ **`CONFIRMED-WITH-CORRECTION`**; `ART-S2` $\to$ **`ERROR-FOUND`**; `ART-S3` $\to$ **`CONFIRMED`**.

| Item | Result summary | Classification | Evidence file(s) |
|---|---|---|---|
| **V1** | Exact $6\times 6$ symbols $D_{\mathrm{spec}}(0,0,k_z)$ and $D_{\mathrm{pkt}}(0,0,k_z)$ derived in $\mathbb{Q}[s]$; §12.3 counterexample **CONFIRMED** ($+8$ stiffness, $-8$ acceleration); TT controls give $0$; factor-of-2 mismatch on $yz, zx$ confirmed | `DERIVATION` | `data/lab/c1n04_xverify-t1228-9656a5/symbol_exact.txt` |
| **V2** | **(a)** Unprojected update rule **NOT_PRESERVED** for general initial data on $\Delta_i E_{ij}=0$ (both Fourier $\tilde k_z \neq 0$ and real-space finite lattice); **(b)** $V_{\mathrm{TT}}$ **INVARIANT** identically under $D_{\mathrm{pkt}}$ and Velocity-Verlet | `DERIVATION` | `data/lab/c1n04_xverify-t1228-9656a5/invariance.txt` |
| **V3** | Unmodified `sim/c3_emergent_spin2.cpp` compiled/run in `$LAB_SCRATCH` (`g++ -O3 -std=c++17`); stdout SHA-256 `4e5fb21dc909da75c3b6b3bbe00a0960c2bf89f9adc4bca0a0ba8103b8c446a9`; **8/8** primary leakage fields **`IDENTICAL`** (`0.0e+00` vs `$0.0\times 10^0$`); 12/12 secondary fields `IDENTICAL` at 5-decimal doc precision | `NUMERICAL_OBSERVATION` | `data/lab/c1n04_xverify-t1228-9656a5/historical_run_meta.txt`, `comparison.csv` |
| **V4** | Exact non-TT eigenvalues reproduce C3 table (`5.00000`, `6.16780`, `168.77`); 3 **gapless** longitudinal modes, 1 **gapped** trace mode; **CERTIFIED** 3D BZ proof: positive on $0<s<38/5$ (incl. 1D $z$-slice $s\in[0,4]$), zero at $s=38/5$, **negative (tachyonic)** for $38/5 < s \le 12$ | `DERIVATION` + corroborating exact-rational grid | `data/lab/c1n04_xverify-t1228-9656a5/bz_sign.csv` |
| **Controls** | **4/4 PASS** (C1 sign-flip $\lambda_{\mathrm{tr}}=-4$; C2 non-TT packet leakage $\ge 4\times 10^{-5}$; C3A & C3B single-field V3 corruption detected as `DIFFERS`) | `DERIVATION` (C1) + `NUMERICAL_OBSERVATION` (C2, C3) | `data/lab/c1n04_xverify-t1228-9656a5/controls.csv` |
| **V5** | `C1N-04-CELL`: `MISSING-PREMISE` · `ART-S1`: `CONFIRMED-WITH-CORRECTION` · `ART-S2`: `ERROR-FOUND` · `ART-S3`: `CONFIRMED` | `DERIVATION` (rule application) | `data/lab/c1n04_xverify-t1228-9656a5/verdicts.csv` |

---

## 2. V1 — Exact-Arithmetic 6×6 Symbols Along $z$ and §12.3 Counterexample

**`DERIVATION` (premises: `sim/c3_emergent_spin2.cpp:32–50, 60–97, 202–224`; exact rational polynomial arithmetic via `python3 sim/lab/c1n04_xverify-t1228-9656a5/exact_v1_v2.py`; output `data/lab/c1n04_xverify-t1228-9656a5/symbol_exact.txt`; scope: C3's implemented cubic-lattice operators along $\mathbf{k}=(0,0,k_z)$ with $\lambda_{\mathrm{tr}}=4, \lambda_G=10, a=1, c_g=1$):**

In C3's orthonormal 6-basis $v = (h_{xx}, h_{yy}, h_{zz}, \sqrt{2}h_{xy}, \sqrt{2}h_{yz}, \sqrt{2}h_{zx})^\top$ (`:27–44`) with wavevector $\mathbf{k}=(0,0,k_z)$ and $s := \tilde k_z^2 = 4\sin^2(k_z/2) \in [0, 4]$, every $\sqrt{2}$ factor cancels identically in $\mathbb{Q}(\sqrt{2})[s]$, yielding exact integer-polynomial matrices:

### 2.1 Spectral operator $D_{\mathrm{spec}}(0,0,k_z)$ (`build_lattice_dyn_matrix`, `:60–97`)
$$
D_{\mathrm{spec}}(s) =
\begin{pmatrix}
4 & 4 - s & 4 & 0 & 0 & 0 \\
4 - s & 4 & 4 & 0 & 0 & 0 \\
4 & 4 & 4 + 10s & 0 & 0 & 0 \\
0 & 0 & 0 & s & 0 & 0 \\
0 & 0 & 0 & 0 & 5s & 0 \\
0 & 0 & 0 & 0 & 0 & 5s
\end{pmatrix}
\quad
\bigl(\text{general } \lambda_{\mathrm{tr}}, \lambda_G: \text{ replace } 4 \to \lambda_{\mathrm{tr}},\; 10s \to \lambda_G s,\; 5s \to \tfrac{1}{2}\lambda_G s\bigr).
$$

### 2.2 Real-space packet operator $D_{\mathrm{pkt}}(0,0,k_z)$ (`compute_acc`, `:202–224`)
Under the plane-wave map $\mathrm{lap}_z h(n) := h(n+1) - 2h(n) + h(n-1) \leftrightarrow -s\, h$ and `acc = -D_pkt * h` (`:214–222`):
$$
D_{\mathrm{pkt}}(s) =
\begin{pmatrix}
4 & 4 - s & 4 & 0 & 0 & 0 \\
4 - s & 4 & 4 & 0 & 0 & 0 \\
4 & 4 & 4 + 10s & 0 & 0 & 0 \\
0 & 0 & 0 & s & 0 & 0 \\
0 & 0 & 0 & 0 & 10s & 0 \\
0 & 0 & 0 & 0 & 0 & 10s
\end{pmatrix}.
$$

### 2.3 Exact entrywise difference $D_{\mathrm{pkt}} - D_{\mathrm{spec}}$ (factor-of-2 mismatch)
$$
\bigl(D_{\mathrm{pkt}} - D_{\mathrm{spec}}\bigr)(s) = \mathrm{diag}(0, 0, 0, 0, 5s, 5s).
$$
- On $h_{yz}$ and $h_{zx}$, `compute_acc` (`:220–221`) applies $+\lambda_G \mathrm{lap}_z$ (stiffness $\lambda_G s = 10s$), which is **exactly twice** `build_lattice_dyn_matrix` (`:89–92`), which applies $\frac{1}{2}\lambda_G(\tilde k_i (\tilde{\mathbf{k}}\cdot h)_j + \tilde k_j (\tilde{\mathbf{k}}\cdot h)_i) = \frac{1}{2}\lambda_G s = 5s$.
- On $h_{zz}$, both operators agree at $\lambda_{\mathrm{tr}} + \lambda_G s = 4 + 10s$, because $\frac{1}{2}(\tilde k_z^2 + \tilde k_z^2) = \tilde k_z^2$.
- **Origin of the mismatch (`DERIVATION`):** Varying $\frac{1}{2}\lambda_G \sum_m (\tilde k_n h_{nm})^2$ with respect to symmetric $h_{ij}$ produces $\frac{1}{2}\lambda_G(\tilde k_i (\tilde{\mathbf{k}}\cdot h)_j + \tilde k_j (\tilde{\mathbf{k}}\cdot h)_i)$, matching `build_lattice_dyn_matrix` (`:89–92`) and `docs/Faza_C3_...md:83`; `compute_acc` (`:220–221`) dropped the symmetrization factor $\frac{1}{2}$ on off-diagonal components $yz, zx$.

### 2.4 Confirmation of `NOVELTY_MATRIX.md` §12.3 counterexample
- For $h = \mathrm{diag}(1,1,0) \leftrightarrow v = (1,1,0,0,0,0)^\top$ and $E = 0$:
  $$
  D_{\mathrm{spec}}(s)\,v = D_{\mathrm{pkt}}(s)\,v = (8 - s,\; 8 - s,\; 8,\; 0,\; 0,\; 0)^\top, \qquad
  -D_{\mathrm{pkt}}(s)\,v = (-8 + s,\; -8 + s,\; -8,\; 0,\; 0,\; 0)^\top.
  $$
  Hence the $zz$ stiffness is **$+8$** and the $zz$ acceleration is **$-8$**, identically for all $s = \tilde k_z^2$, confirming `NOVELTY_MATRIX.md` §12.3.
- For the TT controls $v_+ = (1,-1,0,0,0,0)^\top$ and $v_\times = (0,0,0,1,0,0)^\top$:
  $$
  D_{\mathrm{pkt}}(s)\,v_+ = (s, -s, 0, 0, 0, 0)^\top, \qquad D_{\mathrm{pkt}}(s)\,v_\times = (0, 0, 0, s, 0, 0)^\top,
  $$
  both giving exact $zz$ acceleration $0$.

---

## 3. V2 — Exact Constraint-Surface Preservation and TT-Subspace Invariance

**`DERIVATION` (premises: `sim/c3_emergent_spin2.cpp:187–235`; exact rational arithmetic via `python3 sim/lab/c1n04_xverify-t1228-9656a5/exact_v1_v2.py`; output `data/lab/c1n04_xverify-t1228-9656a5/invariance.txt`; scope: C3's unprojected packet update rule and Velocity-Verlet integrator):**

### 3.1 Orthogonal block decomposition
Let $P$ have columns $b_0 = (1,-1,0,0,0,0)^\top$ ($\mathrm{TT}_+$), $b_1 = (0,0,0,1,0,0)^\top$ ($\mathrm{TT}_\times$), $b_2 = (1,1,0,0,0,0)^\top$ ($\mathrm{Tr}_\perp$), $b_3 = (0,0,1,0,0,0)^\top$ ($L_{zz}$), $b_4 = (0,0,0,0,1,0)^\top$ ($L_{yz}$), $b_5 = (0,0,0,0,0,1)^\top$ ($L_{zx}$). Then in exact $\mathbb{Q}[s]$:
$$
P^\top D_{\mathrm{pkt}}(s)\, P =
\begin{pmatrix}
2s & 0 & 0 & 0 & 0 & 0 \\
0 & s & 0 & 0 & 0 & 0 \\
0 & 0 & 16 - 2s & 8 & 0 & 0 \\
0 & 0 & 8 & 4 + 10s & 0 & 0 \\
0 & 0 & 0 & 0 & 10s & 0 \\
0 & 0 & 0 & 0 & 0 & 10s
\end{pmatrix}.
$$
- All 8 coupling entries between $V_{\mathrm{TT}} = \mathrm{span}\{b_0, b_1\}$ and $V_{\mathrm{TT}}^\perp = \mathrm{span}\{b_2, b_3, b_4, b_5\}$ vanish identically in $\mathbb{Q}[s]$ (and likewise for $P^\top D_{\mathrm{spec}} P$).
- Inside $V_{\mathrm{TT}}^\perp$, the coupling $(P^\top D_{\mathrm{pkt}} P)_{\mathrm{Tr}_\perp, L_{zz}} = 2\lambda_{\mathrm{tr}} = 8 \neq 0$ directly mixes the transverse trace $\mathrm{Tr}_\perp$ into the longitudinal $zz$ sector.

### 3.2 V2(a): General initial data on $\Delta_i E_{ij} = 0$ — **NOT PRESERVED**
- **Reading R1 (Fourier mode $\tilde k_z \neq 0$):** Take $s = 1$ ($\tilde k_z = 1$, $k_z = \pi/3$), $h^{(0)} = \mathrm{diag}(1,1,0)$, $E^{(0)} = 0$ (so $\tilde k_i h^{(0)}_{ij} = 0$ and $\tilde k_i E^{(0)}_{ij} = 0$), and historical step $dt = 1/20 = 0.05$. Instantaneously $\frac{d}{dt}(\tilde k_z E_{zz})|_{t=0} = -8 \neq 0$. After one exact Velocity-Verlet step:
  $$
  h^{(1)}_{zz} = -\frac{1}{100} = -1.0000\times 10^{-2}, \qquad
  E^{(1)}_{zz} = -\frac{1579}{4000} = -3.9475\times 10^{-1}, \qquad
  \tilde k_z E^{(1)}_{zz} = -\frac{1579}{4000} \neq 0.
  $$
- **Reading R1 (Real-space finite lattice, `compute_acc` + Velocity-Verlet `:202–235` verbatim):** On $N=12$ with $dt = 1/20$, $E^{(0)} = 0$, and localized non-constant transverse-trace bump $h_{xx}(5)=h_{yy}(5)=1$, $h_{xx}(6)=h_{yy}(6)=\frac{1}{2}$ (all other entries $0$), the discrete divergence $\Delta_z E_{zz}(n) := E_{zz}(n+1) - E_{zz}(n)$ is identically $0$ at $t=0$, and after 1 step reaches
  $$
  \Delta_z E^{(1)}_{zz}(4) = -\frac{3131}{8000} \approx -0.391375, \qquad
  \Delta_z E^{(1)}_{zz}(5) = +\frac{1561}{8000} \approx +0.195125, \qquad
  \Delta_z E^{(1)}_{zz}(6) = +\frac{1579}{8000} \approx +0.197375,
  $$
  leaving $\Delta_i E_{ij} = 0$ immediately on step 1.
- **Reading R2 (Spatially uniform $h = \mathrm{diag}(1,1,0)$, $E^{(0)} = 0$):** On a periodic lattice ($k_z = 0$), $E^{(1)}_{zz} = -397/1000 \neq 0$ (violating pointwise $E_{zj}=0$), while $\Delta_z E^{(1)}_{zz} = 0$ trivially only because $k_z = 0$. On C3's fixed-boundary lattice (`n=0` and `n=N-1` frozen in `:229–234`), even a spatially uniform interior profile produces nonzero boundary-interface divergence $\Delta_z E^{(1)}_{zz}(0) = -789/2000 \neq 0$.

### 3.3 V2(b): TT subspace spanned by C3's initial packet — **EXACTLY INVARIANT**
Define $V_{\mathrm{TT}} := \{(h, E) : h_{xx}+h_{yy}=0,\; h_{zz}=h_{yz}=h_{zx}=0,\; E_{xx}+E_{yy}=0,\; E_{zz}=E_{yz}=E_{zx}=0 \;\forall n \in \{0,\dots,N-1\}\}$.
1. **Initialization (`:187–199`):** C3 sets `h[n][0] = +c_p/sqrt(2)`, `h[n][1] = -c_p/sqrt(2)`, `h[n][3] = 0.5*s_p`, `h[n][2]=h[n][4]=h[n][5]=0` (and identically for `ht`) for **all** $n = 0,\dots,N-1$, including the frozen boundary sites. In IEEE-754 arithmetic, unary negation flips only the sign bit, so `h[n][0] + h[n][1] == 0.0` and `ht[n][0] + ht[n][1] == 0.0` bitwise.
2. **Induction (`:214–222, 229–235`):** Whenever $(h^{(k)}, E^{(k)}) \in V_{\mathrm{TT}}$, at every interior site $n = 1,\dots,N-2$: `tr = 0`, `lap(1) = -lap(0)`, `lap(2) = lap(4) = lap(5) = 0`, so `acc[n][0] = +lap(0)`, `acc[n][1] = -acc[n][0]`, `acc[n][2] = acc[n][4] = acc[n][5] = 0`, and `acc[n][3] = +lap(3)`. Thus $(h^{(k+1)}, E^{(k+1)}) \in V_{\mathrm{TT}}$, keeping $\mathrm{Tr}\,h \equiv 0$, $h_{\mathrm{long}} \equiv 0$, and $\Delta_i E_{ij} \equiv 0$ for all steps $k \ge 0$.
3. **Exact rational verification:** Verified over 20 exact Velocity-Verlet steps on an arbitrary non-trivial rational TT profile ($N=16$, $dt=1/20$): all trace, longitudinal, and $\Delta_z E_{zj}$ residuals equal exact `0` at every step while the TT sector evolves nontrivially (`invariance.txt`).

---

## 4. V3 — Unmodified Historical Compilation, Execution, and Leakage Comparison

**`NUMERICAL_OBSERVATION` (command: `python3 sim/lab/c1n04_xverify-t1228-9656a5/v3_historical_compare.py`; outputs: `historical_run_meta.txt`, `comparison.csv`; scope: unmodified `sim/c3_emergent_spin2.cpp` compiled and run in `$LAB_SCRATCH`):**

- **Source SHA-256 (`sim/c3_emergent_spin2.cpp`):** `d369d476f2cc3eb310c11cb37ae14a258ce3e211e3c967480aaf079d0c28402e` (unmodified).
- **Toolchain:** Apple clang version 21.0.0 (`clang-2100.3.34.2`, arm64-apple-darwin25.6.0); Python 3.14.8.
- **Historical flags (`sim/c3_emergent_spin2.cpp:15`):** `g++ -O3 -std=c++17` (exit 0).
- **Output SHA-256 (3354 bytes):** `4e5fb21dc909da75c3b6b3bbe00a0960c2bf89f9adc4bca0a0ba8103b8c446a9`.
- **Makefile-flags cross-check:** Compiling with `Makefile` flags (`-O3 -std=c++17 -Wall -Wextra -Wno-unused-variable -Wno-unused-but-set-variable -Wno-unused-parameter`) produced the identical SHA-256 (`byte_identical = True`).

| $k_0 a$ | `max|Tr h|` stdout | `max|Tr h|` C3 doc (`:152–155`) | Primary verdict | `max|long|` stdout | `max|long|` C3 doc (`:152–155`) | Primary verdict | Secondary (`v_g`, `dv_g/c_g`) at 5-dec doc precision |
|---:|---|---|---|---:|---|---|---|
| 0.15 | `0.0e+00` | `$0.0\times 10^0$` | **`IDENTICAL`** | `0.0e+00` | `$0.0\times 10^0$` | **`IDENTICAL`** | `IDENTICAL` (3/3) |
| 0.40 | `0.0e+00` | `$0.0\times 10^0$` | **`IDENTICAL`** | `0.0e+00` | `$0.0\times 10^0$` | **`IDENTICAL`** | `IDENTICAL` (3/3) |
| 0.80 | `0.0e+00` | `$0.0\times 10^0$` | **`IDENTICAL`** | `0.0e+00` | `$0.0\times 10^0$` | **`IDENTICAL`** | `IDENTICAL` (3/3) |
| 1.20 | `0.0e+00` | `$0.0\times 10^0$` | **`IDENTICAL`** | `0.0e+00` | `$0.0\times 10^0$` | **`IDENTICAL`** | `IDENTICAL` (3/3) |

All **8/8 primary leakage fields** are `IDENTICAL` (`0.0e+00`), and all **12/12 secondary kinematic fields** match the document's 5-decimal rounding (`comparison.csv`).

---

## 5. V4 — Exact Non-TT Eigenvalues, Mode Classification, and Certified 3D BZ Sign

**`DERIVATION` (premises: `sim/c3_emergent_spin2.cpp:60–97, 202–224`; script `python3 sim/lab/c1n04_xverify-t1228-9656a5/v4_spectral_bz.py`; output `bz_sign.csv`; scope: C3's unprojected penalised operators with $\lambda_{\mathrm{tr}}=4, \lambda_G=10$):**

### 5.1 Exact eigenvalues along $z$ (and comparison with C3's mode table)
From the orthogonal decomposition of $D_{\mathrm{spec}}(0,0,k_z)$ with $s = \tilde k^2$, normalizing $u_1 = (1,1,0)/\sqrt{2}$ and $u_2 = (0,0,1)$, the coupled non-TT $2\times 2$ block is
$$
B(s) = \begin{pmatrix} 2\lambda_{\mathrm{tr}} - s & \sqrt{2}\,\lambda_{\mathrm{tr}} \\ \sqrt{2}\,\lambda_{\mathrm{tr}} & \lambda_{\mathrm{tr}} + \lambda_G s \end{pmatrix}
= \begin{pmatrix} 8 - s & 4\sqrt{2} \\ 4\sqrt{2} & 4 + 10s \end{pmatrix},
$$
with exact trace and determinant:
$$
\mathrm{Tr}\, B(s) = 3\lambda_{\mathrm{tr}} + (\lambda_G - 1)s = 12 + 9s, \qquad
\det B(s) = s\bigl[\lambda_{\mathrm{tr}}(2\lambda_G - 1) - \lambda_G s\bigr] = s(76 - 10s).
$$
All 6 eigenvalues of $D_{\mathrm{spec}}(0,0,k_z)$ (with packet differences noted) are therefore exact closed-form functions of $s$:

| Modes | Sector | Exact $\omega^2(s)$ in $D_{\mathrm{spec}}$ | Exact $\omega^2(s)$ in $D_{\mathrm{pkt}}$ | Small-$s$ IR expansion | Spectral status | At C3 test point ($s \approx 0.07231636$) vs. C3 doc (`:125–130`) |
|---|---|---|---|---|---|---|
| 0, 1 | TT ($+, \times$) | $s$ | $s$ | $s$ | **Gapless** (spin-2 TT) | $\omega^2/\tilde k^2 = 1.00000$ (doc: `1.00000`) |
| 2, 3 | Vector longitudinal ($yz, zx$) | $\frac{1}{2}\lambda_G s = 5s$ | $\lambda_G s = 10s$ (2× mismatch) | $5s$ (pkt: $10s$) | **Gapless** (present) | $\omega^2/\tilde k^2 = 5.00000$ (doc: `5.00000`) |
| 4 | Scalar longitudinal / trace-mixed | $\frac{12 + 9s - \sqrt{144 - 88s + 121s^2}}{2}$ | identical to $D_{\mathrm{spec}}$ | $\frac{19}{3}s - \frac{235}{108}s^2 + O(s^3)$ | **Gapless** (present; **tachyonic** in 3D for $s > 38/5$) | $\omega^2 = 0.446033$, $\omega^2/\tilde k^2 = 6.16780$ (doc: `0.446033`, `6.16780`) |
| 5 | Trace-dominated conformal | $\frac{12 + 9s + \sqrt{144 - 88s + 121s^2}}{2}$ | identical to $D_{\mathrm{spec}}$ | $12 + \frac{8}{3}s + O(s^2)$ | **Gapped** ($\omega^2(0)=12$; present) | $\omega^2 = 12.204814$, $\omega^2/\tilde k^2 = 168.77$ (doc: `12.20481`, `168.77`) |

Notice why C3's document (`:129`) reports $\omega_4^2/\tilde k^2 = 6.16780$ rather than the exact $s \to 0$ slope $19/3 \approx 6.33333$: at $s \approx 0.07231636$, the finite-$s$ curvature term $-\frac{235}{108}s \approx -0.1573$ (plus $O(s^2)$) shifts $6.33333$ down to $6.16780$. Under the unprojected penalised operator, **zero** non-TT modes are absent: **3 longitudinal modes are gapless** and **1 trace-dominated mode is gapped**.

### 5.2 Certified algebraic proof of eigenvalue signs over the 3D cubic Brillouin zone
**`DERIVATION` (`CERTIFIED` over the full 3D cubic BZ $[-\pi,\pi]^3$):**
1. **$SO(3)$-equivariance in $\tilde{\mathbf{k}}$:** Every term of `build_lattice_dyn_matrix` (`:64–92`) is constructed solely from $SO(3)$-invariant tensors ($\epsilon_{iab}\epsilon_{jcd}$, $\delta_{ij}$) and the 3-vector $\tilde{\mathbf{k}} = (2\sin\frac{k_x}{2}, 2\sin\frac{k_y}{2}, 2\sin\frac{k_z}{2}) \in [-2,2]^3$. For any $R \in SO(3)$, rotating $h \mapsto R h R^\top$ induces an orthogonal similarity transformation $Q(R) \in O(6)$ in the orthonormal 6-basis satisfying $D_{\mathrm{spec}}(R\tilde{\mathbf{k}}) = Q(R)\,D_{\mathrm{spec}}(\tilde{\mathbf{k}})\,Q(R)^\top$. Choosing $R$ with $R\tilde{\mathbf{k}} = (0,0,|\tilde{\mathbf{k}}|)$ proves that the characteristic polynomial of $D_{\mathrm{spec}}(\tilde{\mathbf{k}})$ over the **entire** 3D cubic BZ depends **only** on $s = |\tilde{\mathbf{k}}|^2 \in [0, 12]$:
   $$
   \det\bigl(\mu I_6 - D_{\mathrm{spec}}(\tilde{\mathbf{k}})\bigr) = (\mu - s)^2 (\mu - 5s)^2 \bigl(\mu^2 - (12 + 9s)\mu + s(76 - 10s)\bigr).
   $$
2. **Exact sign classification over $s \in [0, 12]$:**
   - Modes 0, 1 ($\omega^2 = s$) and modes 2, 3 ($\omega^2 = 5s$) are strictly positive for all $s > 0$ and $0$ at $s=0$.
   - Since $\mathrm{Tr}\,B(s) = 12 + 9s > 0$ for all $s \ge 0$, the larger root $\omega_5^2(s) > 0$ everywhere on $[0, 12]$ (minimum $12$ at $s=0$), and the sign of $\omega_4^2(s)$ equals the sign of $\det B(s) = s(76 - 10s)$:
     - **$s = 0$ ($\Gamma$):** 5 zero modes and 1 gapped mode $\omega_5^2 = 12$.
     - **$0 < s < \frac{38}{5} = 7.6$:** $\det B(s) > 0 \implies$ **all 6 eigenvalues are strictly positive**. This includes the entire 1D $z$-slice ($s \in [0, 4]$), where the packet operator $D_{\mathrm{pkt}}$ also has all eigenvalues $> 0$ for $k_z \neq 0$.
     - **$s = \frac{38}{5} = 7.6$:** $\det B(38/5) = 0 \implies \omega_4^2 = 0$ (an exact non-TT zero-mode surface inside the 3D BZ, attained e.g. at $\tilde{\mathbf{k}} = (2, 9/5, 3/5)$).
     - **$\frac{38}{5} < s \le 12$:** $\det B(s) < 0 \implies \omega_4^2(s) < 0$ (**strictly negative / tachyonic non-TT instability** in the unprojected 3D spectral operator). This region includes the 2D zone corner $M=(\pi,\pi,0)$ ($s=8$, $\det B(8) = -32$, $\omega_4^2 \approx -0.3792$) and reaches its minimum at the 3D corner $R=(\pi,\pi,\pi)$ ($s=12$, $\det B(12) = -528$, $\omega_4^2(12) = 60 - 4\sqrt{258} \approx -4.249514$).
   - **Positivity threshold for general $(\lambda_{\mathrm{tr}}, \lambda_G)$:** Positivity of all eigenvalues on $s \in (0, 12]$ requires $\lambda_{\mathrm{tr}}(2\lambda_G - 1) > 12\lambda_G$, i.e. $\lambda_{\mathrm{tr}} > \frac{120}{19} \approx 6.3158$ at $\lambda_G = 10$ (strictly stronger than the projected transverse-trace condition $\lambda_{\mathrm{tr}} > 6$ noted in `NOVELTY_MATRIX.md` §12.3).
3. **Non-certifying exact-rational 3D corroboration (`bz_sign.csv`):** Direct exact Faddeev–LeVerrier computation of $\det(\mu I_6 - D_{\mathrm{spec}}(\tilde{\mathbf{k}}))$ in $\mathbb{Q}(\sqrt{2})$ at 17 exact rational 3D vectors $\tilde{\mathbf{k}} \in [0,2]^3$ spanning $s \in [0, 12]$ (including non-axial points, the exact threshold $(2, 9/5, 3/5)$, $M=(2,2,0)$, and $R=(2,2,2)$) matches the $SO(3)$-equivariant polynomial identically on all 17/17 points.

---

## 6. Recorded Conflicts Between Code Comments / Printouts and Executable Code

Per `PREREG.md` P1 (`MODEL_ASSUMPTION`), executable statements govern and every conflict in `sim/c3_emergent_spin2.cpp` is recorded:

| # | Locator | Comment / printout text | Executable-code truth (verified in V1–V4) |
|---|---|---|---|
| **CC-1** | `:171, 203–212` vs. `:89–92, 220–221` | Claims `TEST C3-2` uses `"exact lattice dynamics D = -G^(1) + lam_tr P_tr + lam_G P_long"` matching `build_lattice_dyn_matrix` | `compute_acc` applies $\lambda_G s = 10s$ on $yz, zx$ (`:220–221`), **twice** `build_lattice_dyn_matrix`'s $\frac{1}{2}\lambda_G s = 5s$ (`:89–92`); $zz$ agrees at $10s$ |
| **CC-2** | `:323` vs. `:60–97` | Prints `(heavy/gapped non-TT mode)` for all four modes $i = 2, 3, 4, 5$ | Modes 2, 3 ($5s$) and mode 4 ($\frac{19}{3}s + O(s^2)$) are **gapless**; only mode 5 ($12 + \frac{8}{3}s + O(s^2)$) is gapped. (`docs/Faza_C3_...md:127–130` corrects this in prose.) |
| **CC-3** | `:178` vs. `:202–224` | Claims `"max eigenvalue on lattice is max(4*lam_G, 3*lam_tr) = 40 => omega_max = sqrt(40) ~ 6.32"` | Exact max eigenvalue of `compute_acc` on $s \in [0, 4]$ is $\omega_5^2(4) = 24 + 12\sqrt{3} \approx 44.7846 > 40$ ($\omega_{\max} \approx 6.6921$; $dt = 0.05 < 2/\omega_{\max} \approx 0.2989$ remains stable) |
| **CC-4** | `:5–6, 172` vs. `:60–97, 187–235` | Claims stabilization `"into EXACTLY TWO massless helicity +/-2 (+ and x) spin-2 modes"` and `"Zero leakage into trace / longitudinal sectors (< 1e-15)"` | Unprojected spectrum still has 3 gapless longitudinal modes (and tachyonic $\omega_4^2 < 0$ for $s > 38/5$ in 3D); zero leakage in `TEST C3-2` arises from exact $V_{\mathrm{TT}}$ invariance for TT initial data, not constraint enforcement |

---

## 7. Discriminating Controls (C1–C3)

**`DERIVATION` (C1) + `NUMERICAL_OBSERVATION` (C2, C3; command: `python3 sim/lab/c1n04_xverify-t1228-9656a5/run_controls.py`; output: `data/lab/c1n04_xverify-t1228-9656a5/controls.csv`):**

| Control | Perturbation | Baseline | Perturbed result | Criterion | Status |
|---|---|---|---|---|---|
| **C1** | Flip $\lambda_{\mathrm{tr}}: +4 \to -4$ in exact V1 symbol | stiffness $=+8$, acc $=-8$ | stiffness $=-8$, acc $=+8$ | $+8 \to -8$, $-8 \to +8$ | **`PASS`** |
| **C2** | Scratch-only copy of C3 packet run with $\varepsilon = 10^{-3}$ localized transverse-trace bump ($E(0)=0$) | `max|Tr h|=0`, `max|long|=0`, `max|dEzz|=0` | min over 4 $k_0$: `max|Tr h|=1.5e-03`, `max|long|=5.1e-04`, `max|dEzz|=4.0e-05` | all three $> 10^{-6}$ | **`PASS`** |
| **C3A** | Corrupt V3 stdout copy: one `max|Tr h|` $0.0\text{e+00} \to 1.0\text{e-15}$ | exit 0, `DIFFERS=0` | exit 1, `PRIMARY_IDENTICAL=False DIFFERS=1` | exit 1 and `DIFFERS=1` | **`PASS`** |
| **C3B** | Corrupt V3 stdout copy: one `max|long|` $0.0\text{e+00} \to 1.0\text{e-06}$ | exit 0, `DIFFERS=0` | exit 1, `PRIMARY_IDENTICAL=False DIFFERS=1` | exit 1 and `DIFFERS=1` | **`PASS`** |

Control C2 directly confirms dynamically in the real-time C++ Velocity-Verlet code that starting on $\Delta_i E_{ij} = 0$ with a small non-TT transverse-trace component immediately excites nonzero $|h_{zz}|$ (`max|long| >= 5.1e-4`) and nonzero $|\Delta_z E_{zz}|$ (`>= 4.0e-5`), proving that the leakage diagnostic detects departure from the surface when it occurs.

---

## 8. V5 — Sentence-Level Verdicts and Proposed Minimal Wording

Applying `PREREG.md` §3's strict first-applicable precedence order (`NOT-CHECKED` $\succ$ `ERROR-FOUND` $\succ$ `MISSING-PREMISE` $\succ$ `CONFIRMED-WITH-CORRECTION` $\succ$ `CONFIRMED`) (`DERIVATION`; committed in `data/lab/c1n04_xverify-t1228-9656a5/verdicts.csv`):

### 8.1 Target `C1N-04-CELL` (`publication/2026-12/CLAIMS_REGISTER.md:724`)
- **Verdict:** **`MISSING-PREMISE`** (rule 3).
- **Basis:** The `NOVELTY_MATRIX` rule-output restatement (`UNRESOLVED (rule gap, I3)`, withdrawal of `I2`, construction-dependence of projected vs. unprojected removal, bare stencil `REFORMULATED`-type, penalties `IMPOSED`) accurately transcribes `NOVELTY_MATRIX.md:379, 409–416, 460, 471`. Its core mathematical negative-result sentence—*"for C3's implemented unprojected, penalised velocity-Verlet dynamics, the penalties do not keep the evolution on the constraint surface $\Delta_i E_{ij}=0$, so they do not remove the longitudinal modes"*—is **true** under the general-initial-data reading (V1, V2(a), Control C2), and unlike `ART-S2` it does not say "simulated evolution". However, it **omits three qualifying premises** whose omission makes the cell false or misleading if read as describing C3's actual packet run: (i) the failure to preserve $\Delta_i E_{ij}=0$ holds for **general initial data** on the surface, whereas C3's actual TT-initialised packet simulation (`TEST C3-2`) stayed identically on the surface (`0.0e+00`, V2(b), V3) by exact $V_{\mathrm{TT}}$ subspace invariance; (ii) spectrally, the three longitudinal modes are **gapless** propagating modes in the unprojected operator (with one turning tachyonic for $\tilde k^2 > 38/5$ in 3D), while the trace-dominated mode is **gapped** ($\omega^2 \to 12$) (V4); and (iii) the packet code's $yz$/$zx$ divergence-penalty stiffness is twice the spectral matrix's (V1).
- **Proposed minimal wording (recorded only; not applied):**
  > Replace the Negative result sentence with: "**Negative result (scoped):** for C3's implemented unprojected, penalised velocity-Verlet update rule (`sim/c3_emergent_spin2.cpp:202–235`), the penalties do not preserve the constraint surface $\Delta_i E_{ij} = 0$ for general initial data on that surface (e.g. $h = \mathrm{diag}(f(z),f(z),0)$, $E=0$ with non-constant $f$ excites $E_{zz}$ and $\Delta_z E_{zz} \neq 0$ on step 1). In the spectrum of the unprojected penalised operator, three longitudinal modes remain present as gapless propagating modes (and one becomes tachyonic for $\tilde k^2 > 38/5$ in the 3D Brillouin zone), while the trace-dominated mode is gapped ($\omega^2 \to 12$). By contrast, the TT-initialised 1D $z$-packet simulation C3 actually executed (`TEST C3-2`) stayed identically on $\mathrm{Tr}\,h = 0$, $h_{\mathrm{long}} = 0$, and $\Delta_i E_{ij} = 0$ because the TT subspace is an exact invariant subspace of the linear packet operator, not because the penalties enforced the constraint; in addition, the packet code's $yz$/$zx$ divergence-penalty stiffness is twice that of the spectral matrix."

### 8.2 Target `ART-S1` (`publication/2026-12/POPULAR_SCIENCE_ARTICLE.md:71`, sentence 1)
- **Original text:** *"A related difficulty appeared in a different family studied by the project [reg-unrev: C1N-04] [UNREVIEWED – not eligible for release text]."*
- **Verdict:** **`CONFIRMED-WITH-CORRECTION`** (rule 4).
- **Basis:** C3 belongs to a different admissible family (discrete regular local lattice Hamiltonians vs. M-FLS continuous fields, `MODEL_ASSUMPTIONS_AND_NEUTRALITY.md` §5), and it did encounter a spin-2-related difficulty (removing unwanted longitudinal modes without an explicit gauge constraint, V1–V4). Saying "in one candidate construction from a different family" and naming the mode-removal difficulty tightens sentence-level N3 precision without reversing the statement's truth value.
- **Proposed minimal wording (recorded only; not applied):**
  > "A related difficulty—removing unwanted extra modes without imposing an explicit gauge constraint—appeared in one candidate construction from a different family studied by the project [reg-unrev: C1N-04] [UNREVIEWED – not eligible for release text]."

### 8.3 Target `ART-S2` (`publication/2026-12/POPULAR_SCIENCE_ARTICLE.md:71`, sentence 2)
- **Original text:** *"In a cubic lattice of tensor links, penalty terms intended to remove unwanted extra modes did not keep the simulated evolution on the required constraint surface, so those modes were not removed in that implementation [reg-unrev: C1N-04] [UNREVIEWED – not eligible for release text]."*
- **Verdict:** **`ERROR-FOUND`** (rule 2).
- **Basis:** Asserting that the penalties *"did not keep the simulated evolution on the required constraint surface"* is **false** for the simulation C3 actually ran (`TEST C3-2`, `sim/c3_emergent_spin2.cpp:173–253`): by V2(b) and V3 (`8/8` primary leakage fields `IDENTICAL` at `0.0e+00`), C3's TT-initialised wave-packet simulation stayed identically on $\mathrm{Tr}\,h = 0$, $h_{\mathrm{long}} = 0$, and $\Delta_i E_{ij} = 0$ at every time step because $V_{\mathrm{TT}}$ is an exact invariant subspace. The article sentence conflates a proven property of the **unprojected update rule on general initial data** (V1, V2(a), Control C2) with what happened in the **executed simulation**. In addition, *"so those modes were not removed"* obscures the spectral status established in V4: three longitudinal modes remain **gapless** in the unprojected operator's spectrum (and one turns tachyonic for $\tilde k^2 > 38/5$ in 3D), whereas the trace-dominated mode is **gapped** ($\omega^2 \to 12$), and in the executed packet run non-TT modes were unexcited solely because of the TT initial condition.
- **Proposed minimal wording (recorded only; not applied):**
  > "In a cubic lattice of tensor links with imposed penalty terms, the unprojected update rule does not preserve the required constraint surface $\Delta_i E_{ij} = 0$ for general initial data, and three unwanted longitudinal modes remain present as gapless modes in the unprojected operator's spectrum (while the fourth, trace-dominated mode is gapped); the wave-packet simulation actually run stayed on the surface only because it was initialized inside an exact invariant transverse-traceless subspace [reg-unrev: C1N-04] [UNREVIEWED – not eligible for release text]."

### 8.4 Target `ART-S3` (`publication/2026-12/POPULAR_SCIENCE_ARTICLE.md:71`, sentence 3)
- **Original text:** *"That too is a statement about one construction, not about lattices in general [reg-unrev: C1N-04] [UNREVIEWED – not eligible for release text]."*
- **Verdict:** **`CONFIRMED`** (rule 5).
- **Basis:** Accurately states the N3 scope of C1N-04 (`CLAIMS_REGISTER.md:724` Scope cell; `MODEL_ASSUMPTIONS_AND_NEUTRALITY.md` N2–N3). Holds as worded once its referent (`ART-S2`) is corrected; no wording change to `ART-S3` is required.

*Note (non-binding observation outside the four preregistered targets):* `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md:109` (§9) also contains a brief backward pointer (*"the unreviewed tensor-link lattice result of Section 5 [reg-unrev: C1N-04]"*); it makes no dynamical assertion of its own and remains accurate once Section 5's sentence `ART-S2` is corrected.

---

## 9. Model-Assumptions Register — C3 Cubic Tensor-Link Lattice (`sim/c3_emergent_spin2.cpp`)

**`MODEL_ASSUMPTION`** (neutrality standard §3 register for the model assessed here; roles from §2.1):

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | 3D cubic lattice with 6 real symmetric tensor degrees of freedom $h_{ij}(\mathbf{n})$ and conjugate momenta $E_{ij} = \dot h_{ij}$ per site (physical lattice premise, N2) | `IMPOSED` | `docs/Faza_C3_...md:46,78`; `sim/c3_emergent_spin2.cpp:27–30` |
| Mathematical model | Quadratic discrete linearized 3D Einstein stiffness $-G^{(1)}(\tilde{\mathbf{k}})$ plus trace penalty $\lambda_{\mathrm{tr}}(\mathrm{Tr}\,h)^2$ ($\lambda_{\mathrm{tr}}=4$) and longitudinal divergence penalty $\lambda_G |\Delta_j h_{ij}|^2$ ($\lambda_G=10$); **no** explicit Gauss-law projection in the packet dynamics | `IMPOSED` / `INHERITED` (linearized GR stencil) | `sim/c3_emergent_spin2.cpp:60–97, 202–224`; `docs/Faza_C3_...md:78–84` |
| Discretization | Physical nearest-neighbour spatial lattice ($a=1$); 1D $z$-slice ($N=400$) and Velocity-Verlet time step $dt=0.05$ to $T=180$ in `TEST C3-2`; Jacobi $6\times 6$ eigensolver in `TEST C3-1` | `IMPOSED` (spatial lattice) + `COMPUTATIONAL` ($N=400$, 1D reduction, $dt=0.05$, Jacobi solver) | `sim/c3_emergent_spin2.cpp:100–145, 175–235` |
| Regulator / cutoff | Lattice spacing $a=1$ sets UV Brillouin zone $[-\pi,\pi]^3$ ($\tilde k^2 \in [0, 12]$) | `IMPOSED` (physical UV scale) | `sim/c3_emergent_spin2.cpp:55` |
| Boundary conditions | Fixed initial values at $n=0$ and $n=N-1$ (interior sites $n=1,\dots,N-2$ updated) in `TEST C3-2`; periodic Fourier modes in `TEST C3-1` | `COMPUTATIONAL` | `sim/c3_emergent_spin2.cpp:214, 229–234` |
| Other numerical choices | IEEE-754 double precision; exact TT Gaussian wave-packet initialization with $z_0=80$, $\sigma_w=18$, $k_0 \in \{0.15, 0.40, 0.80, 1.20\}$; factor-of-2 discrepancy in packet $yz, zx$ penalty | `COMPUTATIONAL` | `sim/c3_emergent_spin2.cpp:179–199, 220–221` |
| Excitation ladder X0–X5 | X0: linear plane-wave / 1D TT Gaussian packet ansatz · X1: ESTABLISHED (2 massless TT modes in linearized spectrum) · X2–X5: NOT APPLICABLE (linearized free spin-2 wave model; no localized matter soliton) | mixed / `NOT APPLICABLE` | `sim/c3_emergent_spin2.cpp:173–253` |
| Geometric facets | dimensionality (3+1): `IMPOSED` · topology ($\mathbb{Z}^3$ / 1D slice): `IMPOSED` · adjacency (cubic nearest-neighbour): `IMPOSED` · coordinates/background: `IMPOSED` · effective IR isotropy & UV cubic dispersion of TT modes: `DERIVED` (conditional on constructed operator and TT restriction) · non-TT 3D BZ tachyonic instability ($s>38/5$): `DERIVED` | mixed | V1–V4; `docs/Faza_C3_...md:46–49` |
| Result type | Independent exact-arithmetic and execution verification of a conditional linear lattice construction (negative result on unprojected constraint preservation and 3D BZ non-TT positivity; positive confirmation of TT-subspace invariance in the executed run) | `DERIVATION` + `NUMERICAL_OBSERVATION` | V1–V5 |
| Scope sentence (N3) | "This result holds for C3's implemented cubic-lattice tensor-link operator (`sim/c3_emergent_spin2.cpp`) with $\lambda_{\mathrm{tr}}=4, \lambda_G=10$ and unprojected Velocity-Verlet dynamics only; it says nothing about lattice models in general, explicitly gauge-constrained models, physical viability, or the foundational hypothesis." | `MODEL_ASSUMPTION` | `PREREG.md` P4 |

---

## 10. Repository Checks, Limitations, and Open Questions

### 10.1 Mandatory repository checks (clean scratch copy of workspace)
**`NUMERICAL_OBSERVATION` (run on a clean scratch copy in `$LAB_SCRATCH/repo_check/`, removed afterward; toolchain Apple clang 21.0.0, Python 3.14.8; summary lines only):**
- `make verify` (exit 0): `SUMMARY: 30 passed, 0 failed`
- `make replay-check` (exit 0): `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`; `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed`; `[PASS] --self-test-fail exited with status 1 on single-field boundary corruption (1/82 failed) as required.`
- `make stage0-verify` (exit 0): `VERIFIED OK` at both optimization levels (`python3` and `python3 -O`); both corruption negative controls passed.

### 10.2 Limitations and Open Questions
- **`OPEN_QUESTION` (git metadata):** This workspace is a sanitized snapshot without `.git` metadata, so exact-head commit SHA recording and re-running on the integration head commit remain integration obligations.
- **`OPEN_QUESTION` (other compilers/architectures):** V3 was compiled and run with Apple clang 21.0.0 (`arm64-apple-darwin25.6.0`). Exact bit-for-bit stdout reproducibility under GCC/x86_64 was not tested, though the `0.0e+00` leakage identity follows algebraically from IEEE-754 sign-bit negation and exact $V_{\mathrm{TT}}$ invariance (V2(b)).
- **`OPEN_QUESTION` (non-linear / explicitly projected lattice constructions):** Whether an explicitly Gauss-law-projected or nonlinear lattice tensor model removes longitudinal modes while maintaining positivity over the full 3D Brillouin zone (and addressing species-speed bounds) is outside C3's implemented code and is not assessed here.
- **`OPEN_QUESTION` (draft and register updates):** Applying any proposed wording to `publication/2026-12/CLAIMS_REGISTER.md` or `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md`, or promoting `C1N-04`'s register status, is outside this task's scope and governed by owner/register rules.
