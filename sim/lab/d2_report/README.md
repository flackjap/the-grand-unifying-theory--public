# D2 r2 — Section 3 of the technical report: checker, value map, audit and negative controls

Task: lab task D2 r2 (file-capped). Author: Claude (research-author role), 2026-12-07. Everything here is **UNREVIEWED** until a review record of task D2 accepts it.

Section 3 of `publication/2026-12/TECHNICAL_REPORT.md` presents the M-FLS radial-soliton evidence (B1, B2, B4s). Every statement unit carries one classification label. It cites register entries with their exact kind and status, or it cites an "unregistered" row (U-n), which is marked as not yet eligible for the article. The tools below only read files. No simulation is rerun, and `CLAIMS_REGISTER.md`, `REFERENCES.md` and the research reports are not modified.

## Files (the whole patch has 10 files)

| File | Role |
|---|---|
| `publication/2026-12/TECHNICAL_REPORT.md` | Section 3 added between `<!-- D2-SECTION-3-BEGIN -->` and `<!-- D2-SECTION-3-END -->`, plus one header note. The outline is otherwise unchanged; rule S0 checks this by hash. |
| `sim/lab/d2_report/check_section3.py` | Read-only checker (rules S0, R1–R10; see its docstring). |
| `sim/lab/d2_report/value_map.json` | For each of 67 quoted numbers: a regex that finds the number in Section 3, its source file(s) and field(s), and the comparison mode. Also holds the outline hash and the list of entries that must be cited. |
| `sim/lab/d2_report/audit_strongest.py` | Strongest-claims audit: eight claims (A1–A8), each recomputed from committed data, with a counterexample/scope search. |
| `sim/lab/d2_report/run_negative_controls.py` | Builds 14 mutated copies in the scratch area (`$LAB_SCRATCH/d2_negctl`) and runs the checker on each. Each copy must exit non-zero *and* report its expected rule. |
| `sim/lab/d2_report/README.md` | This file. |
| `data/lab/d2_report/check_pass.log` | Checker output on the final report (exit 0). |
| `data/lab/d2_report/negative_controls.log` | Per control: command, exit code, failing rules, and the first message for the expected rule. |
| `data/lab/d2_report/strongest_claims_audit.log` | Audit output, including the SHA-256 of each data file read. |
| `data/lab/d2_report/SHA256SUMS.txt` | Register hash before and after the task, and hashes of the sources and artifacts. |

## Commands (repository root)

```sh
python3 -I sim/lab/d2_report/check_section3.py --log data/lab/d2_report/check_pass.log            # exit 0
python3 -I sim/lab/d2_report/run_negative_controls.py --log data/lab/d2_report/negative_controls.log  # exit 0 = all 14 controls failed as expected
python3 -I sim/lab/d2_report/audit_strongest.py --log data/lab/d2_report/strongest_claims_audit.log  # exit 0 = no numeric mismatch
shasum -a 256 publication/2026-12/CLAIMS_REGISTER.md                                                # must equal the value in SHA256SUMS.txt
```

`python3 -I sim/lab/d2_report/check_section3.py` with no arguments checks the committed report against the committed register and data. To check a copy, use the `--report`, `--register`, `--value-map` and `--root` options.

## Checker rules (summary)

- **S0.** Exactly one Section 3 block. The text outside it equals the pre-task outline (SHA-256 `4b00fc69…`) apart from exactly one header note saying Section 3 is drafted and UNREVIEWED.
- **R1.** Every cited ID exists in the register.
- **R2.** Every quoted kind and status equals the register's, and only B1-, B2- and B4S- IDs are cited.
- **R3.** A unit that cites a RETRACTED or CONTESTED entry must say "(RETRACTED, not asserted)" or "(CONTESTED, not asserted)" and must cite nothing else. No RETRACTED or CONTESTED entry is asserted as supported.
- **R4.** No unit that cites an UNREVIEWED entry uses the word "reviewed" (the citation tokens are removed before the test).
- **R5.** Every substantive unit has exactly one valid label. Editorial lines carry no label or citation.
- **R6.** Every substantive unit cites at least one register ID or a defined U-row, and every U-row says "not yet eligible".
- **R7.** The label equals the kind of at least one cited entry (or the label of a cited U-row).
- **R8.** All 14 RETRACTED B1/B2/B4S entries are listed, and 21 required negative, inconclusive or limiting entries are cited.
- **R9.** No unqualified stability phrase ("is stable", "orbitally stable", …) appears without a negation.
- **R10.** All 67 value-map numbers are found in Section 3 and agree with their source files. The modes are: half a unit of the last displayed digit (`round`), exact (`eq`), or an exact bound (`upper`, used for "at most").

