import csv
from decimal import Decimal, ROUND_HALF_UP
import math
import subprocess
import sys
from pathlib import Path

exe, dest = sys.argv[1:]
out = Path(dest)
lab = Path("data/lab")
original = (lab/"b1/original.txt").read_text().splitlines()
doc = Path("docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md").read_text().splitlines()
printed = [[c.strip(" $") for c in l.split("|")[1:-1]] for l in doc[203:209]]
freq = [float(r[1]) for r in printed]
low = [.036, .05, .10, .15, .20]
steps = [.0002, .0001]
jobs = [(w,h,b) for w in freq+low for h,b in [(.04,48),(.02,48),(.02,64)]]
jobs += [(w+i*h,.02,48) for w in freq[1:] for h in steps for i in [-1,1]]
# Post-review grid strictly inside affected frequency bins.
grid=[(i,round(freq[i]+j*5e-7,7)) for i in (0,4,5) for j in range(-9,10)]
jobs += [(w,h,b) for i,w in grid for h,b in [(.04,48),(.02,48),(.02,64)]]
jobs += [(.47403,1,48)]
raw = subprocess.run([exe], input="".join("%s %s %s\n"%j for j in jobs),
                     text=True, capture_output=True, check=True, timeout=60)
results = [list(map(float,l.split())) for l in raw.stdout.splitlines()]
assert len(results)==len(jobs)
for job,row in zip(jobs[:-1],results[:-1]):
    if (job[0] not in freq+low and any(job[0]==w for _,w in grid)):
        continue
    assert row[-1] and all(map(math.isfinite,row)), (job,row)
assert results[-1][-1]==0 and max(map(abs,results[-1][6:8]))>1e-5
lookup = dict(zip(jobs,results))

def read(name):
    with (lab/name).open() as f:
        return list(csv.DictReader(f))

