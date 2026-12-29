"""Recalculate descriptive statistics only from disclosed tables."""
import csv
from pathlib import Path

def read(name):
    with (Path("data/lab/c1_virial")/(name+".csv")).open() as f:
        return list(csv.DictReader(line for line in f if not line.startswith("#")))

def stats(rows,*keys):
    for key in keys:
        x=[float(row[key]) for row in rows]
        print(key,len(x),min(x),max(x),max(map(abs,x)))

stats(read("family"),"dev_ratio","V1_ident1","V2_ident2")
trials=read("nonsolution_controls")
stats([r for r in trials if r["control"].startswith("b5")],"dev","V1","V2","psi_eq_L2rel")
print("smallest joint maximum",min(max(abs(float(r[key])) for key in ["V1","V2"])
                                   for r in trials if not r["control"].startswith("b0")))
alpha=[r for r in read("alpha_b_control") if float(r["h"])==.01]
stats(alpha,"direct_minus_derived","direct_minus_report")
for key in ["ratio_direct","pred_report_formula"]:
    x,y=[float(r[key]) for r in alpha if r["omega_hat"] in ["0.37612","0.82982"]]
    print(key,x,y,2*abs(x-y)/(x+y))
