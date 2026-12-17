#!/usr/bin/env python3
"""D3 r3: writes data/lab/d3_article/r3/dispositions.csv (one row per audit finding).

  python3 -I data/lab/d3_article/r3/make_dispositions.py

Before/after sentences are taken from the sentence diff of edits.py (checker splitter), so they are
byte-identical to the article; the evidence columns are the author's independent re-reading.
"""
import csv
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('edits', os.path.join(HERE, 'edits.py'))
E = importlib.util.module_from_spec(spec)
spec.loader.exec_module(E)

R = 'publication/2026-12/CLAIMS_REGISTER.md'
ROWS = [
    ('S042', 33, 'APPLIED', 'B1-13', 'B1-13',
     R + ':393 B1-13 claim "The B1 stationary equations are the massless, mu=0, m=1 case of the potential-free FLS model"; Scope "Stationary radial equations and normalizations only; not B1\'s time-series conclusions."; status UNREVIEWED',
     'research/track-b/B1-e7-reproduction/REPORT.md:57 (register Source)',
     'Confirmed. The preceding sentences introduce the full time-dependent two-field model, so "the project\'s equations" is wider than the Scope cell. Fix adds "stationary radial"; "are identified as" -> "are" follows the claim wording ("are the ... case") and keeps the word count. Tag type unchanged (UNREVIEWED -> reg-unrev + marker).',
     'none'),
    ('S069', 47, 'APPLIED', 'B2-15, B2-43', 'B2-15, B2-43',
     R + ':414 B2-15 "At the lowest archived row (omega=0.002636893336) ... 2.51% below ... Over the 31 valid lowp rows, the deviation ... shrinks strictly monotonically"; Scope "Valid lowp rows of the radial branch; a finite sample, not a limit."; REVIEWED-CROSS-PROVIDER',
     'research/track-b/B2_MFLS_BRANCH_CRITERIA.md:237 (lowest lowp row 0.002637, -0.0251); :239 "The subnormal control continues the trend: at omega=0.0025364 (all three rtol values), the C/sqrt Q deviation is -0.02458"',
     'Confirmed. A lower frequency (0.0025364) was sampled in the subnormal control, inside the B2-15 Source range, so "the lowest frequency sampled" is not the 2.51% row. Fix scopes the row to "the 31-row sample" (31 is in B2-15) and "over those rows". 2.51% and the monotone statement are unchanged.',
     'none'),
    ('S089', 61, 'APPLIED', 'B6C-02', 'B6C-02, B6C-14',
     R + ':501 B6C-02 "Attraction holds on all grids"; Scope "In-phase S1+S1 adiabatic-superposition configuration of M-FLS; axisymmetric finite-difference grids with origin-centred Robin boundary; capped SOR."; REVIEWED-SAME-PROVIDER. ' + R + ':513 B6C-14 "the interaction energy is that of a constrained configuration (fixed adiabatic psi, only sigma relaxed)"; REVIEWED-SAME-PROVIDER',
     'research/track-b/B6c-two-body-force-convergence/REPORT.md:230 "(a1) $F_{\\rm corr}<0$ and $D_1<0$ on all 7 grids and at all 4 $R_0$."; :234 "*Scope:* $R_0=24$–36, the scored grids."; PLAN.md:91 "(a1) Attraction on all grids: $F_{\\rm corr}<0$ and $D_1<0$ at every $R_0$."',
     'Confirmed on scope: B6C-02 covers the in-phase constrained (adiabatic-superposition) configuration at the sampled R0 only, while the sentence spoke of "this model\'s two-body computations" generally (the two-body code also has an anti-charge configuration, B6-05 r8 note at ' + R + ':1318). r0 fix added "in-phase"; r1 (review R1) also adds "constrained" and "at sampled separations", and cites B6C-14 (REVIEWED-SAME-PROVIDER, so [reg:]) for the meaning of "constrained". No number added ("sampled" is not quantified: the primary source samples 4 R0 for attraction, B6C-02 scores 3). Grids, solver and boundary remain stated in the next paragraph (S096). Words recovered in S205.',
     'Partly rejected: the audit also cites B6-23 (positive trial energy difference at R=12, 16). That is the massive-mediator Yukawa control on non-self-consistent profiles (' + R + ':499, r8 note :1328), not the massless sigma model, so it is not evidence against S089 and is not relied on.'),
    ('S096', 63, 'APPLIED', 'B6C-12; B6D-31', 'B6C-12; B6D-31',
     R + ':511 B6C-12 "Conditional on L_rho>=64, L_z = 80 (grids G_ref, G_h32, G_h16, G_r80)"; Source cites data/lab/b6c/configs.csv (cols grid, Lrho, Lz); REVIEWED-SAME-PROVIDER; B6D-31 (' + R + ':653) UNREVIEWED, UNDECIDED at R0=24',
     'data/lab/b6c/configs.csv:2 "G_ref,64,80,0.25,256,641,63.75,..." -> (641-1)*0.25 = 160 = 2*L_z, while Lr = 63.75 = (256-1)*0.25 ~ L_rho; research/track-b/B6c-two-body-force-convergence/PLAN.md:74 "L_z-R_max/2>=30 ... (2L_z/h is an even integer)"',
     'Confirmed independently from configs.csv: the axial grid spans 2*L_z, so L_z = 80 is a half-length, while L_rho is the full radial extent. Fix: "a length of 80" -> "a half-length of 80". No new number (160 is not in a cited entry and is not added). origin-centred Robin, 24, 30 and 36, and the UNDECIDED clause are unchanged. Control C49 re-anchored (anchor lay in this sentence).',
     'none'),
    ('S098', 63, 'APPLIED', 'B6C-12, B6D-24', 'B6C-12, B6D-24',
     R + ':511 B6C-12 "the capped solver ... It fails the 2% test (c) for L_rho = 52 and for L_z = 60 at R0 = 36"; r3 note :923 "The three bounds also hold with converged sigma-solves"; ' + R + ':646 B6D-24 "the six-grid (b)/(c) failures (B6D-06) depend on the computational exterior condition ... on the same grids and solver"; Scope "the stage 2b SOR solver"',
     'research/track-b/B6d-two-body-solver-control/REPORT_STAGE2C.md:73 "On the committed stage-2b two-centre data (all 72 solves converged), every test passes"; :76 "the registered failure of test (a)/F1 (B6D-05) and the six-grid (b)/(c) failures depend on the exterior condition"; ' + R + ':605 B6D-06 "(c) at G_r52, R0 = 36 ... and G_z60, R0 = 36" fail "both capped and converged at the same points as in B6c"',
     'Confirmed. The failures named in the first clause are B6C-12\'s capped-solver failures; B6D-24\'s condition dependence is shown for the converged stage-2a failures (B6D-06, same cells) against converged two-centre solves. No capped two-centre comparison exists. Fix inserts "with converged sigma fields" (converged is in the B6C-12 r3 note) and drops "described below" to hold the word budget. origin-centred Robin kept.',
     'none'),
    ('S112', 65, 'APPLIED', 'B6D-15, B6D-36', 'B6D-04, B6D-15, B6D-36',
     R + ':637 B6D-15 "Two-centre run, Q1: ... |F_corr/F_N-1|<=1% ... HOLD in all 12 binding cells" UNREVIEWED; :658 B6D-36 "X1 and X2 have no admissible extrapolation ... for either condition", Scope "at R0=24 only" UNREVIEWED; :603 B6D-04 "the three B6C-12 bounds HOLD in all 12 binding cells ... with converged sigma-solves", origin-centred Robin, UNREVIEWED (note :949 "Status stays UNREVIEWED")',
     'Two-centre (B6D-15): research/track-b/B6d-two-body-solver-control/REPORT_STAGE2B.md:20 "All 60 two-centre solves | [NUM] | met the stopping rule after 10,892–36,423 iterations; none killed"; :21 "Q1: $\\lvert F_{\\rm corr}/F_N-1\\rvert\\le1\\%$ | [NUM] | **BOUND-HOLDS** (12/12); max 0.4340% (G_r80, $R_0=24$)". '
     'Origin-centred (B6D-04): REPORT_STAGE2.md:28 "It uses the origin-centred Robin σ boundary and the analytic exterior monopole tail. The solver is this SOR solver, run to max-update $<10^{-11}$."; :124 "All three B6C-12 bounds hold in all 12 binding cells (4 grids × 3 $R_0$) with converged σ-solves."; :120 table row "$\\lvert X_1-1\\rvert\\le1\\%$ | **BOUND-HOLDS** | 0.9346%". '
     'Extrapolation (B6D-36): REPORT_STAGE2D.md:1 "completed joint (L,h) ladder of X3 at R0=24 under both exterior conditions"; :78 "$X_1$ and $X_2$ are not extrapolable by the §7 rule under either condition."; :229 "$X_1$ and $X_2$ have no admissible §7 extrapolation (descriptive quantities)."',
     'Confirmed. Neither cited entry covers the origin-centred condition; the converged four-grid origin-centred result is B6D-04 (UNREVIEWED), so contrasting only "the two-centre evidence" as unreviewed misleads. Fix cites B6D-04 (reg-unrev), scopes the statement to converged sigma fields on the four binding grids, says the evidence for both conditions is not yet reviewed, and adds "at separation 24" (B6D-36 Scope). Not in a headline zone.',
     'Partly rejected: the audit proposal also adds [reg: B6C-12]. Not adopted: it would require the "origin-centred Robin" qualifier (checker rule) and extra words beyond the 5000-word ceiling; the capped B6C-12 result is already stated in S096. "so far" dropped for word budget; no meaning change.'),
    ('S139', 79, 'APPLIED', 'B4K-12', 'B4K-12',
     R + ':590 B4K-12 "Coverage of the 16 B4s l=0 verdict settings: 15 INDEX-ZERO-PROVEN, 1 UNCERTIFIED (0.474,0.2,40), 0 untested. Tolerance readings (OD-005 not resolved): under the step-1 minK rule 4 of the 15 hold; under the prospective rule 15 of 15. Neither reading is chosen here."; REVIEWED-CROSS-PROVIDER',
     'research/track-b/B4k-krein-index/REPORT_STEP3B.md:17 "5. **Coverage of the 16 B4s $l=0$ verdict settings (updated):** 15 INDEX-ZERO-PROVEN, 1 UNCERTIFIED ($(0.474,0.2,40)$, step 1, not re-adjudicated), 0 untested. Under the step-1 minK rule, 4 of the 15 hold; under the prospective rule, 15 of 15."; '
     'data/lab/b4k/audit/dual_tolerance.csv + data/lab/b4k/step3b/dual_tolerance.csv (cols holds_step1_rule, holds_prospective_rule): 12+3 = 15 adjudicated rows, 3+1 = 4 "yes" under step-1, 12+3 = 15 "yes" under prospective (count command in docs/lab/D3_R3_REPORT.md)',
     'Confirmed: all 16 settings were tested; "15 of the 15 tested settings" misstates the tested count. Fix: "the outcome at the other 15" (the preceding sentence S138 names the one UNCERTIFIED setting, B4K-03 = (0.474,0.2,40), the same setting) and "all 15". Both readings (prospective 15, step-1 4) and OD-005 open are kept; neither is adopted. C51 anchor "Across 16 settings of this radial finite-matrix problem" kept verbatim.',
     'none'),
    ('S205', 109, 'APPLIED', 'B6-03; B6-01', 'B6-03; B6-01',
     R + ':477 B6-01 "Imposed tensor sector ... No tensor-sector kinetic term is derived" UNREVIEWED; :479 B6-03 "Prescribed optical metrics. No light-bending, Shapiro-delay or perihelion number ... is computed from the model\'s fields" REVIEWED-SAME-PROVIDER; neither mentions a scalar attraction',
     'none cited by the audit; checked: research/track-b/B6-derived-vs-assumed/AUDIT.md:116 (C1-05 light bending) "**Metrics are prescribed analytically**"; ' + R + ':1314 r8 note B6-01 "The tensor dynamics are supplied in C1, not derived from the M-FLS Lagrangian."',
     'Confirmed: "a long-range scalar attraction" is not in B6-01 or B6-03, and "long-range" is in no entry. Fix deletes the unsupported clause instead of adding citations (the attraction is already stated, scoped, in S089/S096). r1 (review R2): the categorical clause "and no relativistic gravity" is also deleted: B6-01 establishes only that the tensor sector is imposed (no kinetic term derived) and B6-03 only that the optical numbers come from prescribed metrics; neither establishes the absence of relativistic gravity. The remaining clauses ("no derived spin-2 sector", "no derived light bending") are restricted to derivation, as B6-01/B6-03 state. Tags unchanged. Net -3 words, used for S089.',
     'Audit proposal (cite B6-05, B6C-02) not adopted: deletion is the smaller faithful edit and frees words under the 5000-word ceiling.'),
    ('S206', 109, 'APPLIED', 'B6-13', 'B6-13',
     R + ':489 B6-13 "Open: could the tensor coupling be fixed by any equation of this model class? No tensor-sector Lagrangian is derived from M-FLS."; Kind OPEN_QUESTION; Scope "M-FLS model class"; UNREVIEWED',
     'research/track-b/B6-derived-vs-assumed/AUDIT.md:285 "OQ-5 ... Could K_h be fixed by any equation in this model class?"',
     'Confirmed: "could supply one" (a spin-2 sector / relativistic gravity) is broader than B6-13, which asks only whether an equation of the class could fix the tensor coupling. Fix uses B6-13\'s own question. It repeats the open question already stated in S124, by design (Section 9 summary).',
     'none'),
]

