# Independent Cross-Provider Faithfulness and Primary-Record Audit of Technical Report Section 10

- **Task ID:** `t1223-96f0ef` (Track D)
- **Author provider:** Antigravity (independent cross-provider review)
- **Date (UTC):** 2026-12-23 (Revision 1: addresses cross-provider review findings R1–R7; zero sealed verdicts altered)
- **Audited artifact:** `publication/2026-12/TECHNICAL_REPORT.md`, Section 10 (§§10.1–10.5, lines 953–1040, between `<!-- D2-SECTION-10-BEGIN -->` and `<!-- D2-SECTION-10-END -->`)
- **Authoritative register:** `publication/2026-12/CLAIMS_REGISTER.md` (including dated per-entry notes)
- **Scope:** Review only. Zero edits to `publication/2026-12/**`, zero edits to any primary record, review record, checker, value map, frozen/historical file, or threshold; zero solvers, re-execution pipelines, or physics runners executed.

---

## 1. Executive Summary and $H_0$ Decision

- **[DERIVATION]** (Premises: pre-registered $H_0$ decision rule in `research/track-d/D2-s10-xverify-t1223-96f0ef/PREREG.md` §3, sealed before any in-scope line was opened; unblinded genuine-unit tallies in `data/lab/d2_s10_xverify_t1223-96f0ef/coverage.log` produced by `python3 -I sim/lab/d2_s10_xverify_t1223-96f0ef/coverage.py`.) **$H_0$ is `REFUTED`.** Across the 59 genuine in-scope classified units of Section 10 (§§10.1–10.5), 53 units are `FAITHFUL` and **6 genuine units received sealed defect verdicts** (2 `FACTUAL-MISMATCH`, 2 `OVERCLAIM`, 2 `PRIMARY-MISMATCH`; 0 `REGISTER-DRIFT`, 0 `UNVERIFIED-GAP`). Per the Revision 1 reviewer-disposition note on Finding F2 (§4, R2), F2 is better read as a stale-context / missing cross-reference defect rather than a strict `FACTUAL-MISMATCH` against its cited §10.2 records; `verdicts.csv` is preserved unchanged per PREREG §6, and **$H_0$ is `REFUTED` independently through F1 and F3–F6** (5 unambiguous defects).
- **[DERIVATION]** (Premises: committed `data/lab/b4k/reexec_step3c-t1221-0eef92/verdicts.csv`, `data/lab/b4k/reexec_step3c_b-t1222-5d975e/verdicts.csv`, and the §3 tables of both records' `REPORT.md`, plus PREREG §7 composition rule; supplementary consistency checked against `cmp_bracket.txt` and `cmp_summary.txt`; `data/lab/d2_report/r25_s10-t1222-1f7457/coverage.csv` was **not** used as input.) **Independent G3 per-item composition verdict (`U10-23`, row `G3`):** **`AGREE`**. All 18 original binding items of `t1221-0eef92` are covered by exact-field `IDENTICAL` matches: 12 by `t1221-0eef92`, 4 (`I5`–`I8` at `(0.30, 0.1, 60)` with byte-equal reference strings) by `t1222-5d975e`, and the 2 span items (`C2`, `C3`) part by part across the two records; **0 original items remain `NOT-DETERMINED`**.
- **[NUMERICAL_OBSERVATION]** (Command: `python3 -I sim/lab/d2_s10_xverify_t1223-96f0ef/check_g3_and_hashes.py`.) All 10 SHA-256 digests quoted in genuine Section 10 lines for committed files present in the workspace (8 full 64-character digests and 2 eight-character prefixes) match independently recomputed SHA-256 values (`0` mismatches; `data/lab/d2_s10_xverify_t1223-96f0ef/hash_checks.csv`).
- **[NUMERICAL_OBSERVATION]** (Command: `python3 -I sim/lab/d2_s10_xverify_t1223-96f0ef/coverage.py`.) All 48 unique `[reg: ID; KIND; STATUS]` tags cited across Section 10 exist in `publication/2026-12/CLAIMS_REGISTER.md` and match the register's `Kind` and `Status` cells (`0` metadata mismatches).
- **[NUMERICAL_OBSERVATION]** (Command: `python3 -I sim/lab/d2_s10_xverify_t1223-96f0ef/coverage.py`.) On the 12 blinded seeded control mutants (`SEED = 20261223`), the audit achieved **12/12 (100.0%) detection** and **12/12 (100.0%) exact-class match** prior to unblinding.
- **[MODEL_ASSUMPTION]** Detection on these 12 seeded mutant types tests sensitivity to targeted hash, numeric/wall-time, verdict-word, tally, register-status/Kind, and N3-scope perturbations; **it does not establish semantic completeness** against arbitrary subtle or unanticipated errors, and its sensitivity evidence is further weakened by the co-presence of unmutated genuine twins and stylistic distinctiveness of appended clauses (§3).

---

## 2. Snapshot Verification, Seals, and Blindness Record

- **[NUMERICAL_OBSERVATION]** (Command: `shasum -a 256 publication/2026-12/TECHNICAL_REPORT.md publication/2026-12/CLAIMS_REGISTER.md` and `python3 -I sim/lab/d2_s10_xverify_t1223-96f0ef/coverage.py`.) Both audited publication files match the pinned SHA-256 digests in `.lab/TASK.json` bit-for-bit, with zero snapshot-hash deviation:
  - `publication/2026-12/TECHNICAL_REPORT.md`: `2ae9776b175d888a8aad0279d9250eee42a881a6885601b9606dea6f11abd6a2` (`MATCH`)
  - `publication/2026-12/CLAIMS_REGISTER.md`: `0a78c128459d6f3e08d380a4897856be2de072deece8f982ba1a7c3c82592beb` (`MATCH`)
- **[NUMERICAL_OBSERVATION]** (Commands: `shasum -a 256 -c research/track-d/D2-s10-xverify-t1223-96f0ef/PREREG.sha256.txt data/lab/d2_s10_xverify_t1223-96f0ef/verdicts.sha256.txt`; CRLF-reconstruction verification command in `sim/lab/d2_s10_xverify_t1223-96f0ef/README.md` step 1; and `python3 -I sim/lab/d2_s10_xverify_t1223-96f0ef/coverage.py`.) Cryptographic seal verification on the committed tree:
  - `PREREG.md` (`PREREG.sha256.txt`, sealed before any in-scope Section 10 line, register line, or primary record was opened): `0acb1eb7a5f4271df668c0b68997e36758885127a001988147c1483d36807b13` — **raw `shasum -a 256 -c` OK**.
  - `verdicts.csv` (`verdicts.sha256.txt`, sealed before unblinding `controls_key.csv` or reading Section 10 body lines; unchanged thereafter): `e6c6a97f0e4487ca88f3b277a6d692c3d615e138078d55326ac9661fd2426b34` — **raw `shasum -a 256 -c` OK**.
  - `controls_key.csv` (`controls_key.sha256.txt`, sealed by `make_controls.py` over `csv.writer`'s CRLF bytes before blind scoring): **disclosed Deviation D1 (CRLF→LF transport normalization; see §9)**. Raw `shasum -a 256 -c controls_key.sha256.txt` FAILS on the committed LF file (`1805391d250d9c8cee1db27bfd2eb7cf94ac410dda07d8a8b477d9c43bae3923`, 0 CR bytes); restoring CRLF (`raw.replace(b"\n", b"\r\n")`) reproduces the original sealed digest `330a7204e3da28911abb8bd0a27275920aa1d0c335fece9612b87aa0ae87334d` bit-for-bit, and fresh `make_controls.py` regeneration in scratch matches both the CRLF seal and the committed LF bytes. The original `controls_key.sha256.txt` is preserved unchanged (no silent re-sealing).
- **[MODEL_ASSUMPTION]** Pre-sealing read order (recorded verbatim in `PREREG.md` §1): only `AGENTS.md`, `docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md`, `.lab/TASK.json`, `.lab/LIMITS.json`, `ls -la .lab/`, `.lab/result.schema.json`, the SHA-256 command on the two publication files, a heading/marker-only grep (`grep -nE 'D2-SECTION|^#{1,4} '`) on `TECHNICAL_REPORT.md`, and `python3 --version`/environment checks were run before sealing `PREREG.md`. Because the sanitized workspace is not a Git repository and has no external timestamp authority, pre-sealing chronology is author-attested; content integrity is hash-verified.
- **[NUMERICAL_OBSERVATION]** (Commands: `python3 -I sim/lab/d2_s10_xverify_t1223-96f0ef/make_controls.py` and `python3 -I sim/lab/d2_s10_xverify_t1223-96f0ef/coverage.py`.) Mechanical extraction between lines 953 and 1040 found **59** genuine in-scope units (§10.1: 7, §10.2: 12, §10.3: 6, §10.4: 11, §10.5: 23; 0 multi-label or non-bold anomalies), matching the planning-time count in `.lab/TASK.json` identically. Of these 59 genuine units, 57 are strong units (`is_strong=1`) and all 57 are traced in `data/lab/d2_s10_xverify_t1223-96f0ef/primary_trace.csv` across **78 validated rows** (0 malformed rows; outcomes strictly in the PREREG §4.2 vocabulary: 71 `MATCH`, 7 `MISMATCH`, 0 `ABSENT`, 0 `UNVERIFIABLE`; dense strong units L1002, L1008, and L1009 are traced field-by-field across 11, 5, and 5 rows respectively, while simpler strong units are traced at unit/record granularity).

---

## 3. Seeded Control-Mutant Results (Unblinded)

- **[NUMERICAL_OBSERVATION]** (Command: `python3 -I sim/lab/d2_s10_xverify_t1223-96f0ef/coverage.py`.) All 12 seeded control mutants (`SEED = 20261223`, shuffled with the 59 genuine units into 71 opaque `S10-AUD-001`–`S10-AUD-071` rows in `statements.csv`) were detected (12/12 = 100.0%) and matched their pre-registered expected verdict class (12/12 = 100.0%):

| Audit ID | Base Line | Mutant Type | Expected Verdict | Blind Verdict | Detected | Exact Class | Mutation Note |
|---|---:|---|---|---|---|---|---|
| `S10-AUD-005` | L1002 | `changed_hash` | `PRIMARY-MISMATCH` | `PRIMARY-MISMATCH` | YES | YES | `ab6d36f8->ab7d39f8` |
| `S10-AUD-060` | L974 | `changed_hash` | `PRIMARY-MISMATCH` | `PRIMARY-MISMATCH` | YES | YES | `b05d1b0b4bc6->b06d1e0b4bc6` |
| `S10-AUD-010` | L973 | `changed_numeric_or_walltime` | `PRIMARY-MISMATCH` | `PRIMARY-MISMATCH` | YES | YES | `3.0s->8.6s` |
| `S10-AUD-050` | L1004 | `changed_numeric_or_walltime` | `PRIMARY-MISMATCH` | `PRIMARY-MISMATCH` | YES | YES | `2.66->4.26` |
| `S10-AUD-019` | L1027 | `changed_tally` | `FACTUAL-MISMATCH` | `FACTUAL-MISMATCH` | YES | YES | `8 items->7 items` |
| `S10-AUD-028` | L1008 | `changed_tally` | `FACTUAL-MISMATCH` | `FACTUAL-MISMATCH` | YES | YES | `12/12->10/12` |
| `S10-AUD-030` | L1032 | `changed_verdict_word` | `FACTUAL-MISMATCH` | `FACTUAL-MISMATCH` | YES | YES | `NOT-REPRODUCED->REPRODUCED` |
| `S10-AUD-046` | L979 | `changed_verdict_word` | `FACTUAL-MISMATCH` | `FACTUAL-MISMATCH` | YES | YES | `PASS->FAIL` |
| `S10-AUD-070` | L990 | `scope_widening_n3_continuum` | `OVERCLAIM` | `OVERCLAIM` | YES | YES | appended continuum/DSH overclaim |
| `S10-AUD-009` | L1037 | `scope_widening_n3_host_od` | `OVERCLAIM` | `OVERCLAIM` | YES | YES | appended cross-host/OD overclaim |
| `S10-AUD-056` | L981 | `wrong_register_kind` | `REGISTER-DRIFT` | `REGISTER-DRIFT` | YES | YES | `NUMERICAL_OBSERVATION->ESTABLISHED` |
| `S10-AUD-049` | L1038 | `wrong_register_status` | `REGISTER-DRIFT` | `REGISTER-DRIFT` | YES | YES | `U10_as_CONFIRMED` |

- **[MODEL_ASSUMPTION]** **Control-mutant design limitations (semantic completeness and twin/style caveats, R5):** Detection on these 12 mutant classes does **not** establish semantic completeness; undetected subtle defects outside these classes remain possible. Moreover, because all 59 unmutated genuine units sit in `statements.csv` alongside the 12 mutants derived from them, a near-duplicate contrast between twins can expose mutants without consulting primary records, and the appended-clause mutants (`S10-AUD-070`, `S10-AUD-009`, `S10-AUD-049`) differ visibly in prose style from the rest of Section 10. Consequently, 12/12 detection is weak evidence of audit sensitivity. Future audits should consider holding out mutated units' genuine twins from the blinded deck or restricting mutations to single-token edits.

---

## 4. Defect Findings on Genuine Section 10 Units (No Edits Applied)

- **[DERIVATION]** (Premises: sealed blind verdicts in `data/lab/d2_s10_xverify_t1223-96f0ef/verdicts.csv`, unblinded line mapping in `controls_key.csv` via `coverage.py`, and primary-record traces in `primary_trace.csv`.) Six genuine units of Section 10 received sealed defect verdicts. Proposed corrections below are **not applied** (review-only task).

### Finding F1 — `TECHNICAL_REPORT.md` line 982 (§10.2, `S10-AUD-058`, unit #16): `FACTUAL-MISMATCH`
- **[NUMERICAL_OBSERVATION]** (Command: `python3 -I -c "import csv; t=[r for r in csv.DictReader(open('data/lab/b6d/stage2b/timing.csv')) if r['phase']=='ladder_G_h32' and r['job']!='__command__']; l=[r for r in csv.DictReader(open('data/lab/b6d/stage2b/ladder.csv')) if r['id']=='G_h32']; j=[(i,ln.strip()) for i,ln in enumerate(open('data/lab/b6d/reexec_stage2b/runs.json'),1) if 'LADDER G_h32' in ln]; print(f'timing_G_h32_solves={len(t)} ladder_G_h32_rows={len(l)} runs_json={j}')"` → `timing_G_h32_solves=10 ladder_G_h32_rows=20 runs_json=[(106, '"stdout_last": "LADDER G_h32: 10 solves, 6.1s, failed/killed: [], compute used 46.7s",')]`.) Line 982 states: *"R6 re-runs one of the **12** stage-2b solves of the G_h32 ladder at one separation"*. In the committed primary records, the `G_h32` stage-2b ladder consists of **10** solves (`1` `single0` + `9` `two` solves at $R\in\{23,24,25,29,30,31,35,36,37\}$, `data/lab/b6d/stage2b/timing.csv` lines 22–31, logged verbatim at `data/lab/b6d/reexec_stage2b/runs.json` line 106 as `"LADDER G_h32: 10 solves"` and yielding `20` checkpoint rows in `data/lab/b6d/stage2b/ladder.csv`), not 12. (12 is the count of binding `(grid, R0)` cells across four grids, not the number of solves in `G_h32`.)
- **[CONDITIONAL_CONSTRUCTION]** **Proposed correction (not applied; conditional on a future authorized Section 10 correction task):** Replace *"one of the 12 stage-2b solves of the G_h32 ladder"* at line 982 with *"one of the 10 stage-2b solves (20 checkpoint rows) of the G_h32 ladder"*.

### Finding F2 — `TECHNICAL_REPORT.md` line 991 (§10.3, `S10-AUD-045`, unit #22): sealed `FACTUAL-MISMATCH` (see r1 disposition note)
- **[DERIVATION]** (Premises: `TECHNICAL_REPORT.md` line 991 text under undated heading `### 10.3 How to reproduce each covered family`; `data/lab/d2_repro/PREREG.md` row `R3` [TEST 1 only]; `data/lab/repro_g6_t1220-930aba/verdicts.csv` row `B1` [`REPRODUCED-WITHIN-TOLERANCE`]; `research/track-b/repro-g6-t1220-930aba/REPORT.md` §§1, 7; and `TECHNICAL_REPORT.md` line 1009 [§10.4 row `G6`].) Line 991 states unqualifiedly: *"the TEST 2 grid and boundary controls (`python3 sim/lab/b1/run.py`, `compare.py`) were not re-run."* No qualifier restricts this negation to the 2026-12-13 §10.2 audit and no pointer refers to §10.4 row `G6`, whereas in the pinned snapshot committed record `t1220-930aba` re-executed `python3 sim/lab/b1/run.py` and `compare.py` with verdict `REPRODUCED-WITHIN-TOLERANCE` (reported at line 1009).
- **[DERIVATION]** **Reviewer-disposition note (2026-12-23, Revision 1; R2):** (Premises: PREREG §6 verdict immutability rule; line 991's exact citations `[reg: B1-01]` and `[unreg: U10-7]`; `data/lab/d2_repro/PREREG.md` row `R3`; PREREG §5 `FACTUAL-MISMATCH` definition; and Findings F1, F3–F6.) The sealed blind verdict `FACTUAL-MISMATCH` in `verdicts.csv` is preserved unchanged per PREREG §6, but overstates the defect class: `"were not re-run"` is accurate for the §10.2 (2026-12-13) audit and agrees with the records line 991 cites (`data/lab/d2_repro/PREREG.md` R3 and `B1-01`), whereas `t1220-930aba` is cited only at line 1009. F2 is therefore better read as a **stale-context / missing date-scope or missing §10.4 G6 cross-reference defect** (the same issue line 983 avoids via `" (§10.4)"`). **$H_0$ is `REFUTED` regardless through Findings F1 and F3–F6.**
- **[CONDITIONAL_CONSTRUCTION]** **Proposed correction (not applied; conditional on a future authorized Section 10 correction task):** Replace *"were not re-run."* at line 991 with *"were not re-run in the §10.2 (2026-12-13) audit; their later re-execution is recorded in §10.4 row G6 (`t1220-930aba`)."*

### Finding F3 — `TECHNICAL_REPORT.md` line 1003 (§10.4, row `B6d-S1/2a`, `S10-AUD-068`, unit #29): `OVERCLAIM`
- **[DERIVATION]** (Premises: `TECHNICAL_REPORT.md` line 1003 text; `research/track-b/B6d-two-body-solver-control/reexec-stage1-2a-t1221-6e3d9b/REPORT.md` §2b lines 250 and 255, §6 line 497, and §7 line 536; and PREREG §5 `OVERCLAIM` definition.) Line 1003 states: *"the record discloses that its first attempt built `sim/verify_regressions` in-tree (accepted as a limitation)"*. In the cited primary record, finding `6e-R1` is severity `critical` with disposition `ACCEPTED-AS-LIMITATION; owner disposition requested` (line 250), explicitly described as *"The 6e-R1 governance failure of t1221-6e3d9b is recorded, not cured (§2b)"* (line 497) and carrying an explicit unresolved **`6e-R1 owner question (OPEN_QUESTION)`** (lines 255, 536: whether the owner accepts the `t1221-6e3d9b` numerical evidence or requires a fresh re-execution). Truncating the disposition to *"(accepted as a limitation)"* omits the open owner-disposition caveat and reads as if the governance failure were accepted.
- **[CONDITIONAL_CONSTRUCTION]** **Proposed correction (not applied; conditional on a future authorized Section 10 correction task):** Replace *"(accepted as a limitation)"* at line 1003 with *"(recorded as critical limitation `6e-R1`, not cured; owner disposition of `6e-R1` remains open)"*.

### Finding F4 — `TECHNICAL_REPORT.md` line 1004 (§10.4, row `E2-R`, `S10-AUD-008`, unit #30): `PRIMARY-MISMATCH`
- **[DERIVATION]** (Premises: `TECHNICAL_REPORT.md` line 1004 text; `sim/lab/e2_xverify_t1222-755f26/run.py` line 8; `data/lab/e2_xverify_t1222-755f26/runs.json` command `[2]`; `sim/lab/d2_section6/README.md`; `sim/lab/e2_xverify_t1222-755f26/README.md`; `docs/research/review-records/t1222-755f26/r0-claude-inv543.json`; `publication/2026-12/CLAIMS_REGISTER.md` line 42; and PREREG §5 `PRIMARY-MISMATCH` definition.) Line 1004 has two primary-record mismatches:
  1. **Wrong README path for steps 0–5:** Column 3 cites *"replay of `sim/lab/e2_xverify_t1222-755f26/README.md` (steps 0–5) recorded in `data/lab/e2_xverify_t1222-755f26/runs.json`"*. `sim/lab/e2_xverify_t1222-755f26/README.md` has no numbered steps 0–5; per `sim/lab/e2_xverify_t1222-755f26/run.py:8` (`P='sim/lab/d2_section6'`) and `runs.json` command `[2]` (`sed -n "/^# 0\./,/^# 6\./p" $P/README.md`), steps 0–5 belong to **`sim/lab/d2_section6/README.md`** (replayed via the companion `sim/lab/e2_xverify_t1222-755f26/README.md` driver).
  2. **Stale undated snapshot claim (shared with `CLAIMS_REGISTER.md` r17 note; R7):** Column 2 states *"no review record of that task is in this snapshot"*. In the pinned snapshot, the accepting cross-provider review record `docs/research/review-records/t1222-755f26/r0-claude-inv543.json` (PR #131, `verdict: "accept"`, `independence: "cross-provider"`, `reviewed_at: 2026-12-22T08:16:37+01:00`) **is present** (unlike row `G3` at line 1002, which r25 properly dated to *"was not in this task's authoring snapshot of 2026-12-22 and is not cited here"*). Note that `publication/2026-12/CLAIMS_REGISTER.md` line 42 (the dated D1 r17 revision note) carries the same stale wording (*"its review record is absent from this snapshot"*), so line 1004 is faithful to the dated r17 register note while stale against the workspace; a follow-up correction task should handle line 1004, line 1038, and the register r17 note together, claiming **no register status change**.
- **[CONDITIONAL_CONSTRUCTION]** **Proposed correction (not applied; conditional on a future authorized Section 10 / register-note correction task):** At line 1004, (a) change *"replay of `sim/lab/e2_xverify_t1222-755f26/README.md` (steps 0–5)"* to *"replay of `sim/lab/d2_section6/README.md` (steps 0–5) via `sim/lab/e2_xverify_t1222-755f26/README.md`"*, and (b) either cite `docs/research/review-records/t1222-755f26/r0-claude-inv543.json` (verdict `accept`, cross-provider; provenance only, no register status change) or date the absence phrase to *"was not in the r24 authoring snapshot of 2026-12-22 and was not cited in r24"*, aligning the dated D1 r17 note at `CLAIMS_REGISTER.md:42` accordingly without changing any register status.

### Finding F5 — `TECHNICAL_REPORT.md` line 1022 (§10.5, row `U10-6`, `S10-AUD-022`, unit #42): `OVERCLAIM`
- **[DERIVATION]** (Premises: `TECHNICAL_REPORT.md` lines 985 and 1022; `data/lab/d2_repro/cmp_R5.txt`; `data/lab/d2_repro/rev1/diag_dgeev.txt`; `data/lab/b4k/step2/SHA256SUMS.txt`; and PREREG §5 `OVERCLAIM` definition.) Line 1022 states unqualifiedly as `[NUMERICAL_OBSERVATION]`: *"R5 `dgeev` scratch hashes differ only through the wall-time lines; printed columns unchanged; no evidence on B4S-14"*. In the primary records, the committed step-2 reference `dgeev_*.txt` files are **uncommitted** (only their SHA-256 digests appear in `data/lab/b4k/step2/SHA256SUMS.txt`), and `rev1/diag_dgeev.txt` compares only two fresh runs (`diag1`, `diag2`) against `R5` on a single export (`k0_export_w300_r40.txt`). Line 985 (§10.2) properly states as `[DERIVATION]`: *"Hence the `dgeev` hash difference is expected from the wall-time lines alone. The committed reference eigenvalue lines cannot be compared directly because those files are not committed"*, whereas line 1022 drops that binding caveat and flattens the inference into an unconditional observation.
- **[CONDITIONAL_CONSTRUCTION]** **Proposed correction (not applied; conditional on a future authorized Section 10 correction task):** Replace *"R5 `dgeev` scratch hashes differ only through the wall-time lines"* at line 1022 with *"R5 `dgeev` scratch hash differences are expected from the wall-time lines alone (per same-run repeat diagnostic on one export; committed reference `dgeev` files are uncommitted and not directly compared)"*.

### Finding F6 — `TECHNICAL_REPORT.md` line 1038 (§10.5, row `U10-22`, `S10-AUD-002`, unit #58): `PRIMARY-MISMATCH`
- **[DERIVATION]** (Premises: `TECHNICAL_REPORT.md` line 1038 text; `docs/research/review-records/t1222-755f26/r0-claude-inv543.json`; `data/lab/d2_report/r24_s6_s10-t1222-d23a88/recheck.log` line 45; `publication/2026-12/CLAIMS_REGISTER.md` line 42; and PREREG §5 `PRIMARY-MISMATCH` definition.) Line 1038 states in the present tense: *"no review record in this snapshot"*. As in Finding F4(2), `docs/research/review-records/t1222-755f26/r0-claude-inv543.json` exists in this pinned snapshot (it was absent only in the earlier r24 authoring snapshot logged in `recheck.log:45`). Because `CLAIMS_REGISTER.md` line 42 (the dated D1 r17 revision note) carries the same stale wording (*"its review record is absent from this snapshot"*), a follow-up correction task should handle line 1038, line 1004, and the register r17 note together, claiming **no register status change** (R7).
- **[CONDITIONAL_CONSTRUCTION]** **Proposed correction (not applied; conditional on a future authorized Section 10 / register-note correction task):** Replace *"no review record in this snapshot"* at line 1038 with *"review record absent from the r24 authoring snapshot of 2026-12-22 (later committed as `docs/research/review-records/t1222-755f26/r0-claude-inv543.json`, not cited in r24)"*, aligning the dated D1 r17 note at `CLAIMS_REGISTER.md:42` without changing any register status.

---

## 5. Per-Section Audit Tables (All 59 Genuine Units)

- **[NUMERICAL_OBSERVATION]** (Command: `python3 -I sim/lab/d2_s10_xverify_t1223-96f0ef/coverage.py`.) Every genuine unit in §§10.1–10.5 received exactly one sealed verdict (59/59 = 100% coverage):

### 5.1 Section 10.1 — Scope and method (7 units: 7 `FAITHFUL`)

| Line | Audit ID | Strong | Verdict | One-Line Reason |
|---:|---|---|---|---|
| L961 | `S10-AUD-020` | 0 | `FAITHFUL` | N3 scope statement for §10.2 M-FLS re-runs matches `data/lab/d2_repro/PREREG.md` P1. |
| L962 | `S10-AUD-048` | 1 | `FAITHFUL` | Reference convention and scratch working-copy paths match `PREREG.md` P2 and `run_audit.py`. |
| L963 | `S10-AUD-052` | 1 | `FAITHFUL` | Recomputed `PREREG.md` SHA-256 (`4b265697...`), 6 items, 540 s / 1800 s caps, and derivation rule match `PREREG.md`. |
| L964 | `S10-AUD-039` | 1 | `FAITHFUL` | Toolchain string matches `data/lab/d2_repro/toolchain.txt` verbatim. |
| L965 | `S10-AUD-036` | 1 | `FAITHFUL` | Total wall time `489.0 s` / `1800 s`, max `380.4 s` / `540 s`, 0 operational failures, and commands match `verdicts.csv` and `PREREG.md`. |
| L966 | `S10-AUD-051` | 1 | `FAITHFUL` | Wall-clock vs CPU cap note and `WORKERS = 4` match `PREREG.md` P2 and `sim/lab/b4k/certify_step2.py:34`. |
| L967 | `S10-AUD-013` | 1 | `FAITHFUL` | Confirmation run `D2R8_REV=rev1` UTC bounds, `513.9 s` (`1002.9 s` combined), max `404.7 s`, PREREG SHA checks, and verdicts match `rev1/runs.json` and `rev1/verdicts.csv`. |

### 5.2 Section 10.2 — Audit verdicts (12 units: 11 `FAITHFUL`, 1 `FACTUAL-MISMATCH`)

| Line | Audit ID | Strong | Verdict | One-Line Reason |
|---:|---|---|---|---|
| L973 | `S10-AUD-059` | 1 | `FAITHFUL` | R1 12 outputs, recomputed `SHA256SUMS.txt` SHA-256 (`0a391d87...`), 4 inputs, `REPRODUCED-BYTE-IDENTICAL`, `3.0 s`, and 4 reg tags match primary records. |
| L974 | `S10-AUD-025` | 1 | `FAITHFUL` | R2 12 files, recomputed SHA-256s (`b05d1b0b...`, `3b07df9b...`), `REPRODUCED-BYTE-IDENTICAL`, `63.6 s`, and 7 reg tags match primary records. |
| L975 | `S10-AUD-021` | 1 | `FAITHFUL` | R3 command, recomputed `original.txt` SHA-256 (`de42c252...`, identical to C1a ref), `REPRODUCED-BYTE-IDENTICAL`, `1.1 s`, and `B1-01` tag match. |
| L976 | `S10-AUD-071` | 1 | `FAITHFUL` | R4 3 files, recomputed `SHA256SUMS.txt` SHA-256 (`9a2804b5...`), 26 `summary.txt` lines, 240/240 PASS, `UNCERTIFIED`, `38.0 s`, and reg tags match. |
| L977 | `S10-AUD-011` | 1 | `FAITHFUL` | R5 7× `INDEX-ZERO-PROVEN`, recomputed `results.csv` SHA-256 (`0e3a5fb9...`), `REPRODUCED-WITHIN-TOLERANCE`, `380.4 s`, and `B4K-04` tag match. |
| L978 | `S10-AUD-038` | 1 | `FAITHFUL` | R6 cheapest `wall_s` (`1.657 s`), 88/88 fields, recomputed `ladder.csv` SHA-256 (`4a60e064...`), `2.9 s`, and `B6D-16/17` tags match. |
| L979 | `S10-AUD-055` | 1 | `FAITHFUL` | S2B 12 phases, gate fresh PASS 10/10, 121 rows, 60 binding strings, 8/8 items, `196.1 s` / `103.8 s`, and `B6D-13..18` tags match `reexec_stage2b`. |
| L981 | `S10-AUD-006` | 1 | `FAITHFUL` | Tally (0 NOT-REPRODUCED, 0 NOT-DETERMINED, 3 byte-identical, 3 within-tolerance, wall-time exclusions only) matches `data/lab/d2_repro/verdicts.csv`. |
| L982 | `S10-AUD-058` | 1 | **`FACTUAL-MISMATCH`** | States *"12 stage-2b solves of the G_h32 ladder"*, contradicting `stage2b/timing.csv:22–31`, `ladder.csv` (20 rows), and `reexec_stage2b/runs.json:106` (**10 solves**). (Finding F1.) |
| L983 | `S10-AUD-044` | 1 | `FAITHFUL` | Accurately scopes R5 in §10.2 to `B4K-04` only (7 $h=0.2$ settings) and points to §10.4 for step-3a `B4K-06` (`run_step3.sh`). |
| L984 | `S10-AUD-054` | 1 | `FAITHFUL` | R5 info-only scratch hash summary (7 `dgeev` diffs, 7 `k0_export` and `checks.csv` identical, `bracket.csv` 2 timing cols) matches `cmp_R5.txt`. |
| L985 | `S10-AUD-007` | 1 | `FAITHFUL` | Derivation premises (`REPORT_STEP2.md:289,308`, `rev1/diag_dgeev.txt`) and scoped caveat (reference eigenvalue lines uncommitted) match primary records. |

### 5.3 Section 10.3 — How to reproduce each covered family (6 units: 5 `FAITHFUL`, 1 sealed `FACTUAL-MISMATCH`)

| Line | Audit ID | Strong | Verdict | One-Line Reason |
|---:|---|---|---|---|
| L989 | `S10-AUD-053` | 1 | `FAITHFUL` | C1a command, output/build paths, `## outputs` SHA256SUMS check, `~3 s` (`3.0 s`), and `C1A-03` tag match `run_all.sh` and `verdicts.csv`. |
| L990 | `S10-AUD-016` | 1 | `FAITHFUL` | B2 command, 13 files in `data/lab/`, `BUILD_DIR`/`CXX`/`TMPDIR` notes, `~64 s` (`63.6 s`), and `B2-01` tag match `b2_run_all.sh` and `verdicts.csv`. |
| L991 | `S10-AUD-045` | 1 | **`FACTUAL-MISMATCH`** *(see r1 note)* | Unqualified statement that B1 TEST 2 controls (`run.py`, `compare.py`) *"were not re-run"* lacks §10.2 scope or §10.4 G6 pointer while G6 record `t1220-930aba` re-ran them. (Finding F2; sealed verdict unchanged per PREREG §6, better read as stale-context/missing-pointer defect per §4 R2 note.) |
| L992 | `S10-AUD-014` | 1 | `FAITHFUL` | B4k step 1/2 commands, `~38 s` / `~380 s`, cap `1200 s`, 4 workers, dependencies, and `B4K-03/04` tags match primary scripts and `verdicts.csv`. |
| L993 | `S10-AUD-057` | 1 | `FAITHFUL` | B6d stage-2b single-solve compile line, `args(gid, kind, R, bc)` in `run_stage2b.py:78`, `CK` comparison, and `B6D-17` tag match. |
| L994 | `S10-AUD-026` | 1 | `FAITHFUL` | `OPEN_QUESTION` accurately states B6d and B1 were tested only at `-O3` and compiler/flag portability is unestablished. |

### 5.4 Section 10.4 — Reproduction gaps and later re-execution records (11 units: 9 `FAITHFUL`, 1 `OVERCLAIM`, 1 `PRIMARY-MISMATCH`)

| Line | Audit ID | Strong | Verdict | One-Line Reason |
|---:|---|---|---|---|
| L1000 | `S10-AUD-064` | 1 | `FAITHFUL` | G1 step-3a verdict, 5× `INDEX-ZERO-PROVEN`, rule (a) `FAIL=4, PASS=1`, E3 disclosures, audit restriction, `643 s` / `574.4 s`, and reg tags match. |
| L1001 | `S10-AUD-037` | 1 | `FAITHFUL` | G2 step-3b verdict, 3× `INDEX-ZERO-PROVEN`, rule (a) `FAIL=1, PASS=2`, E3 disclosures, audit restriction, `700 s` / `705.7 s`, and reg tags match. |
| L1002 | `S10-AUD-042` | 1 | `FAITHFUL` | G3 two-record summary (`t1221-0eef92` `ab6d36f8` 12/0/6 `NOT-DETERMINED`; `t1222-5d975e` `dad14a11` 10/0/0 `REPRODUCED-WITHIN-TOLERANCE`, `KILL_S` 570→1500 s, exact #A/#B fields, wall times, dated snapshot note, 12+4+2 composition `AGREE`) matches primary records (11 per-field rows in `primary_trace.csv`). |
| L1003 | `S10-AUD-068` | 1 | **`OVERCLAIM`** | Truncates critical governance finding `6e-R1` (*"`ACCEPTED-AS-LIMITATION`; owner disposition requested"*, `OPEN_QUESTION`, *"recorded, not cured"*) to *"(accepted as a limitation)"*. (Finding F3.) |
| L1004 | `S10-AUD-008` | 1 | **`PRIMARY-MISMATCH`** | Wrong README path for steps 0–5 (`sim/lab/e2_xverify_t1222-755f26/README.md` instead of `sim/lab/d2_section6/README.md`) and undated *"no review record of that task is in this snapshot"* contradicted by committed `r0-claude-inv543.json` (shared with `CLAIMS_REGISTER.md:42`). (Finding F4.) |
| L1005 | `S10-AUD-067` | 1 | `FAITHFUL` | G4 stage-2b summary, 8/8 items, host-only scope, `164 s` (`164.223 s`), `196.1 s` (`196.130 s`), and `B6D-16/17` tags match primary records. |
| L1006 | `S10-AUD-001` | 1 | `FAITHFUL` | G7-2d `UNDECIDED` values (`1.9194 ± 0.0303 pp`, `1.9234 ± 0.0951 pp`), `964 s` (`964.032 s`), scope, and `B6D-31` tag match primary records. |
| L1007 | `S10-AUD-024` | 1 | `FAITHFUL` | G7-2c governing `NOT-REPRODUCED` (`decision` PARTIAL-GO vs GO), timing diagnosis, sealed P4 reading, open `OD-013`, non-credit of `B6D-21..28`, and `1366 s` (`1366.422 s`) match. |
| L1008 | `S10-AUD-003` | 1 | `FAITHFUL` | G5 `G5-CLOSED-VERDICT-FIELDS`, C/D `R1 12/12`, `R3` `46/48` & `38/48`, H12/D10/C3-C4/run-B disclosures, `11`/`13 min`, and reg tags match (5 per-field rows in `primary_trace.csv`). |
| L1009 | `S10-AUD-033` | 1 | `FAITHFUL` | G6 B1/FT verdicts (16/36 rows), exclusions, P7 inventory (`18/25`, 143, 66 = 63+3; 5 rows = 66, 36), repo-wide (`13/25` = 7+6, 77, 30 = 28+2, 6 prefixes), and reg tags match (5 per-field rows in `primary_trace.csv`). |
| L1011 | `S10-AUD-069` | 1 | `FAITHFUL` | §10.4 N3 scope sentence accurately covers M-FLS and E2-R, states no status change, and lists 7 open owner decisions verified open in `OWNER_DECISIONS.md`. |

### 5.5 Section 10.5 — Unregistered statements of this section (23 units: 21 `FAITHFUL`, 1 `OVERCLAIM`, 1 `PRIMARY-MISMATCH`)

| Line | Row | Audit ID | Strong | Verdict | One-Line Reason |
|---:|---|---|---|---|---|
| L1017 | `U10-1` | `S10-AUD-063` | 1 | `FAITHFUL` | Accurately indexes §10.1 scope and reference conventions (`PREREG.md` P1, P2). |
| L1018 | `U10-2` | `S10-AUD-004` | 1 | `FAITHFUL` | Accurately indexes §10.1 verdict derivation (`PREREG.md`, `PREREG.sha256.txt`). |
| L1019 | `U10-3` | `S10-AUD-018` | 1 | `FAITHFUL` | Accurately indexes toolchain and wall times (`toolchain.txt`, `verdicts.csv`). |
| L1020 | `U10-4` | `S10-AUD-065` | 1 | `FAITHFUL` | Accurately summarizes 6/6 reproduced, 3 byte-identically (`verdicts.csv`, `cmp_R1..R6.txt`). |
| L1021 | `U10-5` | `S10-AUD-061` | 1 | `FAITHFUL` | Accurately indexes R5 and R6 coverage limits (`PREREG.md` P4). |
| L1022 | `U10-6` | `S10-AUD-022` | 1 | **`OVERCLAIM`** | States unqualifiedly as `NUMERICAL_OBSERVATION` that R5 `dgeev` scratch hashes differ only through wall-time lines, omitting that reference `dgeev` files are uncommitted and not directly compared. (Finding F5.) |
| L1023 | `U10-7` | `S10-AUD-029` | 0 | `FAITHFUL` | Accurately indexes the reproduction scripts named in §10.3. |
| L1024 | `U10-8` | `S10-AUD-034` | 1 | `FAITHFUL` | Accurately indexes reproduction gaps G1–G7 (`PREREG.md` P5). |
| L1025 | `U10-9` | `S10-AUD-062` | 1 | `FAITHFUL` | Accurately summarizes rev1 confirmation run with same 6 verdicts (`rev1/*`). |
| L1026 | `U10-10` | `S10-AUD-023` | 1 | `FAITHFUL` | Accurately summarizes stage-2b scope, references, CRLF→LF normalization, and info-only manifest (`PREREG.md` P1, P2, P5). |
| L1027 | `U10-11` | `S10-AUD-012` | 1 | `FAITHFUL` | Accurately summarizes stage-2b 8/8 items, V4/V3 REPRODUCED, and X3 BOUND-FAILS. |
| L1028 | `U10-12` | `S10-AUD-047` | 1 | `FAITHFUL` | Accurately summarizes info-only CRLF manifest hash matches vs timing diffs (`manifest_info.csv`) and open owner decision. |
| L1029 | `U10-13` | `S10-AUD-040` | 1 | `FAITHFUL` | Accurately lists what stage-2b re-execution does not establish (`PREREG.md` P7, `REPORT.md` §5). |
| L1030 | `U10-14` | `S10-AUD-035` | 1 | `FAITHFUL` | Accurately summarizes B4k step 3a/3b record `t1219-d21a87`, E3 caveat, and audit restriction. |
| L1031 | `U10-15` | `S10-AUD-066` | 1 | `FAITHFUL` | Accurately summarizes stage-2d record `t1219-df340f` (`UNDECIDED` under both conditions at $R_0=24$ only). |
| L1032 | `U10-16` | `S10-AUD-043` | 1 | `FAITHFUL` | Accurately summarizes stage-2c governing `NOT-REPRODUCED`, timing diagnosis, sealed P4 reading, and open `OD-013`. |
| L1033 | `U10-17` | `S10-AUD-031` | 1 | `FAITHFUL` | Accurately summarizes G6 record `t1220-930aba` and `13 of 25` repo-wide count. |
| L1034 | `U10-18` | `S10-AUD-015` | 1 | `FAITHFUL` | Accurately summarizes G5 lineage, governing C/D fields, disclosures, and run B distinction. |
| L1035 | `U10-19` | `S10-AUD-041` | 1 | `FAITHFUL` | Accurately summarizes §10.4 N3 scope and `t1221-9da2ce` audit restriction. |
| L1036 | `U10-20` | `S10-AUD-027` | 1 | `FAITHFUL` | Accurately summarizes dated r24 record `t1221-0eef92` (`NOT-DETERMINED` operational, 12/0/6, 540 s cap kill). |
| L1037 | `U10-21` | `S10-AUD-017` | 1 | `FAITHFUL` | Accurately summarizes stage-1/2a lineage, 13 binding items `REPRODUCED-BYTE-IDENTICAL`, and coverage restriction. |
| L1038 | `U10-22` | `S10-AUD-002` | 1 | **`PRIMARY-MISMATCH`** | Undated *"no review record in this snapshot"* is contradicted by committed `docs/research/review-records/t1222-755f26/r0-claude-inv543.json` in this pinned snapshot (shared with `CLAIMS_REGISTER.md:42`). (Finding F6.) |
| L1039 | `U10-23` | `S10-AUD-032` | 1 | `FAITHFUL` | G3 per-item composition `DERIVATION` (`12 + 4 + 2 = 18`, 0 `NOT-DETERMINED`, separate governing verdicts, `KILL_S` 570→1500 s, frozen `dgeev`) independently verified **`AGREE`**. |

---

## 6. Independent G3 Per-Item Composition Recomputation (`U10-23`, Row `G3`)

- **[DERIVATION]** (Premises: `data/lab/b4k/reexec_step3c-t1221-0eef92/verdicts.csv`, `data/lab/b4k/reexec_step3c_b-t1222-5d975e/verdicts.csv`, the §3 tables of `research/track-b/B4k-krein-index/reexec-step3c-t1221-0eef92/REPORT.md` and `reexec-step3c-b-t1222-5d975e/REPORT.md`, and the pre-registered composition rule in `PREREG.md` §7; supplementary consistency verified against `cmp_bracket.txt` and `cmp_summary.txt` of both records; `data/lab/d2_report/r25_s10-t1222-1f7457/coverage.csv` was **not** read as input. Command: `python3 -I sim/lab/d2_s10_xverify_t1223-96f0ef/check_g3_and_hashes.py` → `data/lab/d2_s10_xverify_t1223-96f0ef/g3_composition.csv`.) **Outcome: `AGREE`.**
  - Total original binding items of `t1221-0eef92`: **18**.
  - Covered by `t1221-0eef92` alone: **12** (`I1` all, `I2`–`I8` at `#A`, `I2`–`I4` at `#B`, `C1` all). Every overlapping item (`I1` all, `I2`–`I4` at `#B`) is also `IDENTICAL` with byte-equal reference strings in `t1222-5d975e` (0 cross-record conflicts).
  - Covered by `t1222-5d975e` alone: **4** (`I5`–`I8` at `#B`, `(0.30, 0.1, 60)`). All 4 have byte-equal `reference` strings across both `verdicts.csv` files, confirming identical archive targets.
  - Covered part by part across both records: **2** (`C2` `bracket.csv` non-T1 cells: row A by `t1221-0eef92`, row B by `t1222-5d975e`; `C3` `summary.txt` after T2 mask: lines 1–5 by `t1221-0eef92`, line 6 by `t1222-5d975e`, with byte-equal reference line 6 text across both records).
  - Remaining `NOT-DETERMINED`: **0**. Both records' own governing verdicts remain separate (`NOT-DETERMINED (operational)` for `t1221-0eef92`; `REPRODUCED-WITHIN-TOLERANCE` for `t1222-5d975e` with `KILL_S` 570→1500 s).

| # | Item | Setting | `t1221-0eef92` | `t1222-5d975e` | Ref Byte-Equal | REPORT §3 | Composed Status | Covering Record |
|---:|---|---|---|---|---|---|---|---|
| 1 | `I1 selftest` | `all` | `IDENTICAL` | `IDENTICAL` | `MATCH` | `YES` | `COVERED-SINGLE` | `t1221-0eef92` |
| 2 | `I2 endpoints` | `A` | `IDENTICAL` | `NOT-APPLICABLE` | `N/A` | `YES` | `COVERED-SINGLE` | `t1221-0eef92` |
| 3 | `I3 matrix gate` | `A` | `IDENTICAL` | `NOT-APPLICABLE` | `N/A` | `YES` | `COVERED-SINGLE` | `t1221-0eef92` |
| 4 | `I4 export hash` | `A` | `IDENTICAL` | `NOT-APPLICABLE` | `N/A` | `YES` | `COVERED-SINGLE` | `t1221-0eef92` |
| 5 | `I5 n_neg/sign detQ` | `A` | `IDENTICAL` | `NOT-APPLICABLE` | `N/A` | `YES` | `COVERED-SINGLE` | `t1221-0eef92` |
| 6 | `I6 outcome` | `A` | `IDENTICAL` | `NOT-APPLICABLE` | `N/A` | `YES` | `COVERED-SINGLE` | `t1221-0eef92` |
| 7 | `I7 eigenvalue location` | `A` | `IDENTICAL` | `NOT-APPLICABLE` | `N/A` | `YES` | `COVERED-SINGLE` | `t1221-0eef92` |
| 8 | `I8 dgeev vs location` | `A` | `IDENTICAL` | `NOT-APPLICABLE` | `N/A` | `YES` | `COVERED-SINGLE` | `t1221-0eef92` |
| 9 | `I2 endpoints` | `B` | `IDENTICAL` | `IDENTICAL` | `MATCH` | `YES` | `COVERED-SINGLE` | `t1221-0eef92` |
| 10 | `I3 matrix gate` | `B` | `IDENTICAL` | `IDENTICAL` | `MATCH` | `YES` | `COVERED-SINGLE` | `t1221-0eef92` |
| 11 | `I4 export hash` | `B` | `IDENTICAL` | `IDENTICAL` | `MATCH` | `YES` | `COVERED-SINGLE` | `t1221-0eef92` |
| 12 | `I5 n_neg/sign detQ` | `B` | `NOT-DETERMINED` | `IDENTICAL` | `MATCH` | `YES` | `COVERED-SINGLE` | `t1222-5d975e` |
| 13 | `I6 outcome` | `B` | `NOT-DETERMINED` | `IDENTICAL` | `MATCH` | `YES` | `COVERED-SINGLE` | `t1222-5d975e` |
| 14 | `I7 eigenvalue location` | `B` | `NOT-DETERMINED` | `IDENTICAL` | `MATCH` | `YES` | `COVERED-SINGLE` | `t1222-5d975e` |
| 15 | `I8 dgeev vs location` | `B` | `NOT-DETERMINED` | `IDENTICAL` | `MATCH` | `YES` | `COVERED-SINGLE` | `t1222-5d975e` |
| 16 | `C1 checks.csv byte identity` | `all` | `IDENTICAL` | `NOT-APPLICABLE` | `N/A` | `YES` | `COVERED-SINGLE` | `t1221-0eef92` |
| 17 | `C2 bracket.csv non-timing` | `all` | `NOT-DETERMINED` | `IDENTICAL (row B)` | `PART-LEVEL-CHECKED` | `YES` | `COVERED-BY-COMPOSITION` | `t1221-0eef92+t1222-5d975e` |
| 18 | `C3 summary.txt non-timing` | `all` | `NOT-DETERMINED` | `IDENTICAL (line 6)` | `MATCH` | `YES` | `COVERED-BY-COMPOSITION` | `t1221-0eef92+t1222-5d975e` |

---

## 7. Recomputed SHA-256 Digest Checks

- **[NUMERICAL_OBSERVATION]** (Command: `python3 -I sim/lab/d2_s10_xverify_t1223-96f0ef/check_g3_and_hashes.py` → `data/lab/d2_s10_xverify_t1223-96f0ef/hash_checks.csv`.) All 10 SHA-256 values quoted in genuine Section 10 lines for committed files present in the workspace match their independently recomputed digests (`8` full 64-character `MATCH`, `2` eight-character `MATCH_PREFIX`, `0` mismatches):
  - `L963`: `data/lab/d2_repro/PREREG.md` (`4b265697...4ce45770`, 64 chars) — `MATCH`
  - `L973`: `data/lab/c1_virial/SHA256SUMS.txt` (`0a391d87...c8f159`, 64 chars) — `MATCH`
  - `L974`: `data/lab/b2_mfls_branch.csv` (`b05d1b0b...368b6`, 64 chars) — `MATCH`
  - `L974`: `data/lab/b2_prec.csv` (`3b07df9b...dcc1ac`, 64 chars) — `MATCH`
  - `L975`: `data/lab/b1/original.txt` (`de42c252...b68ec`, 64 chars; also matches `data/lab/c1_virial/e7_radial_reference_output.txt`) — `MATCH`
  - `L976`: `data/lab/b4k/SHA256SUMS.txt` (`9a2804b5...d00e`, 64 chars) — `MATCH`
  - `L977`: `data/lab/b4k/step2/results.csv` (`0e3a5fb9...de31`, 64 chars) — `MATCH`
  - `L978`: `data/lab/b6d/stage2b/ladder.csv` (`4a60e064...1fa2`, 64 chars) — `MATCH`
  - `L1002`: `research/track-b/B4k-krein-index/reexec-step3c-t1221-0eef92/PREREG.md` (`ab6d36f8`, 8-char prefix) — `MATCH_PREFIX`
  - `L1002`: `research/track-b/B4k-krein-index/reexec-step3c-b-t1222-5d975e/PREREG.md` (`dad14a11`, 8-char prefix) — `MATCH_PREFIX`

---

## 8. Post-Unblinding Informational and Repository Checks

- **[NUMERICAL_OBSERVATION]** (Command: `python3 -I sim/lab/d2_report/check_section10.py`, run unchanged after unblinding, information only.) Summary line: `check_section10: 59 units, 3 failures -> FAIL` (exit 1). All 3 failures are pre-existing S0 snapshot-hash checks against pre-r8 files (`report outside Section 10`, `CLAIMS_REGISTER.md`, `POPULAR_SCIENCE_ARTICLE.md`). This check was not used to alter any verdict.
- **[NUMERICAL_OBSERVATION]** (Command: `make verify` executed in a clean scratch mirror `$LAB_SCRATCH/verify_mirror/` copied via `rsync -a --exclude data/lab/scratch --exclude .lab ./ "$LAB_SCRATCH/verify_mirror/"` so no binary is written outside `scope_paths` or `$LAB_SCRATCH`; toolchain: Apple clang version 21.0.0 (`clang-2100.3.34.2`), Python 3.14.8.) Summary line: `SUMMARY: 30 passed, 0 failed` (exit 0).

---

## 9. Deviations, Disclosures, and Revision 1 Review Dispositions

- **[NUMERICAL_OBSERVATION]** (Commands: `python3 -I sim/lab/d2_s10_xverify_t1223-96f0ef/coverage.py` and `python3 -I sim/lab/d2_s10_xverify_t1223-96f0ef/make_controls.py`.) **Disclosed Deviation D1 (CRLF→LF patch-transport normalization of `controls_key.csv` and `statements.csv`; R1):** `make_controls.py` writes its CSVs with Python `csv.writer`'s default CRLF line endings, and `controls_key.sha256.txt` sealed those CRLF bytes (`330a7204e3da28911abb8bd0a27275920aa1d0c335fece9612b87aa0ae87334d`). Patch transport stripped all CR bytes (0 CR bytes in committed files), leaving committed LF hashes:
  - `controls_key.csv`: committed LF SHA-256 `1805391d250d9c8cee1db27bfd2eb7cf94ac410dda07d8a8b477d9c43bae3923` (raw `shasum -a 256 -c controls_key.sha256.txt` FAILS); CRLF-reconstructed SHA-256 `330a7204e3da28911abb8bd0a27275920aa1d0c335fece9612b87aa0ae87334d` (`== sealed controls_key.sha256.txt`, and `==` fresh `make_controls.py` output).
  - `statements.csv`: committed LF SHA-256 `66b009b368b511fdfb999a6414eb9204f2f261d93006554fd7d694bc3fddd0c6`; CRLF-reconstructed SHA-256 `4f073aace8dc3d4e2b51d1e8a4bf61088c269b3b1aa9226af78a511a175c0969` (`==` fresh `make_controls.py` output).
  - `PREREG.md` (`0acb1eb7...`) and `verdicts.csv` (`e6c6a97f...`) were written with LF endings and pass raw `shasum -a 256 -c` unchanged.
- **[DERIVATION]** (Premises: Deviation D1 check above; raw-byte SHA-256 verification of `PREREG.md` and `verdicts.csv`; and `coverage.py` output.) Only line-ending bytes changed in transport; the content of `controls_key.csv` and `statements.csv` is bit-for-bit intact, the original `controls_key.sha256.txt` seal is preserved without silent re-sealing, **zero verdicts in `verdicts.csv` were modified after unblinding**, and no other PREREG deviation occurred. `coverage.py` now explicitly verifies `controls_key.csv` against CRLF-normalized bytes when 0 CR bytes are present and logs Deviation D1; `README.md` step 1 passes on the unmodified committed tree.
- **[OPEN_QUESTION]** **Non-Git snapshot limitation.** Because this sanitized workspace has no `.git` directory and no external timestamping service, the pre-sealing read order and seal chronology rest on author attestation together with the verified SHA-256 digests (`PREREG.sha256.txt`, `controls_key.sha256.txt`, `verdicts.sha256.txt`).
- **[OPEN_QUESTION]** **Non-defect editorial notes (not counted as defects):**
  - Line 1036 (`U10-20`, `FAITHFUL`): carries the dated `(r24)` clause *"so its bracket stays re-execution-open"*, kept unchanged as of record per r25 PREREG P2 beside `U10-23` (r25); a future editor may optionally add *"superseded by `U10-23` (r25)"* for reader clarity.
  - Line 983 (§10.2 R5 coverage bullet, `FAITHFUL`): states `run_step3.sh` *"was not re-run (§10.4)"*, which is accurate within the dated §10.2 (2026-12-13) audit and points to §10.4 (unlike line 991, Finding F2, which has neither date scope nor §10.4 pointer).

### Revision 1 Response to Cross-Provider Review (r0, Claude)

- **[DERIVATION]** (Premises: `.lab/REVIEW.json` findings R1–R7 and the updated artifacts in this revision.) Disposition of all seven review findings:

| Finding | Severity | Disposition (Revision 1) |
|---|---|---|
| R1 | major | **Fixed (Option b).** Kept committed LF `controls_key.csv` and original sealed `controls_key.sha256.txt` unchanged (no silent re-sealing, no verdict edits); recorded Deviation D1 with both hashes and CRLF-reconstruction check in §§2 and 9; updated `coverage.py` to verify CRLF-normalized bytes when 0 CR bytes are present and log Deviation D1; updated `README.md` step 1 so it passes on the unmodified committed tree. |
| R2 | minor | **Fixed.** Preserved `verdicts.csv` unchanged per PREREG §6; added dated Revision 1 reviewer-disposition note under Finding F2 (§4, referenced in §§1, 5.3) stating that F2 is better read as a stale-context / missing date-scope or missing §10.4 G6 cross-reference defect and that $H_0$ is `REFUTED` regardless through F1 and F3–F6. |
| R3 | minor | **Fixed.** Relabeled F1 as `[NUMERICAL_OBSERVATION]` with exact producing Python command (and fixed `runs.json:106` locator); relabeled F2–F6 as `[DERIVATION]` with explicit premises; labeled all six proposed corrections as `[CONDITIONAL_CONSTRUCTION]`; relabeled and corrected §9 deviation statements (`[NUMERICAL_OBSERVATION]` + `[DERIVATION]`); added read-only 48-tag register verification directly into `coverage.py`. |
| R4 | minor | **Fixed.** Rebuilt `primary_trace.csv` cleanly with `csv.writer` (fixing all 15 unquoted-comma shifts), added a `note` column, enforced strict PREREG §4.2 `outcome` values (`MATCH`/`MISMATCH`/`ABSENT`/`UNVERIFIABLE`) validated programmatically by `coverage.py` (78 rows, 0 malformed, 71 `MATCH`, 7 `MISMATCH`), and expanded dense strong units L1002 (11 rows), L1008 (5 rows), and L1009 (5 rows) field-by-field while stating unit/record granularity for simpler strong units (§2). |
| R5 | suggestion | **Fixed.** Added explicit caveat in §§1 and 3 (and `coverage.log`) noting that co-presence of unmutated genuine twins in `statements.csv` and stylistic distinctiveness of appended clauses weaken 12/12 mutant sensitivity evidence, and recommending held-out twins or single-token mutations in future audits. |
| R6 | suggestion | **Fixed.** Updated `make_controls.py`, `check_g3_and_hashes.py`, `coverage.py`, and `README.md` so default execution writes regenerated outputs to `$LAB_SCRATCH/d2_s10_xverify_repro` (or `--out-dir`) and compares them against committed files without overwriting committed artifacts in place (requiring explicit `--in-place` to overwrite). |
| R7 | suggestion | **Fixed.** Added explicit sentences to Findings F4 and F6 (§4) noting that `publication/2026-12/CLAIMS_REGISTER.md` line 42 (the dated D1 r17 revision note) shares the same stale wording (*"its review record is absent from this snapshot"*), so a follow-up correction task should align draft lines L1004/L1038 and the register r17 note together without claiming any register status change. |

---

## 10. Model-Assumptions Register (Neutrality Standard §3)

### Model assumptions register — Technical Report Section 10 faithfulness audit (`research/track-d/D2-s10-xverify-t1223-96f0ef/`)

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | None introduced or assessed; audit evaluates textual, tabular, and cryptographic faithfulness of Section 10 against committed records of classical M-FLS implementations and historical finite E2 causal-set runs | `NOT APPLICABLE` | `PREREG.md` §9 |
| Mathematical model | None introduced; audited records cover classical M-FLS finite-difference/spectral/two-body computations and historical finite E2 Poisson-sprinkling scripts | `INHERITED` (in audited records only) | `TECHNICAL_REPORT.md` §10 |
| Discretization | None introduced by this audit | `NOT APPLICABLE` | `PREREG.md` §9 |
| Regulator / cutoff | None introduced by this audit | `NOT APPLICABLE` | `PREREG.md` §9 |
| Boundary conditions | None introduced by this audit | `NOT APPLICABLE` | `PREREG.md` §9 |
| Other numerical choices | Python 3.14.8 stdlib only; fixed RNG seed `20261223` for 12 control mutants and item shuffling; SHA-256 verification via `hashlib.sha256` / `shasum -a 256` (with disclosed LF→CRLF transport check for `controls_key.csv`, Deviation D1); no solver execution | `COMPUTATIONAL` (audit procedure) | `sim/lab/d2_s10_xverify_t1223-96f0ef/` |
| Excitation ladder X0–X5 | Not assessed (no existence, stability, or formation claim is made or evaluated) | `NOT APPLICABLE` | `PREREG.md` §9 |
| Geometric facets | Not assessed (no geometric claim is made or evaluated) | `NOT APPLICABLE` | `PREREG.md` §9 |
| Result type | Cross-provider faithfulness and primary-record audit (not existence, stability, formation, or construction) | — | this report |
| Scope sentence (N3) | "This audit holds only for the pinned snapshot of `publication/2026-12/TECHNICAL_REPORT.md` Section 10 (SHA-256 `2ae9776b...`) against `publication/2026-12/CLAIMS_REGISTER.md` (`0a78c128...`) and committed finite outputs of classical M-FLS implementations (and, in row E2-R, historical finite E2 causal-set computations) on their recorded host and toolchain; nothing in this audit bears on physical accuracy, other hosts, continuum limits, nonlinear stability, register status promotion, open owner decisions, or the foundational Dynamic-Space Hypothesis." | — | `PREREG.md` §9 |

---

## 11. Neutrality Scope Statement (N3)

- **[MODEL_ASSUMPTION]** Every statement in this audit report concerns only committed finite textual, tabular, and cryptographic artifacts of classical M-FLS implementations (and, in row `E2-R`, historical finite E2 causal-set computations) on their recorded host and toolchain. Nothing in this audit bears on physical accuracy, continuum limits, other hosts or compilers, nonlinear stability, register status changes, resolution of open owner decisions, or the foundational Dynamic-Space Hypothesis (neutrality standard N3).

---

## 12. Reproduction Commands

- **[MODEL_ASSUMPTION]** Full read-only reproduction commands (writing regenerated outputs to `$LAB_SCRATCH/d2_s10_xverify_repro` and comparing against the committed files without overwriting committed artifacts in place) are documented in `sim/lab/d2_s10_xverify_t1223-96f0ef/README.md`:
  - Step 1 (seals on committed tree): `shasum -a 256 -c research/track-d/D2-s10-xverify-t1223-96f0ef/PREREG.sha256.txt data/lab/d2_s10_xverify_t1223-96f0ef/verdicts.sha256.txt` + LF→CRLF reconstruction verification of `controls_key.csv` against `controls_key.sha256.txt`
  - Step 2: `python3 -I sim/lab/d2_s10_xverify_t1223-96f0ef/make_controls.py`
  - Step 3: `python3 -I sim/lab/d2_s10_xverify_t1223-96f0ef/check_g3_and_hashes.py`
  - Step 4: `python3 -I sim/lab/d2_s10_xverify_t1223-96f0ef/coverage.py`
  - Step 5 (information only): `python3 -I sim/lab/d2_report/check_section10.py`
