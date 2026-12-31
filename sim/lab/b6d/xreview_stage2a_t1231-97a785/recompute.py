"""Independent implementation from the frozen definitions and solver tail."""
import csv, hashlib, os
from math import pi, hypot, expm1, log
from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP

D = Path('data/lab/b6d')
A = D/'stage2'
O = D/'xreview_stage2a-t1231-97a785'
R = Path('research/track-b/B6d-two-body-solver-control')
S = Path(__file__).resolve().parent.relative_to(Path.cwd())
W = Path(os.environ['LAB_SCRATCH'])
C = Path('publication/2026-12/CLAIMS_REGISTER.md')
P = R/'PREREG_STAGE2.md'
M = A/'SHA256SUMS.txt'
reg = R/'xreview-stage2a-t1231-97a785'
inputs = [P,M,C,R/'REPORT_STAGE2.md',Path('research/track-b/B6c-two-body-force-convergence/REPORT.md'),
          Path('sim/lab/b6d/e7_two_body_b6d.cpp'),reg/'PREREG.md',reg/'PREREG.sha256.txt',
          Path('Makefile'),Path('sim/verify_regressions.cpp')]
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
    inputs.append(p)
    with p.open() as f:
        return list(csv.DictReader(f))
def write(name, header, rows):
    with (O/name).open('w') as f:
        w = csv.writer(f,lineterminator='\n')
        w.writerow(header.split())
        w.writerows(rows)
for line in M.read_text().splitlines():
    h,path = line.split()
    if path in ('gate.csv','ladder.csv','verdict.csv',str(P)):
        assert digest(P if path==str(P) else A/path)==h
assert digest(P)=='99aaeb27fc36c6b1146df623798b432f77e4196b59d3fd8470346738cd39e066'
assert all(x['identical']=='1' for x in read(A/'gate.csv'))
L = read(A/'ladder.csv')
V = read(A/'verdict.csv')
B = ('G_ref','G_h32','G_h16','G_r80')
G = B+('G_r52','G_z60')
H = (B[1],B[0],B[2])
centers = (24,30,36)
limits = (1,1.1,1.9)
caps = (5000,1000000)
keys = [(g,r) for g in G for r in centers]
binding = keys[:12]
rows = {(x['id'],int(float(x['R'])),int(x['cap'])):x for x in L}
assert len(rows)==len(L)==120
assert all(x['kind']==('two' if r else 'single0') and x['job_done']=='1'
           for (g,r,c),x in rows.items())
final = [x for x in L if int(x['cap'])==caps[1]]
assert all(x['converged']=='1' and float(x['max_update'])<1e-11 for x in final)

def calculate(g,r,c,data=rows):
    def val(j,k):
        return float(data[g,j,c][k])
    C1 = val(0,'S1_C_1d')
    E = val(0,'E_tot')
    def energy(j):
        return (val(j,'E_tot')-2*E)-(1-C1/j)*val(0,'S1_omega')*(val(j,'Q_tot')-2*val(0,'Q_tot'))
    d = (energy(r-1)-energy(r+1))/2
    f = val(r,'F_ext')
    a = (r/2)**2
    def tail(t):
        w = a+t*t
        return pi*C1**2*(a/w**2-2/w)
    ratios = (f/(-E**2/(4*pi*r*r)),val(r,'F_raw')/(tail(0)-tail(val(r,'Lr'))),d/f)
    return [100*(x-1) for x in ratios]+[energy(r),d,d/f,f]

X = {(*k,c):calculate(*k,c) for k in keys for c in caps}
def maxima(domain, values=X):
    if set(domain)!=set(binding):
        return 'INCOMPLETE'
    return [max((abs(values[(*k,caps[1])][i]),k) for k in domain) for i in range(3)]
peaks = maxima(binding)
def order(a,b,d):
    if b==d:
        return None
    y = (a-b)/(b-d)
    def ratio(p):
        return expm1(p*log(.32/.25))/-expm1(p*log(.16/.25))
    l,u = 1e-6,8.
    if not ratio(l)<y<ratio(u):
        return None
    for _ in range(60):
        m = (l+u)/2
        if ratio(m)<y:
            l=m
        else:
            u=m
    return m

