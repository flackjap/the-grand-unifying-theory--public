# D2 r6 — correction of the Section-4 force block and the §7 B6D-16/B6D-17 lines: checker, value map, negative controls

All commands run from the repository root and read only committed files (plus, optionally, a pre-task copy of the report). Logs go to `data/lab/d2_report/section4_force_r6/`; mutated copies go to `$TMPDIR` (inside the lab scratch area) and are deleted.

| Command | Purpose | Log |
|---|---|---|
| `python3 -I sim/lab/d2_report/check_section4_force_r6.py --log data/lab/d2_report/section4_force_r6/check_pass.log` | All rules below; exit 0 required | `check_pass.log` |
| `python3 -I sim/lab/d2_report/check_section4_force_r6.py --pretask <pre-task TECHNICAL_REPORT.md>` | Additionally recomputes the recorded pre-task SHA-256 and masked hash from a supplied pre-task copy (for example `git show <base>:publication/2026-12/TECHNICAL_REPORT.md`) | — |
| `python3 -I sim/lab/d2_report/run_negative_controls_section4_force_r6.py` | 8 mutated copies; each must make the checker exit 1 with the expected rule | `negative_controls.log`, `negcontrol_*.log` |

## How the r6 checker relates to the earlier checkers

The D2 r3 checker `check_section4_force.py`, the D2 r5 checker `check_section7.py`, their value maps and negative-control runners are **not edited**. The r6 checker imports both and runs their `main()` in process: the force block with `value_map_section4_force_r6.json`, Section 7 with the unchanged `value_map_section7.json`. Every failure they report is kept, except:

| Earlier rule | Why it is not kept as is | r6 replacement |
|---|---|---|
| S0 (both) | Encodes the pre-task hash of the earlier task; fails after any edit by design. | **S0R6**: masked SHA-256 of the whole report equals the pre-task masked hash. Masked regions: the Section-4 force header-note line, the force block, §7.2 (heading to the line before `### 7.3`), the §7.11 row `U7-2` and the §7.12 rows `U7-20`, `U7-21` (`s7_edit_rows`). Everything else, including Section 3, the C1a part, the rest of Section 7 and the outline, must be byte-identical. |
| U2 (r3) | Its premise ("stage 2b is not in the register", so every two-centre unit must cite a `U4` row) is obsolete since D1 r4 and conflicts with the task's instruction to replace `[unreg: U4-n]` by register tags. | **U2R6**: every non-OPEN_QUESTION unit mentioning the two-centre condition or stage 2b/2c/2d cites a register entry B6D-13 … B6D-37 or a `U4` row (U4 rows themselves and the §4.2 boundary-condition row are exempt, as in r3). |
| N1, N2 (both) | Only for a number in a unit changed by r6, and only if that number passes NT6. | **NT6** (stricter: every number of any digit count, and every verdict token, in every changed unit). |

V1 (r3): ten value entries of the r3 map matched only the deleted rows `U4-5` … `U4-10`; they are listed in `retired_value_ids` of the r6 map and dropped from its `values`. Every other r3 value entry is kept unchanged and still has to match (V1 "pattern not found" is not superseded). Revision 1 (review R-05) appends seven `r6 2b ...` entries that trace the same stage-2b facts in the new §4.5 bullets to `data/lab/b6d/stage2b/gate.csv` and `verdict.csv`: the gate count, the Q1 $X_1$/$X_2$ maxima with grid and $R_0$, the $X_3$ EXCEEDED cells (count, grids, $R_0$) and BOUND-FAILS verdict, and the Q3 SENSITIVE count and BOUNDARY-SENSITIVE verdict. The r3 `stage2b_ids` list is still narrowed to the U4 rows that remain (U4-11, U4-15).

## New rules

