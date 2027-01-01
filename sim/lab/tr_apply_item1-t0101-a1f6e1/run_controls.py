#!/usr/bin/env python3
"""Task t0101-a1f6e1: negative and benign controls for successor_check.py (PREREG §3).

    python3 -I run_controls.py POST APPROVED SCRATCH_DIR

Each control writes a tampered POST and/or approved.json under SCRATCH_DIR and runs successor_check.py on it.
Negative controls must exit 1 (REJECTED); benign controls must exit 0 (PASS).
"""
import json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))


def run(post, appr):
    p = subprocess.run([sys.executable, "-I", os.path.join(HERE, "successor_check.py"), post, "--approved", appr],
                       capture_output=True, text=True)
    return p.returncode, [l for l in p.stdout.splitlines() if l.startswith("FAIL")]


def main():
    # python3 -I run_controls.py POST APPROVED SCRATCH_DIR [PREPARED_PARTB_FILE]   (revision 1: Part B not applied)
    post_p, appr_p, X = sys.argv[1:4]
    prepared_b = sys.argv[4] if len(sys.argv) > 4 else None
    os.makedirs(X, exist_ok=True)
    post = open(post_p, "rb").read()
    rec = json.load(open(appr_p, encoding="utf-8"))
    L = post.decode("utf-8").split("\n")

    def wpost(name, lines):
        f = os.path.join(X, name + ".md")
        open(f, "wb").write("\n".join(lines).encode("utf-8"))
        return f

    def wrec(name, r):
        f = os.path.join(X, name + ".json")
        json.dump(r, open(f, "w", encoding="utf-8"), indent=1, sort_keys=True, ensure_ascii=False)
        return f

    def mod(fn):
        r = json.loads(json.dumps(rec))
        fn(r)
        return r

    C = []
    l1 = list(L); l1[0] = l1[0] + " "
    C.append(("N1 extra changed line (line 1)", wpost("n1", l1), appr_p, 1))
    l2 = list(L); x40 = [x for x in rec["lines"] if x["line"] == 40][0]
    l2[39] = l2[39].replace(x40["new_string"], x40["old_string"])
    C.append(("N2 approved line 40 left unapplied", wpost("n2", l2), appr_p, 1))
    C.append(("N3 old line hash tampered (line 440)", post_p,
              wrec("n3", mod(lambda r: r["lines"][2].update(old_line_sha256="0" * 64))), 1))
    C.append(("N4 new line hash tampered (line 1125)", post_p,
              wrec("n4", mod(lambda r: r["lines"][-1].update(new_line_sha256="f" * 64))), 1))
    C.append(("N5 pre pin tampered", post_p, wrec("n5", mod(lambda r: r.update(pre_sha256="1" * 64))), 1))
    C.append(("N6 post pin tampered", post_p, wrec("n6", mod(lambda r: r.update(post_sha256="2" * 64))), 1))
    l7 = list(L); del l7[499]
    C.append(("N7 line 500 deleted", wpost("n7", l7), appr_p, 1))
    l8 = list(L); x = [y for y in rec["lines"] if y["line"] == 440][0]
    i = l8[439].index(x["new_string"]) + 10
    l8[439] = l8[439][:i] + ("X" if l8[439][i] != "X" else "Y") + l8[439][i + 1:]
    C.append(("N8a one-character change inside the new string of line 440", wpost("n8a", l8), appr_p, 1))
    l8b = list(L); l8b[439] = ("X" if l8b[439][0] != "X" else "Y") + l8b[439][1:]
    C.append(("N8b one-character change outside the new string of line 440", wpost("n8b", l8b), appr_p, 1))
    import hashlib
    # N9: approved.json made self-consistent with the N8b post (line hash and post pin updated) -> hard-coded pins
    p9 = "\n".join(l8b).encode("utf-8")
    def upd9(r):
        r["post_sha256"] = hashlib.sha256(p9).hexdigest()
        for y in r["lines"]:
            if y["line"] == 440:
                y["new_line_sha256"] = hashlib.sha256(l8b[439].encode()).hexdigest()
    C.append(("N9 self-consistent approved.json for a one-character change", wpost("n9", l8b), wrec("n9", mod(upd9)), 1))
    C.append(("N10 extra line added to the approved set", post_p,
              wrec("n10", mod(lambda r: r["approved_lines"].append(1))), 1))
    b1 = os.path.join(X, "b1.md"); open(b1, "wb").write(post)
    C.append(("B1 exact byte copy of POST", b1, appr_p, 0))
    if prepared_b:
        # N11 (PREREG_ADDENDUM_2 §1): the prepared, NOT applied, Part B composition (lines 20/1107/1117 changed)
        C.append(("N11 prepared Part B composition (not applied) presented as the report", prepared_b, appr_p, 1))
        lb = open(prepared_b, "rb").read().decode("utf-8").split("\n")
        l12 = list(L); l12[1106] = lb[1106]
        C.append(("N12 only line 1107 of the prepared composition applied", wpost("n12", l12), appr_p, 1))
        l13 = list(L); l13[19] = lb[19]
        C.append(("N13 only the header note (line 20) applied", wpost("n13", l13), appr_p, 1))
        # N14 (PREREG_ADDENDUM_3 §4): only line 1117 of the prepared composition applied
        l14 = list(L); l14[1116] = lb[1116]
        assert l14[1116] != L[1116], "prepared line 1117 equals the Part A line"
        C.append(("N14 only line 1117 of the prepared composition applied", wpost("n14", l14), appr_p, 1))
    neg_ok = ben_ok = neg = ben = 0
    for c in C:
        name, pf, af, want = c[:4]
        code, fails = run(pf, af)
        ok = (code == 1) if want == 1 else (code == 0)
        if want == 1:
            neg += 1; neg_ok += ok
        else:
            ben += 1; ben_ok += ok
        print("%s | exit %d | %s | %s" % (name, code, ("REJECTED" if code else "PASS"), "; ".join(fails)[:300]))
    res = neg_ok == neg and ben_ok == ben
    print("CONTROLS: %s (negative rejected %d/%d; benign pass %d/%d)" % ("OK" if res else "FAILED", neg_ok, neg, ben_ok, ben))
    return 0 if res else 1


if __name__ == "__main__":
    sys.exit(main())
