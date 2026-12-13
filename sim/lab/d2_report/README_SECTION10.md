# Section 10 checker (lab task D2 r8)

Read-only checks of the Section 10 block (`<!-- D2-SECTION-10-BEGIN -->` … `<!-- D2-SECTION-10-END -->`) of `publication/2026-12/TECHNICAL_REPORT.md`.

```sh
python3 -I sim/lab/d2_report/check_section10.py                    # exit 0 = PASS
python3 -I sim/lab/d2_report/run_negative_controls_section10.py    # 8 mutations must exit 1, unmodified must exit 0
```

Rules: S0 (markers, one header note, the rest of the report equals the pre-task text by SHA-256, register and article unchanged), C1 (the D2 r7 checker `check_section3_b4k.py` is chained on the reconstructed pre-task copy and must pass), L1 (one valid bold label per unit), R1 (every `[reg: ID; KIND; STATUS]` equals the register; every unit cites something; cited U10 rows exist), R3 (no "reviewed" wording outside citations; `UNREVIEWED` allowed), H1 (every quoted 64-hex hash is in `value_map_section10.json` and equals the current SHA-256 of its file; the PREREG hash equals `data/lab/d2_repro/PREREG.sha256.txt`), V1 (each audit row R1–R6 quotes the verdict of `data/lab/d2_repro/verdicts.csv` and of the `VERDICT` line of the comparison log it names, which must exist), V2 (only the four pre-registered verdict categories). V3 (revision r1: the timestamped confirmation run in `data/lab/d2_repro/rev1/` has, for every item, a record with the frozen PREREG hash checked at start, UTC start/end and no operational failure, and a verdict equal to the verdict of record and to its own comparison log).

Negative controls: NC1 wrong hash, NC2 verdict not backed by the comparison log, NC3 unlabelled line, NC4 "reviewed" wording above the register status, NC5 a register status raised in a citation, NC6 a verdict word outside the categories, NC7 an edit outside Section 10, NC8 a missing comparison log, NC9 (r1) a confirmation-run record with a wrong PREREG hash.

Why chaining is needed: the earlier section checkers pin the whole report by SHA-256 and reject text after their own end markers. They fail on the report once a later section is appended. This was already true of `check_section3.py`, `check_section4_c1a.py`, `check_section4_force_r6.py` and `check_section7.py` before D2 r8: all four fail on the reconstructed pre-task copy. `check_section3_b4k.py` (D2 r7) passes on that copy, so C1 chains it.

The audit evidence is in `data/lab/d2_repro/`: `PREREG.md` (frozen), `PREREG.sha256.txt`, `run_audit.py`, `verdicts.csv`, `cmp_R1.txt` … `cmp_R6.txt` and `toolchain.txt`.
