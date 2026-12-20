# Amendment A1 to PREREG.md (task t1220-930aba): information-only additions after review r1

*Dated 2026-12-20 (frozen at the UTC time recorded in `AMENDMENT-A1.sha256.txt`, after review r1 and after every pre-registered output had been seen).
PREREG.md is unchanged (SHA-256 `456ce765a59d1f2e0c33534a266285f6d7d8eca6b18442187179dc0dd0b6371b`).
This amendment is hashed separately in `AMENDMENT-A1.sha256.txt`.*

**What it cannot do.** A1 changes no item, command, reference file, binding or excluded field, verdict rule,
cap, run order or drop rule. It changes no item verdict in `verdicts.csv`, and it does not change the P7 rule or
its output `inventory.csv`, which stays byte-identical. None of its additions can move an item verdict towards
"reproduced". A1-a can only *add* NOT-REPRODUCED or reproduced records found elsewhere in the repository,
and it surfaced a NOT-REPRODUCED record that P7 had not shown.

## A1-a: all in-repo record sources (review findings F1, F2)

P7 counts only technical-report §10.2 and this task as record sources. Throughout this task, "NOT-RE-RUN"
in `inventory.csv` therefore means exactly "no re-execution record in §10.2 or in this task". It does
**not** mean that no record exists in the repository.

`sim/lab/repro_g6_t1220-930aba/records.py` (information only) discovers, mechanically, every directory under
`research/` whose name contains `reexec`, `xverify` or `xp-verify`. It fails if any discovered directory
is missing from its curated table, or if the governing-verdict text it quotes is absent from the record's
verdict file. It writes:

- `data/lab/repro_g6_t1220-930aba/prior_records.csv`: one row per record, with task id, kind
  (RE-EXECUTION / CROSS-VERIFICATION / WORDING-AUDIT), verdict file, quoted verdict text, governing verdict,
  receipts directory, register IDs named and the families it bears on.
- `data/lab/repro_g6_t1220-930aba/inventory_all_records.csv`: the 25 P7 families with the P7 label unchanged,
  plus the exact §10.2 command and verdict file parsed from the §10.2 row cells (F2), the records of all
  kinds, and an information-only label `label_all_records` ∈ {NOT-REPRODUCED (record exists),
  REPRODUCED (record exists), CROSS-VERIFIED-ONLY, NO-RECORD-FOUND}. The precedence is that order, and only
  RE-EXECUTION records (and the P7 records) can give the first two.

Bearing rule (fixed here and applied mechanically): a RE-EXECUTION bears on the family whose source report it
re-executes. This is curated in the script, and the script checks that the family exists. A CROSS-VERIFICATION
bears on the families of the draft-cited register IDs it names. WORDING-AUDIT records (the D2/D3
draft-fidelity audits) bear on no family.

## A1-b: configs.csv column check (review finding F5)

`sim/lab/repro_g6_t1220-930aba/configs_check.py` (information only, no verdict) compares the committed
`data/lab/b6c/configs.csv` column by column with a regenerated one. It writes `cmp_FT_configs.txt`. The
regenerated file comes from a second, complete, isolated re-execution of the B6c part
(`run.py build`, `grid` ×4, `ft`, plus `b1`) in a scratch copy of the repository root, made with the same
unmodified committed tools. That run does not touch the committed `runs.json`, and its comparison receipts
are byte-identical to the committed `cmp_*.txt` (see REPORT §3).

## A1-c: control C4b (disclosure only)

Control C4b (a mantissa-digit alteration) was added after the freeze, because C4's "last character" fell on an
exponent digit. It is stricter than C4 and cannot move a verdict towards "reproduced". It is recorded here so
that every post-freeze addition is in one dated, hashed place.
