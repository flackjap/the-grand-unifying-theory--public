# D1 r7 report: cross-provider verification verdicts in the claims register (task t1214-581e15, continue_from t1214-813bfc)

Author: Claude (research-author role), 2026-12-14. Scope (N3): bookkeeping of the claims register and its checker. No physics computation and no status change. Nothing here bears on the foundational hypothesis.

## 1. Question, success and failure conditions (fixed before the work)

Question: do the register notes state exactly what the two merged verifications found, without any status change? The verifications are `research/track-b/B4k-krein-index/xp-verify/REPORT.md` (XP) and `research/track-b/B6d-two-body-solver-control/xverify-stage2b/VERIFICATION.md` (XV).

Success requires all of the following:
- 14 r7 notes with exact verdict words.
- The B4K-22 correction to $\mathbf D=S/\lVert\Phi\rVert^2$, with the Q1 verdict kept under P3(c).
- R19 (r6 rows unchanged) and R20 (statuses equal the r6 baseline).
- An unchanged rule hash.
- `check_register.py` exits 0.
- One failing negative control per new binding.

Failure would be any of: a promotion, an edited Claim, Kind, Scope or Source cell, an asserted "factor one", or a write outside scope.

## 2. Starting state (important)

The t1214-813bfc revision-3 patch was **not applied** to this workspace (`.lab/CONTINUATION.json`: `applied: false`). The integration rules rejected it because it wrote `research/track-b/B4k-krein-index/ERRATA_STEP4.md`, which is outside the scope paths. This attempt therefore restarts from the merged r6 tree and stays inside the scope paths. No ERRATA file is created. The B4K-22 correction lives in the register's r7 note and in TR §3.13.

## 3. What changed

| File | Change |
|---|---|
| `publication/2026-12/CLAIMS_REGISTER.md` | Adds the "D1 r7 revision note" section and the table "Per-entry notes, r7: cross-provider verification verdicts" (B4K-20, B4K-22 … B4K-26, B6D-13 … B6D-20). The Reviews/PRs cells of those 14 rows are extended. No Claim, Kind, Scope, Source or Status cell is edited. |
| `sim/lab/d1_register/make_r6_rows_sha256.py` | Snapshot script, run once on the unedited r6 register (sha256 `da60321b…69ec`). |
| `sim/lab/d1_register/r6_rows_sha256.json`, `r6_status_baseline.json` | 283 row hashes and 283 statuses as of r6. |
| `sim/lab/d1_register/review_mapping_r7.json` | Strictly additive. Same rule hash `2bf92c72…2ab2`. Maps no artifacts and no entries. `other_records` covers the five t1213 tasks. |
| `sim/lab/d1_register/value_map_r7.json` | Specs for R21 and R22. |
| `sim/lab/d1_register/check_register.py` | Adds R19–R22 and the controls `--r7-verdict`, `--r7-drop-note` and `--r7-factor-one`. No earlier check, threshold or control is changed. |
| `data/lab/d1_register/check_pass_r7.log` and `check_r7_negcontrol_*.log` | Pass log and the four control logs. |

The new checks:
- **R19:** Claim, Kind, Scope and Source of all 283 r6 rows are unchanged.
- **R20:** every status equals the r6 baseline.
- **R21:** each r7 note has its exact verdict word. That word stands on the cited line of XP or XV, and the note cites the line. The B4K-22, B4K-23, B4K-25 and B6D-20 notes must also contain their required correction phrases.
- **R22:** every occurrence of "factor one" in the register, the TR or the article is negated in its sentence, or sits in a row whose Reviews cell withdraws it. TR §3.13, §3.17, §4.5 and §7.2 are also checked for required and forbidden phrases.

## 4. Results

