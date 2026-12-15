"""From workspace root run python3 -I sim/lab/errata_xverify_ab/replay.py.

Set LAB_SCRATCH to the existing workspace data/lab/scratch directory.
All outputs go to a fresh subdirectory. Fail on evidence manifest drift.
"""
import csv, hashlib, os, re, shutil, subprocess, time, tempfile
from pathlib import Path
root = Path.cwd()
scratch = os.getenv("LAB_SCRATCH")
if not scratch or Path(scratch).resolve() != root/"data/lab/scratch" or not Path(scratch).is_dir():
    raise SystemExit("Set LAB_SCRATCH to the existing workspace data/lab/scratch directory")
work = Path(tempfile.mkdtemp(dir=Path(scratch).resolve()))
print(work, flush=True)
reference = Path("data/lab/errata_xverify_ab")
out = work/reference
out.mkdir(parents=True)
lab = Path("data/lab")
log = (work/"rerun_summary.txt").open("w")
def note(*args):
    print(*args, file=log, flush=True)
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def run(cmd):
    start = time.monotonic()
    result = subprocess.run(cmd, shell=True, cwd=work, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    note(cmd, "seconds", round(time.monotonic()-start,3), "exit", result.returncode,
         "stdout+stderr", hashlib.sha256(result.stdout).hexdigest())
    if result.stdout:
        note(*[line for line in result.stdout.decode().splitlines() if "cache file" not in line][:8])
    result.check_returncode()
note("python3 -I sim/lab/errata_xverify_ab/replay.py from repository root. Commands below in fresh LAB_SCRATCH copy with identical paths. SHA-256.")
hist = Path("docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md")
src = Path("sim/e7_radial.cpp")
for p in [hist,src,Path("sim/lab/b1/run.py"),Path("sim/lab/c1_virial/run_all.sh"),Path("sim/lab/c1_virial/c1_virial.cpp")]:
    (work/p).parent.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(p,work/p)
    note(p,sha(p))
(work/lab/"b1").mkdir(parents=True)
run("c++ --version && python3 --version")
run("c++ -O3 -std=c++17 sim/e7_radial.cpp -o radial && ./radial >original.txt")
def compare(p,q):
    note(p.relative_to(work),sha(p),q,sha(q),"identical",sha(p)==sha(q))
compare(work/"original.txt",lab/"b1/original.txt")
# Preserve unrounded family coordinates for independent differencing.
(work/"family.cpp").write_text(src.read_text().replace("family.push_back(p);",
    'family.push_back(p); std::fprintf(stderr,"%.17g %.17g\\n",p.omega_hat,p.Q_hat);'))
run("c++ -O3 -std=c++17 family.cpp -o family && ./family >repeat.txt 2>family.txt")
note("family.txt",sha(work/"family.txt"),"repeat.txt",sha(work/"repeat.txt"))
run("python3 -I sim/lab/b1/run.py")
run("sh sim/lab/c1_virial/run_all.sh")
for name in ["b1/summary.csv","b1/timeseries.csv","c1_virial/nonsolution_controls.csv","c1_virial/alpha_b_control.csv","c1_virial/psi_tail.csv","c1_virial/run_log.txt"]:
    compare(work/lab/name,lab/name)

def rows(path):
    with path.open() as stream:
        return list(csv.DictReader(line for line in stream if not line.startswith("#")))
def save(name,header,body):
    with (out/name).open("w") as stream:
        w = csv.writer(stream,lineterminator="\n")
        w.writerow(header.split())
        w.writerows(body)
for f in ["summary.csv","timeseries.csv"]:
    a,b = work/lab/"b1"/f,lab/"b1"/f
    note(f,"equal after newline normalization",a.read_text()==b.read_text())
    for k in rows(b)[0]:
        pairs = [(x[k],y[k]) for x,y in zip(rows(a),rows(b)) if x[k]!=y[k]]
        if pairs:
            note(k,len(pairs),"differences, max absolute",max(abs(float(x)-float(y)) for x,y in pairs))
raw = (work/"original.txt").read_text()
samples = [tuple(map(float,m)) for m in re.findall(r"t = +([\d.]+).*?Q\(r<20\) = ([\d.]+) \| E_tot = ([\d.]+)",raw)]
assert len(samples)==9
stationary = float(re.search(r"E_hat = ([\d.]+), Q_hat",raw)[1])
dense = rows(work/lab/"b1/timeseries.csv")
losses = {}
results = []
for case in ["archive"]+[r["case"] for r in rows(work/lab/"b1/summary.csv")]:
    series = samples if case=="archive" else [(float(r["t"]),float(r["core_charge"]),float(r["energy_with_tail"])) for r in dense if r["case"]==case]
    _,q,e = series[0]
    _,q1,e1 = series[-1]
    peak,t = max((100*abs(x-q)/q,t) for t,x,_ in series)
    if case == "baseline":
        outside = [timepoint for timepoint,x,_ in series if 100*abs(x-q)/q >= .003]
        note("baseline below 0.003%, total, first and last outside",len(series)-len(outside),len(series),min(outside),max(outside))
    loss = losses[case] = e-e1
    excess = e-stationary if case=="archive" else float(next(r["initial_energy_above_stationary"] for r in rows(work/lab/"b1/summary.csv") if r["case"]==case))
    results.append([case,len(series),q,q1,100*(q1-q)/q,peak,t,e,e1,loss,excess,100*loss/e,100*loss/excess if case!="zero" else ""])
save("charge.csv","case n Q0 Q160 end_pct max_pct peak_t E0 E160 loss excess total_pct excess_pct",results)
note("archive charge differences from 69.584",samples[0][1]-69.584,samples[-1][1]-69.584)
note("archive excursions %",[(t,100*abs(x-samples[0][1])/samples[0][1]) for t,x,_ in samples])
for c in ["small","large","half_step"]:
    note(c,"absolute loss difference",abs(losses[c]-losses["baseline"]))
def branch(name):
    p = lab/("b2_"+name+".csv")
    note(p,sha(p))
    return [r for r in rows(p) if r["valid"]=="1"]
family = [tuple(map(float,line.split())) for line in (work/"family.txt").read_text().splitlines()]
history = hist.read_text().splitlines()
slopes = []
for i,r in enumerate(branch("source_match")[1:],205):
    target = float(r["omega_target"])
    j = next(j for j,(w,q) in enumerate(family) if round(w,5)==target)
    w,q = family[j]
    v,z = family[j-1]
    sec = (q-z)/(w-v)
    local = float(r["dQ_domega_local"])
    printed = float(history[i-1].split("$")[-2])
    if j+1 < len(family):
        u,y = family[j+1]
        note(i,"forward, two-sided chord",(y-q)/(u-w),(y-z)/(u-v))
    slopes.append([i,v,z,w,q,sec,printed,abs(sec-printed),target,local,100*abs(printed/local-1)])
save("slopes.csv","line prev_w prev_Q w Q secant printed abs_delta target local printed_error_pct",slopes)
checks = []
for name in ["mfls_branch","refine","lowp","subnormal","prec"]:
    data = branch(name)
    for tol in sorted(set(r.get("rtol","-") for r in data)):
        part = sorted([r for r in data if r.get("rtol","-")==tol],key=lambda r:float(r["p"]))
        omega = [float(r["omega"]) for r in part]
        checks.append([name,tol,len(part),min(omega),max(omega),part[omega.index(min(omega))].get("sigma0",""),
            max(float(r["E"])/float(r["Q"]) for r in part),max(float(r.get("dQ_domega_local",r.get("dQ_domega"))) for r in part),
            all(x<y for x,y in zip(omega,omega[1:])) if name!="prec" else "mixed settings"])
save("branch.csv","suite rtol valid min_w max_w sigma_at_min max_E_Q max_slope monotone_by_p",checks)
cdir = work/lab/"c1_virial"
controls = [r for r in rows(cdir/"nonsolution_controls.csv") if r["control"].startswith("b5")]
alpha = [r for r in rows(cdir/"alpha_b_control.csv") if r["h"]=="0.010"]
stats = []
for group,key in [(controls,"dev"),(controls,"V1"),(controls,"psi_eq_L2rel"),(alpha,"direct_minus_derived"),(alpha,"direct_minus_report"),(alpha,"direct_minus_corrected")]:
    vals = [float(r[key]) for r in group]
    stats.append([key,min(vals),max(vals),min(map(abs,vals)),max(map(abs,vals))])
save("residuals.csv","key min max min_abs max_abs",stats)
for key in ["ratio_direct","pred_report_formula","pred_corrected_mapping"]:
    x,y = [float(r[key]) for r in alpha if r["omega_hat"] in ["0.37612","0.82982"]]
    note(key,x,y,"eta",2*abs(x-y)/(x+y))
note("tail exponent",float(rows(cdir/"psi_tail.csv")[0]["C_over_kappa"])-1)
# Extract literal spans only from candidate quote lines and secondary quotations.
candidate = Path("research/errata-proposals/ERRATA_CANDIDATES.md")
note(candidate,sha(candidate))
items = candidate.read_text().split("### E-")[1:12]
for item in items:
    for line in item.splitlines():
        if line.startswith("- **Quote") and "Quote (b)" not in line:
            n = int(re.search(r"md:(\d+)",line)[1])
            literal = line.split('"')[1]
            pos = 0
            for fragment in literal.split("…"):
                if not fragment.strip():
                    continue
                loc = history[n-1].find(fragment,pos)
                note(item[:2],n,repr(fragment),"offset",loc)
                pos = loc+len(fragment)
for n,fragment in [(40,items[7].split('('+'"')[1].split('"')[0].split("…")[0]),
                   (262,items[8].split('('+'"')[1].split('"')[0]),
                   (202,items[6].split("column header ")[1].split(")")[0]),
                   (205,"$-882.6$"),(209,"$-74.4$")]:
    note(n,repr(fragment),"offset",history[n-1].find(fragment))
with (out/"SHA256SUMS.txt").open("w") as manifest:
    for p in sorted(out.glob("*.csv")):
        print(sha(p),p.relative_to(work),sep="  ",file=manifest)
        note(p.relative_to(work),sha(p))

# Resolve strict inequality independently of the CSV's %+.6e formatting.
vir = Path("sim/lab/c1_virial/c1_virial.cpp")
code = vir.read_text()
assert code.count("%.16f,%+.6e,")==1
(work/"precision.cpp").write_text(code.replace("%.16f,%+.6e,","%.16f,%+.17e,"))
run("mkdir precision && c++ -O2 -std=c++17 -Wall -Wextra -o precise precision.cpp && ./precise all precision >precision.log")
p = work/"precision/nonsolution_controls.csv"
note("precision.log",sha(work/"precision.log"),"precision/nonsolution_controls.csv",sha(p))
note("b5 max abs dev at extended print precision",max(abs(float(r["dev"])) for r in rows(p) if r["control"].startswith("b5")))
note("Cache-file diagnostics from system tool wrappers omitted from displayed output, included in stream digests.")
if (out/"SHA256SUMS.txt").read_bytes() != (reference/"SHA256SUMS.txt").read_bytes():
    raise SystemExit("Replay differs from the reference manifest")
for p in out.glob("*.csv"):
    if p.read_bytes() != (reference/p.name).read_bytes():
        raise SystemExit(f"Reference CSV differs from replay: {p.name}")
note("Replay manifest and all four CSV files match the reference byte for byte.")
