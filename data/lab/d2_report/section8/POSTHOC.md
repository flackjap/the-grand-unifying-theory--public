# Section 8 audit — post-hoc side readings (D2 r9, revision 1)

**Disclosure.** This file is **not** part of the preregistration. It was written in revision 1, after all values, margins and labels of `table.csv` had been seen, to answer review findings F1, F2 and F3 of the same-provider review of D2 r9. The frozen item list, rule and labels of record in `PREREG.md` (SHA-256 108fb1763352729b8af732b7ef1187ee84640b000ab2df8c53c7ed106f10193a) and `table.csv` are unchanged. The readings below are side readings shown next to the labels of record. They do not replace those labels, and they change, re-score or soften no registered verdict.

Scope: classical M-FLS model and its implementations only, on the stated grids, boxes, exterior conditions and tolerances (MODEL_ASSUMPTION; neutrality N3). Nothing here concerns the foundational Dynamic-Space Hypothesis.

## Readings

- **PH-A (F1, applicability of S to converged values).** For items whose value is a converged (stopping-rule) value, drop every budget figure of kind `S`. Reason: the S figures are capped-versus-converged moves, which describe the capped solve. The stage-2 preregistration of the bound verdicts assigns $r_k=0$ to converged cells (`research/track-b/B6d-two-body-solver-control/PREREG_STAGE2.md:107`), and `REPORT_STAGE2.md:116` records that all 12 binding cells are converged. Items: I16, I17, I18, I19. I15 (B6C-02) is a capped value, so S stays applicable there and it is not re-read.
- **PH-B (F2, per-setting print-resolution allowance for B4k $\Delta$ values).** Add a figure of kind `P` equal to half a printed unit of the stored `minK` at the item's setting. The committed per-setting prospective tolerance is $\tfrac12u(\text{stored})+10^{-8}$ (`research/track-b/B4k-krein-index/PREREG_STEP3.md:82`, `research/track-b/B4k-krein-index/B4S_CONSISTENCY_AUDIT.md:86`). The half unit is therefore the committed column `minK_tol_prosp` minus the committed $10^{-8}$ term. This is arithmetic on two stated figures, not an estimate. Items: I12 at (0.30,0.1,60) (`data/lab/b4k/step3b/dual_tolerance.csv`), and I13 and I14 at the setting of the largest $\lvert\Delta\min K\rvert$, 4.270e-8 at (0.70,0.2,40) (`data/lab/b4k/audit/dual_tolerance.csv`). Caveat for I13: its cutoff, the prospective tolerance, already contains this half unit, so the P figure is counted on both sides of that comparison.
- **PH-C (F3, C1A-03).** The cutoff $5\times10^{-12}$ is a descriptive upper envelope written after the data were computed (`research/track-c/C1-virial-identity/AUDIT.md:700`), not a pre-registered cutoff. Its margin therefore carries no robustness information. The truncation-radius sensitivity stated at `AUDIT.md:695` ($\le5\times10^{-12}$ across $R$ at $h=0.02$, kind `L`) was omitted from the frozen budget list and is added here. Item: I29.

The labels use the frozen rule of `PREREG.md` (primary kinds G, S, P, L, F; $m>B$ EXCEEDS, $m\le B$ WITHIN, no figure NO-BUDGET-STATED).

