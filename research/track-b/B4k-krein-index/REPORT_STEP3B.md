# B4k step 3b — certified $l=0$ Hamiltonian–Krein count and floating-pair parity test at the three remaining $h=0.1$, $r_{\max}=60$ B4s settings (N=599), with a pre-registered exact bracket at $(0.474,0.1,60)$

> **Track:** B · **Task:** B4k step 3b (size-bounded) · **Author:** Claude (Opus 5.5), research-author role · **Date:** 2026-12-10 · **Review status:** round 0, not yet reviewed.
> **Nature:** exact-rational certification on finite real matrices that the unmodified B4s code assembles at 3 settings, a test of a rigorous parity consequence of Corollary T0 on the same matrices, and a pre-registered exact bracket on a fourth, bit-identically reproduced matrix. No physical axiom is introduced. No B4s, step-1/2/3a, audit file, verdict or register entry is changed. Earlier verdicts are not re-adjudicated.
> **Pre-registration:** [`PREREG_STEP3B.md`](PREREG_STEP3B.md), SHA256 `f735b136a5f85cfd5b8238ae500e3f6435f6fef9b43e382a53988f09839e3344`, frozen in `sim/lab/b4k/run_step3b.sh` before any step-3b computation; the official run printed "UNCHANGED".

Labels: **[EST]** ESTABLISHED · **[MA]** MODEL_ASSUMPTION · **[DER]** DERIVATION · **[CC]** CONDITIONAL_CONSTRUCTION · **[NUM]** NUMERICAL_OBSERVATION · **[HYP]** HYPOTHESIS · **[OQ]** OPEN_QUESTION. Every [NUM] below is produced by the single command `sh sim/lab/b4k/run_step3b.sh` (from the repository root) and read from `data/lab/b4k/step3b/{summary.txt,results.csv,checks.csv,dual_tolerance.csv,bracket.csv}` unless stated otherwise.

**Standing N3 scope (applies to every statement below unless it says otherwise).** *These results hold for the finite real matrices $(K_0^{\rm fl},G)$ of the B4s discrete $l=0$ linearization of the M-FLS radial soliton, exported in this run by the unmodified B4s code at $h=0.1$, $r_{\max}=60$, $\omega\in\{0.30,0.70,0.90\}$ (and, for the bracket, $\omega=0.474$), identified by SHA256 in `data/lab/b4k/step3b/SHA256SUMS.txt`; for the exact-kernel (symmetry-restored) rational target pairs $(\tilde K_0,G)$ built from them; and, for the floating-pair test, for LAPACK `dgeev` (Accelerate, one thread) on this machine. This is a finite-box, finite-dimensional index result. It is not continuum stability, not nonlinear or orbital stability, not boundedness of all perturbations (zero carries a Jordan chain of length two, which permits linear secular drift), and it says nothing about $l\ge1$, other models, or the foundational Dynamic-Space Hypothesis.*

## Headline

