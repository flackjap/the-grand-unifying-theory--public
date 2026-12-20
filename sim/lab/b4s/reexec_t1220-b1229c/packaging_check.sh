#!/bin/sh
# Task t1220-ecdb9d (packaging only).  Shows that the consolidated layout reproduces the t1220-663391 verdicts exactly.
#   sh sim/lab/b4s/reexec_t1220-b1229c/packaging_check.sh [<verdict table out, default $LAB_SCRATCH/verdict_table.csv>]
# Run from the repository root.  Writes only under $LAB_SCRATCH (and the optional table path).
# 1. Build a scratch tree: the committed scripts, the archived r0 files of data/lab/b4s/ (read-only copies), and the
#    committed files of data/lab/b4s/reexec-t1220-b1229c/.
# 2. pack_tables.py unpack: re-create every merged earlier file and check it against FILE_DISPOSITION.csv; then
#    shasum -c the earlier patch's own SHA256SUMS.txt (kept byte-unchanged) in that tree.
# 3. Re-run the UNCHANGED compare.py on run_A..run_D, g5_outcome.py on cmp_A/B, g5_final.sh (C/D), and
#    prefactor_ratios.py, and compare every output byte-for-byte with the earlier patch's file.
# 4. verdict_table.py: before (hash-verified earlier files) vs after (regenerated) table; 0 differing rows required.
set -e
export PYTHONDONTWRITEBYTECODE=1
ROOT=$(pwd)
TAB=${1:-${LAB_SCRATCH:?LAB_SCRATCH not set}/verdict_table.csv}
case "$TAB" in /*) ;; *) TAB="$ROOT/$TAB" ;; esac
S=${LAB_SCRATCH:?LAB_SCRATCH not set}/pkgcheck_$$
R=data/lab/b4s/reexec-t1220-b1229c
X=sim/lab/b4s/reexec_t1220-b1229c
mkdir -p "$S/sim/lab/b4s" "$S/$R" "$S/regen" "$S/regen_final"
cp -R "$X" "$S/sim/lab/b4s/"
for f in data/lab/b4s/*.*; do cp "$f" "$S/data/lab/b4s/"; done
for f in "$R"/*; do [ -f "$f" ] && cp "$f" "$S/$R/"; done
fail=0
echo "== 1. reconstruction from the consolidated tables"
out=$(python3 -I "$X/pack_tables.py" unpack "$S/$R" "$S/$R") || fail=1
echo "$out" | tail -n 1
n_ok=$(cd "$S/$R" && shasum -a 256 -c SHA256SUMS.txt 2>/dev/null | grep -c ': OK$' || true)
n_all=$(wc -l < "$S/$R/SHA256SUMS.txt" | tr -d ' ')
echo "earlier SHA256SUMS.txt (byte-unchanged, written by t1220-663391): $n_ok/$n_all OK"
[ "$n_ok" = "$n_all" ] || fail=1
echo "== 2. unchanged comparison scripts re-run on the reconstructed inputs (cwd = scratch tree)"
cd "$S"
same() { if cmp -s "$1" "$2"; then echo "byte-identical: $3"; else echo "DIFFERS: $3"; fail=1; fi; }
for r in A B C D; do
  python3 -I "$X/compare.py" "$R/run_$r" > regen/cmp_$r.txt
  same regen/cmp_$r.txt "$R/cmp_$r.txt" "compare.py run_$r -> cmp_$r.txt"
done
python3 -I "$X/g5_outcome.py" regen > regen/g5_outcome.txt
same regen/g5_outcome.txt "$R/g5_outcome.txt" "g5_outcome.py (runs A, B) -> g5_outcome.txt"
sh "$X/g5_final.sh" regen_final > /dev/null
for f in cmp_C.txt cmp_D.txt g5_final.txt; do same regen_final/$f "$R/$f" "g5_final.sh (runs C, D) -> $f"; done
cp regen_final/g5_final.txt regen/g5_final.txt
python3 -I "$X/prefactor_ratios.py" > regen/prefactor_ratios.txt
same regen/prefactor_ratios.txt "$R/prefactor_ratios.txt" "prefactor_ratios.py -> prefactor_ratios.txt"
echo "== 3. per-item and overall verdicts"
for r in A B C D; do
  echo "run_$r: $(grep -c '  IDENTICAL  ' regen/cmp_$r.txt)/12 R1 IDENTICAL; $(grep -E '^(CATEGORY_|GROWING_|B4S14_)' regen/cmp_$r.txt | tr '\n' ' ')"
done
echo "g5_outcome.txt (A/B): $(tail -n 1 regen/g5_outcome.txt)"
echo "g5_final.txt (C/D, governing): $(tail -n 1 regen/g5_final.txt)"
echo "== 4. before/after verdict table"
python3 -I "$X/verdict_table.py" "$R" regen "$TAB" || fail=1
cd "$ROOT"
rm -rf "$S"
if [ $fail = 0 ]; then echo "PACKAGING-CHECK: PASS"; else echo "PACKAGING-CHECK: FAIL"; exit 1; fi
