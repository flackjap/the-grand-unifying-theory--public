#!/bin/sh
# Task t1220-547d47, revision 2: sorted SHA-256 manifest of the frozen/historical and protected files this task must not
# change: docs/Faza_*.md, the v1.0 dossier, docs/gpt6/**, docs/reviews/001-*, benchmarks/*/STAGE0_SPEC_*,
# benchmarks/j2/fixtures/** and generate_fixtures.py (any submissions/ path is pruned, never listed), the claims register
# and the technical report. Complements manifest.sh (archived B4s data, B4s code, B4s REPORT.md).
# Run from the repository root:  sh sim/lab/b4s/reexec_t1220-b1229c/frozen_manifest.sh > <file>
set -e
{
  ls docs/Faza_*.md docs/Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md docs/reviews/001-* \
     benchmarks/*/STAGE0_SPEC_* benchmarks/j2/generate_fixtures.py \
     publication/2026-12/CLAIMS_REGISTER.md publication/2026-12/TECHNICAL_REPORT.md
  find docs/gpt6 benchmarks/j2/fixtures -name submissions -prune -o -type f -print
} | LC_ALL=C sort | while IFS= read -r f; do shasum -a 256 "$f"; done
