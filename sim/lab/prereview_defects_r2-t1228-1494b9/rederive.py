#!/usr/bin/env python3
"""Independent re-derivations for the pre-review defects ledger r2 (task t1228-1494b9, PREREG Q4).

Shares no code with sim/lab/b2b1_xverify-t1228-a581a6/ (not read, imported or run).

R-B1   : nine archived Q(r<20) samples (TEST 2 of data/lab/b1/original.txt) and every case of
         data/lab/b1/timeseries.csv; per-sample relative change d = 100|Q/Q0 - 1|, strict d < 0.003.
R-RANGE: minima of omega over valid rows of data/lab/b2_lowp.csv and data/lab/b2_subnormal.csv.
R-EXPL : Levin-Rubakov arXiv:1010.0030v1 TeX (path given by --lr-tex, a scratch copy): extracts the
         equations labelled 4+, 11, 12 and checks E/C = 4 pi phi_1 symbolically by exact arithmetic.

Usage: python3 -I rederive.py --root . --out <dir> [--original <path>] [--lr-tex <path>]
Writes b1_samples.csv, b1_dense.csv, range_minima.csv, lr_check.txt into --out.
"""
import argparse, csv, hashlib, math, re, sys
from fractions import Fraction
from pathlib import Path

BOUND = 0.003  # percent, historical bound, strict "<"
SAMPLE_RE = re.compile(r"^\s*t\s*=\s*([0-9.]+)\s*\|.*?Q\(r<20\)\s*=\s*([0-9.]+)\s*\|")


def parse_original(path):
    rows, in_test2 = [], False
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if line.startswith("=== TEST 2"):
            in_test2 = True
            continue
        if in_test2 and line.startswith("==="):
            break
        m = SAMPLE_RE.match(line) if in_test2 else None
        if m:
            rows.append((m.group(1), m.group(2)))
    return rows


def b1_samples(path):
    raw = parse_original(path)
    if len(raw) != 9:
        sys.exit("expected 9 TEST 2 samples, found %d" % len(raw))
    q0 = float(raw[0][1])
    out = []
    for t, q in raw:
        d = 100.0 * abs(float(q) / q0 - 1.0)
        out.append({"t": t, "Q_r_lt_20_printed": q, "rel_change_pct": "%.10f" % d,
                    "below_0.003pct": int(d < BOUND)})
    return out


