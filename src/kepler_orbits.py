"""
Stage 1: Classical Mass Solvers (Resolved Dynamical Baselines)
1. Solar Benchmark (Test-particle approximation)
2. Double-Lined Eclipsing Binaries (Torres et al. 2010)
3. Galactic Center Sgr A* via Star S2 Pericenter (Vis-viva equation)
"""

import numpy as np

G_SI = 6.67430e-11          # m^3 kg^-1 s^-2
M_SUN_KG = 1.98847e30       # kg
AU_M = 1.495978707e11       # meters
DAY_S = 86400.0             # seconds


def solar_mass_from_orbit(r_meters: float, t_seconds: float) -> float:
    """Computes central mass in solar masses using the test-particle Kepler law."""
    mass_kg = (4.0 * np.pi**2 * r_meters**3) / (G_SI * t_seconds**2)
    return mass_kg / M_SUN_KG


def binary_star_masses(
    k1_kms: float,
    k2_kms: float,
    period_days: float,
    eccentricity: float,
    inclination_deg: float,
) -> tuple[float, float]:
    """Computes individual masses (M1, M2) in solar masses for a double-lined eclipsing binary."""
    sin_i = np.sin(np.radians(inclination_deg))
    const = 1.036149e-7
    ecc_factor = (1.0 - eccentricity**2) ** 1.5

    m1_sin3 = const * ecc_factor * (k1_kms + k2_kms) ** 2 * k2_kms * period_days
    m2_sin3 = const * ecc_factor * (k1_kms + k2_kms) ** 2 * k1_kms * period_days
    return m1_sin3 / (sin_i**3), m2_sin3 / (sin_i**3)


def sgr_a_star_vis_viva(v_peri_kms: float, r_peri_au: float, semi_major_au: float) -> float:
    """Computes central SMBH mass in solar masses from pericenter speed via the vis-viva equation."""
    v_m_s = v_peri_kms * 1000.0
    r_m = r_peri_au * AU_M
    a_m = semi_major_au * AU_M

    mass_kg = (v_m_s**2) / (G_SI * ((2.0 / r_m) - (1.0 / a_m)))
    return mass_kg / M_SUN_KG


if __name__ == "__main__":
    print(f"1. Sun (Earth Orbit):  {solar_mass_from_orbit(1.0 * AU_M, 365.256 * DAY_S):.4f} M_sun")
    m1, m2 = binary_star_masses(173.7, 222.8, 3.8898, 0.022, 88.8)
    print(f"2. V453 Cygni Binary:  M1 = {m1:.2f} M_sun, M2 = {m2:.2f} M_sun")
    print(f"3. Sgr A* (Star S2):   {sgr_a_star_vis_viva(7700.0, 120.0, 1020.0):.2e} M_sun")
