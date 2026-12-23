# D1 claims-register numeric check

`check_register.py` reads the table in `publication/2026-12/CLAIMS_REGISTER.md` and extracts every numeric token from the **Claim** and **Scope** columns. It then checks each token against the source assigned to it in `value_map.json`:

- `data`: the number recomputed from a committed data file (CSV row/column, aggregate over rows, regex on a log line, or an arithmetic expression of those) must equal the displayed number to within half a unit in its last displayed digit;
- `upper` / `lower`: displayed bounds must hold **exactly** for the data value (no rounding slack, since r1). With `"strict": true` the comparison is strict, used where the claim says "<" or "below";
- `quote`: thresholds, parameters and quoted historical or artifact numbers must occur verbatim on the cited lines of the cited file. These are not data outputs;
- `const`: mathematical constants (e.g. $2^4=16$), each with a stated reason.

It also enforces:
- every token is mapped, and the specs account for every **occurrence** of a token (multiplicity; a spec covers one occurrence or `count` occurrences). No spec may be stale;
- every file used by an entry's specs is named in that entry's Source cell;
- every `path:line` locator in a Source cell exists and lies within the file;
- a list of qualitative **assertions** holds in the data. Examples: $E/Q<1$ and $dQ/d\omega<0$ on every valid B2 row; strict monotonicity of the B2 low-end deviation; all 133 B6c two-body solves capped; identical SHA-256 of the three B6c guard outputs; the B6c grid set with $L_\rho\ge64$, $L_z=80$;
- the **coverage table**: every ID it names exists, IDs in its open-question column are `OPEN_QUESTION`, IDs in its withdrawn column are `RETRACTED`, and every `OPEN_QUESTION` / `RETRACTED` entry of a family appears there;
- the kind and status **vocabulary**, and a non-empty scope sentence on `RETRACTED` rows;
- **references**: for each key in `publication/2026-12/REFERENCES.md`, the "Cited by" list equals the set of entries whose Source cell names the key.

The SHA-256 of every file read is logged, together with counts of entries by kind and by status.

Usage (from the repository root, Python ≥ 3.9, standard library only):

```sh
python3 -I sim/lab/d1_register/check_register.py --log data/lab/d1_register/check_pass.log
# negative controls (each must exit 1)
python3 -I sim/lab/d1_register/check_register.py --corrupt B1-05:0.00517 --log data/lab/d1_register/check_negcontrol_corrupt.log
python3 -I sim/lab/d1_register/check_register.py --corrupt B6C-03:+2.504 --log data/lab/d1_register/check_negcontrol_corrupt2.log
python3 -I sim/lab/d1_register/check_register.py --inject B2-02 --log data/lab/d1_register/check_negcontrol_inject.log
python3 -I sim/lab/d1_register/check_register.py --replace C1A-03 '5\times10^{-12}' '4.9\times10^{-12}' --log data/lab/d1_register/check_negcontrol_bound.log
python3 -I sim/lab/d1_register/check_register.py --replace C1A-09 '3.3e-12' '3.2e-12' --log data/lab/d1_register/check_negcontrol_bound2.log
python3 -I sim/lab/d1_register/check_register.py --retag B2-42 NUMERICAL_OBSERVATION --log data/lab/d1_register/check_negcontrol_retag.log
```

- `--corrupt ENTRY:TOKEN` changes the last digit of TOKEN in the register text **and** renames the matching spec, so only the data comparison can catch it.
- `--inject ENTRY` appends an unmapped number.
- `--replace ENTRY OLD NEW` replaces raw claim text and renames the spec token. With a bound tightened below its data value it tests the exact bound semantics; this is the reviewer's counterexample to r0, 4.9e-12 against data 4.937e-12.
- `--retag ENTRY KIND` changes an entry's kind in memory and tests the coverage-table check.

The register and the value map are never modified on disk.

Limits: the check verifies numbers, the listed assertions, the coverage table, the vocabulary and the reference cross-links. It does **not** verify:
- the prose meaning of a claim, or the correctness of a derivation;
- that a result absent from both the register and the coverage table exists in an artifact;
- which occurrence of a repeated token a spec refers to. The specs for a token are checked independently, and only their total count is matched;
- numbers in the seeding note, the coverage table or the provenance notes. Only the 7-column entry table is parsed for numbers.

## r2 (D1 r2, 2026-12-07): review-status mapping

r2 adds three inputs and three checks. Value specs for the new B4S entries are in `value_map_r2.json` (same semantics; merged with `value_map.json`). `load_csv` can also read a CSV block embedded in a text file (`"lines": [first, last]`), and `csv_agg` adds an `argmin` aggregate.

Inputs:
- `review_mapping_r2.json`. It holds the SHA-256 of the register's status-rule block, and per artifact: the ID prefix, task, cited-revision source (header label, or none), accepting record, merge-line location and the unchanged-since-review checks. Per entry it holds the mapped dispositions as `[index, value, verbatim quote of the statement]`, the coverage (`full`, `partial`, `partial: notes-only`, `partial: finding`, `partial: finding-only`), the justification, and the carried caveat where a disposition is `supported_with_caveats`.
- `r1_status_baseline.json`. It holds the kind and status of each of the 155 r1 entries, generated once from the unmodified r1 register (SHA-256 in the file) before any r2 change.
- The committed records under `docs/research/review-records/`. They are read only.

