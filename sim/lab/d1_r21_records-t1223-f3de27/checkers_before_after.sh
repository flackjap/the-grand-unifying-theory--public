#!/bin/sh
# D1 r21 (task t1223-f3de27): summary line of every committed draft/register checker on a before-copy and an
# after-copy of the workspace. Disclosure only: shows which existing checkers change result through the r21 edits.
# Usage: sh sim/lab/d1_r21_records-t1223-f3de27/checkers_before_after.sh BEFORE_WS AFTER_WS
# BEFORE_WS: a copy of the workspace with the four pre-task files (register, technical report, check_register.py;
# review_mapping_r12.json absent). AFTER_WS: a copy of the edited workspace.
set -u
for c in sim/lab/d1_register/check_register.py sim/lab/d2_report/check_section10.py sim/lab/d2_report/check_section11.py \
  sim/lab/d2_report/check_section3.py sim/lab/d2_report/check_section3_b4k.py sim/lab/d2_report/check_section4_c1a.py \
  sim/lab/d2_report/check_section4_force.py sim/lab/d2_report/check_section4_force_r6.py sim/lab/d2_report/check_section7.py \
  sim/lab/d2_report/check_section8.py sim/lab/d2_report/r18_s3b4k/check_r18.py sim/lab/d2_report/r19_b4s_s4/check_r19.py \
  sim/lab/d2_report/r20_c1a_s4/check_r20.py sim/lab/d2_report/r21_s8/check_r21.py sim/lab/d2_report/r22_s10/check_r22.py \
  sim/lab/d2_report/r23_s7/check_r23.py sim/lab/d2_report/r24_s6_s10-t1222-d23a88/check_r24.py \
  sim/lab/d2_report/r25_s10-t1222-1f7457/check_r25.py sim/lab/d2_report/r26_s10fix-t1223-e49518/check_r26.py \
  sim/lab/d2_report/section1-t1222-d40302/check_section1.py sim/lab/d2_report/section2-t1222-d60bf4/check_section2.py \
  sim/lab/d2_report/section9-t1218-fb2b1d/check_section9.py sim/lab/d3_article/check_article.py; do
  for side in before after; do
    if [ "$side" = before ]; then ws=$1; else ws=$2; fi
    out=$(cd "$ws" && python3 -I "$c" 2>&1); rc=$?
    last=$(printf '%s\n' "$out" | grep -E 'RESULT|SUMMARY|PASS|FAIL' | tail -1 | cut -c1-160)
    echo "$side | $c | exit $rc | $last"
  done
done
