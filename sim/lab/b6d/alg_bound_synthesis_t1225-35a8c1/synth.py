#!/usr/bin/env python3
"""B6d algebraic-error closure synthesis (t1225-35a8c1).

Implements the sealed PREREG (research/track-b/B6d-two-body-solver-control/
alg-bound-synthesis-t1225-35a8c1/PREREG.md): cell extraction (sec. 1), margin
(sec. 2), status (sec. 3), re-check (sec. 4) and wording extraction (sec. 5.1).
Independent code: imports no stage combiner, runs no solver. Exact arithmetic
via fractions.Fraction on committed decimal strings.

Usage:  python3 -I synth.py ROOT OUTDIR
"""
import csv, io, os, re, sys
from fractions import Fraction as F

B_STAR = F("8.464364e-3")          # largest certified B_tot (S1), pp
DRAFTS = ["TECHNICAL_REPORT.md", "CLAIMS_REGISTER.md"]
WORD_FILES = ["TECHNICAL_REPORT.md", "CLAIMS_REGISTER.md", "POPULAR_SCIENCE_ARTICLE.md"]
PUB = "publication/2026-12"

# sec. 3.1: committed sources of the five certificates
CERT_SRC = {
    ("data/lab/b6d/stage2b/verdict.csv", 28): "P1",
    ("data/lab/b6d/stage2b/verdict.csv", 34): "S1",
    ("data/lab/b6d/stage2/verdict.csv", 110): "S2",
    ("data/lab/b6d/stage2/verdict.csv", 123): "S3",
    ("data/lab/b6d/stage2/verdict.csv", 195): "S4",
}
CERT_REC = {
    "P1": ("data/lab/b6d/alg_bound-t1224-4a0c60/bounds.csv", "P1 G_ref R0=24 bc=two"),
    "S2": ("data/lab/b6d/alg_bound_s2-t1225-03ddfb/bounds.csv", "S2"),
    "S4": ("data/lab/b6d/alg_bound_s2-t1225-03ddfb/bounds.csv", "S4"),
    "S3": ("data/lab/b6d/alg_bound_s3-t1225-91c627/bounds.csv", "S3"),
    "S1": ("data/lab/b6d/alg_bound_s4b-t1225-a6a97b/bounds.csv", "S1"),
}
CERT_KEY = {"P1": ("G_ref", "24", "two", "X3"), "S1": ("G_h16", "24", "two", "X3"),
            "S2": ("G_h32", "36", "origin", "X2"), "S3": ("G_h32", "36", "origin", "X3"),
            "S4": ("G_r52", "36", "origin", "X1")}
# Deviation D1 (informational column only, no status change): test labels of
# stage2/verdict.csv and stage2c/rescore.csv are signed X-1 of the bound
# quantities (a3 <-> X1, b <-> X2, c and c2 <-> X3); verified by value equality
# of stage2 'test' rows with the 'bound' rows of the same cell.
ALIAS = {"a3": "X1", "b": "X2", "c": "X3", "c2": "X3"}
# certified enclosures in percent, copied from the committed bounds.csv files
# (re-read and checked against those files in recheck(); R5)
CERT_ENC = {"P1": (F("1.9009191"), F("1.9020934")), "S1": (F("1.9178370607"), F("1.9347643117")),
            "S2": (F("1.0888342660"), F("1.0895497512")), "S3": (F("1.8915246672"), F("1.8921509770")),
            "S4": (F("2.0060619631"), F("2.0069394562"))}

W = {
    "W1": r"\bnot bounded\b|\bunbounded\b",
    "W2": r"\bno (rigorous )?(algebraic[- ]error |algebraic |error )?bound\b",
    "W3": r"\bbound on the algebraic\b|\balgebraic[- ]error bound\b|\balgebraic error bound\b",
    "W4": r"supplies no (algebraic )?(error )?bound|not an error bound|is not such a bound|not such a bound",
    "W5": r"\balgebraic (σ |sigma |solver )?error\b|\balgebraic-error\b",
}
CTX = r"B6[Dd]|σ|\bsigma\b|\bSOR\b|G_ref|G_h16|two-centre|stopping"


def rd(path):
    with open(path, encoding="utf-8", newline="") as f:
        return f.read()


def floor_e10(x):
    """round a non-negative Fraction down to 1e-10"""
    n = (x * 10**10).numerator // (x * 10**10).denominator
    return F(n, 10**10)


def fmt(x, nd=10):
    if x is None:
        return ""
    s = f"{float(x):.{nd}f}" if nd else str(x)
    return s


def num(s):
    try:
        return F(s.strip())
    except Exception:
        return None


def margin(v, t):
    if t == 0:
        return abs(v)
    return min(abs(v - t), abs(v + t))


