# B6 source verification

**DERIVATION — scope and method.** The question is whether the interaction classifications survive tracing what enters the equations, estimators and printed values. The verdicts apply to the 15 distinct cells enumerated by V1–V6 in publication/2026-12/CLAIMS_REGISTER.md (R), including 20 despite its omission from the title. The task count of 16 has no sixteenth named cell. Only the existence statement of 13 is assessed. No status change, promotion or draft edit follows.

**NUMERICAL_OBSERVATION — process limits.** PROTOCOL.sha256.txt pins the plan committed before reading the audit at scratch Git commit 422195f85a27d1b0aa848760eb4e61e86a8f00fb. The snapshot has no .git. The initial heredoc failed and the first scratch commit contained only the input hashes and closing fence. The complete plan replaced it before analysis and was unchanged thereafter. The commit object is temporary, the digest is durable. A register search accidentally displayed R:746–756 disposition summaries before verdicts were fixed. No underlying review record was opened. Thus prior-review blindness cannot be certified. Treat this as a source re-derivation with that limitation. A strict blind repeat requires a fresh reader with claim cells only.

**DERIVATION — locator key.** AB, C1 and C2 mean docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md, docs/Faza_C1_Efektivna_Metrika_i_Svetlost.md and docs/Faza_C2_Rotacija_i_Gravitomagnetizam.md. Lower-case rad, tb, c1 and c2 mean sim/e7_radial.cpp, sim/e7_two_body.cpp, sim/c1_light_metric.cpp and sim/c2_rotation_fd.cpp. Audit references are relative to the parent directory. D = DERIVATION from the indicated primary lines, M = MODEL_ASSUMPTION, N = NUMERICAL_OBSERVATION from the corresponding commands in rerun_summary.txt, C = CONDITIONAL_CONSTRUCTION, E = ESTABLISHED only within the cited literature result. Labels govern the whole row or paragraph.

## Verdicts and minimal repairs

| Cell | First applicable verdict | Evidence and repair where needed |
|---|---|---|
| B6-01 | CONFIRMED | M,D. AB:70–76 lacks tensor dynamics. C1:39,126–145 supplies them. c1:277–305 reduces both ratios to one stress integral. C2:39–43 and c2:325–343 impose the winding and source hierarchy. T5 is an ansatz. |
| B6-02 | CONFIRMED-WITH-CORRECTION | M,D. R:394, C1:126–131, AB:163, c1:295–303,559,611, c2:225,268,418–432. Say equal **G values by convention**, hence different stiffnesses. Epsilon scales both potentials after solving. |
| B6-03 | CONFIRMED | D,N. C1:183–200,208–212. c1:350–375,505–513,559–580,611 supplies both backgrounds independently of the soliton solver. |
| B6-04 | CONFIRMED-WITH-CORRECTION | M,N. C2:92–105,143,157 and c2:448–449,468–469,504–505,531. R:396 correctly describes dependence on matching. Call 39.2 a quoted figure only, or use 40.94 for the printed inputs below. |
| B6-05 | ERROR-FOUND | D,N. R:397 and AUDIT.md:171,195–197. Restrict the percentage range to TEST 3A. TEST 3B also reports forces and exceeds it (AB:235–239, tb:403–408,775–787). Include the explicit charge estimator at tb:736–740 alongside initial and boundary choices. |
| B6-06 | CONFIRMED | D,M. AB:128–171, rad:133–145,298–305,451, tb:741–742. Leading separated-source coefficient derived below. Matching sets the SI scale. |
| B6-07 | ERROR-FOUND | D,N. R:399, AB:214,262, rad:444–449,456–483. Keep historical formula provenance. Replace “wrong at first order” with “ratio error starts at second order, relative error in its departure from unity at first order.” |
| B6-08 | CONFIRMED | D,N. C2:59–64,118–119 and c2:195,210–214,325–327. The printed angular momentum is multiplication by imposed winding. |
| B6-13 | CONFIRMED | D. Existence clause only. AB:70–76,96–101, C1:39,126–133, c1:260–305 and c2:266–273 give no derivation of a tensor action from the two scalar fields. |
| B6-18 | CONFIRMED | D,N. C1:200 and c1:585–595 give different powers. AUDIT.md:287,296 records the withdrawal. Compare at fixed impact parameter. |
| B6-19 | MISSING-PREMISE | D. R:411, AUDIT.md:174. Specify static source-free spherical continuation at the endpoint. AB:129,139 retains an exponentially small source. rad:246–260,298–301,395–397 and tb:129–131,163 do not prove an exact vacuum there. |
| B6-20 | CONFIRMED | D,N. C1:183–212, c1:350–375,484–514. C2:141–151, c2:448–449,468–469,531. AB:214, rad:466–483. Each listed inference depends on an inserted prescription, as distinguished below. |
| B6-21 | CONFIRMED | E,D. Deser, Metric Field (9)–(12) below. C1:40,223 invokes this result. c1:505–513,608–611 evaluates a supplied metric and c2:266–273 is linear in A. |
| B6-22 | MISSING-PREMISE | D. R:414, AUDIT.md:112, C1:75–85. Require a static monopole and a subleading disformal term, e.g. bounded B at the vacuum. c1:357–361,486–490 only implements the conformal example. |
| B6-23 | MISSING-PREMISE | D,N. R:415, AB:260, tb:715,790–801. Replace “repulsive” by “positive trial energy difference”. Force requires a slope or stress test. Restrict suppression to the displayed comparison across unlike estimators. |

