# PREREG — B6d algebraic-error closure, stage 5a (task t1226-4862d7)

Sealed **before** any certificate evaluation in this task. SHA-256 and UTC seal time are in `PREREG.sha256.txt`. At sealing, the certificate binaries `algb2`, `algb` and `qdiag` have only been compiled (in `$LAB_SCRATCH/s5a/bin`); none has been executed. Nothing above the freeze line at the end may be edited after sealing; amendments go below it and are hashed separately.

**Non-blindness disclosure.** Before sealing, the committed estimator of C2 was recomputed in floating point from committed ladder strings only (no certificate tool): $100\lvert X_3-1\rvert = 1.88081172\ldots$, $X_3>1$, exact margin $\approx 0.0191883$ pp. The task text and the synthesis (t1225-35a8c1) already state the margins and the largest earlier certified $B_{tot}$ ($8.464364\times10^{-3}$ pp). Earlier bounds for related cells (stage 2: G_h32 R0=36 X2, $B_{tot}=3.636\times10^{-4}$ pp) are known. The rule below is therefore not blind to the likely size of the outcome.

## 1. Question and conditions

For each cell below let $\sigma^*$ be the exact solution of the committed discrete σ system ($\psi$ frozen, stage-1 PREREG §1) and $\hat\sigma$ the committed stopped SOR iterate (cap $10^6$, max-update $<10^{-11}$). Is a rigorous bound $B$ on $|X(\hat\sigma)_{\rm fl}-X(\sigma^*)|$ (in pp; algebraic error plus floating-point evaluation error) strictly below the committed margin?

**Success (this stage):** C1 and C2 each receive exactly one §4 verdict from committed scripts and raw outputs; every §5 control gives its expected outcome; tool sources hash-identical to the committed versions; a measured-throughput projection for C3 is recorded; PREREG hash unchanged at the end.
**Failure:** any certificate evaluation before the seal; any post-seal edit above the freeze line; any change of tool, threshold, margin, verdict rule or control that could add a certificate; a bound reported for a solve whose regenerated iterate does not reproduce its committed strings.

## 2. Cells (read from committed files)

| id | grid (Lrho, Lz, h, Nr×Nz) | R0 | exterior rows | quantity | committed value | threshold | margin (committed) | verdict row |
|---|---|---|---|---|---|---|---|---|
| C1 | G_ref (64, 80, 0.25, 256×641) | 36 | origin-centred (stage 2a) | $100(X_2-1)$ | 1.08661 % | 1.1 % (HOLDS needs value < 1.1) | 0.013390035 pp | `data/lab/b6d/stage2/verdict.csv:107` (`bound,G_ref,36,X2,,1.08661,,0,1.1,0.013390035,HOLDS,`); signed row `:13` (`cell,G_ref,36,X2-1_pct,1.0751177,1.08661,-0.011492236,...`) |
| C2 | G_r80 (80, 80, 0.25, 320×641) | 24 | two-centre Robin (stage 2b, `bc=two`) | $100\lvert X_3-1\rvert$ | 1.8808 % | 1.9 % (HOLDS needs value < 1.9) | 0.0192 pp (= 1.9 − 1.8808) | `data/lab/b6d/stage2b/verdict.csv:37` (`Q1-cell,X3,G_r80,24,1.8808,1.9,HOLDS`) |
| C3 | G_h16 (64, 80, 0.16, 400×1001) | 36 | origin-centred | $100(X_2-1)$ | 1.0881538 % | 1.1 % | 0.011846221 pp | `data/lab/b6d/stage2/verdict.csv:113`; signed row `:43` |

Estimators (verbatim, `sim/lab/b6d/stage2/run_stage2.py:684-689,776-789`; identical in `sim/lab/b6d/stage2b/run_stage2b.py:321-339`): $X_2=F_{raw}(R_0)/F_m$, $F_m=\mathrm{tail}(R_0,0,C)-\mathrm{tail}(R_0,L_r,C)$; $X_3=D_1/F_{ext}(R_0)$, $D_1=-(EQ(R_0+1)-EQ(R_0-1))/2$, $EQ(R)=(E_{tot}(R)-2E_1)-(1-C/R)\,\omega\,(Q_{tot}(R)-2Q_1)$.

