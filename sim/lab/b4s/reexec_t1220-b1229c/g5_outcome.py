"""Task t1220-547d47 (continuation of t1220-b1229c), revision 2: G5 outcome label, read from the COMMITTED comparison
files only (cmp_A.txt, cmp_B.txt). It recomputes nothing and changes no pre-registered rule. It only maps the
categories that compare.py already assigned under PREREG.md section 3 onto the three task labels.

Label mapping (written in this docstring before the script was first run, which is author-attested; restated in
REPORT.md section 9.2):
  A run "reproduces the verdict-relevant fields" iff its comparison file shows
    (a) all 12 R1 cell lines IDENTICAL (six fields per cell: verdict_preregistered, verdict_tolerance_reading_only,
        finest_below_thr, increase_tol1e6, increase_strict, growing_test), and
        CATEGORY_BINDING=BINDING-VERDICTS-REPRODUCED;
    (b) CATEGORY_PHYSICS=PHYSICS-REPRODUCED (R2a-R2d);
    (c) GROWING_THRESHOLD=NOT CROSSED.
  G5-CLOSED-VERDICT-FIELDS : the pinned run B and run A both reproduce (a)-(c).
  G5-PARTIAL               : at least one of (a), (b), (c) holds for at least one run, but the CLOSED condition fails.
  G5-OPEN                  : a comparison file is missing or INCOMPLETE, or no item holds in any run.
R3 fields (rounding-level strings, byte identity) are reported but never enter the label.

Revision 3 (task t1220-abd466, review finding R7 of t1220-547d47): input validation only, the mapping is unchanged.
A comparison file is MALFORMED, and the label is then G5-OPEN, unless
  * its R1 section (from the line "== R1" to the next "== " header) consists only of cell lines
    "omega=<w> l=<l>  IDENTICAL|MOVED ...", and
  * the set of (w, l) keys is exactly the Cartesian product {0.300, 0.474, 0.700, 0.900} x {0, 1, 2}, each key exactly
    once (12 lines; no duplicate, no missing and no extra cell), and
  * each of CATEGORY_BINDING, CATEGORY_PHYSICS, GROWING_THRESHOLD, B4S14_MOVEMENT occurs exactly once.
For well-formed inputs the output is unchanged byte for byte.
stdlib only. Usage (from the repository root):
  python3 -I sim/lab/b4s/reexec_t1220-b1229c/g5_outcome.py [<dir, default data/lab/b4s/reexec-t1220-b1229c>]
"""
import os
import re
import sys

D = sys.argv[1] if len(sys.argv) > 1 else "data/lab/b4s/reexec-t1220-b1229c"
RUNS = (("B", "pinned VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1, 4 omega jobs concurrent"),
        ("A", "LAPACK threads unpinned, 4 omega jobs concurrent"))


def read(run):
    p = os.path.join(D, "cmp_%s.txt" % run)
    if not os.path.isfile(p):
        return None
    with open(p) as fh:
        return fh.read()


OMEGAS = ("0.300", "0.474", "0.700", "0.900")
LS = ("0", "1", "2")
REQUIRED = {(w, l) for w in OMEGAS for l in LS}
KEYS = ("CATEGORY_BINDING", "CATEGORY_PHYSICS", "GROWING_THRESHOLD", "B4S14_MOVEMENT")
CELL = re.compile(r"^omega=(\d\.\d{3}) l=(\d)  (IDENTICAL|MOVED)\b")


def validate(txt):
    """Return the list of structural problems of one comparison file (empty list = well formed)."""
    lines = txt.splitlines()
    starts = [i for i, ln in enumerate(lines) if ln.startswith("== R1")]
    if len(starts) != 1:
        return ["R1 section header found %d times (need 1)" % len(starts)]
    sec = []
    for ln in lines[starts[0] + 1:]:
        if ln.startswith("== "):
            break
        if ln.strip():
            sec.append(ln)
    probs, keys = [], []
    for ln in sec:
        m = CELL.match(ln)
        if m:
            keys.append((m.group(1), m.group(2)))
        else:
            probs.append("non-cell line in R1 section: %r" % ln[:60])
    dup = sorted({k for k in keys if keys.count(k) > 1})
    if dup:
        probs.append("duplicate R1 cells: %s" % ", ".join("omega=%s l=%s" % k for k in dup))
    miss = sorted(REQUIRED - set(keys))
    if miss:
        probs.append("missing R1 cells: %s" % ", ".join("omega=%s l=%s" % k for k in miss))
    extra = sorted(set(keys) - REQUIRED)
    if extra:
        probs.append("unexpected R1 cells: %s" % ", ".join("omega=%s l=%s" % k for k in extra))
    for k in KEYS:
        n = len(re.findall(r"^%s=" % k, txt, re.M))
        if n != 1:
            probs.append("%s occurs %d times (need 1)" % (k, n))
    return probs


