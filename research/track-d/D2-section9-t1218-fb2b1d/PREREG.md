# Preregistration — D2 Section 9 standalone draft (task t1218-fb2b1d)

Author: Claude (research-author role). Written 2026-12-18 (about 12:05 UTC), **before the tally script was first run**. Its SHA-256 is recorded in `PREREG.sha256.txt` beside this file. Any later change is listed under "Deviations" in `REPORT.md` with a date. Timing is self-attested.

## 1. Question

What review coverage lies behind the 12-28 package drafts? (i) How many claims-register entries have each status, by family? (ii) Which committed review records exist, with which author provider, reviewer provider, independence label and verdict? (iii) Are the status statements in the technical-report and article headers consistent with (i) and (ii)? From those outputs only, draft technical-report Section 9 as a standalone file.

## 2. Inputs (snapshot SHA-256 values recorded before the first run)

| Path | SHA-256 |
|---|---|
| `publication/2026-12/CLAIMS_REGISTER.md` | `6fc704c79cd4b6de85b94e80841e40461bad432ccb04592bfa1e1a489c69df7f` |
| `publication/2026-12/TECHNICAL_REPORT.md` | `81a2d0cf3c8747f4eb0abd231871c17c667718b834b2f20809d1204ce55da61e` |
| `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md` | `e16d654b87a6990fbffe4775be5929512b41422ca10a8d928074afaa886a5172` |
| `docs/research/OWNER_DECISIONS.md` | `dfe23e56cada45e26e8e1b563d932be95dec384a23613b6d9776e0753b242fde` |
| `sim/lab/d1_register/r10_status_baseline.json` (and the other `r*_status_baseline.json`) | r10: `29ba254f86516a1c15963ee65aa1c3fbd7590be8857c4357f7d6bbd6401ba239` |
| `docs/research/review-records/*/*.json` (all) | Per-file hashes plus one aggregate hash are written by the script. The aggregate is the SHA-256 of the sorted `path  sha256` lines. |

The script also recomputes every hash and writes it to its outputs. If a hash differs from this table, it is reported and nothing is silently re-based.

## 3. Tally definitions (fixed)

**T1. Register entry rows.** These are the rows of the single table whose header line starts with `| ID | Claim | Kind | Scope | Source | Status |`. The table runs from the row after the separator to the first line that does not start with `|`. Cells are split as in `sim/lab/d1_register/check_register.py` `split_row` (a `|` inside `$…$`, inside backticks or escaped as `\|` does not split). The ID is cell 0. The family is the ID prefix before the last `-`. The status is the second-to-last cell. Each status must be one of the seven register statuses listed in `check_register.py` `STATUSES`. A row whose cell count is not 7 is reported, but it is still counted through the second-to-last-cell rule. Outputs: count per (family, status); per-family totals; per-status totals; the number of parsed rows. Reconciliation: the sum of the per-status totals equals the sum of the per-family totals, which equals the parsed row count. Any unknown status is a failure.

**T2. Review records.** Every `*.json` file under `docs/research/review-records/` is listed. A record is parsed if it loads as a JSON object with all of `task_id, revision, task_author_provider, reviewer_provider, independence, verdict, integrated_revision`. Otherwise it is listed as unparseable, with the reason. For each parsed record the script outputs: path, task_id, track, revision, author provider, reviewer provider, independence, verdict, integrated_revision, whether the review text is withheld (`review` is null), whether the review has `claim_dispositions`, and task_title. Tallies: (author→reviewer pair) × verdict; independence × verdict; verdict totals. Reconciliation: the pair × verdict cells sum to the number of parsed records, and parsed plus unparseable equals the number of files. A record whose independence label disagrees with its provider pair (same provider but labelled `cross-provider`, or the reverse) is reported as a finding.

**T3. Status-rule block.** The script computes the SHA-256 of the UTF-8 text between `<!-- D1-R2-STATUS-RULE-BEGIN -->\n` and `<!-- D1-R2-STATUS-RULE-END -->`, as `check_register.py` `RULE_RE` captures it. It compares that hash with `status_rule_sha256` in `sim/lab/d1_register/review_mapping_r2.json` and records the start and end lines of the block.

