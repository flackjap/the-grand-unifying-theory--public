#!/bin/bash
# inside gcc:14 container; $1 = tag
cd /w; mkdir -p out/bin_$1; T=$1; P=src/sim/replay_f1_h1_i1_fixed_tqli.cpp
g++ --version | head -1 > out/$T.toolchain; uname -m >> out/$T.toolchain; ldd --version 2>&1 | head -1 >> out/$T.toolchain
cp -r src /tmp/s; g++ -O2 -std=c++17 draws.cpp -o /tmp/d && /tmp/d > out/$T.draws
(cd /tmp/s && make -s replay-check) > out/${T}_make.log 2>&1; echo "make rc=$?" >> out/${T}_make.log
g++ -O3 -std=c++17 $P -o /tmp/O3; g++ -O3 -std=c++17 -ffp-contract=off $P -o /tmp/O3_nofma; g++ -O0 -std=c++17 $P -o /tmp/O0; g++ -O0 -ffp-contract=off -std=c++17 $P -o /tmp/O0_nofma
g++ -O3 -std=c++17 inst.cpp -o /tmp/inst
/tmp/inst --check --no-write > out/${T}_inst.log 2>&1 &
/tmp/O3_nofma --check --out-dir /w/out/csv_${T}_O3_nofma > out/${T}_O3_nofma.log 2>&1 &
/tmp/O3 --check --out-dir /w/out/csv_${T}_O3 > out/${T}_O3.log 2>&1 &
wait
/tmp/O0 --check --out-dir /w/out/csv_${T}_O0 > out/${T}_O0.log 2>&1 &
/tmp/O0_nofma --check --out-dir /w/out/csv_${T}_O0_nofma > out/${T}_O0_nofma.log 2>&1 &
wait; echo done
