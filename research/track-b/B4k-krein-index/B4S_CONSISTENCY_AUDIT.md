# B4k → B4s $l=0$ consistency audit (final revision, continues t1208-cb1519)

**Type:** audit with proposed wording.
- No register status is promoted and no verdict is relabelled.
- No B4k computation is rerun, and no threshold or check code is changed.
- `TECHNICAL_REPORT.md` and `CLAIMS_REGISTER.md` are **not** edited. The earlier attempt's applied patch did not edit them either, so the task rule "edit only where the earlier patch did" leaves nothing to edit. All replacement wording in §5 is *proposed*.

**Evidence script:**
- Run `python3 -I sim/lab/b4k/audit/b4s_l0_audit.py`. It reads only committed CSV/TXT inputs and prints their SHA-256 hashes. It writes `data/lab/b4k/audit/audit_facts.txt` and `data/lab/b4k/audit/dual_tolerance.csv`.
- Two runs give byte-identical output.
- `--self-test` is a discriminating mutation control. It corrupts ten fields of a real `results.csv` row, and every corruption must be rejected.
- Every number marked **[NUMERICAL_OBSERVATION]** below comes from those outputs or from the B4k data file cited next to it.

**Labelling convention.**
- Every substantive statement carries exactly one label from the seven-label vocabulary: **[ESTABLISHED]**, **[MODEL_ASSUMPTION]**, **[DERIVATION]**, **[CONDITIONAL_CONSTRUCTION]**, **[NUMERICAL_OBSERVATION]**, **[HYPOTHESIS]**, **[OPEN_QUESTION]**.
- In the classification tables (§3), the label applies to the whole table. Every row is one **[DERIVATION]**. Its premises are the quoted report or register statement, the cited B4k claim, and the cited data row. Its conclusion is the class.
- The audit classes CONSISTENT / NEEDS-QUALIFICATION / CONTRADICTED are outcomes of that derivation, not epistemic labels.

## 0. Question, success and failure conditions (written before the run)

**Question.** Is each B4s $l=0$ statement in technical-report §3.6, and the $l=0$ B4s statements elsewhere in TR §3 and in the claims register, consistent with B4k steps 1–3a? The audit keeps three objects apart:
- **(i)** the exact rational symmetry-restored *target* matrices $(\tilde K_0,G)$. The certified inertia is about these.
- **(ii)** the floating-point matrices $(K_0^{\rm fl},G)$ that B4k *re-exported* and assembled with the unmodified B4s functions.
- **(iii)** the *archived* B4s spectrum. Its matrices were never stored.

**Success conditions:**
- Every finding of the final t1208-cb1519 review (R1–R6) and of this task's r0 review (F1–F7) has an entry.
- Every in-scope statement has exactly one class, with a B4k section and a data file.
- The dual-tolerance table covers all 12 settings and lists the UNCERTIFIED and untested settings.
- The proposed wording separates (i), (ii) and (iii). It carries the secular-growth caveat, the "at least one positive real eigenvalue" correction and an N3 sentence.
- Every statement has one label.

**Failure conditions:**
- a status is promoted or a verdict is relabelled;
- a continuum, nonlinear or uniqueness-by-parity claim is made;
- a cause is attributed to the unbracketed rule-(a) failure;
- an artifact is written out of scope;
- a check fails.

## 1. Three objects, and what B4k establishes about each

- **[MODEL_ASSUMPTION]** The object under audit is the M-FLS radial linearization in the B4s 4th-order Dirichlet-box discretization, $l=0$ sector, as recorded in the B4s and B4k reports. Nothing here concerns the foundational hypothesis.
- **[DERIVATION]** *(i) Exact targets: the index.*
  - Premises:
    - (F), (S), (Ker) and (C) of `REPORT.md` §2.1;
    - Theorem T (`REPORT.md` §2.3, K1);
    - the certified inputs $n(\tilde K_0)=1$, $\ker\tilde K_0=\mathrm{span}(0,a,0)$ and exact $S<0$ at the 12 INDEX-ZERO-PROVEN settings (`REPORT_STEP2.md` S2-1/S2-2; `REPORT_STEP3.md` S3-1/S3-2; `data/lab/b4k/step2/results.csv` and `data/lab/b4k/step3/results.csv`, columns `verdict`, `n_UW`, `nVV_plus_tau`, `S_sign`; the script asserts these columns).
  - Conclusion: $k_r+2k_c+2k_i^-=1-1=0$ for each of the 12 target pairs.
- **[DERIVATION]** *(i) Exact targets: what index zero implies.*
  - Premises: index 0 as just derived; Corollary T1 and Lemma 5 (`REPORT.md` §2.3, K2, K3).
  - Conclusion: every eigenvalue of the target companion matrix lies on $i\mathbb R$, and each nonzero eigenvalue is semisimple and $\mathcal E$-definite. Zero carries a **single Jordan block of length two**, with $\mathcal E$-Gram matrix $\mathrm{diag}(0,S)$.
- **[DERIVATION]** *(i) Exact targets: secular drift.*
  - Premise: the length-two zero block, with chain $A v_0=0$, $A v_1=v_0$.
  - Conclusion: $e^{tA}v_1=v_1+t\,v_0$. The target linear flow therefore has a solution that grows **linearly in $t$** (secular drift along the phase/charge chain). Spectral index zero does **not** imply that all solutions of the linear flow are bounded.
- **[DERIVATION]** *(ii) Re-exports: the count.*
  - Premises: Corollary T0 (`REPORT.md` §2.3, K3), and $K_0^{\rm fl}$ certified nonsingular at all 13 exports (`results.csv` column `K0fl_nonsingular`; step-1 `data/lab/b4k/inertia_w0474_h02_r40.txt`, `n_zero=0`).
  - Conclusion: $k_r+2k_c+2k_i^-=n(K_0^{\rm fl})$ for each re-exported pair.
