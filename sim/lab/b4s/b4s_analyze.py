"""B4s analyzer (python3 stdlib only).  Applies the PRE-REGISTERED decision rule mechanically and writes
verdicts.csv and controls.txt.
Usage: python3 -I sim/lab/b4s/b4s_analyze.py <out_dir> <raw_controls>
       python3 -I sim/lab/b4s/b4s_analyze.py --validate <out_dir>
  <out_dir>      directory with spectrum_summary.csv, spectrum_supplementary_h005.csv, background.csv,
                 top_eigenvalues.csv (e.g. data/lab/b4s)
  <raw_controls> raw C3/C4 output written by run_all.sh (sim/lab/b4s/build/controls_raw.txt; deleted after the run)
  --validate     only check that the data files are complete (r2) and have the expected schema (r3); write nothing;
                 exit 0 if complete, 2 otherwise.
Must be run from the repository root (it reads the merged B2 artifact data/lab/b2_refine.csv, read-only).  The
environment variable B4S_B2REF overrides that path; it exists only so that run_r2_checks.sh can test the assembly-failure
path on a corrupted copy.

r2 (review finding B4S-R1-01): the expected (omega, l, h, r_max) keys are HARD-CODED from the pre-registration
(REPORT §1.1) instead of being derived from the rows present.  Every data file must contain every expected key exactly
once and no other key, and the raw C3/C4 output must contain every expected control line, otherwise the analyzer exits
with status 2 BEFORE writing anything.  Thresholds, settings and the decision rule are unchanged.

r3 (review finding B4S-R2-01):
  (i)   every data file must have EXACTLY the hard-coded column header (schema check), so a missing, extra, renamed or
        reordered column is rejected before any output is assembled;
  (ii)  every expected C3 line must carry its complete setting (h, r_max, N = r_max/h - 1, l) and every expected C4 line
        its complete setting (model, omega, l, h, r_max, N, seed, T, dt), with finite numbers;
  (iii) the B2 reference file must exist and contain the columns used;
  (iv)  both outputs are assembled completely in memory; any exception during assembly exits 2; only then are both files
        published (written to temporary files in <out_dir> and renamed into place).  A run that fails validation or
        assembly creates no new verdicts.csv / controls.txt and leaves no temporary file in <out_dir>.  Files that already
        exist in <out_dir> are not deleted.
The scientific rule (THR, TOL, SETTINGS, strict/tolerance clause) is unchanged.
"""
import csv
import io
import math
import os
import re
import sys

VALIDATE_ONLY = len(sys.argv) > 1 and sys.argv[1] == "--validate"
if VALIDATE_ONLY:
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    OUT, RAW = sys.argv[2], None
else:
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    OUT, RAW = sys.argv[1], sys.argv[2]
B2REF = "data/lab/b2_refine.csv"   # merged B2 artifact, read-only (for the l=0 VK-sign comparison)
# r3: test-only override, used by run_r2_checks.sh to exercise the assembly-failure path with a corrupted COPY
B2REF = os.environ.get("B4S_B2REF", B2REF)
THR = 1e-3          # pre-registered growth threshold
TOL = 1e-6          # pre-registered absolute tolerance for "does not increase under refinement"
SETTINGS = [(0.2, 40.0), (0.1, 40.0), (0.2, 60.0), (0.1, 60.0)]
FINEST = (0.1, 60.0)
# ---- expected coverage (pre-registered; REPORT §1.1).  Not derived from the data.
OMEGAS = (0.30, 0.474, 0.70, 0.90)
LS = (0, 1, 2)
SUPP_SETTING = (0.05, 40.0)
EXP_SPEC = {(w, l) + s for w in OMEGAS for l in LS for s in SETTINGS}
EXP_SUPP = {(w, l) + SUPP_SETTING for w in OMEGAS for l in LS}
EXP_BG = {(w,) + s for w in OMEGAS for s in SETTINGS + [SUPP_SETTING]} | {(0.47403, 0.1, 40.0), (0.47403, 0.05, 40.0)}
EXP_TOP_RANKS = {"0", "1", "2", "3", "4", "5", "z0", "z1", "z2", "z3"}
EXP_C3 = {(h, R, l) for (h, R) in ((0.2, 40.0), (0.1, 40.0), (0.1, 60.0)) for l in (0, 1)}
EXP_C4 = {("mfls", 0.474, 0, 1), ("mfls", 0.474, 0, 2), ("mfls", 0.474, 0, 3), ("mfls", 0.474, 1, 1),
          ("mfls", 0.474, 2, 1), ("kg", 0.0, 0, 1)}
