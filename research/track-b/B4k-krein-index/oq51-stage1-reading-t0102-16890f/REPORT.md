# B4k OQ5-1 stage 1 — is $n^-(K_{UW})\le1$ already proven in Friedberg–Lee–Sirlin (1976) or Panin–Smolyakov (arXiv:1612.00737 §2.2)?

> **Track:** B · **Task:** t0102-16890f (`repo-m3t`, OD-014 C) · **Author:** Claude (Opus 5.5), research-author role · **Date:** 2027-01-02 · **Review:** unreviewed; same-provider review planned. Excluded from the release.
> **Preregistration:** `PREREG.md`, SHA-256 `55bbb4b9959bd82d7997bf81bead947d16e51b9973068d5bbc9c8c86357de4d1`, recorded 2027-01-02T08:08:12Z (`PREREG.sha256.txt`). The first source retrieval was at 08:08:17Z (retrieval log R01). `PREREG.md` was not changed afterwards.
> **Nature:** reading only. No computation, no interval or eigenvalue computation, no energy-minimization program. No claims register, technical report, article, earlier B4k file or frozen file is edited.
> **Companion files:** `HYPOTHESIS_MAP.md` (quoted hypotheses with locations and HOLDS/FAILS/UNVERIFIED), `REFERENCES.md`, `data/lab/b4k/oq51_stage1_reading-t0102-16890f/retrieval_log.csv`.

Labels: **[EST]** ESTABLISHED · **[MA]** MODEL_ASSUMPTION · **[DER]** DERIVATION · **[CC]** CONDITIONAL_CONSTRUCTION · **[NUM]** NUMERICAL_OBSERVATION · **[HYP]** HYPOTHESIS · **[OQ]** OPEN_QUESTION.

**N3 scope sentence.** *Every conclusion here is limited to the $l=0$ quadratic form $q^{UW}$ of the M-FLS linearization (massless real $\sigma$, $\sigma(\infty)=1$, complex $\psi$, flat $\mathbb R^{1,3}$) about the nodeless radial background $\psi=f(r)e^{-i\omega t}$, $0<\omega<1$, on $H^1_{\rm rad}\times\dot H^1_{\rm rad}$, and to what the retrieved texts do or do not state about it. Nothing is asserted about $l\ge1$, about linear, orbital or nonlinear stability, about other models, or about the foundational Dynamic-Space Hypothesis. A missing proof in a source is not evidence that (T) is false.*

## 1. Question and pre-registered conditions
- **[MA]** Setting and target: $K=K_{UW}\oplus K_V$ and the background facts (S1)–(S3) exactly as in `REPORT_STEP5.md` §2. These are read, not re-derived. Target **(T)**: $n^-(q^{UW}\,|\,H^1_{\rm rad}\times\dot H^1_{\rm rad})\le1$.
- **[MA]** The step-5 results $n^-(K_{UW})\ge1$ and "(A4) ⇔ (T)" are taken as recorded there. Their status is unchanged.
- Success and failure conditions and the verdict categories are those of `PREREG.md` §§3, 6. Stop rule: S1, S2, plus at most three works they cite for the index or stability step. The three used were W1 Levin–Rubakov and W2 Nugaev–Smolyakov, both cited in S2 §2.2, l.396, and W3 Lee–Pang, cited in S2 §§1–2 with S1 for the criterion. W3 was attempted only.

## 2. Verdicts
| Source | Verdict | One-line reason |
|---|---|---|
| **S1** Friedberg–Lee–Sirlin, PRD 13, 2739 (1976) | **FULL-TEXT-UNREACHABLE** | APS is subscription-only (the PDF returned HTTP 401). OSTI 7364114 could not be reached from the sandbox. INSPIRE lists no open document (log R04–R11). |
| **S2** Panin–Smolyakov, arXiv:1612.00737 §2.2 | **RELATED-RESULT-ONLY** | The section proves a $dQ/d\omega<0$ criterion that **presupposes** "only one negative eigenvalue of the operator $L_+$". It states this as an assumption (l.389) and calls it a hope (l.398). It does not prove it. |

Further works (informational; they carry no named-source verdict): W1 is RELATED-RESULT-ONLY (a large-$Q$ energy estimate, with no linearization). W2 is RELATED-RESULT-ONLY (it applies the FLS criterion). W3 is FULL-TEXT-UNREACHABLE.

## 3. What S2 establishes and what it does not
Quotes and locations refer to the arXiv v3 LaTeX source (SHA-256 in `HYPOTHESIS_MAP.md`). Printed page and equation numbers were not determined (§7).

- **[DER] M-FLS lies in S2's two-field class** (`HYPOTHESIS_MAP.md` §0).
  - Premises: step-5 $K$ and the B4s normalization record (`B4s-linear-spectral/REPORT.md` l.100–106).
  - Map: $\chi=\sigma-1$ and $V(\phi^*\phi,\chi)=(1+\chi)^2\phi^*\phi$.
  - Result: S2's $L_+$ (§2.2, `Lu`, `Lvarphi`, `U2field`, `W2field`) satisfies $\langle L_+(u,\varphi),(u,\varphi)\rangle=\tfrac12q^{UW}(\sqrt2u,\varphi)$.
  - S2's class allows a general $V$, no $\chi$ mass, and only $g\to0$ (l.302). The massless, potential-free $\sigma$ with its $1/r$ tail is therefore **inside** the stated class (H1–H3 HOLD).
