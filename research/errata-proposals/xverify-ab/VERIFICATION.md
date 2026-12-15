# Phase A–B corrections — provisional verification

**Disposition.** Partial. The numbers and derivations below are reproducible, but this session cannot certify an independent blind review. No register promotion, disclosure decision or historical edit follows.

**Process deviations.** The initial shell here-document failed to create a temporary file. The combined command hashed an empty file and displayed the candidates before the successful seal. I rewrote the protocol with printf and sealed it before source comparison or verdicts. The final nonempty seal is e29872ba2a4f4c519160bf2072452c459c9a74cf405d8664a858b10b56220e91. No tolerance or decision rule changed. A subsequent ID-anchored register filter selected columns by position but also returned repeated IDs in mapping and note tables before verdicts. This exposed prior assessments for the selected entries, including review dispositions. I did not open review-record files or D1/D2 reports. A fresh verifier with only the permitted cells pre-extracted is needed for independence. The protocol hash was rechecked unchanged at close.

**Revision after review (R1–R5).** These are post-result interpretations under the original seal. B2-12 and C1A-05 previously received ERROR-FOUND. The first conflated the historical transcription with the register's identification of the stencil. The second treated a rounded display as an exact upper bound. Both literal comparisons remain below. E-03 previously received O because the statistic is unspecified. Reading the complete sentence supports the candidate's distinction between two plausible statistics. The review and previous result were available in this revision. It cannot serve as a new blind assessment. R3 remains open pending a fresh verifier isolated from prior dispositions or an explicit owner decision accepting non-blind evidence.

**Reproduction.** Set LAB_SCRATCH to the existing workspace data/lab/scratch directory. Replay prints its fresh output directory to the redirected log, writes rerun_summary.txt there and checks the regenerated CSVs and manifest against the durable copies without replacing them (R8). All NUMERICAL_OBSERVATION entries below use the single root command
~~~sh
python3 -I sim/lab/errata_xverify_ab/replay.py >"$LAB_SCRATCH/replay.log" 2>&1
~~~
See rerun_summary.txt for exact internal commands, timings, versions, SHA-256 comparisons and Unicode offsets. CSV names below refer to data/lab/errata_xverify_ab/. Source copies, binaries and bulk results stay in scratch. The archived replay served as timing pilot before the controls. System wrappers reported denied cache creation, but every scientific subprocess exited zero and produced its expected files. The archive and three relevant C1a CSVs matched bytewise. Both B1 CSVs matched after newline normalization. The B2 comparison uses committed data as allowed. **Repository checks (R6).** The reviewer reported these summaries for the previous patched scratch copy.

- make verify — SUMMARY: 30 passed, 0 failed
- make replay-check — REPLAY REGRESSION CHECKS: 82 passed, 0 failed
- make stage0-verify — VERIFIED OK at both optimization levels

Current clean-head checks are NOT_CHECKED by the author. The invocation assigns them to integration and restricts local execution to checks affected by this change. This revision affects only the audit report and its standalone replay. The snapshot supplies no clean head SHA.

## Text decisions (DERIVATION from literal comparison and context)

H = docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md. Read H:28–66,129–149,190–224,252–272. Compare research/errata-proposals/ERRATA_CANDIDATES.md by item. Q is QUOTE-EXACT, M is QUOTE-MISMATCH, F is FAITHFUL, O is OVERSTATES-HISTORICAL-CLAIM. Each item aggregates all its excerpts. Gloss covers the supplied English, attribution covers the candidate's characterization. A blank implication in H is not a historical assertion.

