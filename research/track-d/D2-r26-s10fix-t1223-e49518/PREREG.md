# PREREG — D2 r26 + D1 r19: correction-only closure of audit t1223-96f0ef findings F1–F6

- Task: `t1223-e49518` (Track D). Author: Claude (research-author role). Date: 2026-12-23.
- Sealed by `PREREG.sha256.txt` (SHA-256 of this file) **before the first edit** to `publication/2026-12/TECHNICAL_REPORT.md` or `publication/2026-12/CLAIMS_REGISTER.md`. Timing is self-attested (no Git commit, no independent timestamp).
- No solver, certifier, bracket or re-execution is run. No other report section, no other record, no frozen file and not the popular article is edited.

## 1. Question

For each of F1 (line 982), F2 (991), F3 (1003), F4 (1004), F5 (1022), F6 (1038) of `publication/2026-12/TECHNICAL_REPORT.md` at the audit's pinned hash, does an independent re-check of the cited primary records confirm the defect? If so, what is the minimal faithful wording that removes it without changing any register Status, Kind, Reviews or label cell or any claim scope?

## 2. Base hashes (recorded at task start; `shasum -a 256`)

| File | SHA-256 |
|---|---|
| `publication/2026-12/TECHNICAL_REPORT.md` | `2ae9776b175d888a8aad0279d9250eee42a881a6885601b9606dea6f11abd6a2` |
| `publication/2026-12/CLAIMS_REGISTER.md` | `0a78c128459d6f3e08d380a4897856be2de072deece8f982ba1a7c3c82592beb` |
| `research/track-d/D2-s10-xverify-t1223-96f0ef/VERIFICATION.md` | `1e95e9766af7dabdd3688081e2dfb0eede7dc6ae76649775afd348f92e6d3923` |
| `data/lab/d2_s10_xverify_t1223-96f0ef/verdicts.csv` | `e6c6a97f0e4487ca88f3b277a6d692c3d615e138078d55326ac9661fd2426b34` |

The report and register hashes equal the audit's pinned hashes (VERIFICATION.md §2). The exact base text of the seven editable lines (report 982, 991, 1003, 1004, 1022, 1038; register 42) is stored in `data/lab/d2_report/r26_s10fix-t1223-e49518/base_lines.json`, written before this file was sealed.

## 3. Disposition categories (per finding)

- `APPLIED` — the defect is confirmed by the primary records and the audit's proposed correction is applied in substance.
- `APPLIED-MODIFIED` — the defect is confirmed, but the applied wording differs from the audit's proposal (stated premises say why: completeness of a caveat, accuracy of a path or driver, consistency with the line's existing style).
- `CONTESTED` — a specific primary record contradicts the finding; the line is left unchanged and the reason is given.

The audit's `verdicts.csv` and `VERIFICATION.md` are read-only inputs; their proposals are suggestions.

## 4. Edit envelope (exhaustive)

1. `TECHNICAL_REPORT.md`: only lines 982, 991, 1003, 1004, 1022, 1038 may change; the line count stays the same. On line 1003, besides the F3 fix, the undated absence phrase "no review record of t1221-6e3d9b or t1221-2888a9 is in this snapshot" may be dated (objective (3): every snapshot-absence phrase in the six lines is dated); nothing else on that line changes.
2. `CLAIMS_REGISTER.md`: (a) one new block "## D1 r19 revision note …" inserted immediately before the line starting `## D1 r18 revision note`, ending with one blank line; (b) on the r17 line starting `**What r17 records.**`, one bracketed dated erratum pointer inserted immediately after the phrase `its review record is absent from this snapshot`; the original r17 text stays intact. Nothing else changes.

## 5. Checker specification (`sim/lab/d2_report/r26_s10fix-t1223-e49518/check_r26.py`)

Inputs: the candidate report and register (default: the workspace files), `base_lines.json`, and the base hashes of §2. Rules:

