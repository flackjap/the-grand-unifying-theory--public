# D2 r3 — Section 4, two-body scalar-force part: checker, value map, audit, negative controls

All commands run from the repository root and only read committed files. Outputs go to `data/lab/d2_report/section4_force/`; mutated copies go to `$LAB_SCRATCH`.

| Command | Purpose | Log |
|---|---|---|
| `python3 -I sim/lab/d2_report/check_section4_force.py --reconstruct "$LAB_SCRATCH/d2s4f/TR.reconstructed.md" --log data/lab/d2_report/section4_force/check_pass.log` | Rules S0, P1, L1–L3, R1–R4, U1, U2, B1, B2, G1, V1, N1, N2 (see the docstring) on the block between `D2-SECTION-4-FORCE-BEGIN/END`; writes the block-stripped copy | `check_pass.log` |
| `python3 -I sim/lab/d2_report/check_section3.py --report "$LAB_SCRATCH/d2s4f/TR.reconstructed.md"` | The unchanged Section 3 checker on the reconstructed pre-task copy (its S0 rule flags any text after the Section 3 end marker by design, so it is not run on the post-task file) | appended to `check_pass.log` |
| `python3 -I sim/lab/d2_report/audit_strongest_section4_force.py --log data/lab/d2_report/section4_force/strongest_claims_audit.log` | Recomputes B6C-12, B6D-04, B6D-05, B6D-06 and the stage-2b Q1/Q2/Q3 verdicts, the post-hoc $h$-refinement order and Richardson value, and a counterexample/scope search for each | `strongest_claims_audit.log` |
| `python3 -I sim/lab/d2_report/run_negative_controls_section4_force.py --log data/lab/d2_report/section4_force/negative_controls.log` | 32 mutated copies (C01–C16 from r0; C17–C32 added in r1, including the reviewer's mutations M1–M10); each must make the checker exit non-zero with the expected rule | `negative_controls.log` |

`value_map_section4_force.json` ties each quoted number, location and verdict string to a committed data file or to the register:

- `csv` / `regex`: a number recomputed from a CSV column with row filters or from a regex on a text file (rounded or exact comparison);
- `csv_match`: the row selected by captured key columns (or by `pick: argmax/argabsmax`) must exist, and the captured numbers and strings (grid, $R_0$, status) must equal its columns;
- `csv_set`: captured counts equal the number of selected rows, captured sets (e.g. the EXCEEDED grids) equal the column's set, captured constants (e.g. $R_0=24$, a verdict string, a threshold such as 1.9) equal the column on every selected row;
- `file_ctx`: a regex built from the captured values must occur in the data file (e.g. the post-hoc sequence in `posthoc.txt`);
- `register` / `register_ctx`: the captured literal, inside a context template (e.g. `within {}% of $F_N$`), must occur in the register text of the cited entry.

The entries were written from the data files and the register, not from the draft text. `qualifiers` lists terms a unit citing B6C-12 or B6D-04 must contain (rule B2), each with its source. `stage2b_ids` / `audit_ids` define the units rule N2 covers. `pre_task_sha256` is the hash of `TECHNICAL_REPORT.md` before this task.

Revision r1 (review findings F1–F6): the audit computes whether a register row names the origin-centred condition from the row's claim text and scope column (B6D-04: scoped correctly; B6C-12: omission), reads the Q3 margins from `data/lab/b6d/stage2/verdict.csv` (`margin_pp`), and makes every finding conditional on the computed result. The checker gains N2 (every number, including integers and low-digit bounds, and every verdict token in stage-2b units must lie in a checked capture), L2/L3 (label rules for U4 rows), B2, a token-anchored negation window for all G1 sub-rules, and R3 on editorial lines.

Limits of the checker: the derived/imposed and scope rules (G1) are keyword heuristics with a token-anchored negation window. They catch the mutations listed in the controls, but cannot prove that no overstatement exists (for example, a negation word placed shortly before an unrelated token would mask it). N1 covers decimals with three or more significant digits everywhere in the block; N2 covers all numbers only in the stage-2b and audit units, not in §4.1–§4.4.
