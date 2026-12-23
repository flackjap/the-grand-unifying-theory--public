#!/usr/bin/env python3
"""D1 r21 (task t1223-f3de27): classify the 32 unaccounted review-record tasks (PREREG.md P1).

Reads every record JSON of each task, copies verdict/revision/independence/integrated fields verbatim, applies
the P1 tests in order (NOT-ACCEPTING, PROMOTION-CANDIDATE, OD-BLOCKED, DRAFT-OR-AUDIT-REVIEW-NO-ENTRY) and writes
records.csv. With --write-mapping it also writes sim/lab/d1_register/review_mapping_r12.json (other_records only).

Usage (repository root):
  python3 -I sim/lab/d1_r21_records-t1223-f3de27/classify_records.py FAILS.txt [--write-mapping]
FAILS.txt: task IDs printed by the unchanged checker ("review records of task X are not accounted for").
"""
import csv, glob, json, os, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
REC = os.path.join(ROOT, 'docs/research/review-records')
REG = os.path.join(ROOT, 'sim/lab/d1_register')
OUT = os.path.join(ROOT, 'data/lab/d1_r21_records-t1223-f3de27/records.csv')

# Reviewed artifact per task. From task_title where present; otherwise from committed text naming the task ID
# (locator given). 'inferred' means no committed text names the artifact; the category does not depend on it.
ARTIFACT = {
    't1217-68c357': 'D1 r10 revision r4 continuation: register/draft revision and article corrections '
                    '[docs/lab/D1_R10_REPORT.md section 12 heading]',
    't1217-9d71bd': 'D3 r3 article corrections (popular-article draft text) '
                    '[data/lab/d3_article/r3/hashes_before_after.txt: "review t1217-9d71bd R1/R2"]',
    't1217-a9bb50': 'D1 r11 + D2 r17: register notes and draft wording (title)',
    't1217-ccc35d': 'B6d stages 2c/2d independent cross-provider verification report (title; '
                    'research/track-b/B6d-two-body-solver-control/xverify-stage2cd-t1217-ccc35d/VERIFICATION.md)',
    't1217-d9fe6b': 'cross-provider faithfulness audit of the popular-article draft (title)',
    't1218-51f576': 'cross-provider audit of technical-report Section 4 force part and 7.2-7.3 (title)',
    't1218-7f2cc7': 'inferred: D2 r19 + D1 r13 continuation of t1218-82f25d (draft corrections); finding counts 4/4/1 '
                    'match docs/lab/D2_R19_REPORT.md revisions 2-4 (R19-R2-01..04, R19-R3-01..04); not confirmed '
                    'by committed text naming t1218-7f2cc7',
    't1218-812684': 'cross-provider audit of technical-report Section 3 B1/B2/B4s part and 7.8 (title)',
    't1218-b8f3c4': 'D2 r18 + D1 r12 draft/register corrections (title)',
    't1218-b9a6ae': 'cross-provider audit of technical-report Section 3 B4k part (title)',
    't1218-fb2b1d': 'D2 Section 9 standalone draft (title)',
    't1219-0062fc': 'cross-provider audit of technical-report Section 4 C1a part and 7.5-7.7 (title)',
    't1219-5baaf4': 'cross-provider audit of technical-report Section 8 (title)',
    't1219-be84c7': 'D2 r20 + D1 r14 draft/register corrections (title)',
    't1219-d21a87': 'B4k steps 3a/3b pre-registered re-execution record (title)',
    't1219-df340f': 'B6d stage 2d pre-registered re-execution record (title)',
    't1219-f846d7': 'inferred: D2 r21 + D1 r15 Section 8 correction (date 2026-12-19 and PR order after '
                    't1219-5baaf4); not confirmed by committed text naming t1219-f846d7',
    't1220-930aba': 'G6 re-execution record (B1 TEST 2 controls, B6c ladders) and inventory (title)',
    't1220-dcffc0': 'B6d stage 2c pre-registered re-execution record (title)',
    't1220-ecdb9d': 'B4s re-execution packaging revision (re-execution record) '
                    '[docs/lab/D2_R22_REPORT.md: "the B4s packaging revision t1220-ecdb9d"]',
    't1221-0513dd': 'blind cross-provider text audit of technical-report 7.1 and 7.9-7.12 (title)',
    't1221-0eef92': 'G3 B4k step-3c re-execution record [docs/lab/D2_R24_REPORT.md: "re-execution records '
                    't1221-0eef92 (G3)"; research/track-b/B4k-krein-index/reexec-step3c-t1221-0eef92/]',
    't1221-9aff06': 'inferred: D2 r22 + D1 r16 10.4 correction (2026-12-21; r0 has 8 findings, matching '
                    'docs/lab/D2_R22_REPORT.md "findings F1-F8"); not confirmed by committed text naming t1221-9aff06',
    't1221-9da2ce': 'cross-provider re-scoring audit of four same-provider reproduction verdicts (title)',
    't1221-ce8775': 'B6d stage 1/2a re-execution record, final fix (title)',
    't1221-e7d6e0': 'inferred: D2 r23 correction of 7.9-7.12 (same-provider review, 2026-12-21; docs/lab/'
                    'D2_R23_REPORT.md: "at most a same-provider (fresh Claude) review"); not confirmed by committed '
                    'text naming t1221-e7d6e0',
    't1222-5d975e': 'G3 bracket #B re-execution record (title)',
    't1222-61f333': 'release-readiness inventory (title)',
    't1222-755f26': 'E2 Section-6 cross-provider audit: re-derivation and re-execution of E2S-01..E2S-08 (title)',
    't1222-c2141f': 'D2 r24 / D1 r17 revision 4: verification and report [docs/lab/D1_R17_REPORT.md line 2]',
    't1222-d40302': 'D2 Section 1 standalone draft and N3 overreach audit (research/track-d/D2-section1-t1222-d40302/)',
    't1222-d60bf4': 'D2 Section 2 draft and model-assumptions consistency audit (title)',
}
# P1 test 3: records that could bear on entries named in an open decision's "Blocks" line.
OD_BLOCKED = {
    't1217-ccc35d': ('OD-010', 'B6D-29;B6D-30;B6D-31;B6D-32;B6D-33;B6D-34;B6D-35;B6D-36;B6D-37'),
}
# Links to open decisions that name the task but no register entry (not OD-BLOCKED; P1 last paragraph).
NOTES = {
    't1217-ccc35d': 'OD-010 Blocks: "Promotion of B6D-29...B6D-37 on the existing cross-provider accept"; its '
                    'per-claim verdicts also cover B6D-21...B6D-28, which OD-010 does not name; it is not the '
                    'producing task, so rule (a) does not count it',
    't1218-b9a6ae': 'OD-012 names this audit (review-package question); names no register entry',
    't1220-dcffc0': 'OD-013 names this re-execution (G7 review-package wording); names no register entry',
    't1221-ce8775': 'OD-007 names B6D-04...B6D-12 but asks about the review text of t1210-ec4131 or a fresh '
                    'review; a re-execution record is neither; OD-015 (named in the task) is absent from this '
                    'snapshot of docs/research/OWNER_DECISIONS.md',
    't1222-755f26': 'covers E2S-01...E2S-08 per claim; no open decision names E2S entries; whether such an audit '
                    'could count is an OD-010-type rule question (OPEN_QUESTION, not acted on)',
    't1219-d21a87': 're-execution record; B4K-09...B4K-12 artifact record is pending:B4k-step3b (r3 mapping), '
                    'not this task',
}


