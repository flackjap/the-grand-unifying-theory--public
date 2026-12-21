#!/usr/bin/env python3
"""D2 r23: apply the §§7.9-7.12 corrections by exact content match (not by line number).

Usage:
  python3 -I sim/lab/d2_report/r23_s7/apply_r23.py PRE_EDIT_REPORT OUT_REPORT [BEFORE_AFTER_MD]

Each edit names a line prefix that must occur exactly once among the lines of
§§7.9-7.12 (from '### 7.9 Operational failures' up to '<!-- D2-SECTION-7-END -->')
of the pre-edit file; that whole line is replaced by the edit's new lines
('KEEP' stands for the old line itself). Lines outside the range are untouched.
If BEFORE_AFTER_MD is given, a verbatim before/after listing is written there.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from edits_r23 import EDITS  # noqa: E402

START = "### 7.9 Operational failures"
END = "<!-- D2-SECTION-7-END -->"


def main():
    src, dst = Path(sys.argv[1]), Path(sys.argv[2])
    lines = src.read_text(encoding="utf-8").split("\n")
    lo = next(i for i, l in enumerate(lines) if l.startswith(START))
    hi = next(i for i, l in enumerate(lines) if l.startswith(END))
    plan = {}
    for key, prefix, new in EDITS:
        hits = [i for i in range(lo, hi) if lines[i].startswith(prefix)]
        if len(hits) != 1:
            sys.exit("apply_r23: %s: prefix %r matches %d lines in §§7.9-7.12"
                     % (key, prefix, len(hits)))
        i = hits[0]
        if i in plan:
            sys.exit("apply_r23: %s: line %d already edited" % (key, i + 1))
        plan[i] = (key, [lines[i] if x == "KEEP" else x for x in new])
    out, ba = [], []
    for i, l in enumerate(lines):
        if i in plan:
            key, new = plan[i]
            out.extend(new)
            ba.append("### %s (pre-edit line %d)\n\nBefore:\n\n```text\n%s\n```\n\nAfter:\n\n```text\n%s\n```\n"
                      % (key, i + 1, l, "\n".join(new)))
        else:
            out.append(l)
    dst.write_text("\n".join(out), encoding="utf-8")
    if len(sys.argv) > 3:
        Path(sys.argv[3]).write_text("\n".join(ba), encoding="utf-8")
    print("apply_r23: %d edits applied" % len(plan))


if __name__ == "__main__":
    main()
