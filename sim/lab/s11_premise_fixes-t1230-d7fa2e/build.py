#!/usr/bin/env python3
"""Build verdicts.csv and proposals.csv from spec.json (authoring step, task t1230-d7fa2e, revision r2).
Usage: python3 -I build.py <repo_root> <out_dir>"""
import csv, hashlib, json, os, sys

root, out = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
spec = json.load(open(os.path.join(here, 'spec.json'), encoding='utf-8'))
TR = open(os.path.join(root, spec['tr']), encoding='utf-8').read().split('\n')
os.makedirs(out, exist_ok=True)
h = lambda s: hashlib.sha256(s.encode('utf-8')).hexdigest()

with open(os.path.join(out, 'verdicts.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f, lineterminator='\n')
    w.writerow(['unit_id', 'tr_line', 'verdict', 'blind_verdict', 'my_grade', 'audit_grade', 'register_lines',
                'primary_locators', 'governing_quote_line', 'governing_quote', 'primary_quotes',
                'omitted_qualifications', 'already_present'])
    for u in spec['units']:
        w.writerow([u['unit'], u['line'], u['verdict'], u['blind_verdict'], u['my_grade'], u['audit_grade'],
                    ';'.join(map(str, u['register_lines'])), ';'.join(u['primary']),
                    u['governing_quote']['line'], u['governing_quote']['text'], ' || '.join(u['primary_quotes']),
                    u['omitted'], u['already_present']])

with open(os.path.join(out, 'proposals.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f, lineterminator='\n')
    w.writerow(['unit_id', 'tr_line', 'old_sha256', 'old_text', 'new_text', 'qualifiers_json'])
    for u in spec['units']:
        if not u['insertions']:
            continue
        old = TR[u['line'] - 1]
        new = old
        quals = []
        for ins in u['insertions']:
            a = ins['after']
            if new.count(a) != 1:
                sys.exit(f"anchor not unique in {u['unit']}: {a!r}")
            i = new.index(a) + len(a)
            new = new[:i] + ins['block'] + new[i:]
            quals += ins['qualifiers']
        w.writerow([u['unit'], u['line'], h(old), old, new, json.dumps(quals, ensure_ascii=False, sort_keys=True)])
print('build: OK')
