"""Information-only column check of B6c configs.csv (post-freeze addition A1-b; review finding F5).

  python3 -I sim/lab/repro_g6_t1220-930aba/configs_check.py <regenerated configs.csv>

Compares the committed data/lab/b6c/configs.csv with a configs.csv that analyze.py wrote in a scratch
copy (run.py ft) and lists, per column, how many rows differ. It writes
data/lab/repro_g6_t1220-930aba/cmp_FT_configs.txt. It assigns no verdict. configs.csv is not in the
pre-registered binding set (PREREG P3). The B6C-12 register Source cites its grid, Lrho and Lz columns,
so this check is reported for information only.
"""
import csv
import hashlib
import sys
from pathlib import Path

ROOT = Path.cwd()
REF = ROOT / "data/lab/b6c/configs.csv"
OUT = ROOT / "data/lab/repro_g6_t1220-930aba/cmp_FT_configs.txt"
CITED = ("grid", "Lrho", "Lz")


def main():
    obs = Path(sys.argv[1])
    ref_rows = list(csv.reader(open(REF, newline="")))
    obs_rows = list(csv.reader(open(obs, newline="")))
    hdr = ref_rows[0]
    out = [f"info-only (no verdict): committed {REF.relative_to(ROOT)} vs regenerated configs.csv",
           f"regenerated sha256 {hashlib.sha256(obs.read_bytes()).hexdigest()}",
           f"header identical: {hdr == obs_rows[0]}",
           f"line count committed {len(ref_rows)} regenerated {len(obs_rows)}"]
    diff = {c: 0 for c in hdr}
    for a, b in zip(ref_rows[1:], obs_rows[1:]):
        for c, x, y in zip(hdr, a, b):
            diff[c] += x != y
    nz = {c: n for c, n in diff.items() if n}
    out.append(f"columns with differing rows: {nz if nz else 'none'}")
    out.append("cited columns (B6C-12 Source) " + ", ".join(f"{c}: {diff[c]} differing rows" for c in CITED))
    out.append("only wall_s differs: " + str(set(nz) <= {"wall_s"} and len(ref_rows) == len(obs_rows)
                                             and hdr == obs_rows[0]))
    OUT.write_text("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
