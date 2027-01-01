# PREREG: apply the item-1 technical-report corrections (task t0101-a1f6e1)

*Author:* Claude (research-author role), 2027-01-01. Sealed (SHA-256 in `PREREG.sha256.txt`) before any edit, checker run or composition.

**Scope (N3).** Editorial and provenance work on one draft, `publication/2026-12/TECHNICAL_REPORT.md`, against committed finite-grid algebraic-plus-evaluation-error certificate records. Nothing here bears on discretisation, box, continuum or joint-limit error, on any physical model class, or on the foundational hypothesis.

**Authority (procedural MODEL_ASSUMPTION).** The task file records OD-016 = A, OD-019 = A and OD-020 = C as RESOLVED (STATE.md / backlog). In this snapshot `docs/research/OWNER_DECISIONS.md` and `owner-decisions.json` predate that recording; the option and note texts are quoted from `docs/lab/owner-decisions-2026-12-31.sh` (lines 23, 27, 30), labelled as the owner's prepared wording. They are not interpreted beyond their notes.

## 1. Questions and conditions

- **Q-A.** Can the 20 VERIFIED units of t1231-ac7673 (lines 40, 92, 440, 445, 477, 682, 683, 743, 793, 814, 843, 1076, 1077, 1091, 1092, 1095, 1110, 1115, 1118, 1125) be applied byte-exactly, under OD-020 C rules (1)–(4)?
- **Q-B.** Can 1107 and 1117 (and the dependent line-20 header note) be resolved by one composed wording traced clause by clause to primary records?

