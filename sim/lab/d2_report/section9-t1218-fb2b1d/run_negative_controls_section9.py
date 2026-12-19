#!/usr/bin/env python3
"""Pre-registered negative controls NC01-NC16, plus r1 additions NC17-NC28 and r2 additions NC29-NC41, for check_section9.py (task t1218-fb2b1d;
PREREG.md section 6). Each control writes a mutated copy of the draft to a temporary
directory (under $TMPDIR) and requires the checker to exit non-zero.

  python3 -I sim/lab/d2_report/section9-t1218-fb2b1d/run_negative_controls_section9.py [--log PATH]
Exit 0 iff every control is rejected and the unmutated draft passes.
"""
import argparse, os, re, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
DRAFT = os.path.join(ROOT, 'research', 'track-d', 'D2-section9-t1218-fb2b1d', 'SECTION9_DRAFT.md')
CHECK = os.path.join(HERE, 'check_section9.py')


def sub1(pat, rep, flags=0):
    def f(s):
        n = re.subn(pat, rep, s, count=1, flags=flags)
        if n[1] != 1:
            raise RuntimeError('mutation pattern not found: %r' % pat)
        return n[0]
    return f


def flip_hex(field):
    """r2: value-agnostic hash mutation (changes the first hex digit after `field: ``)."""
    def f(s):
        m = re.search(re.escape(field) + r': `([0-9a-f])', s)
        if not m:
            raise RuntimeError('mutation pattern not found: %r' % field)
        c = '0' if m.group(1) != '0' else '1'
        return s[:m.start(1)] + c + s[m.end(1):]
    return f


def bump(pat):
    """r2: value-agnostic integer mutation of group 2 of pat (adds one)."""
    def f(s):
        m = re.search(pat, s)
        if not m:
            raise RuntimeError('mutation pattern not found: %r' % pat)
        return s[:m.start(2)] + str(int(m.group(2)) + 1) + s[m.end(2):]
    return f


def append_line(after_heading, line):
    def f(s):
        i = s.index(after_heading)
        j = s.index('\n', i)
        return s[:j + 1] + '\n' + line + '\n' + s[j + 1:]
    return f