**σ-dependent inputs and solves.** C1: $F_{raw}$ of one solve (G_ref two R=36); $F_m$, $C$, $L_r$ σ-independent. C2: $E_{tot}$ at R=23 and R=25, $F_{ext}$ at R=24 (three two-centre solves); $E_1$ cancels in $D_1$; $Q_{tot}$, $Q_1$, $\omega$, $C$ are σ-independent and enter as committed strings. C3: $F_{raw}$ of G_h16 two R=36.

**Committed ladder rows (cap 1000000) whose strings must be reproduced** (fields `E_tot, F_ext, F_raw` `%.15e`; `n`; `max_update, res_max` `%.6e`):

| solve | file:line | E_tot | F_ext | F_raw | n | max_update | res_max |
|---|---|---|---|---|---|---|---|
| C1 `ref_two36` | `data/lab/b6d/stage2/ladder.csv:99` | 4.929355810358880e+01 | -3.985556313806263e-02 | -3.423958926103741e-02 | 19138 | 9.997669e-12 | 6.394993e-10 |
| C2 `S1_R23` | `data/lab/b6d/stage2b/ladder.csv:65` | 4.853627702602572e+01 | -9.763716638087022e-02 | -9.373604616242270e-02 | 22145 | 9.999890e-12 | 6.397443e-10 |
| C2 `S1_R24` | `data/lab/b6d/stage2b/ladder.csv:67` | 4.861278792512478e+01 | -8.923609998003798e-02 | -8.534550863173292e-02 | 21690 | 9.999002e-12 | 6.397143e-10 |
| C2 `S1_R25` | `data/lab/b6d/stage2b/ladder.csv:69` | 4.868805341245313e+01 | -8.197470374974798e-02 | -7.809503553781219e-02 | 21353 | 9.996448e-12 | 6.395240e-10 |
| C2 single0 (constants only) | `data/lab/b6d/stage2b/ladder.csv:63` | 2.535981654642023e+01 | | | 19722 | | |
| C3 `h16_two36` | `data/lab/b6d/stage2/ladder.csv:19` | 4.929375182285298e+01 | -3.985623945528858e-02 | -3.425436320628967e-02 | 40892 | 9.998447e-12 | 1.561774e-09 |

C1 additionally: `Q_tot` 6.018199848099460e+01, `Lr` 63.7500000000, `S1_omega` 0.66396832057552546, `S1_C_1d` 2.0180292287576234 (same line). C2 `Q_tot` strings (R=23, 25: 6.025770795392008e+01, 6.020791522644986e+01; single0 3.009242605594687e+01) are used as committed.

## 3. Certificate routes (tools unchanged)

Tool sources are used **in place, unmodified**; their SHA-256 must equal the committed values (checked before and after the runs):
`sim/lab/b6d/alg_bound_s2_t1225-03ddfb/algb2.cpp` `de89d8f03651403a650340b39ffd46c043c03fcce70217da6eea89b79f602924`; `.../qdiag.cpp` `ad84d2f7e81472bf9ba49e3d3adde48f4b93c3610d7a8aace97285f93d9c0cfb`; `sim/lab/b6d/alg_bound_t1224-4a0c60/algb.cpp` `74c4f5d1287a989d487b2e0081089f25a1879ff0a0034d1851a7762b7cd3f04d`; solvers `sim/lab/b6d/e7_two_body_b6d.cpp` `2f876b86…b4a4`, `sim/lab/b6d/stage2b/e7_two_body_b6d_bc2.cpp` `6e55f910…72f5`; combiners `run_algb2.py` `41872d25…12f0`, stage-3 `combine.py` `084828f4…a0b3`. Build: `g++ -O3 -std=c++17 -Wall`, default `-ffp-contract` (stage-1 deviation D4), binaries in scratch.

