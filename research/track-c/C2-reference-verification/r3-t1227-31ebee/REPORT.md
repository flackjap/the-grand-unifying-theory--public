# C2 r3 (t1227-31ebee) — Source-level check of the Lin & Zeng citations and premise audit of the conditional continuum $l=0$ count

Author: Claude (research-author role), 2026-12-27. Literature-only task: no new physics, no new model assumption, no computation beyond text and locator checks. Review status: to be same-provider reviewed.

**Labels.** [EST] ESTABLISHED (with citation) · [MA] MODEL_ASSUMPTION · [DER] DERIVATION (premises stated) · [CC] CONDITIONAL_CONSTRUCTION · [NUM] NUMERICAL_OBSERVATION (command in §7) · [HYP] HYPOTHESIS · [OQ] OPEN_QUESTION.

**N3 scope sentence.** Every verdict and finding here is about the 19 inventoried sentences of `publication/2026-12/*.md` and the B4k step-4 record, read against arXiv:1703.04016v4 only. The findings concern only the $l=0$ M-FLS energy-space statement (B4K-24/B4K-25) and the finite-dimensional Theorem T identification (B4K-22). They say nothing about M-FLS stability beyond what those entries already state, nothing about other model classes, and nothing for or against the foundational hypothesis.

## 0. Preregistration and amendments

- `PREREG.md` was sealed at 2026-12-27T10:12:04Z (`PREREG.sha256.txt`: PREREG.md `306ae72b…4609`, inventory.py `0c0d0197…96f8`, inventory.csv `6ef6aa95…a6be5a4`), before the first retrieval at 10:12:08Z (`RETRIEVAL_LOG.md` R1). [NUM; §7 C1]
- **Amendments: none.** The inventory, the verdict rules and the premise-audit rules were applied as sealed.
- One disclosed interpretation, made under the sealed rules, not an amendment. PREREG §4 asks for one verdict per premise. P09 ("no hypothesis beyond (H1)–(H3)"), P17 and P18 are evaluation steps of the project, not Lin–Zeng hypotheses. They are audited anyway, so that nothing is left unclassified.

## 1. Question, success and failure conditions

These are restated from `PREREG.md` §1 and §5, which were fixed before retrieval.

- (Q-a) Is every hypothesis, standing assumption and index-term meaning of v4 Theorem 2.3 / (2.10)–(2.13) that the count uses either derived in the B4k record or listed among (A1)–(A4)?
- (Q-b) Does each inventoried sentence say what v4 supports at its locator?
- Success: v4 TeX retrieved and hashed; one verdict per sentence and per premise, with TeX-line locators and quotes; the ledger row added with R9 unchanged; proposals written but not applied; drafts byte-identical.
- Failure: a retrieval failure reported as a verdict, an undisclosed change to the preregistration, or a locator not read this session.

## 2. Source

[EST] Z. Lin, C. Zeng, "Instability, index theorem, and exponential trichotomy for Linear Hamiltonian PDEs", arXiv:1703.04016v4 (2021). TeX source retrieved this session: gzip SHA-256 `f7eae22f…bdb96`, TeX SHA-256 `3456e546…9ec2e`. Publication record (Crossref, retrieved): *Mem. Amer. Math. Soc.* 275, no. 1347, doi:10.1090/memo/1347, published online 2021-12-13. The print year, page count and the Memoir's numbering were not retrieved (the AMS pages were refused by the proxy; an operational gap). All locators below are v4 TeX lines (`RETRIEVAL_LOG.md`).

Source text that the verdicts rely on (quoted from the v4 TeX):

