# B4k step 3c — PRE-REGISTRATION: exact brackets of the T0-forced positive real eigenvalue at $(0.90,0.1,60)$ and $(0.30,0.1,60)$, N=599

> **Status:** frozen before any step-3c export, dgeev run or evaluation. Its SHA256 is recorded in `PREREG_STEP3C.sha256.txt` and is re-checked by `sim/lab/b4k/run_step3c.sh` before any computation.
> **Nature:** two exact sign evaluations of $\det Q(\lambda)$ per setting on bit-identical re-exports of finite rational matrices. No physical axiom is introduced. No earlier verdict, rule tally, register entry, report, B4s file or earlier B4k step file is changed. OD-005 is untouched.
> **Review:** fresh-session same-provider (Claude) review only; not eligible for headline use above REVIEWED-SAME-PROVIDER until a cross-provider review (to be queued).

## P0. Question

For the exported floating pairs $(K_0^{\rm fl},G)$ of the B4s discrete $l=0$ linearization at $(\omega,h,r_{\max})=(0.90,0.1,60)$ (#A) and $(0.30,0.1,60)$ (#B), $N=599$: does exact ${\rm sign}\det Q(\lambda)$, $Q(\lambda)=\lambda^2I+\lambda G+K_0^{\rm fl}$, at the end points below place the T0-forced positive real eigenvalue $\lambda^*$ in $[\lambda_{\rm lo},\lambda_{\rm hi}]$; and is the frozen `dgeev` modulus inside or outside the certified location?

## P1. Frozen inputs (from `data/lab/b4k/step3b/results.csv`, valid only if the matrix gate P3 matches)

| # | setting | $n(K_0^{\rm fl})$ | nonsingular | pred_mag (as printed) | dgeev type | dgeev modulus (obs_mag_A) |
|---|---|---|---|---|---|---|
| A | (0.90,0.1,60) | 1 | True | 3.572901e-08 | IMAG pair | 4.646556e-08 |
| B | (0.30,0.1,60) | 1 | True | 5.377382e-08 | REAL pair | 1.320616e-07 |

## P2. End points (unchanged `certify_step2.bracket_jobs`, `BRACKET=1.01`, `LAM_BITS=12`, outward dyadic rounding)

Computed from `float(pred_mag string)` by `bracket_jobs({'N':599,'floating_pair':{'n_K0fl':1,'pred_mag':p}})` (no zero control at N=599). Kind `real`.

| # | end point | hex (exact, passed to `peval`) | decimal |
|---|---|---|---|
| A | lo | `0x1.2fc0000000000p-25` | 3.536115e-08 |
| A | hi | `0x1.3600000000000p-25` | 3.608875e-08 |
| B | lo | `0x1.c940000000000p-25` | 5.323091e-08 |
| B | hi | `0x1.d2a0000000000p-25` | 5.432230e-08 |

The driver recomputes these with `bracket_jobs` and refuses to run if they differ from this table. No other end point, factor or rounding will be evaluated; no end point is retried with different parameters.

## P3. Gates (in order)

1. PREREG hash: `run_step3c.sh` recomputes the SHA256 of this file; on mismatch nothing runs.
2. Pencil self-test: unchanged `certify_step2.pencil_selftest()` must return PASS; otherwise no bracket runs.
3. Matrix gate (per setting): fresh scratch re-export by the unchanged `export_k0` must have SHA256 `1b14b1d4744066720fa432cc64bc16abbf48eefd446dcb6e6ebdb7213c71181c` (#A) / `cf2ca27fe3f14e3a9916aab3bd66d2f42e3b4df5946081b136b98e5de27cdb01` (#B), as in `data/lab/b4k/step3b/SHA256SUMS.txt`. Mismatch ⇒ that bracket is NOT RUN and the mismatch is reported. (No dgeev re-run is planned; the dgeev values are the frozen P1 values. If `floating_split` is run, its file hash is secondary, step-3b deviation D1.)

## P4. One-sided reading — DERIVATION with premises

Premises: (T0) Corollary T0 (`REPORT.md` §2) with exact $n(K_0^{\rm fl})=1$ and $K_0^{\rm fl}$ nonsingular (step-3b row, same bits under P3) gives $k_r=1$: exactly one eigenvalue of the companion matrix $A$ in $(0,\infty)$, counted with algebraic multiplicity (`REPORT.md` line 57). (L1) Lemma B1 (`REPORT_STEP2.md` §5; premises (S),(D),(Gp), checked exactly by `pencil_matrix`): ${\rm sign}\det Q(\lambda)=(-1)^{N+n_-(JQ(\lambda))}$ for real $\lambda$.

Derivation. (i) $\det Q(\lambda)=\det(\lambda I-A)$ up to the standard companion identity, so its real positive zeros are exactly the positive real eigenvalues of $A$ with multiplicity = algebraic multiplicity; by (T0) there is exactly one, $\lambda^*$, and it is simple. (ii) $\det Q(0)=\det K_0^{\rm fl}$, and with $K_0^{\rm fl}$ real symmetric nonsingular with exactly one negative eigenvalue, ${\rm sign}\det K_0^{\rm fl}=(-1)^1=-1$; by continuity ${\rm sign}\det Q(0^+)=-1$. (iii) $\det Q$ is a real monic polynomial of degree $2\cdot3N$, so $\det Q(\lambda)\to+\infty$ as $\lambda\to+\infty$. (iv) A continuous function with exactly one zero on $(0,\infty)$ that is $<0$ near $0^+$ and $>0$ near $+\infty$ is $<0$ on $(0,\lambda^*)$ and $>0$ on $(\lambda^*,\infty)$ (simplicity is not even needed for this step; uniqueness of the zero is). Hence, for $0<\lambda_{\rm lo}<\lambda_{\rm hi}$: signs $(-1,-1)$ ⇒ $\lambda^*>\lambda_{\rm hi}$; $(+1,+1)$ ⇒ $\lambda^*<\lambda_{\rm lo}$; $(-1,+1)$ ⇒ $\lambda^*\in(\lambda_{\rm lo},\lambda_{\rm hi})$; $(+1,-1)$ is impossible under the premises.

## P5. Decision table (per setting that passes P3 and P3.2)

| lo sign | hi sign | outcome | dgeev modulus test |
|---|---|---|---|
| −1 | +1 | **CERTIFIED**: unique positive real eigenvalue in $[\lambda_{\rm lo},\lambda_{\rm hi}]$ (unchanged `bracket_summary`) | INSIDE iff $\lambda_{\rm lo}\le m_{\rm dgeev}\le\lambda_{\rm hi}$, else OUTSIDE |
| −1 | −1 | **ABOVE HI** (one-sided, P4): $\lambda^*>\lambda_{\rm hi}$; NOT a certification; first-order prediction fails at factor 1.01 | UNDECIDABLE if $m_{\rm dgeev}>\lambda_{\rm hi}$; OUTSIDE if $m_{\rm dgeev}\le\lambda_{\rm hi}$ |
| +1 | +1 | **BELOW LO** (one-sided, P4): $\lambda^*<\lambda_{\rm lo}$; NOT a certification; first-order prediction fails at factor 1.01 | OUTSIDE if $m_{\rm dgeev}\ge\lambda_{\rm lo}$; UNDECIDABLE otherwise |
| +1 | −1 | **NOT INTERPRETABLE** (contradicts the premises; indicates a tool or premise failure) | UNDECIDABLE |
| any `None` (Bareiss zero minor, or a failed/killed run) | | **NOT INTERPRETABLE** (if a `None` inertia) or **NOT RUN (operational)** (killed/failed) | UNDECIDABLE |

With the P1 values, $m_{\rm dgeev}>\lambda_{\rm hi}$ at both settings, so CERTIFIED ⇒ OUTSIDE, BELOW LO ⇒ OUTSIDE, ABOVE HI ⇒ UNDECIDABLE.

Reading. At #A, CERTIFIED attributes the step-3b rule (a) FAIL (register B4K-19) to `dgeev` mis-typing the split on this exact matrix. At #B, CERTIFIED (or BELOW LO) shows the archived B4S-03 magnitude $1.32\times10^{-7}$ to be a `dgeev` modulus not equal to $\lambda^*$ on that matrix. **Whatever the outcome, the step-3b rule (a) FAIL stays counted as a FAIL.** No verdict or tally is changed.

## P6. Timing and execution

- Step (i): one foreground command: PREREG hash check, build, pencil self-test, two exports, matrix gate.
- Step (ii): one foreground command per setting (#A first, then #B), running that setting's lo and hi `peval` in parallel (2 workers; at most 4 in total ever), each with a hard kill at 570 s wall.
- A killed or failed end point is NOT RUN (operational), never evidence. It may be re-run once, unchanged (same hex, same file, same tool), in its own foreground command if the invocation time allows; the re-run is recorded as a deviation.
- No background batches, no polling. Python runs with `-IB`.

## P7. N3 scope sentence

*The result concerns two specific rounded finite matrices $(K_0^{\rm fl},G)$ exported by the unchanged B4s code at $(0.90,0.1,60)$ and $(0.30,0.1,60)$, $l=0$, $N=599$, and LAPACK `dgeev` (Accelerate) on this machine as recorded in step 3b; it says nothing about the continuum problem, $l\ge1$, nonlinear stability, other models, or the foundational hypothesis.*
