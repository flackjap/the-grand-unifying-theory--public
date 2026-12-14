# D2 r10 report: technical-report wording corrections from the 2026-12-14 cross-provider verifications

Author: Claude (research-author role), 2026-12-14. Scope (N3): wording of `publication/2026-12/TECHNICAL_REPORT.md` only. It makes no new computation and no stability claim. Nothing here bears on the foundational hypothesis.

## 1. Edits (all in `publication/2026-12/TECHNICAL_REPORT.md`)

| Section | Source | Change |
|---|---|---|
| §3.13 | XP V1 (`research/track-b/B4k-krein-index/xp-verify/REPORT.md:9`, ERROR-FOUND) | The B4K-22 bullet no longer says the constraint "equals $S$ exactly". It states the orthonormal compression $\mathbf D=S/\lVert\Phi\rVert^2$ (positive factor, $n^-(\mathbf D)=[S<0]$, P3(c)). A new **[DERIVATION]** bullet records the correction with its premises, and the (3.7)/(3.8) zero-space finding. The Q1 verdict and "not new as a theorem" are unchanged. |
| §3.17 | XP V2 (line 10), XP V4 (line 12), both CONFIRMED-WITH-CORRECTION | B4K-23 gains the weighted reduced-inverse argument and the operator-residual sentence. B4K-25 gains three corrections: the nonzero-imaginary form index, the separated phase zero via the quotient, and the weak pairing that admits a Coulombic tail. The count stays conditional. |
| §4.5 | XV V6 (`…/xverify-stage2b/VERIFICATION.md:45`, B6D-13 NOT_CHECKED) | "the regression gate passes" now reads "the archived regression-gate receipt records PASS". The text adds that the verification rates B6D-13 NOT_CHECKED. |
| §4.5, §7.2 and their audit rows | XV V6 second bullet | "no admissible limit" for $X_1$, $X_2$ now reads "no admissible extrapolation under the frozen rule" (B6D-36), in 5 + 1 places. |
| §7.2 | XV V6 third bullet (B6D-20 CONFIRMED_WITH_CAVEATS) | The text no longer says the joint-limit question "needs a new pre-registered stage". It now says the question stays open, and that stage 2d attempted the limit with an UNDECIDED verdict (B6D-30, B6D-31). |
| §8.1 | Review suggestion R7-16 | "The stage-2b gate passes" now reads "The archived stage-2b gate receipt records PASS (a fresh gate comparison is NOT_CHECKED)". |

The article (`POPULAR_SCIENCE_ARTICLE.md`) is unchanged. XV finds that the §5 "equally admissible" wording agrees with B6D-19 as a description of the computational comparison, and the article says the comparison selects neither condition. The final t1214-813bfc review requested no article edit. `check_article.py` still passes.

## 2. Checks

- **NUMERICAL_OBSERVATION.** R22 of `check_register.py` binds the required and forbidden phrases of these sections. The pass log is `data/lab/d1_register/check_pass_r7.log`. The control `--r7-factor-one` (exit 1, R22 only) is logged in `data/lab/d1_register/check_r7_negcontrol_factor_one.log`.
- **NUMERICAL_OBSERVATION.** The section checkers `sim/lab/d2_report/check_section3_b4k.py`, `check_section4_force_r6.py`, `check_section7.py`, `check_section8.py` and `check_section10.py` all **exited 1 before this edit**. Their rules compare against pre-task snapshots of earlier tasks. This edit cannot make them pass, and no threshold or snapshot was changed. For their failure sets after the edit, see the structured result.

### 2.1 Revision 1 (response to the cross-provider review, verdict "revise")

Edits to `publication/2026-12/TECHNICAL_REPORT.md`:
- **§3.13, correction bullet (R7-REV-02).** One sentence is added. It states that BJK's printed pencil form (3.8) is derived from the eigenvector equation only. It must therefore be qualified at an imaginary Jordan chain, where the operative count is the first-order energy form on $E_{i\mu}$ (BJK's own first-order definition; Lin & Zeng (2.12)–(2.13)). The sentence points to the exact control `sim/lab/d1_register/bjk38_jordan_control.py`, and says that Theorem T uses the energy form and is unaffected. Both sources were retrieved in this session (`docs/lab/D1_R7_REPORT.md` §7.2).
- **§3.17, B4K-25 bullet (R7-REV-04).** "no purely imaginary eigenvalue" now reads "no nonzero purely imaginary eigenvalue". The correction sentence now reads $[\,dQ/d\omega|_{\sigma(\infty)=1}<0\,]$.
- **Scope (N3).** Both edits are wording only. They are linear spectral statements about finite pencils or the conditional $l=0$ count in $\mathbf X$. No stability claim is made.

**NUMERICAL_OBSERVATION**: section checkers after revision 1. Each still exits 1, and no threshold, snapshot or value map was changed.
- **`python3 -I sim/lab/d2_report/check_section3_b4k.py`: RESULT FAIL, 9 failing checks, rules N and S.** This is the exact list:
  - S: the reconstructed pre-task sha256 differs. This failure predates this task.
  - N, untraced numbers on the "Literature position" bullet: `2` and `0`, from $S/\lVert\Phi\rVert^2$ and $n^-(\mathbf D)=[S<0]$.
  - N, untraced numbers on the "Correction" bullet: `0`, `3.8`, `3.7`, `2.12`, `3.8` and `2.12`. The second `3.8` and the second `2.12` are new in revision 1 and come from the Jordan-chain sentence.
  - Revision 0 had 7 failing checks. The review recorded them exactly as `2`, `0`, `0`, `3.8`, `3.7`, `2.12` plus S, while the revision-0 result had reported only `2` and `0`.
  - The N rule traces numbers against the value map of an earlier D2 task. Updating that map is a D2 snapshot decision and was not taken here.
- `check_section4_force_r6.py`: S0R6, INNER-V1 and INNER-A1 (unchanged from revision 0).
- `check_section7.py`: S0, A1 and N1 (unchanged).
- `check_section8.py`: S0 and T1 (unchanged).
- `check_section10.py`: S0 (unchanged).

## 3. Disposition of findings

R7-16 is resolved (§8.1). R7-REV-02 (TR part) and R7-REV-04 are resolved in §2.1. Every other open finding of the t1214-813bfc review is disposed of in `docs/lab/D1_R7_REPORT.md` §5.
