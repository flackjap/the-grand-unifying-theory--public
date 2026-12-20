# G6 reproduction gap: re-execution of the B1 TEST 2 controls and the B6c ladders behind B6C-12, and an inventory of draft-cited families (task t1220-930aba)

*Author: Claude (research-author role), 2026-12-20. Revision 1, which addresses same-provider review r1 (findings F1–F5;
see §10). Not yet re-reviewed. This report changes no committed data, code, report, draft or register entry. Mapping
it into technical-report §10 and the claims register is a separate later task.*

> **Read first (inventory scope, review F1).** In this task's pre-registered inventory (`inventory.csv`, PREREG P7),
> **NOT-RE-RUN means "no re-execution record in technical-report §10.2 or in this task"**. It does not mean that no
> record exists in the repository. A repository-wide listing (Amendment A1-a, `prior_records.csv`,
> `inventory_all_records.csv`; §5.2) finds five committed re-execution records. **One of them is a governing
> NOT-REPRODUCED for a draft-cited family:** task t1220-a8a32f, B6d stage 2c (`REPORT_STAGE2C.md`, B6D-21 … B6D-28).
> So "0 NOT-REPRODUCED families" holds only within the P7 record sources. It is not a fact about the repository.

## 1. Governing verdicts (first)

| Item | Backs | Reference | Verdict | Wall (s) | Log |
|---|---|---|---|---|---|
| B1 | B1-02 … B1-10, B1-19 | `data/lab/b1/{summary,timeseries,comparison}.csv` | **REPRODUCED-WITHIN-TOLERANCE** | 2.36 | `data/lab/repro_g6_t1220-930aba/cmp_B1.txt` |
| G_h32 | B6C-12 | `data/lab/b6c/raw/G_h32.txt` | **REPRODUCED-WITHIN-TOLERANCE** | 25.86 | `cmp_G_h32.txt` |
| G_r80 | B6C-12 | `data/lab/b6c/raw/G_r80.txt` | **REPRODUCED-WITHIN-TOLERANCE** | 26.75 | `cmp_G_r80.txt` |
| G_ref | B6C-12 | `data/lab/b6c/raw/G_ref.txt` | **REPRODUCED-WITHIN-TOLERANCE** | 41.80 | `cmp_G_ref.txt` |
| G_h16 | B6C-12 | `data/lab/b6c/raw/G_h16.txt` | **REPRODUCED-WITHIN-TOLERANCE** | 101.26 | `cmp_G_h16.txt` |
| FT | B6C-12 (source cells) | the 16 `force_table.csv` rows and 36 `verdict.csv` rows of G_ref, G_h32, G_h16, G_r80 | **REPRODUCED-BYTE-IDENTICAL** | 0.05 | `cmp_FT.txt` |

