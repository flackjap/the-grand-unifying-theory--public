# D2 r26 + D1 r19 — correction-only closure of the six Section-10 defect findings (F1–F6) of audit t1223-96f0ef

- Task: `t1223-e49518` (Track D). Author: Claude (research-author role). Date: 2026-12-23. Cross-provider review: pending (requested reviewer: Antigravity). **UNREVIEWED.**
- Preregistration: `PREREG.md`, SHA-256 `8bc4457efa0f1255c6a7414bebc1ee48bfe8b53b911f388d049389301ad002e1` (`PREREG.sha256.txt`). It was sealed at 2026-12-23T10:01:34Z, before `edits_r26.py` touched either publication file. Timing is self-attested: no Git commit and no independent timestamp.
- Inputs (read-only): `research/track-d/D2-s10-xverify-t1223-96f0ef/VERIFICATION.md` (`1e95e976…`) and `data/lab/d2_s10_xverify_t1223-96f0ef/verdicts.csv` (`e6c6a97f…`). These are unchanged.

## 0. Question, success and failure conditions (fixed before any run)

**Question.** For each of F1 (report line 982), F2 (991), F3 (1003), F4 (1004), F5 (1022) and F6 (1038) of `publication/2026-12/TECHNICAL_REPORT.md` at the audit's pinned hash `2ae9776b…`, does an independent re-check of the cited primary records confirm the defect? If it does, what is the minimal faithful wording that removes it without changing any register Status, Kind, Reviews or label cell or any claim scope?

**Success:** the PREREG is sealed before the first edit; every finding has a disposition with primary-file premises; every confirmed finding is corrected; no undated "… in this snapshot" phrase about t1222-755f26 remains in §10; a dated r19 note exists; there are zero register cell changes; the checker passes; all seeded controls are rejected; two runs are byte-identical; the existing checkers show no semantic regression; `make verify` passes.
**Failure:** any of the task's failure criteria (`.lab/TASK.json`), in particular an edit outside the envelope, a status, kind or reviews change, a removed caveat, or a statement that the 6e-R1 owner question is resolved.

## 1. Per-finding re-check and disposition

Each re-check used the primary files named in the row. The audit's conclusion was not taken as a premise. Summary table: `data/lab/d2_report/r26_s10fix-t1223-e49518/dispositions.csv`.

### F1 — line 982 (§10.2, R6): sealed `FACTUAL-MISMATCH` → **APPLIED**
- **[NUMERICAL_OBSERVATION]** Command: `python3 -I -c "import csv; t=[r for r in csv.DictReader(open('data/lab/b6d/stage2b/timing.csv')) if r['phase']=='ladder_G_h32' and r['job']!='__command__']; print(len(t))"` → `10`. The jobs are `single0_0` plus `two` at $R\in\{23,24,25,29,30,31,35,36,37\}$. The same filter on `data/lab/b6d/stage2b/ladder.csv` (`id=='G_h32'`) gives `20` rows, and `grep -n LADDER data/lab/b6d/reexec_stage2b/runs.json` line 106 reads `LADDER G_h32: 10 solves`.
- **[DERIVATION]** (premises: the three counts above; `sim/lab/b6d/stage2b/run_stage2b.py` builds one ladder job list per grid; `data/lab/d2_repro/PREREG.md` row R6 runs one `two 37` job.) The G_h32 stage-2b ladder has 10 solves with 2 checkpoint rows each, so "12" is wrong. No primary record gives 12 G_h32 solves. The audit's guess that 12 is the binding-cell count across four grids was not needed and is not adopted.
- Before → after (substring): "one of the 12 stage-2b solves of the G_h32 ladder" → "one of the 10 stage-2b solves (20 checkpoint rows) of the G_h32 ladder".

### F2 — line 991 (§10.3, B1 TEST 1): sealed `FACTUAL-MISMATCH` (audit r1: stale context) → **APPLIED-MODIFIED**
- **[DERIVATION]** (premises: `data/lab/d2_repro/PREREG.md` row R3 covers B1 TEST 1 only; the §10.2 heading "Audit verdicts (re-run 2026-12-13)", report line 969; line 991 sits under the undated §10.3 heading; `sim/lab/repro_g6_t1220-930aba/run.py` lines 94 and 98 run `python3 sim/lab/b1/run.py` and `python3 sim/lab/b1/compare.py`; `data/lab/repro_g6_t1220-930aba/verdicts.csv` row `B1` reads `REPRODUCED-WITHIN-TOLERANCE`; §10.4 row G6, line 1009, says "on log evidence only".) "were not re-run" is true of the 2026-12-13 audit and false as an undated statement in the 2026-12-23 snapshot. I agree with the audit's r1 note that the defect is a missing date scope and missing cross-reference, not a wrong statement about the §10.2 audit. The sealed verdict is left as it is.
- Modification, with reason: the fix adds both the date scope and the G6 pointer, and carries G6's own "on log evidence only" restriction so that the pointer does not widen what G6 claims.
- Before → after: "… were not re-run. [reg:" → "… were not re-run in the §10.2 audit of 2026-12-13; their later re-execution by record t1220-930aba, on log evidence only, is reported in §10.4 row G6. [reg:".