- §2.1 (TeX 800–835): "$X$ is a real Hilbert space … (H1) $J:X^{\ast}\supset D(J)\rightarrow X$ is anti-self-dual, in the sense $J^{*}=-J$. (H2) The operator $L:X\rightarrow X^{\ast}$ is bounded and symmetric … $X=X_{-}\oplus\ker L\oplus X_{+}$, $n^{-}(L)\triangleq\dim X_{-}<\infty$ … (H2.a) $\langle Lu,u\rangle<0$ for all $u\in X_{-}\backslash\{0\}$; (H2.b) there exists $\delta>0$ such that $\langle Lu,u\rangle\geq\delta\Vert u\Vert^{2}$ … for any $u\in X_{+}$. (H3) … $\ker i^{*}_{X_{+}\oplus X_{-}}=\{f\in X^{*}\mid\langle f,u\rangle=0,\forall u\in X_{-}\oplus X_{+}\}\subset D(J)$."
- Remark 2.3 (TeX 896–897): "(H3) is automatically satisfied if $\dim\ker L<\infty$."
- (2.10)–(2.12) (TeX 1213–1235):
  - "$k_r$ be the sum of algebraic multiplicities of positive eigenvalues of $JL$ and $k_c$ … in the first quadrant";
  - "For any purely imaginary eigenvalue $i\mu$ $(0\neq\mu\in\mathbf{R}^{+})$ … $k^{\leq0}(i\mu)=n^{\leq0}(L|_{E_{i\mu}})$, $k_{i}^{\leq0}=\sum_{0\neq\mu\in\mathbf{R}^{+}}k^{\leq0}(i\mu)$";
  - "$k_{0}^{\leq0}=n^{\leq0}(\langle L\cdot,\cdot\rangle|_{E_{0}/\ker L})$".
- Theorem 2.3 (TeX 1245–1261): "Assume (H1)-(H3), we have … (iii) The indices satisfy $k_{r}+2k_{c}+2k_{i}^{\le0}+k_{0}^{\le0}=n^{-}(L)$" (2.13).
- Theorem 2.2 (TeX 1089–1091): "Under assumptions (H1)-(H3), $JL$ generates a $C^{0}$ group $e^{tJL}$ of bounded linear operators on $X$ and there exists a decomposition …".

[DER; premise: the TeX of TeX 1245–1263 as read] Theorem 2.3 has no hypothesis besides (H1)–(H3). In particular it has no compactness, spectral-isolation or non-resonance hypothesis. The "compactness step" in the drafts is the record's route to (H2) (REPORT_STEP4.md:148–155), not a Lin–Zeng hypothesis.

## 3. Sentence verdicts (sealed rules, PREREG §3)

Full rows, with quotes and locators: `data/lab/c2_r3-t1227-31ebee/verdicts.csv`. Totals: SUPPORTED 4 (S04, S05, S09, S11), SUPPORTED-WITH-QUALIFICATION 15, NOT-SUPPORTED 0, NOT-CHECKABLE 0. [DER; premises: the inventory, the sealed rules and the v4 text quoted in §2 and in verdicts.csv]

| ID | file:line | Verdict | v4 locator | Qualification (short) | Proposal |
|---|---|---|---|---|---|
| S01 | REG:673 | SWQ | Thm 2.3, (2.13), TeX 1245–1261 | unversioned (F4) | PC-01a |
| S02 | REG:675 | SWQ | (H1)–(H3) TeX 804–836; Thm 2.3 TeX 1246 | (H1) also a sketch in the record (:166), not disclosed | PC-04a |
| S03 | REG:679 | SWQ | Thm 2.2 TeX 1088–1141 | trichotomy assumes only (H1)–(H3): applies in $\mathbf X$ as far as B4K-24 goes | PC-05a |
| S04 | REG:1045 | SUPPORTED | Thm 2.3, (2.13) | — | — |
| S05 | REG:1047 | SUPPORTED | (H1)–(H3) | — | — |
| S06 | REG:1350 | SWQ | (2.11)–(2.13) | (2.13) counts $k_i^{\le0}$; $=k_i^-$ by nondegeneracy, not stated | PC-03a |
| S07 | REG:1350 | SWQ | (2.11) TeX 1221–1227 | form on $E_{i\mu}$ is (2.11), not (2.12) | PC-02a |
| S08 | REG:1350 | SWQ | (2.11) | as S07; $n^{\le0}$ vs $n^-$ | PC-02b |
| S09 | REG:1352 | SUPPORTED | (H1)–(H3); Remarks 2.2, 2.3 | — | — |
| S10 | REG:1353 | SWQ | (2.11), TeX 1291–1295, Prop 2.1; (2.12) | "Remark 2.15" is in §2.5 (TeX 1939), off-topic | PC-06 |
| S11 | ART:77 | SUPPORTED | Thm 2.3, (2.13) | — | — |
| S12 | ART:81 | SWQ | (H1)–(H3) | as S02 | PC-04c |
| S13 | REP:229 | SWQ | Thm 2.3, (2.13) | unversioned (F4) | PC-01b |
| S14 | REP:230 | SWQ | (2.12), (2.13) | as S06, and unversioned | PC-03b |
| S15 | REP:230 | SWQ | (2.11) | as S07 | PC-02c |
| S16 | REP:268 | SWQ | (H1)–(H3) | as S02 | PC-04b |
| S17 | REP:292 | SWQ | Thm 2.2 | as S03 | PC-05b |
| S18 | REP:1059 | SWQ | (H1)–(H3) | as S02 | PC-04d |
| S19 | REP:1093 | SWQ | Thm 2.2 | as S03 | PC-05c |

