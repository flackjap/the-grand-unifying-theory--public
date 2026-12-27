#!/usr/bin/env python3
"""D1 r25 (task t1227-9152cc): independent second tally of records.csv and review_mapping_r13.json.

Shares no code with classify_records.py. It re-reads the raw record JSON files, scans the mapping files as text for
task IDs (not through their artifact structure), reads the open part of OWNER_DECISIONS.md, and checks records.csv
(one row per record file) and review_mapping_r13.json against them. Exit 0 iff every check agrees.
Usage (repository root): python3 -I sim/lab/d1_r25-t1227-9152cc/tally_check.py
"""
import csv, json, os, re, sys
from collections import Counter, OrderedDict

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
D = os.path.join(ROOT, 'data/lab/d1_r25-t1227-9152cc')
problems = []


def chk(cond, msg):
    if not cond:
        problems.append(msg)


tasks = open(os.path.join(D, 'unaccounted_tasks_before.txt')).read().split()
rows = list(csv.DictReader(open(os.path.join(D, 'records.csv'), encoding='utf-8')))
r13 = json.load(open(os.path.join(ROOT, 'sim/lab/d1_register/review_mapping_r13.json'), encoding='utf-8'))
r2 = json.load(open(os.path.join(ROOT, 'sim/lab/d1_register/review_mapping_r2.json'), encoding='utf-8'))
chk(len(tasks) == 24 and len(set(tasks)) == 24, 'unaccounted list is not 24 distinct tasks')
by_task = OrderedDict()
for r in rows:
    by_task.setdefault(r['task_id'], []).append(r)
chk(list(by_task) == tasks, 'records.csv task order/set differs from the checker list')
chk(set(r13['other_records']) == set(tasks), 'r13 other_records keys differ from the checker list')
chk(r13['artifacts'] == {} and r13['entries'] == {}, 'r13 adds artifacts or entries')
chk(r13['status_rule_sha256'] == r2['status_rule_sha256'], 'r13 status-rule hash differs from r2')

mdir = os.path.join(ROOT, 'sim/lab/d1_register')
owner_ids, earlier_other = set(), set()
for fn in os.listdir(mdir):
    if re.fullmatch(r'review_mapping_r\d+\.json', fn) and fn != 'review_mapping_r13.json':
        txt = open(os.path.join(mdir, fn), encoding='utf-8').read()
        owner_ids |= set(re.findall(r'"task_id":\s*"([^"]+)"', txt))
        earlier_other |= set(json.loads(txt).get('other_records', {}))
chk(not (set(tasks) & earlier_other), 'some task is already an other_record of an earlier mapping')
open_part = open(os.path.join(ROOT, 'docs/research/OWNER_DECISIONS.md'), encoding='utf-8').read().split('## Resolved')[0]
blocks_lines = [l for l in open_part.split('\n') if l.startswith('- **Blocks:**')]

nfiles = 0
for t, trs in by_task.items():
    rdir = os.path.join(ROOT, 'docs/research/review-records', t)
    names = sorted(f for f in os.listdir(rdir) if f.endswith('.json'))
    nfiles += len(names)
    chk([r['record_file'] for r in trs] == names, '%s: record files differ' % t)
    raw = [json.load(open(os.path.join(rdir, f), encoding='utf-8')) for f in names]
    for r, x in zip(trs, raw):
        chk(r['verdict'] == x['verdict'], '%s/%s: verdict' % (t, r['record_file']))
        chk(r['revision'] == 'r%d' % x['revision'], '%s/%s: revision' % (t, r['record_file']))
        chk(r['provider_relation'] == x['independence'], '%s/%s: independence' % (t, r['record_file']))
        chk(r['integrated_revision'] == str(x['integrated_revision']).lower(), '%s/%s: integrated' % (t, r['record_file']))
    cats = {r['category'] for r in trs}
    chk(len(cats) == 1, '%s: more than one category across its record rows' % t)
    cat = cats.pop()
    has_acc = any(x['verdict'] == 'accept' and x['integrated_revision'] is True for x in raw)
    if not has_acc:
        chk(cat == 'NOT-ACCEPTING', '%s: no integrated accept but %s' % (t, cat))
    elif t in owner_ids:
        chk(cat == 'PROMOTION-CANDIDATE', '%s: owns a mapped artifact but %s' % (t, cat))
    else:
        chk(cat in ('OD-BLOCKED', 'DRAFT-OR-AUDIT-REVIEW-NO-ENTRY'), '%s: %s' % (t, cat))
    if cat == 'DRAFT-OR-AUDIT-REVIEW-NO-ENTRY':
        chk(all(r['decision_id'] == '' and r['affected_entry_ids'] == '' for r in trs), '%s: stray decision' % t)
    txt = r13['other_records'][t]
    chk(('Category %s.' % cat) in txt and txt.endswith('r25 applies no promotion.'), '%s: r13 text' % t)
    chk('promot' not in txt.replace('applies no promotion', ''), '%s: r13 text mentions promotion' % t)

tally = Counter(trs[0]['category'] for trs in by_task.values())
print('tasks: %d; record files: %d (records.csv rows: %d)' % (len(by_task), nfiles, len(rows)))
print('provider relation over record files: %s' % dict(Counter(r['provider_relation'] for r in rows)))
print('category tally (tasks): ' + ', '.join('%s=%d' % kv for kv in sorted(tally.items())))
print('artifact-owning task IDs among the 24: %d; open-decision Blocks lines read: %d' %
      (len(owner_ids & set(tasks)), len(blocks_lines)))
for p in problems:
    print('PROBLEM: ' + p)
print('TALLY: %s (%d problems)' % ('AGREE' if not problems else 'DISAGREE', len(problems)))
sys.exit(1 if problems else 0)
