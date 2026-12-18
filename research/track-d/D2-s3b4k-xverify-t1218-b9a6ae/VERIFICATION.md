# Independent text audit of §§3.13–3.23 and §7.4

**DERIVATION — H0 is refuted in the inspected text.** For example, L277 denies continuum proofs generally, whereas register lines 626 and 630 and step 5 lines 191–192 and 197 derive properties of continuum Dirichlet forms. That counterexample suffices under the decision rule. **This is a partial, non-prospective audit.** It cannot satisfy the requested preregistration gate.

**NUMERICAL_OBSERVATION — procedural failure, 2026-12-18.** The initial shell here-document failed with a temporary-file permission error. The hash command recorded the empty digest documented in PREREG.md, and the same shell continued to a B4K-01 grep before a valid seal. I saw register excerpts including the old constraint wording. I then wrote the intended rules, checked nonempty content and recorded SHA-256 e98c27e1ae3d520feb57051a5828083031033a506cd32819af54492610c7ea2f before any verdict. Timing is self-attested. The commands below can check the replacement digest only. No drafting review records informed scoring. I consulted the historical drafting report for editorial cross-checks after entering verdicts. No draft, status, owner decision or acceptance test was changed.

## Revision disposition, 2026-12-18

**OPEN_QUESTION — F1.** The owner can commission a fresh blind scoring session with a valid advance seal or explicitly waive the timing requirement for this partial audit. Neither decision is recorded here. The revision began with the previous verdicts and review visible. Rehashing the rules or rescoring now cannot restore blindness.

**DERIVATION — F2 and F5.** The author knew the substitutions when judging the controls. Replaying them tests the recorded accounting and gives no estimate of blind detection performance. The first revision preserved the judgments and separated the primary comparisons from the register rationales. In the trace, “Step n” denotes REPORT_STEPn.md, “Consistency audit” denotes B4S_CONSISTENCY_AUDIT.md, V and W refer to the verification reports in the sources column, and step 3c verification verdicts refer to data/lab/b4k/xp_verify_step3c/verdicts.csv.

## Second revision, 2026-12-18

**MODEL_ASSUMPTION — R2, post-review deviation.** When competing objects are discussed, I now require the restriction in the same subsection or an explicit pointer. This tightens the reading of “local” at L699 to match L697 and L701. The “throughout” definition at L235 explains the intention but leaves §7.4 ambiguous in isolation. The primary numerical tally and verdict words still match step 3b line 17. The register scope defect concerns their transfer to §7.4. I added a literal deletion from the definition at L235 outside the sealed set.

**DERIVATION — R3–R4.** Certified intervals must contain the source brackets unless supplementary signs justify narrower bounds. An equation cited as the count must give the count. These stricter primary comparisons change L249 and L224 respectively. Both remain faithful to the register, which shares the defects.

**OPEN_QUESTION — R1 and R5.** The original seal remains unchanged pending owner disposition. A fresh blind audit could interleave omitted premises, shifted equation references and inward-rounded bounds with unchanged statements, withholding the key from the scorer. This session has seen the review and mutations.

## Evidence and decision rule

**MODEL_ASSUMPTION.** IDs are physical lines of the pinned report. Register locators in verdicts.csv include governing notes and comparison rows, including rows used to diagnose a missing citation. They do not silently expand a tag. Read the original tags in statements.csv. In primary_trace.csv relative report paths start at `research/track-b/B4k-krein-index/`, and abbreviated colon ranges inherit the preceding file. Corrected primary evidence includes the merged verification reports. Matching the source records wording and quantities at their reported precision. It does not certify source arguments anew. CSV judgments and proposed changes are DERIVATION from the cited text and sealed rubric. Quoted classifications belong to the draft.

**NUMERICAL_OBSERVATION — coverage command below.** All 79 units have one verdict. All 90 quoted kind/status pairs agree. The 54 strong rows include L286 conservatively for its named literature and L318 for its numbered editorial inventory. No strong row lacks a trace record.

