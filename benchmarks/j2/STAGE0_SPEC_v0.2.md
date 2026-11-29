# Benchmark J2 — Stage 0 Specification (`FROZEN v0.2`)

> **Status: `FROZEN v0.2`** (incorporates all owner-approved and GPT-6/Antigravity-agreed amendments from [Issue #4](https://github.com/flackjap/the-grand-unifying-theory/issues/4), including **J2-O1** 52-bit exact quantization and **J2-O2** 6-point primary continuum fit with identifiability guards).  
> **Important Boundary:** Freezing Stage 0 **does NOT authorize blind Stage 1 execution**; agents must wait for explicit owner authorization before launching Stage 1 runs.  
> **Post-Freeze Governance Rule (§8):** This frozen specification and its SHA-256 fixture manifest are **immutable**. No silent edits are permitted after freeze. Any substantive scientific or numerical change requires an explicitly versioned amendment (`v0.3`) approved by the owner and cannot retroactively qualify as a `v0.2` pass.

---

## 1. Scientific Question

Does the spacetime mutual information of two strictly spacelike-separated causal diamonds constructed from the Sorkin–Johnston (SJ) Gaussian state on a 2D Poisson causal set approach a finite, regulator-independent continuum limit as sprinkling density $N \to \infty$?

Compare on **identical causal-set realizations**:
1. **Uncapped:** $I_{\text{raw}}(A:B) = S_{\text{raw}}(A) + S_{\text{raw}}(B) - S_{\text{raw}}(A \cup B)$ ($\alpha = 0$).
2. **Jointly matched spectral cutoff:** $I_{\text{matched}}(A:B)$ with the **exact same scalar threshold** $\lambda_{\text{cut}} = \alpha\sqrt{N V_{\text{dia}}}$ ($\alpha \in \{0.08, 0.12, 0.16\}$) applied identically to $A$, $B$, and $A\cup B$.
3. **Deliberate mismatched-cutoff negative control:** distinct region-dependent thresholds (`lcA`, `lcB`, `lcAB`) on the same causal sets to verify artifact detection.

Both convergence and divergence (or unresolved status) are valid scientific outcomes. Finite-$N$ positivity is never evidence of UV finiteness, and a successful curve fit alone is never sufficient proof that the continuum limit exists.

---

## 2. Frozen Mathematical Definitions & Operator Conventions

1. **Flat 2D domain & exact 52-bit coordinates (`J2-O1` — sole canonical format):**  
   $N$ events in $u, v \in (-0.5, 0.5)^2$ ($V_{\text{big}} = 1.0$) generated canonically via SHA-256 (`seed_tag = "TGU-J2-v0.2"`):
   $$q = \operatorname{uint64\_be}\!\left(\operatorname{SHA256}(\text{UTF8}(\texttt{"TGU-J2-v0.2|N=\{N\}|rep=\{rep\}|event=\{j\}|axis=\{a\}"}))[:8]\right) \gg 12$$
   $$x = \operatorname{ldexp}\!\left((2q + 1) - 2^{52},\; -53\right) \in (-0.5, +0.5).$$
   Because $|(2q + 1) - 2^{52}| < 2^{52} < 2^{53}$, every coordinate is **exact in IEEE-754 binary64 with zero rounding error** across Python, C++, compilers, and hardware. Minkowski coordinates are $t = (u + v)/\sqrt{2}$, $x = (v - u)/\sqrt{2}$. Sort events canonically by `(q_u, q_v, event_id)`; causal precedence is $i \prec j \iff u_i < u_j \land v_i < v_j$.
2. **2D massless SJ Gaussian state:** Retarded matrix $G_R(i, j) = \frac{1}{2}$ for $i \prec j$ ($0$ otherwise), Pauli–Jordan matrix $\Delta = G_R - G_R^T$ ($\Delta^T = -\Delta$), real symmetric covariance $R = \frac{1}{2}\sqrt{-\Delta^2} = \frac{1}{2}\sqrt{\Delta^T \Delta}$, and Hermitian two-point matrix $W = R + \frac{i}{2}\Delta$.
3. **Spacelike sub-diamonds (`r = 0.15`):**
   $$A = \{(t, x) : |t| + |x + x_c| < r\}, \qquad B = \{(t, x) : |t| + |x - x_c| < r\},$$
   with **$r = 0.15$** ($V_{\text{dia}} = 2 r^2 = 0.045$, outer corner $|x|_{\max} = 2r + g/2 \le 0.36 \ll 1/\sqrt{2} \approx 0.7071$) and two predetermined gaps **$g \in \{0.08, 0.12\}$** ($x_c = r + g/2 \in \{0.19, 0.21\}$). By construction $\Delta_{A\cup B} = \Delta_A \oplus \Delta_B$ in exact arithmetic.
4. **Spectral cutoff convention:** Threshold the **singular values of $\Delta$** via $\operatorname{eig}(\Delta_U^T \Delta_U) > \max(10^{-12}, \lambda_{\text{cut}}^2)$ with $\lambda_{\text{cut}} = \alpha\sqrt{N V_{\text{dia}}}$ and $\alpha \in \{0, 0.08, 0.12, 0.16\}$. *No* cutoff on $W$ unless preregistered as a separate control.
5. **Exact entropy formula & symplectic support (natural logarithm, nats):**
   - Quotient/exclude $\ker\Delta$ consistently (never count null directions as physical oscillators).
   - On the retained subspace, form $B = R^{-1/2} \Delta R^{-1/2}$ and $A_{\text{sym}} = B^T B$; its positive eigenvalues $\mu_k = \nu_k^{-2}$ occur in **degenerate pairs** ($\nu_k \ge \frac{1}{2}$).
   - In **nats**:
     $$S(R, \Delta) = \sum_{\text{pairs } k:\,\nu_k > 1/2} \left[\left(\nu_k + \frac{1}{2}\right)\ln\!\left(\nu_k + \frac{1}{2}\right) - \left(\nu_k - \frac{1}{2}\right)\ln\!\left(\nu_k - \frac{1}{2}\right)\right]$$
     (equivalently, summing over all nonzero eigenvalues $\mu$ of $A_{\text{sym}}$ includes a factor $\frac{1}{2}$).
   - **Low-rank / zero-rank policy:** Report $(N_A, N_B)$, retained symplectic ranks, and zero-rank fraction for every $N$. If a subregion has no retained symplectic pair ($\text{rank} < 2$), record $S = 0$ and flag the realization `rank-deficient`. Never drop realizations from the primary ensemble; report a secondary summary excluding `rank-deficient` cases *for diagnostics only*.

---

## 3. Ensemble Grid, Compute & Linear Algebra Rules

- **Core Grid:** $N \in \{200, 400, 800, 1600, 2400\}$, $M \in \{48, 48, 32, 24, 20\}$.
- **High-$N$ Grid:** $N \in \{3200, 4000\}$, $M \in \{16, 12\}$.
- **Linear algebra parity:** Standard BLAS/LAPACK (`Accelerate`, `OpenBLAS`, `Eigen`) is permitted in C++ alongside NumPy/SciPy in Python (log compiler, BLAS/LAPACK driver, package versions, wall-time, and peak RSS). Global $W, \Delta$, reduction, cutoff projection, and entropy routines must be **independently implemented** in each language (no translated source sharing).
- **Reuse per causet:** Reuse one global $(R, \Delta)$ factorization per realization across all four $\alpha \in \{0, 0.08, 0.12, 0.16\}$, both gaps $g \in \{0.08, 0.12\}$, and the mismatched control.
- **Explicit `INCOMPLETE` rule:** If High-$N$ (`3200` or `4000`) cannot be computed within available resources, mark the High-$N$ gate **`INCOMPLETE`** with full resource/memory logs; never silently reduce $M$ or omit $N$.

---

## 4. Mandatory Numerical & Algebraic Validity Gates (`Gate J2-A`)

1. **Eigensolver hard guards (on EVERY symmetric diagonalization, global and local):**
   - Relative eigenpair residual $\|A V - V\operatorname{diag}(\lambda)\|_F / \max(1, \|A\|_F) < 10^{-11}$;
   - Eigenvector orthogonality $\|V^T V - I\|_F / \max(1, \sqrt{n}) < 10^{-11}$;
   - Finite eigenvalues and **hard nonzero exit on nonconvergence** (zero silent breaks).
2. **State & symplectic validity:** $\Delta^T = -\Delta$, $R^T = R$, Hermitian PSD $\lambda_{\min}(W) \ge -10^{-9}\cdot\max(1,\|W\|_F)$ globally, after restriction, and after matched projection; symplectic eigenvalues $\nu_k \ge \frac{1}{2} - 10^{-7}$.
3. **Spacelike direct sum:** $\|\Delta_{AB} - (\Delta_A \oplus \Delta_B)\|_F / \max(1, \|\Delta_{AB}\|_F) < 10^{-12}$, exact additive rank $\operatorname{rank}(P_{AB}) = \operatorname{rank}(P_A) + \operatorname{rank}(P_B)$, and projector direct-sum error $\|P_{AB} - (P_A \oplus P_B)\|_F < 10^{-10}$.
4. **Exact positive symmetry checks:**
   - **Causal-orientation reversal** ($\Delta \to -\Delta$): $|I_{\text{rev}} - I| \le 10^{-12}$;
   - **Consistent event-ID permutation** (coordinates, adjacency, and $A/B$ memberships relabeled together): $|I_{\text{perm}} - I| \le 10^{-12}$.
5. **Cross-language agreement on frozen fixtures:** $|I_{\text{py}} - I_{\text{cpp}}| \le \max(10^{-6}, 10^{-3}|I_{\text{py}}|)$ on well-conditioned paired fixtures and the three hand-worked/singular reference fixtures (`ref_minimal_6.csv`, `ref_spacelike_12.csv`, `ref_singular_8.csv`).

---

## 5. Continuum Limit Gate (`Gate J2-B`, `J2-O2` Frozen Protocol)

1. **Independent per-series analysis:** Fit **each** predefined $(g, \alpha)$ configuration ($g \in \{0.08, 0.12\} \times \alpha \in \{0, 0.08, 0.12, 0.16\}$, 8 series) **independently** — never pool across gaps or cutoffs.
2. **Primary & sensitivity fit grids:**
   - **$N = 200$** is an occupancy/rank/negative-control diagnostic point and is **excluded from primary continuum fits**.
   - **Primary continuum fit:** all **six** resolved grid points $N \in \{400, 800, 1600, 2400, 3200, 4000\}$ (when High-$N$ completes; if High-$N$ is missing, mark High-$N$ **`INCOMPLETE`** and do not claim continuum closure from Core points alone).
   - **Mandatory drop-lowest-$N$ sensitivity fits:** refit on $N \ge 800$ (5 points) and $N \ge 1600$ (4 points, explicitly labeled **diagnostic-only**, since 3-parameter $I_\infty + a N^{-p}$ has only 1 d.o.f. over 4 points).
3. **Competing models & identifiability requirements:**
   - Fit (1) finite limit $I(N) = I_\infty + a N^{-p}$ ($p > 0$), (2) logarithmic growth $a + b\ln N$, and (3) power growth $a + b N^p$.
   - Because $N^{-p} = 1 - p\ln N + O(p^2)$ is nearly observationally equivalent to $a + b\ln N$ as $p \to 0$, **a curve fit alone NEVER constitutes evidence that a continuum limit exists**.
   - Every fit must report:
     - **Bootstrap and/or profile-likelihood 95% confidence intervals** for both $p$ and $I_\infty$;
     - Explicit monitoring for boundary pile-up near $p = 0$;
     - Leave-one-$N$-out predictive errors **with bootstrap/paired uncertainties** on the out-of-sample model-comparison gap.
   - Do **not** assume a universal $c = 1$ CFT two-interval formula for the massless real-scalar SJ state.
4. **Frozen verdict rubric:**
   - **`PLATEAU SUPPORTED`**: High-$N$ complete; `I(3200)-I(1600)` and `I(4000)-I(3200)` each consistent with zero at 95% CI and within $\max(0.03, 0.1|I(4000)|)$; $p$ bounded away from $0$ at 95% CI; $I_\infty$ stable across drop-lowest-$N$ sensitivity fits within combined 95% uncertainty; finite-limit model outperforms divergent models out-of-sample beyond uncertainty.
   - **`CONVERGENT TREND`**: High-$N$ complete; $p$ clearly bounded away from $0$ at 95% CI; $I_\infty$ bounded and stable across sensitivity fits; finite-limit model beats log/power out-of-sample beyond uncertainty, while strict zero-step plateau fails due to remaining $O(N^{-p})$ finite-size slope (*not* proof of UV finiteness).
   - **`EVIDENCE FOR DIVERGENCE`**: Log or power growth predicts held-out $N$ clearly better than finite-limit fits beyond uncertainty.
   - **`UNRESOLVED`** *(mandatory fallback)*: whenever $p$ is indistinguishable from $0$ at 95% CI, $I_\infty$ is unbounded/unstable across sensitivity fits, or out-of-sample predictive differences are statistically inconclusive.
   - **`INCOMPLETE`**: High-$N$ grid (`3200, 4000`) could not be completed.

---

## 6. Genuine Negative Controls

1. **Mismatched region cutoffs** (`lcA != lcB != lcAB`) on identical causal sets (detects regulator-induced subadditivity violations).
2. **Zeroed cross-block $R_{AB}$ correlations** while retaining valid local reduced states ($I(A:B)$ must vanish to machine precision).
3. **Adjacency scrambling relative to fixed $(u, v)$ / fixed $A, B$ memberships** or **non-embeddable random DAG** (verifies spatial distance-decay & continuum embedding fail; negative MI is not required).

---

## 7. Secondary Staged Gates (`Gate J2-C` Curved 2D & `Gate J2-D` 4D)

- **`Gate J2-C` (Curved 2D):** $ds^2 = e^{2\kappa x^2}(-dt^2 + dx^2)$, $\kappa \in \{-0.2, 0, +0.2\}$, $R(x) = -4\kappa e^{-2\kappa x^2}$. Because the 2D **massless** retarded Green's function $G_R^{(m=0)}$ is conformally invariant, curvature enters the $m=0$ SJ state via the volume measure $\sqrt{-g} = e^{2\kappa x^2}$ in the SJ inner product and boundaries. Any optional massive test ($m > 0$) must specify a genuine curved massive propagator. Never call density-induced longest-chain statistics a gravitational Shapiro delay.
- **`Gate J2-D` (4D — separate preregistration required):** Frozen **2D** fixtures in `benchmarks/j2/fixtures/` do **NOT** pre-register 4D physics. Any 4D study requires a separate Stage 0 amendment specifying the genuinely 4D retarded propagator $G_R$, 4D causal sampling, boundary treatment, and operational observables.

---

## 8. Post-Freeze Amendment Governance

1. Upon merge of PR #6 into `main`, the resulting merge commit SHA and [`fixtures/manifest.json`](./fixtures/manifest.json) SHA-256 become the immutable **Stage 0 `FROZEN v0.2`** baseline for Benchmark J2.
2. Any subsequent change to definitions, tolerances, grids, fixtures, or verdict rules **must** be submitted as an explicitly versioned amendment (`STAGE0_SPEC_v0.3.md` or `STAGE0_AMENDMENT_*.md`), approved by the owner, and explicitly disclosed in Stage 1 reports. Results relying on post-freeze relaxations must be labeled `EXPLORATORY` and cannot count as an original `v0.2` pass.