COLS = ['finding', 'audit_line', 'disposition', 'cited_ids_before', 'cited_ids_after', 'before_sentence', 'after_sentence',
        'register_quote_and_locator', 'primary_source_quote_and_locator', 'independent_check', 'disagreement_with_audit']


def main():
    ck = E.load_checker()
    live = open(E.ART, encoding='utf-8').read()
    pre = E.reverse(live)
    a, b = E.body_sentences(pre, ck), E.body_sentences(live, ck)
    changed = [(x, y) for x, y in zip(a, b) if x != y]
    assert len(a) == len(b) and len(changed) == 9
    out = os.path.join(HERE, 'dispositions.csv')
    with open(out, 'w', encoding='utf-8', newline='') as fh:
        w = csv.writer(fh, lineterminator='\n')
        w.writerow(COLS)
        for fid, line, disp, cb, ca, rq, pq, chk, dis in ROWS:
            frags = [(fa, fb) for f, fa, fb in E.EDITS if f == fid]
            pair = [(x, y) for x, y in changed if all(fa in x and fb in y for fa, fb in frags)]
            assert len(pair) == 1, fid
            w.writerow([fid, line, disp, cb, ca, pair[0][0], pair[0][1], rq, pq, chk, dis])
    print('wrote %s (%d rows)' % (out, len(ROWS)))


if __name__ == '__main__':
    main()
