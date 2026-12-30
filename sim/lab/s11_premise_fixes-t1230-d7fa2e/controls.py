#!/usr/bin/env python3
"""Pre-registered negative controls (PREREG P7, 1-8; ADDENDUM_R1 A5, 9-15; ADDENDUM_R2 B3, 16-20) plus the
positive control. Controls C0-C13 mutate a copy of the committed inputs in a scratch directory and run check.py,
the independent tally.py and compare.py; a negative control is DETECTED iff check.py exits non-zero with the
named check FAIL, tally.py exits non-zero and compare.py exits non-zero (r2). Controls C14-C20 mutate the
checker or tally outputs or the verdict labels and are DETECTED iff compare.py exits non-zero.
Usage: python3 -I controls.py <repo_root> <data_dir> <scratch_dir> <out_log>"""
import csv, json, os, subprocess, sys

root, data, scr, logp = sys.argv[1:5]
here = os.path.dirname(os.path.abspath(__file__))
os.makedirs(scr, exist_ok=True)


def rd(p):
    with open(p, encoding='utf-8', newline='') as f:
        return list(csv.reader(f))


def wr(p, rows):
    with open(p, 'w', encoding='utf-8', newline='') as f:
        csv.writer(f, lineterminator='\n').writerows(rows)


V = rd(os.path.join(data, 'verdicts.csv'))
P = rd(os.path.join(data, 'proposals.csv'))
H = open(os.path.join(data, 'input_hashes_start_end.txt'), encoding='utf-8').read()


def run(name, v, p, h, expect):
    """r2: every checker control is also run through the independent tally and through compare.py.
    Negative: DETECTED iff the checker exits non-zero with the named check FAIL, the tally exits non-zero,
    and compare.py exits non-zero. Positive: all three exit 0."""
    vp, pp, hp, op, tp = (os.path.join(scr, f'{name}.{x}') for x in ('v.csv', 'p.csv', 'h.txt', 'out.csv', 't.csv'))
    for f in (op, tp):
        if os.path.exists(f):
            os.remove(f)
    wr(vp, v); wr(pp, p)
    open(hp, 'w', encoding='utf-8').write(h)
    rc = subprocess.run([sys.executable, '-I', os.path.join(here, 'check.py'), root, vp, pp, hp, op],
                        capture_output=True, text=True).returncode
    rt = subprocess.run([sys.executable, '-I', os.path.join(here, 'tally.py'), root, vp, pp, hp, tp],
                        capture_output=True, text=True).returncode
    if not os.path.exists(op) or not os.path.exists(tp):
        return f'{name}: expect={expect or "PASS"} checker_rc={rc} tally_rc={rt} missing-output -> NOT-DETECTED', False
    rcmp = subprocess.run([sys.executable, '-I', os.path.join(here, 'compare.py'), op, tp, vp],
                          capture_output=True, text=True).returncode
    fails = sorted({r[1].split(':')[0] + ':' + r[1].split(':')[1] if r[1].startswith('K7') else r[1].split(':')[0]
                    for r in rd(op)[1:] if r[2] == 'FAIL' and r[1] != 'OVERALL'})
    if expect is None:
        ok = rc == 0 and rt == 0 and rcmp == 0
    else:
        ok = rc != 0 and any(f.startswith(expect) for f in fails) and rt != 0 and rcmp != 0
    return (f'{name}: expect={expect or "PASS"} checker_rc={rc} failed_checks={",".join(fails) or "-"} '
            f'tally_rc={rt} compare_rc={rcmp} -> {"OK" if ok else "NOT-DETECTED"}'), ok


def cp(rows):
    return [list(r) for r in rows]


