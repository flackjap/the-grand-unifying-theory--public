# PREREG amendment 1: D1 r25 (task t1227-9152cc), 2026-12-27T10:59Z

`PREREG.md` is unchanged (SHA-256 `902c2aa19c4719fad610f01225711edce290991555fb3720ab58cc68459b15f5`, `PREREG.sha256.txt`). This amendment adds one control variant. It removes none and relaxes no expected outcome.

## A1. Control (i): the `--drop-record` flag cannot discriminate for an `other_records` task

**Observation.** The amendment was written after the r13 mapping and the loader were in place and before the controls runner was written.

```
python3 -I sim/lab/d1_register/check_register.py --brief --drop-record t1226-dac83d
RESULT: PASS
```

**Reason (DERIVATION from the checker source).**
- Premise 1: `load_records(mapping, drop_task)` (`check_register.py:805–822`) removes the dropped task's record files from `records`.
- Premise 2: `artifact_states` (`:895–901`) fails only for a task that *has records* and is absent from the mapping.
- Premise 3: no check requires an `other_records` key to have records.

So dropping an `other_records` task's records leaves nothing unaccounted, and the flag can only bite for artifact tasks, where promoted entries then lose their supporting record. This is a property of the pre-existing checker. The r25 change does not cause it.

**Amendment.** Control (i) is run in two variants. Both are reported, and the summary counts both.

- (i-flag) The flag as preregistered. Its outcome is reported as observed: **non-discriminating**.
- (i-map) The D1 r21 implementation of "drop one record" (`sim/lab/d1_r21_records-t1223-f3de27/run_controls.py:52`). A scratch copy of `review_mapping_r13.json` with `other_records['t1226-dac83d']` removed. Expected: exit 1 and "review records of task t1226-dac83d are not accounted for".

The summary line "all controls discriminate" is **not** claimed if (i-flag) does not discriminate. The summary then reports the count and names (i-flag).
