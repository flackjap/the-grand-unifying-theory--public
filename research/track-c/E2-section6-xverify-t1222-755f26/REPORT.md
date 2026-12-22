# E2 Section 6 independent verification

**DERIVATION from V1–V6.** The historical finite test does not support exact recovery. The original verdicts reproduce. Independent replication is partial because the paired comparison crosses the decision threshold only in the original ensemble. No register changes or review designation follow.

All numerical blocks below are **NUMERICAL_OBSERVATION** from the commands in runs.json (replay via the companion README). Evidence paths are relative to data/lab/e2_xverify_t1222-755f26. Reference claims are publication/2026-12/CLAIMS_REGISTER.md lines 694–701 and TECHNICAL_REPORT.md §6, especially lines 633–634 and 645–647. Source lines refer to sim/e2_poisson_causal_network.cpp.

## V1 and frozen §5

**NUMERICAL_OBSERVATION** (README 0–5 replay and audit.py). cmp_manifest.txt checks the original manifest. cmp_files.txt gives the governing REPRODUCED-BYTE-IDENTICAL across eight files and the O2 control. The historical comparison removes extra machine-readable lines. The document check uses token presence within each test block, which alone cannot detect a within-block permutation. Reading the rows at historical document lines 75–76,84–86,91–94,101–104 against the historical output confirms the displayed primary estimates. No independent validation of the document's derived sigma annotations is claimed.

**NUMERICAL_OBSERVATION** (audit.py, verdicts.csv and cmp_bias.txt). Recomputing from raw replay seeds with sample SE, strict tails and independent Simpson targets preserves every listed label. T rows give archive, counts below and above, then midrank fraction. C rows give mean, target, SE and signed z. The following entry decisions apply only to the historical frozen tests.

|E2S|Decision|Evidence|
|---|---|---|
|01|CONFIRMED|All three archived controls reproduced.|
|02|CONFIRMED|DERIVATION V5 below, conditional log as registered.|
|03|CONFIRMED|Paired z +0.33, −0.57 and log z −1.07, −0.06 pass. Only rest positive-direction mean atypical, rank .0100. Boost ratio rank .5600.|
|04|CONFIRMED-WITH-CORRECTION|Ordering fraction z +0.31, −0.64, +0.03 pass. All dimension estimates typical. Biases round to −.0002, +.0015, +.0008.|
|05|CONFIRMED|All archived lengths typical. At 155, 390/400 strictly above equals the cutoff. Only N=200,1800 miss the truncated formula, z +5.25,+3.45.|
|06|CONFIRMED-WITH-CORRECTION|All four archived fields typical. Frozen verdicts confirmed, independent paired replication failed (V4).|
|07|CONFIRMED|DERIVATION V2 equivalent, massive values pass.|
|08|CONFIRMED|DERIVATION V6 below.|

**DERIVATION / proposed D1/D2 qualifications only.** Frozen §§4–5 list measured ordering fractions but the committed typicality table omits them. Add the three T-f rows (all TYPICAL, ranks .5725,.235,.1325 using printed archives). For 06 retain the K=400 result and explicitly distinguish the failed independent paired classification. Neither qualification reverses a published frozen verdict.

## V2–V4

**DERIVATION** (see DERIVATION_E2-3.md). EQUIVALENT to E2S-07 and analyze.py:81–99. Factor $q^{M-2}=q^{N-3}$ from H. The three terms become $q^2,-2(N-1)epq,(N-1)(N-2)e^2p^2/2$. The normalized square integral is the register average, with identical apex subtraction, N multiplier and outer normalization. V3 matches all signs.

**NUMERICAL_OBSERVATION** (independent.cpp, summary.py, quadrature.csv and mc_summary.csv). Final Simpson rest minus boost is −.00081727614. From 1024 to 2048 panels each massive estimate moves by less than $2.1\times10^{-8}$, an empirical refinement check without a certified bound. The square and cutoff stay fixed by design.

|Field|Simpson|K=200 mean|SE|z finite|z continuum or zero|K=400 continuum or zero|
|---|---:|---:|---:|---:|---:|---:|
|Quadratic|−1.99653385|−1.99664142|.008895|−.01|+.38|−1.30|
|Light|.00323969|.00325259|.000484|+.03|+6.72|+8.13|
|Rest|.01607427|.01579950|.000425|−.65|+3.29|+3.76|
|Boost|.01689155|.01765733|.000496|+1.54|+6.56|+7.41|
|Boost minus rest|.00081728|.00185782|.000698|+1.49|+2.66|+3.27|

**DERIVATION** from the table. All four requested positive signs agree. Quadratic stays consistent despite sign change. Only the paired zero test switches to CONSISTENT. Its independent SE puts both zero and the finite target within three SE. This does not establish equality. The paired statistic subtracts field means by seed with separate trials. The boost changes the wave on a fixed truncated domain, so this comparison cannot isolate a violation of Lorentz covariance.

## V5 source audit

