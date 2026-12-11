---
id: roman-wfi-lens-candidates-hendrik
name: "2 Roman WFI strong-lens candidates (1062, 1020)"
batch_count: 2
short_description: "A blue Einstein-ring candidate and a long red arc around two bright Roman galaxies"
subtitle: "Ring r≈1.2″ (1062_A) + arc r≈3.5″ (1020_A) · Roman WFI public L3 · no spectra"
claim: "Candidates: two uncatalogued strong gravitational lenses in public Roman WFI skycell coadds, a nearly complete blue ring of radius about 1.2″ around a bright red elliptical (1062_A) and a thin tangential arc at about 3.5″ around a massive elliptical with z=0.419 (1020_A); no spectra, no source redshifts."
claim_type: new discovery
status: candidate
kind: strong-lens-candidates
moving: false
discoverer: "Hendrik (@Ginandstocks)"
discovered_date: "2026-12-11"
images:
  cutout: findings/assets/roman-wfi-lens-candidates-hendrik/1062A_color.webp
  cutouts:
  - src: findings/assets/roman-wfi-lens-candidates-hendrik/1062A_color.webp
    label: "1062_A · colour F184/F129/F062 · 7.0″"
  - src: findings/assets/roman-wfi-lens-candidates-hendrik/1062A_resid.webp
    label: "1062_A · residual after elliptical lens-light model · 7.0″"
  - src: findings/assets/roman-wfi-lens-candidates-hendrik/1020A_color.webp
    label: "1020_A · colour F213/F129/F062 · 11.0″"
  - src: findings/assets/roman-wfi-lens-candidates-hendrik/1020A_resid.webp
    label: "1020_A · residual after elliptical lens-light model · 11.0″"
  cutout_label: "Roman WFI L3 skycell coadds (standard grid), mean of all visits per filter; North up within 1.7°, East left"
  fov_arcsec: 7.0
  scale_label: "1062_A frames 7.0″ across, 1020_A frames 11.0″ across"
coords:
  ra_deg: 58.92575
  dec_deg: -48.95660
identifiers:
  - "Roman-1062_A"
  - "Roman-1020_A"
summary_rows:
  - label: lead 1062_A
    value: "RA 58.92575 · Dec −48.95660"
    dim: "blue ring r≈1.2″ around F158=17.9 elliptical · in all 24 single coadds (6 filters × 4 visits, 2 epochs)"
  - label: 1020_A
    value: "RA 141.13832 · Dec +26.75652"
    dim: "arc r≈3.5″ SW of a z=0.419 elliptical · 6 of 7 filters × 2 visits, not seen in F062 (red arc)"
  - label: astrometry
    value: "≤0.02″ vs single-exposure L2 gwcs"
    dim: "skycells match Gaia DR3 to <0.01″; standard (non-mirrored) skycell grid only"
  - label: known check
    value: "no lens in lenscat, SIMBAD, NED (10″)"
    dim: "2026-12-11 · SLED not reachable (CAPTCHA) · canary COSMOS 0038+4133 found in all three"
  - label: recovery
    value: "known lens DESJ0352-4928 not flagged (0/1)"
    dim: "automatic search zone was 0.8–3.4″; fake arcs: 75/49/24/4 % recovered at 22/24/25/26 mag (field 1062)"
  - label: not done
    value: "no lens model, no spectra"
    dim: "source redshifts unknown; z=0.419 is the lens galaxy of 1020_A only"
reproduce:
  command: null
  files:
    - path: findings/code/roman-wfi-lens-candidates-hendrik/catalog.csv
      label: "Both candidates: positions, skycells, filters/visits with the feature, astrometric checks, catalogue matches"
  repo: null
  data_inputs: "Public NASA Roman WFI data from s3://stpubdata/roman/public/ (HTTPS https://stpubdata.s3.amazonaws.com/): L3 per-visit skycell coadds (*_coadd.asdf, data block only, standard skycell grid with rotation_matrix [[-1,0],[0,1]]) of programmes 1062 and 1020, and one L2 *_cal.asdf exposure per candidate for the gwcs cross-check."
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope, Wide Field Instrument (public early-mission data, programmes 1062 and 1020)"
  measured_by: "Hendrik (@Ginandstocks) with Claude (Anthropic) as AI research assistant"
  found_by: "Hendrik (@Ginandstocks) with Claude (Anthropic)"
data:
  survey: "NASA Roman Space Telescope WFI"
  release: "Public MAST/STScI S3 archive, Level-3 skycell coadds and Level-2 calibrated exposures, as of 2026-12-11"
  usage_rules: "Public NASA archive data; no proprietary period."
known_check:
  date: "2026-12-11"
  sources:
    - "lenscat (GitHub, 32,838 entries incl. SLACS, SL2S, Faure+08, DES), 10″ radius"
    - "SIMBAD TAP (Harvard mirror), 10″ radius"
    - "NED TAP, 10″ radius"
    - "SLED (sled.amnh.org): NOT checked, the server returned only a CAPTCHA page (HTTP 403) from our environment"
    - "Skydex findings and follow-ups at commit 328e337: scripts/check_finding.py --offline (CLEAR) and a coordinate scan for both positions"
    - "Canary: the same three queries return COSMOS 0038+4133 (lenscat, SIMBAD gLS/LeI, NED)"
  result: "No lens or lens candidate listed within 10″ of either position. NED lists only the lens galaxies (WISEA J035542.17-485723.6, no z; WISEA J092433.17+264523.2, z=0.419) and, for 1020_A, a neighbouring galaxy about 8″ W (SDSS J092432.63+264521.2) that is not the arc. Skydex (macrogrants/skydex at commit 328e337, 292 findings): no entry within 3′ of either position (checker internal dedup for the lead position plus a coordinate scan of all findings and follow-ups for both)."
