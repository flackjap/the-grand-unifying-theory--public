#!/usr/bin/env python3
"""
V3: Compile and run unmodified historical sim/c3_emergent_spin2.cpp in $LAB_SCRATCH,
record metadata and SHA-256, and compare TEST C3-2 leakage fields (and secondary
packet fields) against docs/Faza_C3_Weinberg_Witten_i_Emergentni_Spin2.md:149-156.

Also provides --compare-file <stdout_path> for Control C3 (corruption detection):
exits 0 iff all 8 primary leakage fields are IDENTICAL, exits 1 if any DIFFERS or
NOT-DETERMINED.
"""

import argparse
import csv
import hashlib
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SRC_CPP = ROOT / "sim" / "c3_emergent_spin2.cpp"
DOC_MD = ROOT / "docs" / "Faza_C3_Weinberg_Witten_i_Emergentni_Spin2.md"
OUT_DIR = ROOT / "data" / "lab" / "c1n04_xverify-t1228-9656a5"
SCRATCH = Path(os.environ.get("LAB_SCRATCH", str(ROOT / "data" / "lab" / "scratch")))


def get_compiler_version():
    """Return compiler version string without failing on xcrun cache warning."""
    for cmd in (["/Library/Developer/CommandLineTools/usr/bin/clang++", "--version"], ["g++", "--version"]):
        try:
            p = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
            out = (p.stdout or "").strip()
            if out:
                return out.splitlines()[0], out
        except Exception:
            continue
    return "UNKNOWN", "UNKNOWN"


def parse_stdout_packet_table(text):
    """Parse TEST C3-2 lines from sim/c3_emergent_spin2 stdout."""
    pat = re.compile(
        r"k0\*a\s*=\s*([0-9.]+)\s*\|\s*"
        r"v_g\(meas\)\s*=\s*([0-9.]+)\s*\|\s*"
        r"v_g\(exact cos\(ka/2\)\)\s*=\s*([0-9.]+)\s*\|\s*"
        r"dv_g/c_g\s*=\s*([+-]?[0-9.]+)\s*\|\s*"
        r"max\|Tr h\|=([0-9.eE+-]+)\s*\|\s*"
        r"max\|long\|=([0-9.eE+-]+)"
    )
    rows = {}
    for m in pat.finditer(text):
        k0 = m.group(1)
        rows[k0] = {
            "vg_meas": m.group(2),
            "vg_exact": m.group(3),
            "dvg_over_cg": m.group(4),
            "max_tr_h": m.group(5),
            "max_long": m.group(6),
        }
    return rows


def parse_doc_sci(cell):
    """Parse markdown scientific notation such as **$0.0\\times 10^0$** to (float, mantissa_str, exp_int)."""
    cleaned = cell.replace("*", "").replace("$", "").strip()
    m = re.match(r"^([+-]?[0-9.]+)\s*\\times\s*10\^\{?([+-]?[0-9]+)\}?$", cleaned)
    if not m:
        return None
    mant_s, exp_s = m.group(1), m.group(2)
    val = float(f"{mant_s}e{exp_s}")
    return val, mant_s, int(exp_s)


def parse_stdout_sci(token):
    """Parse C++ %.1e token such as 0.0e+00 to (float, mantissa_str, exp_int)."""
    m = re.match(r"^([+-]?[0-9.]+)[eE]([+-]?[0-9]+)$", token.strip())
    if not m:
        return None
    mant_s, exp_s = m.group(1), m.group(2)
    val = float(token.strip())
    return val, mant_s, int(exp_s)


def parse_doc_packet_table(md_text):
    """Parse TEST C3-2 table from docs/Faza_C3_Weinberg_Witten_i_Emergentni_Spin2.md:149-156."""
    lines = md_text.splitlines()
    in_table = False
    rows = {}
    for line in lines:
        if "Realno-vremensko prostiranje" in line:
            in_table = True
            continue
        if in_table:
            if line.strip().startswith("|") and not line.strip().startswith("|---") and "k_0 a" not in line:
                parts = [p.strip() for p in line.strip().strip("|").split("|")]
                if len(parts) == 6:
                    k0 = parts[0]
                    rows[k0] = {
                        "vg_meas": parts[1].replace("$", "").replace("\u2212", "-").strip(),
                        "vg_exact": parts[2].replace("$", "").replace("\u2212", "-").strip(),
                        "dvg_over_cg": parts[3].replace("$", "").replace("\u2212", "-").strip(),
                        "max_tr_h": parts[4],
                        "max_long": parts[5],
                    }
            elif rows and not line.strip().startswith("|"):
                break
    return rows