res = []
res.append(run('C0_positive', V, P, H, None))
p = cp(P); p[1][3] = p[1][3].replace('rigorous', 'rigorus', 1); p[1][4] = p[1][4].replace('rigorous', 'rigorus', 1)
res.append(run('C1_mutated_old_text', V, p, H, 'K1'))
p = cp(P); q = json.loads(p[1][5]); q[1]['text'] = q[1]['text'].replace('does not apply', 'does not hold'); p[1][4] = p[1][4].replace('does not apply in $L^2$ (B4K-23)', 'does not hold in $L^2$ (B4K-23)'); p[1][5] = json.dumps(q, ensure_ascii=False, sort_keys=True)
res.append(run('C2_qualifier_absent_from_source', V, p, H, 'K4'))
p = cp(P); p[1][4] = p[1][4].replace(', not unconditional', '', 1)
res.append(run('C3_deleted_rider', V, p, H, 'K2'))
p = cp(P); p[1][4] = p[1][4].replace('(B4K-23);', '(B4K-23); the continuum count is proven;', 1)
res.append(run('C4_added_positive_proposition', V, p, H, 'K3'))
p = cp(P); p[1][1], p[2][1] = p[2][1], p[1][1]
res.append(run('C5_swapped_unit_locator', V, p, H, 'K1'))
lines = H.split('\n'); i = next(k for k, l in enumerate(lines) if l.startswith('START'))
d = lines[i].split(' '); d[1] = ('0' if d[1][0] != '0' else '1') + d[1][1:]; lines[i] = ' '.join(d)
res.append(run('C6_changed_input_hash', V, P, '\n'.join(lines), 'K6'))
p = cp(P); q = json.loads(p[1][5]); q[0]['src_line'] = 719; p[1][5] = json.dumps(q, ensure_ascii=False, sort_keys=True)
res.append(run('C7_qualifier_from_untagged_entry', V, p, H, 'K5'))
v = cp(V); v[1][9] = v[1][9] + ' (invented)'
res.append(run('C8_governing_quote_not_on_line', v, P, H, 'K7:governing-quote'))
# --- r1 controls (ADDENDUM_R1 A5) ---
p = cp(P); q = json.loads(p[1][5]); q.append({'text': 'a proven continuum count', 'src_line': 1020, 'mode': 'verbatim', 'role': 'RESTRICTION', 'neg': []})
p[1][4] = p[1][4].replace('(B4K-23);', '(B4K-23); a proven continuum count;', 1); p[1][5] = json.dumps(q, ensure_ascii=False, sort_keys=True)
res.append(run('C9_negation_stripped_qualifier', V, p, H, 'K8'))
res.append(run('C10_empty_hash_manifest', V, P, '', 'K6'))
res.append(run('C11_pin_removed_from_manifest', V, P, '\n'.join(l for l in H.split('\n') if 'REPORT_STAGE2.md' not in l), 'K6'))
v = cp(V); v.append(list(v[1]))
res.append(run('C12_duplicate_verdict_row', v, P, H, 'K7:one-verdict'))
p = cp(P); blk = ' (the finite-dimensional, real-coefficient case)'
i3 = next(k for k, r in enumerate(p) if r[0] == 'N5-U031'); p[i3][4] = p[i3][4].replace(blk, '', 1).replace('. [reg:', blk + '. [reg:', 1)
res.append(run('C13_qualifier_wrong_position', V, p, H, 'K9'))


def run_cmp(name, check_rows, tally_rows, verd_rows):
    cq, tp, vp = (os.path.join(scr, name + x) for x in ('.c.csv', '.t.csv', '.v.csv'))
    wr(cq, check_rows); wr(tp, tally_rows); wr(vp, verd_rows)
    rc = subprocess.run([sys.executable, '-I', os.path.join(here, 'compare.py'), cq, tp, vp],
                        capture_output=True, text=True).returncode
    return f'{name}: expect=compare-nonzero compare_rc={rc} -> {"OK" if rc != 0 else "NOT-DETECTED"}', rc != 0


T = rd(os.path.join(data, 'tally.csv'))
C = rd(os.path.join(data, 'checks.csv'))
t = cp(T); i19 = next(k for k, r in enumerate(t) if r[0] == 'N5-U019'); t[i19][6] = 'FAIL'
res.append(run_cmp('C14_tally_check_disagreement', C, t, V))
v = cp(V); i8 = next(k for k, r in enumerate(v) if r[0] == 'N5-U048'); v[i8][2] = 'MISSING-PREMISE-CONFIRMED'
res.append(run_cmp('C15_verdict_label_disagreement', C, T, v))
# --- r2 controls (ADDENDUM_R2 B3): incomplete, duplicate or failing checker evidence makes compare exit nonzero
res.append(run_cmp('C16_all_K6_records_removed', [r for r in C if not r[1].startswith('K6')], T, V))
res.append(run_cmp('C17_one_K9_record_removed', [r for r in C if not (r[0] == 'N5-U031' and r[1] == 'K9:bound')], T, V))
res.append(run_cmp('C18_duplicate_checker_record', C + [list(C[5])], T, V))
c = cp(C); c[-1][2] = 'FAIL'
res.append(run_cmp('C19_checker_overall_fail', c, T, V))
c = cp(C); i9 = next(k for k, r in enumerate(c) if r[0] == 'N5-U031' and r[1] == 'K9:bound'); c[i9][2] = 'FAIL'; c[-1][2] = 'FAIL'
res.append(run_cmp('C20_checker_K9_fail_vs_tally_pass', c, T, V))
with open(logp, 'w', encoding='utf-8') as f:
    for line, _ in res:
        f.write(line + '\n')
    n = sum(ok for _, ok in res[1:])
    f.write(f'negative controls detected: {n}/{len(res) - 1}; positive control: {"PASS" if res[0][1] else "FAIL"}\n')
print(open(logp, encoding='utf-8').read().splitlines()[-1])
sys.exit(0 if all(ok for _, ok in res) else 1)
