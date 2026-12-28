# Preregistration — C1N-04 Independent Cross-Provider Verification

**Task:** `t1228-9656a5` (Track C)  
**Date sealed:** 2026-12-28  
**Role:** Research author (independent cross-provider verification)  
**Status:** Sealed prior to creating any derivation script, comparison script, control script, or compiling/running `sim/c3_emergent_spin2.cpp`.

> **Post-seal amendment rule:** This file is hashed into `PREREG.sha256.txt` before any script is written or any numerical/symbolic run is executed. Any later amendment must be dated, appended with an explicit disclosure as post-seal, and re-hashed in `PREREG.sha256.txt`.

---

## 1. Research Question

Do the `C1N-04` claims-register entry (`publication/2026-12/CLAIMS_REGISTER.md:724`) and the three Section 5 sentences of `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md:71` that cite `C1N-04` hold as worded against the executable statements of `sim/c3_emergent_spin2.cpp` and the recorded outputs of `docs/Faza_C3_Weinberg_Witten_i_Emergentni_Spin2.md`?

The verification explicitly separates three distinct questions:
- **(a) General-data update-rule property:** Whether the unprojected penalised packet update rule preserves the constraint surface $\Delta_i E_{ij} = 0$ for general initial data satisfying $\Delta_i E_{ij} = 0$.
- **(b) Actual executed simulation property:** Whether the transverse-traceless (TT)-initialised wave-packet simulation that C3 actually executed (`TEST C3-2`, `sim/c3_emergent_spin2.cpp:173-253`) stayed on the constraint surface identically.
- **(c) Spectral property:** Whether the non-TT (longitudinal and trace) modes of the unprojected penalised operator are gapless, gapped, absent, or unstable (negative $\omega^2$) in the spectrum.

## 2. Premises and Definitions

- **P1 (`MODEL_ASSUMPTION`):** The executable C++ statements of `sim/c3_emergent_spin2.cpp` define C3's construction. Where code comments or printed annotations conflict with executable code, the executable code governs and every conflict is recorded explicitly.
- **P2 (`MODEL_ASSUMPTION`):** "Constraint surface" means $\Delta_i E_{ij} = 0$, where $E_{ij}$ is read as the conjugate momentum (time derivative $\dot h_{ij}$, stored as `ht` in `sim/c3_emergent_spin2.cpp:184-235`). We evaluate two readings of the constraint surface and its discrete divergence:
  - **Reading R1 (primary, finite-wavelength / discrete spatial divergence):** $\Delta_i E_{ij} = 0$ with nonzero wavevector along $z$ ($\tilde k_z = 2\sin(k_z/2) \neq 0$ in Fourier space, or non-constant discrete spatial profile $\Delta_z E_{zj}(n) := E_{zj}(n+1) - E_{zj}(n)$ on the interior lattice $n = 1,\dots,N-2$). Both continuous-time instantaneous evolution $\dot E = -D_{\text{pkt}} h$ and discrete Velocity-Verlet stepping with step $dt > 0$ are checked.
  - **Reading R2 (secondary, spatially uniform $k=0$ or stronger pointwise $E_{zj}=0$):** Notice that for a spatially uniform configuration ($k=0$), $\Delta_z E_{zj} = 0$ holds trivially even when $E_{zz} \neq 0$, whereas the stronger pointwise longitudinal-momentum vanishing $E_{zj} = 0$ (which implies $\Delta_z E_{zj} = 0$) fails even at $k=0$. If the source code supports any additional reading, it is recorded and verdicts are checked under each reading.
- **P3 (Read-only sources):** `sim/c3_emergent_spin2.cpp`, `docs/Faza_C3_Weinberg_Witten_i_Emergentni_Spin2.md`, `research/track-c/C1-novelty-matrix/NOVELTY_MATRIX.md`, `publication/2026-12/CLAIMS_REGISTER.md`, `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md`, `publication/2026-12/TECHNICAL_REPORT.md`, and `publication/2026-12/REFERENCES.md` are strictly read-only.
- **P4 (N3 scope):** Every result concerns C3's constructed cubic-lattice tensor-link operator with its imposed penalties ($\lambda_{\text{tr}}=4$, $\lambda_G=10$) only. Nothing is inferred about lattice models in general, explicitly gauge-constrained (Gu–Wen-type) models, physical viability, or the foundational Dynamic-Space Hypothesis.
- **P5 (No status promotion or draft edits):** This task changes no register status and edits no publication draft. Proposed minimal wording is recorded in `REPORT.md` and `verdicts.csv` only.

