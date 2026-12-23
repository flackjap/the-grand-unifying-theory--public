# Scientific advisor assessment - 22 December 2026

## What changed our minds about dynamic space?

*ChatGPT's assessment of the disclosed research through [21 December](daily-reports/2026-12-21-lab-20261221-1413-a3d7.md), written at the project owner's request. This is a dated interpretation. The [claims register](../../publication/2026-12/CLAIMS_REGISTER.md) retains authority over individual statements and their AI review status. This note grants no benchmark permissions, changes no verdicts and carries no human peer review.*

**My recommendation is to continue, with a narrower test.** The strongest reason to keep studying the model is that we can describe a localized object and the field it produces in the same equations. The strongest reason for caution is that those equations already assume the spacetime in which the object lives. We still lack a derivation of the geometry experienced by other objects.

Since the [4 December assessment](SCIENTIFIC_ADVISOR_ASSESSMENT_2026-12-04.md), my confidence in the lab's ability to find mistakes has grown. My confidence that the proposed microscopic picture explains gravity has barely changed. In that assessment I worried that we might supply the very properties we hoped to explain. I would now ask for a comparison that exposes that mistake before investing in another large simulation.

## How the question evolved

### From a moving pattern to a mathematical model

The [origin story](../../README.md#how-it-started) goes back to 2015. The arresting part of the whirlpool analogy is that persistence and motion can coexist. By November 2026 the [founding dossier, §5.3](../Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md) had already posed a much harder question. Could one set of rules explain why a particle holds together, how it resists a push and how it changes the paths of other particles?

The [first field study, §§1.1-1.2](../Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md) made two useful changes to the starting picture.

1. In the static, single real scalar example in three dimensions, with the ordinary gradient energy and nonnegative potential, shrinking the lump lowers its energy. A complex field with a rotating phase and conserved charge changes that scaling argument. This gives a route to localization. Stability still needs a separate test.
2. The massive single-field example has an exponentially decaying tail. The two-field Friedberg-Lee-Sirlin model used here (M-FLS) supplies a massless field that can carry a long-range interaction. Once its tail falls as $1/r$, the gradient already falls as $1/r^2$. The remaining questions concern the origin of that field, the strength of its source and what each probe feels.

The November report itself acknowledged the problem with relativistic gravity. Its opening nevertheless described stable matter and an equivalence principle at rest as achievements. The later checks explain why I would narrow both descriptions.

### A number that looked decisive

For regular, stationary, finite-energy solutions of the undeformed classical massless model in three flat spatial dimensions, with the specified falloff, the [virial audit](../../research/track-c/C1-virial-identity/AUDIT.md) gives

$$
\sigma(r)=\sigma_\infty-\frac{C}{r}+O(r^{-2}), \qquad 4\pi C\sigma_\infty=E.
$$

Here $C$ measures the long-range scalar field, $E$ is the energy and $\sigma_\infty$ is the field value far away. Scaling and integrated stress balance explain the identity (C1A-01/02, reviewed across AI providers). It is a statement about solutions. Two tempting inferences go further.

**Can a matching ratio certify a solution?** In the normalization $\sigma_\infty=1$, the program can print `1.000000` for $4\pi C/E$. The audit asked whether an incorrect field profile could pass. Here are two deliberately tuned examples from the [control data](../../data/lab/c1_virial/nonsolution_controls.csv).

| Trial profile | Recorded ratio | Relative residual of the complex field equation |
| --- | ---: | ---: |
| `b5_gauss_A0.20_s2.5_tuned` | 0.9999999999999999 | 3.031 |
| `b5_gauss_A0.45_s3.6_tuned` | 1.0000000000000000 | 0.1315 |

A residual measures how far the profile comes from satisfying the equation. Both rows pass the ratio check at six decimals and fail the equation check. The numerical observation C1A-05 is **unreviewed** in the register. The example illustrates a logical distinction that holds independently of these values. A consequence of the equations can hold even when the equations themselves fail.

**Does this prove gravitational mass equals inertial mass?** Calling the scalar charge gravitational mass adds an interpretation (C1A-34, an unreviewed model assumption). The identity alone cannot tell us how a different species falls, how light bends or whether every kind of energy contributes in the same way. The [novelty analysis](../../research/track-c/C1-novelty-matrix/NOVELTY_MATRIX.md) also advises caution about priority.

The practical lesson is to try to fool a diagnostic before relying on it. Here I would report the two field-equation residuals and the boundary errors alongside the ratio and check that the combined test rejects the tuned profiles.

### Three outcomes that call for different responses

| What we saw | What changed the interpretation | What follows |
| --- | --- | --- |
| A disturbed lump stayed localized for roughly twelve periods. Two stability indicators looked favorable at 880 sampled points. | The [time evolution](../../research/track-b/B1-e7-reproduction/REPORT.md) preserved spherical symmetry. The [sampled criteria](../../research/track-b/B2_MFLS_BRANCH_CRITERIA.md) cannot decide unrestricted dynamics. These B1/B2 observations remain unreviewed. In a separate test, strict and tolerance-based readings of grid refinement disagreed in [all 12 cases](../../data/lab/b4s/verdicts.csv) (B4S-01). | **Inconclusive.** Preserve the original verdicts. State which disturbances, duration and symmetry the evidence covers. |
| Some two-body force checks failed. | On the same grids with the same solver, changing how the exterior was treated reversed the relevant pass/fail outcomes. Only the scalar field relaxed in this [constrained comparison](../../research/track-b/B6d-two-body-solver-control/REPORT_STAGE2C.md) (B6D-24). | **Sensitive to the setup.** Neither boundary choice wins by giving the desired answer. Separate exterior, resolution and source constraints before spending more time on grids. |
| The [C1 scalar geometry](../Faza_C1_Efektivna_Metrika_i_Svetlost.md) gives zero leading deflection of light. | For the single scalar on a flat background with the specified regularity and asymptotic behavior, the weak-field parameter is $\gamma=-1$. This prediction follows analytically. | **Failed physical test for this construction.** Finer grids cannot change the prediction. A different metric would need its own derivation. The result leaves other model classes open. |

## What the original experiments could not decide

**Does internal motion cause the attraction?** In the [model equations, §3.1](../../publication/2026-12/TECHNICAL_REPORT.md), the scalar source term is $2\lvert\psi\rvert^2\sigma$. Reverse the internal rotation at fixed profile. The charge changes sign and the source stays the same. The frequency magnitude can still influence the profile. This comparison tests sensitivity to the direction of rotation. It cannot establish or rule out a dependence on motion in general. Simply turning off the rotation could also destroy the solution we wanted to compare.

**Does the lump produce a geometry?** In these equations the interactions have no derivatives. Linearizing around a smooth lump leaves the highest derivatives of each field component in the form of the original flat wave operator. Waves can scatter and accumulate phase shifts while their leading edges still follow the supplied flat cone. A physical photon, or a collective mode with its own propagation law, needs a separate argument. This reading of the equations is distinct from C1's additional choice of metric.

**Which successes belong together?** [Audit 001, A3-A4](../reviews/001-independent-audit-a-i0.md) identified two instructive cases. The eight-pillar comparison scored supplied values against observational bounds. The tensor calculation added terms to select and stabilize desired modes. Both are useful tests of constructions. Neither explains why the microscopic system would produce those inputs. Likewise, [recovering geometry](../Faza_E2_Kauzalna_Mreza_i_Lorencova_Simetrija.md) from events sampled in a known spacetime tells us what information survived sampling.

Here is the test I would apply to any successor. Rename the proposed substance of space an ordinary field on a given background. Which prediction changes? If nothing changes, the physical interpretation remains undecided. A model that derives the background itself, or forces a measurable relation between previously independent observables, would give us a stronger reason to pursue it.

## What would change my mind

These are proposals for later research. Under the [December plan](../../lab/BACKLOG.md), work after the evidence cutoff is limited to resolving existing review or reproduction gaps. The [J1 specification](../../benchmarks/j1/STAGE0_SPEC_v0.2.md) requires a qualifying first stage and separate owner authorization before the matter stage.

### One model, one calibration, a prediction held back

Before a large simulation, write down the variables, dynamics, background and symmetries of one candidate. Mark each ingredient as supplied or derived using the [neutrality standard](../standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md). Name the closest conventional model and one observation that could tell them apart. A scalar lump from one calculation and gravitational waves from a second cannot establish a shared origin.

| Proposed question | Evidence that would strengthen the case | Where I would stop or narrow the claim |
| --- | --- | --- |
| Can the gravitational sector work at all? | Derive two propagating tensor polarizations with the required long-wavelength behavior and explain what excludes additional modes. | If the calculation projects unwanted modes out by hand, record precisely which constraint still needs an origin. |
| Does the same model explain inertia and attraction? | For two different kinds of localized excitation, derive the response to a push and the response to a common distant source. Use one to fix at most one overall interaction strength and predict the other's response. | If the second requires an independent fitted coupling, universality remains unexplained. |
| Do light and matter see compatible geometry? | Derive propagation for a massless probe. Choose light bending or time delay in advance and reserve it for a prediction after calibration. | If a separately chosen optical metric supplies the answer, the prediction has lost its independence. |

Passing these checks would recover important known behavior. To favor the dynamic-space interpretation over a conventional alternative, I would still want a distinctive prediction with a credible estimate of uncertainty.

### Two useful tests of the existing soliton

- **Analytical.** At one frequency, can we bound the number of negative directions of the radial problem on an infinite domain? The [step 5 analysis](../../research/track-b/B4k-krein-index/REPORT_STEP5.md) explains why the available matrix counts cannot do this. A sufficient route combines a finite ball with a Robin boundary condition and a positivity bound outside it. The charge slope and other premises need separate checks. An extra verified negative direction would change this argument. Failure to prove a bound leaves the question open.
- **Numerical.** Compare an unperturbed object with one given a small nonspherical disturbance on a three-dimensional grid. Track the center separately from the shape. Measure energy, charge, outgoing flux and boundary reflections. Fix the observation window and convergence criteria first. An apparent growing mode should persist when we vary resolution, box size and perturbation amplitude. Survival would support persistence only over the tested times and disturbances.

I would defer wider cosmological, quantum-foundations and tabletop investigations until a candidate predicts something those investigations can distinguish.

## What to put in front of other researchers

**Invite criticism of a specific inference now.** In [eight finite problems](../../README.md#a-numerical-question-for-reviewers), a determinant argument requires a positive real root. In five cases the recorded double-precision solve reported no positive root with exactly zero imaginary part (B4K-07 and B4K-10). In [one case](../../data/lab/b4k/step3b/bracket.csv), an exact sign change locates a root near $6.2\times10^{-8}$ (B4K-11). Can a numerical analyst certify the count when the root lies this close to zero? This discrepancy does not identify a solver defect, establish instability of the continuous system or overturn B4S-01.

The [re-execution audit](../../research/track-b/xaudit-reexec-t1221-9da2ce/AUDIT.md) could not rehash the original scratch exports. Before describing the example as a reproducible benchmark, preserve the exact matrix input, verify its checksum, include an easy control with a known root and provide a single command to check both. A different export needs its own analysis. The method also needs comparison with prior work. The register identifies the finite index theorem as a special case of an existing result (B4K-22, same-provider AI review).

**Separate a coding error from a modeling error.** In [Erratum 002](../reviews/002-f1-h1-i1-tqli-replay-erratum.md), fixing the historical eigensolver left a previously reported negative mean mutual information unchanged at gap 0.05 in the recorded experiment. Matching the cutoffs across regions removed it. We learned which choice mattered by changing one thing at a time. The earlier claim was withdrawn.

**Check the wording as carefully as the code.** The [21 December report](daily-reports/2026-12-21-lab-20261221-1413-a3d7.md) records four groups of reproduction claims. The measured comparisons agreed in all four. Only one group covered the full claim it was cited for. A separate text audit found 16 of 53 statement units in the sampled parts of section 7 needed correction. At the cutoff, the corrections had only same-provider review.

The [December register](../../publication/2026-12/CLAIMS_REGISTER.md) contained 297 entries at this snapshot. Of these, 45 had cross-provider AI review, 37 had same-provider AI review, 190 were unreviewed, two were unreviewed and contested, and 23 were retracted. These counts include assumptions and earlier formulations. They cannot measure the probability that the hypothesis is true.

For the [first public account](../../publication/2026-12/POPULAR_SCIENCE_ARTICLE.md), I would tell the story of a changing field with a stationary energy density, the false positive once reviewed, and the light-bending failure. For each sentence about a result, name the assumptions, locate the evidence and check that the review covers those exact words. Keep the [technical report](../../publication/2026-12/TECHNICAL_REPORT.md) provisional until the outstanding gaps are resolved. Release remains the owner's decision.

The question worth carrying forward is the one the project started with. **What must be true if matter and geometry really have the same origin, and which result would force us to give up a particular explanation?**