- **NUMERICAL_OBSERVATION** (`python3 -IB sim/lab/d1_register/check_register.py --brief --log data/lab/d1_register/check_pass_r7.log`, exit 0): RESULT: PASS. R14 248/248, R17 265/265, R19 283/283, R20 283/283, R21 14 notes, R22 5 factor-one occurrences, all negated or withdrawn. Status counts are unchanged: UNREVIEWED 176, UNREVIEWED · CONTESTED 2, REVIEWED-SAME-PROVIDER 37, REVIEWED-CROSS-PROVIDER 45, RETRACTED 23.
- **NUMERICAL_OBSERVATION** (negative controls, each exit 1):

| Control | Rule that failed |
|---|---|
| `--r7-verdict B6D-13 CONFIRMED` | R21 only |
| `--r7-factor-one` | R22 only |
| `--promote B6D-20 REVIEWED-CROSS-PROVIDER` | R20, plus the existing R11 rule check and the header-count check |
| `--r7-drop-note B4K-22` | R21 only |

- **DERIVATION** (B4K-22; premises: Theorem T's premises and BJK §2–§3 as quoted in XP V1). $\mathbf D=S/\lVert\Phi\rVert^2$ for the unit vector, and $n^-(\mathbf D)=[S<0]$. Q1 stays SPECIAL-CASE-OF-PUBLISHED by P3(c). "Factor one" is withdrawn in the r7 note. The claim cell is kept as the r4 record, as rule (no rewriting of Claim cells) requires.

## 5. Disposition of the open findings of the final t1214-813bfc review

| Finding | Disposition |
|---|---|
| R7-03 (major; unmapped t1213 records) | **Resolved.** `sim/lab/d1_register/**` is now in scope. The five tasks are accounted for in `sim/lab/d1_register/review_mapping_r7.json` (`other_records`). The checker passes (`data/lab/d1_register/check_pass_r7.log`). None of them is promoted or promotes anything. |
| R7-13 (minor; `ker P(λ)^2` in `v1_normalisation_check.py`) | **Moot in this tree.** That script was part of the unapplied revision-3 patch and does not exist here. Revision 0 had no Jordan-chain script. Revision 1 adds `sim/lab/d1_register/bjk38_jordan_control.py`, which uses the Keldysh chain ($P(i)v_0=0$, $P'(i)v_0=0$, $v_1=0$) and the first-order chain. It does not use $\ker P(\lambda)^2$, so the R7-13 concern does not apply (§7.2). |
| R7-14 (minor; make targets not re-run) | Not done in revision 0 (time). **Resolved in revision 1**; see §7.3 (R7-REV-01) and §7.4. |
| R7-15 (minor; Lin–Zeng locator, change-log) | **Moot / avoided.** No §1-vs-§2.4 "more complicated" citation is made in this patch. The Lin–Zeng locators used are exactly those printed in XP: (2.12), (2.13), §2.4 after Remark 2.10, Proposition 2.1, Remark 2.15. The revision-3 change-log does not exist in this tree. |
| R7-16 (suggestion; TR §8.1 gate wording) | **Resolved** in TR §8.1, so the wording matches §4.5 (see D2_R10_REPORT.md). |
| R7-11, R7-12 (resolved in revision 3) | Revision 0 of this task: **not regressed, but not carried** (the text below is kept as the revision-0 record). **Revision 1: R7-11 is carried with retrieved sources; see §7.2 and §7.3.** Their text was never in this tree. R7-11's Jordan-chain caveat on BJK (3.8) rested on sources retrieved in the earlier session, which were not retrieved in this one. It is therefore listed as an open item, not asserted. R7-12 concerned article §6 wording. This task permits only the two-centre passage of the article, and the current §6 sentence is correct under (A4). |

## 6. Model-assumptions register (neutrality §3)

No model is introduced or assessed. The register entries keep the model-assumption registers of XP and XV. The Jordan-chain control below is a finite-matrix example that satisfies Theorem T's premises. It is not a model of the M-FLS soliton.

## 7. Revision 1 (response to the cross-provider review of this task, verdict "revise")

### 7.1 Scope note (R7-REV-07)

XP's verdict table also contains V6/B4K-36, V7/B4K-37 and V8/B4K-38 (XP:14–16, all CONFIRMED). The findings table names B4K-17, B4S-23 and B4S-24 at XP:103–105. All six were outside the r7 entry list that the task fixed (B4K-20, B4K-22 … B4K-26, B6D-13 … B6D-20), so they were deliberately not given r7 notes. They remain for a later register pass. No status follows from XP for them either, because a verification report is not a review record under the D1 r2 rule.

### 7.2 Sources retrieved in this session (R7-REV-02)

Both sources were retrieved on 2026-12-14 as arXiv TeX e-prints into `$LAB_SCRATCH`. The PDFs could not be converted to text, because no PDF tool is installed.

- Bronski, Johnson & Kapitula, *An instability index theory for quadratic pencils and applications*, `arXiv:1207.3764v1`, file `QuadraticPencil13.tex`.
  - **ESTABLISHED** (as printed in §3): just before (3.8), the negative Krein index is defined as $k_i^-(\lambda):=n(\mathcal L|_{E_\lambda})$ on the generalized eigenspace of the first-order linearization.
  - The text then writes $(\mathcal A-\lambda^2\mathcal C)|_{\Pi_1E_\lambda}=-\lambda\mathcal P_2'(\lambda)|_{\Pi_1E_\lambda}$. It justifies this by "$\lambda$ being an eigenvalue with associated eigenfunction $u$ means that $\mathcal P_2(\lambda)u=0$". It then *defines* (3.8) as $k_i^-(\lambda):=n(-\lambda\mathcal P_2'(\lambda)|_{E_\lambda})$ with $E_\lambda=\mathrm{gker}(\mathcal P_2(\lambda))$.
  - Theorem 3.1 follows (3.9)–(3.11).
- Lin & Zeng, *Instability, index theorem, and exponential trichotomy for Linear Hamiltonian PDEs*, `arXiv:1703.04016v4`.
  - **ESTABLISHED** (as printed in §2): $k^{\le0}(i\mu)=n^{\le0}(L|_{E_{i\mu}})$, summed over $\mu>0$, and $k_0^{\le0}=n^{\le0}(\langle L\cdot,\cdot\rangle|_{E_0/\ker L})$.
  - Theorem 2.3 gives $k_r+2k_c+2k_i^{\le0}+k_0^{\le0}=n^-(L)$.
  - The remark after Corollary 2.1 ("R:subtlety") says that $k^{\le0}$, not $k^-$, is the correct choice when the form is degenerate.

**DERIVATION** (premises: the printed text above).
- The step from $n(\mathcal L|_{E_\lambda})$ to the pencil form (3.8) uses only the eigenvector equation.
- On a generalized eigenspace that contains an imaginary Jordan chain, the two forms need not agree. The operative count is therefore the first-order energy form on $E_{i\mu}$. This is BJK's own first definition, and it is the form used in Lin–Zeng (2.12)–(2.13).
- Theorem T counts $k_i^-$ with the energy form $E=\mathrm{diag}(K,I)$, so T, the Q1 verdict and the factor $S/\lVert\Phi\rVert^2$ are unaffected.

**NUMERICAL_OBSERVATION** (`python3 -IB sim/lab/d1_register/bjk38_jordan_control.py`, exit 0, 7/7 PASS; log `data/lab/d1_register/bjk38_jordan_control.log`). Exact Gaussian-integer arithmetic.
- Setup: $K=\mathrm{diag}(-1,-1,0)$, $G$ skew with block $\begin{pmatrix}0&2\\-2&0\end{pmatrix}$, $\Phi=e_3$, $X_1=0$, $S=1$.
- Results: $\det P(\lambda)=\lambda^2(\lambda^2+1)^2$, and $\operatorname{rank}P(i)=2$, so there is one length-two chain at $i$.
  - The first-order chain is $z_0=(v_0,iv_0)$, $z_1=(0,v_0)$ with $v_0=(1,-i,0)$.
  - The Keldysh chain is $v_0$, $v_1=0$, since $P'(i)v_0=0$.
  - On $E_i$ the energy-form Gram matrix is $\begin{pmatrix}0&-2i\\2i&2\end{pmatrix}$, with determinant $-4$, so $n^-=1$.
  - The pencil form $-iP'(i)$ is positive semidefinite, so $n^-=0$.
- T's count $n^-(K)-[S<0]=2$ agrees with the energy form ($2k_i^-=2$) and disagrees with the pencil form (3.8), which gives $0$.
- The control uses the Keldysh chain and the first-order chain, not $\ker P(\lambda)^2$ (the R7-13 concern).
- Scope: finite real gyroscopic pencils only. The reviewer's independent 2×2 example points the same way.

### 7.3 Disposition table

| Finding | Disposition |
|---|---|
| R7-REV-01 (major; make targets not run) | **Resolved.** All three targets were run in a clean copy of the final tree under `$LAB_SCRATCH` (copy excludes `data/lab/scratch` and `.lab`). Summary lines are in §7.4. |
| R7-REV-02 (major; R7-11 caveat dropped) | **Resolved.** BJK and Lin–Zeng were retrieved in this session (§7.2). The B4K-22 r7 note (`publication/2026-12/CLAIMS_REGISTER.md`, row B4K-22 of the r7 table) now carries a "Jordan-chain qualification" labelled DERIVATION with premises. TR §3.13 (the correction bullet) states that the printed pencil form (3.8) must be qualified at an imaginary Jordan chain, where the operative count is the first-order energy form on $E_{i\mu}$. The exact control is `sim/lab/d1_register/bjk38_jordan_control.py`. R21 binds the caveat through four required phrases (`value_map_r7.json`), and the TR phrase "imaginary Jordan chain" is required in §3.13. Control: `--flip-text B4K-22 'imaginary Jordan chain' 'imaginary eigenvector'` exits 1 on R21 only. |
| R7-REV-03 (major; R22 loopholes) | **Resolved.** `factor_one_re` now also matches "equals $S$ exactly" (with or without `$`), "equal to … exactly", "with $S$ exactly" and "is exactly $S$". The negator must stand in the **same clause** as the match. Clauses are split at `, ; :`, at dashes and at conjunctions; see `factor_one_clause_split_re`. The negator list adds "no longer", "earlier draft" and "r4 wording/phrase". Both reviewer counterexamples now fail R22 only: `--r7-tr-inject "BJK's constraint equals \$S\$ exactly."` and `--r7-tr-inject "BJK's constraint is factor one, and this does not imply stability."`. The pass run finds 5 occurrences, all negated in their clause or withdrawn in their row. |
| R7-REV-04 (minor; TR §3.17 "nonzero"; under-reported N failures) | **Resolved.** TR §3.17, B4K-25 bullet: "no nonzero purely imaginary eigenvalue", and the correction sentence now reads $[\,dQ/d\omega|_{\sigma(\infty)=1}<0\,]$. Both are bound in `tr_required`. The exact `check_section3_b4k.py` failure set after this revision is reported in `docs/lab/D2_R10_REPORT.md` §2. |
| R7-REV-05 (minor; B4K-20 line; stale manifest) | **Resolved.** The B4K-20 note now cites XP:9, the V1 verdict line, and states that B4K-20 is not named there. It also cites XP:100–101, which name B4K-20 as affected. R21 checks the verdict word on XP:9 and, through the new `also` field, checks "V1 / B4K-22, B4K-20" on XP:100 and the XP:100 citation. Control: `--flip-text B4K-20 'XP:9 (V1' 'XP:7 (V1'` exits 1 on R21 only. `data/lab/d1_register/SHA256SUMS.txt` is regenerated for the changed files and extended to the r7 files and logs. `shasum -a 256 -c` reports all OK. |
| R7-REV-06 (minor; earlier controls not re-run) | **Resolved.** The representative earlier controls were re-run (logs in `$LAB_SCRATCH`, results in §7.4). |
| R7-REV-07 (suggestion; V6–V8 deferral) | **Resolved** by the scope note in §7.1. |
| R7-03, R7-16 (resolved earlier in this task) | Kept. The checker still passes with `review_mapping_r7.json`, and TR §8.1 is unchanged. |
| R7-11 | Now carried, with retrieved sources (see R7-REV-02). No longer an open item. |
| R7-12 (article wording) | Kept as in §5. The article is unchanged, and `check_article.py` passes. |

### 7.4 Checks of this revision

- **NUMERICAL_OBSERVATION** (`python3 -IB sim/lab/d1_register/check_register.py --brief --log data/lab/d1_register/check_pass_r7.log`, exit 0): RESULT: PASS.
  - R19 283/283, R20 283/283, R21 14 notes.
  - R22: 5 occurrences, all negated or withdrawn; 12 required and 4 forbidden TR phrases.
  - Rule hash `2bf92c72b003ecd1` unchanged.
  - No status changed.
- **NUMERICAL_OBSERVATION**: r7 and r7-revision negative controls. Each exits 1; logs are `data/lab/d1_register/check_r7*_negcontrol_*.log`.

| Control | Rules that fail |
|---|---|
| `--r7-verdict B6D-13 CONFIRMED` | R21 only |
| `--r7-factor-one` | R22 only |
| `--promote B6D-20 REVIEWED-CROSS-PROVIDER` | R20, R11 (rule check), header counts |
| `--r7-drop-note B4K-22` | R21 only |
| `--r7-tr-inject "BJK's constraint equals \$S\$ exactly."` | R22 only |
| `--r7-tr-inject "BJK's constraint is factor one, and this does not imply stability."` | R22 only |
| `--flip-text B4K-22 'imaginary Jordan chain' 'imaginary eigenvector'` | R21 only |
| `--flip-text B4K-20 'XP:9 (V1' 'XP:7 (V1'` | R21 only |

- **NUMERICAL_OBSERVATION**: earlier r2–r6 controls, re-run. Each exits 1; logs are in `$LAB_SCRATCH`, not evidence.

| Control | Rules that fail |
|---|---|
| `--tamper-rule` (r2) | rule-hash check (R10) only |
| `--flip-text B6D-16 '**FAILS** (BOUND-FAILS)' '**HOLDS** (BOUND-HOLDS)'` (r4) | R13, R14, R17, R19 |
| `--flip-text B6D-16 … 'BOUND-FAILS-IN-LIMIT'` (r5) | R13, R14, R17, R19 |
| `--flip-text B6D-28 'which was not measured' 'which was measured'` (r6) | R17, R19 |
| `--tamper-sums data/lab/b4k/step5/SHA256SUMS.txt` (r6) | rule (h) invalidates the step-5 record, so B4K-36 … B4K-41 exceed the rule outcome |
| `--promote B4K-36 REVIEWED-CROSS-PROVIDER` (r6) | rule check, mapping-table cell, R20, header counts |

- **NUMERICAL_OBSERVATION** (`python3 -I sim/lab/d3_article/check_article.py`): RESULT: PASS (0 failures).
- **NUMERICAL_OBSERVATION** (mandatory repository checks, clean copy of the final tree under `$LAB_SCRATCH`): all three exit 0. Toolchain: `g++` is Apple clang 21.0.0 (clang-2100.3.34.2), Python 3.14.8. The copy was taken after all content edits except this report and the manifest, which are not inputs of these targets.
  - `make verify`: `SUMMARY: 30 passed, 0 failed`.
  - `make replay-check`: `REPLAY REGRESSION CHECKS: 82 passed, 0 failed` and `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed`. The `--self-test-fail` control exited with status 1 on single-field corruption (1/82 failed), as required.
  - `make stage0-verify`: VERIFIED OK and NEGATIVE CONTROL PASS, both optimization levels.

## 8. Open items

- **OPEN_QUESTION.** `OD-006` and `OD-010` remain open. No status follows from XP or XV until they are decided.
- **OPEN_QUESTION.** XP V6–V8 and the XP:103–105 entries B4K-17, B4S-23 and B4S-24 await a later register pass (§7.1).
- The D2 section checkers still exit 1 (see `docs/lab/D2_R10_REPORT.md` §2).
