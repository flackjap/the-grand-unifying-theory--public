"""Compare every main-table claim row (full line and the Kind, Status, Reviews/PRs cells) of the pre-r22 register
with a current register (revision 1: PREREG_R22_REV1 Q3 (k)). The pre-r22 register is reconstructed from the committed
register by removing the declared r16 lines and accepted only if its SHA-256 equals edits_r22.json pre_register_sha256.
Cells are split on ' | ' after stripping the outer bars, so rows with LaTeX bars are not dropped.
Usage: python3 -I sim/lab/d2_report/r22_s10/register_fields.py [current_register]"""
import hashlib, json, sys
E = json.load(open("data/lab/d2_report/r22_s10/edits_r22.json"))
REG = "publication/2026-12/CLAIMS_REGISTER.md"
L = open(REG).read().split("\n"); A = E["register_added_lines"]
p = next(i for i, x in enumerate(A) if x.startswith("### Per-entry notes, r16")) - 1
a1, a2 = A[:p], A[p:]; i = L.index(a1[0])
assert L[i:i + len(a1)] == a1; del L[i:i + len(a1)]
t = 1 if L[-1] == "" else 0
assert L[len(L) - t - len(a2):len(L) - t] == a2; del L[len(L) - t - len(a2):len(L) - t]
pre = "\n".join(L)
assert hashlib.sha256(pre.encode()).hexdigest() == E["pre_register_sha256"], "reconstructed pre-r22 register hash mismatch"
cur = open(sys.argv[1] if len(sys.argv) > 1 else REG).read()
def rows(t):
    T = t.split("\n"); s = next(i for i, l in enumerate(T) if l.startswith("| ID | Claim | Kind | Scope | Source |"))
    d, odd = {}, 0
    for l in T[s + 2:]:
        if not l.startswith("|"): break
        c = [x.strip() for x in l.strip().strip("|").split(" | ")]
        odd += len(c) != 7
        d[c[0]] = (c[2], c[-2], c[-1], l)
    return d, odd
(a, oa), (b, ob) = rows(pre), rows(cur)
diff = [k for k in a if a[k] != b.get(k)] + [k for k in b if k not in a]
print(f"main-table claim rows pre={len(a)} post={len(b)} (rows not splitting into 7 cells: pre={oa} post={ob}; compared by full line as well)")
print(f"rows with any change in Kind/Status/Reviews-PRs cell or full line: {len(diff)}")
for k in diff: print("CHANGED", k)
print("register_fields_unchanged:", "OK" if not diff else "FAIL")
sys.exit(1 if diff else 0)