# r3: complete control settings as pre-registered / as run by run_all.sh (not only the identifying keys).
#   C3 line: (h, r_max, N, l) with N = r_max/h - 1;  C4 line: (model, omega, l, h, r_max, N, seed, T, dt)
EXP_C3_FULL = {(h, R, int(round(R / h)) - 1, l) for (h, R, l) in EXP_C3}
EXP_C4_FULL = {("mfls", 0.474, l, 0.2, 40.0, 199, s, 2000.0, 0.01) for (l, s) in ((0, 1), (0, 2), (0, 3), (1, 1), (2, 1))}
EXP_C4_FULL |= {("kg", 0.0, 0, 0.1, 40.0, 399, 1, 6.0, 0.002)}
assert {(m, w, l, s) for (m, w, l, _h, _R, _N, s, _T, _dt) in EXP_C4_FULL} == EXP_C4
# r3: exact expected column headers (schema), as printed by b4s_spectral.cpp (bg / spec header lines) and run_all.sh
SPEC_HEADER = ["omega", "l", "h", "r_max", "N", "dim", "max_re", "im_at_max_re", "spurious_floor", "eps_normA",
               "zero1_abs", "zero2_abs", "third_abs", "symmode_resid_all", "symmode_resid_rlt_half", "loc_frac_rlt_half",
               "evec_resid", "n_neg_K", "n_neg_K_below_m1e-8", "minK", "minK2", "minK3", "c1_neg_abs", "c1_neg_rel",
               "c1_conj", "bg_newton_res", "bg_Q", "bg_C", "dgeev_s"]
BG_HEADER = ["omega", "h", "r_max", "N", "p_shoot", "newton_it", "newton_res", "nodeless", "f0", "sigma0", "Q", "C",
             "E_virial_4piC", "dQ_domega_same_grid", "max_fprime_grid", "min_sigmaprime_grid", "sigma0_lt_omega"]
TOP_HEADER = ["omega", "l", "h", "r_max", "rank", "re", "im"]
B2_COLS = ("omega", "valid", "dQ_domega_local")
# numeric columns: everything that enters the verdicts or controls.txt as a number (r3: all used spectrum columns)
NUMERIC_SPEC_COLS = ("max_re", "spurious_floor", "eps_normA", "loc_frac_rlt_half", "minK", "zero1_abs",
                     "c1_neg_abs", "c1_neg_rel", "c1_conj", "n_neg_K_below_m1e-8",
                     "zero2_abs", "third_abs", "minK2")
# printed in controls.txt but legitimately 'nan' for l=2 (no symmetry mode): must parse as a float, may be nan
PARSE_SPEC_COLS = ("symmode_resid_all", "symmode_resid_rlt_half")
NUMERIC_BG_COLS = ("Q", "C", "newton_res", "dQ_domega_same_grid", "N", "nodeless", "f0", "sigma0", "E_virial_4piC",
                   "max_fprime_grid", "min_sigmaprime_grid", "sigma0_lt_omega")


def load(path):
    with open(path) as fh:
        return list(csv.DictReader(fh))


def rk(x):
    return round(float(x), 6)


errors = []


def check_keys(name, rows, keyf, expected):
    seen = {}
    for i, r in enumerate(rows):
        try:
            k = keyf(r)
        except (KeyError, TypeError, ValueError) as e:
            errors.append("%s: unparsable row %d (%s)" % (name, i + 2, e))
            continue
        seen[k] = seen.get(k, 0) + 1
    missing = sorted(expected - set(seen))
    extra = sorted(set(seen) - expected)
    dup = sorted(k for k, c in seen.items() if c > 1)
    if missing:
        errors.append("%s: %d expected key(s) missing, e.g. %s" % (name, len(missing), missing[:4]))
    if extra:
        errors.append("%s: %d unexpected key(s), e.g. %s" % (name, len(extra), extra[:4]))
    if dup:
        errors.append("%s: %d duplicated key(s), e.g. %s" % (name, len(dup), dup[:4]))


