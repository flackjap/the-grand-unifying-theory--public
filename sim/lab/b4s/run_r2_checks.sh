#!/bin/sh
# B4s revision checks: r2 (review findings B4S-R1-01, -02, -03), extended in r3 (finding B4S-R2-01: schema and complete
# control-setting validation, atomic publication, asserted outcomes).  Run from the repository root:
#   sh sim/lab/b4s/run_r2_checks.sh
# Writes data/lab/b4s/r2_checks.txt only.  The archived r0/r1 data files are READ (as analyzer inputs and for byte
# comparisons) and never modified; corrupted copies live in the scratch directory, which is deleted at the end.
# LAPACK threading is pinned (VECLIB_MAXIMUM_THREADS=1 etc.).  Pinning reduces but does NOT remove run-to-run variation
# of rounding-level digits (e.g. the X1fw residual columns of the fixed-wall section differ between runs; REPORT §5.2).
# Wall time: about 4-5 min.
#
# r3: every check has a stated expected outcome.  Each check prints "CHECK OK" or "CHECK FAIL"; the file ends with a
# SUMMARY line, and the script exits 1 if any check failed (after writing the file and deleting the scratch directory).
# The tolerances of the fixed-wall regression checks (below) are sanity bounds for this script, set in r3 well above the
# values observed in r2; they are not part of the pre-registered decision rule.
set -e
export VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
OUT=data/lab/b4s/r2_checks.txt
A=data/lab/b4s
B=sim/lab/b4s/build_r2
BIN=$B/b4s_spectral
AN=sim/lab/b4s/b4s_analyze.py
rm -rf $B; mkdir -p $B
if [ "$(uname)" = "Darwin" ]; then LIBS="-framework Accelerate"; else LIBS="-llapack -lblas"; fi
g++ -O2 -std=c++17 sim/lab/b4s/b4s_spectral.cpp -o "$BIN" $LIBS
: > $B/fails; : > $B/checks

check() {  # $1 = 0 if the expectation holds, $2 = description
  echo "$2" >> $B/checks
  if [ "$1" -eq 0 ]; then echo "  CHECK OK   $2"; else echo "  CHECK FAIL $2"; echo "$2" >> $B/fails; fi
}

# run the analyzer on a scratch input directory and assert exit status and whether outputs were published
an_case() {  # $1 label, $2 input dir, $3 raw controls file ("-" = --validate mode), $4 expected exit, $5 expect outputs (yes/no)
  set +e
  if [ "$3" = "-" ]; then python3 -I $AN --validate "$2" > $B/an.out 2> $B/an.err; rc=$?
  else python3 -I $AN "$2" "$3" > $B/an.out 2> $B/an.err; rc=$?; fi
  set -e
  msg=$(sed -n 2p $B/an.err | sed 's/^ *//' | cut -c1-200)
  [ -z "$msg" ] && msg=$(sed -n 1p $B/an.err | cut -c1-200)
  if [ -f "$2/verdicts.csv" ] || [ -f "$2/controls.txt" ]; then wr=yes; else wr=no; fi
  if [ "$wr" = yes ] && { [ ! -f "$2/verdicts.csv" ] || [ ! -f "$2/controls.txt" ]; }; then wr=partial; fi
  ntmp=$(ls -a "$2" | grep -c '\.tmp$' || true)
  echo "$1 | exit=$rc (expected $4) | outputs published=$wr (expected $5) | temp files left=$ntmp | first problem: ${msg:-none}"
  ok=1; [ "$rc" = "$4" ] && [ "$wr" = "$5" ] && [ "$ntmp" = 0 ] && ok=0
  check $ok "$1"
}
copy_inputs() {  # $1 dir
  mkdir -p "$1"
  for f in spectrum_summary.csv spectrum_supplementary_h005.csv background.csv top_eigenvalues.csv; do cp $A/$f "$1/"; done
}
drop_col() {  # $1 dir, $2 file, $3 column name: remove that column from a copied CSV
  python3 -I -c '
import csv, sys
p = sys.argv[1] + "/" + sys.argv[2]
r = list(csv.reader(open(p)))
i = r[0].index(sys.argv[3])
w = csv.writer(open(p, "w", newline=""), lineterminator="\n")
for x in r:
    w.writerow(x[:i] + x[i + 1:])' "$1" "$2" "$3"
}

