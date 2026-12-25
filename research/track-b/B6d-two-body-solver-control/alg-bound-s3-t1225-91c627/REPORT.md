# B6d algebraic-error closure, stage 3 (task t1225-91c627): S3 decided, S1 NOT-RUN (operational)

Preregistration: [`PREREG.md`](PREREG.md), SHA-256 `7e68597c…ae49`, sealed 2026-12-25T09:33:53Z (`PREREG.sha256.txt`). First bound evaluation started at 09:34:04Z (`data/lab/b6d/alg_bound_s3-t1225-91c627/runs.json`). The hash was re-checked unchanged at 09:37:40Z and again at the end (§9).
Tools: `sim/lab/b6d/alg_bound_s3_t1225-91c627/` (README with exact commands). Data: `data/lab/b6d/alg_bound_s3-t1225-91c627/`.

**Revision 1.** This revision answers review findings F1–F4 (`.lab/REVIEW.json`):
- F1: strict raw-record validation in the wrapper;
- F2: enforcement of process exit status, plus a foreground runner `run.sh`;
- F3: a normalized reproduction table;
- F4: wording and chronology.

The committed raw evidence of the sealed run is unchanged. All CSVs and `combiner_regression.txt` were regenerated from it with the revised combiner, at 10:17:37Z. **Both verdicts and every bound digit are unchanged.** The changes are disclosed as D5 and D6 in §6.

**Revision 2.** This revision answers the second review (`.lab/REVIEW.json`, findings F1–F4 of round 2, cited below as r2-F1 … r2-F4). The fixes, all inside `combine.py` and `regress.py`, are:
- r2-F1: absolute sums `E_abs` and `F_abs` are checked against the triangle inequality. This rejects understatement below $|J|$, up to allowances, but not a smaller understatement above that floor. The worst-case cost of the latter is bounded in §4 (qualified in revision 3, r3-F4);
- r2-F2: every MMS, MMS_DWR and GRADCHECK flag is checked against its own printed operands, using interval arithmetic over the serialization intervals;
- r2-F3: the S1 gate is recomputed from the parsed UTC stamps, invalid calendar values become evidence errors, and any combiner exception fails closed;
- r2-F4: the fresh-run claim is restricted and the S1-staging command is documented (§6 D6).

The committed raw evidence is unchanged. Re-running the revised combiner on it gives `repro.csv`, `premise_checks.csv`, `controls.csv` and `bounds.csv` **byte-identical** to the committed files. **Both verdicts and every bound digit are unchanged.** The regression control now has 66 mutations and reports 0 failures (§4). This revision is disclosed as D7 in §6.

**Revision 3.** This revision answers the third review (`.lab/REVIEW.json`, findings F1–F4 of round 3, cited below as r3-F1 … r3-F4). The changes are:
- r3-F1: each reported node count must equal `Nr*Nz` and the preregistered grid. That is 200×501 for S3 and 400×1001 for S1, applied to REPRO `(Nr,Nz)`, EVAL `Nr`, EVAL `N` and PREMISE `n`.
- r3-F2: every record must carry exactly the keys of its tool printf. The NEG_a, NEG_b and NEG_c barrier negative-control flags are recomputed from their printed operands, in both tool formats.
- r3-F3: the README and §6 D6 now restrict fresh-run comparison to the S3 rows. Full-file reproduction uses the complete original evidence set. Staging the committed S1 evidence next to a later S3 run is withdrawn: it correctly triggers the chronology diagnostic.
- r3-F4: the ratio bounds are now outward-rounded, the absolute-sum claim is qualified as a consistency check, and the ≈2.5e-10 pp propagation is written out (§4) and checked by a new script, `abs_sens.py`.

The changes are in `combine.py` (validator only), `regress.py`, `README.md` and two new scripts. The committed raw evidence, the solvers, the stage-1 and stage-2 tools, `run.sh` and `PREREG.md` are unchanged. The revised combiner reproduces all four committed CSVs **byte for byte**, and **both verdicts and every bound digit are unchanged**. The changes are disclosed as D8 (§6).

**Scope (N3).** Everything here concerns only the algebraic and floating-point evaluation error of the committed discrete σ systems of the M-FLS constrained adiabatic in-phase S1+S1 configuration: G_h32, origin-centred rows, R0=36 (S3), and G_h16, two-centre Robin rows, R0=24 (S1). It says nothing about discretisation, box, continuum or joint-limit error, the choice of exterior condition, other models, or the Dynamic-Space Hypothesis.

## 0. Result

| Cell | Quantity | Committed | Margin (rounded down) | $B_{alg}$ (up) | $B_{eval}$ (up) | $B_{tot}$ (up) | Enclosure of $100\lvert X_3-1\rvert$ (outward) | Verdict |
|---|---|---|---|---|---|---|---|---|
| S3 | $100\lvert X_3-1\rvert$, G_h32, R0=36, origin rows | 1.8918307 % | 8.169331939e-03 pp | 3.189328e-04 pp | 1.377e-06 pp | **3.203089e-04 pp** | [1.8915246672, 1.8921509770] % | **BOUND-BELOW-MARGIN** |
| S1 | $100\lvert X_3-1\rvert$, G_h16, R0=24, two-centre rows | 1.9263 % | — | — | — | — | — | **NOT-RUN (operational)** |

- [NUMERICAL_OBSERVATION; `combine.py` on `raw/`, see `commands_run`] For S3, every compared string reproduces under the preregistered rule (30 tool-REPRO and cell strings plus 3 solver-own $Q_{tot}$ strings; `repro.csv`). All premises and gating controls pass. $B_{tot}<$ margin by a factor of about 25, and the outward-rounded enclosure lies strictly below the 1.9 % threshold. *Scope:* the algebraic and evaluation error of the committed G_h32 R0=36 origin-row σ systems only.
- [NUMERICAL_OBSERVATION; `runs.json`, `raw/stamps_s1.txt`] S1: the runtime gate passed (51.83 min remaining ≥ 35 min). All three G_h16 certificate processes then reached the preregistered 1200 s alarm (exit 142) without output. Under PREREG §6 S1 is therefore **NOT-RUN (operational)**. This is **not a verdict on the cell**. It is neither evidence for nor evidence against the committed finite-grid EXCEEDED verdict (1.9263 %).
- [NUMERICAL_OBSERVATION] The S3 numbers are identical, at every printed digit, to the stage-2 values of row `S3` in `data/lab/b6d/alg_bound_s2-t1225-03ddfb/bounds.csv`. As PREREG §0 disclosed, this outcome was expected. The new content is the verdict under a rule fixed before this evaluation.

## 1. Question and conditions (fixed in PREREG before computing)

Is the certified bound $B$ below the committed margin for S3 and S1? Success and failure conditions are in PREREG §2. The verdict categories in PREREG §5 are unchanged from stages 1 and 2.

## 2. Derivation reuse (no new mathematics)