|E|H lines|Quote|Gloss|Attribution|Reason and minimal repair|
|---|---|---|---|---|---|
|01|38|Q|F|F|H:36–37 explicitly says the results follow rigorously. Keep only numerical radial existence and finite-time survival.|
|02|212|Q|F|F|“trajno” supports “permanently”, though the same sentence states the finite duration. “očuvanim” means conserved, qualified immediately by a small change. H never labels 69.584 initial or asserts exact constancy. Give both endpoints and limit survival to the run.|
|03|212|Q|F|F|“ostaje trajno … sa očuvanim nabojem” invites a run-wide reading, though “promena” specifies neither maximum nor endpoint. E-03 tests both readings without claiming H explicitly selected one. Repair the heading as in B1-05. State endpoint and largest sampled deviation separately.|
|04|212|Q|F|F|The genitive “viška energije” naturally supports “of the excess energy”. H does not define that denominator or the stationary reference. An excess expressed as a fraction of total energy is also possible. Present both readings and call this a diagnostic drop.|
|05|56|Q|F|F|“za sve” explicitly quantifies all frequencies. Limit the replacement to valid sampled rows and the criteria.|
|06|211|Q|F|F|H explicitly calls the weak-limit reduction exact, and attaches the orbital theorem to SN. Do not impute an explicit transfer theorem or finite-frequency equivalence. Say formal leading order and specify ground states.|
|07|200,202,205–209|Q|F|O|“kroz ceo opseg” follows a shooting-method description. It does not declare a lower endpoint, especially given H:56. Call this a rounded run range (first row 0.21853). Relabel the slope column and repair H:206 as below.|
|08|213,40|M|F|F|H:213 exact. H:40 has bold delimiters around the phrase and uses `M_{\text{grav}} / M_{\text{inert}} = 1.000000` with spaces. Copy the literal line fragment. H:134–145 already derives the identity. Describe the printout as consistent with it, without claiming H relied solely on the printout.|
|09|214,262|Q|F|F|Both spellings of the eta expression match their respective lines. The code comment calls the map exact. Label frequencies as undeformed and replace the formula and values.|
|10|139|M|F|F|Under the sealed character rule the excerpt ends with a space before the ellipsis where H has a comma immediately after the closing dollar sign. Include the comma before the omission marker. Every word and the formula match exactly. Only the quotation punctuation needs repair. Correct the power, retaining exponential decay.|
|11|55|Q|F|F|The supplied gloss translates the final quantifier. H:33,53,55 already set the vacuum to one. Present the added factor as a generalization at fixed charge, with stationary fall-off premises.|

**Counts by item.** QUOTE-EXACT 9, QUOTE-MISMATCH 2. Gloss FAITHFUL 11, OVERSTATES-HISTORICAL-CLAIM 0, UNDERSTATES-HISTORICAL-CLAIM 0. Attribution FAITHFUL 10, OVERSTATES-HISTORICAL-CLAIM 1, UNDERSTATES-HISTORICAL-CLAIM 0. E-10 is typography only. In the replay, offsets refer to zero-based character positions. The E-08 secondary closing parenthesis after the omission is present at H:40.

**E-07 historical rounding check — ERROR-FOUND (NUMERICAL_OBSERVATION, slopes.csv, original.txt:24).** Four of five direct roundings pass. H:206 prints −405.2 versus −405.1493925372, a difference of 0.05060746 exceeding 0.05. Use −405.1 for direct rounding. The archive prints −405.15, consistent with a second rounding to −405.2. This reconstruction does not establish the transcription history. This single failed historical comparison is counted separately from the 18 register entries.

## Supporting propositions

Each row has one verdict. N = NUMERICAL_OBSERVATION from the command above, D = DERIVATION with premises in DERIVATIONS.md, A = MODEL_ASSUMPTION for the imposed reduction. C = CONFIRMED, W = CONFIRMED-WITH-CORRECTION, E = ERROR-FOUND. Verdicts concern the specified register evidence, separately from the historical text. Locators B1 and B2 denote research/track-b/B1-e7-reproduction/REPORT.md and research/track-b/B2_MFLS_BRANCH_CRITERIA.md. C1 denotes research/track-c/C1-virial-identity/AUDIT.md.

