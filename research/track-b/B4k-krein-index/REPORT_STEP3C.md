# B4k step 3c — exact brackets of the T0-forced positive real eigenvalue at $(0.90,0.1,60)$ and $(0.30,0.1,60)$, N=599

> **Pre-registration:** `PREREG_STEP3C.md`, SHA256 `99ec68601cd9595eb039d336dc2fd8084ad3a02f9c02eb331897a6ad24c028d1` (`PREREG_STEP3C.sha256.txt`). It was recorded before any export or evaluation and re-checked as UNCHANGED by every `run_step3c.sh` step.
> **Nature:** exact-rational sign evaluations on two finite rational matrix pairs, with no physical axiom added. No verdict, rule tally, register entry, report, B4s file or earlier B4k step file is changed. OD-005 is untouched.
> **Review status:** fresh-session same-provider (Claude) review only. These results are not eligible for headline use and cannot be registered above REVIEWED-SAME-PROVIDER until a cross-provider review, which should be queued when capacity returns.

## 0. Result in brief

| # | setting | gate | sign det Q at lo / hi | outcome (PREREG P5) | certified location of $\lambda^*$ | dgeev | dgeev vs location |
|---|---|---|---|---|---|---|---|
| A | (0.90,0.1,60) | MATCH | −1 / +1 | **CERTIFIED** | $[3.536115,\,3.608875]\times10^{-8}$ | IMAG pair, modulus 4.646556e-08 | **OUTSIDE** (ratio dgeev/$\lambda^*\in[1.2875,1.3141]$) |
| B | (0.30,0.1,60) | MATCH | −1 / +1 | **CERTIFIED** | $[5.323091,\,5.432230]\times10^{-8}$ | REAL pair, modulus 1.320616e-07 | **OUTSIDE** (ratio dgeev/$\lambda^*\in[2.4310,2.4810]$) |

- **[NUM]+[DER]** At (0.90,0.1,60) the exact companion matrix of the exported floating pair has a unique positive real eigenvalue in $[\lambda_{\rm lo},\lambda_{\rm hi}]$. This is the eigenvalue Corollary T0 forces. `dgeev` instead reports an imaginary pair of modulus $4.6466\times10^{-8}$, a factor of about 1.3 too large. The step-3b rule (a) FAIL (register B4K-19) is therefore attributable to a `dgeev` split-type and modulus error on this exact matrix. **The rule (a) FAIL stays counted as a FAIL.** The tally is unchanged.
- **[NUM]+[DER]** At (0.30,0.1,60) the unique positive real eigenvalue lies in $[5.323091,5.432230]\times10^{-8}$. The archived B4S-03 magnitude $1.320615\times10^{-7}$ equals the `dgeev` real part on this bit-identical matrix (step-3b row: stored max Re 1.320615e-07, this dgeev 1.3206153e-07). It is therefore a `dgeev` overestimate of the eigenvalue by a factor of 2.43–2.48 on that matrix. It is not the size of the T0-forced real eigenvalue.
- **[NUM]** The first-order magnitude prediction lies inside both certified brackets, each within about ±1.03 % of the prediction. So at the two largest matrices tested ($N=599$) the prediction is accurate to the bracket resolution.

## 1. Question and pre-stated success and failure conditions

The question and conditions are as in `.lab/TASK.json` and `PREREG_STEP3C.md` P0 and P5. The question was whether exact sign evaluation places $\lambda^*$ in $[\text{pred}/1.01,\ \text{pred}\cdot1.01]$ (after 12-bit outward rounding), and whether the frozen `dgeev` modulus lies inside or outside the certified location. The decision table (P5) was fixed beforehand:
- $(-1,+1)$ means CERTIFIED;
- $(-1,-1)$ means ABOVE HI;
- $(+1,+1)$ means BELOW LO;
- $(+1,-1)$, a `None` inertia, or a killed run means NOT INTERPRETABLE or NOT RUN.

The one-sided outcomes were never to be reported as certification.

## 2. Method (reused unchanged)

