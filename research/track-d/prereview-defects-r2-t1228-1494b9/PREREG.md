# PREREG — Pre-review defects ledger r2 (task t1228-1494b9, 2026-12-28)

Author: Claude (research-author role). Read-only audit of draft text and provenance. Sealed before any script under `sim/lab/prereview_defects_r2-t1228-1494b9/` exists and before any result file exists. The SHA-256 of this file is in `PREREG.sha256.txt`. Before sealing, the author read the task's inputs for orientation (the two t1228 records, the 12-27 ledger, `data/lab/b1/original.txt`, the historical passage and grep output for the strings below over the six targets). This is disclosed; no script or result file existed.

**Scope (N3).** Every statement concerns draft text, provenance and one archived finite-time radial run (A–B `TEST 2`: one soliton, one +5% symmetry-preserving perturbation, $t\le160$). Nothing concerns the stability of M-FLS solitons in general, any other model class or the foundational hypothesis. No draft, register, checker, snapshot, value map or earlier record is edited. No register status changes and no owner decision is resolved.

## Q1. Question, success and failure
Question: where do three defects confirmed by t1228-a581a6 and t1228-20156b occur in TR, CR, ART, S1, S2, S9? (D-B1) the historical B1 bound "core charge change below 0.003%" described as holding *only* at the endpoint or final time; (D-RANGE) the historical "throughout the whole range" / $[0.22,0.95]$ wording read as a reported lower end; (D-EXPL) "the explicit relation/statement" used for the exact all-$Q$ identity. Does each located sentence hold, need rewording or contain an error, judged against an independent re-derivation? Which existing check blocks a correction-only fix at each location?
Success and failure: TASK.json criteria, unchanged. Any disagreement between the re-derivation and an archived value or a t1228 verdict is reported as a finding, not reconciled.

## Q2. Targets (fixed)
TR, CR, ART = `publication/2026-12/{TECHNICAL_REPORT,CLAIMS_REGISTER,POPULAR_SCIENCE_ARTICLE}.md`; S1 = `research/track-d/D2-section1-t1222-d40302/SECTION1_DRAFT.md`; S2 = `research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md`; S9 = `research/track-d/D2-section9-t1218-fb2b1d/SECTION9_DRAFT.md`.

## Q3. Candidate-location rules (exact strings and claim IDs)
A location is a (target, 1-based line) pair, lines split on `\n`. A line is a candidate for a family if it contains any listed trigger (Python `in`, case-sensitive unless marked `(i)`):
- **F-B1**: `B1-05`, `B1-19`, `0.003%`, `0.003\%`, `only at the endpoint`, `only at the final time`.
- **F-RANGE**: `B2-12`, `B2-13`, `whole range` (i), `entire range` (i), `lower end` (i), and the regex `\[0\.22,\s*0\.95\]`.
- **F-EXPL**: `C1N-01`, `C1A-21`, `explicit relation` (i), `explicit statement` (i).
A line matching several families yields one location per family. Every candidate gets exactly one verdict per family. The anchor is a verbatim substring of the line (machine-checked).

## Q4. Re-derivations (independent; no t1228 script is read, imported or run for these)
- **R-B1.** Parse the nine `Q(r<20)` samples of `TEST 2` in `data/lab/b1/original.txt` with an own regex; compute $d(t)=100\,|Q(t)/Q(0)-1|$ in double precision; report per-time $d$, the times with $d<0.003$ (strict), the count with and without $t=0$, the maximum and its time. Repeat for every case of `data/lab/b1/timeseries.csv` (column `core_charge`): count of rows with $d<0.003$, count with $t>0$, maximum and its first time, endpoint value. Compare with `data/lab/b1/summary.csv` (`q_endpoint_pct`, `q_max_abs_pct`) and with the values printed in the targets, to the printed precision (agreement = rounding the re-derived value to the printed number of decimals gives the printed digits).
- **R-RANGE.** Source-text re-reading of `docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md` lines 56 and 200, quoted verbatim, plus the low-frequency minima of `data/lab/b2_lowp.csv` and `data/lab/b2_subnormal.csv` recomputed by own code (column chosen by header name containing `omega`, valid rows as flagged by the file if a validity column exists).
- **R-EXPL.** Retrieval in this session of Levin & Rubakov, arXiv:1010.0030, and an own check that its large-$Q$ formulas for $E$ and $C$ imply $E=4\pi\phi_1C$. If retrieval fails, every F-EXPL verdict that depends on it is reported `UNDECIDED-NOT-REDERIVED` (a disclosed failure, not a carried-over verdict).

