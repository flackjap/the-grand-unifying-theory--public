#!/usr/bin/env python3
"""Dimensionless radial Schrödinger-Poisson fixed-charge ground state.
   Units: hbar=m0=kappa=N=1. Exploratory numerical test, not discovery of gravity.
"""
import argparse
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import cumulative_trapezoid, trapezoid


def solve(n=800, L=40., steps=120, mix=.35):
    dr = L/(n+1)
    r = np.arange(1,n+1)*dr
    u = r*np.exp(-r*r/(2*3.76**2))
    u /= np.sqrt(4*np.pi*dr*np.sum(u*u))
    off = np.full(n-1, -1/(2*dr*dr))
    former = None
    for iteration in range(steps):
        q = u*u
        inner = cumulative_trapezoid(q, r, initial=0.)
        # q_outer(r)=int_r^infty q(s)/s ds
        outer = -cumulative_trapezoid((q/r)[::-1], r[::-1], initial=0.)[::-1]
        # Poisson field; at first grid point omitted 0->dr integral (O(dr^3))
        U = -4*np.pi*(inner/r + outer)
        diag = np.full(n, 1/dr**2) + U
        eigs, eigvecs = eigh_tridiagonal(diag, off, select='i', select_range=(0,0))
        new_u = eigvecs[:,0]
        if new_u[0] < 0: new_u *= -1
        new_u /= np.sqrt(4*np.pi*dr*np.sum(new_u*new_u))
        diff = np.sqrt(4*np.pi*dr*np.sum((new_u-u)**2))
        u = (1-mix)*u + mix*new_u
        u /= np.sqrt(4*np.pi*dr*np.sum(u*u))
        if diff < 1e-9: break
    q=u*u
    inner=cumulative_trapezoid(q,r,initial=0.)
    outer=-cumulative_trapezoid((q/r)[::-1],r[::-1],initial=0.)[::-1]
    U=-4*np.pi*(inner/r+outer)
    t=4*np.pi * .5 * np.sum(np.diff(np.r_[0,u,0])**2)/dr
    w=4*np.pi * .5 * trapezoid(q*U, r)
    energy=t+w
    R_rms = np.sqrt(4*np.pi*trapezoid(r*r*q, r))
    return dict(n=n,L=L,iterations=iteration+1,converged=diff<1e-9,diff=diff,kinetic=t,potential=w,E=energy,
                virial=2*t+w, r_rms=R_rms, chemical_potential=eigs[0], r=r,u=u,U=U)

if __name__ == '__main__':
    for n,L in [(400,30.),(800,40.),(1600,50.)]:
        o=solve(n,L)
        print({k:float(v) if isinstance(v,np.floating) else v for k,v in o.items() if k not in ['r','u','U']})