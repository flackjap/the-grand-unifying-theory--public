#!/usr/bin/env python3
"""HDP M8 - finite open 3D cuboid flux-truncated U(1) gauge model.

The same exact Hamiltonian is used in the neutral and static-charge sectors:
  H=(g/2)*sum_e E_e^2 - K*sum_p (W_p+W_p^dagger).
Each link has integer E=-1,0,+1, and W_p is a bounded unit shift around p.
For small boxes, construct the full Gauss-constrained basis using a spanning tree
and diagonalize the sparse Hamiltonian; charges are fixed external sources.
These finite OPEN thin boxes do not demonstrate a thermodynamic Coulomb phase.
"""
from __future__ import annotations
import argparse, json, time
from pathlib import Path
from itertools import product
import numpy as np
from scipy.sparse import diags, coo_matrix
from scipy.sparse.linalg import eigsh
from scipy.linalg import eigh

OUT=Path(__file__).resolve().parent

def lattice(nx:int,ny:int=1,nz:int=1):
    dims=(nx,ny,nz)
    verts=list(product(*(range(d+1) for d in dims)))
    vid={v:i for i,v in enumerate(verts)}
    edges=[]
    for u in verts:
        for axis in range(3):
            if u[axis]<dims[axis]:
                v=list(u); v[axis]+=1; v=tuple(v)
                edges.append((u,v,axis))
    eid={(u,v):j for j,(u,v,a) in enumerate(edges)}
    B=np.zeros((len(verts),len(edges)),dtype=np.int8)
    for j,(u,v,a) in enumerate(edges):
        B[vid[u],j]=1; B[vid[v],j]=-1
    faces=[]
    for aa,bb in ((0,1),(0,2),(1,2)):
        for u in verts:
            if u[aa]>=dims[aa] or u[bb]>=dims[bb]: continue
            a=list(u); a[aa]+=1; a=tuple(a)
            b=list(u); b[bb]+=1; b=tuple(b)
            ab=list(a); ab[bb]+=1; ab=tuple(ab)
            p=np.zeros(len(edges),dtype=np.int8)
            for s,t,sign in ((u,a,1),(a,ab,1),(b,ab,-1),(u,b,-1)):
                p[eid[(s,t)]]=sign
            faces.append(p)
    faces=np.array(faces,dtype=np.int8)
    assert np.all((B@faces.T)==0)
    # BFS spanning tree, parent-edge metadata. Traversal from root 0.
    adj=[[] for v in verts]
    for j,(u,v,a) in enumerate(edges):
        ui,vi=vid[u],vid[v]
        adj[ui].append((vi,j)); adj[vi].append((ui,j))
    root=0; order=[root]; parent={root:-1}; parent_edge={}
    for u in order:
        for v,e in adj[u]:
            if v not in parent:
                parent[v]=u; parent_edge[v]=e; order.append(v)
    tree=set(parent_edge.values())
    chords=np.array([e for e in range(len(edges)) if e not in tree],dtype=int)
    assert len(chords)==len(edges)-len(verts)+1
    return verts,edges,B,faces,order,parent,parent_edge,chords