- **[DER] S2's index hypothesis implies (T).**
  - Premises: min–max principle (standard, not retrieved), $L^2$ essential spectrum $[0,\infty)$ (step 4 C5), density of $H^1_{\rm rad}$ in $\dot H^1_{\rm rad}$ with continuity (S1), and the step-5 §3.2 perturbation argument.
  - "Only one negative eigenvalue of $L_+$" counts all angular sectors in $L^2$. Its radial part is $n^-(q^{UW}|H^1\times\dot H^1)\le1$, so the hypothesis implies (T). It is strictly stronger than (T).
- **[EST, S2 §2.2 l.389, l.394; verified]** S2 proves: *if* $L_+$ has only one negative eigenvalue (and the §2.1 expansion steps apply), then "there are no unstable modes with $\gamma\neq0$ for $\frac{dQ}{d\omega}<0$".
  - This is a criterion that presupposes the index bound. It is not an index bound.
- **[EST, S2 l.389, l.398, l.170; verified]** S2 does **not** prove the index bound:
  - "we assume that there is only one negative eigenvalue of the operator $L_{+}$" (l.389).
  - "one can hope that at least in the most cases the whole operator $L_{+}$ … has only one negative eigenvalue" (l.398).
  - For $d>1$, "this is not so" automatically (l.170).
- **[EST, S2 l.190, l.396; verified] plus [DER] for the M-FLS status.** S2's continuous-spectrum handling:
  - It needs "$\lambda_c>\lambda_1>0$" (l.190). This **FAILS** for massless $\sigma$, where $\lambda_c=0$.
  - Otherwise it "expect[s] $d(\tilde\lambda)\to0$" at $\lambda_c=0$ (l.396). This is UNVERIFIED. For M-FLS, $\partial_\omega\sigma_0\sim1/r\notin L^2$.
  - Both points concern the *criterion*, not (T).