- **[DERIVATION]** *(ii) Parity correction (task item 5).*
  - Statement: odd inertia of a nonsingular real symmetric $K$ forces **at least one** positive real eigenvalue of the companion matrix $A$, not exactly one.
  - Premise: $\det(A-\lambda I)=\det(\lambda^2I+\lambda G+K)$.
  - Proof:
    1. At $\lambda=0$ this equals $\det K$, whose sign is $(-1)^{n(K)}$.
    2. As $\lambda\to+\infty$ it tends to $+\infty$, because the degree $2n$ is even.
    3. So for odd $n(K)$ the characteristic polynomial changes sign on $(0,\infty)$, and a positive real root exists.
  - Parity alone gives no uniqueness. The t1210 reviewer's $n=3$ example, $K=\mathrm{diag}(-1,-4,-9)$ with nonzero skew $G$, has three positive real roots.
- **[DERIVATION]** *(ii) Uniqueness where it holds.*
  - Premises: the T0 count equals $n(K_0^{\rm fl})=1$, so $k_r=1$ because $2k_c+2k_i^-$ is even (`REPORT_STEP2.md` Lemma B3, S2-8; `REPORT_STEP3.md` S3-7).
  - Conclusion: at the 8 re-exports with $n(K_0^{\rm fl})=1$, the exact floating companion matrix has exactly one positive real eigenvalue. The 8 are (0.70,0.2,40), (0.90,0.2,40), (0.70,0.2,60) and all five step-3a settings (`audit_facts.txt` line "ODD n(K0fl)"). This is a statement about those finite matrices, not a consequence of odd parity.
- **[NUMERICAL_OBSERVATION]** *(ii) The four even re-exports.* At 4 step-2 re-exports $n(K_0^{\rm fl})=2$: (0.30,0.2,40), (0.474,0.2,60), (0.90,0.2,60) and (0.30,0.2,60). Their exact brackets show a net inertia change of −1 at some $i\mu^*$. Which eigenvalues carry the count 2 is not certified (`REPORT_STEP2.md` S2-9; `data/lab/b4k/step2/bracket.csv`, rows with `kind`=imaginary).
- **[NUMERICAL_OBSERVATION]** *(iii) Archived spectrum: what is stored.* The B4s archive stores `dgeev`/`dsyev` outputs, not matrices (`REPORT.md` §8 D4). Archive–export identity is therefore never proven.
- **[HYPOTHESIS]** *(iii) Archive–export identity, per B4k source.* B4k scopes it as follows:
  - Step-1 D4 (`REPORT.md` §8): the step-1 setting differs at `minK2` (−2.235443e-13 stored, −2.448347155e-13 export; `inertia_w0474_h02_r40.txt`, "INFO this run" line).
  - S2-12: (0.70,0.2,40) and (0.30,0.2,40) were *not* bit-identical.
  - S3-10: (0.474,0.1,60) is *probably* identical.
  - S3-11: identity is assumed at step-3 settings #1–#3 and #5.
  - `REPORT_STEP3.md` §5: (0.70,0.1,40) probably differs.

  `audit_facts.txt` "ARCHIVE-vs-EXPORT" lines: `minK2` differs in the printed digits at exactly (0.70,0.2,40), (0.30,0.2,40) and (0.70,0.1,40) among the 12.
- **[DERIVATION]** *(iii) What a comparison needs.* Comparing an archived number with an export number needs no identity premise and is descriptive. Only *attributing* an archived output to a solver error on the archived matrix needs the identity hypothesis.

## 2. Per-setting dual-tolerance table (task item 4)

**[NUMERICAL_OBSERVATION]** Source and rules.
- Source: `data/lab/b4k/audit/dual_tolerance.csv`, recomputed from `data/lab/b4k/step2/results.csv` and `data/lab/b4k/step3/results.csv` (columns `minK_run`, `minK_stored`, `minK_delta`, `minK_tol`, `step1rule_minK_ok`, `minK3_delta`, `step1rule_minK3_ok`).
- Step-1 rule: $|\Delta\min K|\le10^{-8}$.
- Prospective rule: half a printed unit of the stored `minK`, plus $10^{-8}$.
- The script asserts, at every row:
  - the recorded `minK_delta` equals $|$`minK_run`$-$`minK_stored`$|$ to its 4 printed digits;
  - the prospective tolerance re-derived from the printed stored value equals the recorded `minK_tol`;
  - the recorded step-1 flags agree with the deltas;
  - `minK3_delta` $\le10^{-8}$.

**[NUMERICAL_OBSERVATION]** At every row the binding verdict is the preregistered INDEX-ZERO-PROVEN, as recorded. No verdict is relabelled. The `minK3` check passes the step-1 rule at all 12 rows (`audit_facts.txt`: "minK3 step-1 rule FAIL count: 0").

| step | $(\omega,h,r_{\max})$ | N | $\lvert\Delta\min K\rvert$ | prospective tol | step-1 rule | prospective rule | holds under |
|---|---|---|---|---|---|---|---|
| 2 | (0.70,0.2,40) | 199 | 4.270e-8 | 6.0e-8 | no | yes | prospective only |
| 2 | (0.90,0.2,40) | 199 | 3.360e-8 | 6.0e-8 | no | yes | prospective only |
| 2 | (0.30,0.2,40) | 199 | 3.920e-9 | 1.5e-8 | yes | yes | **both** |
| 2 | (0.70,0.2,60) | 299 | 4.270e-8 | 6.0e-8 | no | yes | prospective only |
| 2 | (0.474,0.2,60) | 299 | 1.010e-8 | 6.0e-8 | no | yes | prospective only |
| 2 | (0.90,0.2,60) | 299 | 3.340e-8 | 6.0e-8 | no | yes | prospective only |
| 2 | (0.30,0.2,60) | 299 | 8.600e-10 | 1.5e-8 | yes | yes | **both** |
| 3a | (0.474,0.1,40) | 399 | 2.770e-8 | 6.0e-8 | no | yes | prospective only |
| 3a | (0.30,0.1,40) | 399 | 9.600e-10 | 1.5e-8 | yes | yes | **both** |
| 3a | (0.90,0.1,40) | 399 | 3.740e-8 | 6.0e-8 | no | yes | prospective only |
| 3a | (0.70,0.1,40) | 399 | 2.600e-8 | 6.0e-8 | no | yes | prospective only |
| 3a | (0.474,0.1,60) | 599 | 2.770e-8 | 6.0e-8 | no | yes | prospective only |

