#!/bin/sh
# Task t1220-663391 (amendment A1): generate the run C/D driver copies mechanically from the unchanged t1220-b1229c
# drivers.  Run from the repository root:  sh sim/lab/b4s/reexec_t1220-b1229c/make_cd_scripts.sh
# Changes: context C takes the A branch (threads unpinned), context D the B branch (pinned); log and output paths move to
# runs_CD_log.tsv and run_C/ run_D/.  Nothing else changes (check with: diff run_chunk.sh run_chunk_cd.sh).
set -e
D=sim/lab/b4s/reexec_t1220-b1229c
sed -e 's/^  A) unset/  C) unset/' -e 's/^  B) export/  D) export/' \
    -e 's#reexec-t1220-b1229c/runs_log.tsv#reexec-t1220-b1229c/runs_CD_log.tsv#' \
    -e 's#run_chunk.sh <ctx A|B>#run_chunk_cd.sh <ctx C|D>#' "$D/run_chunk.sh" > "$D/run_chunk_cd.sh"
sed -e 's/^  A) unset/  C) unset/' -e 's/^  B) export/  D) export/' \
    -e 's#assemble.sh <ctx A|B>#assemble_cd.sh <ctx C|D>#' "$D/assemble.sh" > "$D/assemble_cd.sh"
