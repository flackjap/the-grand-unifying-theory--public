#!/usr/bin/env python3
"""C6 fail-closed regression control for the stage-4 combiner wrapper (task t1225-e152b2; PREREG s3, s4 C6).

Usage (repository root):  python3 -I sim/lab/b6d/alg_bound_s4a_t1225-e152b2/regress4.py SCRATCHDIR OUTCSV
Baseline: the C4 P1 smoke configuration (smoke4.make_copy + synthetic segment records, smoke4.make_segdir). Each
mutation below corrupts the segment records or the final outputs of a fresh copy and must give the stated verdict
class (NOT-RUN (operational) or NOT-CERTIFIED) AND a reason containing the stated substring, i.e. the intended rule
must be the one that fires (revision 1, review F4). The uncorrupted baseline must give the C4 verdict with the C4 B values.

Revision 1 (review F1, F2) adds cases R0 and M28-M30 whose status records are written by the REAL run_seg.sh (mode
s1), not synthesised. They launch either no process (empty BINDIR, segment-1 gate STOP) or a STUB `algb_ckpt` written
to SCRATCHDIR that computes nothing: it prints the first 3 lines of the committed stage-1 P1 raw file and exits 75 on
its first call, and prints the whole committed file and exits 0 on its second call (GRADCHECK: whole file, exit 0).
A later-segment STOP is produced by a `date` shim on PATH that shifts the clock by DATE_SHIFT_S seconds (macOS
`date -r`, GNU `date -d @`). No G_h16 or S1 computation of any kind is run.
Exit 1 on any failure. Standard library only.
"""
import csv
import datetime as dt
import os
import re
import shutil
import subprocess
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import combine4  # noqa: E402
import smoke4  # noqa: E402

NR, NC = "NOT-RUN (operational)", "NOT-CERTIFIED"
SF = "segments_s1.txt"
RUNSEG = os.path.join(HERE, "run_seg.sh")
SCR = {}                                   # scratch helper paths, set in main()


def lines(d):
    return open(os.path.join(d, SF)).read().split("\n")


def put(d, L):
    open(os.path.join(d, SF), "w").write("\n".join(L))


def sub(d, pat, rep, count=1):
    s = open(os.path.join(d, SF)).read()
    s2, n = re.subn(pat, rep, s, count=count, flags=re.M)
    assert n >= 1, pat
    open(os.path.join(d, SF), "w").write(s2)


def shift(ts, minutes):
    t = dt.datetime.strptime(ts, "%Y-%m-%dT%H:%M:%SZ") + dt.timedelta(minutes=minutes)
    return t.strftime("%Y-%m-%dT%H:%M:%SZ")


def m_job_ts(d, name, seg, field, minutes):
    L = lines(d)
    for i, l in enumerate(L):
        if l.startswith("%s seg=%d " % (name, seg)):
            v = re.search(r"%s=(\S+)" % field, l).group(1)
            L[i] = l.replace("%s=%s" % (field, v), "%s=%s" % (field, shift(v, minutes)))
    put(d, L)


def m_line_ts(d, prefix, minutes):
    """shift the UTC stamp of the status line starting with prefix (e.g. 'S1 start ')"""
    L = lines(d)
    for i, l in enumerate(L):
        if l.startswith(prefix):
            L[i] = prefix + shift(l[len(prefix):], minutes)
    put(d, L)


def m_gate_tend(d, segs, minutes):
    """move T_end of the given gates by `minutes` and set remaining_min consistently (so only the new checks fire)"""
    L = lines(d)
    for i, l in enumerate(L):
        m = re.match(r"^GATE4 seg=(\d+) t_now=(\S+) T_end=(\S+) remaining_min=(\S+) (.*)$", l)
        if m and int(m.group(1)) in segs:
            te = shift(m.group(3), minutes)
            rem = (dt.datetime.strptime(te, "%Y-%m-%dT%H:%M:%SZ") - dt.datetime.strptime(m.group(2), "%Y-%m-%dT%H:%M:%SZ")).total_seconds() / 60
            L[i] = "GATE4 seg=%s t_now=%s T_end=%s remaining_min=%.2f %s" % (m.group(1), m.group(2), te, rem, m.group(5))
    put(d, L)


