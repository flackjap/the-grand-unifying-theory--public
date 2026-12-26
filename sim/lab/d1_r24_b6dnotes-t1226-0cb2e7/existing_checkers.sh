#!/bin/sh
# D1 r24 (t1226-0cb2e7): PREREG §6 existing-checker and inventory impact, BEFORE vs AFTER (= BEFORE + r24 block).
# Usage (repository root): sh sim/lab/d1_r24_b6dnotes-t1226-0cb2e7/existing_checkers.sh
# All copies and raw outputs live in $LAB_SCRATCH/ec; only the summary logs are written to the data directory.
# Every checker is run unmodified, with cwd = the copy root; copy paths are normalised to ROOT.
set -u
S="$LAB_SCRATCH/ec"; REPO="$(pwd)"; D="$REPO/data/lab/d1_r24_b6dnotes-t1226-0cb2e7"; M="$REPO/sim/lab/d1_r24_b6dnotes-t1226-0cb2e7"
rm -rf "$S"; mkdir -p "$S"
rsync -a "$LAB_SCRATCH/before/" "$S/B/"
rsync -a "$LAB_SCRATCH/before/" "$S/A/"
python3 -I "$M/notes.py" --pre "$S/B" --hits "$D/search_hits.csv" --apply "$S/A" > /dev/null || exit 2
LOG="$S/ec.log"; : > "$LOG"
norm() { sed -e "s#$1#ROOT#g" -e "s#$LAB_SCRATCH#SCRATCH#g"; }
run() {  # name, side, copy, command...
  name="$1"; side="$2"; root="$3"; shift 3
  out=$(cd "$root" && "$@" 2>&1); rc=$?
  body=$(printf '%s\n' "$out" | norm "$root")
  h=$(printf '%s\n' "$body" | shasum -a 256 | cut -c1-16)
  printf '=== %s [%s] exit %d sha %s\n%s\n' "$name" "$side" "$rc" "$h" "$body" >> "$LOG"
  printf '%s|%s|%d|%s\n' "$name" "$side" "$rc" "$h" >> "$S/summary.txt"
}
for side in B A; do
  R="$S/$side"
  run "r32 check_r32 --root ." "$side" "$R" python3 -I sim/lab/d2_r32_b6ds5-t1226-dac83d/check_r32.py --root .
  # r33-prep checker, documented use: a further copy with the r33-prep proposals applied (scratch only)
  rsync -a --delete "$R/" "$S/${side}p/"
  (cd "$R" && python3 -I sim/lab/d2_r33p_b6d7cell-t1226-c7633b/proposals.py --pre "$R" --apply "$S/${side}p") > "$S/${side}_r33p_apply.txt" 2>&1
  run "r33p check_r33p --pre . --root <copy+r33p proposals>" "$side" "$R" python3 -I sim/lab/d2_r33p_b6d7cell-t1226-c7633b/check_r33p.py --pre . --root "$S/${side}p" --log "$S/${side}_r33p.log"
  printf '%s\n' "--- r33p log [$side]" >> "$LOG"; norm "$R" < "$S/${side}_r33p.log" | sed "s#$S/${side}p#COPYP#g" | grep -v '^INFO ' >> "$LOG"
  # release inventory, output to scratch
  run "release inventory (tag audit)" "$side" "$R" python3 -I sim/lab/release_inventory-t1222-61f333/inventory.py --out "$S/inv_$side"
