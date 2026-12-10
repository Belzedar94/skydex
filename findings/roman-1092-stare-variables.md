---
id: roman-1092-stare-variables
name: "10 Eclipsing Binary Candidates in a Roman 15.7-hour Stare"
batch_count: 10
short_description: "Ten faint stars that dim as unseen partners cross them, found in one 16-hour stare by the Roman Space Telescope"
subtitle: "3 also vary in 2015 DECam data · 5 repeat within the Roman night · 2 single eclipses · F184 18.7–22.9 AB · candidates"
claim: "Ten stars of F184 = 18.7–22.9 AB in one 15.7-hour Roman WFI stare (program 1092, 2026-11-12/13) vary like eclipsing or contact binaries and are not listed as variable in the catalogues that could be reached on 2026-12-10 (AAVSO VSX, SIMBAD, Gaia DR3 and DR4 variability flags and tables, GCVS, ASAS-SN, ASAS-3); all ten are candidates: three also vary in 2015 DECam data and, of the other seven, five repeat within the Roman night and two are single eclipses."
claim_type: new discovery
status: candidate
kind: variable-star-candidates
moving: false
discoverer: "Ashar Ahmed Fazal (@asharahmed1)"
discovered_date: "2026-12-10"
viewer: data-plot
images:
  cutouts:
    - src: findings/assets/roman-1092-stare-variables/lead_max.webp
      label: "Lead object at maximum light · Roman F184 · mean of 27 exposures within 0.06 of phase 0.25 or 0.75"
    - src: findings/assets/roman-1092-stare-variables/lead_min.webp
      label: "Lead object at minimum light · Roman F184 · mean of 30 exposures within 0.06 of phase 0 or 0.5 · same brightness scale"
  cutout_label: "Roman WFI F184 (WFI07), Gaia DR4 5222578389675365888 · detector frame, not rotated: N is 36° clockwise from up, E is 54° counter-clockwise from up"
  crosshair: [0.475, 0.500]   # measured centroid of the star in the frame (0.37 pixel left of centre); nothing is drawn into the pixels
  fov_arcsec: 1.65
  scale_label: "1.65″ across · 15 × 15 native pixels of 0.11″, enlarged without smoothing"
coords:
  ra_deg: 137.207664
  dec_deg: -70.153900
  epoch_mjd: 61356.71
identifiers:
  - "Gaia DR4 5222578389675365888"
  - "Gaia DR3 5222578389675365888"
  - "VHS J090849.86-700914.1"
  - "CWISE J090849.73-700914.7"
  - "NSC DR2 190750_8557"
  - "DELVE DR2 11188900148633"
  - "Gaia DR4 5222199607918999552"
  - "Gaia DR4 5222574889277314816"
  - "VHS J091511.29-703209.4"
  - "NSC DR2 190965_19532"
  - "VHS J091042.19-701720.4"
  - "NSC DR2 191175_252"
  - "Roman-1092 J091404.76-702956.7"
  - "VHS J091358.99-703606.7"
  - "NSC DR2 190965_19130"
summary_rows:
  - label: batch
    value: "10 eclipsing-binary candidates · F184 18.7–22.9 AB"
    dim: "from 68,631 stars searched on all 18 detectors of one fixed pointing near β Carinae"
  - label: evidence tiers
    value: "3 also vary in DECam 2015 · 5 repeat in the Roman night · 2 single eclipses"
    dim: "all 10 checked on the Roman images, pixel by pixel; tier per object in the table and catalog.csv"
  - label: shown
    value: "Gaia DR4 5222578389675365888 · EW · P = 0.2513 d"
    dim: "± 0.0012 d, taken as twice the 3.016 h wave · 8.59 ± 0.31% peak to peak · F184 20.05–20.14 · G 20.96"
  - label: controls
    value: "0 of 67,420 quiet stars pass the periodic cut when their times are shuffled"
    dim: "single-dip controls reach S/N 7.2, so the first cut of 6 was too low; the eclipses in this batch have S/N 13–74, except #33428 (7–8, kept for its three repeats)"
  - label: known binaries recovered blind
    value: "12 of 13 Gaia eclipsing binaries in the field"
    dim: "11 of them also pass every automatic veto; 1 was not flagged"
  - label: not listed in
    value: "AAVSO VSX · SIMBAD · Gaia DR3 + DR4 variables · GCVS · ASAS-SN · ASAS-3"
    dim: "checked 2026-12-10 UTC at 30″, with a known variable as canary on every query path · SIMBAD reached only on the second try · most of these catalogues do not reach stars this faint"
  - label: data
    value: "Roman WFI program 1092 · F184 · 104 × 307 s"
    dim: "2026-11-12 09:16 to 2026-11-13 00:59 UT · public commissioning data (MAST / AWS)"
