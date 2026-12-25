"""Hand classification of the sealed wording matches (PREREG sec. 5.2/5.3).

Written after sealing, after synth.py produced the match list. Each entry:
(file, line, class, register ids, proposed text). Proposed texts are
proposals for a later cross-provider-reviewed drafting task; no draft is edited.
"""

# revision 1 (review F5): premises named per cell. The stage-1 premise labels are spelled
# "premises 1-4 of stage-1 report sec. 3" so that they cannot be confused with cell P1.
SC = ("Scope: finite-grid only; conditional on the per-cell certificate premises: S1 on A3–A6 of the "
      "stage-4b report (A4, the uncertified 1e-10 F allowance, and A5, the inferred G_h16 tool equivalence, "
      "are S1-specific); cells P1, S2, S3 and S4 on the stage-1 report sec. 3 mathematics (Lemma 1 to "
      "Proposition 4) with its premises 1-4 (Z-matrix, certified barrier, functional identities, IEEE "
      "rounding model) re-checked on each matrix in stages 1, 2 and 3, and committed strings taken as exact; "
      "no bound on discretisation, box or joint-limit error; the joint limit at R0=24 stays UNDECIDED (B6D-31).")
CELLS = ("P1 (G_ref, R0=24, two-centre, |X3-1|), S1 (G_h16, R0=24, two-centre, |X3-1|), "
         "S2 (G_h32, R0=36, origin, X2-1), S3 (G_h32, R0=36, origin, |X3-1|) and "
         "S4 (G_r52, R0=36, origin, X1-1)")
GEN = ("For the five finite-grid cells " + CELLS + " a certified bound on the algebraic plus "
       "floating-point evaluation error of the converged sigma-solve lies below the verdict margin "
       "(largest B_tot 8.464364e-3 pp, S1); for every other B6d solve the algebraic error is not bounded. ")
KEEP = "Keep verbatim. Optional addendum: "
OFF = "Keep verbatim (not about the B6d sigma-solve algebraic error). Any B6d addendum elsewhere: "
EXC = ("For the two finite-grid excess cells (G_h16 and G_ref at R0=24, two-centre; certificates S1 and P1) "
       "the certified algebraic plus evaluation error bound (S1: 8.464364e-3 pp < 0.0263 pp; P1: 5.873619e-4 pp "
       "< 0.0015 pp) is below the excess, so these two finite-grid exceedances are not artefacts of algebraic or "
       "evaluation error. Other cells, including G_r80 at R0=24 (margin 0.0192 pp) and G_h32 at R0=24, are uncertified. ")

