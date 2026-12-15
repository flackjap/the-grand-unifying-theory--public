# PREREG — E2 Section 6 audit (task D2 r14 + D1 r9, 2026-12-15)

Written and hashed **before any ensemble run**. The only executions before this file was hashed were (i) the build and run of the unmodified historical program `sim/e2_poisson_causal_network.cpp` in the scratch area (it reproduces the document's printed tables), and (ii) nothing else. No reimplementation run, no seed other than the archived ones, has been executed.

## 1. Question

Which statements of historical phase E2 (`docs/Faza_E2_Kauzalna_Mreza_i_Lorencova_Simetrija.md`, `sim/e2_poisson_causal_network.cpp`) survive (1) exact re-execution at the archived seeds, (2) a seed ensemble measuring whether the archived single-seed numbers are typical, (3) the literature classification of the C1 novelty matrix (rows R3a–R3d, §12/§13 governing)? Which ingredients are supplied rather than recovered?

## 2. Reimplementation and control (step b)

- Reimplementation: `sim/lab/d2_section6/e2_reimpl.cpp`, a seed-parameterised copy of the three historical test functions. Algorithms, constants, RNG (`std::mt19937_64`, `std::uniform_real_distribution<double>`), the order of RNG draws and the print formats are those of the historical source. The only change is that the seed of each test is a command-line argument. An ensemble member with seed `s` is the historical test with its archived seed replaced by `s`; all sub-tests of a test consume one RNG stream in the historical order.
- Archived seeds: E2-1 `20261122`, E2-2 `987654321`, E2-3 `314159265`.
- **Control rule.** For each test T, run the reimplementation at the archived seed and compare every printed number with (i) the output of the historical binary compiled from the unmodified source in `$LAB_SCRATCH` and (ii) the tables of the historical document, at the printed digits (string equality after the historical `printf` format). **REPRODUCED** iff every number matches both; otherwise **NOT-REPRODUCED**, and T's ensemble inference is not used.
- Same compiler and host for both (Apple clang, arm64); flags `-O3 -std=c++17` (historical compile line). A second build at `-O2` of the reimplementation is compared as a robustness check (reported, no verdict).

## 3. Ensembles (step c)

- Seeds: `1, 2, …, 400` for each of E2-1, E2-2, E2-3 (K = 400 per test). The archived seeds are not in this list. No seed is dropped or added after results are seen. A seed whose run fails is reported as a failure; no replacement.
- Fallback (fixed now): if a timing run of seeds 1–8 of E2-3 indicates that 400 seeds would take more than 10 minutes of wall time on the available cores, E2-3 uses seeds `1..200` (K = 200). The choice is recorded in the run log before the full E2-3 run.

## 4. Statistics compared

Notation: SE = sample standard deviation over the K seeds / √K. For paired items SE is that of the per-seed difference.

| Test | Statistic | Archived value(s) |
|---|---|---|
| E2-1 | Poisson rest `<dt_+>`, `<dt_->`, rest ratio; boosted `<dt_+>`, `<dt_->`, boost ratio | 1.1915, 1.2048, 0.9889; 1.2544, 1.2517, 1.0022 |
| E2-1 | Lattice values (deterministic, no seed) | control only |
| E2-2a | `d_MM` at d = 2, 3, 4 (N = 2500), and `f_meas` | 1.9969, 3.0269, 4.0512 |
| E2-2b | `L_max` at τ = 20, 40, 60, 120 (N = 200, 800, 1800, 7200) | 23, 54, 80, 155 |
| E2-3 | per-seed mean of `Box_CS` over 100 trials for the four test fields | −1.8712, +0.0110, +0.0155, +0.0228 |

The E2-1 "boost-ratio statistic" is defined from the code (lines 46–70, 88–106): in each frame, for every event in the central box |t|,|x| ≤ 15 of a window |t|,|x| ≤ 30 (cut in that frame from a fixed count of 48400 uniform points in [−110,110]²), find the minimum coordinate time dt ∈ (0, 12] to an event in its strict timelike future with dx > 0 (resp. dx < 0); `<dt_±>` is the mean over events; ratio = `<dt_+>/<dt_->`.

## 5. Verdict rules

- **TYPICAL / ATYPICAL** (each archived single-seed number in §4): with p_lo = #(x_s < a)/K and p_hi = #(x_s > a)/K over the ensemble, **ATYPICAL** iff p_lo > 0.975 or p_hi > 0.975 (archived value outside the central 95%); otherwise **TYPICAL**. The empirical quantile (p_lo + ½·#ties/K) is reported.
- **CONSISTENT / INCONSISTENT** (ensemble mean vs expectation): **CONSISTENT** iff |mean − expectation| ≤ 3·SE; otherwise **INCONSISTENT**. Expectations:
  - E2-1: (a) E[boost `<dt_±>` − rest `<dt_±>`] = 0 (paired), (b) E[ln ratio] = 0 in each frame. Basis: a derivation (§6 of the analysis) that the boosted-frame window configuration has the same law as the rest-frame one, plus x → −x reflection symmetry.
  - E2-2a: E[f_meas] = f_0(d) = Γ(d+1)Γ(d/2)/(4Γ(3d/2)) at fixed N (C1 matrix §2.4 mapping from Surya Eq. (18)). The mean of `d_MM` − d is reported descriptively (no source expectation; C1 matrix OQ 7).
  - E2-2b: E[L_max | N] vs the truncated expansion 2√N + M_1 N^{1/6}, M_1 = −1.7711 (C1 matrix §2.5 / §12.1 R3b). An INCONSISTENT verdict means the o(N^{1/6}) remainder is resolved at this K and N; it is not by itself a verdict on E2.
  - E2-3: (i) the continuum value □φ at the apex (−2, 0, +0.0144, +0.0144), which the source gives as the l_k → 0 limit (C1 matrix R3c); (ii) the exact finite-setup expectation of the implemented estimator (fixed N = 576 i.i.d. uniform points in the past diamond of side 24 in null coordinates, ε = 0.08), computed by 2D Gauss–Legendre quadrature of the closed-form binomial expectation of the kernel (a derivation written in the analysis script); (ii) is an implementation control. (iii) rest-vs-boost paired difference of the massive wave, expectation 0 only if the estimator's mean were boost invariant on this truncated diamond; reported with a CONSISTENT/INCONSISTENT verdict against 0 and against the quadrature difference.
- **SUPPORTED / UNSUPPORTED / NOT-ASSESSED** (interpretive sentences of E2):
  - S1 "recovers exact Lorentz-invariant d'Alembertian" (code line 278; document §3, §4.3): **SUPPORTED** iff E2-3 control REPRODUCED and all four E2-3 ensemble means are CONSISTENT with □φ (rule (i)) and item (iii) is CONSISTENT with 0; otherwise **UNSUPPORTED** as worded, at E2's parameters.
  - S2 "naturally protects c_g = c_γ" (document §5): **UNSUPPORTED** if the E2 code contains no computation of propagation of two or more fields (checked by code inspection; the C1 matrix §2.7 reaches the same conclusion); **NOT-ASSESSED** otherwise.
  - S3 "no preferred frame" (document §1, §2; code header): scoped to the supplied sprinkling ensemble. **SUPPORTED** (as an ensemble property of the supplied measure in the finite window) iff E2-1 control REPRODUCED and E2-1 rules (a) and (b) are CONSISTENT; otherwise **UNSUPPORTED**. It is never read as a statement about physical spacetime.
  - The E2 everpresent-Λ row and any entanglement material: **NOT-ASSESSED** (out of scope).

## 6. Outputs

`data/lab/d2_report/section6/`: control comparison, ensemble CSVs, summary, verdict table, `SHA256SUMS.txt`. Commands in `sim/lab/d2_section6/README.md`.
