# D2 r4 — Section 4, C1a part (virial identity $4\pi C\sigma_\infty=E$): checker, value map, audit, negative controls

All commands run from the repository root and only read committed files. Mutated and reconstructed copies go to `$LAB_SCRATCH/d2s4c1a/` (never committed); no log is committed.

| Command | Purpose |
|---|---|
| `python3 -I sim/lab/d2_report/check_section4_c1a.py` | Rules S0, L1, L2, R1–R4, U1, B2, G1–G4, A1, V1, N1 (see the docstring) on the block between `D2-SECTION-4-C1A-BEGIN/END`. Exit 0 on the committed report. |
| `python3 -I sim/lab/d2_report/check_section4_c1a.py --reconstruct "$LAB_SCRATCH/d2s4c1a/TR.recon_c1a.md"` | Also writes the pre-task copy: C1a block and C1a header note removed, force note tail restored. S0 requires its SHA-256 to equal the pre-task hash `3cfe7454…`, so Section 3, the force block and the outline are byte-identical. |
| `python3 -I sim/lab/d2_report/check_section4_force.py --report "$LAB_SCRATCH/d2s4c1a/TR.recon_c1a.md" --reconstruct "$LAB_SCRATCH/d2s4c1a/TR.recon_force.md"` then `python3 -I sim/lab/d2_report/check_section3.py --report "$LAB_SCRATCH/d2s4c1a/TR.recon_force.md"` | The unchanged force and Section 3 checkers, run on reconstructed copies. Their S0 rules reject any text after their own end markers by design. So on the committed post-task file they report S0 only. For Section 3 this was already the case before this task. |
| `python3 -I sim/lab/d2_report/run_negative_controls_section4_c1a.py` | Positive control, the reconstruction chain above, and 12 corrupted copies: N01 wrong status, N02 wrong number, N03 missing label, N04 novelty claim, N05 printed ratio called discriminating, N06 historical bare-mass formula not marked as deficient, N07 missing unreg row, N08 wrong kind, N09 wrong bare-mass number, N10 weakened N3 sentence, N11 audit verdict without a fix, N12 end marker removed. Each must exit non-zero and report the expected rule. |
| `python3 -I sim/lab/d2_report/audit_strongest_section4_c1a.py` | Recomputes the quantities behind audit rows U4C-21 … U4C-25 from `data/lab/c1_virial/*.csv`, `AUDIT.md`, `NOVELTY_MATRIX.md` and the register. |

`value_map_section4_c1a.json` ties each quoted number to a source:
- `csv`: a column aggregate over filtered rows. Prefix filters select e.g. the `b5*` controls.
- `conv`: the C1A-04 successive error ratios, recomputed from `convergence.csv`.
- `regex`: the η comment line of `alpha_b_control.csv`.
- `register`: a literal, optionally inside a context, in the register text of the cited entry. It is used for C1A-10 relative differences, which `family.csv` prints only to about two significant digits; the audit script recomputes them at print precision.
- `file_literal`: historical values in `docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md`.

`qualifiers` lists terms that a unit citing an entry must contain, for example the corrected bare-mass denominator and "historical" for C1A-08, and "no novelty is claimed" for C1A-02 and C1N-01. `audit_fixes` gives the changed wording that each NEEDS-QUALIFICATION audit row must point to.

Limits: G1 and G2 are keyword heuristics with a negation window. They catch the listed mutations but cannot prove that no overstatement exists. N1 covers decimals with three or more significant mantissa digits; numbers with fewer digits (for example 3.3e-12 or 5.8) are checked only where a value-map pattern names them.