- **[NUMERICAL_OBSERVATION]** No item is NOT-REPRODUCED and no item is NOT-DETERMINED. No grid was dropped. Every binding field of every item is string-identical to the committed reference. Commands: `python3 -I sim/lab/repro_g6_t1220-930aba/run.py {b1,build,grid <G>,ft}`, then `python3 -I sim/lab/repro_g6_t1220-930aba/compare.py`. Verdicts are in `data/lab/repro_g6_t1220-930aba/verdicts.csv`.
- **[NUMERICAL_OBSERVATION]** Why B1 is "within tolerance" and not byte-identical: the regenerated CSVs end lines with CRLF (Python `csv` default), while the committed files have LF line endings (`grep -c $'\r'`: 0 in the committed files, 9 / 5129 / 69 in the regenerated `summary` / `timeseries` / `comparison`). After removing `\r` the three files are byte-identical. P4 allows line-ending differences under WITHIN-TOLERANCE. `sim/lab/b1/run.py` uses `csv.writer` with its default CRLF terminator, which is the same under the original Python 3.9.6 and here. The committed LF endings therefore most likely come from line-ending normalization after generation (by git or by the snapshot process). That cause is **not established** here (review F4). The regenerated `sim/lab/b1/e7_control.cpp` is byte-identical to the committed one (information only).
- **[NUMERICAL_OBSERVATION]** Why the four grids are "within tolerance": in each raw file only the `ROW` lines differ (39, 39, 39 and 20 differing lines for G_h32, G_ref, G_h16 and G_r80), and they differ only in the excluded `wall_s` column. The line count, the line types and every other field, including all `F_raw`, `F_tail`, `F_ext`, `E_tot`, `Q_tot`, `solver_iters`, `solver_res` and `solver_conv` values at full printed precision (16 significant digits), are string-identical.
- **[NUMERICAL_OBSERVATION]** Information only: with the four regenerated raw files, plus the committed raw files of G_r40, G_r52 and G_z60, `analyze.py` writes `force_table.csv`, `verdict.csv` and `convergence_h.csv` that are byte-identical to the committed files as a whole. `configs.csv` differs only in its `wall_s` column (76 of 133 data rows). The `grid`, `Lrho` and `Lz` columns cited by the B6C-12 register Source have 0 differing rows. Since revision 1 this check is committed as `configs_check.py` → `cmp_FT_configs.txt` (information only, no verdict; Amendment A1-b, review F5). It was run on the `configs.csv` of the second re-execution (§3). This does **not** re-execute the G_r40, G_r52 and G_z60 grids. Their committed raw files were used as inputs.

## 2. Question and pre-registered conditions

The question is the one in `.lab/TASK.json`. The preregistration `PREREG.md` (SHA-256 `456ce765a59d1f2e0c33534a266285f6d7d8eca6b18442187179dc0dd0b6371b`, `PREREG.sha256.txt`, frozen 2026-12-20T11:53:58Z) fixed the following before the first run (B1 started at 11:54:26Z): the items, commands, reference files, binding and excluded fields (only `wall_s` and the `.time/.start/.watchdog` files), the four verdict rules, the 540 s per-command cap, the 1500 s total simulation cap, the run order B1 → G_h32 → G_r80 → G_ref → G_h16 → FT, and the drop rule. Its hash was re-checked at the end with `shasum -a 256 -c`, which returned `PREREG.md: OK`. `run.py` also checks the hash at the start of every step. **No rule was amended.** There were information-only additions after the freeze, and none of them can move an item verdict towards "reproduced". In revision 0 these were control C4b and the `inventory_entries.csv` / `n_numerical` inventory columns. In revision 1 they are the repository-wide record listing (`records.py`) and the configs.csv column check (`configs_check.py`). All are now recorded in one dated, separately hashed amendment, `AMENDMENT-A1.md` (SHA-256 `3f229c76e47512b40dec908a05652a225698c8c5e693c78b18a9337454b3e129`, `AMENDMENT-A1.sha256.txt`, frozen 2026-12-20T12:31:44Z). Disclosure: `records.py` and `configs_check.py` were written and first run a few minutes before the amendment text was hashed. All of this happened after review r1, and so after every pre-registered output had been seen (review F3).

- **[DERIVATION]** Premises: the frozen P3/P4 rules and the comparison logs `cmp_*.txt`. Each verdict above follows mechanically from `compare.py`. Since no binding mismatch was found, P4 assigns BYTE-IDENTICAL or WITHIN-TOLERANCE, depending on whether the compared bytes are equal.

## 3. Run record

| Step | Start (UTC) | Wall (s) | Exit | Archived wall (s) |
|---|---|---|---|---|
| B1 `run.py` | 11:54:26 | 2.27 | 0 | — |
| B1 `compare.py` | 11:54:29 | 0.09 | 0 | — |
| B6c build (`g++ -O3 -std=c++17 -Wall`) | 11:54:32 | 0.86 | 0 | — |
| G_h32 sweep | 11:54:33 | 25.86 | 0 | 230.01 |
| G_r80 sweep | 11:55:04 | 26.75 | 0 | 212.01 |
| G_ref sweep | 11:55:30 | 41.80 | 0 | 351.62 |
| G_h16 sweep | 11:56:12 | 101.26 | 0 | 823.00 |
| FT `analyze.py` | 11:57:56 | 0.05 | 0 | — |

