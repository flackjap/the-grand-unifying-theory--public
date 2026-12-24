#!/usr/bin/env python3
"""Line-level diff for task t1224-90a972 (D2 r30), PREREG §9. Stdlib only; run from the repository root:

    python3 -I sim/lab/d2_report/foundfix-t1224-90a972/line_diff.py [--report PATH] [--log PATH]

The pre-task text is rebuilt from the revised report and the committed original lines in
data/lab/d2_report/foundfix-t1224-90a972/pretask_lines.json. It is accepted only if its SHA-256
equals the recorded pre-task digest. Exit 0 = PASS, 1 = FAIL.
"""
import argparse, hashlib, json, sys
from pathlib import Path

DATA = Path("data/lab/d2_report/foundfix-t1224-90a972")
REPORT = "publication/2026-12/TECHNICAL_REPORT.md"
ALLOWED = {45, 60, 61, 79, 166, 167, 195, 200, 375, 376, 377, 378, 379, 461, 462, 463}
EDITORIAL_PREFIX = "*Editorial:* D2 r30 (lab task t1224-90a972"


def load_pretask_record():
    return json.loads((DATA / "pretask_lines.json").read_text(encoding="utf-8"))


def rebuild_pretask(revised_text, rec):
    """Return the pre-task text, or raise ValueError if it cannot be rebuilt to the recorded digest."""
    lines = revised_text.split("\n")
    if lines[-1] != "":
        raise ValueError("revised file does not end with a newline")
    lines = lines[:-1]
    n0 = rec["pre_line_count"]
    if len(lines) < n0:
        raise ValueError("revised file shorter than pre-task file")
    pre = lines[:n0]
    for k, v in rec["pre_lines"].items():
        pre[int(k) - 1] = v
    text = "\n".join(pre) + "\n"
    if hashlib.sha256(text.encode("utf-8")).hexdigest() != rec["pre_sha256"]:
        raise ValueError("rebuilt pre-task text does not match the recorded SHA-256")
    return text


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--report", default=REPORT)
    ap.add_argument("--log", default=None)
    a = ap.parse_args()
    rec = load_pretask_record()
    rev = Path(a.report).read_text(encoding="utf-8")
    out, ok = [], True
    try:
        pre = rebuild_pretask(rev, rec)
    except ValueError as e:
        out.append("ERROR: %s" % e)
        ok = False
        pre = None
    if pre is not None:
        P = pre.split("\n")[:-1]
        R = rev.split("\n")[:-1]
        n0 = len(P)
        changed = [i + 1 for i in range(n0) if P[i] != R[i]]
        appended = R[n0:]
        out.append("pre_sha256: %s" % hashlib.sha256(pre.encode("utf-8")).hexdigest())
        out.append("revised_sha256: %s" % hashlib.sha256(rev.encode("utf-8")).hexdigest())
        out.append("pre_lines: %d  revised_lines: %d  appended: %d" % (n0, len(R), len(appended)))
        out.append("changed_lines: %s" % ",".join(map(str, changed)))
        unlisted = sorted(set(changed) - ALLOWED)
        unchanged = sorted(ALLOWED - set(changed))
        if unlisted:
            ok = False
            out.append("FAIL: unlisted changed lines %s" % unlisted)
        if unchanged:
            ok = False
            out.append("FAIL: listed lines left unchanged %s" % unchanged)
        if len(appended) != 2 or appended[0] != "" or not appended[1].startswith(EDITORIAL_PREFIX):
            ok = False
            out.append("FAIL: appended block is not [empty line, D2 r30 editorial line]")
        for n in changed:
            out.append("--- L%d before: %s" % (n, P[n - 1]))
            out.append("+++ L%d after:  %s" % (n, R[n - 1]))
        for j, s in enumerate(appended):
            out.append("+++ L%d appended: %s" % (n0 + 1 + j, s))
    out.append("LINE_DIFF: %s" % ("PASS" if ok else "FAIL"))
    text = "\n".join(out) + "\n"
    if a.log:
        Path(a.log).write_text(text, encoding="utf-8")
    print(out[-1])
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
