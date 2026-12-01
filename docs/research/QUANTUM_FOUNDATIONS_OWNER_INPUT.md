# Owner input: deterministic dynamics, measurement and Bell correlations

**Recorded:** 2026-12-01  
**Status:** Candidate research direction; not an established result, new axiom, formal benchmark, or authorization to execute a gated stage.

## 1. Provenance and motivation

The owner supplied a Serbian-language Gemini summary of recurring discussions about apparent quantum randomness, holism, oscillatory dynamics, equilibration, Bell's theorem and superdeterminism. This note preserves the owner's substantive input in English and separates it from Gemini's interpretations and the advisor's scientific qualifications. It is not a verbatim transcript of those conversations.

Owner motivation [U]:

- Matter, instruments and observers might all be configurations of one underlying dynamical physical structure.
- Apparent randomness might reflect incomplete access to a complex, deterministic microscopic evolution rather than fundamental stochasticity.
- An experiment is physically embedded in the universe; an observer is not an ontologically external entity.
- Oscillations, interactions and possible equilibration might generate effective statistical behavior.

Candidate interpretation [P]: a deterministic, contextual, potentially measurement-dependent microscopic model could be investigated as one route toward emergent quantum mechanics. Superdeterminism is a candidate, not an established consequence of the owner's ontology. No priority or novelty claim is made for superdeterminism itself.

The four historical working postulates remain unchanged. This note does not prescribe a continuum, lattice, background dimension, preferred reference frame, external time, deterministic evolution law, or particular equilibrium measure. It does not assume that consciousness has a special role in measurement. See the [neutrality standard](../standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md).

## 2. Bell's theorem: the constraint to satisfy

Let $x,y$ denote measurement settings, $A,B$ outcomes, and $\lambda$ a specification of underlying variables relevant to the Bell experiment. Bell-local factorizability is

$$
P(A,B|x,y,\lambda)=P(A|x,\lambda)P(B|y,\lambda).
$$

Measurement independence is

$$
\rho(\lambda|x,y)=\rho(\lambda).
$$

Together with the usual probabilistic framework and well-defined outcomes, these imply the CHSH bound $|S|\le 2$. Here $S=E_{00}+E_{01}+E_{10}-E_{11}$ and $E_{xy}=\mathbb E[AB|x,y]$ for outcomes $\pm1$. In a deterministic model, for each underlying state, $A_0(B_0+B_1)+A_1(B_0-B_1)$ equals either $+2$ or $-2$; averaging with one common underlying distribution preserves the bound. The bound also holds for stochastic factorizable models.

For uniform settings in the CHSH game, the classical bound is $3/4$ and the quantum optimum is $(2+\sqrt{2})/4\approx0.853553$. These are winning probabilities under a specified game rule, not unconditional fractions of agreeing measurements or universal observed experimental values. The Hensen et al. 2015 Bell test reported $S=2.42\pm0.20$ in 245 trials. Other experiments provide additional evidence; actual significance depends on experimental protocol and statistical analysis.

Bell violations rule out the joint assumptions, not determinism in isolation. Bell's theorem does not prove superdeterminism, fundamental randomness, or the impossibility of subsystem descriptions. Bell-local causality is stronger than operational no-signalling. Deterministic nonlocal approaches (e.g. de Broglie-Bohm), measurement-dependent approaches, retrocausal proposals and interpretations that reconsider unique outcomes make different assumptions. They should be distinguished, not collapsed into a single loophole.

## 3. What the owner's idea does and does not imply

A common substrate and deterministic evolution do not imply measurement dependence. Two subsystems governed by the same deterministic dynamics can nevertheless have independent distributions under a suitable ensemble. Shared causal history is not itself a proof of the specific correlations required to violate Bell inequalities.

A candidate forward-causal superdeterministic model would retain local response laws but derive

$$
P(A,B|x,y)=\int d\lambda\,\rho(\lambda|x,y)
P(A|x,\lambda)P(B|y,\lambda)
$$

with nontrivial setting dependence. The settings, detector and source should be represented as physical subsystems of the underlying model. Merely selecting a conditional distribution that encodes the desired outcomes is a fit, not a dynamical explanation. For example, setting $\lambda=(a,b)$ and taking its conditional law to be the target joint distribution reproduces any desired statistics using local readout functions; it supplies no independent physics.

Determinism and equilibration are distinct. Hamiltonian phase-space volume preservation prevents generic fine-grained dissipative relaxation to a lower-dimensional attractor in a closed regular Hamiltonian system. Effective equilibration through coarse-graining, phase mixing or other specified processes may be possible, but must be demonstrated in the relevant model. Chaos alone does not derive the Born rule or Bell correlations.

No claim is made that all local measurements are meaningless, that statistical independence never occurs, or that all existing experimental constraints can be disregarded.

## 4. Suggested research questions (scoping, not execution authorization)

