---
id: at-2022vxg-difference-localization
name: AT 2022vxg’s difference light comes from a distinct position near ESO 564-G032
short_description: ATLAS and ZTF localize the transient light away from the adjacent moving Gaia star
claim: ATLAS peak images and independent late ZTF images localize the known transient AT 2022vxg at its published sky position,
  roughly 2.2 arcseconds from a moving Gaia neighbor and 15 arcseconds from the proposed galaxy's nucleus. The nearby Gaia
  star is disfavored as the dominant transient emitter.
claim_type: source attribution
status: candidate
kind: optical-transient
moving: false
discoverer: Anonymous
discovered_date: '2026-12-10'
viewer: sky-cutout
coords:
  ra_deg: 138.653242
  dec_deg: -21.96451
identifiers:
- AT 2022vxg
- Gaia22dzz
- ATLAS22bita
summary_rows:
- label: Neighbor offset
  value: 2.22 arcsec
- label: Peak image replay
  value: Within 0.49 arcsec
- label: Late image replay
  value: Within 0.64 arcsec
reproduce:
  files:
  - path: findings/code/at-2022vxg-difference-localization/independent-position.json
    label: Independent position
  - path: findings/code/at-2022vxg-difference-localization/ps1-2022vxg-nucleus.json
    label: Ps1 2022vxg nucleus
  data_inputs: Use the October 2022 ATLAS100 DR1 Chile and South Africa images for AT 2022vxg and the listed ZTF difference
    images from November 26–27. Fit local centroids and compare fixed-position models at the discovery position and the Gaia
    DR3 5676003417165188608 position propagated to the observing date. Fit the galaxy center using Pan-STARRS images separately.
credit:
  observed_by: ATLAS, Zwicky Transient Facility, Pan-STARRS1
  measured_by: AI-assisted archival analysis
  found_by: Anonymous
data:
  survey: ATLAS, Zwicky Transient Facility, Pan-STARRS1
  release: See the named releases and products in the evidence
  usage_rules: Includes derived measurements and citations to the original public archive data.
known_check:
  date: '2026-12-10'
  sources:
  - Gaia Photometric Science Alert and public transient discovery index
  - ATLAS100 DR1 optical light curve and proposed host
  - ATLAS PDS images, IRSA ZTF image archive and Pan-STARRS images
  - Searches by AT, Gaia, ATLAS and source IDs and exact sky position
  result: The transient and proposed galaxy were already reported. Search results did not identify this independent difference-image
    comparison with the nearby Gaia star or the precise late ZTF localization. The direct TNS record returned HTTP 403.
reported_to: not yet
images:
  fov_arcsec: 36
  survey: auto
---

## Evidence

**AT 2022vxg · Gaia22dzz · ATLAS22bita · ICRS 138.653242°, −21.964510°**
Evidence Rank 1 from ATLAS and independent ZTF difference imaging. The transient is already cataloged, and its physical classification remains open.

## The nearby Gaia star is offset from the variable light

Gaia DR3 source `5676003417165188608` lies **2.22″** from the discovery coordinates after propagation to the observing date. Its proper motion in right ascension is −3.940 ± 0.450 mas/yr. Its parallax is too uncertain for a precise distance. Registered ATLAS difference images from Chile and South Africa locate the October 2022 peak at **0.47″** and **0.42″** from the transient coordinates. Fits forcing the moving Gaia star to be the sole source give larger image residuals. Eight ATLAS science frames contributed, with separate comparison images and calibration for each camera. [ATLAS100 DR1](https://ora.ox.ac.uk/objects/uuid:dbb60078-60ec-42af-8b50-53be5115de0a) · [Gaia DR3 astrometry](https://vizier.cfa.harvard.edu/viz-bin/VizieR-3?-source=I/355/gaiadr3)

Independent ZTF observations in g and r on November 26–27 show the same difference-light position. Three measurements have local empirical signal-to-noise ratios of **6.34, 6.26 and 8.75**. Their fitted positions lie within 0.62″ in the primary extraction. A native-pixel replay, with different seeing and background treatments, reproduces the locations within 0.49″ in ATLAS and 0.64″ in ZTF. Comparing fixed positions in that replay favors the transient coordinates in both cameras and on both ZTF nights. The fit residual differences are descriptive, since reference resampling and seeing matching correlate the pixels. [ZTF image archive](https://irsa.ipac.caltech.edu/Missions/ztf.html)

ATLAS also measured **62.53 ± 5.28 and 67.73 ± 5.47 µJy** in orange-band difference light on those two dates, 4–5 hours before ZTF and 51–52 days after the observed peak. These measurements independently corroborate the late-time detection without relying on the blended catalog light curve. [ATLAS100 measurements](https://ora.ox.ac.uk/objects/uuid:dbb60078-60ec-42af-8b50-53be5115de0a)

## Projected host position and prior work

Pan-STARRS r and i put the optical nucleus of the proposed galaxy ESO 564-G032 about **15.3″** from the nominal transient position, or about **3.2 kpc** at the proposed distance of 42.7 Mpc if the galaxy is the host. The resolved image localization constrains the projected position independently of that distance. The transient's redshift, host membership, class and recurrence remain open. The discovery and host hypothesis were already cataloged. Exact-position and designation searches through 10 December 2026 did not find the differential test against the Gaia neighbor or the precise late ZTF localization. The direct TNS retrieval returned HTTP 403. [ATLAS100 paper](https://doi.org/10.1093/mnras/stag1028) · [Discovery aliases](https://www.rochesterastronomy.org/sn2022/snredshift.html)

## Confidence and open questions

A projected distance from ESO 564-G032 is conditional on host membership. The distance, transient class and physical host remain open.

## Reproduce

Use the October 2022 ATLAS100 DR1 Chile and South Africa images for AT 2022vxg and the listed ZTF difference images from November 26–27. Fit local centroids and compare fixed-position models at the discovery position and the Gaia DR3 5676003417165188608 position propagated to the observing date. Fit the galaxy center using Pan-STARRS images separately.

The attached tables record the derived measurements and comparisons.