Checks:
- **R10.** The text between `<!-- D1-R2-STATUS-RULE-BEGIN -->` and `<!-- D1-R2-STATUS-RULE-END -->` must hash to the recorded value.
- **R11.** Per artifact the checker:
  - finds the cited revision: the header label, or, where there is none, the unique record with `integrated_revision: true`;
  - requires an accepting record (same task, `verdict: accept`, integrated, matching revision);
  - cross-checks its PR number and commit prefix against the daily-report merge line, which is used as an identity check only;
  - runs the unchanged-since-review checks: SHA lists, hash blocks, record-quoted hashes and the hash of a prefix of the pre-registration file.

  Per entry it then:
  - validates every quote, disposition value and adjudication quote against the record;
  - derives the status from rules (a)–(h);
  - fails if the register's status differs (`EXCEEDS` if higher);
  - requires one row per mapping entry in the register's "Per-entry notes, r2: review mapping" table, with the record path, revision, commit prefix, `[i] value` plus quote, the coverage word and the carried caveat.
- **R12.** No r1 entry may be deleted, no kind may change, and no `RETRACTED` entry may change status.

The output adds a per-record disposition → entries summary, the before/after status counts per artifact (quoted in the register) and the list of status changes.

Usage:

```sh
python3 -I sim/lab/d1_register/check_register.py --brief --log data/lab/d1_register/check_pass_r2.log
# r2 negative controls (each must exit 1)
python3 -I sim/lab/d1_register/check_register.py --brief --drop-record t1130-15b529 --log data/lab/d1_register/check_r2_negcontrol_norecord.log
python3 -I sim/lab/d1_register/check_register.py --brief --cited-revision B2 2 --log data/lab/d1_register/check_r2_negcontrol_revision.log
python3 -I sim/lab/d1_register/check_register.py --brief --promote J1R-12 REVIEWED-CROSS-PROVIDER --log data/lab/d1_register/check_r2_negcontrol_unsupported.log
python3 -I sim/lab/d1_register/check_register.py --brief --promote B2-19 REVIEWED-CROSS-PROVIDER --log data/lab/d1_register/check_r2_negcontrol_finding.log
python3 -I sim/lab/d1_register/check_register.py --brief --promote B1-01 REVIEWED-CROSS-PROVIDER --log data/lab/d1_register/check_r2_negcontrol_withheld.log
python3 -I sim/lab/d1_register/check_register.py --brief --promote B2-41 REVIEWED-CROSS-PROVIDER --log data/lab/d1_register/check_r2_negcontrol_retracted.log
python3 -I sim/lab/d1_register/check_register.py --brief --tamper-rule --log data/lab/d1_register/check_r2_negcontrol_tamper.log
python3 -I sim/lab/d1_register/check_register.py --brief --drop-caveat B2-16 --log data/lab/d1_register/check_r2_negcontrol_dropcaveat.log
python3 -I sim/lab/d1_register/check_register.py --brief --replace B4S-04 '2.76e3' '2.76e4' --log data/lab/d1_register/check_r2_negcontrol_b4s_margin.log
```

Each control does the following:
- **norecord**, task control (i): a promotion with no supporting record. The B6c records are ignored, so the ten promoted B6C entries have no accepting record.
- **revision**, task control (ii): a promotion against a record whose revision differs from the cited one. B2's cited revision is forced to r2, while the accepting record is r3.
- **unsupported**, task control (iii): J1R-12 is mapped to an `unsupported` disposition, but its status is set to REVIEWED.
- **finding**: the promotion of a `partial: finding` entry.
- **withheld**: the promotion of an entry whose accepting record has withheld text (rule e).
- **retracted**: the promotion of a `RETRACTED` entry (rules f and R12).
- **tamper**: a one-word change to the status-rule block (R10).
- **dropcaveat**: a `supported_with_caveats` caveat is dropped from the register mapping row (rule c).
- **b4s_margin**: the B4s margin is changed to the "four orders of magnitude" that the report claims, and the data comparison rejects it.

`--promote` and `--drop-caveat` change the register text in memory only. `--drop-record` and `--cited-revision` change only what the checker reads. Nothing is modified on disk.

The r1 controls listed above still exit 1 on the r2 register. Their r1 logs are kept and were not regenerated. The r2 re-run was done in scratch and is not committed. `--brief` suppresses the per-token "ok" lines, so that each log stays under 40 KB.

### r2 revision (2026-12-07, after the cross-provider review of r2)

Changes, by review finding:
- D1-R2-01: J1R-04 and J1R-06 are `partial: notes-only` in `review_mapping_r2.json` and `UNREVIEWED` in the register. 31 r1 entries change status.
- D1-R2-02: every entry of an artifact without a revision label (B1, B6c, J1R) must have exactly one row in the register table "Per-entry notes, r2: artifacts without a revision label", naming the unique integrated record. Its mapping-table rows must say "artifact unlabelled". New control `--drop-unlabelled`.
- D1-R2-04: C1A-24 is amended in its row and is now also mapped to disposition `[1]` of the C1a r2 record.
- D1-R2-05: new locator `csv_pair_ratio` checks the B4S-17 ratio range 1.84 to 1.87 against `data/lab/b4s/spectrum_summary.csv`. `SHA256SUMS.txt` in `data/lab/d1_register/` now lists the current files of both r1 and r2, and the separate `SHA256SUMS_r2.txt` is dropped. The r1 register digest (`1bed6dc1…`) stays recorded in `r1_status_baseline.json`.
- D1-R2-06: disposition indices must be non-negative integers, and a `RETRACTED` entry may not carry disposition mappings. New control `--inject-map`. Entries B4S-36 … B4S-41 are added with value specs and four assertions.
- The checker also fails if the counts table quoted in the register header, or the stated number of status changes, differs from its output.