A "statement unit" is one non-blank line of Section 3 that is not a heading, a comment, a table header or separator, or an `*Editorial:*` line. Every sentence on a unit carries the unit's label. Section 3 has 126 units, 148 register citations and 15 U-rows (U-1 … U-7, U-A1 … U-A8). The citations cover all 103 B1/B2/B4S register entries.

## Negative controls (all in `data/lab/d2_report/negative_controls.log`)

Each control writes a mutated copy to the scratch area and runs `python3 -I sim/lab/d2_report/check_section3.py --report|--register|--root <scratch copy>`.

| # | Mutation | Expected rule | Exit code |
|---|---|---|---|
| N1 | unknown ID (`B1-03` → `B1-93`) | R1 | 1 |
| N2 | status mismatch (B4S-05 quoted as `REVIEWED-CROSS-PROVIDER`) | R2 | 1 |
| N3 | retracted claim asserted (B2-33 cited on the positive B2-08 line) | R3 | 1 |
| N4 | numeric mismatch (`1.320615e-7` → `1.320715e-7` in the text) | R10 | 1 |
| N5 | unlabeled substantive sentence (label removed from the B1-01 line) | R5 | 1 |
| N6 | kind mismatch (B2-14 quoted as NUMERICAL_OBSERVATION) | R2 | 1 |
| N7 | "reviewed" on a unit citing an UNREVIEWED entry | R4 | 1 |
| N8 | stability overclaim ("hence the soliton is stable") | R9 | 1 |
| N9 | the retracted entry B2-36 no longer listed | R8 | 1 |
| N10 | citation removed from a substantive line | R6 | 1 |
| N11 | outline item outside Section 3 edited | S0 | 1 |
| N12 | mutated *register* copy (B4S-05 status changed) | R2 | 1 |
| N13 | label inconsistent with the cited kind | R7 | 1 |
| N14 | mutated *data* copy (`verdicts.csv` maximum changed) | R10 | 1 |

## Strongest-claims audit outcomes (log: `strongest_claims_audit.log`)

| # | Claim (register) | Outcome |
|---|---|---|
| A1 | B1-01, 59 table cells | consistent |
| A2 | B2-02 / B2-04, 880 valid rows | numbers consistent. **Scope overstatement found (wording):** the 880 are rows, but they contain only 772 distinct frequencies. B2-04's "880 valid sampled points" overstates the sample count. Section 3 says "rows". The register entry itself is unchanged (out of scope); this is a finding for a register revision. |
| A3 | B2-15, $C/\sqrt Q$ | consistent; the approach is over a finite sample |
| A4 | B4S-01/02/03, verdicts and maximum Re λ | consistent; the verdict flags were recomputed. The "four orders of magnitude" overstatement in the source report is already registered (B4S-04). |
| A5 | B4S-05, $K_l$ | consistent; finite-matrix scope, and the $K_1$ margin is narrow |
| A6 | B4S-10, C4 | consistent; not a growth-rate bound |
| A7 | B1-04 vs B1-05 | consistent. Counterexample to any broader reading: the excursion exceeds 0.003% at six of the nine samples. |
| A8 | B2-13, low end | consistent; whether $\tilde\omega\to0$ is not determined |

## Repository checks on the final tree (summary lines only)

Toolchain: `g++ --version` → Apple clang version 21.0.0 (clang-2100.3.34.2), target arm64-apple-darwin25.6.0. `python3 --version` → Python 3.14.8. The workspace snapshot has no Git metadata, so no commit SHA can be quoted.

- `make verify` (exit 0): `SUMMARY: 30 passed, 0 failed`
- `make replay-check` (exit 0): `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`; `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed`; `--self-test-fail` exited with status 1 as required
- `make stage0-verify` (exit 0): VERIFIED OK at both optimization levels; the corruption negative control passed at both levels

## Authoring note

The citation tokens in Section 3 were typed as placeholders and expanded with the register's kind and status by a helper script in the scratch area. That script is not committed and is not evidence. The checker re-reads the register on its own (rules R1 and R2), and negative controls N2, N6 and N12 show that it catches a wrong kind or status.
