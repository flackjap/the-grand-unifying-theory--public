#!/usr/bin/env python3
"""HDP M3: controlled multipole and weak-field lensing tests.

This script compares known analytic models. It does not simulate a fundamental
microphysical theory or provide evidence for a new gravity model.

Dependencies: numpy, scipy, matplotlib.
"""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.special import erf
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parent
C = 299_792_458.0  # m/s (exact)
GM_SUN = 1.3271244e20  # m^3/s^2, IAU nominal gravitational parameter
R_SUN = 6.957e8  # m, IAU nominal solar radius
RAD_TO_ARCSEC = 180.0 / np.pi * 3600.0
SIGMA = 1.0  # chosen dimensionless Gaussian source width


def gaussian_monopole(r: np.ndarray, sigma: float = SIGMA) -> np.ndarray:
    """Potential G_sigma * [1/(4 pi r)] for a unit Gaussian charge."""
    x = np.asarray(r, dtype=float) / (np.sqrt(2) * sigma)
    return erf(x) / (4 * np.pi * np.asarray(r))


def gaussian_dipole_axis(r: np.ndarray, sigma: float = SIGMA) -> np.ndarray:
    """Field of source -d_z G_sigma on the positive z axis, unit dipole."""
    r = np.asarray(r, dtype=float)
    x = r / (np.sqrt(2) * sigma)
    return (erf(x) - 2*x*np.exp(-x*x)/np.sqrt(np.pi))/(4*np.pi*r*r)


def light_deflection(gamma: float, b: float = R_SUN):
    """Deflection in weak-field PPN metric by quadrature and closed form.

    n(r) = 1 + (1+gamma) GM/(c^2 r) (first order)
    alpha = integral of transverse index gradient along unperturbed ray.
    """
    integral, error = quad(lambda u: (1 + u*u)**(-1.5),
                           -np.inf, np.inf, epsabs=2e-12, epsrel=2e-12)
    numerical = (1 + gamma) * GM_SUN / (b * C*C) * integral
    analytic = 2*(1 + gamma)*GM_SUN/(b*C*C)
    return numerical, analytic, error


def main():
    r = np.geomspace(0.3, 90, 400)
    m = gaussian_monopole(r)
    d = gaussian_dipole_axis(r)
    far = r > 8
    slope_m = np.polyfit(np.log(r[far]), np.log(m[far]), 1)[0]
    slope_d = np.polyfit(np.log(r[far]), np.log(d[far]), 1)[0]
    assert abs(slope_m + 1.0) < 2e-5
    assert abs(slope_d + 2.0) < 2e-5

    fig, ax = plt.subplots(figsize=(8.3, 5.2))
    ax.loglog(r, m, label=f'Gaussov monopolski izvor (nagib {slope_m:.4f})', lw=2.2)
    ax.loglog(r, d, label=f'Izvod Gaussovog izvora / dipol (nagib {slope_d:.4f})', lw=2.2)
    ax.loglog(r, 1/(4*np.pi*r), '--', lw=1.0, alpha=.65, label='Asimptota 1/(4πr)')
    ax.loglog(r, 1/(4*np.pi*r*r), '--', lw=1.0, alpha=.65, label='Asimptota 1/(4πr²)')
    ax.set(xlabel='r / σ', ylabel='|θ| (normalizovana jedinica)',
           title='M3a - isti bezmaseni propagator, različit izvor')
    ax.grid(True, which='both', alpha=0.18)
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(OUT / 'hdp_m3_monopol_dipol.png', dpi=190)
    plt.close(fig)

    gammas = [-1.0, 0.0, 1.0]
    checks = []
    for gamma in gammas:
        numerical, analytic, err = light_deflection(gamma)
        assert abs(numerical-analytic) < 2e-15
        checks.append({
            'gamma': gamma,
            'alpha_arcsec_quadrature': numerical*RAD_TO_ARCSEC,
            'alpha_arcsec_analytic': analytic*RAD_TO_ARCSEC,
        })

    gg = np.linspace(-1.15, 1.2, 500)
    aa = 2*(1 + gg)*GM_SUN/(R_SUN*C*C)*RAD_TO_ARCSEC
    fig, ax = plt.subplots(figsize=(8.3, 5.0))
    ax.plot(gg, aa, lw=2.2, label='Slabopoljska predikcija α(γ)')
    for row, label in zip(checks, ['Konformni skalar', 'γ = 0 (referenca)', 'GR']):
        ax.scatter([row['gamma']], [row['alpha_arcsec_analytic']], s=54, zorder=3)
        ax.annotate(f"{label}: {row['alpha_arcsec_analytic']:.4f}\u2033",
                    (row['gamma'], row['alpha_arcsec_analytic']),
                    textcoords='offset points', xytext=(8, 8), fontsize=9)
    ax.axvspan(1+2.1e-5-2*2.3e-5, 1+2.1e-5+2*2.3e-5,
               color='grey', alpha=.18, label='Cassini: približno 2σ u γ')
    ax.set(xlim=(-1.15, 1.2), ylim=(-0.15, max(aa)*1.10),
           xlabel='PPN parametar γ', ylabel='Otklon zraka pri rubu Sunca (lučne sekunde)',
           title='M3b - Newtonovo ubrzanje nije dovoljno za gravitaciju')
    ax.grid(alpha=.2)
    ax.legend(fontsize=8, loc='upper left')
    fig.tight_layout()
    fig.savefig(OUT / 'hdp_m3_savijanje_svetlosti.png', dpi=190)
    plt.close(fig)

    cassini_center = 1 + 2.1e-5
    cassini_sigma = 2.3e-5
    # f = fraction of the Newtonian potential sourced by a purely conformal
    # scalar in a *specified linear mixture* of tensor + conformal scalar metrics.
    # This is illustrative, not a universal scalar-tensor constraint.
    f_center = (1 - cassini_center)/2
    f_sigma = cassini_sigma/2
    results = {
        'run_type': 'analytical_model_comparison_not_observation',
        'gaussian_source_width_sigma_dimensionless': SIGMA,
        'monopole_field_power_fit': slope_m,
        'dipole_field_power_fit': slope_d,
        'solar_gm_m3_s2': GM_SUN,
        'nominal_solar_radius_m': R_SUN,
        'light_deflection': checks,
        'cassini_gamma_center': cassini_center,
        'cassini_gamma_sigma': cassini_sigma,
        'illustrative_scalar_fraction_f_center': f_center,
        'illustrative_scalar_fraction_f_sigma': f_sigma,
        'illustrative_positive_f_upper_2sigma': max(0.0, f_center + 2*f_sigma),
        'notes': [
            'The stationary derivative source has no monopole if J is regular and compact.',
            'The conformal scalar does not bend light, even if Newtonian attraction is calibrated.',
            'The mixture bound is conditional and not a generic bound on scalar gravity.',
        ],
    }
    with (OUT / 'hdp_m3_results.json').open('w') as fp:
        json.dump(results, fp, indent=2, ensure_ascii=False)
    print(json.dumps(results, indent=2, ensure_ascii=False))

if __name__ == '__main__':
    main()