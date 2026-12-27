# C2 r3 (t1227-31ebee) — Proposed corrections (NOT APPLIED)

None of these proposals has been applied. `TECHNICAL_REPORT.md`, `POPULAR_SCIENCE_ARTICLE.md` and `CLAIMS_REGISTER.md` are byte-identical to their pre-task state (hashes in `data/lab/c2_r3-t1227-31ebee/input_sha256.txt`). Each "old" string occurs exactly once in its file (checked with `grep -F -c`, see `REPORT.md` §7). No proposal changes a Kind, Status, Reviews or Scope cell, or a verdict label. Applying a proposal to the register needs a later task that runs the register checker's mapping procedure, because Claim cells are machine-checked.

v4 locators are TeX lines of the decompressed arXiv:1703.04016v4 source (TeX SHA-256 `3456e546…9ec2e`, `RETRIEVAL_LOG.md`).

---

### PC-01 — Version pin (t1218-b9a6ae F4) [sentences S01, S13, S14]

Premise: the cited numbering (Theorem 2.3, (2.12), (2.13)) was checked in v4 only (`RETRIEVAL_LOG.md`). No equivalence across versions or with the Memoir is assumed (F4: "Pin that citation to arXiv:1703.04016v4, Theorem 2.3, equation (2.13), to preserve the checked numbering", `research/track-d/D2-s3b4k-xverify-t1218-b9a6ae/VERIFICATION.md:91`).

- **PC-01a** `CLAIMS_REGISTER.md:673` (B4K-22 Claim)
  - old: ``T also follows from Lin & Zeng (`arXiv:1703.04016`, `Theorem 2.3`, `eq. (2.13)`).``
  - new: ``T also follows from Lin & Zeng (`arXiv:1703.04016v4`, `Theorem 2.3`, `eq. (2.13)`).``
- **PC-01b** `TECHNICAL_REPORT.md:229`
  - old: ``and T also follows from Lin & Zeng (`arXiv:1703.04016`, `Theorem 2.3`, `eq. (2.13)`).``
  - new: ``and T also follows from Lin & Zeng (`arXiv:1703.04016v4`, `Theorem 2.3`, `eq. (2.13)`).``
- **PC-01c** `TECHNICAL_REPORT.md:230` (merged with PC-03b below)

### PC-02 — Equation locator for the form on $E_{i\mu}$ [S07, S08, S15]

Premise: in v4 the energy-form index on the generalized eigenspace of a nonzero imaginary eigenvalue is defined in (2.11) (`E:ki`, TeX 1221–1227: "$k^{\leq0}(i\mu)=n^{\leq0}(L|_{E_{i\mu}})$"). (2.12) (`defn-k-0`, TeX 1228–1235) is the zero-eigenvalue index on $E_0/\ker L$. A Jordan chain at $i\mu\ne0$ is governed by (2.11) and (2.13), not by (2.12).

- **PC-02a** `CLAIMS_REGISTER.md:1350` (r7 note on B4K-22)
  - old: ``Lin–Zeng `arXiv:1703.04016v4` (2.12)–(2.13), both retrieved as TeX source on 2026-12-14``
  - new: ``Lin–Zeng `arXiv:1703.04016v4` (2.11)–(2.13), both retrieved as TeX source on 2026-12-14``
- **PC-02b** `CLAIMS_REGISTER.md:1350`
  - old: ``the operative count there is the first-order energy form on $E_{i\mu}$, as in Lin–Zeng (2.12)–(2.13).``
  - new: ``the operative count there is the first-order energy form on $E_{i\mu}$, as in Lin–Zeng (2.11) and (2.13).``
- **PC-02c** `TECHNICAL_REPORT.md:230`
  - old: ``as in BJK's own first-order definition and Lin & Zeng (2.12)–(2.13), and an exact finite control``
  - new: ``as in BJK's own first-order definition and Lin & Zeng (2.11) and (2.13), and an exact finite control``

### PC-03 — $k_i^{\le0}$ versus $k_i^-$ in "the full count is (2.13)" [S06, S14]

Premise: v4 (2.13) (TeX 1259) counts $k_i^{\le0}$, the nonpositive dimensions (TeX 1187–1190). It equals the negative index $k_i^-$ only under nondegeneracy (Remark 2.10, TeX 1280–1289). For Theorem T's finite matrices, nondegeneracy is derived in the record ("$k_i^{\le0}=k_i^-$, because $\mathcal E$ is nondegenerate on each $\mathcal G(i\mu)$ (T, Lemma 3(iii))", `research/track-b/B4k-krein-index/REPORT_STEP4.md:90`). It also follows from v4 Proposition 2.3(i) (TeX 1465–1470) for isolated eigenvalues.

