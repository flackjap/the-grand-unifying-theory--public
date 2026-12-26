#!/usr/bin/env python3
"""D2 r32 (t1226-dac83d): independent exact-rational re-check of the C1 and C2 B_tot/margin ratios.

    python3 -I sim/lab/d2_r32_b6ds5-t1226-dac83d/ratio_recheck.py --out data/lab/d2_r32_b6ds5-t1226-dac83d/ratio_recheck.csv

Reads only the committed strings of data/lab/b6d/alg_bound_s5a-t1226-4862d7/bounds.csv (csv + fractions; it imports
no stage-5a script) and compares the exact quotient, printed with %.6g, with the ratio printed in the stage-5a REPORT
§2 table (0.118259, 0.0956433). Also checks, exactly, B_tot < margin, B_tot < margin with B_alg + B_eval
(the sum of the two printed, separately rounded-up component strings) used as a conservative alternative numerator, and that the enclosure upper end is below the threshold. No bound is computed; the C3 row of the stage-5b
bounds.csv is checked to carry no number.
"""
import argparse, csv, sys
from fractions import Fraction as Q

S5A = "data/lab/b6d/alg_bound_s5a-t1226-4862d7/bounds.csv"
S5B = "data/lab/b6d/alg_bound_s5b-t1226-994c1b/bounds.csv"
PRINTED = {"C1": "0.118259", "C2": "0.0956433"}   # stage-5a REPORT §2 table, column B_tot/margin
THR = {"C1": Q("1.1"), "C2": Q("1.9")}            # thresholds of verdict.csv:107 and stage2b/verdict.csv:37


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    rows = {r["cell"]: r for r in csv.DictReader(open(S5A, encoding="utf-8"))}
    out, ok = [], True
    for c in ("C1", "C2"):
        r = rows[c]
        B, m = Q(r["B_tot_pp_rounded_up"]), Q(r["margin_pp_rounded_down"])
        ba, be = Q(r["B_alg_pp_rounded_up"]), Q(r["B_eval_pp_rounded_up"])
        hi = Q(r["enclosure_hi_pct_rounded_up"])
        ratio = B / m
        s = "%.6g" % float(ratio)
        checks = {"ratio_matches_printed": s == PRINTED[c], "conservative_sum_ratio_%.6g(info)": "%.6g" % float((ba + be) / m), "B_tot_string_ge_sum_of_component_strings(info)": B >= ba + be, "B_tot_lt_margin": B < m, "conservative_sum_ratio_lt_1(info)": (ba + be) / m < 1,
                  "enclosure_hi_lt_threshold": hi < THR[c], "verdict_BOUND-BELOW-MARGIN": r["verdict"] == "BOUND-BELOW-MARGIN"}
        ok &= all(v for k, v in checks.items() if not k.endswith("(info)") and not k.startswith("conservative_sum_ratio_%"))
        out.append([c, r["grid"], r["quantity"], r["committed_source"], r["B_tot_pp_rounded_up"], r["margin_pp_rounded_down"],
                    "%d/%d" % (ratio.numerator, ratio.denominator), s, PRINTED[c], r["verdict"]] +
                   ["%s=%s" % kv for kv in checks.items()])
    c3 = [r for r in csv.DictReader(open(S5B, encoding="utf-8")) if r["cell"] == "C3"]
    num = ["Xhat_pct", "margin_pp_rounded_down", "B_alg_pp_rounded_up", "B_eval_pp_rounded_up", "B_tot_pp_rounded_up"]
    c3ok = len(c3) >= 1 and all(r["verdict"] == "NOT-CERTIFIED" and all(r[k] == "" for k in num) for r in c3)
    ok &= c3ok
    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["cell", "grid", "quantity", "committed_source", "B_tot_pp_string", "margin_pp_string", "ratio_exact",
                    "ratio_%.6g", "ratio_printed_stage5a_report", "verdict", "check1", "check2", "check3", "check4", "check5", "check6", "check7"])
        w.writerows(out)
        w.writerow(["C3", "G_h16", "X2", "data/lab/b6d/stage2/verdict.csv:113", "", "", "", "", "", c3[0]["verdict"] if c3 else "",
                    "no_numeric_bound_fields=%s" % c3ok, "", "", "", "", "", ""])
    for r in out:
        print("%s: B_tot/margin = %s = %s (printed %s) %s" % (r[0], r[6], r[7], r[8], " ".join(r[10:])))
    print("C3: NOT-CERTIFIED with no numeric bound fields: %s" % c3ok)
    print("RATIO_RECHECK: %s (2/2 cells, C3 no-bound check)" % ("PASS" if ok else "FAIL"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
