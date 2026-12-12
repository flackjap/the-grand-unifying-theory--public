#!/usr/bin/env bash
# C2 r1 — re-run the retrievals and print the locators read in REPORT.md.
# Downloads arXiv e-print sources into the scratch area (never into the repository),
# extracts each into its own directory, prints SHA-256 of each download, and prints
# the inferred equation numbers of the labels cited in REPORT.md.
# Usage (from the repository root):  bash research/track-c/C2-reference-verification/locate.sh
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
OUT="${LAB_SCRATCH:-data/lab/scratch}/c2-relocate"
mkdir -p "$OUT"
ids="1808.09320 1010.0030 gr-qc/0411023 1207.3764 1703.04016v4 1805.11929 1905.05146 gr-qc/0501041 hep-th/9803075"
for id in $ids; do
  n=$(echo "$id" | tr / _)
  curl -sS -L -m 90 -o "$OUT/$n.src" "https://arxiv.org/e-print/$id"
  mkdir -p "$OUT/x_$n"
  if tar -tzf "$OUT/$n.src" >/dev/null 2>&1; then tar -xzf "$OUT/$n.src" -C "$OUT/x_$n" --no-same-owner
  else gunzip -c "$OUT/$n.src" > "$OUT/x_$n/main.tex"; fi
done
( cd "$OUT" && shasum -a 256 ./*.src )
# Expand the \be/\ee/\bea/\eea macros used by several sources, then number equations.
num() {  # $1 = tex file, $2 = first line to keep (drops preamble macro definitions)
  perl -pe 's/\\bea\b/\\begin{eqnarray}/g; s/\\eea\b/\\end{eqnarray}/g; s/\\be\b/\\begin{equation}/g; s/\\ee\b/\\end{equation}/g' "$1" \
    | sed "1,$(( $2 - 1 ))d" > "$OUT/tmp.tex"
  python3 -I "$HERE/eqnum.py" "$OUT/tmp.tex"
}
echo "== Giulini (global arabic numbering; expect eq:SRT-VanishingIntegrals=17 ... GaussTheoremSpatial-2=20)"
python3 -I "$HERE/eqnum.py" "$OUT/x_1808.09320/LauesTheorem_arXiv.tex" 1060 | grep -E "EM-Symmetry|EM-ConservationSRT|Stationarity|VanishingIntegrals|LaueThmProof|GaussTheoremSpatial|LauesThmClassic1$"
grep -n "begin{theorem}\[Laue" "$OUT/x_1808.09320/LauesTheorem_arXiv.tex"
echo "== Levin-Rubakov (preamble dropped; expect labels 1*=1, 3=4, 4X=5, add1=6, unlabelled=7, 4+=8, 11=9, 12=10)"
python3 -I "$HERE/eqnum.py" <(perl -pe 's/\\bea\b/\\begin{eqnarray}/g; s/\\eea\b/\\end{eqnarray}/g; s/\\be\b/\\begin{equation}/g; s/\\ee\b/\\end{equation}/g' "$OUT/x_1010.0030/text-aug19final.tex" | sed '1,45d')
echo "== LPS (expect lag-fls=1, Nother-charge=4, Q-eng=6, Q-charge=7, eqs=8, massless-asymp=10)"
num "$OUT/x_1805.11929/paper1.tex" 141 | head -10
grep -n 'C=\\sqrt{Q/2}' "$OUT/x_1805.11929/paper1.tex"
echo "== Deser (author's equation markers)"
grep -n "%[0-9]" "$OUT/x_gr-qc_0411023/main.tex" | head -14
echo "== BJK (theorem labels in section 3)"
grep -n "label{e:i1}\|label{l:noessential}\|label{e:h3}\|label{e:h4}\|label{e:kindex}\|label{e:h9}\|label{e:h8}\|label{thm:index}\|newtheorem{theorem}" "$OUT/x_1207.3764/QuadraticPencil13.tex"
echo "== Lin-Zeng v4 (section 2 starts at source line 777; subtract the 4 equations of section 1)"
python3 -I "$HERE/eqnum.py" "$OUT/x_1703.04016v4/main.tex" 1265 | awk '$1>=777'
grep -n "label{R:assumptions}\|label{R:H3}\|label{theorem-counting}\|label{T:decomposition}\|label{theorem-dichotomy}" "$OUT/x_1703.04016v4/main.tex"
echo "== Nugaev-Shkerin (revtex, global numbering)"
python3 -I "$HERE/eqnum.py" "$OUT/x_1905.05146/Review.tex" | grep -E "GenLagr|GenAnsatz|stab_Q"
grep -n "scaling argument by Derrick\|sufficient stability condition\|inapplicable" "$OUT/x_1905.05146/Review.tex" | cut -c1-120
echo "== Flanagan-Hughes / Wilczek"
grep -n "two polarization components" "$OUT/x_gr-qc_0501041/njp.tex"
grep -n "excitations$\|primary reality" "$OUT/x_hep-th_9803075/98-20rev.tex"