(REG = `CLAIMS_REGISTER.md`, ART = `POPULAR_SCIENCE_ARTICLE.md`, REP = `TECHNICAL_REPORT.md`.)

No inventoried sentence misstates the source's content. Every qualification is about precision (version, equation number, a remark number), about an omitted disclosure, or (S03/S17/S19) about an open question that is narrower than stated.

## 4. Premise audit of Theorem 2.3 as used by the count (PREREG §4)

Full rows: `data/lab/c2_r3-t1227-31ebee/premise_audit.csv` (P01–P20). Record = `research/track-b/B4k-krein-index/REPORT_STEP4.md`.

| ID | v4 premise / term | Verdict | Pointer |
|---|---|---|---|
| P01 | $X$ real Hilbert; complexification (TeX 800, 1192–1194) | DERIVED-IN-RECORD | :109, :133 |
| P02 | $J^*$ dual of densely defined $J$; $D(J)$ dense (TeX 784–790, 903) | DERIVED-IN-RECORD (sketch) | :161–166 |
| P03 | (H1) $J^*=-J$ (TeX 805–806) | DERIVED-IN-RECORD (sketch, :166) | :159–166 |
| P04 | (H2) $L$ bounded symmetric (TeX 808–810) | DERIVED-IN-RECORD | :135–141 |
| P05 | (H2) decomposition, $n^-(L)<\infty$ (TeX 810–814) | DERIVED-IN-RECORD (compactness sketch, :155) | :143–155 |
| P06 | (H2.a) (TeX 818–819) | DERIVED-IN-RECORD | :153–155 |
| P07 | (H2.b) uniform positivity (TeX 821–825) | DERIVED-IN-RECORD | :146–147, :153–155 |
| P08 | (H3) (TeX 829–835; Remark 2.3) | DERIVED-IN-RECORD | :154, :157 |
| P09 | no further hypothesis in Thm 2.3 (TeX 1245–1263) | DERIVED-IN-RECORD | :207–224; xp-verify/REPORT.md:80 |
| P10 | $\partial_tu=JLu$ on $X$; eigenvalues of $JL$ in $X$ (TeX 796–800, 1196–1201) | DERIVED-IN-RECORD | :101, :133, :169; xp-verify:80 |
| P11 | $n^-(L)$ of $L=\mathrm{diag}(K,I)$ equals $n^-(K\vert_{\mathbf X_{\rm pos}})$ | DERIVED-IN-RECORD (immediate, not written) | :133, :186 |
| P12 | $k_r$, $k_c$ (2.10) | DERIVED-IN-RECORD (meaning matches) | :186; xp-verify:35 |
| P13 | $k_i^{\le0}$ (2.11): $0\ne\mu>0$, $n^{\le0}$, generalized eigenspace, embedded included | DERIVED-IN-RECORD (meaning matches) | :187; xp-verify:35, :80 |
| P14 | $k_0^{\le0}$ (2.12) on $E_0/\ker L$ | DERIVED-IN-RECORD under (A2), (A3) | :168–183 |
| P15 | identification of $\ker L$ | LISTED-AS-ASSUMPTION (A2) | :169, :220 |
| P16 | nondegenerate quotient; chain stops at length 2 | LISTED-AS-ASSUMPTION (A3) | :175–176, :183, :221 |
| P17 | $S^\infty=dQ/d\omega$ (evaluation) | LISTED-AS-ASSUMPTION (A1) | :172, :180, :219 |
| P18 | corollary premises | LISTED-AS-ASSUMPTION (A4) | :188, :222 |
| P19 | Thm 2.3(i)–(ii) symmetry, used for "none off $i\mathbb R$" | DERIVED-IN-RECORD (a conclusion under (H1)–(H3)) | :188 with :135–166 |
| P20 | $k_i^{\le0}=0$ for $\mu>0$ extended to $\mu<0$ | **UNACCOUNTED** | none for the continuum |

