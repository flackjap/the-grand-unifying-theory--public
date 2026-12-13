# D2 r9 preregistration — margin versus stated error budget (Section 8)

Frozen 2026-12-13 (UTC ~11:00) before `sim/lab/d2_report/section8_margins.py` extracted any value. SHA-256 in `PREREG.sha256.txt`.

**Disclosure (not blind).** The author chose the items after reading Sections 3, 4 and 7 of the draft and the cited register rows, and those quote the values. What is frozen here, before the script runs, is the item list, the locators, the budget-figure assignment and the classification rule. The script reads every number from the committed file and line named below, and the labels are whatever the frozen rule gives.

Scope: classical M-FLS model and its implementations only, on the stated grids, boxes, boundary conditions and tolerances (MODEL_ASSUMPTION; neutrality N3). Nothing here concerns the foundational Dynamic-Space Hypothesis. The audit labels robustness only. It never changes, re-scores or softens a registered verdict.

## Classification rule (frozen)

1. Value $v$ and cutoff $c$ are read from the locators. If `absvalue` is set, $v\to|v|$. The margin is $m=|v-c|$, in the units of the comparison (pp for percentage quantities).
2. A **budget figure** is an error or sensitivity figure that a committed artifact states for the same quantity, on the same cell or setting or on a set that contains it. Kinds:
   - `G`: grid-ladder difference (difference between adjacent stated rungs of an $h$ or spacing ladder).
   - `S`: solver-cap or stopping-rule difference (change between a capped and a stopping-rule solve). It is empirical and **not an algebraic error bound** (B6D-09, B6D-11).
   - `P`: print, rounding or re-assembly resolution.
   - `L`: box-scale difference (adjacent box scales at the same $h$ and exterior condition).
   - `F`: fitted extrapolation uncertainty.
   - `R`: precision-setting sensitivity (empirical, not certified). This is supplementary.
   - `X`: exterior-condition difference (origin-centred versus two-centre; neither is selected, B6D-19). This is supplementary.
   Ops: `num` (one captured number × `scale`), `absdiff` (|a−b| of two captures × `scale`), `rel` (capture × |v|), `csvdiff` (|col(row1) − col(row2)| × scale), `c1a_hfloor` (in `convergence.csv` at α_b = 0: the ω with the largest `dev_ratio` at h = 0.01, then |dev(0.01) − dev(0.02)| at that ω).
3. **Primary label** (the label of record). Let $B$ be the maximum of the item's figures of kinds G, S, P, L, F, which are the kinds the task names.
   - No such figure: `NO-BUDGET-STATED` (a documentation gap, not a failure).
   - $m>B$: `MARGIN-EXCEEDS-STATED-BUDGET`.
   - $m\le B$: `MARGIN-WITHIN-STATED-BUDGET` (not robust at the stated budget; not a refutation).
4. **Supplementary label** (informational, same thresholds): $B'$ is the maximum over all kinds, including R and X.
5. A figure that cannot be converted into the units of $v$ is not used. Examples are the SOR max-update tolerance 1e-11 and the minK tolerance rules when they serve as cutoffs. It is not counted as a budget either.
6. A locator whose regex does not match is an operational failure of the script (exit 1). It is never a label.
7. The minK rules (OD-005) appear as two separate items with the same value, and neither rule is adopted.

## Items (frozen; at most 30; machine-readable block below is authoritative)

