# D1 r10, revision r3: preregistration addendum (frozen before the r3 edits)

Date: 2026-12-17. Author: Claude (research-author role). Timing self-attested: the SHA-256 of this file is written to
`PREREG_R10_ADDENDUM_R3.sha256` before any r3 edit of the checker, the control runner, the README or the report.
`PREREG_R10.md`, `PREREG_R10_ADDENDUM_R1.md`, `PREREG_R10_ADDENDUM_R2.md` and their digests are unchanged. This
addendum adds to them and relaxes nothing. r3 changes no register or technical-report wording, no status, no claim
cell and no verdict word.

## 1. Question for r3

The r2 cross-provider review (Codex) demonstrated two unexpected PASSes:

- **F1.** The line `#6 | B4K-39 | CONFIRMED | none | extra |`, followed by
  `| Extra | B4K-39 | CONFIRMED | none | duplicate verdict |` and appended directly after W5, is accepted. R30b and
  `table_body` treat any line whose left-stripped form starts with `#` as a heading. `#6` is not a CommonMark ATX
  heading, because the `#` run must be followed by a space, a tab or the end of the line. So the r10 section ended
  early and the following row was never inspected.
- **F2.** The unconditional attribution, soft-wrapped after `(0.90,0.1,60)`, is accepted. R31 and R31a apply the
  scope regex and the attribution regex to each physical line separately.

A third, minor finding (F3) concerns documentation only. The runner and the README say 11 r2 structural controls,
but 12 run, and two of them (`f1_promoted_other_table`, `f2_stray_table_other_header`) are not in addendum R2.

Success: the reviewer's two counterexamples, reproduced verbatim as negative controls, and the variants in section 3
are all rejected. The paired single-line attribution control is rejected. The wrapped positive control passes. The
checker passes on the final tree. All 33 r10 controls of r0–r2 and the 42 earlier controls behave as before.
Failure: any status, claim-cell, verdict-word or wording change; any weakened or removed check; any control
accepted; the final tree failing a new rule.

## 2. Checker changes (tightening only)

- **Markdown heading recognition (F1).** A new predicate `md_heading(line)` holds iff the line matches
  `^ {0,3}#{1,6}(?:[ \t]|$)`, the CommonMark ATX heading opener. It replaces `lstrip().startswith('#')` in three
  places: `table_body` (the R29a and R30b table-body end), the R30b section end, and the R30 `r10_rows` section end
  (previously `line.startswith('#')`). Each replacement only shrinks the set of lines treated as headings. Tables
  and sections can therefore only get longer, and every extra line is inspected by the existing rules. The section
  and table rules are otherwise unchanged.
- **R31d, logical paragraphs (F2).** The technical report is split into logical Markdown blocks.
  - Blockquote markers (`>`, possibly repeated) are stripped.
  - A block ends at a blank line.
  - Each of the following lines is a block of its own and ends the current block: an ATX heading, a line starting
    with `|`, a fence (```` ``` ```` or `~~~`), a thematic break or setext underline, and a line starting with `<`.
  - A list-item marker (`-`, `*`, `+`, `1.` or `1)` followed by whitespace) starts a new block.
  - Every other non-blank line is a continuation and is joined to the current block with a single space.
  - Whitespace runs are collapsed to one space.

  Every R31/R31a/R31b lexical guard is then applied again to each joined block, using the same `value_map_r10.json`
  regexes: forbidden patterns; scope plus attribution requiring `affirm_re`, `attribution_need` and no `deny_re`;
  presupposition clauses requiring `presup_affirm_re` and no `deny_re`. The scope test applies to the whole joined
  block. Failures are reported as `R31d`. The physical-line R31/R31a/R31b loops are kept unchanged.

## 3. New controls

The runner builds them from the current file lines. Each negative control must exit 1 with the stated text.

1. `f1_hash_suffix`: the reviewer's exact two lines appended after W5. Expect
   `R30b: r10 table has an undeclared item 'Extra'`.
2. `f1_hash_only`: only `#6 | B4K-39 | CONFIRMED | none | extra |` appended after W5. Expect `R30b: r10 table line`.
3. `f1_indented_hash_suffix`: `    ## indented four spaces` (a code line, not a heading) followed by the `| Extra |`
   row, appended after W5. Expect `R30b: r10 table has an undeclared item 'Extra'`.
4. `f1_hash_claim_table`: after the B4K-32 register row, `#7 | B4K-32 | x |` followed by the promoted no-space
   B4K-32 duplicate. Expect `R29a: claim-table line`.
5. `f2_attr_single`: the reviewer's single-line attribution appended after the technical-report line beginning
   `- **[DERIVATION]** Premises: B4K-29`. Expect `R31a`.
6. `f2_attr_wrapped`: the same text, wrapped after `(0.90,0.1,60)` (the reviewer's exact mutation). Expect `R31d`.
7. `f2_attr_wrapped_list`: a new list item, after a blank line, wrapped with a two-space continuation indent.
   Expect `R31d`.
8. `f2_attr_wrapped_quote`: a new blockquote, after a blank line, wrapped over two `> ` lines. Expect `R31d`.
9. `f2_forbidden_wrapped`: `n⁻≤1 is the irreducible assumed content` / `of (A4).` appended as a wrapped
   continuation. Expect `R31d`.

Positive control (must exit 0 with `RESULT: PASS`):

10. `p_attr_wrapped_conditional`: as control 6, but ending
    `split-type error only under the cluster-correspondence premise.`

Discrimination evidence: the r3 controls are also run against an unmodified copy of the r2 tree in the scratch
area. The r2 result of each control is reported. It is expected that r2 accepts controls 1, 3, 6, 7, 8 and 9.

## 4. Documentation fix (F3)

The runner docstring, the README and the report state that r2 added 12 structural controls: the 10 in addendum R2,
plus two post-preregistration additions, `f1_promoted_other_table` and `f2_stray_table_other_header`. The frozen
addendum R2 is not edited.

## 5. Limitation stated in advance

These remain lexical and structural checks of the Markdown source. R31d approximates CommonMark paragraph
continuation. It does not implement lazy-continuation subtleties, HTML blocks, link reference definitions or
emphasis that spans lines. A rendering of the file could still express the forbidden meaning in a form the regexes
do not match, for example paraphrase. The checks close the demonstrated gaps and the listed variants. They do not
prove that every rendering is correct.
