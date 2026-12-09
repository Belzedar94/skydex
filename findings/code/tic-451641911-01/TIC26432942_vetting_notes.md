# TIC 26432942 — manual vetting notes (2026-10-09)

Star: 2MASS J03463676+3110459 = Gaia DR3 216387191178769152; M dwarf, Teff 3514 K,
R* 0.45 Rsun, M* 0.45 Msun, d = 34.3 pc (112 ly), Tmag 10.95, V 13.09.

Signal: P = 10.38750 ± 0.00006 d, T0 = 1796.770 ± 0.006 BTJD, depth ≈ 740 ppm,
T14 ≈ 1.8 h, Rp/R* = 0.0265 (+0.0021/−0.0018) → Rp ≈ 1.30 ± 0.10 R⊕ (undiluted).
MCMC reference epoch near data centre: T0 = 2617.382 ± 0.003 BTJD; next transits 2026-10-17 19:34 UTC
(±15 min), 2026-10-28 04:52, 2026-11-07 14:10 (see TIC26432942_s1_fit.json "predictions").

Checks:
- Not in TOI / CTOI / confirmed lists; not among 312,011 SPOC TCEs (123 TCE files, s1–s107).
- Only one 2-min sector (S18, 2019) → never part of a SPOC multi-sector search.
- 14 transits with data in 2019, 2021 (S42–44), 2022 (S58), 2023 (S71), 2024 (S86).
- Odd/even 0.1σ, secondary 0.3σ, individual transit depths consistent (χ²/dof 0.61),
  17% of signal from segment edges, depth consistent across years.
- RETRACTED: the first "held-out-year" test (ph/deep.py, first version) leaked the full-data
  ephemeris into the training search and also "passes" pure noise — its p-values carry no weight.
  Replaced by a blind version (holdout_blind; results in TIC26432942_s1.json):
  hide 2019 → blind search of the rest finds 10.3876 d (SDE 14.1); 2019 dip at prediction 688 ± 215 ppm, p = 0.015
  hide 2021 → rest alone does not single out the signal (top 4.999 d) — inconclusive
  hide 2022 → rest finds 10.3875 d (SDE 10.7); 2022 dip 702 ± 155 ppm, p = 0.0005
  hide 2023 → rest finds 10.3877 d (SDE 16.2); 2023 dip 95 ± 306 ppm (9 pts), p = 0.39 (not seen; within 2σ)
  hide 2024 → rest finds 10.3876 d (SDE 14.1); 2024 dip 640 ± 382 ppm, p = 0.035
  Fisher-combined p of the four testable splits ≈ 1e-4. No single year finds the signal blindly.
- Independent audit (fresh agent, own code), blind version: discover in 2021 only → top peak
  10.386 d (narrowly); 2019 + 2022–24 at that prediction: S/N 5.5, random-phase null max 4.75 in
  3000 trials (p < 3e-4; p ≈ 4e-3 with the 2.0 h box). 2022–24 alone do not detect it blindly.
- Independent *reductions of the same pixels* (not independent data): TESS-SPOC 735 ± 80 ppm,
  MIT QLP 631 ± 90 ppm, SPOC 2-min S18 674 ± 181 ppm; raw SAP flux 660–760 ppm (auditor).
- No centroid shift (all sectors < 2σ; a 62″ G=13.6 neighbour would shift ≳0.03″).
- Transit-shape stellar density 10.4 (+6.7/−7.4) g/cm³ vs catalogue 6.92 ± 0.70 g/cm³: consistent
  (catalogue value at the 32nd percentile; P(host density < 1.5 g/cm³) = 0.07).
- Robo-AO (Lamman et al. 2020) contrast: Δmag 2.6 @ 0.25″, 3.9 @ 0.5″, ~5.4 @ 1.5″; no companion listed on ExoFOP.
- Survey false-alarm calibration: of 654 inverted (noise-only) searches, none produced a signal with
  SDE ≥ 12 that passes every check (strongest: 11.7); this candidate has SDE 15.5.
- Inverted-light-curve search of this star (inverted before cleaning): strongest false peak SDE 10.2
  (real signal SDE 15.5). Auditor: 40 scrambled-noise searches of this star never reach S/N 9.47 (max 8.7).
- Auditor stress tests: 14 detrending variants 530–816 ppm; leave-one-sector-out S/N 7.9–9.5;
  leave-one-transit-out 8.3–9.3; no momentum dump in any transit window; background excess has the
  wrong sign; dropping 4 transits on scattered-light gradients still leaves 679 ± 88 ppm (S/N 7.7).
- Auditor verdict: "probably real and astrophysical, not secure" (~80%, plausible 55–95%);
  planet-on-this-star less certain (RUWE).

Caveats:
- Gaia DR3 RUWE = 1.65, astrometric excess noise 0.16 mas (40σ): possible unresolved companion.
  If real, the planet radius is larger (dilution) and a hierarchical-triple eclipsing binary
  becomes a viable false-positive scenario.
- Faint background eclipsing binaries (ΔT ≈ 6–8 mag) within ~20–80″ cannot be excluded by TESS alone.
- S/N ≈ 9 — a modest detection; across a survey of ~650 stars, a noise peak this strong is not
  impossible (auditor extrapolation: 0.3–1% per star at S/N ≥ 9.5 before vetting).
- Sector 70 cutout: star fell just off the CCD science area (no data).

## Additional tests (2026-10-10)
- Pixel-level source test: light loss centred on the target; nearest neighbour (G 19.0, 20″) disfavoured by Δχ² = 54,
  others by ≥ 80. (S70 cutout is off the science pixels and carries no information.)
- QLP aperture test: 562 ± 70 / 573 ± 82 / 596 ± 98 ppm (small/nominal/large) — flat.
- Flat-bottomed (V disfavoured, Δχ² 11); no rotation signal at the transit period; on the empirical main sequence
  (+0.00 mag → no bright unresolved twin despite RUWE 1.65); no Gaia eclipsing binaries within 2′; no second planet.
- Light-travel corrected (geocentric UTC) predictions: 2026-10-17 19:28, 10-28 04:45, 11-07 14:03 (±15–16 min).

## TRICERATOPS statistical validation (2026-10-10; v1.1.0, sandboxed env, Robo-AO contrast curve used)
FPP = 0.0127 ± 0.0003, NFPP = 0.0067 (3 runs). TP 96.5%, PTP 2.1%, NTP (TIC 26432941) 0.6%, STP 0.6%.
FPP < 0.015 but NFPP > 0.001 → "likely planet" (Giacalone et al. 2021 criteria), not formally validated.
NFPP is driven by a neighbour that the pixel-level test disfavours (TRICERATOPS uses no pixel-level information).

## LEO-Vetter 1.2.0 (official PyPI wheel, sandboxed env; Claude's own light curves) — 2026-10-10
Passes all 17 flux-level checks (13 false-alarm + 4 false-positive) under four detrending choices on identical data
(biweight 0.5 / 0.75 / 1.0 d, and 0.75 d with transits masked). Control: the same setup flags three signals we had
rejected (sector-start ramps, blended binary, year-dependent depth) but passes TIC 117008676, whose problems are only
visible at the pixel/astrometry level — LEO's flux tests complement, not replace, the pixel and Gaia tests.
Codex's independent LEO run (on its own reductions) reported processing-dependent warnings; it is re-running with
matched observations.
