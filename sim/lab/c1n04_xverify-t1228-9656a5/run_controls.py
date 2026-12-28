#!/usr/bin/env python3
"""
Run all three preregistered discriminating controls (C1, C2, C3) for C1N-04 verification
and commit results to data/lab/c1n04_xverify-t1228-9656a5/controls.csv.

  C1: Sign-flipped trace penalty (lam_tr = -4 vs +4) in exact V1 symbol copy -> shifts
      counterexample zz stiffness from +8 to -8 and zz acceleration from -8 to +8.
  C2: Scratch-only modified copy of sim/c3_emergent_spin2.cpp with a localized non-TT
      transverse-trace initial bump (eps = 1e-3, E(0) = 0, so Delta_i E_ij(0) = 0) ->
      detects nonzero max|Tr h|, max|long|, and max|Delta_z E_zz| >> 1e-6.
  C3: Corrupted copies of V3 stdout (single leakage field modified) -> V3 comparator
      exits nonzero and reports DIFFERS.
"""

import csv
import os
import re
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SRC_CPP = ROOT / "sim" / "c3_emergent_spin2.cpp"
OUT_DIR = ROOT / "data" / "lab" / "c1n04_xverify-t1228-9656a5"
SCRATCH = Path(os.environ.get("LAB_SCRATCH", str(ROOT / "data" / "lab" / "scratch")))
THIS_DIR = Path(__file__).resolve().parent

sys.dont_write_bytecode = True
sys.path.insert(0, str(THIS_DIR))
import exact_v1_v2 as v12


def run_control_c1():
    D_pos = v12.build_packet_symbol_z(Fraction(4), Fraction(10))
    D_neg = v12.build_packet_symbol_z(Fraction(-4), Fraction(10))
    v_cex = [v12.Poly(1), v12.Poly(1), v12.Poly(0), v12.Poly(0), v12.Poly(0), v12.Poly(0)]
    stiff_pos = v12.mat_vec_poly(D_pos, v_cex)[2]
    stiff_neg = v12.mat_vec_poly(D_neg, v_cex)[2]
    acc_pos = -stiff_pos
    acc_neg = -stiff_neg
    passed = (stiff_pos == v12.Poly(8) and stiff_neg == v12.Poly(-8) and acc_pos == v12.Poly(-8) and acc_neg == v12.Poly(8))
    return {
        "control_id": "C1_SIGN_FLIP_TRACE_PENALTY",
        "description": "Flip lam_tr from +4 to -4 in exact V1 symbol copy; evaluate counterexample h=diag(1,1,0)",
        "baseline_value": f"stiffness={stiff_pos.fmt('s')}, acc={acc_pos.fmt('s')}",
        "perturbed_value": f"stiffness={stiff_neg.fmt('s')}, acc={acc_neg.fmt('s')}",
        "detection_criterion": "zz stiffness shifts +8 -> -8 and acc shifts -8 -> +8",
        "detected": "PASS" if passed else "FAIL",
    }


def run_control_c2():
    scratch_c2 = SCRATCH / "c1n04_ctrl_c2"
    scratch_c2.mkdir(parents=True, exist_ok=True)
    src_text = SRC_CPP.read_text(encoding="utf-8")

    # Inject a localized transverse-trace perturbation eps=1e-3 into h[n][0] and h[n][1] (with ht untouched!)
    # and also measure max|Delta_z E_zz| = max_n |ht[n+1][2] - ht[n][2]|.
    target_init = "            h[n][3] = 0.5 * s_p;              ht[n][3] = 0.5 * st_p;\n        }"
    replacement_init = (
        "            h[n][3] = 0.5 * s_p;              ht[n][3] = 0.5 * st_p;\n"
        "            // CONTROL C2: add transverse-trace non-TT bump (eps=1e-3, E(0)=0 -> Delta_i E_ij(0)=0)\n"
        "            h[n][0] += 1e-3 * env;\n"
        "            h[n][1] += 1e-3 * env;\n"
        "        }"
    )
    assert target_init in src_text, "Failed to locate init block for Control C2"
    mod_text = src_text.replace(target_init, replacement_init, 1)

    target_meas = '        double num_z = 0.0, den_E = 0.0, max_tr = 0.0, max_long = 0.0;'
    replacement_meas = '        double num_z = 0.0, den_E = 0.0, max_tr = 0.0, max_long = 0.0, max_divEzz = 0.0;'
    assert target_meas in mod_text
    mod_text = mod_text.replace(target_meas, replacement_meas, 1)

    target_loop = '            max_long = std::max({max_long, std::abs(h[n][2]), std::abs(h[n][4]), std::abs(h[n][5])});'
    replacement_loop = (
        '            max_long = std::max({max_long, std::abs(h[n][2]), std::abs(h[n][4]), std::abs(h[n][5])});\n'
        '            max_divEzz = std::max(max_divEzz, std::abs(ht[n+1][2] - ht[n][2]));'
    )
    assert target_loop in mod_text
    mod_text = mod_text.replace(target_loop, replacement_loop, 1)

    target_print = '        std::printf("  k0*a = %.2f | v_g(meas) = %.6f | v_g(exact cos(ka/2)) = %.6f | dv_g/c_g = %+.5f | max|Tr h|=%.1e | max|long|=%.1e\\n",\n                    k0, vg_meas, vg_th, vg_meas - 1.0, max_tr, max_long);'
    replacement_print = (
        '        std::printf("  k0*a = %.2f | v_g(meas) = %.6f | v_g(exact cos(ka/2)) = %.6f | dv_g/c_g = %+.5f | max|Tr h|=%.1e | max|long|=%.1e | max|dEzz|=%.1e\\n",\n'
        '                    k0, vg_meas, vg_th, vg_meas - 1.0, max_tr, max_long, max_divEzz);'
    )
    assert target_print in mod_text
    mod_text = mod_text.replace(target_print, replacement_print, 1)

    mod_cpp = scratch_c2 / "c3_ctrl_c2.cpp"
    mod_bin = scratch_c2 / "c3_ctrl_c2"
    mod_cpp.write_text(mod_text, encoding="utf-8")

    comp = subprocess.run(["g++", "-O3", "-std=c++17", str(mod_cpp), "-o", str(mod_bin)],
                          capture_output=True, text=True, timeout=120)
    assert comp.returncode == 0, comp.stderr
    run = subprocess.run([str(mod_bin)], capture_output=True, text=True, timeout=120)
    assert run.returncode == 0, run.stderr

    pat = re.compile(r"k0\*a = ([0-9.]+).*max\|Tr h\|=([0-9.eE+-]+)\s*\|\s*max\|long\|=([0-9.eE+-]+)\s*\|\s*max\|dEzz\|=([0-9.eE+-]+)")
    vals = []
    for m in pat.finditer(run.stdout):
        vals.append((m.group(1), float(m.group(2)), float(m.group(3)), float(m.group(4))))
    assert len(vals) == 4, f"Expected 4 C2 rows, got {len(vals)}"
    min_tr = min(v[1] for v in vals)
    min_long = min(v[2] for v in vals)
    min_divE = min(v[3] for v in vals)
    passed = (min_tr > 1e-6 and min_long > 1e-6 and min_divE > 1e-6)
    return {
        "control_id": "C2_NON_TT_PACKET_LEAKAGE",
        "description": "Scratch-only copy of C3 packet run with eps=1e-3 transverse-trace bump (E(0)=0)",
        "baseline_value": "max|Tr h|=0.0e+00, max|long|=0.0e+00, max|dEzz|=0.0e+00 (all 4 k0)",
        "perturbed_value": f"min across 4 k0: max|Tr h|={min_tr:.1e}, max|long|={min_long:.1e}, max|dEzz|={min_divE:.1e}",
        "detection_criterion": "all three leakage measures > 1e-6 across all 4 wavevectors",
        "detected": "PASS" if passed else "FAIL",
    }


