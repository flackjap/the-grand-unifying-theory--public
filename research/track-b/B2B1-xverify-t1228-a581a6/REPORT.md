# Independent radial and archival check

**MODEL_ASSUMPTION — provenance.** Treat the hashed inputs as authentic. The task disclosed expected discrepancies and Codex's earlier B2 r3 reading, which was a review without recomputation. This check is independent in implementation only. H denotes docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md, B denotes research/track-b/B2_MFLS_BRANCH_CRITERIA.md and A denotes publication/2026-12/POPULAR_SCIENCE_ARTICLE.md. The matching claims register supplies the sentence premises.

**NUMERICAL_OBSERVATION — command R for every numerical row and verdict below.** From the repository root with LAB_SCRATCH set, run

    CXX=/Library/Developer/CommandLineTools/usr/bin/clang++ PYTHON=/opt/homebrew/bin/python3 sh sim/lab/b2b1_xverify-t1228-a581a6/reproduce.sh

**DERIVATION — audit procedure.** R checks the substantive seal, regenerates the numerical evidence in data/lab/b2b1_xverify-t1228-a581a6 and compares hashes. Apply PREREG.md to those tables and the specified text passages for the two manually authored verdict CSVs. The initial failed heredoc and superseded empty hash are disclosed in the dated preregistration. No data or code preceded the substantive seal. No verdict was revised.

### Model assumptions register — radial M-FLS and archived perturbation

|Layer (MODEL_ASSUMPTION unless qualified)|Content|Role|Source|
|---|---|---|---|
|Physical ontology|Continuous real massless scalar and complex charged field|IMPOSED|H 51–55|
|Mathematical model|Flat classical scalar dynamics with interaction $\sigma^2|\psi|^2$, no bare mass, radial stationary ansatz for B2|IMPOSED|H 125–131, B §2|
|Discretization|Uniform radial Numerov stencil, Simpson quadrature. B1 uses archived samples only|COMPUTATIONAL|radial.cpp, tabulate.py|
|Regulator|Finite outer radius with analytic exterior. B1 core observable restricted to $r<20$|COMPUTATIONAL|R, H 212|
|Boundary conditions|Regular origin, localized matter, unit vacuum. Finite matching below|IMPOSED + COMPUTATIONAL|H 125, R|
|Other numerical choices|Deterministic double, block Newton, no seeds. Separate initial normalization for each archived series|COMPUTATIONAL|R|
|Excitation ladder|X0 stationary spherical for B2. X1 numerical at listed points (NUMERICAL_OBSERVATION R). X2 unknown. X3 energetic and slope criteria only in B2, B1 one radial +5% amplitude test through 160. X4 and X5 unknown|IMPOSED / DERIVED / UNKNOWN|H 212, B §8, R|
|Geometric facets|3+1, Euclidean spatial topology and local neighbourhoods, coordinates, flat metric, background distances and Lorentz cones supplied. Effective metric, operational distances, curvature response and clock behaviour untested|IMPOSED / UNKNOWN|H 51, B §2|
|Result type|Conditional numerical existence and archival diagnostics|DERIVED|R|
|Scope (N3)|Only sampled nodeless stationary spherical profiles of this model in double precision and the specified B1 samples. No general stability, formation, microscopic geometry or foundational conclusion|DERIVED|R and premises above|

### Equations and controls

**DERIVATION — H 51–55, 120, 125–131 and B §2.** Use $r=k_0r_{\rm phys},\,t=k_0c_st_{\rm phys},\,w=\omega_{\rm phys}/(k_0c_s)$ and energy and charge units $K_\sigma/k_0$ and $K_\sigma/(k_0^2c_s)$. For $\psi=f e^{-iwt}$ the time derivative contributes $-w^2$ to the wave equation. Varying the interaction in $\psi^*$ and $\sigma$ gives $\sigma^2\psi$ and $2f^2\sigma$. Thus for $z=(rf,r\sigma)$, using $(ra)''=r\Delta a$ radially,
$$z''=F(z,r)=((\sigma^2-w^2)z_1,2f^2 z_2).$$
The phase density in H 120 gives negative charge under this ansatz. Follow B's opposite sign, $Q=-2\int{\rm Im}(\psi^*\dot\psi)=2w\int f^2$. With volume element $4\pi r^2dr$, the kinetic plus potential energy is $E=T+G+S+V$ for $T=w^2\int f^2$, $G=\int f'^2$, $S=\int\sigma'^2/2$, $V=\int\sigma^2 f^2$.

