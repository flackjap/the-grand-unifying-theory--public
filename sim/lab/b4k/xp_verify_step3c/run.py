import csv
import hashlib
from pathlib import Path
import subprocess
import sys
import time
from sign import F, determinant, read

base = Path("data/lab/b4k")
dest = Path(sys.argv[1])
old = list(csv.DictReader((base/"step3b/results.csv").open()))
pins = (base/"step3c/SHA256SUMS.txt").read_text().splitlines()


def outward(x,y,n):
    m = 10**n
    return (x*m//1, -(-y*m//1))


def ratios(m,unit,l,h):
    return outward((m-unit/2)/h,(m+unit/2)/l,4)


with (dest/"signs.csv").open("w") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow("setting,endpoint,hex,method,sign,lo,hi,exp2,seconds".split(","))
    for row in csv.DictReader((base/"step3c/bracket.csv").open()):
        a = row["setting"]
        r = old[2 if a=="A" else 0]
        path = dest/("k0_export_w%s00_r60_h01.txt" % row["omega"][-1])
        subprocess.run([dest/"export",row["omega"],"0.1","60",path],check=True)
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        print(a,digest,flush=True)
        if digest+"  "+path.name not in pins or digest != r["export_sha256"]:
            raise ValueError("export mismatch")
        K,G = read(path,599)
        pivots = []
        determinant(1797,K,G,F(0),6,pivots)
        print(a, "K negative, positive", pivots.count(-1), pivots.count(1))
        if (pivots.count(-1), pivots.count(1)) != (1,1796):
            raise ArithmeticError("inertia disagrees with inherited premise")
        p,m = map(F,(r["pred_mag"],r["obs_mag_A"]))
        unit = F("1e-14" if a=="A" else "1e-13")
        l,h = [F(float.fromhex(row["lam_"+side+"_hex"])) for side in ("lo","hi")]
        grid = 2**36
        if (l*grid,h*grid) != (p*grid//F("1.01"),-(-p*grid*F("1.01")//1)):
            raise ValueError("dyadics")
        print("printed lower minus dyadic", float(F(row["lam_lo"])-l))
        delta = (h-l)/8
        for name,z in zip(("lo","hi","inner_lo","inner_hi"),(l,h,l+delta,h-delta)):
            start = time.perf_counter()
            result = determinant(1797,K,G,z,6)
            record = [a,name,float(z).hex(),"interval4096",*result,
                      "%.4f"%(time.perf_counter()-start)]
            print(record,flush=True)
            w.writerow(record)
        print("ratio 1e-4",ratios(m,unit,l,h),"percent 1e-3",
              outward(100*(l/p-1),100*(h/p-1),3),
              "percent 1e-6",outward(100*(l/p-1),100*(h/p-1),6))
        print("inner ratio",ratios(m,unit,l+delta,h-delta),
              "decimal containment", F(row["lam_lo"]) < l+delta < p < h-delta < F(row["lam_hi"]))
        if a=="B":
            archive = F(r["stored_max_re"])
            print("archive",ratios(archive,unit,l,h),ratios(archive,unit,l+delta,h-delta))
