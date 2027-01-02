set -u
apt-get update -qq >/dev/null && apt-get install -y -qq g++ make >/dev/null 2>&1
cd /src
{ echo "image debian:trixie"; uname -srm; g++ --version | head -1; ldd --version | head -1; echo "commit $COMMIT"; echo "command make sim/replay_f1_h1_i1_fixed_tqli && ./sim/replay_f1_h1_i1_fixed_tqli --check --no-write"; } > /out/env.txt
rm -f sim/replay_f1_h1_i1_fixed_tqli
make sim/replay_f1_h1_i1_fixed_tqli > /out/build.txt 2>&1; echo "build exit $?" >> /out/env.txt
./sim/replay_f1_h1_i1_fixed_tqli --check --no-write > /out/replay.txt 2>&1; echo "replay exit $?" >> /out/env.txt