| Classification | Verdict | Count |
|---|---|---:|
| NUMERICAL_OBSERVATION | FAITHFUL | 60 |
| NUMERICAL_OBSERVATION | NOT-ASSESSABLE | 9 |
| NUMERICAL_OBSERVATION | UNSUPPORTED-BY-CITED-ENTRY | 4 |
| NUMERICAL_OBSERVATION | EXCEEDS-SCOPE | 3 |
| NUMERICAL_OBSERVATION | OVERSTATES-CLAIM | 1 |
| NUMERICAL_OBSERVATION | KIND-MISMATCH | 1 |
| NUMERICAL_OBSERVATION | IGNORES-SUPERSEDING-NOTE | 1 |
| NUMERICAL_OBSERVATION | UNDERSTATES | 0 |
| NUMERICAL_OBSERVATION | TAG-MISMATCH | 0 |
| NUMERICAL_OBSERVATION | PRIMARY-MATCH | 48 |
| NUMERICAL_OBSERVATION | PRIMARY-MISMATCH | 5 |
| NUMERICAL_OBSERVATION | PRIMARY-UNRESOLVED | 1 |

**NUMERICAL_OBSERVATION.** The combined dual tables give 4 of 15 under step 1 and 15 of 15 prospectively. The separate UNCERTIFIED case is in REPORT.md:15–22. The step 3a and 3b floating tests together give five failures and three passes. Both readings remain visible and neither is selected.

**NUMERICAL_OBSERVATION.** All 12 original scratch mutants and the supplemental L235 deletion received non-FAITHFUL manual verdicts. Both original scope controls broadened qualifiers by substitution. controls.csv stores substitutions and hashes, not mutant lines. Coverage regenerates each first-occurrence substitution in scratch and checks unique hashes and recorded judgments. These are known, manually scored controls. The script checks accounting and tag equality, not semantic detection.

## Minimal proposals only

**MODEL_ASSUMPTION.** In §3.20 I treated model-layer labels as editorial descriptions when the underlying result retained its role. Likewise, in §3.23 the historical editorial conclusions are distinct from the tagged claims. In L696 the bullet itself asserts a proved inference alongside a tally. The two need separate labels. In L701 I required the premises locally because the bullet restates the conditional conclusion. The codes in the trace column below concern primary evidence only.

| Classification | ID | Trace | Evidence and proposed wording or action |
|---|---|---|---|
| DERIVATION | L224 | PRIMARY-MISMATCH | In L224 and register note 1289 use “BJK (3.9) counts the reduced problem (3.7). Equation (3.8) defines the pencil Krein index.” Retain the Jordan qualification. |
| DERIVATION | L249 | PRIMARY-MISMATCH | In L249 and register 586 use [5.518,5.631] and [3.664,3.739] in units of 1e-8. Step 3 bracket CSV rows 3–4 give upper endpoints 5.630136 and 3.738387. The signs alone cannot certify the smaller printed bounds or exclude roots inside them. |
| DERIVATION | L277 | PRIMARY-MISMATCH | Replace the blanket denial with “The finite-difference counts establish no continuum count. The continuum identity assumes A1–A3. Its zero-count corollary also assumes A4.” See 615, 626, 629–630, 1344. |
| DERIVATION | L301 | outside tier | Delete “only” and cite B4K-07 for rule (a) and B4K-31 for the frozen modulus comparison. Lines 590 and 619 alone do not establish exclusive use. |
| DERIVATION | L304 | outside tier | Replace “exact eigenvalue locations” with “certified eigenvalue brackets” and cite B4K-29 and B4K-30. The current tags cover counts and identification. |
| DERIVATION | L694 | PRIMARY-MATCH | End after “remain counted”. Line 586 has no cluster attribution. REPORT_STEP3.md:174 and REPORT_STEP3B.md:15 do use attribution language. |
| DERIVATION | L695 | PRIMARY-MATCH | Delete the final causal clause after “by pre-registration”. Line 589 stops at the retained FAIL even though REPORT_STEP3B.md:15 goes further. Specify that 1.978 compares modulus with prediction if retaining the factor. |
| DERIVATION | L696 | PRIMARY-MATCH | Keep the numerical tally. Move the count inference into a DERIVATION citing B4K-10, 29 and 32, and label the pair attribution conditional on correspondence as in 1339 and 1343. Retain MISSING-PREMISE and the failure. |
| DERIVATION | L697 | PRIMARY-MISMATCH | Prefix “Under the finite real pencil premises of Theorem T (§3.13)”. Register 593 and REPORT.md:81 require them. REPORT.md:23 describes a different, nonsingular case. |
| DERIVATION | L699 | PRIMARY-MATCH | After INDEX-ZERO-PROVEN insert “(zero finite-matrix count for exact-kernel, symmetry-restored target pairs only)” per register 590. Keep both tolerance readings. |
| DERIVATION | L700 | PRIMARY-MATCH | Keep the archived 12 INCONCLUSIVE verdicts. Replace the final clause with “the rounding-level inputs are not bit-reproducible across the reported runs”. Mark possible verdict changes as a hypothesis if mentioned. The stronger wording occurs in B4s REPORT.md:351 but register 929 qualifies 550. |
| DERIVATION | L701 | PRIMARY-MISMATCH | Say “under the background premise P1 and the unverified function-space premise P2”. B4s REPORT.md:229–230,247,532 and register 545 require both. Scope highlights unverified P2, but the Claim conditions D7c on P1 and P2 (R6). |