def cited_files(root, log):
    loc_re = re.compile(r"data/lab/b6d/[A-Za-z0-9_./-]*|(?<![A-Za-z0-9_/])(stage2[a-d]?)/[A-Za-z0-9_]+\.csv")
    reg_re = re.compile(r"B6D-\d+")
    cites = {}   # normalized path -> {"lines": set(), "regs": set()}
    for fn in DRAFTS:
        for i, line in enumerate(rd(os.path.join(root, PUB, fn)).splitlines(), 1):
            for m in loc_re.finditer(line):
                p = m.group(0)
                if not p.startswith("data/"):
                    p = "data/lab/b6d/" + p
                p = p.rstrip(".,;:)")
                paths = []
                full = os.path.join(root, p)
                if p.endswith("/") and os.path.isdir(full):
                    paths = [p + q for q in sorted(os.listdir(full)) if q.endswith(".csv")]
                elif os.path.isfile(full):
                    paths = [p]
                else:
                    log.append(f"locator-unresolved {fn}:{i} {p}")
                for q in paths:
                    d = cites.setdefault(q, {"lines": set(), "regs": set()})
                    d["lines"].add(f"{fn.split('_')[0][:4]}:{i}")
                    d["regs"].update(reg_re.findall(line))
    return cites


def build_coverage(root, log):
    cites = cited_files(root, log)
    rows = []
    for p in sorted(cites):
        if not p.endswith(".csv"):
            continue
        d = os.path.dirname(p)
        if not re.fullmatch(r"data/lab/b6d(/stage2[a-d]?)?", d):
            log.append(f"excluded-by-rule (not a stage verdict dir) {p}")
            continue
        txt = rd(os.path.join(root, p))
        lines = txt.splitlines()
        hdr = next(csv.reader([lines[0]]))
        base = os.path.basename(p)
        cite = ";".join(sorted(cites[p]["lines"])), " ".join(sorted(set(cites[p]["regs"]), key=lambda s: int(s[4:])))
        if base == "extrapolation.csv":
            for ln, r in enumerate(csv.reader(lines[1:]), 2):
                rec = dict(zip(hdr, r))
                if (rec.get("step") == "RESULT" and rec.get("admissible") == "1") or rec.get("quantity") == "VERDICT":
                    rows.append(dict(source=p, line=ln, citing_lines=cite[0], citing_regs=cite[1],
                                     grid="joint-limit", R0="24", bc=rec.get("bc", ""), quantity=rec.get("quantity", ""),
                                     value=rec.get("x_inf") or rec.get("step", ""), threshold="", margin_pp="",
                                     status="NOT-APPLICABLE", band="", same_key_as="",
                                     note="joint-limit/extrapolated; input algebraic error not propagated (OPEN_QUESTION)"))
            continue
        if "threshold" not in hdr:
            log.append(f"excluded-by-rule (no threshold column) {p}")
            continue
        for ln, r in enumerate(csv.reader(lines[1:]), 2):
            rec = dict(zip(hdr, r))
            if base == "verdict.csv" and d.endswith("stage2"):
                vs, grid, R0, q, bc, verdict = rec["converged"], rec["grid"], rec["R0"], rec["item"], "origin", rec["value"]
                pct = rec["section"] in ("bound", "F1")
                extra = f"section={rec['section']}; capped={rec['capped']}"
            elif base == "verdict.csv" and d.endswith("stage2b"):
                vs, grid, R0, q, bc, verdict = rec["value"], rec["grid"], rec["R0"], rec["item"], "two", rec["status"]
                pct = True
                extra = f"section={rec['section']}"
                if rec["section"].startswith("Q3"):
                    bc = "|two-origin|"
            elif base == "rescore.csv":
                if rec.get("pass") not in ("0", "1"):
                    # revision 1 (review F3; disclosed deviation D7): log, do not select
                    log.append(f"not a threshold cell under sec. 1.3 (aggregate/non-numeric): {p}:{ln} {','.join(r)}")
                    continue
                vs, grid, R0, q, bc, verdict = rec["value"], rec["label"], rec["R0"], rec["test"], rec["bc"], "pass=" + rec["pass"]
                pct = False
                extra = ""
            else:
                log.append(f"excluded-by-rule (unknown threshold file layout) {p}")
                break
            v, t = num(vs), num(rec["threshold"])
            if v is None or t is None:
                # revision 1 (review F3; disclosed deviation D7): log, do not select
                log.append(f"not a threshold cell under sec. 1.3 (aggregate/non-numeric): {p}:{ln} {','.join(r)[:160]}")
                continue
            if not pct:
                v, t = v * 100, t * 100
            m = floor_e10(margin(v, t))
            cid = CERT_SRC.get((p, ln))
            qk = ALIAS.get(q, q.split("-")[0].split("_")[0])
            same = [k for k, key in CERT_KEY.items() if key == (grid, R0, bc, qk) and k != cid]
            encl = ""
            for k in same:   # informational only (deviation D1): is a decision boundary inside the certified enclosure?
                lo, hi = CERT_ENC[k]
                bnds = [t] if t == 0 else [t, -t]
                inside = any(lo <= b <= hi for b in bnds)
                contains = lo <= v <= hi
                encl += f"{k}:{'no-boundary-in-enclosure' if not inside else 'BOUNDARY-IN-ENCLOSURE'}{'' if contains else ',value-outside-enclosure'} "
            row = dict(source=p, line=ln, citing_lines=cite[0], citing_regs=cite[1], grid=grid, R0=R0, bc=bc,
                       quantity=q, value=fmt(v, 10), threshold=fmt(t, 10), margin_pp=fmt(m, 10),
                       status="", band="", same_key_as=";".join(same), enclosure_if_same_system=encl.strip(),
                       note=f"verdict={verdict}; {extra}".strip("; "))
            if grid in ("ALL", "binding"):
                row["status"] = "AGGREGATE"
            elif grid in ("set", "full-set") or grid.startswith("h-Rich"):
                row["status"] = "NOT-APPLICABLE"
                row["note"] += "; multi-grid/extrapolated quantity"
            elif cid:
                row["status"] = f"CERTIFIED-BELOW-MARGIN ({cid}: {CERT_REC[cid][0]})"
            else:
                row["status"] = "UNCERTIFIED"
                row["band"] = "THIN" if m <= B_STAR else ("MODERATE" if m <= 10 * B_STAR else "WIDE")
            rows.append(row)
    # aggregate notes (sec. 3.4)
    for r in rows:
        if r["status"] != "AGGREGATE":
            continue
        sec = r["note"].split("section=")[-1].split(";")[0]
        cons = [c for c in rows if c["source"] == r["source"] and c["quantity"] == r["quantity"]
                and c["status"] != "AGGREGATE" and c["note"].split("section=")[-1].split(";")[0] in (sec, sec + "-cell")]
        ncert = sum(c["status"].startswith("CERT") for c in cons)
        r["note"] += f"; constituents={len(cons)} certified={ncert}"
    return rows