def compare():
    checks=[]
    locations={k for v,k in peaks}|{('G_r52',36)}
    assert locations=={(g,36) for g in ('G_r52','G_h16','G_h32')}
    for g,r in sorted(locations):
        for j in (0,r-1,r,r+1):
            with (W/f'{g}.{j}').open() as fp:
                raw=list(csv.reader(fp))
            s1,=[a for a in raw if a[0]=='S1']
            for c in caps:
                a,=[a for a in raw if a[:2]==['CK',str(c)]]
                x=rows[g,j,c]
                fields=list(x)[3:]
                vals=a[1:]+[s1[1],s1[4]]
                assert len(fields)==len(vals)
                for name,v in zip(fields,vals):
                    status='yes' if v==x[name] else 'no'
                    if name=='wall_s':
                        status,v='excluded',''
                    checks.append((g,j,c,name,x[name],v,status))
    write('resolve_compare.csv','grid R cap field archived rerun match',checks)
    assert all(x[-1]!='no' for x in checks)

numbers=[]
def add(n,label,q,v,src,ok=None):
    if ok is None:
        ok=str(q)==str(v)
    numbers.append((f'B6D-{n:02}',label,q,v,src,'yes' if ok else 'no'))
def rounded(n,label,q,v,src):
    add(n,label,q,v,src,Decimal(str(v)).quantize(Decimal(q),rounding=ROUND_HALF_UP)==Decimal(q))
