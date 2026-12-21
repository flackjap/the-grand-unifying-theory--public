# D2 r22 with D1 r16: §10.4 reproduction gaps after five re-execution records (correction only), revision 1

Author: Claude (research-author role), 2026-12-21. Revision 1 addresses the cross-provider review of this task (findings F1–F8). UNREVIEWED until this task's re-review. No computation, no status/Kind/Reviews/label change.

**Pre-registration.** `data/lab/d2_report/r22_s10/PREREG_R22.md`, SHA-256 `743252c525c19a03a2c8eeefabcc10f385ace2c7f152445976d3d9ecc04fa49a` (`PREREG_R22.sha256`). Revision-1 addendum `PREREG_R22_REV1.md`, SHA-256 `85f08c4bfd92ad7c88b987b25938c352d3f8ebf21501f63b3f69e82ac60cf671` (`PREREG_R22_REV1.sha256`); it only adds rules. **Chronology is author-attested** (review F7): the hashes were written before the first draft edit of their revision, but the workspace has no git history or timestamp receipt, so the order cannot be verified independently; content integrity can (`shasum -a 256 -c`). Non-blind: the author had read the audit (and, for revision 1, the review) first.

## 1. Per-finding dispositions (audit t1221-9da2ce, `data/lab/xaudit_reexec_t1221-9da2ce/findings.csv`)

| # | Finding (severity), verbatim from `findings.csv` | Disposition | Primary-source re-check (locator) |
|---|---|---|---|
| 1 | G1/G2, B4K-06/07/09/10/11: "E3 permits claim quantities to change" (major) | ACCEPTED | `research/track-b/B4k-krein-index/reexec-step3ab-t1219-d21a87/PREREG.md:41–49` (E3: `dgeev_*` cells, `checks.csv` `value`, `minK_delta`, `dgeev_mag`/`dgeev_type` information only). B4K-08 is also not credited as a full entry because its printed upper bracket end points are superseded by the r12 note (register "Per-entry notes, r12", row r12/B4K-08). |
| 2 | G1/G2, 3b summary: "Original log omits secondary hash suffix difference disclosed in report" (info) | ACCEPTED | record `REPORT.md:63` (row 109 `value` differs, information only); no binding change. Not quoted in §10.4. |
| 3 | G1/G2, runner checksums: "Scratch exports, dgeev files and synthetic inputs unavailable" (provenance) | ACCEPTED | record `REPORT.md:79` (HYPOTHESIS, scratch files not diffed); E1 copy-back list `PREREG.md:18` has no scratch export. Applied as "unavailable for rehashing". |
| 4 | G7-2d, B6D-31: "Binding output agrees" (info) | ACCEPTED | `data/lab/b6d/reexec_stage2d-t1219-df340f/verdicts.csv` (all 9 files BINDING-IDENTICAL/BYTE-IDENTICAL); `…/summary.txt:5–6` (`x_inf-1 = +1.9194 pp, U = 0.0303 pp`; `+1.9234 pp, U = 0.0951 pp`); record `REPORT.md:55`. |
| 5 | G6, B6C-12: "Two failure rows outside FT and configs geometry information only" (major) | ACCEPTED | `research/track-b/repro-g6-t1220-930aba/PREREG.md:37` (FT binds only rows of G_ref, G_h32, G_h16, G_r80; other grids information only, committed raw of G_r40, G_r52, G_z60 reused); the `configs.csv` geometry comparison is information only (`research/track-b/repro-g6-t1220-930aba/AMENDMENT-A1.md:38` "A1-b: configs.csv column check"; `data/lab/repro_g6_t1220-930aba/cmp_FT_configs.txt:1` "info-only (no verdict)"); register row B6C-12 states the test (c) failures at $R_0=36$ for $L_\rho=52$, $L_z=60$. |
| 6 | G6, B1 and FT: "Logs only, fixed original.txt and other grids reused" (provenance) | ACCEPTED | `data/lab/repro_g6_t1220-930aba/cmp_FT.txt:2–3` (selected rows ref=16, ref=36); record `REPORT.md:28`; no raw rerun pairs in the data directory. The historical-input distinction for `data/lab/b1/original.txt` is now stated in G6 and r16/B1. |
| 7 | G5, B4S-03/14: "Peak and rounding changes descriptive" (major) | ACCEPTED | `research/track-b/B4s-linear-spectral/reexec-t1220-b1229c/REPORT.md` §11.3 (R3 descriptive; `max_re` 46/48, 38/48). |
| 8 | G5 lineage: "A/B label mapping post hoc, C/D governing by amendment" (info); correction "Name chunked contexts and reused controls" | ACCEPTED | same REPORT `:5–7` (C/D governing; "Run B is **not** the historical r2"), §9.2 (post hoc mapping), §11.2 lines 589–595 (deviation D10: same chunk of C and D concurrently, 8 omega jobs on 8 logical CPUs; "C3/C4 controls were not recomputed"). The chunk/control disclosure was missing in revision 0 and is added in revision 1. |

