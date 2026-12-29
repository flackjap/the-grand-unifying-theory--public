# Seven register checks and eight article sentences

**MODEL_ASSUMPTION** The supplied snapshot is authentic. Each paragraph below inherits its section's model and evidence limits. The verdicts apply only to the specified register cells and tagged sentences. No release status changes. The task disclosed prior authorship and audit descriptions. After sealing I read the cited prose, comparison CSVs and the historical comment at sim/e7_radial.cpp lines 455–464. I used no original solver or reproduction implementation. The first shell heredoc failed, leaving an empty digest. The successful seal before scientific reads or calculation was 571f7125fdc07614577f4f0c44a8e0e62fa4fb8d9404ef06fb6d4ac07dc00341.

**CONDITIONAL_CONSTRUCTION** Run from the snapshot root with LAB_SCRATCH set. Except for the separately identified coarse-grid probe, all NUMERICAL_OBSERVATION paragraphs and CSV verdicts below use this command, including snapshot.py for archived comparisons. The evidence directory is data/lab/c1a_b1_xverify-t1229-41a940. The shell regenerates into scratch, checks two copies against each other and the retained tables, and verifies static verdicts. Input changes warn only. Start hashes were taken before scientific inspection of each input, including later-added historical sources before opening them. Administrative instructions necessarily preceded hashing. The external paper is recorded by version below.

~~~sh
PYTHON=/opt/homebrew/bin/python3 sh sim/lab/c1a_b1_xverify-t1229-41a940/reproduce.sh
~~~

### Model assumptions register — radial field and finite matrix checks

**MODEL_ASSUMPTION** Premises and computational choices follow TASK.json, the sealed plan and the cited register rows. DERIVED entries refer to the arguments below.

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Classical real and charged complex fields, no additional ontology for the matrix | IMPOSED | C1A-01, B4K-01 |
| Mathematical model | Massless scalar, coupling below, optional bare fraction. Separate finite real gyroscopic pencil | IMPOSED | C1A-08, B4K-01 |
| Discretization | Uniform radial mesh, centered differences and trapezoids. Exact rational synthetic matrices | COMPUTATIONAL | check.py |
| Regulator / cutoff | Finite radius and mesh only | COMPUTATIONAL | PREREG |
| Boundary conditions | Regular center, vacuum and decay at infinity. Finite matching below | IMPOSED + COMPUTATIONAL | B1-13, check.py |
| Other numerical choices | Python binary64, undamped Newton update below 1e-10 within 25 iterations, deterministic, no random seeds | COMPUTATIONAL | check.py |
| Excitation ladder X0–X5 | X0 stationary spherical. X1 numerical radial profiles. X2 untested. X3 historical single radial amplitude test only. X4 and X5 untested. Synthetic matrices have no excitation ladder | IMPOSED + DERIVED + UNKNOWN / NOT ESTABLISHED | B1 report 28,69 and radial_family.csv |
| Geometric facets | Flat 3+1, Euclidean spatial topology and local neighborhoods, Minkowski metric, Lorentz structure and zero background curvature inherited. Radial coordinates imposed. Effective metric, operational distances and clocks untested. Synthetic matrices have no spatial interpretation | INHERITED + IMPOSED + UNKNOWN / NOT ESTABLISHED + NOT APPLICABLE | task premises |
| Result type | Conditional construction and numerical existence evidence, finite linear algebra | DERIVED | below |
| Scope sentence (N3) | Only these radial equations, sampled settings, passage comparisons and finite matrices. No inference to formation, unrestricted stability or the foundational hypothesis | IMPOSED | PREREG |

### B1-13 and B1-14 — stationary normalization and evidence limits