```json
[
 {"id":"I16","reading":"PH-A","drop_kinds":["S"],"add":[]},
 {"id":"I17","reading":"PH-A","drop_kinds":["S"],"add":[]},
 {"id":"I18","reading":"PH-A","drop_kinds":["S"],"add":[]},
 {"id":"I19","reading":"PH-A","drop_kinds":["S"],"add":[]},
 {"id":"I12","reading":"PH-B","drop_kinds":[],"add":[
   {"k":"P","op":"csvminus","f":"data/lab/b4k/step3b/dual_tolerance.csv","rows":["step","3b","omega","0.3","h","0.1","r_max","60.0"],"col":"minK_tol_prosp",
    "minus":{"f":"research/track-b/B4k-krein-index/B4S_CONSISTENCY_AUDIT.md","l":86,"re":"plus \\$10\\^\\{(-?[0-9]+)\\}\\$","pow10":true},
    "d":"half printed unit of stored minK at (0.30,0.1,60) = minK_tol_prosp - 1e-8"}]},
 {"id":"I13","reading":"PH-B","drop_kinds":[],"add":[
   {"k":"P","op":"csvminus","f":"data/lab/b4k/audit/dual_tolerance.csv","rows":["step","2","omega","0.7","h","0.2","r_max","40.0"],"col":"minK_tol_prosp",
    "minus":{"f":"research/track-b/B4k-krein-index/B4S_CONSISTENCY_AUDIT.md","l":86,"re":"plus \\$10\\^\\{(-?[0-9]+)\\}\\$","pow10":true},
    "d":"half printed unit of stored minK at (0.70,0.2,40) = minK_tol_prosp - 1e-8; cutoff already contains it"}]},
 {"id":"I14","reading":"PH-B","drop_kinds":[],"add":[
   {"k":"P","op":"csvminus","f":"data/lab/b4k/audit/dual_tolerance.csv","rows":["step","2","omega","0.7","h","0.2","r_max","40.0"],"col":"minK_tol_prosp",
    "minus":{"f":"research/track-b/B4k-krein-index/B4S_CONSISTENCY_AUDIT.md","l":86,"re":"plus \\$10\\^\\{(-?[0-9]+)\\}\\$","pow10":true},
    "d":"half printed unit of stored minK at (0.70,0.2,40) = minK_tol_prosp - 1e-8"}]},
 {"id":"I29","reading":"PH-C","drop_kinds":[],"add":[
   {"k":"L","op":"num","f":"research/track-c/C1-virial-identity/AUDIT.md","l":695,"re":"changes by \\$\\\\le([0-9.]+)\\\\times10\\^\\{-12\\}\\$","scale":1e-12,
    "d":"truncation-radius sensitivity across R at h=0.02"}],
  "note":"cutoff is a descriptive envelope, not pre-registered; label uninformative"}
]
```

## Revision 2 additions: PH-D and PH-A+D (committed adjacent-rung G and L figures omitted from the frozen assignment)

**Disclosure.** This part was written in revision 2, after the same-provider review of revision 1 (finding R1-F1), and after the values, the labels of record and the reviewer's figures had all been seen. The reviewer showed that committed CSVs state grid-ladder (G) and box-scale (L) rungs for several items to which the frozen preregistration assigned no such figure. The frozen assignment used exactly this construction for I23 and I24. The frozen `PREREG.md` and `table.csv`, and the labels of record, are unchanged. The `NO-BUDGET-STATED` labels of record therefore reflect the **frozen assignment**. They do not establish that the committed artifacts contain no error figure.

**Construction rule (PH-D), stated before the figures below were computed by the script, though not before the reviewer's figures had been seen.** Take the committed CSV cell from which the registered value was read. The anchor check below confirms that the cell reproduces the registered value to its printed rounding, and the script exits 1 otherwise. For each committed ladder that the cell sits on (h-ladder; box ladders $L_\rho$, $r_{\max}$ or radius), add the absolute difference of the same quantity, at the same $R_0$ or setting and under the same exterior condition, between the cell and each **adjacent** rung. The B6d ladders are those of `research/track-b/B6d-two-body-solver-control/PREREG_STAGE2.md:26-31` (h: 0.32, 0.25, 0.16; $L_\rho$: 52, 64, 80; all at $L_z=80$ except G_z60). The B4s ladders are $h\in\{0.2,0.1\}$ and $r_{\max}\in\{40,60\}$. The B1 ladders are $dr\in\{0.1,0.05,0.025\}$ and radius $\in\{40,80\}$. Kinds: G for an h or dr rung, L for a box rung. This is arithmetic on committed numbers. It estimates nothing and runs no solver. **PH-A+D** applies to the converged-value items I16–I19: drop S (PH-A) and add the PH-D figures. **PH-D** alone applies to I03, I09, I10, I20, I21, I22, I25 and I26.

Applicability caveats, stated here and repeated in Section 8:
- I03: the registered value is from the archived `TEST 2` output (B1-03). The dr ladder is from the B1 reproduction runs (`data/lab/b1/summary.csv`), whose `q0` reproduces it to the printed rounding (anchor).
- I09: the largest Re λ is a rounding-level value in the $l=0$ zero cluster (B4S-04), and such values are not bit-reproducible (B4S-14). Rung differences of such values are not discretisation errors in any strong sense.
- I20: the residual ratio grows on refinement (G_c125: 47.0 against 23.85 on G_ref), so the symmetric G figure moves the value away from the cutoff, not towards it.
- I19, I25, I26: the value cell is the $L_\rho=52$ grid. Its only adjacent box rung is G_ref ($L_\rho=64$).
- Remaining items not swept in revision 2: I04–I08 (B2: the files inspected, `data/lab/b2_convergence.csv` and `data/lab/b2_prec.csv`, give precision-setting figures R only, and B2 is an adaptive solver with no grid ladder in the register). Also not swept: I11–I14 (B4k, see PH-B), and I01, I02, I15, I23, I24 and I27–I29, which already carry a primary figure. That these items have no figure is **not verified**.