- **[NUMERICAL_OBSERVATION]** Tally (`audit_facts.txt` DUAL-TOLERANCE lines):
  - both: 3;
  - prospective only: 9;
  - step-1 only: 0;
  - neither: 0.

  This agrees with `REPORT_STEP2.md` S2-4 (5 of 7 step-2 settings fail the step-1 rule) and `REPORT_STEP3.md` S3-3 (4 of 5).
- **[NUMERICAL_OBSERVATION]** UNCERTIFIED: (0.474,0.2,40). This is the binding step-1 verdict (`data/lab/b4k/summary.txt` VERDICT line; $\Delta=1.01\times10^{-8}$ fails the step-1 rule; `REPORT.md` §5, K15). Its non-binding print-resolution reading (K16) is *not* the verdict and is not relabelled here.
- **[NUMERICAL_OBSERVATION]** Untested by B4k: (0.30,0.1,60), (0.70,0.1,60) and (0.90,0.1,60). These are the step-3b scope (`REPORT_STEP3.md` S3-15; `audit_facts.txt` COVERAGE line).
- **[NUMERICAL_OBSERVATION]** The 16 B4s $l=0$ verdict settings (`data/lab/b4s/spectrum_summary.csv`, rows with `l`=0) split into 12 INDEX-ZERO-PROVEN, 1 UNCERTIFIED and 3 untested.

## 3. Classification tables

Each row is one **[DERIVATION]**, as set out in the labelling convention above.
- "Arch." marks an archived-output statement, object (iii).
- B4k claim IDs: K* from `REPORT.md` §7, S2-* from `REPORT_STEP2.md` §7, S3-* from `REPORT_STEP3.md` §9.
- Data paths: `s2/` is `data/lab/b4k/step2/`, `s3/` is `data/lab/b4k/step3/`, `b4s/` is `data/lab/b4s/`.

### 3a. Technical report (`publication/2026-12/TECHNICAL_REPORT.md`, line numbers of the current, unedited file)

Excluded from the table:
- Lines that concern $l=1,2$ only: l.65 (X4 row), l.114 (B4S-05 $l=1,2$ clause), l.116 (B4S-09) and l.127 (B4S-17).
- Withdrawn statements, which are RETRACTED and not asserted: l.143–146 (B4S-32 … -35).

**3a-i. §3.6 (l.109–129)**

