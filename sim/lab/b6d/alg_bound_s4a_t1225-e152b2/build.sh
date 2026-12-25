#!/usr/bin/env bash
# Build algb_ckpt (task t1225-e152b2) into BINDIR (scratch only). Usage (repository root): bash build.sh BINDIR
# Same flags as the stage-1 tool (README of alg_bound_t1224-4a0c60): -O3 -std=c++17 -Wall, default -ffp-contract.
# ALGB_BUILD_ID = SHA-256 of (tool source, solver source); it is embedded in every checkpoint and checked on resume.
set -eu
B=${1:?BINDIR}; mkdir -p "$B"
R=$(pwd); T=$R/sim/lab/b6d/alg_bound_s4a_t1225-e152b2/algb_ckpt.cpp; S=$R/sim/lab/b6d/stage2b/e7_two_body_b6d_bc2.cpp
ID=$(cat "$T" "$S" | shasum -a 256 | cut -c1-16)
g++ -O3 -std=c++17 -Wall -DSOLVER_SRC="\"$S\"" -DALGB_BUILD_ID="\"$ID\"" "$T" -o "$B/algb_ckpt"
echo "built $B/algb_ckpt build_id=$ID"
