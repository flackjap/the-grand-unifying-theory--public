"""Mechanical comparison and verdicts (PREREG P3, P4) for task t1228-0df755. Run from the repository root:

  python3 -I sim/lab/b6c/reexec_g6gap_t1228-0df755/compare.py

Reads committed references and the scratch outputs in $LAB_SCRATCH/g6gap. Writes, under
data/lab/b6c/reexec_g6gap-t1228-0df755/: verdicts.csv, cmp_<grid>.txt, cmp_FT_ALL.txt, failure_clause.csv.
Comparison is by string identity; no numerical tolerance (PREREG P3).
"""
import csv
import json
import os
import sys
from pathlib import Path

ROOT = Path.cwd()
SCR = Path(os.environ.get("LAB_SCRATCH", "data/lab/scratch")) / "g6gap"
OUT = ROOT / "data/lab/b6c/reexec_g6gap-t1228-0df755"
REF = ROOT / "data/lab/b6c"
GRIDS = ("G_r40", "G_r52", "G_z60", "G_h32", "G_r80", "G_ref", "G_h16")
GOVERNING = {"G_r40", "G_r52", "G_z60", "FT-ALL"}
FT_FILES = ("force_table.csv", "verdict.csv", "convergence_h.csv")
BYTE, TOL, NOT, ND = ("REPRODUCED-BYTE-IDENTICAL", "REPRODUCED-WITHIN-TOLERANCE",
                      "NOT-REPRODUCED", "NOT-DETERMINED")


def lines(data):
    return [ln.rstrip("\r") for ln in data.decode().split("\n")]


def cmp_lines(name, rl, ol, excluded=frozenset(), header=None):
    """Return (mismatch strings, differing line count, set of differing field names)."""
    mm, ndiff, fields = [], 0, set()
    if len(rl) != len(ol):
        mm.append(f"{name}: line count reference {len(rl)} observed {len(ol)}")
    for i, (a, b) in enumerate(zip(rl, ol), 1):
        if a == b:
            continue
        ndiff += 1
        fa, fb = a.split(","), b.split(",")
        if len(fa) != len(fb):
            mm.append(f"{name}: line {i}: field count {len(fa)} vs {len(fb)}")
            fields.add("<field count>")
            continue
        for j, (x, y) in enumerate(zip(fa, fb)):
            if x == y:
                continue
            fname = header[j] if header and j < len(header) else f"#{j}"
            fields.add(fname)
            if fname not in excluded:
                mm.append(f"{name}: line {i}: field {fname}: reference {x!r} observed {y!r}")
    return mm, ndiff, fields


def verdict_from(byte_equal, mm):
    return BYTE if byte_equal else (TOL if not mm else NOT)


def compare_raw(ref_path, obs_path):
    """Binding: every line; on ROW lines every field except wall_s (by name from HEADER)."""
    if not Path(obs_path).exists():
        return ND, ["missing regenerated file"], None
    rb, ob = Path(ref_path).read_bytes(), Path(obs_path).read_bytes()
    rl, ol = lines(rb), lines(ob)
    if rb == ob:
        return BYTE, [f"byte_identical=True lines={len(rl)} differing_lines=0 differing_fields=none"], 0
    hdr = next((ln.split(",") for ln in rl if ln.startswith("HEADER,")), None)
    mm, ndiff, fields = [], 0, set()
    if len(rl) != len(ol):
        mm.append(f"line count reference {len(rl)} observed {len(ol)}")
    for i, (a, b) in enumerate(zip(rl, ol), 1):
        if a == b:
            continue
        ndiff += 1
        is_row = a.startswith("ROW,") and b.startswith("ROW,") and hdr is not None
        m, _, f = cmp_lines(Path(ref_path).name, [a], [b], {"wall_s"} if is_row else frozenset(),
                            hdr if is_row else None)
        mm += [s.replace(": line 1:", f": line {i}:") for s in m]
        fields |= f if is_row else (f or {"<whole line>"})
    head = (f"byte_identical=False lines_ref={len(rl)} lines_obs={len(ol)} differing_lines={ndiff} "
            f"differing_fields={','.join(sorted(fields)) or 'none'} binding_mismatches={len(mm)}")
    return verdict_from(False, mm), [head] + mm, ndiff


def compare_tables(ref_dir, obs_dir, files=FT_FILES):
    log, mm, allbyte = [], [], True
    for f in files:
        op = Path(obs_dir) / f
        if not op.exists():
            return ND, [f"missing regenerated {f}"]
        rb, ob = (Path(ref_dir) / f).read_bytes(), op.read_bytes()
        same = rb == ob
        allbyte &= same
        rl, ol = lines(rb), lines(ob)
        m, nd, fl = ([], 0, set()) if same else cmp_lines(f, rl, ol, header=rl[0].split(","))
        log.append(f"{f}: byte_identical={same} lines_ref={len(rl)} lines_obs={len(ol)} differing_lines={nd} "
                   f"differing_fields={','.join(sorted(fl)) or 'none'} binding_mismatches={len(m)}")
        mm += m
    return verdict_from(allbyte, mm), log + mm