| Loc. | Statement (short) | Class | B4k evidence (section; data file and row) | Reason |
|---|---|---|---|---|
| l.109 | B4S-01: 12 binding INCONCLUSIVE verdicts | CONSISTENT | `REPORT.md` §5; S2-15; S3-14; `s2/summary.txt` line 2, `s3/summary.txt` header | B4k does not re-adjudicate B4s verdicts. |
| l.110 | B4S-02: tolerance-only reading, non-binding | CONSISTENT | same | Not addressed by B4k. Arch. |
| l.111 | B4S-03: max Re λ 1.320615e-7 at (0.30,0.1,60), $l=0$ | CONSISTENT | `audit_facts.txt` "B4S-03" line; setting untested (COVERAGE line; S3-15) | A correctly stated computed (archived) value. B4k has no evidence at that setting. |
| l.112 | B4S-04: supplementary max 3.621616e-7; "both maxima are real eigenvalues in the $l=0$ zero cluster"; margins 7.57e3/2.76e3 | **NEEDS-QUALIFICATION** | S3-7, S3-9; `s3/bracket.csv` settings 1–3; `audit_facts.txt` "B4S-04" lines | "Real" is `dgeev` output (`im_at_max_re`=0) at two settings without exact certification, (0.30,0.1,60) and (0.30,0.05,40). At three bracketed exports, `dgeev`'s split type is certified wrong. The margins reproduce. |
| l.113 | B4S-14: "verdicts may move…"; "no resolved growth at rounding-level precision" | **NEEDS-QUALIFICATION** | Archive-vs-export non-reproducibility: `REPORT.md` §8 D4, S2-12, S3-10, `REPORT_STEP3.md` §5; `audit_facts.txt` ARCHIVE-vs-EXPORT lines; `b4s/verdicts.csv` (R3) | The non-bit-reproducibility is corroborated by B4k at 3 of 12 exports plus the step-1 setting. "May move" is a hypothesis, and "rounding-level precision" is not an error bound (§4 R3). |
| l.115 | B4S-05 $l=0$ clause: "$K_0$ has exactly one eigenvalue below −1e-8 at all 16 …; rests on the non-symmetric eigensolver" | **NEEDS-QUALIFICATION** | K7, S2-1, S3-1, S3-10; `s2/results.csv`, `s3/results.csv` cols `nUW_plus_tau`, `nVV_plus_tau`, `minK2_run`; `inertia_w0474_h02_r40.txt`; `audit_facts.txt` DSYEV lines | The count is archived `dsyev` output on unstored matrices. It is exact for the 13 re-exports. The "rests on the non-symmetric eigensolver" clause is superseded for the 12 exact targets. At (0.474,0.1,60) `dsyev` returns the wrong near-kernel sign on the re-export. |
| l.117 | B4S-07: Jordan chain of length 2 iff $S\ne0$ (finite) | CONSISTENT | Lemma 5, K2; `s2/results.csv`, `s3/results.csv` col `S_sign` = −1 at 12 rows; `summary.txt` "EXACT S" line | Same finite-matrix proposition, independently derived. |
| l.118 | B4S-08: continuum projection formal only | CONSISTENT | `REPORT.md` §5 scope; S2-16; S3-15 (no data row bears) | B4k makes no continuum statement. |
| l.119 | B4S-12: fixed-wall slope vs $S_{\rm dir}$ | CONSISTENT | K10; S2-1; S3-1; `s2/results.csv`, `s3/results.csv` col `S_dir_rel` (max 4.249e-9, in step 3); `summary.txt` "S_dir stored" line | Exact $8\pi hS$ agrees with the archived $S_{\rm dir}$. |
| l.120 | B4S-39: $dQ/d\omega<0$, sign agreement with B2 | CONSISTENT | K10, S2-1, S3-1; `s2/results.csv`, `s3/results.csv` col `S_sign` | The exact discrete $S<0$ has the same sign. Neither result is upgraded. |
| l.121 | B4S-10: C4 slopes; linear-in-$t$ growth dominant | CONSISTENT | K12, K13 (count 2 for the floating pair at the C4 setting); `summary.txt` "PREDICTION" and "INFO exact inertia" lines | Linear-in-$t$ growth is what T1's 2-block gives. B4k makes no time-domain claim. |
| l.122 | B4S-11: C4 masking control | CONSISTENT | same; `summary.txt` | B4k does not bear on the masking result. |
| l.123 | B4S-41: C4 excitation not quantified | CONSISTENT | same | Not addressed by B4k. |
| l.124 | B4S-37/38: C1 and C3 controls | CONSISTENT | `REPORT.md` §3 (B4k's own synthetic control, `data/lab/b4k/synthetic_control.csv`, a separate tool) | B4k does not test the B4s pipeline controls. |
| l.125 | B4S-36: C3 scope ($G=0$) | CONSISTENT | `REPORT.md` §3 | Not bearing. |
| l.126 | B4S-06: analyzer regression checks | CONSISTENT | `REPORT.md` §3 | A software statement. Not bearing. |
| l.128 | B4S-18 (hypothesis): resonance at $\omega=0.90$ | CONSISTENT | `REPORT.md` §5 scope; S2-16 | An infinite-volume hypothesis. B4k is finite-matrix only. |
| l.129 | B4S-40: box energy sign positive | CONSISTENT | T1 with $k_i^-=0$ (`REPORT.md` §2.1, definition of $k_i^-$): every target eigenvalue $i\mu$, $\mu>0$, has $\mu^2\lvert X\rvert^2+X^*KX>0$; S2-2, S3-2; `s2/results.csv` rows ω=0.9 (r 40, 60), `s3/results.csv` row ω=0.9 | Positive sign agrees for the 3 certified ω=0.90 targets. This is a comparison only: the archived mode is on unstored matrices. (0.9,0.1,60) is untested. |

**3a-ii. $l=0$ B4s statements elsewhere in §3**

| Loc. | Statement (short) | Class | B4k evidence (section; data file and row) | Reason |
|---|---|---|---|---|
| l.47 | B4S-15: Dirichlet box cannot represent the continuous spectrum | CONSISTENT | step registers (`REPORT_STEP2.md` §6, `REPORT_STEP3.md` §8: Dirichlet box `COMPUTATIONAL`) | B4k works in the same box. |
| l.49 | B4S-14 part: not bit-reproducible; pinning insufficient | CONSISTENT | `REPORT.md` §8 D4; S2-12; `audit_facts.txt` ARCHIVE-vs-EXPORT lines | Corroborated. This line lacks the l.113 overreach. |
| l.50 | Ladder: X3 "INCONCLUSIVE spectral verdict" | CONSISTENT | S2-15, S3-14 | Verdict unchanged. |
| l.52, l.68 | Result type: necessity only, not a stability result (B4S-13) | CONSISTENT | `REPORT.md` §5 | B4k makes no stability claim either. |
| l.61 | X2 not established (B4S-27) | CONSISTENT | S3-15 | Not addressed. |
| l.63 | X3 ($l=0$) row: INCONCLUSIVE; "$K_0$ has exactly one eigenvalue below $-10^{-8}$, so the $l=0$ result rests on the non-symmetric eigensolver" | **NEEDS-QUALIFICATION** | as l.115 | Same overreach as l.115. The INCONCLUSIVE verdicts are untouched. |
| l.150 | B4S-23: open rigorous $l=0$ count | **NEEDS-QUALIFICATION** | K1; S2-2; S3-2; `s2/results.csv`, `s3/results.csv` col `verdict` | Still open in the continuum. The question should say that the finite-matrix count is derived (T) and certified for 12 targets. |
| l.151 | B4S-24: continuum Jordan structure open | CONSISTENT | K2 (finite 2-block); S2-16 | The question concerns the continuum. The finite structure agrees, and nothing needs changing. |
| l.153 | B4S-20: nonlinear/orbital stability open | CONSISTENT | `REPORT.md` §5 | Not addressed. |
| l.155 | B4S-19/21: other ω, $l\ge3$, continuum near 0 | CONSISTENT | S2-16, S3-15 | Not addressed. |
| l.156 | B4S-28/29 (the $l=0$ parts; B4S-22 is $l\ge1$) | CONSISTENT | S3-15 | Not addressed. |
| l.159 | B4S-27: noded states, 3D check | CONSISTENT | S3-15 | Not addressed. |
| l.161 | B4S-25/26/30/31: ω=0.90 resonance, refinement rule, reproducibility, novelty | CONSISTENT | S2-16 (novelty of T unknown); `REPORT.md` §8 D4 | B4k corroborates B4S-30. |
| l.165 | B4S-13: necessity only | CONSISTENT | `REPORT.md` §5 | — |
| l.166 | B4S-16: linear-in-$t$ Jordan growth not excluded | CONSISTENT | K2, K3 (T1: zero is one 2-block for each target) | B4k sharpens it for the 12 targets: secular growth is *present*, not merely not excluded. |
| l.169 | 12 binding INCONCLUSIVE, $l\le2$ (B4S-01) | CONSISTENT | as l.109 | — |
| l.196 | U-A4: 12 INCONCLUSIVE, tolerance-only reading, max 1.320615e-7 | CONSISTENT | as l.109–111 | Arch. |
| l.197 | U-A5: "$K_0$ exactly one eigenvalue below −1e-8 at 16 settings" | **NEEDS-QUALIFICATION** | as l.115 | Archived-output count. The stored-output qualifier is missing (W2). |

### 3b. Claims register (`publication/2026-12/CLAIMS_REGISTER.md`, $l=0$-bearing B4S entries)

Excluded from the table:
- $l\ge1$ only: B4S-09, B4S-17 and B4S-22.
- RETRACTED: B4S-32 … B4S-35.
- The $l=1,2$ clause of B4S-05.

| Entry | Class | B4k evidence (section; data file and row) | Note |
|---|---|---|---|
| B4S-01 | CONSISTENT | `REPORT.md` §5; S2-15; S3-14; `s3/summary.txt` lines 2–3 | Not re-adjudicated. |
| B4S-02 | CONSISTENT | same | Arch. |
| B4S-03 | CONSISTENT | `audit_facts.txt` "B4S-03" line (setting not covered) | Arch. "computed" value. |
| B4S-04 | **NEEDS-QUALIFICATION** | S3-7, S3-9; `s3/bracket.csv` settings 1–3; `audit_facts.txt` "B4S-04" lines | See l.112. Printed values: `max_re`=3.621616e-7, `zero1_abs`=3.621615e-7, `zero2_abs`=3.621616e-7 (R4). |
| B4S-05 ($l=0$ part) | **NEEDS-QUALIFICATION** | K7, S2-1, S3-1, S3-10; `s2/results.csv`, `s3/results.csv` cols `minK2_run`, `n_K0fl`, `nVV_plus_tau`; `inertia_w0474_h02_r40.txt` | See l.115. |
| B4S-06 | CONSISTENT | `REPORT.md` §3 | Software check. Not bearing. |
| B4S-07 | CONSISTENT | Lemma 5, K2; `s2/results.csv`, `s3/results.csv` col `S_sign` | — |
| B4S-08 | CONSISTENT | S2-16, S3-15 | — |
| B4S-10, -11, -41 | CONSISTENT | K12, K13; `data/lab/b4k/summary.txt` | — |
| B4S-12 | CONSISTENT | K10; `s2/results.csv`, `s3/results.csv` col `S_dir_rel` | — |
| B4S-13 | CONSISTENT | `REPORT.md` §5 | — |
| B4S-14 | **NEEDS-QUALIFICATION** | `REPORT.md` §8 D4; S2-12; S3-10; `audit_facts.txt` ARCHIVE-vs-EXPORT lines; `b4s/verdicts.csv` | See l.113 and §4 R3. |
| B4S-15 | CONSISTENT | `REPORT_STEP2.md` §6, `REPORT_STEP3.md` §8 | — |
| B4S-16 | CONSISTENT | K2, K3; S2-2, S3-2; `s2/results.csv`, `s3/results.csv` col `S_sign` (S≠0 ⇒ 2-block) | See l.166. |
| B4S-18 | CONSISTENT | `REPORT.md` §5 scope | — |
| B4S-19, -20, -21 | CONSISTENT | S2-16, S3-15 | Open questions B4k leaves open. |
| B4S-23 | **NEEDS-QUALIFICATION** | K1; S2-2; S3-2; `s2/results.csv`, `s3/results.csv` col `verdict` | See l.150. |
| B4S-24 | CONSISTENT | K2 (finite 2-block), S2-16 | See l.151. |
| B4S-25 … -31 | CONSISTENT | S2-16, S3-15; `REPORT.md` §8 D4 (bears on B4S-30) | Open questions. |
| B4S-36, -37, -38 | CONSISTENT | `REPORT.md` §3; `data/lab/b4k/synthetic_control.csv` (B4k's own control, separate tool) | Not bearing. |
| B4S-39 | CONSISTENT | K10; `s2/results.csv`, `s3/results.csv` col `S_sign` | — |
| B4S-40 | CONSISTENT | T1 with $k_i^-=0$; S2-2, S3-2; `s2/results.csv` rows ω=0.9, `s3/results.csv` row ω=0.9 | See l.129. |

**[NUMERICAL_OBSERVATION] Tally.**
- 0 CONTRADICTED.
- NEEDS-QUALIFICATION: **6 report locations** (l.63, 112, 113, 115, 150, 197) and **4 register entries** (B4S-04, B4S-05 $l=0$ part, B4S-14, B4S-23).
- Every other row of Tables 3a and 3b is CONSISTENT.

**[DERIVATION]** Why nothing is CONTRADICTED.
- Premises: the reasons in the NEEDS-QUALIFICATION rows.
- Each such statement is true of the object it actually describes, the archived output (iii) or the continuum question.
- It overreaches only when read as a statement about the matrices (i)/(ii), or as certified.

## 4. Finding-resolution logs

### 4a. Final review of t1208-cb1519 (R1–R6)

**[NUMERICAL_OBSERVATION]** Provenance of the list. The R1–R6 list is taken from the t1208-cb1519 review as relayed in the earlier continuation brief. That review record is not committed under `docs/research/review-records/`, so the completeness of R1–R6 cannot be checked from this snapshot (t1210 finding F7).

| ID | Disposition | Where / reason |
|---|---|---|
| R1 (major) | **Resolved** | §1 (iii) and W3/W5b. **[HYPOTHESIS]** Each identity premise carries its source scope: step-1 D4, S2-12, S3-10/S3-11, `REPORT_STEP3.md` §5. **[DERIVATION]** Comparisons are descriptive, and only same-matrix attribution needs identity. **[NUMERICAL_OBSERVATION]** The `dsyev` near-kernel sign error at (0.474,0.1,60) is stated about the **export**, which needs no identity premise: run minK2 = −2.581e−13 vs exact $n(K_{VV})=0$, the 1 disagreement among 13 exports (`audit_facts.txt` DSYEV lines). |
| R2 (major) | **Contested (out of scope); the failure is real** | **[NUMERICAL_OBSERVATION]** `python3 -I sim/lab/d1_register/check_register.py` reports `RESULT: FAIL (6 problems)`. These are unmapped review records of t1207-824fa8, t1207-a717e8, t1208-147b11, t1208-2a9e35, t1208-776601 and t1208-9b10a8 in `sim/lab/d1_register/review_mapping_r2.json`. **[DERIVATION]** That file is outside `scope_paths`, and this patch does not touch the register, so the patch neither causes nor changes the failure. The t1210 reviewer confirmed this (F7). The reason is procedural, not scientific. |
| R3 (major) | **Resolved** | **[NUMERICAL_OBSERVATION]** `audit_facts.txt` B4S-14 lines: the largest strict increase is 1.3206145991971e-7 at (0.30, $l=0$, $r_{\max}=60$). This is below the 1e-6 tolerance, and the maximum is below the 1e-3 GROWING threshold. 23 of 24 $(\omega,l,r_{\max})$ pairs show a positive strict increase. **[DERIVATION]** These are threshold comparisons supporting the tolerance reading only. They are not a forward-error bound. **[HYPOTHESIS]** A verdict flip on a future rerun is a hypothesis. See W4. |
| R4 (minor) | **Resolved** | **[NUMERICAL_OBSERVATION]** At (0.30,0.05,40): `max_re`=3.621616e-7, `zero1_abs`=3.621615e-7, `zero2_abs`=3.621616e-7, `im_at_max_re`=0. The relative difference from zero1 is 2.76e-7 and from zero2 is 0, within the 1e-6 relative audit tolerance. "Real" is solver output at an uncertified setting. |
| R5 (minor) | **Resolved in proposed wording; not applied** | W2 puts the stored-output qualifier in the U-A5 text itself. The report is not edited, so no unchecked count is introduced. |
| R6 (minor) | **Resolved** | References: Horn–Johnson stays unverified. Bronski–Johnson–Kapitula is verified against its Crossref record in this session (t1210 F5). |

### 4b. r0 review of this task (t1210, F1–F7)

| ID | Disposition | Where |
|---|---|---|
| F1 (major) | **Resolved** | l.150 and l.151 are split (B4S-23 NEEDS-QUALIFICATION, B4S-24 CONSISTENT), consistent with Table 3b and W6. U-A5 (l.197) is added as NEEDS-QUALIFICATION, so the report tally is genuinely 6 (l.63, 112, 113, 115, 150, 197). B4S-06 is added to 3b. The exclusion notes list B4S-09, -17, -22 ($l\ge1$) and B4S-32 … -35 (RETRACTED). §3a-ii now covers every $l=0$ B4s statement outside §3.6. |
| F2 (major) | **Resolved** | Every substantive bullet in §1, §2, §3 (tally) and §4 has one label from the vocabulary. The tables are labelled once, as [DERIVATION] rows. W1–W6 are recast as single-label statement units (§5), and the "documented pinned rerun moved none" fact is moved into W4's [NUMERICAL_OBSERVATION] unit. No compound tags remain. |
| F3 (minor) | **Resolved** | Explicit paths are given on every row where B4k data exist (B4S-16, -23, -40 included). B4S-36 … -38 cite `REPORT.md` §3. B4S-14 and l.113 cite the archive-vs-export evidence (D4, S2-12, S3-10, ARCHIVE-vs-EXPORT lines). |
| F4 (minor) | **Resolved** | W2 gives near-kernel magnitudes 1.043e-15 to 3.892e-13 (new `audit_facts.txt` line "ARCHIVED l=0 minK2") and says "12 certified exact targets". W5b cites the 7 real brackets, now emitted by the script ("REAL BRACKET" lines; overall [1.005174e-8, 5.740731e-8]; `s2/bracket.csv`, `s3/bracket.csv`). |
| F5 (minor) | **Resolved** | The Crossref record for DOI 10.1007/s00220-014-1949-5 was retrieved in this session (journal, volume 327(2), pages 521–550, 2014), as was the arXiv abstract page. The reference entry now says so. |
| F6 (minor) | **Resolved** | `b4s_l0_audit.py`: the dead `if … pass` is removed. New assertions: `minK_delta` and `minK3_delta` against run−stored, the minK3 step-1 flag, `n_UW`=1, the shifted-inertia counts (`nUW_±tau`=1, `nVV_minus_tau`=1, `nVV_plus_tau`=0), `nVV_unprojected` = `n_K0fl`−1, nonsingularity and $S<0$. A step-1 export check covers the `dsyev` sign and the count below −τ. The real-bracket bounds are emitted. A `--self-test` mutation control rejects 10/10 corrupted rows, including the `minK_delta` corruption that previously went unnoticed. `dual_tolerance.csv` is byte-identical to the previous version. |
| F7 (suggestion) | **Resolved** | Provenance note at the top of §4a. R2 is unchanged. |

**[DERIVATION]** Coordinator's Lemma 1 check. Premise: $(EA)^*=-EA$. Then $w^*EAv=w^*(-(EA)^*)v=-(EAw)^*v$. The step-1 text (`REPORT.md` §2.2, l.66) agrees, so there is no finding.

## 5. Proposed replacement wording (drop-in statement units)

Each unit below carries exactly one label, in the `TECHNICAL_REPORT.md` §3 format (check_section3.py rule R5).

**[DERIVATION]** Rule R7 requires each unit's label to equal the kind of a cited register entry. Units marked "needs a B4k register entry" cite B4k claims that have no register entry yet. Inserting them therefore requires an authorized register task first. This audit creates no register entries.

**N3 scope clause.** It is appended verbatim to the text of every unit, inside the unit, and is not a separate unit:

> *This statement concerns the finite Dirichlet-box $l=0$ matrices of the B4s discretization of the classical two-field M-FLS linearization about the nodeless radial soliton, at the named settings only. It makes no claim about the continuum operator, nonlinear or orbital stability, boundedness of all perturbations, other models, or the foundational Dynamic-Space Hypothesis.*

**W1. X3 ($l=0$) row, l.63.** A table row holds one unit, so the row keeps the archived statement only. The exact-target content moves to W1b–W1e in §3.6.
- **W1a.** **[NUMERICAL_OBSERVATION]** Binding preregistered B4s verdict INCONCLUSIVE at all four sampled $\omega$ (unchanged). The archived `dsyev` output counts one eigenvalue of $K_0$ below $-10^{-8}$ at all 16 $l=0$ verdict settings. This is solver output on matrices that were not stored. For the exact $l=0$ index of the symmetry-restored target matrices, see §3.6 (B4k). + N3. Cites B4S-01 and B4S-05 (R7 satisfied).

**W1b–W1e. New §3.6 units, after l.115.**
- **W1b.** **[NUMERICAL_OBSERVATION]** For the 13 floating-point $l=0$ matrices that B4k re-exported with the unmodified B4s functions, exact rational inertia confirms one eigenvalue below $-10^{-8}$. Whether these equal the archived matrices is not established. + N3. Needs a B4k register entry.
- **W1c.** **[DERIVATION]** At the 12 B4k INDEX-ZERO-PROVEN settings, the exact rational symmetry-restored target pairs $(\tilde K_0,G)$ have $k_r+2k_c+2k_i^-=0$ (B4k Theorem T with exact certificates). All their eigenvalues lie on the imaginary axis. + N3. Needs a B4k register entry.
- **W1d.** **[DERIVATION]** For each of these target pairs, zero carries a Jordan chain of length two, which **allows linear secular growth** $e^{tA}v_1=v_1+tv_0$. Index zero therefore does not mean that all solutions are bounded. + N3. Cites B4S-07 and B4S-16 (R7 satisfied).
- **W1e.** **[NUMERICAL_OBSERVATION]** Coverage: the step-1 setting (0.474,0.2,40) is UNCERTIFIED (binding). (0.30,0.1,60), (0.70,0.1,60) and (0.90,0.1,60) are untested. The INDEX-ZERO-PROVEN verdicts hold under the prospectively fixed minK rule at all 12 settings, and under the step-1 rule $\lvert\Delta\min K\rvert\le10^{-8}$ only at (0.30,0.2,40), (0.30,0.2,60) and (0.30,0.1,40). + N3. Needs a B4k register entry.

**W2. Replaces l.115 and the B4S-05 $l=0$ part; also U-A5, l.197.**
- **W2a.** **[NUMERICAL_OBSERVATION]** The archived `dsyev` output has exactly one eigenvalue below −1e-8 at all 16 $l=0$ verdict settings (most negative between −0.1749314 and −0.04686320). This is solver output on unstored matrices. The strict archived count `n_neg_K` is 2 at 9 of the 16, where the archived near-kernel eigenvalue is negative with magnitude 1.043e-15 to 3.892e-13. D6 does not apply to $l=0$. + N3. Cites B4S-05.
- **W2b.** **[NUMERICAL_OBSERVATION]** At (0.474,0.1,60), `dsyev` applied to the B4k re-export returns a negative near-kernel eigenvalue (−2.58e-13), whereas the exact inertia of that matrix has no eigenvalue below zero in its $K_{VV}$ block ($n(K_{VV})=0$, so $n(K_0^{\rm fl})=1$). The $l=0$ index statement for the 12 certified exact targets comes from B4k (W1c), not from the non-symmetric eigensolver. + N3. Needs a B4k register entry.

**W3. Replaces l.112 and B4S-04.**
- **W3a.** **[NUMERICAL_OBSERVATION]** The largest archived Re λ values, 1.320615e-7 at (0.30,0.1,60) and 3.621616e-7 at (0.30,0.05,40), were returned by `dgeev` with zero imaginary part. Their moduli match the archived zero-cluster moduli to ≤ 1e-6 relative (3.621615e-7 and 3.621616e-7 at the latter). Neither setting has exact certification, so "real" is solver output. Margins below 1e-3: 7.57e3 and 2.76e3, not four orders of magnitude. + N3. Cites B4S-03 and B4S-04.
- **W3b.** **[NUMERICAL_OBSERVATION]** At the three bracketed exports (0.474,0.1,40), (0.30,0.1,40) and (0.90,0.1,40), exact brackets show that `dgeev`'s split *type* is wrong on the re-exported matrix. Archived outputs are attributed to the same error only under a matrix-identity hypothesis (B4k S3-10/S3-11). + N3. Needs a B4k register entry.

**W4. Replaces l.113 and B4S-14.**
- **W4a.** **[NUMERICAL_OBSERVATION]** The rounding-level values that drive the strict refinement reading are not bit-reproducible across the documented reruns, and the documented pinned reruns (B4s `REPORT.md`, reproducibility notes, l.345–348) left every verdict flag identical. The largest archived strict increase, 1.32e-7, is below the 1e-6 tolerance and far below the 1e-3 threshold. These are threshold comparisons, not error bounds. + N3. Cites B4S-14.
- **W4b.** **[HYPOTHESIS]** A future rerun could move an individual binding verdict between INCONCLUSIVE and NO RESOLVED GROWING MODE. + N3. Needs a register entry of kind HYPOTHESIS. Alternatively, keep only W4a.

**W5. New §3.6 units on the floating pairs.**
- **W5a.** **[DERIVATION]** Each re-exported $K_0^{\rm fl}$ is nonsingular. Where its exact inertia is odd, the companion matrix has **at least one** positive real eigenvalue, from the sign of $\det$. Odd parity alone does not give uniqueness. + N3. Needs a B4k register entry.
- **W5b.** **[NUMERICAL_OBSERVATION]** At the eight re-exports with $n(K_0^{\rm fl})=1$, the B4k count gives exactly one positive real eigenvalue. Exact brackets at seven of them place it in $[1.005\times10^{-8},5.741\times10^{-8}]$ (B4k `step2/bracket.csv`, `step3/bracket.csv`). This eigenvalue is absent from the exact targets. `dgeev` misses it at three bracketed settings. At (0.474,0.1,60) rule (a) also fails, but no bracket was computed and **no cause is attributed**. + N3. Needs a B4k register entry.

**W6. Replaces l.150 and B4S-23.**
- **W6a.** **[OPEN_QUESTION]** Open: an infinite-volume $l=0$ index statement, with a function space and constraint scalar suited to a massless partner field. The finite-matrix count is derived (B4k Theorem T, novelty unknown) and certified for 12 exact targets. It does not transfer to the continuum. + N3. Cites B4S-23.

**[DERIVATION]** None of W1–W6 changes a status or a verdict. Premise: each unit restates a recorded verdict or adds a scoped qualifier.

## 6. What was not done, and why

- **[DERIVATION]** Report and register not edited. The earlier attempt's applied patch (4 files: this document, the script and its two outputs) did not edit them, and the task limits edits to that file set. Applying W1–W6 also needs B4k register entries for the units marked above (R7). That is an authorized register and editorial task.
- **[OPEN_QUESTION]** Step 3b, (0.30/0.70/0.90, 0.1, 60), is untested. In particular, it is open whether the archived (0.30,0.1,60) maximum is a genuine real pair of its assembled matrix.
- **[OPEN_QUESTION]** The cause of the rule-(a) FAIL at (0.474,0.1,60) is unattributed (S3-8).
- **[OPEN_QUESTION]** The continuum $l=0$ count and Jordan structure for a massless partner field (B4S-23/24) remain open.

## 7. Model-assumptions register (neutrality §3)

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Classical two-field M-FLS on flat $\mathbb R^{1,3}$. Identification with dynamical space is a candidate interpretation only | `IMPOSED` | TR §3.1 |
| Mathematical model | Linearization about the nodeless radial soliton; $l=0$ gyroscopic pencil $\ddot X+G\dot X+KX=0$ | `IMPOSED` + `DERIVED` | `REPORT.md` §2.1 |
| Discretization | B4s 4th-order radial grid, $h\in\{0.2,0.1\}$ | `COMPUTATIONAL` | B4k step registers |
| Regulator / cutoff | Dirichlet box $r_{\max}\in\{40,60\}$ (no continuum) | `COMPUTATIONAL` | B4S-15 |
| Boundary conditions | Dirichlet at $r_{\max}$ | `COMPUTATIONAL` | B4s report |
| Other numerical choices | Exact rational inertia (targets, exports); IEEE double for archive and export; tolerance rules of §2 | `COMPUTATIONAL` | `results.csv` |
| Excitation ladder | X0 radial ansatz imposed · X1 numerical existence · X2 not established · X3 finite-matrix $l=0$ index 0 at 12 exact targets (spectral criterion, not dynamics; secular growth allowed) · X4 not addressed here · X5 not addressed | mixed | §1–§2 |
| Geometric facets | dimensionality, background, coordinates `IMPOSED`; grid `COMPUTATIONAL` | `IMPOSED`/`COMPUTATIONAL` | TR §3.2 |
| Result type | Audit of conditional finite-matrix spectral statements | — | — |
| Scope sentence (N3) | "This result holds for the finite Dirichlet-box $l=0$ matrices of the B4s discretization of the M-FLS linearization at the named settings." A model-specific qualification here is not a statement about the foundational hypothesis. | | §5 |

## 8. Reproduction

```
python3 -I sim/lab/b4k/audit/b4s_l0_audit.py              # writes data/lab/b4k/audit/{audit_facts.txt,dual_tolerance.csv}
python3 -I sim/lab/b4k/audit/b4s_l0_audit.py --self-test  # SELF-TEST: 10/10 corrupted rows rejected
python3 -I sim/lab/d2_report/check_section3.py            # unchanged report: PASS
python3 -I sim/lab/d1_register/check_register.py          # FAIL (6), pre-existing, see R2
```

**[NUMERICAL_OBSERVATION]** Repository checks were run on the final working tree. This is not a clean git checkout, because the workspace is not a git repository.
- make verify: "SUMMARY: 30 passed, 0 failed".
- make replay-check: "REPLAY REGRESSION CHECKS: 82 passed, 0 failed".
- make stage0-verify: VERIFIED OK, both optimization levels.

## References

- Bronski, J. C., Johnson, M. A., Kapitula, T., "An instability index theory for quadratic pencils and applications", *Commun. Math. Phys.* **327**(2), 521–550 (2014), DOI 10.1007/s00220-014-1949-5; arXiv:1207.3764.
  - Used for context only. No theorem from it is relied on.
  - Retrieved in this session: the Crossref record of the DOI (title, authors, journal, volume, issue, pages, year) and the arXiv abstract page.
- Horn, R. A., Johnson, C. R., *Matrix Analysis*, 2nd ed., Cambridge UP (2013), Thm 4.5.8 (Sylvester's law of inertia), as cited in B4k `REPORT.md`. **Not retrieved; unverified.**
