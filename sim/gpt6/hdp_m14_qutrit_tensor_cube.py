#!/usr/bin/env python3
"""M14: exact GF(p) local tensor constraints on a periodic 2x2x2 lattice.
No Hilbert-space diagonalization (dimension 3^48); ranks and Weyl commutators are exact.
Includes an exact 3x3 single-operator perturbation block.
"""
import json
import itertools
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

OUT=Path(__file__).resolve().parent
SITES=list(itertools.product(range(2),repeat=3))
SITE_ID={x:i for i,x in enumerate(SITES)}
COMP=[(0,0),(1,1),(2,2),(0,1),(0,2),(1,2)]
COM_ID={c:i for i,c in enumerate(COMP)}
N=len(SITES)*len(COMP)

def cell(x,c): return 6*SITE_ID[tuple(x)]+COM_ID[c]
def shift(x,i,n=1):
    y=list(x); y[i]=(y[i]+n)%2; return tuple(y)

def D(coeff,x,i):  # D_i=shift_i - identity
    return {shift(x,i):coeff, x:-coeff} if shift(x,i)!=x else {}

def combine(target,source,factor=1):
    for key,val in source.items(): target[key]=target.get(key,0)+factor*val

def double_D(x,i,j):
    dic={}
    for xi,ci in D(1,x,i).items():
        combine(dic,D(ci,xi,j))
    return dic

def build(p):
    P=np.zeros((N,24),dtype=np.int64)
    R=np.zeros((8,N),dtype=np.int64)
    for x in SITES:
        for j in range(3):
            col=3*SITE_ID[x]+j
            # Gauge shift on diagonal: delta A_jj = 2 D_j lambda_j.
            for site,coef in D(2,x,j).items(): P[cell(site,(j,j)),col]+=coef
            # delta A_ij = D_i lambda_j + D_j lambda_i
            for i in range(3):
                if i==j:continue
                c=tuple(sorted((i,j)))
                for site,coef in D(1,x,i).items(): P[cell(site,c),col]+=coef
    # R(x) = sum_i sum_{j != i} D_j^2 A_ii(x) -2 sum_{i<j} D_i D_j A_ij(x).
    # R uses a row stencil with x fixed; P columns correspond shifts of lambda.
    for x in SITES:
        row=SITE_ID[x]
        for i in range(3):
            for j in range(3):
                if j==i:continue
                for site,coef in double_D(x,j,j).items(): R[row,cell(site,(i,i))]+=coef
        for i,j in ((0,1),(0,2),(1,2)):
            for site,coef in double_D(x,i,j).items(): R[row,cell(site,(i,j))]-=2*coef
    return (P%p),(R%p)

def rref(A,p):
    A=(np.array(A,dtype=np.int64)%p).copy()
    pivots=[]; rr=0
    for c in range(A.shape[1]):
        nz=np.flatnonzero(A[rr:,c])
        if not nz.size:continue
        u=rr+int(nz[0]); A[[rr,u]]=A[[u,rr]]
        A[rr]=(A[rr]*pow(int(A[rr,c]),-1,p))%p
        for i in range(A.shape[0]):
            if i!=rr and A[i,c]: A[i]=(A[i]-int(A[i,c])*A[rr])%p
        pivots.append(c); rr+=1
        if rr==A.shape[0]: break
    return A[:rr],pivots

def rank(A,p): return len(rref(A,p)[1])

def in_rowspan(v,rows,p):
    return rank(np.vstack((rows,v)),p)==rank(rows,p)

def minimum_logical_weight2(G,R,p):
    # X^v commutes with Z-type G iff Gv = 0; X stabilizers are rows of R.
    # Z^v commutes with X-type R iff Rv = 0; Z stabilizers are rows of G.
    result={}
    for label,checks,stabilizers in [('X',G,R),('Z',R,G)]:
        singles=0; pairs=0; examples=[]
        for i in range(N):
            for a in range(1,p):
                v=np.zeros(N,dtype=np.int64); v[i]=a
                if np.all((checks@v)%p==0) and not in_rowspan(v,stabilizers,p):
                    singles+=1; examples.append([(int(i),int(a))])
        if not singles:
            # Distinct sites and all nonzero exponents.
            for i,j in itertools.combinations(range(N),2):
                for a,b in itertools.product(range(1,p),repeat=2):
                    v=np.zeros(N,dtype=np.int64); v[i]=a;v[j]=b
                    if np.all((checks@v)%p==0) and not in_rowspan(v,stabilizers,p):
                        pairs+=1
                        if len(examples)<3: examples.append([(int(i),int(a)),(int(j),int(b))])
        result[label]={'min_weight':1 if singles else 2 if pairs else None,
                       'logical_single_count':singles,'logical_pair_count':pairs,
                       'examples':examples}
    return result