def b1_dense(path):
    cases = {}
    with open(path, encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            cases.setdefault(r["case"], []).append((float(r["t"]), float(r["core_charge"])))
    out = []
    for case, series in cases.items():
        q0 = series[0][1]
        d = [(t, 100.0 * abs(q / q0 - 1.0)) for t, q in series]
        below = [t for t, x in d if x < BOUND]
        mx = max(x for _, x in d)
        tmax = min(t for t, x in d if x == mx)
        above = [t for t, x in d if x >= BOUND]
        out.append({"case": case, "n_rows": len(d), "n_below": len(below),
                    "n_below_t_gt_0": sum(1 for t in below if t > 0),
                    "first_t_at_or_above": ("%g" % above[0]) if above else "",
                    "last_t_at_or_above": ("%g" % above[-1]) if above else "",
                    "t_end": "%g" % d[-1][0], "endpoint_pct": "%.10f" % d[-1][1],
                    "endpoint_below": int(d[-1][1] < BOUND),
                    "max_pct": "%.10f" % mx, "t_of_max": "%g" % tmax})
    return out


def range_minima(root):
    out = []
    for name in ("data/lab/b2_lowp.csv", "data/lab/b2_subnormal.csv"):
        with open(root / name, encoding="utf-8") as fh:
            rows = list(csv.DictReader(fh))
        col = [c for c in rows[0] if c == "omega"][0]
        valid = [r for r in rows if r.get("valid", "1") == "1"]
        w = [float(r[col]) for r in valid]
        out.append({"file": name, "n_rows": len(rows), "n_valid": len(valid),
                    "min_omega_valid": repr(min(w)), "max_omega_valid": repr(max(w))})
    return out


def lr_check(tex_path):
    if not tex_path or not Path(tex_path).is_file():
        return "LR-TEX-MISSING: R-EXPL not re-derived\n", False
    b = Path(tex_path).read_bytes()
    t = b.decode("latin-1")
    lines = [f"lr_tex_sha256 {hashlib.sha256(b).hexdigest()}"]
    # equation numbering: count numbered display lines of equation/eqnarray environments in order
    env = re.compile(r"\\(be|bea)\b(.*?)\\(ee|eea)\b", re.S)
    n, numbers = 0, {}
    body_start = t.find("\\begin{document}")  # skip the \newcommand{\be}... macro definitions
    for m in env.finditer(t, body_start if body_start >= 0 else 0):
        body = m.group(2)
        rows = body.split("\\\\") if m.group(1) == "bea" else [body]
        for row in rows:
            if "\\nonumber" in row:
                continue
            n += 1
            lab = re.search(r"\\label\{([^}]*)\}", row)
            if lab:
                numbers[lab.group(1)] = n
    for k in ("3", "4X", "4+", "11", "12"):
        lines.append(f"label {k} -> equation ({numbers.get(k)})")
    for k, pat in (("4+", r"R&=&\s*\\frac\{\\sqrt Q\}\s*\{\\sqrt\{2\} \\phi_1\}"),
                   ("11", r"E &=& 2 \\sqrt\{2\} \\pi \\phi_1 \\sqrt Q"),
                   ("12", r"C &=& \\phi_1 R = \\sqrt \{\\frac\{Q\}\{2\}\}")):
        lines.append(f"pattern {k} found {bool(re.search(pat, t))}")
    exact = "are exact in the large-$Q$ limit" in t
    lines.append(f"sentence 'are exact in the large-$Q$ limit' found {exact}")
    # E/C with E = 2 sqrt2 pi phi1 sqrt Q, C = sqrt(Q/2): E/C = 2 sqrt2 pi phi1 * sqrt2 = 4 pi phi1.
    # exact check in units of pi*phi1: (E/C)^2 / (pi phi1)^2 = (8 Q) / (Q/2) = 16 -> E/C = 4 pi phi1 (both positive)
    ratio_sq = Fraction(8) / Fraction(1, 2)
    lines.append(f"(E/C)^2/(pi phi1)^2 = {ratio_sq} -> E/C = {int(math.isqrt(int(ratio_sq)))} pi phi1")
    ok = exact and ratio_sq == 16 and all("found True" in x for x in lines if x.startswith("pattern"))
    lines.append("R-EXPL " + ("CONFIRMED: large-Q formulas imply E = 4 pi phi1 C; source restricts them to the large-Q limit"
                              if ok else "NOT CONFIRMED"))
    return "\n".join(lines) + "\n", ok


def write_csv(path, rows):
    with open(path, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--out", required=True)
    ap.add_argument("--original", default=None)
    ap.add_argument("--lr-tex", default=None)
    a = ap.parse_args()
    root, out = Path(a.root), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    lr_txt, lr_ok = lr_check(a.lr_tex)
    if a.lr_tex and not lr_ok:  # r1 (ADDENDUM A4): fail closed before writing anything
        sys.stderr.write(lr_txt)
        sys.exit("R-EXPL FAILED: --lr-tex missing or not confirmed; no output written")
    s = b1_samples(a.original or root / "data/lab/b1/original.txt")
    write_csv(out / "b1_samples.csv", s)
    dense = b1_dense(root / "data/lab/b1/timeseries.csv")
    write_csv(out / "b1_dense.csv", dense)
    write_csv(out / "range_minima.csv", range_minima(root))
    if a.lr_tex:  # without --lr-tex (controls.py imports only the B1 functions) lr_check.txt is not touched
        (out / "lr_check.txt").write_text(lr_txt, encoding="utf-8")
    below = [r["t"] for r in s if r["below_0.003pct"]]
    mx = max(s, key=lambda r: float(r["rel_change_pct"]))
    print("B1 archived: times below 0.003%%: %s (count %d; t>0: %d); max %.8f%% at t=%s"
          % (",".join(below), len(below), sum(1 for t in below if float(t) > 0), float(mx["rel_change_pct"]), mx["t"]))


if __name__ == "__main__":
    main()
