# D2 r26 + D1 r19 — correction-only closure of audit t1223-96f0ef findings F1–F6 (task t1223-e49518, 2026-12-23)

Short summary. Full report, premises, before/after text and statement classification: [`research/track-d/D2-r26-s10fix-t1223-e49518/REPORT.md`](../../research/track-d/D2-r26-s10fix-t1223-e49518/REPORT.md). Preregistration: `research/track-d/D2-r26-s10fix-t1223-e49518/PREREG.md` (SHA-256 `8bc4457efa0f1255c6a7414bebc1ee48bfe8b53b911f388d049389301ad002e1`, sealed before the first publication edit; timing self-attested).

| Finding | Report line | Sealed audit verdict | Disposition | One-line reason (primary record) |
|---|---:|---|---|---|
| F1 | 982 | FACTUAL-MISMATCH | APPLIED | `data/lab/b6d/stage2b/timing.csv`: 10 `ladder_G_h32` jobs; `ladder.csv`: 20 G_h32 rows; `reexec_stage2b/runs.json:106`: "10 solves" |
| F2 | 991 | FACTUAL-MISMATCH (audit r1: stale-context) | APPLIED-MODIFIED | `data/lab/d2_repro/PREREG.md` R3 is TEST 1 only (true for §10.2, 2026-12-13); `sim/lab/repro_g6_t1220-930aba/run.py:94,98` re-ran `sim/lab/b1/run.py`, `compare.py`; both date scope and §10.4 G6 pointer added, with G6's "log evidence only" caveat |
| F3 | 1003 | OVERCLAIM | APPLIED-MODIFIED | t1221-6e3d9b REPORT §2b line 250 (critical; ACCEPTED-AS-LIMITATION; owner disposition requested), line 255 (owner question, OPEN_QUESTION), line 497 (recorded, not cured); full disposition carried; question stated as OPEN |
| F4 | 1004 | PRIMARY-MISMATCH | APPLIED-MODIFIED | steps `# 0.`–`# 5.` exist only in `sim/lab/d2_section6/README.md`; driver `sim/lab/e2_xverify_t1222-755f26/run.py` (`P='sim/lab/d2_section6'`); review record present; absence dated to 2026-12-22 and record cited for provenance only |
| F5 | 1022 | OVERCLAIM | APPLIED-MODIFIED | `data/lab/b4k/step2/SHA256SUMS.txt` lists 7 `dgeev_*` digests, 0 such files committed; `rev1/diag_dgeev.txt` covers one export; wording now an inference scoped to that diagnostic |
| F6 | 1038 | PRIMARY-MISMATCH | APPLIED-MODIFIED | as F4(2); `recheck.log` "t1222-755f26: ABSENT from snapshot" was true on 2026-12-22 only |

The register gains a dated D1 r19 revision note. The r17 text is kept intact with a bracketed dated erratum pointer. No Status, Kind, Reviews / PRs or label cell changes (`data/lab/d2_report/r26_s10fix-t1223-e49518/status_diff.txt`: `changed_cells=0`). Checker: `check_r26.py` passes; 15/15 seeded controls are rejected; two runs are byte-identical. The 6e-R1 owner question stays **OPEN**.

Scope (N3): these statements concern only the text and provenance of the hashed snapshot. They bear on no physics claim, no model's validity and not on the Dynamic-Space Hypothesis. This summary has not been reviewed.
