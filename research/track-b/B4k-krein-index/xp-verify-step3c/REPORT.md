# Independent verification of B4k step 3c

**DERIVATION (scope and conclusion).** For the two finite exported pairs, the signs and inherited inertia force the stated simple positive roots. The frozen output misses a positive real root at A. This check makes no inference about continuum dynamics, other angular sectors, nonlinear stability or the foundational hypothesis.

**Methodology.** The question, conditions and ordered scoring rule are in PROTOCOL.md. A shell temporary-file failure initially produced only a list of pins. I replaced that incomplete file and hashed the complete protocol before any evaluation (SHA-256 eb3e631890c07be74c5946ae4e0d017192556a1e14881e7c4fbca839fa35c0a2). The final run checked the protocol and all seven pins before and after evaluation. The checks establish unchanged content. The pre-evaluation timing is an author statement that cannot be independently dated from this snapshot. References below are local. The proof uses finite dimensional algebra directly, with no external index theorem or novelty claim.

## W1 — DERIVATION from the pinned premises

Compare REPORT.md §§2.1–2.3 and REPORT_STEP2.md §5 in the parent directory. Assume (F) finite dimension $n=3N$ over the complex numbers, (S) real symmetric $K$ and real skew $G$. Set
$$Q(z)=z^2I+zG+K,\qquad A=\begin{pmatrix}0&I\\-K&-G\end{pmatrix}.$$
For $z\ne0$, eliminating the lower left block of $zI-A$ with the first block row gives determinant $z^n\det(zI+G+K/z)=\det Q(z)$. Polynomial equality extends to zero. Transposition takes $Q(z)$ to $Q(-z)$, so opposite roots have equal algebraic multiplicity. Reality supplies conjugates.

**T and T0.** For $E=K\oplus I$, $EA$ has rows of blocks $(0,K),(-K,-G)$, hence $A^*E=-EA$. Decompose into generalized root spaces. Indeed the relatively prime powers of the distinct linear factors of the characteristic polynomial give complementary projections by polynomial Bézout and annihilation by the characteristic polynomial (from the adjugate identity). On each summand the shifted operator is nilpotent, triangular in a basis adapted to its successive kernels, so the dimension equals the algebraic multiplicity.

For roots $s,t$ with $s+\bar t\ne0$, move $(A-sI)^{2n}$ across the energy pairing. It kills the first space and its transferred operator $(-A-\bar s I)^{2n}$ maps the second onto itself by the finite geometric inverse of a scalar plus nilpotent. Thus the spaces are orthogonal. The radical of $E$ is $\ker K\oplus0=\ker A$, so each nonzero group paired by $s\mapsto-\bar s$ is nondegenerate. Negative dimensions add on orthogonal blocks, since diagonalizing each form gives a negative coordinate space and any larger space intersects its nonnegative complement.

For $\Re s>0$ each half of its paired block is totally isotropic. The cross pairing must be invertible by nondegeneracy. In dual bases, sums and differences give equal positive and negative dimensions. Hence the negative contribution equals the dimension on the right alone. This counts $k_r$ on the **positive** real axis plus $2k_c$ for first-quadrant roots and their conjugates, all algebraically counted. The negative real partner is already included in the paired block. On the imaginary axis conjugation preserves energy signs, giving twice $k_i^-$, the sum of negative dimensions on full upper imaginary generalized spaces.

For T additionally assume (Ker) $\ker K=\mathbb C\Phi$ with real nonzero generator. Since $\Phi^TG\Phi=0$ and the range of symmetric $K$ is orthogonal to its kernel with complementary dimension, solve $Kx=-G\Phi$ over the reals. Then $(x,\Phi)$ maps to $(\Phi,0)$. A further predecessor requires $Ky=-\Phi-Gx$, impossible under (C) $S=\Phi^T(\Phi+Gx)\ne0$, unchanged by adding a multiple of $\Phi$ to $x$. There is only one chain since the kernel is one dimensional. Its first vector is radical and the second has energy $x^TKx+\Phi^T\Phi=S$. Subtracting this block gives
$$k_r+2k_c+2k_i^-=n_-(K)-[S<0].$$
For T0 nonsingular $K$ removes the zero space entirely and the right side is $n_-(K)$. Only T0 applies to the rounded pairs.