```bash
python3 -I sim/lab/d1_register/check_register.py --brief --drop-unlabelled J1R-04 --log data/lab/d1_register/check_r2_negcontrol_unlabelled.log
# run in scratch only (logs not committed, to keep the file count within the task limit):
python3 -I sim/lab/d1_register/check_register.py --brief --inject-map B4S-33 0     # RETRACTED entry mapped: exit 1
python3 -I sim/lab/d1_register/check_register.py --brief --inject-map J1R-08 -1    # negative disposition index: exit 1
```

The pass log and the nine r2 control logs were regenerated, because the register they read has changed. The r1 logs were not regenerated.

r2 limits:
- **Coverage is the author's judgement.** The checker verifies that quotes, values and indices exist in the records and that statuses follow from the declared coverage. It does not verify that a disposition statement really covers a claim. The reviewer should read the justifications.
- **Timing.** The status-rule hash shows that the rule has not changed since the hash was recorded. Without Git history it cannot prove that the rule was written before the statuses changed. The ordering is stated in the register and was kept in this session.
- **Unchanged since review** is checked only where hashes exist: C1a data, the B6 audited sources, and the B6c raw files plus the PLAN prefix. For B2, J1R and B4s it is reported as unverified.

Repository checks run for r2 on 2026-12-07. Summary lines only; full outputs stayed in scratch and are not committed, and the r1 `make_*.log` files were not regenerated:
- `make verify`: exit 0; `SUMMARY: 30 passed, 0 failed`.
- `make stage0-verify`: exit 0. Both verification passes (plain and `-O`) report `VERIFIED OK`, and both corruption self-tests report `NEGATIVE CONTROL PASS`. The output is not reproduced because it names a closed benchmark.
- `make replay-check`: exit 0; `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`. Its `--self-test-fail` sub-step exits 1 on single-field corruption, as required.

Re-run for the r2 revision on 2026-12-07, with the same summary lines: `make verify` exit 0, `SUMMARY: 30 passed, 0 failed`; `make replay-check` exit 0, `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`, `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed`, `--self-test-fail` exits 1 as required; `make stage0-verify` exit 0, `VERIFIED OK` at both optimization levels and both corruption self-tests `NEGATIVE CONTROL PASS`. The compiled binaries were removed afterwards.

## r3 (D1 r3, 2026-12-10): B4K and B6D entries

- New inputs:
  - `value_map_r3.json`: specs for B4K-01 … B4K-21 and B6D-01 … B6D-12. Its data and bound specs read `data/lab/b4k/audit/dual_tolerance.csv`, `data/lab/b4k/step3b/results.csv` and `data/lab/b6d/stage2/verdict.csv`. Every other number is a verbatim quote spec on the cited report line.
  - `review_mapping_r3.json`: seven B4k/B6d artifacts with explicit `ids`, two other records and twelve full mappings.
- Checker extension. Nothing is relaxed. The checker now:
  - loads both files;
  - fails if the r3 mapping records a different status-rule hash, or redefines any r2 artifact, record or entry;
  - recognises the B4K- and B6D- families in the coverage table;
  - uses `ids` in `family_of`;
  - treats an artifact marked `record_pending` as having no valid record, so its entries keep their base status;
  - reads "Per-entry notes, r3: review mapping" alongside the r2 table.
- Pass: `python3 -I sim/lab/d1_register/check_register.py --log data/lab/d1_register/check_pass_r3.log` exits 0.
- New negative controls. Each exits 1, and the logs are in `data/lab/d1_register/`:
  - `--brief --corrupt B4K-13:4.270e-8` → `check_r3_negcontrol_b4k_corrupt.log`. Corrupts a B4K data number; caught by R3.
  - `--brief --replace B6D-04 'against 1.9%' 'against 1.8%'` → `check_r3_negcontrol_b6d_bound.log`. Tightens a bound below its data value 1.8918; caught by R3.
  - `--brief --corrupt B6D-04:0.008` → `check_r3_negcontrol_b6d_margin.log`. Corrupts a B6D bound margin; caught by R3.
  - `--brief --promote B6D-05 REVIEWED-CROSS-PROVIDER` → `check_r3_negcontrol_pending.log`. A promotion without a committed record; caught by R11.
  - `--brief --promote B6D-01 REVIEWED-CROSS-PROVIDER` → `check_r3_negcontrol_sameprov.log`. A cross-provider status on a same-provider record; caught by R11.