1. **Binding verdicts: 3 × INDEX-ZERO-PROVEN** at $(0.30,0.1,60)$, $(0.70,0.1,60)$, $(0.90,0.1,60)$; 0 INDEX-MISMATCH, 0 UNCERTIFIED, 0 NOT RUN. **[NUM]** At each: $n(K_{UW})=1$ with no eigenvalue in $[-\tau,\tau]$; $K_{VV}$ has exactly one eigenvalue in $(-\tau,\tau)$ and it is positive; $\eta\le3.4\times10^{-14}$; $S<0$ exactly, so $P=0$; every binding check passes and the stored spectrum is consistent-with-0. **In particular, at $(0.30,0.1,60)$, which holds the largest archived $l=0$ real part of the B4s verdict set (B4S-03, $1.320615\times10^{-7}$), the exact-kernel target pair has count $k_r+2k_c+2k_i^-=0$.** No INDEX-MISMATCH occurred, so nothing here contradicts the B4s reading that the $l=0$ real parts are kernel-splitting/discretization artefacts at these settings (within the N3 scope).
2. **Floating-pair rule (a), binding: 1 FAIL, 2 PASS.** **[NUM]** Exact $n(K_0^{\rm fl})=1$, certified nonsingular, at all three settings. **At $(0.90,0.1,60)$ `dgeev`$(A)$ returns a conjugate pair $-7.3\times10^{-15}\pm4.6466\times10^{-8}i$ and no eigenvalue with `WI`$=0$, `WR`$>0$: rule (a) FAIL, counted as FAIL** (also FAIL(a′)). At $(0.30,0.1,60)$ and $(0.70,0.1,60)$ `dgeev`$(A)$ returns a real pair: rule (a) PASS. Across steps 3a+3b the binding rule (a) tally on the 8 $h=0.1$ settings is now **5 FAIL, 3 PASS**.
3. **Pre-registered exact bracket at $(0.474,0.1,60)$: certified.** **[NUM]** The re-export is bit-identical to the step-3a export (SHA256 `8f842b77…5aa5`, MATCH). Exact ${\rm sign}\det Q(\lambda)=-1$ at $\lambda_{\rm lo}=6.126356\times10^{-8}$ and $+1$ at $\lambda_{\rm hi}=6.251503\times10^{-8}$. With Corollary T0 ($n=1$, nonsingular $\Rightarrow k_r=1$) **[DER]**, the exact companion matrix of that exported pair has a **unique positive real eigenvalue in $[6.126356,\,6.251503]\times10^{-8}$**. `dgeev`'s $|\lambda|=1.223930\times10^{-7}$ (an imaginary pair) lies **outside** this interval (factor 1.978). The step-3a rule (a) FAIL at $(0.474,0.1,60)$ is therefore attributable to a floating-point split-type error of `dgeev` on the exact exported matrix, as at the three N=399 settings. **It stays counted as a FAIL.** The (0.90,0.1,60) FAIL of this step has **no** bracket and is unattributed.
4. **Dual tolerance (not chosen between; OD-005).** **[NUM]** Under the prospective rule (half a printed unit $+10^{-8}$) all three verdicts hold. Under the step-1 rule ($|\Delta{\rm minK}|\le10^{-8}$) only $(0.30,0.1,60)$ holds ($\Delta=4.0\times10^{-9}$); $(0.70,0.1,60)$ ($2.60\times10^{-8}$) and $(0.90,0.1,60)$ ($3.72\times10^{-8}$) hold under the prospective rule only.
5. **Coverage of the 16 B4s $l=0$ verdict settings (updated):** 15 INDEX-ZERO-PROVEN, 1 UNCERTIFIED ($(0.474,0.2,40)$, step 1, not re-adjudicated), 0 untested. Under the step-1 minK rule, 4 of the 15 hold; under the prospective rule, 15 of 15.
6. **Runtime:** 700 s total (cap 1200 s), ≤4 workers, no job terminated, no NOT RUN. Gates: synthetic batch A PASS, G1 PASS, G2 PASS (bit-for-bit), pencil self-test PASS, export reproduction MATCH.

---

## 1. Question, success and failure conditions (restated before running)

**Q1.** At $(0.30,0.1,60)$, $(0.70,0.1,60)$, $(0.90,0.1,60)$ ($l=0$, N=599), does exact certification give $k_r+2k_c+2k_i^-=0$ for the exact-kernel target pair, consistent with the stored spectrum? **Q2.** Is the step-3a rule (a) FAIL at $(0.474,0.1,60)$ a floating-point split-type error of `dgeev` on the exact exported companion matrix?

- **Success:** prereg frozen before computation and unchanged; exactly one pre-registered verdict per setting; gates pass first; bracket only on a SHA256-identical matrix; every rule (a) FAIL in the headline; both tolerance readings reported; one command within the cap.
- **Failure / falsifier:** any INDEX-MISMATCH (would contradict the B4s artefact reading at that setting and go into the headline); any changed criterion; any FAIL reported as PASS; any timeout treated as evidence.
- **Outcome:** no falsifier triggered; all success conditions met (see §6 for the one secondary item that behaved differently from what the prereg anticipated).

## 2. Method (unchanged from step 3a; reused, not re-derived)