- **[NUMERICAL_OBSERVATION]** Total simulation wall time was 198.03 s against the 1500 s cap. The longest single command took 101.26 s against the 540 s cap. Nothing timed out. After G_h32, the projected G_h16 cost was 25.86 × 823.00 / 230.01 ≈ 92.5 s, below both caps and the P5 deadline, so the drop rule did not apply. Source: `data/lab/repro_g6_t1220-930aba/runs.json`.
- **[NUMERICAL_OBSERVATION]** The sweeps ran 8.1–8.9× faster than the archived wall times. The archive notes a load average of about 7 on 8 cores; the load here was about 4.3–4.7. The cause of the rest of the speed-up is not established here. Wall time is an excluded field and does not affect any verdict.
- **[NUMERICAL_OBSERVATION]** Toolchain (`toolchain.txt`): Apple clang 21.0.0 (clang-2100.3.34.2) as both `c++` and `g++`, Python 3.14.8, Darwin 25.6.0 arm64. The B6c report (§ "Hashes and toolchain") records the same clang version and Python 3.14.8. The B1 report records Apple clang 21.0.0 and **Python 3.9.6**, so the B1 Python version differs from the original run. The differing version did not change any binding field.
- **[NUMERICAL_OBSERVATION]** Second, non-governing re-execution (revision 1, information only). The same unmodified tools were run in a scratch copy of the repository root (`$LAB_SCRATCH/rerun2/root`, with `LAB_SCRATCH=$LAB_SCRATCH/rerun2/scr` and the committed `runs.json` removed from the copy), so the committed `runs.json` was not touched. Order: build, G_h32, G_r80, G_ref, G_h16, FT, then B1. This differs from the pre-registered order, which is one reason the run is not governing. Walls: G_h32 32.71 s, G_r80 36.54 s, G_ref 59.82 s, G_h16 152.87 s, B1 2.27 s, with a simulation total of 284.25 s. All exits were 0 and nothing timed out. `compare.py` gave the same six verdicts. All six `cmp_*.txt` written in the copy are byte-identical to the committed ones (`cmp -s`). `verdicts.csv` differs only in its `wall_s` column. The longer walls sit alongside a higher host load (1/5/15-min load averages 2.34/4.38/8.22 at 12:32Z). Their cause is not established.
- **[NUMERICAL_OBSERVATION]** Isolation: every run used a fresh scratch copy (`$LAB_SCRATCH/g6/wc_B1`, `wc_FT`) or wrote stdout to `$LAB_SCRATCH/g6/raw/`. The binary was built in `$LAB_SCRATCH/g6/build/`. In each copy the files to be regenerated were deleted before the run. The SHA-256 manifests of `data/lab/b1/`, `data/lab/b6c/`, `sim/lab/b1/` and `sim/lab/b6c/` (54 files) before and after are identical (`cmp manifest_before.txt manifest_after.txt`, exit 0).

## 4. Discriminating controls (`controls.py`, `controls.log`)

| Control | Expected | Got |
|---|---|---|
| C1 unaltered copy of regenerated B1 outputs | reproduced | REPRODUCED-WITHIN-TOLERANCE |
| C2 B1 `summary.csv` baseline `q160` 69.5842213194 → …195 | NOT-REPRODUCED | NOT-REPRODUCED (mismatch listed) |
| C3 unaltered copy of regenerated G_ref raw | reproduced | REPRODUCED-WITHIN-TOLERANCE |
| C4 G_ref `F_raw`(R=24), last character (exponent digit) altered | NOT-REPRODUCED | NOT-REPRODUCED |
| C4b G_ref `F_raw`(R=24), last mantissa digit altered (16th significant digit) | NOT-REPRODUCED | NOT-REPRODUCED |
| C5 G_ref `wall_s`(R=24) 1.0798 → 1.0799 (timing only) | WITHIN-TOLERANCE | REPRODUCED-WITHIN-TOLERANCE |
| C6 committed G_ref raw against itself | BYTE-IDENTICAL | REPRODUCED-BYTE-IDENTICAL |

