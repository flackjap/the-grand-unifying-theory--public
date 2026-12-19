"""D2 r20 rev1 workspace manifest (review R7). Read-only on the workspace.

  snap ROOT OUT        SHA-256 manifest of every regular file under ROOT, excluding .git/, .lab/ and data/lab/scratch/
                       (the sanctioned scratch area); symlinks are listed as such.
  diff A B             compare two manifests; print each added/removed/changed path with IN-SCOPE / OUT-OF-SCOPE
                       against the task scope_paths; exit 1 if any OUT-OF-SCOPE difference.
  newer ROOT REF       list files (same exclusions) whose mtime is newer than REF (e.g. .lab/TASK.json, written when
                       the workspace snapshot was prepared), with the scope flag; exit 1 if any is OUT-OF-SCOPE.
                       This is an observation about file mtimes, not a proof of chronology.
Usage: python3 -I -B sim/lab/d2_report/r20_c1a_s4/manifest_r20.py MODE ARGS...
"""
import fnmatch
import hashlib
import json
import os
import sys

sys.dont_write_bytecode = True
SCOPE = ["publication/2026-12/TECHNICAL_REPORT.md", "publication/2026-12/CLAIMS_REGISTER.md",
         "docs/lab/D2_R20_REPORT.md", "data/lab/d2_report/r20_c1a_s4/*", "sim/lab/d2_report/r20_c1a_s4/*"]
EXCL = (".git/", ".lab/", "data/lab/scratch/")


def in_scope(p):
    return any(fnmatch.fnmatchcase(p, g) for g in SCOPE)


def walk(root):
    for d, dirs, files in os.walk(root):
        rel = os.path.relpath(d, root).replace(os.sep, "/")
        rel = "" if rel == "." else rel + "/"
        dirs[:] = sorted(x for x in dirs if not (rel + x + "/").startswith(EXCL))
        for f in sorted(files):
            yield rel + f, os.path.join(d, f)


def snap(root, out):
    m = {}
    for rel, full in walk(root):
        if os.path.islink(full):
            m[rel] = "symlink:" + os.readlink(full)
        else:
            with open(full, "rb") as fh:
                m[rel] = hashlib.sha256(fh.read()).hexdigest()
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(m, fh, indent=0, sort_keys=True)
    print(f"manifest: {len(m)} files")
    return 0


def diff(a, b):
    A, B = json.load(open(a)), json.load(open(b))
    bad = 0
    rows = [(p, "added" if p not in A else "removed" if p not in B else "changed")
            for p in sorted(set(A) | set(B)) if A.get(p) != B.get(p)]
    for p, k in rows:
        s = in_scope(p)
        bad += not s
        print(f"{k}: {p} [{'IN-SCOPE' if s else 'OUT-OF-SCOPE'}]")
    print(f"manifest diff: {len(A)} -> {len(B)} files, {len(rows)} differences, {bad} out of scope")
    return 1 if bad else 0


def newer(root, ref):
    t0 = os.stat(ref).st_mtime
    bad = n = 0
    for rel, full in walk(root):
        if os.lstat(full).st_mtime > t0:
            n += 1
            s = in_scope(rel)
            bad += not s
            print(f"newer: {rel} [{'IN-SCOPE' if s else 'OUT-OF-SCOPE'}]")
    print(f"files newer than {os.path.basename(ref)}: {n}, out of scope: {bad}")
    return 1 if bad else 0


if __name__ == "__main__":
    mode, args = sys.argv[1], sys.argv[2:]
    sys.exit({"snap": snap, "diff": diff, "newer": newer}[mode](*args))
