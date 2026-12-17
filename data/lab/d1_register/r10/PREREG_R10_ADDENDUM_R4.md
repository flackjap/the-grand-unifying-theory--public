# D1 r10, revision r4: preregistration addendum (frozen before the r4 edits)

Date: 2026-12-17. Author: Claude (research-author role), continuation task t1217-68c357 of t1217-8eaee7. Timing
self-attested: the SHA-256 of this file is written to `PREREG_R10_ADDENDUM_R4.sha256` before any r4 edit. The earlier
preregistration files and their digests are unchanged. This addendum relaxes nothing. r4 changes no register status,
claim cell, Kind tag or verdict word, and no technical-report sentence.

## 1. Question for r4

The final review of t1217-8eaee7 (Codex) found two checker gaps:

- **F1.** An indented level-4 heading (`  #### Additional verdicts`) after W5, followed by a five-column table with a
  different header that repeats the W1 row, passes. `md_heading` ends the r10 section at *any* ATX heading, so R30 and
  R30b never see the duplicate. The r3 report's claim that the heading change "only shrinks the heading set" is false
  for the former `line.startswith('#')` test of `r10_rows`.
- **F2.** A question ("Is that conclusion conditional on the cluster-correspondence premise?") placed before an
  unconditional attribution sentence qualifies it, because the R31, R31a and R31d attribution splitters break only at
  `.` and `;`.

The new task (t1217-68c357) also requires the two article sentences of report §4 items 1 and 2 (article lines 79 and
53) to be corrected, using the step-3c verifier's proposed wording (XP3C W4) or weaker wording, and a grep-based wording
check with a demonstrated positive control.

Success: the reviewer's two counterexamples and the variants in §3 are rejected; the positive controls pass; the
pre-correction article and technical-report wording is flagged by the new wording rule; the checker passes on the
final tree; all earlier r10 controls and the 42 earlier controls behave as before. Failure: any status, verdict-word
or rule-hash change; any weakened check; any accepted negative control; article wording stronger than the verifier's.

## 2. Checker changes (tightening only)

- **Section end versus table end (F1).** The r10 section (R30 `r10_rows`, R30b) ends only at an ATX heading of level
  at most the level of the r10 heading (3). Deeper headings stay inside the section. The table body (`table_body`)
  still ends at any heading or blank line. Any pipe line in the section outside the single r10 table is already a
  stray-pipe failure of R30b, and every `S3C-n`/`Wn` 5-cell row in the extended section is seen by R30.
- **Sentence boundaries (F2).** One splitter is used by R31, R31a, R31b and R31d: a boundary after `.` or `;` followed by
  whitespace, or immediately after `?` or `!`. The affirmative condition must therefore be in the attribution sentence
  itself.
- **R31e, article and report wording (new task).** Fixed regexes for the superseded wording are applied to every
  physical line and every logical block (`md_blocks`) of the technical report and of the article: "on the same
  finite matrix"; "reported as another type"; "attributable to the routine on that one matrix"; "is a `dgeev` value on
  the bit-identical matrix"; "attributable to a `dgeev` split-type error on (this|that) (exact )?(exported )?matrix".
  The corrected article lines must contain "whether the original archived matrix was identical to them is unknown"
  and "would require showing that this pair corresponds to the exact eigenvalue".

## 3. New controls

Negative (exit 1 with the stated text):

1. `f1_nested_heading_dup_w1`: the reviewer's mutation: after W5, a blank line, `  #### Additional verdicts`, a
   five-column table with header `| Item | Entry | Verdict | Line | Note |`, and the existing W1 row. Expect
   `R30: r10 table has more than one row for W1`.
2. `f1_nested_heading_unindented`: the same with an unindented `#### Additional verdicts`. Same expectation.
3. `f2_question_then_attr`: the reviewer's text appended to the technical-report §7.4 line 695 (question first). Expect
   `R31a`.
4. `f2_attr_then_question`: the same with the sentences reversed. Expect `R31a`.
5. `f2_exclaim_then_attr`: question replaced by an exclamation ending in `premise!`. Expect `R31a`.
6. `f2_question_nospace_then_attr`: the question followed by the attribution without a space. Expect `R31a`.
7. `art_old_53`: the corrected article sentence at line 53 replaced by the pre-correction sentence. Expect `R31e`.
8. `art_old_79`: the same for line 79. Expect `R31e`.
9. `tr_old_u_a4`: the corrected technical-report U-A4 clause replaced by its pre-correction text. Expect `R31e`.

Positive (exit 0 with `RESULT: PASS`): the existing `p_attr_wrapped_conditional`, and
`p_nested_heading_prose`: a level-4 heading and a prose line (no pipe, no row) after W5.

## 4. Limitation stated in advance

These are lexical and structural checks of the Markdown source. They do not detect paraphrase.