```json
[
 {"id":"I01","sec":"3.4, 7.8","reg":"B1-04","q":"B1 endpoint core-charge change (%) < 0.003","verdict":"holds (endpoint)",
  "v":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":292,"re":": ([0-9.]+)% from the archived"},
  "c":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":292,"re":"historical ([0-9.]+)% bound"},
  "b":[{"k":"G","op":"num","f":"publication/2026-12/CLAIMS_REGISTER.md","l":297,"re":"then ([0-9.e-]+) percentage points","d":"B1-09 last spacing refinement, endpoint"}]},
 {"id":"I02","sec":"3.4, 7.8","reg":"B1-05","q":"B1 max core-charge excursion (%) vs 0.003","verdict":"historical bound fails (max excursion)",
  "v":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":293,"re":"value: ([0-9.]+)% over the nine"},
  "c":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":293,"re":"exceed ([0-9.]+)%"},
  "b":[{"k":"G","op":"num","f":"publication/2026-12/CLAIMS_REGISTER.md","l":297,"re":"maximum excursion shifts by [0-9.e-]+ and ([0-9.e-]+)\\.","d":"B1-09 last spacing refinement, max excursion"}]},
 {"id":"I03","sec":"3.4, 7.8","reg":"B1-03","q":"|Q_init - 69.584| vs rounding tolerance","verdict":"historical figure not reproduced",
  "v":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":291,"re":"differs from 69.584 by ([0-9.]+)"},
  "c":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":291,"re":"rounding tolerance of ([0-9.]+)"},
  "b":[]},
 {"id":"I04","sec":"3.5","reg":"B2-01","q":"B2 max relative deviation from six historical rows vs 0.5%","verdict":"reproduced (target met)",
  "v":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":308,"re":"maximum relative deviation of ([0-9.e-]+)"},
  "c":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":308,"re":"target ([0-9.]+)%","scale":0.01},
  "b":[]},
 {"id":"I05","sec":"3.5","reg":"B2-02","q":"B2 largest computed E/Q vs 1 (uppermost point)","verdict":"E/Q<1 holds as computed",
  "v":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":309,"re":"largest computed value is \\$E/Q=([0-9.]+)\\$"},
  "c":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":309,"re":"\\$E/Q<(1)\\$"},
  "b":[]},
 {"id":"I06","sec":"3.5","reg":"B2-03","q":"B2 smallest 1-E/Q on [0.22,0.95] vs 0","verdict":"E/Q<1 holds as computed",
  "v":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":310,"re":"\\$1-E/Q=([0-9.]+)\\$"},
  "c":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":309,"re":"\\$E/Q<1\\$ and \\$E/Q>\\\\tilde\\\\omega\\$ hold","literal":0},
  "b":[{"k":"R","op":"num","f":"data/lab/b2_summary.txt","l":310,"re":"E/Q\\(abs\\) ([0-9.e-]+)","d":"b2_prec interval band, 'tight' variant (largest of the four, :307-310)"}]},
 {"id":"I07","sec":"3.5","reg":"B2-04","q":"B2 least negative dQ/domega on [0.22,0.95] vs 0","verdict":"dQ/domega<0 as computed",
  "v":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":311,"re":"least negative sampled value is (-[0-9.]+)"},
  "c":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":311,"re":"is negative at all 880","literal":0},
  "b":[{"k":"R","op":"rel","f":"publication/2026-12/CLAIMS_REGISTER.md","l":311,"re":"at most ([0-9.e-]+) \\(relative\\)","d":"B2-04 precision sensitivity, omega>=0.21"}]},
 {"id":"I08","sec":"3.5","reg":"B2-20","q":"B2 coarse-pool K_max vs required 1","verdict":"global slope test fails",
  "v":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":327,"re":"K_\\{\\\\max\\}=([0-9.]+)"},
  "c":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":327,"re":"below the required \\$([0-9.]+)\\$"},
  "b":[]},
 {"id":"I09","sec":"3.6","reg":"B4S-03","q":"B4s largest Re lambda vs GROWING threshold","verdict":"no resolved growing mode (INCONCLUSIVE binding)",
  "v":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":447,"re":"largest computed Re λ is ([0-9.e-]+)"},
  "c":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":447,"re":"Re λ ≥ ([0-9.e-]+)"},
  "b":[]},
 {"id":"I10","sec":"3.6","reg":"B4S-05","q":"B4s smallest min K_1 vs 0","verdict":"discrete K_1 positive definite",
  "v":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":449,"re":"ranges from ([0-9.e-]+) \\(at"},
  "c":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":449,"re":"smallest eigenvalue of \\$K_l\\$ is positive","literal":0},
  "b":[]},
 {"id":"I11","sec":"3.15, 7.4","reg":"B4K-03","q":"B4k re-assembly Delta at (0.474,0.2,40) vs step-1 rule 1e-8","verdict":"UNCERTIFIED",
  "v":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":489,"re":"\\$\\\\Delta\\$ = ([0-9.e-]+) against"},
  "c":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":489,"re":"against the pre-registered ([0-9.e-]+),"},
  "b":[{"k":"P","op":"num","f":"publication/2026-12/CLAIMS_REGISTER.md","l":489,"re":"below the ([0-9.e-]+) print resolution","d":"B4K-03 print resolution of the stored field"}]},
 {"id":"I12","sec":"3.15, 7.4","reg":"B4K-09","q":"B4k Delta at (0.30,0.1,60) vs step-1 rule 1e-8","verdict":"holds under step-1 rule",
  "v":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":495,"re":"only \\(0.30,0.1,60\\) holds \\(\\$\\\\Delta\\$ = ([0-9.e-]+)\\)"},
  "c":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":490,"re":"step-1 rule \\(([0-9.e-]+)\\)"},
  "b":[]},
 {"id":"I13","sec":"3.15","reg":"B4K-13","q":"largest |Delta minK| (12 settings) vs prospective tolerance","verdict":"holds under prospective rule (not adopted)",
  "v":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":499,"re":"is ([0-9.e-]+), against"},
  "c":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":499,"re":"prospective tolerance of ([0-9.e-]+)\\."},
  "b":[]},
 {"id":"I14","sec":"3.15","reg":"B4K-13","q":"largest |Delta minK| (12 settings) vs step-1 rule 1e-8","verdict":"fails under step-1 rule (not adopted)",
  "v":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":499,"re":"is ([0-9.e-]+), against"},
  "c":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":490,"re":"step-1 rule \\(([0-9.e-]+)\\)"},
  "b":[]},
 {"id":"I15","sec":"4.3","reg":"B6C-02","q":"B6c test (a) largest |Fcorr/FN-1| (%) capped, G_r52 R0=36, vs 2","verdict":"PASS (capped; does not survive B6D-05)",
  "v":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":409,"re":"is ([0-9.]+)%, at grid"},
  "c":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":409,"re":"threshold ([0-9.]+)%\\)"},
  "b":[{"k":"S","op":"absdiff","f":"publication/2026-12/CLAIMS_REGISTER.md","l":512,"re":"is ([0-9.]+)% capped and ([0-9.]+)% converged","d":"B6D-05 capped vs converged at the same cell"},
       {"k":"S","op":"num","f":"publication/2026-12/CLAIMS_REGISTER.md","l":515,"re":"\\$X_2\\$ by at most ([0-9.]+) pp","d":"B6D-08 cap effect on X1, X2 (stage 2a)"}]},
 {"id":"I16","sec":"4.4, 7.2","reg":"B6D-04","q":"stage 2a max |X1-1| (%) vs 1 (origin-centred)","verdict":"bound HOLDS",
  "v":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":511,"re":"Maxima: ([0-9.]+)% against 1%"},
  "c":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":511,"re":"Maxima: [0-9.]+% against ([0-9.]+)%"},
  "b":[{"k":"S","op":"num","f":"publication/2026-12/CLAIMS_REGISTER.md","l":515,"re":"\\$X_2\\$ by at most ([0-9.]+) pp","d":"B6D-08 cap effect on X1"},
       {"k":"X","op":"num","f":"publication/2026-12/CLAIMS_REGISTER.md","l":547,"re":"\\$X_1\\$ by [0-9.]+ to ([0-9.]+) pp","d":"B6D-17 max exterior-condition change of X1 over binding cells"}]},
 {"id":"I17","sec":"4.4, 7.2","reg":"B6D-04","q":"stage 2a max |X2-1| (%) vs 1.1 (origin-centred)","verdict":"bound HOLDS",
  "v":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":511,"re":"against 1%, ([0-9.]+)% against 1\\.1%"},
  "c":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":511,"re":"against 1%, [0-9.]+% against ([0-9.]+)%"},
  "b":[{"k":"S","op":"num","f":"publication/2026-12/CLAIMS_REGISTER.md","l":515,"re":"\\$X_2\\$ by at most ([0-9.]+) pp","d":"B6D-08 cap effect on X2"},
       {"k":"X","op":"num","f":"publication/2026-12/CLAIMS_REGISTER.md","l":547,"re":"\\$X_2\\$ by [0-9.]+ to ([0-9.]+) pp","d":"B6D-17 max exterior-condition change of X2"}]},
 {"id":"I18","sec":"4.4, 7.2","reg":"B6D-04","q":"stage 2a max |X3-1| (%) vs 1.9 (origin-centred)","verdict":"bound HOLDS",
  "v":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":511,"re":"against 1\\.1%, ([0-9.]+)% against 1\\.9%"},
  "c":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":511,"re":"against 1\\.1%, [0-9.]+% against ([0-9.]+)%"},
  "b":[{"k":"S","op":"num","f":"publication/2026-12/CLAIMS_REGISTER.md","l":515,"re":"\\$X_3\\$ by at most ([0-9.]+) pp","d":"B6D-08 cap effect on X3"},
       {"k":"X","op":"num","f":"publication/2026-12/CLAIMS_REGISTER.md","l":547,"re":"\\$X_3\\$ by [0-9.]+ to ([0-9.]+) pp","d":"B6D-17 max exterior-condition change of X3"}]},
 {"id":"I19","sec":"4.4, 7.2","reg":"B6D-05","q":"|X1-1| (%) converged, G_r52 R0=36, vs 2 (origin-centred)","verdict":"test (a) FAILS",
  "v":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":512,"re":"capped and ([0-9.]+)% converged"},
  "c":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":512,"re":"\\(threshold ([0-9.]+)%\\)"},
  "b":[{"k":"S","op":"absdiff","f":"publication/2026-12/CLAIMS_REGISTER.md","l":512,"re":"is ([0-9.]+)% capped and ([0-9.]+)% converged","d":"B6D-05 capped vs converged at the same cell"},
       {"k":"S","op":"num","f":"publication/2026-12/CLAIMS_REGISTER.md","l":515,"re":"\\$X_2\\$ by at most ([0-9.]+) pp","d":"B6D-08 cap effect on X1"},
       {"k":"X","op":"absdiff","f":"publication/2026-12/CLAIMS_REGISTER.md","l":553,"re":"is ([0-9.]+)% under the origin-centred condition \\(FAIL, B6D-05\\) and (-?[0-9.]+)% under","d":"B6D-23 exterior-condition change at the same cell"}]},
 {"id":"I20","sec":"4.5","reg":"B6D-14","q":"origin/two-centre boundary residual ratio vs 10","verdict":"discriminating control PASS",
  "v":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":544,"re":"residual is ([0-9.]+) times"},
  "c":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":544,"re":"threshold ([0-9.]+)\\)"},
  "b":[]},
 {"id":"I21","sec":"4.5","reg":"B6D-15","q":"stage 2b max |X1-1| (%) vs 1 (two-centre)","verdict":"bound HOLDS",
  "v":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":545,"re":"maxima ([0-9.]+)% and"},
  "c":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":545,"re":"\\\\le([0-9.]+)\\\\%\\$ and"},
  "b":[{"k":"X","op":"num","f":"publication/2026-12/CLAIMS_REGISTER.md","l":547,"re":"\\$X_1\\$ by [0-9.]+ to ([0-9.]+) pp","d":"B6D-17 max exterior-condition change of X1"}]},
 {"id":"I22","sec":"4.5","reg":"B6D-15","q":"stage 2b max |X2-1| (%) vs 1.1 (two-centre)","verdict":"bound HOLDS",
  "v":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":545,"re":"maxima [0-9.]+% and ([0-9.]+)%"},
  "c":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":545,"re":"\\\\le([0-9.]+)\\\\%\\$ \\*\\*HOLD"},
  "b":[{"k":"X","op":"num","f":"publication/2026-12/CLAIMS_REGISTER.md","l":547,"re":"\\$X_2\\$ by [0-9.]+ to ([0-9.]+) pp","d":"B6D-17 max exterior-condition change of X2"}]},
 {"id":"I23","sec":"4.5, 7.2","reg":"B6D-16","q":"stage 2b |X3-1| (%) G_h16 R0=24 vs 1.9 (two-centre)","verdict":"BOUND-FAILS (finite-box)",
  "v":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":546,"re":"G_h16 ([0-9.]+)%"},
  "c":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":546,"re":"le([0-9.]+)\\\\%\\$ \\*\\*FAILS"},
  "b":[{"k":"G","op":"absdiff","f":"publication/2026-12/CLAIMS_REGISTER.md","l":546,"re":"G_h16 ([0-9.]+)% and G_ref ([0-9.]+)%","d":"h-ladder rung G_ref -> G_h16 (B6D-16 values)"},
       {"k":"L","op":"csvdiff","f":"data/lab/b6d/stage2d/ladder.csv","rows":[["grid","S100_H16","bc","two"],["grid","S125_H16","bc","two"]],"col":"X3","scale":100,"d":"stage 2d box scale s=1 -> 1.25 at h=0.16, two-centre"},
       {"k":"X","op":"num","f":"publication/2026-12/CLAIMS_REGISTER.md","l":563,"re":"at \\$h=0.16\\$ is ([0-9.]+),","d":"B6D-33 exterior-condition gap at h=0.16, s=1"}]},
 {"id":"I24","sec":"4.5, 7.2","reg":"B6D-16","q":"stage 2b |X3-1| (%) G_ref R0=24 vs 1.9 (two-centre)","verdict":"BOUND-FAILS (finite-box)",
  "v":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":546,"re":"and G_ref ([0-9.]+)%"},
  "c":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":546,"re":"le([0-9.]+)\\\\%\\$ \\*\\*FAILS"},
  "b":[{"k":"G","op":"absdiff","f":"publication/2026-12/CLAIMS_REGISTER.md","l":546,"re":"G_h16 ([0-9.]+)% and G_ref ([0-9.]+)%","d":"h-ladder rung G_ref -> G_h16"},
       {"k":"G","op":"absdiff","f":"publication/2026-12/CLAIMS_REGISTER.md","l":546,"re":"G_ref ([0-9.]+)%\\. The other.*?give ([0-9.]+)% \\(G_h32\\)","d":"h-ladder rung G_h32 -> G_ref"},
       {"k":"L","op":"csvdiff","f":"data/lab/b6d/stage2d/ladder.csv","rows":[["grid","S100_H25","bc","two"],["grid","S125_H25","bc","two"]],"col":"X3","scale":100,"d":"stage 2d box scale s=1 -> 1.25 at h=0.25, two-centre"},
       {"k":"X","op":"num","f":"publication/2026-12/CLAIMS_REGISTER.md","l":563,"re":"at \\$h=0.25\\$: ([0-9.]+),","d":"B6D-33 exterior-condition gap at h=0.25, s=1"}]},
 {"id":"I25","sec":"4.5","reg":"B6D-22","q":"smallest two-centre margin, test (c), G_r52 R0=24: X3-1 (%) vs 2","verdict":"PASS (two-centre)",
  "v":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":552,"re":"\\$X_3-1\\$ = ([0-9.]+)% against"},
  "c":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":552,"re":"% against ([0-9.]+)%\\."},
  "b":[]},
 {"id":"I26","sec":"4.5","reg":"B6D-23","q":"|X1-1| (%) two-centre, G_r52 R0=36, vs 2","verdict":"PASS (two-centre)",
  "absvalue":true,
  "v":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":553,"re":"and (-?[0-9.]+)% under the two-centre"},
  "c":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":553,"re":"threshold ([0-9.]+)%\\."},
  "b":[{"k":"X","op":"absdiff","f":"publication/2026-12/CLAIMS_REGISTER.md","l":553,"re":"is ([0-9.]+)% under the origin-centred condition \\(FAIL, B6D-05\\) and (-?[0-9.]+)% under","d":"B6D-23 exterior-condition change at the same cell"}]},
 {"id":"I27","sec":"4.5, 7.2","reg":"B6D-30","q":"stage 2d two-centre x_inf-1 (pp) vs 1.9 at R0=24","verdict":"UNDECIDED",
  "v":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":560,"re":"two-centre \\$x\\^\\\\infty-1\\$ = ([0-9.]+) pp"},
  "c":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":560,"re":"intervals contain ([0-9.]+)%"},
  "b":[{"k":"F","op":"num","f":"publication/2026-12/CLAIMS_REGISTER.md","l":560,"re":"two-centre \\$x\\^\\\\infty-1\\$ = [0-9.]+ pp with \\$U\\$ = ([0-9.]+) pp","d":"B6D-30 fitted uncertainty U (two-centre)"}]},
 {"id":"I28","sec":"4.5, 7.2","reg":"B6D-30","q":"stage 2d origin-centred x_inf-1 (pp) vs 1.9 at R0=24","verdict":"UNDECIDED",
  "v":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":560,"re":"origin-centred \\$x\\^\\\\infty-1\\$ = ([0-9.]+) pp"},
  "c":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":560,"re":"intervals contain ([0-9.]+)%"},
  "b":[{"k":"F","op":"num","f":"publication/2026-12/CLAIMS_REGISTER.md","l":560,"re":"origin-centred \\$x\\^\\\\infty-1\\$ = [0-9.]+ pp with \\$U\\$ = ([0-9.]+) pp","d":"B6D-30 fitted uncertainty U (origin-centred)"}]},
 {"id":"I29","sec":"4.12","reg":"C1A-03","q":"C1a largest |4piC/E-1| at finest grid vs 5e-12","verdict":"below stated bound",
  "v":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":353,"re":"largest value ([0-9.e-]+)\\)"},
  "c":{"f":"publication/2026-12/CLAIMS_REGISTER.md","l":353,"re":"<([0-9.]+)\\\\times10\\^\\{-12\\}","scale":1e-12},
  "b":[{"k":"G","op":"c1a_hfloor","f":"data/lab/c1_virial/convergence.csv","col":"dev_ratio","d":"last refinement h=0.02 -> 0.01 at the omega of the largest h=0.01 deviation"}]}
]
```
