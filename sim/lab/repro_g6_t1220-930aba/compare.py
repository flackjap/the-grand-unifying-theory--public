"""Mechanical comparison and verdicts for the G6 re-execution (PREREG P3, P4). Run from repo root:

  python3 -I sim/lab/repro_g6_t1220-930aba/compare.py

Writes data/lab/repro_g6_t1220-930aba/verdicts.csv and cmp_<item>.txt. Reads only committed reference
files and the scratch outputs in $LAB_SCRATCH/g6.
"""
import csv
import json
import os
import sys
from pathlib import Path

ROOT = Path.cwd()
SCR = Path(os.environ.get("LAB_SCRATCH", "data/lab/scratch")) / "g6"
OUT = ROOT / "data/lab/repro_g6_t1220-930aba"
B1_FILES = ("summary.csv", "timeseries.csv", "comparison.csv")
GRIDS = ("G_h32", "G_r80", "G_ref", "G_h16")
B6C12 = set(GRIDS)
BYTE, TOL, NOT, ND = ("REPRODUCED-BYTE-IDENTICAL", "REPRODUCED-WITHIN-TOLERANCE",
                      "NOT-REPRODUCED", "NOT-DETERMINED")


def lines(data):
    return [ln.rstrip("\r") for ln in data.decode().split("\n")]


def cmp_fields(name, ref_lines, obs_lines, excluded_cols=lambda fields: set()):
    """Return list of mismatch strings; excluded_cols(ref_fields) gives indices not binding."""
    mm = []
    if len(ref_lines) != len(obs_lines):
        mm.append(f"{name}: line count reference {len(ref_lines)} observed {len(obs_lines)}")
    for i, (a, b) in enumerate(zip(ref_lines, obs_lines), 1):
        if a == b:
            continue
        fa, fb = a.split(","), b.split(",")
        if len(fa) != len(fb):
            mm.append(f"{name}: line {i}: field count {len(fa)} vs {len(fb)}")
            continue
        skip = excluded_cols(fa)
        for j, (x, y) in enumerate(zip(fa, fb)):
            if x != y and j not in skip:
                mm.append(f"{name}: line {i}: field {j}: reference {x!r} observed {y!r}")
    return mm


def verdict_from(byte_equal, mismatches):
    if byte_equal:
        return BYTE
    return TOL if not mismatches else NOT


def compare_b1(ref_dir, obs_dir):
    log, mism, allbyte = [], [], True
    for f in B1_FILES:
        rp, op = Path(ref_dir) / f, Path(obs_dir) / f
        if not op.exists():
            return ND, [f"missing regenerated {f}"]
        rb, ob = rp.read_bytes(), op.read_bytes()
        same = rb == ob
        allbyte &= same
        m = [] if same else cmp_fields(f, lines(rb), lines(ob))
        log.append(f"{f}: byte_identical={same} lines_ref={len(lines(rb))} binding_mismatches={len(m)}")
        mism += m
    return verdict_from(allbyte, mism), log + mism


def raw_excluded(header_holder):
    def ex(fields):
        if fields[0] == "ROW" and header_holder:
            return {header_holder[0].index("wall_s")}
        return set()
    return ex


def compare_raw(ref_path, obs_path):
    if not Path(obs_path).exists():
        return ND, ["missing regenerated file"]
    rb, ob = Path(ref_path).read_bytes(), Path(obs_path).read_bytes()
    if rb == ob:
        return BYTE, [f"byte_identical=True lines={len(lines(rb))}"]
    rl, ol = lines(rb), lines(ob)
    hdr = [ln.split(",") for ln in rl if ln.startswith("HEADER,")]
    m = cmp_fields(Path(ref_path).name, rl, ol, raw_excluded(hdr))
    ntime = sum(1 for a, b in zip(rl, ol) if a != b)
    return verdict_from(False, m), [f"byte_identical=False lines_ref={len(rl)} lines_obs={len(ol)} "
                                    f"differing_lines={ntime} binding_mismatches={len(m)}"] + m


def select(path, grids):
    rl = lines(Path(path).read_bytes())
    head = rl[0].split(",")
    gi = head.index("grid")
    return [rl[0]] + [ln for ln in rl[1:] if ln and ln.split(",")[gi] in grids]