def check_numeric(name, rows, cols, allow_nan=False):
    for i, r in enumerate(rows):
        for c in cols:
            try:
                v = float(r[c])
            except (KeyError, TypeError, ValueError):
                errors.append("%s row %d: column %s missing or non-numeric" % (name, i + 2, c))
                continue
            if not math.isfinite(v) and not (allow_nan and math.isnan(v)):
                errors.append("%s row %d: column %s not finite (%s)" % (name, i + 2, c, r[c]))


def safe_load(name, header):
    """Load a data file; r3: require exactly the expected column header and a full field count in every row."""
    p = os.path.join(OUT, name)
    if not os.path.isfile(p):
        errors.append("%s: file missing" % name)
        return []
    with open(p) as fh:
        rd = csv.DictReader(fh)
        out = list(rd)
        got = list(rd.fieldnames or [])
    if got != header:
        miss = [c for c in header if c not in got]
        extra = [c for c in got if c not in header]
        errors.append("%s: column header differs from the expected schema (missing %s, unexpected %s%s)" % (
            name, miss, extra, "; order differs" if not miss and not extra else ""))
    for i, r in enumerate(out):
        if None in r or any(v is None for v in r.values()):
            errors.append("%s row %d: field count differs from the header" % (name, i + 2))
    return out


key = lambda r: (rk(r["omega"]), int(r["l"]), rk(r["h"]), rk(r["r_max"]))
rows = safe_load("spectrum_summary.csv", SPEC_HEADER)
supp = safe_load("spectrum_supplementary_h005.csv", SPEC_HEADER)
bgs = safe_load("background.csv", BG_HEADER)
tops = safe_load("top_eigenvalues.csv", TOP_HEADER)
check_keys("spectrum_summary.csv", rows, key, EXP_SPEC)
check_keys("spectrum_supplementary_h005.csv", supp, key, EXP_SUPP)
check_keys("background.csv", bgs, lambda r: (rk(r["omega"]), rk(r["h"]), rk(r["r_max"])), EXP_BG)
check_keys("top_eigenvalues.csv", tops, lambda r: key(r) + (r["rank"],),
           {k + (q,) for k in EXP_SPEC for q in EXP_TOP_RANKS})
check_numeric("spectrum_summary.csv", rows, NUMERIC_SPEC_COLS)
check_numeric("spectrum_supplementary_h005.csv", supp, NUMERIC_SPEC_COLS)
check_numeric("spectrum_summary.csv", rows, PARSE_SPEC_COLS, allow_nan=True)
check_numeric("spectrum_supplementary_h005.csv", supp, PARSE_SPEC_COLS, allow_nan=True)
check_numeric("background.csv", bgs, NUMERIC_BG_COLS)
check_numeric("top_eigenvalues.csv", tops, ("re", "im"))
NUM = r"(\S+)"
C3_RE = re.compile(r"C3 KG h=(\S+) r_max=(\S+) N=(\d+) l=(\d) .*mu_min\(dsyev\)=" + NUM + r" .*sqrt\(-mu_min\)=" + NUM +
                   r"\s+pipeline_maxRe\(dgeev\)=" + NUM + r"\s+rel_diff=(\S+)")
C4_RE = re.compile(r"C4 model=(\S+) omega=(\S+) l=(\d) h=(\S+) r_max=(\S+) N=(\d+) seed=(\d+) T=(\S+) dt=(\S+)"
                   r"\s+fitted_growth\[T/2,T\]=(\S+)\s+fitted_growth\[0,T\]=(\S+)")