def wr_all(d, name, fn):
    """apply fn to the final output and to every segment stdout of `name`, so that the last-stdout identity and the
    prefix property still hold and only the intended downstream rule can fire"""
    for f in sorted(os.listdir(d)):
        if f == name + ".txt" or (f.startswith(name + ".seg") and f.endswith(".out")):
            p = os.path.join(d, f)
            body = open(p, "rb").read()
            open(p, "wb").write(fn(body))


def runseg(d, bindir, t_end, shift_s=0):
    env = dict(os.environ, T_END_UTC=t_end, STUB_RAW=os.path.abspath(smoke4.RAW1), DATE_SHIFT_S=str(shift_s))
    if shift_s:
        env["PATH"] = SCR["shim"] + os.pathsep + env["PATH"]
    p = subprocess.run(["bash", RUNSEG, "s1", bindir, d], env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=120)
    return p.returncode


def tend(minutes):
    """T_end = now rounded down to the minute + minutes (PREREG s2 definition with minutes=60)"""
    t = dt.datetime.now(dt.timezone.utc).replace(second=0, microsecond=0, tzinfo=None) + dt.timedelta(minutes=minutes)
    return t.strftime("%Y-%m-%dT%H:%M:%SZ")


def fresh(d):
    shutil.rmtree(d); os.makedirs(d)


def real_complete(d):
    """R0: real runner + stub, two segments; must reproduce the synthetic baseline verdict"""
    fresh(d); te = tend(60)
    rc1 = runseg(d, SCR["stub"], te); rc2 = runseg(d, SCR["stub"], te)
    assert (rc1, rc2) == (0, 0), (rc1, rc2)


def real_seg1_stop(d):
    """M28: real runner, segment-1 gate STOP (T_end only 20 min ahead), empty BINDIR; a second call must exit 5
    without writing anything (F2)"""
    fresh(d); te = tend(20)
    rc = runseg(d, SCR["empty"], te)
    assert rc == 3, rc
    before = open(os.path.join(d, SF), "rb").read()
    assert runseg(d, SCR["empty"], te) == 5
    assert open(os.path.join(d, SF), "rb").read() == before


def real_seg2_stop(d):
    """M29: real runner + stub, segment 1 runs (main runs exit 75), segment-2 gate STOP (clock shifted by +50 min)"""
    fresh(d); te = tend(60)
    assert runseg(d, SCR["stub"], te) == 0
    assert runseg(d, SCR["stub"], te, shift_s=3000) == 3


def real_extra_call(d):
    """M30: real runner + stub complete run, then one extra call: exit 5, status file byte-identical (F2)"""
    real_complete(d)
    before = open(os.path.join(d, SF), "rb").read()
    rc = runseg(d, SCR["stub"], tend(60))
    assert rc == 5, rc
    assert open(os.path.join(d, SF), "rb").read() == before


