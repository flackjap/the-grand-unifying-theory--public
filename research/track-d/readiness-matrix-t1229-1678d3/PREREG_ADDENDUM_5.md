# PREREG addendum 5 (t1229-1678d3), 2026-12-29 — POST-COLLECTION (revision 3)

**Disclosed as post-collection.** This addendum was written after the revision-2 outputs and the revision-2 cross-provider review (findings F1–F3) had been read. Its outputs are **not** pre-registered results. Pre-seal inspection for this addendum covered four things: the per-section counts of `section` in `data/lab/d3_article_xverify_t1217-d9fe6b/sentences.csv` and `verdicts.csv` (sections 1, 2 and 10 have 12/0, 12/0 and 5/0 sentences/verdicts, and every other section has at least one verdict); lines 85–86 of `data/lab/d2_foundation_xverify-t1224-7274e3/units.csv`; lines 378–379 of `publication/2026-12/TECHNICAL_REPORT.md`; and the JSON fields of `docs/research/review-records/t1227-31ebee/r0-claude-inv727.json`. No script had been changed under these rules before sealing.

Scope (N3): bookkeeping only. Nothing here clears anything for release, changes a review status or resolves an owner decision. **No readiness-class rule changes.** D1–D3 change one display column (`section_xp_read`), add one disclosed annotation file (`content_checks.csv`), add one blockers column (`content_check`), and add fail-visible validation. The governing class stays the Addendum-4 class.

## D1 (F1): tagged-only reads are attributed by the historical audited-sentence inventory

- The `t1217-d9fe6b` read (`TAGGED-ONLY`) is attributed to an article row only if `data/lab/d3_article_xverify_t1217-d9fe6b/verdicts.csv` has at least one row whose `section` matches that row. The match is exact: either the historical `section` equals the current heading with the leading `## ` removed, or the historical section `Title block` is matched to `ART:preamble`. A historical section that matches no current row is a structural error (exit 3). Rows with zero audited sentences get no `t1217-d9fe6b` attribution.
- `t1223-e46c1c` (`FULL-BODY`) stays attributed to every article row, as in Addendum 4, because its scope covers tagged and untagged body sentences.
- The rubric is unchanged. Under Addendum 4 C1 a `TAGGED-ONLY` read already had no effect on class, so D1 cannot change any class. The `section_reads.csv` file gains a column `rows_attributed`. The supporting `sentences.csv` and `verdicts.csv` are added to the hashed inputs.
- The revision-1 reproduction column `class_a3_rev1` still uses the revision-1 read set, so that it keeps reproducing the submitted revision-1 matrix.

## D2 (F2): disclosed content comparison for the two unresolved foundation MISSING-PREMISE units

- The mechanical persistence result (`UNRESOLVED-PERSISTENCE`, which is a file-hash change with no text or unit hash recorded) is **kept unchanged** in `items.csv` and `blockers.csv`, together with `confirmed_live = no`.
- A separate file, `content_checks.csv`, tests exact substrings on the current recorded line (`report_line`) of `TECHNICAL_REPORT.md`. The tokens below are fixed here and are taken from the omissions that the units.csv rationale names:

| item | source line | omission named by the rationale | tokens (all must be exact substrings of TR line `report_line`) |
|---|---|---|---|
| N4-U084 | `units.csv:85` | B6c `max_iter=5000` cap hit in all 140 solves, none converged; tested stopping tolerances 1e-11 and 1e-13 | `max_iter=5000`; `all 140 solves`; `1e-11`; `1e-13` |
| N4-U085 | `units.csv:86` | ladder level X1 (S1 existence under the radial ansatz); no static two-body solution | `X1 existence`; `radial ansatz`; `no static two-body solution exists` |

- Result values: `ALL-NAMED-TOKENS-PRESENT` or `TOKENS-MISSING:<list>`. The result is an annotation. It does **not** change persistence, `confirmed_live`, any class or any blocker count. A token match shows that the named premise text is present on the recorded line. It is not a fidelity verdict on the new wording, and no cross-provider verdict covers that wording.
- The remaining dependency is reported separately. N4-U084 carries `od_dependencies = OD-007 (B6D-09 stays UNREVIEWED while t1210-ec4131 review text is withheld)` (units.csv:85). This is a review-status dependency of B6D-09, not evidence that the numerical premise is missing. The blockers column `content_check` quotes the result and, for U084, this dependency.

## D3 (F3): excluded sources are derived from their final records, and fail visibly

- Every excluded task in `A4_EXCLUDED` gets a pre-stated premise, which is validated against its highest-revision record:
  - `t1227-31ebee`: the premise is `independence == "same-provider"`.
  - `t1228-9fb17b`: the premise is `verdict == "accept"` and `independence == "cross-provider"` (an accepted correction record, listed in `corrections.csv`).
- If a premise fails, the run stops with a structural error (exit 3). `verdict_sources.csv` gives the record path and the 1-based line of the `"independence"` key as the locator. Every record of each excluded task is added to the hashed inputs.

## D4: added controls (all on scratch copies)

- **NC11 (D1):** delete every `t1217-d9fe6b` verdict row of section `3. What a self-sustaining lump needs` in a copy. Detected if `ART:29:3` loses its `t1217-d9fe6b` attribution, and if at baseline `ART:11:1`, `ART:21:2` and `ART:123:10` have no `t1217-d9fe6b` attribution while `ART:29:3` has one.
- **NC12 (D2):** replace `max_iter=5000` with `max_iter=CONTROL` on TR line 378 in a copy. Detected if the N4-U084 content check becomes `TOKENS-MISSING` and the baseline is `ALL-NAMED-TOKENS-PRESENT`.
- **NC13 (D3):** set `"independence"` to `"cross-provider"` in the copied `t1227-31ebee` record. Detected if the primary run exits 3 with a `STRUCTURAL` message that names `t1227-31ebee`.

## D5: independent tally

`tally.py`, which shares no code with `matrix.py`, independently recomputes the D1 attribution set and the D2 token results and compares them with `section_reads.csv` and `content_checks.csv`. Any disagreement is counted and reported.
