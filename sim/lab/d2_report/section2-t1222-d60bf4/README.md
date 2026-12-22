# Section 2 audit and checker (task t1222-d60bf4)

Run from the repository root, in this order:

```bash
python3 -I sim/lab/d2_report/section2-t1222-d60bf4/audit_section2.py            # writes the two CSVs + SHA256SUMS.txt; exit 0
python3 -I sim/lab/d2_report/section2-t1222-d60bf4/check_section2.py            # exit 0 = PASS on SECTION2_DRAFT.md
python3 -I sim/lab/d2_report/section2-t1222-d60bf4/run_negative_controls.py     # 20 controls must exit 1 with their rule; unmodified exit 0
```

- `statements.json`: the frozen inventory (61 statements, exclusive token pairs, attribution of the 13 `MODEL_ASSUMPTION` rows). Its SHA-256 is sealed in `research/track-d/D2-section2-t1222-d60bf4/PREREG.sha256.txt`.
- Outputs: `data/lab/d2_report/section2-t1222-d60bf4/{assumption_attribution.csv,pairwise_comparison.csv,SHA256SUMS.txt,audit_run.log,check_pass.log,negative_controls.log}`.
- Mutated copies of the controls go to `$LAB_SCRATCH/s2nc/` and are not evidence.
- Rule H pins the SHA-256 of the technical report, register and article to their pre-task values. After any later edit of those files, the checker reports H by design. Rerun the audit and update the pins in a new task; do not edit them in place.
- Revision r1: `audit_section2.py` locates each quote only inside its declared source (deviation D5). `check_section2.py` adds rule Q (CSV locators hold their quotes) and tightens rules R and A (D6). NC16–NC20 were added. See `research/track-d/D2-section2-t1222-d60bf4/REPORT.md` §4 and §7.
