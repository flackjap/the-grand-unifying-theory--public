#!/usr/bin/env python3
"""Pre-registered negative controls C01-C14 (task t1222-61f333, PREREG §9).

Each control copies the inputs to a scratch root under $LAB_SCRATCH (default data/lab/scratch),
applies one corruption, runs inventory.py on the copy and requires the named rule to fire at the
injected location (or the named structural error / hash failure to make the run exit non-zero),
while the same rule does not fire there on the uncorrupted baseline copy.
Writes data/lab/release_inventory-t1222-61f333/controls.log. Exit 0 iff all controls are detected.
"""
import csv
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True  # no __pycache__ in the committed directory
sys.path.insert(0, HERE)
import inventory as inv  # noqa: E402

REPO = os.getcwd()
SCR = os.path.join(os.environ.get('LAB_SCRATCH', os.path.join(REPO, 'data/lab/scratch')),
                   'release_inventory_controls')
LOG = os.path.join(REPO, 'data/lab/release_inventory-t1222-61f333/controls.log')
FILES = [p for _, p in inv.DOCS] + [inv.REG, inv.ODJ, inv.ODM, 'sim/lab/d3_article/README.md']
TR, ART, S1, S2, S9 = [p for _, p in inv.DOCS]


def fresh(name):
    root = os.path.join(SCR, name)
    if os.path.exists(root):
        shutil.rmtree(root)
    for p in FILES:
        os.makedirs(os.path.dirname(os.path.join(root, p)), exist_ok=True)
        shutil.copyfile(os.path.join(REPO, p), os.path.join(root, p))
    return root


def rd(root, p):
    with open(os.path.join(root, p), encoding='utf-8') as fh:
        return fh.read().split('\n')


def wr(root, p, lines):
    with open(os.path.join(root, p), 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(lines))


