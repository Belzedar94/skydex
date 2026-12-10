---
id: hd-102579-b-eclipses
name: The 36.397-day eclipses of HD 102579 arise on visual component B
short_description: The eclipses in this known quadruple come from the fainter resolved component
claim: Both families of TESS eclipses in the aperture of HD 102579 localize to the fainter visual component B. Their period
  and eccentric timing match the independently resolved 36-day CHIRON binary in B.
claim_type: source attribution
status: candidate
kind: hierarchical-multiple-star
moving: false
discoverer: Anonymous
discovered_date: '2026-12-10'
viewer: data-plot
coords:
  ra_deg: 177.00259370393374
  dec_deg: -66.11219304781221
  epoch_mjd: 57936.375
identifiers:
- HD 102579
- HIP 57572
- WDS 11480−6607
- GLI 168
- TIC 410654298
- TIC 410654317
- Gaia DR4 5236430419447179776
- Gaia DR4 5236430419447180544
summary_rows:
- label: Eclipse recurrence
  value: 36.397 d
- label: A–B separation
  value: 8.206 arcsec
reproduce:
  files:
  - path: findings/code/hd-102579-b-eclipses/hd102579-physics.json
    label: Hd102579 physics
  - path: findings/code/hd-102579-b-eclipses/tess-localization.json
    label: Tess localization
  - path: findings/code/hd-102579-b-eclipses/tess-timing.json
    label: Tess timing
  data_inputs: Retrieve eight listed TESS full-frame cutouts for TIC 410654298 and the resolved CHIRON velocities from Tokovinin
    2019. Construct eclipse difference positions against local baselines, inject an eclipse separately at Gaia A and B, and
    fit eclipse timing and the 28 published B spectral velocities.
credit:
  observed_by: TESS, SMARTS
  measured_by: AI-assisted archival analysis
  found_by: Anonymous
data:
  survey: TESS, SMARTS
  release: See the named releases and products in the evidence
  usage_rules: Includes derived measurements and citations to the original public archive data.
known_check:
  date: '2026-12-10'
  sources:
  - Tokovinin 2019 resolved CHIRON orbit
  - Hartman et al. 2022 Table 1 and blended light-curve caveat
  - Czavalinga et al. 2023 Section 4.1 and Tables 2 and A.2
  - SIMBAD bibliography
  - WDS and Multiple Star Catalog
  - SBX and SkyDex exact aliases
  - SBX 4010 positional match to the B spectroscopic orbit
  result: The visual hierarchy, resolved B orbit and blended eclipses were reported earlier. The reviewed records did not
    resolve both eclipse families to B with event difference pixels.
reported_to: not yet
viewer_data:
  plot:
    mode: timeseries
    title: Where the light disappears during eclipse
    x_label: BJD TDB − 2,457,000
    y_label: Displacement along A → B (fraction of separation)
    series:
    - label: Measured eclipse
      style: points
      points:
      - - 1584.409631492243
        - 0.7511068783779006
      - - 1604.3680093256046
        - 0.7102120879351735
      - - 1620.8053120213604
        - 0.7065886012984521
      - - 2312.360596773018
        - 0.6109128931577626
      - - 2332.3052221882554
        - 0.6424498944234566
      - - 2348.7565230743767
        - 0.6856852583887971
      - - 3060.244564784759
        - 0.6597780942453605
      - - 3076.700578213619
        - 0.6214788600865065
      - - 4079.3635208012106
        - 0.6831416276140952
      - - 4095.8181010648823
        - 0.6729070320206463
    - label: Model eclipse in A
      style: points
      points:
      - - 1584.409631492243
        - -0.3064140129151278
      - - 1604.3680093256046
        - -0.2886931523719747
      - - 1620.8053120213604
        - -0.2888521998998428
      - - 2312.360596773018
        - -0.2943221187138561
      - - 2332.3052221882554
        - -0.2939931670097197
      - - 2348.7565230743767
        - -0.2841363585125134
      - - 3060.244564784759
        - -0.29360589393431696
      - - 3076.700578213619
        - -0.2999234096451604
      - - 4079.3635208012106
        - -0.3023259072668135
      - - 4095.8181010648823
        - -0.30220406352882423
    - label: Model eclipse in B
      style: points
      points:
      - - 1584.409631492243
        - 0.6533957627555914
      - - 1604.3680093256046
        - 0.6200519493352612
      - - 1620.8053120213604
        - 0.6205198651051584
      - - 2312.360596773018
        - 0.628523693063746
      - - 2332.3052221882554
        - 0.6286636313913204
      - - 2348.7565230743767
        - 0.6103946501103842
      - - 3060.244564784759
        - 0.6311440810728691
      - - 3076.700578213619
        - 0.6454207089736481
      - - 4079.3635208012106
        - 0.6415549193988942
      - - 4095.8181010648823
        - 0.6427867946342897
images:
  fov_arcsec: 36
  survey: auto