- **[NUMERICAL_OBSERVATION]** All 7 controls pass (`ALL CONTROLS PASS`), so P6 does not void any verdict. C4b was added after C4 was found to have altered an exponent digit. It is stricter, it is in the spirit of P6 item 4, and it cannot move any verdict towards "reproduced". It is recorded as Amendment A1-c. The reviewer's 9 additional controls on `compare.py` (review r1) also behaved correctly. They are the reviewer's evidence and are not committed here.

## 5. Inventory of draft-cited families

### 5.1 Pre-registered P7 inventory (`inventory.py` → `inventory.csv`, `inventory_entries.csv`; unchanged)

**Definition used throughout §5.1: NOT-RE-RUN = "no re-execution record in technical-report §10.2 or in this task".**
It is not a statement that no re-execution exists in the repository. See §5.2 for that.

The rule is the one in PREREG P7. Of the 297 main-table register entries, 269 are cited as `reg: ID` in the technical report or the popular article. The remaining 58 draft cites are `U-*`/`U10-*` unregistered rows, which have no register family. Families are keyed by (prefix, first report path in the Source cell), which gives 25 families: **7 REPRODUCED, 0 NOT-REPRODUCED, 18 NOT-RE-RUN (within the P7 record sources §10.2 + this task only).**

| Label | Prefix | With record / draft-cited (numerical+CC) | Family source |
|---|---|---|---|
| REPRODUCED | B1 | 11/19 (11) | `research/track-b/B1-e7-reproduction/REPORT.md` |
| REPRODUCED | B2 | 7/43 (18) | `research/track-b/B2_MFLS_BRANCH_CRITERIA.md` |
| REPRODUCED | B4K | 2/5 (3) | `research/track-b/B4k-krein-index/REPORT.md` |
| REPRODUCED | B4K | 1/2 (2) | `…/B4k-krein-index/REPORT_STEP2.md` |
| REPRODUCED | B6C | 1/19 (10) | `research/track-b/B6c-two-body-force-convergence/REPORT.md` |
| REPRODUCED | B6D | 6/8 (6) | `…/B6d-two-body-solver-control/REPORT_STAGE2B.md` |
| REPRODUCED | C1A | 4/30 (10) | `research/track-c/C1-virial-identity/AUDIT.md` |
| NOT-RE-RUN | B4K | 0/4 (3) | `…/B4k-krein-index/B4S_CONSISTENCY_AUDIT.md` |
| NOT-RE-RUN | B4K | 0/3 (3) | `…/REPORT_STEP3.md` (gap G1) |
| NOT-RE-RUN | B4K | 0/7 (4) | `…/REPORT_STEP3B.md` (gap G2) |
| NOT-RE-RUN | B4K | 0/7 (5) | `…/REPORT_STEP3C.md` (gap G3) |
| NOT-RE-RUN | B4K | 0/7 (1) | `…/REPORT_STEP4.md` |
| NOT-RE-RUN | B4K | 0/9 (2) | `…/REPORT_STEP5.md` |
| NOT-RE-RUN | B4S | 0/41 (17) | `research/track-b/B4s-linear-spectral/REPORT.md` (gap G5) |
| NOT-RE-RUN | B6 | 0/21 (6) | `research/track-b/B6-derived-vs-assumed/AUDIT.md` |
| NOT-RE-RUN | B6D | 0/3 (3) | `…/B6d-two-body-solver-control/REPORT.md` |
| NOT-RE-RUN | B6D | 0/9 (5) | `…/REPORT_STAGE2.md` |
| NOT-RE-RUN | B6D | 0/7 (5) | `…/REPORT_STAGE2C.md` (gap G7) |
| NOT-RE-RUN | B6D | 0/8 (7) | `…/REPORT_STAGE2D.md` (gap G7) |
| NOT-RE-RUN | C1N | 0/5 (0) | `research/track-c/C1-novelty-matrix/NOVELTY_MATRIX.md` |
| NOT-RE-RUN | E2S | 0/2 (0) | no report path in Source |
| NOT-RE-RUN | E2S | 0/5 (4) | `data/lab/d2_report` |
| NOT-RE-RUN | E2S | 0/2 (1) | `research/track-c/E2-section6-audit/PREREG.md` |
| NOT-RE-RUN | E2S | 0/1 (0) | `sim/lab/d2_section6` |
| NOT-RE-RUN | J1R | 0/2 (0) | no report path in Source |

