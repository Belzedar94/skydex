---
id: hermes-fashi-j050141
name: Hermes (FASHI J050141.87+500741.8)
batch_count: null
short_description: "Edge-on spiral galaxy hiding behind a foreground star, likely host of a 2017 transient"
subtitle: "1.5′ edge-on spiral behind a G = 12.6 star · FASHI H I at cz 5,924 km/s · AT 2017fuj on its disk"
claim: "J050141.87+500741.8 (\"Hermes\") is a candidate 1.5′ edge-on spiral galaxy at the FASHI DR2 H I source of the same name (cz = 5,924 km/s), seen behind a G = 12.6 foreground star, with no galaxy-type catalog entry found in the sources checked on 2026-11-04/05; the unclassified, \"apparently hostless\" transient AT 2017fuj (Gaia17bwp) lies on its disk."
claim_type: new discovery
status: candidate
kind: galaxy
moving: false
discoverer: "Paul Barbaste (@Paulhb7)"
discovered_date: "2026-10-27"
viewer: figure
images:
  cutout: findings/assets/hermes-fashi-j050141/cutout.webp
  cutout_label: "UKIDSS GPS / WFCAM J (blue), H (green), K (red) · 3′, centred near the H I position (N up, E left)"
  fov_arcsec: 180
  survey: auto
  blink_surveys: ["ps1", "dss2", "unwise"]
  scale_label: "3′ across (~73 kpc at 84 Mpc)"
  figure: findings/assets/hermes-fashi-j050141/across_the_spectrum.webp
  figure_caption: "The same 2.4′ patch at four wavelengths: GALEX ultraviolet (dust hides the galaxy; only the foreground star shows), Pan-STARRS1 visible, UKIDSS GPS near-infrared, LOFAR LoTSS-DR3 144 MHz radio. Credit: GALEX (NASA), Pan-STARRS1 (STScI / MAST), UKIDSS GPS (UKIRT / WFCAM), LOFAR LoTSS-DR3. Composition: H Company."
coords:
  ra_deg: 75.434003
  dec_deg: 50.129957
  epoch_mjd: null
identifiers:
- "FASHI J050141.87+500741.8"
- "AT 2017fuj"
- "Gaia17bwp"
summary_rows:
- label: H I (FASHI DR2)
  value: "cz 5,923.8 km/s · W50 382 km/s"
  dim: "S/N 45 · 22.8″ from the galaxy"
- label: size
  value: "≈ 1.5′ (visual), edge-on, N–S disk"
  dim: "≈ 37 kpc at 84 Mpc, if associated"
- label: foreground star
  value: "Gaia DR3 256579422121181312, G = 12.58"
  dim: "362 pc · 4.6″ south of the centre"
- label: transient on disk
  value: "AT 2017fuj / Gaia17bwp, G = 17.47 on 2017-07-27"
  dim: "13.1″ north of the centre · never classified"
- label: known check
  value: "no galaxy entry: NED, SIMBAD, HyperLEDA, VizieR per table"
  dim: "2026-11-04/05 · ADS full text 2026-11-07"
viewer_data: {}
reproduce:
  command: "python3 findings/code/hermes-fashi-j050141/c05_numbers.py"
  files:
  - path: findings/code/hermes-fashi-j050141/VERIFICATION.md
    label: "Record of every check (catalog queries, controls, numbers) and the file each rests on"
  - path: findings/code/hermes-fashi-j050141/c05_numbers.py
    label: "Derived numbers: physical size, star distance, AT 2017fuj absolute magnitude, radio spectral index and SFR"
  - path: findings/code/hermes-fashi-j050141/c05_numbers.txt
    label: "Output of c05_numbers.py"
  - path: findings/code/hermes-fashi-j050141/Gaia17bwp_lightcurve.csv
    label: "Gaia Science Alerts light curve of Gaia17bwp / AT 2017fuj"
  repo: null
  data_inputs: "Full deposit (FITS cutouts in PS1, DSS2, 2MASS, UKIDSS, WISE, unWISE for the field and a control star; raw answers of every catalog and transient query; query and figure scripts): Zenodo doi:10.5281/zenodo.24031982."