## V1 and V3 — tensor search, angular momentum and probes

**D.** I checked field states, updates, entry points, constants and comparison paths across all four sources, including searches for tensor, spin-2, h_0, K_h, G_eff, r_g and eps. The radial control, shooting and time integrator evolve scalars (rad:20–90,133–145,317–435). The corresponding two-body paths are scalar shooting, a single-field control, elliptic relaxation and scalar evolution (tb:50–164,170–239,255–298,423–454,528–544,602–623). Stress tensors there are diagnostics. The optical and M-FLS shooting systems at c1:37–90,176–258 contain no tensor variable. The printed equation at c1:262 is followed by quadrature. With $q=\int T_{ii}/\int T_{00}$, c1:295–305 prints $1+q$ and $(1-q/3)/(1+q)$. Integrating $\partial_i(x^k T^{ij})$ with static conservation and vanishing surface flux gives $\int T^{kj}=0$ (C1:135–145). Thus the unity values test the integrated stress under the supplied coupling.

**D. Yes, one tensor component is solved.** C2:71–81 identifies the orthonormal component $A=h_{0\hat\varphi}$. After scalar relaxation (c2:42–170,325–327), c2:342–343 calls the solver twice. The dipole start (237–245) and boundary ratios (278–294) surround an actual relaxation update (261–274) for
$$
(\partial_\rho^2+\rho^{-1}\partial_\rho+\partial_z^2-\rho^{-2})A
=8m_\varphi\omega f^2/\rho=4\mathcal P_\varphi .
$$
The source uses the stationary winding current. The static real scalar has no time-space momentum. In particular c2:202 computes energy density for a quadrupole, not the A source (clarifies AUDIT.md:151). Neither this one-way solve nor C1's monopole algebra evolves a full tensor, supplies a nonlinear tensor equation or derives a kinetic term. C1:126 describes replacement, yet c1:278–283 and c2:428 retain the scalar.

**M,D.** C1:39,126 defines $K_h=c_s^4/(16\pi G_h)$. Identifying $G_h=G_\sigma$ gives $K_h=K_\sigma/4$. No scalar equation contains $K_h$. The common factor cancels at c1:295–303. C1:48 defines the radius symbol, c1:559,562,611 supplies 0.18, flat zero and orbit unit radius. C2 takes $16\pi G_h=4$ in code units (c2:225,266–268), also implicit in the guess, fallback and comparison factors (237–245,304–308,362–390). At 418–432 the independent 0.01 multiplies both $\sigma-1$ and A, with $GM_s=\epsilon C_\sigma$ and $GJ_s=\epsilon J/(4\pi)$ used for comparisons (485,511,533). No E7 tensor parameter appears. The scalar coefficients in tb:664,741–742 enter reference calculations.