done
# r32 30-invocation suite (covers r30 line_diff/check_foundation_current, r31 default/--pretask, s1s2fix, d1_register, ...)
rsync -a --delete "$S/B/" "$S/b32/"; rsync -a --delete "$S/A/" "$S/a32/"
python3 -I sim/lab/d2_r32_b6ds5-t1226-dac83d/existing_checkers.py "$S/b32" --dump "$S/dump_b32" --log "$S/chk_b32.log" > /dev/null 2>&1
python3 -I sim/lab/d2_r32_b6ds5-t1226-dac83d/existing_checkers.py "$S/a32" --dump "$S/dump_a32" --log "$S/chk_a32.log" > /dev/null 2>&1
python3 -I sim/lab/d2_r32_b6ds5-t1226-dac83d/compare_checkers.py "$S/chk_b32.log" "$S/chk_a32.log" "$S/dump_b32" "$S/dump_a32" --out "$S/r32suite_compare.log" > /dev/null 2>&1
echo "compare_checkers exit $?" >> "$S/r32suite_compare.log"
# inventory CSV comparison
{ for f in tag_mismatches.csv partition_totals.csv cited_ids.csv od_blocks.csv; do
    if cmp -s "$S/inv_B/$f" "$S/inv_A/$f"; then echo "$f: IDENTICAL"; else echo "$f: DIFFERS"; diff "$S/inv_B/$f" "$S/inv_A/$f" | head -20; fi; done
  echo "tag findings before: $(($(wc -l < "$S/inv_B/tag_mismatches.csv") - 1)), after: $(($(wc -l < "$S/inv_A/tag_mismatches.csv") - 1))"
} > "$S/inv_compare.txt"
# r1 (amendment 1): diagnostic (BEFORE + one appended newline) and deterministic assembly of the two committed logs
rsync -a --delete "$S/B/" "$S/N/"; printf '\n' >> "$S/N/publication/2026-12/CLAIMS_REGISTER.md"
rsync -a --delete "$S/N/" "$S/Np/"
(cd "$S/N" && python3 -I sim/lab/d2_r33p_b6d7cell-t1226-c7633b/proposals.py --pre "$S/N" --apply "$S/Np") > /dev/null 2>&1
(cd "$S/N" && python3 -I sim/lab/d2_r33p_b6d7cell-t1226-c7633b/check_r33p.py --pre . --root "$S/Np" --log "$S/N_r33p.log") > /dev/null 2>&1; nrc=$?
diag=$(grep '^PROBLEM' "$S/N_r33p.log" | sed "s#$S/N#ROOT#g")
blk=$(shasum -a 256 "$D/r24_block_proposed.md" | cut -d' ' -f1)
{ echo "D1 r24 (t1226-0cb2e7) PREREG §6: existing checkers, BEFORE = pre-task copy, AFTER = BEFORE + r24 block appended to the register (nothing else changed). Block: r24_block_proposed.md sha256 $blk (r1, PREREG_AMENDMENT_1). Produced by: sh sim/lab/d1_r24_b6dnotes-t1226-0cb2e7/existing_checkers.sh"
  echo; echo "SUMMARY (name | side | exit | sha16 of normalised output)"; grep -v '^release inventory' "$S/summary.txt"
  echo; echo "DIAGNOSTIC (informational): BEFORE + one appended newline only (no note text) -> check_r33p exit $nrc, $diag"
  echo; echo "NORMALISED OUTPUT (INFO lines of check_r33p omitted)"; cat "$LOG"
  echo; echo "=== r32 30-invocation suite (sim/lab/d2_r32_b6ds5-t1226-dac83d/existing_checkers.py on full copies, compared by its compare_checkers.py)"
  cat "$S/r32suite_compare.log"
} > "$D/existing_checkers_before_after.log"
{ echo "D1 r24 (t1226-0cb2e7): release inventory sim/lab/release_inventory-t1222-61f333/inventory.py, unmodified, cwd = copy, --out in \$LAB_SCRATCH/ec/inv_{B,A}; B = pre-task copy, A = B + r24 block (sha256 $blk)"
  grep '^release inventory' "$S/summary.txt"
  for side in B A; do echo "[$side] last line: $(grep -A1 "^=== release inventory (tag audit) \[$side\]" "$LOG" | tail -1)"; done
  cat "$S/inv_compare.txt"
} > "$D/inventory_before_after.log"
echo done
