# C2 r3 (t1227-31ebee) — Preregistration: source-level check of the Lin & Zeng citations

Written 2026-12-27 by the research-author session (Claude), **before** any retrieval of arXiv:1703.04016 in this session. Sealed by `PREREG.sha256.txt`. Any later change is a dated, disclosed amendment in `REPORT.md` §0; this file is not edited after sealing.

## 1. Question

(Q-a) Is every hypothesis and standing assumption of Lin & Zeng's index theorem (arXiv:1703.04016v4, §2.1 (H1)–(H3), §2.4 Theorem 2.3, Eqs. (2.10)–(2.13), and any standing assumption these depend on: on $\ker L$, on the domain of $J$, on the function-space setting, on the meaning of each index term) either derived in the B4k step-4 record (`research/track-b/B4k-krein-index/REPORT_STEP4.md`, or a later B4k record) or listed among (A1)–(A4)?

(Q-b) Does each inventoried sentence (§2) say what v4 supports, at the stated locator?

The locators named in this question ((H1)–(H3), §2.1, §2.4, Theorem 2.3, (2.10)–(2.13)) are taken from the task text and the drafts. They are **not yet checked**; whether they exist in v4 is part of the result.

## 2. Citing-sentence inventory (frozen)

Generator: `research/track-c/C2-reference-verification/r3-t1227-31ebee/inventory.py` (SHA-256 `0c0d019731c6ad3c9c045df602e75896b3bd5532c63cb13101918fd3316096f8`), run as `python3 -I -B research/track-c/C2-reference-verification/r3-t1227-31ebee/inventory.py data/lab/c2_r3-t1227-31ebee/inventory.csv`. Output `data/lab/c2_r3-t1227-31ebee/inventory.csv`, SHA-256 `6ef6aa95600da1b79723dc7d4cdd01860ba94315064b227e06192fd9169be5a4`.

Rule: raw grep `Lin|Zeng|1703\.04016` over `publication/2026-12/*.md` gives 20 lines; 4 are excluded because their only match is "Lin" inside another word (`CLAIMS_REGISTER.md:598`, `:613` "Linearized"; `:1514` "Line"; `TECHNICAL_REPORT.md:1154` "Lines"). The 16 citing lines (`\bLin\b|Zeng|1703\.04016`) are split into sentences; the 19 sentences that contain a citing token are inventoried.

