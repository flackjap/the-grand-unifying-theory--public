# The Grand Unifying Theory

**What if matter is space in motion?** · [Srpski](README.sr.md)

![Two glowing, wave-like knots share a curved blue mesh, with a spiral galaxy in the distance.](figures/dynamic-space-hero.jpg)

*Imagine the two bright knots and the space between them are made of the same thing. The image is an AI-generated illustration of that idea.*

A whirlpool can stay in one place while the water keeps moving. Could a particle at rest be a pattern of continuing motion in space itself? And could the same process that holds it together explain why another particle falls toward it?

We call this idea the **Dynamic-Space Hypothesis**. In one of our models, a pattern can hold its shape and attract a second one. **Would light bend as it passed by?** The geometry we built from the field responsible for attraction [predicted no bending at leading order](#why-is-gravity-so-difficult-to-reproduce).

[The idea](#how-it-started) · [What changed our minds](#how-our-thinking-changed) · [Results](#what-we-have-found-so-far) · [Open questions](#where-this-could-lead) · [How the lab works](#how-the-research-is-done) · [Research guide](#explore-the-research) · [Run the checks](#reproduce-the-work)

## Where things stand

*22 December 2026 · Scientific evidence through [21 December](docs/research/daily-reports/2026-12-21-lab-20261221-1413-a3d7.md) · Independent, AI-assisted research · No human peer review yet*

- **What works?** A [simple model of internal motion](#can-a-dynamical-pattern-behave-like-matter) produces a localized object. We can [relate its energy to the strength of its field](#what-does-the-long-range-field-measure).
- **What remains open?** We followed a disturbed object for about twelve cycles. [All 12 tests for growing disturbances](#do-the-earlier-results-survive-a-second-look) were inconclusive. We also [assumed the spacetime](#can-spacetime-itself-emerge) in which the object lives.
- **Where could a reviewer help?** In five finite matrices, a solver [reported fewer positive real roots than the mathematics requires](#a-numerical-question-for-reviewers). We have recorded the counts and identified which inputs are missing.

Evidence for a common origin of matter and gravity remains weak. We have no unified theory, experimental confirmation or prediction that singles out this hypothesis. The [scientific advisor’s assessment of 22 December](docs/research/SCIENTIFIC_ADVISOR_ASSESSMENT_2026-12-22.md) explains what would change that judgment.

## How it started

I first had this idea in **2015**. I'm a software engineer and a physics enthusiast. Deep down I believe that things in nature are simple, or are born from simple rules. I kept coming back to the resemblance between a spiral galaxy and a whirlpool. The [density waves](https://en.wikipedia.org/wiki/Density_wave_theory) studied in galaxies are a separate physical question. What stayed with me was how easily I could point to a whirlpool, watch it move and think of it as an object, even as the water in it changed.

> **What if matter is something space does?**

For ten years I kept trying to put that question into words precise enough to test. In 2025 I began working through it with AI systems. In 2026 we started building mathematical models, running simulations and asking other systems to challenge the results. When I say *we*, I mean me and the [AI systems I direct](#how-the-research-is-done).

Why start with a single object? In quantum field theory, particles are excitations of fields. In general relativity, the geometry of spacetime responds to matter and energy. I wanted to know whether the same rules could produce both the object and the geometry around it.

The project name reflects that broader search for a [theory of everything](https://en.wikipedia.org/wiki/Theory_of_everything). In particle physics, a [Grand Unified Theory](https://en.wikipedia.org/wiki/Grand_Unified_Theory) has a narrower aim, unifying the strong, weak and electromagnetic interactions. For background, see [CERN’s introduction to the Standard Model](https://home.cern/science/physics/standard-model/) and [Relativity and the Quantum](https://www.einstein-online.info/en/spotlights/quantum/).

### The four axioms

The [founding dossier, §2](docs/Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md) records the original postulates in Serbian. Here is their English wording.

> **Axiom 1.** Space and matter are manifestations of one fundamental physical structure.
>
> **Axiom 2.** Matter arises as a localized, stable dynamical configuration of that structure.
>
> **Axiom 3.** Energy and mass are macroscopic quantities associated with the dynamics and organization of these configurations.
>
> **Axiom 4.** The presence of a localized excitation changes the dynamical properties of the surrounding structure.
>
> **Hypothesis about gravity.** Gravitational attraction arises as a collective response of that structure to such local changes, while rotation and other organized motion may produce additional, directed effects.

![One proposed structure gives rise to persistent patterns and effective geometry. Together they determine how the patterns interact.](figures/concept-map.svg)

*Every arrow needs a derivation. The hardest one to explain is how the rules that make an object could also determine the distances, times and paths measured around it.*

By *motion* we mean underlying change. The axioms leave open what changes, how it changes and whether time and distance are fundamental. That leaves a test for the idea itself. If we could replace the word “space” with “field” and every observation stayed the same, how would anyone tell the two ideas apart?

## How our thinking changed

### November 2026 · A pattern that could hold together

In our [first study of localized matter](docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md) we ran into a problem. A static lump could lower its energy by shrinking. We gave a field an internal motion that could continue even when its shape stayed still. A second field let the lump influence a distant neighbor.

We described the result as stable matter, inverse-square attraction and an equivalence principle at rest. The report already recognized a difficulty with light. Looking back, we had also used the words *stable* and *equivalent* too freely.

### How a wrong answer passed our test

We compared the strength of the field far from the object with the total energy of the configuration. Our program printed `1.000000` for a ratio that should equal one if the fields satisfy the equations. Then the [derivation audit](research/track-c/C1-virial-identity/AUDIT.md#3-broken-premise-counterexamples-and-controls) tried a profile deliberately tuned to pass that check.

**The wrong profile passed.** In one trial the ratio equaled one to sixteen decimal places, even though one field equation had a large error. The mathematical identity survived. To check a proposed solution we also had to measure how far it missed each equation.

You can inspect [the control rows in the CSV](data/lab/c1_virial/nonsolution_controls.csv) or read [two examples side by side](docs/research/SCIENTIFIC_ADVISOR_ASSESSMENT_2026-12-22.md#a-number-that-looked-decisive). This numerical observation is still unreviewed in the claims register (C1A-05).

### What the December review changed

| What we learned | What we changed |
| --- | --- |
| A lump survived one disturbance for about twelve cycles. A different test for growing disturbances gave [12 inconclusive results](data/lab/b4s/verdicts.csv). | We now distinguish how long something lasted from a proof that it is stable. |
| The [two-object force test](research/track-b/B6d-two-body-solver-control/REPORT_STAGE2C.md) changed from fail to pass when we changed the treatment of the simulation boundary. | We have to establish how the result behaves as the boundary recedes before judging the force law. |
| The [scalar geometry](docs/Faza_C1_Efektivna_Metrika_i_Svetlost.md) predicted zero leading deflection of light. | The failure follows from the equations. Increasing the resolution cannot fix it. |

This brought us back to [a question in §5.3 of the original dossier](docs/Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md). Can **one model** produce the object, its resistance to acceleration and the geometry experienced by other objects? Three successes in three different models would still leave that question unanswered.

Follow the change in judgment from [4 December · the risk of assuming what we hope to derive](docs/research/SCIENTIFIC_ADVISOR_ASSESSMENT_2026-12-04.md#4-the-greatest-scientific-danger-circular-emergence) to [22 December · what the experiments could actually decide](docs/research/SCIENTIFIC_ADVISOR_ASSESSMENT_2026-12-22.md#what-the-original-experiments-could-not-decide). Both are dated AI assessments. The [assessment history](docs/research/assessments/README.md) lists all three dated assessments, including the one from 17 December.

## What we have found so far

### Can a dynamical pattern behave like matter?

Picture a clock hand at every point in space. Near the center the hands are long. Far away they shrink to almost nothing. All turn at the same rate. At any instant their lengths trace out the same localized shape, even though every hand has moved.

That is the idea behind one **soliton**, a localized field configuration that holds its shape. The clock hands represent the internal phase of a complex field. The energy density stays fixed. Nothing needs to spin bodily in space.

$$
\psi(\mathbf{x},t)=f(r)e^{-i\omega t}.
$$

Here $f(r)$ gives the length of the hand at distance $r$, and $\omega$ sets its rate of rotation. The [two-field model and its assumptions](publication/2026-12/TECHNICAL_REPORT.md#31-model-and-premises) specify a classical Friedberg-Lee-Sirlin model with a massless real field (M-FLS). We supply flat spacetime, the fields and their interaction at the outset.

### Do the earlier results survive a second look?

**Persistence.** We disturbed the amplitude by 5% without breaking spherical symmetry. The lump stayed localized for roughly twelve internal periods. The [reproduction of the radial simulation](research/track-b/B1-e7-reproduction/REPORT.md) matched the original 59 table entries and caught two mistakes in how we described the run.

- The core charge changed by 0.00273% at the end. Its largest sampled excursion was 0.00517%.
- The measured energy drop was 0.14% of the **total** energy, equivalent to 2.16% of the **extra** energy added. Boundary treatment and measurement region affect this number.

**Stability.** A [second solver](research/track-b/B2_MFLS_BRANCH_CRITERIA.md#5-numerical-results) found two encouraging signs at all 880 sampled points. The object had less energy than it would take to disperse completely into free particles under the stated assumptions. Its charge also decreased as the internal rotation rate increased. [Neither test tells us whether a small disturbance will grow](research/track-b/B2_MFLS_BRANCH_CRITERIA.md#7-what-each-criterion-establishes-for-this-system-and-what-it-does-not).

The [2 December lab report](docs/research/daily-reports/2026-12-02-lab-20261202-0859-5fff.md) describes AI review of both tasks. The [claims register](publication/2026-12/CLAIMS_REGISTER.md) still marks the detailed numerical entries B1-01, B2-02 and B2-04 as unreviewed. Its [review notes](publication/2026-12/CLAIMS_REGISTER.md#per-entry-notes-r2-review-mapping) explain why. A reviewer can confirm the sign of the slope without checking every precision estimate. A reviewer from a different AI provider confirmed the limit of the argument (B2-17). We have yet to show that this slope guarantees stability.

A separate experiment asked whether small disturbances grow exponentially. Across four frequencies and three angular patterns, two ways of judging grid refinement disagreed every time. The rule we set before running the test gives [12 inconclusive verdicts](data/lab/b4s/verdicts.csv) (B4S-01). A later [finite-matrix result](#a-numerical-question-for-reviewers) answers a different question.

### What does the long-range field measure?

The second field, $\sigma$, extends far beyond the object. Its strength at a distance is encoded in a coefficient $C$. For the stationary solutions studied here, $C$ is tied to the total energy $E$.

$$
\sigma(r)=\sigma_\infty-\frac{C}{r}+O(r^{-2}), \qquad 4\pi C\sigma_\infty=E.
$$

The [derivation from scaling and stress balance](research/track-c/C1-virial-identity/AUDIT.md#2-step-by-step-re-derivation) applies to regular, stationary, finite-energy solutions of the undeformed classical massless model in three flat spatial dimensions, with the specified decay at infinity (C1A-01/02). Calling the scalar charge *gravitational mass* adds an assumption. The formula alone cannot tell us whether different objects fall alike.

A $1/r$ field already has a gradient proportional to $1/r^2$. In our [two-source calculation](research/track-b/B6d-two-body-solver-control/REPORT_STAGE2C.md), we held the matter profiles fixed and let only the scalar field adjust. Neither treatment of the boundary settles the physical limit (B6D-24). The [extrapolation table](data/lab/b6d/stage2d/extrapolation.csv) compares two force estimates within this model. Its percentages describe their disagreement.

### Why is gravity so difficult to reproduce?

**Reverse the clocks.** In the [field equations](publication/2026-12/TECHNICAL_REPORT.md#31-model-and-premises) the scalar source term is $2\lvert\psi\rvert^2\sigma$. Changing $\omega$ to $-\omega$ at fixed profile reverses the charge and leaves this term unchanged. The frequency's magnitude can still affect the profile. Attraction alone cannot tell us whether motion itself causes gravity.

**Send a wave past the object.** The interactions in those equations contain no derivatives. Around a smooth lump, the highest derivatives still describe waves on the original flat spacetime. A wave can scatter or accumulate a phase shift while its leading edge follows the same flat light cone. These two observations are our reading of the equations. The model still needs a physical account of light.

**Try to bend light.** A [separate calculation of light bending and time delay](docs/Faza_C1_Efektivna_Metrika_i_Svetlost.md) assigned a candidate geometry to the scalar field. Under the stated regularity and asymptotic assumptions, the weak-field parameter is $\gamma_{\mathrm{PPN}}=-1$. The leading deflection vanishes. General relativity gives $+1$, consistent with [Cassini's measurement near the Sun](https://www.nature.com/articles/nature01997). This rules out the tested construction for that purpose. Other theories containing scalar fields remain possible.

### Can spacetime itself emerge?

We tried [building a model with the two polarizations of gravitational waves](docs/Faza_C3_Weinberg_Witten_i_Emergentni_Spin2.md). The [audit of the tensor calculation](docs/reviews/001-independent-audit-a-i0.md) found that we had supplied constraints that selected the desired modes. The [spin-2 benchmark](benchmarks/j1/STAGE0_SPEC_v0.2.md#1-precise-research-question) asks whether such constraints can arise from the microscopic rules. Neither [review of the GPT-6 construction](benchmarks/j1/reviews/antigravity-on-gpt6.md) nor [review of the Antigravity argument](benchmarks/j1/reviews/codex-on-antigravity.md) establishes a qualifying candidate or a general impossibility proof.

We also [scattered events into a known spacetime](docs/Faza_E2_Kauzalna_Mreza_i_Lorencova_Simetrija.md) and kept track of which events could influence others. From those relations we could reconstruct some of the original geometry. The harder problem is explaining why that geometry arose.

### What we have not done

We have yet to derive the observed particle masses or the rules of quantum mechanics. We have no microscopic account of black holes or [dark matter](https://en.wikipedia.org/wiki/Dark_matter). We explored a possible explanation for [dark energy](https://en.wikipedia.org/wiki/Dark_energy) using a fluctuating cosmological constant. The versions tested in [the original cosmology study](docs/Faza_F_Sorkin_Spregnutost_i_Everpresent_Lambda.md) and [its revision](docs/Faza_G_Everpresent_Rev_i_BMV_Izvodljivost.md) failed their observational filters. That conclusion is specific to the versions tested.

## Where this could lead

**Could we predict light bending without fitting it?** First show why the required gravitational wave modes arise and what excludes extra modes. Then, if a candidate qualifies, use the fall of one kind of object to fix the interaction strength. Predict the fall of another kind and the bending or delay of light without adjusting the parameters again. Even success would leave us looking for a prediction that distinguishes the hypothesis from existing physics.

For the soliton, a smaller question is within reach. What happens if we disturb one side of it? A useful three-dimensional test would distinguish the whole object drifting from its shape breaking up, and check whether the result survives a larger box and finer grid. The [proposed stability tests](docs/research/SCIENTIFIC_ADVISOR_ASSESSMENT_2026-12-22.md#two-useful-tests-of-the-existing-soliton) explain what this would establish and which [mathematical bounds are still missing](research/track-b/B4k-krein-index/REPORT_STEP5.md).

These are proposals. The [frozen benchmark sequence](benchmarks/j1/STAGE0_SPEC_v0.2.md) requires a qualifying first stage and separate owner approval before work on matter coupling.

### A numerical question for reviewers

**How can we reliably count growing modes when an eigenvalue lies extremely close to zero?** A positive real growth rate means a small disturbance grows exponentially in the linearized system.

In five of eight finite problems, the double-precision solver reported no eigenvalue with a positive real part and exactly zero imaginary part. A sign change shows that each of the eight problems must have at least one positive real root. We would value an error bound, a reference or an independent check of the count.

<details>
<summary><strong>Inspect the matrix argument, the eight results and the missing input</strong></summary>

For the unprojected matrices at grid spacing $h=0.1$, consider

$$
Q(\lambda)=K+\lambda G+\lambda^2 I.
$$

The recorded analysis finds that $K$ is nonsingular with one negative eigenvalue. Then $\det Q(0)<0$ and $\det Q(\lambda)>0$ for sufficiently large positive $\lambda$. Continuity gives a positive real root.

- The [first five cases](data/lab/b4k/step3/results.csv) and [remaining three cases](data/lab/b4k/step3b/results.csv) record the LAPACK `DGEEV` results for the companion matrices (B4K-07 and B4K-10).
- At $\omega=0.474$, $h=0.1$ and outer radius $R=60$, [exact determinant signs](data/lab/b4k/step3b/bracket.csv) place a root between $6.126356\times10^{-8}$ and $6.251503\times10^{-8}$ (B4K-11). That lies well below the original $10^{-3}$ growth threshold.
- The exported matrix, the [matrix with phase symmetry restored](research/track-b/B4k-krein-index/REPORT_STEP3B.md) and the continuous field equations are three different problems. The count discrepancy alone cannot identify a particular returned pair, establish a solver defect or decide physical stability.

The [re-execution audit](research/track-b/xaudit-reexec-t1221-9da2ce/AUDIT.md) found hashes and summaries but could not rehash the original scratch exports. A reproducible benchmark needs a matching matrix and a check that runs directly on it. For comparisons, please identify the input checksum, solver, precision and result.

</details>

## How the research is done

I set the direction and decide what to publish. Claude Code coordinates much of the local work. OpenAI Codex and Google Antigravity contribute calculations, independent implementations and criticism. A Python runner manages tasks and checks. A scheduled ChatGPT advisor reviews progress.

![The owner directs the local lab. GitHub holds the reports and reviews, and an advisor sends recommendations back to the lab.](figures/lab-loop.svg)

*The [lab guide](docs/research/AI_RESEARCH_WORKFLOW.md#5-life-of-a-research-task) follows a task from assignment to review. The [public snapshot](https://github.com/flackjap/the-grand-unifying-theory--public) shares a copy of the work without private Git history.*

A task can finish while the evidence remains incomplete. The [daily reports](docs/research/daily-reports/) record what ran and what failed. The [claims register](publication/2026-12/CLAIMS_REGISTER.md) records which individual statements received review. “Cross-provider” means a different AI provider reviewed the work. Human peer review is still outstanding.

### How we correct mistakes

An early calculation gave a negative mean for mutual information, a measure of correlations between two regions. We found a bug in the numerical solver. Fixing the bug left the disputed mean unchanged. Using the same cutoff for each region and their union removed the negative mean in this test. We withdrew the original claim. The [controlled replay and withdrawal](docs/reviews/002-f1-h1-i1-tqli-replay-erratum.md) explain how varying one choice at a time separated the two effects.

The same caution applies to our charts. In the historical comparison below, the program scored values supplied to it. Some of those values came directly from general relativity. Read each row as a comparison with observational limits. The chart alone cannot tell you which predictions came from the model itself.

![Historical comparison of six candidate models across eight tests, including attraction, light deflection and gravitational waves.](figures/fig1_eight_pillar_filter.svg)

*[Open the chart at full size](figures/fig1_eight_pillar_filter.svg) · [Trace the origin of the numbers](docs/reviews/empirical-provenance-ledger.md) · [Read the audit of the scoring method](docs/reviews/001-independent-audit-a-i0.md)*

## Explore the research

### Reading the December drafts

| If you want to… | Start with… |
| --- | --- |
| Read the argument without the mathematics | [What If Matter Is a Motion of Space Itself?](publication/2026-12/POPULAR_SCIENCE_ARTICLE.md) is the working article for a general audience. |
| Check a derivation | [Models, results and limits](publication/2026-12/TECHNICAL_REPORT.md) gives the equations, assumptions, numerical methods and error estimates. |
| Check a claim or its sources | Search the [claims register](publication/2026-12/CLAIMS_REGISTER.md) for an ID such as `B4S-01`. Follow the evidence column to the calculation and the [bibliography](publication/2026-12/REFERENCES.md) to prior work. |
| See what the project can defend | [The December assessment](docs/research/SCIENTIFIC_ADVISOR_ASSESSMENT_2026-12-22.md#three-outcomes-that-call-for-different-responses) compares a failed prediction, an inconclusive test and a result sensitive to its setup. |

The [publication workspace](publication/2026-12/README.md) contains provisional manuscripts. The [21 December evidence review](docs/research/daily-reports/2026-12-21-lab-20261221-1413-a3d7.md) explains which checks covered the claims in full. See the [daily lab records](docs/research/daily-reports/) for follow-up work.

### Technical map

The original phase reports are in Serbian. The codes in parentheses match the older reports and source files. The [translation inventory](docs/en/TRANSLATION_STATUS.md) tracks the English editions.

**Matter and gravity**

- [Localized solutions in a two-field model (A-B)](docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md) · [Reproducing the first simulation](research/track-b/B1-e7-reproduction/REPORT.md) · [Energy and charge as stability indicators](research/track-b/B2_MFLS_BRANCH_CRITERIA.md)
- [Light bending and time delay (C1)](docs/Faza_C1_Efektivna_Metrika_i_Svetlost.md) · [Rotation and frame dragging (C2)](docs/Faza_C2_Rotacija_i_Gravitomagnetizam.md) · [Two gravitational wave polarizations (C3)](docs/Faza_C3_Weinberg_Witten_i_Emergentni_Spin2.md)
- [Long-range attraction between solitons](https://arxiv.org/abs/1010.0030) by Levin and Rubakov and [solitons in the massless model](https://arxiv.org/abs/1805.11929) by Loiko, Perapechka and Shnir give the background for the first study.

**Geometry, quantum correlations and cosmology**

- [Entanglement and the eight observational tests (D-E)](docs/Faza_D_E_Spregnutost_Empirijski_Filter_i_Testovi.md) · [Reconstructing geometry from causal order (E2)](docs/Faza_E2_Kauzalna_Mreza_i_Lorencova_Simetrija.md)
- [Entropy and a fluctuating cosmological constant (F)](docs/Faza_F_Sorkin_Spregnutost_i_Everpresent_Lambda.md) · [Revised cosmology and experimental feasibility (G)](docs/Faza_G_Everpresent_Rev_i_BMV_Izvodljivost.md)
- [Correlations in curved spacetime (I1)](docs/Faza_I1_Zakrivljena_Uzajamna_Informacija_i_Defekti.md) · [What the replay corrected](docs/reviews/002-f1-h1-i1-tqli-replay-erratum.md)
- [Could deterministic rules reproduce quantum statistics?](docs/research/QUANTUM_FOUNDATIONS_OWNER_INPUT.md) records a possible future direction and the constraints from Bell correlations.

**Experiments and feasibility**

- [Can gravity entangle two masses? (E1)](docs/Faza_E1_BMV_Kvantna_Spregnutost_Gravitacije.md) introduces the Bose-Marletto-Vedral proposal. The [interferometer design study (I2)](docs/Faza_I2_BMV_Stern_Gerlach_i_Humpty_Dumpty.md) examines how the paths could be separated and recombined.
- [Vacuum correlations and the GQuEST noise budget (H)](docs/Faza_H_Zakrivljeni_SJ_i_GQuEST.md) explores what an interferometer might detect. These studies assess proposed experiments. We have no experimental detection to report.

### Could space behave like a medium?

If light travels through a medium, could we detect our motion through it? The [Michelson-Morley experiment](https://en.wikipedia.org/wiki/Michelson%E2%80%93Morley_experiment) failed to find the shift expected from a simple stationary [aether](https://en.wikipedia.org/wiki/Luminiferous_aether). We asked what a ruler would measure if the ruler itself were a pattern made from the medium.

In [the ruler and clock study (I0)](docs/Faza_I0_Challenge_Prostor_Kao_Medijum.md), a one-dimensional pattern contracted as relativity predicts. Its equation already had Lorentz symmetry. The deeper difficulty is explaining why different kinds of waves should share a limiting speed.

![The left panel compares a moving field pattern with relativistic predictions. The right panel compares illustrative speed differences with the GW170817 constraint.](figures/fig6_medium_challenge.svg)

*[See the full figure](figures/fig6_medium_challenge.svg). The left panel checks a symmetry built into the equations. Comparing the right panel with the neutron star merger GW170817 requires identifying the model's waves with light and gravitational waves.*

<details>
<summary><strong>Historical parallels, from vortex atoms to the river picture of a black hole</strong></summary>

Kelvin proposed [vortex atoms](https://en.wikipedia.org/wiki/Vortex_theory_of_the_atom). [William Clifford](https://en.wikipedia.org/wiki/William_Kingdon_Clifford) explored the idea that matter could be a variation in spatial curvature. Wheeler later studied [geons](https://en.wikipedia.org/wiki/Geon_%28physics%29), configurations held together by their own gravity.

In Painlevé-Gullstrand coordinates, the geometry around a non-rotating black hole can be pictured as a river flowing inward. Its speed reaches the speed of light at the horizon. Hamilton and Lisle describe this [river model of black holes](https://arxiv.org/abs/gr-qc/0411060). The same spacetime admits descriptions without that flow.

In [analogue gravity](https://en.wikipedia.org/wiki/Analog_models_of_gravity), sound in a moving fluid can behave as if it were travelling through curved spacetime. For our project the question is why different probes would experience the same geometry, and what would govern its evolution.

</details>

### Archives, reviews and benchmarks

- **Serbian archives.** The [original dossier](docs/Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md) preserves the first formulation. The [November synthesis, version 2.5](docs/Hipoteza_dinamickog_prostora_dosije_v2.md) brings the early studies together. The [historical technical index](docs/sr/README.sr.md) includes all eight scientific figures. The [parallel GPT-6 notebooks and prototypes](docs/gpt6/README.md) cover M1-M14.
- **Interactive explorer.** Open [the local research explorer](index.html) in a browser from a downloaded copy of the repository. It includes the historical comparison and the BMV and GQuEST simulators in Serbian. GitHub displays the HTML source.
- **Review trail.** Read [the first independent AI audit](docs/reviews/001-independent-audit-a-i0.md) alongside [the research team's response](docs/reviews/001-antigravity-response-a-i2.md). The [model-assumptions standard](docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md) describes how we label inputs, calculations and empirical evidence.
- **Benchmark questions.** [Can two gravity-like wave modes emerge? (J1)](benchmarks/j1/STAGE0_SPEC_v0.2.md) and [Does mutual information converge as the causal set gets denser? (J2)](benchmarks/j2/STAGE0_SPEC_v0.2.md#1-scientific-question) specify the tests in advance. The [review protocol](docs/reviews/001-cross-model-protocol.md) and [stage handoff](benchmarks/STAGE1_HANDOFF.md) set the boundaries for protected work.

## Reproduce the work

For a first check, use a C++17 compiler, Make and Python 3. From the repository root, run

```bash
make verify         # Check the historical regression assertions
make stage0-verify  # Verify the frozen J2 data and reject a corrupted copy
make replay-check   # Replay the F1, H1 and I1 calculations and run the controls
```

These commands check the historical suite and fixtures. To reproduce a December result, use the commands in its linked report and the [technical report's reproduction notes](publication/2026-12/TECHNICAL_REPORT.md#101-scope-and-method).

**A portability issue remains open.** The [reference replay](docs/reviews/002-f1-h1-i1-tqli-replay-erratum.md) used Apple Clang 21 on macOS arm64. On Linux x86-64 with GCC 14.2, the same suite passed 65 of 82 checks during the README review. The 17 mismatches also occurred on unchanged `main`. Please include the platform, compiler, flags and failing rows when comparing results.

<details>
<summary><strong>More commands and a guide to the repository</strong></summary>

```bash
make all        # Compile the historical diagnostics
make fast       # Run a smaller selection
make test       # Run the complete historical diagnostic suite
make n3-sweep   # Repeat the N3 ensemble calculation
make figures    # Regenerate the scientific SVG figures
```

The [Makefile](Makefile) defines these targets. The [simulation sources](sim/) produce [numerical data](data/) used by the [figure generator](scripts/generate_figures.py) to draw the [scientific figures](figures/).

The [documentation](docs/) contains the early reports, standards and reviews. Later investigations live in [research](research/), frozen tests in [benchmarks](benchmarks/) and working manuscripts in [publication](publication/2026-12/). The [lab directory](lab/) contains the runner and its policies.

</details>

Before proposing a merge, follow the [local verification and research rules](AGENTS.md). All three checks must pass on the exact proposed commit.

---

**The universe does not have to conform to our intuition. The purpose of this investigation is to discover which parts of that intuition, if any, survive the mathematics and the evidence.**
