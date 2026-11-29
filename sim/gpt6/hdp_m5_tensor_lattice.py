#!/usr/bin/env python3
"""M5: controlled finite-difference Fourier test of Gu-Wen-inspired L/N effective tensor models.
NOT a simulation of the full finite-dimensional quantum qubit Hamiltonian.
Uses nearest-neighbour *central* differences, so at Brillouin-zone edges doubling occurs.
Run: python hdp_m5_tensor_lattice.py
"""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from numpy.linalg import eigvals, norm, matrix_rank

OUT = Path(__file__).resolve().parent
EPS = np.zeros((3,3,3))
EPS[0,1,2]=EPS[1,2,0]=EPS[2,0,1]=1.
EPS[0,2,1]=EPS[2,1,0]=EPS[1,0,2]=-1.
B = []
for i in range(3):
    t = np.zeros((3,3)); t[i,i]=1.; B.append(t)
for i,j in [(0,1),(0,2),(1,2)]:
    t = np.zeros((3,3)); t[i,j]=t[j,i]=1/np.sqrt(2); B.append(t)
B = np.stack(B) # six orthonormal symmetric tensor basis matrices
IDENT=np.eye(6)
TRACE=np.array([np.trace(b) for b in B])

def rank(a,tol=1e-9): return np.linalg.matrix_rank(a,tol=tol)
def maps(q):
    """All entries are Fourier symbols of local differential expressions."""
    q=np.asarray(q, dtype=float)
    G=np.empty((3,6))
    S=np.empty((1,6))
    R=np.empty((6,6))
    C=np.empty((9,6), dtype=complex)
    for a, b in enumerate(B):
        G[:,a]=b@q
        # R_ij = eps_imk eps_jln D_m D_l h_nk ; D_m -> i*q_m
        r=-np.einsum('imk,jln,m,l,nk->ij',EPS,EPS,q,q,b, optimize=True)
        R[:,a]=np.einsum('aij,ij->a',B,r)
        S[0,a]=np.trace(r)
        ebar=b-0.5*np.eye(3)*np.trace(b)
        c=1j*np.einsum('imn,m,nj->ij', EPS,q,ebar)
        C[:,a]=c.flatten()
    return G,S,R,C

def physical(q):
    G,S,R,C=maps(q)
    W=np.vstack((G,S))
    return {'gauss_rank':int(rank(G)), 'all_constraint_rank':int(rank(W)),
            'poisson_comm_norm':float(norm(G@S.T)),
            'double_curl_divergence':float(norm(G@R)),
            'physical_pairs': 6-4 if rank(G)==3 and rank(S)==1 else None}

def ke_kh(q, typ='L', J=1., g=1., U1=10., U2=10.):
    G,S,R,C=maps(q)
    if typ=='L':
        Ke=J*(C.conj().T@C).real+U1*(G.T@G)
        Kh=g*(R.T@R)+U2*(S.T@S)
    elif typ=='N':
        Ke=J*(IDENT-0.5*np.outer(TRACE,TRACE))
        Kh=g*R
    else: raise ValueError(typ)
    return Ke,Kh

def omegas(q, typ='L'):
    Ke,Kh=ke_kh(q,typ)
    A=np.block([[np.zeros((6,6)),Ke],[-Kh,np.zeros((6,6))]])
    ev=eigvals(A)
    return ev

def safe_positive_omega(q, typ='L'):
    vals=omegas(q,typ)
    imag=np.sort(np.abs(np.imag(vals[np.abs(np.imag(vals))>1e-6])))
    return imag