- **[MA]** M-FLS model, B4s fourth-order $\rho=r\cdot$field stencil with parity ghosts, Dirichlet box, B4s Newton background, exactly as in B4s and B4k steps 1–3a. Nothing changed or added.
- **[DER]** Theorem T and Corollary T0 (finite-dimensional Hamiltonian–Krein count for $\ddot X+G\dot X+KX=0$ with $E={\rm diag}(K,I)$; premises in `REPORT.md` §2) and bracket Lemmas B1–B3 (premises (S), (D), (Gp), `REPORT_STEP2.md` §5). Reused.
- **Certification** of each setting: `certify_step3.py one` (unchanged): exact Bareiss inertias of $K_{UW}+sI$, $K_{VV}+sI$, $s\in\{-\tau,0,\tau\}$, $\tau=10^{-8}$; bordered Bareiss for the exact Schur value $S$; $P=n(K_{UW})-[S<0]$; S3 consistency checks; S4 verdict mapping (`PREREG_STEP3` §S2–S4, copied unchanged into `PREREG_STEP3B` §S2–S4).
- **Floating-pair test** rules (a), (a′), (b), (c): unchanged (`PREREG_STEP3` §S5); `floating_split.cpp` (unchanged) runs `dgeev` on $A$ and $A^{\top}$.
- **Bracket:** two `certify_step2.py peval` calls (unchanged) at the pre-registered end points; `bracket_summary` (unchanged) gives the statement. Inputs $n(K_0^{\rm fl})=1$, nonsingularity and $m_{\rm pred}$ come from the frozen step-3a row, which is valid because the re-export is bit-identical.
- **New code:** `sim/lab/b4k/certify_step3b.py` (driver: scheduling, gates, outputs) and `sim/lab/b4k/run_step3b.sh`. No earlier file was modified.

## 3. Results

### 3.1 Certification (from `summary.txt`, `results.csv`)

| # | $(\omega,h,r_{\max})$ | $n(K_{UW})$ at $-\tau/0/+\tau$ | $n(K_{VV})$ at $-\tau/0/+\tau$ | $\eta$ | exact $S$ (sign) | $8\pi hS$ vs $S_{\rm dir}$ rel. | $P$ | verdict | cert wall |
|---|---|---|---|---|---|---|---|---|---|
| 1 | (0.30, 0.1, 60) | 1/1/1 | 1/0/0 | 2.554e−14 | −5.412009498e+02 (−) | 2.42e−10 | 0 | **INDEX-ZERO-PROVEN** | 324 s |
| 2 | (0.70, 0.1, 60) | 1/1/1 | 1/0/0 | 2.841e−14 | −4.044478543e+01 (−) | 3.66e−09 | 0 | **INDEX-ZERO-PROVEN** | 323 s |
| 3 | (0.90, 0.1, 60) | 1/1/1 | 1/0/0 | 3.337e−14 | −3.010722525e+01 (−) | 1.74e−09 | 0 | **INDEX-ZERO-PROVEN** | 260 s |