def run(root, script=None, extra=()):
    out = os.path.join(root, '_out')
    cmd = [sys.executable, '-I', script or os.path.join(HERE, 'inventory.py'), '--root', root,
           '--out', out] + list(extra)
    p = subprocess.run(cmd, capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr, out


def findings(out):
    with open(os.path.join(out, 'tag_mismatches.csv'), encoding='utf-8') as fh:
        return [(r['rule'], r['file'], int(r['line'])) for r in csv.DictReader(fh)]


def first(lines, pat, start=0):
    rx = re.compile(pat)
    for i in range(start, len(lines)):
        m = rx.search(lines[i])
        if m:
            return i, m
    raise RuntimeError('pattern not found: ' + pat)


def main():
    os.makedirs(SCR, exist_ok=True)
    base = fresh('baseline')
    rc, msg, bout = run(base)
    if rc != 0:
        print('baseline failed: ' + msg)
        return 2
    basef = set(findings(bout))
    reg = inv.parse_register('\n'.join(rd(base, inv.REG)))
    same = sorted((e for e, v in reg.items() if v[1] == 'REVIEWED-SAME-PROVIDER'), key=inv.sort_key)[0]
    unrev = sorted((e for e, v in reg.items() if v[1] == 'UNREVIEWED'), key=inv.sort_key)[0]
    results = []

    def tag_control(cid, desc, rule, path, mutate):
        root = fresh(cid)
        lines = rd(root, path)
        ln = mutate(lines)  # returns 1-based injected line
        wr(root, path, lines)
        rc, msg, out = run(root)
        got = rc == 0 and (rule, path, ln) in set(findings(out)) and (rule, path, ln) not in basef
        results.append((cid, desc, rule, '%s:%d' % (path, ln), 'DETECTED' if got else 'NOT DETECTED'))

    def c01(lines):
        i, m = first(lines, r'\[reg: [^;\]]+; [^;\]]+; REVIEWED-CROSS-PROVIDER\]')
        lines[i] = lines[i][:m.start()] + m.group(0).replace('REVIEWED-CROSS-PROVIDER', 'UNREVIEWED') + lines[i][m.end():]
        return i + 1

    def c02(lines):
        i, m = first(lines, r'\[reg: [^;\]]+; NUMERICAL_OBSERVATION; [^\]]+\]')
        lines[i] = lines[i][:m.start()] + m.group(0).replace('NUMERICAL_OBSERVATION', 'DERIVATION') + lines[i][m.end():]
        return i + 1

    def c03(lines):
        i, m = first(lines, r'\[reg: ([A-Z0-9]+-\d+); ')
        lines[i] = lines[i][:m.start(1)] + 'B6D-999' + lines[i][m.end(1):]
        return i + 1

    def c04(lines):
        i, m = first(lines, r'\[reg: ([A-Z0-9]+-\d+)\]')
        lines[i] = lines[i][:m.start()] + '[reg-unrev: %s] [UNREVIEWED – not eligible for release text]' % m.group(1) + lines[i][m.end():]
        return i + 1

    def headline_insert(eid):
        def f(lines):
            i, _ = first(lines, r'^<!-- HEADLINE-BEGIN -->$')
            j = i + 1
            while not lines[j].strip():
                j += 1
            lines[j] = lines[j] + ' Control sentence. [reg: %s]' % eid
            return j + 1
        return f

    def c10(lines):
        i, m = first(lines, r'\[unreg: [^\]]+\]')
        lines[i] = lines[i][:m.start()] + '[unreg: B6D-05]' + lines[i][m.end():]
        return i + 1

    def c11(lines):
        i, m = first(lines, r'\[reg: ([A-Z0-9]+-\d+)\]')
        lines[i] = lines[i] + ' Control sentence. [withdrawn: %s]' % m.group(1)
        return i + 1

    def c12(lines):
        i, m = first(lines, r'\[reg-unrev: [^\]]+\]\s*\[UNREVIEWED – not eligible for release text\]')
        lines[i] = lines[i][:m.start()] + re.sub(r'\s*\[UNREVIEWED – not eligible for release text\]', '', m.group(0)) + lines[i][m.end():]
        return i + 1

    def c13(lines):
        i, m = first(lines, r'\[fam: B1; all: UNREVIEWED\]')
        lines[i] = lines[i].replace(m.group(0), '[fam: B1; all: REVIEWED-SAME-PROVIDER]', 1)
        return i + 1

    def c14(lines):
        i, m = first(lines, r'\[reg: [^;\]]+; [^;\]]+; ([^\]]+)\]')
        new = 'REVIEWED-SAME-PROVIDER' if m.group(1) == 'UNREVIEWED' else 'UNREVIEWED'
        lines[i] = lines[i][:m.start(1)] + new + lines[i][m.end(1):]
        return i + 1

    tag_control('C01', 'stale Status in a TR report tag', 'T3-STATUS', TR, c01)
    tag_control('C02', 'stale Kind in a TR report tag', 'T2-KIND', TR, c02)
    tag_control('C03', 'nonexistent ID B6D-999 in a TR report tag', 'T1-NONEXISTENT', TR, c03)
    tag_control('C04', 'ART reg-unrev on a REVIEWED entry', 'A2-STATUS', ART, c04)
    tag_control('C05', 'ART reg on UNREVIEWED %s in a headline zone' % unrev, 'A1-HEADLINE', ART,
                headline_insert(unrev))
    tag_control('C06', 'ART reg on REVIEWED-SAME-PROVIDER %s in a headline zone' % same, 'A1-HEADLINE',
                ART, headline_insert(same))
    tag_control('C10', 'S1 [unreg:] naming registered B6D-05', 'T5-UNREG-REGISTERED', S1, c10)
    tag_control('C11', 'ART withdrawn on a non-RETRACTED entry', 'A3-STATUS', ART, c11)
    tag_control('C12', 'ART reg-unrev with marker removed', 'A2-MARKER', ART, c12)
    tag_control('C13', 'S9 fam all-status set wrong', 'S-FAM-ALL', S9, c13)
    tag_control('C14', 'stale Status in an S2 report tag', 'T3-STATUS', S2, c14)

    # C03 partition side-condition: B6D-999 must be NOT-IN-REGISTER in cited_ids.csv
    with open(os.path.join(SCR, 'C03', '_out', 'cited_ids.csv'), encoding='utf-8') as fh:
        part = {r['id']: r['partition'] for r in csv.DictReader(fh)}
    ok3 = part.get('B6D-999') == 'NOT-IN-REGISTER'
    results.append(('C03b', 'B6D-999 partition', 'NOT-IN-REGISTER', 'cited_ids.csv',
                    'DETECTED' if ok3 else 'NOT DETECTED'))

    # C07: off-by-one range expansion in a scratch copy of inventory.py
    root = fresh('C07')
    src = open(os.path.join(HERE, 'inventory.py'), encoding='utf-8').read()
    mutated = src.replace('range(lo, hi + 1)', 'range(lo, hi)')
    script = os.path.join(root, 'inventory_mutated.py')
    with open(script, 'w', encoding='utf-8') as fh:
        fh.write(mutated)
    rc, msg, _ = run(root, script=script)
    got = mutated != src and rc == 3 and msg.startswith('O-RANGE')
    results.append(('C07', 'exclusive upper bound in range expansion', 'O-RANGE', 'inventory.py copy',
                    'DETECTED' if got else 'NOT DETECTED'))

    # C08: duplicated register row
    root = fresh('C08')
    lines = rd(root, inv.REG)
    i, _ = first(lines, r'^\| ID \| Claim \|')
    lines.insert(i + 3, lines[i + 2])
    wr(root, inv.REG, lines)
    rc, msg, _ = run(root)
    got = rc == 3 and msg.startswith('R-DUP')
    results.append(('C08', 'duplicated register row', 'R-DUP', '%s:%d' % (inv.REG, i + 4),
                    'DETECTED' if got else 'NOT DETECTED'))

    # C09: changed input after start hashes
    root = fresh('C09')
    hf = os.path.join(root, '_out', 'inputs_sha256.txt')
    run(root, extra=['--hash', 'start'])
    lines = rd(root, ART)
    lines[-1] = lines[-1] + ' '
    wr(root, ART, lines)
    rc, msg, _ = run(root, extra=['--verify-hashes', hf])
    got = rc == 1 and ('H-CHANGED: ' + ART) in msg
    results.append(('C09', 'one byte appended to the article copy', 'H-CHANGED', ART,
                    'DETECTED' if got else 'NOT DETECTED'))

    results.sort()
    n_ok = sum(1 for r in results if r[4] == 'DETECTED')
    out = ['control | corruption | rule | location | outcome']
    out += [' | '.join(r) for r in results]
    out.append('baseline findings on uncorrupted copy: %d' % len(basef))
    out.append('CONTROLS: %d/%d detected' % (n_ok, len(results)))
    with open(LOG, 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(out) + '\n')
    print('\n'.join(out))
    return 0 if n_ok == len(results) else 1


if __name__ == '__main__':
    sys.exit(main())
