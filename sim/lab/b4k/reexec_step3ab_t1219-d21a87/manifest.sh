#!/bin/sh
# Integrity manifest (PREREG.md E5): SHA-256 of the committed B4k step-3a/3b outputs, runners, certify scripts, sources,
# frozen step preregistrations and B4s inputs.  Usage, from the repository root:  sh <this> <output file>
set -eu
out=$1
{
  shasum -a 256 data/lab/b4k/step3/* data/lab/b4k/step3b/* \
    sim/lab/b4k/*.py sim/lab/b4k/*.sh sim/lab/b4k/*.cpp \
    research/track-b/B4k-krein-index/PREREG_STEP3.md research/track-b/B4k-krein-index/PREREG_STEP3B.md
  find data/lab/b4s -type f | LC_ALL=C sort | xargs shasum -a 256
} > "$out"
wc -l < "$out"