if RAW is not None:
    if not os.path.isfile(RAW):
        errors.append("raw controls file missing: %s" % RAW)
    else:
        c3, c4 = [], []
        with open(RAW) as fh:
            for line in fh:
                if line.startswith("C3"):
                    m = C3_RE.match(line)
                    if not m:
                        errors.append("raw C3 line not parsable: %s" % line.strip()[:80])
                        continue
                    try:
                        c3.append((rk(m.group(1)), rk(m.group(2)), int(m.group(3)), int(m.group(4))))
                        if not all(math.isfinite(float(m.group(k))) for k in (5, 6, 7)):
                            errors.append("raw C3 line with a non-finite value: %s" % line.strip()[:80])
                        if int(m.group(4)) == 0 and not math.isfinite(float(m.group(8))):
                            errors.append("raw C3 l=0 line without finite rel_diff: %s" % line.strip()[:80])
                    except ValueError as e:
                        errors.append("raw C3 line with a bad number (%s): %s" % (e, line.strip()[:80]))
                elif line.startswith("C4"):
                    m = C4_RE.match(line)
                    if not m:
                        errors.append("raw C4 line not parsable: %s" % line.strip()[:80])
                        continue
                    try:
                        c4.append((m.group(1), rk(m.group(2)), int(m.group(3)), rk(m.group(4)), rk(m.group(5)),
                                   int(m.group(6)), int(m.group(7)), rk(m.group(8)), rk(m.group(9))))
                        if not (math.isfinite(float(m.group(10))) and math.isfinite(float(m.group(11)))):
                            errors.append("raw C4 line without finite fit: %s" % line.strip()[:80])
                    except ValueError as e:
                        errors.append("raw C4 line with a bad number (%s): %s" % (e, line.strip()[:80]))
        for nm, got, exp in (("C3", c3, EXP_C3_FULL), ("C4", c4, EXP_C4_FULL)):
            if sorted(got) != sorted(exp):
                errors.append("raw %s lines do not match the complete pre-registered settings: missing %s, unexpected %s%s"
                              % (nm, sorted(set(exp) - set(got)), sorted(set(got) - set(exp)),
                                 "; duplicated lines" if len(got) != len(set(got)) else ""))
    if not os.path.isfile(B2REF):
        errors.append("B2 reference file missing (run from the repository root): %s" % B2REF)
    else:
        with open(B2REF) as fh:
            b2h = csv.DictReader(fh).fieldnames or []
        if any(c not in b2h for c in B2_COLS):
            errors.append("B2 reference file lacks columns %s" % [c for c in B2_COLS if c not in b2h])
if errors:
    sys.stderr.write("B4S ANALYZER VALIDATION FAILED (%d problem(s)); nothing written:\n" % len(errors))
    for e in errors[:30]:
        sys.stderr.write("  " + e + "\n")
    sys.exit(2)
if VALIDATE_ONLY:
    print("validation OK: %d spectrum rows, %d supplementary rows, %d background rows, %d top-eigenvalue rows" % (
        len(rows), len(supp), len(bgs), len(tops)))
    sys.exit(0)


