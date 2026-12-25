"""Restore the 13 stage-4b segment stdouts (revision 1, packaging fix; no recomputation).

Revision 0 committed segments/<name>.seg<k>.out, but the repository .gitignore
(`*.out`) dropped them from the patch. Their SHA-256 digests had been recorded in
revision-0 SHA256SUMS.txt (copied verbatim to segments_rev0_out_digests.txt).
Each segment stdout is, by run_seg.sh construction (resume reprints the prefix),
a line prefix of the committed final output <name>.txt. This script finds, for
each digest, the unique line prefix of <name>.txt with that SHA-256, and writes it
to segments/<name>.seg<k>.out.txt (a non-ignored name). It fails unless exactly
one prefix matches. A SHA-256 match to the pre-loss digest means the restored
bytes equal the originally recorded bytes, up to SHA-256 second-preimage resistance.

usage: python3 -I restore_segment_stdouts.py data/lab/b6d/alg_bound_s4b-t1225-a6a97b
"""
import hashlib
import os
import sys

D = sys.argv[1]
digests = {}
for line in open(os.path.join(D, "segments_rev0_out_digests.txt")):
    h, p = line.split(None, 1)
    digests[os.path.basename(p.strip())] = h
ok = 0
for name, h in sorted(digests.items()):
    stem = name.split(".seg")[0]
    lines = open(os.path.join(D, stem + ".txt"), "rb").read().splitlines(keepends=True)
    hits = [k for k in range(len(lines) + 1)
            if hashlib.sha256(b"".join(lines[:k])).hexdigest() == h]
    if len(hits) != 1:
        print("FAIL", name, hits)
        continue
    k = hits[0]
    out = os.path.join(D, "segments", name + ".txt")
    with open(out, "wb") as f:
        f.write(b"".join(lines[:k]))
    assert hashlib.sha256(open(out, "rb").read()).hexdigest() == h
    print(f"OK {name}.txt = first {k}/{len(lines)} lines of {stem}.txt, "
          f"sha256 {h[:16]}... matches rev-0 digest")
    ok += 1
print(f"{ok}/{len(digests)} reconstructed and verified")
sys.exit(0 if ok == len(digests) == 13 else 1)
