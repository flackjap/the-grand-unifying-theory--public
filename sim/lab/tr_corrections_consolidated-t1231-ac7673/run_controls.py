#!/usr/bin/env python3
"""Task t1231-ac7673: negative and benign controls for successor_check.py (PREREG §7). Writes only into SCRATCH.

    python3 -I run_controls.py PRE POST SCRATCH
"""
import json, os, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
D = "data/lab/tr_corrections_consolidated-t1231-ac7673/"


def run(pre, post, extra=(), fh=True):
    argv = [sys.executable, "-I", os.path.join(HERE, "successor_check.py"), pre, post] + list(extra)
    if not fh:
        argv.append("--no-file-hash")
    p = subprocess.run(argv, capture_output=True, text=True)
    return p.returncode, p.stdout.strip().splitlines()[-1]


def main():
    pre, post, X = sys.argv[1], sys.argv[2], sys.argv[3]
    os.makedirs(X, exist_ok=True)
    rec = json.load(open(D + "approved.json", encoding="utf-8"))
    P = open(post, encoding="utf-8", newline="").read().split("\n")
    first, unappr = rec["approved_lines"][0], 1  # line 1 is not approved

    def wpost(name, lines):
        f = os.path.join(X, name)
        open(f, "w", encoding="utf-8", newline="").write("\n".join(lines))
        return f

    def wrec(name, r):
        f = os.path.join(X, name)
        open(f, "w", encoding="utf-8").write(json.dumps(r, indent=1, sort_keys=True) + "\n")
        return f

    def mut(fn):
        r = json.loads(json.dumps(rec))
        fn(r)
        return r

    neg = []
    L = list(P); L[unappr - 1] += " "
    neg.append(("N1 extra unapproved changed line (line 1 + one space)", wpost("n1.md", L), []))
    L = list(P); L[first - 1] = open(pre, encoding="utf-8").read().split("\n")[first - 1]
    neg.append(("N2 approved line %d left unapplied" % first, wpost("n2.md", L), []))
    neg.append(("N3 per-line old hash tampered", post, ["--approved", wrec("n3.json", mut(lambda r: r["lines"][0].update(old_line_sha256="0" * 64)))]))
    neg.append(("N4 per-line new hash tampered", post, ["--approved", wrec("n4.json", mut(lambda r: r["lines"][0].update(new_line_sha256="0" * 64)))]))
    neg.append(("N5 pre pin tampered", post, ["--approved", wrec("n5.json", mut(lambda r: r.update(pre_sha256="0" * 64)))]))
    neg.append(("N6 post pin tampered", post, ["--approved", wrec("n6.json", mut(lambda r: r.update(post_sha256="0" * 64)))]))
    # N7: a different post file with a self-consistent approved.json (pins and per-line hashes updated) -> only (f) catches it
    import hashlib
    L = list(P); L[first - 1] += "x"
    f7 = wpost("n7.md", L)
    r7 = mut(lambda r: (r.update(post_sha256=hashlib.sha256(open(f7, "rb").read()).hexdigest()),
                        r["lines"][0].update(new_line_sha256=hashlib.sha256(L[first - 1].encode()).hexdigest())))
    neg.append(("N7 self-consistent approved.json for a one-character change (pins disagree with dryrun_sha256.txt/edit_spec.csv)", f7, ["--approved", wrec("n7.json", r7)]))
    L = list(P); L[first - 1] = L[first - 1][:-1] + ("." if L[first - 1][-1] != "." else ",")
    neg.append(("N8 approved line content changed by one character", wpost("n8.md", L), []))
    L = list(P); del L[unappr - 1]
    neg.append(("N9 one line deleted", wpost("n9.md", L), []))
    dsha = os.path.join(X, "n10_dryrun_sha256.txt")
    open(dsha, "w").write(open(D + "dryrun_sha256.txt").read() + "post " + "1" * 64 + "\n")
    neg.append(("N10 duplicated post line in dryrun_sha256.txt", post, ["--dryrun-sha", dsha]))
    # ADDENDUM_3 item 2: auxiliary fields
    neg.append(("N11 approved.json line_count tampered (999999)", post, ["--approved", wrec("n11.json", mut(lambda r: r.update(line_count=999999)))]))
    ds = open(D + "dryrun_sha256.txt").read().split("\n")
    d12 = os.path.join(X, "n12_dryrun_sha256.txt")
    open(d12, "w").write("\n".join(("pre " + "2" * 64) if l.startswith("pre ") else l for l in ds))
    neg.append(("N12 pre line of dryrun_sha256.txt tampered", post, ["--dryrun-sha", d12]))
    d13 = os.path.join(X, "n13_dryrun_sha256.txt")
    open(d13, "w").write("\n".join((l + ",1") if l.startswith("changed_lines ") else l for l in ds))
    neg.append(("N13 changed_lines line of dryrun_sha256.txt tampered (extra line 1)", post, ["--dryrun-sha", d13]))
    out, rej, rej_line = [], 0, 0
    for name, p, extra in neg:
        c, last = run(pre, p, extra)
        c2, last2 = run(pre, p, extra, fh=False)
        rej += c != 0
        rej_line += c2 != 0
        if name.startswith("N11") and c2 == 0:  # ADDENDUM_3 item 2: N11 must also fail line-level mode
            rej -= 1
        out.append("%s: full=%s line-level-only=%s" % (name, "REJECTED" if c else "ACCEPTED(!)", "REJECTED" if c2 else "accepted"))
    ben = []
    c, last = run(pre, post)
    ben.append(("B1 exact dry-run copy", c == 0, last))
    pc, qc = os.path.join(X, "copy_pre.md"), os.path.join(X, "sub", "copy_post.md")
    os.makedirs(os.path.dirname(qc), exist_ok=True)
    shutil.copyfile(pre, pc); shutil.copyfile(post, qc)
    c, last = run(pc, qc)
    ben.append(("B2 byte copies at other paths", c == 0, last))
    c, last = run(pre, post, fh=False)
    ben.append(("B3 line-level mode on the dry-run copy", c == 0, last))
    for b in ben:
        out.append("%s: %s (%s)" % (b[0], "PASS" if b[1] else "FAIL(!)", b[2]))
    ok = rej == len(neg) and all(b[1] for b in ben)
    out.append("CONTROLS: %s (negative rejected %d/%d in full mode; %d/%d also by line-level checks alone; benign %d/%d PASS)"
               % ("OK" if ok else "FAIL", rej, len(neg), rej_line, len(neg), sum(b[1] for b in ben), len(ben)))
    print("\n".join(out))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