def audit():
    for i,(v,k) in enumerate(peaks):
        src=f'ladder {k} final X{i+1}, verdict bound ALL X{i+1}'
        t=limits[i]
        rounded(4,'maximum %',('0.9346','1.0892','1.8918')[i],v,src)
        rounded(4,'margin pp',('0.065','0.011','0.008')[i],t-v,src)
        add(4,'max R0',36,k[1],src)
        add(4,'threshold %',t,t,'PREREG_STAGE2 §7(i)')
        add(4,'HOLDS count',12,sum(abs(X[(*key,caps[1])][i])<=t for key in binding),src)
        delta=max(abs(X[(*key,caps[0])][i]-X[(*key,caps[1])][i]) for key in keys)
        bound=(.044,.044,.55)[i]
        add(8,f'X{i+1} max change pp',f'≤{bound}',delta,'ladder all paired X, verdict cell delta_pp',delta<=bound)
    for n,domain in [(4,B),(5,G)]:
        add(n,'grids',sorted(domain),sorted(set(x['id'] for x in L if n==5 or x['id'] in B)),'ladder id')
        add(n,'centers',list(centers),sorted({int(x['R0']) for x in V if x['section']=='cell'}),'verdict cell R0')
    add(5,'G_r40 or R0=20 present',False,any(g=='G_r40' or r==20 for g,r,c in rows),'ladder id,R')
    add(5,'retest grid count',6,len(set(x['id'] for x in L)),'ladder id')
    add(5,'binding grid count',4,len({x['grid'] for x in V if x['section']=='bound' and x['grid']!='ALL'}),'verdict bound grid')
    add(7,'quantities',4,len(X['G_ref',24,5000][3:]),'PREREG_STAGE2 §7(iii) EQ,D1,X3,F')
    add(7,'spacings',3,len({x['h'] for x in L if x['id'] in H}),'ladder h triple h')
    add(7,'boxes',1,len({(x['Lrho'],x['Lz_req']) for x in L if x['id'] in H}),'ladder h triple Lrho,Lz_req')
    for c,q in zip(caps,('1.9932','2.0065')):
        rounded(5,'F1 % '+str(c),q,X['G_r52',36,c][0],'ladder G_r52 36 X1, verdict F1 a3')
    add(5,'threshold %',2,2,'PREREG_STAGE2 §6 a3')
    for g,i,q in [('G_r52',1,'2.520'),('G_r52',2,'-3.8895'),('G_z60',2,'-2.390')]:
        rounded(6,'final %',q,X[g,36,caps[1]][i],f'ladder {g} 36 X{i+1}, verdict cell converged')
    rounded(6,'report double rounding','-3.890',round(X['G_r52',36,caps[1]][2],4),'REPORT_STAGE2:149 via 4 decimals')
    add(8,'converged',60,len(final),'ladder final converged,max_update')
    for op,q in [(min,'2.2'),(max,'8.2')]:
        rounded(8,op.__name__+' cap multiple',q,op(int(x['n']) for x in final)/5000,'ladder final n / 5000')
    for n in (4,5,6,8,9,11):
        add(n,'update tolerance',1e-11,max(float(x['max_update']) for x in final),'ladder final max_update',all(float(x['max_update'])<1e-11 for x in final))
    add(10,'near 0.01 pp (two closest)',.01,[round(t-v,2) for t,(v,k) in zip(limits[1:],peaks[1:])],'verdict bound X2,X3 margin_pp',all(round(t-v,2)==.01 for t,(v,k) in zip(limits[1:],peaks[1:])))
    for c in caps:
        count=[0]*4
        for r in centers:
            def triple(i):
                return [X[g,r,c][i] for g in H]
            def spread(i):
                return max(abs(y/triple(i)[1]-1) for y in triple(i))
            T=max(2,200*hypot(spread(4),spread(6)))
            for i in range(4):
                p=order(*triple(i+3))
                count[i]+=int(p is not None)
                add(7,f'fit {i+3} {r} {c}','defined' if c==caps[1] and i<3 else 'NA',p if p else 'NA',f'ladder h triple EQ,D1,X3,F column {i+3}',bool(p)==(c==caps[1] and i<3))
            a,b,d=triple(0)
            p=order(a,b,d) or 2
            rich=d+(d-b)/((.25/.16)**p-1)
            for domain in (B,G):
                fs=[abs(X[g,r,c][6]) for g in domain]
                width=100*(max(fs)/min(fs)-1)
                source=f'ladder {len(domain)} grids R0={r} cap={c}'
                add(5,'a2 %','≤2',width,source+' F_ext',width<=2)
                add(5,'Richardson %','abs≤2',rich,source+' h triple X1',abs(rich)<=2)
            for g in G:
                u,v,w,e,d1,ratio,f=X[g,r,c]
                src=f'ladder {g} {r} cap={c}'
                flags=[d1<0 and f<0,abs(u)<=2,abs(v)<=2,abs(w)<=T]
                expected=[True,not(g=='G_r52' and r==36 and c==caps[1]),not(g=='G_r52' and r==36),not(g in ('G_r52','G_z60') and r==36)]
                for i,name in enumerate(('a1','a3','b','c')):
                    add(5 if i<2 else 6,name,expected[i],flags[i],src+' D1,F_ext,X1..3 T='+str(T))
        add(7,f'fits {c}','0/12' if c==5000 else '9/12',f'{sum(count)}/12','ladder h triples')
        add(7,f'energy and derivative {c}','0/6' if c==5000 else '6/6',f'{sum(count[:2])}/6','ladder h triples EQ,D1')
        add(12,'inadmissible F orders '+str(c),3,3-count[-1],'ladder h triples F_ext')
    for line,x in enumerate(V,2):
        if x['section']=='cell' and x['item'].startswith('X'):
            i=int(x['item'][1])-1
            vals=[X[x['grid'],int(x['R0']),c][i] for c in caps]
            for field,v in zip(('capped','converged','delta_pp'),vals+[vals[0]-vals[1]]):
                add(4 if x['value']=='binding' else 5 if i==0 else 6,x['item'],x[field],v,f'verdict:{line} {field} vs ladder same key',float(format(v,'.8g'))==float(x[field]))
    for k,row in enumerate(numbers):
        entry,label,q,v,src,match=row
        if src.startswith('verdict:') and 'same key' in src:
            x=V[int(src.split(':')[1].split()[0])-2]
            src+=f" {x['grid']} R0={x['R0']} {x['item']}"
            numbers[k]=(entry,label,q,v,src,match)
    write('numbers.csv','entry measure quoted recomputed source match',numbers)
    for x in numbers:
        if x[-1]=='no':
            print('Mismatch',x)
    assert all(x[-1]=='yes' for x in numbers)

