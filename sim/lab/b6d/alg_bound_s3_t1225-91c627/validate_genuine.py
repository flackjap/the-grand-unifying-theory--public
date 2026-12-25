#!/usr/bin/env python3
"""Revision 3: no-false-rejection check. validate_cert (revision-3 schema, node-count and NEG rules) on every genuine
stage-1, stage-2 and stage-3 certificate / GRADCHECK file; S3 and S1 files with their preregistered format and grid.
Usage (repository root): python3 -I sim/lab/b6d/alg_bound_s3_t1225-91c627/validate_genuine.py   (exit 1 if any rejected)"""
import importlib.util, os, sys, glob
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("c", "sim/lab/b6d/alg_bound_s3_t1225-91c627/combine.py")
C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
D3 = "data/lab/b6d/alg_bound_s3-t1225-91c627/raw"; D2 = "data/lab/b6d/alg_bound_s2-t1225-03ddfb/raw"; D1 = "data/lab/b6d/alg_bound-t1224-4a0c60"
cases = [(os.path.join(D3, f), "algb2", C.DIMS_S3) for f in ("h32_two35.txt", "h32_two36.txt", "h32_two37.txt", "GC_h32_two36.txt")]
cases += [(os.path.join(D3, f), "algb", C.DIMS_S1) for f in ("S1_R23.txt", "S1_R24.txt", "S1_R25.txt", "GC_S1_R24.txt")]
cases += [(p, None, None) for p in sorted(glob.glob(D2 + "/GC_*.txt") + glob.glob(D2 + "/h32_two3?.txt") + glob.glob(D2 + "/r52_*.txt"))]
cases += [(p, None, None) for p in sorted(glob.glob(D1 + "/raw_*.txt"))]
nb = 0
for p, f, d in cases:
    b = C.validate_cert(p, f, d); nb += bool(b)
    print("%s,%s,%s,%s" % (p, f, d, "; ".join(b)[:300] or "valid"))
print("genuine files:", len(cases), "rejected:", nb)
sys.exit(1 if nb else 0)