ROWS = [
 ("TECHNICAL_REPORT.md", 267, "STILL-CORRECT", "B4K-23", OFF + SC),
 ("TECHNICAL_REPORT.md", 378, "NEEDS-QUALIFICATION", "B6D-09 B6D-11 B6D-27",
  "In B6d \"converged\" means only that the max-update fell below the stopping tolerance (a stopping rule, not an error bound). " + GEN + "Discretisation and box errors are not controlled. The 1e-11/1e-13 tolerance change remains a proxy. " + SC),
 ("TECHNICAL_REPORT.md", 408, "STILL-CORRECT", "B6D-09", KEEP + GEN + SC),
 ("TECHNICAL_REPORT.md", 440, "SUPERSEDED-FOR-CERTIFIED-CELLS", "B6D-30 B6D-31 B6D-33 B6D-11",
  "Replace \"no rigorous algebraic-error bound exists\" by: " + EXC + SC),
 ("TECHNICAL_REPORT.md", 445, "SUPERSEDED-FOR-CERTIFIED-CELLS", "B6D-11 B6D-20 B6D-27",
  "Answered for the finite-grid G_ref cell (P1: B 5.873619e-4 pp < 0.0015 pp) and G_h16 cell (S1); still open for every uncertified converged sigma-solve, e.g. G_r80, R0=24, two-centre, |X3-1| = 1.8808 % (margin 0.0192 pp). The tolerance change remains a proxy. " + SC),
 ("TECHNICAL_REPORT.md", 477, "SUPERSEDED-FOR-CERTIFIED-CELLS", "B6D-15 B6D-16 B6D-11",
  "Replace \"no algebraic error bound exists to compare them with (B6D-11)\" by: " + EXC + SC),
 ("TECHNICAL_REPORT.md", 682, "NEEDS-QUALIFICATION", "B6D-09",
  "\"Converged\" is a stopping rule (SOR max-update below tolerance), not an error bound. " + GEN + SC),
 ("TECHNICAL_REPORT.md", 683, "SUPERSEDED-FOR-CERTIFIED-CELLS", "B6D-11 B6D-16 B6D-20",
  EXC + "Whether the excess persists in the joint (L,h) limit is a separate question. " + SC),
 ("TECHNICAL_REPORT.md", 793, "SUPERSEDED-FOR-CERTIFIED-CELLS", "B6D-04 B6D-16 B6D-17 B6D-20 B6D-31 B6D-33 B6D-37",
  "Dependence: the exterior boundary condition (B6D-17) and the box size (B6D-33). Algebraic solver error is excluded as the cause of the two finite-grid excesses: " + EXC + SC),
 # revision 1 (review F1): reclassified SUPERSEDED -> NEEDS-QUALIFICATION; the test-(a) verdict row
 # (stage2/verdict.csv:204) is not a certificate source and keeps its sealed UNCERTIFIED status.
 ("TECHNICAL_REPORT.md", 814, "NEEDS-QUALIFICATION", "B6D-05 B6D-11",
  "Dependence: the solver stopping rule (the cell flips from capped PASS to converged FAIL; the capped value has no algebraic-error bound, B6D-11), the secondary grid G_r52 and the origin-centred exterior condition. The test (a) verdict row is not itself a certificate source and stays UNCERTIFIED in the sealed coverage audit. Its converged side evaluates X1 from the same committed G_r52 origin solves (stage2/ladder.csv lines 43 and 59) that S4 certifies, so under the S4 premises the converged X1-1 lies in [2.0060619631, 2.0069394562] %, above 2 % (DERIVATION, synthesis REPORT L7). This says nothing about the capped PASS side. " + SC),
 ("TECHNICAL_REPORT.md", 843, "NEEDS-QUALIFICATION", "B6D-09",
  "B6d: \"converged\" means that SOR stopped at a max-update below 1e-11, a stopping rule, not an error bound; the tolerance is not converted into an error figure. " + GEN + SC),
 ("TECHNICAL_REPORT.md", 851, "STILL-CORRECT", "", KEEP + "the certified bounds of P1, S1-S4 are a separate budget kind and apply to those five cells only. " + SC),
 ("TECHNICAL_REPORT.md", 927, "STILL-CORRECT", "B6C-02 B6D-05",
  KEEP + "the converged side of the test (a) failure at G_r52, R0=36, origin, uses the same committed solves that S4 certifies, so under the S4 premises its converged value lies above 2 % (DERIVATION, synthesis REPORT L7); the test (a) row itself stays UNCERTIFIED in the sealed audit, and the capped pass has no bound. " + SC),
 ("TECHNICAL_REPORT.md", 1004, "STILL-CORRECT", "B6D-11", KEEP + "(true of that re-execution record; the algebraic-error certificates are separate records) " + GEN + SC),
 ("TECHNICAL_REPORT.md", 1030, "STILL-CORRECT", "B6D-20 B6D-30 B6D-31 B6D-19",
  KEEP + "the re-execution does not establish algebraic-error bounds; the separate certificates do so for five cells only. " + SC),
 ("TECHNICAL_REPORT.md", 1107, "NEEDS-QUALIFICATION", "B6C-15 B6C-16 B6D-11 B6D-12",
  "Replace \"The algebraic sigma error itself stays unbounded and open (B6D-11)\" by: " + GEN + SC),
 ("TECHNICAL_REPORT.md", 1115, "NEEDS-QUALIFICATION", "B6D-11",
  "Partly answered: " + GEN + "Open for all other converged sigma-solves. " + SC),
 ("TECHNICAL_REPORT.md", 1117, "SUPERSEDED-FOR-CERTIFIED-CELLS", "B6D-20",
  "The algebraic-error bound for the two-centre solves is answered for the G_ref cell that the item names (P1) and for G_h16 (S1); open for the other two-centre cells. " + SC),
 ("TECHNICAL_REPORT.md", 1118, "NEEDS-QUALIFICATION", "B6D-28",
  "A rigorous residual-based algebraic-error bound: obtained for five cells only (P1, S1-S4), open otherwise. " + SC),
 ("CLAIMS_REGISTER.md", 240, "STILL-CORRECT", "B6D-27", KEEP + "tolerance insensitivity still does not rule out an artefact; the certificates do so for five cells only. " + SC),
 ("CLAIMS_REGISTER.md", 323, "NEEDS-QUALIFICATION", "B6D-09 B6D-11 B6D-05",
  "In B6D entries, \"converged\" means only that SOR max-update fell below 1e-11 (a stopping rule). " + GEN + SC),
 ("CLAIMS_REGISTER.md", 436, "STILL-CORRECT", "B6D-10 B6D-11 B6D-12 B6D-20 B6D-28", KEEP + "(topic label of a crosswalk) " + SC),
 ("CLAIMS_REGISTER.md", 572, "STILL-CORRECT", "B6C-12 B6D-04 B6D-10 B6D-16",
  KEEP + "this entry concerns capped solves, and no capped value carries an algebraic-error certificate. Only for the converged solves of B6D-04 do certificates exist, for the two converged cells with the thinnest origin margins (S2, S3 at G_h32, R0=36); the other converged cells have none, e.g. G_h16 R0=36 X2 (margin 0.0118 pp) and G_ref R0=36 X2 (0.0134 pp). " + SC),
 ("CLAIMS_REGISTER.md", 669, "NEEDS-QUALIFICATION", "B6D-09",
  "\"Converged\" in B6D-01 ... B6D-08 means only that SOR max-update fell below the tolerance (a stopping rule). " + GEN + "Discretisation and box errors are not controlled. " + SC),
 ("CLAIMS_REGISTER.md", 671, "NEEDS-QUALIFICATION", "B6D-11",
  "Partly answered: " + GEN + "Open for all other converged sigma-solves. " + SC),
 ("CLAIMS_REGISTER.md", 674, "STILL-CORRECT", "B4K-23", OFF + SC),
 ("CLAIMS_REGISTER.md", 699, "SUPERSEDED-FOR-CERTIFIED-CELLS", "B6D-16 B6D-11 B6D-04 B6D-13",
  "Replace \"the algebraic error stays unbounded (B6D-11)\" by: " + EXC + "The BOUND-FAILS aggregate follows from either certified exceeding cell. " + SC),
 ("CLAIMS_REGISTER.md", 703, "SUPERSEDED-FOR-CERTIFIED-CELLS", "B6D-20",
  "A bound on the algebraic error of the converged two-centre solves is obtained for the G_ref cell the entry names (P1, 5.873619e-4 pp < 0.0015 pp) and for G_h16 (S1); open for other two-centre solves. " + SC),
 ("CLAIMS_REGISTER.md", 710, "STILL-CORRECT", "B6D-27", KEEP + "(the proxy is still not a bound) " + GEN + SC),
 ("CLAIMS_REGISTER.md", 711, "NEEDS-QUALIFICATION", "B6D-28",
  "The rigorous residual-based algebraic-error bound is obtained for five cells only (P1, S1-S4) and remains open for the others. " + SC),
 ("CLAIMS_REGISTER.md", 984, "STILL-CORRECT", "B6C-12 B6D-04 B6D-09 B6D-16", KEEP + "S2 and S3 certify the two thinnest origin-centred margins only. " + SC),
 ("CLAIMS_REGISTER.md", 985, "NEEDS-QUALIFICATION", "B6C-15 B6D-11",
  "Replace \"The algebraic sigma error itself stays unbounded and open (B6D-11)\" by: " + GEN + SC),
 ("CLAIMS_REGISTER.md", 986, "NEEDS-QUALIFICATION", "B6C-16 B6D-11 B6D-12",
  "Open: the remaining F_corr order (B6D-12) and the algebraic error outside the five certified cells (B6D-11). " + SC),
 ("CLAIMS_REGISTER.md", 1088, "NEEDS-QUALIFICATION", "B6D-28",
  "Status: partly answered (five cells P1, S1-S4 certified; open otherwise). " + SC),
 ("CLAIMS_REGISTER.md", 1123, "SUPERSEDED-FOR-CERTIFIED-CELLS", "B6D-16 B6D-27 B6D-28 B6D-31 B6D-32",
  "Replace \"that does not bound the algebraic error, which stays open (B6D-28)\" by: the proxy does not bound it, but the P1 certificate does for the G_ref cell (5.873619e-4 pp < 0.0015 pp), and S1 for G_h16. " + SC),
 ("CLAIMS_REGISTER.md", 1125, "SUPERSEDED-FOR-CERTIFIED-CELLS", "B6D-20 B6D-27 B6D-28 B6D-31 B6D-32",
  "Replace the algebraic-error clause by: SOR stagnation or slow modes cannot hide an algebraic error larger than the certified bound at G_ref (P1) and G_h16 (S1); for other cells the question remains open. " + SC),
 ("CLAIMS_REGISTER.md", 1161, "STILL-CORRECT", "B6D-27", KEEP + "(historical review record, quoted at its date) " + SC),
 ("CLAIMS_REGISTER.md", 1162, "STILL-CORRECT", "B6D-28", KEEP + "(historical review record) " + SC),
 ("CLAIMS_REGISTER.md", 1358, "STILL-CORRECT", "B6D-16", KEEP + "(historical verification record; the stopping rule still supplies no bound, the certificates are separate) " + SC),
 ("CLAIMS_REGISTER.md", 1424, "STILL-CORRECT", "B6D-28", KEEP + "(historical verification record at its date; since then partly answered for five cells) " + SC),
 ("POPULAR_SCIENCE_ARTICLE.md", 65, "STILL-CORRECT", "B6D-30 B6D-31 B6D-32", OFF + SC),
]
