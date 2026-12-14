# Section 11 checker (lab task D2 r12)

Read-only checks of the Section 11 block (`<!-- D2-SECTION-11-BEGIN -->` … `<!-- D2-SECTION-11-END -->`) of `publication/2026-12/TECHNICAL_REPORT.md` and of the open-question consistency audit in `data/lab/d2_report/section11/`.

```sh
python3 -I data/lab/d2_report/section11/audit_search.py        # S1/S3 search -> search_hits.csv, settled_scan.csv
python3 -I data/lab/d2_report/section11/make_audit_csv.py      # assembles audit.csv (author verdicts + mechanical refs)
python3 -I sim/lab/d2_report/check_section11.py                # exit 0 = PASS
python3 -I sim/lab/d2_report/run_negative_controls_section11.py  # 15 mutations must exit 1; unmodified and PC2 must exit 0
```

The rules are those of `data/lab/d2_report/section11/PREREG.md` P7, frozen before drafting (SHA-256 in `PREREG.sha256.txt` and `value_map_section11.json`):

- **S0** covers the markers and the single header note. Removing the block and the note must reproduce the pre-task report SHA-256, and the register and article must be unchanged.
- **L1** requires one bold label per unit.
- **R1** requires every `[reg: ID; KIND; STATUS]` tag to equal the register, as parsed by the math-aware `split_row` of `sim/lab/d1_register/check_register.py`. Every unit must cite something, and every cited U11 row must exist.
- **R2** requires every unit that cites an OPEN_QUESTION entry to be labelled OPEN_QUESTION.
- **O1** forbids settled-result language (proven, proved, established, shown, resolved, settled) on open items unless it is directly negated. Since deviation D1 (revision r1, 2026-12-14) the negators are an explicit list: `not`, `no` (but not `no longer`), `nor`, `neither`, `never`, and the hyphenated prefix `un-`, within the three preceding words. The frozen PREREG text allowed any `un-` word, which let "unconditionally proven" and "under ... shown" pass. O1 also forbids wording that describes work as in progress.
- **A1** checks the audit CSV against extraction rule E: completeness, kinds and statuses, the closed verdict set, line references, and that each finding is listed in `docs/lab/D2_R12_REPORT.md`.
- **A2** requires every in-scope open entry to be cited in Section 11.
- **P0** checks the frozen PREREG hash.
- **N3** requires the scope line.
- **H0** requires the header note to say UNREVIEWED.

The negative controls are:
- NC1, a wrong status tag
- NC2, a wrong kind tag
- NC3, a dropped audit row
- NC4, an edit outside Section 11
- NC5, an injected "proven" on an open item
- NC6, an unlabelled unit
- NC7, a verdict outside the set
- NC8, an unknown U11 row
- NC9, an open entry missing from Section 11
- NC10, PREREG edited after hashing
- NC11, wording that describes work in progress
- NC12, an edited article
- NC13, "unconditionally proven" on an open item (deviation D1)
- NC14, "no longer open, proven" on an open item (deviation D1)
- NC15, "under premises shown to hold" on an open item (deviation D1)
- PC2, a positive control: "not proven" on an open item must still pass (deviation D1)

No earlier section checker is chained. `check_section10.py` and `check_section8.py` already fail on the pre-task snapshot because the register and article have changed since their value maps were written; this is recorded in `docs/lab/D2_R12_REPORT.md` §7. `check_section11.py` pins the pre-task report by SHA-256 instead.
