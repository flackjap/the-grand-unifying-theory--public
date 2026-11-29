#!/usr/bin/env python3
"""HDP / M7: Gauss-constrained quantum links on a 3D cube and the harmonic
3D lattice U(1) gauge-field control experiment.

Dependencies: numpy, scipy, matplotlib.  Execute:
    python hdp_m7_3d_u1_test.py

Scientific scope:
  - Exact enumeration and diagonalization of a *finite*, Gauss-constrained,
    spin-1 truncated quantum-link model on the 12 edges of a single cube.
  - Independent Fourier calculation for a quadratic 3D gauge-field Hamiltonian
    on a periodic *extended* lattice; not a full many-body quantum-link spectrum.
  - Static Green function of a periodic 3D graph Laplacian (inserted charge
    sources, not gravitational masses).

The two models share a gauge construction but the program DOES NOT establish
that the former evolves into the latter or supports a deconfined phase.
"""
from __future__ import annotations
from itertools import product, permutations
from pathlib import Path
import json
import numpy as np
import scipy.linalg as la
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.fft import ifftn
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent


def cube_graph():
    vertices = list(product((0, 1), repeat=3))
    vertex_index = {v:i for i,v in enumerate(vertices)}
    links=[]
    for v in vertices:
        for axis in range(3):
            if v[axis]==0:
                dest=list(v); dest[axis]=1
                links.append((v,tuple(dest),axis))
    link_index={(u,w):i for i,(u,w,_) in enumerate(links)}
    divergence=np.zeros((len(vertices),len(links)),dtype=np.int8)
    for j,(u,w,_) in enumerate(links):
        divergence[vertex_index[u],j]+=1
        divergence[vertex_index[w],j]-=1
    faces=[]
    for axis_a,axis_b in ((0,1),(0,2),(1,2)):
        fixed_axis=3-axis_a-axis_b
        for fixed_value in (0,1):
            base=[0,0,0]; base[fixed_axis]=fixed_value
            base=tuple(base)
            a=list(base); a[axis_a]=1; a=tuple(a)
            b=list(base); b[axis_b]=1; b=tuple(b)
            ab=list(a); ab[axis_b]=1; ab=tuple(ab)
            orientation=np.zeros(len(links),dtype=np.int8)
            for u,w,sign in ((base,a,+1),(a,ab,+1),(b,ab,-1),(base,b,-1)):
                orientation[link_index[(u,w)]]=sign
            faces.append(orientation)
    return vertices,links,divergence,np.array(faces,dtype=np.int8)


