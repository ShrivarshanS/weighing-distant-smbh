# Why Do Direct Dynamical Mass Techniques Fail for Distant SMBHs, and How Reliable Are Virial Scaling Proxies?
## 1. Project Overview & Research Question
In extragalactic astrophysics calculating the masses of central engines is essential for understanding galaxy co-evolution 
While local stars and nearby galactic centers can be weighed by the method of directly resolved orbits, high-redshift hyper-luminous quasars TON 618 are unresolved
This repository investigates:
1. The Spatial Breakdown: Why classical Newtonian and Keplerian dynamics fail observationally for long distances
2. The Time-Domain Replacement: How reverberation mapping and single-epoch radius-luminosity scaling proxies substitute for spatial resolution.
3. The Systematic Geometry Bias: Quantifying the systematic mass uncertainties introduced by the dimensionless virial factor
-----
## 2. Theoretical Progression
### A. Single Star Systems:
When the central mass is overwhelmingly larger than the orbiting body , the center of mass remains inside the primary body. Direct centripetal-gravitational balance isolates the central mass:
  (G * M_sun * m) / r^2 = (m * v^2) / r  ==>  M_sun = (4 * pi^2 * r^3) / (G * T^2)
   where r ≈ 1AU and T ≈ 1 year with respect to Earth. This results in the mass of the star, here the sun being: M_sun ≈ 1.989 x 10^30 kg 
### B. Binary Star Systems:
When both the stars have comparable masses, the test-particle assumption breaks down. Both stars orbit a mutual center of mass in empty space. Kepler’s Third Law yields only the combined sum of both masses:
  (M_1 + M_2) = (4 * pi^2 * a^3) / (G * P^2)
To find the individual masses, astronomers break the degeneracy using radial velocity semi-amplitudes from double-lined spectra and the orbital inclination angle 'i' from eclipses:
 M_(1,2) * sin^3(i) = (1.036149 * 10^-7 ) * (1 - e^2)^(3/2) * (K_1 + K_2)^2 * K_(2,1) * P
 ### C. The Galactic Centers:
 For a galactic center like Sagittarius A* in the Milky Way we revert back to the test-particle regime.Using infrared adaptive optics, individual stellar orbits are directly tracked:
 -Star S2 Pericenter: r_p ≈ 120 AU, v_p ≈ 7,700 km/s, P ≈ 16.05 years.
 - Applying the vis-viva equation: v^2 = G * M * (2/r - 1/a) yields:
   M_(Sgr A*) ≈ (4.15 +/- 0.01) x 10^6 Solar Masses (~4.15 Million Suns)
-----
## 3. The Spatial Limit of Observational Boundaries
To directly measure a central mass via orbital mechanics, matter must be observed inside the black hole’s gravitational sphere of influence:
  r_infl ≈ (G * M_BH) / (sigma_*^2)
  where sigma_* is the stellar velocity dispersion of the host galaxy bulge
At cosmic distances, this physical radius subtends an angular size:
  theta ≈ r_infl / D_A
  where D_A is the angular diameter distance to the galaxy
For high-redshift quasars like TON 618 , theta falls below micro-arcsecond scales. This is orders of magnitude smaller than the optical diffraction floor of modern space and ground observatories.
Because spatial tracking is prevented by diffraction, cosmological surface brightness dimming, and central point-spread glare, mass estimation must shift from spatial coordinates to time-domain spectroscopy:
* Reverberation Mapping: Deriving radius from light-travel time delay R_BLR = c * tau where tau is the light-travel time across the Broad Line Region
* Empirical Scaling: Using continuum luminosity as a physical size proxy R_BLR proportional to L^alpha where L is the optical continuum luminosity and alpha ≈ 0.5 to 0.7
* Virial Theorem: Converting line broadening into velocity dispersion M_BH = f * ( R_BLR * (delta_v)^2 ) / G where f is the dimensionless geometry factor, delta_v is the emission line Doppler width
-----
## 4. Research Roadmap
- [x] **Stage 1:** Classical mass baselines.
- [x] **Stage 2:** Empirical Radius-Luminosity (R-L) scaling relations and single-epoch TON 618 mass solver.
- [x] **Stage 3:** Archival data ingestion (NGC 5548 continuum and broad H-beta time-series from AGN Watch).
- [ ] **Stage 4:** Comparative light-curve processing, flux normalization, and visual lag verification.
- [ ] **Stage 5:** Time lag (tau) extraction via Interpolated Cross-Correlation Analysis.
- [ ] **Stage 6:** Modeling virial factor geometry systematics across the range 1.0 <= f <= 5.5.
- [ ] **Stage 7:** Compiling research paper draft using the AAS LaTeX template (`aastex631`).
- [ ] **Stage 8:** Final repository release (`v1.0.0`) for portfolio submission.
-----
## References

1. Torres, G., Andersen, J., & Giménez, A. (2010), *A&ARv*, 18, 67–126.
2. Ghez, A. M., et al. (2008), *ApJ*, 689, 1044.
3. Gillessen, S., et al. (2009), *ApJ*, 692, 1075.
4. Peterson, B. M. (1993), *PASP*, 105, 247.
5. Shemmer, O., et al. (2004), *ApJ*, 614, 547.