**DERIVATION — smooth finite energy profiles with $\sigma=1-C/r+o(1/r)$ and corresponding flux.** Pair the two equations with their fields and integrate by parts to get $T=G+V$ and $4\pi C=2S+2V$. Stationarity of $G+S+V-T$ under spatial dilation gives $G+S+3(V-T)=0$, hence $S=2G$ and $E=4\pi C$. The diagnostics subtract one from each ratio.

**MODEL_ASSUMPTION — numerical procedure R.** Set $z(0)=0$, $z_1(R)=0$, last backward slope of $z_2$ equal to one, $C=R-z_2(R)$, exterior contribution $2\pi C^2/R$ to S. Choose the next even mesh count covering $\pi/(w k)+b/k$, $k=\sqrt{1-w^2}$. Set the second difference of z equal to $h^2(F_-+10F+F_+)/12$. Solve the linearized block system directly for the next iterate, stopping below $10^{-10}$ maximum summed field update within 40 iterations. Require positive interior fields and centers and both absolute defects below $10^{-5}$. Use fourth-order centered gradients with odd origin extension and linear scalar exterior, and extrapolate central fields from the first two radii by cancelling the quadratic term. Trial profiles use a truncated sinc with scalar initialization by linear radial recurrence at low w and a squared hyperbolic secant with algebraic scalar tail at high w. Initial trials with a piecewise linear scalar seed failed including vacuum convergence. Only initialization changed to address it.

**MODEL_ASSUMPTION — uncertainty.** For each observable use $|X_{.04,48}-X_{.02,48}|+|X_{.02,64}-X_{.02,48}|+10^{-10}|X_{.02,48}|$ with subscripts $(h,b)$. This empirical sensitivity estimate omits unknown historical frequency rounding and shared systematic errors. Compare at fixed printed frequencies. An inside label means even adding estimated error stays within the half-unit. No excess is confirmed there.

**NUMERICAL_OBSERVATION — R, source_rows.csv.** Signed virial defects and absolute error estimates for the principal observables follow. Both central-field errors and all values are in the CSV.

|w|$4\pi C/E-1$|$S/(2G)-1$|err Q|err E|err E/Q|
|---|---:|---:|---:|---:|---:|
|.21853|-3.21e-11|-1.03e-11|5.46e-8|3.25e-8|1.07e-10|
|.37612|3.96e-11|1.12e-10|2.24e-8|4.33e-8|4.79e-10|
|.47403|1.50e-10|2.16e-10|1.17e-8|5.08e-8|8.36e-10|
|.66397|-1.37e-10|2.21e-10|2.15e-8|4.49e-8|1.01e-9|
|.82982|6.67e-11|2.41e-10|1.24e-8|1.61e-8|4.12e-10|
|.94858|-9.51e-9|-1.25e-9|1.31e-8|1.25e-8|1.36e-10|

### Claim decisions

**NUMERICAL_OBSERVATION — B2-01 CONFIRMED-WITH-QUALIFICATION (R, source_rows.csv, H 204–209).** All six Q, E and ratio triples agree with B2 within $7\times10^{-7}$ relative and print within 0.5%. Maximum relative to print is 0.0004005812 at the last Q. Using archived 7.49300 against 7.49 yields 0.000400534, consistent with B's displayed 0.0004005 at its input precision. Exactly three excesses in those columns survive subtraction of error. First Q and E differ by 0.0160280 and 0.0060583 against 0.005. Last ratio differs by 0.00005099135 against 0.00005. These flags account only for solver sensitivity at fixed printed frequency.