def enumerate_sector(model,charge=None,chunk_size=120000,max_flux=1):
    verts,edges,B,faces,order,parent,parent_edge,chords=model
    nv,nl=B.shape
    q=np.zeros(nv,dtype=np.int16)
    if charge is not None:
        for vertex,value in charge.items():
            q[verts.index(vertex)]=value
    assert int(np.sum(q))==0
    nc=len(chords); base=2*max_flux+1; total=base**nc
    result=[]
    # Digit generation enumerates each free chord -1/0/+1, solves tree exactly.
    for start in range(0,total,chunk_size):
        ix=np.arange(start,min(start+chunk_size,total),dtype=np.int64)
        free=np.stack([((ix//(base**j))%base-max_flux).astype(np.int16) for j in range(nc)],axis=1)
        residual=np.broadcast_to(q,(len(ix),nv)).copy()
        residual -= free @ (B[:,chords].T.astype(np.int16))
        states=np.zeros((len(ix),nl),dtype=np.int16)
        states[:,chords]=free
        for v in order[:0:-1]:
            pe=parent_edge[v]; par=parent[v]
            states[:,pe]=residual[:,v]*int(B[v,pe])
            residual[:,par]+=residual[:,v]
        good=np.all(np.abs(states)<=max_flux,axis=1)
        assert np.all(residual[:,root_zero(model)]==0)
        result.append(states[good].astype(np.int8))
    states=np.concatenate(result,axis=0)
    assert np.all(states@B.T==q)
    return states

def root_zero(model): return 0

def H_sector(states,faces,K=0.0,g=1.0,max_flux=1):
    nl=states.shape[1]
    pw=(2*max_flux+1)**np.arange(nl,dtype=np.int64)
    keys=np.dot((states.astype(np.int64)+max_flux),pw)
    perm=np.argsort(keys); sortedkeys=keys[perm]
    rows=[];cols=[]
    n=len(states)
    for p in faces:
        nonzero=np.flatnonzero(p)
        for sign in (+1,-1):
            good=np.all((states[:,nonzero]+sign*p[nonzero]>=-max_flux)&
                        (states[:,nonzero]+sign*p[nonzero]<=max_flux),axis=1)
            src=np.flatnonzero(good)
            if len(src)==0: continue
            targets=keys[src]+sign*int(np.dot(p.astype(np.int64),pw))
            loc=np.searchsorted(sortedkeys,targets)
            assert np.all(loc<n) and np.all(sortedkeys[loc]==targets)
            rows.append(src); cols.append(perm[loc])
    if rows:
        row=np.concatenate(rows);col=np.concatenate(cols)
        ring=coo_matrix((np.ones(len(row)),(row,col)),shape=(n,n)).tocsr()
    else:
        ring=coo_matrix((n,n)).tocsr()
    assert (ring-ring.T).nnz==0
    vals=states.astype(np.int32)
    diag=.5*g*np.einsum('ij,ij->i',vals,vals).astype(float)
    H=diags(diag)-K*ring
    return H,ring,diag

def lowest(H,k=3):
    n=H.shape[0]
    if n<=200:
        return np.sort(eigh(H.toarray(),eigvals_only=True,subset_by_index=[0,min(k,n)-1]))
    vals=eigsh(H,k=min(k,n-2),which='SA',tol=2e-9,maxiter=15000,return_eigenvectors=False)
    return np.sort(vals)

def do_experiment(nx=1,Ks=(0,0.15,0.35),g=1.0,with_charges=True,max_flux=1):
    t=time.time();mod=lattice(nx)
    verts,edges,B,faces,order,parent,parent_edge,chords=mod
    zero=enumerate_sector(mod,max_flux=max_flux)
    report={'n_cubes_x':nx,'dimensions_cells':[nx,1,1],
            'vertices':len(verts),'links':len(edges),'plaquettes':len(faces),
            'cycle_rank':len(chords),'max_flux':max_flux,'neutral_states':len(zero),
            'sectors':{},'charge_separations':list(range(1,nx+1))}
    queries=[('neutral',None)]
    if with_charges:
        for r in range(1,nx+1):
            queries.append((f'pair_r{r}',{(0,0,0):1,(r,0,0):-1}))
    for name,q in queries:
        states=zero if q is None else enumerate_sector(mod,q,max_flux=max_flux)
        H0,ring,diag=H_sector(states,faces,0,g,max_flux=max_flux)
        d={'hilbert_dim':len(states),'number_transitions':int(ring.nnz//2),
           'classical_min_energy':float(diag.min()),'energies':{}}
        for K in Ks:
            HK=diags(diag)-K*ring
            val=np.sort(diag)[:3 if name=='neutral' else 1] if K==0 else lowest(HK,k=3 if name=='neutral' else 1)
            d['energies'][f'{K:.3f}']=[float(x) for x in val]
        report['sectors'][name]=d
    for key in [f'{K:.3f}' for K in Ks]:
        g0=report['sectors']['neutral']['energies'][key][0]
        report.setdefault('pair_costs',{})[key]=[round(report['sectors'][f'pair_r{r}']['energies'][key][0]-g0,12) for r in range(1,nx+1)]
    report['elapsed_seconds']=round(time.time()-t,2)
    return report

def plot_results(result):
    import matplotlib.pyplot as plt
    cutoffs=result['flux_cutoff_convergence_cube']
    ks=['0.100','0.250','0.500','1.000']
    fig,ax=plt.subplots(figsize=(8.8,5.4))
    for k in ks:
        ax.plot([p['max_flux'] for p in cutoffs],
                [p['pair_costs'][k][0] for p in cutoffs],
                marker='o',label=f'K/g={float(k):g}')
    ax.set(xlabel='Maksimalni dozvoljeni |E| na svakoj vezi',
           ylabel='Cena para izvora E(+,-) - E(0), u jedinicama g',
           title='M8: osetljivost na odsecanje fluksa - jedna kocka')
    ax.grid(alpha=.22);ax.legend()
    fig.tight_layout()
    fig.savefig(OUT/'hdp_m8_odsecanje_fluksa.png',dpi=170);plt.close(fig)

    samples=result['results'];c2=result['cutoff2_two_cubes']
    fig,ax=plt.subplots(figsize=(8.8,5.4))
    for k,marker in [('0.000','s'),('0.100','^'),('0.500','o')]:
        ax.plot([1,2,3],samples[2]['pair_costs'][k],marker=marker,
                label=f'|E| <= 1, K/g={float(k):g}')
    ax.plot([1,2],c2['pair_costs']['0.500'],marker='D',linestyle='--',
            label='|E| <= 2, K/g=0,5; dve kocke')
    ax.set(xlabel='Razmak izvora u jedinicama ivice mreze',
           ylabel='Razlika energije izvora i neutralnog sektora / g',
           title='M8: energija para statickih naboja u ISTOM Hamiltonijanu',xticks=[1,2,3])
    ax.grid(alpha=.22);ax.legend()
    fig.tight_layout()
    fig.savefig(OUT/'hdp_m8_par_potencijal.png',dpi=170);plt.close(fig)


def run():
    t=time.time()
    # All computations: SAME microscopic Hamiltonian and external Gauss charges.
    r1=do_experiment(1,Ks=(0.,.1,.25,.5,1.),with_charges=True)
    assert r1['neutral_states']==69
    assert r1['sectors']['neutral']['number_transitions']==204
    assert np.isclose(r1['sectors']['neutral']['energies']['0.100'][0],-.0593279387288,atol=1e-9)
    r2=do_experiment(2,Ks=(0.,.1,.25,.5),with_charges=True)
    r3=do_experiment(3,Ks=(0.,.1,.5),with_charges=True)
    cutoffs=[r1]
    for cutoff in (2,3,4,5):
        cutoffs.append(do_experiment(1,Ks=(0.,.1,.25,.5,1.),with_charges=True,max_flux=cutoff))
    c2=do_experiment(2,Ks=(0.,.1,.25,.5),with_charges=True,max_flux=2)
    assert c2['neutral_states']==141217
    assert r3['neutral_states']==48273
    for case in [r1,r2,r3,c2,*cutoffs[1:]]:
        for r,energy in enumerate(case['pair_costs']['0.000'],start=1):
            assert abs(energy-.5*r)<1e-10
    assert abs(cutoffs[3]['pair_costs']['0.500'][0]-cutoffs[4]['pair_costs']['0.500'][0])<1e-6
    result={'model':'Finite open 3D rectangular x-by-1-by-1-cube electric-flux lattice',
            'hamiltonian':'H=(g/2)sum E^2-K sum (W_p+W_p^dagger); E integer with hard cutoff',
            'g':1., 'results':[r1,r2,r3],
            'flux_cutoff_convergence_cube':cutoffs,
            'cutoff2_two_cubes':c2,
            'method':'complete Gauss-sector enumeration by a spanning tree, matrix-free sparse eigsh of exact finite sector H',
            'warnings':['The Gauss sector and graph geometry are assumed, not emergent.',
                        'The open x-by-1-by-1 boxes are quasi-one-dimensional; no bulk thermodynamic extrapolation.',
                        'U(1) static +/- charges are NOT universal gravitational mass.',
                        'The smallest local flux cutoff may be quantitatively very poor when K/g is not tiny.'],
            'total_seconds':round(time.time()-t,2)}
    (OUT/'hdp_m8_results.json').write_text(json.dumps(result,indent=2,ensure_ascii=False))
    plot_results(result)
    print(f"M8 finished: {len(result['results'])} box sizes, "
          f"{len(cutoffs)} flux cutoffs, 2-box cutoff-2 crosscheck; "
          f"elapsed {result['total_seconds']} s")

if __name__=='__main__': run()