### F3 — line 1003 (§10.4, row B6d-S1/2a): sealed `OVERCLAIM` → **APPLIED-MODIFIED**
- **[DERIVATION]** (premises: `research/track-b/B6d-two-body-solver-control/reexec-stage1-2a-t1221-6e3d9b/REPORT.md` line 250, row `6e-R1 | critical | ACCEPTED-AS-LIMITATION; owner disposition requested`; line 255, "6e-R1 owner question (OPEN_QUESTION) … This record cannot decide that"; line 497, "recorded, not cured"; line 536, "(ii) the owner's disposition of 6e-R1" listed as open.) "(accepted as a limitation)" drops the severity, the pending owner disposition and the "not cured" statement, so it overclaims closure. Defect confirmed.
- **[OPEN_QUESTION]** Does the owner accept the t1221-6e3d9b numerical evidence despite the out-of-scope build product, or require a fresh re-execution? This task does not resolve it. The corrected line states it as OPEN.
- Modification, with reason: the audit's proposal ("not cured; owner disposition of 6e-R1 remains open") omits the literal disposition tokens `ACCEPTED-AS-LIMITATION` and "owner disposition requested" that the task requires. The applied wording carries all of them.
- Before → after: "(accepted as a limitation)" → "(finding 6e-R1, severity critical: ACCEPTED-AS-LIMITATION; owner disposition requested; the record states the failure is recorded, not cured, and the 6e-R1 owner question remains OPEN)".
- The same line also carried the undated absence phrase "no review record of t1221-6e3d9b or t1221-2888a9 is in this snapshot". The audit judged it faithful. **[NUMERICAL_OBSERVATION]** `ls docs/research/review-records/` lists `t1221-ce8775` and `t1222-755f26` but neither `t1221-6e3d9b` nor `t1221-2888a9`, so the phrase is still true. Per objective (3) and PREREG §4.1 it is only dated: "… is in the snapshot of 2026-12-23".

### F4 — line 1004 (§10.4, row E2-R): sealed `PRIMARY-MISMATCH` → **APPLIED-MODIFIED**
- **[DERIVATION]** Part (1), path. Premises: `grep -n "^# [0-9]\." sim/lab/d2_section6/README.md` gives headings `# 0.` … `# 6.`; `sim/lab/e2_xverify_t1222-755f26/README.md` has no numbered steps and describes re-running `run.py` over `runs.json`; `sim/lab/e2_xverify_t1222-755f26/run.py` line 8 sets `P='sim/lab/d2_section6'`; `data/lab/e2_xverify_t1222-755f26/runs.json` command `[2]` contains `sed -n "/^# 0\./,/^# 6\./p" $P/README.md`. Steps 0–5 therefore belong to `sim/lab/d2_section6/README.md`, which was replayed by the t1222-755f26 driver. Defect confirmed.
- **[DERIVATION]** Part (2), stale absence. Premises: `data/lab/d2_report/r24_s6_s10-t1222-d23a88/recheck.log` reads "info review record t1222-755f26: ABSENT from snapshot" (r24, 2026-12-22); `docs/research/review-records/t1222-755f26/r0-claude-inv543.json` exists in this snapshot, with fields `verdict: accept`, `independence: cross-provider`, `reviewed_at: 2026-12-22T08:16:37+01:00`, `task_id: t1222-755f26`. "no review record of that task is in this snapshot" was true when r24 was written and is stale now. Defect confirmed.
- Modification, with reason: (a) the driver is named as `run.py`, the program that actually executed the replay, with the README given as the instructions; (b) the line now uses both of the audit's alternatives, a dated absence and a provenance-only citation. It also states that the record reviews the audit and not register entries, and changes no status, so the E2S tags (all `UNREVIEWED`) are not read as more reviewed. This mirrors the wording already used for t1221-ce8775 on line 1003.
- Before → after: "(row added in r24; no review record of that task is in this snapshot)" → "(row added in r24; its review record was not in the r24 authoring snapshot of 2026-12-22; an accepting cross-provider review record of that audit is in `docs/research/review-records/t1222-755f26/`, cited for provenance only: it reviews the audit, not register entries, and changes no status)". Also "replay of `sim/lab/e2_xverify_t1222-755f26/README.md` (steps 0–5) recorded in" → "replay of `sim/lab/d2_section6/README.md` (steps 0–5) by the driver `sim/lab/e2_xverify_t1222-755f26/run.py` (instructions in `sim/lab/e2_xverify_t1222-755f26/README.md`), recorded in".

