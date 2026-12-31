# t1231-8241d4: item-2 register-cell correction package (prepared, NOT applied) and r14 record accounting

**Result.**

- **Part A: prepared, not applied.** Five of the eight units are LIVE and form one hash-checked edit: PC-01a, PC-04a, PC-05a, PC-08 and L2V-CR:446. The other three are not applicable:
  - C1N-04 is AMBIGUOUS;
  - R24-L1424 is NO-PROPOSAL;
  - C1A-08 is AMBIGUOUS, because two different recorded wordings exist.
- **C1A-08 derivation: CONFIRMED** (`C1A08_DERIVATION.md`).
- **Part B: applied.** The pin sweep found no blocking pin. `review_mapping_r14.json` and the mirrored loader block now account for the 21 tasks. `check_register.py` goes from FAIL (21 problems) to PASS, with no other output change.

Scope (N3): this is editorial and provenance bookkeeping for `CLAIMS_REGISTER.md` and the D1 checker, plus one derivation inside the C1a bare-mass model. It says nothing about any physical claim beyond that model, about other model classes, or about the foundational hypothesis.

## 0. Pre-registration and disclosures

- `PREREG.md` was sealed at 2026-12-31T09:41:00Z (SHA-256 `fd192cf6…6bb6883`, `PREREG.sha256.txt`). It was sealed before any parser, dry run, sweep, derivation script or mapping run. Two things preceded it, both read-only and both disclosed in PREREG:
  - reading the records;
  - one run of the unchanged `check_register.py`, to read the 21 task ids.
- `PREREG_ADDENDUM_1.md` was sealed at 09:42:31Z (`3f935648…`), **after the first parser run**. It replaced an ad-hoc number regex in rule C5 with the committed checker's own `extract_tokens`, imported read-only. The first run had flagged `1703.04016` (an arXiv id) and `24` (from `B4K-24`) as new numeric tokens of PC-05a. The criterion and the value map (`2.2`) are unchanged.
- `PREREG_ADDENDUM_2.md` was sealed at 09:44:04Z (`9f8d894d…`), **before the derivation script existed**. sympy and numpy are not installed, so exact rational identity testing and pure-Python quadrature replace sympy. The verdict rule is unchanged.
- **Control-construction fixes, made after a first run, both disclosed in code comments.**
  - Successor control N5 was first built as `.replace("|", "| ")` on a line that has no `|`. That was a no-op, so the control did not exist, and the "UNEXPECTED" pass was a construction bug. It now appends one byte, and an assertion checks that the file changed.
  - Part B controls B2 and B3 first injected malformed JSON, and the checker crashed with a KeyError before printing its guard. They now use the r25 controls' exact injection shapes, and the guard line is printed.
  - No acceptance criterion or check was changed.
- My first import of `check_register.py` created a `__pycache__` file under `sim/lab/d1_register/`. I deleted it. All later runs use `-B` and `PYTHONDONTWRITEBYTECODE=1`.

## 1. Question, success and failure conditions

These are the task's conditions, copied into PREREG §1–§8 before any run.

- **Part A.** For each unit: is the defect still live? Is there a recorded, source-verified replacement? Can all the applicable units be applied together as one exact, hash-checked edit, with no change to status or scope?
- **C1A-08.** Are the stated exponents and the ratio formula right?
- **Part B.** Can the 21 tasks be accounted for additively, without breaking any checker that passes at head?

## 2. Part A: unit status (`data/lab/register_corrections_prep-t1231-8241d4/edit_spec.csv`; a second parser run is byte-identical)

