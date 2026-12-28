#!/bin/sh
set -eu
s=sim/lab/b2b1_xverify-t1228-a581a6
d=data/lab/b2b1_xverify-t1228-a581a6
r=research/track-b/B2B1-xverify-t1228-a581a6
(cd "$r" && shasum -a 256 -c PREREG.sha256.txt)
tmp=$(mktemp -d "${LAB_SCRATCH:?}/xverify.XXXXXX")
mkdir "$tmp/a" "$tmp/b"
hash_inputs(){
  shasum -a 256 data/lab/b1/* data/lab/b2_* docs/Faza_A_B* research/track-b/B2_M* publication/2026-12/CLAIMS_REGISTER.md publication/2026-12/POPULAR_SCIENCE_ARTICLE.md sim/e7_radial.cpp
}
hash_inputs > "$tmp/start"
cmp "$tmp/start" "$d/input_hashes_start.txt"
"${CXX:-c++}" -std=c++17 -O2 "$s/radial.cpp" -o "$tmp/rad"
for run in a b; do
  "${PYTHON:-python3}" "$s/tabulate.py" "$tmp/rad" "$tmp/$run"
done
for file in source_rows.csv rounding.csv local_slopes.csv lowfreq.csv b1_excursion.csv controls.log; do
  cmp "$tmp/a/$file" "$tmp/b/$file"
  echo "$file byte-identical"
done > "$tmp/run_compare.log"
hash_inputs > "$tmp/input_hashes_end.txt"
cmp "$tmp/start" "$tmp/input_hashes_end.txt"
cp "$tmp/a/"* "$tmp/run_compare.log" "$tmp/input_hashes_end.txt" "$d/"
cat "$d/run_compare.log" "$d/controls.log"
