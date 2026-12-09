---
parent: desi-2305843022006328308
id: independent-forensic-audit
title: Independent multi-archive audit strengthens HVS case and narrows compact-binary window
kind: audit
author: Joshua Wolk (@joshuawolk)
date: 2026-12-09
summary: Independent checks of SPARCL DESI DR1 pixels, Gaia DR3/DR4 TAP, differential PS1 DR2 (2009-2014), ZTF, IRSA SED, and 3D orbits confirm the +503 km/s single-lined F star, rule out WD/1.4 Msun NS circular binaries, and refine the disk kick to 551-696 km/s.
evidence:
  - label: DESI DR1 pixels
    value: B/R/Z weighted mean +504.5 +/- 6.1 km/s (8 lines); Voigt Ha/Hb chi2_red 1.02-1.12; single CCF peak +502.5 km/s
  - label: DESI MWS pipelines
    value: Redrock +499.9, RVSpecFit +503.5 +/- 4.2, MWS SP +497.2 +/- 6.1 km/s; [Fe/H] -0.38 to -0.76, [a/Fe] +0.26 to +0.37
  - label: Rotation check
    value: Z-arm Ca II triplet FWHM 191-298 km/s (vs 63 km/s LSF) confirms real broadening (v sin i ~ 100-160 km/s)
  - label: Gaia DR3 vs DR4
    value: RUWE 1.007, excess noise 0.000 mas (740 obs, 52 vis periods), zero PM anomaly, 0 NSS/BH rows, 0 comoving stars in 10'
  - label: 15-yr photometry
    value: New diff PS1 DR2 (57 epochs, 2009-2014) g/r/z RMS 21-32 mmag (raw 1 mag dips proven clouds); ZTF 36 epochs flat
  - label: Binary exclusion
    value: Circular binaries up to 20 Msun ruled out for v_sys=0 (d=6.34 kpc) and for all bound fiducial orbits at d=10.67 kpc
  - label: Orbit & kick
    value: 100% unbound (711.4 [702, 724] km/s); disk crossing R=7.6-16.6 kpc needs v_ej=551-696 km/s rel. to rotating disk
reproduce:
  command: python3 findings/followups/desi-2305843022006328308/code/independent-forensic-audit/05_forensic_spectrum.py && python3 findings/followups/desi-2305843022006328308/code/independent-forensic-audit/07_orbits_and_binary_phase_space.py
  files:
    - path: findings/followups/desi-2305843022006328308/code/independent-forensic-audit/01_query_archives.py
      label: Gaia DR3/DR4, IRSA 2MASS/WISE/ZTF, PS1, and OpenAlex live archive queries
    - path: findings/followups/desi-2305843022006328308/code/independent-forensic-audit/03b_desi_sparcl_vizier_gaia.py
      label: DESI DR1 SPARCL spectrum & NOIRLab Data Lab MWS pipeline retrieval
    - path: findings/followups/desi-2305843022006328308/code/independent-forensic-audit/05_forensic_spectrum.py
      label: Direct B/R/Z pixel line fits, Voigt Stark wings, CaT v sin i, and CCF check
    - path: findings/followups/desi-2305843022006328308/code/independent-forensic-audit/06_photometry_variability_sed.py
      label: Differential 2009-2014 PS1 DR2 + ZTF periodogram and multi-band SED check
    - path: findings/followups/desi-2305843022006328308/code/independent-forensic-audit/07_orbits_and_binary_phase_space.py
      label: 2D compact-binary phase-space exclusion and 3D Milky Way orbit Monte Carlo
    - path: findings/followups/desi-2305843022006328308/code/independent-forensic-audit/forensic_audit_summary.json
      label: Complete machine-readable forensic audit results
  data_inputs: "Public live queries to SPARCL DESI DR1, NOIRLab Data Lab desi_dr1.mws, ESA Gaia DR3/DR4 TAP, MAST PS1 DR2, IRSA ZTF/2MASS/WISE/Dust, and OpenAlex"
---

