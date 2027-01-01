#!/bin/sh
# Task t0101-e4bb21: full, re-runnable pipeline. Run from the repository root:
#   sh sim/lab/s1s2_apply_od021-t0101-e4bb21/run_all.sh
# On the pre-edit tree it applies the sealed edits (once); on the edited tree it only re-verifies.
set -u
H=sim/lab/s1s2_apply_od021-t0101-e4bb21
D=data/lab/s1s2_apply_od021-t0101-e4bb21
SC=${LAB_SCRATCH:-data/lab/scratch}/e4bb21_run
CUR=sim/lab/d2_report/s1s2fix-t1224-14e4f8/check_s1s2_current.py
S1=research/track-d/D2-section1-t1222-d40302/SECTION1_DRAFT.md
S2=research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md
rm -rf "$SC"; mkdir -p "$SC" "$D"
fail=0

# 0. PREREG seal
(cd research/track-d/s1s2-apply-od021-t0101-e4bb21 && shasum -a 256 -c PREREG.sha256.txt) || { echo "PREREG seal broken"; exit 1; }

# 1. hash-verified pre-edit snapshot and the unmodified current-state checker on it (expected FAIL Q1,Q2)
python3 -I $H/reconstruct_pre.py "$SC/pre" > "$SC/pre.txt" || { cat "$SC/pre.txt"; exit 1; }
python3 -I $CUR --s1 "$SC/pre/SECTION1_DRAFT.md" --s2 "$SC/pre/SECTION2_DRAFT.md" > "$SC/cur_before.log"; rb=$?
{ cat "$SC/pre.txt"; echo "exit=$rb"; grep -E '^(COUNTS|FAIL|RESULT)' "$SC/cur_before.log"; } > $D/check_s1s2_current_before.txt

# 2. apply once (only if the in-tree drafts are still the planning snapshot)
if [ "$(shasum -a 256 $S1 | cut -c1-64)" = 629303e28fd42aa820bc0539d5fab7afb4dd640de273f3b94dde419be3ec9bfa ] && \
   [ "$(shasum -a 256 $S2 | cut -c1-64)" = d799f099813076e713e3f85285f748defd2e99e5709322df4cfd4e196ac7fd5b ]; then
  python3 -I $H/apply_edits.py --out-dir "$SC" > /dev/null || exit 1
  python3 -I $H/apply_edits.py --in-place --record || exit 1
fi

# 3. the unmodified current-state checker on the edited drafts (expected PASS)
python3 -I $CUR > "$SC/cur_after.log"; ra=$?
{ echo "exit=$ra"; grep -E '^(COUNTS|INPUT_SHA256 .*SECTION|FAIL|RESULT)' "$SC/cur_after.log"; } > $D/check_s1s2_current_after.txt
[ $rb -ne 0 ] && [ $ra -eq 0 ] || fail=1

# 4. evidence, successor check, controls, historical checkers, item-1 cited units
python3 -I $H/verify_evidence.py --log $D/evidence.log > /dev/null || fail=1
python3 -I $H/successor_check.py --log $D/successor_check.log > /dev/null || fail=1
python3 -I $H/run_controls.py "$SC/controls" > /dev/null || fail=1
python3 -I $H/run_historical.py "$SC/hist" > /dev/null || fail=1
python3 -I $H/item1_cited_units.py > $D/item1_cited_units.log || fail=1

# 5. SHA-256 of the files this task reads or writes (no whole-repository list)
shasum -a 256 $S1 $S2 publication/2026-12/TECHNICAL_REPORT.md publication/2026-12/CLAIMS_REGISTER.md \
  data/lab/d2_report/foundfix-t1224-90a972/pretask_lines.json data/lab/tr_apply_item1-t0101-a1f6e1/approved.json \
  research/track-d/s1s2-persistence-xverify-t1229-7a8fb1/REPORT.md \
  $CUR sim/lab/d2_report/s1s2fix-t1224-14e4f8/line_diff.py \
  sim/lab/d2_r33p_b6d7cell-t1226-c7633b/check_r33p.py sim/lab/d2_r31_b6dalg-t1226-cf809a/check_r31.py \
  research/track-d/s1s2-apply-od021-t0101-e4bb21/PREREG.md $H/*.py $H/run_all.sh \
  $D/pre_lines_manifest.json $D/edited_lines.json $D/line_sha_table.csv $D/check_s1s2_current_before.txt \
  $D/check_s1s2_current_after.txt $D/evidence.log $D/successor_check.log $D/controls.log \
  $D/historical_checkers.txt $D/item1_cited_units.csv $D/item1_cited_units.log > $D/SHA256SUMS.txt

tail -1 $D/check_s1s2_current_before.txt; tail -1 $D/check_s1s2_current_after.txt
tail -1 $D/evidence.log; tail -1 $D/successor_check.log; tail -1 $D/controls.log; tail -1 $D/item1_cited_units.log
echo "RUN_ALL: $([ $fail -eq 0 ] && echo OK || echo FAILED)"
exit $fail
