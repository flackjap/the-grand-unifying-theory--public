#!/usr/bin/env python3
"""Read-only consistency checker for Section 3 of publication/2026-12/TECHNICAL_REPORT.md
(lab task D2 r2).

It parses Section 3 (between the markers <!-- D2-SECTION-3-BEGIN --> and
<!-- D2-SECTION-3-END -->) and checks it against publication/2026-12/CLAIMS_REGISTER.md
and the committed data files named in value_map.json. It never writes anything
except the optional --log file.

Rules (each failure is printed with its rule code):
  S0  structure: exactly one Section 3 block; the text outside it equals the
      pre-task outline (SHA-256 in value_map.json) apart from exactly one header
      note line that says Section 3 is drafted and UNREVIEWED.
  R1  every cited register ID exists in the register.
  R2  every quoted kind and status equals the register's kind and status, and
      every cited ID belongs to the B1-, B2- or B4S- families.
  R3  no RETRACTED or CONTESTED entry is asserted as supported: a unit citing one
      must carry "(RETRACTED, not asserted)" / "(CONTESTED, not asserted)" and
      must cite no other kind of entry.
  R4  no unit citing an UNREVIEWED entry uses the word "reviewed" (citation
      tokens removed before the test).
  R5  every substantive unit has exactly one classification label.
  R6  every substantive unit outside the unregistered tables cites >= 1 register
      ID or a defined U-row; every unregistered row says "not yet eligible";
      every cited U-ID is defined.
  R7  the unit's label equals the kind of at least one cited register entry or
      the label of at least one cited U-row (U-rows themselves exempt).
  R8  required coverage: all RETRACTED entries of B1/B2/B4S are listed; the
      required negative/inconclusive entries are cited.
  R9  no unqualified stability overclaim (phrase list; a unit containing one of
      the phrases must also contain a negation).
  R10 every quoted number in value_map.json is found in Section 3 by its pattern
      and agrees with the value recomputed from its source file.

Statement unit: one non-blank line of Section 3 that is not a heading, an HTML
comment, a table header or separator row, or an editorial line ("*Editorial:*").

Usage (repository root):
  python3 -I sim/lab/d2_report/check_section3.py [--log data/lab/d2_report/check_pass.log]
Options --report, --register, --value-map and --root point at alternative
(e.g. mutated scratch) copies. Exit 0 if no rule fails, 1 otherwise, 2 on usage
or I/O error.
"""
import argparse
import csv
import hashlib
import json
import math
import os
import re
import sys

KINDS = ["ESTABLISHED", "MODEL_ASSUMPTION", "DERIVATION", "CONDITIONAL_CONSTRUCTION",
         "NUMERICAL_OBSERVATION", "HYPOTHESIS", "OPEN_QUESTION"]
BEGIN = "<!-- D2-SECTION-3-BEGIN -->"
END = "<!-- D2-SECTION-3-END -->"
LABEL_RE = re.compile(r"\*\*\[([A-Z_]+)\]\*\*")
REG_RE = re.compile(r"\[reg: ([A-Z0-9]+-\d{2}); ([A-Z_]+); ([A-Z\- ·]+?)\]")
REG_LOOSE_RE = re.compile(r"\[reg:")
UNREG_RE = re.compile(r"\[unreg: (U-[A-Z]?\d+)\]")
ID_RE = re.compile(r"[A-Z0-9]+-\d{2}")
FAMILY_RE = re.compile(r"^(B1|B2|B4S)-\d{2}$")
STAB_PHRASES = [r"\bis stable\b", r"\bare stable\b", r"\bstability (is|was) (established|proven|proved|shown)\b",
                r"\b(proves|establishes|demonstrates|shows) (the )?stability\b", r"\borbitally stable\b",
                r"\basymptotically stable\b", r"\bunconditionally stable\b", r"\bnonlinearly stable\b",
                r"\bstable against all\b"]
NEG_RE = re.compile(r"\b(not|no|neither|nor|never|cannot|without)\b", re.I)

