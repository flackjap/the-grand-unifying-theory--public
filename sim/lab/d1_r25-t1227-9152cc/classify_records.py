#!/usr/bin/env python3
"""D1 r25 (task t1227-9152cc): classify the 24 unaccounted review-record tasks (PREREG.md P1, the D1 r21 rules).

Reads every record JSON of each task and copies the verdict, revision, independence and integrated fields verbatim
(one value per record file, in file order). It applies the P1 tests in order (NOT-ACCEPTING, PROMOTION-CANDIDATE,
OD-BLOCKED, DRAFT-OR-AUDIT-REVIEW-NO-ENTRY) and writes one CSV row per record file. With --write-mapping it also
writes sim/lab/d1_register/review_mapping_r13.json (other_records only, one line per task).

Usage (repository root):
  python3 -I sim/lab/d1_r25-t1227-9152cc/classify_records.py data/lab/d1_r25-t1227-9152cc/unaccounted_tasks_before.txt [--write-mapping]
"""
import csv, glob, json, os, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
REC = os.path.join(ROOT, 'docs/research/review-records')
REG = os.path.join(ROOT, 'sim/lab/d1_register')
OUT = os.path.join(ROOT, 'data/lab/d1_r25-t1227-9152cc/records.csv')

# Reviewed artifact per task: from the record's task_title where present; otherwise from committed paths or
# reports that name the task ID (locator in brackets).
B6D = 'research/track-b/B6d-two-body-solver-control/'
ARTIFACT = {
    't1222-1f7457': 'D2 r25 + D1 r18: B4k step-3c bracket-#B re-execution record applied to technical-report/register '
                    'wording (title; research/track-d/D2-r25-g3-t1222-1f7457/)',
    't1223-66c8d0': 'D3 r4 popular-article correction, word-neutral, no register change '
                    '[docs/lab/D3_R4_REPORT.md line 3]',
    't1223-6f190a': 'D1 r20 + D2 r27 wording-only closure of finding B2-R3-02 on B2-19 '
                    '[docs/lab/D1_R20_REPORT.md line 1; research/track-d/D1-r20-b2r302-t1223-6f190a/]',
    't1223-96f0ef': 'cross-provider audit of technical-report Section 10 '
                    '[research/track-d/D2-s10-xverify-t1223-96f0ef/; docs/lab/D2_R26_REPORT.md]',
    't1223-e46c1c': 'blind cross-provider N3-overreach and superseding-note audit of the popular article (title)',
    't1223-e49518': 'D2 r26 correction of technical-report Section 10 '
                    '[research/track-d/D2-r26-s10fix-t1223-e49518/; docs/lab/D2_R26_REPORT.md]',
    't1223-f3de27': 'D1 r21 + D2 r28 record accounting (review_mapping_r12.json) and guard adjudication '
                    '[research/track-d/D1-r21-records-t1223-f3de27/; docs/lab/D1_R21_REPORT.md]',
    't1224-14e4f8': 'D2 r29 correction of technical-report Sections 1-2 '
                    '[research/track-d/D2-s1s2fix-t1224-14e4f8/; docs/lab/D2_R29_REPORT.md]',
    't1224-4a0c60': 'B6d algebraic-error closure stage 1: residual-based SOR algebraic-error bound (title; '
                    + B6D + 'alg-bound-t1224-4a0c60/)',
    't1224-7274e3': 'blind cross-provider faithfulness/N3/superseding-note audit of the technical-report foundation '
                    '(title)',
    't1224-887bd5': 'cross-provider audit of technical-report Sections 1-2 '
                    '[research/track-d/D2-s1s2-xverify-t1224-887bd5/; docs/lab/D2_R29_REPORT.md]',
    't1224-90a972': 'D2 r30 technical-report foundation correction with line_diff checker '
                    '[research/track-d/D2-r30-foundfix-t1224-90a972/; docs/lab/D2_R30_REPORT.md]',
    't1224-9232a3': 'blind cross-provider audit of technical-report Section 11 (title of r0; '
                    'research/track-d/D2-s11-xverify-t1224-9232a3/)',
    't1225-03ddfb': 'B6d algebraic-error closure stage 2: certified residual/adjoint bounds (title; '
                    + B6D + 'alg-bound-s2-t1225-03ddfb/)',
    't1225-35a8c1': 'B6d algebraic-error closure synthesis: coverage audit of draft-cited B6d threshold verdicts '
                    '(title of r0; ' + B6D + 'alg-bound-synthesis-t1225-35a8c1/)',
    't1225-91c627': 'B6d algebraic-error closure stage 3: S3 decision under a fixed reproduction rule (title; '
                    + B6D + 'alg-bound-s3-t1225-91c627/)',
    't1225-a6a97b': 'B6d algebraic-error closure stage 4b: decision of cell S1 (title; '
                    + B6D + 'alg-bound-s4b-t1225-a6a97b/)',
    't1225-e152b2': 'B6d algebraic-error closure stage 4a: preregistration and checkpoint/resume runner (title; '
                    + B6D + 'alg-bound-s4a-t1225-e152b2/)',
    't1226-0cb2e7': 'D1 r24: additive register notes (r11/B6D-28 line 1424; line 710) (title)',
    't1226-4862d7': 'B6d algebraic-error closure stage 5a: preregistration for three MODERATE cells (title of r1; '
                    + B6D + 'alg-bound-s5a-t1226-4862d7/)',
    't1226-994c1b': 'B6d algebraic-error closure stage 5b: certificate decision for the last MODERATE cell (title; '
                    + B6D + 'alg-bound-s5b-t1226-994c1b/)',
    't1226-c7633b': 'D2 r33-prep: restated held B6d algebraic-error report proposals (title)',
    't1226-cf809a': 'D2 r31 + D1 r22: correction-only application of the B6d algebraic-error synthesis wording '
                    'inventory (title of r1)',
    't1226-dac83d': 'D2 r32 B6d stage-5 report wording '
                    '[research/track-d/D2-r32-b6ds5-t1226-dac83d/; docs/lab/D2_R32_REPORT.md]',
}
OD_BLOCKED = {}   # P1 test 3: no record of the 24 bears on entries named in an open decision's Blocks line
B6D_NOTE = ('B6d algebraic-error-closure stage: verification computation on existing B6d solver outputs; '
            'no mapping file names it as an artifact; test 4 as a verification report (PREREG P1)')
