# Independent Verification Protocol — B4k Step 5 Remaining Entries (W1–W5)

## Question

Do the step-5 statements that `TECHNICAL_REPORT.md` §3.17 cites, and that are not yet independently verified, follow from their stated premises? Specifically:
1. (B4K-39) Do the certified finite-difference $\ell=0$ counts transfer to the continuum Dirichlet-ball count $n^-(K_R)$, or to $n^-(K|_{X_{\mathrm{pos,rad}}})$, in no direction by a derived argument because of gaps G1–G3, and does it follow that the upper bound is the irreducible assumed content of (A4) relative to Dirichlet-box evidence?
2. (B4K-40) Are continuum-background Dirichlet balls kernel-blind in the $v$ channel ($\lambda_1(K_R^V) > 0$ for every $R$)?
3. (B4K-41) Under the exterior positivity condition (E) at $R \ge R_{\mathrm{ext}}(\theta)$, does $n^-(K_{\mathrm{UW}}) + \dim\ker K_{\mathrm{UW}} \le n^{\le 0}(q^{\mathrm{UW}}_{\mathrm{Rob},\theta,R})$ follow from the exact $\ell=0$ UW quadratic form, and does the corollary $(C_{\mathrm{Rob}}) \Rightarrow n^- = 1$ and (A2) follow?
4. (B4K-43, B4K-44) Are the heuristic (B4K-43) and open question (B4K-44) classified and worded without overstatement, without using the heuristic as a derivation in §3.5 or §3.17?
5. (B4K-42) Does re-running the committed step-5 script (without modifying committed files) and an independent numerical recomputation on at least one exported matrix ($r_{\max}=40$) reproduce the committed step-5 numbers in `data/lab/b4k/step5/results.csv`?

## Verification Items

- **W1 (B4K-39 — `REPORT_STEP5.md` §3.4, claims C5, C6):** Inspect `sim/lab/b4s/b4s_spectral.cpp` (`buildD` and `build_mfls`) to confirm or refute G1 (non-variational 4th-order nodal FD with an odd-reflection ghost), G2 (box-solved background with a linear exterior ghost for $r\sigma$), and G3 (non-nested boxes: last-diagonal ghost and re-solved background), citing exact source lines. Verify whether "no direction" and "the upper bound is the irreducible assumed content of (A4) relative to Dirichlet-box evidence" follow from §3.1–3.2 and G1–G3.
- **W2 (B4K-40 — `REPORT_STEP5.md` §3.6, claim C7):** Independently derive $\lambda_1(K_R^V) > 0$ for every $R > 0$ from $K_V = L_\omega \ge 0$, $\ker K_V = \operatorname{span}\{f\}$, and $f > 0$ on $\partial B_R$, and check the stated consequence for kernel counts.
- **W3 (B4K-41 — `REPORT_STEP5.md` §3.5, claim C8):** Re-derive every step against the exact $\ell=0$ UW quadratic form taken from the B4s operator definition:
  - exact UW density and pointwise AM–GM bound with exact coefficients;
  - conditions $\sigma_0^2 > \omega^2$ and $V_- \le \theta/(4r^2)$ in (E);
  - both 1-D inequalities $\int_R^\infty r^2 w'^2\,dr \ge \tfrac{1}{4}\int_R^\infty w^2\,dr$ and $\int_R^\infty r^2 w'^2\,dr \ge R\,w(R)^2$ with complete proofs;
  - the $\theta$-split;
  - strict positivity of the exterior remainder for nonzero exterior data (explicitly checking whether strict inequality in (E) is required, the zero-interior case, and the $u$ component);
  - injectivity of the restriction map;
  - well-posedness / coercivity / form-boundedness of the Robin form on $H^1(B_R)^2$ (including radial test-function density / Sobolev facts, either proved inline or backed by verified retrieved sources);
  - final counting inequality $n^-(K_{\mathrm{UW}}) + \dim\ker K_{\mathrm{UW}} \le n^{\le 0}(q^{\mathrm{UW}}_{\mathrm{Rob},\theta,R})$;
  - corollary $(C_{\mathrm{Rob}}) \Rightarrow n^- = 1$ and (A2) combining §3.3a and §3.0.
