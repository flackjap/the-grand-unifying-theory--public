#!/bin/bash
cd /w; T=$1; P=src/sim/replay_f1_h1_i1_fixed_tqli.cpp
{ g++ --version | head -1; uname -m; ldd --version 2>&1 | head -1; grep -m1 'model name' /proc/cpuinfo; grep -m1 -oE '\bfma\b' /proc/cpuinfo || echo 'no fma flag'; } > out/$T.toolchain
g++ -O2 -std=c++17 draws.cpp -o /tmp/d && /tmp/d > out/$T.draws
cp -r src /tmp/s; (cd /tmp/s && make sim/replay_f1_h1_i1_fixed_tqli) > out/${T}_build.log 2>&1
cp /tmp/s/sim/replay_f1_h1_i1_fixed_tqli /tmp/O3
echo "O3 vfmadd count: $(objdump -d /tmp/O3 | grep -c vfmadd)" >> out/$T.toolchain
g++ -O3 -std=c++17 -mfma $P -o /tmp/O3_mfma; echo "O3 -mfma vfmadd count: $(objdump -d /tmp/O3_mfma | grep -c vfmadd)" >> out/$T.toolchain
g++ -O0 -std=c++17 $P -o /tmp/O0; g++ -O3 -std=c++17 inst.cpp -o /tmp/inst
g++ -O3 -std=c++17 -ffp-contract=off $P -o /tmp/O3_nofma; cmp /tmp/O3 /tmp/O3_nofma && echo "O3 and O3 -ffp-contract=off binaries identical" >> out/$T.toolchain
/tmp/inst --check --no-write > out/${T}_inst.log 2>&1 &
( /tmp/O3 --check --out-dir /w/out/csv_${T}_O3 > out/${T}_O3.log 2>&1; echo "rc=$?" >> out/${T}_O3.log ) &
( /tmp/O3_mfma --check --out-dir /w/out/csv_${T}_O3_mfma > out/${T}_O3_mfma.log 2>&1; echo "rc=$?" >> out/${T}_O3_mfma.log ) &
wait
( /tmp/O0 --check --out-dir /w/out/csv_${T}_O0 > out/${T}_O0.log 2>&1; echo "rc=$?" >> out/${T}_O0.log ) &
( /tmp/O3 --self-test-boundaries; /tmp/O3 --self-test-fail; echo "selftestfail rc=$?" ) > out/${T}_selftests.log 2>&1
wait; echo done
