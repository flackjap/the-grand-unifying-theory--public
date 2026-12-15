# D2 r14 + D1 r9 report — Technical-report Section 6 (historical phase E2 only) with a pre-registered re-execution and seed-ensemble audit

**Date:** 2026-12-15. **Author:** Claude (research-author role). **Status:** UNREVIEWED; cross-provider review required.
**Scope (N3):** E2 is a separate model class: sprinklings of a given flat Minkowski region, with no matter dynamics. Everything here holds for the historical E2 constructions at their parameters only. Nothing in it bears on M-FLS, on physical spacetime or on the foundational hypothesis.

## 1. Question, success and failure conditions (fixed before running)

Which statements of phase E2 survive (1) exact re-execution at the archived seeds, (2) a seed ensemble testing whether the archived single-seed numbers are typical, and (3) the C1 novelty matrix's literature classification? Which ingredients were supplied rather than recovered? The verdict rules (REPRODUCED/NOT-REPRODUCED, TYPICAL/ATYPICAL, CONSISTENT/INCONSISTENT with a 3-SE rule, SUPPORTED/UNSUPPORTED/NOT-ASSESSED) are in `research/track-c/E2-section6-audit/PREREG.md`. Its SHA-256 `5fd75f262e19404f52576591462b9b8d88d37324dec104b71dccd1b1f087727a` was recorded at 10:26:14 +01:00, before any reimplementation or ensemble run (`PREREG.sha256.txt`). The only earlier execution was the historical binary at its archived seeds.

## 2. Before / after

| | Before | After |
|---|---|---|
| Technical report §6 | outline line only | drafted between `D2-SECTION-6` markers, UNREVIEWED; header line added |
| E2 numbers | single-seed, never re-run (C1 matrix) | re-executed exactly; 400-seed ensembles per test; typicality and consistency verdicts |
| Register | 283 rows; C1N-01 … C1N-04 | 297 rows: + C1N-05 … C1N-08 (E2 rows R3a–R3d), + family E2S-01 … E2S-10; all new rows UNREVIEWED; no existing status changed (R27) |
| Checker | R1–R26 | + R27 (r8 status baseline, exact declared new set), + R28 (Section 6 tags quote the register; N3 sentence); R23/R24 exempt only the 14 declared IDs |
| References | 4 keys | 9 keys: + Bornemann2024 (Eq. (10)), Surya2019 (§4.1 Eqs. (17)–(18)), Sorkin2007 (Eqs. (3)–(7a)), BenincasaDowker2010 (Eqs. (10), (12)), BombelliHensonSorkin2009 (Eq. (2), Theorem), all five *Content checked* (four from abstract level in r0 to content checked in revision 1; Surya equation numbers corrected and all five re-retrieved in revision 2, §9) |

## 3. Verdict table (`data/lab/d2_report/section6/verdicts.csv`, `consistency.csv`, `ensemble_summary.csv`)