CONTROLS = [
    ('NC01', 'a §9.4 count changed by one', sub1(r'(\| \*\*\[NUMERICAL_OBSERVATION\]\*\* \| B1 \| 0 \| )19 ', r'\g<1>18 ')),
    ('NC02', 'family tag all: UNREVIEWED promoted to cross-provider', sub1(r'\[fam: B1; all: UNREVIEWED\]', '[fam: B1; all: REVIEWED-CROSS-PROVIDER]')),
    ('NC03', 'providers swapped in a rec tag', sub1(r'author=codex; reviewer=claude', 'author=claude; reviewer=codex')),
    ('NC04', 'classification label removed', sub1(r'- \*\*\[MODEL_ASSUMPTION\]\*\* The human owner decides', '- The human owner decides')),
    ('NC05', 'peer-reviewed inserted', append_line('### 9.2 ', '- **[MODEL_ASSUMPTION]** Section 9 is peer-reviewed by a fresh Claude session. [src: tally: review_records_tally.csv#record]')),
    ('NC06', 'open OD described as resolved', sub1(r'OD-010 \(how cross-provider verification reports relate to rule \(a\)\) is open\.', 'OD-010 (how cross-provider verification reports relate to rule (a)) was resolved: verification reports count.')),
    ('NC07', 'daily-report-only review counted toward a status', append_line('### 9.6 ', '- **[DERIVATION]** The daily report records a Claude review of B6c, so those entries are REVIEWED-SAME-PROVIDER. [src: `docs/research/daily-reports/`]')),
    ('NC08', 'register hash altered', flip_hex('register_sha256')),
    ('NC09', 'bare number inserted in prose', sub1(r'The human owner decides\.', 'The human owner decides about 300 entries.')),
    ('NC10', 'header-consistency verdict flipped', sub1(r'\| K1 \| MISMATCH \|', '| K1 | CONSISTENT |')),
    ('NC11', 'invalid label', sub1(r'- \*\*\[MODEL_ASSUMPTION\]\*\* The human owner decides', '- **[FACT]** The human owner decides')),
    ('NC12', 'two labels on one line', sub1(r'- \*\*\[MODEL_ASSUMPTION\]\*\* The human owner decides', '- **[MODEL_ASSUMPTION]** **[ESTABLISHED]** The human owner decides')),
    ('NC13', '§9.5 pair x verdict count changed', sub1(r'(\| `claude>claude` \| )18 ', r'\g<1>19 ')),
    ('NC14', 'status-rule hash altered', sub1(r'status_rule_sha256: `2', 'status_rule_sha256: `3')),
    ('NC15', 'citation removed from a bullet', sub1(r'(The human owner decides\..*?) \[src: [^\]]*\]', r'\1')),
    ('NC16', 'bound value changed', bump(r'(\[\[V:meta:records_parsed=)(\d+)')),
    # r1 additions NC17-NC28 (disclosed post-PREREG, REPORT.md section 7, item 8). They encode the
    # mutations the revision-0 review found accepted, plus mutations of the new r1 tags.
    ('NC17', 'r1: status-rule line range changed in backticks', sub1(r'`12-32`', '`12-99`')),
    ('NC18', 'r1: entry-table line range changed in backticks', bump(r"(entry table \(lines `\d+-)(\d+)")),
    ('NC19', 'r1: prose promotes B6 and B6C on a tagged line', sub1(r'(In `B6` and `B6C` the highest status present is REVIEWED-SAME-PROVIDER;)', r'\1 both are REVIEWED-CROSS-PROVIDER as a whole;')),
    ('NC20', 'r1: untagged bullet promotes B6 and B6C', append_line('### 9.4 ', '- **[NUMERICAL_OBSERVATION]** `B6` and `B6C` are REVIEWED-CROSS-PROVIDER as a whole. [src: tally: register_status_tally.csv#family_status]')),
    ('NC21', 'r1: §9.7 task label changed', sub1(r'(TECHNICAL_REPORT\.md:4:u2` \| )D2 r7 ', r'\1D2 r3 ')),
    ('NC22', 'r1: providers described in prose next to a rec tag', sub1(r'the `B1` accepting record, with providers, independence and verdict as in its tag\.', 'the `B1` accepting record, with Claude as author and Codex as reviewer.')),
    ('NC23', 'r1: direction count changed (inflation asserted)', sub1(r'\[\[I:direction:overstating_mismatch=0\]\]', '[[I:direction:overstating_mismatch=1]]')),
    ('NC24', 'r1: open OD described as settled', sub1(r'(OD-010 \(how cross-provider verification reports relate to rule \(a\)\) is open\.)', r'\1 It is open in name only; the owner settled it.')),
    ('NC25', 'r1: count inside a src citation', sub1(r'\[src: tally: review_records_tally\.csv#derived withheld\]', '[src: tally: review_records_tally.csv#derived withheld; 99 accepted]')),
    ('NC26', 'r1: conv reading changed', sub1(r'(TECHNICAL_REPORT\.md:5:u1; editorial=TR:\d+; reading=)SP-READ-NO-CHANGE', r'\1RULE-AS-K1')),
    ('NC27', 'r1: conv editorial locator changed', bump(r'(TECHNICAL_REPORT\.md:4:u2; editorial=TR:)(\d+)')),
    ('NC28', 'r1: conv tag of a K1 MISMATCH unit removed', sub1(r' \[conv: publication/2026-12/TECHNICAL_REPORT\.md:10:u1; editorial=TR:\d+; reading=RULE-AS-K1\]', '')),
    # r2 additions NC29-NC41 (disclosed post-PREREG, REPORT.md section 7, item 16). NC29-NC35 encode the
    # revision-r1 reviewer's accepted mutations (finding F3); NC36-NC41 mutate the new r2 tags and rules.
    ('NC29', 'r2: whole-family promotion of B6 and B6C', append_line('### 9.4 ', '- **[NUMERICAL_OBSERVATION]** In `B6` and `B6C` every entry is REVIEWED-SAME-PROVIDER. [src: tally: register_status_tally.csv#family_status B6, B6C]')),
    ('NC30', 'r2: daily-report review promotes to the same-provider level', append_line('### 9.3 ', '- **[MODEL_ASSUMPTION]** A review recorded in a daily report counts toward no status, but daily-report reviews nevertheless promote entries to the same-provider level. [src: `publication/2026-12/CLAIMS_REGISTER.md` D1 r2 status rule, Terms]')),
    ('NC31', 'r2: recommendation under an open OD', append_line('### 9.6 ', '- **[OPEN_QUESTION]** This section recommends that the owner adopt the cross-provider convention under OD-009, which is open. [src: `docs/research/OWNER_DECISIONS.md` OD-009]')),
    ('NC32', 'r2: section described as reviewed through a cited entry', sub1(r'is not thereby reviewed', 'is thereby reviewed')),
    ('NC33', 'r2: lab verdicts called refereed external reviews', append_line('### 9.2 ', '- **[MODEL_ASSUMPTION]** Lab verdicts are refereed external reviews. [src: tally: review_records_tally.csv#verdict_total]')),
    ('NC34', 'r2: invented provider added to the providers tag', sub1(r'\[providers: ([^\]]*)\]', r'[providers: \1, gemini]')),
    ('NC35', 'r2: invented provider named in prose of the providers bullet', sub1(r'are exactly those in this tag\.', 'are `claude`, `codex`, `antigravity` and `gemini`.')),
    ('NC36', 'r2: NUMERICAL_OBSERVATION relabelled ESTABLISHED', sub1(r'- \*\*\[NUMERICAL_OBSERVATION\]\*\* The committed review records number', '- **[ESTABLISHED]** The committed review records number')),
    ('NC37', 'r2: post tag count changed', bump(r'(\[post: publication/2026-12/TECHNICAL_REPORT\.md:5:u1; later=)(\d+)')),
    ('NC38', 'r2: post tag of a K1 MISMATCH unit removed', sub1(r' \[post: publication/2026-12/TECHNICAL_REPORT\.md:8:u1; later=\d+\]', '')),
    ('NC39', 'r2: input-drift count changed', bump(r'(\[\[I:input_drift_count:changed=)(\d+)')),
    ('NC40', 'r2: open OD described as accepted', sub1(r'(OD-012 is open at this snapshot\.)', r'\1 The owner has accepted the audit.')),
    ('NC41', 'r2: table row relabelled MODEL_ASSUMPTION', sub1(r'\| \*\*\[NUMERICAL_OBSERVATION\]\*\* \| B1 \|', '| **[MODEL_ASSUMPTION]** | B1 |')),
]