- [DERIVATION, reused unchanged; premises: Z-matrix $A$ with a positive barrier, i.e. a nonsingular M-matrix certificate; quadratic functional identities; rounding model $\gamma_n$] S3 uses the stage-2 framework without change: Lemma 1 barrier bound, the DWR adjoint bound with its certified remainder, and Proposition 5 corner propagation. The source is `research/track-b/B6d-two-body-solver-control/alg-bound-s2-t1225-03ddfb/REPORT.md` §3, implemented by the unmodified `run_algb2.py`, which `combine.py` imports as a module. The only change is the source of the regenerated string that is compared with the committed $Q_{tot}$ (§3 below). The committed $Q_{tot}$ strings of `stage2/ladder.csv` **do** enter the bound: the imported `cell_x` uses them in `EQ`/`EQF` for R=35 and 37. The change of reproduction source leaves those committed inputs, and therefore the bound formula and its inputs, unchanged (F4).
- [CONDITIONAL_CONSTRUCTION] The S1 branch of `combine.py` implements the stage-1 mathematics (`alg-bound-t1224-4a0c60/REPORT.md` §3) in exact rational arithmetic with outward rounding (PREREG §4). It was **not exercised on real S1 data**, because S1 did not run. Only its NOT-RUN path has been executed. Its correctness on complete S1 evidence is untested (OPEN_QUESTION, §8).

## 3. S3 reproduction table (`repro.csv`)

- [NUMERICAL_OBSERVATION] Tool-REPRO strings, stage-2 byte-match rule. For R=35, 36, 37 (`data/lab/b6d/stage2/ladder.csv:37/39/41`), each of `E_tot, F_ext, F_raw, n, max_update, res_max, Lr, S1_omega, S1_C_1d` matches byte for byte: 27/27.
- [NUMERICAL_OBSERVATION] Cell strings: the signed estimator `-1.8918307` (`stage2/verdict.csv:29`), the |·| estimator `1.8918307` (`:123`) and the margin `0.0081693319` all match: 3/3.
- [NUMERICAL_OBSERVATION; revision 1, F3] Schema of `repro.csv`: every row has the same eight columns, `cell, rule, committed_source, solve, field, committed, compared, match` (33 data rows). `compared` is the string actually compared. For the margin row this is `%.8g` (`run_algb2.py:374`), so the row now shows `0.0081693319` against `0.0081693319`. Before, it showed the `%.10g` display `0.008169331939`.
  - The wrapper recovers the `%.8g` string from the `%.10g` display. It refuses (`AMBIGUOUS`) if the 10-digit rounding interval does not fix a unique 8-digit string.
  - Every `match` flag is re-checked against literal byte equality of `committed` and `compared`. A disagreement, or any mismatch, makes the cell NOT-CERTIFIED independently of the imported logic.
  - The mismatch summary reads the normalized `match` column. Mutation m06 (altered tool-REPRO `E_tot`) now produces exactly one `E_tot` mismatch row, and the regression control checks this.