**C1 (stage-2 route).** Runs: `algb2 64 80 0.25 two 36` (→ `ref_two36.txt`), `ALGB_GRADCHECK=1 algb2 64 80 0.25 two 36` (→ `GC_ref_two36.txt`), `qdiag G_ref 64 80 0.25 36` (→ `qdiag_ref_two36.txt`). Combination: the committed stage-2 combiner `run_algb2.py` is loaded from its unmodified file and specialised by exact, counted textual substitutions of its cell/solve tables only (solve key `ref_two36` ← ladder line 99; cell `S2` ← G_ref, `vline=107`, `dline=13`, `mline=107`; the GRADCHECK file loop and the `cell_x("S2")` solve name). No certificate formula, rounding rule, completeness rule, premise check, control or verdict rule is substituted. **Q_tot handling (stage-3 rule 1, t1225-91c627 PREREG §3):** $X_2$ does not use $Q_{tot}$; `Q_tot` is removed from the tool-REPRO comparison (`FIELDS`) and is instead byte-compared with field 17 of the single `CK,` line of the qdiag output (field 2 = `1`, field 3 = `two`, field 13 = `36.0000`); the tool's own `Q_tot` is an INFO row. Additionally the stage-3 raw-record validator `validate_cert(…, "algb2", (256, 641))` must accept both C1 files (fail-closed; can only remove certificates).

**C2 (stage-1 route, stage-3 exact-rational implementation).** Runs: `algb 80 80 0.25 two R two` for R = 23, 24, 25 (→ `S1_R23/24/25.txt`), `ALGB_GRADCHECK=1 algb 80 80 0.25 two 24 two` (→ `GC_S1_R24.txt`). Combination: the stage-3 function `combine.s1()` (exact rational arithmetic, outward rounding, evidence validation, completeness, byte reproduction, premises, controls (i)–(iii), GRADCHECK gate, ratio-monotonicity check, F evaluation allowance `F_EVAL_UNCERT = 1e-10` inherited as MODEL_ASSUMPTION from stage-3 PREREG §4) loaded from its unmodified file and specialised by exact, counted substitutions: grid id `G_h16`→`G_r80`; ladder lines 45/47/49/43 → 65/67/69/63; `DIMS_S1` → (320, 641); verdict row `stage2b/verdict.csv:34`/`1.9263` → `:37`/`1.8808`; the margin orientation for a HOLDS cell, $m = 1.9 - 100(X_3-1)$ (with $X_3>1$ required), and the enclosure-side assertion `hi < 1.9`; the committed margin check becomes $|m-(1.9-1.8808)|\le 5\times10^{-5}$ (half a unit of the committed `%.4f` string); the seal file. **Disclosed limitation:** `data/lab/b6d/stage2c/tolerance.csv` has no G_r80 row, so (a) the derived-string check `X3_1e-11` is replaced by the `%.4f` verdict-string check alone (which `s1()` also performs) plus equality of the X3 values from committed and regenerated strings, and (b) the stage-3 proxy falsification test (iv) ($B_{tot}\ge|dX_3|_{10^{-11}\to10^{-13}}$) has no input; it is recorded as NOT AVAILABLE (not a pass). Neither is a premise of the bound (stage-1 REPORT §3: the bound rests on Lemma 1, Corollary 2, Proposition 3 and the reproduction).

**C3.** Not run in this stage (by design). Only the projection of §6.

## 4. Verdict categories (unchanged from stage 1)

