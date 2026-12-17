# D1 r10, revision r2: preregistration addendum (frozen before the r2 edits)

Date: 2026-12-17. Author: Claude (research-author role). Timing self-attested: the SHA-256 of this file is written to
`PREREG_R10_ADDENDUM_R2.sha256` before any r2 edit of the checker, the control runner, the README or the report.
`PREREG_R10.md`, `PREREG_R10_ADDENDUM_R1.md` and their digests are unchanged; this addendum adds to them and relaxes
nothing. r2 changes no register or technical-report wording, no status, no claim cell and no verdict word.

## 1. Question for r2

Does the r10 checker accept (a) an additional or replacement register claim row whose Markdown form differs from
`| ID | … |` (review finding F1: a promoted duplicate of B4K-32 written `|B4K-32|…`), or (b) an additional row in the
r10 per-entry table whose item does not match `S3C-n` or `Wn` (review finding F2: `| Extra | B4K-39 | CONFIRMED | none
| duplicate verdict |`)? Both were demonstrated by the r1 cross-provider review (Codex) as unexpected PASSes.

Success: both counterexamples, reproduced verbatim as negative controls, and the variants of section 3 are rejected;
the checker passes on the final tree; all 21 r10 controls and the 42 earlier controls behave as before.
Failure: any status, claim-cell, verdict-word or wording change; any weakened or removed check; any control accepted.

## 2. Checker additions (additive; the existing R29 and R30 loops are kept unchanged)

- **R29a (F1), whitespace-independent claim-table structure.** Cells are found with the existing `split_row` on the
  stripped line, so a leading pipe and the spaces around it are optional.
  1. Exactly one line of the register has the cells `ID | Claim | Kind | Scope | Source | Status | Reviews / PRs`.
  2. The next line is a delimiter row with 7 cells. The table body is every following line up to the first blank
     line or heading (GFM continues a table on any non-blank line, with or without pipes).
  3. Every body line is in canonical form (starts `| `, ends ` |`, no leading whitespace), has exactly 7 cells, and
     its ID (cell 1, stripped of `*`) is in `r9_status_baseline.json`. No ID occurs twice; the body ID set equals the
     baseline set; each Status cell equals the baseline.
  4. Outside the body, no line whose first cell, normalised (whitespace, `*` and backticks stripped, NFKC, Unicode
     dashes mapped to `-`), matches the register ID pattern may have 6 or more cells. (In the r10 tree the only
     such lines are the 297 body rows; the per-entry note tables have 2, 3 or 5 cells.)
- **R30b (F2), exact r10 table.** Within the r10 section (heading to the next heading or end of file):
  1. Exactly one header line with the cells `Item | Entry | Verdict (exact) | Verdict line | r10 note`, followed by a
     5-cell delimiter row.
  2. The body (to the first blank line or heading) consists only of canonical 5-cell lines whose item cell is one of
     the 13 declared items, each exactly once. Any other body line (unknown item, wrong cell count, non-canonical
     form) is a failure.
  3. No other line in the section contains a pipe character outside the header, delimiter and body.

## 3. New negative controls (each must exit 1 with the stated text)

A new in-memory flag `--r10-reg-replace OLD NEW` replaces one exact occurrence of OLD in the register text (OLD must
occur exactly once). The runner builds OLD/NEW from the current register lines.

1. `f1_dup_promoted_nospace` — the reviewer's F1 mutation: the B4K-32 row duplicated directly after itself with status
   `REVIEWED-CROSS-PROVIDER` and no space after the opening pipe. Expect `R29a`.
2. `f1_dup_promoted_indented` — the same duplicate indented by three spaces. Expect `R29a`.
3. `f1_dup_promoted_nopipe` — the same duplicate without leading and trailing pipes. Expect `R29a`.
4. `f1_promoted_new_table` — a separate table with the claim header and the promoted B4K-32 row appended at the end
   of the register. Expect `R29a`.
5. `f1_replace_promoted_nospace` — the B4K-32 row replaced (not duplicated) by its promoted no-space form. Expect
   `R29a`.
6. `f2_extra_row` — the reviewer's F2 mutation: `| Extra | B4K-39 | CONFIRMED | none | duplicate verdict |` inserted
   before W1. Expect `R30b`.
7. `f2_extra_row_nospace` — `|W6|B4K-39|CONFIRMED|none|undeclared|` inserted before W1. Expect `R30b`.
8. `f2_short_row` — a 4-cell row `| W9 | B4K-39 | CONFIRMED | none |` inserted before W1. Expect `R30b`.
9. `f2_dup_w1_nospace` — W1 duplicated with no space after the opening pipe and verdict `CONFIRMED`. Expect `R30b`.
10. `f2_stray_table` — a second 5-cell table with a row `| W1 | B4K-39 | CONFIRMED | x | y |` appended after the
    r10 table. Expect `R30b`.

## 4. Limitation stated in advance

R29a/R30b are structural checks of the Markdown source. They do not render Markdown, and they do not inspect HTML
blocks or tables embedded in other syntax. They close the two demonstrated gaps and the listed variants; they are
not a proof that no rendering of the file can show a different status.
