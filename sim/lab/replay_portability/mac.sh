#!/bin/bash
cd /private/tmp/claude-501/s/998109258499/scratchpad/linux
P=src/sim/replay_f1_h1_i1_fixed_tqli.cpp
g++ -O3 -std=c++17 $P -o out/mac_O3 && g++ -O3 -std=c++17 -ffp-contract=off $P -o out/mac_O3_nofma && g++ -O0 -std=c++17 $P -o out/mac_O0 && g++ -O0 -std=c++17 -ffp-contract=off $P -o out/mac_O0_nofma
cd out
for b in mac_O3 mac_O3_nofma mac_O0 mac_O0_nofma; do ( /usr/bin/time -p ./$b --check --out-dir csv_$b > $b.log 2>&1; echo "rc=$?" >> $b.log ) & done; wait