**D,N.** In code units differentiating the winding phase gives $\partial_\varphi\psi=im_\varphi\psi$ and $\partial_t\psi=-i\omega\psi$. Hence $-2\Re(\partial_t\psi^*\partial_\varphi\psi)=2m_\varphi\omega f^2=m_\varphi j^0$ with $j^0=-2\Im(\psi^*\partial_t\psi)$. Integrating gives C2:64. At charge 90 c2:212–213 returns 0 and ±90 directly.

**M,D,N.** Varying the assumed stationary C2:92 particle Lagrangian gives $a_i=-\partial_i\Phi+v_j(\partial_i A_j-\partial_j A_i)$. c2:439–449 computes a radial derivative and prints literal zero for the tangential entry. Lines 465–485 integrate the equatorial components, 498–511 solve the circular balance quadratic and 379,389,522–533 apply the separately supplied $-\mathbf B/2$ to the curl. These laws use numerical fields without evolving an M-FLS probe. C2:157 uses $G_h J/(2c^2r^3)$ in physical units. Substituting AB:167's G, the quoted J and radius, $c=299792458$ m/s and a 365.25-day year gives 40.9402 mas/year. The printed 39.2 is not reproduced with those inputs. No experimental comparison is inferred.

## V2 — optical and orbital output map

**D. No C1 bending, delay or precession number reads a solved M-FLS or tensor field.** The call sites c1:550–580,598–618 pass no solution from the earlier tests. The computed wave is a probe. For $u=0.18/\sqrt{x^2+y^2+4}$, $s=\max(0.2,1-u)$ and $F=\max(0.1,1-2u), H=1+2u$, c1:350–375 sets wave coefficients $(A,B)$ to $(s^2,s^2),(s^{-4},1),(H^{3/2}/\sqrt F,\sqrt{FH})$ or flat $(1,1)$. Lines 378–435 evolve $A\chi_{tt}=\nabla\cdot(B\nabla\chi)$. Lines 445–468 use energy centroid $x_f$ and $P_i=-\sum A\dot\chi\partial_i\chi$. Every angle is atan2 of $(-P_y,P_x)$, every corrected delay is $x_0+T-x_f$ minus the flat value at $b=18$. With $X=24,D=\sqrt{X^2+b^2}$, reference columns are $4r_g X/(bD)$ and $2r_g\log[(D+X)/(D-X)]$. Each ratio divides its measurement by that reference (C1:61–70,183–200).

**N,D.** Flat offset 0.9252. At $b=14,18,22,26$ tensor angle ratios are 1.094, 1.073, 1.059, 1.051 and delay ratios 1.067, 1.045, 1.033, 1.026. The log fit to $\theta D/X$ gives $0.9367b^{-1.0661}$ against $0.72b^{-1}$. Their quotient retains $b^{-0.0661}$, so the prefactor ratio alone depends on the length unit.

**D,N.** With $x=r_g/r$, $s=1-x$, c1:484–514 prescribes $(F,G)$ as $(s^2,s^2),(s^2,s^{-2}),(1-2x,1+2x),(e^{-2x},e^{2x})$ and $(((1-x/2)/(1+x/2))^2,(1+x/2)^4)$. Lines 516–547 solve for $E^2,L^2$ by setting $W=(GE^2/F-G)/L^2-u^2$ to zero at $u=(1\pm0.25)/2000$, here $u=1/r$. A cosine substitution and 4000 midpoint nodes give $2\int_{u_-}^{u_+}du/\sqrt W-2\pi$. Dividing by $6\pi/2000$ gives −0.1667, 1.1700, 1.3366, 1.0019, 1.0017. The analytic column is the literal array $(-1/6,7/6,4/3,1,1)$ and the verdicts are strings (598–618). The last row inserts isotropic Schwarzschild directly (C1:212).