**B1.** Assume also (D) no $K$ coupling between V and UW, and (Gp) only skew same-site UV couplings in $G$. For $J=\mathrm{diag}(I,-I,I)$ in UVW order, $JK=KJ$ and $JG=-GJ$. Thus $JQ$ is symmetric for real arguments. Its determinant has the sign of the product of its real eigenvalues, so
$$\operatorname{sgn}\det Q=(-1)^{N+n_-(JQ)}$$
only at nonsingular points, with sign zero otherwise. A rectangular or nonsymmetric UW block needs only its transposed WU partner.

**B2.** For real $\mu$, $Q(i\mu)$ is Hermitian. Conjugation by $\mathrm{diag}(I,iI,I)$ leaves $K-\mu^2 I$ fixed and gives matching real UV and VU entries $-\mu G_{U_iV_i}$, preserving inertia. Inertia is locally constant away from singularities because positive and negative definite restrictions persist under perturbations smaller than their minimum absolute unit energies. Thus different endpoint counts force a zero. At a simple zero branch, a differentiable normalized eigenvector exists locally by solving the complementary invertible block for its transverse components and the scalar eigenvalue equation (derivative in the eigenvalue is $-1$ in this basis). Differentiating and left multiplying by $X^*$ cancels vector derivatives. Substituting the null equation yields for $\mu\ne0$
$$\nu'=\frac{X^*(-2\mu I+iG)X}{X^*X}
=-\frac{\mu^2 X^*X+X^*KX}{\mu X^*X}.$$
Negative energy at positive frequency therefore lowers the negative count by one at a simple crossing, with direction reversed at negative frequency. Net change alone cannot count canceling crossings.

**B3 and location.** NUMERICAL_OBSERVATION — the inherited premise from step3b/results.csv lines 4 and 2 is also checked directly in W2. Each rounded $K$ is nonsingular with one negative direction. DERIVATION — T0 then forces $k_r=1$, $k_c=k_i^-=0$ by nonnegative integrality. The unique positive root is simple. The determinant starts negative at zero and is monic of degree $6N$. Continuity and uniqueness make it negative before the root and positive after. Thus $(-,+)$ strictly brackets it, $(-,-)$ puts it above, $(+,+)$ below, and $(+,-)$ contradicts the premises.

## W2 — CONDITIONAL_CONSTRUCTION and NUMERICAL_OBSERVATION

Run from the repository root on macOS with Accelerate and LAB_SCRATCH set.

    sh sim/lab/b4k/xp_verify_step3c/run.sh

This command produces every numerical comparison below and writes regenerated signs.csv and exports under LAB_SCRATCH/xp3c. Compare all fields except elapsed seconds. The independent control runs first. For $K=\mathrm{diag}(-3,1,4)$ and $G_{12}=-G_{21}=2$ the determinant expands to $(z^2-1)(z^2+3)(z^2+4)$. At $-3/2,-1/2,1/2,3/2$ the enclosures contained the exact values with signs $+,-,-,+$. Directly negating the V row (omitting the odd parity correction) reversed all four and was rejected. Reversing all of G would simply transpose Q.

**NUMERICAL_OBSERVATION (revision control).** Before the exports, 12 three-site pencils (seed 314159, half-band six) passed comparison of the entire returned enclosure against an exact rational cofactor expansion, meaning each exact value fell within its bounds. At zero the negative pivot counts alternated between zero and one as expected. DERIVATION — the control K has diagonal magnitudes 20 and off-diagonal row sums at most 16. Bounding each cross term by the sum of the corresponding squares times the entry magnitude gives positivity on the positive coordinate subspace and negativity along any negative diagonal axis. The controls test elimination and fill. Rounding direction follows from inspection of the operations below.

