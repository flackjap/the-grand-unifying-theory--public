"""Task t1220-ecdb9d (packaging only): lossless consolidation of the t1220-663391 patch files, and their byte-exact
reconstruction.  stdlib only.  No spectrum is computed; no rule, tolerance or comparison is touched.

Usage (from the repository root):
  python3 -I sim/lab/b4s/reexec_t1220-b1229c/pack_tables.py pack <earlier_data_dir> <out_dir>
      Build the consolidated tables in <out_dir> from the earlier per-file layout in <earlier_data_dir>
      (run once, by the packaging author, on the hash-verified earlier files).
  python3 -I sim/lab/b4s/reexec_t1220-b1229c/pack_tables.py unpack <committed_data_dir> <out_dir>
      Re-create every merged earlier file under <out_dir> with its earlier relative path, then verify each one against
      the SHA-256 recorded in <committed_data_dir>/FILE_DISPOSITION.csv.  Prints one line per file and a summary
      line "RECONSTRUCT: n/n byte-identical".  Exit 1 on any mismatch.

Consolidated formats (all lossless; every earlier file ends in a newline and contains no CR):
  runs_<type>.csv   For <type> in spectrum_summary, top_eigenvalues, background, spectrum_supplementary_h005, verdicts.
                    Header "run," + the (identical) earlier header; every data line of run_<X>/<type>.csv prefixed
                    "<X>,".  Reconstruction strips the first field.
  cmp_consolidated.csv
                    One row per line of cmp_A.txt ... cmp_D.txt: run,line_no,section,item,result,text.  "text" is the
                    exact earlier line; section/item/result are a parse of it (item column for machine reading).
  logs_bundle.csv, integrity_manifests.csv
                    One row per line: path,line_no,text (csv-quoted), path relative to the reexec data directory.
"""
import csv
import hashlib
import os
import sys

RUNS = ("A", "B", "C", "D")
TYPES = ("spectrum_summary", "top_eigenvalues", "background", "spectrum_supplementary_h005", "verdicts")
LOGS = ["run_%s/controls.txt" % r for r in RUNS] + ["run_C/toolchain.txt", "controls.log", "g5_controls.log",
                                                   "counterexample_r1.log", "counterexample_r5.log"]
MANIFESTS = ["manifest_before.txt", "manifest_after.txt", "manifest_check.txt", "frozen_manifest_before.txt",
             "frozen_manifest_after.txt", "manifest_r3_before.txt", "manifest_r3_after.txt", "manifest_r3_check.txt",
             "manifest_r4_check.txt"]


def lines(p):
    with open(p, newline="") as fh:
        t = fh.read()
    assert t.endswith("\n") and "\r" not in t, p
    return t[:-1].split("\n")


def parse_cmp(line, section):
    s = line.strip()
    if s.startswith("==") and s.endswith("=="):
        return s.strip("= ").strip(), "", ""
    if not s:
        return section, "", ""
    if s.startswith("omega="):
        parts = s.split()
        item = " ".join(parts[:2])
        rest = s[len(item):].strip()
        if section.startswith("R1"):
            return section, item, rest.split()[0]
        return section, item, " ".join(rest.split()[:2])
    if "=" in s and ":" not in s.split("=")[0] and " " not in s.split("=")[0]:
        k, _, v = s.partition("=")
        return section, k, v
    if ": " in s:
        k, _, v = s.rpartition(": ")
        return section, k, v
    return section, s, ""


def write_csv(path, header, rows):
    with open(path, "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def pack(src, out):
    os.makedirs(out, exist_ok=True)
    for t in TYPES:
        hdr = None
        body = []
        for r in RUNS:
            ls = lines(os.path.join(src, "run_%s" % r, t + ".csv"))
            assert hdr in (None, ls[0])
            hdr = ls[0]
            body += ["%s,%s" % (r, x) for x in ls[1:]]
        with open(os.path.join(out, "runs_%s.csv" % t), "w", newline="") as fh:
            fh.write("\n".join(["run," + hdr] + body) + "\n")
    rows = []
    for r in RUNS:
        sec = ""
        for i, x in enumerate(lines(os.path.join(src, "cmp_%s.txt" % r)), 1):
            sec, item, res = parse_cmp(x, sec)
            rows.append([r, i, sec, item, res, x])
    write_csv(os.path.join(out, "cmp_consolidated.csv"), ["run", "line_no", "section", "item", "result", "text"], rows)
    for name, files in (("logs_bundle.csv", LOGS), ("integrity_manifests.csv", MANIFESTS)):
        rows = [[f, i, x] for f in files for i, x in enumerate(lines(os.path.join(src, f)), 1)]
        write_csv(os.path.join(out, name), ["path", "line_no", "text"], rows)


def unpack(cd, out):
    files = {}
    for t in TYPES:
        ls = lines(os.path.join(cd, "runs_%s.csv" % t))
        assert ls[0].startswith("run,")
        for r in RUNS:
            files["run_%s/%s.csv" % (r, t)] = [ls[0][4:]] + [x[2:] for x in ls[1:] if x.startswith(r + ",")]
    with open(os.path.join(cd, "cmp_consolidated.csv"), newline="") as fh:
        for row in csv.DictReader(fh):
            files.setdefault("cmp_%s.txt" % row["run"], []).append((int(row["line_no"]), row["text"]))
    for name in ("logs_bundle.csv", "integrity_manifests.csv"):
        with open(os.path.join(cd, name), newline="") as fh:
            for row in csv.DictReader(fh):
                files.setdefault(row["path"], []).append((int(row["line_no"]), row["text"]))
    for k, v in files.items():
        if v and isinstance(v[0], tuple):
            v.sort()
            assert [n for n, _ in v] == list(range(1, len(v) + 1)), k
            files[k] = [x for _, x in v]
    want = {}
    with open(os.path.join(cd, "FILE_DISPOSITION.csv"), newline="") as fh:
        for row in csv.DictReader(fh):
            if row["disposition"] == "MERGED":
                want[row["earlier_path"].split("reexec-t1220-b1229c/", 1)[1]] = row["sha256"]
    bad = 0
    for k in sorted(set(want) | set(files)):
        if k not in files or k not in want:
            print("MISSING-OR-UNLISTED %s" % k)
            bad += 1
            continue
        data = ("\n".join(files[k]) + "\n").encode()
        p = os.path.join(out, k)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "wb") as fh:
            fh.write(data)
        h = hashlib.sha256(data).hexdigest()
        ok = h == want[k]
        bad += not ok
        print("%s %s %s" % ("OK      " if ok else "MISMATCH", h, k))
    print("RECONSTRUCT: %d/%d byte-identical" % (len(want) - bad, len(want)))
    return 1 if bad else 0


if __name__ == "__main__":
    if len(sys.argv) != 4 or sys.argv[1] not in ("pack", "unpack"):
        sys.exit(__doc__)
    if sys.argv[1] == "pack":
        pack(sys.argv[2], sys.argv[3])
    else:
        sys.exit(unpack(sys.argv[2], sys.argv[3]))
