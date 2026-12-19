#!/usr/bin/env python3
"""D2 r21: additive claim-ID reproduction of the sealed Section 8 outputs (table.csv, posthoc.csv).

Implements data/lab/d2_report/r21_s8/PREREG_R21.md §3-§4. The sealed D2 r9 script
sim/lab/d2_report/section8_margins.py is imported UNMODIFIED; only its register line lookup is replaced by a
claim-ID resolution that fails closed. Read-only arithmetic on committed files; no solver is run.

Usage (from the repository root):
  python3 -I sim/lab/d2_report/r21_s8/reproduce_by_claim_id.py               # check + write outputs to data/lab/d2_report/r21_s8
  python3 -I sim/lab/d2_report/r21_s8/reproduce_by_claim_id.py --root DIR --outdir DIR2   # run on a (scratch) copy
Exit: 0 reproduced; 1 operational (missing file, PREREG-HASH); 2 resolution failure (MISSING-CLAIM-ID,
AMBIGUOUS-CLAIM-ID, MAP-INCONSISTENT, ORDER-INCONSISTENT, REGEX-NO-MATCH); 3 mismatch (VALUE-MISMATCH,
REPRODUCTION-MISMATCH, LOCATOR-DIFF-NOT-CONFINED).
"""
import copy, csv, importlib.util, io, json, os, re, sys

sys.dont_write_bytecode = True  # importing the sealed script must not write a __pycache__ outside scope_paths
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
REG = "publication/2026-12/CLAIMS_REGISTER.md"
S8 = "data/lab/d2_report/section8"
KINDS = "ESTABLISHED|MODEL_ASSUMPTION|DERIVATION|CONDITIONAL_CONSTRUCTION|NUMERICAL_OBSERVATION|HYPOTHESIS|OPEN_QUESTION"
# PREREG_R21 §3.1(c): the only declared exceptions (item, field) -> claim ID
EXCEPTIONS = {("I06", "c"): "B2-02", ("I12", "c"): "B4K-04", ("I14", "c"): "B4K-04"}
ID_RE = re.compile(r"^([A-Z0-9]+-[0-9]+)\b")
LOC_COLS = {"value_locator", "cutoff_locator", "budget_figures", "dropped_figures", "added_figures"}


class Fail(Exception):
    def __init__(self, code, msg, rc):
        Exception.__init__(self, "%s: %s" % (code, msg))
        self.code, self.rc = code, rc


def arg(name, default):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