- **[NUMERICAL_OBSERVATION]** 32 of the 269 draft-cited entries have a re-execution record *in the P7 sources* (§10.2 R1–R6 and S2B, plus this task). All 32 records are reproduced verdicts. 94 draft-cited NUMERICAL_OBSERVATION (87) or CONDITIONAL_CONSTRUCTION (7) entries have no re-execution record. All 11 numerical B1 entries now have one. In B6C only B6C-12 has one. Entry-level detail is in `inventory_entries.csv`.
- **[MODEL_ASSUMPTION]** The label REPRODUCED means only "at least one draft-cited entry of the family has a reproduced re-execution record" (P7). It is **not** a statement that the whole family was re-run, so the coverage counts must be read with it. Many uncovered entries are DERIVATION, OPEN_QUESTION, HYPOTHESIS or MODEL_ASSUMPTION entries, for which there is nothing to re-execute.
- **[MODEL_ASSUMPTION]** P7 limits the record sources to technical-report §10.2 and this task. Revision 0 left this scope as an open question and did not inspect the record directories that sit next to the family source reports. That was an error of scope, found by review r1 (F1). It is corrected in §5.2 without changing the P7 output.
- **[MODEL_ASSUMPTION]** The `generating_command` column of `inventory.csv` reads "as named in <family source report>" (P7 output, unchanged). The exact command and verdict file of every §10.2 row are now parsed from the §10.2 cells into `inventory_all_records.csv` (`s102_commands`, `s102_verdict_files`; review F2). For families with no §10.2 row, the exact generating command is **still not extracted**. That part of the success criterion is only partly met (§10).

### 5.2 All in-repo record sources (Amendment A1-a; information only; `records.py` → `prior_records.csv`, `inventory_all_records.csv`)

`records.py` discovers mechanically all 18 directories under `research/` whose names contain `reexec`, `xverify` or `xp-verify`, including this task's own. It quotes the governing-verdict text from each record's verdict file, and fails if a quote is absent or if a discovered directory is not in its curated table. Kinds: 5 RE-EXECUTION, 7 CROSS-VERIFICATION, 6 WORDING-AUDIT (the D2/D3 draft-fidelity audits, which are listed but never count). Command: `python3 -I sim/lab/repro_g6_t1220-930aba/records.py`.

Re-execution records outside §10.2 and outside this task:

