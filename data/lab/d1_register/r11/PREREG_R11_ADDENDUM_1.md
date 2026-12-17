# D1 r11 / D2 r17 preregistration, addendum 1 (2026-12-17): closing the t1217-27cbc0 review findings

Task: D1 r11 + D2 r17 finish (continue_from t1217-27cbc0), 2026-12-17. Author: Claude (research-author role).
`PREREG_R11.md` stays frozen (its SHA-256 `f55f6b0b…8054` still verifies). This addendum only adds. It relaxes no
rule, threshold, required phrase, forbidden pattern or control of `PREREG_R11.md` or of any earlier revision.

**Timing (self-attested, `[MODEL_ASSUMPTION]`, lab process).** This file was written, and its SHA-256 recorded in
`PREREG_R11_ADDENDUM_1.sha256`, after the two text edits A1 and A2 and the spec additions of §3, and before any
control of §4 was run or any log of this task was written. The workspace has no Git history, so the order is
self-attested.

## 1. Edits closing the review findings

- A1 (finding R2). TR §7.3: the clause "rounded to three decimals as in the stage-2b report (§4.5 gives four)" is
  replaced by "as rendered in the stage-2b report. The +0.040% is a double rounding: the stage-2b report rounds the
  underlying value first to the four decimals given in §4.5 and then rounds that rendering again, so it is not a
  direct three-decimal rounding of the underlying value (VERIFICATION.md:200 of task t1217-ccc35d)." The historical
  token +0.040% stays, because the `check_section7.py` value map binds it. No new number enters the drafts.
- A2 (finding R3). In the register's r11/B6D-35 note, the premise list is extended with the verifier's items in
  VER:126–128: the mixed $h^aL^{-b}$ terms of the first-order one-sided Robin stencil and $L_r=L_\rho-h$ under P5;
  $V\ge0$, $\kappa\ge c_{\min}L^{-1}>0$ and axisymmetry with fixed aspect ratio and $L_z>R/2$; the scattering bound
  in the verifier's form $w=e-E=O(QR^2L^{-5})$, together with $e|_{\partial\Omega}=O(QL^{-3})$, recorded as
  consequences of those conditions and not as separate premises; midplane-stress matching with an $O(RL^{-5})$
  remainder that has no logarithm. The claim cell is not edited (M5 of the prereg).
- A3 (finding R1). Governance record only. Every one of the 25 files of the inherited patch lies inside the task's
  `scope_paths`. The out-of-scope writes of t1217-27cbc0 (`sim/lab/d2_report/__pycache__/`, `sim/verify_regressions`)
  were execution side effects, not patch files, and are absent from this workspace. They are recorded as a
  governance failure of the earlier attempt for owner disposition. In this attempt Python runs as `python3 -IB`, and
  the make targets run only on a copy of the tree under `data/lab/scratch/`.

## 2. Positive control (new)

`sim/lab/d1_register/make_r11_precorrection.py` reverses every r11 draft edit by exact unique replacement and writes
the pre-correction TR and article to `data/lab/scratch/r11_precorrection/`. It passes only if both SHA-256 digests
equal the pre-edit digests recorded in `PREREG_R11.md`. PC1 runs `check_register.py --brief --r11-r34-sources <TR>
<ART>` on those files. It must exit 1 with R34 findings "says 'not re-scored'" for the TR and
"says '1.5-fold, so this is a finite-box result'" for the article.

## 3. Checker additions (additive only)

- New in-memory flag `--r11-r34-sources TR ART` (positive control only; nothing is written).
- `value_map_r11.json`: P1 additionally requires "The +0.040% is a double rounding" and "not a direct three-decimal
  rounding of the underlying value". The superseded explanation `rounded to three decimals as in the stage-2b report`
  is added to `forbidden_re`.
- `review_mapping_r11.json`: r11/B6D-35 additionally requires "mixed $h^aL^{-b}$ terms", "$L_r=L_\rho-h$",
  "(VER:126)", "$V\ge0$", "$\kappa\ge c_{\min}L^{-1}>0$", "and axisymmetry", "(VER:127)", "$w=e-E=O(QR^2L^{-5})$",
  "are consequences of these conditions, not separate premises" and "VER:128)".

## 4. Negative controls added (each must exit 1 with the named text)

- NC11 `b6d33_promote`: `--r11-promote B6D-33 REVIEWED-CROSS-PROVIDER` (a B6D-29…37 promotion) → R32.
- NC12 `b6d35_drop_axisymmetry`: ", and axisymmetry" removed from the B6D-35 note → R33 "lacks 'and axisymmetry'".
- NC13 `tr73_rounding_revert`: the A1 sentence reverted to the superseded explanation → R34 "says 'rounded to three
  decimals as in the stage-2b report'".
- NC14 `b6d37_promote`: `--r11-promote B6D-37 REVIEWED-CROSS-PROVIDER` → R32.

Runner: `python3 -IB sim/lab/d1_register/run_r11_addendum1_controls.py`, logs
`data/lab/d1_register/r11/check_r11a1_*.log`. The ten `PREREG_R11.md` controls are rerun unchanged in intent. The
only change is in NC9 (`b6d35_drop_premise_p5`): its search string follows the A2 note text (`; P5 ($h$-step taken
first), which includes` → `; which includes`). Its expected failure text is unchanged.

## 5. Manifest

`data/lab/d1_register/r11/SHA256SUMS.txt` lists the SHA-256 of the LF bytes of every file in `r11/` except itself.
