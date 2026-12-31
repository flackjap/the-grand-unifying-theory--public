cd /w; T=$1; for o in "-O0:O0" "-O3 -ffp-contract=off:O3nofma"; do g++ ${o%%:*} -std=c++17 small.cpp -o /tmp/${o##*:}; /tmp/${o##*:} --out-dir /w/out/small_${T}_${o##*:} > /w/out/small_${T}_${o##*:}.log 2>&1 & done; wait
diff -r out/small_${T}_O0 out/small_${T}_O3nofma && echo "$T O0 == O3nofma byte-identical, all phases, files: $(ls out/small_${T}_O0 | wc -l)"