**DERIVATION (enclosure guarantee).** The unchanged exporter checks both triangles before writing upper K and full G. Hex binary64 values convert exactly to rationals. The reader checks D and Gp including skew partners. Simultaneous site ordering preserves determinant and the input band is checked. Direct elimination of Q without row exchanges cannot create entries outside half-band six, since each update touches only the next six rows and columns. Subtracting a multiple of a pivot row preserves determinant, leaving the product of diagonal pivots. At scale $U=2^{4096}$ integer bounds represent closed intervals divided by U. Floor and ceiling enclose inputs, all four product corners bound products, and the reciprocal of a zero-free pivot $[a,b]/U$ has scaled endpoints $U^2/b,U^2/a$ rounded out. Subtraction reverses the subtrahend endpoints. Induction encloses every Schur update even with dependent entries. Positive binary rescaling of the product is tracked separately. Any unresolved pivot or final sign raises an exception. The initial 256-bit attempt failed at A lower with an unresolved pivot. The full 4096-bit rerun succeeded.

**NUMERICAL_OBSERVATION.** Both SHA-256 gates matched step 3b and step 3c (full digests in SHA256SUMS.txt). The original control PASS is documentary evidence from step3c/checks.csv line 2, digest checked against the pinned manifest, not a rerun of the original code. PREREG_STEP3C.sha256.txt agrees with the pin. Rounding the printed predictions divided and multiplied by 1.01 outward on grid $2^{-36}$ reproduces the hex endpoints. Each row below gives the direct determinant enclosure $[L,H]10^{-9}2^e$ and evaluation wall seconds from the command above.

|Setting|Hex|L|H|e|Seconds|
|---|---|---:|---:|---:|---:|
|A|0x1.2fcp-25|−511283359|−511283358|12351|10.8093|
|A|0x1.36p-25|505115411|505115412|12351|10.6245|
|B|0x1.c94p-25|−993359896|−993359895|12402|10.6702|
|B|0x1.d2ap-25|506883402|506883403|12403|11.0586|

Both give $(-,+)$. Moving both ends inward by one eighth of the respective width also gives $(-,+)$ (inner rows in signs.csv). Step 3c printed nearest decimals. At A both displayed bounds round outward. At B the printed lower bound 5.323091e-8 exceeds the dyadic 0x1.c94p-25 (about 5.32309059054e-8) by about 4.095e-15. The original signs alone therefore leave a gap for the literal B4K-30 interval. The negative sign at B inner_lo (0x1.ca6cp-25), above that displayed lower bound, closes it. Both inner intervals are strictly inside the displayed brackets. Use hex endpoints or outward-rounded decimals in future register text.

**NUMERICAL_OBSERVATION (additional inertia check, same command).** At zero both exports gave 1 negative and 1796 positive pivots with every interval excluding zero. DERIVATION — for symmetric K, completing the square at each nonzero pivot splits off that scalar and leaves exactly the Schur complement used by the code. The invertible changes of variables preserve maximal negative dimension and nullity. Thus both inertia inputs hold independently of the inherited counts.

## W3 — NUMERICAL_OBSERVATION from the same command

For exact dyadics $l,h$, printed prediction $p$, frozen obs_mag_A $m$ and last printed unit $u$, compute $[(m-u/2)/h,(m+u/2)/l]$ assuming nearest decimal printing, and $100[l/p-1,h/p-1]$. Rational floor of the lower and ceiling of the upper after decimal scaling give the following bounds.

|Setting|p|m|u|Ratio|Percent|
|---|---|---|---|---|---|
|A|3.572901e-8|4.646556e-8|1e-14|[1.2875,1.3141]|[−1.030,+1.007]|
|B|5.377382e-8|1.320616e-7|1e-13|[2.4310,2.4810]|[−1.010,+1.020]|

Both predictions are interior and both moduli outside. The B archive value 1.320615e-7 separately yields [2.4310,2.4810], tightened to [2.4371,2.4746] with the inner signs, sufficient even for literal 2.43–2.48. The frozen positive real part 1.3206153199e-7 rounds to the archive value. Distinguish this from the reported pair magnitude.

## W4 — DERIVATION and OPEN_QUESTION