def compare_ft(ref_dir, obs_dir, grids=B6C12):
    log, mism, allbyte = [], [], True
    for f in ("force_table.csv", "verdict.csv"):
        op = Path(obs_dir) / f
        if not op.exists():
            return ND, [f"missing regenerated {f}"]
        r, o = select(Path(ref_dir) / f, grids), select(op, grids)
        same = r == o
        allbyte &= same
        m = [] if same else cmp_fields(f, r, o)
        log.append(f"{f}: selected rows ref={len(r) - 1} obs={len(o) - 1} identical={same} "
                   f"binding_mismatches={len(m)}")
        mism += m
    # information only: other grids
    for f in ("force_table.csv", "verdict.csv", "configs.csv", "convergence_h.csv"):
        same = (Path(ref_dir) / f).read_bytes() == (Path(obs_dir) / f).read_bytes()
        log.append(f"info: whole {f} byte-identical to committed: {same}")
    return verdict_from(allbyte, mism), log + mism


def main():
    runs = json.loads((OUT / "runs.json").read_text())

    def ran_ok(item, step):
        rs = [r for r in runs if r["item"] == item and r["step"] == step]
        return bool(rs) and all(r["exit"] == 0 and not r["timeout"] for r in rs)

    rows = []
    # B1
    if ran_ok("B1", "run.py") and ran_ok("B1", "compare.py"):
        v, log = compare_b1(ROOT / "data/lab/b1", SCR / "wc_B1/data/lab/b1")
    else:
        v, log = ND, ["operational: run.py or compare.py failed"]
    info = (ROOT / "sim/lab/b1/e7_control.cpp").read_bytes() == (SCR / "wc_B1/sim/lab/b1/e7_control.cpp").read_bytes()
    log.append(f"info: regenerated sim/lab/b1/e7_control.cpp byte-identical to committed: {info}")
    rows.append(("B1", "data/lab/b1/{summary,timeseries,comparison}.csv", v, "cmp_B1.txt"))
    (OUT / "cmp_B1.txt").write_text("\n".join([f"item B1 verdict {v}"] + log) + "\n")
    # grids
    for g in GRIDS:
        if ran_ok(g, "sweep"):
            v, log = compare_raw(ROOT / f"data/lab/b6c/raw/{g}.txt", SCR / f"raw/{g}.txt")
        else:
            v, log = ND, ["operational: sweep not run, dropped, timed out or non-zero exit"]
        rows.append((g, f"data/lab/b6c/raw/{g}.txt", v, f"cmp_{g}.txt"))
        (OUT / f"cmp_{g}.txt").write_text("\n".join([f"item {g} verdict {v}"] + log) + "\n")
    # FT
    ft = [r for r in runs if r["item"] == "FT"]
    if ran_ok("FT", "analyze.py") and all(s == "regenerated" for s in ft[-1]["raw_sources"].values()):
        v, log = compare_ft(ROOT / "data/lab/b6c", SCR / "wc_FT/data/lab/b6c")
    elif ran_ok("FT", "analyze.py"):
        v0, log = compare_ft(ROOT / "data/lab/b6c", SCR / "wc_FT/data/lab/b6c")
        v, log = ND, [f"not all four grids regenerated; information-only comparison gave {v0}"] + log
    else:
        v, log = ND, ["operational: analyze.py failed"]
    rows.append(("FT", "data/lab/b6c/force_table.csv + verdict.csv rows of G_ref,G_h32,G_h16,G_r80", v, "cmp_FT.txt"))
    (OUT / "cmp_FT.txt").write_text("\n".join([f"item FT verdict {v}"] + log) + "\n")
    with open(OUT / "verdicts.csv", "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(("item", "reference", "verdict", "comparison_log", "wall_s"))
        for item, ref, v, logf in rows:
            wall = sum(r["wall_s"] for r in runs if r["item"] == item)
            w.writerow((item, ref, v, logf, round(wall, 2)))
    for r in rows:
        print(*r[:3], sep="  ")


if __name__ == "__main__":
    sys.exit(main())
