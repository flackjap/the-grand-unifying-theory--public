# PREREG — D3 r6 + D1 additive note: independent re-derivation of the C1N-04 facts (task t1228-9fb17b)

Written and sealed 2026-12-28 before any derivation script of this task exists. Author: Claude (research-author role). The scripts of t1228-9656a5 (`sim/lab/c1n04_xverify-t1228-9656a5/`) are not run, imported or copied at any time in this task. Its `REPORT.md` and `verdicts.csv` are read only as statements of the values to compare against.

## 1. Question

Do facts (a)–(d) on which t1228-9656a5 bases its C1N-04 verdicts hold when re-derived from the executable statements of `sim/c3_emergent_spin2.cpp`? If so, can article line 71 sentences 1–2 and the register premise gap be corrected without changing any status, tag, checker, control or frozen cell?

## 2. Premises (MODEL_ASSUMPTION)

- P1. The executable statements of `sim/c3_emergent_spin2.cpp` define C3's construction (`build_lattice_dyn_matrix`, lines 55–98; `compute_acc` and the velocity-Verlet loop, lines 202–235; initial data lines 188–200). Comments and printouts do not govern.
- P2. `build_lattice_dyn_matrix` uses $k$ only through $\tilde k_a=2\sin(k_a/2)$; items I3–I4 take $\tilde{\mathbf k}\in[-2,2]^3$ as the input variable, $s:=|\tilde{\mathbf k}|^2\in[0,12]$.
- P3. Constraint surface: $\Delta_iE_{ij}=0$ with $E$ = stored `ht`. In the 1D $z$-slice fields depend on $z$ only, so $\Delta_iE_{ij}=\Delta_zE_{zj}$, $j\in\{x,y,z\}$, with $\Delta_z$ any of the forward, backward or central differences (all three are evaluated).
- P4. $\lambda_{tr}=4$, $\lambda_G=10$ (the values of lines 176 and 316) unless a control changes them. Scope (N3): C3's implemented cubic tensor-link construction only.

## 3. Items and verdict rules

Every item is computed in exact arithmetic (Python `fractions.Fraction`, and exact $\mathbb Q(\sqrt2)$ pairs where the 6-basis needs $\sqrt2$; no floats). Each item gets **AGREE** if every recorded value listed below is reproduced exactly, **DISAGREE** if any recorded value differs (the differing value is reported and not reconciled), **NOT-CHECKED** if the computation was not completed.

- **I1 (fact a).** Port `compute_acc` + velocity-Verlet exactly (sites $1..N-2$ updated, sites $0$ and $N-1$ frozen, `acc` zero at frozen sites). Initial data: a non-trivial rational TT profile ($v_0=-v_1$, $v_3$ independent, $v_2=v_4=v_5=0$, both $h$ and $E$, non-zero at the frozen sites too), $N\ge 10$, $dt=1/20$, at least 10 steps. Recorded value: the TT subspace is exactly invariant (all of $v_2,v_4,v_5$, $\mathrm{tr}\,h$ and $\Delta_zE_{zj}$ identically 0 at every step, frozen sites included). Also check by reading lines 188–200 that C3's executed initial data lie in that subspace.
- **I2 (fact b).** $h=\mathrm{diag}(f,f,0)$ (i.e. $v_0=v_1=f$, rest 0) with non-constant rational $f$, $E=0$. Recorded value: after one step $E_{zz}\ne0$ and $\Delta_zE_{zz}\ne0$. AGREE iff some interior site has $\Delta_zE_{zz}\ne0$ for each of the three difference stencils.
- **I3 (fact c).** Exact $z$-axis matrices of `build_lattice_dyn_matrix` ($D_{spec}$) and of the Fourier symbol of `compute_acc` ($D_{pkt}$, with $\mathrm{lap}\to -s$), as polynomials in $s$. Recorded values: $D_{spec}$ eigenvalues $s$ (×2, TT), $5s$ (×2, $yz,zx$), a mixed mode with $\omega^2=\tfrac{19}{3}s+O(s^2)$ and a mode with $\omega^2\to12$ as $s\to0$; $D_{pkt}$ has $10s$ on $yz$ and $zx$; $D_{pkt}-D_{spec}=\mathrm{diag}(0,0,0,0,5s,5s)$.
- **I4 (fact d).** (i) SO(3)-equivariance $D(R\tilde{\mathbf k})=Q(R)D(\tilde{\mathbf k})Q(R)^\top$ checked term by term from the code (curl–curl, trace, divergence penalties) for at least 3 exact rational rotations, symbolically in $\tilde{\mathbf k}$; (ii) the full symbolic 3D characteristic polynomial $\det(\mu I-D(\tilde{\mathbf k}))$, compared identically with the recorded $(\mu-s)^2(\mu-5s)^2(\mu^2-(12+9s)\mu+s(76-10s))$; (iii) confirmation at $\ge6$ exact non-axial rational $\tilde{\mathbf k}$ of my own choosing; (iv) sign of the smaller root of the quadratic factor on $s\in(0,12]$. Recorded values: polynomial as above; mixed mode $>0$ for $0<s<38/5$, $=0$ at $s=38/5$, $<0$ for $38/5<s\le12$.