**Success (Part A).** Start hash of the report equals `2ae5bb61cb4373e117b9a3b21bbf1cb996e5230bd0e01bd553d12044edc1d6e1`; application uses only `old_string`/`new_string` of the 20 rows of `data/lab/tr_corrections_consolidated-t1231-ac7673/edit_spec.csv` (each `old_string` occurring exactly once on its line, the resulting line hash equal to the row's `new_line_sha256` and to `approved.json`); a scratch dry run first, then the real application; post hash equals `4f8262c8e64d8fe1d587d94e35dd9cd3b569ec10230a8a9946d94588e801db2c`; reverse substitution of the post file reproduces `2ae5bb61…d6e1`; exactly the 20 lines differ; the new successor check passes twice byte-identically and rejects every negative control; the benign control passes.

**Failure (Part A).** Any byte of a new string differing from `edit_spec.csv`; any other line changed; post hash mismatch; any committed checker or earlier artifact edited; a write outside the scope paths; an original checker that newly fails on the reconstructed pre-edit tree (relative to its result on the current head); a new register-tag or claim-ID failure in `check_register.py`. On any of these the application is **stopped and reverted** to the byte-exact pre-edit file, and the task is reported `failed`/`partial`.

## 2. Part A unit set
Exactly the 20 rows of `edit_spec.csv` whose `line` is in `approved.json` `approved_lines` (unit ids TR40, TR92, R33P-L440, R33P-L445, R33P-L477, R33P-L682, R33P-L683, TR743, R33P-L793, R33P-L814, R33P-L843, the S11 units at 1076, 1077, 1091, 1092, 1095, 1110, R33P-L1115, R33P-L1118, TR1125 — ids as recorded in the CSV). No author-typed wording. R33P-HDR, the 1107/1117 units, S11-N5-U048 and T-S2-53 are not in the set.

## 3. Successor check (new, in `sim/lab/tr_apply_item1-t0101-a1f6e1/successor_check.py`)
Inputs: the post-edit report and this task's `approved.json` (old/new line SHA-256 and old/new strings copied byte-exactly from `edit_spec.csv`). Rules:
- (R1) reconstruct PRE from POST by reversing, on each approved line, the unique `new_string` → `old_string`; sha256(PRE) must equal the hard-coded `2ae5bb61…d6e1` and the recorded `pre_sha256`;
- (R2) sha256(POST) must equal the hard-coded `4f8262c8…db2c` and the recorded `post_sha256`;
- (R3) per approved line: old line SHA-256 (PRE) and new line SHA-256 (POST) equal the recorded values, and the new values equal the ac7673 `edit_spec.csv` `new_line_sha256` and ac7673 `approved.json`;
- (R4) equal line count (1154), same final LF; the set of differing lines PRE vs POST equals the approved set exactly;
- (R5) optional `--pre FILE`: a supplied pre file must be byte-identical to the reconstruction.
Negative controls (`run_controls.py`; each must be REJECTED): N1 extra changed line; N2 approved line left unapplied; N3 tampered old line hash; N4 tampered new line hash; N5 tampered pre pin; N6 tampered post pin; N7 deleted line; N8 one-character change on an approved line. Benign control B1: an exact byte copy of the post file passes.

## 4. Original checkers (run unchanged, documented invocations, fresh APFS clones of the tree minus `data/lab/scratch` and `.lab`)
Trees: **PRE** = clone with the reconstructed pre-edit report; **POST** = clone with the post-edit report. Each run has a 180 s alarm; a timeout is recorded as TIMEOUT, not as a pass. For each: exit on PRE, exit on POST, localized pin/line (first failure lines).

| id | script | invocation (from clone root) |
|---|---|---|
| C01 | foundfix line_diff.py (OD-016) | `python3 -I sim/lab/d2_report/foundfix-t1224-90a972/line_diff.py --log $LAB_SCRATCH/ld.log` |
| C02 | D1 r25 check_applied.py | `python3 -I sim/lab/d1_r25-t1227-9152cc/check_applied.py --root .` |
| C03 | t1230-774401 build.py | `python3 -I sim/lab/known_defects_annex-t1230-774401/build.py --root . --out $LAB_SCRATCH/kda` |
| C04 | s1s2 persistence check.py | `python3 -I sim/lab/s1s2_persistence_xverify-t1229-7a8fb1/check.py` |
| C05 | s1s2 persistence run_all.sh | `sh sim/lab/s1s2_persistence_xverify-t1229-7a8fb1/run_all.sh` |
| C06 | s11 premise fixes check.py | `python3 -I sim/lab/s11_premise_fixes-t1230-d7fa2e/check.py . data/lab/s11_premise_fixes-t1230-d7fa2e/verdicts.csv data/lab/s11_premise_fixes-t1230-d7fa2e/proposals.csv data/lab/s11_premise_fixes-t1230-d7fa2e/input_hashes_start_end.txt $LAB_SCRATCH/s11_checks.csv` |
| C07 | ready_rows quote_check.py | `python3 -I sim/lab/ready_rows_spotaudit-t1230-2578fc/quote_check.py` |
| C08 | ready_rows run_all.sh | `bash sim/lab/ready_rows_spotaudit-t1230-2578fc/run_all.sh` |
| C09 | s11 xverify run_compare.py | `python3 -I sim/lab/d2_s11_xverify-t1224-9232a3/run_compare.py` |
| C10 | release inventory r2 tally_check.py | `python3 -I sim/lab/release_inventory_r2-t1226-724016/tally_check.py` |
| C11 | 5a12d9 run_all.sh | `sh sim/lab/tr_corrections_prep-t1231-5a12d9/run_all.sh` |
| C12 | 5a12d9 dry_run.py | `python3 -I sim/lab/tr_corrections_prep-t1231-5a12d9/dry_run.py --root . --spec data/lab/tr_corrections_prep-t1231-5a12d9/edit_spec.csv --outdir data/lab/tr_corrections_prep-t1231-5a12d9 --scratch $LAB_SCRATCH/dr_scr` |
| C13 | annex r2 run_all.sh | `bash sim/lab/known_defects_annex_r2-t1230-65a0a1/run_all.sh` |
| C14 | annex r2 build.py (+ quote_check.py if build exits 0) | `python3 -I -B sim/lab/known_defects_annex_r2-t1230-65a0a1/build.py $ROOT $LAB_SCRATCH/kd && python3 -I -B sim/lab/known_defects_annex_r2-t1230-65a0a1/quote_check.py $ROOT $LAB_SCRATCH/kd` |
| G1 | r31 check_r31.py (gains failure) | `python3 -I sim/lab/d2_r31_b6dalg-t1226-cf809a/check_r31.py` |
| G2 | r32 check_r32.py (gains failure) | `python3 -I sim/lab/d2_r32_b6ds5-t1226-dac83d/check_r32.py` |
| G3 | 1943fd persistence check.py (gains failure) | `python3 -I sim/lab/persistence_xverify-t1229-1943fd/check.py` |
| G4 | s10 xverify coverage.py (gains failure) | `python3 -I sim/lab/d2_s10_xverify_t1223-96f0ef/coverage.py` |
| R1 | D1 check_register.py | `python3 -I sim/lab/d1_register/check_register.py` |

The same runs are also performed on a clone of the untouched current tree (**HEAD**, the report at `2ae5bb61…`) as the reference for "same failure it already has at the head". Since PRE is a reconstruction of the same bytes, PRE and HEAD are expected to agree; any difference is reported.

**Verdict categories per checker:** `PASS-PRE / FAIL-POST (expected, rule OD-020(2))`; `PASS-PRE / PASS-POST`; `SAME-FAIL-PRE-AS-HEAD / …` (for C-rows and G-rows already failing at head); `NEW-FAIL-PRE` (stop condition); `TIMEOUT` (not a pass).

**Register tags.** For every edited line, every `[reg: ID; KIND; STATUS]` tag is parsed and compared with the unique row of `publication/2026-12/CLAIMS_REGISTER.md` with that ID (Kind and Status cells); R1 must show no new failure on POST relative to PRE.

## 5. Part B rule and fallback
Part B is all-or-nothing. It is applied only if a scripted trace (`compose_trace.py`) shows every clause of the composed 1107 and 1117 lines and of the header note traced to primary records, r33p clauses verbatim, U044/U051 premise insertions outside the overlap verbatim, no superseded r22 clause, header-note line list equal to the qualified set, and the register-tag check passing; the composed report hash must first be produced by a scratch dry run and recorded before the real application.

**Budget-based fallback, fixed now.** This invocation has a hard 60-minute limit, and Part A with 19 checkers on three trees uses most of it. Part B composition is therefore **started only if Part A is complete and verified with at least 20 minutes remaining**. Otherwise lines 1107, 1117 and 20 stay unchanged, Part B is reported as NOT-ATTEMPTED (no composed wording proposed), and the status is `partial` for Part B while Part A is reported on its own evidence. No composed text is typed by the author unless the full trace is also completed in the same run.

## 6. Reproducibility
One runner `sh sim/lab/tr_apply_item1-t0101-a1f6e1/run_all.sh` from the repository root. It is idempotent: it reconstructs PRE from the (possibly already edited) report, verifies it against `2ae5bb61…`, and re-derives everything from PRE.