def mapped_artifacts():
    out = {}
    for f in sorted(glob.glob(os.path.join(REG, 'review_mapping_r*.json'))):
        if f.endswith('_r12.json'):
            continue
        m = json.load(open(f, encoding='utf-8'))
        for fam, a in m.get('artifacts', {}).items():
            out.setdefault(a['task_id'], []).append((os.path.basename(f), fam, a))
    return out


def classify(task, recs, arts):
    acc = [r for r in recs if r['verdict'] == 'accept' and r['integrated_revision'] is True]
    if not acc:
        return 'NOT-ACCEPTING', '', ''
    if task in arts:
        ids, ok = [], False
        for _, fam, a in arts[task]:
            lab = a.get('revision_label')
            val = lab.get('value') if isinstance(lab, dict) else None
            if val is None or any(r['revision'] == val for r in acc):
                ok = True
                ids += a.get('ids', [fam])
        if ok:
            return 'PROMOTION-CANDIDATE', ';'.join(ids), ''
    if task in OD_BLOCKED:
        od, ids = OD_BLOCKED[task]
        return 'OD-BLOCKED', ids, od
    return 'DRAFT-OR-AUDIT-REVIEW-NO-ENTRY', '', ''


def main():
    fails = open(sys.argv[1]).read().split()
    arts = mapped_artifacts()
    rows = []
    for t in fails:
        files = sorted(glob.glob(os.path.join(REC, t, '*.json')))
        recs = [json.load(open(f, encoding='utf-8')) for f in files]
        assert recs and all(r['task_id'] == t for r in recs), t
        cat, ids, od = classify(t, recs, arts)
        rows.append({
            'task_id': t,
            'record_files': ';'.join(os.path.basename(f) for f in files),
            'verdicts': ';'.join(r['verdict'] for r in recs),
            'revisions': ';'.join('r%d' % r['revision'] for r in recs),
            'independence': ';'.join(sorted(set(r['independence'] for r in recs))),
            'integrated': ';'.join('true' if r['integrated_revision'] else 'false' for r in recs),
            'review_text': ';'.join('present' if r.get('review') is not None else 'withheld' for r in recs),
            'reviewed_artifact': ARTIFACT[t],
            'category': cat,
            'affected_entry_ids': ids,
            'decision_id': od,
            'notes': NOTES.get(t, ''),
        })
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]), lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    print('records.csv: %d tasks, %d record files' % (len(rows), sum(len(r['record_files'].split(';')) for r in rows)))
    if '--write-mapping' in sys.argv:
        r2 = json.load(open(os.path.join(REG, 'review_mapping_r2.json'), encoding='utf-8'))
        other = {}
        for r in rows:
            vs = ', '.join('%s %s' % (rv, v) for rv, v in zip(r['revisions'].split(';'), r['verdicts'].split(';')))
            txt = '%s: %s, %s, integrated flags %s. Category %s.' % (r['reviewed_artifact'].split(' [')[0], vs,
                                                                  r['independence'], r['integrated'], r['category'])
            if r['decision_id']:
                txt += ' Bears on %s only through open decision %s (not acted on).' % (
                    r['affected_entry_ids'].replace(';', ', '), r['decision_id'])
            txt += ' r21 applies no promotion.'
            other[r['task_id']] = txt
        m = {'_doc': 'D1 r21 review mapping (task t1223-f3de27). Loaded after review_mapping_r10.json; strictly '
                     'additive, following the r10 precedent: it may not redefine any earlier artifact, record or '
                     'entry, and it adds no artifact and no entry mapping, so no status can change through it. It '
                     'accounts for the 32 review-record tasks committed after r10. Classification: '
                     'data/lab/d1_r21_records-t1223-f3de27/records.csv (PREREG.md P1). r21 applies no promotion.',
             'status_rule_sha256': r2['status_rule_sha256'],
             'artifacts': {}, 'other_records': other, 'entries': {}}
        p = os.path.join(REG, 'review_mapping_r12.json')
        with open(p, 'w', encoding='utf-8') as fh:
            json.dump(m, fh, indent=1, ensure_ascii=False)
            fh.write('\n')
        print('review_mapping_r12.json: %d other_records' % len(other))
    cats = {}
    for r in rows:
        cats[r['category']] = cats.get(r['category'], 0) + 1
    print('categories: ' + ', '.join('%s=%d' % kv for kv in sorted(cats.items())))


if __name__ == '__main__':
    main()