| Task id | Record (verdict file) | Governing verdict (quoted from the record) | Family it re-executes | P7 label |
|---|---|---|---|---|
| t1219-d21a87 | `research/track-b/B4k-krein-index/reexec-step3ab-t1219-d21a87/REPORT.md` | REPRODUCED-WITHIN-TOLERANCE (step 3a); REPRODUCED-WITHIN-TOLERANCE (step 3b) | B4K `REPORT_STEP3.md`, `REPORT_STEP3B.md` (gaps G1, G2) | NOT-RE-RUN |
| t1220-b1229c | `research/track-b/B4s-linear-spectral/reexec-t1220-b1229c/REPORT.md` (`g5_final.txt`) | G5-CLOSED-VERDICT-FIELDS (reproduced for the pre-registered verdict fields only) | B4S `REPORT.md` (gap G5) | NOT-RE-RUN |
| **t1220-a8a32f** | `research/track-b/B6d-two-body-solver-control/reexec-stage2c-t1220-a8a32f/REPORT.md` (`data/lab/b6d/reexec_stage2c-t1220-a8a32f/verdicts.csv`) | **NOT-REPRODUCED** (governing; binding field `pilot.csv` `decision`: committed PARTIAL-GO, regenerated GO) | B6D `REPORT_STAGE2C.md` (B6D-21 … B6D-28; gap G7) | NOT-RE-RUN |
| t1219-df340f | `research/track-b/B6d-two-body-solver-control/reexec-stage2d-t1219-df340f/REPORT.md` | REPRODUCED-WITHIN-TOLERANCE | B6D `REPORT_STAGE2D.md` (gap G7) | NOT-RE-RUN |
| (none in path) | `research/track-b/B6d-two-body-solver-control/reexec-stage2b/REPORT.md` | 8 of 8 items reproduced | B6D `REPORT_STAGE2B.md` | REPRODUCED (this is §10.2 row S2B) |

- **[NUMERICAL_OBSERVATION]** **A prior governing NOT-REPRODUCED record exists for a draft-cited family:** task t1220-a8a32f, B6d stage 2c. P7 labels that family NOT-RE-RUN only because the record lies outside §10.2. This task did not re-examine that record. Its own report says that the NOT-REPRODUCED rests on a planning label computed from wall-clock times and not on any solver-output field. That is the record's statement, reproduced here without softening the verdict.
- **[NUMERICAL_OBSERVATION]** Labels over all record sources (`label_all_records`, information only; precedence NOT-REPRODUCED > REPRODUCED > CROSS-VERIFIED-ONLY > NO-RECORD-FOUND; only re-executions give the first two): **11 REPRODUCED (record exists), 1 NOT-REPRODUCED (record exists), 6 CROSS-VERIFIED-ONLY, 7 NO-RECORD-FOUND.** The seven families with no record of any kind are B6D `REPORT.md`, C1N `NOVELTY_MATRIX.md`, four E2S families and one J1R family. Several of them consist mainly of non-numerical entries (C1N, E2S, J1R have 0–4 numerical entries each; §5.1 table).
- **[MODEL_ASSUMPTION]** "REPRODUCED (record exists)" carries the same weakness as the P7 label: at least one re-execution reproduced *some* of the family's outputs. For B4S it covers only the pre-registered verdict fields of the G5 record. CROSS-VERIFIED-ONLY means an independent re-check (derivation audit or re-scoring of archived outputs) named at least one draft-cited ID of the family. It is not a re-execution. Two cross-verifications report ERROR-FOUND items (`B4k-krein-index/xp-verify`: 1; `B6-derived-vs-assumed/xverify`: 2). Those are claim-level findings of the cross-verifications and not reproduction verdicts. Their mapping is outside this task.
- **[OPEN_QUESTION]** `records.py` also finds 16 receipt-like directories under `data/lab/`. Its listing is built from the `research/` record directories. A `data/lab/` receipts directory with no `research/` record directory (none is known) would therefore not appear in it. The match was not checked one by one. For three cross-verifications no receipts directory is named in `prior_records.csv` (`(none found)`).