- Before r3 the unmodified checker exited 1 on this snapshot. Six review-record tasks (t1207-*, t1208-*) were not accounted for in `review_mapping_r2.json`. r3 accounts for them in `review_mapping_r3.json`. The r2 logs were not regenerated.
- `make verify` (r3, 2026-12-10): exit 0, `SUMMARY: 30 passed, 0 failed`. The binary was removed afterwards. `make replay-check` and `make stage0-verify` were not run in this invocation, because r3 changes no file they read.

### r3 revision (2026-12-10, after the cross-provider review of r3)

Only checks were added; nothing is relaxed:
- **D1-R3-01.** `sums_file` and `sha_block` unchanged-checks accept an optional `base_dir`, for manifests that list directory-local file names. `review_mapping_r3.json` now runs rule (h) for B4k-s1, B4k-s2, B4k-s3a and B6d-s1. The artifact lines of the pass log say "unchanged since review: verified (…)".
- **D1-R3-03.** Every quote spec loaded from `value_map_r3.json` is marked `standalone`. The quoted text must then occur on the cited lines with no adjacent letter, digit, `_` or decimal point, and not as the tail of a hyphenated identifier, so that `9` inside `N=599` and `07` inside `B6C-07` no longer match. r1 and r2 quote specs keep their original semantics. CSV-backed r3 outputs are now `data` specs; there are 71 data, 3 upper and 97 quote specs.
- Pass: `python3 -I sim/lab/d1_register/check_register.py --log data/lab/d1_register/check_pass_r3.log` exits 0 with 229 entries, 647 numeric tokens, 332 data checks, 12 bound checks and 237 quote checks. The five r3 control logs above were regenerated and still exit 1.
- New controls (exit 1):
  - `--brief --replace B4K-06 'at 4 of' 'at 9 of'` → `check_r3rev_negcontrol_count.log`. This is the reviewer's counterexample, which exited 0 before the revision. It is now caught by the data spec on step-3 `results.csv`.
  - `--brief --corrupt B6D-05:2.0065` → `check_r3rev_negcontrol_f1.log`. Corrupts the converged F1 value; caught against stage-2 `verdict.csv`.
- `make verify` was run on a copy of `Makefile` and `sim/verify_regressions.cpp` in `$LAB_SCRATCH`: `SUMMARY: 30 passed, 0 failed`. `SHA256SUMS.txt` in `data/lab/d1_register/` was regenerated and now includes the r3 files.


## r4 (task D1 r4, 2026-12-11)

Files added: `value_map_r4.json` (numeric specs and R13 verdict-word checks for B6D-13 ... B6D-20), `review_mapping_r4.json` (records t1210-a1312b, t1210-cbd0bf, t1210-ec4131, t1210-96c6cf, t1210-829561; other record t1210-6c36f2; C1n pending). Checker changes are additive: C1N family; r4 files; r4 mapping table; R13; `--flip-text` control. An r4 artifact may supersede an r3 artifact only if r3 marked it `record_pending` with the same path and ids.

Commands (all from the repository root):

    python3 -I sim/lab/d1_register/check_register.py --brief --log data/lab/d1_register/check_pass_r4.log            # exit 0
    python3 -I sim/lab/d1_register/check_register.py --brief --corrupt B6D-16:1.9263 --log data/lab/d1_register/check_r4_negcontrol_bound_value.log   # exit 1
    python3 -I sim/lab/d1_register/check_register.py --brief --flip-text B6D-16 '**FAILS** (BOUND-FAILS)' '**HOLDS** (BOUND-HOLDS)' --log data/lab/d1_register/check_r4_negcontrol_verdict_flip.log   # exit 1
    python3 -I sim/lab/d1_register/check_register.py --brief --promote B6D-16 REVIEWED-CROSS-PROVIDER --log data/lab/d1_register/check_r4_negcontrol_sameprov_s2b.log   # exit 1
    python3 -I sim/lab/d1_register/check_register.py --brief --promote B4K-22 REVIEWED-CROSS-PROVIDER --log data/lab/d1_register/check_r4_negcontrol_sameprov_s4.log   # exit 1
    python3 -I sim/lab/d1_register/check_register.py --brief --promote B6D-04 REVIEWED-CROSS-PROVIDER --log data/lab/d1_register/check_r4_negcontrol_withheld.log   # exit 1
    python3 -I sim/lab/d1_register/check_register.py --brief --flip-text B6D-18 '**B3 SUPPORTED**' '**B3 NOT-SUPPORTED**' --log data/lab/d1_register/check_r4_negcontrol_b3_flip.log   # exit 1
    python3 -I sim/lab/d1_register/check_register.py --brief --promote B4K-26 REVIEWED-SAME-PROVIDER --log data/lab/d1_register/check_r4_negcontrol_partial_b4k26.log   # exit 1
    python3 -I sim/lab/d1_register/check_register.py --brief --promote B4K-19 REVIEWED-CROSS-PROVIDER --log data/lab/d1_register/check_r4_negcontrol_partial_b4k19.log   # exit 1

r4 revision 1 (response to the cross-provider review of revision 0): additive check type `quoted_abbrev_hash` for rule (h) (the record quotes an abbreviated digest `PREFIX...SUFFIX`; the quote must appear verbatim in the accepting record, abbreviate the stored full digest, and match the file); the rule (h) log summary reads `FAILED (...)` instead of `verified (...)` when a hash check fails (wording only, enforcement unchanged); R13 also covers B6D-17 X1/X2 and B6D-18; B4k-s3b rule (h) covers manifest lines 1-5 plus `PREREG_STEP3B.md`; B4K-19 and B4K-26 mappings are `partial`. The last three commands above are new controls.

