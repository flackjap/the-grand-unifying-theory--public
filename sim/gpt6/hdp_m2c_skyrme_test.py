#!/usr/bin/env python3
"""M2c: independent checks for classical hedgehog and far-field dipole EFT.
Uses dimensionless radial Skyrme energy and FFT sum for Gaussian dipole sources.
This is NOT a numerical solution of a two-skyrmion field configuration.
"""
from __future__ import annotations
import argparse
import numpy as np
from scipy.integrate import solve_bvp, simpson
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path

DIR = Path(__file__).resolve().parent


def coeff_b(a):
    return a**3 * (a*a+2)/(15*(2*a*a+1))


def solve_hedgehog(L=60.0, eps=0.01, tol=2e-8, n=1200):
    x=np.geomspace(eps, L, n)
    def fun(x,y,p):
        f, fp = y
        ss=np.sin(f)**2
        den=x*x+2*ss
        fpp=(-2*x*fp-np.sin(2*f)*(fp*fp-1-ss/(x*x)))/den
        return np.vstack((fp,fpp))
    def bc(ya,yb,p):
        a=p[0]
        b=coeff_b(a)
        return np.array([ya[0] - (np.pi-a*eps+b*eps**3),
                         ya[1] - (-a+3*b*eps**2),
                         yb[1]+2*yb[0]/L])
    y=np.vstack((2*np.arctan((1.4/x)**2), -4*(1.4/x)**2 / (x*(1+(1.4/x)**4))))
    # denominator of f' formula: d/dx 2 atan(a^2 / x^2) = -4 a^2/[x^3*(1+a^4/x^4)]
    sol=solve_bvp(fun,bc,x,y,p=np.array([2.0]), tol=tol, max_nodes=40000, verbose=0)
    if not sol.success:
        raise RuntimeError(f"BVP failed L={L}: {sol.message}")
    xg=np.geomspace(eps,L,15000)
    f,fp=sol.sol(xg)
    sf=np.sin(f)
    e2=simpson(xg*xg*fp*fp+2*sf*sf,x=xg)
    e4=simpson(2*sf*sf*fp*fp+(sf**4)/(xg*xg),x=xg)
    qpartial=simpson((-2/np.pi)*fp*sf*sf,x=xg)
    C=L*L*sol.sol(L)[0]
    e2tail=2*C*C/(L**3)
    e4tail=C**4/(L**9)
    a=float(sol.p[0])
    qcore=2*a**3*eps**3/(3*np.pi)
    # contribution from origin to eps where f = pi - a*x + O(x^3)
    e2core=a*a*eps**3
    e4core=a**4*eps**3
    E2=e2+e2tail+e2core
    E4=e4+e4tail+e4core
    return {"L":L,"eps":eps,"a":a,"C":float(C),"E2":float(E2),"E4":float(E4),
            "E":float(E2+E4),"virial":float((E2-E4)/(E2+E4)),
            "B_numerical":float(qpartial+qcore), "f1":float(sol.sol(1)[0]), "solution":sol}


def calc_fft_dipole(sets, N=144, L=64., sigma=0.60):
    # Periodic spectral evaluation for a triplet of linearly coupled, massless
    # scalar fields with gaussian dipole sources.
    # E_inter = - (1/L^3) sum_{k != 0} exp(-sigma^2 k^2)
    #    [k^T R k]/k^2 * cos(k_z D)
    k=2*np.pi*np.fft.fftfreq(N, d=L/N)
    xx=k[:,None,None]
    yy=k[None,:,None]
    zz=k[None,None,:]
    ksq=xx*xx+yy*yy+zz*zz
    gauss=np.exp(-sigma*sigma*ksq)
    k2=np.where(ksq==0,np.inf,ksq)
    # R=rotation around x 180: diag(1,-1,-1) -> attraction
    # R=rotation around z 180: diag(-1,-1,1) -> repulsion
    forms={"perpendicular": xx*xx-yy*yy-zz*zz,
           "parallel": -xx*xx-yy*yy+zz*zz,
           "aligned":ksq}
    output={}
    for name, form in forms.items():
        modes=np.sum(gauss*form/k2,axis=(0,1))
        output[name]=np.array([-np.dot(modes,np.cos(k*D))/L**3 for D in sets])
    return output