reported_to: "not yet"
---

## Evidence
These are candidates found by eye after an automatic ranking. Neither has been confirmed by spectroscopy or by an independent team.

**How they were found.** Pipeline:
- Visit coadds were read from public Roman L3 skycells.
- Bright, red, extended galaxies were detected (about 1,800–4,900 per field).
- An elliptical median-isophote model of the galaxy light was subtracted.
- Tangential residual segments at 0.8–3.4″ were scored.
- The top 144–264 stamps per field were inspected by eye.

1062_A and 1020_A were the best two of 11 shortlisted systems in seven fields (about 5.2 deg² in total).

**Present in every visit, at the same sky position.**
- 1062_A: the ring and its two knots are visible in all 24 single coadds, 6 filters × 4 visits. Those visits span two epochs 12 days apart and roll angles 115–130°. The ring is clear even without model subtraction and has the highest contrast in F062.
- 1020_A: the arc is visible in F087, F106, F129, F158, F184 and F213 in both visits, whose pointings are about 50″ apart. In F062 it is not seen in either visit.

A filter ghost, persistence or a detector artefact would not follow the sky through these different pointings, rolls and filters.

**Coordinates and orientation.**
- The public L3 archive holds most coadds twice: the standard skycell grid and a second grid with a mirrored x axis and different cell names. Only the standard grid was used.
- Cross-correlation with Legacy Survey DR10 over 40″ peaks at zero offset for the normal orientation (0.86 and 0.78) and is lower for the mirrored one (0.63 and 0.51).
- Independent gwcs check: the lens centroid measured in one L2 calibrated exposure, converted with that exposure's own gwcs, is within 0.02″ of the listed coordinates.
- The skycells match Gaia DR3 to better than 0.01″.

**Recovery and completeness (honest limits).**
- The only lenscat lens on a selected galaxy in these fields, DESJ0352-4928 (a ring of r≈4.5″ around a group), is plainly visible in the Roman images. The automatic score did **not** flag it, because it lies outside the 0.8–3.4″ search zone: 0 of 1 recovered automatically.
- Fake arcs (r=1.0–2.5″) injected into real visit stamps and passed through the whole automatic stage reached the inspected list as follows in field 1062:
  - 75 % at 22 mag, 49 % at 24, 24 % at 25 and 4 % at 26 mag (AB, total arc light).
  - The null rate is 6 %.
- In field 1020 the rates were 76 / 63 / 32 / 5 %, with a null rate of 8 %.
- Losses during visual inspection are not quantified. No rotated-residual control run was made.

## Measured
| ID | RA, Dec (deg) | Lens | Feature | Seen in |
|---|---|---|---|---|
| **1062_A** | 58.92575, −48.95660 | F158 = 17.9 (Kron, AB), red, smooth elliptical; WISEA J035542.17-485723.6, no redshift | nearly complete ring r≈1.2″, bluer than the lens, two knotty arcs NE and S/SW | F062–F184, all 24 coadds |
| **1020_A** | 141.13832, +26.75652 | F158 = 17.6, z_spec = 0.419 (NED, WISEA J092433.17+264523.2) | thin arc r≈3.5″ SW, ~80° long, concentric with the lens, red (not seen in F062) | F087–F213, 12 of 14 coadds |

Positions are lens-galaxy centroids in ICRS from the L3 skycell WCS, checked against L2 gwcs to ≤0.02″.

## Inferred
- **1062_A:** most likely a galaxy-scale lens with an Einstein radius of about 1.2″. The two bright knots on opposite sides fit two images of a compact blue source. The main alternative is a star-forming ring in an S0 galaxy. The smooth, red, elliptical lens and the knot geometry argue against that, but do not rule it out.
- **1020_A:** at z_l = 0.419, an arc at 3.5″ would need a group-scale mass. The arc is red and has no secure counter-image, so a shell (tidal) feature of the elliptical remains a real alternative.

No lens models were fitted and no source redshifts are known.

## Confidence
These are judgment calls, not computed probabilities.
- **1062_A: high** that it is a lens.
- **1020_A: medium to medium-high.** It is lowered because the arc is absent in F062 and could be a shell.

The batch false-positive rate is not known.

## Left out
- Nine further entries from the same search with lower confidence (one-sided arcs without counter-images, possible disc/ring features), plus about 13 weak ones. They are not claimed here.
- 1062_C (a thin arc seen in only one visit) does not pass our two-visit rule.
- Group- and cluster-scale arcs beyond 3.4″ were not searched systematically in the first pass; a wider search is under way.
- Lenses with Einstein radii below about 0.8″ and lensed quasars were not searched.

## Open questions
- A spectrum of the ring knots of 1062_A and of the arc of 1020_A would settle both: the redshifts must be higher than that of the lens.
- A redshift for the 1062_A lens galaxy.
- Lens models: is 1062_A consistent with a single isothermal ellipsoid? Does 1020_A need a group halo?
- Deeper F062 data of 1020_A would show whether the arc is really absent in the bluest filter.

## Reproduce
- `catalog.csv` lists both candidates and every check value quoted on this page.
- The search and check scripts are in the authors' working repository: `lenses2/tools` for the search and `lens_check/tools` for the checks, including check1.py, l2check.py and pvisit.py. They read the public S3 archive directly, data blocks only, via HTTP range requests.

## Corrections
- 2026-12-11: first draft (not yet submitted).