**ESTABLISHED** V. Loiko, I. Perapechka and Ya. Shnir, [Q-balls without a potential](https://arxiv.org/pdf/1805.11929), Phys. Rev. D 98, 045018 (2018), arXiv:1805.11929v2 dated 2 June 2018, PDF retrieved this session, verified true for equations (6), (7), (8), (10), pages 3–5. Equation (6) gives energy and (7) gives charge by their displayed integrands. The prose immediately after (10) reverses that ordering.

**DERIVATION** Set $X=\sigma,\ Y=\sqrt2 f,\ \mu=0,\ m=1$ in (8). Dividing the second equation by $\sqrt2$ gives
$$\Delta\sigma=2\sigma f^2,\qquad \Delta f=(\sigma^2-\omega^2)f.$$
Write $I=\int f^2,\ F=\int|\nabla f|^2,\ H=\frac12\int|\nabla\sigma|^2,\ J=\int\sigma^2 f^2$ with measure $4\pi r^2dr$ (audit lines 75–84). Then (6) integrates to $2H+2F+2\omega^2 I+2J=2E$ and (7) gives $4\omega I=2|Q|$ for positive frequency. Equation (10) leaves $X=1-C/r+O(r^{-2})$ unchanged, with $C=2\int_0^\infty r^2\sigma f^2dr$ by radial integration. Thus article 33 specializes the equations correctly.

**DERIVATION** From B1 report lines 28, 30, 36 and 69, stationarity selects the initial family. The subsequent radial evolution varies in time. The one nonzero perturbation type scales the complex field and velocity by 1.05 at frequency 0.47403 through $t=160$, with numerical controls. Reading B1-14 as a statement about the initial branch and this evidence limit supports article 45. No full-dimensional test follows.

### C1A-03 — independent radial check

**DERIVATION** With $a=\alpha_b,\ k=1-a$, replace the right sides above by $2k\sigma f^2$ and $(k\sigma^2+a-\omega^2)f$. Put $U=kJ+aI$ and $E=\omega^2I+F+H+U$. Multiplication of the complex equation by $f$ and integration gives $F+U=\omega^2I$. Spatial dilation of the stationary functional $F+H+U-\omega^2I$ gives $F+H+3(U-\omega^2I)=0$ since gradients scale with length and volume with its cube. Hence $H=2F$. Multiplying the real equation by $\sigma$ retains the surface flux $4\pi C=2H+2kJ$, so $E-4\pi C=2aI$. These integrations require regularity and decaying massive and Coulomb tails.

**CONDITIONAL_CONSTRUCTION** Solve for $u=rf,v=r(1-\sigma)$, both zero at the origin. Then $u''=(k\sigma^2+a-\omega^2)u$ and $v''=-2k(r-v)f^2$. Use $u_N=0,v_N=v_{N-1}$, exact for the retained vacuum exterior with $C=v_N$. Start with Gaussian amplitude $0.85(1-\hat\omega)$ and width $1.55/(\hat\omega\sqrt{1-\hat\omega^2})$, solving the undeformed real equation by forward recurrence for $r\sigma$ normalized to unit outer slope. Newton uses two-by-two block elimination. Integrate squared centered derivatives $(u'-u/r)^2$ and $(v'-v/r)^2$ including the analytic exterior $2\pi C^2/R$ in H. Report dev $=4\pi C/E-1$, $V_1=(\omega^2I-F-U)/E$, $V_2=(H-2F)/E$. Rows with $h=0$ mean $(4D_{.025}-D_{.05})/3$.

**NUMERICAL_OBSERVATION** In radial_family.csv at all five sealed frequencies the core is positive and the interior nodeless. All three errors fall with refinement, below $2.02\,10^{-6}$ at $R=80,h=.025$, with shifts below $10^{-6}$ at 100. Extrapolated magnitudes are below $9\,10^{-10}$, within the sealed floor. The loose seed fails with dev 0.04263. snapshot.log lines 1–3 recover archived maxima $(4.937,3.596,3.942)10^{-12}$ from family.csv. This verifies the reported table and independently supports article 41 sentence 1 at the sealed resolution. The independent mesh does not resolve the archived trillionth-place bounds.

### C1A-05 — a false positive by construction

**DERIVATION** For $a=0$ and an independently solved real field, $4\pi C/E-1=V_2-V_1$ by the flux equation. At fixed $f=A\exp(-r^2/(2b^2))$, neither the real equation nor its flux depends on frequency. Audit lines 529–545 tune $\omega^2=(4\pi C-F-H-J)/I$ where positive. Thus equality follows from choosing the frequency. C comes from the tail. The Gaussian cannot solve the other equation since $\Delta f/f=r^2/b^4-3/b^2$ diverges while $\sigma^2-\omega^2$ stays finite.

**NUMERICAL_OBSERVATION** In nonsolution_ratio.csv all six amplitude-width pairs pass the ratio threshold and fail both residual tests on every grid. For example at $(.2,2.5,.025,80)$ the deviation is zero and both residuals round to −0.2081. snapshot.log lines 4–8 recover the cited b5 ranges at printed precision. Across the wider archived trials the pair discriminates jointly, with minimum nonbaseline maximum absolute residual 0.0001001. Individual residuals can vanish, as in b1 with Rayleigh fitting (audit lines 522–526). Article 41 sentence 3 correctly restricts the inference to possible false positives.

### C1A-08 with C1A-09 — mass deformation

**DERIVATION** For $0\le a<1$, $s=\sqrt{k}$ and $\omega^2=a+k\hat\omega^2$, composition of both hatted fields with $x\mapsto sx$ multiplies their Laplacians by $k$, exactly producing the deformed equations and preserving the vacuum. Volume contributes $s^{-3}$, hence $I=s^{-3}\hat I$. Two gradients supply $s^2$, so $(F,H,kJ)=s^{-1}(\hat F,\hat H,\hat J)$. The interaction here includes its coupling. The raw $J$ scales as $s^{-3}$. AUDIT.md line 81 defines the raw integral and lines 409–411 display its coefficient separately. Register line 511 leaves “interaction integrals” ambiguous between these quantities. Under the sealed wording rule C1A-08 NEEDS-REWORDING. Article line 91 addresses only the missing factor. The tail gives $C=\hat C/s$ and $\omega^2I=\hat\omega^2\hat I/s+aI$. Therefore
$$E=\hat E/s+2a\hat I/s^3,\qquad M_g/M_i=4\pi C/E=\left(1+\frac{2a\hat I}{(1-a)\hat E}\right)^{-1}.$$
This returns one at zero deformation. The historical comment lines 460–464 and Phase A–B report line 214 omit the reciprocal in the hatted correction, affecting second order in $a$ at fixed hatted frequency. This supports article 91 sentence 4.

**NUMERICAL_OBSERVATION** At $\hat\omega=.60,a=.01$ a separate Newton solve uses physical frequency without rescaling the solution. In alpha_b_direct.csv the extrapolated direct ratio 0.97936168206 differs from the corrected prediction by $8.15\,10^{-10}$ and from the historical one by $-2.02165\,10^{-4}$. Only the corrected expression passes. The archived direct value 0.9793616812 and difference −0.0002022 agree within tolerance. For the remaining C1A-09 values the check is arithmetic only. snapshot.log lines 9–12 recover the archived extrema and $\eta=2|x-y|/(x+y)$ for the pair at .37612 and .82982, giving 0.0318089 versus 0.0314998. No empirical comparison follows.

### B4K-15 and C1N-02 — finite real matrices

**DERIVATION** For $\ddot q+G\dot q+Kq=0$, $K=K^T,G=-G^T$, take $A(q,p)=(p,-Kq-Gp)$ and $e^{\lambda t}$. With $\ker K=\mathrm{span}\{\Phi\}$ one-dimensional, $\ker A$ is generated by $z_0=(\Phi,0)$. Skew symmetry makes $-G\Phi$ orthogonal to the kernel, hence in the range by symmetry and rank. Take $KX_1=-G\Phi$. Then $Az_1=z_0$ for $z_1=(X_1,\Phi)$. A further preimage requires and suffices that $KX_2=-\Phi-GX_1$ be solvable, exactly $S=\Phi^T(\Phi+GX_1)=0$, invariant under adding a multiple of $\Phi$ to $X_1$. Thus nonzero S ends the sole chain at two and $z_1+t z_0$ solves the evolution even if the index vanishes. This supports article 79 and the explicitly finite caveat at 81. No continuum transfer is used.

**NUMERICAL_OBSERVATION** For $K=\mathrm{diag}(0,k)$, $G_{12}=1=-G_{21}$ with zero diagonal and $\Phi=e_1$, $X_1=e_2/k$. Exact elimination in jordan_control.csv gives nullities 1,2,2,2 at $k=1,S=2$ (zero count by register line 640), and 1,2,3,4 at $k=-1,S=0$.

**DERIVATION** NOVELTY_MATRIX.md lines 47, 384, 471 and 534 list the proof, control and certified evaluations, retain Step 0 REFORMULATED and disclaim novelty. Read B4K-22 with the controlling correction at register line 1350. Normalizing the kernel vector changes the form value to $S/\|\Phi\|^2$, preserving its sign. The correction also distinguishes energy-form counts on generalized spaces from eigenvector formulas. The special-case verdict survives. C1N-02 and article 77 sentence 3 report that positioning faithfully. This is a wording check only, without independent adjudication of the underlying literature.

**NUMERICAL_OBSERVATION** The reproduction command checks eight distinct UTF-8 hashes of trimmed sentences including markup and final punctuation, seven entry rows, two byte-identical runs, unchanged recorded input lists and deliberate verdict corruption (controls.log and run_compare.log). Six entries are confirmed and all eight sentences remain faithful. Historical discrepancies already described in the targets remain historical.

### Revision disclosures

**CONDITIONAL_CONSTRUCTION** The review identifies a shared method family with the earlier solver (its README lines 19–21), transformed radial variables and block Newton elimination. Independence concerns implementation. Shared discretization errors remain possible. The original pre-seal disclosure lists instructions alone and the input inventory omits that README. No pre-seal README consultation is recorded or independently verifiable. I did not consult it in revision. The verdict column verification_kind describes the check performed here.

**DERIVATION** For the two register cells only, proposed_corrections.csv hashes the entire trimmed UTF-8 claim cell without table delimiters. Line 511 separates the powers derived above. Line 508 makes the tuning in AUDIT.md line 532 explicit because the apparent agreement follows by construction. This clarification leaves C1A-05 confirmed. Neither edit is applied.

**NUMERICAL_OBSERVATION** In a post-review sensitivity probe at $R=80,\omega=.60$, the single-profile threshold accepts converged grids at $h=.2,.4$ and rejects $.8$ (absolute ratio deviations about .000112, .000459 and .00199 respectively). It cannot certify resolution alone. The sealed test also checks refinement, extrapolation and boundary shifts. Its negative control tests a loose seed only. The following probe changes no criterion.

~~~sh
python3 -B -c "import sys; sys.path.insert(0,sys.argv[1]); import check
for h in (.2,.4,.8):
 z=check.solve(h,80,.6)
 print(h,z[:3],check.acceptable(z))" sim/lab/c1a_b1_xverify-t1229-41a940
~~~