- **[EST, S2 l.60, l.389; verified as S2's words only]** S2 says that the FLS proof "was based on examining the properties of the energy functional of the system, while keeping the charge fixed". It also says "the same restriction on the number of negative eigenvalues of an analogous operator was obtained" in FLS.
  - **[OQ]** Whether "obtained" means that FLS *derived* the restriction or *also required* it cannot be decided without S1. These statements are not used as evidence about S1.

## 4. What W1 and W2 add (within the stop rule)
- **[EST, W1 l.124, l.129, l.145–147, l.212; verified]** Levin–Rubakov study exactly the potential-free, nonzero-vev mediator case ("$V(\phi)=0$", "$\phi_{vac}=\phi_1>0$").
  - Their "stabilized by the gradient energy" is a large-$Q$ energy-balance estimate: "these expressions are estimates only".
  - No linearization or eigenvalue statement occurs (0 matches; command in §8).
- **[EST, W2 l.71, l.189, l.208; verified]** Nugaev–Smolyakov (Wick–Cutkosky, a different coupling) apply the FLS criterion.
  - They call $dQ/d\omega<0$ "one of the conditions necessary for the classical stability of such a two-field model [FLS]".
  - They say Levin–Rubakov Q-balls "can be absolutely stable".
  - They make no index statement.
- **[DER]** Neither work proves (T) or a statement implying it.

## 5. Consequence for OQ5-1
No retrieved source proves (T) or anything that implies it, so the upper bound is still unproven. S2, the one source that states the relevant hypothesis, assumes it outright. S2's other hypotheses hold for the massless-$\sigma$ M-FLS background wherever they bear on (T) (H1–H4, H10). The ones that fail or are unverified (H6–H9, no spectral gap at $\lambda_c=0$, the $1/r$ tail of $\partial_\omega\sigma_0$) bear only on the $dQ/d\omega$ criterion that S2 builds on top of the index assumption. So the literature read here hands back, unchanged, the **single hypothesis** a stage-2 derivation must supply: S2's "only one negative eigenvalue of $L_+$", restricted to $l=0$ in $H^1_{\rm rad}\times\dot H^1_{\rm rad}$, which is exactly (T). It is not reduced to any weaker premise. On this evidence a proof of (T) is still needed, for example the Robin-bracketing condition $(C_{\rm Rob})$ of step 5 §3.5 with certified bounds, or an analytic argument. This stage does not preregister or choose between them. One caveat keeps the FLS question open. S1 was unreachable, and S2 (l.60, l.389) and W2 (l.189) indicate that FLS may have derived a restriction on negative eigenvalues within a fixed-charge energy argument. If the owner supplies a legitimate S1 full text (for example under `disclosed/`), S1 should be re-read before $(C_{\rm Rob})$ work is preregistered. Whether S1 proves (T) for massless $\sigma$ is **[OQ]**.

## 6. Model-assumptions register (neutrality standard §3)
| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Two continuous fields: massless real $\sigma$ with $\sigma(\infty)=1$, and complex $\psi$ with $U(1)$ | `IMPOSED` | step 5 §6; B4s §2 |
| Mathematical model | M-FLS; nodeless radial background; $l=0$ form $q^{UW}$ on $H^1_{\rm rad}\times\dot H^1_{\rm rad}$; identified with S2's $L_+$ via $\chi=\sigma-1$, $V=(1+\chi)^2\phi^*\phi$ | `IMPOSED` (ansatz, space) + `DERIVED` (mapping, §3) | `HYPOTHESIS_MAP.md` §0 |
| Discretization | none (reading only) | `NOT APPLICABLE` | — |
| Regulator / cutoff | none | `NOT APPLICABLE` | — |
| Boundary conditions | decay at infinity through the function spaces; S2: $f,g\to0$ | `IMPOSED` | S2 l.302 |
| Other numerical choices | none | `NOT APPLICABLE` | — |
| Excitation ladder | X0 radial ansatz + $l=0$ perturbations · X1 assumed (not re-established) · X2 NOT ESTABLISHED · X3 spectral criterion still conditional on (T) = (A4)'s index part, not supplied by the literature read · X4, X5 NOT ESTABLISHED | mixed | §§2–5 |
| Geometric facets | dimensionality 3+1, flat background, Lorentz structure `IMPOSED`; no effective-metric statement | `IMPOSED` | step 5 §6 |
| Result type | literature identification (negative: no proof of (T) found in the reachable sources) | | |
| Scope sentence (N3) | "This result holds for the $l=0$ quadratic form of the M-FLS linearization about the nodeless radial background, $0<\omega<1$, in $H^1_{\rm rad}\times\dot H^1_{\rm rad}$, and for the retrieved texts S2, W1, W2 only." | | |

## 7. Negative results and limitations
- S1's full text was not obtained from any allowed open source. No unauthorized copy was sought.
- W3 (Lee–Pang) was not obtained either.
- S2's PDF was retrieved but could not be rendered in the sandbox: there is no PDF text tool, and PDFKit through Swift failed on an SDK/toolchain mismatch. Its content was read from the arXiv v3 LaTeX source, which is the same arXiv version.
- Quote locations are LaTeX source lines and `\label`s, not printed pages or equation numbers. An automated equation-number count was abandoned as unreliable, because nested `\substack{..\\..}` confuses it.
- No search for later works that might prove (T) was made. The stop rule excludes it, so this is not a literature-wide negative. Whether a proof of (T) for massless-$\sigma$ FLS exists elsewhere is **unknown**. Whether (T) itself is novel as a statement is also unknown, and no novelty is claimed.

## 8. Claims table
| # | Statement | Label | Evidence / premises | Confidence |
|---|---|---|---|---|
| K1 | S1 full text unreachable via APS, OSTI, INSPIRE from this sandbox | [NUM]-type retrieval record (not physics) | log R04–R11 | high |
| K2 | M-FLS $l=0$ is an instance of S2's two-field class; $\langle L_+\cdot,\cdot\rangle=\tfrac12q^{UW}$ under $U=\sqrt2u$ | DER | §3; step 5 §2; B4s l.100–106 | high |
| K3 | S2's hypothesis "only one negative eigenvalue of $L_+$" implies (T) | DER | §3 premises (min–max standard, not retrieved) | medium-high |
| K4 | S2 §2.2 assumes and does not prove that hypothesis | EST (S2 l.389, l.398, l.170; verified) | R03 | high |
| K5 | S2's gap premise "$\lambda_c>\lambda_1>0$" fails for massless $\sigma$; its $\lambda_c=0$ treatment is an expectation | EST (S2 l.190, l.396) + DER (step 4 C5) | R03 | high |
| K6 | W1 and W2 contain no proof of (T) | EST (W1, W2 text; verified) + DER | R12, R14; grep commands | high |
| K7 | S2 says FLS "obtained" "the same restriction"; meaning unresolved | OQ | S2 l.389; S1 unreachable | — |
| K8 | Proving (T) remains necessary for OQ5-1; the required single hypothesis is (T) itself | DER | K1–K7 | high (given the stop rule) |
| K9 | Whether (T) holds | OQ | not addressed by any retrieved text | — |

Commands (all reading or hashing; run from the repository root; raw files in the scratch area):
- `curl -sL -o <scratch>/… <url>` for each URL in the retrieval log, then `shasum -a 256`.
- `grep -n` over `stability_gQb3.tex`, `text-aug19final.tex`, `wickQballs_v3.tex` for the quoted lines.
- `grep -c -i -E "perturb|lineari|eigenval|negative|fluctuat|spectrum" text-aug19final.tex` → `0`.
- `grep -n -i -E "eigenval|negative eigen|lineari|spectrum" wickQballs_v3.tex` → no output.
- Repository check: `make verify`: `SUMMARY: 30 passed, 0 failed` (exit 0). Only this check was run, because the change adds Markdown and CSV files only.
