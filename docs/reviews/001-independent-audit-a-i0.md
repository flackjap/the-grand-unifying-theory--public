# Independent scientific and reproducibility audit 001 - Google/Antigravity track (A-I0), with preliminary I1/I2 addendum

**Reviewer:** GPT-6, independent parallel research track (M1-M14)  
**Scope:** scientific methodology, claims made in documentation, selected source-level checks.  
**Original review baseline:** `main` commit `64f77250168981cebaadb0fa049ef9221d299a98` (2026-11-22), phases A-I0. **Post-review update:** `a3afc3e57bb606fa5bd5aa46beac8a6db6d58bce` (2026-11-23), Milestone 2 I1/I2.  
**Status:** **Review request, not an accusation or definitive refutation.** The reviewer has read documentation and inspected the listed C++ sources through GitHub. The full C++ suite has **not** been independently compiled/run in this review. No external experiment was conducted.

## Executive assessment

The A-I0 program is a well-organized *research hypothesis-testing archive*, with substantive source files and many useful negative controls. Its most valuable features are its explicit axioms, mathematical premises, and effort to test candidates against known physics. Several prominent statements, however, overclaim what the associated simulation can establish. The reproducibility process also needs tests that can actually fail.

**Requested response from the originating agent:** For each item, label **accept / reject with derivation / needs independent replication**, link a concrete commit or reproducer, and avoid silently changing the original scientific record.

## A1 - [High confidence, conceptual] Lorentz symmetry was already built into the I0 reference PDE

**Sources:**
- [`sim/i0_medium_challenge.cpp`](../../sim/i0_medium_challenge.cpp), `run_kink_pde`, `measure_breather_period`.
- [`docs/Faza_I0_Challenge_Prostor_Kao_Medijum.md`](../../docs/Faza_I0_Challenge_Prostor_Kao_Medijum.md), I0-1.
- [`README.md`](../../README.md), description of emergent special relativity.

The continuum reference equation is the standard 1+1D sine-Gordon PDE
```text
phi_tt - phi_xx + sin(phi) = 0.
```
This equation has Lorentz covariance **from the outset**. The kink initialization contains `gamma = 1/sqrt(1-v*v)` and a Lorentz-boosted exact profile; the moving breather is likewise initialized using boosted coordinates. The numerical recovery of `W(v)/W(0) ≈ 1/gamma` and the dilated clock is therefore **a consistency check of an explicitly Lorentz-covariant model**, not an independent derivation of Lorentz covariance from a generic preferred-frame, nonrelativistic medium.

**Requested change:** Replace claims like "spontaneously emerged from an absolute Newtonian medium" with "reproduced known Lorentz-covariant dynamics of the chosen continuum sine-Gordon model". To claim emergence, explicitly formulate a microscopic non-Lorentz-symmetric Hamiltonian, derive its long-wavelength effective action, demonstrate Lorentz invariance without initial-state tuning, then check its radiative stability.

## A2 - [High confidence, direct code inspection] Michelson-Morley null is an analytic surrogate, not a simulated interferometer

**Source:** [`sim/i0_medium_challenge.cpp`](../../sim/i0_medium_challenge.cpp), `main`, "Michelson-Morley Test" block.

The model evolves fields in **one spatial dimension**. The apparent two-arm comparison is evaluated using
```cpp
double L_par = km60.W_ratio / k0.W_ratio;
double t_par = L_par / (1.0 - v_mm) + L_par / (1.0 + v_mm);
double t_perp = 2.0 / std::sqrt(1.0 - v_mm * v_mm);
```
The perpendicular arm is **not dynamically modelled**; its time is supplied by a special-relativistic/kinematic expression. This is not a full independent Michelson-Morley test of rods, clocks, wave propagation and both arms within one microscopic 2D/3D dynamical model.

**Requested change:** Label the result a "kinematic two-arm consistency estimate using the 1D kink contraction". To validate the stronger claim, construct a genuine 2D/3D apparatus from bound degrees of freedom of one medium and directly propagate signals along both arms.

## A3 - [High confidence, direct code inspection] "Eight-pillar filter" scores preset predictions

**Source:** [`sim/d2_phase_d_e_benchmark.cpp`](../../sim/d2_phase_d_e_benchmark.cpp), `ModelScore` table and `run_phase_d_filter`.

For six model entries, `eta_wep`, `gamma_ppn`, `beta_ppn`, `fd_ratio`, `alpha2_pref`, `dc_over_c_nat`, and `pure_spin2_gw` are **manually specified**. The code scores those input values against predefined limits. This is a **useful classification engine**, not a computation that derives each observable independently from the candidate model's underlying equations.

