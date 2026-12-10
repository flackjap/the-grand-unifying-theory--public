# B4k step 4 — preregistration (written before any literature retrieval or derivation result)

> Task: B4k step 4 (`repo-m3t`). Author: Claude (Opus 5.5), research-author role. Date: 2026-12-10.
> Read before writing this file: `.lab/TASK.json`, `AGENTS.md`, the neutrality standard, B4k `REPORT.md` §§1–2 (Theorem T, its premises and proof), B4s `REPORT.md` §§2.1–2.6 (linearization, $K,G,\Phi$, D5a/D5b/D5c). No literature source has been retrieved in this session at the time of hashing. No derivation for Q1/Q2 has been written.

## P1. Questions (restated from the task)
- **Q1.** Is Theorem T ($k_r+2k_c+2k_i^-=n(K)-[S<0]$ for a finite real gyroscopic pencil with $K=K^\top$, $G=-G^\top$, $\ker K=\mathrm{span}\,\Phi$, $S=\langle\Phi,\Phi+GX_1\rangle\neq0$) a special case or a reformulation of a specific published theorem?
- **Q2.** For the continuum $l=0$ M-FLS linearization (massless real $\sigma$, $\sigma(\infty)=1$; complex $\psi$, $\omega<1$), which premises of the identified published index theorem(s) can be derived to hold, derived to fail, or remain open; does a conditional continuum count follow, on exactly which premises?

## P2. Definitions fixed in advance
- **Retrieved theorem.** A published theorem counts as *identified* only if, in this session, I retrieve a text of it (journal page, arXiv abstract/full text, or a publisher/repository page) from which its hypotheses and its conclusion can be read, together with its theorem/equation number. A theorem known only from memory, or whose text could not be read, is *not identified*; it is listed as an operational gap and influences no verdict.
- **Identified set $\mathcal T$.** All identified theorems among the task's candidate list, plus any further published index theorem for linear Hamiltonian systems $\partial_tu=JLu$ or quadratic pencils that I find by literature search in this session and can read as above. Every member of $\mathcal T$ is assessed in Q2; none may be dropped after assessment.
- **Trivial identification.** Evaluating a published definition in the finite-dimensional case; writing the pencil in the standard first-order form with an explicitly stated $J$ and $L$; and showing, by an argument of at most a few lines written out in the report, that a published index term equals the corresponding term of T under T's premises.

## P3. Q1 verdict rule (exactly one verdict)
Apply in order:
1. **SPECIAL-CASE-OF-PUBLISHED** if there is a theorem in $\mathcal T$ such that (a) T's premises (F), (S), (Ker), (C) imply its hypotheses after trivial identification only, (b) its conclusion, after trivial identification, is T's identity, and (c) its constraint quantity equals $S$ up to a positive factor (or its zero-eigenvalue index term equals $[S<0]$ under (C)). The report must give the theorem number, the equation number if any, and a premise map.
2. Else **REFORMULATION** if there is a theorem in $\mathcal T$ from which T follows after a stated non-trivial transformation or an extra lemma (stated and proved in the report), with the constraint correspondence stated exactly.
3. Else **NOT-FOUND**. The searched sources are listed; novelty stays unknown and unclaimed.
A failed retrieval is never evidence for any verdict. No verdict may claim novelty of T.

## P4. Q2 premise statuses
Each premise of each theorem in $\mathcal T$, as applied to the continuum $l=0$ linearization, receives exactly one status:
- **DERIVED-HOLDS** — derived in the report from the imposed model (M1, M2) with stated premises.
- **DERIVED-FAILS** — derived in the report to be false for the M-FLS $l=0$ linearization in the setting the theorem requires.
- **ASSUMED** — explicitly assumed as a hypothesis of the conditional statement.
- **OPEN** — not decided in this invocation.

**Restriction on ASSUMED (fixed now).** ASSUMED is admissible only for (i) properties of the background that are task-imposed model assumptions (existence of the nodeless profile, its smoothness, and smooth dependence on $\omega$), and (ii) *spectral-count data* of the continuum operators: the number of negative directions of $L$, the dimension of $\ker L$, and the sign or nonvanishing of the constraint scalar. *Structural* premises — choice and admissibility of the function spaces, boundedness/symmetry of $L$, the skew/closedness property of $J$, essential-spectrum location or gap/coercivity, finiteness of kernel, Fredholm/closed-range properties, and decay of the profile tails — may only be DERIVED-HOLDS, DERIVED-FAILS or OPEN. A premise derived to fail may not be marked ASSUMED. A theorem may be applied in a function space of my choosing only if the report states the space and argues that it is a legitimate energy space for the linearization (finite quadratic energy, consistent with $\sigma(\infty)=1$); the choice of space is itself a structural premise.

## P5. Q2 verdict rule (exactly one verdict)
Apply in order:
1. **PREMISE-FAILURE-IDENTIFIED** if $\mathcal T\neq\emptyset$ and every theorem in $\mathcal T$ has at least one DERIVED-FAILS premise (in every function space in which it was assessed). The report must then state what the finite-box count does not imply.
2. Else **CONTINUUM-COUNT-CONDITIONAL** if some theorem in $\mathcal T$, in a stated function space, has every premise DERIVED-HOLDS or ASSUMED (ASSUMED only as restricted in P4). The report must state the resulting conditional count, list every ASSUMED premise, and state what is not implied (in particular nothing about nonlinear, orbital or asymptotic stability, $l\ge1$, or the foundational hypothesis).
3. Else **OPEN**, with the undecided premises listed.
If $\mathcal T=\emptyset$, Q2 is OPEN.

## P6. Fixed scope and conduct
- Finite-box results (n(K)=1, $S_{\rm dir}<0$, sign agreement with B2's $dQ/d\omega<0$) are cited, not recomputed, and are never treated as continuum evidence without a derived transfer argument.
- No computation is planned. If the optional diagnostic is used, it is a single foreground script ≤5 min, labelled NUMERICAL_OBSERVATION, and it cannot change a premise status.
- No novelty, continuum/nonlinear/orbital/asymptotic stability, or foundational-hypothesis claim.
- This file is hashed into `PREREG_STEP4.sha256.txt` before retrieval and re-hashed unchanged at the end.
