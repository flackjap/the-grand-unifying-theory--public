#!/usr/bin/env python3
"""M4: reproducible consistency tests of vector elasticity versus linear massless spin-2.
These are mathematical tests of existing linear theories, not a new microphysical derivation.
Dependencies: numpy, matplotlib.
"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parent
eta = np.diag([-1., 1., 1., 1.])
inds4 = [(i,j) for i in range(4) for j in range(i,4)]
inds3 = [(i,j) for i in range(3) for j in range(i,3)]


def unvec(vec, inds, n):
    h = np.zeros((n,n))
    for a,(i,j) in zip(vec, inds):
        h[i,j] = h[j,i] = a
    return h


def vecmat(h, inds):
    return np.array([h[i,j] for i,j in inds])


def linearized_einstein(h, qcov):
    """Symbol of G^(1)[h] for Fourier mode exp(i q_mu x^mu).
       metric signature (-,+,+,+); all tensor indices on h are lower.
    """
    qup = eta @ qcov
    q2 = qcov @ qup
    trace = np.trace(eta @ h)
    v = qup @ h  # v_nu = q^rho h_(rho nu)
    sh = qup @ h @ qup
    G2 = (-np.outer(qcov,v) - np.outer(v,qcov)
          + q2*h + trace*np.outer(qcov,qcov)
          + eta*(sh-q2*trace))
    return 0.5*G2


def einstein_matrix(q):
    mat = np.zeros((10,10))
    for j in range(10):
        e = np.zeros(10); e[j]=1
        mat[:,j] = vecmat(linearized_einstein(unvec(e,inds4,4),q), inds4)
    return mat


def gauge_matrix(q):
    mat = np.zeros((10,4))
    for j in range(4):
        xi = np.zeros(4); xi[j]=1
        h = np.outer(q,xi) + np.outer(xi,q)
        mat[:,j] = vecmat(h,inds4)
    return mat


def svd_rank(m, tol=1e-9):
    s = np.linalg.svd(m,compute_uv=False)
    return int((s>tol).sum()),s


def tt_project(h,k):
    khat = k/np.linalg.norm(k)
    P = np.eye(3)-np.outer(khat,khat)
    return P @ h @ P - .5*P*np.trace(P@h)


def tt_matrix(k):
    B = np.zeros((6,6))
    for j in range(6):
        e = np.zeros(6); e[j]=1
        B[:,j] = vecmat(tt_project(unvec(e,inds3,3),k),inds3)
    return B


def rot_z(theta):
    return np.array([[np.cos(theta),-np.sin(theta),0],
                     [np.sin(theta),np.cos(theta),0],[0,0,1.]])


def main():
    for omega in (0.8,1.0):
        q = np.array([-omega,0.,0.,1.])
        E = einstein_matrix(q)
        D = gauge_matrix(q)
        r,s = svd_rank(E)
        err_gauge=np.linalg.norm(E@D)
        ward=max(np.linalg.norm(linearized_einstein(unvec(np.eye(10)[j],inds4,4),q)@ (eta@q)) for j in range(10))
        print(f'omega={omega:.1f}, k=1: rank(E)={r}, nullity={10-r}, '
              f'max nonzero sv={s[0]:.8g}, gauge residual={err_gauge:.2e}, Bianchi residual={ward:.2e}')
        assert err_gauge < 1e-12
        assert ward < 1e-12
        assert r == (4 if omega == 1 else 6)
        if omega == 1.:
            hp = np.zeros((4,4)); hp[1,1]=1; hp[2,2]=-1
            hc = np.zeros((4,4)); hc[1,2]=hc[2,1]=1
            assert np.linalg.norm(linearized_einstein(hp,q)) < 1e-12
            assert np.linalg.norm(linearized_einstein(hc,q)) < 1e-12

    k=np.array([0.,0.,1.]); P=tt_matrix(k)
    r,s=svd_rank(P)
    print(f'3D spatial symmetric h_ij: dim=6, TT rank={r}, TT idempotence residual={np.linalg.norm(P@P-P):.2e}')
    assert r == 2
    assert np.linalg.norm(P@P-P)<1e-12
    # Isotropic linear-elastic displacement modes.
    cT,cL=1.0,1.7
    D=cT**2*np.eye(3)+(cL**2-cT**2)*np.outer(k,k)
    speeds=np.sqrt(np.linalg.eigvalsh(D))
    print('elastic displacement speeds:',speeds,' (2 transverse vectors, 1 longitudinal scalar)')

    # Rotational transformation around propagation axis: vector theta, tensor 2*theta.
    angles=np.linspace(0,2*np.pi,361)
    hplus=np.diag([1.,-1.,0.])/np.sqrt(2.)
    hcross=np.array([[0.,1.,0.],[1.,0.,0.],[0.,0.,0.]])/np.sqrt(2.)
    tensor_plus, tensor_cross, v_x, v_y=[],[],[],[]
    for a in angles:
        R=rot_z(a)
        h=R@hplus@R.T
        u=R@np.array([1.,0.,0.])
        tensor_plus.append(np.sum(h*hplus))
        tensor_cross.append(np.sum(h*hcross))
        v_x.append(u[0]);v_y.append(u[1])
    tensor_plus=np.array(tensor_plus)
    tensor_cross=np.array(tensor_cross)
    assert max(abs(tensor_plus-np.cos(2*angles)))<1e-12
    assert max(abs(tensor_cross-np.sin(2*angles)))<1e-12
    assert max(abs(np.array(v_x)-np.cos(angles)))<1e-12
    print('rotation test: vector angle phi, tensor angle 2phi, max errors <1e-12')

    fig,ax=plt.subplots(figsize=(9.2,5.0))
    ax.plot(np.degrees(angles),v_x,label='Vektorsko pobuđenje (helicitet 1): cos(φ)',linewidth=2)
    ax.plot(np.degrees(angles),tensor_plus,label='Tensorijalno pobuđenje (helicitet 2): cos(2φ)',linewidth=2)
    ax.axhline(0,linewidth=.8)
    ax.set(xlabel='Rotacija oko pravca prostiranja φ (stepeni)',ylabel='Normalizovana projekcija',title='M4: različite transformacije vektora i spin-2 tenzora')
    ax.legend(loc='upper right',fontsize=9);ax.grid(alpha=.25)
    fig.tight_layout();fig.savefig(OUT/'hdp_m4_heliciteti.png',dpi=180);plt.close(fig)

    # Hypothetical nearest-neighbor lattice massless mode, not derived physical graviton.
    ka=np.linspace(0.001,2.6,400)
    ratio=np.sin(ka/2)/(ka/2)
    relative_percent=100*(ratio-1)
    for x in (0.1,.5,1.0,2.0):
        err=100*(np.sin(x/2)/(x/2)-1)
        print(f'lattice k*a={x}: delta phase speed/c = {err:.6f}%')
    fig,ax=plt.subplots(figsize=(8.6,4.9))
    ax.plot(ka,relative_percent,label='Tačan odnos: sin(ka/2)/(ka/2) - 1',linewidth=2)
    ax.plot(ka,-100*ka**2/24,'--',label='Niskofrekventno: -(ka)²/24',linewidth=1.7)
    ax.set(xlabel='Bezdimenzioni proizvod k·a',ylabel='Odstupanje fazne brzine (%)',title='M4: primer dispersije na lokalnoj mreži (nije predviđanje hipoteze)')
    ax.grid(alpha=.25);ax.legend(fontsize=9)
    fig.tight_layout();fig.savefig(OUT/'hdp_m4_mrezna_disperzija.png',dpi=180);plt.close(fig)

if __name__=='__main__':
    main()