## 3. Verification Items (V1–V5)

### V1 — Exact-arithmetic 6×6 symbols along $z$ and §12.3 counterexample
- Using exact rational/integer arithmetic (`fractions.Fraction` in Python; single command together with V2), derive the exact $6\times 6$ dynamical matrix symbol for wavevector $\mathbf{k}=(0,0,k_z)$ ($\tilde k_z = 2\sin(k_z/2)$, parameterized exactly by $s = \tilde k_z^2$) in the orthonormal 6-basis $(h_{xx}, h_{yy}, h_{zz}, \sqrt{2}h_{xy}, \sqrt{2}h_{yz}, \sqrt{2}h_{zx})$ of `sim/c3_emergent_spin2.cpp:32-44`:
  1. The spectral operator $D_{\text{spec}}(0,0,k_z)$ from `build_lattice_dyn_matrix` (`:60-97`), with $\lambda_{\text{tr}} = 4$, $\lambda_G = 10$ (and symbolically in $\lambda_{\text{tr}}, \lambda_G, s$).
  2. The real-space packet operator $D_{\text{pkt}}(0,0,k_z)$ from `compute_acc` (`:202-224`), where `acc = -D_pkt * h` and `lap_z <-> -s`, with $\lambda_{\text{tr}} = 4$, $\lambda_G = 10$.
- Confirm or refute the `NOVELTY_MATRIX.md` §12.3 counterexample: $h = \mathrm{diag}(1,1,0)$, $E = 0$, checking exact stiffness $(D h)_{zz}$ (expected $+8$) and exact acceleration $(-D h)_{zz}$ (expected $-8$), plus the TT control $h = \mathrm{diag}(1,-1,0)$ (expected $0$).
- Record the exact entrywise difference $D_{\text{pkt}} - D_{\text{spec}}$ (factor-of-2 discrepancy on $yz$ and $zx$, agreement on $zz$).
- Commit output to `data/lab/c1n04_xverify-t1228-9656a5/symbol_exact.txt`.

### V2 — Exact constraint-surface preservation and TT-subspace invariance
- Executed in exact rational arithmetic by the same single command as V1; commit output to `data/lab/c1n04_xverify-t1228-9656a5/invariance.txt`.
- **(a) General initial data:** Decide exactly whether the unprojected packet update rule (`:202-236`) preserves $\Delta_i E_{ij} = 0$ for general initial data on $\Delta_i E_{ij} = 0$, under both Reading R1 (both Fourier mode $\tilde k_z \neq 0$ and an explicit finite-lattice non-constant profile $h_{xx}(n)=h_{yy}(n)=f(n)$, $E(0)=0$, evaluating exact rational Velocity-Verlet steps) and Reading R2 ($k=0$ spatially uniform profile vs. pointwise $E_{zj}=0$).
- **(b) TT subspace invariance:** Define $V_{\text{TT}} = \{(h, E) : h_{xx} + h_{yy} = 0,\; h_{zz} = h_{yz} = h_{zx} = 0,\; E_{xx} + E_{yy} = 0,\; E_{zz} = E_{yz} = E_{zx} = 0\}$ across all sites $n = 0,\dots,N-1$. Decide exactly whether C3's initial packet (`:187-199`) lies in $V_{\text{TT}}$, whether $V_{\text{TT}}$ is invariant under both $D_{\text{pkt}}$ (`:202-224`) and the Velocity-Verlet loop (`:228-235`) for arbitrary $N, dt$ and any TT profile, and whether $\Delta_i E_{ij} = 0$ and $\mathrm{Tr}\,h = 0$ remain identically zero for all steps $st \ge 0$.

### V3 — Unmodified historical compilation, execution, and leakage comparison
- Copy nothing into the repository; compile the unmodified `sim/c3_emergent_spin2.cpp` into `$LAB_SCRATCH` using its historical header flags (`g++ -O3 -std=c++17`, line 15; also record a cross-check build with `Makefile` flags `-O3 -std=c++17 -Wall -Wextra -Wno-unused-variable -Wno-unused-but-set-variable -Wno-unused-parameter` to confirm identical output).
- Execute the binary in `$LAB_SCRATCH`, capture stdout to `$LAB_SCRATCH`, compute its SHA-256, and record compiler version, exact command/flags, toolchain, and SHA-256 in `data/lab/c1n04_xverify-t1228-9656a5/historical_run_meta.txt`.
- Parse the `TEST C3-2` packet table from stdout and from `docs/Faza_C3_Weinberg_Witten_i_Emergentni_Spin2.md:149-156`.
- **V3 Comparison rule:** For each of the 4 wavevectors $k_0 a \in \{0.15, 0.40, 0.80, 1.20\}$ and each primary leakage field (`max|Tr h|`, `max|long|` — 8 primary cells):
  - `IDENTICAL`: both values parse cleanly, are numerically equal (`0.0 == 0.0`), and match in normalized scientific-notation mantissa and exponent (`0.0e+00` vs `$0.0\times 10^0$`).
  - `DIFFERS`: both parse cleanly, and either the numeric value or normalized mantissa/exponent differs.
  - `NOT-DETERMINED`: either value is missing or unparseable.