## Q5. Verdict definitions
- **HOLDS-AS-WORDED**: every family-relevant statement in the anchored sentence is supported under its literal reading by the re-derivation.
- **NEEDS-REWORDING**: not literally contradicted, but a natural reading is contradicted or unsupported, or a source is credited with a claim it makes only ambiguously.
- **ERROR-FOUND**: the literal content is contradicted by the re-derivation.
- **NOT-APPLICABLE**: matched by a trigger but makes no statement within the family's defect (bookkeeping, mapping tables, other claims).
Family rules: (F-B1) a sentence saying the 0.003% bound holds *only* at the endpoint/final time is ERROR-FOUND if R-B1 finds at least two sampled times $t>0$ with $d<0.003$ in the series the sentence refers to (archived nine samples, or every perturbed control); numerical statements (endpoint value, maximum, time, counts) hold if they agree with R-B1 to printed precision. (F-RANGE) a sentence that credits the historical source with a lower end/endpoint ("was reported", "against the historical range", "historical … lower endpoint refuted") without marking it as a reading is NEEDS-REWORDING if R-RANGE shows the source does not state a lower end (H 200 ambiguous, H 56 claims $(0,1)$); a sentence stating only the computed continuation, or marking the endpoint as a reading, holds if the numbers agree. (F-EXPL) a sentence asking or asserting whether "the explicit relation/statement" was published, without restricting to the exact all-$Q$ identity, is NEEDS-REWORDING if R-EXPL confirms the large-$Q$ implication; sentences that already say "exact" or "outside the large-$Q$ estimate" hold.

## Q6. Blocker-probe procedure
For every NEEDS-REWORDING or ERROR-FOUND location: copy the repository (excluding `data/lab/scratch`, `.lab`, build outputs) to `$LAB_SCRATCH/probe/tree`; run each check at baseline; apply the author's minimal correction (recorded in `blockers.csv`: old substring → new substring on that line) to the scratch copy only; rerun every check; restore the original bytes and verify SHA-256 equality. Checks: `sim/lab/d1_register/check_register.py`; `sim/lab/d1_r25-t1227-9152cc/check_applied.py --root .`; `sim/lab/d2_report/foundfix-t1224-90a972/line_diff.py`; `sim/lab/d2_report/s1s2fix-t1224-14e4f8/line_diff.py`; `sim/lab/d2_report/foundfix-t1224-90a972/check_foundation_current.py`; the section checkers `check_section1.py`, `check_section2.py`, `check_section9.py`; `sim/lab/d2_r31_b6dalg-t1226-cf809a/check_r31.py`; `sim/lab/d2_r32_b6ds5-t1226-dac83d/check_r32.py`; `sim/lab/d3_article/check_article.py` and `sim/lab/d3_article/run_controls.py` (as committed, with the arguments their README gives); and the input-hash pin stage of `sim/lab/b2b1_xverify-t1228-a581a6/reproduce.sh` (its lines up to and including `cmp "$tmp/start" "$d/input_hashes_start.txt"`, executed verbatim from a copy truncated before the compile line; the full script compiles and runs a solver and is out of the time budget; disclosed). Outcome per (location, check): **LIVE-BLOCK** (exit 0 at baseline, nonzero after), **ADDS-FAILURE** (nonzero at baseline, new failure lines after), **NOT-TRIGGERED**. Governing OD: an OPEN entry of `docs/research/owner-decisions.json` whose question, significance or `blocks` names the location's item or the blocking check's mechanism; otherwise `none (no governing open OD)`.

## Q7. Persistence rule
The 12-27 ledger's P6 rule (`research/track-d/prereview-defects-t1227-9a6c4f/PREREG.md` §P6, SHA-256 `ba1b3ab5…8c18c`) is reused **unchanged** and applied to every row of `data/lab/prereview_defects-t1227-9a6c4f/ledger.csv` against today's targets. A 12-27 item is **touched** by today's records if (a) its target file and recorded line equal a today candidate location, or (b) its blocking OD equals the governing OD of a today LIVE-BLOCK. Rows are reported with `touched` = a/b/no.

## Q8. Controls (scratch copies only)
- **NC-B1 (mutation)**: in a copy of `original.txt` set the $t=20$ sample to `69.5821`; the strict-bound count for $t>0$ must drop from its real value by one, and if the real count is 2 the F-B1 exclusivity verdict on a sentence saying "only at the endpoint" must flip from ERROR-FOUND to HOLDS-AS-WORDED.
- **NC-LOC (planted sentence)**: in a scratch copy of S1 append the line `The historical bound holds only at the final time, as the explicit relation shows.`; the locator must report it under F-B1 and F-EXPL.
- **NC-HASH**: an edit to a scratch copy of a target must change its SHA-256 and be detected by the before/after hash comparison.
- **PC (positive)**: the unmodified inputs give the same locations in two runs (byte-identical CSVs).
Draft and register SHA-256 at start and end must match.

