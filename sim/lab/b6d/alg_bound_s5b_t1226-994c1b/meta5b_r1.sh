#!/usr/bin/env bash
# Regression meta-controls, B6d stage 5b, REVISION 1 (task t1226-994c1b; review findings R1, R2). Repository root:
#   bash sim/lab/b6d/alg_bound_s5b_t1226-994c1b/meta5b_r1.sh > data/lab/b6d/alg_bound_s5b-t1226-994c1b/regression_meta_controls_r1.txt
# The revision-0 log (regression_meta_controls.txt, produced by meta5b.sh with the r0 scripts) is preserved unchanged.
# Part P: the two PREREG s5 meta-controls exactly as sealed. Part S: SUPPLEMENTARY controls added in revision 1
# (not preregistered). The synthetic forced-certificate case is a SOFTWARE control in scratch only: it substitutes the
# committed E_tot string into the REPRO/EVAL records; it is not evidence of any bound, and its bound category and
# numbers are never printed (regress5b.show()).
D=data/lab/b6d/alg_bound_s5b-t1226-994c1b; T=sim/lab/b6d/alg_bound_s5b_t1226-994c1b
M=${LAB_SCRATCH:-$PWD/data/lab/scratch}/meta5b_r1; rm -rf "$M"; mkdir -p "$M"
PY="python3 -I -B"
# log only BASELINE / SUMMARY / FAIL lines; long leak lists are truncated to 200 characters (full logs stay in $M)
sel() { grep -E "^BASELINE|^SUMMARY|,FAIL," "$1" | sed -E 's/,(independent)=\[[^]]*\]/,\1=[...]/' | cut -c1-200; }

# synthetic raw + its own combiner output as the expected-bytes directory (scratch only)
$PY -c "import sys; sys.path.insert(0,'$T'); import regress5b as r; r.make_synth('$D/raw','$M/syn_raw')"
$PY "$T/combine5b.py" "$M/syn_raw" "$M/syn_expect" > /dev/null
export S5B_EXPECT_DIR_SYN="$M/syn_expect"
syn() { S5B_MODE=synthetic S5B_EXPECT_DIR="$M/syn_expect" "$@"; }

echo "# Regression meta-controls, stage 5b, revision 1"
echo "# Part P = PREREG s5 meta-controls as sealed; Part S = supplementary (r1, not preregistered)"
echo "## P-A (PREREG s5 (A)): inflate decisive DWR rho (DWR:F_ext rho -> 1e-2) on a scratch copy of the REAL raw; regression must fail"
rm -rf "$M/pa" && cp -R "$D/raw" "$M/pa"
$PY -c "import sys; sys.path.insert(0,'$T'); import regress5b as r; r.kvmut('$M/pa/h16_two36.txt','DWR','rho',lambda v:'1.000000e-02',nth=1)"
$PY "$T/regress5b.py" "$M/pa" "$M/pa_w" > "$M/pa.txt"; e=$?
sel "$M/pa.txt"; echo "P-A exit=$e (preregistered expectation: exit 1)"
echo "## P-B (PREREG s5 (B)): suppress disabled; baseline is not a bound verdict, so applied to the forced-certificate synthetic case"
syn $PY -c "import sys; sys.path.insert(0,'$T'); import combine5b; combine5b.suppress=lambda b,rep,ctl:(b,ctl)
import regress5b; sys.exit(1 if regress5b.main('$M/syn_raw','$M/pb_w') else 0)" > "$M/pb.txt"; e=$?
sel "$M/pb.txt"; echo "P-B exit=$e (preregistered expectation: exit 1)"

echo "## S-0: synthetic forced-certificate case, unmodified scripts; bound path must be reached and regression must pass"
syn $PY "$T/regress5b.py" "$M/syn_raw" "$M/s0_w" > "$M/s0.txt"; e=$?
sel "$M/s0.txt"; echo "S-0 exit=$e (expected 0)"
echo "## S-A: DWR:F_ext rho -> 1e-2 on the synthetic case (PREREG (A) on a bound baseline); regression must fail"
rm -rf "$M/sa" && cp -R "$M/syn_raw" "$M/sa"
$PY -c "import sys; sys.path.insert(0,'$T'); import regress5b as r; r.kvmut('$M/sa/h16_two36.txt','DWR','rho',lambda v:'1.000000e-02',nth=1)"
syn $PY "$T/regress5b.py" "$M/sa" "$M/sa_w" > "$M/sa.txt"; e=$?
sel "$M/sa.txt"; echo "S-A exit=$e (expected 1)"
echo "## S-B: all three suppression steps disabled, synthetic case; regression must fail"
syn $PY -c "import sys; sys.path.insert(0,'$T'); import combine5b; combine5b.suppress=lambda b,rep,ctl:(b,ctl); combine5b.suppress_more=lambda b,ctl:ctl; combine5b.suppress_iter=lambda b,p,c:(p,c)
import regress5b; sys.exit(1 if regress5b.main('$M/syn_raw','$M/sb_w') else 0)" > "$M/sb.txt"; e=$?
sel "$M/sb.txt"; echo "S-B exit=$e (expected 1)"
echo "## S-C: only suppress_iter disabled (r1 addition), REAL raw; regression must fail (R1 leak detector discriminates)"
$PY -c "import sys; sys.path.insert(0,'$T'); import combine5b; combine5b.suppress_iter=lambda b,p,c:(p,c)
import regress5b; sys.exit(1 if regress5b.main('$D/raw','$M/sc_w') else 0)" > "$M/sc.txt"; e=$?
sel "$M/sc.txt"; echo "S-C exit=$e (expected 1)"
echo "## S-D: only suppress_iter disabled, synthetic case (mutated cells lose the bound verdict); regression must fail"
syn $PY -c "import sys; sys.path.insert(0,'$T'); import combine5b; combine5b.suppress_iter=lambda b,p,c:(p,c)
import regress5b; sys.exit(1 if regress5b.main('$M/syn_raw','$M/sd_w') else 0)" > "$M/sd.txt"; e=$?
sel "$M/sd.txt"; echo "S-D exit=$e (expected 1)"
echo "## S-E: only suppress_more disabled, REAL raw (r0 MC-C repeated with r1 scripts); regression must fail"
$PY -c "import sys; sys.path.insert(0,'$T'); import combine5b; combine5b.suppress_more=lambda b,ctl:ctl
import regress5b; sys.exit(1 if regress5b.main('$D/raw','$M/se_w') else 0)" > "$M/se.txt"; e=$?
sel "$M/se.txt"; echo "S-E exit=$e (expected 1)"
echo "## S-F: leak-detector allowlist emptied (regress5b.ALLOW_PRE/ALLOW_CTL = empty), REAL raw; regression must fail"
$PY -c "import sys; sys.path.insert(0,'$T'); import regress5b; regress5b.ALLOW_PRE=frozenset(); regress5b.ALLOW_CTL=frozenset()
sys.exit(1 if regress5b.main('$D/raw','$M/sf_w') else 0)" > "$M/sf.txt"; e=$?
sel "$M/sf.txt" | head -3; echo "S-F exit=$e (expected 1: shows the allowlisted rows do carry digits, i.e. the allowlist is explicit, not vacuous)"