| Unit | Line | Status | Source anchor | Note |
|---|---|---|---|---|
| L2V-CR:446 (B1-05) | 446 | LIVE, applicable | `prereview_defects_r2-t1228-1494b9/verdicts.csv` row line=446; items.csv agrees | `holds only at the endpoint` → `holds at the endpoint but not at every sample` |
| PC-01a (B4K-22) | 673 | LIVE, applicable | C2 r3 `PROPOSED_CORRECTIONS.md:13` | version pin `v4` |
| PC-04a (B4K-24) | 675 | LIVE, applicable | C2 r3 `:50`; items.csv DIV-3 agrees | discloses the (H1) domain-bookkeeping sketch |
| PC-08 (B4K-25) | 676 | LIVE, applicable | C2 r3 `:95`; items.csv PC-08 agrees | adds "nonzero" and the conjugation clause |
| PC-05a (B4K-28) | 679 | LIVE, applicable | C2 r3 `:68` | the only new numeric token is `2.2` (value map) |
| C1N-04 | 724 | AMBIGUOUS | items.csv C1N-04-CELL → `c1n04_xverify-t1228-9656a5/verdicts.csv:2` | a recorded wording exists, but it is an instruction ("Replace the Negative result sentence with: …"), and no exact old span is recorded |
| R24-L1424 | 1424 | NO-PROPOSAL | items.csv R24-L1424 (`NO-RECORDED-CORRECTION`) | the D1 r24 prepared block (`r24_block_proposed.md`, row r24/L1424) is an additive note-row insertion, not a replacement of line 1424, so it is outside a cell-diff package |
| C1A-08 | 511 | AMBIGUOUS (label PROPOSED-UNREVIEWED) | `c1a_b1_xverify-t1229-41a940/proposed_corrections.csv` row 3 and `persistence_xverify-t1229-1943fd/verdicts.csv` C1A08-REG | the two recorded full-cell wordings differ (rule C2). Both are consistent with the derivation. A later reviewed step must choose one |

**Consistency** (`consistency.csv`): every C1–C5 rule passes for the five LIVE units, and no two applicable units share a line. The one FAIL is C1A-08 under rule C2. No unit changes a Kind, Scope, Sources, Status or Reviews cell, and no status word is added or removed.

The five LIVE units have no recorded independent cross-provider review of their *application*. That review needs OD-017/OD-020 and the cross-provider review that backlog item 2 requires.

## 3. Dry run and successor check

- **Dry run.** It ran on a scratch copy only. It changed exactly lines 446, 673, 675, 676 and 679. The register SHA-256 was `602c821b…a88ac68` before and `db25436e…3e47e7a6` after (`dryrun_sha256.txt`, `dryrun.diff`). `approved.json` records, per line, the old and new line SHA-256, the old and new Claim-cell SHA-256, the old and new string SHA-256, and PC-05a's value-map entry `2.2`.
- **Successor check** (`successor_check.py`): PASS on (current register, dry-run copy) (`successor_check.log`). Every negative control is rejected (`controls.log`, "CONTROLS: ALL AS EXPECTED (8 cases x 2 modes)"). Each control runs once with all checks and once with the file-hash checks disabled, so the rejection is shown to come from the cell-level rules. The controls are:
  - N1 an extra edit;
  - N2 a dropped edit;
  - N3 an altered new string;
  - N4 a duplicated line;
  - N5 a modified pre-file;
  - N6 old and new swapped;
  - N7 a tampered `approved.json`.
- **Checker sweep** (`checker_sweep.txt`). These committed checkers pass at head and **fail on the dry-run register**:
  - `check_register.py`: 26 problems. That is R14, R17, R19, R23 and R32 row snapshots for the five entries, plus `B4K-28: unmapped numeric token '2.2'`.
  - `known_defects_annex-t1230-774401/build.py`: it pins the register's full SHA-256 and expects the defective strings on their lines.
  - `d1_r25-t1227-9152cc/check_applied.py`: 4 problems.

  So applying the package needs successors for all three checkers, under OD-020, together with a `2.2` value-map entry. That is expected and is the reason nothing is applied. Two more points:
  - `check_r33p.py`, invoked with `--root .` only, raises a TypeError at head (it needs `--pre`). The sweep therefore **did not exercise it**. Its rule Q10 is a full-file register pin (`docs/lab/D1_R24_REPORT.md`), so it would also be affected.
  - `run_r11_negcontrols.py` and the r21 and r25 tally checks pass on both registers.

