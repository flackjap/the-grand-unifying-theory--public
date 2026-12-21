# B4k step-3c re-execution (t1221-0eef92): report

**Governing verdict (PREREG R5, rule 3): NOT-DETERMINED (operational).** 0 items DIFFERS, 12 IDENTICAL, 6 NOT-DETERMINED. Phase `B` hit the sealed 540 s per-phase cap and was killed, so the #B bracket evaluations produced no output. The prep-derived items and every #A item reproduced identically.

Preregistration: `PREREG.md`, SHA-256 `ab6d36f825dc54ff11ad929f091cee803572e4f7192016203ce37e8478109fef` (`PREREG.sha256.txt`), sealed before the first phase. The driver re-checked that hash at the start and end of all four phases, and every check passed (`runs.json`). Record: `data/lab/b4k/reexec_step3c-t1221-0eef92/`. Code: `sim/lab/b4k/reexec_step3c_t1221-0eef92/{run_phase.py,compare.py}`.

Labels: ESTABLISHED, MODEL_ASSUMPTION, DERIVATION, NUMERICAL_OBSERVATION (with command), OPEN_QUESTION. Unless a statement says otherwise, its **scope (N3)** is: the committed step-3c pipeline, run on this host and toolchain, on the two exported finite rational matrix pairs of the discrete $l=0$ M-FLS linearization at $(0.90,0.1,60)$ [#A] and $(0.30,0.1,60)$ [#B], $N=599$.

## 1. Question and pre-stated conditions

The question was whether re-executing `sh sim/lab/b4k/run_step3c.sh prep|A|B|finish` reproduces `data/lab/b4k/step3c/{bracket.csv,checks.csv,summary.txt}` and the recorded scratch hashes. Success and failure conditions, the binding items I1–I8 and C1–C3, the timing exclusion list T1–T6 and the ordered verdict rule are fixed in PREREG R0–R5. None of them was changed after a phase started.

## 2. Execution (NUMERICAL_OBSERVATION; commands `python3 -I sim/lab/b4k/reexec_step3c_t1221-0eef92/run_phase.py prep|A|B|finish`, one foreground command each, in order)

| Phase | UTC start → end | Wall s | Exit | Timed out | Cap s |
|---|---|---|---|---|---|
| prep | 11:31:58 → 11:32:03 | 5.1 | 0 | no | 540 |
| A | 11:32:07 → 11:40:54 | 526.5 | 0 | no | 540 |
| B | 11:41:04 → 11:50:04 | 540.1 | −9 (SIGKILL by driver) | **yes** | 540 |
| finish | 11:50:10 → 11:50:11 | 0.2 | 0 | no | 428.3 (remaining of 1500 total) |

- NUMERICAL_OBSERVATION (`run_phase.py A`, `stdout_A.txt`): the #A evaluations took 526.1 s (lo) and 514.8 s (hi). The archive recorded 323.2 and 316.4 s, so this host was about 1.6× slower. The host load average was about 5 on 8 cores (`uptime` before phase B). The toolchain was Apple M2, macOS 26.6.2, Apple clang 21.0.0, Python 3.14.8 and Accelerate (`toolchain.txt`). The task assumption that each phase would fit under 10 min held for A only, with 13.5 s to spare. It did not hold for B under the sealed 540 s cap.
- NUMERICAL_OBSERVATION (`run_phase.py B`, `stdout_B.txt`, `runs.json`): both #B workers started and neither finished within 540 s. The driver killed the process group, so the certifier's own 570 s kill never fired. `finish` then recorded #B as `NOT RUN (operational): no evaluation output`. Under PREREG R3 and the OD-013 lesson this is an operational outcome. **It is not evidence for or against the #B bracket.**
- NUMERICAL_OBSERVATION (`shasum -a 256 -c` on the first three lines of `data/lab/b4k/step3c/SHA256SUMS.txt`, before and after; `archive_check_before.txt`, `archive_check_after.txt`): `bracket.csv: OK`, `checks.csv: OK`, `summary.txt: OK` both times. The committed archive is byte-unchanged. All runner output went to `$LAB_SCRATCH/reexec_t1221/` via `B4K3C_OUT`, `B4K3C_SCRATCH` and `TMPDIR`.

## 3. Per-item results (NUMERICAL_OBSERVATION; command `python3 -I sim/lab/b4k/reexec_step3c_t1221-0eef92/compare.py` → `verdicts.csv`, `cmp_*.txt`)

| Item | #A | #B | Produced by |
|---|---|---|---|
| I1 pencil self-test PASS (checks row + summary line) | IDENTICAL (all) | — | prep |
| I2 dyadic end points (hex and decimal) | IDENTICAL | IDENTICAL | prep/finish |
| I3 matrix gate MATCH | IDENTICAL | IDENTICAL | prep |
| I4 export SHA-256 (`1b14b1d4…181c` / `cf2ca27f…db01`) | IDENTICAL | IDENTICAL | prep |
| I5 `n_neg` lo/hi and `sign detQ` lo/hi | IDENTICAL (600/599, −1/1) | NOT-DETERMINED | A / B |
| I6 outcome | IDENTICAL (CERTIFIED) | NOT-DETERMINED | A / B |
| I7 unique positive real eigenvalue location | IDENTICAL ($[3.536115\times10^{-8}, 3.608875\times10^{-8}]$) | NOT-DETERMINED | A / B |
| I8 frozen `dgeev` modulus vs location | IDENTICAL (OUTSIDE, IMAG, $4.646556\times10^{-8}$) | NOT-DETERMINED | A / B |
| C1 `checks.csv` byte identity | IDENTICAL (`668f5f82…955a`) | | prep/finish |
| C2 `bracket.csv` non-T1 cells | row A IDENTICAL | row B NOT-DETERMINED | |
| C3 `summary.txt` after T2 mask | lines 1–5 IDENTICAL | line 6 (BRACKET #B) NOT-DETERMINED | |

DERIVATION (premises: PREREG R5 as sealed, the table above). No item is DIFFERS, so rule 2 does not apply. Six items are NOT-DETERMINED, so rule 3 gives **NOT-DETERMINED**. Rules 4 and 5 (REPRODUCED-*) cannot apply.

Implementation note (DERIVATION from PREREG R3): C2 and C3 span both settings. `compare.py` applies the R3 phase rule row by row and line by line, and an item is DIFFERS if any determined row differs, else NOT-DETERMINED. This was coded after phase A's output had been seen. It cannot change the verdict: if C2 and C3 were treated as wholly NOT-DETERMINED, or wholly compared, rule 3 would still give NOT-DETERMINED, because I5–I8 #B are NOT-DETERMINED and nothing determined differs.

## 4. Timing diagnostics, beside the verdict and not folded into it (R4; `cmp_scratch_hashes.txt`, `cmp_bracket.txt`, `cmp_summary.txt`)

- T1/T2: #A `seconds_lo/hi` were 323.2/316.4 → 526.1/514.8. #B: 390.4/395.3 → −1.0/−1.0, the placeholder for no evaluation output.
- T3/T4/T6: the hashes of `gate.json`, `peval_w900_*.json` and `eval_w900_*.json` differ from the recorded ones, as R2 predicts, because these files carry `seconds`. The `*_w300_*` JSON files are absent because phase B was killed. The regenerated `bracket.csv` and `summary.txt` hashes differ (T6). `checks.csv` and both `k0_export_*.txt` hashes are equal.
- No field outside T1–T6 was reclassified.

## 5. Bearing on draft-cited entries B4K-29 … B4K-34 (restricted to binding fields)

The mapping is by binding field only. Their classifications were read from the D1 r10 table (`docs/lab/D1_R10_REPORT.md:23–28`). I did not re-read each entry's full text in this task.

- **#A fields (gate, export hash, end points, `n_neg` 600/599, `sign detQ` −1/+1, CERTIFIED, interval, OUTSIDE)** were re-executed and reproduced identically on this host (NUMERICAL_OBSERVATION, §3). This bears on whichever of B4K-29 … B4K-34 rest on the #A bracket.
- **#B fields (`n_neg`, signs, CERTIFIED, interval $[5.323091, 5.432230]\times10^{-8}$, OUTSIDE)** are **not determined** by this re-execution (OPEN_QUESTION). Their reproduction gap stays open. The #B prep-level items (end points, gate MATCH, export hash `cf2ca27f…`) did reproduce.
- B4K-31 and any entry resting on the OUTSIDE classification: the step-3b `dgeev` magnitudes and types are frozen inputs hard-coded in `certify_step3c.py`. They were not re-run. For #A, "reproduced" means only that the newly re-certified bracket, compared against frozen numbers, again classifies the frozen modulus as OUTSIDE.
- B4K-32 and B4K-33: the cluster-correspondence premise (MISSING-PREMISE in D1 r10) is not addressed here (OPEN_QUESTION, unchanged).
- The cross-provider re-implementation of step 3c is not re-adjudicated.

## 6. Proposed §10.4 row G3 wording (for a later report task; no publication file edited)

> **G3 (B4k step 3c) — partially closed; OPEN_QUESTION for #B.** A pre-registered re-execution of the committed pipeline (`run_step3c.sh prep|A|B|finish`, task t1221-0eef92, PREREG SHA-256 `ab6d36f8…`) on an Apple M2 host reproduced identically the pencil self-test PASS, both dyadic end-point pairs, both matrix gates (MATCH) and both export SHA-256 values (`1b14b1d4…`, `cf2ca27f…`), `checks.csv` byte for byte, and for (0.90,0.1,60) the signs `n_neg` 600/599, `sign detQ` −1/+1, the CERTIFIED outcome, the interval $[3.536115, 3.608875]\times10^{-8}$ and the OUTSIDE classification of the frozen `dgeev` modulus. The (0.30,0.1,60) evaluations exceeded the sealed 540 s phase cap on that host (about 1.6× slower than the archive) and were killed. Governing verdict: NOT-DETERMINED (operational), with 0 differing binding fields. The (0.30,0.1,60) bracket fields remain re-execution-open. Status of B4K-29 … B4K-34 unchanged.

## 7. What this record does not claim

It makes no statement about the continuum, other settings or $N$, nonlinear or dynamical stability, other model classes or the foundational Dynamic-Space Hypothesis. It does not say the #B bracket is wrong or unreproducible: a timeout is not evidence (OD-013). It changes no register status and edits no technical report, claims register or article. It does not re-derive Corollary T0 or the pencil construction (DERIVATION premises inherited from the committed step-2/3c code, unchanged).

## 8. Model assumptions register (neutrality §3; no model introduced, the existing one re-executed)

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Two-field M-FLS $(\sigma,\psi)$ continuum model, as in Phases A–B | `IMPOSED` | neutrality standard §4.1 |
| Mathematical model | $l=0$ linearization about the stationary soliton, quadratic pencil $Q(\lambda)=\lambda^2 I+\lambda G+K_0$ | `IMPOSED` (linearization) + `DERIVED` (pencil from the committed export) | `certify_step2.py` `pencil_matrix` |
| Discretization | Radial finite differences, $h=0.1$, $N=599$ | `COMPUTATIONAL` | `export_k0.cpp`, PREREG_STEP3C |
| Regulator / cutoff | Finite box $r_{\max}=60$ | `COMPUTATIONAL` | idem |
| Boundary conditions | Dirichlet box as in the committed export | `COMPUTATIONAL` | idem |
| Other numerical choices | Exact rational (Fraction) Bareiss band inertia on dyadic $\lambda$; `BRACKET=1.01`, `LAM_BITS=12`; frozen step-3b `dgeev` values as inputs; Accelerate LAPACK in the export; 540 s/1500 s caps (this task) | `COMPUTATIONAL` | `certify_step2.py`, `certify_step3c.py`, PREREG R1 |
| Excitation ladder X0–X5 | X0 spherical $l=0$ ansatz · X1 existence under ansatz from prior B4s/B4k work (not re-assessed) · X2–X5 not addressed | | |
| Geometric facets | dimensionality, background metric `IMPOSED`; no geometric claim | | |
| Result type | Reproduction check of a committed computation (no existence, stability or formation result) | | |
| Scope sentence (N3) | "This result holds for the committed step-3c pipeline on the two finite $N=599$ matrix pairs at (0.90,0.1,60) and (0.30,0.1,60), on this host." | | |

## 9. Repository checks (summary lines only)

- `make verify`: SUMMARY: 30 passed, 0 failed.
- `make replay-check`: REPLAY REGRESSION CHECKS: 82 passed, 0 failed; BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed; corruption control exited with status 1 as required.
- `make stage0-verify`: VERIFIED OK, both optimization levels.

## 10. Reproduce

```sh
python3 -I sim/lab/b4k/reexec_step3c_t1221-0eef92/run_phase.py prep   # then A, then B, then finish (remove runs.json first)
python3 -I sim/lab/b4k/reexec_step3c_t1221-0eef92/compare.py
```
A re-run on a faster or less-loaded host, or one with a cap sized from the measured 526 s, would be a separate preregistered task. The cap is not changed here (OPEN_QUESTION: whether #B reproduces).