|Entry|E items|Class|Verdict|Reproduction, locator and repair|
|---|---|---|---|---|
|B1-03|02|N|C|B1:28, charge.csv archive. 69.5861 differs by 0.0021 from 69.584 against combined rounding 0.00055. Final 69.5842 differs by 0.0002.|
|B1-04|03|N|C|B1:28, charge.csv. Endpoint magnitude 0.00273% from rounded output, baseline signed −0.002679%.|
|B1-05|03|N|W|B1:28,53. Nine rounded samples peak at 0.00517% at 60. At 40 the deviation is 0.00474%. Dense baseline peaks at 0.005139% at 46.25. Replace “only at the endpoint” with “for the endpoint statistic but not the maximum”. At 20 the rounded deviation is also zero. In the baseline 183 of 641 samples are below 0.003%, with first and last threshold violations at 32 and 146.25 (rerun_summary.txt).|
|B1-06|04|N|C|B1:32. From 46.7245 to 46.6582, loss 0.0663 divided by 46.7245 gives 0.14190%, regenerated 0.142037%.|
|B1-07|04|N|C|B1:32. Subtract stationary 43.6583 from initial diagnostic to get 3.0662. Loss divided by this gives 2.1623%, regenerated 2.16444%. This reference is at the original charge.|
|B1-08|04|N,D|C|B1:51–53, D1. Absolute loss differences 0.00338835 and 0.0187475 for radii 40,80,160. Fixed boundary loss 0.0000030405. Halving the step changes loss by 0.00105932. No demonstrated radiation convergence.|
|B1-11|02–03|D|C|B1:30, D1. Initial quadratic scaling and possible radial flux follow directly.|
|B1-14|01|A,N|C|B1:69, sim/e7_radial.cpp:317–358,440–486. Stationary spherical family and one physical perturbation, repeated under numerical controls. See register below.|
|B2-12|07|N|C|B2:148–158, slopes.csv and sim/e7_radial.cpp:474–478. Each slope uses the preceding member of the ten-point family. Forward and two-sided chords miss all four rows with a successor (rerun_summary.txt). See E-07 for the separate transcription failure. Signs agree and the maximum printed discrepancy relative to local slope is 53.1582%, rounding to 53.2%.|
|B2-13|07|N|C|B2:214–216,351, branch.csv. Valid lowp rows increase in frequency with p down to 0.002636893336 at central 6.981740e−301. Each subnormal sweep is monotone and reaches 0.0025364 at 6.983477e−313. This only excludes a sampled cutoff near 0.22.|
|B2-17|01,05,06|D|W|B2:366–376, D5. The cited argument has no verified sufficient stability theorem. Qualify “no theorem ... is available” as “none established in this analysis”. No literature-wide absence claim.|
|B2-18|01,05,06|N,D|C|B2:355,382–389, branch.csv, D5. All 145+600+31+18+86 valid rows have E/Q below one and negative computed slopes over rounded extrema 0.0025364–0.99997. These are rows including repeat settings. Formal endpoint signs require D5. No all-frequency or dynamical conclusion.|
|C1A-05|08|N|W|C1:564–570,740–746, residuals.csv. Six tuned b5 trials have relative ψ residuals 0.1315–3.124 and V1 from −0.2231 to +0.008851. The rounded dev column agrees. A precision-only scratch reprint at source :548–549 gives maximum 1.1102230246251565e−16, strictly above the stated ≤1.110223e−16. The literal inequality fails by about 2.46e−24. The printed figure passes the sealed half-unit tolerance of 5e−23. Use ≤1.111e−16 for a conservative bound on this run. The substantive claim is confirmed. The ratio admits false positives at machine precision.|
|C1A-06|08|D|C|C1:706–748, D2. Surface terms and numerical accuracy qualify the implementation check. One matching ratio cannot validate each integral separately.|
|C1A-08|09|D|C|C1:384–432, D3. The omitted factor is $1/(1-\alpha_b)$ in the correction term for hatted integrals.|
|C1A-09|09|N|C|C1:434–456, residuals.csv and rerun_summary.txt. At step 0.010, maximum direct versus derived discrepancy 3.265e−12, versus corrected map 3.270e−12. Absolute historical discrepancies span rounded 1.138e−4–6.015e−4. Direct ratios 0.9562 and 0.9871 at hatted 0.37612 and 0.82982 give η=0.03181 using unrounded ratios, versus 0.9566, 0.9873 and 0.03150 from the historical prescription.|
|C1A-11|10|D,N|C|C1:109,662, D4 and psi_tail.csv first row. $C/\kappa-1=5.781898$ at 0.30, agreeing with 5.8.|
|C1A-15|11|D|C|C1:226, D2. Restore the vacuum multiplier for general positive vacuum and nontrivial solutions.|