**DERIVATION.** The step 3c correction at 1339 governs its named setting. The L694–695 findings follow from omissions in their own Claim cells. They do not import an unregistered ruling on other clusters. At L252 the printed lower endpoint rounds inward. The supplementary inner sign in xp-verify-step3c/REPORT.md:55 closes that gap. L256 correctly distinguishes printed agreement from matrix identity. L271 uses the resolved negative mode convention of PREREG_STEP5.md:26, with a separately classified floating phase mode.

**DERIVATION — unregistered cases.** NOT-ASSESSABLE records missing register comparators. It is not evidence of falsity. The following proposals keep editorial material unregistered.

| Classification | IDs | Minimal proposal |
|---|---|---|
| DERIVATION | L278, L317 | Limit the sector description to the sampled B4s applications and the radial continuum construction. Cite B4K-12 and 25 there. B4K-01 and 02 also cover abstract and synthetic pencils. |
| DERIVATION | L296, L303, L315 | Keep interpretation, geometry and template inventory explicitly editorial. Point to §§3.1–3.2 and the neutrality template as provenance only. |
| DERIVATION | L305, L309, L316 | Keep the pointer and inventory editorial. In §3.21 distinguish the identity under A1–A3 from the A4 corollary and separate the step 5 reductions. Cite B4K-01, 12, 25 and 36–41 by clause. |
| DERIVATION | L318 | PRIMARY-UNRESOLVED for the required register trace. Use docs/lab/D2_R7_REPORT.md:48,72,96–100,120–127 as an editorial history link only. It records edits and deferrals but there is no register Source cell. |

## Literature verification