BASEV = "BASE"   # placeholder for "the C4 baseline verdict"
MUT = [  # (id, description, expected class, required reason substring, function)
    ("M01", "status file deleted", NC, "status file segments_s1.txt missing", lambda d: os.remove(os.path.join(d, SF))),
    ("M02", "S1_R24 final segment exit=142 (alarm)", NR, "S1_R24 seg 2 exit=142", lambda d: sub(d, r"^S1_R24 seg=2 exit=0", "S1_R24 seg=2 exit=142")),
    ("M03", "S1_R24 final segment exit=75 (unfinished)", NR, "S1_R24 unfinished after seg 2", lambda d: sub(d, r"^S1_R24 seg=2 exit=0", "S1_R24 seg=2 exit=75")),
    ("M04", "S1_R25 final segment exit=3 (checkpoint refused)", NR, "S1_R25 seg 2 exit=3", lambda d: sub(d, r"^S1_R25 seg=2 exit=0", "S1_R25 seg=2 exit=3")),
    ("M05", "GC final segment exit=1", NR, "GC_S1_R24 seg 1 exit=1", lambda d: sub(d, r"^GC_S1_R24 seg=1 exit=0", "GC_S1_R24 seg=1 exit=1")),
    ("M06", "duplicated segment record", NC, "S1_R23 segment numbers [1, 2, 2]", lambda d: put(d, lines(d) + [l for l in lines(d) if l.startswith("S1_R23 seg=2")])),
    ("M07", "segment numbering gap (seg 2 -> 3)", NC, "S1_R23 segment numbers [1, 3]", lambda d: sub(d, r"^S1_R23 seg=2 ", "S1_R23 seg=3 ")),
    ("M08", "non-final segment exit=0", NC, "S1_R24 non-final seg 1 exit=0", lambda d: sub(d, r"^S1_R24 seg=1 exit=75", "S1_R24 seg=1 exit=0")),
    ("M09", "segment started before the stage-4a PREREG seal", NC, "S1_R23 seg 1 started before the PREREG seal", lambda d: m_job_ts(d, "S1_R23", 1, "start", -60 * 24 * 400)),
    ("M10", "segments of one process overlap (seg1 end after seg2 start)", NC, "S1_R24 seg 2 overlaps or precedes seg 1", lambda d: m_job_ts(d, "S1_R24", 1, "end", 1)),
    ("M11", "segment outside the S1 start/end window", NC, "S1_R25 seg 2 outside the S1 start/end window", lambda d: (m_job_ts(d, "S1_R25", 2, "end", 5), m_job_ts(d, "S1_R25", 2, "start", 4))),
    ("M12", "first gate STOP, synthetic (process records kept; a layout the runner never writes)", NR, "seg 1 runtime gate failed", lambda d: sub(d, r"required=50 -> START", "required=50 -> STOP")),
    ("M13", "first gate START with remaining 45 < 50 (contradiction + failed gate; PREREG s3 -> NOT-RUN wins)", NR, "seg 1 runtime gate failed",
     lambda d: sub(d, r"remaining_min=60.00 required=50", "remaining_min=45.00 required=50")),
    ("M14", "first gate required=40 (not the preregistered 50)", NC, "seg 1 gate required=40 differs", lambda d: sub(d, r"required=50 -> START", "required=40 -> START")),
    ("M15", "gate record of seg 2 deleted", NC, "GATE4 record missing for seg 2", lambda d: put(d, [l for l in lines(d) if not l.startswith("GATE4 seg=2")])),
    ("M16", "unrecognised status line", NC, "unrecognised status line 'S1_R23 finished ok'", lambda d: put(d, lines(d) + ["S1_R23 finished ok"])),
    ("M17", "final output differs from last segment stdout", NC, "S1_R24 final output differs from its last segment's stdout",
     lambda d: open(os.path.join(d, "S1_R24.txt"), "ab").write(b"MMS,case=9\n")),
    ("M18", "final output lacks WALL (all segment stdouts consistent)", NC, "S1_R23 exit=0 but no WALL record",
     lambda d: wr_all(d, "S1_R23", lambda b: b"".join(l for l in b.splitlines(True) if not l.startswith(b"WALL,")))),
    ("M19", "CR byte in status file", NC, "CR byte in status file", lambda d: put(d, [l + "\r" if l.startswith("S1_R23") else l for l in lines(d)])),
    ("M20", "invalid calendar timestamp", NC, "invalid UTC timestamp '2026-13-45", lambda d: sub(d, r"^(S1_R23 seg=1 exit=75 start=)\d{4}-\d\d-\d\d", r"\g<1>2026-13-45")),
    ("M21", "gate remaining_min contradicts its UTC stamps", NC, "seg 2 gate remaining_min=90.00 contradicts", lambda d: sub(d, r"remaining_min=60.00 required=12", "remaining_min=90.00 required=12")),
    ("M22", "later gate STOP while processes are still resumable (exit 75 last), synthetic", NR, "seg 2 runtime gate failed",
     lambda d: (sub(d, r"required=12 -> START", "required=12 -> STOP"),
                put(d, [l for l in lines(d) if not re.match(r"^S1_R2[345] seg=2 ", l)]))),
    ("M23", "six segments recorded for one process (budget 5)", NR, "S1_R23 used 6 segments > 5",
     lambda d: put(d, [l for l in lines(d) if not l.startswith("S1_R23 seg=2")] +
                   ["S1_R23 seg=%d exit=75 start=%s end=%s" % (k, re.search(r"start=(\S+)", lines(d)[2]).group(1), re.search(r"start=(\S+)", lines(d)[2]).group(1)) for k in range(2, 6)] +
                   ["S1_R23 seg=6 exit=0 start=%s end=%s" % ((re.search(r"start=(\S+)", lines(d)[2]).group(1),) * 2)] +
                   ["GATE4 seg=%d t_now=%s T_end=%s remaining_min=60.00 required=12 -> START" % ((k,) + tuple(re.search(r"t_now=(\S+) T_end=(\S+)", lines(d)[0]).groups())) for k in range(3, 7)])),
    ("M24", "unexpected process name", NC, "unexpected status record S1_R26", lambda d: put(d, lines(d) + [l.replace("S1_R23", "S1_R26") for l in lines(d) if l.startswith("S1_R23 seg=1")])),
    ("M25", "pass-through: R24 REPRO n altered consistently in all R24 outputs; rejected by the stage-3 GRADCHECK-REPRO = R24-REPRO cross-check", NC,
     "GRADCHECK evidence incomplete", lambda d: wr_all(d, "S1_R24", lambda b: b.replace(b"n=17185", b"n=17186", 1))),
    ("M26", "S1 end line missing", NC, "S1 start/end lines missing", lambda d: put(d, [l for l in lines(d) if not l.startswith("S1 end")])),
    ("M27", "process record missing entirely (GC)", NC, "no segment record for GC_S1_R24", lambda d: put(d, [l for l in lines(d) if not l.startswith("GC_S1_R24")])),
    # ---- revision 1 ----
    ("R0", "REAL run_seg.sh s1 + stub binary, complete 2-segment run (status records written by the runner)", BASEV, "", real_complete),
    ("M28", "REAL run_seg.sh s1: segment-1 gate STOP (T_end = now+20 min), no process launched; extra call exits 5, writes nothing", NR,
     "seg 1 runtime gate failed", real_seg1_stop),
    ("M29", "REAL run_seg.sh s1 + stub: segment 1 ran, segment-2 gate STOP (clock shim +50 min)", NR, "seg 2 runtime gate failed", real_seg2_stop),
    ("M30", "REAL run_seg.sh s1 + stub: complete run, then one extra call (exit 5, status file unchanged)", BASEV, "", real_extra_call),
    ("M31", "pass-through: R23 REPRO E_tot altered consistently in all R23 outputs (no GRADCHECK cross-check for R23)", NC,
     "repro mismatch R23 E_tot", lambda d: wr_all(d, "S1_R23", lambda b: b.replace(b"E_tot=4.853520065468032e+01", b"E_tot=4.853520065468033e+01", 1))),
    ("M32", "seg-2 gate with a different T_end (+120 min) and consistent remaining_min", NC, "GATE4 records disagree on T_end",
     lambda d: m_gate_tend(d, {2}, 120)),
    ("M33", "S1_R24 seg-1 stdout not a byte prefix of the final output", NC, "S1_R24 seg 1 stdout is not a byte prefix",
     lambda d: open(os.path.join(d, "S1_R24.seg1.out"), "ab").write(b"SIGMA_RANGE,min=0,max=1,in_0_1=1\n")),
    ("M34", "T_end inflated by 120 min in every gate (remaining_min consistent): violates T_end <= t_now + 60 min", NC,
     "exceeds the 60 min of the T_end definition", lambda d: m_gate_tend(d, {1, 2}, 120)),
    ("M35", "S1 start line before the segment-1 gate", NC, "S1 start before the segment-1 gate", lambda d: m_line_ts(d, "S1 start ", -1)),
    ("M36", "seg-1 STOP layout with an extra 'S1 start' line", NR, "seg 1 runtime gate failed",
     lambda d: (real_seg1_stop(d), open(os.path.join(d, SF), "a").write("S1 start %s\n" % tend(0)))),
]