## r5 (task D1 r5, 2026-12-12): B6d stages 2c and 2d

All additions are additive. No r1–r4 check, tolerance or control changes.
- `value_map_r5.json` holds the numeric specs and R13 verdict words for B6D-21 … B6D-37, plus the `crosswalk` (R15) and `limit_sentences` (R16) specs. `review_mapping_r5.json` holds the `other_records` only.
- **R14** compares the Claim, Kind, Scope and Source cells of every r4 row with `r4_rows_sha256.json`. The snapshot was made by `make_r4_rows_sha256.py` from the unedited r4 register.
- **R15** (revision 1). `report_items` extracts every §1 verdict-table data row, every negative-results bullet and every `- **[OQ]**` line from `REPORT_STAGE2C.md` and `REPORT_STAGE2D.md`. Each item must appear exactly once in the register table "Coverage crosswalk, r5". Its entry must exist, cite the item's line in its Source cell, and be named in the B6d coverage row. An open question must map to an `OPEN_QUESTION` entry or be labelled "answered".
- **R16** (revision 1). In the claims of B6D-21 … B6D-37 and the r5 notes of B6C-12, B6D-05, B6D-16, B6D-17 and B6D-20, every sentence with a hold/fail/pass word must be in `limit_sentences.approved`. A sentence that mentions a limit with such a word and no negation is rejected even if approved. Approved sentences that have disappeared are reported as stale.
- New flag: `--drop-crosswalk LOCATOR` removes one crosswalk row in memory. `--flip-text` also works on the coverage row (`--flip-text B6d OLD NEW`) and on the r5 note rows.
- Controls and logs: `docs/lab/D1_R5_REPORT.md` §5 (14 controls, each exit 1).

## r6 (task D1 r6, 2026-12-13): B6d stage 2c/2d records, B4k steps 3c and 5, two model assumptions

All additions are additive. No r1-r5 check, tolerance or control is changed, and every earlier control still exits 1 (re-run in memory; logs not regenerated).
- `review_mapping_r6.json` defines four artifacts. `B6d-s2c` (record t1212-bd74a9 r1, cross-provider) promotes B6D-23 and B6D-24. `B6d-s2d` (record t1212-999423 r0, while the report is labelled r2) gives no accepting record; this is blocking and is reported, not worked around. `B4k-s3c` (t1212-b1a18a r0) and `B4k-s5` (t1212-bb57b0 r0) are same-provider artifacts. The file also lists three other records.
- `value_map_r6.json` holds the numeric specs for B4K-29 ... B4K-44, one assertion (B4K-34), the R15 `crosswalk` spec with rule-based extraction, and the R18 `r6_words` spec.
- `r5_rows_sha256.json` was made by `make_r5_rows_sha256.py` from the unedited r5 register (265 rows, register SHA-256 `41bd240c...`). **R17** requires the Claim, Kind, Scope and Source cells of every r5 row to be unchanged.
- **R18** checks two things. First, the required verdict words (step 3c CERTIFIED and OUTSIDE, FAIL stays counted; step 5 ONE-SIDED-DERIVED, REDUCED-TO-STATED-CONDITION and CONFIRMED) must be in the claim and on the cited report line. Second, in the r6 entries and r6 sections, every proof or stability word must be negated in its own clause, and no sentence may let the 1.9% bound hold or fail.
- New flag: `--tamper-sums PATH` alters the first hash of a manifest in memory (a rule (h) control).

Commands (from the repository root):

    python3 -IB sim/lab/d1_register/make_r5_rows_sha256.py publication/2026-12/CLAIMS_REGISTER.md   # run once, before any r6 edit
    python3 -I sim/lab/d1_register/check_register.py --brief --log data/lab/d1_register/check_pass_r6.log   # exit 0

Negative controls (each exit 1; flags and logs in `docs/lab/D1_R6_REPORT.md` section 7): `check_r6_negcontrol_{promote,step5_corrupt,drop_crosswalk,r5_cell,hash,s2d_promote,overclaim,verdict_word,stability}.log`.

## r8 (task D1 r8, 2026-12-15): B6 cross-provider source verification verdicts