| Item | Verdict |
|---|---|
| Control E2-1, E2-2, E2-3 at archived seeds | **REPRODUCED** (all three; byte-identical to the historical binary; reimplementation at `-O2` identical too) |
| E2-1 boost ratio 1.0022 | TYPICAL (q = 0.5600) |
| E2-1 rest ⟨dt₊⟩ 1.1915 | **ATYPICAL** (q = 0.0100) |
| E2-1 other four archived values | TYPICAL (rest ⟨dt₋⟩ at q = 0.0375) |
| E2-1 paired boost−rest ⟨dt±⟩; ln ratios | CONSISTENT with 0 (z = +0.33, −0.57, −1.07, −0.06) |
| E2-2a d_MM 1.9969 / 3.0269 / 4.0512 | TYPICAL (q = 0.4250 / 0.7650 / 0.8675) |
| E2-2a mean f_meas vs f₀(d) | CONSISTENT (z = +0.31, −0.64, +0.03); mean d_MM − d = −0.0002, +0.0015, +0.0008 (descriptive) |
| E2-2b L_max 23 / 54 / 80 / 155 | TYPICAL (155 at q = 0.0200; below the reported q025 = 156, but 6 seeds lie below 155, 4 tie at 155 and 390 lie above, so p_hi = 390/400 = 0.9750 exactly, which is not > 0.975 under the strict PREREG §5 rule) |
| E2-2b mean L_max vs 2√N + M₁N^{1/6} | **INCONSISTENT** at N = 200 (z = +5.25) and N = 1800 (z = +3.45); CONSISTENT at N = 800 (+2.61) and N = 7200 (+1.17) |
| E2-3 four archived means | TYPICAL |
| E2-3 means vs exact finite-setup expectation | CONSISTENT, all four (z = −1.86, −1.35, −2.35, +0.16) |
| E2-3 means vs continuum □φ | quadratic CONSISTENT (−1.30); lightlike **INCONSISTENT** (+8.13); massive at rest **INCONSISTENT** (+3.76); boosted **INCONSISTENT** (+7.41) |
| E2-3 boost − rest (massive) | **INCONSISTENT** with 0 (+3.27); CONSISTENT with the quadrature difference (+1.51) |
| S1 "recovers exact Lorentz-invariant d'Alembertian" | **UNSUPPORTED** |
| S2 "naturally protects c_g = c_γ" | **UNSUPPORTED** |
| S3 "no preferred frame" | SUPPORTED, only as an ensemble property of the supplied measure in the finite window |
| Everpresent Λ; entanglement | NOT-ASSESSED (out of scope) |

Main findings:
- **E2-1 is invariant by construction.** E2-1 draws a fixed count of uniform points and cuts a square window in each frame. The boost has unit determinant and the window's preimage lies inside the padded square. So the boosted configuration has exactly the law of the rest configuration (DERIVATION, E2S-02). The lattice/sprinkling contrast is real, but the sprinkling column cannot detect anything beyond the supplied measure.
- **E2-3's archived "agreement within 0.2σ–1.4σ" is an artefact of single-seed errors.** At ε = 0.08 and L = 24, the estimator's exact mean is 0.0160743 (rest) and 0.0168915 (boosted) for the massive wave, against □φ = 0.0144. The 400-seed means resolve this offset.
- **E2-2b does not show E2 wrong.** It shows that the two-term expansion's remainder is resolvable at N = 200 and 1800 with 400 seeds.

## 4. Literature (reused, not re-adjudicated) and register status

C1N-05 … C1N-08 restate the matrix's §12.1 rows R3a–R3d. The accepting record t1211-7405d0 r1 (cross-provider, accept) has no `claim_dispositions`, and its review text is withheld. Rule (c) coverage therefore cannot hold, and rule (e) keeps all four `UNREVIEWED`. Re-retrievals in this session are in `research/track-c/E2-section6-audit/RETRIEVAL_LOG.md`. In the first submission only Bornemann Eq. (10) was content-checked and the other four sources were at abstract level. In revision 1 (§8) their TeX sources were retrieved and the matrix's locators content-checked (R14-8 … R14-11). In revision 2 (§9) all five were re-retrieved (R14-12 … R14-16) and the Surya locator corrected to Eqs. (17)–(18).

## 5. Operational log (including failures)

1. Read: AGENTS.md, the neutrality standard, TASK, the E2 document and code, C1 matrix §§2.4–2.7, §12.1 and §13 headers, both t1211-7405d0 records, the register rule and checker.
2. Built the historical binary in scratch (`g++ -O3 -std=c++17`, Apple clang 21, arm64). Its output equals the document tables.
3. Wrote and hashed the PREREG (10:26:14).
4. Generated `e2_reimpl.cpp` (`make_reimpl.py`) and built it at -O3 and -O2. Both outputs are byte-identical to the historical output at the archived seeds. One E2-3 seed takes 0.13 s, so the K = 200 fallback was not triggered.
5. `run_ensemble.py`: 3 × 400 seeds, about 14 s wall, no failed seed.
6. `analyze.py` produced all verdicts. Quadrature at 24 and 48 panels agrees to ≤ 2e-14.
7. Register, checker, references, Section 6.
8. Failures and slips:
   - A zsh here-document could not create a temp file ("operation not permitted"), so the scripts were written as files instead.
   - The PDF fetch of Bornemann was unreadable; the HTML rendering was used.
   - The first register draft printed 1.1915 and 79.1925. The checker's year-stripping pattern reads "1915"/"1925" as years, so the register words the first without the number and rounds the second to 79.19. Section 6 keeps 1.1915.
   - PREREG §5 cites the S1 sentence at code line 278; it is at line 277. The rule does not depend on the locator, and the PREREG is unchanged.