def assemble():
    """Compute the verdicts and both output texts in memory (r3).  Returns (ver, verdicts_text, controls_text)."""
    D = {key(r): r for r in rows}
    cells = sorted({(w, l) for w in OMEGAS for l in LS})

    ver = []
    for (w, l) in cells:
        rs = {s: D[(w, l) + s] for s in SETTINGS}
        mre = {s: float(rs[s]["max_re"]) for s in SETTINGS}
        loc = {s: float(rs[s]["loc_frac_rlt_half"]) for s in SETTINGS}
        vals = list(mre.values())
        grow = (all(v >= THR for v in vals) and (max(vals) - min(vals)) / max(vals) <= 0.10
                and all(x >= 0.90 for x in loc.values()))
        fin = mre[FINEST] < THR
        inc_tol = any(mre[(0.1, R)] > mre[(0.2, R)] + TOL for R in (40.0, 60.0))
        inc_strict = any(mre[(0.1, R)] > mre[(0.2, R)] for R in (40.0, 60.0))
        nr_tol = fin and not inc_tol
        nr_strict = fin and not inc_strict
        if grow:
            v = "GROWING"
        elif nr_tol and nr_strict:
            v = "NO RESOLVED GROWING MODE"
        else:
            v = "INCONCLUSIVE"   # includes the pre-registered case "tolerance and strict readings disagree"
        v_tol_only = "GROWING" if grow else ("NO RESOLVED GROWING MODE" if nr_tol else "INCONCLUSIVE")
        ver.append(dict(omega=w, l=l,
                        max_re_h02_R40=mre[(0.2, 40.0)], max_re_h01_R40=mre[(0.1, 40.0)],
                        max_re_h02_R60=mre[(0.2, 60.0)], max_re_h01_R60=mre[(0.1, 60.0)],
                        max_floor=max(float(rs[s]["spurious_floor"]) for s in SETTINGS),
                        max_eps_normA=max(float(rs[s]["eps_normA"]) for s in SETTINGS),
                        finest_below_thr=int(fin), increase_tol1e6=int(inc_tol), increase_strict=int(inc_strict),
                        growing_test=int(grow), verdict_preregistered=v, verdict_tolerance_reading_only=v_tol_only,
                        n_neg_K_sig_all_settings="|".join(rs[s]["n_neg_K_below_m1e-8"] for s in SETTINGS),
                        minK_finest=float(rs[FINEST]["minK"])))

    vbuf = io.StringIO()
    # r2: LF line endings (the csv default is CRLF; the archived verdicts.csv has LF), so outputs are byte-comparable
    wr = csv.DictWriter(vbuf, fieldnames=list(ver[0].keys()), lineterminator="\n")
    wr.writeheader()
    for v in ver:
        wr.writerow(v)

    L = []
    P = L.append
    P("B4s controls summary (generated by sim/lab/b4s/b4s_analyze.py from runs of sim/lab/b4s/b4s_spectral.cpp)")
    P("")
    P("== Background validation (own solver: RK4 shooting guess + Newton on the same 4th-order grid) ==")
    P("omega h r_max N newton_res nodeless f0 sigma0 Q C E=4piC dQ/domega(same grid) max_f'(grid) min_sigma'(grid) sigma0<omega")
    for b in bgs:
        P("%s %s %s %s %s %s %s %s %s %s %s %s %s %s %s" % (
            b["omega"], b["h"], b["r_max"], b["N"], b["newton_res"], b["nodeless"], b["f0"], b["sigma0"], b["Q"], b["C"],
            b["E_virial_4piC"], b["dQ_domega_same_grid"], b["max_fprime_grid"], b["min_sigmaprime_grid"],
            b["sigma0_lt_omega"]))
    P("B2 reference at omega=0.47403 (B2 report table 5.1): f0=0.469424 sigma0=0.142212 Q=63.11520 E=43.65772")
    P("")
    P("== l=0 comparison with B2 VK-sign observations (B2 refine sample, nearest valid points; read-only) ==")
    b2 = [r for r in load(B2REF) if r["valid"] == "1"]
    for w in sorted({float(b["omega"]) for b in bgs if b["omega"] != "0.474030"}):
        near = sorted(b2, key=lambda r: abs(float(r["omega"]) - w))[:2]
        mine = [b for b in bgs if abs(float(b["omega"]) - w) < 1e-9 and b["h"] == "0.1000" and b["r_max"] == "60.0"]
        v = [x for x in ver if abs(x["omega"] - w) < 1e-9 and x["l"] == 0]
        P("omega=%.3f  B4s dQ/domega (h=0.1,r_max=60) = %s ; B2 nearest valid: %s ; B4s l=0 verdict: %s (tolerance-only: %s)" % (
            w, mine[0]["dQ_domega_same_grid"] if mine else "n/a",
            "; ".join("omega=%s dQ/domega_local=%s" % (r["omega"], r["dQ_domega_local"]) for r in near) if near else "none in range",
            v[0]["verdict_preregistered"] if v else "n/a", v[0]["verdict_tolerance_reading_only"] if v else "n/a"))
    P("")
    P("== C1 Hamiltonian spectral symmetry (max over all eigenvalues of distance to nearest -lambda / conj(lambda)) ==")
    P("omega l h r_max  c1_neg_abs  c1_neg_rel(/spectral radius)  c1_conj_abs  eps*||A||_1")
    all_rows = rows + supp
    for r in all_rows:
        P("%s %s %s %s  %s  %s  %s  %s" % (r["omega"], r["l"], r["h"], r["r_max"], r["c1_neg_abs"], r["c1_neg_rel"],
                                            r["c1_conj"], r["eps_normA"]))
    P("C1 max c1_neg_abs over all %d runs: %.3e ; max c1_neg_rel: %.3e ; max c1_conj: %.3e" % (
        len(all_rows), max(float(r["c1_neg_abs"]) for r in all_rows), max(float(r["c1_neg_rel"]) for r in all_rows),
        max(float(r["c1_conj"]) for r in all_rows)))
    P("")
    P("== C2 symmetry zero modes: three smallest |lambda| of the companion spectrum; analytic-mode residual ||K X||/||X|| ==")
    P("(l=0: phase mode X=(0, sqrt2 r f, 0); l=1: translation X=(sqrt2 r f', 0, r sigma'); resid_all includes the r_max node,"
      " resid_rlt_half only rows with r < r_max/2)")
    P("omega l h r_max  |lam|_1  |lam|_2  |lam|_3  resid_all  resid_rlt_half  minK  minK2")
    for r in all_rows:
        if int(r["l"]) <= 1:
            P("%s %s %s %s  %s  %s  %s  %s  %s  %s  %s" % (r["omega"], r["l"], r["h"], r["r_max"], r["zero1_abs"],
                                                         r["zero2_abs"], r["third_abs"], r["symmode_resid_all"],
                                                         r["symmode_resid_rlt_half"], r["minK"], r["minK2"]))
    P("")
    P("== C3 / C4 raw output ==")
    with open(RAW) as fh:
        for line in fh:
            P(line.rstrip("\n"))
    P("")
    P("== Pre-registered verdicts (THR=1e-3, refinement tolerance 1e-6; strict reading also applied) ==")
    for v in ver:
        P("omega=%.3f l=%d  maxRe[(0.2,40),(0.1,40),(0.2,60),(0.1,60)] = %.3e %.3e %.3e %.3e  floor<=%.2e  "
          "inc_tol=%d inc_strict=%d  -> %s   (tolerance-reading-only: %s)" % (
              v["omega"], v["l"], v["max_re_h02_R40"], v["max_re_h01_R40"], v["max_re_h02_R60"], v["max_re_h01_R60"],
              v["max_floor"], v["increase_tol1e6"], v["increase_strict"], v["verdict_preregistered"],
              v["verdict_tolerance_reading_only"]))
    P("")
    P("== Supplementary h=0.05, r_max=40 (not used in verdicts) ==")
    for r in supp:
        P("omega=%s l=%s max_re=%s floor=%s |lam|_1=%s minK=%s n_neg_K_sig=%s" % (
            r["omega"], r["l"], r["max_re"], r["spurious_floor"], r["zero1_abs"], r["minK"], r["n_neg_K_below_m1e-8"]))
    return ver, vbuf.getvalue(), "\n".join(L) + "\n"


try:
    ver, VERDICTS_TEXT, CONTROLS_TEXT = assemble()
except Exception as e:  # r3: any failure while assembling the outputs -> nothing is published
    sys.stderr.write("B4S ANALYZER ASSEMBLY FAILED (%s: %s); nothing written\n" % (type(e).__name__, e))
    sys.exit(2)

# r3: publish both outputs only after both were assembled; temporary files are renamed into place
tmp_v = os.path.join(OUT, ".verdicts.csv.tmp")
tmp_c = os.path.join(OUT, ".controls.txt.tmp")
try:
    with open(tmp_v, "w", newline="") as fh:
        fh.write(VERDICTS_TEXT)
    with open(tmp_c, "w") as fh:
        fh.write(CONTROLS_TEXT)
    os.replace(tmp_v, os.path.join(OUT, "verdicts.csv"))
    os.replace(tmp_c, os.path.join(OUT, "controls.txt"))
finally:
    for t in (tmp_v, tmp_c):
        if os.path.exists(t):
            os.remove(t)
print("verdicts:")
for v in ver:
    print("  omega=%.3f l=%d %s (tol-only: %s)" % (v["omega"], v["l"], v["verdict_preregistered"],
                                                 v["verdict_tolerance_reading_only"]))