LOG = []
ERR = []


def log(s=""):
    LOG.append(s)


def fail(rule, msg):
    ERR.append((rule, msg))
    log("FAIL %s: %s" % (rule, msg))


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def split_cells(line):
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|"):
        s = s[:-1]
    return [c.strip() for c in re.split(r"(?<!\\)\|", s)]


def parse_register(text):
    reg = {}
    for ln, line in enumerate(text.splitlines(), 1):
        if not line.startswith("| "):
            continue
        c = split_cells(line)
        if len(c) == 7 and ID_RE.fullmatch(c[0]) and c[2] in KINDS:
            if c[0] in reg:
                fail("R1", "register has duplicate ID %s (line %d)" % (c[0], ln))
            reg[c[0]] = {"kind": c[2], "status": c[5], "line": ln}
    return reg


def parse_number(s):
    s = s.replace("−", "-").replace("\u2009", "").replace(",", "").strip()
    s = s.rstrip("%")
    m = re.fullmatch(r"([+-]?\d+(?:\.\d+)?)(?:\s*\\times\s*10\^\{?([+-]?\d+)\}?|e([+-]?\d+))?", s)
    if not m:
        raise ValueError("cannot parse number %r" % s)
    mant = m.group(1)
    exp = m.group(2) or m.group(3)
    e = int(exp) if exp else 0
    dec = len(mant.split(".")[1]) if "." in mant else 0
    return float(mant) * 10 ** e, 0.5 * 10 ** (e - dec)


