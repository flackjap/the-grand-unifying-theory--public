# C2 r3 (t1227-31ebee) — Retrieval log

All retrievals were made in this session on 2026-12-27, after the preregistration was sealed (`PREREG.sha256.txt`: sealed 2026-12-27T10:12:04Z). Downloads went to fresh scratch directories (`data/lab/scratch/lz_dl/`, `lz_abs/`, `lz_cr/`; not integrated). Only hashes and summaries are committed.

| # | Time (UTC) | URL | Result | SHA-256 |
|---|---|---|---|---|
| R1 | 2026-12-27T10:12:08Z | `https://arxiv.org/e-print/1703.04016v4` (redirected to `https://arxiv.org/src/1703.04016v4`) | HTTP 200, `application/gzip`, 131366 bytes; a single gzip-compressed TeX file, internal name `Lin-Zeng-Hamiltonian-2021-6-7.tex`, mtime 2021-06-28 | gzip: `f7eae22f901309f2a1a87312a74cb4982f1f621d9cb921770d2d34889e5bdb96` |
| R1' | (decompressed) | — | `lz.tex`, 10882 lines, 488761 bytes | TeX: `3456e546366d787689c467025f076b64af0802e0bcbb8db809c30140f539ec2e` |
| R2 | 2026-12-27T10:15:59Z | `https://arxiv.org/abs/1703.04016v4` | HTTP 200. Title "Instability, index theorem, and exponential trichotomy for Linear Hamiltonian PDEs"; authors Lin, Zhiwu; Zeng, Chongchun; submitted 11 Mar 2017 (v1); versions v1–v4 listed, v4 the current; Comments: "To appear in Memoirs AMS" | `31dfa6c08204dbee42a2961ae18b4db5c72b2b66b2082b51f450dcf36dbee895` (page as served; not stable across fetches) |
| R3 | 2026-12-27T10:16:51Z | `https://api.crossref.org/works/10.1090/memo/1347` | HTTP 200. DOI 10.1090/memo/1347; type journal-article; title as R2; container "Memoirs of the American Mathematical Society"; volume 275; issue 1347; published-online 2021-12-13; ISSN 1947-6221, 0065-9266; publisher American Mathematical Society (AMS); authors Zhiwu Lin, Chongchun Zeng. No page count or print date in the record | `81d73e52f42f45a2248f4e704d7e213cce0641838e518c8c708b8812ef5a93be` |
| R4 | 2026-12-27 ~10:17 | `https://bookstore.ams.org/view?ProductCode=MEMO/275/1347`, `https://pubs.ams.org/ebooks/memo/1347/` | **Failed**: "proxy refused the connection" (both). Operational failure only | — |

A web search (not a retrieval) listed the AMS bookstore product code MEMO/275/1347 and a print date in 2022. Neither was retrieved, so the ledger row gives the print year and page count as **not checked**. All theorem, equation and TeX-line locators in this task refer to arXiv v4 (R1') only. The Memoir is organised differently (the search summary lists chapters), and its numbering was not checked.

## Numbering method

The v4 preamble has `\numberwithin{equation}{section}` (TeX line 45) and `\newtheorem{theorem}{Theorem}[section]`, with separate per-section counters for `corollary`, `definition`, `lemma`, `proposition` and `remark` (lines 23–41). Printed numbers were inferred with `research/track-c/C2-reference-verification/r3-t1227-31ebee/lz_numbers.py` (command in `REPORT.md` §7). Its output for §2 (TeX lines 777–2219) includes:

| Printed | Label | TeX line |
|---|---|---|
| Section 2 "Main results"; §2.1 "Set-up" | `S:MainResults`, `SS:setup` | 777, 792 |
| (H1), (H2) with (H2.a), (H2.b), (H3) | (enumerate items) | 805, 808, 818, 821, 829 |
| Remark 2.2, Remark 2.3, Remark 2.4 | `R:assumptions`, `R:H3`, `R:closedness` | 868, 895, 921 |
| Theorem 2.1 | `T:decomposition` | 942 |
| §2.3 "Exponential Trichotomy", Theorem 2.2 | `theorem-dichotomy` | 1080, 1088 |
| §2.4 "Index Theorems and spectral properties" | `section-index theorem` | 1178 |
| Eqs. (2.10), (2.11), (2.12) | `E:kr-kc`, `E:ki`, `defn-k-0` | 1217, 1223, 1232 |
| Theorem 2.3; Eq. (2.13) | `theorem-counting`; `counting-formula` | 1245; 1258 |
| Remark 2.10 | `R:subtlety` | 1280 |
| Proposition 2.1, 2.2, 2.3 | `P:finite-dim-E`, `P:basis`, `P:non-deg` | 1297, 1330, 1465 |
| Proposition 2.7 | `prop-counting-k-0-1` | 1595 |
| §2.5 "Structural stability/instability"; Theorem 2.5; Remark 2.15 | `SS:SS`; `T:SImSpec`; (unlabelled) | 1774; 1925; 1939 |
| §2.6 (L without positive lower bound); Theorem 2.7 | `SS:degenerate`; `T:degenerate` | 2038; 2129 |

Agreement checks: the labels `E:kr-kc` … `counting-formula` fall at (2.10)–(2.13), the numbers the drafts use. The B4k record calls `R:assumptions` and `R:H3` "Remarks 2.2, 2.3" (`REPORT_STEP4.md:132`), which matches.

## Reading record

I read §2 in full (TeX 777–2219). I read §2.1 (777–936) and §2.4 (1178–1773) line by line. The introduction (99–776) and later sections were not read, except where a §2 statement names them. No proofs were read.