## 4. Discriminating controls (at least one per script, each must be detected)

- I1: seed a non-TT component ($v_2\ne0$ at one interior site) → invariance check must report violation; mutate `compute_acc` (add a $v_0$ coupling into $v_2$) → violation.
- I2: constant $f$ → $\Delta_zE_{zz}=0$ (counterexample must vanish); $\lambda_{tr}=0$ → $E_{zz}=0$.
- I3: flip the sign of $\lambda_{tr}$ → expected eigen-structure check must fail; set packet $yz$ factor to $\lambda_G/2$ → mismatch check must fail.
- I4: corrupt one coefficient of the expected polynomial → identity check must fail; add a non-covariant term (e.g. $\mathrm{diag}(\tilde k_x^2,\tilde k_y^2,\tilde k_z^2)$ on the diagonal) → equivariance check must fail.

## 5. Application rule

- Article: rewrite only sentences 1–2 of `POPULAR_SCIENCE_ARTICLE.md` line 71 so they state only facts from AGREE items, separating the general update-rule property (I2) from the executed run (I1). Keep both `[reg-unrev: C1N-04] [UNREVIEWED – not eligible for release text]` tag groups verbatim; sentence 3 byte-identical; no mention of the 3D tachyonic finding; body ≤ 5000 words by `check_article.py`.
- Register: append exactly one dated additive note for C1N-04 at the end of `CLAIMS_REGISTER.md`; no existing byte changes. It records t1228-9656a5's verdicts (C1N-04-CELL MISSING-PREMISE; ART-S1 CONFIRMED-WITH-CORRECTION; ART-S2 ERROR-FOUND; ART-S3 CONFIRMED), the AGREE facts with premises and the missing premise. I4 is mentioned only if AGREE, as a scoped DERIVATION.
- If an item is DISAGREE, no text relies on it; if I1 or I2 is DISAGREE, the article edit is not applied.

## 6. Blocker rule

Checker set = every `*.py` and `*.sh` file under `sim/lab/` whose source text contains `POPULAR_SCIENCE_ARTICLE` or `CLAIMS_REGISTER` (enumerated by a script, list written to the data dir). Each is run from the root of two full scratch copies (pre = current tree; post = tree with the edits) with no arguments, `python3 -I -B` or `bash`, timeout 120 s. The edit (article and register separately: the post copy is built twice, article-only and register-only, if any blocker appears in the combined copy) is **BLOCKED** iff some checker exits 0 in pre and exits non-zero (or times out) in post. Blocked edits are not applied; the prepared text and the failing checker are recorded. In addition `check_article.py` must PASS post, `run_controls.py` (d3_article) per-control verdicts must equal pre (baseline 51/52), and the FAIL-line set of `check_register.py` must be unchanged except lines naming the register's own hash.

## 7. Failure conditions

Any I-verdict taken from the record; any t1228-9656a5 script run/imported/copied; any article change outside sentences 1–2 of line 71; any tag change; any register cell or existing line change; any checker/control/threshold edit; any out-of-scope durable write; any mandatory check exiting non-zero.
