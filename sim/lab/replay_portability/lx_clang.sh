#!/bin/bash
cd /w; T=$1; P=src/sim/replay_f1_h1_i1_fixed_tqli.cpp
apt-get update -qq >/dev/null 2>&1; apt-get install -y -qq clang libc++-dev libc++abi-dev > out/${T}_apt.log 2>&1
{ clang++ --version | head -2; uname -m; ldd --version 2>&1 | head -1; dpkg -l | grep -E 'libc\+\+-|libstdc' | awk '{print $2,$3}'; } > out/$T.toolchain
clang++ -stdlib=libc++ -O2 -std=c++17 draws.cpp -o /tmp/d1 && /tmp/d1 > out/${T}_libcxx.draws; clang++ -stdlib=libstdc++ -O2 -std=c++17 draws.cpp -o /tmp/d2 && /tmp/d2 > out/${T}_libstdcxx.draws
clang++ -stdlib=libc++ -O3 -std=c++17 $P -o /tmp/a; clang++ -stdlib=libstdc++ -O3 -std=c++17 $P -o /tmp/b; clang++ -stdlib=libc++ -O3 -ffp-contract=off -std=c++17 $P -o /tmp/c
for x in a:libcxx_O3 b:libstdcxx_O3 c:libcxx_O3_nofma; do n=${T}_${x#*:}; ( /tmp/${x%%:*} --check --out-dir /w/out/csv_$n > out/$n.log 2>&1; echo "rc=$?" >> out/$n.log ) & done; wait; echo done