- **NT6** — a unit is "changed by r6" if its line's SHA-256 is not among `pre_task_unit_sha256` (all unit lines of the pre-task force block and Section 7). In a changed unit, every number token (any digit count; code spans and citations masked; in table rows only the statement and outcome cells) must be a standalone literal of the claim text of a register entry named in the unit (as a tag or a bare ID), or lie inside a checked capture of an r3 value-map entry (which traces it to a committed data file). Every verdict token must be a literal of such a claim text or a checked capture.
- **F1** — every unit (force block or Section 7) citing B6D-16 or B6D-17 contains "finite-box".
- **F2** — a sentence with BOUND-FAILS or BOUNDARY-SENSITIVE carries "finite-box" (in the sentence or as "finite-box result" in the unit); no clause says the bound fails/holds/is exceeded "in the (joint) limit" without a negation or "whether"/"undecided" in the same clause; none of the `forbidden` superseded wordings (for example "Conditional on the origin-centred Robin exterior condition", "only the origin-centred version", "not in the register)").
- **F3** — every ID in `r6_required` is cited, always with the register's kind and status verbatim; a unit citing B6D-31 says UNDECIDED/undecided, a unit citing B6D-32 says BC-CONSISTENT-LIMIT/consistent.
- **F4** — the B6C-12 proposed-wording unit contains each phrase of `b6c12_phrases` ("neither shown to hold nor shown to fail", "joint $(L,h)$ limit at $R_0=24$", "nothing is stated for other $R_0$", "finite-box", "neither selected", "origin-centred").
- **F5** — no "not in the register" in the force block; no citation of a retired `U4` row (`retired_unreg`).
- **F2 widened (revision 1, review R-03)** — the limit pattern also matches fail/failed/hold/violated/persists/exceeded on either side of "in the (joint) limit", with windows of 60 and 90 characters in which a decimal point (as in 1.9%) does not end the sentence.
- **F6 (revision 1)** — a sentence calling a condition or outcome correct, true, selected or preferred must contain a negation.
- **F7 (revision 1)** — a sentence combining force-law, gravity, Newtonian, foundational or Dynamic-Space wording with an affirming verb (supports, establishes, shows, implies, evidence, bears on, ...) must contain a negation.
- **F8 (revision 1, review R-01)** — a prose unit citing B6D-17 by tag, and an audit row citing B6D-17 with a "D2 r6" clause, contain "$X_3$ at $R_0=24$ only", B6D-36 and "other $R_0$ were not tested" (the B6D-17 register-note restriction).

## Negative controls (each must exit 1 with the named rule)

| Control | Mutation | Rule(s) |
|---|---|---|
| nc1 | BOUND-FAILS re-inserted as a limit result | F2 |
| nc2 | B6D-31 tag raised to REVIEWED-CROSS-PROVIDER | INNER-R1, F3 |
| nc3 | 1.9194 → 1.9195 | NT6 |
| nc4 | "only the origin-centred version of the 1.9% bound holds" re-inserted | F2 |
| nc5 | finite-box qualification removed from the §7.2 B6D-16 bullet | F1 |
| nc6 | one word changed in a Section-3 heading | S0R6 |
| nc7 | retired row U4-8 cited again | F5 |
| nc8 | B6C-12 wording conditioned on the origin-centred condition alone | F2, F4 |
| nc9 | "is shown to fail" in the joint limit (reviewer mutation m1) | F2 |
| nc10 | "persists in the limit, so the bound is violated" (reviewer mutation m5) | F2 |
| nc11 | "the two-centre one is the physically correct one" (reviewer mutation m2) | F6 |
| nc12 | "supports a Newtonian gravitational force law" (reviewer mutation m7) | F7 |
| nc13 | B6D-17 restriction removed from the §4.5 Q3 bullet | F8 |
| nc14 | grid of the stage-2b $X_2$ maximum changed (`G_r80` to `G_h16`), not an NT6 token | INNER-V1 |

## Limits

F1–F8 are lexical guards. They catch the listed mutations but cannot prove that no overstatement exists; for example, an overstatement worded without any trigger word would pass. NT6 accepts small integers (such as 1, 12 or 24) whenever they occur standalone in a cited claim text, which is a weak check for those tokens. The r3 negative-control runner (32 controls) was not re-run against the r6 checker; its anchors refer to the pre-r6 text.
