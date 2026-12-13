# Section 8 audit and checker (lab task D2 r9, revision 2)

```sh
python3 -I sim/lab/d2_report/section8_margins.py --check            # recompute table.csv and posthoc.csv from committed files; REPRODUCED
python3 -I sim/lab/d2_report/section8_margins.py --posthoc          # print the disclosed post-hoc side readings
python3 -I sim/lab/d2_report/check_section8.py                      # exit 0 = PASS (chains check_section10.py on the pre-task copy)
python3 -I sim/lab/d2_report/run_negative_controls_section8.py      # 29 corruptions must exit 1, unmodified must exit 0
```

- `section8_margins.py` does the following:
  - It reads the frozen item list and rule from `data/lab/d2_report/section8/PREREG.md`, after checking its SHA-256 against `PREREG.sha256.txt`.
  - It extracts the value, cutoff and budget figures by file:line regex or by CSV row and column, and applies the frozen rule. The result is `table.csv`, the labels of record.
  - It applies the disclosed post-hoc side readings of `POSTHOC.md`, written after the values were seen: PH-A, PH-B and PH-C in revision 1, PH-D and PH-A+D in revision 2. The result is `posthoc.csv`, which never replaces the labels of record.
  - PH-D adds the committed adjacent-rung G and L figures of the value's own ladder cell. An anchor check makes the script exit 1 unless that cell reproduces the registered value to its printed rounding.
  - It runs no solver.
- `check_section8.py` runs these rules:
  - S0: the markers and the header note (UNREVIEWED, OD-008/009) are present, the rest of the report equals the pre-task SHA-256, and the register and article are unchanged.
  - C1: `check_section10.py` is chained.
  - L1: classification labels. R1: register citations are exact. R3: no review wording.
  - H1: the PREREG hash. T1: both CSVs are reproduced. T2: every row equals `table.csv`. T2k: budget-kind letters. T3: label counts.
  - T4: the post-hoc rows, keyed by (reading, item), equal `posthoc.csv`, and the disclosure is present.
  - N1 and N2: no N3 overreach.
  - E1 and E2: no wording that presents a figure as certified or as an error bound.
  - V1: refutation wording only when negated.
  - K1: the required caveats are present.
  - S1: the editorial line carries UNREVIEWED, same-provider, OD-008 and OD-009.
- `value_map_section8.json` holds the pre-task report, register, article and PREREG hashes.
- Logs: `data/lab/d2_report/section8/check_pass.log`, `negative_controls.log`.
