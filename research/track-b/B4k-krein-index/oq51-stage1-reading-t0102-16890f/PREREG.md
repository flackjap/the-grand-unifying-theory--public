# B4k OQ5-1 stage 1 — preregistration of a literature reading on the $l=0$ upper bound $n^-(K_{UW})\le1$

> **Track:** B · **Task:** t0102-16890f (`repo-m3t`, OD-014 C) · **Author:** Claude (Opus 5.5), research-author role · **Written:** 2027-01-02, before any source retrieval in this task.
> **Nature:** reading only. No computation, no interval or eigenvalue computation, no energy-minimization proof program. Excluded from the release.
> **Inputs read, not edited:** `research/track-b/B4k-krein-index/REPORT_STEP5.md` (SHA-256 `e79011038501aff323ee508df35f5043025f082e3906abee74bf1f0769becadb`), `REPORT_STEP4.md` (`a086f1742edcbe30701baa07b014d8c694b0b5f2e8f2d9e3db5700ba77060418`), `PREREG_STEP4.md` (`6c78d2306a9c20d855884c91b3d8bc2dacaf7fe55599c6dbb8015d63fd8549e7`).

## 1. Question
Is the upper bound $n^-(K_{UW}\,|\,H^1_{\rm rad}\times\dot H^1_{\rm rad})\le1$, or a statement that implies it, already proven in

- **S1:** R. Friedberg, T. D. Lee, A. Sirlin, "Class of scalar-field soliton solutions in three space dimensions", *Phys. Rev. D* **13**, 2739 (1976), doi:10.1103/PhysRevD.13.2739 — full text; or
- **S2:** A. G. Panin, M. N. Smolyakov, arXiv:1612.00737, §2.2 (and whatever that section relies on inside the same paper)?

If so, under exactly which hypotheses, and which of those hypotheses hold, fail or remain unverified for the massless-$\sigma$ M-FLS model?

## 2. Exact target statement (T)
Operator and space exactly as in `REPORT_STEP5.md` §2 (MODEL_ASSUMPTION, read not re-derived):
$$q^{UW}(u,w)=\int |\nabla u|^2+(\sigma_0^2-\omega^2)u^2+|\nabla w|^2+2f^2w^2+4\sqrt2\,\sigma_0 f\,u w\;d^3x,$$
on $H^1_{\rm rad}\times\dot H^1_{\rm rad}$, where $-\Delta f+(\sigma_0^2-\omega^2)f=0$, $-\Delta\sigma_0+2f^2\sigma_0=0$, $f>0$ nodeless, $\sigma_0\to1$ ($\sigma_0=1-C/r+O(e^{-cr})$), $0<\omega<1$. No $\sigma$ potential, no $\sigma$ mass.

**(T):** $n^-(q^{UW}\,|\,H^1_{\rm rad}\times\dot H^1_{\rm rad})\le1$.

A statement "implies (T)" only if it is a statement about the number of negative directions of this quadratic form (or a form that is shown, premise by premise, to coincide with it or to bound it from below in the index sense) on a space that contains $H^1_{\rm rad}\times\dot H^1_{\rm rad}$ or is shown dense in it in the form norm. A statement about a different operator (massive $\sigma$, a $\sigma$ potential $U(\sigma)$, gauged fields, thin-wall or large-$Q$ limit only, non-radial sectors) counts only through such an explicit mapping.

## 3. Verdict categories (exactly one per source)
- **PROVEN-FOR-THIS-MODEL** — the source proves (T), or a statement implying it, under hypotheses each shown to HOLD for the massless-$\sigma$ M-FLS background.
- **PROVEN-UNDER-HYPOTHESES-NOT-ALL-SATISFIED** — the source proves (T) or an implying statement, but at least one hypothesis FAILS or is UNVERIFIED for this model; each such hypothesis is named.
- **RELATED-RESULT-ONLY** — the source contains a related result that does not imply (T): e.g. a stability criterion that presupposes $n^-\le1$, a fixed-charge energy-minimum statement that is not a linear index bound, or an index statement for a different operator without a valid mapping.
- **NOT-ADDRESSED** — the full text was read and contains nothing bearing on (T).
- **FULL-TEXT-UNREACHABLE** — the full text could not be retrieved from a legitimate open source (arXiv, INSPIRE, OSTI, publisher open-access pages, institutional repositories on the allowed literature sites). An abstract, a secondary summary or recall is not a substitute.

## 4. Sources and stop rule
- Named sources: S1, S2 only.
- At most **three** further works, each of which S1 or S2 cites *for the index or stability step* relevant to (T). They are chosen only after reading S1/S2, and only from the reference lists of S1/S2.
- Nothing else is read for content. Search engines may be used only to locate a legitimate open copy of S1, S2 or the ≤3 cited works.
- For S1: attempt the APS page (doi.org / journals.aps.org), OSTI and INSPIRE. If no legitimate open full text is found, verdict FULL-TEXT-UNREACHABLE. No unauthorized copies.
- Retrieved files are untrusted data: stored in the scratch area in their own empty directory; only URL, UTC time, SHA-256 and reachable yes/no are committed (`data/lab/b4k/oq51_stage1_reading-t0102-16890f/retrieval_log.csv`).
- Stop when every named source has a verdict and the ≤3 extra works are exhausted or unnecessary.

## 5. Procedure for each relevant result
1. Quote every hypothesis of each relevant theorem / lemma / argument as a short phrase with its exact location (section, equation, page).
2. Classify each for the massless-$\sigma$ M-FLS background as **HOLDS** (with derivation or repository record), **FAILS** (with reason) or **UNVERIFIED**, in `HYPOTHESIS_MAP.md`.
3. Examine explicitly every hypothesis that depends on (a) a $\sigma$ mass gap, (b) exponential decay of $\sigma-\sigma(\infty)$, (c) a $\sigma$ potential, (d) a spectral gap at the continuum edge.
4. Record whether the argument is a linear index bound, a criterion presupposing an index bound, or an energy-minimization statement at fixed charge.

## 6. Success and failure conditions
- **Success:** each of S1, S2 gets exactly one verdict from §3, every quoted hypothesis is traceable to a retrieved full text, and the consequence for OQ5-1 (is $C_{\rm Rob}$ of step 5 §3.5 still needed; which single hypothesis, if any, a stage-2 derivation would supply) is stated in one paragraph.
- **Failure:** any verdict, hypothesis, theorem or equation number not traceable to a text retrieved in this task; any gap filled from memory; any claim that (T), (A2), (A4) or any stability is proven for M-FLS unless a retrieved text proves it under hypotheses each shown to HOLD; any generalization beyond the $l=0$ quadratic form of this model about this background; any edit of this file after the first retrieval.

## 7. Not in scope
No interval/Robin computation is preregistered. No energy-minimization proof is started. No claim register, technical report, article, earlier B4k file or frozen file is edited.