def run_control_c3():
    v3_stdout_path = SCRATCH / "c1n04_v3" / "c3_hist_stdout.txt"
    assert v3_stdout_path.exists(), f"Run v3_historical_compare.py first ({v3_stdout_path} missing)"
    orig = v3_stdout_path.read_text(encoding="utf-8")

    scratch_c3 = SCRATCH / "c1n04_ctrl_c3"
    scratch_c3.mkdir(parents=True, exist_ok=True)
    cmp_script = THIS_DIR / "v3_historical_compare.py"

    # Corruption A: alter first max|Tr h|=0.0e+00 to 1.0e-15
    assert "max|Tr h|=0.0e+00" in orig
    corrupt_a = orig.replace("max|Tr h|=0.0e+00", "max|Tr h|=1.0e-15", 1)
    path_a = scratch_c3 / "corrupt_tr.txt"
    path_a.write_text(corrupt_a, encoding="utf-8")
    res_a = subprocess.run([sys.executable, str(cmp_script), "--compare-file", str(path_a)],
                           capture_output=True, text=True, timeout=60)

    # Corruption B: alter a max|long|=0.0e+00 to 1.0e-06
    assert "max|long|=0.0e+00" in orig
    corrupt_b = orig.replace("max|long|=0.0e+00", "max|long|=1.0e-06", 1)
    path_b = scratch_c3 / "corrupt_long.txt"
    path_b.write_text(corrupt_b, encoding="utf-8")
    res_b = subprocess.run([sys.executable, str(cmp_script), "--compare-file", str(path_b)],
                           capture_output=True, text=True, timeout=60)

    passed_a = (res_a.returncode == 1 and "DIFFERS=1" in res_a.stdout and "status=DIFFERS" in res_a.stdout)
    passed_b = (res_b.returncode == 1 and "DIFFERS=1" in res_b.stdout and "status=DIFFERS" in res_b.stdout)
    passed = passed_a and passed_b

    return [
        {
            "control_id": "C3A_CORRUPT_V3_TR_H",
            "description": "Corrupt V3 stdout copy: single max|Tr h| changed 0.0e+00 -> 1.0e-15",
            "baseline_value": "exit=0, DIFFERS=0 (8/8 IDENTICAL)",
            "perturbed_value": f"exit={res_a.returncode}, {res_a.stdout.splitlines()[0].strip()}",
            "detection_criterion": "comparator exits 1 and reports DIFFERS=1",
            "detected": "PASS" if passed_a else "FAIL",
        },
        {
            "control_id": "C3B_CORRUPT_V3_LONG",
            "description": "Corrupt V3 stdout copy: single max|long| changed 0.0e+00 -> 1.0e-06",
            "baseline_value": "exit=0, DIFFERS=0 (8/8 IDENTICAL)",
            "perturbed_value": f"exit={res_b.returncode}, {res_b.stdout.splitlines()[0].strip()}",
            "detection_criterion": "comparator exits 1 and reports DIFFERS=1",
            "detected": "PASS" if passed_b else "FAIL",
        },
    ]


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    rows = [run_control_c1(), run_control_c2()] + run_control_c3()
    csv_path = OUT_DIR / "controls.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)

    all_pass = all(r["detected"] == "PASS" for r in rows)
    print(f"Discriminating controls summary ({sum(r['detected']=='PASS' for r in rows)}/{len(rows)} PASS):")
    for r in rows:
        print(f"  [{r['detected']}] {r['control_id']}: {r['perturbed_value']}")
    print(f"  wrote {csv_path}")
    sys.exit(0 if all_pass else 1)


if __name__ == "__main__":
    main()