All additions are additive. No r1-r7 check, tolerance or control is changed, and the r7 controls still exit 1 (re-run in memory; logs not regenerated).
- `r7_rows_sha256.json` and `r7_status_baseline.json` were made by `make_r7_rows_sha256.py` from the unedited r7 register (283 rows, register SHA-256 `8e2651bb...`) before any r8 edit. **R23** requires the Claim, Kind, Scope and Source cells of every r7 row to be unchanged and no row to be added. **R24** requires every status to equal the r7 baseline.
- `review_mapping_r8.json` accounts for seven further review-record directories (`other_records` only; no artifact, no entry mapping).
- `value_map_r8.json` holds the R25/R26 specs. **R25**: the table "Per-entry notes, r8: B6 cross-provider verification verdicts" holds exactly the 15 verified cells. Each verdict cell equals the word on the cited line of `research/track-b/B6-derived-vs-assumed/xverify/VERIFICATION.md` (the source line must start with `| ID | WORD |`). The note cites that line as `B6V:n` and every additional supporting line, whose text is checked, and it carries the required correction phrases. **R26**: required and forbidden wording in technical-report sections 4.1 and 7.6 and rows U7-41 and U7-42. Each listed correction phrase must stand in an article sentence citing its entry, and the earlier wording may not stand in any such sentence. The tokens "repulsive", "wrong at first order" and "suppression is robust" may not appear anywhere in the technical report or the article.
- `b6_07_order_check.py` is the numeric check of the B6-07 order-of-error derivation against `data/lab/c1_virial/alpha_b_control.csv` (log `data/lab/d1_register/b6_07_order_check.log`).
- New flags: `--r8-verdict ENTRY WORD`, `--r8-drop-note ENTRY`, `--r8-cite ENTRY OLD NEW`, `--r8-tr-inject HEADING TEXT`, `--r8-article-revert NEW OLD` (all in memory only).
- Revision 1 (cross-provider review F1-F3), all additive: **R25** also requires the complete set of `B6V:n` / `B6V:n–m` tokens of each note to equal the spec's verdict cite plus its `also` cites (no changed, widened or added citation), rejects duplicate r8 notes (new parser `r8_rows_strict`; `r7_rows` is unchanged) and applies per-note `forbid` phrases. **R24** also rejects duplicate register rows. **R26** gains `article_each` rules that every article sentence citing B6-02, B6-04, B6-05, B6-07, B6-19, B6-22 or B6-23 must meet (required and forbidden phrases, `if_contains` [trigger, required]), also for entries the article does not cite today, more required/forbidden §4.1 and §7.6 phrases, and the global forbidden token "static force estimate". New flags `--r8-dup-note ENTRY WORD` and `--r8-dup-row ENTRY`. `run_r8_negcontrols.py` runs all 23 r8 controls and accepts each only on exit 1 with its expected failure text.

Commands (from the repository root):

    python3 -IB sim/lab/d1_register/make_r7_rows_sha256.py publication/2026-12/CLAIMS_REGISTER.md   # run once, before any r8 edit
    python3 -IB sim/lab/d1_register/check_register.py --brief --log data/lab/d1_register/check_pass_r8.log   # exit 0
    python3 -I sim/lab/d1_register/b6_07_order_check.py data/lab/c1_virial/alpha_b_control.csv   # exit 0

Negative controls (each exit 1; flags and logs in `docs/lab/D1_R8_REPORT.md` section 5): `check_r8_negcontrol_{verdict_word,drop_note,cite_line,repulsive,first_order,robust,promote,article_b602,article_b605,b619_tr}.log`, and from revision 1 `check_r8_negcontrol_{cite_support,cite_range,dup_note,dup_note_same,dup_row,b605_static_force_tr,b605_static_force_note,article_b605_force,article_b619_denial,article_b622_premise,article_b607_order,article_b623_force,article_b604_quote}.log`. All 23 are run by:

    python3 -IB sim/lab/d1_register/run_r8_negcontrols.py   # exit 0: "30 of 30 behave as required", positive "1 of 1" (revision 2)

Revision 2 (task t1215-19c1fb; review of t1215-b8afee F2, F3; all additive and stricter). **R25** parses every complete `B6V` citation expression, and comma, semicolon, `and` and `&` continuations become cited line tokens. A malformed or glued `B6V:` mention fails. **R26** `suppression_rules` (`value_map_r8.json`): any article sentence or TR `[reg: …B6-23…]` line asserting suppression must say "displayed comparison" and "unlike estimators", and must not generalise it. New controls: `cite_append_comma`, `cite_append_and`, `cite_glued`, `article_b623_all_separations`, `article_b623_generalised`, `article_b623_robust` and `tr_b623_screen`, plus the positive control `b623_restricted` (must exit 0). Pre-registration: `data/lab/d1_register/PREREG_R8_REV2.md` (+ `.sha256`). Mandatory make targets were run only in a scratch copy; see `docs/lab/D1_R8_REPORT.md` §11.

## D1 r10 (2026-12-17): B4k step-3c and step-5 cross-provider verification verdicts (R29-R31, additive)

Pre-registration: `data/lab/d1_register/r10/PREREG_R10.md` (SHA-256 in `PREREG_R10.sha256`). No earlier check, spec or threshold changes.

- `make_r9_status_baseline.py` wrote `r9_status_baseline.json` from the unedited r9 register (297 rows) before any r10 edit.
- `review_mapping_r10.json` accounts for t1215-092a33, t1215-19c1fb, t1215-1daa8e, t1215-769a7e and t1215-a78a54 as other records only; it may add no artifact or entry and may not redefine anything earlier.
- **R29**: every status equals the r9 baseline; the set of register rows equals the baseline set (no row added, removed or duplicated).
- **R30** (`value_map_r10.json`): the r10 per-entry table has exactly the 13 declared rows (S3C-1 … S3C-8, W1 … W5); each verdict cell equals the declared word and, byte-exactly, the verdict parsed from the cited line (`verdicts.csv` field 2, or the bold cell of the step-5 verdict table); the locator, citation tokens and required phrases are present and forbidden phrases absent; every mapped entry's Reviews cell names its r10 note.
- **R31**: no technical-report sentence near the (0.90,0.1,60) FAIL attributes it to a split-type error without the cluster-correspondence premise; the superseded phrases (irreducible content of all of (A4), review "pending", backward-error = pseudospectrum, archive value "on the bit-identical matrix") are absent; required phrases in §§3.16, 3.17, 3.19, 7.4, 11.4 and rows U3K-A3, U3K-A4, U7-37; the dated r10 header; every full `[reg: ID; KIND; STATUS]` tag in the edited sections equals the register.

    python3 -IB sim/lab/d1_register/check_register.py --brief --log data/lab/d1_register/r10/check_pass_r10.log   # RESULT: PASS
    python3 -IB sim/lab/d1_register/run_r10_negcontrols.py   # since r4: "r10 controls (51 negative, 2 positive): 53 of 53 behave as required" (43 in r3, 33 in r2, 21 in r1, 13 in r0); earlier controls "42 of 42 behave as before"

