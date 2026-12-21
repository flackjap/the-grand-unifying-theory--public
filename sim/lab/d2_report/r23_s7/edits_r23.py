"""D2 r23 edit table: (finding key, unique line prefix inside §§7.9-7.12, new lines).

Finding keys follow the audit t1221-0513dd numbering (VERIFICATION.md §2, rows 1-16).
'KEEP' stands for the unchanged old line. Dispositions and primary-source locators:
docs/lab/D2_R23_REPORT.md §3.
"""

NA = " | not yet eligible for the article |"
REG = "`publication/2026-12/CLAIMS_REGISTER.md`"
TR = "`publication/2026-12/TECHNICAL_REPORT.md"

EDITS = [
    # F1  L754  U7-10 (§7.9)  NEEDS-QUALIFICATION
    ("F01 L754 U7-10 (§7.9)", "- **[DERIVATION]** The B6b r1 task was rejected", [
        r"- **[DERIVATION]** The B6b task (B6b r1 in the 2026-12-02 daily report) is recorded in `OD-002` as rejected solely on the write-scope criterion (a file written outside its scope paths), with its scientific content not adjudicated; the provisional, auto-generated 2026-12-02 daily report also names an open major review finding on undressed charges as a second reason. The write-scope rejection is an operational event and is not evidence for or against any claim; the review finding is not adjudicated here. [unreg: U7-10]",
    ]),
    # F2  L761  U7-13 (§7.10)  MISSING-PREMISE
    ("F02 L761 U7-13 (§7.10)", "- **[MODEL_ASSUMPTION]** Model-assumptions registers:", [
        r"- **[MODEL_ASSUMPTION]** Model-assumptions registers: this section introduces no model; the registers of §3.2 (radial M-FLS soliton: B1, B2, B4s), §3.20 (B4k finite-matrix Hamiltonian–Krein index and conditional continuum count), §4.2 (axisymmetric two-body scalar-force configuration: B6c, B6d) and §4.17 (C1a virial identity) apply unchanged to the negative results above that they cover. The §7.6 entries on the historical B6 reports (M-FLS plus its postulated linear tensor sector) are covered by none of these four registers; their imposed, inherited and inserted premises are listed in §4.1 (B6-01 … B6-04, B6-07). [unreg: U7-13]",
    ]),
    # F3  L762  U7-14 (§7.10)  NEEDS-QUALIFICATION
    ("F03 L762 U7-14 (§7.10)", "- **[MODEL_ASSUMPTION]** N3 scope:", [
        r"- **[MODEL_ASSUMPTION]** N3 scope: every negative result in this section holds only for the classical two-field M-FLS model on flat space or, where its register entry says so, a deformation or extension of it named there (the bare-mass and massive-$\sigma$ deformations of §7.5, or the postulated linear tensor sector of the historical code examined in §7.6), and only in the radial, finite-matrix or axisymmetric discretization (for a derivation, under the premises), solver, boundary condition and tolerance named in that entry; the conditional continuum statement D7c of §7.4 is not a negative result and keeps its premises P1 and P2. It is not generalized to other model classes, and it bears neither for nor against the foundational Dynamic-Space Hypothesis. [unreg: U7-14]",
    ]),
    # F4  L771  U7-4 (§7.11)  MISSING-PREMISE
    ("F04 L771 U7-4 (§7.11)", "| U7-4 |", [
        r"| U7-4 | **[CONDITIONAL_CONSTRUCTION]** B4k covers $l=0$ only; $l\ge3$ and unsampled $\omega$ are untested; D7c is a conditional continuum statement under the background premise P1 and the unverified function-space premise P2. | `research/track-b/B4s-linear-spectral/REPORT.md:229–230`, `:247`, `:250`; " + REG + " rows B4K-12, B4S-09" + NA,
    ]),
    # F5  L772  U7-5 (§7.11)  SOURCE-MISMATCH (stale locator)
    ("F05 L772 U7-5 (§7.11)", "| U7-5 |", [
        r"| U7-5 | **[DERIVATION]** Consequence of the imposed-premise entries for tensor-sector results. | " + TR + r":364` (§4.1, the consequence U4-1 with premises B6-01 … B6-06; the §7.6 bullet restating it is at `:730`)" + NA,
    ]),
    # F6  L773  U7-6 (§7.11)  SOURCE-MISMATCH (stale locator)
    ("F06 L773 U7-6 (§7.11)", "| U7-6 |", [
        r"| U7-6 | **[OPEN_QUESTION]** X5 untested (ladder row of §3.3). | " + TR + r":81`" + NA,
    ]),
    # F7  L774  U7-7 (§7.11)  SOURCE-MISMATCH (stale locators)
    ("F07 L774 U7-7 (§7.11)", "| U7-7 |", [
        r"| U7-7 | **[DERIVATION]** Location of the retracted entries in §3.7, §4.1, §4.10, §4.12, §4.13 and §4.15; C1A-29 and C1A-31 not listed in Sections 3 or 4. | " + TR + r":148–161`, `:362–363`, `:494`, `:506`, `:513`, `:526`; " + REG + r" rows C1A-25 … C1A-31" + NA,
    ]),
    # F8  L775  U7-8 (§7.11)  NEEDS-QUALIFICATION (locator)
    ("F08 L775 U7-8 (§7.11)", "| U7-8 |", [
        r"| U7-8 | **[DERIVATION]** Operational failures carry no scientific information. | `docs/lab/OPERATIONS_ASSESSMENT_2026-12-08.md:76–88` (the table of failed or rejected tasks, and its conclusion at `:88`)" + NA,
    ]),
    # F9  L777  U7-10 (§7.11)  SOURCE-MISMATCH (stale locator)
    ("F09 L777 U7-10 (§7.11)", "| U7-10 |", [
        r"| U7-10 | **[DERIVATION]** B6b write-scope rejection as recorded in `OD-002`; the run label r1 and the second reason (an open major review finding) are taken from the provisional 2026-12-02 daily report. | `docs/research/OWNER_DECISIONS.md:111`; `docs/research/daily-reports/2026-12-02-lab-20261202-0859-5fff.md:6` (provisional banner), `:10`, `:18`, `:62`" + NA,
    ]),
    # F10 L780  U7-13 (§7.11)  SOURCE-MISMATCH (stale locator)
    ("F10 L780 U7-13 (§7.11)", "| U7-13 |", [
        r"| U7-13 | **[MODEL_ASSUMPTION]** Applicable model-assumptions registers (§3.2, §3.20, §4.2, §4.17), and the §4.1 premise entries for the historical B6 results of §7.6. | " + TR + r":53`, `:295`, `:366`, `:535`; `:348–351`, `:358–359` (§4.1)" + NA,
    ]),
    # F11 L795  U7-23 (§7.12)  SOURCE-MISMATCH (+ IGNORES-SUPERSEDING-NOTE, OVERCLAIM)
    ("F11 L795 U7-23 (§7.12)", "| U7-23 |", [
        r"| U7-23 | **[NUMERICAL_OBSERVATION]** Floating-pair rule (a) FAIL at (0.474,0.1,60), N=599 [reg: B4K-07; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] [reg: B4K-11; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] | " + REG + r" rows B4K-07, B4K-11; D1 r12 note r12/drafts | NEEDS-QUALIFICATION. Fixed: (D2 r18; this row corrected in D2 r23) §7.4 states only what B4K-07 and B4K-11 state, that `dgeev` returns no eigenvalue with `WI`=0, `WR`>0 at this setting and that \"the exact companion matrix of the exported pair has a unique positive real eigenvalue there; the bracket excludes the `dgeev` magnitude 1.223930e-7 (factor 1.978). The rule (a) FAIL stays counted as a FAIL by pre-registration.\" No `dgeev` split-type attribution of a particular pair is made at this setting (none is in the Claim cell of B4K-11; D1 r12 note r12/drafts), and no dependence on `dgeev` is called certified; the one split-type attribution in §7.4, at (0.90,0.1,60), is conditional on the cluster-correspondence premise (row U7-47)" + NA,
    ]),
    # F12 L801  U7-29 (§7.12)  KIND-MISMATCH -> split, new U7-45
    ("F12 L801 U7-29 (§7.12)", "| U7-29 |", [
        r"| U7-29 | **[NUMERICAL_OBSERVATION]** Massive-$\sigma$ numerical control of the deformed identity [reg: C1A-33; NUMERICAL_OBSERVATION; UNREVIEWED] | " + REG + r" row C1A-33 | NEEDS-QUALIFICATION. Fixed: §7.5 says the control \"was run at one frequency with a pure-Yukawa outer boundary condition\" (split in D2 r23: the deformation derivations are audited in row U7-45)" + NA,
        r"| U7-45 | **[DERIVATION]** Identity deformed under bare mass and massive $\sigma$ [reg: C1A-12; DERIVATION; UNREVIEWED] [reg: C1A-13; DERIVATION; REVIEWED-CROSS-PROVIDER] | " + REG + r" rows C1A-12, C1A-13 | NEEDS-QUALIFICATION (verdict of the D2 r5 parent row U7-29, kept on both split rows and not re-adjudicated; split out of U7-29 in D2 r23). Fixed: the one-frequency, pure-Yukawa restriction of §7.5 belongs to the numerical control (row U7-29); the derivation C1A-12 is not so restricted (register scope: M-FLS with an added $\sigma$ mass term)" + NA,
    ]),
    # F13 L802  U7-30 (§7.12)  KIND-MISMATCH -> split, new U7-46
    ("F13 L802 U7-30 (§7.12)", "| U7-30 |", [
        r"| U7-30 | **[MODEL_ASSUMPTION]** Tensor sector and coupling imposed, not derived [reg: B6-01; MODEL_ASSUMPTION; UNREVIEWED] [reg: B6-02; MODEL_ASSUMPTION; REVIEWED-SAME-PROVIDER] | " + REG + r" rows B6-01, B6-02 and the r8 note of B6-02 | ROBUST. A code and text audit of the historical reports; no tolerance or solver input. Per the r8 correction note of B6-02, the tensor and scalar sectors are given equal $G$ values by convention, and the coupling is still not fixed by the scalar-sector field equations (split in D2 r23: the prescribed-metric results are audited in row U7-46)" + NA,
        r"| U7-46 | **[NUMERICAL_OBSERVATION]** The historical light-bending, Shapiro-delay and perihelion numbers come from prescribed metrics, not from the model's fields [reg: B6-03; NUMERICAL_OBSERVATION; REVIEWED-SAME-PROVIDER] | " + REG + r" row B6-03 | ROBUST (verdict of the D2 r5 parent row U7-30, kept on both split rows and not re-adjudicated; split out of U7-30 in D2 r23). A code and text audit of the historical reports; no tolerance or solver input" + NA,
    ]),
    # F14 L807  U7-35 (§7.12)  SOURCE-MISMATCH (stale locator; + NEEDS-QUALIFICATION)
    ("F14 L807 U7-35 (§7.12)", "| U7-35 |", [
        r"| U7-35 | **[OPEN_QUESTION]** Ladder levels X2, X4, X5 not established [reg: B4S-27; OPEN_QUESTION; UNREVIEWED] [reg: B1-17; OPEN_QUESTION; UNREVIEWED] [reg: B2-26; OPEN_QUESTION; UNREVIEWED] | " + TR + r":76`, `:80`, `:81` (§3.3); §7.7 (`:734`, `:735`, `:737`, the last citing U7-6) | ROBUST. X2 and X5 are absences of tests, and for X4 there are only the finite-matrix $l=1,2$ spectral computations at four $\omega$ and the conditional continuum statement D7c (§7.7); each level is recorded as NOT ESTABLISHED, not as a failure of the level" + NA,
    ]),
    # F15 L808  U7-36 (§7.12)  SOURCE-MISMATCH (+ IGNORES-SUPERSEDING-NOTE, OVERCLAIM)
    ("F15 L808 U7-36 (§7.12)", "| U7-36 |", [
        r"| U7-36 | **[NUMERICAL_OBSERVATION]** Floating-pair rule (a) FAILs at the three N=399 settings (0.474,40), (0.30,40), (0.90,40) [reg: B4K-07; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] [reg: B4K-08; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] | " + REG + r" rows B4K-07, B4K-08; D1 r12 notes r12/B4K-08 and r12/drafts | NEEDS-QUALIFICATION. Fixed: (D2 r18; this row corrected in D2 r23) §7.4 states only what B4K-07 and B4K-08 state, that `dgeev` returns no eigenvalue with `WI`=0, `WR`>0 at these settings and that, \"Post hoc and non-binding, exact sign changes of $\det Q$ certify a positive real eigenvalue of the exact floating companion matrix at the four N=399 settings; the rule (a) FAILs remain counted.\" No `dgeev` split-type attribution of a particular pair is made at these settings (none is in the Claim cell of B4K-08; D1 r12 note r12/drafts), and no dependence on `dgeev` is called certified; the one split-type attribution in §7.4, at (0.90,0.1,60), is conditional on the cluster-correspondence premise (row U7-47)" + NA,
    ]),
    # F16 L809  U7-37 (§7.12)  KIND-MISMATCH -> split, new U7-47
    ("F16 L809 U7-37 (§7.12)", "| U7-37 |", [
        r"| U7-37 | **[NUMERICAL_OBSERVATION]** Floating-pair rule (a) FAIL at (0.90,0.1,60), and the step-3c exact bracket there [reg: B4K-10; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] [reg: B4K-29; NUMERICAL_OBSERVATION; REVIEWED-SAME-PROVIDER] | " + REG + r" rows B4K-10, B4K-19, B4K-29 | NEEDS-QUALIFICATION (D2 r7; the D2 r5 verdict POSSIBLE-ARTEFACT rested on the then missing exact bracket). Fixed: (D2 r7; corrected in D1 r10; split in D2 r23, the count discrepancy and its conditional attribution are audited in row U7-47) §7.4 says that `dgeev` returns a conjugate pair there (B4K-10) and that the step-3c exact bracket certifies a unique positive real eigenvalue of the exact companion matrix of that exported pair (B4K-29); the FAIL stays counted (5 FAIL, 3 PASS on the 8 $h=0.1$ settings), and the open question keeps its status [reg: B4K-19; OPEN_QUESTION; UNREVIEWED]" + NA,
        r"| U7-47 | **[DERIVATION]** Positive-real count discrepancy between `dgeev` and the exact pair at (0.90,0.1,60), premises those of the step-3c correction S3C-4 [reg: B4K-32; DERIVATION; REVIEWED-SAME-PROVIDER] | " + REG + r" rows B4K-10, B4K-29, B4K-32; D1 r10 notes S3C-4, S3C-8; `data/lab/b4k/xp_verify_step3c/verdicts.csv:5` | NEEDS-QUALIFICATION (verdict of the D2 r7 parent row U7-37, kept on both split rows and not re-adjudicated; split out of U7-37 in D2 r23). Fixed: (D1 r10) §7.4 says that this FAIL \"reflects a proved positive-real count discrepancy between `dgeev` and the exact pair\" and that attributing it to a `dgeev` split-type error of the particular near-zero pair \"is conditional on the cluster-correspondence premise, which is not shown (step-3c verification MISSING-PREMISE, `data/lab/b4k/xp_verify_step3c/verdicts.csv:5`)\"; the count mismatch carries the same-provider review status of B4K-32 only, and the FAIL stays counted" + NA,
    ]),
    # Provenance note (no finding): one editorial line at the end of §7.12.
    ("N00 D2 r23 editorial note (end of §7.12)", "| U7-44 |", [
        "KEEP",
        "",
        r"*Editorial:* D2 r23 (lab task D2 r23, 2026-12-21; author: Claude, research-author role), correction only: no register Kind, Status or Reviews cell and no audit verdict label is changed. After an independent primary-source re-check of the 16 non-FAITHFUL findings of the cross-provider text audit t1221-0513dd (a text audit of report sections, not a review of register entries), the §7.9 B6b bullet, both §7.10 bullets, the §7.11 rows U7-4, U7-5, U7-6, U7-7, U7-8, U7-10 and U7-13, and the §7.12 rows U7-23, U7-29, U7-30, U7-35, U7-36 and U7-37 are corrected; rows U7-45, U7-46 and U7-47 are split off from U7-29, U7-30 and U7-37 so that each row carries one classification label. These corrections have at most a same-provider (fresh Claude) review, pending OD-009. Dispositions and before/after text: `docs/lab/D2_R23_REPORT.md`.",
    ]),
]

# Raw strings above keep a backslash before quoted double quotes; drop it here.
EDITS = [(k, p, [x.replace("\\\"", "\"") for x in new]) for k, p, new in EDITS]
