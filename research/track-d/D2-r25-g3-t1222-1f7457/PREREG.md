# PREREG — D2 r25 with D1 r18 (task t1222-1f7457): G3 row of technical report §10.4 after the bracket-#B re-execution record t1222-5d975e

Author: Claude (research-author role), 2026-12-22. Sealed by `PREREG.sha256.txt` **before** any edit to `publication/2026-12/TECHNICAL_REPORT.md` or `publication/2026-12/CLAIMS_REGISTER.md`. Correction only; no computation of physics; no register status change.

## P0. Question

Given the two committed G3 re-execution records t1221-0eef92 (bracket #A at (0.90, 0.1, 60) plus prep items; governing NOT-DETERMINED (operational), 12 IDENTICAL, 0 DIFFERS, 6 NOT-DETERMINED) and t1222-5d975e (bracket #B only at (0.30, 0.1, 60), `KILL_S` 570 → 1500 s, outer cap 1620 s; governing REPRODUCED-WITHIN-TOLERANCE, 10 IDENTICAL), which of the 18 original binding items of t1221-0eef92 are now shown IDENTICAL by some committed record, which remain NOT-DETERMINED, and what is the faithful N3-scoped wording of the §10.4 G3 row?

Success: all units below written, checker passes on the edited files, all ≥10 negative controls rejected, `make verify` and `make replay-check` pass. Failure: any criterion of `.lab/TASK.json` `failure_criteria`. A result "some item remains NOT-DETERMINED" is an acceptable outcome and is then written into the G3 row as such.

## P1. Evidence (read only; SHA-256 at seal time)

| File | SHA-256 |
|---|---|
| `research/track-b/B4k-krein-index/reexec-step3c-t1221-0eef92/REPORT.md` | `16f8d7e2926dabe42094a789577dec41913a526c2fd05bc7ba5fee365cf13495` |
| `data/lab/b4k/reexec_step3c-t1221-0eef92/verdicts.csv` | `ae5dc885587d06bd636310c357de33e43a7be439bfe7c2622561f147e82d483e` |
| `data/lab/b4k/reexec_step3c-t1221-0eef92/cmp_bracket.txt` | `52cf94428431bd2b6733cf43395eadc9ed5426adb8b7b468dc75821f0b8d43c0` |
| `data/lab/b4k/reexec_step3c-t1221-0eef92/cmp_summary.txt` | `f45d4c6ef2bd03fe2ca238a453e9e66a6868c5ec3f8b26e19f92f94676c28b32` |
| `research/track-b/B4k-krein-index/reexec-step3c-b-t1222-5d975e/REPORT.md` | `52e27d92f952e94d815da5f4c5eec7150f4e5ebe61d4b248bff624788727d694` |
| `data/lab/b4k/reexec_step3c_b-t1222-5d975e/verdicts.csv` | `98bd6db4575ab03883553f881816f238df08d13e2b6670e612928b06c341aa2a` |
| `data/lab/b4k/reexec_step3c_b-t1222-5d975e/cmp_bracket.txt` | `82f89520c1f32f74b6a96153518d83bf3fa424e17bcf0103afc5aec8665b1d82` |
| `data/lab/b4k/reexec_step3c_b-t1222-5d975e/cmp_summary.txt` | `24256305f642138b6d922fd64b7eadd21e159348b803e0efa7c542c1fe86f4b5` |
| `data/lab/b4k/reexec_step3c_b-t1222-5d975e/runs.json` | `28b7a02c0baa5351775cd5d4cba50da711b4791370577843ce398e88d3f10725` |
| `data/lab/b4k/step3c/bracket.csv` (archive) | `a7b6b9d57b300d570342949399074c30cc9a1497702601393540c565e755e86d` |
| `data/lab/b4k/step3c/summary.txt` (archive) | `01f4b516bbf8172665c2ef070aa036a3cd589525efef4d4e25eb1885afb86bd2` |
| `publication/2026-12/TECHNICAL_REPORT.md` (pre-edit base) | `5ce6df7ba3c0cc4fb72203b62360b80c744cf4551c0cba7feb9bedab540a11d4` |
| `publication/2026-12/CLAIMS_REGISTER.md` (pre-edit base) | `65b1d02d4ad682eae5eba6c4433db3cbfcd5147f923fd72a97619bc429bd485c` |

The review record of t1222-5d975e is not in this snapshot (`docs/research/review-records/` has no `t1222-5d975e` directory). The changed units say so and do not cite a missing file. Its REPORT revision 1 answers findings F1–F3; that is cited from the REPORT itself.

## P2. Units to be changed (exhaustive)

Technical report:
- **U-H** header: a dated r25 header text appended to the end of the existing header line 19 (the r22/r24 header line), in the same way r24 appended its text, so that no line above §10.4 moves and every existing `TECHNICAL_REPORT.md:<line>` locator up to line 1038 stays valid. It is one dated header entry for r25.
- **U-G3** the §10.4 row whose first cell is `G3` (base line 1002), replaced in place (one line).
- **U-23** one new §10.5 row `U10-23`, inserted directly after row `U10-22` (base line 1038). Row U10-20 is kept unchanged, as of record. Lines after 1038 shift by +1 (all are in §11 and below).
- **G6 row: not changed.** Its sentence "superseded in part (r24) by the later records of rows G3 (B4k step-3c family) …" points to row G3, which will name both records; it needs no new pointer. Any change to it is a failure.

Claims register:
- **U-RN** one D1 r18 revision note (heading plus two paragraphs) inserted directly above the `## D1 r17 revision note` heading, following the register's convention (newest note first).
- **U-PE** one new section `### Per-entry notes, r18: …` appended at end of file, a table with exactly two rows: B4K-30 and B4K-31 (the #B part only). Additive, dated notes. No Claim, Kind, Scope, Source, Status or Reviews / PRs cell of any main-table entry changes; no entry is added or deleted.

No other unit of either file changes.

## P3. Per-item coverage rule (fixed before reading anything beyond P1 into the composition)

Items: the 18 non-`OVERALL` rows of `data/lab/b4k/reexec_step3c-t1221-0eef92/verdicts.csv`, keyed by (item code I1…I8, C1…C3; setting).

- **R1 (single-record cover, t1221-0eef92).** If the t1221-0eef92 row has `result` = IDENTICAL, the item is COVERED by t1221-0eef92.
- **R2 (single-record cover, t1222-5d975e).** Otherwise, if t1222-5d975e has a row with the same item code and setting, `result` = IDENTICAL, and a `reference` string byte-equal to the t1221-0eef92 row's `reference` (same exact fields against the same archive values), the item is COVERED by t1222-5d975e.
- **R3 (span items C2, C3, setting `all`).** The item is split into the parts that t1221-0eef92 itself compared: C2 = `bracket.csv` rows A and B (non-T1 cells), per `cmp_bracket.txt`; C3 = `summary.txt` lines 1–6 after the T2 mask, per `cmp_summary.txt`. A part is covered if t1221-0eef92's comparison file shows it IDENTICAL, or if t1222-5d975e's comparison file shows the same row/line IDENTICAL and (C3) the reference line text printed by both records is byte-equal, and (C2) the archive row B non-T1 cells equal the non-T1 cells of row B of the t1222-5d975e regenerated `bracket.csv`. The item is then COVERED-BY-COMPOSITION, never "IDENTICAL" of a single record. The t1221-0eef92 row result (NOT-DETERMINED) stays of record.
- **R4.** Any item not covered by R1–R3 remains NOT-DETERMINED and must be listed in U-G3.
- **R5.** The composition is a DERIVATION with premises P1 and R1–R4. It is **not** a pre-registered governing verdict and produces no third verdict string. The two governing verdicts are reported side by side, each attributed to its own record.
- Disclosed beside the composition, not folded in: t1222-5d975e changed execution parameters (`KILL_S` 570 → 1500 s by runtime rebinding, outer cap 1620 s, 300 s caps on prep/finish, phase B driven through the committed `certify_step3c.bracket(scr, 'B')` rather than `run_step3c.sh B`); per-evaluation seconds 390.4/395.3 (archive) vs 714.7/721.9 (re-run) are host observations only; the `dgeev` modulus 1.320616e-07 is a frozen step-3b input, not re-run.

## P4. Checker rules (`sim/lab/d2_report/r25_s10-t1222-1f7457/check_r25.py`)

- **K0** base hashes of the supplied pre-edit report and register equal P1.
- **K1** report diff confined to U-H (line 19: base text kept as exact prefix, appended text only), U-G3 (the `| G3 |` line) and U-23 (exactly one inserted line starting `| U10-23 |`, right after `| U10-22 |`). All other lines byte-identical, including the G6 row and U10-20.
- **K2** register diff confined to U-RN (a contiguous inserted block directly above `## D1 r17 revision note`, whose heading starts `## D1 r18 revision note`) and U-PE (appended at EOF; contains exactly two table rows, for B4K-30 and B4K-31). Every base line kept in order.
- **K3** every numeric token in the changed units is in a value set recomputed from the P1 files (plus a declared literal list with reasons: dates, section/row numbers, revision numbers, counts 18/16/2); every backticked path exists; every task id `tNNNN-xxxxxx` is in {t1221-0eef92, t1222-5d975e, t1221-9da2ce, t1222-1f7457}.
- **K4** verdict attribution: U-G3 contains `t1221-0eef92` with `NOT-DETERMINED (operational)` and counts 12/0/6, and `t1222-5d975e` with `REPRODUCED-WITHIN-TOLERANCE` and 10 IDENTICAL, both values read from the `OVERALL` rows; neither verdict string attributed to the other record (the sentence naming t1221-0eef92's verdict must not contain REPRODUCED); the KILL_S disclosure (570, 1500, 1620) and the run times (390.4/395.3, 714.7/721.9) and "frozen" for the `dgeev` modulus are present; the exact binding fields of (0.30, 0.1, 60): `n_neg` 600/599, `sign detQ` −1/+1, CERTIFIED, [5.323091, 5.432230]×10^-8, OUTSIDE, 1.320616e-07. Forbidden phrases in any changed unit: `G3 stays open for (0.30, 0.1, 60)` (unless R4 leaves an item open), `combined verdict`, `single governing verdict` used affirmatively, `promoted`, `peer-reviewed`, `release-cleared`, `continuum stability is`, `is stable`, `dgeev was re-run`, `cluster-correspondence premise is addressed`.
- **K5** each changed report unit and each register note row carries a label from {ESTABLISHED, MODEL_ASSUMPTION, DERIVATION, CONDITIONAL_CONSTRUCTION, NUMERICAL_OBSERVATION, HYPOTHESIS, OPEN_QUESTION} in bold square brackets (report) or bold parentheses (register notes), and an N3 scope phrase containing `recorded host and toolchain`.
- **K6** `coverage.csv` (committed) equals the coverage recomputed from P1 files under P3; the U-G3 statement of remaining NOT-DETERMINED items agrees with it; the composition table in `docs/lab/D2_R25_REPORT.md` lists the same 18 rows with the same covering record and result.
- **K7** register: all main-table rows (lines starting `| ` with an entry ID) byte-identical to the base, in particular Status, Kind, Reviews and labels of B4K-30 and B4K-31; every `[reg: ID; KIND; STATUS]` citation in the changed report units matches the register.
- **K8** the P1 evidence files hash as in P1.

## P5. Negative controls (`run_negative_controls_r25.py`, mutated copies in `$LAB_SCRATCH` only; each must be rejected)

1. `n_neg` 600/599 → 601/599 in U-G3 (K3/K4).
2. upper end 5.432230 → 5.432231 in U-G3 (K3).
3. t1221-0eef92 governing verdict relabelled to REPRODUCED-WITHIN-TOLERANCE (K4).
4. `NOT-DETERMINED (operational)` erased from U-G3 (K4).
5. Status cell of B4K-30 changed to REVIEWED-CROSS-PROVIDER (K2/K7).
6. Kind cell of B4K-31 changed (K7).
7. an edit to the G6 row (K1).
8. "G3 stays open for (0.30, 0.1, 60)" re-inserted into U-G3 (K4).
9. record id t1222-5d975e → t1222-5d975f in U-G3 (K3).
10. a backticked path in U-23 pointing to a non-existent file (K3).
11. `KILL_S` disclosure removed (1500 deleted) from U-G3 (K4).
12. `coverage.csv` row C2 result changed to NOT-DETERMINED (K6).
13. a mutated copy of the t1222-5d975e `verdicts.csv` (I5 B result → NOT-DETERMINED) in a scratch tree (K8/K6).
14. label removed from U-23 (K5).
15. the word "promoted" inserted in the register r18 note (K4).
16. an extra register row note for B4K-29 added to U-PE (K2).

The clean edited files must PASS. A control that is not rejected is a failure of this task.

## P6. Existing checkers

Every `sim/lab/d2_report/check_*.py`, `sim/lab/d2_report/*/check_*.py` (other than this task's) and `sim/lab/d1_register/check_register.py` is run unmodified, before and after, in throw-away tree copies (`run_existing_checkers.py`); summary lines only are recorded in `data/lab/d2_report/r25_s10-t1222-1f7457/checkers_before_after.txt`. Any checker that newly fails is explained and disclosed; none is edited.
