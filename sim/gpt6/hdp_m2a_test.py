#!/usr/bin/env python3
"""HDP model M2a: Derrick scaling + M2b illustrative Q-ball.

Reproducible exploratory computation. Units c=hbar=m=1, lambda=v=1
for the static test; U(f)=f^2/2-f^4/2+f^6/6 for Q-ball test.
NO gravitational force is modeled or inferred from this code.
Requires numpy scipy matplotlib.
"""
import argparse
from pathlib import Path

import numpy as np
from scipy.integrate import solve_bvp, simpson


def static_energy(R, A=0.5, v=1.0, lam=1.0):
    """Exact 3D spatial integrals for Psi=v+A*exp(-r^2/(2R^2)), phase=0."""
    pi32 = np.pi**1.5
    grad = 0.75 * pi32 * A*A * R
    pot = lam * R**3 * (
        v*v*A*A*pi32
        + v*A**3*(2*np.pi/3)**1.5
        + 0.25*A**4*(np.pi/2)**1.5
    )
    return grad, pot, grad+pot


def qball(omega=0.65, L=40.0, n=500, tol=5e-6):
    """Solve f''+2 f'/r=(1-omega^2)f-2f^3+f^5 for radial Q-ball.

    Vacuum is f=0, f'(0)=0, f(L)=0.
    Singular radial term is handled by solve_bvp's S matrix.
    """
    r = np.linspace(0, L, n)
    guess = 1.5 / (1.0 + np.exp(np.clip((r-5.0)/1.5, -40, 40)))
    trial = np.vstack((guess, np.gradient(guess, r)))

    def fun(_r, y):
        f = y[0]
        return np.vstack((y[1], (1-omega**2)*f - 2*f**3 + f**5))

    def bc(ya, yb):
        return np.array([ya[1], yb[0]])

    result = solve_bvp(
        fun, bc, r, trial,
        S=np.array([[0.0, 0.0], [0.0, -2.0]]),
        tol=tol, max_nodes=20000,
    )
    if result.status != 0 or result.y[0, 0] < 0.1:
        raise RuntimeError(f"No nontrivial converged Q-ball: {result.message}")

    x, f, fp = result.x, result.y[0], result.y[1]
    potential = 0.5*f*f-0.5*f**4+(f**6)/6
    Q = 4*np.pi*omega*simpson(x*x*f*f, x=x)
    E = 4*np.pi*simpson(x*x*(0.5*(omega*omega*f*f + fp*fp) + potential), x=x)
    tail_r = np.linspace(10, 19, 80)
    tail_f = result.sol(tail_r)[0]
    fitted_slope = np.polyfit(tail_r, np.log(tail_r*tail_f), 1)[0]
    return {
        'omega': omega, 'L': L, 'nodes': len(x), 'f0': float(f[0]),
        'Q': float(Q), 'E': float(E), 'E_over_Q': float(E/Q),
        'max_BVP_residual': float(np.max(result.rms_residuals)),
        'tail_fit_slope': float(fitted_slope),
        'tail_expected_slope': -float(np.sqrt(1-omega**2)),
        'solution': result,
    }


def make_plots(out: Path, sol):
    import matplotlib.pyplot as plt

    R = np.geomspace(0.2, 2.5, 300)
    grad, pot, energies = static_energy(R)
    fig, ax = plt.subplots(figsize=(7.6, 4.7))
    ax.plot(R, energies, label='Total energy')
    ax.plot(R, grad, '--', label='Gradient contribution')
    ax.plot(R, pot, ':', label='Potential contribution')
    ax.set(xlabel='Localized width R (natural units)', ylabel='Static energy (natural units)',
           title='M2a: the static lump shrinks rather than stabilizes')
    ax.set_xlim(0.2, 2.5)
    ax.grid(alpha=0.25)
    ax.legend()
    fig.tight_layout()
    fig.savefig(out/'hdp_m2a_derrick_scaling.png', dpi=170)
    plt.close(fig)

    x = np.linspace(0, 20, 800)
    f = sol['solution'].sol(x)[0]
    fig, ax = plt.subplots(figsize=(7.6, 4.7))
    ax.plot(x, f, label='Q-ball amplitude f(r)')
    ax.set(xlabel='Radius r (natural units)', ylabel='Amplitude f(r)',
           title=f"M2b: localized phase-rotating configuration (omega={sol['omega']})")
    ax.grid(alpha=0.25)
    ax.legend()
    fig.tight_layout()
    fig.savefig(out/'hdp_m2b_qball_profile.png', dpi=170)
    plt.close(fig)


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--out', type=Path, default=Path('/mnt/data'))
    args = p.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)

    print('STATIC M2a - Gaussian family, v=1, lambda=1, A=0.5')
    print('R       gradient    potential       E')
    for R in (0.25, 0.5, 1.0, 2.0):
        t, v, e = static_energy(R)
        print(f'{R:4.2f}   {t:10.6f}  {v:10.6f}   {e:10.6f}')

    print('\nQ-BALL M2b - f^2/2 - f^4/2 + f^6/6, omega=0.65')
    for L in (30.0, 40.0, 50.0):
        o = qball(L=L)
        print(f"L={L:4.0f} | f(0)={o['f0']:.9f} Q={o['Q']:.6f} "
              f"E={o['E']:.6f} E/Q={o['E_over_Q']:.8f} "
              f"max_rms_res={o['max_BVP_residual']:.2e}")
    o = qball(L=40.0, tol=1e-6)
    print(f"TAIL FIT: {o['tail_fit_slope']:.9f}; analytic: {o['tail_expected_slope']:.9f}")
    make_plots(args.out, o)
    print(f"Saved charts in: {args.out}")


if __name__ == '__main__':
    main()