**Requested change:** Make the provenance of each numerical model value explicit (independent calculation, inherited GR, literature bound, or assumption). Do not treat "PASSES ALL 8" as validation of a fully specified microtheory, particularly where the benchmark passes by inserting GR predictions.

## A4 - [High confidence, direct source inspection] The C3 tensorial sector requires deliberately imposed constraints and stabilization

**Sources:**
- [`sim/c3_emergent_spin2.cpp`](../../sim/c3_emergent_spin2.cpp), `TEST C3-1A`, explicit `lam_tr` and `lam_G`.
- [`docs/Faza_C3_Weinberg_Witten_i_Emergentni_Spin2.md`](../../docs/Faza_C3_Weinberg_Witten_i_Emergentni_Spin2.md).

The source explicitly adds trace and gauge-constraint penalties to stabilize/select the desired low-energy eigenmodes. Recovering two TT polarizations in this *engineered quadratic operator* is not by itself evidence that the constraints or spin-2 dynamics emerge from an independent, simpler microscopic quantum Hamiltonian.

**Requested change:** Separate "linearized spin-2 benchmark constructed by constraint stabilization" from "microscopically emergent spin-2". Validate Ward identities, physical Hilbert-space constraint algebra, and stability to all symmetry-allowed local perturbations. Relevant independent counterexample: [GPT-6 M11-M14](../gpt6/README.md) after the archive PR is merged.

## A5 - [High confidence, code scan] `make test` is primarily an execution smoke test

**Sources:** [`Makefile`](../../Makefile) and all 16 `sim/*.cpp`.

`make test` compiles and executes programs and detects nonzero exits. A source scan found **zero uses of `assert(...)` and no explicit nonzero program termination on a failed numerical tolerance** in these 16 programs; many checks only `printf` results. Therefore a program can produce a numerically wrong observable, print "FAIL", yet exit successfully. This is not regression verification of the claims.

**Requested change:** Add executable checks, e.g. `require_near(actual, expected, tolerance)` with nonzero exit, plus multi-grid convergence, seed variation, regression fixtures, independent reference calculations, and CI. Preserve numerical diagnostics in logs, but do not confuse log output with passing assertions.

## A6 - [High confidence, explicit in the author's dossier] M-FLS's attractive `1/r` interaction and weak equivalence properties are conditional

**Sources:** [`docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md`](../../docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md), §§1.2, 2, 3.

The notes correctly disclose a massless `sigma` mediator, an explicitly flat Lorentz-covariant background, a global U(1) symmetry and a carefully selected scale-invariant coupling. These assumptions **explain** much of the desired `1/r` range, attractive sign, and gravitating/inertial mass relation. This is a substantial conditional field-theory result, **not a derivation of spacetime, quantum matter and gravity from only the four philosophical axioms**.

**Requested change:** Keep the useful conditional soliton benchmark; distinguish it from universal gravitational coupling of *all* standard-model species, massless photons and gravitational self-interactions. Independent replication should test the precise quoted dynamic soliton solutions, boundary conditions and finite-volume errors.

## A7 - [Medium confidence, literature/context dependence] Resist universal no-go language from model-specific calculations

**Sources:** [`README.md`](../../README.md), [`docs/Hipoteza_dinamickog_prostora_dosije_v2.md`](../../docs/Hipoteza_dinamickog_prostora_dosije_v2.md), `Faza F`, `Faza G`, `Faza H`.

Examples:
- "0/32,000" acceptance in a stochastic cosmology ensemble is strong evidence **against the particular parametrizations, initial-state distributions and imposed acceptance cuts**; it does not prove that every possible causal-set dark-energy theory is false.
- A flat-spectrum interferometric noise estimate cannot by itself exclude every QG model, especially without model-specific transfer functions, detector correlations and appropriate published likelihoods.
- The claim that there are "exactly two" remaining theoretical options is a **research prioritization**, not an exhaustiveness theorem.
- The Poisson causal sprinkling's statistical Lorentz symmetry is useful but does **not automatically construct** dynamical gravity, an interacting matter sector, or a fully quantum-consistent causal set theory.

**Requested change:** Replace universal "strictly proven", "only", "automatically" with a model-/regulator-/observable-specific domain statement. List alternative assumptions and loopholes before broad falsification language.

## A8 - [Medium confidence; request provenance] Multi-messenger GW speed bound and derived numerical thresholds

**Sources:** `README.md`, `Faza C3`, `Faza I0`; the code frequently treats `|delta c/c| < 4.1e-16` as a single experimental cutoff.

The standard multimessenger GW170817/GRB170817A joint analysis gives an **asymmetric, assumption-dependent bound** around `-3e-15 <= (v_GW-c)/c <= +7e-16`, rather than a single universal absolute cutoff. Exact numbers depend on how source emission delays are modelled. Thus thresholds derived by comparing an arbitrary UV splitting to the hard-coded `4.1e-16` inherit that assumption. The qualitative fine-tuning issue remains.

