#!/bin/sh
# D2 r31 revision 1 (t1226-cf809a): durable record for review findings F2 and F3. Read-only on the working tree.
# Usage (repository root): sh sim/lab/d2_r31_b6dalg-t1226-cf809a/historical_checks.sh BEFORE_WS AFTER_WS TRIAL_WS > OUT
#   BEFORE_WS / AFTER_WS: full pre-edit / post-edit workspace copies in $LAB_SCRATCH; TRIAL_WS: a scratch copy of BEFORE_WS.
# (1) The unmodified r30 line_diff.py on BEFORE, AFTER and on TRIAL with only deferred line 440 edited (shows the
#     actual failure message of a deferred edit). (2) Attempts to rebuild the historical base inputs that
#     check_r24.py / check_r25.py require, using their own committed reconstruction scripts.
B=$1; A=$2; T=$3; M=$(pwd)/sim/lab/d2_r31_b6dalg-t1226-cf809a; W=$T/../hist_w; mkdir -p "$W"
LD=sim/lab/d2_report/foundfix-t1224-90a972/line_diff.py
for X in "$B" "$A"; do
  echo "== r30 line_diff.py on $(basename "$X")"; (cd "$X" && python3 -I $LD --log "$W/ld.log"; echo "exit $?"); grep -v '^[-+]\{3\}' "$W/ld.log"
done
python3 -I -c "
import sys; sys.path.insert(0, '$M'); sys.dont_write_bytecode = True
import edits as E
p = '$T/' + E.TR; L = open(p, encoding='utf-8').read().split('\n'); o, n = E.TR_EDITS[440]
L[439] = L[439].replace(o, n); open(p, 'w', encoding='utf-8').write('\n'.join(L))"
echo "== r30 line_diff.py on trial (only deferred line 440 edited)"; (cd "$T" && python3 -I $LD --log "$W/ld.log"; echo "exit $?"); grep -v '^[-+]\{3\}' "$W/ld.log"
cp "$B/publication/2026-12/TECHNICAL_REPORT.md" "$T/publication/2026-12/TECHNICAL_REPORT.md"
R24=sim/lab/d2_report/r24_s6_s10-t1222-d23a88; R25=sim/lab/d2_report/r25_s10-t1222-1f7457
for X in "$B" "$A"; do
  echo "== historical bases for check_r24 / check_r25 on $(basename "$X")"
  (cd "$X" && python3 -I $R24/recon_base_register.py "$W/b24_reg.md"; echo "recon_base_register exit $?")
  (cd "$X" && python3 -I -B $R25/recon_bases_r25.py publication/2026-12/TECHNICAL_REPORT.md publication/2026-12/CLAIMS_REGISTER.md "$W/b25_rep.md" "$W/b25_reg.md"; echo "recon_bases_r25 exit $?") 2>&1
done
echo "Conclusion rule: a checker whose required base cannot be rebuilt is NOT-EXECUTED in both states (no validation performed)."
