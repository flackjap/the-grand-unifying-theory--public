import csv,math,statistics as st,os
from pathlib import Path
d=Path(os.environ['D'])
q=list(csv.reader((d/'quadrature.csv').open()))
ref=list(map(float,q[-2][2:]))
ref[-1]*=-1
for row in q[-2:]:
    delta=[abs(float(v)-t) for v,t in zip(row[4:6],[.0160743,.0168915])]
    print(row[:2],delta)
    assert all((x<=5e-7)==(row[1]=='-2') for x in delta)
rows=[list(map(float,r)) for r in csv.reader((Path(os.environ['W'])/'mc').open())]
assert [r[0] for r in rows]==list(range(1,201))
with (d/'mc_summary.csv').open('w') as f:
    out=csv.writer(f,lineterminator='\n')
    out.writerow('field mean SE finite zfinite continuum zcontinuum'.split())
    for name,x,t,c in zip('quad light rest boost boost-rest'.split(),list(zip(*rows))[1:]+[[r[4]-r[3] for r in rows]],ref,[-2,0,.0144,.0144,0]):
        m=st.mean(x)
        se=st.stdev(x)/math.sqrt(len(x))
        out.writerow([name,m,se,t,(m-t)/se,c,(m-c)/se])