if __name__=='__main__':
    qr=np.array([0.29,-0.44,0.21]);
    G,S,R,C=maps(qr)
    p=physical(qr)
    assert rank(G)==3 and rank(S)==1 and norm(G@S.T)<1e-10
    assert norm(G@R)<1e-10
    KN, HN=ke_kh(qr,'N')
    assert norm(G@HN)<1e-10
    # Scalar constraint preserved modulo vector constraints: S*Ke must be in row-space of G
    resid=norm(S@KN - (S@KN@np.linalg.pinv(G)@G))
    assert resid<1e-10, resid
    # Gauge transformation h_ij -> q_i xi_j+q_j xi_i is annihilated by R
    gauge=np.einsum('i,j->ij',qr,[1.,0.,0.])+np.einsum('i,j->ij',[1.,0.,0.],qr)
    gaugecoord=np.einsum('aij,ij->a',B,gauge)
    assert norm(R@gaugecoord)<1e-10

    # TT plus/cross are 2 normalized polarizations for q || z
    qs=np.geomspace(.035, .8, 31)
    oL=[]; oN=[]; nzL=[]; nzN=[]
    for q in qs:
        wL=safe_positive_omega([0,0,q], 'L')
        wN=safe_positive_omega([0,0,q], 'N')
        # report the two smallest positive physical frequencies from all eigenmodes
        # possible nonTT classical modes here; instead projected TT subsystem
        kL,hL=ke_kh([0,0,q],'L');kN,hN=ke_kh([0,0,q],'N')
        # 'plus' tensor is (xx-yy)/sqrt2 ; basis 0,1
        ep=np.array([1/np.sqrt(2),-1/np.sqrt(2),0,0,0,0])
        omL=np.sqrt((ep@kL@ep)*(ep@hL@ep))
        omN=np.sqrt((ep@kN@ep)*(ep@hN@ep))
        oL.append(omL);oN.append(omN);nzL.append(len(wL));nzN.append(len(wN))
    oL=np.asarray(oL);oN=np.asarray(oN)
    sl=np.polyfit(np.log(qs),np.log(oL),1)[0]; sn=np.polyfit(np.log(qs),np.log(oN),1)[0]
    assert np.isclose(sl,3,atol=1e-9)
    assert np.isclose(sn,1,atol=1e-9)
    # At lattice momenta k, central derivative effective q=sin(k*a)/a.
    ka=np.linspace(0,np.pi,1001)
    qeff=np.abs(np.sin(ka));
    Llat=qeff**3; Nlat=qeff
    # low k lattice numerical fit at N=128 in x direction
    kval=2*np.pi*np.arange(1,13)/128
    qe=np.sin(kval)
    lsp=np.polyfit(np.log(kval),np.log(qe**3),1)[0]
    nsp=np.polyfit(np.log(kval),np.log(qe),1)[0]
    kfine=2*np.pi*np.arange(1,13)/512
    qfine=np.sin(kfine)
    fine_l=float(np.polyfit(np.log(kfine),np.log(qfine**3),1)[0])
    fine_n=float(np.polyfit(np.log(kfine),np.log(qfine),1)[0])
    # full classical sym mode eigenvalues for z-propagation
    probe=np.array([0,0,0.3])
    spectrum={}
    for kind in ['L','N']:
        spectrum[kind]={'eigenvalues_imag': [float(x) for x in np.sort(np.imag(omegas(probe,kind)))],
                        'nonzero_modes':int(len(safe_positive_omega(probe,kind))//2)}
    # Print important caveat: ordinary quadratic (not compact) theory includes non-physical classical modes
    result={'model':'Fourier symbols of local central-difference L/N continuum Hamiltonians; not original quantum qubit models',
            'wavevector_test': qr.tolist(), 'constraint_checks':p,
            'N_scalar_constraint_closure_residual': float(resid),
            'L_TT_exponent_q': float(sl), 'N_TT_exponent_q':float(sn),
            'L_TT_prefactor': float(oL[10]/qs[10]**3),
            'N_TT_prefactor': float(oN[10]/qs[10]),
            'lattice_fit_exponents_N128_1to12':{'L':float(lsp),'N':float(nsp)},
            'lattice_fit_exponents_N512_1to12':{'L':fine_l,'N':fine_n},
            'classical_full_spectrum_qz_0_3':spectrum,
            'central_difference_corner_zero':'sin(pi)=0: fake gapless edge mode; not physical prediction',
            'assumption_a':'a=1 (arbitrary lattice units)','assumption_Jg':'J=g=1'}
    with (OUT/'hdp_m5_results.json').open('w') as f: json.dump(result,f,indent=2,ensure_ascii=False)
    print(json.dumps(result,indent=2,ensure_ascii=False))
    plt.figure(figsize=(8.2,5.2))
    plt.loglog(qs,oL,'o-',ms=3,label=rf'L-tip: $\omega\propto q^{{{sl:.3f}}}$')
    plt.loglog(qs,oN,'s-',ms=3,label=rf'N-tip: $\omega\propto q^{{{sn:.3f}}}$')
    plt.xlabel(r'Efektivni talasni broj $q$ (u jedinicama mreže)')
    plt.ylabel(r'Frekvencija $\omega$')
    plt.title('M5: Disperzija dve fizičke tensorijalne polarizacije')
    plt.grid(alpha=.3,which='both'); plt.legend();plt.tight_layout()
    plt.savefig(OUT/'hdp_m5_disperzija_log.png',dpi=170)
    plt.close()
    plt.figure(figsize=(8.2,5.2))
    plt.plot(ka,ka,'--',label=r'Kontinuum: $q=ka$')
    plt.plot(ka,Nlat,label=r'Centralna mreža: $q=|\sin(ka)|$')
    plt.plot(ka,Llat,label=r'L-tip: $\omega\propto|\sin(ka)|^3$')
    plt.axvline(np.pi,ls=':',color='gray',alpha=.6)
    plt.xlabel(r'$ka$');plt.ylabel(r'$\omega$ (normalizovano)')
    plt.title('M5: Lažni nulti mod na ivici Brillouinove zone')
    plt.grid(alpha=.3);plt.legend();plt.tight_layout()
    plt.savefig(OUT/'hdp_m5_artefakt_mreze.png',dpi=170)
    plt.close()