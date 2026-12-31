# PREREG addendum 3 (task t1231-ac7673, revision 1): fixes for review findings F1 to F5, sealed before any revision run

Disclosure. This is revision 1. The cross-provider review (verdict `revise`) found four fixable defects and made one suggestion. This addendum is sealed before any revision-1 run of `build.py`, `successor_check.py`, `run_controls.py`, `run_all.sh` or the new sweep. It changes no unit, no source string, no verdict category, no merge rule (rule L and rule M) and no verdict rule of PREREG §5. If a tightened check below fails, the units that depend on it become CONFLICT-WITH-REGISTER (clause trace FAIL), as the PREREG prescribes.

1. **F3, `approved.json` line_count.** `build.py` recorded `line_count = len(text.split("\n"))`, which is 1155 for a 1154-line LF-terminated file. Correction: `line_count` is the number of LF-terminated lines (1154). The dry-run file and its hash do not change.
2. **F3, successor check.** New rule (g): `approved.json` `line_count` must equal the line count of PRE and of POST. This is a line-level check, so it also applies under `--no-file-hash`. Rule (f) is extended. `dryrun_sha256.txt` must contain exactly one `pre` line, equal to the hard-coded head and to `approved.json` `pre_sha256`. It must contain exactly one `changed_lines` line, equal to the comma list of `approved_lines`. New negative controls: N11 `line_count` tampered; N12 the `pre` line of `dryrun_sha256.txt` tampered; N13 its `changed_lines` line tampered. All three must be REJECTED in full mode. N11 must also be rejected in line-level mode.
3. **F4, clause-trace tightening.**
   - K2: for P1 and S1–S4, the `bounds.csv` rows are filtered to the cell. A row matches when its `cell` equals the cell ID or starts with the cell ID followed by a space (the addendum-2 rule). There must be exactly one matching row, and its `verdict` must start with `BOUND-BELOW-MARGIN`.
   - K6: the `coverage.csv` row `stage2/verdict.csv:113` must also have `bc` starting with `origin` and `quantity` equal to `X2`.
   - K3b: the stage-1 REPORT must also contain the premise labels `(P1)`, `(P2)`, `(P3)` and `(P4)`.
   - Disclosed, not changed: K3b and K10 were scripted checks beyond the PREREG §6 list (K1–K9). They only add requirements. The owner-decision ID lookup (PREREG §5) searches only `docs/research/OWNER_DECISIONS.md`, which is stricter than the sealed wording ("docs/**/*.md and CLAIMS_REGISTER.md"). The stricter lookup stays.
4. **F1, supplementary checker sweep (section C of `checker_sweep.txt`).**
   - Discovery rule: every `*.py` and `*.sh` file under `sim/lab/` whose text contains `TECHNICAL_REPORT.md` or `2ae5bb61`, excluding this task's own directory. Files are listed in C-locale sort order.
   - Each candidate is run unchanged with **zero arguments** (`python3 -I` for `.py`, `sh` for `.sh`) from the root of a fresh APFS clone. It is run once on a clone of the current tree and once on a clone with the dry-run report in place, with a 60 s timeout per run.
   - Classes:
     - PASS-BOTH: exit 0 on both.
     - BREAKS-ON-APPLICATION: exit 0 current, non-zero dry-run.
     - FAILS-BOTH-SAME: non-zero on both, same exit and same last output line.
     - FAILS-BOTH-CHANGED: non-zero on both, with a different exit or last line.
     - PASSES-ONLY-ON-DRYRUN.
     - NEEDS-ARGS (NOT-ASSESSED): exit 2 with `usage:` on both.
     - TIMEOUT (NOT-ASSESSED).
   - For every BREAKS-ON-APPLICATION entry, the failing output line is recorded. The REPORT gives the file and line of the failing pin.
   - The reviewer-named scripts are covered by this rule. The known invocations of the t1231-5a12d9 `run_all.sh`, part A (pin_sweep) and part B are kept unchanged.
   - The sweep is a **lower bound** over its discovery rule. Scripts that need arguments, scripts that time out, and checkers that do not name the report are not assessed.
5. **F2.** `make replay-check` is run on a scratch copy of the final tree with a timeout of up to 600 s, along with `make verify` and `make stage0-verify`. Only the summary lines are recorded. If it does not finish, that is reported as a failure to obtain the check, not as a pass.
6. **F5.** REPORT §5 records the reviewer's TeX-source observation. Its author order is A. Levin, V. Rubakov. It is used as a reviewer observation only. It is not marked verified by this author unless the source is retrieved in this session.