- **E1 (report envelope):** the candidate report has the base line count; substituting the stored base text into lines 982, 991, 1003, 1004, 1022, 1038 reproduces the base SHA-256 exactly.
- **E2 (register envelope):** the candidate register has exactly one `## D1 r19 revision note` header, placed directly before `## D1 r18 revision note`; removing the r19 block and removing the bracketed erratum from the r17 line reproduces the base SHA-256 exactly.
- **E3 (erratum form):** the r17 line contains the original phrase `its review record is absent from this snapshot` immediately followed by ` [erratum 2026-12-23, D1 r19:` … `]`.
- **S1 (register cells):** every table row of the candidate register is byte-identical to a base table row in the same order; for the claim table (header `| ID | Claim | Kind | Scope | Source | Status | Reviews / PRs |`) the ID → (Claim, Kind, Scope, Source, Status, Reviews / PRs) map is identical. Output: `status_diff.txt` (count of changed cells must be 0).
- **P (required phrases, per line):**
  - F1/982: `10 stage-2b solves`, `20 checkpoint rows`; forbidden `12 stage-2b solves`.
  - F2/991: `§10.2`, `2026-12-13`, `§10.4 row G6`, `t1220-930aba`; forbidden: the line ending in `were not re-run. [reg:` (unscoped).
  - F3/1003: `6e-R1`, `ACCEPTED-AS-LIMITATION`, `owner disposition requested`, `recorded, not cured`, `OPEN`; forbidden `(accepted as a limitation)`, and any of `resolved`, `cured by`, `owner accepted` within the 6e-R1 clause.
  - F4/1004: `sim/lab/d2_section6/README.md` (steps 0–5), `sim/lab/e2_xverify_t1222-755f26/`, `2026-12-22`, `docs/research/review-records/t1222-755f26/`, `provenance only`; forbidden `replay of \`sim/lab/e2_xverify_t1222-755f26/README.md\` (steps 0–5)`.
  - F5/1022: `not committed`, `not compared directly`, `one export`, `expected`; forbidden `differ only through the wall-time lines`.
  - F6/1038: `2026-12-22`, `docs/research/review-records/t1222-755f26/`, `provenance only`; forbidden `no review record in this snapshot`.
  - r19 note: `D1 r19`, `2026-12-23`, `t1223-e49518`, the quoted r17 phrase, `UNREVIEWED`, `no status`.
- **A (absence phrases):** inside the §10 block (`<!-- D2-SECTION-10-BEGIN -->` … `<!-- D2-SECTION-10-END -->`) no line that mentions `t1222-755f26` contains `this snapshot`. The six edited lines contain no `this snapshot` at all.
- **R (reviewedness):** the register tags `[reg: …; KIND; STATUS]` on the six lines are byte-identical to the base tags; no edited line contains `REVIEWED-CROSS-PROVIDER` or `REVIEWED-SAME-PROVIDER` unless the base line did, in the same tags.
- **X (cited files exist):** every backticked repository path on the six edited lines and in the r19 note exists in the workspace (globs and `<…>` placeholders are skipped; a trailing `/` means a directory).
- Output is deterministic (sorted, no timestamps); exit 0 iff no rule fails.

## 6. Negative controls (`run_controls_r26.py`)

At least 8 seeded mutants of the corrected files, written to `$LAB_SCRATCH`, each must make the checker exit non-zero (control rejected): C01 revert F1 count to 12; C02 drop `owner disposition requested`; C03 reintroduce `no review record in this snapshot` on line 1038; C04 change E2S-01's Status cell; C05 edit an unlisted report line (983); C06 restore the wrong README path on 1004; C07 delete the r19 header; C08 alter the original r17 text; C09 cite a nonexistent file on 1004; C10 state the 6e-R1 owner question resolved; C11 drop the §10.4 G6 pointer on 991; C12 revert F5 to `differ only through the wall-time lines`; C13 change a Kind cell. Seed `20261223` fixes the order. A control passes only if the checker rejects it. Two full checker runs must be byte-identical (`run_compare.log`).

## 7. Existing checkers

The committed checkers covering §10 and the register (`sim/lab/d1_register/check_register.py`, `sim/lab/d2_report/check_section10.py`, the r22/r24/r25 checkers, and the rest of the set run by `sim/lab/d2_report/r25_s10-t1222-1f7457/run_existing_checkers.py`) are run unmodified on throw-away tree copies before and after the edit. Many already fail on the base from stale hashes (r25 `checkers_before_after.txt`). Any change in a failure count is reported verbatim and diagnosed as stale-hash versus semantic. No checker is edited.

## 8. Deviations

Any deviation from this file after sealing is disclosed in `REPORT.md` §Deviations.
