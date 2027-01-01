"""Edit specification for task t0101-e4bb21 (OD-021 under OD-020): Section 1/2 draft correction-only edits.

Single source of the adopted wording. PREREG.md reproduces every NEW line verbatim; apply_edits.py refuses to run
unless each NEW line occurs verbatim in the sealed PREREG.md and PREREG.md matches PREREG.sha256.txt.
Stdlib only. No wording here is invented: each replacement follows t1229-7a8fb1 REPORT.md sections 3.1-3.5 (S2:72 is
the lockstep dependant named in t1229-7a8fb1 REPORT.md section 4, item 2) and every changed clause is backed by an
EVIDENCE triple checked by verify_evidence.py against the live report / register or the committed pre-r30 line
record data/lab/d2_report/foundfix-t1224-90a972/pretask_lines.json.
"""

S1 = "research/track-d/D2-section1-t1222-d40302/SECTION1_DRAFT.md"
S2 = "research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md"
TR = "publication/2026-12/TECHNICAL_REPORT.md"
REG = "publication/2026-12/CLAIMS_REGISTER.md"
PRE30 = "data/lab/d2_report/foundfix-t1224-90a972/pretask_lines.json"  # pre-r30 report lines (key pre_lines)

PRE_FILE_SHA = {S1: "629303e28fd42aa820bc0539d5fab7afb4dd640de273f3b94dde419be3ec9bfa",
                S2: "d799f099813076e713e3f85285f748defd2e99e5709322df4cfd4e196ac7fd5b"}

