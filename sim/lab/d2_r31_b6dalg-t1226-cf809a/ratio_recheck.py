#!/usr/bin/env python3
"""D2 r31 (t1226-cf809a): independent exact-rational re-check of B_tot / margin for P1, S1, S2, S3, S4.

Reads only committed primary records (certificate bounds.csv rows and the cited verdict rows) with the csv
module and fractions.Fraction. It does not import synth.py, check.py or any other repository code.
Compares the ratios with data/lab/b6d/alg_bound_synthesis-t1225-35a8c1/recheck.csv (column ratio_B_over_m,
printed there to 6 decimals). Run from the repository root:
    python3 -I sim/lab/d2_r31_b6dalg-t1226-cf809a/ratio_recheck.py --out data/lab/d2_r31_b6dalg-t1226-cf809a/ratio_recheck.csv
Exit 0 only if every cell passes every check.
"""
import argparse, csv, sys
from fractions import Fraction as Fr
from pathlib import Path

B = "data/lab/b6d/"
# cell: (bounds file, bounds row selector, verdict file, verdict line, threshold-side, quantity)
CELLS = [
    ("P1", B + "alg_bound-t1224-4a0c60/bounds.csv", "P1 G_ref R0=24 bc=two", B + "stage2b/verdict.csv", 28, "lo>t"),
    ("S1", B + "alg_bound_s4b-t1225-a6a97b/bounds.csv", "S1", B + "stage2b/verdict.csv", 34, "lo>t"),
    ("S2", B + "alg_bound_s2-t1225-03ddfb/bounds.csv", "S2", B + "stage2/verdict.csv", 110, "hi<t"),
    ("S3", B + "alg_bound_s3-t1225-91c627/bounds.csv", "S3", B + "stage2/verdict.csv", 123, "hi<t"),
    ("S4", B + "alg_bound_s2-t1225-03ddfb/bounds.csv", "S4", B + "stage2/verdict.csv", 195, "lo>t"),
]
SYN = B + "alg_bound_synthesis-t1225-35a8c1/recheck.csv"


def bounds_row(path, key):
    rows = list(csv.DictReader(open(path, newline="", encoding="utf-8")))
    hit = [r for r in rows if r["cell"] == key]
    assert len(hit) == 1, (path, key, len(hit))
    return hit[0]


def verdict_row(path, n):
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    hdr = next(csv.reader([lines[0]]))
    return dict(zip(hdr, next(csv.reader([lines[n - 1]]))))


def fmt(x, d=10):
    return ("%%.%df" % d) % float(x)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    syn = {r["cell"]: r for r in csv.DictReader(open(SYN, newline="", encoding="utf-8"))}
    out, allok = [], True
    for cell, bf, key, vf, vn, side in CELLS:
        b = bounds_row(bf, key)
        v = verdict_row(vf, vn)
        if cell == "P1":
            Btot, mcert = Fr(b["B_pp"]), Fr(b["margin_pp"])
            lo, hi = Fr(b["enclosure_X3m1_pct_lo"]), Fr(b["enclosure_X3m1_pct_hi"])
            cval, verdict = Fr(b["committed_value_pct"]), b["verdict"]
        else:
            Btot, mcert = Fr(b["B_tot_pp_rounded_up"]), Fr(b["margin_pp_rounded_down"])
            lo, hi = Fr(b["enclosure_lo_pct_rounded_down"]), Fr(b["enclosure_hi_pct_rounded_up"])
            cval, verdict = Fr(b["committed_pct"]), b["verdict"]
        if "stage2b" in vf:  # section,item,grid,R0,value,threshold,status
            vval, thr, vstat = Fr(v["value"]), Fr(v["threshold"]), v["status"]
        else:  # stage2: converged column carries the value; F1 row and bound rows
            vval, thr, vstat = Fr(v["converged"]), Fr(v["threshold"]), v["value"]
        if vf.endswith("stage2/verdict.csv") and v["item"] == "a3":
            pass  # F1 row: converged X1-1 in percent, threshold 2 (percent)
        mrow = abs(vval - thr)
        r_cert, r_row = Btot / mcert, Btot / mrow
        chk = {
            "value_equals_row": cval == vval,
            "Btot_lt_margin_cert": Btot < mcert,
            "Btot_lt_margin_row": Btot < mrow,
            # stage-2/3/4b certificates take the margin from Xhat (more digits than the row; printed Xhat has 11 dp,
            # so agreement within 1e-11 pp is required); P1 takes it from the row value exactly
            "margin_cert_is_rounded_down_Xhat_margin": (mcert == mrow) if cell == "P1" else (abs(abs(Fr(b["Xhat_pct"]) - thr) - mcert) <= Fr(1, 10**11)),
            "Xhat_rounds_to_row_value": True if cell == "P1" else abs(Fr(b["Xhat_pct"]) - vval) <= Fr(1, 2 * 10**len(str(v.get("value") if "stage2b" in vf else v["converged"]).split(".")[1])),
            "enclosure_contains_value": lo <= cval <= hi,
            "enclosure_side": (lo > thr) if side == "lo>t" else (hi < thr),
            "verdict_BOUND-BELOW-MARGIN": verdict == "BOUND-BELOW-MARGIN",
            "matches_synthesis_ratio_6dp": abs(r_cert - Fr(syn[cell]["ratio_B_over_m"])) <= Fr(5, 10**7),
            "matches_synthesis_Btot": Fr(syn[cell]["B_tot_pp"]) == Btot,
        }
        ok = all(chk.values())
        allok &= ok
        out.append({"cell": cell, "bounds_file": bf, "verdict_source": "%s:%d" % (vf[len(B):], vn),
                    "verdict_row_status": vstat, "threshold_pct": fmt(thr, 4), "row_value_pct": str(v.get("value") if "stage2b" in vf else v["converged"]),
                    "B_tot_pp": b["B_pp"] if cell == "P1" else b["B_tot_pp_rounded_up"],
                    "margin_cert_pp": b["margin_pp"] if cell == "P1" else b["margin_pp_rounded_down"],
                    "margin_row_pp_exact": str(mrow), "ratio_B_over_mcert_exact": "%d/%d" % (r_cert.numerator, r_cert.denominator),
                    "ratio_B_over_mcert": "%.6f" % float(r_cert), "ratio_B_over_mrow": "%.6f" % float(r_row),
                    "synthesis_ratio": syn[cell]["ratio_B_over_m"], "enc_lo": b["enclosure_X3m1_pct_lo"] if cell == "P1" else b["enclosure_lo_pct_rounded_down"],
                    "enc_hi": b["enclosure_X3m1_pct_hi"] if cell == "P1" else b["enclosure_hi_pct_rounded_up"], "side": side,
                    "checks_failed": ";".join(k for k, x in chk.items() if not x) or "none", "result": "PASS" if ok else "FAIL"})
    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(out)
    for r in out:
        print(r["cell"], r["result"], "B/m_cert", r["ratio_B_over_mcert"], "B/m_row", r["ratio_B_over_mrow"], "syn", r["synthesis_ratio"], r["checks_failed"])
    print("RATIO_RECHECK: %s (%d/5 cells)" % ("PASS" if allok else "FAIL", sum(r["result"] == "PASS" for r in out)))
    return 0 if allok else 1


if __name__ == "__main__":
    sys.exit(main())
