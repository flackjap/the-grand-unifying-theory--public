"""Record SHA-256 of the pre-edit report outside §10.4-§10.5 (and without the r22 header line) and of the
pre-edit register, using the checker's own strip rules. Usage: outside_hashes.py <pre_report> <pre_register>"""
import hashlib, json, sys
E = json.load(open("data/lab/d2_report/r22_s10/edits_r22.json"))
rep = open(sys.argv[1], "rb").read(); reg = open(sys.argv[2], "rb").read()
assert hashlib.sha256(rep).hexdigest() == E["pre_report_sha256"]
assert hashlib.sha256(reg).hexdigest() == E["pre_register_sha256"]
out, skip = [], False
for l in rep.decode().split("\n"):
    if l.startswith("### 10.4 "): skip = True
    if l == "<!-- D2-SECTION-10-END -->": skip = False
    if not skip: out.append(l)
json.dump({"report_outside": hashlib.sha256("\n".join(out).encode()).hexdigest(),
           "register_outside": hashlib.sha256(reg).hexdigest()},
          open("data/lab/d2_report/r22_s10/outside_sha256.json", "w"), indent=1)
print("ok")