NOTES = {
    't1224-4a0c60': B6D_NOTE, 't1225-03ddfb': B6D_NOTE, 't1225-35a8c1': B6D_NOTE, 't1225-91c627': B6D_NOTE,
    't1225-a6a97b': B6D_NOTE, 't1225-e152b2': B6D_NOTE, 't1226-4862d7': B6D_NOTE, 't1226-994c1b': B6D_NOTE,
    't1226-cf809a': 'OD-016 names this task (deferred technical-report lines); names no register entry',
    't1224-90a972': 'OD-016 names this task\'s line_diff.py checker; names no register entry',
}


def mapped_artifacts():
    out = {}
    for f in sorted(glob.glob(os.path.join(REG, 'review_mapping_r*.json'))):
        if f.endswith('_r13.json'):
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
    tasks = open(sys.argv[1]).read().split()
    arts = mapped_artifacts()
    rows, per_task = [], []
    for t in tasks:
        files = sorted(glob.glob(os.path.join(REC, t, '*.json')))
        recs = [json.load(open(f, encoding='utf-8')) for f in files]
        assert recs and all(r['task_id'] == t for r in recs), t
        cat, ids, od = classify(t, recs, arts)
        rv = ';'.join('r%d %s' % (r['revision'], r['verdict']) for r in recs)
        per_task.append((t, cat, ids, od, rv, ';'.join(sorted(set(r['independence'] for r in recs))),
                         ';'.join('true' if r['integrated_revision'] else 'false' for r in recs)))
        for f, r in zip(files, recs):
            rows.append({
                'task_id': t,
                'record_file': os.path.basename(f),
                'revision': 'r%d' % r['revision'],
                'verdict': r['verdict'],
                'task_revision_verdicts': rv,
                'provider_relation': r['independence'],
                'integrated_revision': 'true' if r['integrated_revision'] else 'false',
                'review_text': 'present' if r.get('review') is not None else 'withheld',
                'reviewed_artifact': ARTIFACT[t],
                'category': cat,
                'affected_entry_ids': ids,
                'decision_id': od,
                'reason': ('no integrated accept' if cat == 'NOT-ACCEPTING' else
                           'task owns mapped artifact %s; revision matches' % ids if cat == 'PROMOTION-CANDIDATE' else
                           'open decision %s Blocks line names %s' % (od, ids) if cat == 'OD-BLOCKED' else
                           'integrated accept exists; task owns no mapped artifact (r2-r12); no open decision Blocks '
                           'line names register entries through it'),
                'notes': NOTES.get(t, ''),
            })
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]), lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    print('records.csv: %d tasks, %d record files' % (len(per_task), len(rows)))
    if '--write-mapping' in sys.argv:
        r2 = json.load(open(os.path.join(REG, 'review_mapping_r2.json'), encoding='utf-8'))
        other = {}
        for t, cat, ids, od, rv, ind, integ in per_task:
            txt = '%s: %s, %s, integrated flags %s. Category %s.' % (ARTIFACT[t].split(' [')[0], rv.replace(';', ', '),
                                                                  ind, integ, cat)
            if od:
                txt += ' Bears on %s only through open decision %s (not acted on).' % (ids.replace(';', ', '), od)
            if cat == 'PROMOTION-CANDIDATE':
                txt += ' Listed for a later task (entries %s); not acted on.' % ids.replace(';', ', ')
            txt += ' r25 applies no promotion.'
            other[t] = txt
        m = {'_doc': 'D1 r25 review mapping (task t1227-9152cc). Loaded after review_mapping_r12.json; strictly '
                     'additive, following the r12 precedent: it may not redefine any earlier artifact, record or '
                     'entry, and it adds no artifact and no entry mapping, so no status can change through it. It '
                     'accounts for the 24 review-record tasks committed after r12. Classification: '
                     'data/lab/d1_r25-t1227-9152cc/records.csv (PREREG.md P1). r25 applies no promotion.',
             'status_rule_sha256': r2['status_rule_sha256'],
             'artifacts': {}, 'other_records': other, 'entries': {}}
        p = os.path.join(REG, 'review_mapping_r13.json')
        with open(p, 'w', encoding='utf-8') as fh:
            json.dump(m, fh, indent=1, ensure_ascii=False)
            fh.write('\n')
        print('review_mapping_r13.json: %d other_records' % len(other))
    cats = {}
    for x in per_task:
        cats[x[1]] = cats.get(x[1], 0) + 1
    print('categories (tasks): ' + ', '.join('%s=%d' % kv for kv in sorted(cats.items())))


if __name__ == '__main__':
    main()
