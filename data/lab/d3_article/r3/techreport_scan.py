#!/usr/bin/env python3
"""D3 r3: read-only scan of publication/2026-12/TECHNICAL_REPORT.md for the five primary-source
mismatch patterns of the article audit (S069, S096, S098, S112, S139). Never writes the report.

  python3 -I -B data/lab/d3_article/r3/make_dispositions.py   # first: dispositions.csv (known examples)
  python3 -I -B data/lab/d3_article/r3/techreport_scan.py     # writes data/lab/d3_article/r3/techreport_scan.txt

DEFECT detectors (r1, review finding R5) are applied per sentence-like fragment of each line (split after
. ! ? followed by whitespace). A fragment is a DEFECT candidate if it matches the include regex and does not
match the exclude regex. A discrimination control runs each detector on the known defective (before) and
corrected (after) article sentence of the same finding, taken from dispositions.csv; it must match the
before sentence and must not match the after sentence. The script exits 1 if any control fails.
Detectors are lexical: they find candidates, they do not establish semantic fidelity. CONTEXT regexes list
nearby statements of the same fact, line by line, so a reader can check that the absence of a DEFECT hit is
not a search artefact. Every hit (DEFECT or CONTEXT) is adjudicated by hand in the RULING lines
(follow-up list only; nothing is edited).
"""
import csv
import hashlib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
TR = os.path.join(ROOT, 'publication', '2026-12', 'TECHNICAL_REPORT.md')
DISP = os.path.join(HERE, 'dispositions.csv')
OUT = os.path.join(HERE, 'techreport_scan.txt')

# (finding, description, (include, exclude-or-None), context, ruling)
PATTERNS = [
    ('S069', 'lowest B2 frequency stated without the lowp-sample scope (subnormal sweep reaches lower omega)',
     (r'lowest (frequency|omega|\$\\tilde\\omega\$) sampled|lowest sampled', None),
     r'2\.51%|lowest (archived )?row',
     'No DEFECT candidate. The 2.51% statements say "lowest archived row" / "lowest row", the register wording of B2-15, '
     'scoped there to the 31 valid lowp rows. Follow-up only: "archived" is register wording; the subnormal control '
     '(B2_MFLS_BRANCH_CRITERIA.md:239) reaches lower omega in a separate file, so a later edit may say "lowest lowp row".'),
    ('S096', 'L_z = 80 described as a full axial length (it is the half-length; z in [-80, 80])',
     (r'(?<![-\w])length of 80|axial length (of )?80|box length 80', None),
     r'L_z ?= ?80|L_z\$ ?= ?80|\$L_z=80\$',
     'No DEFECT candidate. The report writes the register symbol $L_z=80$ and never calls it a length. Follow-up only: the '
     'symbol is not glossed as a half-length anywhere.'),
    ('S098', 'capped-solver B6C-12 failures joined to the converged two-centre absence (B6D-24) without the solver change',
     (r'(L_\\rho ?= ?52|smaller box)[^.]*(two-centre|exterior condition)|(two-centre|exterior condition)[^.]*(L_\\rho ?= ?52|smaller box)',
      r'converged|stage-2a'),
     r'condition-independent',
     'No DEFECT candidate. Every "condition-independent" statement attaches to B6D-05/B6D-06 (stage-2a converged failures) '
     'or to "the stage-2a failures", i.e. the converged solver, consistent with B6D-24.'),
    ('S112', 'force-to-Newton bound said to hold under both conditions without the origin-centred evidence (B6D-04)',
     (r'(force-to-Newton|F_\{\\rm corr\}/F_N)[^.]*(both (tested )?conditions|both exterior conditions)',
      r'B6D-04|origin-centred'),
     r'both (tested )?conditions|either condition',
     'No DEFECT candidate. "Both conditions" / "either condition" hits concern the X3 joint limit (UNDECIDED, B6D-30/31), '
     'X1/X2 non-extrapolability (B6D-36), condition dependence (B6D-24/32), or the B6D-18 span data, each with its own '
     'entry; none states the force-to-Newton bound under both conditions.'),
    ('S139', 'B4K-12 coverage misstated as "15 of the 15 tested" (16 tested: 15 INDEX-ZERO-PROVEN, 1 UNCERTIFIED)',
     (r'15 of the 15 tested|15 tested settings|of the 15 tested', None),
     r'0 untested|16 B4s|of the 16',
     'No DEFECT candidate. The coverage statements give 16 settings, 15 INDEX-ZERO-PROVEN, 1 UNCERTIFIED, 0 untested, with '
     'both tolerance readings (OD-005) side by side.'),
]

SPLIT = re.compile(r'(?<=[.!?])\s+')


def defect(det, text):
    inc, exc = det
    return [f for f in SPLIT.split(text) if re.search(inc, f) and not (exc and re.search(exc, f))]


def main():
    raw = open(TR, encoding='utf-8').read()
    lines = raw.split('\n')
    known = {r['finding']: r for r in csv.DictReader(open(DISP, encoding='utf-8', newline=''))}
    rep = ['# D3 r3 read-only scan of the technical report for the five audit primary-mismatch patterns',
           '# command: python3 -I -B data/lab/d3_article/r3/techreport_scan.py',
           '# DEFECT detectors are lexical candidate finders, controlled against the known before/after article',
           '# sentences of dispositions.csv; every hit is adjudicated by hand in RULING. Nothing is edited.',
           'technical report sha256 %s (read only; not edited)' % hashlib.sha256(raw.encode('utf-8')).hexdigest(), '']
    allok = True
    for fid, what, det, context, ruling in PATTERNS:
        rep.append('== %s: %s' % (fid, what))
        b = bool(defect(det, known[fid]['before_sentence']))
        a = bool(defect(det, known[fid]['after_sentence']))
        ok = b and not a
        allok = allok and ok
        rep.append('  DISCRIMINATION CONTROL (dispositions.csv %s): before-sentence matched=%s, after-sentence matched=%s -> %s'
                   % (fid, b, a, 'OK' if ok else 'FAIL'))
        dh = [(i + 1, f) for i, l in enumerate(lines) for f in defect(det, l)]
        rep.append('  DEFECT include %r exclude %r: %d fragment(s)' % (det[0], det[1], len(dh)))
        for n, f in dh:
            m = re.search(det[0], f)
            s = max(0, m.start() - 90)
            rep.append('    TECHNICAL_REPORT.md:%d: ...%s...' % (n, f[s:m.end() + 90]))
        ch = [(i + 1, l) for i, l in enumerate(lines) if re.search(context, l)]
        rep.append('  CONTEXT regex %r: %d line(s)' % (context, len(ch)))
        for n, l in ch:
            m = re.search(context, l)
            s = max(0, m.start() - 90)
            rep.append('    TECHNICAL_REPORT.md:%d: ...%s...' % (n, l[s:m.end() + 90]))
        rep.append('  RULING: ' + ruling)
        rep.append('')
    rep.append('discrimination controls: %s' % ('all 5 OK' if allok else 'FAILED'))
    text = '\n'.join(rep) + '\n'
    open(OUT, 'w', encoding='utf-8', newline='\n').write(text)
    print(text)
    return 0 if allok else 1


if __name__ == '__main__':
    sys.exit(main())