```json
[
 {"id":"I16","reading":"PH-A+D","drop_kinds":["S"],
  "anchor":{"f":"data/lab/b6d/stage2/verdict.csv","row":["section","bound","grid","G_h16","R0","36","item","X1"],"col":"converged","atol":5e-5},
  "add":[{"k":"G","op":"csvpair","f":"data/lab/b6d/stage2/verdict.csv","col":"converged",
    "rows":[["section","bound","grid","G_h16","R0","36","item","X1"],["section","bound","grid","G_ref","R0","36","item","X1"]],
    "d":"h-rung G_h16 vs G_ref, R0=36, origin-centred, converged"}]},
 {"id":"I17","reading":"PH-A+D","drop_kinds":["S"],
  "anchor":{"f":"data/lab/b6d/stage2/verdict.csv","row":["section","bound","grid","G_h32","R0","36","item","X2"],"col":"converged","atol":5e-5},
  "add":[{"k":"G","op":"csvpair","f":"data/lab/b6d/stage2/verdict.csv","col":"converged",
    "rows":[["section","bound","grid","G_h32","R0","36","item","X2"],["section","bound","grid","G_ref","R0","36","item","X2"]],
    "d":"h-rung G_h32 vs G_ref, R0=36, origin-centred, converged"}]},
 {"id":"I18","reading":"PH-A+D","drop_kinds":["S"],
  "anchor":{"f":"data/lab/b6d/stage2/verdict.csv","row":["section","bound","grid","G_h32","R0","36","item","X3"],"col":"converged","atol":5e-5},
  "add":[{"k":"G","op":"csvpair","f":"data/lab/b6d/stage2/verdict.csv","col":"converged",
    "rows":[["section","bound","grid","G_h32","R0","36","item","X3"],["section","bound","grid","G_ref","R0","36","item","X3"]],
    "d":"h-rung G_h32 vs G_ref, R0=36, origin-centred, converged"}]},
 {"id":"I19","reading":"PH-A+D","drop_kinds":["S"],
  "anchor":{"f":"data/lab/b6d/stage2/verdict.csv","row":["section","cell","grid","G_r52","R0","36","item","X1-1_pct"],"col":"converged","atol":5e-5},
  "add":[{"k":"L","op":"csvpair","f":"data/lab/b6d/stage2/verdict.csv","col":"converged",
    "rows":[["section","cell","grid","G_r52","R0","36","item","X1-1_pct"],["section","cell","grid","G_ref","R0","36","item","X1-1_pct"]],
    "d":"L_rho rung 52 vs 64 at h=0.25, R0=36, origin-centred, converged"}]},
 {"id":"I03","reading":"PH-D","drop_kinds":[],
  "anchor":{"f":"data/lab/b1/summary.csv","row":["case","baseline"],"col":"q0","offset":-69.584,"atol":5e-5},
  "add":[{"k":"G","op":"csvpair","f":"data/lab/b1/summary.csv","col":"q0","rows":[["case","baseline"],["case","coarse"]],"d":"dr rung 0.05 vs 0.1 (reproduction runs)"},
         {"k":"G","op":"csvpair","f":"data/lab/b1/summary.csv","col":"q0","rows":[["case","baseline"],["case","fine"]],"d":"dr rung 0.05 vs 0.025 (reproduction runs)"},
         {"k":"L","op":"csvpair","f":"data/lab/b1/summary.csv","col":"q0","rows":[["case","baseline"],["case","small"]],"d":"radius 80 vs 40 (reproduction runs)"}],
  "note":"value from archived TEST 2 output; ladder from reproduction runs"},
 {"id":"I09","reading":"PH-D","drop_kinds":[],
  "anchor":{"f":"data/lab/b4s/spectrum_summary.csv","row":["omega","0.300","l","0","h","0.100","r_max","60.0"],"col":"max_re","atol":1e-12},
  "add":[{"k":"G","op":"csvpair","f":"data/lab/b4s/spectrum_summary.csv","col":"max_re",
    "rows":[["omega","0.300","l","0","h","0.100","r_max","60.0"],["omega","0.300","l","0","h","0.200","r_max","60.0"]],"d":"h rung 0.1 vs 0.2 at r_max=60"},
         {"k":"L","op":"csvpair","f":"data/lab/b4s/spectrum_summary.csv","col":"max_re",
    "rows":[["omega","0.300","l","0","h","0.100","r_max","60.0"],["omega","0.300","l","0","h","0.100","r_max","40.0"]],"d":"r_max rung 60 vs 40 at h=0.1"}],
  "note":"rounding-level zero-cluster value (B4S-04, B4S-14)"},
 {"id":"I10","reading":"PH-D","drop_kinds":[],
  "anchor":{"f":"data/lab/b4s/spectrum_summary.csv","row":["omega","0.700","l","1","h","0.100","r_max","60.0"],"col":"minK","atol":1e-11},
  "add":[{"k":"G","op":"csvpair","f":"data/lab/b4s/spectrum_summary.csv","col":"minK",
    "rows":[["omega","0.700","l","1","h","0.100","r_max","60.0"],["omega","0.700","l","1","h","0.200","r_max","60.0"]],"d":"h rung 0.1 vs 0.2 at r_max=60"},
         {"k":"L","op":"csvpair","f":"data/lab/b4s/spectrum_summary.csv","col":"minK",
    "rows":[["omega","0.700","l","1","h","0.100","r_max","60.0"],["omega","0.700","l","1","h","0.100","r_max","40.0"]],"d":"r_max rung 60 vs 40 at h=0.1"}]},
 {"id":"I20","reading":"PH-D","drop_kinds":[],
  "anchor":{"f":"data/lab/b6d/stage2b/control.csv","row":["id","G_ref","operator","origin"],"ratio":["id","G_ref","operator","two"],"col":"max_all","atol":5e-3},
  "add":[{"k":"G","op":"csvratiodiff","f":"data/lab/b6d/stage2b/control.csv","col":"max_all",
    "rows":[["id","G_ref","operator","origin"],["id","G_ref","operator","two"],["id","G_c125","operator","origin"],["id","G_c125","operator","two"]],
    "d":"h rung 0.25 vs 0.125 of the origin/two-centre residual ratio"}],
  "note":"ratio grows on refinement (away from the cutoff)"},
 {"id":"I21","reading":"PH-D","drop_kinds":[],
  "anchor":{"f":"data/lab/b6d/stage2b/verdict.csv","row":["section","Q1-cell","item","X1","grid","G_r80","R0","24"],"col":"value","atol":5e-5},
  "add":[{"k":"L","op":"csvpair","f":"data/lab/b6d/stage2b/verdict.csv","col":"value",
    "rows":[["section","Q1-cell","item","X1","grid","G_r80","R0","24"],["section","Q1-cell","item","X1","grid","G_ref","R0","24"]],"d":"L_rho rung 80 vs 64, R0=24, two-centre"}]},
 {"id":"I22","reading":"PH-D","drop_kinds":[],
  "anchor":{"f":"data/lab/b6d/stage2b/verdict.csv","row":["section","Q1-cell","item","X2","grid","G_r80","R0","24"],"col":"value","atol":5e-5},
  "add":[{"k":"L","op":"csvpair","f":"data/lab/b6d/stage2b/verdict.csv","col":"value",
    "rows":[["section","Q1-cell","item","X2","grid","G_r80","R0","24"],["section","Q1-cell","item","X2","grid","G_ref","R0","24"]],"d":"L_rho rung 80 vs 64, R0=24, two-centre"}]},
 {"id":"I25","reading":"PH-D","drop_kinds":[],
  "anchor":{"f":"data/lab/b6d/stage2c/rescore.csv","row":["bc","two","test","c","label","G_r52","R0","24"],"col":"value","scale":100,"atol":5e-5},
  "add":[{"k":"L","op":"csvpair","f":"data/lab/b6d/stage2c/rescore.csv","col":"value","scale":100,
    "rows":[["bc","two","test","c","label","G_r52","R0","24"],["bc","two","test","c","label","G_ref","R0","24"]],"d":"L_rho rung 52 vs 64, R0=24, two-centre, test (c)"}]},
 {"id":"I26","reading":"PH-D","drop_kinds":[],
  "anchor":{"f":"data/lab/b6d/stage2c/rescore.csv","row":["bc","two","test","a3","label","G_r52","R0","36"],"col":"value","scale":100,"atol":5e-5},
  "add":[{"k":"L","op":"csvpair","f":"data/lab/b6d/stage2c/rescore.csv","col":"value","scale":100,
    "rows":[["bc","two","test","a3","label","G_r52","R0","36"],["bc","two","test","a3","label","G_ref","R0","36"]],"d":"L_rho rung 52 vs 64, R0=36, two-centre, test (a3)"}]}
]
```
