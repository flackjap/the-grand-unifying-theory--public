# PREREG addendum 4 (task t1231-ac7673, revision 1): section D of the checker sweep, sealed before section D runs

Disclosure. The first revision-1 run of `run_all.sh` ran addendum 3, including the zero-argument section C. It printed `trace=PASS`, the same 20/4/1/2 verdicts, the same post hash, `CONTROLS: OK (13/13 ...)` and the section C summary `BREAKS-ON-APPLICATION=8; FAILS-BOTH-CHANGED=3; FAILS-BOTH-SAME=74; NEEDS-ARGS=29; PASS-BOTH=25; TIMEOUT=3`.

Addendum 3 item 4 claimed that "the reviewer-named scripts are covered by this rule". That claim is **false** for three of them:
- `known_defects_annex_r2-t1230-65a0a1/build.py` and `quote_check.py` read positional `sys.argv`. With zero arguments they crash with `IndexError` on both trees (FAILS-BOTH-SAME), so the zero-argument run does not exercise them.
- `known_defects_annex_r2-t1230-65a0a1/run_all.sh` does not contain the report name. It reads the report through `inputs.txt`, so the discovery rule does not find it.
- `tr_corrections_prep-t1231-5a12d9/dry_run.py` needs arguments (NEEDS-ARGS). It is exercised in section C only through its `run_all.sh`.

Section D (added, nothing else changes). Each command below is the script's own documented invocation, copied from its task's `run_all.sh`. Each runs unchanged from the root of a fresh APFS clone of the current tree and of the dry-run tree, with the section C classes and a 120 s timeout:
- D1 `bash sim/lab/known_defects_annex_r2-t1230-65a0a1/run_all.sh` (its usage line).
- D2 `python3 -I -B sim/lab/known_defects_annex_r2-t1230-65a0a1/build.py ROOT OUT` (its `run_all.sh:19`).
- D3 `python3 -I -B sim/lab/known_defects_annex_r2-t1230-65a0a1/quote_check.py ROOT OUT` after D2, in the same clone (its `run_all.sh:44`).
- D4 `python3 -I sim/lab/tr_corrections_prep-t1231-5a12d9/dry_run.py --root . --spec data/lab/tr_corrections_prep-t1231-5a12d9/edit_spec.csv --outdir OUT --scratch SCR` (its `run_all.sh:23`, with OUT and SCR in the clone's scratch).

Sections C and D together remain a **lower bound**. The 29 NEEDS-ARGS scripts and 3 TIMEOUT scripts of section C, other than D2–D4, are not assessed with arguments.
