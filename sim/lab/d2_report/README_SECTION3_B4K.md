# Checker for the Section 3 B4k block (lab task D2 r7)

```bash
python3 -I sim/lab/d2_report/check_section3_b4k.py --log data/lab/d2_report/section3_b4k/check_pass.log
python3 -I sim/lab/d2_report/run_negative_controls_section3_b4k.py --log data/lab/d2_report/section3_b4k/negative_controls.log
```

`check_section3_b4k.py` is read-only. It reads the technical report, the claims register, `value_map_section3_b4k.json` and the B4k CSV files that the map names, and it writes only its `--log`. Its rules are listed in the module docstring:

- **S**: outside the delimited block and the listed lines, the file is byte-identical to the pre-task copy. The check removes the block, puts back the recorded old text of each listed line, and compares the SHA-256 with the pre-task hash.
- **P**: block placement.
- **L**: exactly one label per unit.
- **G**: verbatim register tags.
- **U**: every unit carries a tag or cites a U3K row.
- **N**: number tracing.
- **D**: data values and counts in the value map, checked against the CSV files.
- **F**: forbidden phrases.
- **C**: the task's content requirements.

`value_map_section3_b4k.json` has the following keys:

- `pre_task_report_sha256`: the SHA-256 of the report before D2 r7.
- `line_edits`: each changed pre-existing line as its pre-task line number, old text and new text. These are the header note (line 4), the §3.6 B4S-03 bullet (114), §3.12 row U-A4 (199), the §7.4 B4K-10 bullet (492) and §7.12 row U7-37 (597).
- `edited_line_requirements`: content requirements for the changed lines.
- `data_values`: cells of `data/lab/b4k/step3c/bracket.csv` and `data/lab/b4k/step3b/bracket.csv`.
- `data_counts`: the 15/4/15 counts over the two `dual_tolerance.csv` files.
- `forbidden` and `forbidden_unless_negated`: the phrase patterns of rule F.
- `required_tag_ids`: B4K-01 … B4K-44 and B4S-03.
- `unit_requirements`, `section_headings`: the remaining content checks of rule C.

The negative controls each change one thing in an in-memory copy of the report: a wrong status tag (G), an altered digit (N), an edit outside the allowed regions (S), a missing label (L), "novel" (F), "prospective rule is adopted" (F), a change to a listed line (S), a dropped rule (a) FAIL (C), and a nonlinear-stability claim (F). Each copy is written under `$TMPDIR`. The script requires exit 1 and the expected rule for each control.

**Earlier checkers.** `check_section3.py`, `check_section7.py` and `check_section4_force_r6.py` and their value maps are unchanged. They were built against earlier pre-task hashes, so on the revised file they fail their own byte-identity rules (S0, S0R6) by design. `check_section7.py` also reports A1 for U7-37: its unchanged value map holds no fix phrase for that row, because D2 r5 rated it POSSIBLE-ARTEFACT. Rule C of this checker checks the D2 r7 fix phrase instead. `check_section3.py` also reports R2, because its rule admits only the B1, B2 and B4S families in Section 3, and B4K-33 is cited there now. These checkers remain the record of the earlier texts.
