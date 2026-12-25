#!/usr/bin/env python3
"""Stage-4 combiner wrapper for S1 (task t1225-e152b2). Standard library only.

Usage (repository root):  python3 -I sim/lab/b6d/alg_bound_s4a_t1225-e152b2/combine4.py SEGDIR OUTDIR
SEGDIR = OUTDIR of `run_seg.sh s1` (segments_s1.txt, <name>.seg<k>.out, final <name>.txt).

Imports the stage-3 combiner sim/lab/b6d/alg_bound_s3_t1225-91c627/combine.py UNMODIFIED as a module and replaces
only its function `stamps` (by assignment on the module object) with `stamps4`, which maps the segmented status
records to the stage-3 S1 status semantics (PREREG s3 of this stage):
    (notrun, bad) -- notrun non-empty -> NOT-RUN (operational); bad non-empty -> NOT-CERTIFIED; both empty -> as
    stage 3 "all exit=0, gate passed, records consistent".
Everything after `stamps` in combine.s1() (validation, completeness, reproduction, premises, controls, GRADCHECK,
bound, verdict) runs unchanged. In stage 4a the S1 verdict path is exercised only on P1 smoke data (smoke4.py).
"""
import csv
import datetime as dt
import importlib.util
import os
import re
import shutil
import sys
import tempfile
from fractions import Fraction as Fr

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
S3COMB = os.path.join(HERE, "..", "alg_bound_s3_t1225-91c627", "combine.py")
SEAL4 = "research/track-b/B6d-two-body-solver-control/alg-bound-s4a-t1225-e152b2/PREREG.sha256.txt"
NAMES = ["S1_R23", "S1_R24", "S1_R25", "GC_S1_R24"]
CERT = {"S1_R23", "S1_R24", "S1_R25"}
MAXSEG, REQ1, REQK = 5, 50, 12          # PREREG s2 (sealed)
TS = r"(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)"
JOB = re.compile(r"^(\S+) seg=(\d+) exit=(\d+) start=%s end=%s$" % (TS, TS))
GATE = re.compile(r"^GATE4 seg=(\d+) t_now=%s T_end=%s remaining_min=(-?[0-9.]+) required=(\d+) -> (START|STOP)$" % (TS, TS))
SE = re.compile(r"^S1 (start|end) %s$" % TS)