def run(scr, comb, mutate):
    d = smoke4.make_segdir(scr, "regress_case")
    if mutate:
        mutate(d)
    b, r, p, c = combine4.run_s1(d, comb)
    return b[0]


def make_helpers(scr):
    SCR["empty"] = os.path.join(scr, "emptybin"); shutil.rmtree(SCR["empty"], ignore_errors=True); os.makedirs(SCR["empty"])
    SCR["stub"] = os.path.join(scr, "stubbin"); os.makedirs(SCR["stub"], exist_ok=True)
    p = os.path.join(SCR["stub"], "algb_ckpt")
    open(p, "w").write("#!/bin/bash\n# regression STUB: computes nothing; replays committed stage-1 P1 text (regress4.py)\n"
                       'R=$5\nif [ "${ALGB_GRADCHECK:-0}" = 1 ]; then cat "$STUB_RAW/raw_GRADCHECK_R24.txt"; exit 0; fi\n'
                       'f="$STUB_RAW/raw_P1_R$R.txt"\n'
                       'if [ ! -e "$ALGB_CKPT" ]; then head -n 3 "$f"; : > "$ALGB_CKPT"; exit 75; fi\ncat "$f"; exit 0\n')
    os.chmod(p, 0o755)
    SCR["shim"] = os.path.join(scr, "dateshim"); os.makedirs(SCR["shim"], exist_ok=True)
    p = os.path.join(SCR["shim"], "date")
    open(p, "w").write("#!/bin/bash\n# clock shim for regress4.py: shifts 'now' by DATE_SHIFT_S; parsing calls pass through\n"
                       'case " $* " in *" -j "*|*" -d "*) exec /bin/date "$@";; esac\n'
                       'n=$(( $(/bin/date +%s) + ${DATE_SHIFT_S:-0} ))\n'
                       'if /bin/date -r 0 +%s >/dev/null 2>&1; then exec /bin/date -r "$n" "$@"; else exec /bin/date -d "@$n" "$@"; fi\n')
    os.chmod(p, 0o755)