viewer_data:
  export_pill: "10 eclipsing-binary candidates · one Roman WFI stare (program 1092)"
  plot:
    mode: phase
    x_label: "Orbital phase (P = 0.2513 d, deeper minimum at 0)"
    y_label: "Relative flux, Roman F184"
    y_ref: 1.0
    legend_pos: bottom-right
    series:
    - label: "Gaia DR4 5222578389675365888 · 104 exposures, PSF flux ± 1σ · 2.6 cycles on 2026-11-12/13"
      color: "#2563eb"
      style: points
      points:
      - [0.0017, 0.96329, 0.01013]
      - [0.0128, 0.96639, 0.00550]
      - [0.0165, 0.95323, 0.00768]
      - [0.0277, 0.96682, 0.00725]
      - [0.0313, 0.96739, 0.01355]
      - [0.0425, 0.97069, 0.00679]
      - [0.0462, 0.97175, 0.00617]
      - [0.0478, 0.98007, 0.00782]
      - [0.0574, 0.98625, 0.00769]
      - [0.0610, 0.97956, 0.00754]
      - [0.0722, 0.97319, 0.00685]
      - [0.0759, 0.98364, 0.00883]
      - [0.0871, 0.97953, 0.00653]
      - [0.0907, 0.97890, 0.00598]
      - [0.1019, 0.98985, 0.00787]
      - [0.1056, 0.98788, 0.00622]
      - [0.1168, 0.98623, 0.00714]
      - [0.1204, 0.99880, 0.00749]
      - [0.1316, 1.00208, 0.00804]
      - [0.1353, 1.00099, 0.00911]
      - [0.1465, 1.00291, 0.00643]
      - [0.1501, 1.00918, 0.00575]
      - [0.1613, 1.01996, 0.00716]
      - [0.1762, 1.01152, 0.00594]
      - [0.1812, 1.02573, 0.00856]
      - [0.1910, 1.03594, 0.00745]
      - [0.1961, 1.03360, 0.00836]
      - [0.2059, 1.04344, 0.00611]
      - [0.2109, 1.02705, 0.00573]
      - [0.2191, 1.02921, 0.00728]
      - [0.2207, 1.04651, 0.00620]
      - [0.2258, 1.03067, 0.00777]
      - [0.2356, 1.03677, 0.00585]
      - [0.2406, 1.02781, 0.00941]
      - [0.2504, 1.04339, 0.00670]
      - [0.2555, 1.04542, 0.00644]
      - [0.2652, 1.03231, 0.00561]
      - [0.2703, 1.05153, 0.00815]
      - [0.2801, 1.04357, 0.00726]
      - [0.2852, 1.04329, 0.00862]
      - [0.2950, 1.02541, 0.01009]
      - [0.3000, 1.02153, 0.00880]
      - [0.3149, 1.03096, 0.00900]
      - [0.3297, 1.02703, 0.00767]
      - [0.3446, 1.01329, 0.00685]
      - [0.3594, 1.00919, 0.00799]
      - [0.3743, 1.00209, 0.00946]
      - [0.3890, 1.00748, 0.00550]
      - [0.3891, 1.01826, 0.00726]
      - [0.4038, 0.99200, 0.00753]
      - [0.4040, 0.98802, 0.00816]
      - [0.4187, 0.97955, 0.00826]
      - [0.4188, 0.98321, 0.00730]
      - [0.4335, 0.96781, 0.00662]
      - [0.4337, 0.98615, 0.00600]
      - [0.4484, 0.98983, 0.00607]
      - [0.4485, 0.98062, 0.00835]
      - [0.4632, 0.97455, 0.00492]
      - [0.4634, 0.97312, 0.00562]
      - [0.4781, 0.97665, 0.00530]
      - [0.4782, 0.98312, 0.00824]
      - [0.4929, 0.97254, 0.00574]
      - [0.4931, 0.97070, 0.00647]
      - [0.5078, 0.97810, 0.00595]
      - [0.5079, 0.97123, 0.00768]
      - [0.5226, 0.98362, 0.00957]
      - [0.5228, 0.96799, 0.01209]
      - [0.5375, 0.97716, 0.00533]
      - [0.5376, 0.97574, 0.00856]
      - [0.5523, 0.97558, 0.00646]
      - [0.5525, 0.97112, 0.00706]
      - [0.5673, 0.98513, 0.00697]
      - [0.5822, 0.97029, 0.00662]
      - [0.5970, 0.99169, 0.00737]
      - [0.6119, 0.99859, 0.00572]
      - [0.6267, 1.00414, 0.00747]
      - [0.6416, 1.01425, 0.00798]
      - [0.6564, 1.02743, 0.00644]
      - [0.6713, 1.04146, 0.00658]
      - [0.6861, 1.03711, 0.00873]
      - [0.7010, 1.03769, 0.01474]
      - [0.7049, 1.05324, 0.00666]
      - [0.7158, 1.04290, 0.00763]
      - [0.7307, 1.05828, 0.00928]
      - [0.7390, 1.03760, 0.00819]
      - [0.7455, 1.02759, 0.00900]
      - [0.7604, 1.03965, 0.00763]
      - [0.7752, 1.04560, 0.01086]
      - [0.7901, 1.04138, 0.00686]
      - [0.8049, 1.03155, 0.00868]
      - [0.8198, 1.03643, 0.00991]
      - [0.8346, 1.03360, 0.00593]
      - [0.8495, 1.01237, 0.00734]
      - [0.8643, 1.00805, 0.00586]
      - [0.8792, 1.00382, 0.00828]
      - [0.8940, 0.99981, 0.00940]
      - [0.9089, 0.98674, 0.00858]
      - [0.9237, 0.97599, 0.00747]
      - [0.9386, 0.97163, 0.00673]
      - [0.9534, 0.96670, 0.00654]
      - [0.9683, 0.96713, 0.00614]
      - [0.9831, 0.95809, 0.00575]
      - [0.9868, 0.95824, 0.00743]
      - [0.9980, 0.96224, 0.00591]