def secondary_ft(ref_dir, obs_dir):
    log = []
    rl, ol = lines((Path(ref_dir) / "configs.csv").read_bytes()), lines((Path(obs_dir) / "configs.csv").read_bytes())
    m, nd, fl = cmp_lines("configs.csv", rl, ol, excluded={"wall_s"}, header=rl[0].split(","))
    log.append(f"info configs.csv (binding except wall_s): differing_lines={nd} "
               f"differing_fields={','.join(sorted(fl)) or 'none'} binding_mismatches={len(m)}")
    log += ["info " + s for s in m[:20]]
    for f in ("posthoc_box_extrapolation.csv", "timing.csv"):
        same = (Path(ref_dir) / f).read_bytes() == (Path(obs_dir) / f).read_bytes()
        log.append(f"info {f}: byte_identical={same}" + (" (excluded)" if f == "timing.csv" else ""))
    a = lines((REF / "analyze_stdout.txt").read_bytes())
    b = lines((SCR / "FT_analyze_stdout.txt").read_bytes())
    diff = [i + 1 for i, (x, y) in enumerate(zip(a, b)) if x != y]
    log.append(f"info analyze stdout vs data/lab/b6c/analyze_stdout.txt: lines_ref={len(a)} lines_obs={len(b)} "
               f"differing_line_numbers={diff[:40]}")
    for i in diff[:10]:
        log.append(f"info   ref: {a[i - 1]!r}")
        log.append(f"info   obs: {b[i - 1]!r}")
    return log


def row(path, keys):
    with open(path, newline="") as fh:
        for r in csv.DictReader(fh):
            if all(r[k] == v for k, v in keys.items()):
                return r
    return None


def failure_clause(ref_dir, obs_dir):
    spec = [("c", "G_r52", "36", "D1/Fcorr-1", "D1_Q_over_Fcorr", "-3.72%"),
            ("c", "G_z60", "36", "D1/Fcorr-1", "D1_Q_over_Fcorr", "-2.39%"),
            ("b", "G_r52", "36", "Fraw/Fmono-1", "Fraw_over_Fmono", "+2.504%"),
            ("a3", "G_r52", "36", "Fcorr/FN-1", "Fcorr_over_FN", "1.993%")]
    out = []
    for test, g, r0, metric, col, rep in spec:
        vr = row(Path(ref_dir) / "verdict.csv", dict(test=test, grid=g, R0=r0))
        vo = row(Path(obs_dir) / "verdict.csv", dict(test=test, grid=g, R0=r0))
        fr = row(Path(ref_dir) / "force_table.csv", dict(grid=g, R0=r0))
        fo = row(Path(obs_dir) / "force_table.csv", dict(grid=g, R0=r0))
        for src, a, b in (("verdict.csv:value", vr and vr["value"], vo and vo["value"]),
                          ("verdict.csv:pass_", vr and vr["pass_"], vo and vo["pass_"]),
                          (f"force_table.csv:{col}", fr and fr[col], fo and fo[col])):
            out.append(dict(test=test, grid=g, R0=r0, metric=metric, report_figure=rep, source=src,
                            committed=a, regenerated=b, string_identical=(a is not None and a == b)))
    # location of the a3 maximum over all a3 rows
    for lab, d in (("committed", ref_dir), ("regenerated", obs_dir)):
        with open(Path(d) / "verdict.csv", newline="") as fh:
            a3 = [r for r in csv.DictReader(fh) if r["test"] == "a3"]
        m = max(a3, key=lambda r: abs(float(r["value"])))
        out.append(dict(test="a3-max", grid=m["grid"], R0=m["R0"], metric="max |Fcorr/FN-1| over a3 rows",
                        report_figure="1.993% at G_r52 R0=36", source=f"verdict.csv ({lab})",
                        committed=m["value"] if lab == "committed" else "", regenerated=m["value"] if lab != "committed" else "",
                        string_identical=""))
    return out


def main():
    runs = json.loads((OUT / "runs.json").read_text())

    def ran_ok(item, step):
        rs = [r for r in runs if r["item"] == item and r["step"] == step]
        return bool(rs) and all(r["exit"] == 0 and not r["timeout"] for r in rs)

    rows = []
    for g in GRIDS:
        if ran_ok(g, "sweep"):
            v, log, nd = compare_raw(REF / f"raw/{g}.txt", SCR / f"raw/{g}.txt")
        else:
            v, log, nd = ND, ["operational: sweep not run, dropped, timed out or non-zero exit"], None
        rows.append((g, "governing" if g in GOVERNING else "secondary", f"data/lab/b6c/raw/{g}.txt", v,
                     "" if nd is None else nd, f"cmp_{g}.txt"))
        (OUT / f"cmp_{g}.txt").write_text("\n".join([f"item {g} verdict {v}"] + log) + "\n")
    obs = SCR / "wc_FT/data/lab/b6c"
    ft = [r for r in runs if r["item"] == "FT-ALL" and r["step"] == "analyze.py"]
    if ran_ok("FT-ALL", "analyze.py") and all(s == "regenerated" for s in ft[-1]["raw_sources"].values()):
        v, log = compare_tables(REF, obs)
        log += secondary_ft(REF, obs)
    elif ran_ok("FT-ALL", "analyze.py"):
        v0, log = compare_tables(REF, obs)
        v, log = ND, [f"not all seven grids regenerated; information-only comparison gave {v0}"] + log
    else:
        v, log = ND, ["operational: analyze.py failed"]
    rows.append(("FT-ALL", "governing", "data/lab/b6c/{force_table,verdict,convergence_h}.csv (all rows)", v, "",
                 "cmp_FT_ALL.txt"))
    (OUT / "cmp_FT_ALL.txt").write_text("\n".join([f"item FT-ALL verdict {v}"] + log) + "\n")
    if (obs / "verdict.csv").exists():
        fc = failure_clause(REF, obs)
        with open(OUT / "failure_clause.csv", "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(fc[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(fc)
    with open(OUT / "verdicts.csv", "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(("item", "class", "reference", "verdict", "differing_lines", "comparison_log", "wall_s"))
        for item, cls, ref, v, nd, logf in rows:
            wall = sum(r["wall_s"] for r in runs if r["item"] == item)
            w.writerow((item, cls, ref, v, nd, logf, round(wall, 2)))
    for r in rows:
        print(*r[:5], sep="  ")


if __name__ == "__main__":
    sys.exit(main())