**[NUM]** All binding checks are OK at all three settings (`checks.csv`: the only FAIL rows are the two secondary step-1-rule minK rows and the rule (a) row at #3). **[DER, premises: Theorem T/T0, exact checks above]** $P=0$ means the exact-kernel target pair at each setting has no eigenvalue with positive real part and no negative-Krein imaginary eigenvalue; zero carries a Jordan chain of length two (S≠0), which permits linear secular drift, so index zero is **not** boundedness.

### 3.2 Dual-tolerance table (`dual_tolerance.csv`, same columns as `data/lab/b4k/audit/dual_tolerance.csv`)

| step | setting | verdict | $\lvert\Delta{\rm minK}\rvert$ | step-1 rule ($10^{-8}$) | prospective tol | prospective rule | reading | minK3 step-1 rule |
|---|---|---|---|---|---|---|---|---|
| 3b | (0.30, 0.1, 60) | INDEX-ZERO-PROVEN | 4.020e−09 | holds | 1.5e−08 | holds | both | OK |
| 3b | (0.70, 0.1, 60) | INDEX-ZERO-PROVEN | 2.600e−08 | does not hold | 6.0e−08 | holds | prospective only | OK |
| 3b | (0.90, 0.1, 60) | INDEX-ZERO-PROVEN | 3.720e−08 | does not hold | 6.0e−08 | holds | prospective only | OK |

**[NUM]** The binding check in the verdict computation is the pre-registered one (half a printed unit $+10^{-8}$, `PREREG_STEP3` §S3), unchanged. Which reading governs report wording is owner decision OD-005; this report does not choose.

### 3.3 Floating-pair test (rules unchanged; does not affect verdicts)

| # | setting | exact $n(K_0^{\rm fl})$ | stored `n_neg_K` | `dgeev`$(A)$ cluster | $\lvert\lambda\rvert_{\rm dgeev}$ | first-order pred. | `dgeev`$(A^{\top})$ | (a) | (a′) | (b) | stored type | (c) vs expected | outcome (S0.4) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | (0.30,0.1,60) | 1 | 1 | REAL ±1.3206e−07 | 1.3206e−07 | REAL 5.3774e−08 | REAL | **PASS** | consistent | MAG-DISAGREE (info) | REAL | AGREE | (P1) |
| 2 | (0.70,0.1,60) | 1 | 2 | REAL ±7.8118e−08 | 7.8118e−08 | REAL 5.0554e−08 | IMAG | **PASS** | consistent | MAG-DISAGREE (info) | REAL | AGREE | (P1); stored count 2 ≠ exact 1 |
| 3 | (0.90,0.1,60) | 1 | 1 | IMAG $-7.3{\rm e}{-15}\pm4.6466{\rm e}{-08}i$ | 4.6466e−08 | REAL 3.5729e−08 | IMAG | **FAIL** | FAIL(a′) | TYPE-DISAGREE (info) | IMAG | DISAGREE | **(P2)** |

- **[NUM]** Rule (a) binding: FAIL=1, PASS=2. Rule (a′): consistent=2, FAIL(a′)=1. Rule (c) vs this run's `dgeev`: AGREE=3 (the stored types match this run's `dgeev` types). `dgeev`$(A^{\top})$ type differs from `dgeev`$(A)$ at #2 (rounding-sensitive).
- **[DER, T0 with $n=1$, nonsingular]** At all three settings the exact companion matrix of the exported floating pair has **exactly one** positive real eigenvalue ($k_r=1$). At #1 and #2 `dgeev` reports one; at #3 it does not (the FAIL).
- **[NUM]** At #1, `dgeev`'s real pair $\pm1.3206\times10^{-7}$ reproduces the archived B4S-03 value $1.320615\times10^{-7}$; the first-order prediction is $5.3774\times10^{-8}$ (ratio 2.46). **[DER]** The *existence and uniqueness* of a positive real eigenvalue of this exported matrix is certified by T0; its *magnitude* is **not** certified here (no bracket at #1). **[HYP]** By analogy with the four step-3a brackets and the one in §3.4 (exact root within ±1% of the first-order value, `dgeev` magnitude off by factors 0.53–2.72), the exact positive eigenvalue at #1 is near $5.4\times10^{-8}$ and the archived $1.32\times10^{-7}$ overstates it; untested.
- **[NUM]** The stored `n_neg_K`=2 at #2 disagrees with the exact $n(K_0^{\rm fl})=1$ of this run's export; as before, the archived matrices were not stored, so this concerns `dsyev` on the archived doubles, not T0.

### 3.4 Pre-registered bracket at $(0.474,0.1,60)$ (`bracket.csv`)

| re-export SHA256 vs step 3a | $\lambda_{\rm lo}$ | $\lambda_{\rm hi}$ | $n_{\rm neg}$ lo/hi | sign det $Q$ lo/hi | certified | `dgeev` $\lvert\lambda\rvert$ (type) | inside? | wall lo/hi |
|---|---|---|---|---|---|---|---|---|
| MATCH (`8f842b77…5aa5`) | 6.126356e−08 | 6.251503e−08 | 600/599 | −1/+1 | **yes** | 1.223930e−07 (IMAG) | **no** (factor 1.978) | 495 s / 488 s |

- **[NUM]** Exact statement (`bracket_summary`, unchanged): "unique positive real eigenvalue in [6.126356e−08, 6.251503e−08]; dgeev(A) |λ| = 1.223930e−07 is OUTSIDE".
- **[DER, premises: T0 with exact $n(K_0^{\rm fl})=1$ and nonsingularity from step 3a on the same bits; Lemma B1]** ${\rm sign}\det Q(\lambda)$ changes from $-1$ to $+1$ on $[\lambda_{\rm lo},\lambda_{\rm hi}]$, so $\det Q$ has a root there; $k_r=1$ makes it the unique positive real eigenvalue.
- **Attribution.** The step-3a rule (a) FAIL at this setting is a floating-point split-type (and magnitude) error of `dgeev` on the exact exported companion matrix. Together with step 3a, **4 of the 5 rule (a) FAILs** on $h=0.1$ settings now have exact attribution; the fifth, $(0.90,0.1,60)$, has none. All 5 stay counted as FAILs.
- **[NUM]** This run's `dgeev`$(A)$ cluster at (0.474,0.1,60) equals the step-3a values to all printed digits ($6.0194234262\times10^{-14}\pm1.2239297754\times10^{-7}i$ in step-3a `results.csv`; $|\lambda|=1.223930\times10^{-7}$ in `bracket.csv`).