def main(scr, outcsv):
    os.makedirs(scr, exist_ok=True)
    make_helpers(scr)
    comb = smoke4.make_copy(scr)
    ref = list(csv.DictReader(open("data/lab/b6d/alg_bound_s4a-t1225-e152b2/smoke_bounds.csv")))[0]
    rows, fails = [], 0
    base = run(scr, comb, None)
    ok = base[13] == ref["verdict_under_stage3_rules_P1"] and base[7] == ref["B_alg_pp_rounded_up"] and base[9] == ref["B_tot_pp_rounded_up"]
    fails += not ok
    rows.append(["BASE", "uncorrupted P1 smoke baseline", ref["verdict_under_stage3_rules_P1"], base[13], "", base[14][:160], int(ok)])
    for mid, desc, exp, need, fn in MUT:
        try:
            got = run(scr, comb, fn)
            v, why = got[13], got[14]
            same_b = got[7] == base[7] and got[9] == base[9]
        except Exception as ex:          # the harness itself must not crash; a crash is a failure of the control
            v, why, same_b = "HARNESS-EXCEPTION", repr(ex), False
        if exp == BASEV:
            exp = base[13]
            ok = v == exp and same_b
        else:
            ok = v == exp and need in why
        fails += not ok
        rows.append([mid, desc, exp, v, need, why[:160], int(ok)])
    with open(outcsv, "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["id", "mutation", "expected", "got", "required_reason_substring", "reason", "pass"]); w.writerows(rows)
    for x in rows:
        print(",".join(str(y) for y in x))
    print("regress4: %d cases, %d failures" % (len(rows), fails))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