### F5 — line 1022 (§10.5, row U10-6): sealed `OVERCLAIM` → **APPLIED-MODIFIED**
- **[NUMERICAL_OBSERVATION]** `grep -c dgeev data/lab/b4k/step2/SHA256SUMS.txt` → `7`; `ls data/lab/b4k/step2/ | grep -c dgeev` → `0`. `data/lab/d2_repro/cmp_R5.txt` lists all 7 `dgeev_*` scratch files as `DIFFERS`. `data/lab/d2_repro/rev1/diag_dgeev.txt` covers one export (`k0_export_w300_r40.txt`). Across R5, diag1 and diag2 only the lines `A_dgeev_s` and `AT_dgeev_s` differ, and the hashes with those lines removed are equal.
- **[DERIVATION]** (premises: the observation above; the §10.2 DERIVATION at line 985.) "differ only through the wall-time lines" is an inference from a one-export repeat diagnostic. It cannot be compared with the uncommitted references, so stating it unqualified as an observation overclaims. Defect confirmed.
- Modification, with reason: the `[NUMERICAL_OBSERVATION]` tag of the unregistered row is kept (no label change). The text now separates what was observed (the hashes differ; on the one diagnostic export only the wall-time lines differ and the other printed lines are unchanged) from the inference ("expected … (inference, as in §10.2)"). It adds that the reference files "are not committed and were not compared directly". The ambiguous "printed columns unchanged" is scoped to the diagnostic export, the only place the records support it.
- Before → after: "R5 `dgeev` scratch hashes differ only through the wall-time lines; printed columns unchanged; no evidence on B4S-14" → "R5 `dgeev` scratch hashes differ; on the one export run twice in the post-hoc diagnostic only the wall-time lines `A_dgeev_s`, `AT_dgeev_s` differ and the other printed lines are unchanged, so the hash difference is expected from the wall-time lines alone (inference, as in §10.2); the reference `dgeev` files are not committed and were not compared directly; no evidence on B4S-14".

### F6 — line 1038 (§10.5, row U10-22): sealed `PRIMARY-MISMATCH` → **APPLIED-MODIFIED**
- **[DERIVATION]** (premises: as F4 part (2).) Defect confirmed. The modification is a shorter wording consistent with F4.
- Before → after: "replication partial; no review record in this snapshot" → "replication partial; review record not in the r24 authoring snapshot of 2026-12-22, now in `docs/research/review-records/t1222-755f26/` (provenance only; no status change)".

No finding is CONTESTED.

## 2. Register (D1 r19)

- **[DERIVATION]** (premises: F4 part (2); the r17 line `**What r17 records.**`.) A new block, "## D1 r19 revision note (task D1 r19 with D2 r26, task t1223-e49518, 2026-12-23; …; UNREVIEWED)", is inserted directly above the D1 r18 note. It quotes the r17 phrase "its review record is absent from this snapshot", dates it to the r17 authoring snapshot of 2026-12-22, and gives the corrected reading. In the r17 line, the original text is left intact and followed by " [erratum 2026-12-23, D1 r19: this phrase is dated to the r17 authoring snapshot of 2026-12-22; see the D1 r19 revision note]".
- **[NUMERICAL_OBSERVATION]** (command: `check_r26.py --status-diff …`) `status_diff.txt`: 297 claim rows in both versions, `changed_cells=0`, `table_rows_identical=True`. No Status, Kind, Scope, Source, Claim or Reviews / PRs cell changed.

## 3. Mechanical checks