## Findings
- **Independent raw-spectrum audit (SPARCL DESI DR1):** Direct fits to the retrieved 7,781-pixel spectrum (`S/N = 12.7 / 17.8 / 18.0` in B/R/Z) reproduce the instantaneous recession velocity across all three arms: B-arm (`Ca II K, Hd, Hg, Hb`) `+496.7 +/- 13.5 km/s` (joint Mg b `+508.1 +/- 14.1`), R-arm H-alpha `+523.6 +/- 12.3`, and resolved Z-arm Ca II triplet (`8498/8542/8662`) `+499.0 +/- 8.1 km/s` (8-line weighted mean `+504.5 +/- 6.1 km/s`, chi2 = 10.0/7 dof). Symmetric Voigt fits account for Balmer Stark wings cleanly (`H-alpha chi2_red = 1.018`, `H-beta chi2_red = 1.121`), and the full-spectrum CCF shows a single peak at `+502.5 km/s` (`r = 0.476` vs `0.088` at `0 km/s`) with no SB2 secondary component.
- **Third DESI pipeline, chemistry, and verified rapid rotation:** NOIRLab Data Lab `desi_dr1.mws` confirms a single 511.6 s exposure (`tile 40135`, `coadd_numexp = 1`, zero other DESI/EDR/SDSS/BOSS spectra in SPARCL) and adds the independent MWS SP/FERRE velocity `+497.25 +/- 6.14 km/s` (`[Fe/H] = -0.76`, `[alpha/Fe] = +0.37`, `log g = 4.46`), alongside RVSpecFit (`+503.49 +/- 4.20 km/s`, `[Fe/H] = -0.38 +/- 0.07`, `[alpha/Fe] = +0.26 +/- 0.07`, `log g = 4.18`). Direct Z-arm Ca II triplet widths (`FWHM = 191 +/- 36 km/s` for optically thin Ca II 8498 and `253 +/- 23 km/s` joint CaT+Paschen vs `63 km/s` DESI Z-arm LSF) independently verify genuine line broadening (`v sin i ~ 100-160 km/s`), consistent with a star above the Kraft break (`Teff ~ 6450-6670 K`) or prior binary spin-up; rapid rotation may also bias pipeline `[alpha/Fe]` and warrants high-resolution follow-up.
- **Gaia DR3/DR4 astrometry, NSS, and invalid RVS check:** Live ESA TAP queries confirm clean single-star DR4 astrometry over 740 along-scan observations and 52 visibility periods (`RUWE = 1.0073`, `astrometric_excess_noise = 0.000 mas`, `astrometric_gof_al = +0.298`, `phot_variable_score = 0.00098`, `NON_VARIABLE`), zero proper-motion anomaly between DR3 and DR4 (`d_pmra = -0.045 +/- 0.080`, `d_pmdec = +0.152 +/- 0.085 mas/yr`), zero entries in all Gaia DR3/DR4 NSS, black-hole orbit (`gaiadr4.bh_two_body_orbit`), and eclipsing-binary tables, and zero wide comoving companions within `10 arcmin` (386 sources checked within `2 mas/yr`). In `gaiadr4.all_source_rvs`, the flagged-invalid solution (`radial_velocity_single_is_valid = false`, `S/N = 0.155`, `outlier_prob = 0.96`, `rv_invalid_reason = 8388640`) happens to report `+588 +/- 58 km/s` across 2 transits, but is noise-dominated and unusable as an independent epoch.
- **New 2009-2014 differential Pan-STARRS1 photometry extends baseline to 15 years:** Raw PS1 DR2 shows `gMeanPSFMagStd = 0.598 mag` with up to 1.0 mag dips on MJDs 55984, 55999, 56397, and 56733. Differential checks against four nearby PS1 comparison stars on the exact same exposures prove every dip is unphotometric cloud extinction at `Dec +78.8 deg` (`airmass ~ 1.9`). After differential zeropoint correction, 57 PS1 epochs (2009-2014) are flat (`g/r/z` RMS `20.5-31.9 mmag`, zero eclipses), matching ZTF (`12 g`, `24 r` clean epochs, RMS `31-33 mmag`, Baluev FAP `0.04-0.22`) and Gaia DR4 across 2009-2023.
- **SED, distance, and compact-binary phase-space exclusion:** IRSA 2MASS, AllWISE, CatWISE2020 (`W1-W2 = -0.181 +/- 0.073`, `(J-W1)_0 = +0.235`), PS1, and Gaia DR4 (`(BP-RP)_0 = 0.602` at `E(B-V)_SF11 = 0.0549`) confirm a single F5 photosphere with no UV/IR excess. Gaia DR4 bias-corrected parallax (`0.0961 +/- 0.0414 mas`) rules out a compact subdwarf (`13.2 sigma`) and disfavors the DESI SP dwarf distance (`4.39 kpc`, `3.2 sigma`), favoring `d = 5.7-11.1 kpc` (`6.34 kpc` at DESI RVSpecFit `log g = 4.18`, `10.67 kpc` at Gaia GSP-Phot `log g = 3.75`). Mapping `(P, M2)` against Roche-lobe overflow, Gaia DR4 ellipsoidal flatness (`< 5.5 mmag`), and astrometric stability shows that circular dark-companion binaries up to `M2 = 20 Msun` are ruled out for `v_sys = 0 km/s` at `6.34 kpc` and for every bound fiducial orbit (`v_sys <= +188 km/s`) at `10.67 kpc`; WD and `1.4 Msun` NS binaries are excluded even for eccentric `e = 0.5` orbits at the escape boundary. Because `Teff ~ 6500 K` sits above the Kraft break (`v sin i` need not be tidally synchronized), a narrow loophole remains for an already high-energy bound halo star (`v_sys ~ +200 to +380 km/s`) in an asynchronous detached `P ~ 1.5-40 d` orbit with a `>= 5 Msun` BH (or eccentric `>= 2 Msun` compact companion), keeping a second-epoch RV the decisive test.
- **3D orbit and disk-ejection kick:** Independent Monte Carlo integration (`N = 2000`) in 3-component Milky Way potentials yields `v_GC = 711.4 [702.0, 723.9] km/s` (`100%` unbound in both `1.0e12` and `1.6e12 Msun` halos if `v_sys = +503.5 km/s`), pericenter `7.1-7.5 kpc` (excluding Sgr A*), and Galactic plane crossing `17.5 Myr` ago at `R = 7.59 kpc` (`37.7 Myr` at `16.56 kpc` for `d = 10.67 kpc`). Even with prograde motion (`v_phi = +431 to +331 km/s`), the required kick relative to the rotating disk is `v_ej = 551 km/s` (`d = 6.34 kpc`) to `696 km/s` (`d = 10.67 kpc`), exceeding typical core-collapse binary supernova kicks for a `1.25 Msun` star and pointing to a compact-binary/Type Ia channel, dynamical cluster ejection, or extragalactic origin (`l_in ~ 314 deg`, `b_in ~ -17 deg`).