9. Pre-existing, not caused by this patch: all nine task-specific Section checkers under `sim/lab/d2_report/` exit 1. They fail with identical failure counts on a scratch copy with this patch's TR, register and reference edits removed (S0 "differs from the pre-task file" and similar). One caveat: that copy still contained the four new C1N rows, because of a filter slip. They are not among the mandatory checks. The checker's "B6d-s2b … NOT VALID" log line also appears in the committed r4–r6 pass logs.

## 6. Repository checks (summary lines; run in this workspace, Apple clang 21.0.0, Python 3)

- `make verify`: SUMMARY: 30 passed, 0 failed (exit 0).
- `make replay-check`: BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed; the negative control fails 1/82 as required; exit 0.
- `make stage0-verify`: VERIFIED OK, both optimization levels (exit 0).
- `python3 -I sim/lab/d1_register/check_register.py --brief`: RESULT: PASS. Negative controls each exit 1: `--corrupt E2S-05:24.505`, `--inject E2S-03`, `--promote C1N-06 REVIEWED-CROSS-PROVIDER`, `--promote E2S-01 REVIEWED-SAME-PROVIDER`, and the legacy `--corrupt B1-05:0.00517`.

First submission: the three `make` checks ran after the ensembles and before the register/report edits, and were not re-run on the final tree (review finding F-04). **Revision 1: all three were re-run on the final revised tree** (after every edit except §8 of this report, which no check reads), with the same summary lines as above: `make verify` SUMMARY: 30 passed, 0 failed; `make replay-check` BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed, `--self-test-fail` failed 1/82 as required; `make stage0-verify` VERIFIED OK, both optimization levels. All exit 0; `make clean` afterwards.

## 7. Open

These are registered as E2S-10:
- the Bornemann §7 terms against the E2-2b residuals;
- the ε → 0, L → ∞ scaling of the E2-3 offset;
- dynamically generated causal sets.

Cross-provider review of Section 6 and of all 14 new entries is required.

## 8. Revision 1 (same day, after the cross-provider review; verdict "revise")

Every finding is addressed. No PREREG item, seed list, verdict rule or verdict changed; no register status changed.

