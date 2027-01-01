# PREREG ADDENDUM 3: revision 2 of task t0101-a1f6e1 (response to the second cross-provider review)

This addendum is sealed before any revision-2 run, edit or composition. It changes none of the following: acceptance criteria, thresholds, the Part A unit set, the Part B decision (the fallback of PREREG_ADDENDUM_2 §1 stands, so Part B is prepared and not applied), or any original checker. It fixes how this revision responds to review findings F1–F5 (`.lab/REVIEW.json`, verdict `revise`).

## 1. Checker expectations become checker-specific (F1)

`summarize_checkers.py` gets a fixed table `POST_SIG`. For every one of the 19 checkers it holds:
- the **exact** expected PRE exit and POST exit. Every C01–C14 run exits 0 on PRE and 1 on POST; every G1–G4 and R1 run exits 1 on both. "Any non-zero" is no longer accepted.
- one or more **required failure signatures** (literal substrings or regexes). Each must occur in the checker's POST output or in its captured child-log localization. The signatures are the localized pins recorded in revision 1 and reproduced by the reviewer, plus the F3 items below.
- an **allowed exception set**. Every line of the form `<Name>Error:` or `<Name>Exception:` in the PRE or POST output must name an exception in the checker's allowed set for that side. The sets are:
  - C09 POST: `CalledProcessError`;
  - C11 and C12 POST: `AssertionError`;
  - C14 POST: `IndexError`;
  - G4 PRE and POST: `AssertionError`;
  - every other checker and side: empty.
- a **forbidden execution-error list**. It applies to every checker, both sides, both the output and the child log: `command not found`, `No such file or directory`, `Permission denied`, `ModuleNotFoundError`, `ImportError`, `SyntaxError`, `Killed`, `Segmentation fault`.

A row is OK only if all four conditions hold. A missing diagnostic (empty output or an absent child log where one is required) fails its signature, and so fails the row.

## 2. Register baseline pinned by identifier (F2)

The five expected `check_register.py` FAIL lines are pinned verbatim, one per task t1231-5a12d9, -8241d4, -97a785, -ac7673 and -d878d3, in the text `FAIL: review records of task <ID> are not accounted for in the mapping file`. Both `summarize_checkers.py` (row R1) and `run_all.sh` step 6 require the PRE FAIL lines and the POST FAIL lines each to equal this pinned list exactly, as a set and as a count.

## 3. Localization for C06, C10 and C14 (F3)

Child-log and output capture is added as follows. The original checkers stay unchanged.
- **C06:** the FAIL rows of the generated `$LAB_SCRATCH/s11_checks.csv`. Required signatures: a row for `N5-U019` mentioning line 1076, and a row for `N5-U020` mentioning line 1077.
- **C10:** every `per-ID total DIFF` line of the output. Required signatures: DIFF lines for `B4K-23` and `B6D-31`. The recorded tally and inventory values are reported as observed.
- **C14:** the traceback `File "…build.py", line N` frames. A localization script reports, for each TR unit that `build.py` looks up, whether its `sentence_text` from the committed `sample.csv` is PRESENT or ABSENT in the clone's report, together with the unit's recorded line. Required signatures: a `build.py` frame at line 168 or 169, and `TR-03 ... ABSENT`.

## 4. Controls and write order (F1, F2, F4)

New runner controls are added. Each must be rejected (`summarize_checkers.py` exits 1):
- C05 POST exit set to 127 with `command not found` appended (the reviewer's counterexample);
- C05 POST with exit 1 but the child-log signature removed;
- C03 POST with an unrelated `KeyError:` line appended;
- G1 POST with its signature changed;
- R1 with one task identifier replaced on both PRE and POST while the count is kept;
- C14 POST with the ABSENT localization removed;
- C10 POST with the B6D-31 DIFF line removed;
- C09 POST with a `ModuleNotFoundError` line appended.

Successor-check control N14 applies only line 1117 of the prepared composition. It must be rejected.

The runner controls move **before** the report write. The Python < 3.10 control runs `run_all.sh` under an isolated `LAB_SCRATCH` subdirectory and with runner controls disabled, so it cannot wipe the main scratch. Data artifacts under `data/lab/tr_apply_item1-t0101-a1f6e1/` are still written during the run. The report itself is written only after every check and every runner control passes.

## 5. Evidence wording (F4, F5)

- The input-hash claim is restricted to files that have both a start and an end measurement.
- The revision-0 review is not present in this snapshot. It is marked as inherited evidence with `verified: false`. The revision-1 review (`.lab/REVIEW.json`) is present and is cited as such.

## 6. Fallback

If any new signature fails on the actual reproduced outputs, this is not fixed by loosening the signature. In that case the run stops, and the mismatch is reported as a deviation together with the observed text. A correction is allowed only if the pinned text was mis-transcribed from the review or the revision-1 CSV. Any such correction is disclosed in REPORT §8.