The sole score table is data/lab/b4k/xp_verify_step3c/verdicts.csv. Line numbers refer to publication/2026-12/CLAIMS_REGISTER.md. At A, step 3b line 4 records IMAG, n_posreal_A zero and rule (a) FAIL despite the exact positive root. The global count discrepancy follows. The earlier scoring stopped there. PREREG_STEP3.md line 108 and REPORT_STEP3.md line 174 use split type for a specific cluster. Neither the count nor the modulus comparison identifies which computed pair represents the exact real pair. Line 604 qualifies only the modulus reading and line 1062 imports the type attribution. Under unchanged rule 3 both require the same additional premise. The attribution could hold, so this is no demonstration of falsehood.

- Lines 604 and 1062, citing REPORT_STEP3C.md lines 14 and 87. Proposed replacement for the attribution in each — “The counted rule (a) FAIL reflects a positive-real count discrepancy. At A, dgeev reports no positive real eigenvalue although T0 forces one. Attributing a wrong split type or modulus to the particular near-zero pair requires showing that it corresponds to $\pm\lambda^*$. The tally is unchanged.”
- **OPEN_QUESTION.** Does that correspondence hold, and is the original B archive matrix identical to the re-export? PREREG_STEP3.md line 109 warns of historical differences. REPORT_STEP3B.md line 125 records the missing archive matrices.
- Line 605 and REPORT_STEP3C.md line 15. REPORT_STEP3B.md line 125 explicitly says archived matrices were not stored. Matching hashes link 3b to 3c only. Proposed wording — “The archived 1.320615e-7 agrees at printed precision with the positive dgeev real part on the matching 3b/3c exports and is 2.43–2.48 times their certified positive root. Original archive matrix identity is unknown.” Retain the correspondence caveat and unchanged B4S-03 verdict.
- Line 607 and REPORT_STEP3C.md lines 117–118. For a specified norm, a bound on a perturbation producing a reported eigenvalue gives membership in the set attainable within that bound. A bound and the set are distinct. Proposed wording — “The mechanism remains open. Conditional on cluster correspondence, compare solver backward error with the near-zero pseudospectrum. Cross-provider checks were pending when step 3c was written.” This verification covers step 3c only and grants no review status.

### Model assumptions register — rounded B4s radial pairs

MODEL_ASSUMPTION unless identified as derived. Sources are relative to repository root or the parent report directory.

|Layer|Content|Role|Source|
|---|---|---|---|
|Physical ontology|No substrate inference|NOT APPLICABLE|PREREG_STEP3C P0|
|Mathematical model|Finite radial linearization, identity mass, rounded K and G|INHERITED|sim/lab/b4k/export_k0.cpp|
|Discretization|Fourth-order centered radial stencil, h=0.1, N=599|COMPUTATIONAL|sim/lab/b4s/b4s_spectral.cpp lines 12–13|
|Regulator|Outer radius 60|COMPUTATIONAL|step3c/bracket.csv|
|Boundary conditions|Origin parity, Dirichlet perturbation wall with odd ghost|COMPUTATIONAL|sim/lab/b4s/b4s_spectral.cpp line 12|
|Other numerical choices|Binary64 export, frozen solver outputs, deterministic integer intervals without convergence tolerance, seed 314159 only for supplemental controls|COMPUTATIONAL|W2–W3|
|Excitation ladder|X0 radial imposed upstream. X1, X2, X3, X4, X5 each NOT ESTABLISHED here|INHERITED reduction|W1|
|Geometric facets|One radial coordinate and interval topology inherited from reduction. Stencil adjacency computational. Background metric and causal/Lorentz structure unused. Effective metric, operational distances, curvature and clocks not assessed|INHERITED / COMPUTATIONAL / NOT APPLICABLE|B4s source lines 12–13|
|Result type|Conditional finite spectral existence and location|DERIVED|W1–W3|
|N3|Only these two rounded pairs and frozen comparisons with checked inertia|DERIVED|W1–W4|

**NUMERICAL_OBSERVATION (repository check).** Ran make verify in a scratch copy containing the unchanged Makefile and sim/verify_regressions.cpp. SUMMARY: 30 passed, 0 failed. The runner handles make replay-check and make stage0-verify because this patch adds only new files under the three task paths.
