#!/bin/zsh
# D3 r5 revisions 1-2: reproduce the checker, control, C52 and word-count-margin observations.
# Run from the repository root with LAB_SCRATCH set:  zsh data/lab/d3_article/r5/reproduce.sh
# Everything is written under $LAB_SCRATCH/r5repro (never into the workspace). Prints summaries only.
set -e
W=$PWD
S=$LAB_SCRATCH/r5repro
rm -rf $S; mkdir -p $S
python3 -I -B data/lab/d3_article/r5/reconstruct_versions.py $S/versions
for d in pre r0 post; do
  mkdir -p $S/$d
  rsync -a --exclude data/lab/scratch --exclude .lab $W/ $S/$d/
  cp $S/versions/${d}_article.md $S/$d/publication/2026-12/POPULAR_SCIENCE_ARTICLE.md
  cp $S/versions/${d}_refs.md    $S/$d/publication/2026-12/REFERENCES.md
done
set +e
for d in pre r0 post; do
  cd $S/$d
  python3 -I -B sim/lab/d3_article/check_article.py > $S/check_$d.txt; echo "$d checker exit $?: $(grep -E 'body word count' $S/check_$d.txt)"
  mkdir -p $S/ctl_$d
  LAB_SCRATCH=$S/ctl_$d python3 -I -B sim/lab/d3_article/run_controls.py > /dev/null; echo "$d controls exit $?"
  cp data/lab/d3_article/controls.txt $S/controls_$d.txt
  grep -E '^C[0-9]+' $S/controls_$d.txt | sed -E 's/, [0-9]+ FAIL lines//' > $S/verdicts_$d.txt
  echo "$d: $(grep -c 'REJECTED (ok)' $S/verdicts_$d.txt) rejected; not discriminating: $(grep 'NOT DISCRIMINATING' $S/verdicts_$d.txt | cut -d' ' -f1)"
  for f in $S/ctl_$d/d3_controls/*.md; do
    echo "$(basename $f .md) $(python3 -I -B sim/lab/d3_article/check_article.py --article $f | grep -c '^FAIL: word count')"
  done | sort > $S/wc_$d.txt
  cd $W
done
cmp -s $S/verdicts_pre.txt $S/verdicts_post.txt && echo "verdict lines pre == post"
cmp -s $S/verdicts_r0.txt $S/verdicts_post.txt && echo "verdict lines r0 == post"
cmp -s $S/versions/r1_refs.md publication/2026-12/REFERENCES.md || echo "post REFERENCES.md differs from r1 (revision 2: BJK2012 row only)"
echo "controls whose word-count FAIL count differs (control pre post):"
join $S/wc_pre.txt $S/wc_post.txt | awk '$2!=$3'
echo "C52 word-count FAIL (pre r0 post): $(grep '^C52 ' $S/wc_pre.txt | cut -d' ' -f2) $(grep '^C52 ' $S/wc_r0.txt | cut -d' ' -f2) $(grep '^C52 ' $S/wc_post.txt | cut -d' ' -f2)"
python3 -I -B data/lab/d3_article/r5/sentence_diff.py $S/versions/pre_article.md $S/versions/post_article.md | cmp - data/lab/d3_article/r5/sentence_diff.txt && echo "sentence_diff.txt reproduced"