- **[DER, reused]** Corollary T0 (`REPORT.md` §2, line 110; premises (F), (S), $\ker K=0$): $k_r+2k_c+2k_i^-=n(K)$, with $k_r$ counting algebraic multiplicity (`REPORT.md` line 57). Lemmas B1–B3 (`REPORT_STEP2.md` §5, lines 162–174; premises (S), (D), (Gp)). These are used unchanged.
- **[CONDITIONAL_CONSTRUCTION, tools]** The unchanged `export_k0` (B4s assembly) is used to re-export. The unchanged `certify_step2.pencil_selftest`, `bracket_jobs` (BRACKET = 1.01, LAM_BITS = 12, outward dyadic rounding), `peval` (exact Bareiss band inertia of $JQ(\lambda)$; it checks (S), (D), (Gp) and the bandwidth exactly) and `bracket_summary` are used as they are. The only new code is a thin driver `sim/lab/b4k/certify_step3c.py` and the script `sim/lab/b4k/run_step3c.sh`.
- **[MODEL_ASSUMPTION, inherited from frozen step 3b]** The values $n(K_0^{\rm fl})=1$, nonsingular, pred_mag, and the `dgeev` type and modulus are taken from the frozen `data/lab/b4k/step3b/results.csv` rows for the same settings. This is valid because the matrix gate matched bit for bit (§3). `dgeev` was not re-run in this step, as PREREG P3 states.

### 2.1 One-sided reading: DERIVATION and premises (restated from PREREG P4)

Premises:
- (T0) Corollary T0 with exact $n(K_0^{\rm fl})=1$ and $K_0^{\rm fl}$ nonsingular (step-3b exact certification on the same bits).
- (L1) Lemma B1, ${\rm sign}\det Q(\lambda)=(-1)^{N+n_-(JQ(\lambda))}$ for real $\lambda$.

Steps:
1. For $A=\begin{pmatrix}0&I\\-K&-G\end{pmatrix}$, the Schur complement gives $\det(\lambda I-A)=\det Q(\lambda)$ **exactly**. The pre-registration says "up to the standard companion identity", and the identity is in fact an equality. This is a clarification only; the frozen text was not edited. The positive zeros of $\det Q$ are therefore the positive real eigenvalues of $A$, with their algebraic multiplicities. By (T0) there is exactly one such eigenvalue, $\lambda^*$, and it is simple.
2. $\det Q(0)=\det K_0^{\rm fl}$ has sign $(-1)^{1}=-1$, because $K_0^{\rm fl}$ is real symmetric and nonsingular with exactly one negative eigenvalue.
3. $\det Q$ is monic of degree $6N$, so it tends to $+\infty$ as $\lambda\to+\infty$.
4. A continuous function with exactly one zero on $(0,\infty)$, negative near $0^+$ and positive near $+\infty$, is negative on $(0,\lambda^*)$ and positive on $(\lambda^*,\infty)$. This step needs only uniqueness of the zero, not simplicity.

Hence, for $0<\lambda_{\rm lo}<\lambda_{\rm hi}$:
- $(-1,+1)$ gives $\lambda^*\in(\lambda_{\rm lo},\lambda_{\rm hi})$;
- $(-1,-1)$ gives $\lambda^*>\lambda_{\rm hi}$;
- $(+1,+1)$ gives $\lambda^*<\lambda_{\rm lo}$;
- $(+1,-1)$ is impossible under the premises.

The one-sided reading was derived, but it was **not needed**: both settings gave the two-sided pattern $(-1,+1)$.

## 3. Gates and controls

| check | result | command |
|---|---|---|
| PREREG_STEP3C SHA256 = recorded value | UNCHANGED (at prep, A, B and finish) | `sh sim/lab/b4k/run_step3c.sh <step>` |
| `bracket_jobs` reproduces the PREREG P2 hex end points | OK for #A and #B | `sh sim/lab/b4k/run_step3c.sh prep` |
| pencil self-test (unchanged) | PASS: premise violations rejected 4/4; real sign det Q agrees 30/30 (signs −1 and +1 seen); imaginary n agrees 30/30 | idem |
| matrix gate #A, re-export SHA256 | `1b14b1d4…71181c` = step-3b: **MATCH** | idem |
| matrix gate #B, re-export SHA256 | `cf2ca27f…27cdb01` = step-3b: **MATCH** | idem |

