#!/usr/bin/env python3
"""D1 r8: numeric check of the B6-07 order-of-error DERIVATION (docs/lab/D1_R8_REPORT.md section 3).

Premises (from research/track-c/C1-virial-identity/AUDIT.md:418-434 and the B6 verification V5):
  k = 2 I_hat / E_hat of the alpha_b = 0 solution at omega_hat (CSV cols If2_0, E0), a = alpha_b.
  historical (report/code) ratio  r_print = 1 / (1 + k a)
  corrected mapping               r_true  = 1 / (1 + k a / (1 - a))
DERIVATION: r_print - r_true = k a^2 / ((1 + k a)(1 - a + k a))            (second order in a)
            (1 - r_true)/(1 - r_print) - 1 = a / (1 - a + k a)               (first order in a)
The script recomputes both predictions from the alpha_b = 0 columns, compares them with the committed
pred_report_formula / pred_corrected_mapping columns, compares the closed-form difference with
-direct_minus_report (the C1A-09 differences 1.138e-4 ... 6.015e-4) at h = 0.010, and reports the
coefficient of a^2 and the relative error of the departure from unity. Standard library only.

Usage: python3 -I sim/lab/d1_register/b6_07_order_check.py data/lab/c1_virial/alpha_b_control.csv
Exit 0 iff every row agrees within the stated tolerances.
"""
import csv
import sys

A = 0.01          # alpha_b of the committed control (AUDIT.md:434; C1A-09)
TOL_PRED = 5e-10  # CSV predictions are printed to 10 decimals
TOL_DIFF = 1e-6   # direct_minus_report is printed to 4 significant figures (|x| >= 1.1e-4)


def main(path):
    rows = [r for r in csv.DictReader(l for l in open(path, encoding='utf-8') if not l.startswith('#'))]
    rows = [r for r in rows if abs(float(r['h']) - 0.010) < 1e-12]
    ok = True
    print('omega_hat  k=2I/E    r_print(calc)  r_true(calc)   ka^2/((1+ka)(1-a+ka))  -direct_minus_report  '
          'coef_of_a^2  rel_err_departure  a/(1-a+ka)')
    diffs = []
    for r in rows:
        k = 2.0 * float(r['If2_0']) / float(r['E0'])
        rp = 1.0 / (1.0 + k * A)
        rt = 1.0 / (1.0 + k * A / (1.0 - A))
        d_closed = k * A * A / ((1.0 + k * A) * (1.0 - A + k * A))
        d_data = -float(r['direct_minus_report'])
        rel = (1.0 - rt) / (1.0 - rp) - 1.0
        rel_closed = A / (1.0 - A + k * A)
        ok &= abs(rp - float(r['pred_report_formula'])) < TOL_PRED
        ok &= abs(rt - float(r['pred_corrected_mapping'])) < TOL_PRED
        ok &= abs((rp - rt) - d_closed) < 1e-15
        ok &= abs(d_closed - d_data) < TOL_DIFF
        ok &= abs(rel - rel_closed) < 1e-12
        diffs.append(d_data)
        print('%.5f  %.6f  %.10f  %.10f   %.4e             %.3e             %.4f       %.6f           %.6f'
              % (float(r['omega_hat']), k, rp, rt, d_closed, d_data, d_closed / A ** 2, rel, rel_closed))
    print('rows at h=0.010: %d; data range of |direct - report|: %.3e to %.3e' % (len(rows), min(diffs), max(diffs)))
    ok &= len(rows) == 7
    print('B6-07 order check: %s' % ('PASS' if ok else 'FAIL'))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