---

## Evidence

**HIP 57572 · GLI 168 · WDS 11480−6607**
A is TIC `410654298`, Gaia DR4 `5236430419447179776`, at RA 177.005851°, Dec −66.114051° at the Gaia orbital position epoch. B is TIC `410654317`, Gaia DR4 `5236430419447180544`, 8.206″ northwest of A. Evidence Rank 1 from TESS detector pixels and resolved CHIRON spectroscopy.

Both families of 36.397-day eclipses seen in the blended aperture of HD 102579 localize to the fainter visual B. Their period and eccentric timing agree with the previously published double-lined orbit of B. The brighter visual A carries the independently measured 169.515-day Gaia orbit.

## Eclipse localization and resolved orbit

- Ten eclipses in seven TESS sectors provide independent roll orientations and detector samples. Subtracting each event from its local out-of-eclipse image locates the missing flux 0.61–0.75 of the A–B separation from the out-of-eclipse photocenter toward B in the principal aperture. Changing the aperture gives 0.53–0.75. Empirical source injections give positive shifts of 0.54–0.72 for B across the tested flux fractions and negative shifts of −0.22 to −0.38 for A. An edge event has a single baseline flank. The remaining events reproduce the direction. A Gaia DR3 field check finds the total RP light from other cataloged stars within 85″ is about 5.4% of A+B, while the deepest TESS events remove roughly 12–14% of the blend. [MAST TESScut](https://mast.stsci.edu/tesscut/)
- Nine complete eclipses span 69 cycles and fit `P = 36.3970949 d`, with 0.53 minutes RMS timing residual under the tested template. The family-to-family phase gap is 0.548042. The relative eclipse spacing and durations give first-order estimates `|e cos ω| ≈ 0.0755` and `|e sin ω| ≈ 0.1209`. The resolved CHIRON orbit of B gives 0.0763 and 0.1198. Refitting 28 velocities from 14 CHIRON dates at the TESS period gives per-star residual RMS of 0.069 and 0.219 km/s. The free CHIRON fit gives 36.40093 d with the adopted weighting. The quoted TESS period digits specify the replay ephemeris. Its uncertainty depends on the eclipse profile and correlated photometric noise. [CHIRON velocities](https://vizier.cfa.harvard.edu/viz-bin/VizieR-3?-source=J%2FAJ%2F158%2F222)
- Gaia independently gives 169.51546 ± 0.01996 d for the astrometric and spectroscopic orbit of A, and 36.43425 ± 0.02825 d for the astrometric orbit of B. The latter is 1.3 quoted standard errors from the TESS period. A Gaia epoch refit with nuisance terms for position, proper motion, parallax and scan angle recovers the B orbit using 83 accepted transits.

## Previous reports and scope

Tokovinin described the 2+2 hierarchy in 2019 and measured B’s 36.40406-day CHIRON orbit. Hartman and colleagues recorded one eclipse in a blended TESS light curve under the A-side identifier and cautioned that the blended aperture limits source attribution. Czavalinga and colleagues recovered the 36.397144-day blended TESS period and proposed that the 170-day Gaia orbit belongs to the non-eclipsing part of the 2+2. A positional lookup identifies the resolved B orbit as SBX 4010 with the Tokovinin reference. SBX tabulates a period of 36.4006 days. The value used for comparison here is the 36.40406-day measurement from Tokovinin’s Table 3. The checked papers and catalog searches through 10 December 2026 did not report direct localization of both eclipse families to visual B. [Tokovinin 2019](https://doi.org/10.3847/1538-3881/ab4c94) · [Hartman et al. 2022](https://arxiv.org/abs/2205.13715) · [Czavalinga et al. 2023](https://www.aanda.org/articles/aa/pdf/2023/02/aa45300-22.pdf) · [Multiple Star Catalog](https://www.ctio.noirlab.edu/~atokovin/stars/) · [SBX catalog](https://vizier.cfa.harvard.edu/viz-bin/VizieR-3?-source=B%2Fsbx)

Historic visual measurements establish persistent relative proximity back to 1852. Gaia and CHIRON imply a projected separation of 306.5 AU and a relative speed of 2.12 km/s. At the adopted 2.61 solar masses, outer binding requires the line-of-sight separation to be below about 986 AU. The formal differential parallax uncertainty alone exceeds the parallax difference corresponding to that depth. The eclipse source assignment rests on the projected geometry and inner orbit. [WDS catalog](https://crf.usno.navy.mil/wds)

## Confidence and open questions

This localizes the eclipses to B. The formal parallaxes do not resolve the outer orbital depth.

## Reproduce

Retrieve eight listed TESS full-frame cutouts for TIC 410654298 and the resolved CHIRON velocities from Tokovinin 2019. Construct eclipse difference positions against local baselines, inject an eclipse separately at Gaia A and B, and fit eclipse timing and the 28 published B spectral velocities.

The attached tables record the derived measurements and comparisons.