## 6. Model assumptions register (reproduction setup only; neutrality standard §3)

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Not assessed. The commands implement the classical M-FLS two-field model (registered in standard §4.1). | NOT APPLICABLE (not assessed) | standard §4.1 |
| Mathematical model | Radial M-FLS evolution (B1), static axisymmetric two-body σ solve with the constrained in-phase ansatz (B6c) | IMPOSED (by the committed code; unchanged) | `sim/e7_radial.cpp`, `sim/lab/b6c/e7_two_body_param.cpp` |
| Discretization | B1: dr ∈ {0.1, 0.05, 0.025}, r_max ∈ {40, 80, 160}; B6c: grids G_ref, G_h32, G_h16, G_r80 | COMPUTATIONAL | `sim/lab/b1/run.py`, B6c command C2b |
| Regulator / cutoff | B6c 5000-iteration σ-solver cap; finite boxes | COMPUTATIONAL | B6c report |
| Boundary conditions | B1 outgoing/fixed; B6c origin-centred Robin exterior (as committed) | COMPUTATIONAL | committed code |
| Other numerical choices | Apple clang 21.0.0, `-O3`; double precision; deterministic, no seeds | COMPUTATIONAL | `toolchain.txt` |
| Excitation ladder X0–X5 | Not assessed by this task. Reproducibility of outputs is not evidence at any ladder level. | NOT APPLICABLE | — |
| Geometric facets | Not assessed | NOT APPLICABLE | — |
| Result type | Reproducibility check of committed commands (none of existence, stability, formation or construction) | — | this report |
| Scope sentence (N3) | See §7. | | |

## 7. Scope and the scoped G6 statement

- **[MODEL_ASSUMPTION] N3 scope.** These verdicts hold only for the unmodified committed commands, re-executed on this host (Darwin 25.6.0 arm64) with Apple clang 21.0.0 at `-O3` and Python 3.14.8. They are statements of **reproducibility only**. They say nothing about the accuracy of the radial or two-body solvers (for example the σ-solver cap error, B6c OQ1, B6D-20), continuum or joint (L, h) limits, the validity of the B6c conditional construction or of its exterior-condition choice (B6D-16, B6D-17, B6D-19, B6D-30, B6D-31), other hosts, compilers or flags, or the foundational Dynamic-Space Hypothesis. A reproduced output can still be wrong physics. It only shows that the committed numbers follow from the committed code.
- **[NUMERICAL_OBSERVATION] Scoped G6 statement, ready for later mapping.** G6 is closed for reproducibility on this host and toolchain for the two named parts. (i) The B1 TEST 2 grid and boundary controls (`python3 sim/lab/b1/run.py`, `python3 sim/lab/b1/compare.py`; 8 cases) regenerate `summary.csv`, `timeseries.csv` and `comparison.csv` with every field string-identical (CRLF vs LF only): REPRODUCED-WITHIN-TOLERANCE for B1-02 … B1-10 and B1-19. (ii) B6c command C2b on G_ref, G_h32, G_h16 and G_r80 regenerates every non-`wall_s` field of `raw/<ID>.txt` (REPRODUCED-WITHIN-TOLERANCE), and `analyze.py` on the regenerated files reproduces the B6C-12 rows of `force_table.csv` and `verdict.csv` byte-identically (REPRODUCED-BYTE-IDENTICAL). The open-ended remainder of G6 ("every other draft-cited family not in §10.2") is replaced by two explicit lists. (a) The pre-registered `inventory.csv` lists 18 families labelled NOT-RE-RUN, where NOT-RE-RUN means *no re-execution record in §10.2 or in this task*, and 94 numerical/conditional draft-cited entries with no such record. (b) The information-only `inventory_all_records.csv` / `prior_records.csv` (Amendment A1-a) shows that, of those 18 families, four have a reproduced re-execution record elsewhere in the repository: B4K step 3 and step 3b (t1219-d21a87), B4S (t1220-b1229c, verdict fields only) and B6D stage 2d (t1219-df340f). **One, B6D stage 2c, has a governing NOT-REPRODUCED re-execution record (t1220-a8a32f).** Six are cross-verified only, and seven have no record of any kind. A family with no re-execution record is a reproduction gap, not a failure. The stage-2c NOT-REPRODUCED is a recorded reproduction failure of that family's committed outputs on its record's terms. This task neither re-assessed nor softened it.
- **[OPEN_QUESTION]** Reproducibility on other hosts and compilers, and at other optimization levels, is not established. Neither are the G_r40, G_r52 and G_z60 B6c grids (not re-run; they enter B6C-12 only through the stated failure clause for L_ρ = 52 and L_z = 60).