### Post-hoc qualification to B2-01, 2026-12-28

**DERIVATION — historical precision.** sim/e7_radial.cpp 110–113, 266 and 449 give the frequency as an output $1/\sigma_\infty$ printed to five decimals. Assuming nearest rounding leaves a half-width of $5\times10^{-6}$. The sealed comparison conditions on the printed centre of that interval.

**NUMERICAL_OBSERVATION — R, rounding.csv and original.txt 9, 16, 18.** For each affected row R tests offsets from −4.5 to +4.5 in steps of 0.5 millionths. At .2185265, .829824 and .948576 respectively, all five observables simultaneously round to the archived values even at both ends of each estimated solver error interval. Decimal half-up rounding of those archived values gives H 204, 208 and 209. The first witness gives Q = 324.374968 and E = 121.366345 to six decimals. The additional .2185325 trial failed convergence at h = .04, b = 48. The first sensitivity run stopped there. The revised table retains failed trials with all_valid=False and excludes them from joint matches. Production validity checks are unchanged.

**DERIVATION — scope of explanation.** Thus none of the five flags distinguishes numerical bias from rounding under this two-stage convention. In particular 0.982049 at the printed frequency gives 0.98205 in the archive and then 0.9821 under decimal half-up rounding, whereas direct rounding gives 0.9820. The witnesses establish compatibility only. They neither recover the original unrounded frequencies nor establish how the table was edited. No RK4 error is needed to explain these flags.

**NUMERICAL_OBSERVATION — auxiliary five-field test NOT-CONFIRMED (R).** First $\sigma(0)=0.002185548$ differs from 0.0022 by 0.657%, inside the rounding interval but outside the preregistered relative tolerance. The half-unit 0.00005 is 2.27% of 0.0022, so printed precision cannot guarantee 0.5% agreement even for correctly rounded values. All other central fields pass that relative test. Including them adds two half-unit excesses in $\sigma(0)$ at .82982 and .94858. The count of three requires the B2-01 column restriction.

**NUMERICAL_OBSERVATION — B2-12 CONFIRMED (R, local_slopes.csv).** The five negative centered slopes agree with B2 and under step halving within 1%. The maximum $100|D_{\rm print}/D_{.0001}-1|$ is 53.1582% at .37612. **DERIVATION — sim/e7_radial.cpp 474–477 and original.txt 9–18.** The numerator and denominator subtract member $i-1$ from $i$ in the ten-row sequence. For instance .37612 follows .28841. The rounded family yields compatible secants allowing ±.001 in charge differences and ±.00001 in frequency differences plus .05 in printed slope.

**NUMERICAL_OBSERVATION — B2-13 CONFIRMED-WITH-QUALIFICATION (R, lowfreq.csv and controls.log).** Valid independent samples at .036, .05, .10, .15 and .20 contradict a lower cutoff near .22 for this solution class. The 31 valid lowp frequencies increase in file order from .002636893336 and the subnormal archive reaches .002536446485. These extrema are archive checks only. **OPEN_QUESTION —** Continuous connectivity across gaps and the zero-frequency limit remain unresolved.

**NUMERICAL_OBSERVATION — B2-18 CONFIRMED as a scope statement (R, controls.log).** Filtering the five B §8 datasets gives 145 + 600 + 31 + 18 + 86 valid rows including repeated settings. All have computed $E/Q<1$ and negative local slope. The upper value .999967369952378 comes from prec. **DERIVATION — B D5, §§6–8.** Given its formal expansions with $N>0$, $\epsilon=\sqrt{1-w^2}$ and termwise differentiation, $Q\sim2N\epsilon$ gives slope $\sim-2Nw/\epsilon$ and $1-E/Q\sim\epsilon^2/6$. These premises and the rows supply neither gap coverage nor a perturbation theorem. B adds no dynamics.