**Answer to (Q-a)** [DER; premises: the v4 text in §2 and the record lines cited]. Every hypothesis of Theorem 2.3 ((H1), (H2) with (H2.a), (H2.b), (H3)) and every standing assumption it depends on (real Hilbert space; $J^*$ as the dual of a densely defined $J$; $\dim\ker L<\infty$ for (H3)) is DERIVED-IN-RECORD. The derivations of (H1) and of the compactness step for (H2) are sketches, as the record itself says. The record uses each index term in (2.10)–(2.12) with its v4 meaning. The evaluation of $k_0^{\le0}$ rests on (A2) and (A3), and of $S^\infty$ on (A1); the corollary rests on (A4). **No hypothesis of Theorem 2.3 is UNACCOUNTED.** One inference step is UNACCOUNTED, the passage from $\mu>0$ to $\mu<0$ (P20). It is not a Lin–Zeng hypothesis.

### Finding F-A (P20, UNACCOUNTED; minor; closable)

- [DER] v4 (2.11) sums only over $0\ne\mu\in\mathbf R^+$ (TeX 1221–1225).
- The record's corollary (REPORT_STEP4.md:188: "every nonzero purely imaginary eigenvalue has positive-definite energy on its generalized eigenspace") also asserts the case $\mu<0$, and so does `TECHNICAL_REPORT.md:269`. No argument for this is written for the continuum. The conjugation remark at REPORT_STEP4.md:71 concerns Theorem T's finite matrices.
- Closing argument [DER; premises: $J$, $L$ real (REPORT_STEP4.md:133); complexification as in v4 TeX 1192–1194]:
  - $u\mapsto\bar u$ maps $E_{i\mu}$ antilinearly and bijectively onto $E_{-i\mu}$;
  - $\langle L\bar u,\bar u\rangle=\overline{\langle Lu,u\rangle}=\langle Lu,u\rangle$;
  - hence $k^{\le0}(-i\mu)=k^{\le0}(i\mu)$.
- With this line the corollary's statement holds as written. Affected: `TECHNICAL_REPORT.md:269`, B4K-25 (`CLAIMS_REGISTER.md:676`), and `POPULAR_SCIENCE_ARTICLE.md:81` (the sentence on nonzero purely imaginary eigenvalues). Proposals PC-07 and PC-08.
- The finding does not change the count, any verdict label or any Kind.

### Finding F-B (register wording; outside the grep inventory)

- [DER; premises: v4 (2.11)–(2.12) as quoted; REPORT_STEP4.md:183, :188] B4K-25's register Claim cell (`CLAIMS_REGISTER.md:676`, which does not name Lin–Zeng and so is not in the inventory) reads "no purely imaginary eigenvalue with nonpositive Krein signature".
- It drops the "nonzero" that the record, the report (line 269) and the article use.
- Under (A4), $k_0^{\le0}=1$: the form on $E_0/\ker L$ is negative. So the literal register wording includes $\lambda=0$, which the count does not exclude.
- Proposal PC-08. The same cell treats the zero eigenvalue separately ("The zero-mode term comes from the generalized kernel …"), which shows the intended meaning. This is a wording defect, not a claim defect.

### Other observations (not findings against the drafts)

