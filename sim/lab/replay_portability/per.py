import re,sys,math
def load(p):
    d={}
    for l in open(p,errors='replace'):
        m=re.search(r'R (F1|H1|I11|I12A|I12B) (\d+) (\d+) (g=.*)',l)
        if m:
            kv=dict(x.split('=',1) for x in m[4].split()); d[(m[1],int(m[2]),int(m[3]))]=kv
    return d
ref=load('out/mac_O3_inst.log')
def st(d,ph,row,k):
    v=[float(x[k]) for (p,r,e),x in sorted(d.items()) if p==ph and r==row]; n=len(v); mu=sum(v)/n
    return mu, math.sqrt(sum((a-mu)**2 for a in v)/(n-1)/n), n
print('ref realizations',len(ref))
for tag in sys.argv[1:]:
    d=load(f'out/{tag}_inst.log'); print('\n=====',tag,'realizations',len(d))
    common=[k for k in ref if k in d]
    print(' u,v bit-identical:',sum(ref[k]['g']==d[k]['g'] for k in common),'/',len(common),' Delta bit-identical:',sum(ref[k]['D']==d[k]['D'] for k in common),' region sizes equal:',sum(ref[k]['m']==d[k]['m'] for k in common), ' kept modes equal:',sum(ref[k].get('nk')==d[k].get('nk') for k in common))
    for ph in ['F1','H1','I11','I12A','I12B']:
        ks=[k for k in common if k[0]==ph]
        if not ks: continue
        g=lambda x,k:float(x[k])
        mf=max(abs(g(ref[k],f)-g(d[k],f)) for k in ks for f in('fraw','fsy')+(('c1','c2') if ph=='I12A' else ()))
        aff=[(k,g(d[k],'raw')-g(d[k],'fraw'),g(d[k],'sy')-g(d[k],'fsy')) for k in ks if max(abs(g(d[k],'raw')-g(d[k],'fraw')),abs(g(d[k],'sy')-g(d[k],'fsy')))>0]
        clean=[k for k in ks if k not in {a[0] for a in aff} and ref[k]['raw']==ref[k]['fraw'] and ref[k]['sy']==ref[k]['fsy']]
        mo=max(abs(g(ref[k],f)-g(d[k],f)) for k in clean for f in('raw','sy'))
        print(f' {ph}: n={len(ks)} fixed-arm max per-realization |d vs ref|={mf:.2e}; old-arm same excluding affected={mo:.2e}; realizations where old!=fixed: {len(aff)}')
        for a in aff: print('      ',a[0],'raw old-fix=%.3e sy(or m3) old-fix=%.3e'%a[1:])
if len(sys.argv)==1 or True:
    print('\nREFERENCE rows mean, SE (from per-realization, fixed arm / old arm)')
    rows=sorted({(k[0],k[1]) for k in ref})
    for ph,r in rows:
        print(ph,r,' '.join(f'{f}={st(ref,ph,r,f)[0]:.6f}+-{st(ref,ph,r,f)[1]:.6f}' for f in('raw','sy')))
