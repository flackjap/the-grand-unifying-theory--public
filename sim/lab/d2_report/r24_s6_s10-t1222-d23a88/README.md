# D2 r24 with D1 r17 (task t1222-d23a88): re-check, checker and negative controls

Correction-only revision of technical report §§6.3–6.6, §10.4, §10.5 and the header log, and of the register's dated notes (D1 r17 revision note; r17 per-entry notes for E2S-04, E2S-06, E2S-07, E2S-08). Report: `docs/lab/D2_R24_REPORT.md`. Pre-registration: `data/lab/d2_report/r24_s6_s10-t1222-d23a88/PREREG.md` and `PREREG.sha256.txt` (written before any edit).

All commands run from the repository root, standard library only.

```sh
# 1. independent re-check of the audit findings against committed data (no new physics computation)
python3 -I sim/lab/d2_report/r24_s6_s10-t1222-d23a88/recheck.py > data/lab/d2_report/r24_s6_s10-t1222-d23a88/recheck.log

# 2. edit checker (v1). BASE_* are the pre-edit files (main before this task); their SHA-256 must equal
#    the entries for publication/2026-12/{TECHNICAL_REPORT,CLAIMS_REGISTER}.md in PREREG.sha256.txt.
#    e.g. git show <pre-task main>:publication/2026-12/TECHNICAL_REPORT.md > $LAB_SCRATCH/base_report.md
CHECK_R24_FIELDLOG=data/lab/d2_report/r24_s6_s10-t1222-d23a88/register_fields.log \
python3 -I sim/lab/d2_report/r24_s6_s10-t1222-d23a88/check_r24.py \
    --base-report $BASE_REPORT --base-register $BASE_REGISTER \
    > data/lab/d2_report/r24_s6_s10-t1222-d23a88/check.log

# 3. negative controls: clean copy must PASS; injected status change (C1), out-of-section edit (C2),
#    corrupted number (C3) and a relabelled frozen verdict in a claim cell (C1) must each FAIL
python3 -I sim/lab/d2_report/r24_s6_s10-t1222-d23a88/run_controls_r24.py $BASE_REPORT $BASE_REGISTER \
    > data/lab/d2_report/r24_s6_s10-t1222-d23a88/negative_controls.log
```

Checker rules: C0 base hashes; C1 register entry rows (ID, Kind, Status, Reviews and all other cells) unchanged, no entry added or deleted; C2 report changes confined to the header log, §§6.3–6.6, §§10.4–10.5, register changes confined to the inserted D1 r17 note and the appended r17 per-entry notes; C3 value map (31 quoted numbers recomputed from their committed data files); C4 G7-2c row unchanged; C5 the §10.4 heading keeps its line number, so existing `TECHNICAL_REPORT.md:<line>` locators (all above §10.4) stay valid.

The existing checkers were run unmodified; their before/after summary is in `data/lab/d2_report/r24_s6_s10-t1222-d23a88/existing_checkers.log`.

## Revision 1 (review R1–R4)

```sh
python3 -I sim/lab/d2_report/r24_s6_s10-t1222-d23a88/boostmap_check.py > data/lab/d2_report/r24_s6_s10-t1222-d23a88/boostmap_check.log
CHECK_R24_FIELDLOG=$LAB_SCRATCH/fields_v2.log python3 -I sim/lab/d2_report/r24_s6_s10-t1222-d23a88/check_r24.py \
    --base-report $BASE_REPORT --base-register $BASE_REGISTER > data/lab/d2_report/r24_s6_s10-t1222-d23a88/check_v2.log
python3 -I sim/lab/d2_report/r24_s6_s10-t1222-d23a88/run_controls_r24.py $BASE_REPORT $BASE_REGISTER [approx-report-base] \
    > data/lab/d2_report/r24_s6_s10-t1222-d23a88/negative_controls_v2.log
```
check_r24 v2 adds C6. Every numeric token r24 wrote must be either recomputed through the value map or listed in `c6_declared_literals.json`. In this workspace the base report was an approximate reconstruction (the original G3 row text is absent), so C0 fails for the report base and the controls were run with `approx-report-base`. With exact bases from main, the clean run must PASS and the controls run without the third argument.

## Revision 2 (review of revision 1, R1-R4)

```sh
D=data/lab/d2_report/r24_s6_s10-t1222-d23a88; S=sim/lab/d2_report/r24_s6_s10-t1222-d23a88
# bases: exact register (hash = PREREG); approximate report (G3 row placeholder; the pre-task G3 row is not in this workspace)
python3 -I $S/recon_base_register.py $LAB_SCRATCH/w/base_register.md
python3 -I $S/recon_base_report_approx.py $LAB_SCRATCH/w/base_report.md
python3 -I $S/check_r24.py --base-report $LAB_SCRATCH/w/base_report.md --base-register $LAB_SCRATCH/w/base_register.md > $D/check_v3.log
python3 -I $S/run_controls_r24.py $LAB_SCRATCH/w/base_report.md $LAB_SCRATCH/w/base_register.md approx-report-base > $D/negative_controls_v3.log
```