## V4 — scalar force and exterior assumptions

**D.** Take AB:51–55,70–76,125–132, a regular stationary localized profile with $\sigma_\infty=1$ and vanishing integration-by-parts residuals. In dimensionless units denote time, matter gradient, half scalar gradient and interaction integrals by $T,D,S,U$ respectively. Multiplying the radial matter equation by f and integrating gives $T=D+U$. Under spatial dilation by length factor l the stationary functional is $l(D+S)+l^3(U-T)$. Its derivative at unity vanishes, hence $S=2D$. Integrate $\Delta\sigma=2f^2\sigma$ first alone and then against $1-\sigma$ to obtain
$$
4\pi C=\int 2f^2\sigma=2U+2S=T+D+S+U.
$$
Restoring the common length scale on both sides gives $4\pi K_\sigma C=E=Mc_s^2$ (AB:134–150). For separated stationary cores, treat the companion's deficit as constant $C_B/R$ on A to leading order. The linear variation of A's interaction density integrates to $-4\pi K_\sigma C_A C_B/R$ by the same flux identity, with an equal term on B. Integrating the cross gradient by parts gives one positive copy. The resulting leading energy is
$$
-\frac{4\pi K_\sigma C_A C_B}{R}
=-\frac{c_s^4}{4\pi K_\sigma}\frac{M_AM_B}{R}.
$$
This uses negligible overlap and stationary cores at fixed charge. It gives no all-separation equality. AB:167–171 sets $c_s=c$ and matches $K_\sigma$ to G.