# (draft, line) -> (old full-line SHA-256, new full line)
EDITS = {
    (S1, 46): ("0698ba52764d0578a95ff74bdc37ee769e12bb94291cc6c135364030bbe772ef",
               r'''- **[NUMERICAL_OBSERVATION]** Ladder level X3 for CL1 is reached only at criterion, finite-matrix spectral and single-run level: ⟦Criterion level only⟧[loc: publication/2026-12/TECHNICAL_REPORT.md:78]; ⟦Binding pre-registered B4s verdict INCONCLUSIVE at all four sampled $\omega$ (unchanged)⟧[loc: publication/2026-12/TECHNICAL_REPORT.md:79], while for the certified exact target matrices B4k reports ⟦of the 16 settings, 15 are INDEX-ZERO-PROVEN (a zero finite-matrix count for the exact-kernel, symmetry-restored target pairs only) and 1, (0.474,0.2,40), is UNCERTIFIED⟧[loc: publication/2026-12/TECHNICAL_REPORT.md:79], with ⟦under the step-1 minK rule (1e-8) 4 of the 15 hold; under the prospective rule 15 of 15; neither reading is chosen (`OD-005` open)⟧[loc: publication/2026-12/TECHNICAL_REPORT.md:79], and ⟦By a derived argument these finite-matrix counts transfer to the continuum in no direction.⟧[loc: publication/2026-12/TECHNICAL_REPORT.md:79]; ⟦One finite-time, spherically symmetric +5% amplitude perturbation of one family member to $t=160$⟧[loc: publication/2026-12/TECHNICAL_REPORT.md:80]. [reg: B2-02; NUMERICAL_OBSERVATION; UNREVIEWED] [reg: B4S-01; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] [reg: B1-04; NUMERICAL_OBSERVATION; UNREVIEWED] [scope: CL1 under the radial ansatz, at the sampled settings of B2, B4s and B1, finite matrices and finite times] [unreg: U1-9]'''),
    (S2, 69): ("e7fcd0f314458df47cfed2982f3ecbbc9544377cc2598af0b28a766424cbb38b",
               r'''- **[NUMERICAL_OBSERVATION]** CONFLICT P103 (boundary/exterior, rule R3), historical, resolved by D2 r30: on the pre-r30 report §4.2 named the exterior Robin condition only for B6c and B6d stages 1, 2a and 2b, while the register (`publication/2026-12/CLAIMS_REGISTER.md:713`, B6D-30) records both conditions in stage 2d: "two-centre $x^\infty-1$ = 1.9194 pp with $U$ = 0.0303 pp, **UNDECIDED**; origin-centred $x^\infty-1$ = 1.9234 pp". Live §4.2 (`publication/2026-12/TECHNICAL_REPORT.md:377`) now reads "Exterior Robin condition for $\sigma$: origin-centred (B6c, B6d stages 1 and 2a) or two-centre (B6d stage 2b); B6d stages 2c and 2d run and compare both", which matches B6D-30. [reg: B6D-30; NUMERICAL_OBSERVATION; UNREVIEWED] [unreg: U2-11]'''),
    (S2, 70): ("8bb7164fd7d9b8a8584d5d8dc31883d445d300b9d10f616f26fe09a2f3738875",
               r'''- **[NUMERICAL_OBSERVATION]** CONFLICT P153 (discretisation, rule R3), historical, resolved by D2 r30: on the pre-r30 report §4.2 listed only $h\in\{0.32,0.25,0.16\}$, while the register (`publication/2026-12/CLAIMS_REGISTER.md:712`, B6D-29) records stage 2d "on the nine grids $(L_\rho,L_z)=s(64,80)$, $s\in\{1,1.25,1.5\}$, $h\in\{0.25,0.20,0.16\}$", so $h=0.20$ was outside the pre-r30 §4.2 set. Live §4.2 (`publication/2026-12/TECHNICAL_REPORT.md:375`) now adds "$h\in\{0.25,0.20,0.16\}$ on the B6d stage-2c/2d $(L,h)$ ladder", which covers $h=0.20$. [reg: B6D-29; NUMERICAL_OBSERVATION; UNREVIEWED] [unreg: U2-11]'''),
    (S2, 71): ("b4595fa1c35d9ce391be8caa73adc0e143e6fb09c5f69c5e8514a249a8831177",
               r'''- **[NUMERICAL_OBSERVATION]** CONFLICT P161 (box, rule R3), historical, resolved by D2 r30: on the pre-r30 report §4.2 gave a single finite box with $L_\rho\in\{52,64,80\}$, $L_z\in\{60,80\}$, while the same B6D-29 scope cell (`publication/2026-12/CLAIMS_REGISTER.md:712`), "on the nine grids $(L_\rho,L_z)=s(64,80)$, $s\in\{1,1.25,1.5\}$", gives $L_\rho=96$ (at $s=1.5$) and $L_z\in\{100,120\}$ (at $s=1.25$ and $1.5$), which were outside the pre-r30 §4.2 sets. Live §4.2 (`publication/2026-12/TECHNICAL_REPORT.md:376`) now lists the "stage-2c/2d ladder $(L_\rho,L_z)=s(64,80)$ with $s\in\{1,1.25,1.5\}$, up to $(96,120)$", which covers these boxes. [reg: B6D-29; NUMERICAL_OBSERVATION; UNREVIEWED] [unreg: U2-11]'''),
    (S2, 72): ("55cfb59fc1d0f324dd6a2fdbc50fdf129b9cbe733a8dcaa427dbe899c09499c4",
               r'''- **[DERIVATION]** Premises: the three conflicts above, as they stood on the pre-r30 report, and §7.10's statement that the §4.2 register applies unchanged to the B6d negative results it covers. Consequence on the pre-r30 report: the §4.2 register did not describe the stage-2d grids and conditions, so the stage-2d results cited in §4.5 and §7.2 (B6D-29 … B6D-37) had to be read with their own register scope cells, not with §4.2. Since D2 r30 that premise no longer holds: live §4.2 (`publication/2026-12/TECHNICAL_REPORT.md:375`) names the "B6d stage-2c/2d $(L,h)$ ladder", and :377 states "B6d stages 2c and 2d run and compare both". The stage-2d results are still read with their own register scope cells, and this unit widens none of them; no verdict, status or number changes, and §4.2 and §7.10 are not edited here. The same reading applies to stage 2c (next unit), which the frozen inventory did not contain. [unreg: U2-12]'''),
    (S2, 73): ("5d404fef127ee1383a693d8d97c1d5d52cded57102a4740f415925172b6a4ae0",
               r'''- **[NUMERICAL_OBSERVATION]** Post-hoc, not pre-registered (revision r1, review finding F2; outside the 61-statement inventory, so not part of the tally): the §4.2 caption (`publication/2026-12/TECHNICAL_REPORT.md:369`) still names only "B6c (`sim/lab/b6c/`) and B6d (`sim/lab/b6d/`, `sim/lab/b6d/stage2b/`)", but stage 2c also re-scores under both exterior conditions (`publication/2026-12/CLAIMS_REGISTER.md:705`, B6D-22: "B6c tests re-scored under the two-centre condition on the committed stage `2b` data") and ran a partial joint $(L,h)$ ladder (`publication/2026-12/CLAIMS_REGISTER.md:708`, B6D-25: "3 of 9 pre-registered grids not run under the budget rule"; :710, B6D-27: "the S125_H20 ladder solves"). By its name, `S125_H20` is the $s=1.25$, $h=0.20$ grid, which was outside the pre-r30 §4.2 sets. B6c also has an unscored grid `G_r40` (`publication/2026-12/CLAIMS_REGISTER.md:563`, B6C-03). The register does not state its $L_\rho$, which by its name would be 40, outside the pre-r30 set $\{52,64,80\}$. Since D2 r30 the §4.2 rows cover both: `publication/2026-12/TECHNICAL_REPORT.md:375` gives "$h\in\{0.25,0.20,0.16\}$ on the B6d stage-2c/2d $(L,h)$ ladder", :376 gives "B6c $L_\rho\in\{40,52,64,80\}$" and the "stage-2c/2d ladder $(L_\rho,L_z)=s(64,80)$ with $s\in\{1,1.25,1.5\}$", and :377 gives "B6d stages 2c and 2d run and compare both". B6D-21 … B6D-28 are, like stage 2d, to be read with their own scope cells. [reg: B6D-22; NUMERICAL_OBSERVATION; UNREVIEWED] [reg: B6D-25; NUMERICAL_OBSERVATION; UNREVIEWED] [unreg: U2-14]'''),
}

