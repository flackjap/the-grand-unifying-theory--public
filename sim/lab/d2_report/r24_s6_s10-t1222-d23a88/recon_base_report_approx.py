"""Approximate pre-r24 report base (scratch only). Exact only outside the r24-edited lines; G3 is a placeholder."""
import re, sys
R = open('publication/2026-12/TECHNICAL_REPORT.md').read().split('\n')
out = []
for l in R:
    if l.startswith('| B6d-S1/2a |') or l.startswith('| E2-R |') or l.startswith('| U10-20 |') or l.startswith('| U10-21 |') or l.startswith('| U10-22 |'):
        continue
    if l.startswith('> **D2 r22 with D1 r16'):
        l = l[:l.index(' **D2 r24 with D1 r17')]
    elif l.startswith('| G3 |'):
        l = '| G3 | **[OPEN_QUESTION]** B4k step 3c (exact brackets) | `sh sim/lab/b4k/run_step3c.sh` | no `RUNTIME` line | [unreg: U10-8] |'
    elif '[reg: E2S-01; NUMERICAL_OBSERVATION; UNREVIEWED]' in l and l.startswith('- **NUMERICAL_OBSERVATION** (commands:'):
        l = l.replace(' This token-presence check alone cannot detect a permutation of numbers within one test block (r24 qualification).', '')
        l = re.sub(r' Replay \(added in r24;.*?sigma annotations\.', '', l)
    elif l.startswith('| E2-2a '):
        l = re.sub(r'; and \$f_\{\\rm meas\}\$ \(added in r24[^|]*\|', ' |', l)
        l = re.sub(r'4\.0512; \$f_\{\\rm meas\}\$: [^|]*\|', '4.0512 |', l)
        l = re.sub(r'0\.8675\); \$f_\{\\rm meas\}\$ \(audit[^|]*\|', '0.8675) |', l)
        l = l.replace(' ($z$ = +0.31, −0.64, +0.03)', '')
    elif l.startswith('| E2-3 four test fields |'):
        l = re.sub(r'INCONSISTENT with zero \(\+3\.27\).*? \| \[reg', 'INCONSISTENT with zero (+3.27) | [reg', l)
        l = l.replace('paired boost-minus-rest', 'boost-minus-rest')
    elif '[reg: E2S-07; DERIVATION; UNREVIEWED]' in l:
        l = re.sub(r'At E2.s parameters the estimator.s mean is not .*?\[reg: E2S-07', lambda m: "At E2's parameters the estimator's mean is neither $\\Box\\phi$ nor boost invariant on the truncated diamond. [reg: E2S-07", l)
    elif '[reg: E2S-08; DERIVATION; UNREVIEWED]' in l:
        l = re.sub(r' Added in r24 \(further premises.*?it is not needed for the verdict\.', '', l)
    elif l.startswith('| G6 |'):
        l = re.sub(r'\. These inventory counts are kept as of record t1220-930aba.*?which postdate the inventory \|', ' |', l)
    elif l.startswith('- **[MODEL_ASSUMPTION]** Every re-execution statement in this table'):
        l = l.replace(' (and, in row E2-R only, of the historical finite E2 causal-set computations)', '').replace(', causal sets in general or', ' or')
        l = l.replace('OD-012, OD-013 and OD-014 remain open (scope widened to row E2-R and OD-014 named in r24)', 'OD-012 and OD-013 remain open')
    out.append(l)
open(sys.argv[1], 'w').write('\n'.join(out))
print('lines', len(R), '->', len(out))
