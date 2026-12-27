#!/usr/bin/env python3
"""C2 r3 (t1227-31ebee): citing-sentence inventory for Lin & Zeng (arXiv:1703.04016).

Run from the repository root:  python3 -I -B research/track-c/C2-reference-verification/r3-t1227-31ebee/inventory.py OUT.csv

Rule (sealed in PREREG.md):
  1. raw grep: lines of publication/2026-12/*.md matching 'Lin|Zeng|1703\\.04016' (case-sensitive);
  2. a raw hit is a citing line iff it matches r'\\bLin\\b|Zeng|1703\\.04016' (excludes 'Linear', 'Line', ...);
  3. a citing line is split into sentences at whitespace that follows '.', '!' or '?' and precedes an
     upper-case letter, '*', '[' or '`', except after the abbreviations eq. Eq. e.g. i.e. cf. vs. Thm. Prop.;
  4. a sentence is inventoried iff it matches the rule-2 pattern; its id is S<nn>, its hash is
     SHA-256 of the exact UTF-8 sentence text (no trailing newline).
"""
import csv, glob, hashlib, re, sys

RAW = re.compile(r'Lin|Zeng|1703\.04016')
CITE = re.compile(r'\bLin\b|Zeng|1703\.04016')
ABBR = ('eq.', 'Eq.', 'e.g.', 'i.e.', 'cf.', 'vs.', 'Thm.', 'Prop.')
SPLIT = re.compile(r'(?<=[.!?])\s+(?=[A-Z*\[`])')


def sentences(line):
    parts = SPLIT.split(line)
    out = []
    for p in parts:
        if out and out[-1].endswith(ABBR):
            out[-1] = out[-1] + ' ' + p
        else:
            out.append(p)
    return out


def main(outpath):
    rows, excluded = [], []
    n = 0
    for path in sorted(glob.glob('publication/2026-12/*.md')):
        with open(path, encoding='utf-8') as fh:
            for ln, line in enumerate(fh, 1):
                line = line.rstrip('\n')
                if not RAW.search(line):
                    continue
                if not CITE.search(line):
                    excluded.append((path, ln, RAW.search(line).group(0),
                                     line[max(0, RAW.search(line).start() - 15):RAW.search(line).end() + 15]))
                    continue
                for k, s in enumerate(sentences(line), 1):
                    if CITE.search(s):
                        n += 1
                        rows.append(('S%02d' % n, path, ln, k,
                                     hashlib.sha256(s.encode('utf-8')).hexdigest(), s))
    with open(outpath, 'w', encoding='utf-8', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['id', 'file', 'line', 'sentence_no_in_line', 'sha256', 'text'])
        w.writerows(rows)
    for e in excluded:
        print('EXCLUDED raw hit (no citing token): %s:%d %r in ...%s...' % e)
    print('inventoried sentences: %d (from %d citing lines)' % (len(rows), len(set((r[1], r[2]) for r in rows))))


if __name__ == '__main__':
    main(sys.argv[1])