def load_module():
    spec = importlib.util.spec_from_file_location("section8_margins", os.path.join(REPO, "sim/lab/d2_report/section8_margins.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def walk(o, path, acc):
    if isinstance(o, dict):
        if "f" in o and "l" in o:
            acc.append((path, o))
        for k, v in o.items():
            walk(v, path + (k,), acc)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            walk(v, path + (i,), acc)


def expected_id(item, path, loc, reg_of):
    iid = item["id"]
    field = path[0]
    if (iid, field) in EXCEPTIONS:
        return EXCEPTIONS[(iid, field)]
    if field in ("b", "add") and loc.get("d"):
        m = ID_RE.match(loc["d"])
        if m:
            return m.group(1)
    return reg_of[iid]


def claim_rows(lines):
    rows = {}
    pat = re.compile(r"^\| ([A-Z0-9]+-[0-9]+) \| .+? \| (?:%s) \| " % KINDS)
    for i, ln in enumerate(lines):
        m = pat.match(ln)
        if m:
            rows.setdefault(m.group(1), []).append(i + 1)
    return rows


def build_map(mod, items, ph_items):
    reg_of = {it["id"]: it["reg"] for it in items}
    locs = []
    for src, its in (("PREREG", items), ("POSTHOC", ph_items)):
        for it in its:
            acc = []
            for k in ("v", "c", "b", "add", "anchor"):
                if k in it:
                    walk(it[k], (k,), acc)
            for path, loc in acc:
                if loc["f"] == REG:
                    locs.append((src, it, path, loc))
    old2id = {}
    for src, it, path, loc in locs:
        cid = expected_id(it, path, loc, reg_of)
        if old2id.setdefault(loc["l"], cid) != cid:
            raise Fail("MAP-INCONSISTENT", "old line %d -> %s and %s" % (loc["l"], old2id[loc["l"]], cid), 2)
    lines = mod.lines_of(REG)
    rows = claim_rows(lines)
    old2new = {}
    for old, cid in sorted(old2id.items()):
        hits = rows.get(cid, [])
        if not hits:
            raise Fail("MISSING-CLAIM-ID", "no claim row for %s (frozen %s:%d)" % (cid, REG, old), 2)
        if len(hits) > 1:
            raise Fail("AMBIGUOUS-CLAIM-ID", "%s has %d claim rows at lines %s (frozen %s:%d)" % (cid, len(hits), hits, REG, old), 2)
        old2new[old] = hits[0]
    olds = sorted(old2new)
    news = [old2new[o] for o in olds]
    if any(b <= a for a, b in zip(news, news[1:])):
        raise Fail("ORDER-INCONSISTENT", "resolved lines not in frozen order: %s" % list(zip(olds, news)), 2)
    for src, it, path, loc in locs:
        new = old2new[loc["l"]]
        if not re.search(loc["re"], lines[new - 1]):
            raise Fail("REGEX-NO-MATCH", "%s %s %s: frozen regex %r not at %s:%d (%s)" % (
                src, it["id"], "/".join(map(str, path)), loc["re"], REG, new, old2id[loc["l"]]), 2)
    use = {}
    for src, it, path, loc in locs:
        use.setdefault(loc["l"], set()).add(it["id"])
    return old2id, old2new, use, len(locs)


def main():
    root = os.path.abspath(arg("--root", REPO))
    outdir = arg("--outdir", "data/lab/d2_report/r21_s8")
    os.chdir(root)
    mod = load_module()
    orig_grab, orig_load = mod.grab, mod.load_prereg
    try:
        try:
            items = orig_load()
        except mod.LocatorError as e:
            raise Fail("PREREG-HASH" if "SHA-256" in str(e) else "OPERATIONAL", str(e), 1)
        ph_items = [x for blk in re.findall(r"```json\n(.*?)```", open(S8 + "/POSTHOC.md", encoding="utf-8").read(), re.S)
                    for x in json.loads(blk)]
        old2id, old2new, use, nlocs = build_map(mod, items, ph_items)

        # Rendering A: frozen locator strings, register lines looked up through the claim-ID map.
        def grab_resolved(loc, ngroups=1):
            if loc["f"] == REG:
                loc = dict(loc, l=old2new[loc["l"]])
            return orig_grab(loc, ngroups)
        mod.grab = grab_resolved
        A_t = mod.render(mod.table())
        A_p = mod.render(mod.posthoc(), mod.PH_COLS)

        # Rendering B: current locator strings (spec lines rewritten), plain lookup.
        def remap(o):
            o = copy.deepcopy(o)
            acc = []
            walk(o, (), acc)
            for _, loc in acc:
                if loc["f"] == REG:
                    loc["l"] = old2new[loc["l"]]
            return o
        mod.grab = orig_grab
        mod.load_prereg = lambda: remap(orig_load())
        B_t = mod.render(mod.table())
        B_p = mod.render(mod.posthoc(), mod.PH_COLS)
    except mod.LocatorError as e:
        print("OPERATIONAL FAILURE:", e, file=sys.stderr)
        return 1
    except (OSError, ValueError, KeyError) as e:
        print("OPERATIONAL FAILURE:", repr(e), file=sys.stderr)
        return 1
    except Fail as e:
        print("FAIL", e, file=sys.stderr)
        return e.rc
    finally:
        mod.grab, mod.load_prereg = orig_grab, orig_load

    sealed_t = open(S8 + "/table.csv", encoding="utf-8").read()
    sealed_p = open(S8 + "/posthoc.csv", encoding="utf-8").read()
    fails = []
    # VALUE-MISMATCH: every non-locator column equal, per row (named diagnostic before the byte comparison).
    for name, a, s in (("table.csv", A_t, sealed_t), ("posthoc.csv", A_p, sealed_p)):
        ra, rs = list(csv.DictReader(io.StringIO(a))), list(csv.DictReader(io.StringIO(s)))
        if len(ra) != len(rs):
            fails.append(("VALUE-MISMATCH", "%s has %d rows, regenerated %d" % (name, len(rs), len(ra))))
        for x, y in zip(ra, rs):
            for k in y:
                if k not in LOC_COLS and x.get(k) != y[k]:
                    fails.append(("VALUE-MISMATCH", "%s row %s/%s col %s: sealed %r, regenerated %r" % (
                        name, y["id"], y.get("reading", ""), k, y[k], x.get(k))))
        if a != s:
            fails.append(("REPRODUCTION-MISMATCH", "%s not reproduced byte for byte (frozen locator strings)" % name))
    # Rendering B: differences confined to register line numbers in locator columns.
    back = lambda txt: re.sub(re.escape(REG) + r":(\d+)\b",
                              lambda m: "%s:%d" % (REG, {v: k for k, v in old2new.items()}.get(int(m.group(1)), -1)), txt)
    for name, a, b in (("table", A_t, B_t), ("posthoc", A_p, B_p)):
        if back(b) != a:
            fails.append(("LOCATOR-DIFF-NOT-CONFINED", "%s: current-locator rendering differs beyond register line numbers" % name))
        for x, y in zip(csv.DictReader(io.StringIO(a)), csv.DictReader(io.StringIO(b))):
            for k in x:
                if x[k] != y[k] and k not in LOC_COLS:
                    fails.append(("LOCATOR-DIFF-NOT-CONFINED", "%s row %s col %s" % (name, x["id"], k)))
    if fails:
        for code, msg in fails:
            print("FAIL %s: %s" % (code, msg), file=sys.stderr)
        return 3

    os.makedirs(outdir, exist_ok=True)
    open(os.path.join(outdir, "table_r14.csv"), "w", encoding="utf-8").write(B_t)
    open(os.path.join(outdir, "posthoc_r14.csv"), "w", encoding="utf-8").write(B_p)
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["file", "old_line", "new_line", "shift", "claim_id", "items"])
    for old in sorted(old2new):
        w.writerow([REG, old, old2new[old], old2new[old] - old, old2id[old], " ".join(sorted(use[old]))])
    open(os.path.join(outdir, "locator_diff.csv"), "w", encoding="utf-8").write(buf.getvalue())
    nt = len(list(csv.DictReader(io.StringIO(A_t))))
    npr = len(list(csv.DictReader(io.StringIO(A_p))))
    shifts = sorted({old2new[o] - o for o in old2new})
    print("reproduce_by_claim_id: REPRODUCED table.csv (%d rows) and posthoc.csv (%d rows) byte for byte with frozen "
          "locator strings; %d register locators resolved by claim ID (%d distinct lines, shifts %s); "
          "current-locator outputs differ only in register line numbers (%d of %d table lines, %d of %d posthoc "
          "lines changed)" % (nt, npr, nlocs, len(old2new), shifts,
                              sum(x != y for x, y in zip(A_t.splitlines(), B_t.splitlines())), nt + 1,
                              sum(x != y for x, y in zip(A_p.splitlines(), B_p.splitlines())), npr + 1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