No finding is REJECTED, so no full register entry is credited with reproduction (PREREG W1). Stage 2c (not in the audit): `data/lab/b6d/reexec_stage2c-t1220-a8a32f/verdicts.csv` row `OVERALL`: `verdict`=NOT-REPRODUCED, `verdict_sealed_P4`=REPRODUCED-WITHIN-TOLERANCE; record `REPORT.md` §§1, 3, 4. It is reported as the governing NOT-REPRODUCED, final wording pending OD-013, and B6D-21 … B6D-28 stay uncredited.

## 2. Response to the review of revision 0

| Finding | Response |
|---|---|
| F1 (major) checks not run | Fixed. All three mandatory checks were run in a scratch mirror and passed (§5). `check_register.py` was re-run after the edit. |
| F2 (major) G6 "Never re-run" | Fixed. G6 now states the P7 scope of `inventory.csv` (NOT-RE-RUN = no record in §10.2 or in t1220-930aba). It gives 18/25, 143 and 66 as numerical or conditional (63 NUMERICAL_OBSERVATION and 3 CONDITIONAL_CONSTRUCTION, per `inventory.py` NUMKIND). It names the five P7 rows that have records in G1, G2, G5, G7-2d and G7-2c (66 entries, 36 numerical or conditional), and gives the repository-wide count from `inventory_all_records.csv`: 13/25 rows with no re-execution record (7 NO-RECORD-FOUND, 6 CROSS-VERIFIED-ONLY), 77 entries, 30 numerical or conditional (28+2), prefixes B4K, B6, B6D, C1N, E2S and J1R. All counts are recomputed by `check_r22.py` (rules E1–E3). Same correction in U10-17. |
| F3 (major) G5 command | Fixed. G5 cites t1220-ecdb9d and record §§9–12, gives `packaging_check.sh <scratch dir>/verdict_table.csv` as the re-check, and says that `g5_final.sh` needs `pack_tables.py unpack` first and must not be run directly on the committed directory. It discloses the chunked concurrent C/D contexts (D10) and the reused C3/C4 controls. Same in U10-18 and r16/B4S. `packaging_check.sh` was **not** re-run here (no-computation rule); the reviewer's run and the committed `packaging_check.log` (`PACKAGING-CHECK: PASS`) are cited. |
| F4 (major) checker gaps | Fixed. `register_fields.py` splits cells on ` \| ` and covers all 297 main-table rows, 0 of them unsplittable. `check_r22.py` adds F3, a pin over every unchanged line including G3, G4 and U10-1…13. D3 now covers all W1 entries plus B6D-21…28 and B6D-31. The D-scan covers all of §10.4–§10.5, the header, the whole D1 r16 note and the r16 table. B5/B6 check every number of every r22 line against a declared source. The new controls C10–C18 include the reviewer's ADV1/ADV2b/ADV4–ADV6 cases. |
| F5 (minor) G2 locator | Fixed. G1 cites §§4.1, 4.3; G2 cites §§4.2, 4.3 and the record's `verdicts.csv`; r16/B4K cites §§4.1–4.3. |
| F6 (minor) | Fixed. The hash is `e850cf2b…6a1c2b`, Finding 5 is quoted in full above, and the before/after text is in §3. |
| F7 (minor) | Fixed (author-attested label above). |
| F8 (suggestion) | Adopted. G7-2c and r16/B6D-31 name B6D-21 … B6D-28 as uncredited. G6 states that `original.txt` remains a fixed input. |

## 3. Changes and before/after text

- `publication/2026-12/TECHNICAL_REPORT.md`: one header line (D2 r22 / D1 r16, revision 1) after the D2 r21 line; the §10.4 heading; rows G1, G2, G5 and G6 replaced; row G7 split into G7-2d and G7-2c; G3 and G4 unchanged; one MODEL_ASSUMPTION scope bullet after the table; §10.5 rows U10-14 … U10-19 added. The full current text of every changed line is in `data/lab/d2_report/r22_s10/edits_r22.json` (`report_changed_lines`).
- `publication/2026-12/CLAIMS_REGISTER.md`: the "D1 r16 revision note" section (before D1 r14), with a revision-1 paragraph, and the table "Per-entry notes, r16" at the end (r16/B4K, r16/B6D-31, r16/B6C-12, r16/B1, r16/B4S; 22 field-map entries). No claim row changes.
- **Before text.** The pre-r22 report has SHA-256 `e850cf2b79580e608840c053bb220c8917189bc6521afd9dfc5dd1005c6a1c2b` and the pre-r22 register `191a7d1b…a59f`. The pre-r22 register is reconstructed exactly by `register_fields.py`. **The verbatim pre-r22 text of the replaced heading and of rows G1, G2, G5, G6 and G7 is not recoverable in this workspace.** The revision-0 scratch snapshot is gone, there is no git history, and no committed file quotes those rows. The integration diff shows them. The pre-r22 heading text is the literal searched by `edits_r22.py` (`### 10.4 Reproduction gaps (not re-run by this audit; gaps, not failures)`). For revision 1, the exact before (revision 0) and after text of every changed line is in `edits_r22.json` under `rev1_before_after`.
- Reproduce: revision 0 with `python3 -I sim/lab/d2_report/r22_s10/edits_r22.py <pre_report> <pre_register>`; revision 1 with `python3 -I sim/lab/d2_report/r22_s10/revise_r22_rev1.py`. The revision-1 script needs the revision-0 output as input and checks its hashes `894c6763…ffe7` and `6f173042…a6d9`.