- **W4 (B4K-43 and B4K-44):** Audit `REPORT_STEP5.md` (especially §3.5 and §3.17 draft lines) and `TECHNICAL_REPORT.md` §3.17 to verify that B4K-43 is labelled `HYPOTHESIS` and never used as a derivation, and that B4K-44 (`OPEN_QUESTION`) is worded without overstatement.
- **W5 (B4K-42):** Re-run the committed step-5 script (directing any outputs to `$LAB_SCRATCH` or checking without altering committed files) and independently recompute, for at least one exported matrix ($r_{\max} = 40$), the negative eigenvalue, the inertia count below the stated shift, and the phase-mode eigenvalue using a separately written script (e.g., `numpy`/`scipy` symmetric eigensolver plus independent $LDL^T$ inertia count). Compare against `data/lab/b4k/step5/results.csv`. Tolerances: exact integer match for inertia counts (`Δcount = 0`); eigenvalue agreement within $|\Delta \lambda| \le 10^{-10}$ (or machine-precision diagnostic reported if larger).

## Verdict Rule

Assign each item W1–W5 exactly one verdict, using the first applicable rule in this order (identical to `xp-verify/PROTOCOL.md`):

1. `NOT-CHECKED` if an operational failure or unavailable evidence prevents completion of the item.
2. `ERROR-FOUND` if a substantive assertion is false as written under its stated premises, including a wrong theorem formula or false normalization equality.
3. `MISSING-PREMISE` if the conclusion can be retained by adding an assumption or proving an unestablished obligation.
4. `CONFIRMED-WITH-CORRECTION` if the mathematical assertion follows and only a locator, notation, or exposition correction is required.
5. `CONFIRMED` if the assertion follows as written.

## Success and Failure Conditions

- **Success:** This protocol and its SHA-256 are frozen before checking begins; each of W1–W5 receives one independently justified verdict; all substantive statements carry epistemic/methodological classification labels (`ESTABLISHED`, `MODEL_ASSUMPTION`, `DERIVATION`, `CONDITIONAL_CONSTRUCTION`, `NUMERICAL_OBSERVATION`, `HYPOTHESIS`, `OPEN_QUESTION`); W1 cites exact lines of `sim/lab/b4s/b4s_spectral.cpp`; W3 writes out the full UW density, AM–GM coefficients, both 1-D proofs, strict exterior positivity analysis (strict vs non-strict in (E), zero-interior case, $u$ component), and counting argument; every adverse verdict includes exact `file:line` locators in `REPORT_STEP5.md` and `TECHNICAL_REPORT.md` §3.17 plus minimal proposed wording repairs (proposals only, no edits); W5 reproduces and independently checks the $r_{\max}=40$ case with exact commands and comparison table; all pinned hashes are unchanged at start and end; `make verify` passes; an N3 scope sentence and model-assumptions register are included.
- **Failure:** Editing this protocol after checking begins; reassigning a verdict without a recorded reason; modifying any file outside `scope_paths`; offering numerical evidence as support for a continuum premise or `(C_Rob)`; evaluating or quantifying `(C_Rob)`, $R_*$, $R_{\mathrm{ext}}$, or $\theta$; opening any new derivation question beyond W1–W5; citing an invented reference or marking an unretrieved source `verified: true`; claiming a register promotion or generalizing a model-specific finding to the foundational hypothesis; failing `make verify` or exceeding patch limits; reporting an operational failure as a scientific verdict instead of `NOT-CHECKED`.

## Independence and Scope Boundaries

- Prior review records of the step-5 task remain unread.
- `research/track-b/B4k-krein-index/xp-verify/REPORT.md` (already merged) may be used as context for premises verified there (V6–V8).
- No register status is changed; no edits are made to `REPORT_STEP5.md`, `CLAIMS_REGISTER.md`, `TECHNICAL_REPORT.md`, or `data/lab/b4k/step5/*`.

## Pinned Artifacts (SHA-256)

```
e79011038501aff323ee508df35f5043025f082e3906abee74bf1f0769becadb  research/track-b/B4k-krein-index/REPORT_STEP5.md
2404ca47c6c7ae1b8c2190000e3ec4a0988d91892fce2b5550a7cd258926de88  research/track-b/B4k-krein-index/PREREG_STEP5.md
b49cf5de7a39b410f0b096d2fe2a97a949732d00913cd36b259e8dadbb34d1b0  data/lab/b4k/step5/results.csv
```
