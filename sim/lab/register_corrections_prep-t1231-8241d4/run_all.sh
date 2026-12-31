#!/bin/sh
# Task t1231-8241d4: regenerate every committed artifact of the prepared (NOT APPLIED) item-2 register package and of the
# Part B r14 accounting.   sh sim/lab/register_corrections_prep-t1231-8241d4/run_all.sh [TASK_START_HASHES_FILE]
# Run from the repository root. Writes only to data/lab/register_corrections_prep-t1231-8241d4/ and $LAB_SCRATCH
# (default data/lab/scratch). Never writes to publication/ and never edits a checker or mapping file.
set -eu
export PYTHONDONTWRITEBYTECODE=1
S=sim/lab/register_corrections_prep-t1231-8241d4
D=data/lab/register_corrections_prep-t1231-8241d4
X=${LAB_SCRATCH:-data/lab/scratch}/register_corrections_prep
mkdir -p "$X" "$D"; X=$(cd "$X" && pwd)
P=publication/2026-12
REG=$P/CLAIMS_REGISTER.md
snap() { shasum -a 256 $REG $P/TECHNICAL_REPORT.md $P/POPULAR_SCIENCE_ARTICLE.md $P/REFERENCES.md $(find $P/article-release -type f | LC_ALL=C sort); }
snap > "$X/run_start.txt"
copyroot() { rm -rf "$1"; mkdir -p "$1"; rsync -a --exclude data/lab/scratch --exclude .lab --exclude __pycache__ ./ "$1/"; }

# Part A (1) edit specification + consistency, twice, byte-identical
python3 -I -B $S/parse_sources.py --root . --out "$D/edit_spec.csv" --consistency "$D/consistency.csv"
python3 -I -B $S/parse_sources.py --root . --out "$X/edit_spec_run2.csv" --consistency "$X/consistency_run2.csv" > /dev/null
cmp "$D/edit_spec.csv" "$X/edit_spec_run2.csv"; cmp "$D/consistency.csv" "$X/consistency_run2.csv"
echo "parser reproducibility: byte-identical ($(shasum -a 256 "$D/edit_spec.csv" | cut -c1-64))"

# (2) dry run on a scratch copy; (3) successor check and controls
python3 -I -B $S/dry_run.py --root . --spec "$D/edit_spec.csv" --outdir "$D" --scratch "$X/dryrun"
POST="$X/dryrun/CLAIMS_REGISTER.dryrun.md"
python3 -I -B $S/successor_check.py $REG "$POST" > "$D/successor_check.log"; cat "$D/successor_check.log"
python3 -I -B $S/run_controls.py $REG "$POST" "$X/controls" > "$D/controls.log"; tail -1 "$D/controls.log"

# (4) checker sweep: current tree vs dry-run register, checkers unchanged, scratch roots only
copyroot "$X/rootH"; copyroot "$X/rootA"; cp "$POST" "$X/rootA/$REG"
python3 -I -B $S/pin_run.py --list $S/partA_checkers.txt --head "$X/rootH" --edit "$X/rootA" --out "$X/sweepA.txt" --label dryrun
python3 -I -B $S/pin_sweep.py --root . --part A --out "$X/pinA_static.txt" > /dev/null
{ echo "# Part A checker sweep: committed checkers run unchanged; 'head' = current tree, 'dryrun' = same tree with the dry-run register"
  cat "$X/sweepA.txt"
  echo "# static: committed scripts under sim/ that contain the register's current SHA-256 (full or >=8-hex prefix)"
  grep 'PIN-REGISTER-HASH' "$X/pinA_static.txt" || echo "(none)"
  echo "# check_register.py FAIL lines on the dry-run register:"
  (cd "$X/rootA" && python3 -I -B sim/lab/d1_register/check_register.py --brief 2>&1 | grep '^FAIL' | cut -c1-220) || true
} > "$D/checker_sweep.txt"
tail -1 "$X/sweepA.txt"

# Part B: controls, and before/after output of the checker (before = head checker reconstructed exactly, r14 absent)
python3 -I -B $S/run_partb_controls.py --root . --scratch "$X/pbctl" > "$D/partb_controls.log"; tail -1 "$D/partb_controls.log"
copyroot "$X/rootPre"
python3 -I -B $S/partb_build.py --root . --tasks "$D/partb_tasks.txt" --mapping "$X/r14_rebuilt.json" \
  --checker-in sim/lab/d1_register/check_register.py --checker-out "$X/rootPre/sim/lab/d1_register/check_register.py" --revert
rm "$X/rootPre/sim/lab/d1_register/review_mapping_r14.json"
cmp "$X/r14_rebuilt.json" sim/lab/d1_register/review_mapping_r14.json && echo "r14 mapping: rebuilt from the record files, byte-identical"
(cd "$X/rootPre" && python3 -I -B sim/lab/d1_register/check_register.py > "$X/cr_before.log" 2>&1) || true
python3 -I -B sim/lab/d1_register/check_register.py > "$X/cr_after.log" 2>&1 || true
sed -n 's/^FAIL: review records of task \(.*\) are not accounted for in the mapping file$/\1/p' "$X/cr_before.log" > "$X/tasks_before.txt"
cmp "$X/tasks_before.txt" "$D/partb_tasks.txt" && echo "unaccounted tasks at head == partb_tasks.txt ($(wc -l < "$D/partb_tasks.txt" | tr -d ' '))"
{ echo "# check_register.py output, head checker (r14 absent) vs with r14 + mirrored loader; full diff"
  diff "$X/cr_before.log" "$X/cr_after.log" || true
  echo "# before: $(tail -1 "$X/cr_before.log")"; echo "# after:  $(tail -1 "$X/cr_after.log")"
  echo "# lines identical apart from the diff above: $(grep -c '' "$X/cr_after.log") after-lines"; } > "$D/check_register_before_after.diff"
tail -2 "$D/check_register_before_after.diff" | head -1
# re-run of the Part B dynamic sweep after the edit: reconstructed head (rootPre) vs current tree (rootPost); the original
# pre-edit record is pin_sweep_partB.txt (written before sim/lab/d1_register was edited, not regenerated here)
copyroot "$X/rootPost"
python3 -I -B $S/pin_run.py --list $S/partB_scripts.txt --head "$X/rootPre" --edit "$X/rootPost" --out "$D/pin_sweep_partB_rerun.txt" --label r14

# C1A-08 derivation checks
python3 -I -B $S/c1a08_scaling.py --root . > "$D/c1a08_check.txt"; tail -1 "$D/c1a08_check.txt"

snap > "$X/run_end.txt"
{
  if [ "${1:-}" != "" ]; then echo "## task start (before any artifact)"; cat "$1"; fi
  echo "## end of run_all.sh"; date -u +%Y-%m-%dT%H:%M:%SZ; cat "$X/run_end.txt"
  if [ "${1:-}" != "" ] && [ "$(grep publication/ "$1")" = "$(cat "$X/run_end.txt")" ]; then echo "RESULT: publication files identical at task start and end"
  elif [ "${1:-}" = "" ] && cmp -s "$X/run_start.txt" "$X/run_end.txt"; then echo "RESULT: run start and end identical"
  else echo "RESULT: DIFFERENT"; exit 1; fi
} > "$D/inputs_sha256_start_end.txt"
tail -1 "$D/inputs_sha256_start_end.txt"