| Finding | Action | Evidence |
|---|---|---|
| F-01 (major) SHA256SUMS fails on 4 CSVs (CRLF from `csv.writer`) | `analyze.py` passes `lineterminator='\n'` to all four writers; outputs regenerated from the committed ensemble CSVs; `SHA256SUMS.txt` regenerated | `(cd data/lab/d2_report/section6 && shasum -a 256 -c SHA256SUMS.txt)`: 18/18 OK, exit 0. The regenerated CSVs equal the r0 CSVs with CR removed (`tr -d '\r'` + `cmp`); `analyze_stdout.txt` byte-identical |
| F-02 (major) four references at abstract level only | TeX sources of Surya, Bombelli–Henson–Sorkin, Benincasa–Dowker and Sorkin retrieved (`arxiv.org/e-print/<id>`, scratch only) and the matrix's locators read; all four keys now *Content checked*, with inferred equation numbers flagged | `RETRIEVAL_LOG.md` R14-8 … R14-11; `REFERENCES.md`. All matrix locators agree with the sources. Caveat: Surya states the Poisson-ensemble form (Eqs. (17)–(18); revision 1 wrote Eqs. (18)–(19) in error, corrected in revision 2, §9); the fixed-count form is the matrix's. Benincasa–Dowker print the flat "approximates □" statement in 4D; the 2D flat case is their Eq. (12) with R = 0. Sorkin's Eqs. (7), (7a) coincide with the E2 code |
| F-03 (major) labels, commands, tags in Section 6 | Bold labels on every Table 6.1 row; §6.3 cites README steps 0–3 and 5; every §6.4 and §6.5 NUMERICAL_OBSERVATION names README steps 4–5 (commands spelled out once); E2S-09 tags on the two §6.5 MODEL_ASSUMPTION rows (and E2S-07 on the d'Alembertian row); C1N-05 … C1N-08 all tagged on the rule-(e) line | R28: 46 register tags checked, 0 problems |
| F-04 (minor) checks not re-run; absolute path in log | `check_register.py` logs `r8_status_baseline.json` by repo-relative path; `check_register_r9.log` and the four negative-control logs regenerated (none contains an absolute path); three `make` checks re-run on the final tree (§6) | `grep -l Users/ data/lab/d2_report/section6/*`: no match |
| F-05 (minor) control coverage; L120 tie | `analyze.py` control now also checks every decimal token of document rows 75–76, 84–86, 92–95, 101–104 (lattice row, exact f(d), τ_emerg, ratios, BDJ column, E2-3 errors and exact □φ) against the printed output; all present, verdicts unchanged. Discriminating control: corrupting 3.3333 identically in both outputs keeps byte-identity but flips E2-1 to NOT-REPRODUCED. L120 tie explained in §3, E2S-05 and TR §6.4 | `control_comparison.txt:23–36`; `negctl_doc_token_E2-1.txt` |
| F-06 (suggestion) conditioning in E2S-02 | E2S-02 and TR §6.4 state that E[ln ratio] = 0 holds conditioned on nonempty half-cone counts. R23/R24 exemption kept as the reviewer recommends | register E2S-02 |

Re-execution in revision 1 (scratch, Apple clang 21.0.0, arm64): `make_reimpl.py --check` OK; historical binary and reimplementation rebuilt at -O3 (reimplementation also -O2); outputs byte-identical to the committed control files; all 3 × 400 ensemble seeds re-run (about 13 s wall, 8 jobs), byte-identical to the committed `ens_e2_*.csv`. `check_register.py --brief`: RESULT: PASS; negative controls (`--corrupt E2S-05:24.505`, `--inject E2S-03`, `--promote C1N-06 REVIEWED-CROSS-PROVIDER`, `--promote E2S-01 REVIEWED-SAME-PROVIDER`, `--corrupt B1-05:0.00517`) each exit 1.

Operational notes (revision 1): zsh here-documents again failed ("can't create temp file"), so helper scripts were written as files in scratch; a first equation-counting helper miscounted Surya's numbers because it did not expand the paper's `\be`/`\bea` macros, and was corrected before any number was recorded (the corrected helper still did not expand Surya's `\nn` alias for `\nonumber`, so the Surya numbers recorded in revision 1 were off by one; found by the second review, corrected in revision 2, §9); one shell expansion dropped `$f` from a Section 6 sentence and was repaired (all Section 6 and new register lines re-scanned for unbalanced `$`). The nine `sim/lab/d2_report/check_section*.py` checkers were not re-run in revision 1 (they failed identically before and after the first submission; see §5 item 9).

## 9. Revision 2 (same day, after the second cross-provider review; verdict "revise")

Every finding is addressed. No PREREG item, seed list, verdict rule, verdict, ensemble CSV or register status changed. No simulation was re-run.

| Finding | Action | Evidence |
|---|---|---|
| R1-01 (major) Surya equation numbers off by +1 | Confirmed independently. The Surya v2 TeX defines `\def\nn{\nonumber}` (source line 318) and uses `\nn` at line 774 inside the `eq:futpast` `eqnarray`. The revision-1 counting helper did not expand that alias and counted two numbers there instead of one. A recount from `\begin{document}` gives $r=2R/(n(n-1))$ = Eq. (14), `ctwoflat` = **Eq. (17)**, `eq:dimension` = **Eq. (18)**, and `eq:ckflat` (the $k$-chain abundance) = Eq. (19). The locator is corrected to Eqs. (17)–(18) in `RETRIEVAL_LOG.md` (R14-8 annotated, line 28, new R14-12), `REFERENCES.md` (Surya2019), TR §6.2, `CLAIMS_REGISTER.md` (PN-C1N-R9 and an r9 revision-2 note) and this report (§2, §4, §8). The C1 matrix's "Eq. (18)" for $\langle\mathbf R\rangle/\langle\mathbf n\rangle^2=f(d)$ is now confirmed directly; revision 1's apparent agreement was an off-by-one coincidence. Cross-check with the same alias-aware helper: Bombelli–Henson–Sorkin Eqs. (2), (3) and Benincasa–Dowker Eqs. (10), (12) unchanged. Benincasa–Dowker define `\nn` as `\nonumber \\`, so their rows were split with that definition. Sorkin uses explicit `\eqno`. | `RETRIEVAL_LOG.md` R14-12 … R14-15 |
| R1-02 (minor) stale "(Abstract level)" in §2 | §2 References row rewritten: all five added keys are *Content checked*, with locators | §2 |
| R1-03 (minor) Bornemann `verified: true` without re-retrieval in revision 1 | All five sources were re-retrieved in the revision-2 session: four arXiv TeX bundles (SHA-256 prefixes equal to R14-8 … R14-11) and the Bornemann HTML, whose display (10), element `S1.E10`, was re-read | `RETRIEVAL_LOG.md` R14-12 … R14-16 |
| R1-04 (suggestion) pooled document-token check | `analyze.py` splits the printed output at the `=== TEST E2-k` headers and checks each test's table rows only against its own block. A test with an empty block fails its control. Re-running `analyze.py` on the committed inputs changes only the header line of `control_comparison.txt` (line 23). All other outputs are byte-identical, the CONTROL lines stay at lines 37–39 (E2S-01's locator), and all verdicts are unchanged. New discriminating control: 3.3333 is removed from the E2-1 block and printed in the E2-3 block of both outputs. The scoped check returns NOT-REPRODUCED for E2-1; a scratch-only variant with the r1 pooled logic returns REPRODUCED, so the r1 check would have masked this case. The r1 control (`negctl_doc_token_E2-1.txt`) still flips E2-1 to NOT-REPRODUCED | `control_comparison.txt`; `negctl_doc_token_scope.txt`; README `analyze.py` note |

Checks in revision 2 (this workspace; same host and toolchain as revision 1):
- `check_register.py --brief` gives RESULT: PASS (R27: 283 of 283 r8 statuses unchanged, 14 declared r9 rows present; R28: 46 register tags in Section 6 checked; R27/R28: 0 problems).
- The five negative controls (`--corrupt E2S-05:24.505`, `--inject E2S-03`, `--promote C1N-06 REVIEWED-CROSS-PROVIDER`, `--promote E2S-01 REVIEWED-SAME-PROVIDER`, `--corrupt B1-05:0.00517`) each exit 1.
- `check_register_r9.log` and the four `negctl_*.log` files were regenerated. They differ from revision 1 only in the recorded input-file hashes (TR, register, references, `control_comparison.txt`).
- `make verify`: SUMMARY: 30 passed, 0 failed (exit 0).
- `make replay-check`: BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed; the negative control fails 1/82 as required (exit 0).
- `make stage0-verify`: VERIFIED OK, both optimization levels (exit 0).
- `make clean` was run afterwards.
- The three `make` checks were run after all edits to the TR, register, references, retrieval log and `analyze.py`, and before this section was written. No check reads this section.
- `SHA256SUMS.txt` was regenerated over the 19 non-checksum files of `data/lab/d2_report/section6/`; it now includes the new `negctl_doc_token_scope.txt`.

Operational notes (revision 2):
- zsh here-documents failed again ("can't create temp file"). The helper `eqcount2.py` was written as a file in scratch.
- In the first BD recount, the generic `\nn`-as-`\nonumber` rule did not split rows at Benincasa–Dowker's `\nn` (which contains `\\`), and BD's later numbers came out four too low. This was caught by inspecting the source. The recount with BD's own definition reproduced Eqs. (10) and (12) before anything was recorded.
- Not re-run in revision 2: the historical and reimplementation binaries and the 3 × 400 ensembles (no simulation code changed; both the revision-1 author and the second reviewer reproduced them byte-identically). The nine `sim/lab/d2_report/check_section*.py` checkers were also not re-run (pre-existing failures, §5 item 9).

