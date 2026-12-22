import csv, hashlib, math, os, statistics as st
from decimal import Decimal, InvalidOperation
from pathlib import Path
d,b,w=[Path(os.environ[k]) for k in ('D','B','W')]
o=w/'out'
def rows(p):
    with p.open() as f:
        return list(csv.DictReader(f))
def value(x):
    try:
        return Decimal(x)
    except InvalidOperation:
        return x
def compare(p,q):
    if p.read_bytes()==q.read_bytes():
        return 0
    def parsed(t):
        return [[value(x) for x in r] for r in csv.reader(t.read_text().splitlines())]
    return 1 if p.suffix=='.csv' and parsed(p)==parsed(q) else 2
labels=['REPRODUCED-BYTE-IDENTICAL','REPRODUCED-WITHIN-TOLERANCE','NOT-REPRODUCED']
worst=0
with (d/'cmp_files.txt').open('w') as f:
    print((w/'replay.log').read_text().strip().split('test 1 seeds')[0].strip(),file=f)
    for name in ['control_comparison.txt']+[x+'.csv' for x in
            'ens_e2_1 ens_e2_2 ens_e2_3 ensemble_summary consistency e2_3_quadrature verdicts'.split()]:
        result=compare(b/name,o/name)
        worst=max(result,worst)
        print(name,labels[result],hashlib.sha256((o/name).read_bytes()).hexdigest(),file=f)
    print('overall',labels[worst],file=f)
bad=w/'bad.csv'
orig=b/'verdicts.csv'
bad.write_text(orig.read_text().replace(',REPRODUCED',',NOT-REPRODUCED',1))
assert compare(orig,bad)==2
(d/'negctl_csv.log').write_text('CTRL-E2-3 changed to NOT-REPRODUCED, comparator rejected copy\n')
assert worst<2
X={}
for i in range(1,4):
    rr=rows(o/f'ens_e2_{i}.csv')
    assert [int(r['seed']) for r in rr]==list(range(1,401))
    for key in rr[0]:
        X[key]=[float(r[key]) for r in rr]
old={r['id']:r['verdict'] for r in rows(b/'verdicts.csv')}
new={}
out=(d/'verdicts.csv').open('w')
writer=csv.writer(out,lineterminator='\n')
writer.writerow(['id','recomputed','original','inputs'])
def record(key,v,*args):
    new[key]=v
    writer.writerow([key,v,old.get(key,'unlisted'),' '.join(map(str,args))])
for i in range(1,4):
    key=f'E2-{i}'
    assert 'CONTROL '+key+': REPRODUCED' in (o/'control_comparison.txt').read_text()
    record('CTRL-'+key,'REPRODUCED')
archives=dict(zip('rest_dtp rest_dtm rest_ratio boost_dtp boost_dtm boost_ratio d2 d3 d4 L20 L40 L60 L120 quad light mass_rest mass_boost f2 f3 f4'.split(),
    [1.1915,1.2048,.9889,1.2544,1.2517,1.0022,1.9969,3.0269,4.0512,23,54,80,155,-1.8712,.011,.0155,.0228,.250574,.111828,.047889]))
for k,a in archives.items():
    lo=sum(t<a for t in X[k])
    hi=sum(t>a for t in X[k])
    record('T-'+k,'ATYPICAL' if max(lo,hi)>390 else 'TYPICAL',a,lo,hi,(400+lo-hi)/800)
def diff(a,b):
    return [x-y for x,y in zip(X[a],X[b])]
def test(k,x,target=0):
    m=st.mean(x)
    se=st.stdev(x)/20
    z=(m-target)/se
    record('C-E2-'+k,'CONSISTENT' if abs(z)<=3 else 'INCONSISTENT',m,target,se,z)
    return z
for t in ['dtp','dtm']:
    test('1-paired-'+t,diff('boost_'+t,'rest_'+t))
for frame in ['rest','boost']:
    test('1-lnratio-'+frame,list(map(math.log,X[frame+'_ratio'])))
for j in (2,3,4):
    k='f'+str(j)
    test('2-'+k,X[k],math.gamma(j+1)*math.gamma(j/2)/(4*math.gamma(1.5*j)))
    print('bias',j,st.mean(X['d'+str(j)])-j)
for tau in [20,40,60,120]:
    n=tau*tau/2
    k='L'+str(tau)
    test('2-'+k,X[k],2*math.sqrt(n)-1.7711*n**(1/6))
q=rows(d/'quadrature.csv')[-2]
for k,f,c in zip(['quad','light','mass_rest','mass_boost'],['quad','light','rest','boost'],[-2,0,.0144,.0144]):
    z=test('3-cont-'+k,X[k],c)
    test('3-quad-'+k,X[k],float(q[f]))
    if k=='quad':
        badz=(st.mean(X[k])-2)*20/st.stdev(X[k])
        assert abs(z)<=3<abs(badz)
        (d/'negctl_sign.log').write_text(f'quadratic target -2 to +2, z {z} to {badz}, CONSISTENT to INCONSISTENT\n')
pair=diff('mass_boost','mass_rest')
test('3-boost-minus-rest-0',pair)
test('3-boost-minus-rest-quad',pair,-float(q['rest_minus_boost']))
def support(i,prefix,extra):
    ok=new['CTRL-E2-'+str(i)]=='REPRODUCED' and all(v=='CONSISTENT' for k,v in new.items() if k.startswith(prefix) or k==extra)
    return 'SUPPORTED' if ok else 'UNSUPPORTED'
record('S1',support(3,'C-E2-3-cont-','C-E2-3-boost-minus-rest-0'))
record('S2','UNSUPPORTED','manual source inspection')
record('S3',support(1,'C-E2-1-',None))
record('S4','NOT-ASSESSED')
out.close()
assert all(new[k]==v for k,v in old.items())