**D,N.** Under the additional static spherical vacuum condition $(r^2\sigma')'=0$, the unique continuation matching the flux and asymptote has $\sigma=s_\infty-C/r$. Half the exterior gradient integral is $2\pi C^2\int_R^\infty dr/r^2=2\pi C^2/R$. The spatial stress trace contributes the negative of this, since $\sum_i[(\partial_i\sigma)^2-|\nabla\sigma|^2/2]=-|\nabla\sigma|^2/2$. See rad:298–301, tb:163 and c1:155,255,289–293. The full AB:129 equation still has a source. Threshold, sign and turning-point exits (rad:246–252, tb:129–131, c1:130–132,234–236) cannot establish exact vacuum. The time-dependent energy estimate at rad:395–397 also assumes a static exterior. The term matters even at printed precision. For the first rad TEST 1 row $E>121$, $4\pi C/E>0.99999$ and $\hat\omega>0.218$. Since $\hat R\le120/\hat\omega$ (rad:198–199,229–231,256–268,444–451), the omitted fraction $2\pi C^2/(\hat R E)$ would exceed $121(0.99999)^2(0.218)/(8\pi\,120)>0.008$. This bound concerns the inserted term, not the error of the continuation.

**D.** tb:321–357 superposes trial matter profiles with an optional companion rescaling, then relaxes only $\sigma$. The energy uses kinetic, gradient, potential and a source integral (359–377,410). The latter follows by multiplying $(-\Delta+m^2)(1-\sigma)=2|\psi|^2\sigma$ by $1-\sigma$ and integrating with negligible surface term. TEST 3A subtracts $\omega(1-C/R)\Delta Q$ for like charges (736–739), unlike anti-charge (740) and TEST 3B (782). This is an explicit separation-dependent estimator. There is no inserted Newton potential in the functional. TEST 4 uses prepared data (489–516), local accelerations $\Delta\psi-\sigma^2\psi,\Delta\sigma-2|\psi|^2\sigma$ (528–544), outer updates (546–560) and Verlet steps (602–623). Centroid tracking (580–592) and comparison ODEs (659–695) do not feed back (AB:242–250).

**D,N.** For two equal monopoles on the symmetry plane $\partial_z\sigma=0$, $\partial_\rho\sigma=2C\rho/(\rho^2+a)^{3/2}$ with $a=R^2/4$. Integrating $-\tfrac12(\partial_\rho\sigma)^2\,2\pi\rho\,d\rho$ beyond L gives $t=\pi C^2(a/w^2-2/w)$ with $w=L^2+a$ (tb:381–408). At zero cutoff this is $-\pi C^2/a$. Compare $(F_z-t)/(-\pi C^2/a-t)$ using $L=(N_\rho-1)h$. The archived script with AB:218's rounded C reproduces 1.0076, 1.0033, 1.0107, 1.0259 at 24,30,36,44. Using the printed 2.01803 instead gives **1.0075** at 24 and the same other three rounded values. The final digit depends on input precision. TEST 3A gives 2.71–19.74% at L=63.75. At L=39.75 and R=30 the printed TEST 3B force gives **22.80%**. At fixed spacing 0.25 increasing the box changes $F/F_N$ from 1.0254 through 1.0092 to 1.0030. Refining the middle box to 0.16 gives 1.0091 (AB:235–239). These are finite checks with specified boundary assumptions.

**D,N.** tb:715,793,797 passes the same massless S1 to both massive calls. The false switch and positive mass disable adiabatic scaling (321–326). Lines 278–298 add mass to the operator, source and Robin decay. Line 798 subtracts twice the single energy without a charge term. The positive 1.856444 and 0.085785 at 12 and 16 are absent from AB:260. At 44 the pair is −0.002927 versus −1.16730. This supports small magnitude there under these prescriptions. Energy sign alone does not determine $-dE/dR$, and the separately printed exponential at 800 is a comparator.

## V5 — formulas and theorem scope

**D,N.** rad:444–449 stores the undeformed family. TEST 1B substitutes $I=Q/(2\hat\omega)$, $k=2I/\hat E$, $a=\alpha_b$ into $r_{\rm print}=1/(1+ka)$ and forms $2|r_2-r_7|/(r_2+r_7)$ from zero-based indices. The rerun gives 0.031500 at 0.01. No altered equation is solved. For the deformation at rad:457, substitution of $\hat f(sx),\hat\sigma(sx)$ with $s^2=1-a$ and $\omega^2=a+s^2\hat\omega^2$ multiplies both undeformed Laplacians by $s^2$. The volume scales by $s^{-3}$ and the flux by $s^{-1}$. Thus $E=\hat E/s+2aI/s^3$ and
$$
r_{\rm true}=\frac{1}{1+ka/(1-a)},\qquad
r_{\rm print}-r_{\rm true}=\frac{k a^2}{(1+ka)(1-a+ka)} .
$$
This agrees with research/track-c/C1-virial-identity/AUDIT.md:418–434 and R:367. The first-order error concerns the relative size of the violation. The direct later solve is documented there and was outside this four-program rerun.

**D.** C1:75–85 puts $g=A(\sigma)\eta+B(\sigma)d\sigma\otimes d\sigma$. For the stated static monopole, the spatial disformal coefficient is $D=B C^2/r^4$. If $D=o(1/r)$ and $g_{00}=-1+2r_g/r+\cdots$, then $A=1-2r_g/r+\cdots$ and comparison with C1:48–53 forces $\gamma=-1$. Lorentz covariance alone supplies no bound on B. As an order check, growth like $(1-\sigma)^{-3}$ would make D of order $1/r$ at fixed nonzero C, invalidating the omission at C1:81. This is a check of the proof's domain only. No singular model is proposed. C1:28,37,88 goes beyond this restricted argument.

**D.** The common point of R:412 is the origin of each inference. Probe waves and orbits depend on chosen backgrounds, rotation diagnostics combine solved fields with chosen response laws or a literal zero, and the mass test applies a formula to another family. The scalar free-fall update has no corresponding inserted interaction law.

## V6 — literature boundary

**E.** S. Deser, [Self-Interaction and Gauge Invariance](https://arxiv.org/pdf/gr-qc/0411023), General Relativity and Gravitation **1**, 9–18 (1970), arXiv:gr-qc/0411023v3, “Metric Field”, pp. 1–4 of the retrieved reprint. Start with free massless spin two (1), first-order action (4) and stress source (8). The cubic term (9) completes the Einstein action (2) in the metric density variable, as stated immediately after (9). Equations (10)–(12) check the sourced equation. The matter discussion following (12) gives universal coupling. This is the local consistency construction treated there.

**D.** C1:40,223 imports that completion. In c1:505–513 expanding the supplied lapse squared gives $1-2x+2x^2+\cdots$, hence $\beta=1$ by C1:51–53. The linear choice at 496–499 lacks the quadratic term. This PPN comparison follows from the specified backgrounds. Deser's calculation supplies neither an M-FLS tensor action nor its coupling.

## Model assumptions register — historical M-FLS and C1/C2 tests

| Layer | Content | Roles | Source |
|---|---|---|---|
| Physical ontology | M. Real modulus and complex field, optional tensor | IMPOSED | AB:51–55, C1:39 |
| Mathematical model | M. Classical massless modulus with quadratic coupling, separate deformation controls, linear tensor and probe rules | IMPOSED, INHERITED | AB:70–76,260–262, C1:126, C2:71–105 |
| Discretization | N. Radial shooting, axisymmetric differences, planar packet, orbit quadrature | COMPUTATIONAL | rad:197–252, tb:724, c2:322, c1:327–435,536 |
| Regulator / cutoff | N. Finite boxes, endpoint continuation, softened light profile | COMPUTATIONAL, IMPOSED profile | tb:775–778, rad:246–260, c1:350–357 |
| Boundary conditions | M. Unit scalar vacuum, monopole or Yukawa outer conditions, dipole ratios, fixed packet edges | IMPOSED, COMPUTATIONAL | AB:53, tb:286–297, c2:279–294, c1:423–435 |
| Other numerical choices | N. Double precision, deterministic shooting and relaxation, Verlet, probe RK stages. No random seeds. Update thresholds do not certify residuals | COMPUTATIONAL | rad:198–243, tb:256–298,602–623, c2:295,471–481 |
| Excitation ladder | D. X0 radial or winding and axisymmetric pair trial data. X1 numerical reduced profiles. X2 unrestricted validation unknown. X3 one finite radial perturbation to t=160 only. X4 and X5 unknown | IMPOSED, DERIVED reduced evidence, UNKNOWN / NOT ESTABLISHED otherwise | AB:125,198–212, rad:317–358,486, C2:39,115–119 |
| Geometric facets | M,D. Dimension 3+1, Euclidean spatial topology and local neighbourhoods, coordinates, Minkowski background and Lorentz structure supplied. Effective metrics prescribed, monopole coefficients conditional. Operational distances and curvature not independently recovered. Clock periods conditional on probe law, proper-time emergence unknown | IMPOSED, INHERITED, DERIVED conditional, UNKNOWN / NOT ESTABLISHED | AB:51, C1:48–53,126–145, C2:104–105, c2:501–511 |
| Result type | C. Conditional construction and provenance verification | DERIVED under premises | V1–V6 |
| Scope | C. Only the historical reduced M-FLS calculations and their prescribed extensions and controls at the indicated settings | IMPOSED scope | Protocol |

**OPEN_QUESTION.** Whether any further dynamics could determine the tensor normalization is unsettled by these sources. No continuum extrapolation, unrestricted stability result or independent measurement of the response laws follows from stdout agreement.

## Publication paragraph

**DERIVATION.** In the historical M-FLS calculations, the scalar equations give a leading long-range interaction coefficient whose physical value is calibrated. The two-body simulation evolves scalar fields with prepared initial and boundary data. Its separate static force estimate includes a monopole exterior correction. The linear tensor equation and its coupling are supplied independently. The rotation calculation solves one stationary tensor component sourced by the winding configuration and applies prescribed probe laws. Light bending, delay and orbital precession are evaluated on prescribed backgrounds, including an inserted Schwarzschild metric for the nonlinear comparison. These calculations do not derive nonlinear tensor gravity from M-FLS.