def single_site_costs(G,R,p):
    # A single X or Z operator changes stabilizer eigenvalues. For p=3,
    # each non-zero syndrome contributes 3U or 3V to H=-U(G+Gdagger)-V(R+Rdagger).
    return {'X':np.count_nonzero(G,axis=0).tolist(),
            'Z':np.count_nonzero(R,axis=0).tolist()}

def single_op_block(gap,h):
    # Exact qutrit Weyl orbit: |psi>, X|psi>, X^2|psi>.
    # H0 excitation of both nonzero syndrome states = gap.
    H=np.diag([0.,gap,gap])-h*(np.ones((3,3))-np.eye(3))
    w,v=eigh(H); return {'ground_shift':float(w[0]),'leakage':float(1-v[0,0]**2),'spectrum':w.tolist()}

def result():
    records={}
    for p in (2,3):
        P,R=build(p); G=P.T%p
        rp,rr=rank(P,p),rank(R,p)
        null=int(np.count_nonzero((R@P)%p))
        records[str(p)]={
            'p':p,'n_sites':8,'dof_per_site':6,'n_local_dof':N,
            'n_vector_checks':24,'n_scalar_checks':8,
            'rank_vector':rp,'rank_scalar':rr,'R_P_nonzero':null,
            'number_logical':N-rp-rr,
            'scalar_nonzero_entries':int(np.count_nonzero(R)),
            'gauge_diagonal_nonzero':int(np.count_nonzero(P[:,:])),
        }
        if p==3:
            records[str(p)]['single_site_syndromes']=single_site_costs(G,R,p)
            records[str(p)]['logical_distance_upto_two']=minimum_logical_weight2(G,R,p)
            # verify local density for each generator and whether all 8 scalar rows nontrivial
            records[str(p)]['vector_supports']=np.count_nonzero(G,axis=1).tolist()
            records[str(p)]['scalar_supports']=np.count_nonzero(R,axis=1).tolist()
    return records

def make_plots(res):
    counts=res['3']['single_site_syndromes']
    fig,ax=plt.subplots(figsize=(8,4.6))
    x=np.arange(6)
    xs=np.array(counts['X']).reshape(8,6)
    zs=np.array(counts['Z']).reshape(8,6)
    ax.bar(x-.18,3*xs.mean(axis=0),.35,label='X perturbacija: vektorski uslovi (U=1)')
    ax.bar(x+.18,3*zs.mean(axis=0),.35,label='Z perturbacija: skalarni uslovi (V=1)')
    ax.set_xticks(x,['xx','yy','zz','xy','xz','yz']);ax.set_ylabel('Energija prvog pobuđenja ΔE')
    ax.set_title('M14: jednolokalna pobuđenja i cena narušavanja ograničenja')
    ax.legend(fontsize=8);ax.grid(axis='y',alpha=.22)
    fig.tight_layout();fig.savefig(OUT/'hdp_m14_lokalne_perturbacije.png',dpi=170);plt.close(fig)
    fig,ax=plt.subplots(figsize=(7.5,4.8))
    hs=np.linspace(0,.8,161)
    for gap,label in [(6,'X dijagonalno: Δ=6'),(9,'Z dijagonalno: Δ=9'),(12,'Van-dijagonalno: Δ=12')]:
        lw=[single_op_block(gap,h)['leakage'] for h in hs]
        ax.plot(hs,lw,label=label)
    ax.set(xlabel='Jačina lokalnog narušavanja h (U=V=1)',ylabel='Težina izvan početnog sektora',title='M14: egzaktan odgovor na jednu lokalnu perturbaciju')
    ax.legend(fontsize=9);ax.grid(alpha=.25);fig.tight_layout()
    fig.savefig(OUT/'hdp_m14_stabilnost.png',dpi=170);plt.close(fig)

if __name__=='__main__':
    result_data=result()
    p3=result_data['3']
    p3['single_op_test']={str(h):{str(gap):single_op_block(gap,h) for gap in [6,9,12]} for h in [0.05,0.1,0.2,0.4,0.8]}
    path=OUT/'hdp_m14_results.json';path.write_text(json.dumps(result_data,indent=2,ensure_ascii=False)+'\n')
    make_plots(result_data)
    print('M14 results:')
    for p,r in result_data.items():
        print(p,'vector rank',r['rank_vector'],'scalar rank',r['rank_scalar'],'logical',r['number_logical'],'commutator',r['R_P_nonzero'])
    print('distance <=2',p3['logical_distance_upto_two'])
    print('syndrome distribution', {k:sorted(set(v)) for k,v in p3['single_site_syndromes'].items()})
    for h in [0.05,0.1,0.2,0.4,0.8]:
        print('h',h,'Δ=6 leakage',p3['single_op_test'][str(h)]['6']['leakage'])