reproduce:
  command: python3 findings/code/roman-1092-stare-variables/recompute_lead.py
  files:
    - path: findings/code/roman-1092-stare-variables/recompute_lead.py
      label: "Recomputes period, epoch, amplitude, split-half and aperture/PSF/pixel checks for the lead object (numpy only)"
    - path: findings/code/roman-1092-stare-variables/lead_lightcurve.csv
      label: "Lead object: 104 exposures, BJD, PSF flux, aperture flux, image-level flux, errors"
    - path: findings/code/roman-1092-stare-variables/catalog.csv
      label: "The 10 candidates: positions, types, periods, depths, evidence tier, pixel-test and control statistics"
    - path: findings/code/roman-1092-stare-variables/members_lightcurves.csv
      label: "Light curves of the other 9 candidates (PSF and aperture flux with errors)"
    - path: findings/code/roman-1092-stare-variables/known_check_log.csv
      label: "Known-object check of 2026-12-10: every query with status (reached or failed), radius and result, canaries included"
    - path: findings/code/roman-1092-stare-variables/README.md
      label: "Data access (public S3 path pattern, catalogue columns) and method"
  repo: null
  data_inputs: "Public NASA Roman WFI program 1092 on the AWS open-data bucket: https://stpubdata.s3.amazonaws.com/roman/public/1092/L4/r0109202001001001001_<exposure>_wfi<NN>_f184_cat.parquet (per-exposure source catalogues; columns x_psf, y_psf, psf_flux, aper04_flux, warning_flags, psf_flags, image_flags) and .../1092/L2/..._f184_cal.asdf (calibrated images, 15 × 15 px windows only). 104 exposures × 18 detectors."
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope, Wide Field Instrument (program 1092, 'CAR-218: Parallels to CGI Limited HOWFSC Test', commissioning); 2015 epochs from DECam via the NOIRLab Source Catalog DR2"
  measured_by: "Ashar Ahmed Fazal, with Claude (Anthropic) as AI research assistant"
  found_by: "Ashar Ahmed Fazal (@asharahmed1; X: x.com/asharahmedpy)"