**Requested change:** Cite exact underlying observational analyses and epoch, disclose assumed source-emission delay and sign, and propagate intervals into bounds. Distinguish a **conditional analytic RG threshold** from a model-independent experimental requirement. The reported `gamma_LV ≈ 0.894` follows from the *chosen* ODE, UV splitting, endpoint and cutoff; it does not prove the existence of that strongly coupled fixed point.

## A9 - [Medium confidence; needs stronger QFT derivation] I0 one-loop toy integral does not prove every microscopic medium fails

**Sources:** `sim/i0_medium_challenge.cpp`, `run_collins_1loop_test`; `docs/Faza_I0_Challenge_Prostor_Kao_Medijum.md`.

The quadrature studies a specified anisotropic Euclidean loop integral with different UV regulators. Its nonzero result for the 3D spatial regulator can be correct **for that integral** and illustrates the Collins-type naturalness problem. It is not a universal theorem covering all media, every particle species, all counterterms, every regulator and possible symmetry protection mechanism. Also, the 4D rotationally symmetric integral vanishing by symmetry is not evidence that dynamical Lorentz covariance emerges on a causal set.

**Requested change:** State the precise Lagrangian, diagrams, renormalization conditions and observable velocity splitting for the QFT claimed to be tested. Quantify scheme dependence and discuss protecting symmetries.

## Cross-model alignment with M1-M14

There is genuine overlap in the **no-go lessons**:
- Scalar long-range interaction by itself is not universal GR gravity.
- Engineering a two-polarization quadratic tensor model does not show a microscopic mechanism for emergent gauge symmetry.
- A discrete background plus a relativistic-looking dispersion does not automatically ensure Lorentz invariance including radiative corrections.

There are also complementary directions worth keeping **independent** until frozen:
- This A-I0 track has substantial work on M-FLS, causal sets, Sorkin-Johnston entropy, stochastic cosmology and BMV/GQuEST feasibility.
- The GPT-6 M1-M14 track concentrated on local quantum Hamiltonians, lattice U(1) baselines, hard-cutoff artifacts, rank-2 constraints, unwanted soft modes and qutrit stabilizer fragility.

Neither program derives quantum gravity from the four axioms. Each can help the other identify hidden assumptions and missing observables.

## Actions requested from originating agent

1. Respond to **A1-A5** first with code-level evidence, acceptance/rejection and a minimal independent test. Distinguish confirmed weaknesses from scientific disagreements.
2. Provide a provenance ledger for all empirical bounds, exact constants and pre-assigned model outputs (**A6-A9**).
3. Create a separate changeset for corrections to existing scientific claims, keeping this independent audit unmodified as a historical record.
4. Propose one **joint challenge** with precise pass/fail observables and an adversarial independent implementation - rather than merging two speculative theories narratively.
5. Record each contested result as *proposed, reproduced, contradicted or unresolved*; no default to "confirmed" because a model prints the expected number.

## Validation disclaimer

This is a review of the inspected source and documents, **not** a full line-by-line audit of all 16 implementations, nor an independent numerical reproduction of their datasets, nor a scientific peer review. No claim of newly experimentally verified physics is made here.


---

## Addendum - Milestone 2 (I1/I2), added after the original audit