## 4. C1A-08

**CONFIRMED.** See `C1A08_DERIVATION.md` and `c1a08_check.txt`, "C1A08_CHECK: ALL PASS".

Exponents of $(1-\alpha_b)$:

| Quantity | Exponent |
|---|---|
| $I_{f^2}$ | $-3/2$ |
| gradient integrals | $-1/2$ |
| raw interaction integral | $-3/2$ |
| coupled $(1-\alpha_b)I_{\rm int}$ | $-1/2$ |

The ratio is $M_g/M_i=1/(1+2\alpha_b\hat I_{f^2}/((1-\alpha_b)\hat E))$.

This agrees with t1229-41a940 and with the backlog. The register cell's "interaction integrals by $(1-\alpha_b)^{-1/2}$" is inaccurate for the raw integral that `AUDIT.md:81` defines. The committed $\alpha_b=0.01$ numbers reproduce to all printed digits.

## 5. Part B

- **Pin sweep before the edit** (`pin_sweep_partB.txt`).
  - Static scan: 48 committed scripts under `sim/` reference the checker or the mapping files. **None pins the SHA-256 of `check_register.py` or of any mapping file.**
  - Dynamic run: 24 scripts, run unchanged on a scratch head root and on a scratch root with the edit. **No script passes at head and fails with the edit.**
  - `check_register.py` itself goes from exit 1 to exit 0.
  - `run_r8_negcontrols.py` goes from exit 1 ("0 of 1 positive controls") to exit 0.
  - The r21 control suite goes from FAILURE to ALL DISCRIMINATE.
  - The r25 control suite is unchanged at "9 of 10 discriminate". Its i-flag control is non-discriminating both at head and with the edit.
  - Several scripts need arguments and exit with an argument error at head and with the edit alike. Those scripts were not exercised, and this is a limitation of the sweep.
  - `pin_sweep_partB.txt` was written before the edit and is not regenerated. `run_all.sh` re-runs the dynamic part after the edit: the reconstructed head checker against the current tree, with the list in `partB_scripts.txt`, written to `pin_sweep_partB_rerun.txt`. The per-script verdicts are identical to the pre-edit sweep.
- **Edit applied.**
  - `sim/lab/d1_register/review_mapping_r14.json`: `other_records` only, 21 tasks and 45 record files. Each value gives the task title, the verdict sequence per revision, the independence and providers, and the integrated flags, all read from the record files by `partb_build.py`. Each value ends "r26 applies no promotion."
  - A 12-line loader block in `check_register.py`, an exact mirror of the r13 block: the same status-rule hash guard, the no-artifact/no-entry guard and the redefinition guard. `run_all.sh` reconstructs the head checker byte-exactly by removing the block (SHA-256 `b2861fba…`).
- **Output.** `check_register_before_after.diff` shows that only the 21 FAIL lines and the RESULT line change, from FAIL (21 problems) to PASS. Statuses and R-checks are otherwise identical.
- **Controls** (`partb_controls.log`, "ALL AS REQUIRED (5 cases)"):
  - P0: the unmutated copy passes;
  - B1: removing t1228-0df755 brings back exactly that FAIL line;
  - B2 (an artifact) and B3 (an entry mapping) are rejected by the guard;
  - B4: redefining r12's t1222-d40302 is rejected.
- The records of t1231-* tasks were not accounted for, as the task requires.

## 6. Claims (classified)