1. **Assumption audit and literature:** compare the owner's proposal with Bell-local stochastic and deterministic models, de Broglie-Bohm theory, contextual models, measurement-dependent models, retrocausality, and cellular automaton interpretations. Identify which premises are imposed, inherited or derived. Locate existing results before proposing novelty.
2. **Control:** explain why a local deterministic field or oscillator model with measurement-independent preparation and settings cannot exceed the CHSH bound. Treat this as a known theorem/control, not a new discovery.
3. **Mechanism:** could an explicitly specified common-substrate evolution and independently justified ensemble generate measurement dependence without fitting the target quantum probabilities or choosing new initial conditions for every detector setting?
4. **Operational constraints:** reproduce the full joint probabilities for the spin-singlet state, not merely one CHSH value. For unit measurement axes $\mathbf a,\mathbf b$, quantum predictions are $P(A,B|\mathbf a,\mathbf b)=(1-AB\,\mathbf a\cdot\mathbf b)/4$ with unbiased marginals. Check no-signalling, rotations, changed setting-generation procedures, and robustness to perturbations of preparation, detector and ensemble. Quantify the measurement dependence, e.g. the maximum total variation distance between conditional underlying distributions.
5. **Beyond Bell:** derive or delimit the Born rule $P(i)=|\langle i|\psi\rangle|^2$ for projective measurements of a pure state, interference, contextuality, sequential measurements, and the effective quantum dynamics. A Bell construction alone is not quantum mechanics.
6. **Falsifiability and compatibility:** specify independently motivated restrictions on the dynamics and ensemble. Establish how they could be tested or excluded; where possible identify distinct predictions not used in the fit. Check compatibility with emergent relativistic causal structure and the matter/gravity program. Do not assume a fundamental spacetime to claim its emergence.

For each potential model record its state space, evolution law, ensemble, measurement map, locality notion, effective geometry/time, symmetries, setting-dependence mechanism, and what is imposed versus derived. Test whether observed no-signalling is structurally protected or depends on delicate parameter/ensemble choices. Arbitrary unconstrained measurement dependence can make a model empirically empty.

## 5. Starting literature (not a comprehensive novelty assessment)

- J. S. Bell, *On the Einstein Podolsky Rosen paradox*, Physics 1, 195-200 (1964), [DOI](https://doi.org/10.1103/PhysicsPhysiqueFizika.1.195).
- J. F. Clauser et al., *Proposed experiment to test local hidden-variable theories*, Physical Review Letters 23, 880 (1969), [DOI](https://doi.org/10.1103/PhysRevLett.23.880).
- [Bell's Theorem, Stanford Encyclopedia of Philosophy](https://plato.stanford.edu/entries/bell-theorem/), assumptions and alternatives.
- B. Hensen et al., *Loophole-free Bell inequality violation using electron spins separated by 1.3 kilometres*, Nature 526, 682-686 (2015), [DOI](https://doi.org/10.1038/nature15759).
- G. 't Hooft, *The Cellular Automaton Interpretation of Quantum Mechanics*, [arXiv:1405.1548](https://arxiv.org/abs/1405.1548). A deterministic interpretation proposal, not an established derivation of all physics.
- S. Hossenfelder and T. Palmer, *Rethinking Superdeterminism*, Frontiers in Physics 8, 139 (2020), [DOI](https://doi.org/10.3389/fphy.2020.00139). A defense of measurement-dependent approaches, not proof that nature adopts them.
- M. J. W. Hall, *Local deterministic model of singlet state correlations based on relaxing measurement independence*, Physical Review Letters 105, 250404 (2010), [DOI](https://doi.org/10.1103/PhysRevLett.105.250404); consult the subsequent erratum as well. Existing constructions establish why a fitted Bell correlation is not sufficient for novelty.
- C. J. Wood and R. W. Spekkens, *The lesson of causal discovery algorithms for quantum correlations: causal explanations of Bell-inequality violations require fine-tuning*, New Journal of Physics 17, 033002 (2015), [DOI](https://doi.org/10.1088/1367-2630/17/3/033002). A qualified challenge in the causal-model framework they analyze, not a blanket impossibility theorem for every future microscopic theory.

The advisor checked the Bell assumptions, CHSH game distinction, Hensen experimental result and the listed superdeterminism and causal-model literature at introductory/abstract level. This is not a full-text literature review or a verification of every model in those works.

## 6. Integration and governance

Preserve this document as dated owner input and a prospective research direction. The existing scientific gates, frozen specifications, historical documents and protected submissions remain unchanged. Do not infer permission to launch a new formal benchmark, reopen protected work, or replace established quantum mechanics in existing model definitions. A coordinator may propose a bounded literature/assumption audit using disclosed sources under the existing authorized scope, or request a separate owner decision if necessary.

Publication-safe formulation: *We are interested in whether quantum measurement statistics, including apparent randomness, could arise from the same underlying dynamics as matter and spacetime. Bell's theorem sharply constrains such a proposal. Deterministic, measurement-dependent models are one possible avenue, but no such mechanism has yet been established by this project.*

The goal is not to defeat Bell's theorem. It is to construct a physical model that satisfies its constraints and explains, rather than merely encodes, the observed correlations.