## 4. Inventory statements (NUMERICAL_OBSERVATION; command `python3 -I sim/lab/d2_report/r22_s10/check_r22.py`, rules E1–E3)

- P7 scope (`data/lab/repro_g6_t1220-930aba/inventory.csv`): 18 of 25 family rows are NOT-RE-RUN, with 143 draft-cited entries, 66 of them numerical or conditional (63 + 3).
- Five of those 18 rows have re-execution records: B4K `REPORT_STEP3.md` (3/3), B4K `REPORT_STEP3B.md` (7/4), B4S `REPORT.md` (41/17), B6D `REPORT_STAGE2C.md` (7/5, governing NOT-REPRODUCED) and B6D `REPORT_STAGE2D.md` (8/7). Together: 66 entries, 36 numerical or conditional.
- Repository-wide (`inventory_all_records.csv`): 13 of 25 rows have no re-execution record (7 NO-RECORD-FOUND, 6 CROSS-VERIFIED-ONLY), with 77 entries, 30 numerical or conditional (28 + 2), in B4K, B6, B6D, C1N, E2S and J1R. CROSS-VERIFIED-ONLY means cross-verified text, not re-execution.

## 5. Checks (revision 1, this host: Darwin, Apple clang 21.0.0, Python 3.14.8)

| Command | Exit | Summary |
|---|---|---|
| `python3 -I sim/lab/d2_report/check_section10.py` (before r22, revision 0) | 1 | 45 units, 3 failures; first `FAIL S0 report outside Section 10 and its note differs from the pre-task text` |
| same (after revision 1) | 1 | 53 units, 3 failures; same first line; the same three S0 pins of earlier tasks (report outside §10, register changed, article changed), no new failure class |
| `python3 -I sim/lab/d1_register/check_register.py` (before r22 and after revision 1) | 1 | `RESULT: FAIL (20 problems)`, first `review records of task t1220-ecdb9d are not accounted for in the mapping file`. All 20 are pre-existing unmapped review records; no register-table, data or r16 failure |
| `python3 -I sim/lab/d2_report/r22_s10/check_r22.py` | 0 | `check_r22: 0 failures -> PASS` (`check.log`) |
| `python3 -I sim/lab/d2_report/r22_s10/run_controls.py` | 0 | `controls: 18/18 rejected with the named diagnostic -> PASS` (`controls.log`) |
| `python3 -I sim/lab/d2_report/r22_s10/register_fields.py` | 0 | 297 main-table rows before and after, 0 unsplittable, 0 changed (`register_fields_unchanged.log`) |
| `make verify` (scratch mirror) | 0 | `SUMMARY: 30 passed, 0 failed` |
| `make replay-check` (scratch mirror) | 0 | `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`; `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed`; `--self-test-fail` exited 1 (1/82 failed) as required |
| `make stage0-verify` (scratch mirror) | 0 | stage0-verify: VERIFIED OK, both optimization levels; both corruption self-tests pass |

Limitation: the number check (B5/B6) proves that each number occurs in its declared source. For small integers such as 1, 2 and 3 that is weak evidence. Those integers are also bound by the required phrases and the exact-line rule A1.

## 6. N3 scope and model-assumptions register

Every statement concerns only committed finite outputs of the classical M-FLS implementations, on the recorded host and toolchain of each record. Nothing is said about physical accuracy, continuum limits, portability or the Dynamic-Space Hypothesis. Audit t1221-9da2ce is an audit of reproduction records, not a review of register entries. OD-005, OD-007, OD-009, OD-010, OD-012 and OD-013 remain open.

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | none evaluated | NOT APPLICABLE | — |
| Mathematical model | text correction of reproduction statements under each record's own rules | IMPOSED | record PREREGs |
| Discretization / regulator / boundary | as fixed in each record; unchanged | COMPUTATIONAL | records |
| Other numerical choices | no computation; string, token, count and hash checks only | COMPUTATIONAL | `check_r22.py` |
| Excitation ladder | X0–X5 outside this task | NOT APPLICABLE | — |
| Geometric facets | outside this task | NOT APPLICABLE | — |
| Result type | conditional construction (wording under the audit restriction) | — | this report |
| Scope sentence | "Holds for the five named re-execution records on their recorded hosts and toolchains only." | — | — |