def run(path):
    r = subprocess.run([sys.executable, '-I', CHECK, '--draft', path], capture_output=True, text=True)
    fl = [l for l in r.stdout.split('\n') if l.startswith('FAIL ')]
    return r.returncode, fl


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--log', default=None)
    a = ap.parse_args()
    with open(DRAFT, encoding='utf-8') as fh:
        base = fh.read()
    out = []
    rc0, fl0 = run(DRAFT)
    out.append('baseline (unmutated draft): exit %d (%s)' % (rc0, 'PASS' if rc0 == 0 else 'FAIL'))
    ok = rc0 == 0
    with tempfile.TemporaryDirectory() as td:
        for cid, desc, mut in CONTROLS:
            try:
                txt = mut(base)
            except RuntimeError as ex:
                out.append('%s %s: MUTATION NOT APPLIED (%s) -> NOT REJECTED' % (cid, desc, ex))
                ok = False
                continue
            p = os.path.join(td, cid + '.md')
            with open(p, 'w', encoding='utf-8') as fh:
                fh.write(txt)
            rc, fl = run(p)
            rej = rc != 0
            ok = ok and rej
            rules = ','.join(sorted({x.split()[1] for x in fl})) or '-'
            out.append('%s %s: exit %d -> %s (failing rules: %s)' % (cid, desc, rc, 'REJECTED' if rej else 'NOT REJECTED', rules))
    n = len(CONTROLS)
    nrej = sum(1 for l in out if l.endswith(')') and '-> REJECTED' in l)
    out.append('SUMMARY: %d/%d controls rejected; baseline %s' % (nrej, n, 'PASS' if rc0 == 0 else 'FAIL'))
    s = '\n'.join(out) + '\n'
    sys.stdout.write(s)
    if a.log:
        with open(a.log, 'w', encoding='utf-8') as fh:
            fh.write(s)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