credit:
  observed_by: "FAST / FASHI DR2 team (H I); Pan-STARRS1, DSS2, 2MASS, UKIDSS GPS, WISE/unWISE, NVSS and LoTSS-DR3 (images and radio); Gaia Science Alerts (AT 2017fuj)"
  measured_by: "Paul Barbaste (H Company)"
  found_by: "Paul Barbaste (H Company), by eye"
data:
  survey: "FASHI DR2; Pan-STARRS1; DSS2; 2MASS; UKIDSS GPS; WISE/unWISE; NVSS; LoTSS-DR3; Gaia DR3; Gaia Science Alerts"
  release: "FASHI DR2; PS1 DR2; UKIDSS GPS; LoTSS-DR3; Gaia DR3"
  usage_rules: "Public archive data. The H I detection is the FASHI team's; this entry adds the optical/infrared identification only."
known_check:
  date: "2026-11-05"
  sources:
  - "NED (2′ around the galaxy; 3′ and 5′ around the H I centroid), 2026-11-04"
  - "SIMBAD (CfA mirror; 2′, 3′ and 4′ cones), 2026-11-04"
  - "HyperLEDA (1′ cones and a ±30′ SQL box), 2026-11-04"
  - "VizieR, per table on the CfA mirror with a 60′ control cone for every empty answer (NEWS, REGALADE, GLADE+, 2MASX, 2MZoA, PGC, HECATE, Gaia DR3 galcand, 2MRS, UGC, ALFAZOA, nebula catalogs and others), 2026-11-05"
  - "VizieR all-catalogue cones at CDS, 2026-10-26/27 (194 tables hit)"
  - "Gaia DR3 (ESA TAP), TNS, NASA ADS full text (\"J050141\", \"Gaia17bwp\", \"AT 2017fuj\"), 2026-11-07"
  result: "No galaxy-type entry, redshift or name within 1′ of the centre. The only TNS/ADS record is the 2017 Gaia Alerts discovery report, which calls AT 2017fuj apparently hostless. Not redone: an all-catalogue VizieR search at CDS (unreachable), so tables published after 2026-10-27 are unchecked; WISE-PS1-STRM taken from the October CDS query (14 rows within 54″, all class STAR)."
reported_to: "not yet (RNAAS research note submitted, pending; data public on Zenodo doi:10.5281/zenodo.24031982)"
---

## Evidence
This is a candidate. No independent team has confirmed it and there is no optical spectrum.

**Seen in independent surveys.** The disk appears in Pan-STARRS1 g, i, z and y, DSS2 blue, red and IR (Schmidt photographic plates, free of diffraction spikes), 2MASS Ks, UKIDSS GPS K and WISE/unWISE W1. In GALEX ultraviolet it is not seen: the dust in front hides it.

**Not an artefact of the bright star.** Two stars of matched brightness and colour, HAT-P-61 (G = 12.93, 1.8′ away) and Gaia DR3 256591727203174144 (G = 12.81), processed identically, show no north–south structure. The disk remains after subtracting HAT-P-61 scaled ×1.64 in PS1 i, g and z.

**Consistent with the H I source.** The galaxy lies 22.8″ from the FASHI DR2 centroid (beam 2.9′). The H I line width, W50 = 382 km/s, fits a large edge-on spiral (W50/2 ≈ 190 km/s). Within 5′ of the H I centroid, the only other galaxy with a redshift in NED is WISEA J050126.80+500649.0 at z = 0.067 (about 20,200 km/s), which cannot be the source.

**Radio.** An NVSS source (4.0 ± 0.4 mJy) lies 5.4″ from the centre, and a LoTSS-DR3 source (14.26 ± 0.81 mJy, extended, 18″ × 4.5″) 6.7″ from it.