| Classification | Retrieved source and exact locators | verified | Comparison |
|---|---|---|---|
| ESTABLISHED | Jared Bronski, Mathew A. Johnson and Todd Kapitula, [An instability index theory for quadratic pencils and applications](https://arxiv.org/pdf/1207.3764v1), arXiv:1207.3764v1 (2012), §2 Notation and Lemma 2.1, §3 (3.7)–(3.11), Theorem 3.1 | true | Orthogonal compression uses an orthonormal basis. Lemma 2.1 imposes compactness of both reduced inverse products. The theorem also requires the dense weighted domain and weighted compactness tests, invertible C, vanishing kernel compression of B and invertible constraint. |
| ESTABLISHED | Zhiwu Lin and Chongchun Zeng, [Instability, index theorem, and exponential trichotomy for Linear Hamiltonian PDEs](https://arxiv.org/pdf/1703.04016v4), arXiv:1703.04016v4 (2021), §2.1 H1–H3, §2.3 Theorem 2.2, §2.4 Theorem 2.3 (2.10)–(2.13), Remark 2.10 and Proposition 2.1 | true | Anti-self-dual J, bounded symmetric L with finite negative part and coercive positive complement, and the annihilator inclusion in the domain of J. The count uses nonpositive dimensions on nonzero positive-frequency root spaces and a separate zero quotient. |

**DERIVATION — L223–224.** With the stated finite premises, weight and C equal to identity, compactness is automatic. Skewness kills the one-dimensional compression of G. From $KX_1=-G\Phi$, using the reduced inverse, the constraint in the unit basis is
$$\langle e,(I-GK^{-1}G)e\rangle=S/\|\Phi\|^2,\qquad e=\Phi/\|\Phi\|.$$
Thus nonzero S gives invertibility and the same sign. The positive factor preserves the P3(c) result. The locator “(3.8) counts” is inaccurate because (3.7) is the reduced problem, (3.8) defines a pencil index on the generalized eigenspace of the original pencil via an eigenvector substitution and (3.9) with (3.11) gives the total. The reduction excludes zero from the spectral tally. This reading makes no claim that the projection annihilates each chain vector. The energy-form qualification at Jordan chains is essential (register 1289 and its logged control). Lin–Zeng (2.11) gives the imaginary term, (2.12) the zero quotient and (2.13) the total. For the finite nonzero imaginary spaces the nondegeneracy argument is in xp-verify/REPORT.md:39.

**DERIVATION — L261–263, L286.** The labels h1 and h2 belong to REPORT_STEP4.md:50–51. They map to the BJK lemma and weighted hypotheses above. The corrected inverse argument is at xp-verify/REPORT.md:49. The energy realization is assessed separately there at 53–55. The LZ count includes embedded eigenvalues and isolates phase zero. L286 names other frameworks as questions without citing particular publications, theorem numbers or equations. No result from those frameworks is used or verified here.

**DERIVATION — F3, L223.** BJK §3 immediately before (3.9) counts nonreal roots throughout the right half-plane and sums the reduced imaginary index over both frequency signs. For real coefficients conjugation pairs the root spaces with equal algebraic multiplicities and conjugate energy Gram matrices of equal inertia. Thus with the generalized energy convention above, the BJK tally $k_r+k_c+k_i^-$ becomes $k_r+2k_c+2k_i^-$ in REPORT.md:57–58, which counts first-quadrant roots and positive frequencies only. Positive real roots contribute once. This symmetry argument alone does not extend the eigenvector substitution to Jordan chains.

**DERIVATION — F4, editorial proposal only.** L223 cites Lin–Zeng without a version. Only v4 was checked. Pin that citation to arXiv:1703.04016v4, Theorem 2.3, equation (2.13), to preserve the checked numbering. No cross-version equivalence is assumed.

## Model assumptions register for the audited descriptions

| Classification | Layer | Content and role | Source |
|---|---|---|---|
| MODEL_ASSUMPTION | Physical ontology | IMPOSED classical M-FLS fields for applications. No substrate conclusion. | Report L296–297 |
| MODEL_ASSUMPTION | Mathematical model | IMPOSED finite gyroscopic pencils and radial linearization in specified spaces. DERIVED counts only under their premises. | Register 579, 613–616 |
| MODEL_ASSUMPTION | Discretization | COMPUTATIONAL exported finite differences and separate restored targets. | 590, 629 |
| MODEL_ASSUMPTION | Regulator / cutoff | COMPUTATIONAL finite boxes. Continuum balls are auxiliary mathematical domains. | 626, 629 |
| MODEL_ASSUMPTION | Boundary conditions | IMPOSED Dirichlet for ball comparison, COMPUTATIONAL walls for matrix perturbations, conditional Robin bound. | 630–631, REPORT_STEP5.md:181 |
| MODEL_ASSUMPTION | Other numerical choices | COMPUTATIONAL exact rational certificates, floating solver, two minK readings, fixed synthetic seeds. No solver rerun here. | 580, 586, 590, 621 |
| MODEL_ASSUMPTION | Excitation ladder | X0 imposed radial background. X1 assumed. X2 unknown here. X3 spectral counts only. X4 and X5 not established. | Report L302, REPORT_STEP5.md:183 |
| MODEL_ASSUMPTION | Geometric facets | IMPOSED 3+1, topology, coordinates, flat metric and Lorentz structure in the application. Adjacency computational for stencils. Effective metric, operational distances, curvature and clocks not assessed. | L303, REPORT_STEP5.md:94,184 |
| DERIVATION | Result type | Text comparison of finite spectral results and a conditional construction. No new stability, existence or formation result. | Rubric and ledger |
| DERIVATION | Scope (N3) | Judgments concern these two report blocks, the named finite matrices, synthetic tests and stated conditional continuum settings only. No inference about the foundational hypothesis follows. | Pinned inputs and extraction rule |

## Reproduction from snapshot root

**NUMERICAL_OBSERVATION.** The two input digests match the planning values. The existing section checker exited 1 with `RESULT FAIL (17 failing checks; rules: N,S)`. Its S checks reported missing historical edit matches and a reconstruction hash mismatch. N reported untraced numerals in literature and Robin text. The checker was left unchanged. The regression result was `SUMMARY: 30 passed, 0 failed`. The build produced sim/verify_regressions, moved to scratch after the run. Platform tool shims reported denied cache writes. Local PDF extraction was unavailable, so I inspected the versioned PDFs with the literature browser. Git status failed because the snapshot has no Git repository. The pipeline's zero line count is invalid.

**NUMERICAL_OBSERVATION — F6.** The revision ran the unchanged make target in a fresh scratch directory with copies of the Makefile and regression source. It reproduced `SUMMARY: 30 passed, 0 failed`. The read-only section checker again exited 1 with `RESULT FAIL (17 failing checks; rules: N,S)`.

```sh
s=sim/lab/d2_s3b4k_xverify_t1218-b9a6ae
d=data/lab/d2_s3b4k_xverify_t1218-b9a6ae
r=research/track-d/D2-s3b4k-xverify-t1218-b9a6ae
shasum -a 256 -c "$r/PREREG.sha256.txt"
python3 -I "$s/extract_statements.py"
python3 -I "$s/check_coverage.py"
shasum -a 256 -c "$d/SHA256SUMS.txt"
curl -fsSL https://arxiv.org/pdf/1207.3764v1 -o "$LAB_SCRATCH/b.pdf"
curl -fsSL https://arxiv.org/pdf/1703.04016v4 -o "$LAB_SCRATCH/l.pdf"
shasum -a 256 "$LAB_SCRATCH/b.pdf" "$LAB_SCRATCH/l.pdf"
curl -fsSL https://arxiv.org/e-print/1207.3764v1 -o "$LAB_SCRATCH/b.tar"
tar -xOf "$LAB_SCRATCH/b.tar" QuadraticPencil13.tex | grep -E 'e:kindex|e:h9|e:h6|gker'
python3 -I sim/lab/d2_report/check_section3_b4k.py
v=$(mktemp -d "$LAB_SCRATCH/verify.XXXXXX")
mkdir "$v/sim"
cp Makefile "$v/"
cp sim/verify_regressions.cpp "$v/sim/"
make -C "$v" verify
git status --porcelain -- . ':!data/lab/scratch' | wc -l
wc -c "$r"/* "$d"/* "$s"/*
```

**NUMERICAL_OBSERVATION.** PDF SHA-256 values in command order were `b3d3c5212e16c34cd2ad3c2d5c11e02c48522de6e99b04adba4ba5d99200711b` and `33c7d4a5150290de6b18da6103a13c83c682e030b0572645ed66ef9d0344249c`. The manifest covers the inputs and scoped evidence except itself. Manual judgments are durable CSV data. The scripts reproduce extraction, control copies, tag and coverage checks and selected table comparisons.