## 4. Coverage of the 16 B4s $l=0$ verdict settings (updated tally)

| status | count | settings |
|---|---|---|
| INDEX-ZERO-PROVEN | **15** | step 2: 7 ($h=0.2$; all except (0.474,0.2,40)); step 3a: 5 ($h=0.1$, $r_{\max}=40$ ×4, and (0.474,0.1,60)); step 3b: 3 ((0.30/0.70/0.90, 0.1, 60)) |
| UNCERTIFIED | 1 | (0.474, 0.2, 40) — step 1, binding, not re-adjudicated |
| untested | **0** | — |

**[NUM]** (previous tally from `data/lab/b4k/audit/audit_facts.txt` COVERAGE line: 12 / 1 / 3, plus this run.) Dual-tolerance over the 15: both readings hold at 4 ((0.30,0.2,40), (0.30,0.2,60), (0.30,0.1,40), (0.30,0.1,60)); prospective-only at 11; step-1-only 0; neither 0.

## 5. Model assumptions register (neutrality standard §3)

### Model assumptions register — B4k step 3b, discrete $l=0$ gyroscopic pencil of the M-FLS linearization (`sim/lab/b4k/`, B4s code unmodified)
| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Two coupled continuous fields of M-FLS (real massless $\sigma$, complex $\psi$, $U(1)$); B4k adds nothing | `IMPOSED` (by the source model) | B4s §2.1; register §4.1 |
| Mathematical model | Linearization about the nodeless radial background, $l=0$, gyroscopic form $\ddot X+G\dot X+KX=0$; T, T0 and B1–B3 are finite-dimensional linear algebra | `IMPOSED` (model, ansatz) + `DERIVED` (T, T0, B1–B3 given premises; block structure and $G$ pattern checked exactly per export) | `REPORT.md` §2; `REPORT_STEP2.md` §5 |
| Discretization | B4s 4th-order $\rho=r\cdot$field stencil, parity ghosts; $N=599$ | `COMPUTATIONAL` | B4s §3 |
| Regulator / cutoff | $h=0.1$; Dirichlet box $r_{\max}=60$; $\omega\in\{0.30,0.70,0.90\}$ (+0.474 for the bracket) | `COMPUTATIONAL` | `PREREG_STEP3B` §S1 |
| Boundary conditions | Dirichlet wall for perturbations; background with $\sigma(\infty)=1$ | `COMPUTATIONAL` + `IMPOSED` | B4s §3 |
| Other numerical choices | B4s Newton background (double); exact Bareiss inertias and bordered Schur value on the exported doubles; $\tau=10^{-8}$, $\eta\le\tau/2$; minK tolerance as pre-registered (dual reading reported); `dgeev` (Accelerate, 1 thread) on $A$, $A^{\top}$; bracket factor 1.01, 12-bit dyadic end points | `COMPUTATIONAL` | `PREREG_STEP3` §S2–S5 |
| Excitation ladder X0–X5 | **X0:** spherical background ansatz; $l=0$ perturbations only · **X1:** discrete background as computed by B4s (not re-certified) · **X2:** NOT ADDRESSED · **X3 (spectral criterion, symmetry-preserving, finite matrices only):** count 0 certified for the exact-kernel target pairs at 3 more settings; the rounded matrices carry one real pair (certified existence, magnitude certified only at (0.474,0.1,60)); not dynamical evidence, not boundedness · **X4, X5:** NOT ADDRESSED | mixed | §3 |
| Geometric facets | dimensionality 3, flat background, spherical symmetry: `IMPOSED` (from B4s); nothing geometric derived | `IMPOSED` | B4s |
| Result type | Certified finite-matrix index computation + conditional construction (exact-kernel target) + derivation-based parity test of a floating eigensolver | | |
| Scope sentence (N3) | "These results hold for the finite real B4s $l=0$ matrices exported in this run at $h=0.1$, $r_{\max}=60$ and the named $\omega$, for the symmetry-restored rational target pairs built from them, and (floating-pair test) for Accelerate `dgeev` on this machine; this is a finite-box, finite-dimensional index result, not continuum, nonlinear or orbital stability, not boundedness, and says nothing about the foundational hypothesis." | | |