{
  echo "### B4S-R1-02 / D5c: fixed-wall discrete continuation (b4s_spectral fw w h R)"
  echo "# S_dir: direct solve of the discrete K_0 X1 = -G Phi (as in r1 'd5').  dQdisc_dw_fixed_wall_d*: central difference of"
  echo "# Q_disc = 2 w 4 pi h sum a_i^2 along the discrete family with the sigma ghost rule s_{N+1}=cw, s_{N+2}=2cw-s_N (cw fixed),"
  echo "# steps 1e-5 and 1e-4.  X1fw = -(sqrt2 da/dw, 0, ds/dw) of that family; its residual in K_0 X = -G Phi incl. the last W row."
  echo "# dQ_dw_sigma_inf, dC_dw_sigma_inf: sigma(inf)=1 family (step 1e-5).  dQ_dR, dC_dR: box-radius derivatives at fixed w,"
  echo "# sigma(inf)=1 (R +- h).  S_R_approx = Q'/(1 + w C'/R) (large-box approximation; with r1's step 1e-4 and with 1e-5);"
  echo "# S_R_with_box_terms = [Q'(1-C_L) + Q_L C']/[1 - C_L + w C'/R] (continuum-box scaling expression incl. box-radius terms)."
  echo "# The residual columns are rounding-level and run-specific (they differ between runs; REPORT §2.6, §5.2)."
  h1=1
  : > $B/fw_all.txt
  for w in 0.30 0.474 0.70 0.90; do for s in 0.2:40 0.1:40 0.2:60 0.1:60 0.2:80; do h=${s%%:*}; R=${s##*:}
    $BIN fw $w $h $R $h1 > $B/fw.txt; cat $B/fw.txt; cat $B/fw.txt >> $B/fw_all.txt; h1=0; done; done
  echo "# r3 regression assertions on this run (sanity bounds, not pre-registered): 20 rows; S_dir < 0;"
  echo "# |rel(fixed-wall slope, step 1e-5) vs S_dir| <= 1e-6; X1fw relative residual <= 1e-5; last-W-row residual <= 1e-5;"
  echo "# fixed-wall Newton residual <= 1e-10.  Maxima of this run are printed (they are run-specific)."
  set +e
  python3 -I -c '
import csv, sys
rows = list(csv.reader(open(sys.argv[1])))
hdr, data = rows[0], rows[1:]
ix = {n: i for i, n in enumerate(hdr) if n not in ("rel_vs_S_dir",)}
rel1 = hdr.index("rel_vs_S_dir")          # first occurrence: step 1e-5
rel2 = hdr.index("rel_vs_S_dir", rel1 + 1)  # second occurrence: step 1e-4
g = lambda r, n: float(r[ix[n]])
m_rel1 = max(abs(float(r[rel1])) for r in data); m_rel2 = max(abs(float(r[rel2])) for r in data)
m_res = max(g(r, "X1fw_rel_resid_all_rows") for r in data); m_last = max(g(r, "X1fw_resid_last_W_row") for r in data)
m_nw = max(g(r, "fw_newton_res_max") for r in data); s_max = max(g(r, "S_dir") for r in data)
w_last = max(data, key=lambda r: g(r, "X1fw_resid_last_W_row"))
print("this run: rows=%d max|rel| step1e-5=%.3e step1e-4=%.3e ; max X1fw rel resid=%.3e ; max last-W-row resid=%.3e at (w,h,R)=(%s,%s,%s) ;"
      " max fw Newton resid=%.2e ; max S_dir=%.6f" % (len(data), m_rel1, m_rel2, m_res, m_last, w_last[0], w_last[1], w_last[2], m_nw, s_max))
ok = len(data) == 20 and s_max < 0 and m_rel1 <= 1e-6 and m_res <= 1e-5 and m_last <= 1e-5 and m_nw <= 1e-10
sys.exit(0 if ok else 1)' $B/fw_all.txt; rc=$?
  set -e
  check $rc "fixed-wall continuation: 20 rows within the regression bounds"

  echo "### B4S-R1-01 / B4S-R2-01: analyzer gate (expected: archived inputs accepted, every corruption rejected with exit 2"
  echo "### and NO output published; --validate writes nothing in either case)"
  copy_inputs $B/ok
  # raw C3/C4 block re-extracted verbatim from the archived controls.txt
  sed -n '/^== C3 \/ C4 raw output ==$/,/^== Pre-registered verdicts/p' $A/controls.txt | sed '1d;$d' | sed '$d' > $B/raw.txt
  an_case "POS archived inputs (full analysis)" $B/ok $B/raw.txt 0 yes
  set +e; cmp -s $B/ok/verdicts.csv $A/verdicts.csv; rc=$?; set -e
  check $rc "POS verdicts.csv byte-identical to archive"
  set +e; cmp -s $B/ok/controls.txt $A/controls.txt; rc=$?; set -e
  check $rc "POS controls.txt byte-identical to archive"
  copy_inputs $B/ok2
  an_case "POS archived inputs (--validate)" $B/ok2 - 0 no
  # r2 corruption cases
  copy_inputs $B/n1; awk -F, 'NR==1 || $1!="0.300"' $A/spectrum_summary.csv > $B/n1/spectrum_summary.csv
  an_case "NEG all omega=0.300 rows removed from spectrum_summary.csv (r1 reviewer's control)" $B/n1 $B/raw.txt 2 no
  copy_inputs $B/n2; sed -n 2p $A/spectrum_summary.csv >> $B/n2/spectrum_summary.csv
  an_case "NEG one spectrum_summary.csv row duplicated" $B/n2 $B/raw.txt 2 no
  copy_inputs $B/n3; sed '2d' $A/spectrum_supplementary_h005.csv > $B/n3/spectrum_supplementary_h005.csv
  an_case "NEG one supplementary row removed" $B/n3 $B/raw.txt 2 no
  copy_inputs $B/n4; sed '2d' $A/background.csv > $B/n4/background.csv
  an_case "NEG one background row removed" $B/n4 $B/raw.txt 2 no
  copy_inputs $B/n5; sed '2d' $A/top_eigenvalues.csv > $B/n5/top_eigenvalues.csv
  an_case "NEG one top_eigenvalues row removed" $B/n5 $B/raw.txt 2 no
  copy_inputs $B/n6; grep -v 'seed=3' $B/raw.txt > $B/n6/raw.txt
  an_case "NEG C4 seed-3 line removed from raw controls" $B/n6 $B/n6/raw.txt 2 no
  copy_inputs $B/n7; awk -F, 'NR==1 || $1!="0.300"' $A/spectrum_summary.csv > $B/n7/spectrum_summary.csv
  an_case "NEG omega=0.300 rows removed (--validate)" $B/n7 - 2 no
  # r3 corruption cases (finding B4S-R2-01: the first two are the r2 reviewer's cases)
  copy_inputs $B/n8; sed 's/T=2000.0 dt=0.0100/T=20.0 dt=0.1000/' $B/raw.txt > $B/n8/raw.txt
  an_case "NEG r3 M-FLS C4 settings T=2000.0 dt=0.0100 replaced by T=20.0 dt=0.1000 (r2 reviewer's case)" $B/n8 $B/n8/raw.txt 2 no
  copy_inputs $B/n9; drop_col $B/n9 spectrum_summary.csv zero2_abs
  an_case "NEG r3 column zero2_abs removed from spectrum_summary.csv, all keys kept (r2 reviewer's case)" $B/n9 $B/raw.txt 2 no
  copy_inputs $B/n9v; drop_col $B/n9v spectrum_summary.csv zero2_abs
  an_case "NEG r3 column zero2_abs removed (--validate)" $B/n9v - 2 no
  copy_inputs $B/n10; drop_col $B/n10 spectrum_supplementary_h005.csv third_abs
  an_case "NEG r3 column third_abs removed from the supplementary file" $B/n10 $B/raw.txt 2 no
  copy_inputs $B/n11; sed '1s/,Q,C,/,Qx,C,/' $A/background.csv > $B/n11/background.csv
  an_case "NEG r3 background.csv column Q renamed" $B/n11 $B/raw.txt 2 no
  copy_inputs $B/n12; sed '$s/,[^,]*$//' $A/top_eigenvalues.csv > $B/n12/top_eigenvalues.csv
  an_case "NEG r3 last top_eigenvalues row truncated by one field" $B/n12 $B/raw.txt 2 no
  copy_inputs $B/n13; sed 's/^\(C4 model=kg .*\) dt=0.0020/\1 dt=0.0100/' $B/raw.txt > $B/n13/raw.txt
  an_case "NEG r3 KG C4 time step dt=0.0020 replaced by 0.0100" $B/n13 $B/n13/raw.txt 2 no
  copy_inputs $B/n14; sed 's/^\(C3 KG h=0.100 r_max=60.0\) N=599/\1 N=399/' $B/raw.txt > $B/n14/raw.txt
  an_case "NEG r3 C3 line (h=0.1, r_max=60) with wrong N" $B/n14 $B/n14/raw.txt 2 no
  copy_inputs $B/n15; sed '/^C3 KG h=0.200 r_max=40.0 N=199 l=0/s/rel_diff=[^ ]*/rel_diff=nan/' $B/raw.txt > $B/n15/raw.txt
  an_case "NEG r3 C3 l=0 line with non-finite rel_diff" $B/n15 $B/n15/raw.txt 2 no
  copy_inputs $B/n16; awk -F, 'NR==1 {print; next} $25=="1" && !done {$2="x"; done=1} {print}' OFS=, data/lab/b2_refine.csv > $B/n16/b2.csv
  export B4S_B2REF=$B/n16/b2.csv
  an_case "NEG r3 assembly failure: corrupted COPY of the B2 file (non-numeric omega in a valid row)" $B/n16 $B/raw.txt 2 no
  unset B4S_B2REF

  echo "### B4S-R1-01: run_all.sh with an injected job failure (B4S_OMEGAS=0.30; the job's output path is a directory)"
  echo "# expected: exit 1, 'background job(s) failed', nothing assembled in the output directory"
  mkdir -p $B/fi_build/spec_0.30.csv
  set +e
  B4S_OMEGAS=0.30 B4S_OUT=$B/fi_out B4S_BUILD=$B/fi_build sh sim/lab/b4s/run_all.sh > $B/fi.log 2>&1; rc=$?
  set -e
  nf=$(ls $B/fi_out 2>/dev/null | wc -l | tr -d ' ')
  echo "run_all.sh exit=$rc | $(grep '^ERROR' $B/fi.log) | files in output dir: $nf"
  ok=1; [ "$rc" = 1 ] && [ "$nf" = 0 ] && grep -q 'background job(s) failed' $B/fi.log && ok=0
  check $ok "run_all.sh job-failure injection rejected"

  echo "### B4S-R1-03 / B4S-R2-04: C4 masking control on the archived seed-1 trajectory (omega=0.474, l=0, h=0.2, r_max=40, T=2000)"
  echo "# Stylized: a hypothetical extra component eps*exp(gamma t), orthogonal to the archived trajectory, added in quadrature to"
  echo "# the archived norm; the least-squares slope of log||y|| on [T/2, T] is refitted.  Tests the inference from a total-norm"
  echo "# fit, not whether the sampled matrix has such a mode.  The grid below has 12 (gamma, eps) pairs; statements about it"
  echo "# apply to those 12 pairs only.  Expected (archive): base slope 6.816876e-04; (1e-3, 0.1) log-norm change 4.237e-08."
  set +e
  python3 -I -c '
import csv, math, sys
t, y = [], []
for r in csv.DictReader(open(sys.argv[1])):
    t.append(float(r["t"])); y.append(float(r["log_norm"]))
T = t[-1]
idx = [i for i in range(len(t)) if t[i] >= T / 2]
tw = [t[i] for i in idx]
def fit(ys):
    n = len(tw); mt = sum(tw) / n; my = sum(ys) / n
    return sum((a - mt) * (b - my) for a, b in zip(tw, ys)) / sum((a - mt) ** 2 for a in tw)
def masked(g, e):
    ym = [0.5 * math.log(math.exp(2 * y[i]) + (e * math.exp(g * t[i])) ** 2) for i in idx]
    return max(abs(a - y[i]) for a, i in zip(ym, idx)), fit(ym)
base = fit([y[i] for i in idx])
print("archived fit on [T/2,T] (%d samples): slope=%.6e ; T=%.0f ; 1/T=%.3e ; log_norm(T)=%.4f" % (len(idx), base, T, 1 / T, y[-1]))
print("gamma,eps,gamma*T,max_abs_change_log_norm_in_window,refitted_slope,slope_change")
d01 = None
for g in (1e-3, 2e-3, 5e-3):
    for e in (1e-1, 1.0, 1e1, 1e2):
        d, s = masked(g, e)
        if (g, e) == (1e-3, 1e-1):
            d01 = d
        print("%.0e,%.0e,%.1f,%.3e,%.6e,%.3e" % (g, e, g * T, d, s, s - base))
print("# r3: outside the 12-pair grid, the r2 reviewer case gamma*T=2, eps=1e3 (not part of the grid):")
d, s = masked(1e-3, 1e3)
print("%.0e,%.0e,%.1f,%.3e,%.6e,%.3e" % (1e-3, 1e3, 1e-3 * T, d, s, s - base))
sys.exit(0 if ("%.6e" % base == "6.816876e-04" and "%.3e" % d01 == "4.237e-08") else 1)
' $A/c4_timeseries_w0474_l0_seed1.csv; rc=$?
  set -e
  check $rc "masking control: base slope and the (1e-3, 0.1) log-norm change reproduce the archived values"

  echo "SUMMARY: $(wc -l < $B/checks | tr -d ' ') checks, $(wc -l < $B/fails | tr -d ' ') failed"
} > $OUT
nfail=$(wc -l < $B/fails | tr -d ' ')
rm -rf $B
if [ "$nfail" -ne 0 ]; then echo "FAILED: $nfail check(s) did not meet expectations; see $OUT" >&2; exit 1; fi
echo "done: $OUT (all checks met expectations)"