- [NUMERICAL_OBSERVATION] $Q_{tot}$, preregistered source: field 17 of the single `CK,` line of `qdiag` (the unmodified solver's own `run_one` at cap 1). Field 2 = `1`, field 3 = `two` and field 13 = R pass.

| R | committed (`ladder.csv`) | solver's own (qdiag) | match |
|---|---|---|---|
| 35 | 6.019707675822365e+01 | 6.019707675822365e+01 | 1 |
| 36 | 6.019715366662449e+01 | 6.019715366662449e+01 | 1 |
| 37 | 6.019726284162908e+01 | 6.019726284162908e+01 | 1 |

- [NUMERICAL_OBSERVATION; INFO row only, not gating, as PREREG §3 rule 3] The certificate tool's own $Q_{tot}$ string still differs at R=37 (`…162910e+01`), as in stage 2. Stage 2 attributed this to contraction in a separately compiled copy (stage-2 REPORT, D2). It has no verdict role under the sealed rule. The X3 shift it would cause is 1.143e-11 pp (row `S3-sens`, sensitivity only).

## 4. S3 premises and controls

- [NUMERICAL_OBSERVATION; `premise_checks.csv`] For all three solves: `unset_rows=0`; `offdiag_positive=0` (Z-matrix); `diag_nonpositive=0`; componentwise barrier `ok=1` with `slack_min>0` and `v_min>0`; norm barrier `ok=1`; σ̂ ∈ [0,1].
- [NUMERICAL_OBSERVATION; `controls.csv`] Results by control:
  - Completeness: PASS for all three solves and for GRADCHECK.
  - (i) assembly: PASS.
  - (ii) MMS cases 0–2: PASS.
  - (ii-DWR), 27 records: PASS.
  - (iii-a/b/c) negative controls: rejected.
  - (iii-d) sign flip: rejected where discriminating (E_tot case 0). It is NOT DISCRIMINATING in the other 24 cases, a limitation inherited from stage 2, not a pass.
  - GRADCHECK, E and F at amp 1e-4 and 1e-6, with the linear-only negative control: PASS.
  - Ratio monotonicity (300 points): PASS.
  - (iv) proxy (non-gating): CONSISTENT ($B_{tot}=3.204\times10^{-4}$ pp < 0.030263153 pp).
- [NUMERICAL_OBSERVATION; `controls.csv`, revision 1] Raw-record validation: PASS (`valid`) for all seven S3 files. Process exit status and status-record consistency: PASS (all seven S3 processes `exit=0`, one record each, all started after the seal, inside the S3 start/end window, outputs non-empty and certificate outputs with `WALL`).
- [NUMERICAL_OBSERVATION; `combiner_regression.txt`, revision 2] The fail-closed regression control reports `SUMMARY,66 mutations + baseline + repro-schema + validator smoke,0 failures`. Indices m00–m38 are the revision-1 S3 mutations, unchanged. m39–m55 are the revision-2 S3 mutations. m56–m65 are the S1 status-record mutations. The parts are:
  - **Baseline.** It reproduces S3 = BOUND-BELOW-MARGIN and S1 = NOT-RUN (operational). Every row of `repro.csv` has 8 fields, and each flag equals literal equality.
  - **Original 17 mutations (m00–m16).** Six target the qdiag rule. The rest corrupt REPRO strings, records, pass flags, premises, WALL and GRADCHECK. All are rejected. m06 additionally requires the `E_tot` mismatch row to appear (F3).
  - **F1 mutations (m17–m29).** Each is rejected (S3 NOT-CERTIFIED): negated DWR `rho` (the reviewer's counter-example), the duplicate key `offdiag_positive=1,offdiag_positive=0` (the reviewer's counter-example), `rho=nan`, `eta=inf`, a DWR `rho` understated below `e_eta+rem_s+qbar`, `normA_inv_LB>UB`, σ min>max, σ max>1 with `in_0_1=1`, EVAL/REPRO `E_tot` inconsistency, a flag value of 2, negative `absdev`, `nan` in a qdiag CK field, and CRLF line endings.
  - **F2 mutations on `stamps_s3.txt` (m30–m38).**
    - Non-zero exit with otherwise complete output (`h32_two35 exit=142`, the reviewer's counter-example; `qdiag exit=1`) must give **NOT-RUN (operational)**, and does.
    - Each of the following must give NOT-CERTIFIED, and does: a missing record, a duplicated record, a deleted status file, a start before the seal, `exit=0` with empty output, an unrecognised line, and a missing `S3 end` line.
  - **r2-F1 mutations (m39–m41).** Each must give S3 NOT-CERTIFIED, and does: `E_abs=0` in `h32_two35` (the reviewer's counterexample), `E_abs` understated 2 % below `|E_tot|`, and `F_abs` understated below `|F_raw|`. Diagnostic: `EVAL E_abs=… below |E_tot|=… (triangle inequality violated)`.
  - **r2-F2 mutations (m42–m53).** Each must give S3 NOT-CERTIFIED, and does:
    - MMS_DWR: `absdev=1.137e+03` with `pass=1` (the reviewer's counterexample; rejected both as inconsistent with $|dJ-\eta|$ and as above `rho+errJ`); `rho` shrunk below `absdev`; `NEG_sign_flip_discriminating` flipped 1→0, which would otherwise hide a discriminating negative control as a "limitation"; `pass=1` while the MMS record of the same case has `barrier_ok=0`.
    - MMS: `pass=1` with `dE` above `bound_E`; `viol=0` with `max_e_over_v=2.0000`.
    - GRADCHECK (algb2 format): `devE` inflated with `passE=1`; `allowE` shrunk below `devE`; `|q|` above `qbar(amp)` with `q_le_qbar=1`; `relE` inconsistent with `dE,gEd`; `devFraw` inconsistent with `dFraw,gFd_plus_q`; `NEG_lin_only_rejected` flipped 1→0.
  - **r2-F3 mutations on `stamps_s3.txt` (m54–m55).** `09:34:99Z` (the reviewer's counterexample) and a month-13 job stamp. Each must give S3 NOT-CERTIFIED with `invalid UTC timestamp`, and the combiner must not crash. Both hold.
  - **Status mutations on `stamps_s1.txt` (m56–m65).**
    - The four revision-1 cases (m56–m59) behave as required. S1 exits rewritten to 0 while the outputs are empty give NOT-CERTIFIED: that is a contradiction, not NOT-RUN. Exits 0 with a failed gate, or with the gate record missing, give NOT-RUN. A deleted status file gives NOT-CERTIFIED. In m57 the failed-gate mutation now also moves `T_end`, so that it stays self-consistent under the recomputed gate.
    - The six r2-F3 cases (m60–m65) each require a named diagnostic in the S1 reason column:
      - m60 is the reviewer's counterexample: `T_end` is moved to 09:38:00Z while `remaining_min=51.83 … START` is kept. The verdict stays NOT-RUN, because the three committed alarms imply it independently under PREREG §6. The reason now contains `gate remaining_min=51.83 contradicts T_end - t_now = 0.3333 min`.
      - m61 is the same change with the exits rewritten to 0. It gives NOT-CERTIFIED.
      - m62–m65 cover a gate evaluated before S3 ended, `required=30`, and invalid calendar values in the gate and in a job stamp.
  - **Validator smoke test on real stage-1 (`algb.cpp`) output.** The four committed files `data/lab/b6d/alg_bound-t1224-4a0c60/raw_*.txt` validate. Four revision-1 corruptions are rejected: negated rho, a duplicate key, nan and LB>UB. Seven revision-2 operand corruptions of the stage-1 formats are also rejected, which covers r2-F2 for the format that S1 uses:
    - MMS_DWR `absdev` inflated, and `rho` shrunk below `absdev`;
    - MMS `pass=1` with `viol=3`, and with `dF` above `bound_F`;
    - GRADCHECK `relF` and `relE` deflated, and `q_le_qbar=1` with `|q|` above `qbar(amp)`.
  - **No false rejection on genuine tool output** [NUMERICAL_OBSERVATION; command in `runs.json` `revision_2`]. With the revision-2 rules, `validate_cert` returns `valid` for 20 genuine certificate and GRADCHECK files: the 4 stage-1 files, the 8 stage-2 certificate and GRADCHECK files in `data/lab/b6d/alg_bound_s2-t1225-03ddfb/raw/`, and the 8 stage-3 files (three of which are the empty S1 outputs, where the check is trivially passed).
  - **S1 evidence mutations (15).** They are still not applied, because no S1 certificate evidence exists. The S1 bound path remains untested on complete G_h16 data (§8).
- [NUMERICAL_OBSERVATION; `combiner_regression.txt`, revision 3] After revision 3 the control reports `SUMMARY,80 mutations + baseline + repro-schema + validator smoke,0 failures`. m00–m65 are the revision-2 mutations, with labels and numbering unchanged. The 14 new S3 mutations (m66–m79, list `MUT3R3`) each must give S3 NOT-CERTIFIED, and each does:
  - **r3-F1, node counts (m66–m70):**
    - the reviewer's counterexample, `100200→10020` in both EVAL `N` and PREMISE `n`;
    - EVAL `N` alone altered;
    - PREMISE `n` alone altered;
    - a self-consistent but non-preregistered grid (REPRO and EVAL `Nr=100`, `N=n=50100`);
    - EVAL `N` altered in the GRADCHECK file.
  - **r3-F2, record keys (m71–m75):**
    - the reviewer's counterexample, MMS case 0 `dE` deleted;
    - MMS_DWR `errJ` renamed;
    - DWR `e_eta` renamed;
    - GRADCHECK `allowF` deleted;
    - an extra key appended to BARRIER_E.
  - **r3-F2, barrier controls (m76–m79):**
    - the reviewer's counterexample, NEG_c `min_slack` made positive with `rejected=1`;
    - NEG_a `min_slack` and `v_min` both positive with `rejected=1`;
    - NEG_b `K` set equal to `lower_bound`;
    - NEG_b `lower_bound` differing from BARRIER_NORM `normA_inv_LB` in the last digit.
  - **Validator smoke on the stage-1 (`algb.cpp`) format that S1 uses**, 9 new items, all passing:
    - Rejected corruptions: PREMISE `n=16409` (≠ `Nr*Nz`); MMS `dF` deleted; DWR `rem_s` renamed; GRADCHECK `relF` renamed; NEG_c and NEG_a slacks made positive with `rejected=1`; NEG_b `K=lower_bound`.
    - The genuine G_h16 file `raw/GC_S1_R24.txt` is accepted under the S1 format and grid.
    - The genuine G_ref file `raw_P1_R24.txt`, presented as S1, is rejected for the wrong grid (256×641 ≠ 400×1001).
- [NUMERICAL_OBSERVATION; `python3 -I sim/lab/b6d/alg_bound_s3_t1225-91c627/validate_genuine.py` → `validator_genuine.txt`] **No false rejection under the revision-3 rules.** All 20 genuine tool files are accepted. The S3 files are checked with format `algb2` and grid 200×501, and the S1 files with format `algb` and grid 400×1001. The three alarmed `S1_R2?.txt` files are empty, so for them the check is trivial. The stage-1 and stage-2 files are checked with the format inferred.
- [DERIVATION; premises: `algb2.cpp:29,281-282` (N = Nr·Nz), `run_algb2.py:280-286` (N in $\gamma_{N+24}$, $\gamma_{N+2}$)] **Why the node-count check is needed.** The stage-2 evaluation radius for $E_{tot}$ is $\gamma_{N+24}E_{abs}/(1-\gamma_{N+2})$, so it is increasing in $N$. An understated $N$ therefore narrows $B_{eval}$, as the reviewer showed (1.377e-06 → 7.576e-07 pp). With $N$ tied to the preregistered $N_r N_z$, the radius can no longer be narrowed this way.
- [DERIVATION; premises: `algb2.cpp:371-374`, `algb.cpp:339-342`, C99 `%e` semantics] **Why the NEG_a/NEG_c recomputation is exact.** The tool sets `rejected=(sl<=0 || vm<=0)` and `rejected=(sl<=0)` respectively. `%e` prints a nonzero double with its own sign and a nonzero mantissa, and prints ±0 as a zero mantissa. The sign of the printed decimal therefore decides `<=0` exactly, with no interval needed.
- [NUMERICAL_OBSERVATION] Before revision 1 (review F1–F3), the reviewer's three scratch corruptions all kept BOUND-BELOW-MARGIN: negated rho, a duplicate premise key and `exit=142`. The earlier claim that the combiner "fails closed" was therefore true only for the 17 published corruptions. After revision 1 all three are rejected (m17, m18, m30).
- [NUMERICAL_OBSERVATION; reviewer, reproduced as m39, m42, m54 and m60] Before revision 2, the second review found four more defects:
  - `E_abs=0` was accepted, still gave BOUND-BELOW-MARGIN, and *narrowed* $B_{eval}$ from 1.377e-06 to 6.887e-07 pp;
  - `absdev=1.137e+03` with `pass=1` was accepted;
  - an inconsistent gate `T_end` produced no diagnostic;
  - `09:34:99Z` crashed the combiner (exit 1).

  The fail-closed claim of revision 1 therefore held only for its 43 published corruptions, and the same caveat applies to revision 2's 66 (C4).
- [NUMERICAL_OBSERVATION; reviewer round 3, reproduced as m66, m71 and m76] Before revision 3, the third review found three more acceptances, each of which kept BOUND-BELOW-MARGIN:
  - `100200→10020` in EVAL `N` and PREMISE `n`, which narrowed $B_{eval}$ from 1.377e-06 to 7.576e-07 pp;
  - MMS `dE` deleted;
  - NEG_c `min_slack` made positive with `rejected=1`.

  The same caveat applies to revision 3's 80 published corruptions: they show that these corruptions are rejected, not that every possible corruption is (C4).
- [DERIVATION; premises: tool source `algb2.cpp:142-197`] **What the absolute-sum check establishes: a necessary consistency condition, not proof of no understatement (r3-F4).** The certificate tool forms $E_{tot}=\sum_i t_i$ and $E_{abs}=\sum_i |t_i|$ over the same per-node summands. It also forms $F_{raw}=\sum_i dS_i\,(T^{\sigma}_{zz}+T^{\psi}_{zz})_i$ and $F_{abs}=\sum_i dS_i\,a_i$, where $dS_i\ge0$, $m_\sigma=0$, and $a_i$ is the sum of the absolute values of the terms in $T^{\sigma}_{zz}+T^{\psi}_{zz}$. In exact arithmetic the triangle inequality gives $|E_{tot}|\le E_{abs}$ and $|F_{raw}|\le F_{abs}$. In floating point the two sides can differ by about $\gamma_K$ relative, with $K\approx4(N_r-1)(N_z-2)$ summands, so $\gamma_K<10^{-10}$ on these grids. The combiner allows $10^{-6}$ relative plus both serialization half-units. The check therefore gives only a **lower** consistency bound, $J_{abs}\gtrsim|J|$. It rejects demonstrably impossible values such as `E_abs=0`. It cannot prove that a printed absolute sum is not understated.
- [NUMERICAL_OBSERVATION + DERIVATION; limitation; `python3 -I sim/lab/b6d/alg_bound_s3_t1225-91c627/abs_sens.py data/lab/b6d/alg_bound_s3-t1225-91c627/raw $LAB_SCRATCH/abssens` → `abs_sens.txt`] **What the absolute-sum check still misses, and what that could cost.**
  - The check cannot detect an understatement that stays above its acceptance floor, $J_{abs}\ge(|J|-h_J)/(1+10^{-6})-h_{abs}$, where $h$ is the serialization half-unit.
  - Exact ratios of the committed S3 EVAL records, rounded **up** to 4 significant digits: $E_{abs}/|E_{tot}|-1\le5.618\times10^{-15}$ (h32_two37; 2.741e-15 at two35; exactly 0 at two36) and $F_{abs}/|F_{raw}|-1\le1.802\times10^{-4}$ (h32_two35; 1.035e-4 at two36; 5.911e-5 at two37).
  - Propagation [DERIVATION; premises: `run_algb2.py:280-288`; first order in the radii]. The evaluation radius of each functional is linear in its absolute sum, $r^E_e=\gamma_{N+24}E_{abs}/(1-\gamma_{N+2})$ and $r^F_e=\gamma_{N_r+48}F_{abs}/(1-\gamma_{N+2})$. The $F_{ext}$ radius adds a term independent of $F_{abs}$. The serialization terms $h(J)$ and $h(\eta)$ do not depend on $J_{abs}$ at all.
    - Lowering $J_{abs}$ to the acceptance floor reduces $r_e$ by the relative fraction $\varepsilon_J=1-\frac{(|J|-h_J)/(1+10^{-6})-h_{abs}}{J_{abs}}$. This gives $\varepsilon_E\le1.000006\times10^{-6}$ and $\varepsilon_F\le1-(1-10^{-6})/(1+1.802\times10^{-4})\le1.803\times10^{-4}$.
    - $B_{eval}$ is to first order a nonnegative combination of these radii and the unchanged serialization terms, through the corner propagation with fixed sensitivities $|\partial X_3/\partial J_i|$. Its decrease is therefore at most $\max(\varepsilon_E,\varepsilon_F)\,B_{eval}\le1.803\times10^{-4}\times1.377\times10^{-6}\ \text{pp}\le2.49\times10^{-10}$ pp, up to second-order terms of relative size $O(B_{tot}/|X_3|)$.
  - Numerical check [NUMERICAL_OBSERVATION]. `abs_sens.py` lowers all six S3 absolute sums together to the smallest 18-digit values that `abs_sum_checks` still accepts, then re-runs the combiner on the scratch copy. S3 stays BOUND-BELOW-MARGIN. $B_{alg}$, $B_{eval}$ and $B_{tot}$ are unchanged **at every printed digit** (3.189328e-04, 1.377e-06 and 3.203089e-04 pp). The printed resolution is about $10^{-9}$ pp for $B_{eval}$ and $10^{-10}$ pp for $B_{tot}$. That is consistent with the ≤2.49e-10 pp derivation. It does not measure the decrease below that resolution.
  - Either way the cost is more than $3\times10^{7}$ times smaller than the S3 margin (8.169e-03 pp), so it cannot change the verdict. Understatements of the absolute sums **below** the acceptance floor are rejected.
- [MODEL_ASSUMPTION; limitation] **What the operand checks still miss.** They reject a flag only when the printed operands *decide* the opposite relation. Each side is widened by $10^{-9}$ relative at the comparison, to cover the tool's double-precision evaluation. A flag the printed digits leave undecidable is accepted. Some operands have no independent printed counterpart, for example MMS `dE` and `dF`, or `lin_only_relF`'s `lF`; for those only the printed relation is checked.

## 5. S1 operational record

- [NUMERICAL_OBSERVATION; `runs.json`] Timeline:
  - Gate at 09:37:40Z: remaining time $T_{end}-t=51.83$ min ≥ 35 min → S1 started at 09:37:51Z.
  - `GC_S1_R24` completed in 26 s (exit 0; `raw/GC_S1_R24.txt`, kept as an incomplete-run record).
  - `S1_R23/24/25` were killed by SIGALRM at 1200 s (09:57:51Z, exit 142). Their stdout files are empty (`raw/S1_R2?.txt`, 0 bytes).
  - `combine.py` now (revision 1) derives S1 = NOT-RUN (operational) directly from the status records: `S1_R23 exit=142; S1_R24 exit=142; S1_R25 exit=142`. The earlier reason was `required run absent or unfinished`.
- [NUMERICAL_OBSERVATION] The GRADCHECK REPRO line of the G_h16 R=24 solve (σ̂ regenerated by the unmodified bc2 solver) matches the committed stage-2b strings at `stage2b/ladder.csv:47`: n=35449, max_update, E_tot, F_ext, F_raw and res_max. This is information only. It does not certify anything and is not a verdict.
- [HYPOTHESIS] The PREREG planning estimate was 10–25 min. The certificate needed more than 20 min at G_h16 on this machine. The stage-1 G_ref certificate took 240 s for 164 096 unknowns. G_h16 has 400 400 unknowns (2.44×), so purely linear scaling predicts about 10 min. The likely causes are worse memory locality at the larger size and CPU contention: the repository checks ran concurrently on the same 8 cores (deviation D2). Neither cause was measured.

## 6. Deviations and disclosures

- **D1 (operational, disclosed).** The S1 command was issued as one foreground command with `wait` and a requested 1320 s tool timeout. The tool's foreground maximum is 600 s, which the author did not account for. At 600 s the harness moved the running command to the background. It was **not polled**. Its completion was delivered as a notification. Separately, the author read `raw/stamps_s1.txt` once at 09:56:38Z to check the time; nothing was acted on. All S1 processes then hit the preregistered alarm, so the outcome is NOT-RUN under PREREG §6 either way. Under the task's stricter wording ("a solve does not complete inside the foreground run"), S1 would also be NOT-RUN. **Effect on verdicts: none.**
- **D2 (disclosed).** `make verify` and `make replay-check` (equivalent binaries in scratch) ran concurrently with the S1 certificates. This may have slowed S1. **Effect: possibly contributed to the alarm.** S1 is NOT-RUN (operational) and no verdict is affected.
- **D3 (control-script change after the unfinished S1 run; chronology corrected per F4).**
  1. The first `regress.py` run was the S3 regression control, finished by 09:37:40Z and before S1 started at 09:37:51Z. No S1 files existed then, so the S1 mutations were not applied, and the run passed.
  2. After the S1 processes had ended at the alarm (09:57:51Z) and left **empty** `S1_R2?.txt` files, a second `regress.py` run applied the S1 mutations, because its condition tested only whether `S1_R24.txt` existed. Ten mutations reported "mutation did not change the file". This was a failure of the control script, not of the combiner.
  3. The condition was then changed so that S1 mutations apply only when the baseline S1 verdict is computed, i.e. not NOT-RUN, and the run was repeated with 0 failures.

  The change was made after the unfinished S1 run had produced empty files. No S1 certificate data existed then, and none ever did. **Effect: none on any verdict.** No threshold, gate or verdict rule was changed.
- **D4 (statement of reuse).** No tool source was copied. `algb2.cpp`, `qdiag.cpp`, `algb.cpp`, `run_algb2.py` and both solvers were used in place, unmodified. Their SHA-256 values are recorded in PREREG §3–4 and were re-checked at the start. The stage-2 module's `FIELDS` constant is overridden in memory by `combine.py`, exactly as PREREG §3 specifies.
- **D5 (revision 1: combiner, regression control and runner changed after the verdicts were first computed; review F1–F3).** `combine.py` gained four things: strict raw-record validation, enforcement of exit status and status records, the normalized repro schema with literal-equality re-check, and a try/except around the imported stage-2 logic, so that unusable input never certifies.
  - None of these changes alters a certificate formula, threshold or verdict rule. They only add ways to reach NOT-CERTIFIED or NOT-RUN. The one new mapping, "missing, duplicated or contradictory status records → NOT-CERTIFIED", is not written in PREREG §6. It was chosen because PREREG §4 sends "any other incompleteness" to NOT-CERTIFIED. A non-zero exit maps to NOT-RUN, as PREREG §6 states.
  - Two of the new consistency rules rest on tool facts read from the source. The first is `rho=(e_eta+rem_s+qbar)(1+8u)` (`algb2.cpp:394,456`; `algb.cpp:362,424`). The second is that an exact zero printed by `%e` has no rounding radius.
  - `regress.py` gained 26 mutations, the schema test and the validator smoke test. `run.sh` is new.
  - The earlier README commands did not write the per-process status records. The committed `raw/stamps_s*.txt` of the sealed run were written by a command not preserved in the repository. Their content is consistent with `runs.json` and with the raw files, which the new combiner now checks.
  - **Effect on verdicts: none.** S3 is BOUND-BELOW-MARGIN with identical bound digits; S1 is NOT-RUN (operational). In the regenerated `bounds.csv`, every S3 number matches the values published before revision 1 and in this report's §0 table (margin, $B_{alg}$, $B_{eval}$, $B_{tot}$, the enclosure endpoints and the verdict). The S1 reason text changed. The file's hash also changed. I did not reconstruct the earlier file byte for byte, so I make no byte-level claim about its other columns.
- **D6 (revision 1: fresh S3 run through `run.sh`, scratch only).** To validate the runner (F2), the unchanged S3 tools were rebuilt in scratch and run once through `run.sh s3` (10:09:58Z–10:11:33Z; all 7 processes exit 0; runner exit 0).
  - The certificate and GRADCHECK outputs are byte-identical to the committed raw files apart from `WALL`. The qdiag CK lines are identical apart from field 33, a `%.4f` field that varies between runs (0.0045 vs 0.0015) and is not compared.
  - `combine.py` on the fresh outputs gives `repro.csv` and `premise_checks.csv` byte-identical to those from the committed raw files, and `controls.csv` identical apart from the WALL rows.
  - **Corrected in revision 2 (r2-F4).** The fresh S3 run reproduces only the **S3 rows** of `bounds.csv` byte for byte. A fresh `run.sh s3` directory has no S1 evidence, so the combiner reports S1 = NOT-CERTIFIED (`status file stamps_s1.txt missing`), while the committed file has S1 = NOT-RUN (operational). Revision 1 obtained the full-file equality only after copying the committed S1 evidence into the scratch directory, and it did not say so. That staging command is now documented in the README: `cp $D/raw/stamps_s1.txt $D/raw/S1_R2?.txt $D/raw/GC_S1_R24.txt $S/raw/`. Revision 2 re-checked it in scratch, using the committed S3 raw files as a stand-in for fresh ones:
    - without staging, `bounds.csv` differs from the committed file only in the S1 row, and the S3 row is byte-identical;
    - after staging, all four CSVs are byte-identical.
  - The claim is therefore: *a fresh S3 run reproduces the S3 rows and the S3 tables; full-file equality requires the committed S1 status evidence to be staged.*
  - **Corrected again in revision 3 (r3-F3); the staging route above is withdrawn.**
    - Revision 2 checked the staging only with the committed S3 files as a stand-in for fresh ones. Those carry the committed S3 timestamps, so they are earlier than the committed S1 gate (09:37:40Z).
    - A genuinely later S3 run has a later `S3 end`. The reviewer moved only the S3 stamps to 10:34–10:35Z. Staging the committed S1 evidence next to them then adds `gate evaluated before S3 ended` to the S1 reason, because `combine.py` requires the gate to follow `S3 end`. [NUMERICAL_OBSERVATION, reproduced in revision 3: copy `raw/` to scratch, shift the `stamps_s3.txt` times from 09:34–09:35Z to 10:34–10:35Z with `sed`, run `combine.py`. S3 stays BOUND-BELOW-MARGIN. The S1 reason reads `S1_R23 exit=142; S1_R24 exit=142; S1_R25 exit=142; gate evaluated before S3 ended`.]
    - The revision-1 fresh run (10:09:58Z–10:11:33Z) also followed that gate. Under the revision-2 chronology rules, a staged comparison with it would therefore not reproduce the committed S1 reason. The revision-1 full-file equality was obtained before those rules existed.
    - The diagnostic is correct, because the two sets of stamps come from different invocations, and the check is kept.
  - **Corrected claim (C9):** a fresh S3 run is compared with the committed files **on the S3 rows and S3 tables only**. Full-file reproduction of all four CSVs uses the complete original evidence set `raw/`, unchanged, with its own timestamps (README "Regenerate the committed CSVs"). Revision 3 re-checked this: byte-identical (§4, `runs.json` `revision_3`).
  - This run is not evidence and replaces nothing. It is not a re-run to obtain a verdict.
  - The runner's S1 gate-refusal path was also exercised with a past `T_END_UTC`: it wrote `-> S1 NOT-RUN`, started no process and exited 3. No S1 certificate was attempted in this revision: S1 needs more than 1200 s per certificate, and the foreground limit is 600 s.
- **D7 (revision 2: combiner and regression control changed again after the verdicts were computed; r2-F1 to r2-F4).** All changes are in `combine.py` and `regress.py`. They add the following:
  - `abs_sum_checks`, the triangle-inequality check of `E_abs` and `F_abs` (r2-F1);
  - `control_consistency`, the interval re-derivation of the MMS, MMS_DWR and GRADCHECK flags from their printed operands, for both tool formats (r2-F2);
  - in `stamps`, a safe UTC parser (an invalid value is an evidence error), the gate recomputed from the parsed `t_now` and `T_end`, a check that `required` equals the preregistered 35, and checks that the gate came after the seal and after `S3 end` (r2-F3);
  - a per-cell `try/except` in `main`, so that any exception gives NOT-CERTIFIED instead of a crash (r2-F3).
  - The gate allowance is $0.005$ min for the `%.2f` print plus 2 s. The 2 s covers `run.sh:27-28`, which takes `t_now` and the epoch second used for `remaining_min` from two separate `date` calls. This is a tool fact, not a tuned tolerance.
  - **Precedence is unchanged from revision 1.** For a cell with a recorded non-zero exit or alarm, NOT-RUN (operational) still takes precedence (PREREG §6), and any status-record contradiction is appended to the reason. For a cell without one, a contradiction gives NOT-CERTIFIED.
  - **No certificate formula, threshold, gate or verdict rule changed.** The new rules only add routes to NOT-CERTIFIED, or diagnostics. The solvers, `algb.cpp`, `algb2.cpp`, `qdiag.cpp`, `run_algb2.py` and `run.sh` are unchanged.
  - **Effect on verdicts: none.** The revised combiner regenerates all four committed CSVs byte for byte from the unchanged raw evidence (`cmp`, §4).
  - **Integrity re-checks at 10:42Z, end of revision 2.** `shasum -a 256 -c PREREG.sha256.txt` returns `PREREG.md: OK`. `SHA256SUMS.txt` was regenerated for the 19 data entries (LF line endings, repository-relative paths) and verifies with 0 failures. The SHA-256 prefixes of the six preregistered solver, tool and stage-2 combiner sources still match PREREG §3–4.
- **D8 (revision 3: combiner validator, regression control and documentation changed again after the verdicts were computed; r3-F1 to r3-F4).**
  - `combine.py`: only `validate_cert` changed. It gained a per-format record key schema (`SCHEMA`, `algb2` for S3 and `algb` for S1), node-count checks against `Nr*Nz` and the preregistered grids (`_dims_checks`, `DIMS_S3=(200,501)`, `DIMS_S1=(400,1001)`), and the barrier negative-control recomputation (`_neg_checks`). `s3()` and `s1()` pass their format and grid.
  - The grids are those named in PREREG §3–4 and TASK (G_h32, G_h16 = 400×1001). The key lists are transcribed from the tool printf statements and checked against all 20 genuine tool files.
  - `regress.py`: 14 mutations (m66–m79) and 9 validator-smoke items. m00–m65 keep their numbering.
  - New scripts: `abs_sens.py` (r3-F4) and `validate_genuine.py`.
  - README: the fresh-run section was rewritten (r3-F3).
  - **No certificate formula, threshold, gate, reproduction rule or verdict rule changed.** The new rules only add routes to NOT-CERTIFIED. The solvers, `algb.cpp`, `algb2.cpp`, `qdiag.cpp`, `run_algb2.py`, `run.sh`, `PREREG.md` and the raw evidence are unchanged.
  - **Effect on verdicts: none.** The four CSVs are regenerated byte-identically from the unchanged raw evidence (`cmp`).
  - **Integrity re-checks at 11:03Z, end of revision 3.**
    - `PREREG.md` still hashes to `7e68597c…ae49`, the sealed value.
    - `SHA256SUMS.txt` was regenerated for 21 data entries: the 19 earlier ones plus `abs_sens.txt` and `validator_genuine.txt`. It has LF line endings and repository-relative paths, and `shasum -a 256 -c` reports 0 failures.
    - The SHA-256 prefixes of the six preregistered sources still match PREREG §3–4: `2f876b86`, `6e55f910`, `de89d8f0`, `ad84d2f7`, `41872d25`, `74c4f5d1`.
  - S1 was **not** re-attempted. The preregistered 1200 s alarm still binds, and the observed per-certificate time exceeds it. Raising the alarm now would change a sealed rule after seeing data.
- Stage-2b manifest: not touched. No line-ending discrepancy affected this task, because no stage-2b string comparison ran on S1 certificate output.

## 7. Repository checks (build products only in scratch)

[NUMERICAL_OBSERVATION, revision 3] From 10:56Z to 11:01Z all three checks were re-run on a scratch copy of the revision-3 tree (`rsync` to `$LAB_SCRATCH/repo3`, excluding the scratch area and `.lab`), with `PATH=/opt/homebrew/bin:$PATH` and `PYTHONDONTWRITEBYTECODE=1`:
- `make verify`: exit 0, `SUMMARY: 30 passed, 0 failed`;
- `make replay-check`: exit 0, `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`, `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed`, and `--self-test-fail` exited with status 1 (1/82 failed), as required;
- `make stage0-verify`: exit 0, VERIFIED OK at both optimization levels.

All build products went to the scratch copy.

[NUMERICAL_OBSERVATION, revision 2] At 10:37Z all three checks were re-run on a scratch copy of the revision-2 tree (`rsync` to `$LAB_SCRATCH/repo`, excluding the scratch area), with `PATH=/opt/homebrew/bin:$PATH` and `PYTHONDONTWRITEBYTECODE=1`. They gave the same summary lines as the first attempt:
- `make verify`: `SUMMARY: 30 passed, 0 failed`;
- `make replay-check`: `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`; `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed`; and `--self-test-fail` exited with status 1 (1/82 failed), as required;
- `make stage0-verify`: exit 0; VERIFIED OK at both optimization levels; negative control PASS at both levels.

All build products went to the scratch copy.

First-attempt record (revision 1 did not re-run the checks; the reviewer re-ran them independently and they passed):

- `make verify` (binary built in scratch): `SUMMARY: 30 passed, 0 failed`.
- `make replay-check` (same three invocations, binary in scratch): `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`; `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed`; `--self-test-fail` exited 1 as required.
- `make stage0-verify` (`PYTHONDONTWRITEBYTECODE=1`, Python 3.14.8): VERIFIED OK at both optimization levels; negative control PASS at both levels; exit 0.
- Toolchain: Apple clang 21.0.0 (arm64-apple-darwin25.6.0), Python 3.14.8.

## 8. Open questions and remaining work

- [OPEN_QUESTION] **S1 is still undecided.** It needs one invocation in which the three G_h16 certificates (> 20 min each when run three-way parallel with other load) fit inside a foreground window. This harness caps a foreground command at 600 s. Options include an owner-sanctioned longer foreground limit, a per-process wall budget of about 30–40 min, or a tool with fewer fixed sweeps. The last needs a new preregistration and a disclosed tool change.
- [OPEN_QUESTION] The S1 bound branch of `combine.py` has not been run on real S1 evidence. Its validator and its status-record logic are now tested (§4), but its bound arithmetic is not. A future S1 run should first smoke-test that arithmetic, for example on stage-1 G_ref data with the grid constants changed in a scratch copy.
- [OPEN_QUESTION] The historical execution order (seal before first evaluation) rests on the recorded timestamps. The sanitized snapshot cannot authenticate them externally (reviewer caveat).
- The F sign-flip control remains non-discriminating, as in stage 2.

## 9. Five-cell closure summary (draft-cited cells P1, S1–S4)

| Cell | Stage | Verdict |
|---|---|---|
| P1 (G_ref, R0=24, two-centre) | stage 1 | BOUND-BELOW-MARGIN |
| S2 (G_h32, R0=36, origin, X2) | stage 2 | BOUND-BELOW-MARGIN |
| S3 (G_h32, R0=36, origin, X3) | **stage 3 (this task)** | **BOUND-BELOW-MARGIN** |
| S4 (G_r52, R0=36, origin, X1) | stage 2 | BOUND-BELOW-MARGIN |
| S1 (G_h16, R0=24, two-centre, X3) | stage 3 (this task) | **NOT-RUN (operational): undecided** |

[DERIVATION from the committed bounds files of stages 1, 2 and 3] Stages 1–3 together leave **one** of the five draft-cited cells undecided: **S1**. Its committed finite-grid EXCEEDED verdict (1.9263 % vs 1.9 %) has no algebraic-error certificate. That is a missing certificate, not a negative finding about the cell.

PREREG re-hash at the end: `shasum -a 256 -c PREREG.sha256.txt` → `PREREG.md: OK`; the hash `7e68597c0af5a52e348848696750d8bbaa21eeea0d136aa4d2a2351d1c70ae49` is unchanged.

## 10. Model assumptions register (neutrality standard §3)

### Model assumptions register — M-FLS constrained adiabatic in-phase S1+S1, algebraic-error certificate (this report; `sim/lab/b6d/alg_bound_s3_t1225-91c627/`)
| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Two coupled continuous fields $(\sigma,\psi)$, as in Phases A–B; not assessed here | `IMPOSED` | `docs/Faza_A_B…` via neutrality standard §4.1 |
| Mathematical model | Static σ equation with ψ fixed to the adiabatic S1+S1 superposition; observables $E_{tot}, F_{ext}, F_{raw}, Q_{tot}$; estimator $X_3$ | `IMPOSED` (model) + `DERIVED` (certificate given premises) | stage-2 PREREG §3; stage-1 REPORT §3 |
| Discretization | Axisymmetric finite-volume grids G_h32 (h=0.32, 200×501) and G_h16 (h=0.16, 400×1001) | `COMPUTATIONAL` | solvers `e7_two_body_b6d.cpp`, `stage2b/e7_two_body_b6d_bc2.cpp` |
| Regulator / cutoff | Finite box Lρ=64, Lz=80 | `COMPUTATIONAL` | ladder rows |
| Boundary conditions | S3: origin-centred exterior rows; S1: two-centre Robin rows | `COMPUTATIONAL` | solvers |
| Other numerical choices | SOR, cap 1e6, tol 1e-11; double precision; default `-ffp-contract`; certificate in exact rationals; F evaluation allowance for S1 1e-10 (uncertified MODEL_ASSUMPTION, unused because S1 did not run) | `COMPUTATIONAL` | PREREG §3–4 |
| Excitation ladder X0–X5 | X0: axisymmetric two-soliton ansatz with an adiabatic ψ · X1–X5: not assessed by this task | `IMPOSED` / `NOT APPLICABLE` | — |
| Geometric facets | dimensionality 3 (axisymmetric reduction) `IMPOSED`; flat background `IMPOSED`; no effective-metric claim | mixed | — |
| Result type | Conditional construction: a numerical-error certificate of committed discrete systems | | |
| Scope sentence (N3) | "This result holds for the committed G_h32 R0=36 origin-row discrete σ systems of the M-FLS constrained adiabatic in-phase S1+S1 configuration, and concerns only algebraic and floating-point evaluation error." | | |

## 11. Claims ledger

| # | Claim | Kind | Evidence | Scope |
|---|---|---|---|---|
| C1 | PREREG sealed 09:33:53Z, before the first evaluation at 09:34:04Z; hash unchanged at the end | NUMERICAL_OBSERVATION | `PREREG.sha256.txt`, `runs.json` | this task |
| C2 | All 33 S3 compared strings reproduce under the sealed rule | NUMERICAL_OBSERVATION | `repro.csv` | committed G_h32 strings |
| C3 | S3 $B_{tot}\le3.203089\times10^{-4}$ pp < margin $8.169331939\times10^{-3}$ pp; enclosure [1.8915246672, 1.8921509770] %; BOUND-BELOW-MARGIN | NUMERICAL_OBSERVATION over DERIVATION (stage-2 framework) | `bounds.csv` | algebraic and evaluation error of G_h32 R0=36 origin-row systems only |
| C4 | The revision-2 combiner rejects all 66 published corruptions with the required category, and the required diagnostic where one is specified. They comprise 30 revision-1 evidence corruptions, 9 S3 status corruptions, 17 revision-2 S3 corruptions and 10 S1 status corruptions. They include the reviewer's three revision-1 and four revision-2 counterexamples. The repro schema is uniform with literal-equality flags. The validator accepts 20 genuine stage-1/2/3 tool files and rejects 11 corruptions of the stage-1 formats. | NUMERICAL_OBSERVATION | `combiner_regression.txt`; `runs.json` `revision_2` | `combine.py` revision 2, on these corruptions only; not a proof that every possible corruption is caught |
| C4d | The revision-3 combiner rejects all 80 published corruptions (the 66 above plus 14 revision-3 S3 corruptions of node counts, record keys and barrier negative controls, including the reviewer's three round-3 counterexamples). It also passes 9 new stage-1-format validator-smoke items, and accepts all 20 genuine tool files under the revision-3 rules. | NUMERICAL_OBSERVATION | `combiner_regression.txt`; `validator_genuine.txt`; `runs.json` `revision_3` | `combine.py` revision 3, on these corruptions only; not a proof that every possible corruption is caught |
| C4e | Before revision 3, the combiner accepted `N=n=10020` (narrowing $B_{eval}$ to 7.576e-07 pp), a deleted MMS `dE`, and a positive NEG_c slack with `rejected=1` | NUMERICAL_OBSERVATION (reviewer, reproduced as m66, m71, m76) | `.lab/REVIEW.json` round 3 | revision-2 `combine.py` |
| C4b | Before revision 2, the combiner accepted `E_abs=0` (and narrowed $B_{eval}$), a failed MMS_DWR operand with `pass=1` and an inconsistent gate, and it crashed on `09:34:99Z` | NUMERICAL_OBSERVATION (reviewer, reproduced as m39, m42, m60, m54) | `.lab/REVIEW.json` round 2 | revision-1 `combine.py` |
| C4c | $\lvert E_{tot}\rvert\le E_{abs}$ and $\lvert F_{raw}\rvert\le F_{abs}$ for genuine tool output, up to $\gamma_K<10^{-10}$ relative. The check is a necessary consistency condition, not proof of no understatement. Committed ratios (rounded up): $E_{abs}/\lvert E_{tot}\rvert-1\le5.618\times10^{-15}$, $F_{abs}/\lvert F_{raw}\rvert-1\le1.802\times10^{-4}$. An undetectable understatement could lower S3's $B_{eval}$ by at most $\le2.49\times10^{-10}$ pp to first order. With all six sums at the acceptance floor, the printed $B_{alg}$, $B_{eval}$, $B_{tot}$ and the verdict are unchanged. (Revised in revision 3, r3-F4.) | DERIVATION (premises: `algb2.cpp:142-197`, `run_algb2.py:280-288`, triangle inequality, standard summation error bound, first-order corner propagation) + NUMERICAL_OBSERVATION (`abs_sens.py` → `abs_sens.txt`) | §4 | committed S3 systems only |
| C4a | Before revision 1, the combiner certified S3 despite a negated rho, a duplicate premise key and a recorded exit=142 | NUMERICAL_OBSERVATION (reviewer, reproduced as m17, m18, m30) | `.lab/REVIEW.json` F1, F2 | earlier `combine.py` |
| C9 | `run.sh` writes per-process exit records. A fresh S3 run through it reproduces the committed `repro.csv`, `premise_checks.csv` and the S3 rows of `bounds.csv`. Fresh-run comparison is restricted to the S3 rows and S3 tables. Full-file reproduction uses the complete original `raw/` evidence set. Staging the committed S1 evidence next to a later S3 run correctly produces the chronology diagnostic `gate evaluated before S3 ended` (corrected in revision 3, r3-F3; the revision-2 staging route is withdrawn). | NUMERICAL_OBSERVATION | `runs.json` `revision_1`, `revision_2`; §6 D6 | scratch run, not evidence |
| C5 | S1 is NOT-RUN (operational): the gate passed, the three certificates hit the 1200 s alarm | NUMERICAL_OBSERVATION | `runs.json`, `raw/stamps_s1.txt` | operational; not a verdict on S1 |
| C6 | One of the five draft-cited cells (S1) remains undecided | DERIVATION (from the stage 1–3 bounds files) | §9 | algebraic-error certification only |
| C7 | The G_h16 certificate cost exceeds linear scaling from G_ref; causes unmeasured | HYPOTHESIS | §5 | this machine |
| C8 | Repository checks pass with build products in scratch | NUMERICAL_OBSERVATION | §7 | head of this workspace |