- **O1** [DER; premise: v4 TeX 1088–1091] Theorem 2.2 (exponential trichotomy) assumes only (H1)–(H3). OQ-5's "whether Lin–Zeng's exponential trichotomy … applies" is therefore already answered at the linear level, conditional on B4K-24 (PC-05). What the trichotomy's bounds imply for M-FLS is **[OQ]** and is not assessed here.
- **O2** [DER; premises: v4 TeX 1631–1658 as printed] In v4's GSS comparison, the displayed cases for $n_0$ (TeX 1646–1652: $n_0=0$ if $\frac{d}{dc}P<0$, $1$ if $>0$) appear reversed relative to:
  - the identity $\langle L\partial_cu_c,\partial_cu_c\rangle=\langle DP(u_c),\partial_cu_c\rangle=\frac{d}{dc}P$, from TeX 1638;
  - the source's own conclusion two sentences later ("stable if $\frac{d}{dc}P\le0$", TeX 1656–1657), which with $n^-(L)=1$ requires $k_0^{\le0}=1$ when $\frac{d}{dc}P<0$.
  - No draft and no record relies on this display. The record computes $k_0^{\le0}=[S^\infty<0]$ directly from (2.12) (REPORT_STEP4.md:179–183), which agrees with the identity above. This is recorded as a reading note, not asserted as an erratum (confidence medium; the Memoir version was not checked).
- **O3** The labels collide. v4 §2.5 has its own assumptions "(A1)–(A3)" (TeX 1788–1794, perturbation hypotheses), distinct from the project's (A1)–(A4). No inventoried sentence confuses them. A future edit that cites v4 §2.5 should rename one set.
- **O4** [EST; v4 TeX 2050–2055] v4 §2.6 itself names the failure of (H2.b) for $-\Delta+a(x)$ on $H^1$ and suggests "$\dot H^1$ instead of $H^1$". This agrees with the record's choice of $\dot H^1$ for the massless channel (REPORT_STEP4.md:146–147). It is context, not evidence that the record's derivation is complete.

## 5. Ledger row and checker comparison

- The row `LinZeng2017` was added to `publication/2026-12/REFERENCES.md`, after BJK2012. It has 6 cells, like the header. It is marked "Content checked, 2026-12-27 (C2 r3, task t1227-31ebee; same-provider reviewed)", with exact TeX-line locators. Its Cited-by cell is "—", the same convention as BJK2012: no register Source cell names the key in backticks.
- [NUM; §7 C4–C6] Register checker, on scratch copies:
  - before: `RESULT: FAIL (24 problems)`, exit 1;
  - after: the same, with the identical 24 FAIL lines;
  - the complete diff is two lines: `reference_keys=10` → `11`, and the REFERENCES.md hash `cee14ffc…af6a` → `e297d239…f11d`.
- [NUM] Article checker: `RESULT: PASS (0 failures)` and `body word count: 4992`, byte-identical output before and after.
- [NUM] run_controls.py: byte-identical output. 51 of 52 controls REJECTED (ok); only C33 is NOT DISCRIMINATING; `ALL CONTROLS REJECTED: NO`, exit 1, both before and after (the pre-existing C33 status).
- Details: `data/lab/c2_r3-t1227-31ebee/checker_comparison.txt`.
- [NUM; §7 C7] The drafts are byte-identical before and after (`data/lab/c2_r3-t1227-31ebee/input_sha256.txt`).

## 6. Model-assumptions register (neutrality standard §3)

This task introduces no model. It assesses the literature premises of an existing one.