def compare_tables(stdout_rows, doc_rows):
    """Compare stdout rows against document rows per PREREG V3 rules."""
    expected_k0s = ["0.15", "0.40", "0.80", "1.20"]
    records = []
    all_primary_identical = True

    for k0 in expected_k0s:
        srow = stdout_rows.get(k0)
        drow = doc_rows.get(k0)
        for field in ("max_tr_h", "max_long"):
            if srow is None or drow is None or field not in srow or field not in drow:
                records.append({
                    "k0a": k0,
                    "field": field,
                    "role": "PRIMARY_LEAKAGE",
                    "stdout_raw": srow.get(field, "") if srow else "",
                    "doc_raw": drow.get(field, "") if drow else "",
                    "status": "NOT-DETERMINED",
                    "note": "missing row or field",
                })
                all_primary_identical = False
                continue
            sp = parse_stdout_sci(srow[field])
            dp = parse_doc_sci(drow[field])
            if sp is None or dp is None:
                records.append({
                    "k0a": k0,
                    "field": field,
                    "role": "PRIMARY_LEAKAGE",
                    "stdout_raw": srow[field],
                    "doc_raw": drow[field],
                    "status": "NOT-DETERMINED",
                    "note": "unparseable scientific notation",
                })
                all_primary_identical = False
                continue
            s_val, s_mant, s_exp = sp
            d_val, d_mant, d_exp = dp
            if s_val == d_val and s_mant == d_mant and s_exp == d_exp:
                status = "IDENTICAL"
                note = f"exact numeric ({s_val}) and normalized mantissa/exp ({s_mant}e{s_exp:+03d}) match"
            else:
                status = "DIFFERS"
                note = f"stdout={s_val} ({s_mant}e{s_exp:+03d}) vs doc={d_val} ({d_mant}e{d_exp:+03d})"
                all_primary_identical = False
            records.append({
                "k0a": k0,
                "field": field,
                "role": "PRIMARY_LEAKAGE",
                "stdout_raw": srow[field],
                "doc_raw": drow[field],
                "status": status,
                "note": note,
            })

        # Secondary diagnostic fields (5-decimal document rounding)
        for field in ("vg_meas", "vg_exact", "dvg_over_cg"):
            if srow is None or drow is None:
                records.append({
                    "k0a": k0,
                    "field": field,
                    "role": "SECONDARY_DIAGNOSTIC",
                    "stdout_raw": srow.get(field, "") if srow else "",
                    "doc_raw": drow.get(field, "") if drow else "",
                    "status": "NOT-DETERMINED",
                    "note": "missing row",
                })
                continue
            s_val = float(srow[field])
            d_val = float(drow[field])
            s_round5 = f"{s_val:.5f}"
            d_round5 = f"{d_val:.5f}"
            if s_round5 == d_round5:
                status = "IDENTICAL"
                note = f"matches at doc 5-decimal precision ({s_round5})"
            else:
                status = "DIFFERS"
                note = f"rounded5 stdout={s_round5} vs doc={d_round5}"
            records.append({
                "k0a": k0,
                "field": field,
                "role": "SECONDARY_DIAGNOSTIC",
                "stdout_raw": srow[field],
                "doc_raw": drow[field],
                "status": status,
                "note": note,
            })

    return records, all_primary_identical


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--compare-file", type=str, default=None,
                    help="Compare an existing stdout file against Faza_C3 without recompiling (used by Control C3).")
    args = ap.parse_args()

    doc_text = DOC_MD.read_text(encoding="utf-8")
    doc_rows = parse_doc_packet_table(doc_text)
    if len(doc_rows) != 4:
        print(f"ERROR: expected 4 rows in Faza_C3 packet table, got {len(doc_rows)}", file=sys.stderr)
        sys.exit(2)

    if args.compare_file is not None:
        txt = Path(args.compare_file).read_text(encoding="utf-8")
        srows = parse_stdout_packet_table(txt)
        records, ok = compare_tables(srows, doc_rows)
        primary_statuses = [r["status"] for r in records if r["role"] == "PRIMARY_LEAKAGE"]
        n_diff = sum(1 for s in primary_statuses if s == "DIFFERS")
        n_nd = sum(1 for s in primary_statuses if s == "NOT-DETERMINED")
        print(f"COMPARE_FILE={Path(args.compare_file).name} PRIMARY_IDENTICAL={ok} DIFFERS={n_diff} NOT_DETERMINED={n_nd}")
        for r in records:
            if r["role"] == "PRIMARY_LEAKAGE" and r["status"] != "IDENTICAL":
                print(f"  MISMATCH k0a={r['k0a']} field={r['field']} status={r['status']} ({r['note']})")
        sys.exit(0 if ok else 1)

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    scratch_v3 = SCRATCH / "c1n04_v3"
    scratch_v3.mkdir(parents=True, exist_ok=True)

    # Historical header build (sim/c3_emergent_spin2.cpp:15)
    bin_hist = scratch_v3 / "c3_emergent_spin2_hist"
    hist_cmd = ["g++", "-O3", "-std=c++17", str(SRC_CPP), "-o", str(bin_hist)]
    comp_hist = subprocess.run(hist_cmd, capture_output=True, text=True, timeout=120)
    if comp_hist.returncode != 0:
        print(f"ERROR: historical compile failed:\n{comp_hist.stderr}", file=sys.stderr)
        sys.exit(2)

    run_hist = subprocess.run([str(bin_hist)], capture_output=True, text=True, timeout=120)
    if run_hist.returncode != 0:
        print(f"ERROR: historical run failed:\n{run_hist.stderr}", file=sys.stderr)
        sys.exit(2)

    stdout_hist = run_hist.stdout
    stdout_path = scratch_v3 / "c3_hist_stdout.txt"
    stdout_path.write_text(stdout_hist, encoding="utf-8")
    sha_hist = hashlib.sha256(stdout_hist.encode("utf-8")).hexdigest()

    # Cross-check build with Makefile CXXFLAGS
    bin_mk = scratch_v3 / "c3_emergent_spin2_makefile_flags"
    mk_cmd = [
        "g++", "-O3", "-std=c++17", "-Wall", "-Wextra",
        "-Wno-unused-variable", "-Wno-unused-but-set-variable", "-Wno-unused-parameter",
        str(SRC_CPP), "-o", str(bin_mk),
    ]
    comp_mk = subprocess.run(mk_cmd, capture_output=True, text=True, timeout=120)
    assert comp_mk.returncode == 0, comp_mk.stderr
    run_mk = subprocess.run([str(bin_mk)], capture_output=True, text=True, timeout=120)
    assert run_mk.returncode == 0, run_mk.stderr
    sha_mk = hashlib.sha256(run_mk.stdout.encode("utf-8")).hexdigest()
    flags_match = (sha_hist == sha_mk)

    # SHA-256 of unmodified source file
    src_sha = hashlib.sha256(SRC_CPP.read_bytes()).hexdigest()
    comp_line, comp_full = get_compiler_version()

    stdout_rows = parse_stdout_packet_table(stdout_hist)
    records, all_primary_identical = compare_tables(stdout_rows, doc_rows)

    # Write comparison.csv
    csv_path = OUT_DIR / "comparison.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["k0a", "field", "role", "stdout_raw", "doc_raw", "status", "note"], lineterminator="\n")
        w.writeheader()
        w.writerows(records)

    # Write historical_run_meta.txt
    meta_lines = [
        "# V3: Unmodified Historical sim/c3_emergent_spin2.cpp Compilation, Execution, and Comparison",
        f"source_file: sim/c3_emergent_spin2.cpp",
        f"source_sha256: {src_sha}",
        f"compiler_summary: {comp_line}",
        f"python_version: {sys.version.splitlines()[0]}",
        f"historical_flags: g++ -O3 -std=c++17",
        f"historical_exit_code: {run_hist.returncode}",
        f"historical_stdout_bytes: {len(stdout_hist.encode('utf-8'))}",
        f"historical_stdout_sha256: {sha_hist}",
        f"makefile_flags_cross_check_sha256: {sha_mk}",
        f"historical_vs_makefile_byte_identical: {flags_match}",
        f"scratch_stdout_path: $LAB_SCRATCH/c1n04_v3/c3_hist_stdout.txt",
        f"document_compared: docs/Faza_C3_Weinberg_Witten_i_Emergentni_Spin2.md:149-156",
        f"primary_leakage_fields_checked: 8",
        f"primary_leakage_all_identical: {all_primary_identical}",
        "",
        "## Printed TEST C3-2 lines (exact stdout excerpt):",
    ]
    for line in stdout_hist.splitlines():
        if "k0*a =" in line:
            meta_lines.append(line)
    meta_lines.append("")
    meta_lines.append("## Printed TEST C3-1A mode lines (exact stdout excerpt, for V4 cross-check):")
    for line in stdout_hist.splitlines():
        if "mode " in line or "evals =" in line:
            meta_lines.append(line)

    (OUT_DIR / "historical_run_meta.txt").write_text("\n".join(meta_lines) + "\n", encoding="utf-8")

    print(f"V3 historical run complete: stdout_sha256={sha_hist}")
    print(f"  primary_leakage_all_identical={all_primary_identical} (8/8 fields)")
    print(f"  makefile_flags_byte_identical={flags_match}")
    print(f"  wrote {OUT_DIR / 'historical_run_meta.txt'}")
    print(f"  wrote {csv_path}")
    sys.exit(0 if all_primary_identical else 1)


if __name__ == "__main__":
    main()