**DERIVATION** under continuous iid sampling. Lines 88–96 implement 48,400 uniform draws on the square of half-width 110 despite older comments. Lines 97–103 select half-width 30 before or after the boost at lines 43–44,99–100. Its determinant is $\gamma^2(1-\beta^2)=1$ and inverse coordinate bound $30\gamma(1+\beta)=90<110$. Each point therefore has identical retention probability $60^2/220^2$ and identical conditional uniform location in frame coordinates. Independence across points yields equal marginal window laws, with dependence across frames allowed.

**DERIVATION** continued. Lines 104–105 pass 15 to the same helper. Lines 46–55 select central origins. Lines 56–65 require $10^{-9}<dt\le12$ and $|dx|<dt-10^{-9}$, taking separate minima by strict sign. Candidates reach at most 27 in either coordinate. Lines 66–70 skip missing sides separately and give zero for a side with no contributors. Reflection exchanges sides including these skips. Conditional on both counts positive the log ratio is bounded by the time cutoffs and changes sign under reflection, hence has mean zero. A completely empty window has positive probability $(1-60^2/220^2)^{48400}$, so an unconditional real log is unjustified. E2S-02 already conditions correctly. The executable tolerance preserves symmetry despite the simplified preregistration prose.

## V6 and V7

**DERIVATION** applying original §5. S1 UNSUPPORTED because control passes but light and both massive fields fail the continuum comparison and the frozen paired test fails zero. V4 alone would still fail the three wave inputs. S2 UNSUPPORTED because lines 41–112 measure event separations, 143–203 count relations and chains, 216–278 sample prescribed functions at an apex, and 280–285 invoke only these tests. There is no two-field propagation calculation. S3 SUPPORTED for the supplied window law only by control 1, the four passing 03 comparisons and V5. Lambda and entanglement NOT-ASSESSED.

**NUMERICAL_OBSERVATION** (summary.py and audit.py, negctl_*.log). Middle coefficient −1 misses both targets by more than .20. Quadratic +2 changes z from −1.30 to −655.89 and flips that S1 input. A changed CTRL-E2-3 verdict fails comparison.

## Model assumptions register — historical E2

**MODEL_ASSUMPTION** unless marked DERIVED.

|Layer|Content|Role|Source|
|---|---|---|---|
|Physical ontology|No physical identification tested|UNKNOWN / NOT ESTABLISHED|audit §1|
|Mathematical model|Flat fixed-count uniform windows and prescribed probes|IMPOSED|88–105,143–203,229–276|
|Discretization|Random events in model, lattice control, separate Simpson panels|IMPOSED, COMPUTATIONAL for panels|74–105, V2|
|Regulator / cutoff|Time cap 12 and smearing .08 fixed|IMPOSED|60,230|
|Boundary conditions|Finite squares and diamonds, no exterior continuation|IMPOSED|V5,143–203,221–239|
|Other numerical choices|Double, archived generator and SplitMix64, seed lists and refinement as registered|COMPUTATIONAL|PREREG.md, independent.cpp|
|Excitation ladder|X0 none, X1–X5 each inapplicable|NOT APPLICABLE|273–285|
|Geometric facets|Dimension, topology, coordinates, background metric, flat curvature and Lorentz cones inherited from prescribed embeddings. Neighbourhood by causal comparison imposed. Dimension estimates and chain counts derived. Clock calibration imposed. Effective metric and independent operational distances unknown.|INHERITED, IMPOSED, DERIVED, UNKNOWN / NOT ESTABLISHED|V5,143–203|
|Result type|Conditional construction and replication|DERIVED|V1–V7|
|Scope N3|Historical finite E2 only, no inference to physical spacetime, other models, causal sets generally or the foundational hypothesis|IMPOSED|task|

**OPEN_QUESTION** — Other compilers, hosts, asymptotic limits and literature claims were not tested. The gamma and truncated chain formulas are frozen comparison inputs only. E2S-09 read only, E2S-10 outside review. No novelty claim.

## Execution record and deviations

**NUMERICAL_OBSERVATION** (runs.json, scratch copies of unchanged Makefile and two sources). Both make targets exited zero.

- SUMMARY: 30 passed, 0 failed
- REPLAY REGRESSION CHECKS: 82 passed, 0 failed
- BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed
- [PASS] --self-test-fail exited with status 1 on single-field boundary corruption (1/82 failed) as required.

**Execution limitations.** Git metadata absent, so neither preregistration commit nor Git file count was possible. The shell denied a here-document temporary file and initially hashed an empty file. Before any scientific computation the full plan was written with printf and hashed (6de9eae7844f021b5ea530f30fa665582d81f383b73a082f7d445219026aa42e). The hash and pre-replay seal are local evidence without independent timestamps. Tool launcher cache writes were denied, with successful builds. The first audit.py comparison used a separate scratch timing log while make ran. The identical command was repeated for the main runs.json record. No rules, tolerances or seeds changed. The failed independent paired criterion and absent commit preclude full completion.