### Model assumptions register — $l=0$ M-FLS linearization in the energy space (REPORT_STEP4.md §3–§4, as assessed here)
| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Two continuous fields $(\sigma,\psi)$ (M-FLS); not assessed here | `IMPOSED` | REPORT_STEP4.md:99–103 (from B4s) |
| Mathematical model | Linearization $\ddot X+G\dot X+KX=0$ about the nodeless radial background, $0<\omega<1$; first-order form $\partial_ty=JLy$, $L=\mathrm{diag}(K,I)$ | `IMPOSED` (model) + `DERIVED` (Hamiltonian form, :133) | REPORT_STEP4.md:101, :133 |
| Function space | $\mathbf X=H^1_{\rm rad}\times H^1_{\rm rad}\times\dot H^1_{\rm rad}\times(L^2_{\rm rad})^3$ | `IMPOSED` (choice of space; OQ-6 asks whether the count depends on it) | REPORT_STEP4.md:107–111 |
| Literature theorem | Lin–Zeng v4 Theorem 2.3 under (H1)–(H3) | `INHERITED` ([EST], v4 TeX 1245–1261) | this report §2 |
| (H1)–(H3) in $\mathbf X$ | Derived (sketches for (H1) and for the compactness step) | `DERIVED` | REPORT_STEP4.md:132–166 |
| (A1) | background $C^1$ in $\omega$ | `IMPOSED` (background MA) | REPORT_STEP4.md:219 |
| (A2)–(A4) | kernel = phase mode; $S^\infty\ne0$; $n^-=1$, $dQ/d\omega<0$ | `UNKNOWN / NOT ESTABLISHED` (assumed) | REPORT_STEP4.md:220–222 |
| Discretization / regulator / boundary | None (continuum statement) | `NOT APPLICABLE` | — |
| Other numerical choices | None; text and locator checks only | `NOT APPLICABLE` | — |
| Excitation ladder X0–X5 | X0: radial ($l=0$) restriction imposed · X1: background existence taken from B-series, not assessed · X2: not assessed · X3: linear spectral count only, CONDITIONAL on (A1)–(A4), no dynamical evidence · X4: NOT ESTABLISHED ($l\ge1$ not covered) · X5: NOT APPLICABLE | mixed | B4K-25 |
| Geometric facets | dimensionality, background $\mathbb R^{1,3}$: `IMPOSED`; no geometric facet is assessed here | `IMPOSED` | — |
| Result type | Literature verification of a CONDITIONAL_CONSTRUCTION's premises | | |
| Scope sentence (N3) | "This result holds for the 19 inventoried sentences and for the $l=0$ M-FLS energy-space count read against arXiv:1703.04016v4, under the record's (A1)–(A4); it says nothing about other model classes or the foundational hypothesis." | | |

## 7. Commands (reproduction)

Run from the repository root unless noted. Scratch outputs are under `data/lab/scratch/` and are not integrated.

- C1 `python3 -I -B research/track-c/C2-reference-verification/r3-t1227-31ebee/inventory.py data/lab/c2_r3-t1227-31ebee/inventory.csv`: 19 sentences from 16 citing lines; 4 raw hits excluded. Then `shasum -a 256` on PREREG.md, inventory.py and inventory.csv gives `PREREG.sha256.txt`.
- C2 `curl -sS -L -o data/lab/scratch/lz_dl/src.bin https://arxiv.org/e-print/1703.04016v4`, then `gunzip -c … > data/lab/scratch/lz_dl/x/lz.tex` and `shasum -a 256`. Also `curl` of `https://arxiv.org/abs/1703.04016v4` and `https://api.crossref.org/works/10.1090/memo/1347`.
- C3 `python3 -I -B research/track-c/C2-reference-verification/r3-t1227-31ebee/lz_numbers.py data/lab/scratch/lz_dl/x/lz.tex 2`: the §2 numbering table in RETRIEVAL_LOG.md.
- C4 `rsync -a --exclude data/lab/scratch --exclude .lab ./ data/lab/scratch/tree_before/` (before the row), and the same to `tree_after/` (after the row).
- C5 In each copy: `python3 -I -B sim/lab/d1_register/check_register.py`, `python3 -I -B sim/lab/d3_article/check_article.py`, `python3 -I -B sim/lab/d3_article/run_controls.py`. Then `diff` of the outputs (checker_comparison.txt).
- C6 `grep -F -c -- "<old text>" publication/2026-12/<file>` for every "old" string in PROPOSED_CORRECTIONS.md: each gives 1.
- C7 `shasum -a 256` of the three drafts and REFERENCES.md, before and after (input_sha256.txt).
- C8 On a scratch copy of the final tree: `make verify`, `make replay-check`, `make stage0-verify`. Summary lines are in `docs/lab/C2_R3_REPORT.md`.

## 8. Negative results and limits

- No NOT-SUPPORTED and no NOT-CHECKABLE verdict was reached. This is a result of the check, not an assumption.
- No hypothesis of Theorem 2.3 is UNACCOUNTED. The only UNACCOUNTED item, P20, is a one-line inference step.
- [OQ] Memoir numbering, print year and pages: not retrieved (proxy refusal). Whether the Memoir's Theorem/Equation numbers match v4 is unknown.
- [OQ] The 2026-12-14 retrieval claimed in S07 cannot be checked from here. This session's retrieval is 2026-12-27.
- Not done: a re-derivation of the record's (H1)–(H3) arguments (the task forbids it). The sketches stay sketches, and nothing here upgrades them.
- Not read: v4 §1 and §§3–9 (proofs, applications).
