#!/usr/bin/env python3
"""check_r25: machine check of the D2 r25 / D1 r18 edits (rules K0-K8 of the sealed PREREG P4, K9-K10 and the
K0/K5 extensions of the sealed amendment PREREG_REV1).

Usage (from the repository root, standard library only):
  python3 -I -B check_r25.py --base-report B --base-register B [--root .] [--report R] [--register G]
                             [--coverage C] [--d2report D] [--write-coverage OUT]
Exit 0 and 'RESULT: PASS' only if every rule passes.
"""
import argparse, csv, hashlib, io, json, os, re, sys

R1, R2 = "t1221-0eef92", "t1222-5d975e"
ALLOWED_IDS = {R1, R2, "t1221-9da2ce", "t1222-1f7457"}
EVIDENCE = {
    "research/track-b/B4k-krein-index/reexec-step3c-t1221-0eef92/REPORT.md": "16f8d7e2926dabe42094a789577dec41913a526c2fd05bc7ba5fee365cf13495",
    "data/lab/b4k/reexec_step3c-t1221-0eef92/verdicts.csv": "ae5dc885587d06bd636310c357de33e43a7be439bfe7c2622561f147e82d483e",
    "data/lab/b4k/reexec_step3c-t1221-0eef92/cmp_bracket.txt": "52cf94428431bd2b6733cf43395eadc9ed5426adb8b7b468dc75821f0b8d43c0",
    "data/lab/b4k/reexec_step3c-t1221-0eef92/cmp_summary.txt": "f45d4c6ef2bd03fe2ca238a453e9e66a6868c5ec3f8b26e19f92f94676c28b32",
    "research/track-b/B4k-krein-index/reexec-step3c-b-t1222-5d975e/REPORT.md": "52e27d92f952e94d815da5f4c5eec7150f4e5ebe61d4b248bff624788727d694",
    "data/lab/b4k/reexec_step3c_b-t1222-5d975e/verdicts.csv": "98bd6db4575ab03883553f881816f238df08d13e2b6670e612928b06c341aa2a",
    "data/lab/b4k/reexec_step3c_b-t1222-5d975e/cmp_bracket.txt": "82f89520c1f32f74b6a96153518d83bf3fa424e17bcf0103afc5aec8665b1d82",
    "data/lab/b4k/reexec_step3c_b-t1222-5d975e/cmp_summary.txt": "24256305f642138b6d922fd64b7eadd21e159348b803e0efa7c542c1fe86f4b5",
    "data/lab/b4k/reexec_step3c_b-t1222-5d975e/runs.json": "28b7a02c0baa5351775cd5d4cba50da711b4791370577843ce398e88d3f10725",
    "data/lab/b4k/step3c/bracket.csv": "a7b6b9d57b300d570342949399074c30cc9a1497702601393540c565e755e86d",
    "data/lab/b4k/step3c/summary.txt": "01f4b516bbf8172665c2ef070aa036a3cd589525efef4d4e25eb1885afb86bd2",
}
BASE_REPORT_SHA = "5ce6df7ba3c0cc4fb72203b62360b80c744cf4551c0cba7feb9bedab540a11d4"
BASE_REGISTER_SHA = "65b1d02d4ad682eae5eba6c4433db3cbfcd5147f923fd72a97619bc429bd485c"
# PREREG_REV1 A2: SHA-256 of the pre-edit report with its single G3 line replaced by MASK (see recon_bases_r25.py).
MASKED_BASE_REPORT_SHA = "9659ac4650889155d747d2d273c46a71093d25b4180f052024c1a61ed413cb9d"
MASK = "| G3 | <masked> |"
LABELS = ["ESTABLISHED", "MODEL_ASSUMPTION", "DERIVATION", "CONDITIONAL_CONSTRUCTION", "NUMERICAL_OBSERVATION",
          "HYPOTHESIS", "OPEN_QUESTION"]