def aggregates():
    for x in read(A/'diagnostics.csv'):
        group=[v for v in L if v['id']==x['grid'] and v['cap']==x['cap']]
        assert len(group)==int(x['n_solves'])
        assert sum(int(v['converged']) for v in group)==int(x['n_converged'])
        for op in (min,max):
            assert op(int(v['n']) for v in group)==int(x['iters_'+op.__name__])
    for i,x in enumerate(V,2):
        if x['section']=='bound':
            j=int(x['item'][1])-1
            v=peaks[j][0] if x['grid']=='ALL' else abs(X[x['grid'],int(x['R0']),caps[1]][j])
            t=limits[j]
            assert float(x['threshold'])==t
            for col,y in [('converged',v),('margin_pp',t-v)]:
                add(4,x['item']+' '+col,x[col],y,f'verdict:{i} vs ladder {x["grid"]} {x["R0"]}',float(x[col])==float(format(y,'.8g')))
            assert v<=t and x['value']==('BOUND-HOLDS' if x['grid']=='ALL' else 'HOLDS')
        if x['section']=='F1':
            assert x['value']=='CONFIRMED' and float(x['threshold'])==2
            for col,c in zip(('capped','converged'),caps):
                assert float(x[col])==float(format(abs(X['G_r52',36,c][0]),'.8g'))
    for subset,domain in [('binding-run',B),('full-set',G)]:
        for c,col in zip(caps,('capped','converged')):
            flags={name:True for name in ('a1','a2','a3','b','c')}
            for r in centers:
                h=[X[g,r,c] for g in H]
                errors=[max(abs(y[i]/h[1][i]-1) for y in h) for i in (4,6)]
                cutoff=max(2,200*hypot(*errors))
                a,b,d=(y[0] for y in h)
                p=order(a,b,d) or 2
                flags['a3'] &= abs(d+(d-b)/expm1(p*log(.25/.16)))<=2
                forces=[abs(X[g,r,c][6]) for g in domain]
                flags['a2'] &= max(forces)/min(forces)<=1.02
                for g in domain:
                    u,v,w,e,d1,ratio,f=X[g,r,c]
                    flags['a1'] &= max(d1,f)<0
                    flags['a3'] &= abs(u)<=2
                    flags['b'] &= abs(v)<=2
                    flags['c'] &= abs(w)<=cutoff
            flags['a']=all(flags[k] for k in ('a1','a2','a3'))
            for name,outcome in flags.items():
                row,=[x for x in V if x['grid']==subset and x['item'].startswith(name+'_aggregate')]
                q=row['value'].split(col+'=')[1][:4]
                add(5 if name.startswith('a') else 6,name+' '+col,q,'PASS' if outcome else 'FAIL',f'verdict {subset} {name}_aggregate vs ladder all centers')
    def discriminates(g,r):
        return max(abs(a-b) for a,b in zip(X[g,r,5000][:3],X[g,r,1000000][:3]))>=.01 and all(
            float(rows[g,j,5000]['res_max'])>float(rows[g,j,1000000]['res_max']) for j in (0,r-1,r,r+1))
    assert any(discriminates(*k) for k in binding)


