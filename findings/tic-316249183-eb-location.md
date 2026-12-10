---
id: tic-316249183-eb-location
name: The TIC 316249183 eclipses come from a nearby Gaia source
short_description: An 8.06-day eclipse signal belongs to a neighboring star in the original TESS aperture
claim: The published 8.0587-day signal detected in the TIC 316249183 aperture belongs to the location of Gaia DR3 448399812683283584.
  Gaia DR4 resolves two detections there. The individual eclipsing member is unresolved in TESS and ZTF.
claim_type: source attribution
status: candidate
kind: eclipsing-binary-source
moving: false
discoverer: Anonymous
discovered_date: '2026-12-10'
viewer: sky-cutout
coords:
  ra_deg: 51.8981682
  dec_deg: 55.3818401
  epoch_mjd: 57388.0
identifiers:
- TIC 316249183
- TIC 316249189
- 2MASS J03273554+5522546
- Gaia DR2 448399812682698496
- Gaia DR3 448399812683283584
- Gaia DR4 448399812683615488
- Gaia DR4 448399812683615616
- ZTF OID 777210400021692
summary_rows:
- label: Eclipse recurrence
  value: 8.0587 d
- label: Source location
  value: TIC 316249189
reproduce:
  files:
  - path: findings/code/tic-316249183-eb-location/tess-difference-centroids.csv
    label: Tess difference centroids
  - path: findings/code/tic-316249183-eb-location/ztf-source-localization.csv
    label: Ztf source localization
  data_inputs: Retrieve the TESS apertures around both named TICs and resolved ZTF r source 777210400021692. Use the TESS-only
    ephemeris and compare in-core to wing flux at both Gaia locations. Verify source positions against DR3 and the two split
    DR4 detections.
credit:
  observed_by: ZTF, TESS
  measured_by: AI-assisted archival analysis
  found_by: Anonymous
data:
  survey: ZTF, TESS
  release: See the named releases and products in the evidence
  usage_rules: Includes derived measurements and citations to the original public archive data.
known_check:
  date: '2026-12-10'
  sources:
  - MAST TESS-EBs v1.0 and live Villanova TIC 316249183 and 316249189 records
  - ExoFOP TIC and Gaia identities
  - Gaia DR3 and DR4 EB models by exact source ID with successful positive controls
  - AAVSO VSX mirror cone with Algol positive control
  - Exact TIC, Gaia, ZTF and 2MASS identifiers in literature and SkyDex findings
  result: The aperture ephemeris is published. No checked record identifies TIC 316249189 or the Gaia DR3 448399812683283584
    position as its source. Gaia DR4 resolves a close pair there without an EB fit for either member. Exact TESS Ten Thousand
    checks returned no match. Specialist ZTF variable catalog access was limited.
reported_to: not yet
images:
  fov_arcsec: 36
  survey: auto
---

## Evidence

**Candidate source reassignment.** The 8.0587-day eclipses cataloged in the TESS aperture of TIC 316249183 are associated with the neighbor TIC `316249189`, corresponding to Gaia DR3 `448399812683283584` at ICRS 51.8981682°, +55.3818401°. The original TIC counterpart is Gaia DR3 `448399812682698368`, 5.02″ from this position. Gaia DR4 resolves two detections approximately 0.31″ apart at the eclipsing location. The optical time series cannot identify which of those detections hosts the eclipsing binary.

## Measurements

- **Resolved ZTF photometry.** Palomar 48-inch ZTF PSF photometry of `777210400021692` has a median positional offset of 0.069″ from the candidate Gaia DR3 location. Folding the red-band series on the TESS-only ephemeris gives a 0.170-mag primary dip across 13 exposures in nine cycles and a 0.093-mag secondary dip across 11 exposures in 11 cycles. A second calculation using an unweighted TESS ephemeris and one ZTF median per cycle gives depths of 0.192 and 0.093 mag. Both cycle-level tests have zero exceedances in 20,000 random permutations. A ZTF-only 3–12 d period search independently peaks at 8.05879 d, ahead of the half-period alias. The aperture counterpart and two other resolved neighbors show neither paired dip. [ZTF method and archive](https://irsa.ipac.caltech.edu/Missions/ztf.html).
- **TESS pixel differences.** Sector 19 difference-image stacks place the primary and secondary missing light 2.00″ and 1.68″ from the neighboring DR3 location, compared with 3.69″ and 3.87″ from the Gaia counterpart of the TIC aperture target. Individually, all six usable eclipse images lie closer to the neighbor. The absolute centroids have point-response and WCS systematics. The independently resolved ZTF time series is the more precise spatial discriminant. [MAST TESS data products](https://archive.stsci.edu/tess/).

The independent timing reproduction gives a primary epoch of BTJD 1823.50647 (BJD TDB minus 2457000), period 8.05873124 d, and uses the TESS-measured secondary phase 0.35088. The period is the fitted value for replay and does not imply precision to the displayed final digit. The proposed correction concerns the source of the known signal. The neighboring TESS point spread functions overlap, and detrending changes the measured depth in at least one sector. These effects limit claims about eclipse-depth evolution.

## Prior reports

The MAST TESS-EBs v1.0 table labels the aperture signal with TIC `316249183` and reports a period of 8.05853 d. The live catalog still gives the original coordinates and lists no alternate assignment. Its page for TIC `316249189` has no associated EB entry. ExoFOP identifies the aperture target as Gaia DR3 `448399812682698368` and the neighbor as Gaia DR3 `448399812683283584` and 2MASS `J03273554+5522546`. [Prša et al. and MAST TESS-EBs](https://archive.stsci.edu/hlsp/tess-ebs) · [Live aperture entry](https://tessebs.villanova.edu/0316249183) · [Live neighbor entry](https://tessebs.villanova.edu/0316249189) · [Neighbor in ExoFOP](https://exofop.ipac.caltech.edu/tess/target.php?id=316249189).

On 10 December 2026, Gaia DR3 and DR4 EB-table queries included exact IDs and successful known-source controls. Neither of the two Gaia DR4 split detections returned an EB model. Their Gaia epoch light curves have insufficient coverage at the predicted minima to attribute the eclipses to one of them. The VSX mirror returned no source in the local cone, with Algol recovered as a positive control. Searches using the TIC, Gaia, ZTF and 2MASS identifiers found no earlier publication or SkyDex entry assigning this ephemeris to the neighboring position. Exact TESS Ten Thousand checks returned no match for either TIC. ZTF’s specialist variable-star catalog had a service error and remains a coverage limit. The source reassignment is apparently unreported within the completed checks. [Gaia Archive](https://gea.esac.esa.int/archive/) · [AAVSO VSX](https://www.aavso.org/vsx/).

## Confidence and open questions

The signal is assigned to the neighboring Gaia DR3 position. The individual eclipsing member of the 0.312-arcsec DR4 pair remains unresolved.

## Reproduce

Retrieve the TESS apertures around both named TICs and resolved ZTF r source 777210400021692. Use the TESS-only ephemeris and compare in-core to wing flux at both Gaia locations. Verify source positions against DR3 and the two split DR4 detections.

The attached tables record the derived measurements and comparisons.