# one dated editorial correction-note line appended per draft (after the last pre-edit line)
NOTES = {
    S1: r'''*Editorial (correction, task t0101-e4bb21, 2027-01-01; author: Claude, research-author role; correction only under OD-021 B and the OD-020 rule; review class same-provider, OD-009 C):* line 46 re-quotes live report line 79 (the B4s verdict wording and, from the same line, the B4k finite-matrix qualification with both minK readings and `OD-005` open), as proposed in t1229-7a8fb1 REPORT section 3.1 (variant with unchanged tags); no label, register tag, status or scope tag changes. Record: `research/track-d/s1s2-apply-od021-t0101-e4bb21/REPORT.md`.''',
    S2: r'''*Editorial (correction, task t0101-e4bb21, 2027-01-01; author: Claude, research-author role; correction only under OD-021 B and the OD-020 rule; review class same-provider, OD-009 C):* lines 69, 70, 71 and 73 mark the pre-r30 conflicts P103, P153, P161 and the stage-2c note as resolved by D2 r30 and quote the live report rows 369 and 375 to 377, as proposed in t1229-7a8fb1 REPORT sections 3.2 to 3.5; line 72 is the lockstep dependant named there (section 4, item 2), whose coverage premise the live rows contradict; no label, register tag, status or scope changes. Record: `research/track-d/s1s2-apply-od021-t0101-e4bb21/REPORT.md`.''',
}

