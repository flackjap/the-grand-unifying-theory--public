# Independent stage-2b verification protocol

[MODEL_ASSUMPTION] Apply the frozen estimators and thresholds to the tested in-phase S1+S1 constrained adiabatic M-FLS superposition with only σ relaxed, on the specified axisymmetric grids and SOR stopping rule.

- V1: Derive the outward coefficient for all faces and unequal charges. Compare centred differences of the tail at several points for steps 0.04, 0.02 and 0.01, requiring decreasing errors and finest absolute error below 1e-8. Inspect the update and its order.
- V2: Independently score Q1/Q3 binding cells and Q2 drift from the two ladders, then compare with published tables.
- V3: Rebuild per README and compare single0 and R=23,24,25 for G_ref and G_h16 at both checkpoints, excluding wall time. Recompute X3.
- V4: Recompute K1 and K2 from frozen face maxima and repeat one gate comparison if feasible.
- V5: Hash the nine manifested files raw and after canonical CRLF conversion, and compare to B6D-26.
- V6: Compare B6D-13 through B6D-20 and draft passages with evidence and list mismatches.

Use CONFIRMED, CONFIRMED_WITH_CAVEATS, NOT_CONFIRMED or NOT_CHECKED. Statuses must match and values must agree to the frozen CSVs’ printed precision. Solver outputs must match exactly or to relative 1e-9. Disclose differences and attribute them where evidence allows. A scientific disagreement is NOT_CONFIRMED. An operational failure is NOT_CHECKED. Cap each compute command at 300 s and aggregate compute at 900 s. Commit this protocol and its SHA-256 before re-executing any stage-2b solve.