The 42 earlier controls are the 30 negative and 1 positive controls of `run_r8_negcontrols.py` and 11 r1–r7 controls reconstructed from their committed log banners. Other historical controls were not individually re-run.

**Revision r1 (2026-12-17, after the Codex r1 review; addendum `data/lab/d1_register/r10/PREREG_R10_ADDENDUM_R1.md`, SHA-256 in `PREREG_R10_ADDENDUM_R1.sha256`).** These changes are additive: new keys in `value_map_r10.json`, and no earlier key, phrase or control removed.
- **R31a**: every in-scope attribution sentence, matched by `attribution_re` or by the new `attribution_ext_re`, must match `affirm_re`, an affirmative conditional naming the cluster-correspondence premise. It must also match no `deny_re`: a negation, "without", "independent of", "regardless of" or "irrespective of" before the premise, or "unnecessary" and similar words after it. The earlier presence test stays.
- **R31b**: every technical-report clause (comma-separated) of a sentence matching `presup_re` (`misplac…`, `1.3–2.5`) must match `presup_affirm_re`, and the sentence must match no `deny_re`. The addendum said "sentence"; the clause level is stricter. It was adopted because a sentence-level test accepts the pre-r1 §11.4 wording, in which the condition qualifies only the second clause.
- **R31c**: `sections_r1` phrases in §§3.16, 3.19 and 11.4. **R30a**: per-row `require_r1` phrases (labels and premises in the register notes).
- Eight new controls (premise denial, "not conditional", the unconditional §3.19 and §11.4 misplacement questions restored, the B4K-10 premise dropped, the W3 bound dropped, the S3C-8 label dropped, and a denial in row U3K-A3) are each rejected.
- R31a and R31b are lexical guards. They do not detect every paraphrase.

**Revision r2 (2026-12-17, after the Codex r2 review; addendum `data/lab/d1_register/r10/PREREG_R10_ADDENDUM_R2.md`, SHA-256 in `PREREG_R10_ADDENDUM_R2.sha256`).** Additive: the R29 and R30 loops are unchanged, and two structural rules run after them.
- **R29a** (review F1): exactly one claim-table header, found by cells, so Markdown whitespace is optional. Every line of the table body, up to the first blank line or heading, must be a canonical `| … |` row with 7 cells and an ID from `r9_status_baseline.json`. No ID may occur twice, the body ID set must equal the baseline set, and every Status must equal the baseline. Outside the body, no line may have 6 or more cells and a first cell that normalises to a register ID. Normalisation uses NFKC, maps Unicode dashes to `-`, and strips whitespace, `*` and backticks.
- **R30b** (review F2): exactly one r10 table header. Every body line must be a canonical 5-cell row whose item is one of the 13 declared items, and each item occurs exactly once. No other line in the r10 section may contain a pipe.
- New in-memory flag `--r10-reg-replace OLD NEW`, used only by the controls.
- Twelve new controls are each rejected (corrected in r3 from "Eleven", review F3): the reviewer's promoted no-space B4K-32 duplicate and its indented, pipe-less, new-table, other-table and in-place variants; the reviewer's `Extra` row, a no-space `W6` row, a 4-cell row, a no-space W1 duplicate, and stray tables with the same and with a different header. Addendum R2 lists ten of them; `f1_promoted_other_table` and `f2_stray_table_other_header` are post-preregistration additions. The runner then reported "33 of 33".
- R29a and R30b check the Markdown source structurally. They do not render it, and they do not inspect HTML blocks.

