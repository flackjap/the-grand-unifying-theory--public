#!/usr/bin/env bash
# Regression meta-controls, B6d stage 5b (task t1226-994c1b). Run from the repository root:
#   bash sim/lab/b6d/alg_bound_s5b_t1226-994c1b/meta5b.sh > data/lab/b6d/alg_bound_s5b-t1226-994c1b/regression_meta_controls.txt
# MC-A..MC-C must exit 1 (the regression can fail). MC-D is the stage-5a meta-control A; it is expected to be
# NON-DISCRIMINATING here (exit 0) because the baseline is already NOT-CERTIFIED.
D=data/lab/b6d/alg_bound_s5b-t1226-994c1b; T=sim/lab/b6d/alg_bound_s5b_t1226-994c1b
M=${LAB_SCRATCH:-$PWD/data/lab/scratch}/meta5b; mkdir -p "$M"
echo "# Regression meta-controls, stage 5b (MC-A..MC-C must exit 1; MC-D expected non-discriminating, exit 0)"
echo "## MC-A: expected baseline set to the pre-run placeholder BOUND-BELOW-MARGIN"
python3 -I -B -c "import sys; sys.path.insert(0,'$T'); import regress5b as r; r.EXPECTED_BASELINE={'C3': r.BBM}; sys.exit(1 if r.main('$D/raw','$M/wrongbase') else 0)" > "$M/a.txt"; e=$?
grep -E "^BASELINE|^SUMMARY" "$M/a.txt"; echo "MC-A exit=$e"
echo "## MC-B: both suppression steps disabled (combine5b.suppress and combine5b.suppress_more = identity)"
python3 -I -B -c "import sys; sys.path.insert(0,'$T'); import combine5b; combine5b.suppress=lambda b,rep,ctl:(b,ctl); combine5b.suppress_more=lambda b,ctl:ctl
import regress5b; sys.exit(1 if regress5b.main('$D/raw','$M/nosupp') else 0)" > "$M/b.txt"; e=$?
grep -E "^BASELINE|^SUMMARY" "$M/b.txt"; echo "MC-B exit=$e"
echo "## MC-C: only suppress_more disabled (stage-5b addition, REPORT D3)"
python3 -I -B -c "import sys; sys.path.insert(0,'$T'); import combine5b; combine5b.suppress_more=lambda b,ctl:ctl
import regress5b; sys.exit(1 if regress5b.main('$D/raw','$M/nosupp2') else 0)" > "$M/c.txt"; e=$?
grep -E "^BASELINE|^SUMMARY" "$M/c.txt"; echo "MC-C exit=$e"
echo "## MC-D: DWR:F_ext rho -> 1e-2 on a scratch copy (stage-5a meta-control A)"
rm -rf "$M/infl" && cp -R "$D/raw" "$M/infl"
python3 -I -B -c "import sys; sys.path.insert(0,'$T'); import regress5b as r; r.kvmut('$M/infl/h16_two36.txt','DWR','rho',lambda v:'1.000000e-02',nth=1)"
python3 -I "$T/regress5b.py" "$M/infl" "$M/ireg" > "$M/d.txt"; e=$?
grep -E "^BASELINE|^SUMMARY" "$M/d.txt"; echo "MC-D exit=$e"