FORBIDDEN = ["G3 stays open for (0.30, 0.1, 60)", "combined verdict", "combined governing verdict", "promoted",
             "peer-reviewed", "release-cleared", "continuum stability is", "is stable", "dgeev was re-run",
             "`dgeev` was re-run", "cluster-correspondence premise is addressed", "premise is now addressed"]
# declared literals (PREREG P4 K3): reason in comment
DECLARED = set(range(0, 26)) | {135, 2026, -8, 10.4, 10.5}  # small counts/section/row/revision/item numbers; PR #135 (task statement); year; exponent of 10^{-8}; section numbers 10.4, 10.5
NUM_RE = re.compile(r"(?<![\w.\-−])([−+-]?)(\d+(?:\.\d+)?(?:e[−-]?\d+)?)(?![\w])")
ID_RE = re.compile(r"\bt\d{4}-[0-9a-f]{6}\b")
PATH_RE = re.compile(r"`((?:research|data|sim|docs|publication)/[^`\s]*)`")


def sha_file(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def num(sign, body):
    v = float(body.replace("−", "-"))
    return -v if sign in ("-", "−") else v


def numbers(text):
    t = ID_RE.sub(" ", text)
    t = re.sub(r"`[0-9a-f]{8}…`", " ", t)  # SHA-256 prefixes
    t = re.sub(r"\b\d{4}-\d{2}-\d{2}\b", " ", t)  # dates
    return [num(m.group(1), m.group(2)) for m in NUM_RE.finditer(t)]


def read_csv(p):
    return list(csv.DictReader(open(p, newline="")))


def value_set(root, base_register):
    vals = set(float(x) for x in DECLARED)
    srcs = ["data/lab/b4k/step3c/bracket.csv", "data/lab/b4k/reexec_step3c-t1221-0eef92/verdicts.csv",
            "data/lab/b4k/reexec_step3c_b-t1222-5d975e/verdicts.csv",
            "data/lab/b4k/reexec_step3c-t1221-0eef92/cmp_bracket.txt",
            "data/lab/b4k/reexec_step3c_b-t1222-5d975e/cmp_bracket.txt",
            "data/lab/b4k/reexec_step3c_b-t1222-5d975e/stdout_B.txt"]
    for s in srcs:
        for v in numbers(open(os.path.join(root, s)).read()):
            vals.add(v)
    for r in read_csv(os.path.join(root, "data/lab/b4k/step3c/bracket.csv")):
        for k in ("lam_lo", "lam_hi"):
            vals.add(round(float(r[k]) * 1e8, 6))  # mantissa of the $[a, b]\times10^{-8}$ display
    for s in ["data/lab/b4k/reexec_step3c-t1221-0eef92/runs.json", "data/lab/b4k/reexec_step3c_b-t1222-5d975e/runs.json"]:
        for ph in json.load(open(os.path.join(root, s))):
            for k in ("wall_seconds", "cap_seconds"):
                if k in ph:
                    vals.add(float(ph[k]))
    for l in base_register.split("\n"):
        if l.startswith("| B4K-30 |") or l.startswith("| B4K-31 |"):
            vals.update(numbers(l))
    return vals


def coverage(root):
    """PREREG P3 rules R1-R4 -> list of dict rows."""
    v1 = [r for r in read_csv(os.path.join(root, "data/lab/b4k/reexec_step3c-t1221-0eef92/verdicts.csv")) if r["item"] != "OVERALL"]
    v2 = [r for r in read_csv(os.path.join(root, "data/lab/b4k/reexec_step3c_b-t1222-5d975e/verdicts.csv")) if r["item"] != "OVERALL"]
    code = lambda r: r["item"].split()[0]
    cb1 = open(os.path.join(root, "data/lab/b4k/reexec_step3c-t1221-0eef92/cmp_bracket.txt")).read()
    cs1 = open(os.path.join(root, "data/lab/b4k/reexec_step3c-t1221-0eef92/cmp_summary.txt")).read()
    cb2 = open(os.path.join(root, "data/lab/b4k/reexec_step3c_b-t1222-5d975e/cmp_bracket.txt")).read()
    cs2 = open(os.path.join(root, "data/lab/b4k/reexec_step3c_b-t1222-5d975e/cmp_summary.txt")).read()
    out = []
    for r in v1:
        c, s = code(r), r["setting"]
        row = {"item": c, "setting": s, "t1221_result": r["result"], "t1222_result": "", "covering_record": "",
               "coverage": "", "parts": ""}
        m = [q for q in v2 if code(q) == c and q["setting"] == s]
        if m:
            row["t1222_result"] = m[0]["result"]
        if r["result"] == "IDENTICAL":
            row["covering_record"], row["coverage"] = R1, "IDENTICAL (single record)"
        elif m and m[0]["result"] == "IDENTICAL" and m[0]["reference"] == r["reference"]:
            row["covering_record"], row["coverage"] = R2, "IDENTICAL (single record)"
        elif c == "C2" and s == "all":
            parts = []
            a_ok = re.search(r"^row A: IDENTICAL;", cb1, re.M) is not None
            parts.append(("row A", R1 if a_ok else ""))
            b1 = re.search(r"^row B: IDENTICAL;", cb1, re.M) is not None
            b2 = re.search(r"^C2 row B: IDENTICAL; header equal True; non-timing cells differing: none", cb2, re.M) is not None
            b2 = b2 and archive_rowB_equal(root)
            parts.append(("row B", R1 if b1 else (R2 if b2 else "")))
            row["t1222_result"] = row["t1222_result"] or ("IDENTICAL (row B)" if b2 else "")
            fill_parts(row, parts)
        elif c == "C3" and s == "all":
            parts = []
            for n in range(1, 7):
                m1 = re.search(r"^line %d \[[^\]]*\]: (\S+)" % n, cs1, re.M)
                if m1 and m1.group(1) == "IDENTICAL":
                    parts.append(("line %d" % n, R1)); continue
                ok2 = False
                if n == 6 and re.search(r"^C3 line 6: IDENTICAL", cs2, re.M):
                    ref1 = re.search(r"^line 6 .*\n\s+ref: (.*)$", cs1, re.M)
                    ref2 = re.search(r"^C3 line 6: IDENTICAL\n\s+ref: (.*)$", cs2, re.M)
                    ok2 = bool(ref1 and ref2 and ref1.group(1) == ref2.group(1))
                parts.append(("line %d" % n, R2 if ok2 else ""))
            row["t1222_result"] = row["t1222_result"] or ("IDENTICAL (line 6)" if parts[-1][1] == R2 else "")
            fill_parts(row, parts)
        else:
            row["coverage"] = "NOT-DETERMINED"
        out.append(row)
    return out


REC1 = "research/track-b/B4k-krein-index/reexec-step3c-t1221-0eef92/REPORT.md"
REC2 = "research/track-b/B4k-krein-index/reexec-step3c-b-t1222-5d975e/REPORT.md"
# PREREG_REV3 C2: the records' own REPORT §3 rows for the span items, required verbatim
SEC3_1 = ["| C2 `bracket.csv` non-T1 cells | row A IDENTICAL | row B NOT-DETERMINED |",
          "| C3 `summary.txt` after T2 mask | lines 1–5 IDENTICAL | line 6 (BRACKET #B) NOT-DETERMINED |"]
SEC3_2 = ["| Item | Reference (archive) | Re-execution | Result |",
          "| C2 `bracket.csv` row B, all non-T1 cells (header equal) | — | 0 cells differ | IDENTICAL |",
          "| C3 `summary.txt` line 6 after T2 mask | — | equal | IDENTICAL |"]


def section3(text):
    m = re.search(r"^## 3\b.*?(?=^## 4\b)", text, re.M | re.S)
    return m.group(0) if m else ""


def coverage_primary(root):
    """PREREG_REV3 C2: governing derivation from the four authorized files only (both verdicts.csv, both REPORT §3)."""
    v1 = [r for r in read_csv(os.path.join(root, "data/lab/b4k/reexec_step3c-t1221-0eef92/verdicts.csv")) if r["item"] != "OVERALL"]
    v2 = [r for r in read_csv(os.path.join(root, "data/lab/b4k/reexec_step3c_b-t1222-5d975e/verdicts.csv")) if r["item"] != "OVERALL"]
    s1, s2 = section3(open(os.path.join(root, REC1)).read()), section3(open(os.path.join(root, REC2)).read())
    sec_ok = all(x in s1 for x in SEC3_1) and all(x in s2 for x in SEC3_2)
    code = lambda r: r["item"].split()[0]
    find2 = lambda c, prefix: [q for q in v2 if code(q) == c and q["setting"] == "B" and q["item"].startswith(prefix)]
    out = []
    for r in v1:
        c, s = code(r), r["setting"]
        row = {"item": c, "setting": s, "t1221_result": r["result"], "t1222_result": "", "covering_record": "",
               "coverage": "", "parts": ""}
        m = [q for q in v2 if code(q) == c and q["setting"] == s]
        if m:
            row["t1222_result"] = m[0]["result"]
        if r["result"] == "IDENTICAL":
            row["covering_record"], row["coverage"] = R1, "IDENTICAL (single record)"
        elif m and m[0]["result"] == "IDENTICAL" and m[0]["reference"] == r["reference"]:
            row["covering_record"], row["coverage"] = R2, "IDENTICAL (single record)"
        elif c in ("C2", "C3") and s == "all":
            obs = r["observed"].split(" / ")
            if c == "C2":
                names = ["row %s" % x for x in r["reference"].replace("rows ", "").split(",")] if r["reference"] == "rows A,B" else []
                later = ("row B", find2("C2", "C2 bracket.csv row B "))
            else:
                mn = re.match(r"(\d+) lines$", r["reference"])
                names = ["line %d" % n for n in range(1, int(mn.group(1)) + 1)] if mn else []
                later = ("line %s" % len(names), find2("C3", "C3 summary.txt line %d " % len(names)))
            parts = []
            if len(names) != len(obs) or not names:
                parts = [("unparsed", "")]
            for nm, o in zip(names, obs):
                if o == "IDENTICAL" and sec_ok:
                    parts.append((nm, R1))
                elif nm == later[0] and later[1] and later[1][0]["result"] == "IDENTICAL" and sec_ok:
                    parts.append((nm, R2))
                else:
                    parts.append((nm, ""))
            if parts and parts[-1][1] == R2:
                row["t1222_result"] = "IDENTICAL (%s)" % parts[-1][0]
            fill_parts(row, parts)
        else:
            row["coverage"] = "NOT-DETERMINED"
        out.append(row)
    return out


def fill_parts(row, parts):
    row["parts"] = "; ".join("%s:%s" % (p, rec or "NONE") for p, rec in parts)
    if all(rec for _, rec in parts):
        row["covering_record"] = "+".join(sorted(set(rec for _, rec in parts)))
        row["coverage"] = "IDENTICAL per part (composition)"
    else:
        row["coverage"] = "NOT-DETERMINED"


T1 = {"seconds_lo", "seconds_hi"}


def archive_rowB_equal(root):
    a = {r["setting"]: r for r in read_csv(os.path.join(root, "data/lab/b4k/step3c/bracket.csv"))}
    b = {r["setting"]: r for r in read_csv(os.path.join(root, "data/lab/b4k/reexec_step3c_b-t1222-5d975e/bracket.csv"))}
    if "B" not in a or "B" not in b or list(a["B"]) != list(b["B"]):
        return False
    return all(a["B"][k] == b["B"][k] for k in a["B"] if k not in T1)


def cov_csv(rows):
    s = io.StringIO()
    w = csv.DictWriter(s, fieldnames=["item", "setting", "t1221_result", "t1222_result", "covering_record", "coverage", "parts"],
                       lineterminator="\n")
    w.writeheader(); w.writerows(rows)
    return s.getvalue()


sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from k9_r25 import k9_k10, mask_g3  # noqa: E402  (revision 1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--report", default="publication/2026-12/TECHNICAL_REPORT.md")
    ap.add_argument("--register", default="publication/2026-12/CLAIMS_REGISTER.md")
    ap.add_argument("--base-report", required=True)
    ap.add_argument("--base-register", required=True)
    ap.add_argument("--coverage", default="data/lab/d2_report/r25_s10-t1222-1f7457/coverage.csv")
    ap.add_argument("--d2report", default="docs/lab/D2_R25_REPORT.md")
    ap.add_argument("--write-coverage")
    ap.add_argument("--print-masked-hash", metavar="EXACT_BASE")
    if "--print-masked-hash" in sys.argv:
        q = sys.argv[sys.argv.index("--print-masked-hash") + 1]
        print(hashlib.sha256(mask_g3(open(q).read()).encode()).hexdigest())
        return 0
    a = ap.parse_args()
    root = a.root
    P = lambda p: p if os.path.isabs(p) else os.path.join(root, p)
    fails = []
    F = lambda rule, msg: fails.append("FAIL %s: %s" % (rule, msg))

    # K8 evidence hashes
    for p, h in EVIDENCE.items():
        if sha_file(os.path.join(root, p)) != h:
            F("K8", "evidence file changed: " + p)
    # PREREG_REV3 C2: the governing coverage comes from the four authorized files only; the cmp-based derivation
    # is a supplementary consistency check (K6p)
    cov = coverage_primary(root)
    cov_supp = coverage(root)
    if cov != cov_supp:
        diff = [(p["item"], p["setting"]) for p, q in zip(cov, cov_supp) if p != q] or ["row count"]
        F("K6", "K6p primary coverage (verdicts.csv + REPORT §3) differs from the supplementary cmp-based coverage: %s" % diff)
    if any(r["coverage"] == "NOT-DETERMINED" and r["item"] in ("C2", "C3") for r in cov) and \
            not all(x in section3(open(os.path.join(root, REC1)).read()) for x in SEC3_1):
        F("K6", "K6p t1221-0eef92 REPORT §3 lacks its verbatim C2/C3 rows")
    if a.write_coverage:
        open(a.write_coverage, "w").write(cov_csv(cov))
    # K0 base hashes
    base_mode = "exact" if sha_file(a.base_report) == BASE_REPORT_SHA else ""
    if not base_mode:
        if hashlib.sha256(mask_g3(open(a.base_report).read()).encode()).hexdigest() == MASKED_BASE_REPORT_SHA:
            base_mode = "G3-masked"
        else:
            F("K0", "base report hash differs from PREREG P1 (exact) and from PREREG_REV1 A2 (G3-masked)")
    if sha_file(a.base_register) != BASE_REGISTER_SHA:
        F("K0", "base register hash differs from PREREG P1")
    br = open(a.base_report).read().split("\n")
    bg_text = open(a.base_register).read()
    bg = bg_text.split("\n")
    rp = open(P(a.report)).read().split("\n")
    rg_text = open(P(a.register)).read()
    rg = rg_text.split("\n")

    # K1 report diff confinement
    units = {}
    if len(rp) != len(br) + 1:
        F("K1", "report must have exactly one inserted line (got %+d)" % (len(rp) - len(br)))
    else:
        iu = [i for i, l in enumerate(rp) if l.startswith("| U10-23 |")]
        i22 = [i for i, l in enumerate(br) if l.startswith("| U10-22 |")]
        if len(iu) != 1 or len(i22) != 1 or iu[0] != i22[0] + 1:
            F("K1", "U10-23 must be inserted directly after U10-22")
        else:
            rp_wo = rp[:iu[0]] + rp[iu[0] + 1:]
            units["U-23"] = rp[iu[0]]
            for i, (x, y) in enumerate(zip(br, rp_wo)):
                if x == y:
                    continue
                if i == 18 and y.startswith(x) and len(y) > len(x):
                    units["U-H"] = y[len(x):]
                elif x.startswith("| G3 |") and y.startswith("| G3 |"):
                    units["U-G3"] = y
                else:
                    F("K1", "report line %d changed outside the pre-registered units: %s" % (i + 1, x[:60]))
    for u in ("U-H", "U-G3", "U-23"):
        if u not in units:
            F("K1", "unit %s missing or not changed" % u)

    # K2 register diff confinement
    anchor = "## D1 r17 revision note"
    ia = [i for i, l in enumerate(rg) if l.startswith(anchor)]
    ja = [i for i, l in enumerate(bg) if l.startswith(anchor)]
    reg_units = {}
    if len(ia) != 1 or len(ja) != 1:
        F("K2", "r17 anchor not unique")
    else:
        ins = rg[ja[0]:ia[0]]
        if rg[:ja[0]] != bg[:ja[0]]:
            F("K2", "register changed above the r18 revision note")
        if not any(l.startswith("## D1 r18 revision note") for l in ins) or any(l.startswith("| ") for l in ins):
            F("K2", "inserted block is not a D1 r18 revision note")
        reg_units["U-RN"] = "\n".join(ins)
        rest_new, rest_old = rg[ia[0]:], bg[ja[0]:]
        if rest_old[-1] == "":
            rest_old = rest_old[:-1]
        if rest_new[:len(rest_old)] != rest_old:
            F("K2", "register changed between the r17 note and EOF (base lines must be kept)")
        app = rest_new[len(rest_old):]
        rows = [l for l in app if l.startswith("| r18/")]
        hdr = [l for l in app if l.startswith("### Per-entry notes, r18:")]
        ids = sorted(l.split("|")[1].strip() for l in rows)
        if len(hdr) != 1 or ids != ["r18/B4K-30", "r18/B4K-31"]:
            F("K2", "appended r18 section must hold exactly rows r18/B4K-30 and r18/B4K-31 (got %s)" % ids)
        for l in app:
            if l.startswith("| ") and not (l.startswith("| r18/") or l.startswith("| Item |")):
                F("K2", "unexpected appended table row: " + l[:60])
        for l in rows:
            reg_units[l.split("|")[1].strip()] = l
    # K7 main-table rows unchanged
    entry = re.compile(r"^\| [A-Z0-9]+-[0-9]+[a-z]? \|")
    old_rows = [l for l in bg if entry.match(l)]
    new_rows = [l for l in rg if entry.match(l)]
    if old_rows != new_rows:
        F("K7", "register entry rows changed (Claim/Kind/Scope/Source/Status/Reviews or order)")
    kinds = {}
    for l in new_rows:
        c = [x.strip() for x in l.split("|")]
        if len(c) > 7:
            kinds.setdefault(c[1], (c[3], c[6]))
    for u, t in units.items():
        for m in re.finditer(r"\[reg: ([A-Z0-9-]+); ([A-Z_]+); ([A-Z-]+)\]", t):
            if kinds.get(m.group(1)) != (m.group(2), m.group(3)):
                F("K7", "%s cites %s as %s/%s; register says %s" % (u, m.group(1), m.group(2), m.group(3), kinds.get(m.group(1))))

    allu = dict(units); allu.update(reg_units)
    # K3 numbers, ids, paths
    vals = value_set(root, bg_text)
    for u, t in allu.items():
        for v in numbers(t):
            if not any(abs(v - w) <= 1e-12 * max(1.0, abs(w)) for w in vals):
                F("K3", "%s: number %r not in the committed-value set" % (u, v))
        for i in ID_RE.findall(t):
            if i not in ALLOWED_IDS:
                F("K3", "%s: record id %s not allowed" % (u, i))
        for p in PATH_RE.findall(t):
            q = p.split()[0]
            if not os.path.exists(os.path.join(root, q.rstrip("/"))):
                F("K3", "%s: path does not exist: %s" % (u, q))
    # K4 verdict attribution and required disclosures
    ov1 = [r for r in read_csv(os.path.join(root, "data/lab/b4k/reexec_step3c-t1221-0eef92/verdicts.csv")) if r["item"] == "OVERALL"][0]
    ov2 = [r for r in read_csv(os.path.join(root, "data/lab/b4k/reexec_step3c_b-t1222-5d975e/verdicts.csv")) if r["item"] == "OVERALL"][0]
    c1 = dict(re.findall(r"(IDENTICAL|DIFFERS|NOT-DETERMINED) (\d+)", ov1["note"]))
    c2 = dict(re.findall(r"(IDENTICAL|DIFFERS|NOT-DETERMINED) (\d+)", ov2["note"]))
    g3 = units.get("U-G3", "")
    i1, i2, i3 = g3.find("Record " + R1), g3.find("Record " + R2), g3.find("Per the item-by-item")
    s1 = [g3[i1:i2]] if 0 <= i1 < i2 else []
    s2 = [g3[i2:i3]] if 0 <= i2 < i3 else []
    if not s1 or "**%s (operational)**" % ov1["result"] not in s1[0] or "REPRODUCED" in s1[0]:
        F("K4", "G3: %s governing verdict not kept as **%s (operational)** in its own sentence" % (R1, ov1["result"]))
    if not s2 or "**%s**" % ov2["result"] not in s2[0] or "NOT-DETERMINED (operational)" in s2[0]:
        F("K4", "G3: %s governing verdict not reported as **%s**" % (R2, ov2["result"]))
    exp1 = "%s items IDENTICAL, %s DIFFERS and %s NOT-DETERMINED" % (c1.get("IDENTICAL"), c1.get("DIFFERS"), c1.get("NOT-DETERMINED"))
    exp2 = "%s items IDENTICAL, %s DIFFERS and %s NOT-DETERMINED" % (c2.get("IDENTICAL"), c2.get("DIFFERS", "0"), c2.get("NOT-DETERMINED", "0"))
    if exp1 not in g3 or exp2 not in g3:
        F("K4", "G3: counts differ from the OVERALL rows (%s / %s)" % (exp1, exp2))
    arch = {r["setting"]: r for r in read_csv(os.path.join(root, "data/lab/b4k/step3c/bracket.csv"))}["B"]
    req = ["(0.30, 0.1, 60)", "`n_neg` %s/%s" % (arch["n_neg_lo"], arch["n_neg_hi"]),
           "`sign detQ` −1/+%s" % arch["signdetQ_hi"] if arch["signdetQ_lo"] == "-1" else "SIGNMISMATCH",
           arch["outcome"], "$[%s, %s]\\times10^{-8}$" % ("%.6f" % (float(arch["lam_lo"]) * 1e8), "%.6f" % (float(arch["lam_hi"]) * 1e8)),
           "%s for the frozen `dgeev` modulus %s" % (arch["dgeev_vs_location"], arch["dgeev_mag"]),
           "`KILL_S` raised from 570 to 1500 s", "outer cap 1620 s", "%s/%s s in the archive" % (arch["seconds_lo"], arch["seconds_hi"]),
           "714.7/721.9 s in " + R2, "frozen step-3b inputs and were not re-run",
           "review record was not in this task's authoring snapshot of 2026-12-22",  # PREREG_REV2 B3 (F3)
           "cluster-correspondence premise of B4K-32/B4K-33 is not addressed", "t1221-9da2ce"]
    for r in req:
        if r not in g3:
            F("K4", "G3 lacks required text: " + r)
    for u in ("U-H", "U-RN"):  # PREREG_REV2 B3 (F3)
        if "was not in this task's authoring snapshot of 2026-12-22" not in allu.get(u, ""):
            F("K4", "%s lacks the dated authoring-snapshot phrase" % u)
    for u, t in allu.items():
        for f in FORBIDDEN + ["absent from this snapshot", "not in this snapshot"]:  # PREREG_REV2 B3 (F3)
            if f in t:
                F("K4", "%s contains forbidden phrase: %s" % (u, f))
    if "REPRODUCED-WITHIN-TOLERANCE" not in units.get("U-H", "") or "NOT-DETERMINED (operational) stays of record" not in units.get("U-H", ""):
        F("K4", "header must report both governing verdicts")
    # K5 labels and scope phrase
    for u, t in allu.items():
        if u == "U-RN":  # PREREG_REV1 A3: no longer exempt; one label per bold-lead paragraph
            paras = [p for p in t.split("\n") if p.startswith("**")]
            if not paras:
                F("K5", "U-RN: no bold-lead paragraph found")
            for p in paras:
                pl = re.findall(r"\*\*\[([A-Za-z_]+)\]\*\*", p)
                if len(pl) != 1 or pl[0] not in LABELS:
                    F("K5", "U-RN paragraph '%s' needs exactly one allowed label (got %s)" % (p[:40], pl))
            labs = ["NUMERICAL_OBSERVATION"]
        elif u.startswith("r18/"):
            labs = re.findall(r"\*\*Reproduction-record note \(([A-Z_]+),", t)
        else:
            labs = re.findall(r"\*\*\[([A-Za-z_]+)\]\*\*", t)
        if len(labs) != 1 or labs[0] not in LABELS:
            F("K5", "%s: needs exactly one allowed label (got %s)" % (u, labs))
        if "recorded host and toolchain" not in t:
            F("K5", "%s: lacks the N3 scope phrase 'recorded host and toolchain'" % u)
    # K6 coverage
    remaining = [r for r in cov if r["coverage"] == "NOT-DETERMINED"]
    if len(cov) != 18:
        F("K6", "expected 18 original items, got %d" % len(cov))
    try:
        committed = open(P(a.coverage)).read()
        if committed != cov_csv(cov):
            F("K6", "committed coverage.csv differs from the recomputed coverage")
    except FileNotFoundError:
        F("K6", "coverage.csv missing")
    if remaining:
        names = ", ".join("%s %s" % (r["item"], r["setting"]) for r in remaining)
        if names not in g3:
            F("K6", "G3 must list remaining NOT-DETERMINED items: " + names)
    elif "no original item remains NOT-DETERMINED" not in g3 or "none remains NOT-DETERMINED" not in units.get("U-23", ""):
        F("K6", "G3/U10-23 must state that no original item remains NOT-DETERMINED")
    n1 = sum(1 for r in cov if r["covering_record"] == R1)
    n2 = sum(1 for r in cov if r["covering_record"] == R2)
    nc = sum(1 for r in cov if "composition" in r["coverage"])
    if "12 by %s" % R1 not in g3 or n1 != 12 or "4 (I5–I8 at" not in g3 or n2 != 4 or nc != 2:
        F("K6", "G3 split 12/4/2 does not match the recomputed coverage (%d/%d/%d)" % (n1, n2, nc))
    try:
        d2 = open(P(a.d2report)).read()
        for r in cov:
            pat = "| %s | %s | %s | %s | %s |" % (r["item"], r["setting"], r["t1221_result"], r["covering_record"] or "—", r["coverage"])
            if pat not in d2:
                F("K6", "D2_R25_REPORT composition table lacks row: " + pat)
    except FileNotFoundError:
        F("K6", "D2_R25_REPORT.md missing")

    # K9 field-bound values and verdicts; K10 paths anywhere (PREREG_REV1 A3)
    # PREREG_REV2 B1: the unchanged r18 per-entry header line is also checked by K9/K10 (not by K5)
    k9u = dict(allu)
    hdr18 = [l for l in rg if l.startswith("### Per-entry notes, r18:")]
    if len(hdr18) != 1:
        F("K9", "r18 per-entry header line not found exactly once")
    else:
        k9u["r18/header"] = hdr18[0]
    k9_k10(root, k9u, bg_text, cov, F)
    print("report base mode: %s" % (base_mode or "REJECTED"))
    for f in fails:
        print(f)
    print("units checked: %s" % ", ".join(sorted(allu)))
    print("coverage: %d items; by %s %d, by %s %d, by composition %d, NOT-DETERMINED %d"
          % (len(cov), R1, n1, R2, n2, nc, len(remaining)))
    print("RESULT: %s (%d failures; rules K0-K10)" % ("FAIL" if fails else "PASS", len(fails)))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