def certificates():
    synth=read(D/'alg_bound_synthesis-t1225-35a8c1/recheck.csv')
    result=[]
    stages=['-t1224-4a0c60','_s2-t1225-03ddfb','_s3-t1225-91c627',
            '_s4a-t1225-e152b2','_s4b-t1225-a6a97b','_s5a-t1226-4862d7','_s5b-t1226-994c1b']
    for stage in stages:
        path=D/('alg_bound'+stage)/('smoke_bounds.csv' if '_s4a' in stage else 'bounds.csv')
        for z in read(path):
            if z.get('verdict') not in ('BOUND-BELOW-MARGIN','NOT-CERTIFIED'):
                continue
            if '/stage2/' not in z.get('committed_source',''):
                continue
            name=z['cell']
            line=int(z['committed_source'].split(':')[1])
            x=V[line-2]
            j=int(z['quantity'][1])-1
            g=z['grid']
            assert x['grid']==g and x['R0']=='36' and x['item']==('a3' if j==0 else z['quantity'])
            assert float(z['committed_pct'])==float(x['converged'])
            t=2 if j==0 else limits[j]
            v=abs(X[g,36,caps[1]][j])
            distance=abs(v-t)
            status='unavailable'
            total=''
            if z['verdict']=='BOUND-BELOW-MARGIN':
                total=z['B_tot_pp_rounded_up']
                m=float(z['margin_pp_rounded_down'])
                lo,hi=[float(z['enclosure_'+k+'_pct_rounded_'+s]) for k,s in [('lo','down'),('hi','up')]]
                assert lo<=v<=hi and (hi<t if v<t else lo>t)
                assert float(total)<min(distance,m)
                if name.startswith('S'):
                    y,=[a for a in synth if a['cell']==name]
                    assert y['bounds_file']==str(path) and y['B_tot_pp']==total
                status='yes'
            result.append([name,g,36,z['quantity'],5 if j==0 else 4,v,t,distance,total,status,path,line,z['reason'],
                           'CLAIMS_REGISTER.md r22:1492-1494, r23:1517-1519'])
    assert sorted(a[0] for a in result if a[9]=='yes')==['C1','S2','S3','S4']
    write('cert_crosscheck.csv','cell grid R0 observable entry final_pct threshold_pct margin_pp certified_total_pp smaller source verdict_line reason register_notes',result)

def findings():
    result=[]
    evidence=[
        '28,114–126. All 36 comparisons hold. Nonconservative refers to margins below 0.07 pp.',
        '28,148–151. Only secondary a3 flips. Binding and six-grid conjunctions recomputed.',
        '28,133–151. Same failure locations. Percentages are final. Report rounds twice.',
        '46,276,292–294,368. Six energy/derivative fits. Nine includes the ratio. See citation caveat.',
        '166,292. All final flags, updates, iteration extrema and paired shifts checked.',
        '282–283 describe the original analysis. Standalone statement omits S2,S3,S4,C1 already qualified at r22:1493 and r23:1518.',
        '281,307. Two margins round to 0.01 pp. Standalone Open is historical. Register r4 at 670 records the answer in B6D-15 through 17.',
        '170,282. Standalone question omits partial answers already at r22:1494 and r23:1519. Four conditional stage-2a bounds.',
        '294. No admissible force fit in the three final triples. No causal inference.']
    for n in range(4,13):
        code=f'B6D-{n:02}'
        row=next(x for x in C.read_text().splitlines() if x.startswith('| '+code+' |'))
        claim,kind,scope=row.split(' | ')[1:4]
        assert kind==('NUMERICAL_OBSERVATION' if n<=8 else 'MODEL_ASSUMPTION' if n==9 else 'OPEN_QUESTION')
        change={9:'Convergence denotes the update stop alone. Later conditional finite-grid certificates cover stage-2a observables S2, S3, S4 and C1. No uniform bound or discretization or box control follows.',
                10:'Stage 2a left the two-centre boundary test open. For the later finite-grid answer see B6D-15 through B6D-17.',
                11:'Which remaining stopped solves and observables admit algebraic-error bounds beyond the conditional S2, S3, S4 and C1 stage-2a results?'}.get(n,'')
        result.append([code,'NEEDS-REWORDING' if change else 'CONFIRMED',claim,kind,scope,evidence[n-4],change])
    write('verdicts.csv','entry verdict quote kind scope evidence suggested_wording',result)

if __name__=='__main__':
    compare()
    aggregates()
    audit()
    certificates()
    findings()
    inputs += [R/'REPORT.md',D/'alg_bound_synthesis-t1225-35a8c1/coverage_summary.txt',
               D/'alg_bound_synthesis-t1225-35a8c1/inventory.csv']
    inputs += [next(R.glob('alg-bound-'+k+'-*/REPORT.md')) for k in ('s2','s3','s5a')]
    inputs += [S/f for f in ('resolve.sh','reproduce.sh','controls.py','recompute.py')]
    inputs += [O/f for f in ('numbers.csv','resolve_compare.csv','verdicts.csv','controls.log','cert_crosscheck.csv')]
    assert all(not p.is_absolute() and '..' not in p.parts for p in inputs)
    (O/'SHA256SUMS.txt').write_text(''.join(f'{digest(p)}  {p}\n' for p in sorted(set(inputs))))