**T4. Owner decisions.** For each `### OD-NNN` heading in `docs/research/OWNER_DECISIONS.md`, the decision is `resolved` if the heading's block contains the token `resolved` in a line that starts with `- Opened`. Otherwise it is `open`. The script also reports which task-cited IDs (OD-006, OD-007, OD-010, OD-012) are absent from the file. This is a mechanical reading of the file, not an interpretation of any decision.

**T5. Header-consistency check.**
- *Header statement units:* each line starting with `> ` before the first `## ` heading of `TECHNICAL_REPORT.md`, and the line of `POPULAR_SCIENCE_ARTICLE.md` that starts with `*Editorial:* PROVISIONAL DRAFT`. A line is split into units: each `**…**` bold segment is one unit, and the remaining non-bold text of the line is one unit if it is non-empty.
- *Unit task label:* the first match of `D[123] r\d+` in the unit. If there is none, the label of the previous unit on the same line is used.
- *Related records:* parsed records whose `task_title` contains the label as a token (regex `\bD2 r3(?!\d)`). Records with an empty title cannot be related. This is a known limitation, reported as UNCHECKABLE.
- Claim patterns and their checks. Each matching pattern gives one row, with locator `file:line:unit`.
  - **K0** `not peer-reviewed` (case-insensitive): CONSISTENT iff every parsed record has `schema` `gutlab-review-record/1` (lab-internal model review records). Otherwise MISMATCH.
  - **K1** the token `UNREVIEWED`: CONSISTENT if related records exist and none has `verdict: accept` with `integrated_revision: true`. MISMATCH if such a record exists. UNCHECKABLE if there are no related records. Premise: the drafts' own rule (technical report §3 editorial) that a section "is UNREVIEWED as a whole until a review record of task D2 accepts it".
  - **K2a** `after a same-provider review` or `after same-provider reviews`: CONSISTENT iff a related same-provider record exists. Otherwise MISMATCH if related records exist, UNCHECKABLE if none do.
  - **K2b** `same-provider review only`, `at most a same-provider review` or `at most same-provider review`: CONSISTENT iff no related record is cross-provider and at least one is same-provider. MISMATCH if a related cross-provider accepting record exists. UNCHECKABLE if there are no related records. If related records exist but none is same-provider (a review is still pending), the outcome is CONSISTENT-PENDING, which counts as consistent.
  - **K3** `after a cross-provider review` or `after the second cross-provider review`: CONSISTENT iff a related cross-provider record exists. Otherwise MISMATCH if related records exist, UNCHECKABLE if none do.
  - **K4** `no status change`: take the first `D1 r(\d+)` in the unit, N. The baseline is `sim/lab/d1_register/r{M}_status_baseline.json` with the largest M < N. CONSISTENT iff every baseline ID is in the register with the same status. INDETERMINATE if any differs, because the difference cannot be attributed to a specific revision. UNCHECKABLE if no D1 label or no baseline exists.
  - **K5** (article) `cite only REVIEWED-CROSS-PROVIDER entries`: every register ID tagged `[reg: ID…]` inside `<!-- HEADLINE-BEGIN -->…<!-- HEADLINE-END -->` and inside the `## Conclusions` section (up to the next `## `) must have status `REVIEWED-CROSS-PROVIDER`. CONSISTENT, or MISMATCH with the offending IDs.
- Every MISMATCH is a finding for a later correction task. No draft file is edited.

## 4. Section structure (fixed)

`SECTION9_DRAFT.md` has a splice header (an editorial block; not statement units) and then:
9.1 Contributors and roles · 9.2 Review pipeline and independence levels · 9.3 Status rule (location and hash quoted, not reinterpreted) · 9.4 Register coverage by family and status (table from T1) · 9.5 Committed review records by provider pair and verdict (table from T2) · 9.6 Known provenance gaps and open owner decisions (by ID) · 9.7 Header-consistency findings (table from T5) · 9.8 Operational failures, kept separate from scientific findings · 9.9 N3 scope of this section.