| ID | file:line (sentence #) | SHA-256 (first 12) | Lin–Zeng content asserted |
|---|---|---|---|
| S01 | CLAIMS_REGISTER.md:673 (4) | 3b20b8f697dd | B4K-22: T follows from Lin & Zeng, Theorem 2.3, eq. (2.13) (unversioned) |
| S02 | CLAIMS_REGISTER.md:675 (1) | 831729884578 | B4K-24: in $\mathbf X$ every structural hypothesis (H1)–(H3) of Theorem 2.3 is derived to hold |
| S03 | CLAIMS_REGISTER.md:679 (1) | 99f428996ab4 | B4K-28: open whether Lin–Zeng's exponential trichotomy or any nonlinear result applies |
| S04 | CLAIMS_REGISTER.md:1045 (2) | 530cd58b973a | review note: "Lin-Zeng route [2]" |
| S05 | CLAIMS_REGISTER.md:1047 (1) | d76c27dcddbe | review note: "Lin–Zeng (H1)–(H3) hold" |
| S06 | CLAIMS_REGISTER.md:1350 (11) | 6d98f2955f16 | full finite count with energy form is v4 (2.13), zero term from (2.12) |
| S07 | CLAIMS_REGISTER.md:1350 (12) | 76e0826c4f22 | premises cite v4 (2.12)–(2.13), retrieved as TeX on 2026-12-14 |
| S08 | CLAIMS_REGISTER.md:1350 (13) | a934c2022b63 | at an imaginary Jordan chain the operative count is the first-order energy form on $E_{i\mu}$, as in (2.12)–(2.13) |
| S09 | CLAIMS_REGISTER.md:1352 (1) | b69049afe684 | (H1)–(H3) of Theorem 2.3 in $\mathbf X$ confirmed |
| S10 | CLAIMS_REGISTER.md:1353 (2) | 224b20dd6f2a | $k_i^{\le0}$ definition (nonzero imaginary, incl. embedded; "§2.4 after Remark 2.10, Proposition 2.1, Remark 2.15"); phase zero via $E_0/\ker L$, $k_0^{\le0}=[Q'<0]$ |
| S11 | POPULAR_SCIENCE_ARTICLE.md:77 (2) | 621716f49947 | T also follows from a theorem of Lin and Zeng |
| S12 | POPULAR_SCIENCE_ARTICLE.md:81 (5) | 7d891bc299f1 | structural hypotheses of the Lin–Zeng theorem can be derived to hold in the energy space |
| S13 | TECHNICAL_REPORT.md:229 (2) | 2741673edeb9 | T also follows from Lin & Zeng (`arXiv:1703.04016`, Theorem 2.3, eq. (2.13)) |
| S14 | TECHNICAL_REPORT.md:230 (5) | 3919466f25d2 | full count with energy form is eq. (2.13), zero term from (2.12) |
| S15 | TECHNICAL_REPORT.md:230 (6) | d82d26e7e247 | operative count at an imaginary Jordan chain is the first-order energy form on $E_{i\mu}$, as in (2.12)–(2.13) |
| S16 | TECHNICAL_REPORT.md:268 (1) | 3eb35960e39a | as S02 |
| S17 | TECHNICAL_REPORT.md:292 (1) | aae8ee21cfd9 | as S03 |
| S18 | TECHNICAL_REPORT.md:1059 (2) | 7831e4f81964 | structural hypotheses derived to hold in the energy space; $\ell=0$ count conditional |
| S19 | TECHNICAL_REPORT.md:1093 (1) | 58a0fd4b0998 | as S03 |

Full texts and full hashes are in `inventory.csv`. Only the Lin–Zeng-attributed content of a sentence is assessed; content attributed to BJK (arXiv:1207.3764v1) is out of scope (it is the BJK2012 row's business).

Not in the inventory (no citing token), but covered by the premise audit (§4): the count formula of B4K-25 (`CLAIMS_REGISTER.md:676`) and B4K-26 (`:677`), which use the Lin–Zeng index terms without naming them.

## 3. Sentence verdict rules (sealed)

For each inventoried sentence, read the stated v4 locator (or, if none is stated in the sentence, the locator of the theorem the sentence names) in the retrieved v4 TeX source.

- **SUPPORTED**: the locator exists in v4 and the v4 text there states, or directly implies by the source's own words, the Lin–Zeng content asserted, with no premise omitted that the sentence's own claim needs.
- **SUPPORTED-WITH-QUALIFICATION**: the locator exists and the content is supported, but (a) a premise, standing assumption or definition that the asserted content depends on is not stated or pointed to, or (b) the locator is imprecise (unversioned citation where numbering could depend on version; wrong but nearby label; name of a hypothesis set that differs from the source's), or (c) the sentence relies on a project derivation (B4k) for the application, and that derivation is a sketch or conditional. The qualification is stated explicitly.
- **NOT-SUPPORTED**: the locator exists, but the v4 text there contradicts the asserted content, or the asserted content is absent from it (e.g. a hypothesis named that does not exist, an equation that says something else).
- **NOT-CHECKABLE**: the locator cannot be found in v4 (or v4 could not be retrieved — then this is an operational failure, not a scientific verdict).

A sentence that is an open question about Lin–Zeng content (S03, S17, S19) is SUPPORTED if the named Lin–Zeng object (e.g. an "exponential trichotomy") exists in v4 and the question is not already settled by v4 itself; otherwise SUPPORTED-WITH-QUALIFICATION or NOT-SUPPORTED as above.

Review-record sentences (S04, S05, S09) are assessed for whether the Lin–Zeng content they record agrees with v4, not for whether the review happened.

Exactly one verdict per sentence. Verdicts are not changed to avoid a finding.

## 4. Premise-audit rules (sealed)

Enumerate, from v4 §2 as read: every hypothesis of Theorem 2.3, every standing assumption it depends on (function space, domain of $J$, $\ker L$ conditions, finiteness of $n^-(L)$, any condition on the generalized kernel), and the definition of each index term in (2.10)–(2.13) (including $k_r$, $k_c$, $k_i^{\le0}$, $k_0^{\le0}$). For each, record exactly one verdict:

- **DERIVED-IN-RECORD**: a derivation that it holds for the $l=0$ M-FLS linearization in $\mathbf X$ appears in `research/track-b/B4k-krein-index/REPORT_STEP4.md` or a later B4k record, cited by file:line.
- **LISTED-AS-ASSUMPTION**: it is (or is implied by) one of (A1)–(A4) as listed in REPORT_STEP4.md / B4K-26, cited by file:line.
- **UNACCOUNTED**: neither. Each UNACCOUNTED item is a finding and is mapped to the inventoried sentences and register entries it affects.

For index-term definitions the question is whether the B4k record uses the term with the v4 meaning; a mismatch is UNACCOUNTED for that term. A premise derived only as a sketch is DERIVED-IN-RECORD with the qualification recorded. No premise is classified as derived or assumed without a file:line pointer.

## 5. Success / failure conditions

Success: v4 TeX retrieved and hashed; every S01–S19 has one verdict with a v4 TeX-line locator and quoted text; every premise has a verdict; LinZeng2017 ledger row added without changing R9 or any other checker output beyond the REFERENCES.md hash and the key count 10→11; proposals written, not applied; drafts byte-identical.

Failure: retrieval fails (→ NOT-CHECKABLE, operational failure); a verdict or this file changed after opening the source without disclosure; any claim of a locator not read this session.

Scope (N3): all verdicts concern only the inventoried sentences and v4 of the source, and only the $l=0$ M-FLS energy-space statement; nothing about other model classes or for or against the foundational hypothesis.