**Counts for the 18 commissioned entries.** CONFIRMED 15, CONFIRMED-WITH-CORRECTION 3, ERROR-FOUND 0, MISSING-PREMISE 0, NOT_CHECKED 0. No commissioned evidence proposition was omitted. Blind certification and the three integration checks remain outstanding for the procedural reasons above.

**Ancillary cross-references in the proposals** (separate from the commissioned count, assessed as propositions only). B1-19 C (N, charge.csv), all seven perturbed controls pass at the endpoint and fail for the sampled maximum. The unperturbed control peaks at 1.33e−7%. Coarse to fine maxima decrease from 0.005170% through 0.005139% to 0.005127%. B2-02 and B2-04 C (N, branch.csv) for the two sample signs. B2-19 and B2-20 C (D, D5 and B2:366–367) only as conditional interval extensions. B2-09 W (D, D5, B2:96–103), place termwise differentiation on the slope inference, not on obtaining the leading equations. B2-42 C (OPEN_QUESTION, D5) for lack of demonstrated transfer. C1A-01 and C1A-02 C (D, D2) for the stationary identity. B6-07 C (D, D3) for the formula-only historical loop. These refer solely to the claims quoted in E-01–11.

### Model assumptions register — radial M-FLS (this audit)

|Layer|Content|Role(s)|Source|
|---|---|---|---|
|Physical ontology|Classical complex oscillator and real massless scalar, no substrate claim|IMPOSED|H:33–34,51–55|
|Mathematical model|Flat coupled wave system, harmonic radial branch, unit vacuum, separate bare-mass deformation|IMPOSED|H:125–129,214, D3|
|Discretization|RK4 shooting, transformed radial differences and Verlet time stepping|COMPUTATIONAL|sim/e7_radial.cpp:243–253,317–435|
|Regulator / cutoff|Finite shooting stop, evolution radii 40–160, charge diagnostic r<20|COMPUTATIONAL|same code and sim/lab/b1/run.py CASES|
|Boundary conditions|Regular center, decaying oscillator and fixed asymptotic vacuum. Outgoing first-order or fixed outer grid|IMPOSED + COMPUTATIONAL|H:125, sim/e7_radial.cpp:420–422|
|Other numerical choices|Deterministic double precision, no seeds. Spacings 0.1,0.05,0.025 and time/space ratios 0.25 or 0.125. B2 valid flags retained, subnormal tolerance sweeps separately tabulated|COMPUTATIONAL|B1 CASES, branch.csv, rerun_summary.txt|
|Excitation ladder X0–X5|X0 spherical harmonic-in-time ansatz. X1 numerical family. X2 unrestricted validation untested. X3 one radial +5% perturbation to 160 plus energetic and slope indicators. X4 symmetry breaking and X5 formation untested|IMPOSED + DERIVED + UNKNOWN / NOT ESTABLISHED|B1-14, B2-18|
|Geometric facets|3+1 dimensions, Euclidean spatial topology and local adjacency, coordinates, flat background metric and Lorentz causal structure supplied. Effective metric, operational distances, curvature and proper-time behavior untested here|IMPOSED / INHERITED + UNKNOWN / NOT ESTABLISHED|H:51,125|
|Result type|Conditional construction, numerical radial existence evidence and limited finite-time stability evidence|DERIVED|D1–D5 and CSVs|
|Scope sentence (N3)|All verdicts apply only to this classical flat-space M-FLS record, its specified radial codes and tested regimes. No conclusion about the foundational Dynamic-Space Hypothesis or other models follows.|MODEL_ASSUMPTION|Task and H:51–56|

**Packaging limitation.** The required git status count failed because this snapshot has no Git metadata. Its piped zero is invalid. Direct enumeration of the three output directories found 11 regular text files.