| # | Statement | Kind | Evidence | Scope |
|---|---|---|---|---|
| 1 | Five units are LIVE and jointly applicable; C1N-04 is AMBIGUOUS, R24-L1424 NO-PROPOSAL, C1A-08 AMBIGUOUS | NUMERICAL_OBSERVATION | `run_all.sh` → `edit_spec.csv`, `consistency.csv` | register text at head `602c821b…` |
| 2 | The successor check passes on (head, dry run) and rejects all 7 negative controls in both modes | NUMERICAL_OBSERVATION | `successor_check.log`, `controls.log` | this check and these controls |
| 3 | Applying the package would fail `check_register.py`, `build.py` (t1230-774401) and `check_applied.py` (r25) | NUMERICAL_OBSERVATION | `checker_sweep.txt` | the checkers as committed |
| 4 | C1A-08 exponents and ratio as in §4 | DERIVATION (premises P1–P3, `C1A08_DERIVATION.md`) | `c1a08_check.txt` | spherical M-FLS with this bare-mass deformation |
| 5 | No committed script that passes at head fails with r14 | NUMERICAL_OBSERVATION | `pin_sweep_partB.txt` | the 24 scripts run, and the argument-requiring ones only as noted |
| 6 | With r14, `check_register.py` passes, with no other output change | NUMERICAL_OBSERVATION | `check_register_before_after.diff` | head tree + r14 |

## 7. Model assumptions register: C1a bare-mass model (as used in §4 only)

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Two continuous fields $(\sigma,\psi)$, M-FLS | `IMPOSED` | `AUDIT.md:60` |
| Mathematical model | $U=[(1-\alpha_b)\sigma^2+\alpha_b]\lvert\psi\rvert^2$, stationary, $\sigma_\infty=1$ | `IMPOSED` | `AUDIT.md:386`; `sim/e7_radial.cpp:457` |
| Discretization | None in the derivation. The committed data use radial finite differences, $h\in\{0.1,0.05,0.025\}$ | `COMPUTATIONAL` | `alpha_b_direct.csv` |
| Regulator / cutoff | $R\in\{80,100\}$ (committed data). The test quadrature uses $R=40$ | `COMPUTATIONAL` | same |
| Boundary conditions | $\sigma\to1$, $f\to0$ | `IMPOSED` | `AUDIT.md` §1 |
| Other numerical choices | exact rationals, 200 + 50 points, seed 20261231; Simpson, $n=20000$ | `COMPUTATIONAL` | `c1a08_scaling.py` |
| Excitation ladder X0–X5 | X0 spherical ansatz · X1 as in the C1a record · X2–X5 not assessed here | | |
| Geometric facets | flat 3+1 background `IMPOSED`; no facet is derived here | | |
| Result type | conditional construction (an exact map between branches) + derivation | | |
| Scope sentence (N3) | "This result holds for the spherical M-FLS branch under the bare-mass deformation P2, $0\le\alpha_b<1$." | | |

## 8. Open points and negative results

- **C1A-08.** Two committed wordings differ, so the reviewed application step must choose one, or a reviewer must. No wording was typed here.
- **C1N-04.** The exact old span of the recorded replacement is not recorded.
- **R24-L1424.** The only recorded text is an additive note row. Whether it belongs in a register package is an owner question (D1 r24).
- **Successors for application.** Applying Part A needs:
  - successors for R14, R17, R19, R23 and R32;
  - a `2.2` value-map entry;
  - successors for the t1230-774401 `build.py` and the r25 `check_applied.py`;
  - handling of the r33p Q10 full-file pin.

  All of these need OD-017/OD-020.
- **Repository checks.** `make verify`, `make replay-check` and `make stage0-verify` were **not run** inside this invocation. Their targets do not reference `check_register.py` or the mapping files (the Makefile has no such reference), and nothing they read was changed. The runner runs them at integration.

Reproduce everything: `sh sim/lab/register_corrections_prep-t1231-8241d4/run_all.sh data/lab/scratch/rcp/task_start.txt`. The argument is optional. Without it, the script compares the run's own start and end hashes. The publication files were identical at task start and end (`inputs_sha256_start_end.txt`).
