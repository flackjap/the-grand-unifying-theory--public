#!/usr/bin/env python3
"""PREREG_SUCCESSOR_ADDENDUM_2 rule comparison. Usage: compare_a2.py <a2_off_dir> <production_dir> <out_csv>
Passes (exit 0) only if every output except blockers.csv / items_n78.csv is byte-identical, and in those two files
the revision-1 columns are unchanged except N7/N8 record_evidence cells that were a 240-character prefix of the new
complete value; the only other difference allowed is the appended Addendum-2 columns."""
import csv
import os
import sys

APPENDED = {'blockers.csv': ['od_ids_sealed_s5', 'od_ids_grouped_shorthand', 'source_denies_direct_od_coverage',
                             'od_reference_reading', 'blocking_assignment'],
            'items_n78.csv': ['source_blocker_field', 'od_ids_sealed_s5', 'od_ids_grouped_shorthand',
                              'source_denies_direct_od_coverage', 'od_reference_reading']}


def main():
    off, on, outp = sys.argv[1:4]
    fs = sorted(set(os.listdir(off)) | set(os.listdir(on)))
    out, bad = [['file', 'comparison', 'detail']], 0
    for f in fs:
        pa, pb = os.path.join(off, f), os.path.join(on, f)
        if not (os.path.exists(pa) and os.path.exists(pb)):
            out.append([f, 'MISSING', 'present only in one run']); bad += 1
            continue
        if open(pa, 'rb').read() == open(pb, 'rb').read():
            out.append([f, 'IDENTICAL', '']); continue
        if f not in APPENDED:
            out.append([f, 'DIFFERENT-UNEXPECTED', '']); bad += 1
            continue
        A = list(csv.reader(open(pa, encoding='utf-8', newline='')))
        B = list(csv.reader(open(pb, encoding='utf-8', newline='')))
        n = len(A[0])
        ok = B[0] == A[0] + APPENDED[f] and len(A) == len(B)
        ev = A[0].index('record_evidence') if 'record_evidence' in A[0] else -1
        it = A[0].index('item')
        widened = []
        for ra, rb in zip(A[1:], B[1:]):
            if not ok:
                break
            if len(rb) != len(B[0]):
                ok = False
                break
            for k in range(n):
                if ra[k] == rb[k]:
                    continue
                if k == ev and rb[it][:3] in ('N7-', 'N8-') and len(ra[k]) == 240 and rb[k].startswith(ra[k]):
                    widened.append(rb[it])
                else:
                    ok = False
        if ok:
            out.append([f, 'COLUMNS-APPENDED-ONLY', 'appended: %s; record_evidence completed for: %s'
                        % (' '.join(APPENDED[f]), ' '.join(widened) or 'none')])
        else:
            out.append([f, 'DIFFERENT-UNEXPECTED', '']); bad += 1
    with open(outp, 'w', encoding='utf-8', newline='') as fh:
        csv.writer(fh, lineterminator='\n').writerows(out)
    print('Addendum-2 rule comparison: %s (%d files)' % ('ok' if bad == 0 else 'FAILED, %d unexpected' % bad, len(fs)))
    return 0 if bad == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