- **BOUND-BELOW-MARGIN**: all premises, reproductions and gating controls pass, and $B_{tot}<m$ (exact rational, $B$ rounded up, $m$ rounded down).
- **BOUND-EXCEEDS-MARGIN**: as above but $B_{tot}\ge m$. Not decided by this bound; **not** evidence that the committed verdict is wrong.
- **NOT-CERTIFIED**: a premise failed (unassigned row, positive off-diagonal, non-positive diagonal, barrier not certified, norm barrier not certified, σ outside [0,1]), a committed string was not reproduced byte for byte, evidence incomplete or invalid, or a gating control failed.
- **NOT-RUN (operational)**: a required process not started (gate), alarmed, crashed or exited non-zero. Never a verdict.

## 5. Controls (all gating unless marked)

(i) assembly vs solver residual; (ii) manufactured-solution componentwise tests (3 cases) and MMS-DWR tests per functional; (iii) negative controls: shifted barrier, understated norm, half barrier must be rejected; DWR sign flip where discriminating (non-discriminating = stated limitation); GRADCHECK of E_tot/F_ext/F_raw identities with the linear-only negative control rejected (C1: `GC_ref_two36` F; C2: `GC_S1_R24` E and F); ratio-monotonicity check over 300 random box points; (iv, non-gating) C1: $B_{tot}$ vs committed cap-5000→converged `delta_pp` (`verdict.csv:13`) and certified $v_{max}$ vs `sigma_err_est`; C2: NOT AVAILABLE (above). **Combiner fail-closed regression** (new script `regress5a.py`, run on scratch copies of the raw evidence): baseline must reproduce the committed verdicts; every mutation (at least: one REPRO digit per main file; Q_tot CK digit; barrier `ok=0`; positive off-diagonal count; WALL removed; GRADCHECK file removed or a pass flag 0; MMS pass 0; NEG rejected 0; exit=1 in the status file; status file missing) must leave the affected cell not BOUND-BELOW-MARGIN, with exit-status and gate mutations giving NOT-RUN. If any control fails, the affected verdicts are NOT-CERTIFIED. MMS cases exist for both routes and are included in (ii).

## 6. Runtime gate, caps, drop rule; C3 projection

Invocation end $T_{end}$ = 2026-12-26T09:10:00Z (conservative). One foreground batch runner `run_s5a.sh` starts all six processes of C1 and C2 plus qdiag in parallel, each under `perl alarm 1200` (per-process cap 20 min), and writes the stage-3 status-record format (`<name> exit=<rc> start=<UTC> end=<UTC>`, one `GATE` line, `S1 start/end`). **Gate:** the batch starts only if $T_{end}-t_{now}\ge 35$ min (same arithmetic as stage 3). **Total compute cap:** ≈25 min wall: the batch is bounded by the 20-min alarm; no second batch of certificate runs is started except an identity re-run for a disclosed reason. **Drop rule:** if the gate fails, the whole batch is not started and C1, C2 are NOT-RUN (operational); an alarmed or crashed process makes the cell(s) depending on it NOT-RUN. A dropped cell is never a verdict.

**C3 projection (HYPOTHESIS, recorded, not run):** per-process wall of `algb2` on G_h16 R=36 projected from the measured C1 wall $t_1$ as $t_1\cdot (N_{h16}/N_{ref})\cdot(n_{h16}/n_{ref})$ = $t_1\cdot(400400/164096)\cdot(40892/19138)$, cross-checked with the stage-2 G_h32 and G_r52 walls. Stage 5b needs a checkpoint port of `algb2` if the projected wall exceeds 1800 s (a single foreground window comfortably inside one 60-min invocation with gate and combination).

## 7. Coverage statement rule

Coverage consequences are stated under the synthesis's sealed rule (t1225-35a8c1 PREREG §3.4): a certified cell covers only its own verdict row; a HOLDS aggregate is covered only if all its constituent cells are certified; a FAILS aggregate needs one certified exceeding cell. The stage-2 origin X2 HOLDS aggregate (`stage2/verdict.csv:117`, 12 constituents) remains uncovered unless all 12 are certified. No status is promoted; wording proposals are not applied.

---- FREEZE LINE (nothing above may change after sealing) ----
