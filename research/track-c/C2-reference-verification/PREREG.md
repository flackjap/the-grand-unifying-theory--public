# C2 r1 — Pre-registration: content-level reference verification

> **Track:** C · **Task:** C2 r1 (literature and derivation only) · **Author:** Claude (Opus 5.5), research-author role · **Written:** 2026-12-12T11:52Z, before any retrieval in this session.
> No simulation is run. No claim text, status or register entry is changed. Register implications go to `PROPOSED_REFERENCE_CHANGES.md`.

## 1. Questions

- **Q-A.** Do the six register-carrying works state what the drafts and the claims register use them for, under hypotheses that the project's setting meets?
- **Q-B.** Which exactly identifiable, retrieved sources support the 12 `[ESTABLISHED: ref needed]` statements in `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md`?
- **Q-C.** Does the LPS2018 field map ($X=\sigma$, $Y=\sqrt2 f$, $\mu=0$, $m=1$) reproduce the B1/B2 stationary equations and the stated factor-2 relations for $E$ and $Q$, and an identical tail coefficient $C$?

## 2. Source list and priority order (stopping rule: at most 16 sources)

Register-carrying works first (P1–P6), then article statements (P7–P16). Retrieval stops after 16 distinct sources have been attempted, or when the time budget requires it; whichever comes first. A source not attempted is recorded as NOT-RETRIEVED (not attempted).

| Priority | Key / candidate | Identifier | Cited use to check |
|---|---|---|---|
| P1 | Giulini2018 | arXiv:1808.09320 | Laue's theorem and its fall-off hypotheses (C1A-02; article §39) |
| P2 | LevinRubakov2011 | arXiv:1010.0030 | Large-charge estimate, normalisation (B2-15, B2-43) |
| P3 | Deser1970 | arXiv:gr-qc/0411023 | Self-coupling of massless spin 2 gives Einstein nonlinearities (B6-21; article §67) |
| P4 | BJK | arXiv:1207.3764 | Index theorem `thm:index`, pencil conventions, constraint matrix (B4K-22) |
| P5 | Lin–Zeng | arXiv:1703.04016 | (H1)–(H3), Remarks 2.2–2.3, Theorem 2.3, eq. (2.13) (B4K-22, B4K-24, B4K-25) |
| P6 | LPS2018 | arXiv:1805.11929 | Eqs. (1), (4), (6)–(8), (10), in-text $C=\sqrt{Q/2}$ (B1-13, B2-15, B2-43) |
| P7 | Derrick 1964 (or a retrievable secondary source stating Derrick's argument) | doi:10.1063/1.1704233 | article: Derrick scaling |
| P8 | Coleman 1985, "Q-balls" | doi:10.1016/0550-3213(85)90286-X | article: Q-balls, internal phase rotation, conserved charge |
| P9 | A retrievable review of non-topological solitons (candidate: Nugaev–Shkerin, arXiv:1905.05146) | arXiv id as found | article: Derrick, escape routes, Q-balls, slope criterion |
| P10 | Vakhitov–Kolokolov 1973 | doi:10.1007/BF01031343 | article: slope criterion |
| P11 | A retrievable GW review (candidate: Flanagan–Hughes, arXiv:gr-qc/0501041) | arXiv id | article: GW as ripple of geometry, two polarisations, spin 2 |
| P12 | A retrievable source for "particles are excitations of quantum fields" (candidate: Wilczek, arXiv:hep-th/9803075) | arXiv id | article: particles as field excitations |
| P13 | A retrievable source for "a scalar field has spin 0" | as found | article |
| P14 | A retrievable source for sound as a wave in a medium | as found | article |
| P15–P16 | Reserve (one retry each for failed P1–P6 via an alternative mode) | — | — |

Allowed retrieval modes: arXiv abstract page, arXiv HTML, arXiv `e-print` TeX source, publisher abstract page, PDF text if extractable. Every attempt, including failures, is logged in `RETRIEVAL_LOG.md`.

## 3. Verdict categories (Q-A, Q-B)

- **SUPPORTS** — the cited statement is read in the retrieved text, and every source hypothesis needed for the cited use is met by the project's setting, or the use is a pure literature attribution needing no hypothesis check.
- **SUPPORTS-WITH-QUALIFICATION** — the statement is in the source, but a hypothesis is not met as stated, cannot be decided from the source, or the cited locator/normalisation differs; the qualification is stated.
- **DOES-NOT-SUPPORT** — the retrieved text does not contain the cited statement, or contradicts it, or a necessary hypothesis is demonstrably not met and no alternative route is in the source.
- **NOT-RETRIEVED** — the relevant text was not read in this session (whatever the reason). This is a retrieval outcome, not a finding about the source.
- Q-B only: **NO-SUITABLE-SOURCE-FOUND** — no candidate within the stopping rule was retrieved and checked.

Hypothesis checks use: HOLDS / FAILS / UNDECIDED-FROM-SOURCE / HOLDS-UNDER-PROJECT-PREMISE (named).

## 4. Ledger rule

`publication/2026-12/REFERENCES.md` may change **only** in the Verified column of existing keys, and only to "content checked" where the cited statement was read in a source retrieved in this session. New keys and register qualifications go to `PROPOSED_REFERENCE_CHANGES.md`.

## 5. Success / failure conditions

As in `.lab/TASK.json` (success: PREREG first; six verdicts with locators and hypothesis checks; LPS map derivation or discrepancy; 12 article statements dispositioned; ledger edits limited as above; every statement classified; `make verify` passes. Failure: any invented reference/locator; any unretrieved source marked verified; softened mismatch; edits to register/report/article/frozen files; writes outside scope).