- **[NUMERICAL_OBSERVATION]** `python3 -I -B sim/lab/d2_report/r26_s10fix-t1223-e49518/check_r26.py --status-diff data/lab/d2_report/r26_s10fix-t1223-e49518/status_diff.txt` → `check_r26: 0 failures -> PASS`. Changed report lines: exactly [982, 991, 1003, 1004, 1022, 1038]. 26 cited paths exist (`check.log`).
- **[NUMERICAL_OBSERVATION]** `python3 -I -B sim/lab/d2_report/r26_s10fix-t1223-e49518/run_controls_r26.py` → `controls: 15/15 rejected -> PASS`, seed 20261223 (`controls.log`). The controls cover all 13 pre-registered ones (C01–C13) plus C14 (undated "this snapshot" on 1004) and C15 (r17 erratum removed).
- **[NUMERICAL_OBSERVATION]** Two runs of each are byte-identical: check `2b9fb3b8…`, controls `d9d22b6a…` (`run_compare.log`).
- **[NUMERICAL_OBSERVATION]** I ran the existing checkers unmodified on tree copies before and after the edit, using `python3 -I -B sim/lab/d2_report/r25_s10-t1222-1f7457/run_existing_checkers.py <copy> before|after` (`checkers_before_after.txt`). Every summary line is identical except `sim/lab/d2_report/r19_b4s_s4/check_r19.py`, which goes from `RESULT FAIL (7)` to `RESULT FAIL (6)`. `check_register.py` reports `RESULT: FAIL (37 problems)` both times; its full output differs only in the two printed file hashes. `check_section10.py` reports `59 units, 3 failures -> FAIL` both times, and `check_r22.py` reports `7 failures -> FAIL` both times; neither full output changed. `check_r24.py` exits 2 (usage error: requires `--base-report/--base-register`) both times. All of these failures predate this task.
- **[DERIVATION]** Diagnosis of the `check_r19.py` change: stale locator, not semantic. Premises: `sim/lab/d2_report/r19_b4s_s4/edits_r19.py` declares G-35's and G-41's allowed-numeral sources as fixed register line numbers (546, 933, 626, … and 550, 964, 621, 575). Its register reversal fails on the drifted register, so it falls back to raw lines (`check_r19.py` lines 120–123). The 6-line r19 insertion shifts those windows. The disappeared items (G-35 `12.0`; G-41 `2.0`, `4.0`) are numerals of §4 lines, not of the edited lines. The lower count is therefore not evidence of a fix.
- **[NUMERICAL_OBSERVATION]** `make verify`, run in a scratch tree copy so that the build product stays out of the workspace: `SUMMARY: 30 passed, 0 failed` (exit 0). `ls sim/verify_regressions` in the workspace → no such file.

## 4. Deviations from PREREG

- D1: rule X in `check_r26.py` skips `sim/verify_regressions`. That path is in the unchanged base text of line 1003 and names a build product that the cited record says is absent. Without the exemption, rule X would fail on a correct statement. The exemption is listed in the checker as `BUILD_PRODUCTS`.
- D2: 15 controls instead of the minimum 13 listed (C14 and C15 added). This only adds coverage.
- D3: The first checker run failed only on the then-missing `docs/lab/D2_R26_REPORT.md`, which is cited in the r19 note. The file was then written, and the checker re-run passes.

## 5. Scope (N3) and model-assumptions register

**Scope sentence (N3).** These results hold for the text and provenance of the hashed snapshot of 2026-12-23 of `publication/2026-12/TECHNICAL_REPORT.md` §10 and `CLAIMS_REGISTER.md`. They bear on no physics claim, no model's validity and not on the foundational Dynamic-Space Hypothesis.

### Model assumptions register — none introduced (procedural text correction; this report)
| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | not applicable: no physical model assessed | — | `.lab/TASK.json` assumptions |
| Mathematical model | not applicable | — | — |
| Discretization | not applicable | — | — |
| Regulator / cutoff | not applicable | — | — |
| Boundary conditions | not applicable | — | — |
| Other numerical choices | none; no solver, certifier or re-execution run | — | — |
| Excitation ladder X0–X5 | not assessed | — | — |
| Geometric facets | not assessed | — | — |
| Result type | text-faithfulness correction | MODEL_ASSUMPTION (procedural): the audit record is a read-only input and its proposals are suggestions | `.lab/TASK.json` |
| Scope sentence (N3) | as above | — | — |

## 6. Open questions

- **[OPEN_QUESTION]** The owner disposition of 6e-R1 (t1221-6e3d9b) is unresolved.
- **[OPEN_QUESTION]** The checker's phrase rules check the six lines and the t1222-755f26 mentions in §10. They are not a semantic completeness test of §10. Other undated "this snapshot" phrases elsewhere in the report were not in scope and were not audited.
