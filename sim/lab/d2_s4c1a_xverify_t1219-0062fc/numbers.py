"""Read archived CSV fields at their stored precision. No solver calls."""
from pathlib import Path
import csv

def read(stem):
    with Path('data/lab/c1_virial',stem+'.csv').open() as f:
        return list(csv.DictReader(row for row in f if not row.startswith('#')))

def span(values):
    a=list(values)
    return min(a),max(a)

c=read('convergence')
ratios=[]
for w in sorted({r['omega'] for r in c}):
    group=[r for r in c if r['omega']==w]
    R=next(r['R'] for r in group if float(r['h'])==.01)
    v={float(r['h']):abs(float(r['dev_ratio'])) for r in group if r['R']==R}
    src={float(r['h']):abs(float(r['dev_Csrc'])) for r in group if r['R']==R}
    print(w,'dev_Csrc final ratio',src[.02]/src[.01])
    ratios.extend(v[h]/v[h/2] for h in (.08,.04))
    print(w,R,'last ratio',v[.02]/v[.01],'all R h=.02',
          span(abs(float(r['dev_ratio'])) for r in group if float(r['h'])==.02))
print('early range',span(ratios))
for i in range(6):
    rows=[r for r in read('nonsolution_controls') if r['control'].startswith('b'+str(i))]
    print('b',i,len(rows),'abs dev',span(abs(float(r['dev'])) for r in rows),
          'V1',span(float(r['V1']) for r in rows),
          'pair max norm range',span(max(abs(float(r[k])) for k in ('V1','V2')) for r in rows))
a=[r for r in read('alpha_b_control') if float(r['h'])==.01]
for k in ('direct_minus_derived','direct_minus_corrected','direct_minus_report'):
    print(k,span(abs(float(r[k])) for r in a))
m=[r for r in read('msigma_control') if float(r['m_sigma'])>0]
print('massive',[(r['omega'],r['m_sigma'],r['4pi_r2dsigma_at_R_over_E']) for r in m],
      max(abs(float(r['diff'])) for r in m))
print('power',float(read('psi_tail')[0]['C_over_kappa'])-1)