- **PC-03a** `CLAIMS_REGISTER.md:1350`
  - old: ``With the energy form, the full finite-dimensional count is Lin–Zeng `arXiv:1703.04016v4` (2.13), with the zero term from (2.12), as in XP V1.``
  - new: ``With the energy form, the full finite-dimensional count is Lin–Zeng `arXiv:1703.04016v4` (2.13), with the zero term from (2.12) and $k_i^{\le0}=k_i^-$ because the energy form is nondegenerate on each finite-dimensional $E_{i\mu}$ (`research/track-b/B4k-krein-index/REPORT_STEP4.md:90`), as in XP V1.``
- **PC-03b** `TECHNICAL_REPORT.md:230` (includes PC-01c)
  - old: ``The full count with the energy form is Lin & Zeng `eq. (2.13)`, with the zero term from (2.12).``
  - new: ``The full count with the energy form is Lin & Zeng (`arXiv:1703.04016v4`) `eq. (2.13)`, with the zero term from (2.12) and $k_i^{\le0}=k_i^-$ because the energy form is nondegenerate on each finite-dimensional $E_{i\mu}$ (`research/track-b/B4k-krein-index/REPORT_STEP4.md:90`).``

### PC-04 — Disclose that the (H1) derivation is also a sketch [S02, S12, S16, S18]

Premise: the record marks (H1) "**DERIVED-HOLDS** (sketch; confidence medium-high: the domain bookkeeping is standard but written briefly)" (`REPORT_STEP4.md:166`). Its compactness step is separately marked a sketch (`:155`). The drafts disclose only the compactness sketch. This proposal does not question the derivation. It only discloses its status as recorded.

- **PC-04a** `CLAIMS_REGISTER.md:675` (B4K-24 Claim)
  - old: ``The compactness step is written as a sketch of a standard argument.``
  - new: ``The compactness step and the domain bookkeeping for (H1) are written as sketches of standard arguments.``
- **PC-04b** `TECHNICAL_REPORT.md:268`
  - old: ``the compactness step is written as a sketch of a standard argument.``
  - new: ``the compactness step and the domain bookkeeping for (H1) are written as sketches of standard arguments.``
- **PC-04c** `POPULAR_SCIENCE_ARTICLE.md:81`
  - old: ``with one compactness step written only as a sketch [reg: B4K-24]``
  - new: ``with one compactness step and one check on an operator's domain written only as sketches [reg: B4K-24]``
  - note: this adds 6 body words by hand count (9 → 15). The article body count is 4992 against a 3000–5000 range (check_article.py), so the result would be about 4998. Whoever applies it must re-run the article checker and the controls.
- **PC-04d** `TECHNICAL_REPORT.md:1059`
  - old: ``with the compactness step only sketched (B4K-24)``
  - new: ``with the compactness step and the (H1) domain check only sketched (B4K-24)``

### PC-05 — OQ-5: v4's trichotomy theorem has the same hypotheses [S03, S17, S19]

Premise: v4 Theorem 2.2 (`theorem-dichotomy`, TeX 1088–1091) begins "Under assumptions (H1)-(H3), $JL$ generates a $C^0$ group $e^{tJL}$ … and there exists a decomposition $X=E^u\oplus E^c\oplus E^s$". Those are exactly the hypotheses B4K-24 derives in $\mathbf X$. So, conditional on B4K-24 (a DERIVATION with sketched steps), the linear trichotomy applies in $\mathbf X$, and "whether it applies" is no longer the open part. What its conclusions imply for M-FLS has not been assessed in any record. No growth bound is claimed here. Whether any nonlinear result applies stays open.

- **PC-05a** `CLAIMS_REGISTER.md:679` (B4K-28 Claim) and **PC-05b** `TECHNICAL_REPORT.md:292` (identical substring in both)
  - old: ``whether Lin–Zeng's exponential trichotomy or any nonlinear result applies (`OQ-5`; no orbital or nonlinear claim is made)``
  - new: ``what Lin–Zeng's linear exponential trichotomy (`arXiv:1703.04016v4` Theorem 2.2, whose only hypotheses are (H1)–(H3), so it applies in $\mathbf X$ as far as B4K-24's derivation goes) implies here, and whether any nonlinear result applies (`OQ-5`; no orbital or nonlinear claim is made)``
- **PC-05c** `TECHNICAL_REPORT.md:1093`
  - old: ``whether Lin–Zeng's exponential trichotomy or any nonlinear result applies (no orbital or nonlinear claim is made)``
  - new: ``what Lin–Zeng's linear exponential trichotomy (`arXiv:1703.04016v4` Theorem 2.2, under (H1)–(H3) only) implies here, and whether any nonlinear result applies (no orbital or nonlinear claim is made)``

