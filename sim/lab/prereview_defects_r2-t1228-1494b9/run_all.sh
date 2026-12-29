#!/bin/sh
# Pre-review defects ledger r2 (task t1228-1494b9): full reproduction from the repository root.
# Needs LAB_SCRATCH and (r1, PREREG_ADDENDUM_R1 A4: required, fail closed) LR_TEX = path to the Levin-Rubakov
# arXiv:1010.0030v1 TeX text-aug19final.tex (sha256 7cd16d12...e7fe744), obtained with:
#   mkdir -p "$LAB_SCRATCH/lr_src/x"
#   curl -sS -m 30 -L -o "$LAB_SCRATCH/lr_src/eprint" https://arxiv.org/e-print/1010.0030v1   # gzip tar, sha256 b724018c...9952
#   tar -xzf "$LAB_SCRATCH/lr_src/eprint" -C "$LAB_SCRATCH/lr_src/x"
#   LR_TEX="$LAB_SCRATCH/lr_src/x/text-aug19final.tex"
set -eu
S=sim/lab/prereview_defects_r2-t1228-1494b9
D=data/lab/prereview_defects_r2-t1228-1494b9
: "${LAB_SCRATCH:?}"
[ -n "${LR_TEX:-}" ] && [ -f "$LR_TEX" ] || { echo "LR_TEX unset or missing: refusing to run (lr_check.txt left unchanged)"; exit 3; }
(cd research/track-d/prereview-defects-r2-t1228-1494b9 && shasum -a 256 -c PREREG.sha256.txt 2>/dev/null | head -1 && shasum -a 256 -c PREREG_ADDENDUM_R1.sha256.txt 2>/dev/null | head -1)
T="publication/2026-12/TECHNICAL_REPORT.md publication/2026-12/CLAIMS_REGISTER.md publication/2026-12/POPULAR_SCIENCE_ARTICLE.md research/track-d/D2-section1-t1222-d40302/SECTION1_DRAFT.md research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md research/track-d/D2-section9-t1218-fb2b1d/SECTION9_DRAFT.md data/lab/b1/original.txt data/lab/b1/timeseries.csv data/lab/b1/summary.csv docs/research/owner-decisions.json"
shasum -a 256 $T > "$D/input_hashes_start.txt"
python3 -I $S/rederive.py --root . --out $D --lr-tex "$LR_TEX"
python3 -I $S/locate.py locate --root . --out $D
python3 -I $S/adjudications.py --root . --out $D
python3 -I $S/locate.py verdicts --root . --out $D
rm -rf "$LAB_SCRATCH/probe/tree" "$LAB_SCRATCH/probe/lab_scratch"
mkdir -p "$LAB_SCRATCH/probe"
rsync -a --exclude data/lab/scratch --exclude .lab --exclude .git ./ "$LAB_SCRATCH/probe/tree/"
python3 -I $S/probe.py --tree "$LAB_SCRATCH/probe/tree" --verdicts $D/verdicts.csv --out $D
python3 -I $S/art39_wordcount.py --tree "$LAB_SCRATCH/probe/tree" --out $D
python3 -I $S/locate.py persist --root . --out $D
python3 -I $S/controls.py --root . --scratch "$LAB_SCRATCH/controls" --out $D --lr-tex "$LR_TEX"
shasum -a 256 $T > "$D/input_hashes_end.txt"
cmp "$D/input_hashes_start.txt" "$D/input_hashes_end.txt" && echo "INPUT HASHES UNCHANGED"