def fnum(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return float("nan")


def eval_source(src, root, files_read):
    op = src["op"]
    if op == "csv":
        vals = []
        for p in src["files"]:
            path = os.path.join(root, p)
            files_read.add(p)
            with open(path, newline="") as fh:
                for r in csv.DictReader(fh):
                    ok = all(r.get(k) == v for k, v in src.get("where", {}).items())
                    for k, (lo, hi) in src.get("where_range", {}).items():
                        x = fnum(r.get(k))
                        ok = ok and lo <= x <= hi
                    for k, vs in src.get("where_in", {}).items():
                        ok = ok and r.get(k) in vs
                    if ok:
                        vals.append(r)
        agg = src["agg"]
        if agg == "count":
            return float(len(vals))
        if agg == "distinct_round9":
            return float(len(set(round(fnum(r[src["col"]]), 9) for r in vals)))
        cols = src["cols"] if "cols" in src else [src["col"]]
        xs = [fnum(r[c]) for r in vals for c in cols]
        if not xs:
            raise ValueError("no rows selected")
        if src.get("transform") == "one_minus":
            xs = [1 - x for x in xs]
        if agg == "max":
            return max(xs)
        if agg == "min":
            return min(xs)
        if agg == "single":
            if len(xs) != 1:
                raise ValueError("expected one row, got %d" % len(xs))
            return xs[0]
        if agg == "absmax":
            return max(abs(x) for x in xs)
        raise ValueError("unknown agg %s" % agg)
    if op == "csv_ratio_lowest":  # C/sqrt(Q) at the lowest-omega valid row
        path = os.path.join(root, src["file"])
        files_read.add(src["file"])
        with open(path, newline="") as fh:
            rr = [r for r in csv.DictReader(fh) if r["valid"] == "1"]
        r = min(rr, key=lambda r: fnum(r["omega"]))
        v = fnum(r["C_sigma"]) / math.sqrt(fnum(r["Q"]))
        if src.get("transform") == "pct_below_inv_sqrt2":
            return 100 * (1 / math.sqrt(2) - v) * math.sqrt(2)
        if src.get("transform") == "pct_below_one":
            return 100 * (1 - v)
        return v
    if op == "regex":
        path = os.path.join(root, src["file"])
        files_read.add(src["file"])
        text = open(path).read()
        ms = re.findall(src["pattern"], text, re.M)
        if len(ms) <= src.get("index", 0):
            raise ValueError("pattern not found in %s" % src["file"])
        return float(ms[src.get("index", 0)])
    if op == "const_over":
        return src["const"] / eval_source(src["of"], root, files_read)
    if op == "expr":  # arithmetic over named sub-sources; no builtins except abs/min/max/sqrt/exp
        env = {k: eval_source(v, root, files_read) for k, v in src["vars"].items()}
        env.update({"abs": abs, "min": min, "max": max, "sqrt": math.sqrt, "exp": math.exp})
        return float(eval(src["expr"], {"__builtins__": {}}, env))
    if op == "csv_at":  # value of column `col` in the row where column `key` equals `at` (numerically)
        path = os.path.join(root, src["file"])
        files_read.add(src["file"])
        with open(path, newline="") as fh:
            rr = [r for r in csv.DictReader(fh) if abs(fnum(r[src["key"]]) - src["at"]) < 1e-9]
        if len(rr) != 1:
            raise ValueError("csv_at: expected one row, got %d" % len(rr))
        return fnum(rr[0][src["col"]])
    if op == "max_rel_dev_pairs":  # max over regex pairs (a, b) of |b-a|/|a| * 100
        path = os.path.join(root, src["file"])
        files_read.add(src["file"])
        ps = re.findall(src["pattern"], open(path).read(), re.M)
        if not ps:
            raise ValueError("no pairs found")
        return max(abs(float(b) - float(x)) / abs(float(x)) * 100 for x, b in ps)
    if op == "pct_change_text":  # percent change between two regex captures
        path = os.path.join(root, src["file"])
        files_read.add(src["file"])
        xs = [float(x) for x in re.findall(src["pattern"], open(path).read(), re.M)]
        x0 = xs[0]
        if src["which"] == "endpoint":
            return abs(xs[-1] - x0) / x0 * 100
        return max(abs(x - x0) for x in xs) / x0 * 100
    raise ValueError("unknown op %s" % op)


def compare(mode, quoted, half, data):
    if mode == "round":
        return abs(data - quoted) <= half * (1 + 1e-9) + 1e-15 * abs(quoted)
    if mode == "abs_round":
        return abs(abs(data) - abs(quoted)) <= half * (1 + 1e-9) + 1e-15 * abs(quoted)
    if mode == "upper":
        return data <= quoted
    if mode == "lower":
        return data >= quoted
    if mode == "eq":
        return data == quoted
    raise ValueError(mode)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--report", default="publication/2026-12/TECHNICAL_REPORT.md")
    ap.add_argument("--register", default="publication/2026-12/CLAIMS_REGISTER.md")
    ap.add_argument("--value-map", default="sim/lab/d2_report/value_map.json")
    ap.add_argument("--root", default=".", help="root for the data files of the value map")
    ap.add_argument("--log", default=None)
    a = ap.parse_args()
    try:
        rep_b = open(a.report, "rb").read()
        reg_b = open(a.register, "rb").read()
        vm_b = open(a.value_map, "rb").read()
        vm = json.loads(vm_b)
    except (OSError, ValueError) as e:
        print("I/O error: %s" % e)
        return 2
    report = rep_b.decode("utf-8")
    log("check_section3.py (D2 r2)")
    log("report    %s  sha256 %s" % (a.report, sha256_bytes(rep_b)))
    log("register  %s  sha256 %s" % (a.register, sha256_bytes(reg_b)))
    log("value map %s  sha256 %s" % (a.value_map, sha256_bytes(vm_b)))
    log("data root %s" % a.root)

    reg = parse_register(reg_b.decode("utf-8"))
    log("register entries parsed: %d" % len(reg))

    # ------------------------------------------------------------------ S0
    if report.count(BEGIN) != 1 or report.count(END) != 1 or report.index(BEGIN) > report.index(END):
        fail("S0", "Section 3 markers missing, duplicated or out of order")
        return finish(a)
    pre, rest = report.split(BEGIN)
    sec, post = rest.split(END)
    if post.strip():
        fail("S0", "text after the Section 3 end marker")
    pre_lines = pre.rstrip("\n").split("\n")
    notes = [i for i, l in enumerate(pre_lines) if "Section 3" in l and "UNREVIEWED" in l]
    if len(notes) != 1:
        fail("S0", "expected exactly one header note on Section 3 (found %d)" % len(notes))
    else:
        del pre_lines[notes[0]]
    outline = "\n".join(pre_lines).rstrip("\n") + "\n"
    if sha256_bytes(outline.encode()) != vm["outline_sha256"]:
        fail("S0", "text outside Section 3 differs from the pre-task outline (sha %s)" % sha256_bytes(outline.encode()))
    else:
        log("S0 outline outside Section 3 unchanged apart from one header note: OK")

    # ------------------------------------------------------------------ units
    lines = sec.split("\n")
    units = []
    prev_table_header = False
    for i, line in enumerate(lines):
        s = line.strip()
        nxt = lines[i + 1].strip() if i + 1 < len(lines) else ""
        if not s or s.startswith("#") or (s.startswith("<!--") and s.endswith("-->")):
            continue
        if re.fullmatch(r"\|[\s:\-|]+\|", s):
            continue
        if s.startswith("|") and re.fullmatch(r"\|[\s:\-|]+\|", nxt):
            continue  # header row
        body = re.sub(r"^(- |> )", "", s)
        if body.startswith("*Editorial:*"):
            if LABEL_RE.search(body) or REG_LOOSE_RE.search(body):
                fail("R5", "editorial line carries a label or citation: %s" % s[:80])
            continue
        units.append((i + 1, s))
    log("statement units: %d" % len(units))

    # unregistered rows
    urows = {}
    for ln, s in units:
        if s.startswith("|"):
            c = split_cells(s)
            if re.fullmatch(r"U-[A-Z]?\d+", c[0]):
                labs = LABEL_RE.findall(s)
                if c[0] in urows:
                    fail("R6", "duplicate unregistered row %s" % c[0])
                urows[c[0]] = labs[0] if labs else None
                if "not yet eligible" not in s:
                    fail("R6", "unregistered row %s lacks 'not yet eligible'" % c[0])
    log("unregistered rows: %d (%s)" % (len(urows), ", ".join(sorted(urows))))

    cited_ids = set()
    n_reg_cites = 0
    for ln, s in units:
        tag = "line %d of Section 3: %s" % (ln, s[:70])
        is_u = s.startswith("|") and re.fullmatch(r"U-[A-Z]?\d+", split_cells(s)[0] or "") is not None
        labels = LABEL_RE.findall(s)
        if len(labels) != 1:
            fail("R5", "expected exactly one label, found %d; %s" % (len(labels), tag))
            label = None
        else:
            label = labels[0]
            if label not in KINDS:
                fail("R5", "unknown label %s; %s" % (label, tag))
        cites = REG_RE.findall(s)
        if len(cites) != len(REG_LOOSE_RE.findall(s)):
            fail("R2", "malformed register citation; %s" % tag)
        ucites = UNREG_RE.findall(s)
        n_reg_cites += len(cites)
        kinds = set()
        statuses = []
        for cid, ck, cs in cites:
            cited_ids.add(cid)
            if not FAMILY_RE.match(cid):
                fail("R2", "ID %s is outside the B1/B2/B4S families; %s" % (cid, tag))
            if cid not in reg:
                fail("R1", "unknown register ID %s; %s" % (cid, tag))
                continue
            if ck != reg[cid]["kind"]:
                fail("R2", "kind mismatch for %s: quoted %s, register %s; %s" % (cid, ck, reg[cid]["kind"], tag))
            if cs != reg[cid]["status"]:
                fail("R2", "status mismatch for %s: quoted %r, register %r; %s" % (cid, cs, reg[cid]["status"], tag))
            kinds.add(reg[cid]["kind"])
            statuses.append(reg[cid]["status"])
        for u in ucites:
            if u not in urows:
                fail("R6", "cited unregistered row %s is not defined; %s" % (u, tag))
            elif urows[u]:
                kinds.add(urows[u])
        if not is_u and not cites and not ucites:
            fail("R6", "substantive unit without register or U-row citation; %s" % tag)
        if not is_u and label and kinds and label not in kinds:
            fail("R7", "label %s matches no cited kind %s; %s" % (label, sorted(kinds), tag))
        # R3
        bad = [st for st in statuses if "RETRACTED" in st or "CONTESTED" in st]
        if bad:
            for word in ("RETRACTED", "CONTESTED"):
                if any(word in st for st in statuses) and ("(%s, not asserted)" % word) not in s:
                    fail("R3", "%s entry cited without '(%s, not asserted)'; %s" % (word, word, tag))
            if len(bad) != len(statuses):
                fail("R3", "RETRACTED/CONTESTED entry cited together with other entries; %s" % tag)
        # R4
        if any(st.startswith("UNREVIEWED") for st in statuses):
            stripped = REG_RE.sub("", s)
            if re.search(r"\breviewed\b", stripped, re.I):
                fail("R4", "unit citing an UNREVIEWED entry uses the word 'reviewed'; %s" % tag)
        # R9
        for ph in STAB_PHRASES:
            if re.search(ph, s, re.I) and not NEG_RE.search(s):
                fail("R9", "unqualified stability phrase %r; %s" % (ph, tag))
    log("register citations: %d (distinct IDs: %d)" % (n_reg_cites, len(cited_ids)))

    # ------------------------------------------------------------------ R8
    retracted = sorted(i for i, e in reg.items() if FAMILY_RE.match(i) and "RETRACTED" in e["status"])
    miss = [i for i in retracted if i not in cited_ids]
    if miss:
        fail("R8", "RETRACTED entries not listed: %s" % miss)
    else:
        log("R8 all %d RETRACTED B1/B2/B4S entries listed: OK" % len(retracted))
    req = vm.get("required_ids", [])
    missr = [i for i in req if i not in cited_ids]
    if missr:
        fail("R8", "required entries not cited: %s" % missr)
    else:
        log("R8 all %d required entries cited: OK" % len(req))

    # ------------------------------------------------------------------ R10
    files_read = set()
    n_ok = 0
    for ent in vm["values"]:
        ms = re.findall(ent["pattern"], sec)
        if not ms:
            fail("R10", "%s: pattern %r not found in Section 3" % (ent["id"], ent["pattern"]))
            continue
        qtxt = ms[0] if isinstance(ms[0], str) else ms[0][ent.get("group", 0)]
        try:
            q, half = parse_number(qtxt)
            d = eval_source(ent["source"], a.root, files_read)
        except (OSError, ValueError, KeyError) as e:
            fail("R10", "%s: %s" % (ent["id"], e))
            continue
        ok = compare(ent.get("mode", "round"), q, half, d)
        log("R10 %-28s quoted %-16s data %-24r mode %-9s %s" % (ent["id"], qtxt, d, ent.get("mode", "round"), "OK" if ok else "MISMATCH"))
        if ok:
            n_ok += 1
        else:
            fail("R10", "%s: quoted %s, data %r" % (ent["id"], qtxt, d))
    log("R10 values checked: %d, agreeing: %d" % (len(vm["values"]), n_ok))
    log("data files read (sha256):")
    for p in sorted(files_read):
        try:
            log("  %s  %s" % (sha256_bytes(open(os.path.join(a.root, p), "rb").read()), p))
        except OSError:
            pass
    return finish(a)


def finish(a):
    rules = sorted(set(r for r, _ in ERR))
    log("RESULT: %s (%d failures%s)" % ("PASS" if not ERR else "FAIL", len(ERR),
                                         ("; rules " + ",".join(rules)) if rules else ""))
    text = "\n".join(LOG) + "\n"
    sys.stdout.write(text)
    if a.log:
        with open(a.log, "w") as fh:
            fh.write(text)
    return 0 if not ERR else 1


if __name__ == "__main__":
    sys.exit(main())