def main(args):
    print('HEDGEHOG FIELD')
    sols=[solve_hedgehog(L=L) for L in (20,40,80)]
    for s in sols:
        print('L',s['L'],'a',s['a'],'C',s['C'],'E2',s['E2'],'E4',s['E4'],
              'E',s['E'],'virial',s['virial'],'B_integral',s['B_numerical'],'f(1)',s['f1'])
    s=sols[-1]
    x=np.linspace(.01,25,1600)
    f, fp = s['solution'].sol(x)
    fig,ax=plt.subplots(figsize=(7.2,4.6))
    ax.plot(x,f,label='Numerički profil f(r)',linewidth=2)
    ax.plot(x,np.where(x>=3,s['C']/x**2,np.nan),':',label='Asimptotski rep C/r² (r ≥ 3)',linewidth=2)
    ax.set_xlim(0,15);ax.set_ylim(0,np.pi+0.1)
    ax.set_xlabel('Bezdimenzionalno rastojanje r')
    ax.set_ylabel('Profil f(r)')
    ax.set_title('M2c - topološki soliton i dipolni rep')
    ax.grid(alpha=.25);ax.legend();fig.tight_layout()
    fig.savefig(DIR/'hdp_m2c_hedgehog_profile.png',dpi=170);plt.close(fig)
    # exact size scaling for one fixed shape
    E2,E4=s['E2'],s['E4']
    scales=np.linspace(.35,2.3,240)
    fig,ax=plt.subplots(figsize=(7.2,4.6))
    ax.plot(scales,scales*E2+E4/scales,label='E(s) = s E₂ + E₄/s',linewidth=2)
    ax.axvline(1,linestyle='--',color='gray',label='s=1')
    ax.set_xlabel('Skala veličine solitona s')
    ax.set_ylabel('Bezdimenzionalna energija')
    ax.set_title('M2c - stabilizacija skale preko E₂ + E₄')
    ax.grid(alpha=.25);ax.legend();fig.tight_layout()
    fig.savefig(DIR/'hdp_m2c_scale_stability.png',dpi=170);plt.close(fig)
    # EFT far-field dipole interaction: report in normalized units p = kappa = 1
    ds=np.array([3.,4.,5.,6.,7.,8.,10.,12.])
    values=calc_fft_dipole(ds,N=args.N,L=args.box,sigma=args.sigma)
    print('DIPOLE SPECTRAL TEST N L sigma',args.N,args.box,args.sigma)
    for i,D in enumerate(ds):
        va=values['perpendicular'][i]
        vr=values['parallel'][i]
        v0=values['aligned'][i]
        pa=-2/(4*np.pi*D**3)
        pr=+4/(4*np.pi*D**3)
        print(f'D={D:4g} att={va:+.8e} expected={pa:+.8e} error={va/pa-1:+.5%}  rep={vr:+.8e} expected={pr:+.8e} error={vr/pr-1:+.5%} aligned={v0:+.4e}')
    # log-log absolute potential for attractive and repulsive channels
    fig,ax=plt.subplots(figsize=(7.2,4.6))
    ax.loglog(ds,np.abs(values['perpendicular']),'o-',label='Atraktivni kanal (spektralno)')
    ax.loglog(ds,np.abs(values['parallel']),'s-',label='Repulzivni kanal (spektralno)')
    ax.loglog(ds,2/(4*np.pi*ds**3),'--',label='Atraktivni - teorija R⁻³')
    ax.loglog(ds,4/(4*np.pi*ds**3),':',label='Repulzivni - teorija R⁻³')
    ax.set_xlabel('Razdvajanje R')
    ax.set_ylabel('|E_inter| (normalizovane jedinice)')
    ax.set_title('M2c - dipolni odgovor, orijentacija i zakon rastojanja')
    ax.grid(alpha=.25);ax.legend(fontsize=9);fig.tight_layout()
    fig.savefig(DIR/'hdp_m2c_dipole_interaction.png',dpi=170);plt.close(fig)
    # one parameter fit power law at close-to-asymptotic points R 3..8, not too close to images
    for name in ('perpendicular','parallel'):
        mask=(ds>=4)&(ds<=8)
        slope=np.polyfit(np.log(ds[mask]),np.log(np.abs(values[name][mask])),1)[0]
        print('fit exponent',name,slope)

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--N',type=int,default=160);ap.add_argument('--box',type=float,default=80.);ap.add_argument('--sigma',type=float,default=.6)
    main(ap.parse_args())