**[NUM]** All of the above come from `sh sim/lab/b4k/run_step3c.sh prep`; see `data/lab/b4k/step3c/checks.csv`.

**Sanity control [NUM].** At both settings $n_-(JQ)$ is 600 at lo and 599 at hi. The sign therefore flips through a single change of inertia, which is what one simple real root between the end points predicts. The pencil self-test above is the tooling control for the sign route.

## 4. Per-setting outcome

**[NUM]** Commands: `sh sim/lab/b4k/run_step3c.sh A`, `sh sim/lab/b4k/run_step3c.sh B`, then `sh sim/lab/b4k/run_step3c.sh finish`. Output is in `data/lab/b4k/step3c/bracket.csv` and `summary.txt`.

| # | $\lambda_{\rm lo}$ (hex) | $\lambda_{\rm hi}$ (hex) | $n_-$ lo / hi | sign lo / hi | seconds lo / hi | outcome |
|---|---|---|---|---|---|---|
| A | `0x1.2fcp-25` = 3.536115e-08 | `0x1.36p-25` = 3.608875e-08 | 600 / 599 | −1 / +1 | 323.2 / 316.4 | CERTIFIED |
| B | `0x1.c94p-25` = 5.323091e-08 | `0x1.d2ap-25` = 5.432230e-08 | 600 / 599 | −1 / +1 | 390.4 / 395.3 | CERTIFIED |

