#!/usr/bin/env python3
"""M6: Four spin-1/2 fluxes on one oriented closed plaquette.

Local microscopic Hamiltonian H=U sum_v G_v^2 - t sum_e X_e,
G_v=(Z_v-Z_{v-1})/2, e=0,...,3, with Z=+1 on bit 0.
This is a tiny gauge-protected toy, NOT a photon/GR demonstration.
Run: python hdp_m6_quantum_loop.py
"""
from __future__ import annotations
import itertools, json, pathlib
import numpy as np
from scipy.linalg import eigh
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = pathlib.Path(__file__).parent
N=4
D=1<<N
states=np.arange(D)
# z[b,i] = +/-1, bit i
z=np.array([[1-2*((b>>i)&1) for i in range(N)] for b in states], dtype=float)
g=np.array([(z[:,i]-z[:,(i-1)%N])/2.0 for i in range(N)]).T
v=np.sum(g*g,axis=1)
H0=np.diag(v)  # U=1
Xsum=np.zeros((D,D))
for b in range(D):
    for i in range(N):
        Xsum[b, b^(1<<i)] = 1
assert np.allclose(Xsum, Xsum.T)
physical = np.where(v==0)[0].tolist()
assert physical == [0, 15], physical
Q=np.diag(v)

# local ring move: |++++><----| + |----><++++|
R=np.zeros((D,D)); R[0,15]=R[15,0]=1.
comm_norms=[]
for i in range(N):
    G=np.diag(g[:,i])
    comm_norms.append(float(np.linalg.norm(G@R-R@G,ord='fro')))
assert max(comm_norms)<1e-14

# Four elementary flips in all 4! orders. H0 energies above physical sector.
paths=[]
for order in itertools.permutations(range(N)):
    b=0; energ=[]
    for edge in order[:-1]:
        b ^= (1<<edge)
        energ.append(v[b])
    paths.append({'order':list(order),'energies':list(map(int,energ)),
                  'contribution': 1/np.prod(energ)})
coefficient=float(sum(x['contribution'] for x in paths))
assert abs(coefficient-2.5)<1e-12
path_energy_mid_hist={"2U":sum(x['energies'][1]==2 for x in paths),
                      "4U":sum(x['energies'][1]==4 for x in paths)}

ratios=np.array([0.025,0.035,0.05,0.075,0.10,0.125,0.15,0.20,0.25,0.30])
results=[]
for t in ratios:
    H=H0-t*Xsum
    eig,vec=eigh(H)
    gap=float(eig[1]-eig[0]); pred=float(5*t**4)
    leak0=float(np.real(vec[:,0].conj()@Q@vec[:,0]))
    leak1=float(np.real(vec[:,1].conj()@Q@vec[:,1]))
    subprob0=float(abs(vec[0,0])**2+abs(vec[15,0])**2)
    results.append({'t_over_U':float(t), 'deltaE_over_U':gap, 'leading_gap_over_U':pred,
                    'ratio_exact_to_leading':gap/pred, 'ground_gauss_penalty_exp':leak0,
                    'first_excited_gauss_penalty_exp':leak1,
                    'ground_physical_weight':subprob0})
# fit small t, exclude lowest for numerical? all high precision enough
rsmall=[r for r in results if r['t_over_U']<=0.125]
xs=np.log([r['t_over_U'] for r in rsmall]); ys=np.log([r['deltaE_over_U'] for r in rsmall])
fit_exp=float(np.polyfit(xs,ys,1)[0])
# also convergence as t->0 ratio
print('Physical states (decimal bits):',physical)
print('path midpoint counts:', path_energy_mid_hist)
print('Fourth order coupling: H+-/U = -',coefficient,' (t/U)^4')
print('Ring commutator Frobenius norms',comm_norms)
print('Measured log slope <=0.125',fit_exp)
print('ratio, splitting, asymptote, ratio, Gauss penalty, phys weight')
for r in results:
 print(f"{r['t_over_U']:6.3f}  {r['deltaE_over_U']:12.8g} {r['leading_gap_over_U']:12.8g}  {r['ratio_exact_to_leading']:9.5f}  {r['ground_gauss_penalty_exp']:10.6g}  {r['ground_physical_weight']:9.6f}")

plt.figure(figsize=(8.0,5.0))
plt.loglog(ratios,[r['deltaE_over_U'] for r in results],'o-',label='Tačno: dijagonalizacija 16×16')
plt.loglog(ratios,[r['leading_gap_over_U'] for r in results],'--',label=r'Perturbativno: $5(t/U)^4$')
plt.xlabel(r'Odnos $t/U$')
plt.ylabel(r'Rascep $\Delta E/U$')
plt.title('M6 - kolektivni prelaz nastaje u četvrtom redu')
plt.grid(alpha=.22,which='both')
plt.legend(frameon=False)
plt.tight_layout(); plt.savefig(ROOT/'hdp_m6_razcep_spektra.png',dpi=175); plt.close()

plt.figure(figsize=(8.0,5.0))
plt.plot(ratios,[r['ratio_exact_to_leading'] for r in results],'o-', label=r'$\Delta E / (5t^4/U^3)$')
plt.plot(ratios,[r['ground_physical_weight'] for r in results],'s-', label='Težina podprostora G=0 u osnovnom stanju')
plt.axhline(1,color='gray',linestyle='--',alpha=.7)
plt.ylim(0,1.06);plt.xlabel(r'Odnos $t/U$');plt.ylabel('Bezdimenzionalna vrednost')
plt.title('M6 - granica efektivne simetrije i virtuelno narušavanje')
plt.grid(alpha=.22);plt.legend(frameon=False)
plt.tight_layout();plt.savefig(ROOT/'hdp_m6_zastita_simetrje.png',dpi=175);plt.close()

out={'model': 'four_link_toy_ring', 'gauss_generators':'G_i=(Z_i-Z_(i-1))/2',
     'microscopic_hamiltonian': 'H=U sum G_i^2 - t sum X_i',
     'dimension':D,'physical_basis_indices':physical,
     'leading_offdiagonal_in_physical_sector': '-(5/2)*(t**4/U**3)',
     'leading_doublet_gap': '5*t**4/U**3',
     'path_counts':path_energy_mid_hist,'fourth_order_path_sum':coefficient,
     'ring_commutator_norms':comm_norms,'fitted_slope_loglog_low_t':fit_exp,
     'measurements':results,
     'warnings':['H does not have exact local gauge invariance.',
                 'Penalty enforces effective low-energy G=0 only.',
                 'One plaquette does not have gapless propagating photons.',
                 'It is not a reproduction of the Gu-Wen spin-2 microscopic Hamiltonian.',
                 'The microscopic variables already live on a chosen spatial graph.']}
(ROOT/'hdp_m6_rezultati.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf8')