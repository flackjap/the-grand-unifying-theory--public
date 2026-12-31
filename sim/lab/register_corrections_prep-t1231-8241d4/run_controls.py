#!/usr/bin/env python3
"""Task t1231-8241d4: positive and negative controls for successor_check.py (PREREG §6).

    python3 -I sim/lab/register_corrections_prep-t1231-8241d4/run_controls.py PRE POST SCRATCHDIR

Every negative control is run twice: with all checks, and with --no-file-hash (so that rejection is shown to come from the
cell-level rules (c)-(g), not only from the file hashes). Scratch copies only. Exit 0 iff P1 passes in both modes and every
negative control is rejected in both modes.
"""
import json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SC = os.path.join(HERE, "successor_check.py")
APPROVED = os.path.join(HERE, "..", "..", "..", "data", "lab", "register_corrections_prep-t1231-8241d4", "approved.json")


def run(pre, post, approved, nofh):
    cmd = [sys.executable, "-I", "-B", SC, pre, post, "--approved", approved] + (["--no-file-hash"] if nofh else [])
    p = subprocess.run(cmd, capture_output=True, text=True)
    return p.returncode, [l for l in p.stdout.splitlines() if l.startswith("FAIL")][:2]


def main():
    pre, post, X = sys.argv[1], sys.argv[2], sys.argv[3]
    os.makedirs(X, exist_ok=True)
    P = open(pre, encoding="utf-8").read().split("\n")
    Q = open(post, encoding="utf-8").read().split("\n")
    rec = json.load(open(APPROVED, encoding="utf-8"))
    lines = [x["line"] for x in rec["approved"]]
    nonappr = next(i for i in range(1, len(P)) if i not in lines and P[i - 1].strip())

    def w(name, L):
        p = os.path.join(X, name)
        open(p, "w", encoding="utf-8", newline="").write("\n".join(L))
        return p

    cases = []
    cases.append(("P1 positive (head, dry run)", pre, post, APPROVED, True))
    Q1 = list(Q); Q1[nonappr - 1] += " "
    cases.append(("N1 extra unapproved edit (L%d)" % nonappr, pre, w("n1.md", Q1), APPROVED, False))
    Q2 = list(Q); Q2[lines[0] - 1] = P[lines[0] - 1]
    cases.append(("N2 dropped approved edit (L%d reverted)" % lines[0], pre, w("n2.md", Q2), APPROVED, False))
    Q3 = list(Q); Q3[lines[-1] - 1] = Q3[lines[-1] - 1].replace("not", "no", 1) if "not" in Q3[lines[-1] - 1] else Q3[lines[-1] - 1] + "x"
    cases.append(("N3 altered new string (L%d)" % lines[-1], pre, w("n3.md", Q3), APPROVED, False))
    Q4 = list(Q); Q4.insert(lines[1], Q[lines[1] - 1])
    cases.append(("N4 duplicated approved line (L%d)" % lines[1], pre, w("n4.md", Q4), APPROVED, False))
    # first run (disclosed in REPORT.md): .replace("|", "| ") was a no-op on a line without "|", so the pre-file was
    # unmodified and the control was not constructed; now one byte is appended and the change is asserted.
    P5 = list(P); P5[nonappr - 1] = P5[nonappr - 1] + " "
    assert P5 != P
    cases.append(("N5 modified pre-file (L%d)" % nonappr, w("n5_pre.md", P5), post, APPROVED, False))
    cases.append(("N6 swapped old/new (POST as PRE, PRE as POST)", post, pre, APPROVED, False))
    r7 = json.loads(json.dumps(rec)); h = r7["approved"][2]["new_line_sha256"]
    r7["approved"][2]["new_line_sha256"] = ("0" if h[0] != "0" else "1") + h[1:]
    a7 = os.path.join(X, "approved_tampered.json")
    with open(a7, "w", encoding="utf-8") as fh:
        json.dump(r7, fh, indent=1, sort_keys=True); fh.write("\n")
    cases.append(("N7 tampered approved record (L%d new hash)" % r7["approved"][2]["line"], pre, post, a7, False))

    allok = True
    for name, a, b, ap, expect_pass in cases:
        for nofh in (False, True):
            rc, why = run(a, b, ap, nofh)
            ok = (rc == 0) if expect_pass else (rc != 0)
            allok &= ok
            print("%s | mode=%s | exit %d | %s | %s" % (name, "no-file-hash" if nofh else "full", rc,
                                                        "AS EXPECTED" if ok else "UNEXPECTED", "; ".join(why) or "-"))
    print("CONTROLS: %s (%d cases x 2 modes)" % ("ALL AS EXPECTED" if allok else "FAILURE", len(cases)))
    return 0 if allok else 1


if __name__ == "__main__":
    sys.exit(main())