### PC-06 — Locator in the r7 correction of B4K-25 [S10]

Premise: in v4, Remark 2.15 is TeX 1939–1948. It lies in §2.5 ("Structural stability/instability") and comments on Theorem 2.5 (`T:SImSpec`), not on the definition of $k_i^{\le0}$. The content cited, the definition over $0\ne\mu\in\mathbf R^+$ with embedded eigenvalues included, is at (2.11) (TeX 1221–1227), in the paragraph after Remark 2.10 (TeX 1291–1295) and in Proposition 2.1 (TeX 1297–1310). I do not know which item the XP author meant by "Remark 2.15".

- **PC-06** `CLAIMS_REGISTER.md:1353`
  - old: ``(Lin–Zeng §2.4 after Remark 2.10, Proposition 2.1, Remark 2.15)``
  - new: ``(Lin–Zeng `arXiv:1703.04016v4` §2.4: Eq. (2.11), the paragraph after Remark 2.10, and Proposition 2.1)``

### PC-07 — Finding F-A (premise audit P20, UNACCOUNTED): eigenvalues $-i\mu$

Premise: v4 (2.11) sums $k^{\le0}(i\mu)$ over $0\ne\mu\in\mathbf R^+$ only (TeX 1221–1225). The corollary "every nonzero purely imaginary eigenvalue has positive-definite energy on its generalized eigenspace" (`REPORT_STEP4.md:188`), and the drafts' "no nonzero purely imaginary eigenvalue with nonpositive Krein signature", also cover $\mu<0$. The record gives no argument for that in the continuum. The finite-matrix conjugation remark at `REPORT_STEP4.md:71` concerns Theorem T. The closing argument is a DERIVATION (premises: $J$, $L$ real, as in `REPORT_STEP4.md:133`; complexification as in v4 TeX 1192–1194). If $(JL-i\mu)^ku=0$, then $(JL+i\mu)^k\bar u=0$, so $u\mapsto\bar u$ is an antilinear bijection $E_{i\mu}\to E_{-i\mu}$. Also $\langle L\bar u,\bar u\rangle=\overline{\langle Lu,u\rangle}=\langle Lu,u\rangle$. Hence $k^{\le0}(-i\mu)=k^{\le0}(i\mu)$, which is $0$ under the corollary's premises. The proposal adds this to the drafts, and, in a later B4k record, to the record (REPORT_STEP4.md is frozen for this task).

- **PC-07a** `TECHNICAL_REPORT.md:269`
  - old: ``no nonzero purely imaginary eigenvalue with nonpositive Krein signature, in $\mathbf X$.``
  - new: ``no nonzero purely imaginary eigenvalue with nonpositive Krein signature, in $\mathbf X$ (Lin–Zeng's $k_i^{\le0}$ sums over $\mu>0$; the eigenvalues $-i\mu$ follow by complex conjugation, since $J$ and $L$ are real).``

### PC-08 — Finding F-B: "nonzero" missing in the B4K-25 register Claim cell

Premise: v4 defines $k_i^{\le0}$ only for $0\ne\mu$ (TeX 1221). The zero eigenvalue is counted separately by $k_0^{\le0}$ on $E_0/\ker L$ ((2.12), TeX 1232–1235). Under (A4), $k_0^{\le0}=[S^\infty<0]=1$ (`REPORT_STEP4.md:183`, `:188`), so the form on $E_0/\ker L$ is negative. Taken literally, the register wording "no purely imaginary eigenvalue with nonpositive Krein signature" includes $\lambda=0\in i\mathbb R$, which the count does not exclude. The report (`TECHNICAL_REPORT.md:269`), the article (`POPULAR_SCIENCE_ARTICLE.md:81`, "nonzero purely imaginary eigenvalues", and "that symmetry zero mode remains") and the record (`REPORT_STEP4.md:188`) all say "nonzero". Only the register cell drops it.

- **PC-08** `CLAIMS_REGISTER.md:676` (B4K-25 Claim)
  - old: ``and no purely imaginary eigenvalue with nonpositive Krein signature, in $\mathbf X$.``
  - new: ``and no nonzero purely imaginary eigenvalue with nonpositive Krein signature, in $\mathbf X$ (the eigenvalues $-i\mu$ follow from $i\mu$ by complex conjugation, since $J$ and $L$ are real).``

---

Scope (N3): these proposals concern citation accuracy and disclosure for the inventoried sentences and for the $l=0$ M-FLS energy-space count, read against arXiv v4 only. They change no claimed result and say nothing about other model classes, nonlinear or orbital stability, or the foundational hypothesis.