**N3 sentence for the negative result.** *The rule (a) FAIL at $(0.90,0.1,60)$ shows that Accelerate `dgeev` does not report the positive real eigenvalue that T0 forces for that specific rounded companion matrix. It excludes nothing about Corollary T0, the M-FLS model, the continuum problem, or the foundational hypothesis.*

## 6. Deviations and notes

- **D1 (secondary item, disclosed).** The pre-registered secondary comparison of the reproduced `dgeev` **file** SHA256 with step 3a gave DIFFER (`bd60f38d…` vs `fa36d167…`). Cause: the file records `dgeev` wall times (`A_dgeev_s`, `AT_dgeev_s`), which are not reproducible, so a file-hash comparison was ill-posed. The eigenvalue values agree to all printed digits (§3.4). The binding matrix gate (export SHA256) matched. No criterion was changed.
- **D2 (execution mode).** The single command `sh sim/lab/b4k/run_step3b.sh` ran longer than the agent tool's 600 s foreground limit, so it was launched with the tool's background option and awaited (as disclosed in `PREREG_STEP3B` §S6). I read its stdout once at ≈20 s elapsed to confirm that the gates ran, then waited with a blocking `tail -f | grep -m1` that hit the tool's 600 s limit, read the stdout once more (all three certifications started, two finished), and then waited with a blocking loop until the exit line appeared. These reads did not influence the run. No job batch was launched and nothing else ran in parallel. The command's own cap logic (no start after 1080 s, kill at 1170 s) was in force; it finished at 700 s.
- **D3 (order).** As pre-registered, the bracket end points were given priority over cert #2/#3; cert #3 (0.90) started at 440 s and finished at ≈700 s.
- **D4 (Lemma 1 note).** The task allows a note correcting the Lemma 1 intermediate sign typo the advisor flagged. I re-checked the displayed chain in `REPORT.md` §2.2 ($(EA)^{\top}=-EA$; $w^*EAv=-(EAw)^*v=-w^*A^*Ev=-\mathcal E(v,Aw)$) and found every step consistent; I could not identify which sign the advisor meant. No correction is made; this is left as an open question. `REPORT.md` is not edited.
- **D5 (machine load).** Load average was ≈4.8 at the start (other jobs); certification times (260–324 s) were nevertheless slightly below step-3a's 340 s.

## 7. Open questions

- **[OQ]** Is the rule (a) FAIL at $(0.90,0.1,60)$ also a `dgeev` split-type error? An exact bracket around $3.5729\times10^{-8}$ (≈ 2×500 s at N=599) would decide it.
- **[OQ]** What is the certified magnitude of the unique positive real eigenvalue of the exported $(0.30,0.1,60)$ matrix, i.e. is the archived B4S-03 value $1.32\times10^{-7}$ a magnitude overestimate (first-order value $5.38\times10^{-8}$)? Existence of a real pair is certified; its size is not.
- **[OQ]** Whether the archived B4s matrices equal this run's exports bit-for-bit is unknown (they were not stored); stored-vs-exact count disagreements (here at (0.70,0.1,60)) concern only the archived `dsyev` outputs.
- **[OQ]** The remaining UNCERTIFIED setting (0.474,0.2,40) is not addressed here.
- **[OQ]** Which minK tolerance reading governs report wording (OD-005).
- **[OQ]** Novelty of Theorem T: unknown; not claimed.

## 8. Reproduction

```sh
sh sim/lab/b4k/run_step3b.sh      # from the repository root; ~700 s with <=4 workers; writes data/lab/b4k/step3b/*
```
Scratch exports and `dgeev` dumps (uncommitted) are identified by SHA256 in `data/lab/b4k/step3b/SHA256SUMS.txt`. `dgeev` dump hashes include wall-time fields and are not expected to reproduce; export hashes are.