## Q9. Input hashes at seal (SHA-256)
```
2ae5bb61cb4373e117b9a3b21bbf1cb996e5230bd0e01bd553d12044edc1d6e1  publication/2026-12/TECHNICAL_REPORT.md
602c821b49537f62d34b6d32cff70240246e8f9a378ba46c081ae1b16a88ac68  publication/2026-12/CLAIMS_REGISTER.md
409aa61ac79daa5fe374360601d1918ba044e07171992c91e8d8930cb308250e  publication/2026-12/POPULAR_SCIENCE_ARTICLE.md
629303e28fd42aa820bc0539d5fab7afb4dd640de273f3b94dde419be3ec9bfa  research/track-d/D2-section1-t1222-d40302/SECTION1_DRAFT.md
d799f099813076e713e3f85285f748defd2e99e5709322df4cfd4e196ac7fd5b  research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md
90c61e5674d7b64f1d0cede0ee8d3edc0ba4a1b7901361c7bafa6f332709c6d3  research/track-d/D2-section9-t1218-fb2b1d/SECTION9_DRAFT.md
de42c25286ee5c7f6bf48944bac9a69faaf0361d26f61f2fdc98dfa8636b68ec  data/lab/b1/original.txt
492a4d8f272c5eae5e1adfa7aba62c47753a69d724bfa06ec80b3b38aa0b0faf  data/lab/b1/timeseries.csv
17ece87af7ece5f69233365ba1663e0c4c8ee90382df35ae6303be7a5e7631e0  data/lab/b1/summary.csv
25777b646e2299504b146f9d122ac75b14b3dd79233d45981d24761293b02fb8  docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md
a31438caa395bd0b4a192f36f1b0eace830f10320b51c6541cd642b3467d5373  docs/research/owner-decisions.json
de5ac4a594863e6a12945f1a0566c3c636e1ffa91e166d12cc49d07d12d0b108  research/track-b/B2B1-xverify-t1228-a581a6/REPORT.md
31101cebe437843a953a4c0b848ea4b3d81a1404f77ebd7faea75d59488945b2  data/lab/b2b1_xverify-t1228-a581a6/sentence_verdicts.csv
9a5864fa95c1b6ebe0aa473688ec3a527e23be2bbcbbf34938bba451f067029d  data/lab/b2b1_xverify-t1228-a581a6/claim_verdicts.csv
3231f67db1f9e757777b80c69a8c436dee2c040e9bb7484c0fbe7b565d08cefd  data/lab/b2b1_xverify-t1228-a581a6/b1_excursion.csv
d9d297bbc9d9f11fe84d50e4115c17798cebfcf5af42769e03dc739b5b7ba809  research/track-c/C1N01-priorart-t1228-20156b/REPORT.md
a663e563f436c8d505651c94c16f7014ad232916c6714f8cf8637c10586b235e  data/lab/c1n01_priorart-t1228-20156b/sentence_verdicts.csv
69d043237fe445146b9a87ac749aa515593dd448a3f62455295adbc03ab0d7bb  data/lab/prereview_defects-t1227-9a6c4f/ledger.csv
ba1b3ab55e88819d18b9c8ef35165ab266636d39220e4277eb6fa7fb82f8d18c  research/track-d/prereview-defects-t1227-9a6c4f/PREREG.md
b2861fba341e48fa073b68e915fdee541810519f79570b0e317e693a4b5e7577  sim/lab/d1_register/check_register.py
c44bc59391ec934940a2a59518dbf7e2d18eb97d74b53c805992e9eda7f93dbd  sim/lab/d3_article/check_article.py
fe07dcd441f23fc02d5f103930ee95115c2c7c8bb6c32d1c09ec47fed5bc08a0  sim/lab/d3_article/run_controls.py
2014e9c21057acfbd6e9538fd8d2e1fd8f587f88e0c17b3b842397423c59a041  sim/lab/b2b1_xverify-t1228-a581a6/reproduce.sh
1434bd3caa2bccd4b8911d3be0b8652b751ede0b45ff903e57c16115d3fe6edf  sim/lab/d2_report/foundfix-t1224-90a972/line_diff.py
41f275c206d17ef75f482f4de8f115b9b37ae2c53725f0e68050551bc07c9a38  sim/lab/d1_r25-t1227-9152cc/check_applied.py
```