**NUMERICAL_OBSERVATION — B1-05 CONFIRMED-WITH-QUALIFICATION (R, b1_excursion.csv).** For $100|Q_{<20}(t)/Q_{<20}(0)-1|$, the nine printed samples peak at 0.00517345% at 60. The dense baseline peaks at 0.00513897% at 46.25. Both 40 and 60 exceed 0.003% in the print series. The endpoint is 0.00273043%, and 0 and 20 also pass. The two maxima use different precision and sampling. Neither measures a continuous-time supremum.

### Article decisions

**DERIVATION — A and sentence_verdicts.csv, using R and the named register premises.** Ordinals count prose sentences on each line. These decisions concern wording. No release status changes follow.

- **DERIVATION — 47.1–3 HOLDS-AS-WORDED.** B §2 and §3 document independent implementation. Under B2-43's converted box premise $E(R)=\pi Q/R+2\pi R$, minimization gives $C=R=\sqrt{Q/2}$. Compare A. Levin and V. Rubakov, “Q-balls with scalar charges”, Mod. Phys. Lett. A 26 (2011) 409–413, arXiv:1010.0030, Eqs. 7–10 via the local REFERENCES.md LevinRubakov2011 entry only. **NUMERICAL_OBSERVATION — R, controls.log.** The fractional shortfall $1-C\sqrt{2/Q}$ decreases strictly toward lower sampled w to 2.50667%. **HYPOTHESIS —** B2-16's square-root interpretation remains conjectural.
- **DERIVATION — 49.1–2 HOLDS-AS-WORDED.** The question asserts no answer. H 56 claims stability for all frequencies in the open interval, exceeding B2-18's evidence.
- **DERIVATION — 57.1 HOLDS-AS-WORDED, 57.2 ERROR-FOUND.** B1-05 refutes exclusivity and a maximum reading of H 212. Use “The core charge changed by less than 0.003% at the final time but the largest sampled excursion exceeded that bound.”
- **DERIVATION — 91.1–2 HOLDS-AS-WORDED, 91.3 NEEDS-REWORDING.** B2-12 supports the correction. H 200 says “dobijena su rešenja kroz ceo opseg” and lists [0.22, 0.95]. “Throughout the whole range” is ambiguous between sampled coverage and the entire allowed interval. The latter reading contradicts H 56, which claims solutions throughout (0,1). Neither passage establishes a lower endpoint. Use “The earlier table sampled frequencies down to about 0.22. Later calculations found solutions at much lower frequencies.”
- **DERIVATION — 91.4–6 HOLDS-AS-WORDED at register level only.** C1A-08 identifies the missing factor, B6C-05/12 the cap and box dependence, B6D-16/17 the finite-grid distinction and B6D-31 the undecided joint limit at 24. These comparisons assume the cited entries and include no separate recomputation of those models.

### Verification

**NUMERICAL_OBSERVATION — R, controls.log and run_compare.log.** At .47403 the two-iteration cap leaves an update of .0424 and both virial defects above the threshold. The converged $h=1$ solve fails both virials. The unchanged table preserves the original flags and raising the second Q by .02 adds exactly that flag. Both runs agree byte for byte on all computed tables and the control record. Start and end SHA-256 lists match.

**NUMERICAL_OBSERVATION — reviewer runs only (.lab/REVIEW.json F2, scratch copy before revision).** `make verify` reported 30 passed, 0 failed. `make replay-check` reported 82 passed, 0 failed, boundary controls 11/11 and expected failure exit 1. `make stage0-verify` reported VERIFIED OK at both optimization levels and passed the corruption control. All three commands exited 0.

**OPEN_QUESTION — final integration.** The invocation permits only affected checks. Makefile 57–76 uses separate programs unaffected by these standalone files. Final-tree repository results await the runner. The prior session reports sealing before script creation. R verifies contents only. Integration should check ordering against the original session log because this snapshot has no Git history.