data:
  survey: "NASA Roman Space Telescope WFI, program 1092 (F184; Level-4 per-exposure source catalogues and Level-2 calibrated images)"
  release: "Public commissioning data on MAST / AWS open data (roman/public/1092), read in December 2026"
  usage_rules: "Public NASA archive data; no proprietary period. Also used: NOIRLab Source Catalog DR2 (public), Gaia DR3 and DR4 (public), TESS full-frame images (public)."
known_check:
  date: "2026-12-10"
  sources:
    - "AAVSO VSX live API (vsx.aavso.org), 30″ cone per object: REACHED, 0 of 10 matched; canaries returned (#451 = Gaia DR3 5222511731781865856, ASASSN-V J091307.01-703148.3, LU Car)"
    - "Gaia DR4 (gea.esac.esa.int TAP), 30″ cone per object: phot_variable_flag, vari_summary, vari_classifier_result, vari_eclipsing_binary: REACHED, 0 of 10 matched (3 flagged NON_VARIABLE, 7 with no Gaia source); canaries returned"
    - "Gaia DR3 (same archive): phot_variable_flag, vari_summary, vari_eclipsing_binary: REACHED, 0 of 10 matched; canaries returned"
    - "SIMBAD TAP, 30″ cone per object: Strasbourg FAILED (HTTP 404 on both addresses); Harvard mirror FAILED at 22:50 UTC (time-out) and was REACHED at 23:00 UTC: no SIMBAD object within 30″ of any of the 10; canary LU Car returned"
    - "VizieR copies, 1° field cone matched locally at 30″: VSX (B/vsx), GCVS 5.1 (B/gcvs), ASAS-SN variables (II/366/catv2021), ASAS-3 (II/264): REACHED on the China-VO or Harvard mirror after earlier failures (Strasbourg HTTP 404; mirrors at first 'database not reachable'), 0 of 10 matched; a canary in the field returned for each"
    - "Catalina southern periodic variables (J/MNRAS/469/3688) and ATLAS-VAR (J/AJ/156/241): REACHED, canary returned elsewhere on the sky, but neither has an entry within 1° of this field (ATLAS stops at Dec −30°): no test of these objects"
    - "ASAS-SN variable-star database, direct (asas-sn.osu.edu): FAILED (empty reply to the canary); not tested by that route"
    - "Skydex: 182 findings and their follow-ups at repository commit 782cc90 (2026-12-10): no shared identifier; nearest entry with coordinates 6.5° away"
    - "Duplicates inside the batch: closest pair 130″ apart"
    - "Skydex checker scripts/check_finding.py at commit 782cc90, lead position only: no hard failure; SIMBAD, NED, Gaia BH/NSS/exoplanet tables, NASA Exoplanet Archive, ALeRCE/ZTF and OpenAlex clear; its VSX lookup through VizieR was UNAVAILABLE on the first run and clear on the last (that lookup cannot tell a VizieR error page from an empty result, so the VSX rows above are the ones to trust)"
  result: "None of the ten positions coincides with a known variable star in any source that was reached (30″ cones; queries of 2026-12-10, 22:48 to 23:07 UTC; every query, failures included, is in known_check_log.csv). Gaia DR4 variable-flagged sources that are different objects lie within 30″ of four of them: 3.9″ from #33428 (G 19.35, classed AGN) and 18–30″ from #28361, #37239, #33428 and #28635. Gaia DR4 flags #5314, #61536 and #61635 NON_VARIABLE and has no source for the other seven. Limits: these stars are fainter than the variable-star catalogues reach (seven are too faint for Gaia), so absence mostly shows that no survey has looked this deep here; Catalina and ATLAS do not cover the field; the ASAS-SN database itself could not be queried. A failed lookup is recorded as a failure, never as a non-match."