**Revision r3 (2026-12-17, after the Codex r3 review; addendum `data/lab/d1_register/r10/PREREG_R10_ADDENDUM_R3.md`, SHA-256 in `PREREG_R10_ADDENDUM_R3.sha256`).** Tightening only; no register or technical-report wording changes.
- **Heading recognition** (review F1): `md_heading` accepts only a CommonMark ATX heading opener (`^ {0,3}#{1,6}` followed by a space, a tab or the end of the line). It replaces the left-stripped `#` test in `table_body` (R29a, R30b), at the R30b section end, and at the R30 `r10_rows` section end. A row such as `#6 | B4K-39 | …` or a four-space-indented `## …` no longer ends the table or section, so it and every following row are inspected.
- **R31d** (review F2): the R31/R31a/R31b lexical guards are applied again to logical Markdown blocks. Soft-wrapped continuation lines, including lazy list-item and blockquote continuations, are joined with one space; headings, `|` lines, fences, thematic breaks and `<` lines are blocks of their own, and list markers start new blocks. The physical-line loops are unchanged. On the final tree: 886 blocks, 9 soft-wrapped, 0 problems.
- Nine new negative controls and one positive control: the reviewer's `#6` + `Extra` suffix, `#6` alone, a four-space-indented `##` line followed by `Extra`, `#7` inside the claim table followed by a promoted no-space B4K-32 duplicate, the single-line and the wrapped unconditional attribution (paired), wrapped list-item and blockquote variants, a wrapped "irreducible assumed content / of (A4)", and a wrapped attribution that is conditional on the cluster-correspondence premise (must pass). Their logs are combined in `data/lab/d1_register/r10/check_r10_negcontrols_r3.log`. The unmodified r2 checker accepts seven of the nine negative controls (`data/lab/d1_register/r10/r3_discrimination_vs_r2.log`).
- R31d approximates CommonMark paragraph continuation; it does not detect paraphrase, HTML blocks or link reference definitions.

**Revision r4 (2026-12-17, continuation task t1217-68c357 after the final t1217-8eaee7 review; addendum `data/lab/d1_register/r10/PREREG_R10_ADDENDUM_R4.md`, SHA-256 in `PREREG_R10_ADDENDUM_R4.sha256`).** Tightening only; no register status, claim cell, verdict word or technical-report sentence changes.
- **Section end separated from table end** (review F1): the r10 section (R30 `r10_rows`, R30b) ends only at an ATX heading of level ≤ 3, the level of the r10 heading (`md_heading_level`, `section_end`). Deeper headings, indented or not, stay inside the section, so a second table or a duplicate verdict row after them is seen by R30 (duplicate row) and R30b (stray pipe lines). `table_body` still ends at any heading or blank line. The r3 statement that `md_heading` "only shrinks the heading set" was wrong for the former `line.startswith('#')` test of `r10_rows`; an indented `  #### …` line was not a heading under that test but is one under `md_heading`.
- **One sentence splitter** (review F2): `sentences()` splits after `.` or `;` plus whitespace, or directly after `?` or `!`. R31, R31a, R31b and R31d all use it, so a question or exclamation naming the premise cannot qualify a separate unconditional sentence.
- **R31e** (new task): five fixed regexes for the superseded archive-identity and split-type wording ("on the same finite matrix", "reported as another type", "attributable to the routine on that one matrix", "is a `dgeev` value on the bit-identical matrix", "attributable to a `dgeev` split-type error on this/that … matrix") are searched in every physical line and every logical block of the technical report and the article. The two corrected article caveats must each occur exactly once. New in-memory flag `--r10-art-replace OLD NEW`, used only by the controls.
- Nine new negative controls and one positive control (`r4_controls()`): the reviewer's nested-heading duplicate W1 table (indented and unindented); the premise question before and after the unconditional attribution, an exclamation variant and a no-space variant; the pre-correction article sentences at lines 53 and 79 and the pre-correction technical-report U-A4 clause (the positive controls of the R31e grep: each must be flagged); a level-4 heading with a prose line after W5 (must pass). Logs are appended to `data/lab/d1_register/r10/check_r10_negcontrols_r3.log`. An unmodified copy of the r3 checker accepts 5 of the 6 F1/F2 controls (`data/lab/d1_register/r10/r3_discrimination_vs_r2.log`, r4 section).

## r12 (task D1 r21 with D2 r28, t1223-f3de27, 2026-12-23): other review records only (additive)

`review_mapping_r12.json` is loaded right after `review_mapping_r10.json`, by one loader block in `main()` that mirrors the r10 loader:

- It applies the same status-rule-hash check against `review_mapping_r2.json`.
- It applies the same rule that r12 adds no artifact and no entry mapping.
- It applies the same no-redefinition check over `artifacts`, `other_records` and `entries`.

No other checker line changed. The full diff is in `data/lab/d1_r21_records-t1223-f3de27/check_register_diff.txt`.

r12 holds only `other_records`: one line for each of the 32 review-record tasks committed after r10. Each line states the task's category under `research/track-d/D1-r21-records-t1223-f3de27/PREREG.md` P1 and ends with "r21 applies no promotion." Of the 32, 31 are DRAFT-OR-AUDIT-REVIEW-NO-ENTRY and 1 (t1217-ccc35d) is OD-BLOCKED (OD-010). No status can change through r12.

```bash
python3 -I sim/lab/d1_register/check_register.py                               # RESULT: PASS
python3 -I sim/lab/d1_r21_records-t1223-f3de27/tally_check.py                  # TALLY: AGREE
python3 -I sim/lab/d1_r21_records-t1223-f3de27/run_controls.py "$LAB_SCRATCH"  # CONTROLS: ALL DISCRIMINATE
```

The controls driver mutates a scratch copy of the workspace, never the committed files. Each control must exit 1 with a new FAIL line:

- (i) removes one record from r12;
- (ii) injects an artifact into r12;
- (iii) redefines an r10 `other_records` key;
- (iv-a) re-inserts an unconditional split-type attribution into U7-36;
- (iv-b) restores the pre-r21 U7-37 wording;
- (v) changes the status-rule hash.