check_r24 v3: C6 examines the full text of every changed line, so it no longer depends on the base text. Every changed line must be declared in `c6_declared_literals.json` (with `r24` and `pre_r24` token lists and reasons), and every declared line must be changed. C7a checks each ensemble size against the clause that names its ensemble and against the data. C7b checks beta, D, the phase, the boost map and the rectangles of E2S-07 against the executable. The controls (13) add an ensemble swap (C7a), `L/3` changed to `L/9` (C7b), a reversed map (C7b), a changed pre-r24 value (C6), and a base-independence control. **With the exact pre-task bases** (for example `git show <pre-task main>:publication/2026-12/TECHNICAL_REPORT.md`), run both commands without the approximate base and without `approx-report-base`: the checker must PASS, and the controls must give 13/13.


## Revision 3 (review of revision 2, R1-R3)

```sh
D=data/lab/d2_report/r24_s6_s10-t1222-d23a88; S=sim/lab/d2_report/r24_s6_s10-t1222-d23a88
python3 -I $S/recon_base_register.py $LAB_SCRATCH/w/base_register.md
python3 -I $S/recon_base_report_approx.py $LAB_SCRATCH/w/base_report.md
python3 -I $S/check_r24.py --base-report $LAB_SCRATCH/w/base_report.md --base-register $LAB_SCRATCH/w/base_register.md > $D/check_v4.log
python3 -I $S/run_controls_r24.py $LAB_SCRATCH/w/base_report.md $LAB_SCRATCH/w/base_register.md approx-report-base > $D/negative_controls_v4.log
```

check_r24 v4 adds C8 (ordered attribution). Each attributed value is extracted through a pattern that fixes its clause and position, and the ordered tuple must equal the one recomputed from the data:
- the E2-2a f quantiles (d=2,3,4) and the full-precision d=4 quantile;
- the frozen K=400 and independent K=200 paired z values, bound to the zero or finite target and to the verdict word of the |z| <= 3 rule (the rule is first validated against all 42 recorded labels);
- the K=400 and K=200 continuum triples;
- the G3 completed setting (phase with timed_out False, binding items IDENTICAL) versus the killed/open setting (timed_out True).

The controls (18) add the reviewer's three permutations (quantiles, paired z, G3 settings) and two further swaps (frozen paired z, r17/E2S-06 verdict words), each expected to fail C8. With the exact pre-task bases, run both commands without the approximate base and without `approx-report-base`: the checker must PASS and the controls must give 18/18.


## Revision 4 (task t1222-c2141f; review of revision 3, R1-R4)

```sh
D=data/lab/d2_report/r24_s6_s10-t1222-d23a88; S=sim/lab/d2_report/r24_s6_s10-t1222-d23a88
python3 -I $S/recon_base_register.py $LAB_SCRATCH/w/base_register.md
python3 -I $S/recon_base_report_approx.py $LAB_SCRATCH/w/base_report.md
CHECK_R24_FIELDLOG=$LAB_SCRATCH/w/fields_v5.log python3 -I $S/check_r24.py --base-report $LAB_SCRATCH/w/base_report.md --base-register $LAB_SCRATCH/w/base_register.md > $D/check_v5.log
cmp $LAB_SCRATCH/w/fields_v5.log $D/register_fields.log   # column invariance: identical
python3 -I $S/run_controls_r24.py $LAB_SCRATCH/w/base_report.md $LAB_SCRATCH/w/base_register.md approx-report-base > $D/negative_controls_v5.log
python3 -I $S/rules_v5.py $LAB_SCRATCH/w/base_report.md $LAB_SCRATCH/w/base_register.md > $D/attribution_controls_rules_v5.log
```

check_r24 v5 adds C8d. On the report E2S-07 derivation line, the means quoted for the massive wave at rest and boosted, and the continuum, must equal the mass_rest and mass_boost rows of `section6/e2_3_quadrature.csv` in that order, at 7, 7 and 4 decimals. They are also cross-checked against the audit 2048-panel Simpson row. The register r17/E2S-07 Simpson pair must equal that row at 8 decimals. C8 also prints the label split: 21 frozen plus 21 audit labels over the same 21 IDs. The controls (20) add the reviewer's rest/boost reversal and the register-pair reversal. With the exact pre-task bases, run without the approximate base and without `approx-report-base`: the checker must PASS and the controls must give 20/20.
