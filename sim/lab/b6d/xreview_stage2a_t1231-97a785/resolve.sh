#!/bin/bash
set -eu
b=${LAB_SCRATCH:?}/b
if [[ ${1:-} != continue ]]; then
 g++ -O3 -std=c++17 -Wall sim/lab/b6d/e7_two_body_b6d.cpp -o "$b"
 "$b" one G_r52 52 80 0.25 single0 0 1000000 1e-11 5000,1000000 > "$LAB_SCRATCH/G_r52.0"
fi
for grid in G_r52 G_h32 G_h16; do
 case $grid in
 G_r52) rho=52; h=0.25;;
 G_h32) rho=64; h=0.32;;
 G_h16) rho=64; h=0.16;;
 esac
 for R in 0 35 36 37; do
  [[ $grid.$R == G_r52.0 ]] && continue
  kind=two
  if [[ $R == 0 ]]; then kind=single0; fi
  "$b" one "$grid" "$rho" 80 "$h" "$kind" "$R" 1000000 1e-11 5000,1000000 > "$LAB_SCRATCH/$grid.$R"
 done
done