def enumerate_gauss_states(divergence):
    n_links=divergence.shape[1]
    indices=np.arange(3**n_links,dtype=np.int32)
    digits=np.stack([((indices//(3**j))%3-1) for j in range(n_links)],axis=1).astype(np.int8)
    physical=digits[np.all(digits@divergence.T==0,axis=1)]
    return physical


def ring_operator(physical,plaquettes):
    n_links=physical.shape[1]
    weights=3**np.arange(n_links,dtype=np.int64)
    keys=np.sum((physical.astype(np.int64)+1)*weights,axis=1)
    lookup={int(key):i for i,key in enumerate(keys)}
    rows=[];cols=[]
    for i,state in enumerate(physical):
        for p in plaquettes:
            for direction in (+1,-1):
                new_state=state+direction*p
                if np.any(new_state>1) or np.any(new_state < -1):
                    continue
                target_key=int(np.dot(new_state.astype(np.int64)+1,weights))
                j=lookup.get(target_key)
                if j is None:
                    raise AssertionError('Plaquette operator violated Gauss law')
                rows.append(i);cols.append(j)
    dimension=len(physical)
    mat=coo_matrix((np.ones(len(rows),dtype=float),(rows,cols)),shape=(dimension,dimension)).tocsr()
    assert (mat-mat.T).nnz==0
    return mat


def fourth_order_plaquette_check(divergence, plaquettes):
    """Vacuum -> one oriented plaquette: 4 local shifts, 24 paths.

    H_0=U sum_v G_v^2; U=t=1. Each sequence visits Gauss-violating
    intermediates; the leading off-diagonal perturbative element is negative.
    Does NOT compute all 4th-order diagonal Schrieffer-Wolff terms.
    """
    p=plaquettes[0]
    steps=[int(j) for j in np.flatnonzero(p)]
    counts={2:0,4:0}
    total=0.0
    energies_by_path=[]
    for sequence in permutations(steps):
        state=np.zeros(divergence.shape[1],dtype=int)
        intermediate=[]
        for j in sequence[:3]:
            state[j]+=int(p[j])
            G=divergence @ state
            en=int(np.dot(G,G))
            intermediate.append(en)
        assert intermediate[0]==2 and intermediate[-1]==2
        counts[intermediate[1]]+=1
        energies_by_path.append(intermediate)
        total-=1/np.prod(intermediate)
    assert counts=={2:16,4:8}
    assert np.isclose(total,-2.5)
    return dict(path_count=24,middle_energies_counts=counts,
                amplitude_coefficient_t4_over_U3=float(total))


def cube_experiment():
    vertices,links,divergence,plaquettes=cube_graph()
    physical=enumerate_gauss_states(divergence)
    assert len(vertices)==8 and len(links)==12 and len(plaquettes)==6
    assert len(physical)==69
    assert np.all(physical@divergence.T==0)
    assert np.all(plaquettes@divergence.T==0)
    assert np.linalg.matrix_rank(plaquettes)==5
    ring=ring_operator(physical,plaquettes)
    perturbative_check=fourth_order_plaquette_check(divergence,plaquettes)
    assert ring.nnz==408
    n_comp,_=connected_components(ring,directed=False)
    assert n_comp==1
    energy=np.sum(physical.astype(float)**2,axis=1)/2
    k_values=np.array([0,.02,.03,.05,.08,.10,.15,.25,.50,.75,1.00])
    rows=[]
    for k in k_values:
        H=np.diag(energy)-k*ring.toarray()
        evals,evecs=la.eigh(H,subset_by_index=[0,9],check_finite=True)
        ground=evecs[:,0]
        rows.append(dict(K=float(k),ground_energy=float(evals[0]),
                         spectral_gap=float(evals[1]-evals[0]),
                         electric_energy=float(np.dot(ground*ground,energy)),
                         mean_plaquette_response=float(np.dot(ground,ring@ground)/len(plaquettes)),
                         lowest_energies=[float(v) for v in evals[:6]]))
    k_fit=np.array([r['K'] for r in rows if 0<r['K']<=.08])
    energies_fit=-np.array([r['ground_energy'] for r in rows if 0<r['K']<=.08])
    fit_exponent,logcoeff=np.polyfit(np.log(k_fit),np.log(energies_fit),1)
    # vacuum couples to 12 +/- face-loops at energy E=4*(1/2)=2;
    # second order: Delta E = -12 K^2/2 = -6 K^2.
    plt.figure(figsize=(8.5,5.4))
    plt.plot(k_values[1:],[-r['ground_energy'] for r in rows[1:]],'o-',label='Exact: -E0(K)')
    plt.plot(k_values[1:],6*k_values[1:]**2,'--',label='Perturbativno: 6K²')
    plt.xlabel('Amplituda prelaza K (g = 1)')
    plt.ylabel('Pozitivna vrednost -E0')
    plt.title('M7: kolektivni prelazi na 3D kocki')
    plt.grid(alpha=.23)
    plt.legend()
    plt.tight_layout()
    plt.savefig(ROOT/'hdp_m7_cube_energy.png',dpi=175)
    plt.close()
    return dict(vertices=len(vertices),links=len(links),faces=len(plaquettes),
                unconstrained=3**len(links),gauss_states=len(physical),
                independent_faces=int(np.linalg.matrix_rank(plaquettes)),
                connected_components=int(n_comp),undirected_transitions=ring.nnz//2,
                second_order_ground_coefficient=-6,
                microscopic_fourth_order_check=perturbative_check,
                small_K_log_fit_exponent=float(fit_exponent),
                small_K_log_fit_coefficient=float(np.exp(logcoeff)),
                samples=rows)


def curl_symbol(k):
    # Forward differences q_j = exp(i k_j) - 1, using lattice spacing a=1.
    q=np.exp(1j*np.asarray(k))-1
    qx,qy,qz=q
    C=np.array([[0,-qz,qy],[qz,0,-qx],[-qy,qx,0]],dtype=complex)
    return C,q


def dispersion_experiment():
    # Unit couplings and units hbar=a=1: omega = sqrt(nonzero eigenvalues of C^dagger C)
    sample_k=[(.1,.2,.3),(.4,.2,.0),(np.pi/2,0,0),(np.pi,0,0),(np.pi,.6,.9)]
    checks=[]
    for k in sample_k:
        C,q=curl_symbol(k)
        modes=la.eigvalsh(C.conj().T@C)
        expected=float(np.vdot(q,q).real)
        assert abs(modes[0])<1.e-12
        assert np.allclose(modes[1:],[expected,expected],rtol=1e-12,atol=1e-12)
        checks.append(dict(k=[float(v) for v in k],eigenvalues=[float(x) for x in modes],
                           analytic_khat_sq=expected))
    continuum=[]
    for L in (8,12,16,24,32,48,64,96):
        k=2*np.pi/L
        C,q=curl_symbol((k,0,0))
        omega=float(np.sqrt(la.eigvalsh(C.conj().T@C)[1]))
        continuum.append(dict(L=L,k_min=k,omega_min=omega,omega_over_k=omega/k,
                              deviation_percent=100*(omega/k-1)))
    k_line=np.linspace(.001,np.pi,300)
    axis=2*np.sin(k_line/2)
    diag=2*np.sqrt(3)*np.sin(k_line/(2*np.sqrt(3)))
    plt.figure(figsize=(8.6,5.4))
    plt.plot(k_line,axis,label='Na osi mreze: (k,0,0)')
    plt.plot(k_line,diag,label='Dijagonalno: (k/√3,k/√3,k/√3)')
    plt.plot(k_line,k_line,'--',label='Kontinuumska granica: ω=k')
    plt.xlabel('Fizicki talasni broj |k|, u jedinicama 1/a')
    plt.ylabel('ω, u jedinicama √(κE κB)/ħ')
    plt.title('M7: dva transverzalna moda, disperzija i anizotropija')
    plt.grid(alpha=.23);plt.legend();plt.tight_layout()
    plt.savefig(ROOT/'hdp_m7_photon_dispersion.png',dpi=175)
    plt.close()
    return dict(eigenvalue_checks=checks,finite_size_scaling=continuum,
                note='Each nonzero k has one longitudinal zero-frequency gauge direction and two equal transverse frequencies in the harmonic model; these are imposed gauge field modes, not demonstrated many-body emergent photons.')


def laplacian_green(L):
    k=2*np.pi*np.fft.fftfreq(L)
    q=(2-2*np.cos(k))
    lap=q[:,None,None]+q[None,:,None]+q[None,None,:]
    reciprocal=np.divide(1.0,lap,out=np.zeros_like(lap),where=lap>1e-12)
    return ifftn(reciprocal).real


def charge_experiment():
    results=[];p_scatter=[]
    for L in (64,96,128):
        G=laplacian_green(L)
        r=np.arange(4,13)
        # Periodic Green: unknown finite-size additive constant; lattice corrections O(1/r^3)
        X=np.column_stack([np.ones(len(r)),1/r,1/r**3])
        params,_,_,_=la.lstsq(X,G[r,0,0]);const,A,B=params
        rel_error_percent=100*(A-1/(4*np.pi))/(1/(4*np.pi))
        results.append(dict(L=L,G0=float(G[0,0,0]),fitted_constant=float(const),
                            A_1_over_r=float(A),B_1_over_r3=float(B),
                            continuum_A=float(1/(4*np.pi)),
                            A_relative_error_percent=float(rel_error_percent)))
        if L==128:
            p_scatter=(r,G[r,0,0],X@params)
    r,G_r,G_fit=p_scatter
    plt.figure(figsize=(8.5,5.4))
    plt.plot(r,G_r,'o',label='Diskretni Green G(r) (L=128)')
    plt.plot(r,G_fit,'-',label='Fit C + A/r + B/r³')
    plt.xlabel('Rastojanje r/a duz ose')
    plt.ylabel('Greenova funkcija G(r), a=1')
    plt.title('M7: Coulombov rep statickog polja (sa ubacenim nabojima)')
    plt.grid(alpha=.23);plt.legend();plt.tight_layout()
    plt.savefig(ROOT/'hdp_m7_static_green.png',dpi=175)
    plt.close()
    return dict(samples=results,interpretation='For charges (+1,-1), minimized quadratic electric energy equals g*[G(0)-G(r)]; the large-distance interaction term is -g/(4πr), not universal attractive gravity.')


def main():
    c=cube_experiment()
    d=dispersion_experiment()
    g=charge_experiment()
    results={'study':'M7','version':'1.0','units':'natural lattice units a=hbar=g=1 except where explained',
             'cube_quantum_link':c,'periodic_harmonic_lattice':d,'charge_green':g,
             'critical_limitations':[
                 'Finite cube: no photon or thermodynamic limit is established.',
                 'Cube ring Hamiltonian explicitly enforces Gauss law; emergent symmetry is not a demonstrated phase here.',
                 'The 3D harmonic model is distinct from the finite quantum-link model; no phase equivalence was derived.',
                 'The Coulomb potential comes from imposing Gauss law, quadratic electric energy, and charges; it is not gravity and not universal attraction.',
                 'The model has helicities ±1; no helicity ±2 or generally covariant geometry has been derived.']}
    with open(ROOT/'hdp_m7_results.json','w',encoding='utf-8') as f:
        json.dump(results,f,ensure_ascii=False,indent=2)
    print('3D cube:',{k:v for k,v in c.items() if k!='samples'})
    print('Lattice dispersion:',d['finite_size_scaling'])
    print('Charge Green:',g['samples'])
    print('Output files:',*[p.name for p in ROOT.glob('hdp_m7_*.png')])

if __name__=='__main__':
    main()