def load_module(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def stamps4(segdir, names, cert_names, seal_path=SEAL4, maxseg=MAXSEG):
    """PREREG s3 mapping. Returns (notrun, bad).

    Revision 1 (review F1): every recorded GATE4 record is evaluated, including gates of segments in which no process
    ran; a gate with STOP or failed arithmetic always goes to `notrun` (PREREG s3). The layout the real runner writes
    after a segment-1 STOP (GATE4 seg=1 ... STOP, S1 end, no S1 start, no process records) is therefore NOT-RUN
    (operational), not NOT-CERTIFIED. Additional fail-closed consistency checks (review F5; REPORT deviation D4), all
    mapped to `bad`: one common T_end in all GATE4 records; T_end - t_now <= 60 min at gate 1 (T_end definition,
    PREREG s2); gates numbered 1..G with non-decreasing t_now; a STOP gate only as the last gate and with no process
    record of that or a later segment; 'S1 start' not before gate 1; every non-final segment stdout a byte prefix of
    the final output. Since s1() lets `notrun` take precedence, none of these can turn NOT-RUN into a certificate.
    """
    notrun, bad = [], []
    path = os.path.join(segdir, "segments_s1.txt")
    if not os.path.exists(path):
        return [], ["status file segments_s1.txt missing"]

    def T(s):
        try:
            return dt.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ")
        except ValueError:
            bad.append("invalid UTC timestamp %r" % s)
            return None
    seal = None
    try:
        for ln in open(seal_path):
            if ln.startswith("sealed_utc="):
                seal = T(ln.strip().split("=", 1)[1])
    except OSError:
        pass
    if seal is None:
        bad.append("PREREG seal time unreadable")
    raw = open(path, "rb").read()
    if b"\r" in raw:
        bad.append("CR byte in status file")
    segs, gates, se = {}, {}, {}
    for ln in raw.decode("utf-8", "replace").split("\n"):
        if not ln.strip():
            continue
        mj, mg, ms = JOB.match(ln), GATE.match(ln), SE.match(ln)
        if mj:
            segs.setdefault(mj.group(1), []).append((int(mj.group(2)), int(mj.group(3)), T(mj.group(4)), T(mj.group(5))))
        elif mg:
            k = int(mg.group(1))
            if k in gates:
                bad.append("duplicate GATE4 record seg=%d" % k)
            gates[k] = mg
        elif ms:
            if ms.group(1) in se:
                bad.append("duplicate S1 %s line" % ms.group(1))
            se[ms.group(1)] = T(ms.group(2))
        else:
            bad.append("unrecognised status line %r" % ln[:80])

    # --- gate structure (revision 1) ---
    gk = sorted(gates)
    if gk and gk != list(range(1, len(gk) + 1)):
        bad.append("GATE4 segment numbers %s are not 1..G" % gk)
    if len({g.group(3) for g in gates.values()}) > 1:
        bad.append("GATE4 records disagree on T_end (%s)" % ", ".join(sorted({g.group(3) for g in gates.values()})))
    stops = [k for k in gk if gates[k].group(6) == "STOP"]
    if stops and stops[0] != gk[-1]:
        bad.append("GATE4 seg %d STOP is followed by a later gate" % stops[0])
    tprev = None
    for k in gk:
        tn = T(gates[k].group(2))
        if tn is not None and tprev is not None and tn < tprev:
            bad.append("GATE4 seg %d evaluated before GATE4 seg %d" % (k, k - 1))
        tprev = tn if tn is not None else tprev
    g1 = gates.get(1)
    stop1 = g1 is not None and g1.group(6) == "STOP"

    # --- S1 start/end window ---
    if stop1:                        # real runner after a seg-1 STOP: gate, 'S1 end', nothing else
        if "end" not in se:
            bad.append("S1 end line missing after a segment-1 STOP")
        if "start" in se:
            bad.append("S1 start line present although the segment-1 gate is STOP")
    elif set(se) != {"start", "end"}:
        bad.append("S1 start/end lines missing")
    elif se["start"] is not None and se["end"] is not None and se["start"] > se["end"]:
        bad.append("S1 start after end")
    if g1 is not None and se.get("start") is not None and T(g1.group(2)) is not None and se["start"] < T(g1.group(2)):
        bad.append("S1 start before the segment-1 gate was evaluated")
    window = set(se) == {"start", "end"} and None not in se.values()

    for n in segs:
        if n not in names:
            bad.append("unexpected status record %s" % n)
    ran = set()
    for n in names:
        r = segs.get(n, [])
        if not r:
            if not stop1:            # after a seg-1 STOP no process record is expected
                bad.append("no segment record for %s" % n)
            continue
        ks = [x[0] for x in r]
        if ks != list(range(1, len(r) + 1)):
            bad.append("%s segment numbers %s are not 1..K in order" % (n, ks))
            continue
        ran |= set(ks)
        prev_end = None
        for (k, ex, t0, t1) in r:
            if stops and k >= stops[0]:
                bad.append("%s seg %d recorded although the seg %d gate is STOP" % (n, k, stops[0]))
            if t0 is None or t1 is None:
                continue
            if t0 > t1:
                bad.append("%s seg %d start after end" % (n, k))
            if seal is not None and t0 < seal:
                bad.append("%s seg %d started before the PREREG seal" % (n, k))
            if prev_end is not None and t0 < prev_end:
                bad.append("%s seg %d overlaps or precedes seg %d" % (n, k, k - 1))
            prev_end = t1
            if window and not (se["start"] <= t0 and t1 <= se["end"]):
                bad.append("%s seg %d outside the S1 start/end window" % (n, k))
            g = gates.get(k)
            if g is not None and T(g.group(2)) is not None and t0 < T(g.group(2)):
                bad.append("%s seg %d started before its gate was evaluated" % (n, k))
        for (k, ex, _, _) in r[:-1]:
            if ex != 75:
                bad.append("%s non-final seg %d exit=%d (must be 75)" % (n, k, ex))
        K, exK = r[-1][0], r[-1][1]
        if K > maxseg:
            notrun.append("%s used %d segments > %d" % (n, K, maxseg))
        if exK == 75:
            notrun.append("%s unfinished after seg %d (exit=75)" % (n, K))
        elif exK != 0:
            notrun.append("%s seg %d exit=%d" % (n, K, exK))
        else:
            f, last = os.path.join(segdir, n + ".txt"), os.path.join(segdir, "%s.seg%d.out" % (n, K))
            if not os.path.exists(f) or os.path.getsize(f) == 0:
                bad.append("%s exit=0 but output missing/empty" % n)
            elif not os.path.exists(last) or open(f, "rb").read() != open(last, "rb").read():
                bad.append("%s final output differs from its last segment's stdout" % n)
            else:
                if n in cert_names and not any(ln.startswith("WALL,") for ln in open(f)):
                    bad.append("%s exit=0 but no WALL record" % n)
                body = open(f, "rb").read()
                for (k, _, _, _) in r[:-1]:          # revision 1 (F5b): resume re-printing must be deterministic
                    pk = os.path.join(segdir, "%s.seg%d.out" % (n, k))
                    if not os.path.exists(pk) or not body.startswith(open(pk, "rb").read()):
                        bad.append("%s seg %d stdout is not a byte prefix of the final output" % (n, k))

    # --- gate evaluation: every recorded gate and every segment that ran (revision 1, F1) ---
    for k in sorted(set(gates) | ran):
        g = gates.get(k)
        if g is None:
            bad.append("GATE4 record missing for seg %d" % k)
            continue
        req = REQ1 if k == 1 else REQK
        rem_p, req_p, dec = Fr(g.group(4)), int(g.group(5)), g.group(6)
        if req_p != req:
            bad.append("seg %d gate required=%d differs from the preregistered %d" % (k, req_p, req))
        passed = rem_p >= req
        if (dec == "START") != passed:
            bad.append("seg %d gate decision contradicts its arithmetic" % k)
        if dec != "START" or not passed:
            notrun.append("seg %d runtime gate failed" % k)
        tn, te = T(g.group(2)), T(g.group(3))
        if tn is not None and te is not None:
            rem = Fr(int((te - tn).total_seconds()), 60)
            if abs(rem_p - rem) > Fr(5, 1000) + Fr(2, 60):
                bad.append("seg %d gate remaining_min=%s contradicts T_end - t_now = %.4f min" % (k, g.group(4), float(rem)))
            if k == 1 and rem > 60 + Fr(5, 1000) + Fr(2, 60):
                bad.append("seg 1 gate T_end - t_now = %.4f min exceeds the 60 min of the T_end definition" % float(rem))
            if seal is not None and tn < seal:
                bad.append("seg %d gate evaluated before the PREREG seal" % k)
        if dec == "START" and k not in ran:
            bad.append("seg %d gate START but no segment ran" % k)
    return notrun, bad


def prepare_raw(segdir):
    """Final outputs -> a scratch raw dir with the stage-3 file names (combine.s1 reads <name>.txt)."""
    raw = tempfile.mkdtemp(prefix="s4raw_", dir=os.environ.get("TMPDIR"))
    for n in NAMES:
        f = os.path.join(segdir, n + ".txt")
        if os.path.exists(f):
            shutil.copyfile(f, os.path.join(raw, n + ".txt"))
    return raw


def run_s1(segdir, comb, seal_path=SEAL4):
    """comb = an imported combine module (unmodified for stage 4b). Returns (bounds rows, repro, premise, controls)."""
    m2 = comb.load_s2()
    comb.stamps = lambda rawdir, cell, names, cert_names: stamps4(segdir, names, cert_names, seal_path)
    raw = prepare_raw(segdir)
    try:
        return comb.s1(raw, m2)
    except Exception as ex:      # fail closed, as stage-3 main
        return [["S1", "100|X3-1|", "G_h16"] + [""] * 10 + ["NOT-CERTIFIED", "combiner exception %r" % ex]], [], [], []


BOUNDS_HDR = ["cell", "quantity", "grid", "committed_source", "committed_pct", "Xhat_pct", "margin_pp_rounded_down",
              "B_alg_pp_rounded_up", "B_eval_pp_rounded_up", "B_tot_pp_rounded_up", "enclosure_lo_pct_rounded_down",
              "enclosure_hi_pct_rounded_up", "proxy_iv", "verdict", "reason"]


def write_all(outdir, b, r, p, c, comb):
    os.makedirs(outdir, exist_ok=True)

    def w(name, header, rows):
        with open(os.path.join(outdir, name), "w", newline="") as fh:
            wr = csv.writer(fh, lineterminator="\n"); wr.writerow(header); wr.writerows(rows)
    w("repro.csv", comb.REPRO_HDR, r)
    w("premise_checks.csv", ["cell", "solve", "check", "value", "ok"], p)
    w("controls.csv", ["cell", "solve", "control", "value", "result"], c)
    w("bounds.csv", BOUNDS_HDR, b)


def main(segdir, outdir):
    comb = load_module(S3COMB, "combine_s3_for_s4")
    b, r, p, c = run_s1(segdir, comb)
    write_all(outdir, b, r, p, c, comb)
    for row in b:
        print(",".join(str(x) for x in row))
    return b[0][13]


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
