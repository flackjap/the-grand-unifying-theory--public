#!/usr/bin/env python3
"""Rebuild the hash-verified pre-edit drafts from the edited drafts and edited_lines.json (task t0101-e4bb21).

    python3 -I sim/lab/s1s2_apply_od021-t0101-e4bb21/reconstruct_pre.py OUT_DIR

Drops the one appended note line, restores each edited line's old text, and requires the planning-snapshot SHA-256.
If the in-tree drafts are still the pre-edit files (hash equal to the snapshot), they are copied unchanged.
"""
import json, sys
from pathlib import Path

sys.dont_write_bytecode = True  # no __pycache__ in the patch
sys.path.insert(0, str(Path(__file__).resolve().parent))
import spec  # noqa: E402
from common import DATA, h, fsha, lines_of  # noqa: E402


def main():
    out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    for d in (spec.S1, spec.S2):
        if fsha(d) == spec.PRE_FILE_SHA[d]:
            txt = Path(d).read_text(encoding="utf-8")
        else:
            rec = json.loads((DATA / "edited_lines.json").read_text(encoding="utf-8"))
            L = lines_of(d)
            if h(L[-1]) != h(spec.NOTES[d]):
                print("FAIL: %s last line is not the correction note" % d); return 1
            L = L[:-1]
            for r in rec:
                if r["draft"] == d:
                    if h(L[r["line"] - 1]) != r["new_sha256"] or h(r["old_text"]) != r["old_sha256"]:
                        print("FAIL: %s:%d does not match edited_lines.json" % (d, r["line"])); return 1
                    L[r["line"] - 1] = r["old_text"]
            txt = "\n".join(L) + "\n"
        if h(txt) != spec.PRE_FILE_SHA[d]:
            print("FAIL: reconstructed %s SHA-256 %s != snapshot" % (d, h(txt))); return 1
        (out / Path(d).name).write_text(txt, encoding="utf-8")
        print("PRE_SNAPSHOT %s %s" % (h(txt), d))
    return 0


if __name__ == "__main__":
    sys.exit(main())
