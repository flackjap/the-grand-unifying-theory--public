#!/usr/bin/env python3
"""Task t1231-5a12d9: negative controls C1-C9 and positive control C0 for successor_check.py (PREREG §7).

    python3 -I sim/lab/tr_corrections_prep-t1231-5a12d9/run_controls.py PRE POST SCRATCH_DIR

Each mutated pair is written to SCRATCH_DIR and checked by running successor_check.py as a subprocess,
in full mode and with --no-file-hash. Exit 0 iff C0 passes in both modes and every C1-C9 is rejected in full mode.
C9 (revision 1, review F5) re-records the approved file around an unapproved edit, so that (a)-(e) all pass and
only (f) can reject it. It is therefore expected to be accepted with --no-file-hash, which disables (f).
"""
import hashlib, json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
CHK = os.path.join(HERE, "successor_check.py")
APPROVED = os.path.join(HERE, "..", "..", "..", "data", "lab", "tr_corrections_prep-t1231-5a12d9", "approved.json")


def run(pre, post, nfh, approved=APPROVED):
    cmd = [sys.executable, "-I", CHK, pre, post, "--approved", approved] + (["--no-file-hash"] if nfh else [])
    p = subprocess.run(cmd, capture_output=True, text=True)
    fails = [l[5:] for l in p.stdout.splitlines() if l.startswith("FAIL ")]
    return p.returncode, fails


def main():
    pre_p, post_p, sd = sys.argv[1], sys.argv[2], sys.argv[3]
    os.makedirs(sd, exist_ok=True)
    rec = json.load(open(APPROVED, encoding="utf-8"))
    pre = open(pre_p, encoding="utf-8", newline="").read()
    post = open(post_p, encoding="utf-8", newline="").read()
    P, Q = pre.split("\n"), post.split("\n")
    appr = sorted(a["line"] for a in rec["approved"])
    a0, a1 = appr[0], appr[1]
    free = next(i for i in range(30, len(P)) if (i + 1) not in appr and P[i].strip() and P[i] == Q[i])  # an unapproved non-empty line
    other = next(i for i in range(free + 1, len(P)) if (i + 1) not in appr and P[i].strip())

    def flip(s):
        return s[:-1] + ("X" if s[-1] != "X" else "Y")

    def J(L):
        return "\n".join(L)
    C = {}
    C["C0 positive (current, dry-run)"] = (pre, post)
    q = list(Q); q[free] = flip(q[free]); C["C1 extra unapproved one-character edit (L%d)" % (free + 1)] = (pre, J(q))
    q = list(Q); q[a0 - 1] = P[a0 - 1]; C["C2 approved edit dropped (L%d)" % a0] = (pre, J(q))
    q = list(Q); s = q[a1 - 1]; k = len(s) // 2; q[a1 - 1] = s[:k] + ("#" if s[k] != "#" else "%") + s[k + 1:]
    C["C3 approved new string altered by one character (L%d)" % a1] = (pre, J(q))
    q = list(Q); q.insert(a0, Q[a0 - 1]); C["C4 approved edit duplicated (L%d inserted twice)" % a0] = (pre, J(q))
    p = list(P); p[free] = flip(p[free]); C["C5 modified pre-file (L%d)" % (free + 1)] = (J(p), post)
    C["C6 old/new swapped (PRE<->POST)"] = (post, pre)
    C["C7 trailing newline removed from POST"] = (pre, post[:-1])
    q = list(Q); q[other] = Q[a0 - 1]; C["C8 approved new line L%d also written onto L%d" % (a0, other + 1)] = (pre, J(q))
    q = list(Q); q[free] = flip(q[free]); c9post = J(q)
    fake = json.loads(json.dumps(rec))
    fake["post_sha256"] = hashlib.sha256(c9post.encode("utf-8")).hexdigest()
    fake["approved"].append({"line": free + 1, "old_line_sha256": hashlib.sha256(P[free].encode("utf-8")).hexdigest(),
                             "new_line_sha256": hashlib.sha256(q[free].encode("utf-8")).hexdigest()})
    fake_p = os.path.join(sd, "c9_approved_rerecorded.json")
    json.dump(fake, open(fake_p, "w", encoding="utf-8"))
    C["C9 approved record re-recorded around an unapproved edit (L%d)" % (free + 1)] = (pre, c9post)
    ok, out = True, []
    for i, (name, (x, y)) in enumerate(C.items()):
        px, py = os.path.join(sd, "c%d_pre.md" % i), os.path.join(sd, "c%d_post.md" % i)
        open(px, "w", encoding="utf-8", newline="").write(x)
        open(py, "w", encoding="utf-8", newline="").write(y)
        ap = fake_p if name.startswith("C9") else APPROVED
        rf, ff = run(px, py, False, ap)
        rn, fn = run(px, py, True, ap)
        pos = name.startswith("C0")
        if pos:
            good = rf == 0 and rn == 0
            res = "PASS (accepted, as required)" if good else "ERROR (positive control rejected)"
        else:
            good = rf != 0
            res = "REJECTED" if good else "ACCEPTED (control failure)"
        ok &= good
        out.append("%s: %s | full mode exit %d: %s | --no-file-hash exit %d: %s" % (
            name, res, rf, "; ".join(ff) or "-", rn, "; ".join(fn) or "-"))
    for l in out:
        print(l)
    neg = len(C) - 1
    rej = sum(1 for l in out if ": REJECTED" in l)
    rej_nfh = sum(1 for l in out if ": REJECTED" in l and "--no-file-hash exit 0" not in l)
    print("CONTROLS: %s (negative rejected %d/%d in full mode; %d/%d also rejected by line-level checks alone; positive %s)" % (
        "OK" if ok else "FAIL", rej, neg, rej_nfh, neg, "PASS" if out[0].split(": ")[1].startswith("PASS") else "FAIL"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