reported_to: "AAVSO VSX (2026-12-10): lead object Gaia DR4 5222578389675365888 submitted as type EW, P = 0.2513 d; awaiting moderator review, no AUID yet. Other nine objects: not yet."
---

All ten objects are **candidates**. Each was seen to vary on one night by one telescope in one filter; three have weaker support from a second telescope. Nothing here has a spectrum.

## Evidence

**The data.** One fixed pointing of the Roman Wide Field Instrument, 0.8° from β Carinae: 104 exposures of 307 s in F184 (1.84 µm) over 15.7 hours, with a nearly continuous block of 88 exposures in the last 8 hours. No dither: stars moved by at most 0.1 pixel. Light curves were built from the project's per-exposure source catalogues for 77,120 sources on all 18 detectors, in two fluxes (PSF fit and 0.4″ aperture), and 68,631 were searched.

**Controls, set on the data themselves.**
- *Periodic signals.* Cut: Lomb-Scargle power above 0.26 in both fluxes with matching periods. With the times shuffled, none of the 67,420 quiet stars (reduced chi-square below 2 in both fluxes) passes; the largest control value is 0.258. The six members that repeat within the night (#5314 and tier B) have powers of 0.30–0.93.
- *Single dips.* The first cut, box S/N above 6.0 in both fluxes, was set on three detectors (11,709 quiet stars), where the shuffled control peaked at 5.7. On all 18 detectors the controls go higher: shuffled maximum 6.33, sign-inverted maximum 7.15 (four above 6, one of which passes all vetoes). **The threshold therefore had to be raised after the larger control sample was in hand**: a single dip below about S/N 7.2 is at the false-alarm level. Five shallow dips between 6.0 and 7.2 were found against one to four expected from the controls; none of them is in this batch. The single-eclipse and two-eclipse members have S/N 25–74 in both fluxes and #42690 has 13; #33428 is the exception (see below).
- *Shared signals.* Three members (#5314, #41485, #37239) and two Gaia-flagged binaries in the field (#9267, #36030) have wave periods of 3.0–3.1 hours, so a common instrumental signal was tested for: the phase-aligned mean sinusoid of 12,386 good stars at 3.0 h is 0.002 ± 0.001% (at most 0.001 ± 0.001% at 6.05 h), against semi-amplitudes of 3–20% for the stars in question. For the lead object, 953 other stars on its detector carry 0.010 ± 0.003% of a signal in phase with it.

**Known binaries, found without being told where they are.** Of the 13 Gaia eclipsing binaries tracked in the field, the same search flagged 12, and 11 pass every automatic veto. Known periods check the period scale: for a Gaia DR4 contact binary in the field (#36332) Roman gives 0.24265 ± 0.00029 d against Gaia's 0.2427589 d, and for ASASSN-V J091307.01-703148.3 it gives 9.05 ± 0.05 h against the catalogued 9.064 h.

**Injected signals, and their limit.** Box-shaped dips were added to the calibrated light curves of 1,500 real stars per magnitude bin and searched with the criterion used for candidates. Recovered: 2% deep, 1 hour, 91–96% (F184 17.5–20.5); 1% deep, 2 hours, 49–52%; 2% deep, 2 hours, 99% at F184 20.5–21.5. These injections were made after source extraction and calibration and did not pass through the vetoes, so they **do not cover the whole pipeline** and overstate what can be found near the limit. They matter little for this batch, whose dips are 9–44% deep, but they should not be read as a completeness figure.

**Aperture and PSF fluxes agree.** For all ten, the amplitude or eclipse depth in the aperture flux is 0.97–1.04 of that in the PSF flux (column `aperture_over_psf`).

**Pixel-level tests on the calibrated images**, made after the candidates were chosen. For eight members, 15 × 15 pixel windows were read from 28–104 exposures and measured independently, with three comparison stars from the same image block: the signal has 0.95–1.11 of the catalogue amplitude, is unchanged when the brightest pixel is left out (0.93–1.13), agrees between two disjoint halves of the pixels (0.92–1.15 in every half), and is present in 13–20 of the 18–21 pixels tested. For the two single eclipses (#40734, #28635) one in-eclipse and one out-of-eclipse image were compared: depths 23.5% and 13.3% in the images against 23.6% and 13.3% in the catalogue, centroid steady to 0.03 pixel.

**Hot and warm pixels.** In the catalogue search, 16 raw candidates on the first three detectors and 5 on the other fifteen were rejected as single-pixel sources on hot or warm detector pixels. In the image test, no member has flux in a hot- or warm-flagged pixel inside its aperture (eight members), except #40734, which has one HOT-flagged pixel among 28 core pixels; its depth is 23.5% with all pixels and 22.8% without the brightest. #41485 carries the catalogue's WARM bit, but no flagged pixel lies in its aperture. No object examined at pixel level in this field (41 in all) turned out to be a detector artefact.

**Independent data (tier A).** The NOIRLab Source Catalog holds about 160 DECam i-band exposures of the western third of the field, taken in 2.3 hours on 2015-03-01. Each target was measured against up to 12 stars within 100″; 150 comparison stars treated the same way reach at most 0.014 mag of 3-hour semi-amplitude.
- *#5314 (lead):* 163 exposures; a sinusoid at the Roman period has semi-amplitude 0.057 ± 0.010 mag (5.7σ), peak to peak 0.11 mag against 0.09 mag in F184. The window covers 0.4 of an orbit, so DECam shows that the star varied by the right amount in 2015; it does **not** measure the period independently.
- *#61536:* starts 0.06 mag faint and recovers within 30 minutes (three bins at +60, +50, +33 mmag, errors 7): the end of an eclipse.
- *#61635:* the last two of 14 bins are 0.09 and 0.08 mag faint (errors 0.016): the start of one.

The lead object in detail (every number from `recompute_lead.py`): periodogram power 0.924; wave period 3.0158 ± 0.0140 h; amplitude 8.59 ± 0.31% peak to peak; scatter about the model 0.70% against a median error bar of 0.73%. The wave is present in every part of the night: its semi-amplitude is 3.57 ± 0.16% in the first half of the continuous block, 4.06 ± 0.15% in the second half and 3.49 ± 0.26% in the 16 scattered exposures before it (the two halves differ by 2.2σ; they sample minima of unequal depth). The aperture flux gives 0.2519 ± 0.0011 d and 8.31 ± 0.31%; photometry on the images gives 0.2517 ± 0.0017 d and 8.33 ± 0.47%.

**The weakest members.** #33428 (F184 21.75): its three eclipses have S/N 7–8 each, no better than the strongest control dip. It is kept because the three are equal within their errors (8.6 ± 0.6, 8.5 ± 0.8, 9.7 ± 0.9%), equally spaced, pass the periodic cut (power 0.39 and 0.43) and are present in the image photometry (1.11 ± 0.05 of the catalogue depth). #37239 (F184 21.5) varies by 7%; its periodic power is 0.82. #28635 and #40734 are single events.

## Measured

Positions are J2000: Gaia DR4 for the three Gaia sources (propagated from epoch 2017.5 where Gaia gives a proper motion; #61635 has none), the Roman catalogue (ICRS, epoch 2026.87) for the others. F184 is the AB magnitude of the mean flux. Periods and their errors come from one night. Depths are in flux. Times of minimum, magnitude ranges, detector, control statistics and pixel-test numbers are in `catalog.csv`.

| # | Designation | RA | Dec | F184 | Type | Period (d) | Amplitude or depth, duration | Seen | Evidence tier |
|---|---|---|---|---|---|---|---|---|---|
| 5314 | Gaia DR4 5222578389675365888 | 09 08 49.845 | -70 09 14.18 | 20.10 | EW | 0.2513 ± 0.0012 | 8.6 ± 0.3% peak to peak | 2.6 cycles | A · also varies in DECam 2015 |
| 61536 | Gaia DR4 5222199607918999552 | 09 08 04.634 | -70 20 16.29 | 18.68 | EA | single event | 11.3 ± 0.5% deep, 1.47 h | 1 eclipse | A · also varies in DECam 2015 |
| 61635 | Gaia DR4 5222574889277314816 | 09 08 28.438 | -70 18 16.38 | 18.80 | EA | single event | 23.9 ± 1.0% deep, 1.18 h | 1 eclipse + low first exposure | A · also varies in DECam 2015 |
| 41485 | VHS J091511.29-703209.4 | 09 15 11.279 | -70 32 09.25 | 20.89 | EW | 0.2566 ± 0.0005 | 41.4 ± 0.6% peak to peak | 2.5 cycles | B · Roman only, repeats |
| 28361 | NSC DR2 190965_19532 | 09 15 36.743 | -70 32 37.99 | 20.48 | EA | 0.7437 ± 0.0006 (or 0.3719) | 43.9 ± 0.7% deep, 1.33 h; second eclipse 40.3% | 2 eclipses | B · Roman only, repeats |
| 37239 | VHS J091042.19-701720.4 | 09 10 42.140 | -70 17 20.31 | 21.50 | EW | 0.2546 ± 0.0018 | 7.0 ± 0.3% peak to peak | 2.6 cycles | B · Roman only, repeats |
| 33428 | NSC DR2 191175_252 | 09 09 40.113 | -70 38 49.12 | 21.75 | EA | 0.3215 ± 0.0009 (or 0.1608) | 8.5 ± 0.8% deep, 0.77 h | 3 eclipses | B · Roman only, repeats |
| 42690 | Roman-1092 J091404.76-702956.7 | 09 14 04.761 | -70 29 56.77 | 22.88 | EA | 0.3682 ± 0.0015 | 22.9 ± 1.2% deep, 0.82 h; second eclipse 16.7% | 3 eclipses | B · Roman only, repeats |
| 40734 | VHS J091358.99-703606.7 | 09 13 58.970 | -70 36 06.60 | 19.41 | EA | single event | 22.7 ± 0.4% deep, 1.67 h | 1 eclipse | C · Roman only, one eclipse |
| 28635 | NSC DR2 190965_19130 | 09 16 45.125 | -70 32 15.49 | 21.17 | EA | single event | 12.4 ± 0.4% deep, 1.51 h | 1 eclipse | C · Roman only, one eclipse |

Tier A: variability also present in DECam data of 2015 (above); #5314 also repeats within the Roman night, while #61536 and #61635 show one eclipse in each data set and have no period. Tier B: two or more cycles or eclipses within the Roman night, checked on Roman pixels only. Tier C: one eclipse, checked on Roman pixels only.

Lead object: epoch of the deeper minimum BJD(TDB) 2461357.4641 ± 0.0018; the two minima are 8.2% and 7.4% below maximum light.

Gaia DR4 lists #5314, #61536 and #61635 with the flag NON_VARIABLE; the other seven have no Gaia source. Gaia DR4 has a variable-flagged source 3.9″ from #33428 (G 19.35, classed AGN); it is a different object, 36 Roman pixels away.

## Inferred

- **Types** (EW = contact binary, EA = detached eclipsing binary) are read from the shape of a one-night, one-band light curve. No spectra exist, and seven of the ten have no colour.
- **Contact-binary periods are taken as twice the wave period.** The assumption is the standard one for a double-wave light curve. The data support unequal minima for #5314 (F = 7.9 for 4 and 95 degrees of freedom) and #37239 (9.0), and only weakly for #41485 (4.4). If any of the three is instead a pulsating or spotted star, its period is half the value given.
- **#28361:** 0.7437 d assumes the two eclipses (43.9 ± 0.7% and 40.3 ± 1.0%) are a primary and a secondary; if they are the same eclipse the period is 0.3719 d.
- **#33428:** 0.3215 d assumes equal eclipses of two similar stars alternate; if one eclipse repeats the period is 0.1608 d.
- **#42690:** the period is the spacing of the two deep eclipses, with the shallow one between them at phase 0.51.
- **Single events** (#61536, #61635, #40734, #28635) are assumed to be stellar eclipses because they are 11–24% deep. For #28635, whose host has no colour or distance, the radius ratio of 0.35 leaves the size of the companion open.
- **Times** are barycentric for an observer at the centre of the Earth; Roman is up to 5 light-seconds from it. Exposure mid-times are assumed to be UTC.

## Confidence

Judgment, not a computed probability.
- That each of the ten stars really varied on the sky during the Roman night: high. The basis is the control counts and the image-level tests above. No formal false-positive rate was fitted; the controls put no quiet-star event at the level of nine of the ten, so the number of noise-made members expected is well below one, with #33428 the one that leans on its repetition.
- That the variation belongs to the catalogued star and not to an unresolved neighbour within about 0.1″: likely but not shown. Centroids are steady, but nothing tests for a blend inside the Roman pixel.
- That the types and periods are right: moderate. Periods carry formal errors of 0.1–0.7% from at most 2.6 cycles, and two have a factor-of-two ambiguity.
- For the tier A objects, the DECam data make a detector cause in Roman very unlikely; for #5314 they are a 5.7σ detection over 0.4 of a cycle and nothing more.

## Left out

- **Already flagged variable by Gaia DR4, so not new and not counted** (types and periods below are new measurements, offered as refinements): #9485 = Gaia DR4 5222508570685874304, EA, P = 3.950659 ± 0.000003 d (TESS full-frame images of 2019–2025 plus the Roman eclipse); #65291 = Gaia DR4 5222186246277241728, EA, P = 1.1017392 ± 0.0000012 d (TESS plus Roman); #36030 = Gaia DR4 5222563924224730880, EW, 0.2576 ± 0.0006 d (DECam 2015 gives the same wave period); #53257 = Gaia DR4 5222493624199372544, EA, 0.3617 ± 0.0014 d; #49143 = Gaia DR4 5222487645604798080, EW, 0.3474 ± 0.0017 d.
- **Known variable with a wrong catalogue period:** #451 = Gaia DR3 5222511731781865856 is in VSX with 0.240486 d. Gaia DR4 gives 0.553002 d; the Roman eclipses fit that value and exclude the old one. Not ours to claim.
- **Already in Gaia DR4 with type and period:** #36332, #45007.
- **Real or probably real, but not ready (24 objects):** for example a single 7.4 ± 0.9% dip of 39 minutes on an M dwarf (#36088), an ingress cut off by the end of the night (#635), a flare (#1841), periodic sources with an open classification, and single eclipses of faint stars without a pixel check. They need a second event, a second night or a classification.
- **Dropped (13 objects):** marginal detections, events whose missing light is off the tracked star's centre, and objects within 3 pixels of a detector edge.
- **Not obtained:** Gaia DR4 epoch photometry (the data server failed on every attempt); a direct query of the ASAS-SN variable-star database (empty reply to the canary; its VizieR copy was reached instead); anything from the Strasbourg SIMBAD and VizieR servers (HTTP 404 throughout; the Harvard and China-VO mirrors answered, SIMBAD only on the second attempt).

## Open questions

- A second night in any band would fix the factor-of-two period ambiguities and turn the single eclipses into periods.
- Colours or spectra for the seven stars without a Gaia source: are the contact-binary candidates really binaries, or short-period pulsators?
- The known-object check should be repeated on the day of posting; a match would remove an object from this list. Catalina and ATLAS do not cover the field, and no catalogue that was reached goes as faint as most of these stars.
- Does the field fall in any deep time-domain survey that could give long-baseline periods?
- **Reporting.** Nothing has been sent to the AAVSO Variable Star Index (VSX). According to AAVSO forum posts read on 2026-12-11, VSX will soon stop accepting submissions ahead of a new database in 2027 (moderators' notice of 2026-12-02) and its review queue stood at about 70 days in late November 2026. Roman F184 is also not one of the passbands VSX lists.

## Reproduce

`python3 findings/code/roman-1092-stare-variables/recompute_lead.py` (Python 3 with numpy) reads `lead_lightcurve.csv` and prints every lead-object number quoted here: period, epoch, amplitude, depths, the split-half check and the aperture / PSF / image-level comparison. `--points` prints the folded points plotted above. `catalog.csv` holds the batch; `members_lightcurves.csv` the other nine light curves; `known_check_log.csv` every lookup made on 2026-12-10 with its status. `README.md` gives the public data paths, the catalogue columns used and the method. The search code that produced the light curves from the public catalogues is not in this repository; the README describes each step.

## Corrections
- 2026-12-10: `reported_to` updated after the lead object was submitted to the AAVSO VSX (awaiting moderator review). Added the discoverer's X handle (x.com/asharahmedpy) to the credit line. No measurement changed.
