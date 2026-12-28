# D3 r6 + D1 additive note: C1N-04 facts re-derived, article line 71 corrected (task t1228-9fb17b)

Claude (research author), 2026-12-28, revision 1 (addresses review findings R1–R4). UNREVIEWED until the cross-provider review. Full report: [`research/track-d/D3-r6-c1n04fix-t1228-9fb17b/REPORT.md`](../../research/track-d/D3-r6-c1n04fix-t1228-9fb17b/REPORT.md). PREREG sealed first (SHA-256 `98ac814a…87f8`).

**Scope (N3).** Everything below is about C3's implemented, unprojected, penalised cubic tensor-link construction (`sim/c3_emergent_spin2.cpp`, $\lambda_{tr}=4$, $\lambda_G=10$). Nothing here is about lattices in general, projected constructions or the foundational hypothesis.

**Verdicts.** All derived in exact arithmetic from the C3 code, with no script of t1228-9656a5 run, imported or copied (`data/lab/d3_r6_c1n04fix-t1228-9fb17b/verdicts.csv`).
- I1 AGREE (DERIVATION): the transverse-traceless (TT) subspace is exactly invariant under `compute_acc` with velocity-Verlet, frozen sites included. C3's executed run starts inside it and stays on $\Delta_iE_{ij}=0$.
- I2 AGREE (DERIVATION, existential): for the exact profile $f_n=n^2/3-n/2$ ( $N=12$, $dt=1/20$), $h=\mathrm{diag}(f,f,0)$, $E=0$ leaves the surface after one step. The trace penalty is the source. Revision 1 (R1): this is not a property of every non-constant $f$. The reviewer's recurrence profile, re-run here with exact fractions (`i2_scope_check.py`, `I2_scope_check.txt`), is non-constant and gives $E_{zz}=0$ at all 12 sites after one step; raising $f_0$ by one gives $E_{zz}\neq0$.
- I3 AGREE (DERIVATION): on the $z$-axis the eigenvalues are $s,s,5s,5s$, a mixed mode $\tfrac{19}{3}s+O(s^2)$ and a mode tending to $12$. The packet operator has $10s$ on $yz$ and $zx$.
- I4 AGREE (DERIVATION): SO(3)-equivariance holds symbolically. The 3D characteristic polynomial $(\mu-s)^2(\mu-5s)^2(\mu^2-(12+9s)\mu+s(76-10s))$ is an identity. The mixed mode is negative for $38/5<s\le12$ in the spectral operator only; C3 ran no 3D dynamics.
- I3-aux DISAGREE: the record's $s^2$ coefficient $-235/108$ is not reproduced. The exact value is $-121/54$. No edit relies on it.

Each of the 9 discriminating controls detected its perturbation.

**Blocker probe.** NUMERICAL_OBSERVATION from `sh sim/lab/d3_r6_c1n04fix-t1228-9fb17b/reproduce.sh`. 112 checkers under `sim/lab/` read the article or the register; each was run in its own clone, before and after the edit. Zero go from passing to failing. Of the 112, 76 exit non-zero before the edit (56 exit 1, 19 exit 2, 1 exit 3; revision 0 said 75, corrected here).
- Revision 1 (R2), argument probe (`blocker_probe_args.py`, `blocker_probe_args.csv`): the 20 checkers that exit 2 or 3 without arguments were rerun pre and post with their documented arguments, committed historical inputs and committed base-reconstruction scripts. 9 pass on both sides, including `check_tags_locators.py` (CHECK_RESULT=PASS) and `check_locators.py` (PASS). 11 fail on both sides: 9 because a hash-pinned historical pre-task tree or base is not in this snapshot (prerequisite unavailable), and 2 with checker failures that already exist before the edit (foundation `check_coverage.py`, errors=4; d1_r25 `run_controls.py`, 9 of 10 discriminate). None goes from passing to failing (`blocker_probe_args_classification.csv`). Disclosed: with substitute inputs, the already-failing d1_r24 `check_r24.py` reports 7 more problem lines post. It treats every register line after its pinned line count 1530 as its own deferred r24 block, so it applies its K11/K6 word rules to the appended note (`d1_r24_check_r24_pre_post.txt`). That is not a blocker under the preregistered rule, but it is an open interaction for the owner.
- `check_article.py`: PASS at 5000 words.
- d3_article controls: 51/52 rejected, the baseline, with only C33 not discriminating.
- `check_register.py`: FAIL-line set unchanged.

**APPLIED.** Article line 71, sentences 1–2 only, with tags identical and sentence 3 byte-identical. The new text separates the general update-rule property (I2) from the executed run (I1). One additive dated C1N-04 paragraph is appended to `CLAIMS_REGISTER.md`; no pre-existing byte changed. Revision 1 restates its I2 clause existentially (R1); the article text is unchanged from revision 0. No status changed: C1N-04 stays `UNREVIEWED`.

**Revision 1, R3/R4.** `reproduce.sh` now propagates each comparison's exit status and exits 1 on any failed comparison or blocker. Change accounting uses only explicitly scoped paths.

**Mandatory checks** (scratch copy of the final tree): make verify, SUMMARY: 30 passed, 0 failed. make replay-check, REPLAY REGRESSION CHECKS: 82 passed, 0 failed, BOUNDARY SELF-TEST 11/11. make stage0-verify, VERIFIED OK, both optimization levels.