def save(name,rows):
    with (out/(name+".csv")).open("w",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=rows[0],lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

archive=read("b2_source_match.csv")
keys="Q E E_over_Q sigma0 f0".split()
rows=[]
for w in freq+low:
    a,b,c=[lookup[w,h,l] for h,l in [(.04,48),(.02,48),(.02,64)]]
    r=dict(zip("omega Q E E_over_Q sigma0 f0 tail_defect gradient_defect update R valid".split(),b))
    for i,key in enumerate(keys,1):
        r[key+"_err"]=abs(a[i]-b[i])+abs(c[i]-b[i])+abs(b[i])*1e-10
    if w in freq:
        ref=archive[freq.index(w)]
        assert float(ref["omega_target"])==w
        r["max_archive_rel"]=max(abs(r[k]/float(ref[k])-1) for k in keys[:3])
        r["archive_test"]="PASS" if r["max_archive_rel"]<1e-4 else "NOT-CONFIRMED"
    rows.append(r)
save("lowfreq",rows[6:])

def compare(table):
    flags=set()
    for r,line in zip(rows,table):
        for k,j in zip(keys,[4,5,6,0,2]):
            x=float(line[j])
            half=0.5*10**(-len(line[j].split(".")[1]))
            delta=abs(r[k]-x)
            status=("excess" if delta-r[k+"_err"]>half else
                    "inside" if delta+r[k+"_err"]<=half else "undecided")
            if status=="excess":
                flags.add((float(line[1]),k))
            if table is printed:
                r[k+"_print"]=x
                r[k+"_rel"]=delta/x
                r[k+"_round"]=status
    return flags

flags=compare(printed)
copy=[l[:] for l in printed]
assert compare(copy)==flags
copy[1][4]=f"{float(copy[1][4])+.02:.2f}"
assert compare(copy)==flags|{(.37612,"Q")} and (.37612,"Q") not in flags
save("source_rows",rows[:6])
family=[list(map(float,l.split())) for l in original[8:18]]
def rounded(x, template):
    return Decimal(str(x)).quantize(Decimal(template), rounding=ROUND_HALF_UP)

sensitivity=[]
for i,w in grid:
    line=printed[i]
    source=next(l.split() for l in original[8:18] if l.split()[1]==line[1])
    a,b,c=[lookup[w,h,l] for h,l in [(.04,48),(.02,48),(.02,64)]]
    rec=dict(printed_w=line[1],omega=w)
    rec["all_valid"]=all(v[-1] and all(map(math.isfinite,v)) for v in (a,b,c))
    match=rec["all_valid"]
    for n,(key,j) in enumerate(zip(keys,[4,5,6,0,2]),1):
        err=abs(a[n]-b[n])+abs(c[n]-b[n])+abs(b[n])*1e-10
        rec[key]=b[n]
        rec[key+"_err"]=err
        match &= all(rounded(b[n]+sign*err,source[j])==Decimal(source[j]) for sign in (-1,1))
        match &= rounded(source[j],line[j])==Decimal(line[j])
    rec["joint_match"]=match
    sensitivity.append(rec)
save("rounding",sensitivity)
loose=subprocess.run([exe,"--loose"],input=".47403 .02 48\n",text=True,
                     capture_output=True,check=True,timeout=60)
limited=list(map(float,loose.stdout.split()))
assert limited[-1]==0 and max(map(abs,limited[6:8]))>1e-5
slopes=[]
for w,line,ref in zip(freq[1:],printed[1:],archive[1:]):
    i=[r[1] for r in family].index(w)
    dw=w-family[i-1][1]
    dq=family[i][4]-family[i-1][4]
    sec=dq/dw
    hist=float(line[-1])
    assert (dq-.001)/(dw-.00001)-.05<=hist<=(dq+.001)/(dw+.00001)+.05
    x,y=[(lookup[w+h,.02,48][1]-lookup[w-h,.02,48][1])/(2*h) for h in steps]
    target=float(ref["dQ_domega_local"])
    passed=abs(x/y-1)<.01 and abs(y/target-1)<.01 and hist*y>0
    slopes.append(dict(omega=w,test="PASS" if passed else "NOT-CONFIRMED",prev=family[i-1][1],secant_rounded_inputs=sec,
                       printed=hist,coarse=x,fine=y,B2=target,error_pct=100*abs(hist/y-1)))
save("local_slopes",slopes)
samples=[(float(l.split()[2]),float(l.split("Q(r<20) =")[1].split()[0])) for l in original[34:43]]
dense=[(float(r["t"]),float(r["core_charge"])) for r in read("b1/timeseries.csv") if r["case"]=="baseline"]
exc=[]
for name,series in [("original",samples),("baseline",dense)]:
    values=[dict(series=name,t=t,Q=q,pct=100*abs(q/series[0][1]-1)) for t,q in series]
    peak=max(values,key=lambda v:v["pct"])
    exc.extend(values if name=="original" else [values[0],peak,values[-1]])
save("b1_excursion",exc)
with (out/"controls.log").open("w") as f:
    print("two iterations rejected",limited,file=f)
    print("joint rounding witnesses",[r["omega"] for r in sensitivity if r["joint_match"]],file=f)
    print("coarse rejected",results[-1],file=f)
    print("copy matches, +0.02 detected, original excesses",sorted(flags),file=f)
    print("max relative Q E ratio",max(r[k+"_rel"] for r in rows[:6] for k in keys[:3]),file=f)

    for tag in ["mfls_branch","refine","lowp","subnormal","prec"]:
        valid=[r for r in read("b2_"+tag+".csv") if r["valid"]=="1"]
        assert all(float(r["E_over_Q"])<1 and float(r.get("dQ_domega_local",r.get("dQ_domega")))<0 for r in valid)
        ws=[float(r["omega"]) for r in valid]
        print(tag,len(ws),min(ws),max(ws),file=f)
        if tag=="lowp":
            assert all(a<b for a,b in zip(ws,ws[1:]))
            gaps=[1-float(r["C_sigma"])*math.sqrt(2/float(r["Q"])) for r in valid]
            assert all(a<b for a,b in zip(gaps,gaps[1:]))
            print("lowest gap pct",100*gaps[0],file=f)
        if tag in ("lowp","subnormal"):
            print("sigma at minimum",valid[ws.index(min(ws))]["sigma0"],file=f)