def recheck(root, cov, reader=None):
    reader = reader or (lambda p: rd(os.path.join(root, p)))
    out = []
    covmap = {(r["source"], r["line"]): r for r in cov}
    for (src, ln), cid in sorted(CERT_SRC.items(), key=lambda kv: kv[1]):
        path, key = CERT_REC[cid]
        rec = None
        for r in csv.DictReader(io.StringIO(reader(path))):
            if r["cell"] == key:
                rec = r
        res = dict(cell=cid, bounds_file=path, verdict_source=f"{src}:{ln}")
        if rec is None:
            res.update(R1="FAIL", R2="FAIL", R3="FAIL", R4="FAIL", finding="bounds row missing")
            out.append(res); continue
        if cid == "P1":
            B, m = F(rec["B_pp"]), F(rec["margin_pp"])
            lo, hi = F(rec["enclosure_X3m1_pct_lo"]), F(rec["enclosure_X3m1_pct_hi"])
            cv, t = rec["committed_value_pct"], F(rec["threshold_pct"])
        else:
            B, m = F(rec["B_tot_pp_rounded_up"]), F(rec["margin_pp_rounded_down"])
            lo, hi = F(rec["enclosure_lo_pct_rounded_down"]), F(rec["enclosure_hi_pct_rounded_up"])
            cv = rec["committed_pct"]
            t = None
        vline = reader(src).splitlines()[ln - 1]
        vr = next(csv.reader([vline]))
        if "stage2b" in src:
            vstr, tstr, st = vr[4], vr[5], vr[6]
        else:
            vstr, tstr, st = vr[5], vr[8], vr[10]
        t = F(tstr) if t is None else t
        above = st in ("EXCEEDED", "CONFIRMED")
        nd = min(len(cv.split(".")[1]) if "." in cv else 0, len(vstr.split(".")[1]) if "." in vstr else 0)
        tol = F(1, 2 * 10**nd)
        r1 = B < m
        r2 = (lo > t) if above else (hi < t)
        r3 = abs(F(cv) - F(vstr)) <= tol and F(tstr) == t
        r4 = rec["verdict"] == "BOUND-BELOW-MARGIN"
        r5 = (lo, hi) == CERT_ENC[cid]
        # independent margin from the verdict row (sec. 2) for comparison
        mind = margin(F(vstr), F(tstr))
        r1b = B < floor_e10(mind)
        res.update(B_tot_pp=rec.get("B_tot_pp_rounded_up") or rec["B_pp"], margin_cert_pp=rec.get("margin_pp_rounded_down") or rec["margin_pp"],
                   margin_indep_pp=fmt(floor_e10(mind)), ratio_B_over_m=f"{float(B / m):.6f}", threshold=tstr,
                   verdict_row_status=st, side="lo>t" if above else "hi<t", enc_lo=str(lo), enc_hi=str(hi),
                   R1="PASS" if r1 else "FAIL", R1b_indep_margin="PASS" if r1b else "FAIL",
                   R2="PASS" if r2 else "FAIL", R3="PASS" if r3 else "FAIL", R4="PASS" if r4 else "FAIL", R5_enc_copy="PASS" if r5 else "FAIL",
                   coverage_status=covmap.get((src, ln), {}).get("status", "MISSING"),
                   finding="" if (r1 and r1b and r2 and r3 and r4 and r5) else "MISMATCH")
        out.append(res)
    return out


