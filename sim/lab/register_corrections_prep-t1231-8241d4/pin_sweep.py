#!/usr/bin/env python3
"""Task t1231-8241d4: static pin sweep (PREREG §6 sweep and §7 Part B rule). Reads only.

    python3 -I sim/lab/register_corrections_prep-t1231-8241d4/pin_sweep.py --root . --part A|B --out FILE

Part A: committed scripts under sim/ that contain the register's head SHA-256 (full, or a >=8-hex prefix) or name CLAIMS_REGISTER.md.
Part B: committed scripts under sim/ that reference check_register.py, a review_mapping_r*.json or another sim/lab/d1_register file;
each is classified PIN-CHECKER-HASH (contains the checker's SHA-256 or a >=8-hex prefix), PIN-MAPPING-HASH (contains a mapping
file's SHA-256/prefix), PIN-MAPPING-LIST (enumerates review_mapping file names as a closed list, e.g. 'review_mapping_r13' as the last),
RUNS-CHECKER (invokes check_register.py), PIN-OUTPUT (quotes a check_register.py result line, e.g. 'RESULT: FAIL (' or
'problems)' or 'not accounted for'), else REFERENCE-ONLY. Our own task directory is excluded.
"""
import argparse, hashlib, os, re, sys

OWN = "register_corrections_prep-t1231-8241d4"
EXT = (".py", ".sh", ".cpp", ".mk", ".txt", ".json")


def sha_file(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def hits_hash(text, h):
    if h in text:
        return "full"
    for m in re.finditer(r"[0-9a-f]{8,64}", text):
        t = m.group(0)
        if h.startswith(t) and len(t) >= 8:
            return "prefix:" + t
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--part", choices=["A", "B"], required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    R = a.root
    reg_h = sha_file(os.path.join(R, "publication/2026-12/CLAIMS_REGISTER.md"))
    chk_h = sha_file(os.path.join(R, "sim/lab/d1_register/check_register.py"))
    dreg = os.path.join(R, "sim/lab/d1_register")
    maps = {f: sha_file(os.path.join(dreg, f)) for f in sorted(os.listdir(dreg)) if f.startswith("review_mapping_r")}
    files = []
    for dp, dn, fn in os.walk(os.path.join(R, "sim")):
        dn[:] = sorted(d for d in dn if d != OWN and d != "__pycache__")
        for f in sorted(fn):
            if f.endswith(EXT) and not (a.part == "B" and dp.endswith("d1_register") and f.endswith(".json")):
                files.append(os.path.join(dp, f))
    out = []
    for p in files:
        rel = os.path.relpath(p, R)
        try:
            t = open(p, encoding="utf-8", errors="replace").read()
        except OSError:
            continue
        if a.part == "A":
            hh = hits_hash(t, reg_h)
            if hh or "CLAIMS_REGISTER" in t:
                out.append("%s | %s" % (rel, ("PIN-REGISTER-HASH(%s)" % hh) if hh else "READS-OR-NAMES-REGISTER"))
            continue
        if not re.search(r"check_register\.py|review_mapping_r|d1_register", t):
            continue
        cls = []
        hc = hits_hash(t, chk_h)
        if hc:
            cls.append("PIN-CHECKER-HASH(%s)" % hc)
        for f, h in maps.items():
            hm = hits_hash(t, h)
            if hm:
                cls.append("PIN-MAPPING-HASH(%s,%s)" % (f, hm))
        if re.search(r"review_mapping_r1[0-3]\.json", t) and re.search(r"glob|listdir|sorted\(", t) and "review_mapping_r" in t:
            cls.append("MAY-ENUMERATE-MAPPINGS")
        if re.search(r"check_register\.py", t) and re.search(r"subprocess|run\(|python3", t):
            cls.append("RUNS-CHECKER")
        if re.search(r"RESULT: (FAIL|PASS)|problems\)|not accounted for", t):
            cls.append("PIN-OUTPUT-OR-PARSES-OUTPUT")
        out.append("%s | %s" % (rel, ", ".join(cls) or "REFERENCE-ONLY"))
    with open(a.out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("# pin sweep part %s (static); register sha256 %s; check_register.py sha256 %s\n" % (a.part, reg_h[:16], chk_h[:16]))
        fh.write("\n".join(out) + "\n")
        fh.write("# %d files listed\n" % len(out))
    print("pin sweep part %s: %d files listed -> %s" % (a.part, len(out), a.out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