- **[NUM]** The realized brackets run from −1.030 % to +1.007 % of pred (#A) and from −1.010 % to +1.020 % (#B).
- **[NUM]** The ratio dgeev/$\lambda^*$ is bounded by [modulus ∓ half-ulp of the printed value] divided by [hi, lo], rounded outward: [1.2875, 1.3141] for #A and [2.4310, 2.4810] for #B. This is a one-line Python computation from the values in `bracket.csv`. `bracket_summary`'s "factor" field is dgeev/pred (1.300 and 2.456), not dgeev/$\lambda^*$.
- **[DER, premises T0 + L1 + same-bit gate]** Each setting's exact companion matrix has exactly one positive real eigenvalue, and it lies in the stated interval.

**Inside/outside test (PREREG P5).**
- #A: the `dgeev` modulus 4.646556e-08 is greater than $\lambda_{\rm hi}$, so it is **OUTSIDE**. `dgeev` also reports the wrong type (IMAG instead of the forced positive real eigenvalue).
- #B: the `dgeev` modulus 1.320616e-07 is greater than $\lambda_{\rm hi}$, so it is **OUTSIDE**. The type (REAL) is right, but the modulus is off by about 2.4×.

## 5. Consequences for the drafts (no draft or register text is edited here)

- **B4K-19** (cause of the rule (a) FAIL at (0.90,0.1,60)) can now be stated as follows. The FAIL is attributable to a `dgeev` floating-point split-type error on the exact exported matrix, because the T0-forced positive real eigenvalue is certified at $\approx3.57\times10^{-8}$. **The FAIL remains counted as a FAIL** in the step-3b rule (a) tally.
- **B4S-03** (largest archived $l=0$ Re $\lambda$ = 1.320615e-7 at (0.30,0.1,60)): on this matrix the number is a `dgeev` overestimate, by a factor of 2.43–2.48, of the unique positive real eigenvalue. The B4S-03 verdict (consistent with 0 against a growing threshold of 1e-3) is not affected and is not re-adjudicated.
- **Register entries a downstream register task should touch:** B4K-19 (attribution, still a FAIL, same-provider review only), B4S-03 (magnitude caveat), and any B4K entry stating that the (0.90,0.1,60) FAIL is unattributed or that the B4S-03 magnitude reproduction is open (the step-3b open question). With this step, every N=599 setting with $n(K_0^{\rm fl})=1$ at which a bracket was attempted (0.474, 0.90, 0.30) is certified. This report does not edit the register.

## 6. N3 scope

*The result concerns two specific rounded finite matrices $(K_0^{\rm fl},G)$ exported by the unchanged B4s code at $(0.90,0.1,60)$ and $(0.30,0.1,60)$, $l=0$, $N=599$, and LAPACK `dgeev` (Accelerate) on this machine as recorded in step 3b. It says nothing about the continuum problem, $l\ge1$, nonlinear stability, other models, or the foundational hypothesis.* The brackets locate an eigenvalue of the **floating** pair, which is created by the rounding of the kernel. They say nothing new about the exact-kernel target pair, whose count $P=0$ was certified in step 3b.

## 7. Model-assumptions register (neutrality §3, for the assessed object)

| property | role |
|---|---|
| physical ontology | NOT APPLICABLE (a finite-matrix computation; no physical claim) |
| mathematical model | INHERITED: the B4s discrete $l=0$ linearization, $\ddot X+G\dot X+KX=0$ |
| discretization | COMPUTATIONAL: $h=0.1$, $r_{\max}=60$, $N=599$ (B4s, unchanged) |
| regulator / cutoff | COMPUTATIONAL: finite $r_{\max}$ |
| boundary conditions | COMPUTATIONAL: as in the B4s export (unchanged) |
| floating-point kernel splitting | COMPUTATIONAL: the object being bracketed exists only because of rounding |
| precision | exact rationals for signs (Fraction/Bareiss); dyadic end points, 12 bits; `dgeev` double precision (frozen step-3b values) |
| excitation ladder | X0 radial ansatz (inherited); X3 not addressed by this step |
| result type | a finite-matrix certification (location of one eigenvalue), not a stability result |

## 8. Deviations

- **D1 (none operational).** Neither end point was killed or re-run. The concurrency was 2 workers per command, and the two commands ran one after the other.
- **D2 (clarification, not an edit).** PREREG P4(i) says "up to the standard companion identity". The identity is an exact equality (§2.1). The frozen file was not changed. An attempted wording fix before hashing failed to apply, so the recorded hash is that of the file as it exists.
- **D3.** `dgeev`/`floating_split` was not re-run (PREREG P3 allows this). The dgeev values are the frozen step-3b values for the same bits.

## 9. Open questions

- **[OPEN_QUESTION]** This step does not explain why Accelerate `dgeev` misplaces these near-zero clusters by factors of 1.3–2.5. A backward-error bound (a pseudospectrum of the near-defective $0$ cluster) would make it quantitative.
- **[OPEN_QUESTION]** A cross-provider review of steps 3b and 3c is still pending.

## 10. Reproduction

From the repository root:

```
sh sim/lab/b4k/run_step3c.sh prep     # ~4 s
sh sim/lab/b4k/run_step3c.sh A        # ~325 s (two parallel workers)
sh sim/lab/b4k/run_step3c.sh B        # ~400 s
sh sim/lab/b4k/run_step3c.sh finish
```

The hashes of committed outputs and uncommitted scratch exports and evaluation JSON are in `data/lab/b4k/step3c/SHA256SUMS.txt`.

**Repository check:** `make verify` was run on a scratch copy of the final tree. Summary line: see §11.

## 11. make verify

`make verify` was run on an rsync copy of the working tree in `$LAB_SCRATCH/verify_copy`, excluding the scratch area and `.lab`. It exited 0 with `SUMMARY: 30 passed, 0 failed`. The copy was taken after all code and data files of this step were final. The only later change is this report's text (the §5 wording and this paragraph), and no check reads it. `make replay-check` and `make stage0-verify` were not run, because this change cannot affect them (new files only, under `sim/lab/b4k`, `data/lab/b4k/step3c` and `research/`). The runner runs them at integration.
