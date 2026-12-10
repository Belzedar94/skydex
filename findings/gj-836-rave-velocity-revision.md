---
id: gj-836-rave-velocity-revision
name: GJ 836 is Galactic-bound after correcting a failed RAVE velocity measurement
short_description: Gaia and CHIRON velocities overturn the earlier unbound interpretation of a nearby star
claim: The same RAVE exposure was assigned −796.9 and +649.9 km/s across releases. Independent CHIRON and Gaia measurements
  near −56.1 km/s give a Galactic-rest-frame speed around 177 km/s, contradicting the earlier unbound interpretation.
claim_type: classification revision
status: candidate
kind: stellar-kinematics
moving: false
discoverer: Anonymous
discovered_date: '2026-12-10'
viewer: sky-cutout
coords:
  ra_deg: 324.7592169677851
  dec_deg: -24.161477408092328
  epoch_mjd: 57936.375
identifiers:
- GJ 836
- L 714–88
- LHS 513
- RAVE J213900.8−240928
- Gaia DR4 6814962601568904576
- Gaia-ASOI-06379
summary_rows:
- label: Repeated stellar velocity
  value: about −56.1 km/s
- label: Galactic-rest-frame speed
  value: about 177 km/s
reproduce:
  files:
  - path: findings/code/gj-836-rave-velocity-revision/gj836-space.json
    label: Gj836 space
  data_inputs: Retrieve Gaia source astrometry and RVS, the three GJ 836 CHIRON velocities from the cited machine-readable
    table, and the RAVE release rows for identical acquisition 20061023_2142m21_007. Derive heliocentric UVW and add the declared
    solar-motion vector. Repeat across the recorded velocity and Galactic parameter sensitivity ranges.
credit:
  observed_by: Gaia DR4, Winters et al. 2026
  measured_by: AI-assisted archival analysis
  found_by: Anonymous
data:
  survey: Gaia DR4, Winters et al. 2026
  release: See the named releases and products in the evidence
  usage_rules: Includes derived measurements and citations to the original public archive data.
known_check:
  date: '2026-12-10'
  sources:
  - RAVE DR4 DR5 and DR6 observation tables
  - Gaia Catalogue of Nearby Stars
  - Eubanks et al. unbound interpretation
  - Winters et al. CHIRON measurements
  - SIMBAD aliases and exact source and exposure searches
  result: The RAVE velocities and later CHIRON observations were individually published. The reviewed records did not trace
    the contradictory extremes to one exposure or revise the published unbound inference with both independent modern instruments.
reported_to: not yet
images:
  fov_arcsec: 36
  survey: auto
---

## Evidence

**GJ 836 · L 714–88 · LHS 513 · RAVE J213900.8−240928 · Gaia DR4 6814962601568904576**
Distance about 19.64 pc. Evidence Rank 1 from independent Gaia and CHIRON spectroscopy for the velocity revision.

## Main result

Two releases assigned velocities of −796.9 and +649.9 km/s to the **same RAVE exposure** of GJ 836. Independent Gaia RVS and CTIO CHIRON measurements agree near −56.1 km/s. Combined with Gaia astrometry, the revised velocity puts the star at about **177 km/s in the Galactic rest frame**, well below the local escape speed. This overturns the published unbound interpretation based on the RAVE value. [Earlier unbound attribution, §7.4](https://arxiv.org/html/2103.03289)

## Measurements

| Data source | Radial velocity (km/s) | Observation information |
| --- | ---: | --- |
| RAVE DR4 and DR5 | −796.908 ± 23.463 in DR5 | Exposure `20061023_2142m21_007`, DR5 S/N 0.7 |
| RAVE DR6 | +649.87 ± 32.44 | Same exposure, DR6 S/N 5.75 and Tonry–Davis R statistic 2.36 |
| CTIO CHIRON | −56.090, −56.398, −55.802 | Three separate published visits, common zero-point uncertainty about 0.5 km/s |
| Gaia DR4 RVS | −56.0977 ± 0.2830 | Same value recorded in the Gaia candidate orbit perspective correction |

The Gaia Catalogue of Nearby Stars imported the failed negative RAVE velocity from RAVE DR4. The DR5 reanalysis repeats the value. The DR6 change of 1,447 km/s comes from reprocessing one observation and cannot trace an astrophysical variation across two epochs. The RAVE archive target reference is 10.19″ from the Gaia position propagated to the exposure date and 1.81″ from the J2000 position. The fiber diameter is 6.7″. A stale coordinate could reduce the target flux. Actual fiber placement and the spectrum's contaminating source remain unverified. [CHIRON Table 2](https://content.cld.iop.org/journals/0004-637X/1004/2/224/revision1/apjae48fbt2_mrt.txt) · [RAVE instrument](https://doi.org/10.3847/1538-3881/ab9ab9)

Gaia's parallax of 50.90510 ± 0.06391 mas and proper motion (+1006.540, −710.141) mas/yr yield 114.71 km/s tangential speed. The CHIRON mean of −56.0967 km/s gives 127.70 km/s heliocentric speed and 177.18 km/s Galactic-rest-frame speed. A direct matrix transformation reproduces the Astropy result within 0.01 km/s. Even with the full CHIRON range plus ±1 km/s, ±0.5 mas parallax variation and broad solar-motion ranges, the largest tested speed is about 194 km/s. The originally reported high-speed inference is reproduced by applying the rejected historical velocity, which gives about 805 km/s heliocentric. [Milky Way local escape-speed estimate](https://arxiv.org/abs/1901.02016)

## Prior work and scope

The astrometric perturbation, 1,923-day Gaia candidate and CHIRON variability were previously published. The 10 December 2026 checks found no prior reconciliation of the conflicting RAVE releases with the independent modern velocities and corresponding correction to the Galactic binding inference. The CHIRON visits establish modest velocity variability. The Gaia candidate period and companion interpretation remain open. [Winters et al.](https://doi.org/10.3847/1538-4357/ae48fb) · [Gaia candidate list](https://exoplanetarchive.ipac.caltech.edu/docs/DR4-DPACP-292-The_Exoplanet_Candidate_Catalogue.pdf#page=65)

## Confidence and open questions

The result corrects the Galactic kinematics of the visible star. The earlier planet interpretation is outside this velocity correction.

## Reproduce

Retrieve Gaia source astrometry and RVS, the three GJ 836 CHIRON velocities from the cited machine-readable table, and the RAVE release rows for identical acquisition 20061023_2142m21_007. Derive heliocentric UVW and add the declared solar-motion vector. Repeat across the recorded velocity and Galactic parameter sensitivity ranges.

The attached tables record the derived measurements and comparisons.