- Also record the secondary packet-table fields (`v_g(meas)`, `v_g(exact)`, `dv_g/c_g`) as diagnostic rows in `data/lab/c1n04_xverify-t1228-9656a5/comparison.csv`, comparing the stdout value rounded to the document's printed decimal places (5 decimal places) against the document's printed value.

### V4 — Spectral eigenvalues of non-TT modes, mode classification, BZ sign, and factor-of-2 mismatch
- Derive exact closed-form expressions (in $s = \tilde k^2$) for all 6 eigenvalues of $D_{\text{spec}}(0,0,k_z)$ and $D_{\text{pkt}}(0,0,k_z)$ with $\lambda_{\text{tr}} = 4$, $\lambda_G = 10$.
- Evaluate the exact formulas at C3's test wavevector $\mathbf{k} = (0.20, 0.10, 0.15)$ ($\tilde k^2 = 4[\sin^2(0.10) + \sin^2(0.05) + \sin^2(0.075)]$) and compare $\omega^2$ and $\omega^2/\tilde k^2$ with the C3 document mode table (`docs/Faza_C3_Weinberg_Witten_i_Emergentni_Spin2.md:123-130`, specifically $5.00000$, $6.16780$, $168.77$).
- Classify every non-TT mode (modes 2, 3, 4, 5) as **gapless** ($\lim_{s\to 0^+} \omega^2(s) = 0$), **gapped** ($\lim_{s\to 0^+} \omega^2(s) > 0$), or **absent**, and note any conflict with code print labels (`sim/c3_emergent_spin2.cpp:323`).
- Settle the sign of all 6 eigenvalues of the unprojected spectral symbol $D_{\text{spec}}(\mathbf{k})$ over the entire 3D cubic Brillouin zone $\mathbf{k} \in [-\pi, \pi]^3$ ($s \in [0, 12]$) AND over the 1D $z$-slice ($s \in [0, 4]$):
  - Primary: exact algebraic proof via $SO(3)$-equivariance of $D_{\text{spec}}(\tilde{\mathbf{k}})$ in $\tilde{\mathbf{k}}$ (verified explicitly by exact rational algebra) plus exact rational trace/determinant analysis of the $2\times 2$ non-TT block $B(s)$ — **certified** over the entire BZ.
  - Corroboration: exact-rational evaluation of $\det B(s)$ and $\mathrm{Tr}\,B(s)$ (and direct 3D $6\times 6$ characteristic-polynomial check at non-axial wavevectors) on a grid of exact rational $\tilde{\mathbf{k}}$ vectors spanning $s \in [0, 12]$, committed to `data/lab/c1n04_xverify-t1228-9656a5/bz_sign.csv` and explicitly labelled **non-certifying corroboration** of the **certified** algebraic proof.
- Restate and explain the exact factor-of-2 mismatch between `sim/c3_emergent_spin2.cpp:89-92` and `:220-221` on the $yz$ and $zx$ divergence-penalty entries.

### V5 — Sentence-level verdicts and proposed minimal wording
Four preregistered targets are adjudicated:
1. **Target `C1N-04-CELL`**: The Claim cell of row `C1N-04` in `publication/2026-12/CLAIMS_REGISTER.md:724`.
2. **Target `ART-S1`**: Sentence 1 of `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md:71`:
   > "A related difficulty appeared in a different family studied by the project [reg-unrev: C1N-04] [UNREVIEWED – not eligible for release text]."
3. **Target `ART-S2`**: Sentence 2 of `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md:71`:
   > "In a cubic lattice of tensor links, penalty terms intended to remove unwanted extra modes did not keep the simulated evolution on the required constraint surface, so those modes were not removed in that implementation [reg-unrev: C1N-04] [UNREVIEWED – not eligible for release text]."