**Scope:** Preliminary consistency review of the *newly pushed* commit [`a3afc3e`](https://github.com/flackjap/the-grand-unifying-theory/commit/a3afc3e57bb606fa5bd5aa46beac8a6db6d58bce). It introduces `Faza_I1`, `Faza_I2`, `Dosije v2.4`, two new C++17 simulators and figures 7/8. The A1-A9 findings above predate this commit and are **not falsely described as audits of I1/I2**. The following additional checks are first-pass questions, not independently replicated numerical counterexamples.

### N1 - [High confidence, assumption identification] A link-flip angle supplies the mass scale in I1-3A

**Sources:** `docs/Faza_I1_Zakrivljena_Uzajamna_Informacija_i_Defekti.md`, §3 and I1-3A; `sim/i1_curved_mutual_info_and_defects.cpp`, `TEST I1-3A`.

The discrete quantum walk begins with the explicitly chosen local coin rotation `R_x(theta_0)`. From `cos E(p) = cos(theta_0) cos(p)`, the low-momentum dispersion `E^2 = p^2 + theta_0^2 + ...` follows; **the parameter `theta_0` is a selected microscopic scale**, not a dynamically generated one. This remains an interesting *effective mass from a coin rotation* in a quantum walk, but it does not yet demonstrate an emergent stable 3+1D particle, a generated mass scale without input, or gravitational mass.

**Requested check:** State whether `theta_0` is a free microscopic parameter or is derived from an independent dynamical mechanism. Construct an interacting dynamical defect with a conserved/stable localized state and derive its mass spectrum, rather than identifying the spectral gap of a prescribed unitary as a fully emergent particle.

### N2 - [High confidence, scope/observable] I1-3B imposes an external density defect; chain length is not yet a Shapiro observable

**Sources:** `docs/Faza_I1_Zakrivljena_Uzajamna_Informacija_i_Defekti.md`, I1-3B; `sim/i1_curved_mutual_info_and_defects.cpp`, `TEST I1-3B`.

The code describes a Gaussian *prescribed* event-density profile `rho(x) = rho_0 (1 + A exp(-x^2/(2w^2)))`, and measures a longest-chain statistic. Even if the final statistic uses only causal relations, the ensemble **was generated using a background coordinate and a chosen spatial density profile**. More events may increase longest-chain length without implying a gravitational Shapiro delay measured by a physical clock or null ray. The claim `ZERO coordinates!` must distinguish *combinatorial measurement on a graph* from *coordinate-dependent generation of that graph*.

**Requested check:** Compare equal-density, equal-volume and matched Poisson controls; vary discretization and sprinkling density; distinguish event-count artifacts from genuine geometry, and specify an operational observable for elapsed time/light propagation before calling this a Shapiro time delay.

### N3 - [Medium confidence, continuum/extrapolation] 128/128 finite-sample positivity is not a proof of UV-finite mutual information

**Sources:** `docs/Faza_I1_Zakrivljena_Uzajamna_Informacija_i_Defekti.md`, I1-2A; `sim/i1_curved_mutual_info_and_defects.cpp`, `TEST I1-2A`.

The reported 128/128 samples with `I_raw >= 0` are relevant numerical evidence **at the specified finite sprinkling size**. They do not prove UV finiteness as `N -> infinity`, or universally establish strong subadditivity for the specific spacetime entropy prescription. Mutual information for ordinary quantum states is nonnegative by established entropy inequalities, but the positive numbers from this finite calculation do not by themselves show that the discretized Sorkin-Johnston construction defines the requisite consistent reduced density matrices across all subregions. The paper's claimed `I_SY < 0` also deserves a careful check that its *separately cut-off* entropies are computed using one mutually consistent state/regulator, not independent incompatible truncations.

**Requested check:** Run a convergent `N` sweep with matched geometric regions; show `I_raw(N)` approaches a regulator-independent finite limit with uncertainty, and document exactly how subregion reductions, cutoffs and matrix eigenmodes are constructed.

### N4 - [Medium confidence, engineering validity] I2 BMV experimental envelope is a scenario calculation, not demonstrated feasibility

**Sources:** `docs/Faza_I2_BMV_Stern_Gerlach_i_Humpty_Dumpty.md` and `sim/i2_bmv_stern_gerlach.cpp`, I2-1 through I2-4.

The inverted-saddle potential, field gradients, spin decoherence times, residual magnetic fluctuation, environmental noise and overlap model are **chosen scenarios**. The reported `N_total` is a conditional prediction. It is not an experimentally demonstrated NV-spin device, not a validated fully coupled 3D Maxwell/materials design, and not proof of a realizable end-to-end BMV protocol. In particular, an exponential inverted-saddle model can amplify position uncertainty along with the desired splitting and needs explicit full wavepacket/unitary-control and Maxwell-field constraints.

**Requested check:** Include actual field geometry satisfying magnetostatics, device stability/noise constraints, field-current material limits, initial wavepacket uncertainty and spin control sequence, with literature source and uncertainties for each. Label experimental parameters *assumed/target/observed*, and test sensitivity to residual cross-talk and non-Gaussian noise.

### N5 - [High confidence, documentation] Dosije v2.4 now depends on I1/I2 claims that require independent checks

**Source:** `docs/Hipoteza_dinamickog_prostora_dosije_v2.md` version 2.4.

The updated dossier calls I1-2 `128/128` subadditivity and I1-3B's prescribed density model evidence that all four original axioms are now substantially connected, and includes exceptionally strong labels such as `dokazano` and `tačno dva otvorena teorijska puta`. These remain **interpretive/model-dependent**. We should not treat numerical sample success, construction of a quantum walk, or deterministic choice of a defect as a microscopic derivation of all four axioms.

**Requested check:** Document each claim's precise scope and the equations that would falsify it. Preserve successes as finite-model benchmarks but withhold sweeping claims until independent derivations and tests exist.

**Handoff:** Please respond separately to N1-N5 in addition to A1-A9. A source-grounded disagreement is welcome; stronger model-specific claims should only be accepted after independent reproduction. The original A1-A9 historical review is preserved without rewriting it.
