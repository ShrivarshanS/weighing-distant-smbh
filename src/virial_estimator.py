"""
Stage 2: Empirical R-L Scaling & Single-Epoch TON 618 Mass Estimator
Applies the Bentz et al. (2013) R-L relation and the virial mass equation.
"""

import numpy as np

G_SI = 6.67430e-11          # m^3 kg^-1 s^-2
C_SI = 2.99792458e8         # m/s
M_SUN_KG = 1.98847e30       # kg
DAY_S = 86400.0             # seconds


def estimate_blr_radius_lt_days(l_5100_erg_s: float) -> float:
    """Computes BLR radius in light-days from monochromatic 5100 A luminosity (Bentz et al. 2013)."""
    k_intercept = 1.527
    alpha_slope = 0.533
    log_r = k_intercept + alpha_slope * np.log10(l_5100_erg_s / 1e44)
    return float(10**log_r)


def estimate_smbh_mass(fwhm_km_s: float, l_5100_erg_s: float, f_factor: float = 1.0) -> float:
    """Computes SMBH virial mass in solar masses: M_BH = f * (R_BLR * FWHM^2) / G."""
    r_lt_days = estimate_blr_radius_lt_days(l_5100_erg_s)
    r_meters = r_lt_days * DAY_S * C_SI
    v_m_s = fwhm_km_s * 1000.0

    mass_kg = f_factor * (r_meters * (v_m_s**2)) / G_SI
    return float(mass_kg / M_SUN_KG)


if __name__ == "__main__":
    # TON 618 spectroscopic benchmarks (Shemmer et al. 2004)
    fwhm_ton618 = 7000.0      # km/s (broad H-beta FWHM)
    l5100_ton618 = 4.0e47     # erg/s (continuum luminosity at 5100 A)

    r_blr = estimate_blr_radius_lt_days(l5100_ton618)
    print(f"Estimated BLR Radius (TON 618): {r_blr:.1f} light-days")

    for f in [1.0, 1.4, 2.5, 4.3, 5.5]:
        mass = estimate_smbh_mass(fwhm_ton618, l5100_ton618, f_factor=f)
        print(f"f = {f:3.1f} -> M_BH = {mass:.2e} M_sun ({mass / 1e9:.1f}B M_sun)")