def wording(root, log):
    rows = []
    pats = {k: re.compile(v, re.I) for k, v in W.items()}
    ctx = re.compile(CTX, re.I)
    for fn in WORD_FILES:
        for i, line in enumerate(rd(os.path.join(root, PUB, fn)).splitlines(), 1):
            hit = [k for k, p in pats.items() if p.search(line)]
            if not hit:
                continue
            if not ctx.search(line):
                log.append(f"pattern-matched, out of B6d context: {fn}:{i} [{','.join(hit)}]")
                continue
            rows.append(dict(file=fn, line=i, patterns=",".join(hit), excerpt=line.strip()[:400]))
    return rows


def write_csv(path, rows, cols):
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c, "") for c in cols})


COV_COLS = ["source", "line", "citing_lines", "citing_regs", "grid", "R0", "bc", "quantity", "value", "threshold",
            "margin_pp", "status", "band", "same_key_as", "enclosure_if_same_system", "note"]
RC_COLS = ["cell", "bounds_file", "verdict_source", "verdict_row_status", "threshold", "B_tot_pp", "margin_cert_pp",
           "margin_indep_pp", "ratio_B_over_m", "side", "enc_lo", "enc_hi", "R1", "R1b_indep_margin", "R2", "R3", "R4", "R5_enc_copy",
           "coverage_status", "finding"]


INV_COLS = ["file", "line", "patterns", "excerpt", "classification", "register_ids", "proposed_text"]


def build_inventory(matches):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from inventory_spec import ROWS
    spec = {(f, l): (c, r, t) for f, l, c, r, t in ROWS}
    out = []
    for m in matches:
        c, r, t = spec.get((m["file"], m["line"]), ("UNCLASSIFIED", "", ""))
        out.append(dict(m, classification=c, register_ids=r, proposed_text=t))
    return out


def thin_answer(cov):
    mstar = F("2.630142414e-02")
    unc = [r for r in cov if r["status"] == "UNCERTIFIED"]
    le = [r for r in unc if F(r["margin_pp"]) <= mstar]
    thin = [r for r in unc if r["band"] == "THIN"]
    lines = [f"UNCERTIFIED cells: {len(unc)}; with margin <= largest certified margin m*=0.02630142414 pp (S1): {len(le)}; THIN (margin <= B*=8.464364e-3 pp): {len(thin)}"]
    for r in sorted(le, key=lambda r: F(r["margin_pp"])):
        lines.append(f"  {r['source']}:{r['line']} {r['grid']} R0={r['R0']} bc={r['bc']} {r['quantity']} value={r['value']} t={r['threshold']} margin={r['margin_pp']} band={r['band']} same_key_as={r['same_key_as']}")
    return "\n".join(lines)


if __name__ == "__main__":
    root, outdir = sys.argv[1], sys.argv[2]
    os.makedirs(outdir, exist_ok=True)
    log = []
    cov = build_coverage(root, log)
    write_csv(os.path.join(outdir, "coverage.csv"), cov, COV_COLS)
    rc = recheck(root, cov)
    write_csv(os.path.join(outdir, "recheck.csv"), rc, RC_COLS)
    wr = wording(root, log)
    write_csv(os.path.join(outdir, "inventory_matches.csv"), wr, ["file", "line", "patterns", "excerpt"])
    inv = build_inventory(wr)
    write_csv(os.path.join(outdir, "inventory.csv"), inv, INV_COLS)
    with open(os.path.join(outdir, "coverage_summary.txt"), "w", encoding="utf-8") as f:
        f.write(thin_answer(cov) + "\n")
    with open(os.path.join(outdir, "extraction.log"), "w", encoding="utf-8") as f:
        f.write("\n".join(log) + "\n" + thin_answer(cov) + "\n")
    print(thin_answer(cov))
    print(f"coverage rows={len(cov)} recheck rows={len(rc)} wording matches={len(wr)}")