## 8. Repository checks

Run in a scratch copy of the tree (`$LAB_SCRATCH/checks`, because the targets build binaries into `sim/`). They were run in revision 0 and re-run in revision 1 on the revised tree, with identical summary lines:

- `make verify`: `SUMMARY: 30 passed, 0 failed` (exit 0).
- `make replay-check`: `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`; `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed`; `[PASS] --self-test-fail exited with status 1 on single-field boundary corruption (1/82 failed) as required.` (exit 0).
- `make stage0-verify` was not run. This change touches no code or data it checks, and the runner runs it at integration.

## 9. Files

- `research/track-b/repro-g6-t1220-930aba/`: `PREREG.md`, `PREREG.sha256.txt` (unchanged), `AMENDMENT-A1.md`, `AMENDMENT-A1.sha256.txt` (revision 1), `REPORT.md`.
- `sim/lab/repro_g6_t1220-930aba/`: `run.py` (scratch-copy setup, caps, run record), `compare.py` (P4 verdicts), `controls.py` (P6), `manifest.sh`, `inventory.py` (P7). Revision 1 adds `records.py` (A1-a) and `configs_check.py` (A1-b). The five revision-0 scripts are unchanged.
- `data/lab/repro_g6_t1220-930aba/`: `verdicts.csv`, `cmp_B1.txt`, `cmp_G_h32.txt`, `cmp_G_r80.txt`, `cmp_G_ref.txt`, `cmp_G_h16.txt`, `cmp_FT.txt`, `controls.log`, `runs.json`, `toolchain.txt`, `manifest_before.txt`, `manifest_after.txt`, `inventory.csv`, `inventory_entries.csv`, `SHA256SUMS.txt`. Revision 1 adds `prior_records.csv`, `inventory_all_records.csv` and `cmp_FT_configs.txt`. The revision-0 files other than `SHA256SUMS.txt` are unchanged.
- Raw solver stdout and the scratch copies stay in `$LAB_SCRATCH/g6/` and `$LAB_SCRATCH/rerun2/` (not evidence; regenerable with the commands above).

## 10. Response to review r1 (same-provider, fresh session)

| Finding | Disposition |
|---|---|
| F1 (major): inventory labels families NOT-RE-RUN although committed re-execution records exist, one of them a governing NOT-REPRODUCED | **Fixed.** P7 output kept as pre-registered. NOT-RE-RUN is defined as "no record in §10.2 or this task" at the top of the report, in §5.1 and in §7. Added a repository-wide listing (A1-a, `records.py`, `prior_records.csv`, `inventory_all_records.csv`; §5.2) with task id, verdict file, quoted governing verdict and the families each record bears on. The prior NOT-REPRODUCED record t1220-a8a32f (stage 2c) is stated explicitly in the read-first box, §5.2 and §7. "0 NOT-REPRODUCED" is no longer presented as a repository-wide fact. |
| F2 (minor): generating command and verdict file not extracted | **Partly fixed.** The exact §10.2 command and verdict file are parsed from the row cells (`s102_commands`, `s102_verdict_files`). Records outside §10.2 now give their exact verdict file. **Still open:** for families with no §10.2 row, the exact generating command is not extracted, so that part of the success criterion is only partly met. |
| F3 (minor): "No amendment was made" vs post-freeze additions | **Fixed.** §2 reworded. C4b, the information-only inventory columns and the revision-1 additions are recorded in the dated, separately hashed `AMENDMENT-A1.md`. |
| F4 (suggestion): why committed B1 files are LF | **Done.** One sentence in §1: most likely post-generation normalization; cause not established. |
| F5 (suggestion): commit configs.csv column check | **Done.** `configs_check.py` → `cmp_FT_configs.txt` (information only), run on the configs.csv of a second full isolated re-execution (§3). |