def score(txt):
    probs = validate(txt)
    kv = dict(re.findall(r"^(CATEGORY_BINDING|CATEGORY_PHYSICS|GROWING_THRESHOLD|B4S14_MOVEMENT)=(.*)$", txt, re.M))
    cells = re.findall(r"^omega=(\d\.\d{3}) l=(\d)  (IDENTICAL|MOVED)\b", txt, re.M)
    r3 = re.findall(r"^(max_re string-identical: .*|l=0 zero1_abs string-identical: .*|top_eigenvalues rows identical: .*)$",
                    txt, re.M)
    a = (not probs and len(cells) == 12 and all(c[2] == "IDENTICAL" for c in cells)
         and kv.get("CATEGORY_BINDING") == "BINDING-VERDICTS-REPRODUCED")
    b = not probs and kv.get("CATEGORY_PHYSICS") == "PHYSICS-REPRODUCED"
    c = not probs and kv.get("GROWING_THRESHOLD") == "NOT CROSSED"
    incomplete = bool(probs) or "INCOMPLETE" in kv.get("CATEGORY_BINDING", "INCOMPLETE")
    return dict(kv=kv, n_cells=len(cells), n_ident=sum(c_[2] == "IDENTICAL" for c_ in cells), a=a, b=b, c=c,
                incomplete=incomplete, r3=r3, probs=probs)


res = {}
for run, ctx in RUNS:
    t = read(run)
    res[run] = None if t is None else score(t)

print("# G5 outcome, read from the committed comparison files only (post hoc label mapping; PREREG.md section 3 unchanged)")
for run, ctx in RUNS:
    s = res[run]
    if s is None:
        print("run_%s: comparison file MISSING" % run)
        continue
    if s["probs"]:
        print("run_%s: comparison file MALFORMED -> G5-OPEN: %s" % (run, "; ".join(s["probs"])))
        continue
    print("run_%s (%s): R1 IDENTICAL %d/%d; %s; %s; GROWING_THRESHOLD=%s; B4S14_MOVEMENT=%s" % (
        run, ctx, s["n_ident"], s["n_cells"], s["kv"].get("CATEGORY_BINDING"), s["kv"].get("CATEGORY_PHYSICS"),
        s["kv"].get("GROWING_THRESHOLD"), s["kv"].get("B4S14_MOVEMENT")))
    print("run_%s items: (a) binding six fields x 12 cells %s; (b) physics R2a-R2d %s; (c) threshold %s" % (
        run, *("REPRODUCED" if s[k] else "NOT REPRODUCED" for k in ("a", "b", "c"))))
    for line in s["r3"]:
        print("run_%s R3 descriptive (outside the label): %s" % (run, line))

if any(s is None or s["incomplete"] for s in res.values()):
    label = "G5-OPEN"
elif all(s["a"] and s["b"] and s["c"] for s in res.values()):
    label = "G5-CLOSED-VERDICT-FIELDS"
elif any(s["a"] or s["b"] or s["c"] for s in res.values()):
    label = "G5-PARTIAL"
else:
    label = "G5-OPEN"
print("SCOPE=archived r0 (data/lab/b4s/) vs run_B (pinned) and run_A (unpinned); one rerun per context; this host and "
      "toolchain (toolchain.txt); omega in {0.30, 0.474, 0.70, 0.90}; rules PREREG.md section 3 R1, R2; "
      "no bit-reproducibility claimed")
print("G5_OUTCOME=%s" % label)
