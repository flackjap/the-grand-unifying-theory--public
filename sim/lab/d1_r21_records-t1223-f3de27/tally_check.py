#!/usr/bin/env python3
"""D1 r21 (task t1223-f3de27): independent second tally of records.csv (PREREG.md S2).

Shares no code with classify_records.py. It re-reads the raw record JSON files, scans the mapping files as text
for task IDs (rather than through their artifact structure) and checks records.csv and review_mapping_r12.json
against them. Exit 0 iff every check agrees.
Usage (repository root): python3 -I sim/lab/d1_r21_records-t1223-f3de27/tally_check.py
"""
import csv, json, os, re, sys
from collections import Counter

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
D = os.path.join(ROOT, 'data/lab/d1_r21_records-t1223-f3de27')
problems = []


def chk(cond, msg):
    if not cond:
        problems.append(msg)


fails = open(os.path.join(D, 'unaccounted_tasks_before.txt')).read().split()
rows = list(csv.DictReader(open(os.path.join(D, 'records.csv'), encoding='utf-8')))
r12 = json.load(open(os.path.join(ROOT, 'sim/lab/d1_register/review_mapping_r12.json'), encoding='utf-8'))
chk(len(fails) == 32 and len(set(fails)) == 32, 'unaccounted list is not 32 distinct tasks')
chk([r['task_id'] for r in rows] == fails, 'records.csv task order/set differs from the checker list')
chk(set(r12['other_records']) == set(fails), 'r12 other_records keys differ from the checker list')
chk(r12['artifacts'] == {} and r12['entries'] == {}, 'r12 adds artifacts or entries')
r2 = json.load(open(os.path.join(ROOT, 'sim/lab/d1_register/review_mapping_r2.json'), encoding='utf-8'))
chk(r12['status_rule_sha256'] == r2['status_rule_sha256'], 'r12 status-rule hash differs from r2')

# task IDs that own an artifact in any earlier mapping, found by text scan of '"task_id": "..."'
owner_ids = set()
mdir = os.path.join(ROOT, 'sim/lab/d1_register')
for fn in os.listdir(mdir):
    if re.fullmatch(r'review_mapping_r\d+\.json', fn) and fn != 'review_mapping_r12.json':
        owner_ids |= set(re.findall(r'"task_id":\s*"([^"]+)"', open(os.path.join(mdir, fn), encoding='utf-8').read()))
od_text = open(os.path.join(ROOT, 'docs/research/OWNER_DECISIONS.md'), encoding='utf-8').read()
open_part = od_text.split('## Resolved')[0]
nfiles = 0
for r in rows:
    t = r['task_id']
    rdir = os.path.join(ROOT, 'docs/research/review-records', t)
    names = sorted(f for f in os.listdir(rdir) if f.endswith('.json'))
    nfiles += len(names)
    chk(r['record_files'].split(';') == names, '%s: record_files differ' % t)
    raw = [json.load(open(os.path.join(rdir, f), encoding='utf-8')) for f in names]
    chk(r['verdicts'].split(';') == [x['verdict'] for x in raw], '%s: verdicts differ' % t)
    chk(r['revisions'].split(';') == ['r%d' % x['revision'] for x in raw], '%s: revisions differ' % t)
    chk(set(r['independence'].split(';')) == {x['independence'] for x in raw}, '%s: independence differs' % t)
    chk(r['integrated'].split(';') == [str(x['integrated_revision']).lower() for x in raw], '%s: integrated differs' % t)
    has_acc = any(x['verdict'] == 'accept' and x['integrated_revision'] is True for x in raw)
    owner = t in owner_ids
    cat = r['category']
    if not has_acc:
        chk(cat == 'NOT-ACCEPTING', '%s: no integrated accept but category %s' % (t, cat))
    elif owner:
        chk(cat == 'PROMOTION-CANDIDATE', '%s: artifact owner but category %s' % (t, cat))
    else:
        chk(cat in ('OD-BLOCKED', 'DRAFT-OR-AUDIT-REVIEW-NO-ENTRY'), '%s: category %s' % (t, cat))
    if cat == 'OD-BLOCKED':
        od = r['decision_id']
        chk(bool(re.fullmatch(r'OD-\d{3}', od)) and ('### %s:' % od) in open_part, '%s: %s not an open decision' % (t, od))
        blocks = [l for l in open_part.split('### %s:' % od)[1].split('\n### ')[0].split('\n') if l.startswith('- **Blocks:**')]
        first, last = r['affected_entry_ids'].split(';')[0], r['affected_entry_ids'].split(';')[-1]
        chk(blocks and first in blocks[0] and last in blocks[0], '%s: entries not named in %s Blocks' % (t, od))
    else:
        chk(r['decision_id'] == '' and r['affected_entry_ids'] == '', '%s: stray decision/entries' % t)
    txt = r12['other_records'][t]
    chk(('Category %s.' % cat) in txt and txt.endswith('r21 applies no promotion.'), '%s: r12 text' % t)
    chk('promot' not in txt.replace('applies no promotion', ''), '%s: r12 text mentions promotion' % t)

tally = Counter(r['category'] for r in rows)
print('tasks: %d; record files: %d; independence values: %s' % (len(rows), nfiles,
      dict(Counter(i for r in rows for i in r['independence'].split(';')))))
print('category tally: ' + ', '.join('%s=%d' % kv for kv in sorted(tally.items())))
print('artifact-owning task IDs among the 32: %d' % len(owner_ids & set(fails)))
for p in problems:
    print('PROBLEM: ' + p)
print('TALLY: %s (%d problems)' % ('AGREE' if not problems else 'DISAGREE', len(problems)))
sys.exit(1 if problems else 0)