**Statement-unit format.** Each statement is one bullet `- **[LABEL]** …` or one table row whose first cell is `**[LABEL]**`. LABEL is one of the seven kinds. Every unit carries at least one citation `[src: …]` naming register entries, review-record paths, tally rows (`tally: <csv>#<key>`) or repository paths.

**Number binding.** Every tally number in a prose bullet is written as `[[key=value]]`, where `key` is a row key of a tally CSV. Outside backticks, `[[…]]`, `[src: …]` and identifier tokens (`OD-NNN`, `N3`, `D1 r12`-style task labels, `rN`, `§x.y`, register IDs, task ids `tMMDD-xxxxxx`, `X0`–`X5`), a statement line may contain no digit. Table cells are compared directly with the tally.

**Tags.** `[fam: PREFIX; all: STATUS]` asserts that every entry of the family has STATUS. `[fam: PREFIX; max: STATUS]` asserts that the highest status present in the family is STATUS, with the order UNREVIEWED · CONTESTED < UNREVIEWED < REVIEWED-SAME-PROVIDER(…) < REVIEWED-CROSS-PROVIDER(…) and RETRACTED outside the order. `[rec: path; author=…; reviewer=…; independence=…; verdict=…]` asserts a record's fields.

## 5. Checker rules (`check_section9.py`; fixed)

- S1: each bullet and each body table row of §9.1–§9.9 has exactly one `**[LABEL]**`, and LABEL is in the allowed set.
- S2: each statement unit has at least one `[src: …]`.
- S3: every `[[key=value]]` matches the tally value. A bare digit outside the allowed contexts fails.
- S4: the §9.4 table equals T1 cell by cell (family rows plus a totals row). The §9.5 table equals T2 pair × verdict.
- S5: `fam` tags agree with T1. No `fam` tag and no §9.4 cell claims a status above the register's.
- S6: `rec` tags agree with T2.
- S7: `peer review` / `peer-review(ed)` appears only in the exact negations `not peer review`, `not peer-reviewed`, `never called peer review`.
- S8: a line that names an OD that T4 reads as open must contain the word `open`. It may not contain `resolved`, `decided`, `approved` or `answered`, except inside `unresolved`, `not resolved` or `not decided`.
- S9: a line that mentions `daily report` must contain `counts toward no status` and no `REVIEWED-` token.
- S10: the header fields `register_sha256`, `status_rule_sha256` and `review_records_aggregate_sha256` equal the tally values.
- S11: the §9.7 rows equal T5 (locator, check, verdict), and every MISMATCH in T5 appears.
- S12: the §9.1–§9.9 headings are all present.

## 6. Negative controls (fixed; each is a mutated copy of the draft, and each must make the checker exit non-zero)

NC01 a §9.4 count changed by one · NC02 a family tag `all: UNREVIEWED` promoted to `all: REVIEWED-CROSS-PROVIDER` · NC03 the providers in a `rec` tag swapped · NC04 a classification label removed · NC05 `peer-reviewed` inserted as a positive claim · NC06 an open OD described as resolved · NC07 a daily-report-only review counted toward a status · NC08 the register hash altered · NC09 a bare number inserted in prose · NC10 a header-consistency verdict flipped MISMATCH→CONSISTENT (or the reverse if T5 has no MISMATCH) · NC11 an invalid label `**[FACT]**` · NC12 two labels on one line · NC13 a §9.5 pair × verdict count changed · NC14 the status-rule hash altered · NC15 a citation removed from a bullet · NC16 a `[[key=value]]` value changed.

## 7. Success and failure (this task)

Success: T1–T5 reconcile. Two runs are byte-identical. The checker passes on the draft. All 16 controls are rejected. `make verify` passes. Failure: any of these does not hold. Each such failure is reported as unmet and not repaired by changing a rule.

## 8. What this does not do

It makes no physics claim and edits no register, report or article text. It does not resolve or recommend any owner decision. It gives no reading of withheld review text. Benchmark-track content is outside this section.