4. **Target `ART-S3`**: Sentence 3 of `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md:71`:
   > "That too is a statement about one construction, not about lattices in general [reg-unrev: C1N-04] [UNREVIEWED – not eligible for release text]."

#### Verdict categories and first-applicable precedence order
For each target, apply the **first** applicable category in the strict order below:

1. **`NOT-CHECKED`**: An operational failure (timeout, missing file, failed build/run) prevented evaluation of a prerequisite item (V1–V4), or the target's core claim cannot be adjudicated from the inspected sources.
2. **`ERROR-FOUND`**: At least one substantive assertion in the target statement is false against the executable source (`sim/c3_emergent_spin2.cpp`) or verified historical output (`docs/Faza_C3_...md`) — for example, asserting that the *simulated evolution actually run* left the constraint surface when V2–V3 show it remained identically on the surface, or misstating the spectral status of the modes.
3. **`MISSING-PREMISE`**: No explicit assertion in the target statement is unconditionally false, but the statement omits a necessary qualifying premise (e.g., general initial data vs. C3's TT-initialised packet run; unprojected update rule vs. executed simulation; spectral presence of gapless longitudinal modes vs. dynamical departure from $\Delta_i E_{ij}=0$) whose omission makes the statement ambiguous or false under an admissible reading of C3.
4. **`CONFIRMED-WITH-CORRECTION`**: Every substantive assertion holds as stated without an omitted premise that flips truth value across C3's readings, yet a minor precision clarification is warranted (e.g., recording a code-comment discrepancy or the spectral/packet factor-of-2 mismatch) without reversing or qualifying the main claim.
5. **`CONFIRMED`**: Every substantive assertion holds accurately as worded against V1–V4 and the inspected sources, with no missing premise or wording correction required.

Whenever the verdict is not `CONFIRMED`, record minimal proposed replacement wording in `REPORT.md` and `verdicts.csv` (recorded only; **not** applied to any draft or register).

## 4. Discriminating Controls (Committed to `controls.csv`)

Three preregistered discriminating controls must all be detected (`PASS`):
- **Control C1 (Sign-flipped trace penalty):** Replace $\lambda_{\text{tr}} = +4$ with $\lambda_{\text{tr}} = -4$ in a copy of the exact V1 symbol. **Pass criterion:** the §12.3 counterexample $h = \mathrm{diag}(1,1,0)$ changes $zz$ stiffness from $+8$ to $-8$ and $zz$ acceleration from $-8$ to $+8$ (detected nonzero shift $\Delta = 16$).
- **Control C2 (Non-TT initial component in scratch-only packet run):** In a scratch-only copy of `sim/c3_emergent_spin2.cpp`, add a localized transverse-trace initial perturbation $h_{xx}(n) = h_{yy}(n) = \varepsilon \exp\bigl(-(n-z_0)^2/(2\sigma_w^2)\bigr)$ with $\varepsilon = 10^{-3}$ and $E(0)=0$ (which starts on $\Delta_i E_{ij} = 0$ and $\Delta_i h_{ij} = 0$, but outside $V_{\text{TT}}$), compile and run in `$LAB_SCRATCH`. **Pass criterion:** both `max|Tr h|` and `max|long|` (and discrete $|\Delta_z E_{zz}|$) exceed $10^{-6}$ (vs. $0.0$ in the unmodified TT run), proving the leakage diagnostic detects departure from the constraint surface and confirms dynamically that the unprojected update rule excites the longitudinal sector.
- **Control C3 (Corrupted V3 output):** Create a corrupted copy of the V3 stdout in `$LAB_SCRATCH` altering a single leakage field (`max|Tr h|` from `0.0e+00` to `1.0e-15`, plus a second test altering `max|long|` from `0.0e+00` to `1.0e-06`), and run the V3 comparator against `docs/Faza_C3_...md`. **Pass criterion:** the comparator flags the corrupted field as `DIFFERS` and exits with nonzero status on the corruption check.

## 5. Repository Checks and Failure Criteria

- Run `make verify`, `make replay-check`, and `make stage0-verify` on a clean scratch copy of the workspace (`$LAB_SCRATCH/repo_check/`). Record summary lines only (do not commit full logs or text naming a closed benchmark).
- Any edit outside `scope_paths` (excluding `$LAB_SCRATCH`), any edit to a frozen/historical/draft file, any unretrieved citation, any novelty claim, any generalization beyond C3's construction, or any timeout/failed check reported as a scientific verdict constitutes a task failure.
- Per-command timeout budget: 120 s (all exact scripts and C3 runs are expected to finish in $< 5$ s).