# Evidence: (draft, line, clause as it appears in the NEW line, source, source line, verbatim source substring)
# source PRE30 = the committed pre-r30 report line record; TR/REG = the live files.
EVIDENCE = [
    (S1, 46, "Criterion level only", TR, 78, "Criterion level only"),
    (S1, 46, "Binding pre-registered B4s verdict INCONCLUSIVE at all four sampled $\\omega$ (unchanged)", TR, 79,
     "Binding pre-registered B4s verdict INCONCLUSIVE at all four sampled $\\omega$ (unchanged)"),
    (S1, 46, "for the certified exact target matrices B4k", TR, 79, "superseded for the certified exact target matrices by B4k"),
    (S1, 46, "of the 16 settings, 15 are INDEX-ZERO-PROVEN (a zero finite-matrix count for the exact-kernel, symmetry-restored target pairs only) and 1, (0.474,0.2,40), is UNCERTIFIED", TR, 79,
     "of the 16 settings, 15 are INDEX-ZERO-PROVEN (a zero finite-matrix count for the exact-kernel, symmetry-restored target pairs only) and 1, (0.474,0.2,40), is UNCERTIFIED"),
    (S1, 46, "under the step-1 minK rule (1e-8) 4 of the 15 hold; under the prospective rule 15 of 15; neither reading is chosen (`OD-005` open)", TR, 79,
     "under the step-1 minK rule (1e-8) 4 of the 15 hold; under the prospective rule 15 of 15; neither reading is chosen (`OD-005` open)"),
    (S1, 46, "By a derived argument these finite-matrix counts transfer to the continuum in no direction.", TR, 79,
     "By a derived argument these finite-matrix counts transfer to the continuum in no direction."),
    (S1, 46, "One finite-time, spherically symmetric +5% amplitude perturbation of one family member to $t=160$", TR, 80,
     "One finite-time, spherically symmetric +5% amplitude perturbation of one family member to $t=160$"),
    (S2, 69, "named the exterior Robin condition only for B6c and B6d stages 1, 2a and 2b", PRE30, 377,
     "Exterior Robin condition for $\\sigma$: origin-centred (B6c, B6d stages 1 and 2a) or two-centre (B6d stage 2b); both are computational choices"),
    (S2, 69, "two-centre $x^\\infty-1$ = 1.9194 pp with $U$ = 0.0303 pp, **UNDECIDED**; origin-centred $x^\\infty-1$ = 1.9234 pp", REG, 713,
     "two-centre $x^\\infty-1$ = 1.9194 pp with $U$ = 0.0303 pp, **UNDECIDED**; origin-centred $x^\\infty-1$ = 1.9234 pp"),
    (S2, 69, "Exterior Robin condition for $\\sigma$: origin-centred (B6c, B6d stages 1 and 2a) or two-centre (B6d stage 2b); B6d stages 2c and 2d run and compare both", TR, 377,
     "Exterior Robin condition for $\\sigma$: origin-centred (B6c, B6d stages 1 and 2a) or two-centre (B6d stage 2b); B6d stages 2c and 2d run and compare both"),
    (S2, 70, "listed only $h\\in\\{0.32,0.25,0.16\\}$", PRE30, 375, "nodal in $z$, $h\\in\\{0.32,0.25,0.16\\}$."),
    (S2, 70, "on the nine grids $(L_\\rho,L_z)=s(64,80)$, $s\\in\\{1,1.25,1.5\\}$, $h\\in\\{0.25,0.20,0.16\\}$", REG, 712,
     "on the nine grids $(L_\\rho,L_z)=s(64,80)$, $s\\in\\{1,1.25,1.5\\}$, $h\\in\\{0.25,0.20,0.16\\}$"),
    (S2, 70, "$h\\in\\{0.25,0.20,0.16\\}$ on the B6d stage-2c/2d $(L,h)$ ladder", TR, 375,
     "$h\\in\\{0.25,0.20,0.16\\}$ on the B6d stage-2c/2d $(L,h)$ ladder"),
    (S2, 71, "a single finite box with $L_\\rho\\in\\{52,64,80\\}$, $L_z\\in\\{60,80\\}$", PRE30, 376,
     "Finite box $L_\\rho\\in\\{52,64,80\\}$, $L_z\\in\\{60,80\\}$"),
    (S2, 71, "on the nine grids $(L_\\rho,L_z)=s(64,80)$, $s\\in\\{1,1.25,1.5\\}$", REG, 712,
     "on the nine grids $(L_\\rho,L_z)=s(64,80)$, $s\\in\\{1,1.25,1.5\\}$"),
    (S2, 71, "stage-2c/2d ladder $(L_\\rho,L_z)=s(64,80)$ with $s\\in\\{1,1.25,1.5\\}$, up to $(96,120)$", TR, 376,
     "stage-2c/2d ladder $(L_\\rho,L_z)=s(64,80)$ with $s\\in\\{1,1.25,1.5\\}$, up to $(96,120)$"),
    (S2, 72, "§7.10's statement that the §4.2 register applies unchanged to the B6d negative results it covers", TR, 762,
     "§4.2 (axisymmetric two-body scalar-force configuration: B6c, B6d) and §4.17 (C1a virial identity) apply unchanged to the negative results above that they cover"),
    (S2, 72, "B6d stage-2c/2d $(L,h)$ ladder", TR, 375, "B6d stage-2c/2d $(L,h)$ ladder"),
    (S2, 72, "B6d stages 2c and 2d run and compare both", TR, 377, "B6d stages 2c and 2d run and compare both"),
    (S2, 73, "B6c (`sim/lab/b6c/`) and B6d (`sim/lab/b6d/`, `sim/lab/b6d/stage2b/`)", TR, 369,
     "B6c (`sim/lab/b6c/`) and B6d (`sim/lab/b6d/`, `sim/lab/b6d/stage2b/`)."),
    (S2, 73, "B6c tests re-scored under the two-centre condition on the committed stage `2b` data", REG, 705,
     "B6c tests re-scored under the two-centre condition on the committed stage `2b` data"),
    (S2, 73, "3 of 9 pre-registered grids not run under the budget rule", REG, 708, "3 of 9 pre-registered grids not run under the budget rule"),
    (S2, 73, "the S125_H20 ladder solves", REG, 710, "the S125_H20 ladder solves"),
    (S2, 73, "which was outside the pre-r30 §4.2 sets", PRE30, 375, "$h\\in\\{0.32,0.25,0.16\\}$"),
    (S2, 73, "B6c also has an unscored grid `G_r40`", REG, 563, "The unscored grid `G_r40`"),
    (S2, 73, "outside the pre-r30 set $\\{52,64,80\\}$", PRE30, 376, "$L_\\rho\\in\\{52,64,80\\}$"),
    (S2, 73, "$h\\in\\{0.25,0.20,0.16\\}$ on the B6d stage-2c/2d $(L,h)$ ladder", TR, 375,
     "$h\\in\\{0.25,0.20,0.16\\}$ on the B6d stage-2c/2d $(L,h)$ ladder"),
    (S2, 73, "B6c $L_\\rho\\in\\{40,52,64,80\\}$", TR, 376, "B6c $L_\\rho\\in\\{40,52,64,80\\}$"),
    (S2, 73, "stage-2c/2d ladder $(L_\\rho,L_z)=s(64,80)$ with $s\\in\\{1,1.25,1.5\\}$", TR, 376,
     "stage-2c/2d ladder $(L_\\rho,L_z)=s(64,80)$ with $s\\in\\{1,1.25,1.5\\}$"),
    (S2, 73, "B6d stages 2c and 2d run and compare both", TR, 377, "B6d stages 2c and 2d run and compare both"),
]