**The transient.** AT 2017fuj (Gaia17bwp) lies on the disk, 13.1″ north of the centre. Gaia did not detect it from 2015 to 2017-03-20 (G > 21.5), measured G = 17.47 on 2017-07-27 and 19.69 on 2017-09-18, and did not detect it afterwards. It was reported as an "apparently hostless blue Galactic plane transient" and never classified. Gaia DR3 and PS1 DR2 show no persistent source at its position.

## Measured
- Galaxy centre: 05:01:44.2 +50:07:47.8 (75.434003, +50.129957), visual estimate ±5″. Size ≈ 1.5′ (90″), visual, north–south disk.
- FASHI DR2 (FASHI team values): centroid J050141.87+500741.8 (75.42447, +50.12829), cz = 5,923.79 ± 0.46 km/s, W50 = 382.18 ± 0.92 km/s, S/N = 45.44. Galactic l = 157.764°, b = +5.002°.
- Foreground star: Gaia DR3 256579422121181312, G = 12.582, BP−RP = 0.98, parallax 2.762 ± 0.011 mas, 4.56″ from the centre at PA 179°.
- AT 2017fuj (TNS): 05:01:43.800 +50:08:00.46; Gaia light curve in `Gaia17bwp_lightcurve.csv`.
- Radio: NVSS 050144+500751, 4.0 ± 0.4 mJy at 1.4 GHz; LoTSS-DR3 ILTJ050144.74+500751.6, 14.26 ± 0.81 mJy at 144 MHz.
- Foreground reddening: E(B−V) = 0.62 (Schlafly & Finkbeiner 2011), 0.73 (SFD).

## Inferred
All of these assume that the galaxy is the H I source.
- Distance: 84.0 ± 6.3 Mpc (FASHI DR2), about 270 million light-years.
- Size: 1.5′ ≈ 37 kpc across. H I mass: log M_HI = 10.16 ± 0.07 (FASHI DR2).
- AT 2017fuj: with A_G ≈ 1.7, M_G ≈ −18.9 ± 0.2 at discovery, close to a normal type Ia supernova near maximum light. A Galactic nova seen well after maximum cannot be excluded with three epochs.
- Radio: spectral index ≈ −0.56 between 144 MHz and 1.4 GHz; star formation ≈ 2 M☉/yr from the 1.4 GHz flux (Murphy et al. 2011).
- Foreground star: about 362 pc away, inside our Galaxy.

## Confidence
Judgment call, not a computed probability. That a galaxy is there is well supported by images from five surveys (PS1, DSS2, 2MASS, UKIDSS, WISE) and the star-subtraction control. That it is the H I source rests on position and line width. That it hosted AT 2017fuj rests on position and brightness.

## Left out
- An all-catalogue VizieR search at CDS could not be redone on 2026-11-04/05 (CDS unreachable). The October 2026-10-26/27 CDS search covers 194 tables; tables published since then are unchecked.
- WISE-PS1-STRM and PS1-PSC were not served on those dates; the October WISE-PS1-STRM result is used and PS1-PSC is not counted.
- An earlier per-table VizieR run that returned silent empty answers under mirror overload was discarded (kept as superseded in the Zenodo deposit).

## Open questions
- An optical spectrum of the disk would give its redshift and confirm the H I association.
- H I interferometry would show whether the hydrogen follows the edge-on disk.
- AT 2017fuj was never classified; its host redshift, once measured, would test the supernova interpretation.

## Reproduce
The full deposit is on Zenodo: doi:10.5281/zenodo.24031982 (FITS cutouts of the field and of the control star, raw answers of every catalog and transient query, query and figure scripts, and `VERIFICATION.md`). `c05_numbers.py` reproduces the derived numbers above. Write-up: https://hcompany.ai/blog/a-thousand-pairs-of-eyes

## Corrections
