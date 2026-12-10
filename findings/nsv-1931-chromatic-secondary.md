---
id: nsv-1931-chromatic-secondary
name: The secondary eclipse of NSV 1931 deepens from blue to red
short_description: Independent light curves show the secondary eclipse is shallower in blue light
claim: The known 2.64870-day binary has a secondary eclipse of about 0.040 mag in ZTF g, 0.077 mag in ZTF r and 0.13 mag in
  TESS. Independent ASAS-SN g fields reproduce the blue depth. TESS timing also shows which primary eclipses the longer Gaia
  model skips.
claim_type: color and timing measurement
status: candidate
kind: eclipsing-binary
moving: false
discoverer: Anonymous
discovered_date: '2026-12-10'
viewer: sky-cutout
coords:
  ra_deg: 80.02595646828351
  dec_deg: 17.479836965873762
  epoch_mjd: 57936.375
identifiers:
- NSV 1931
- HV 6901
- TIC 412093153
- Gaia DR4 3394527196236105728
- AV3_052006.23+172847.4
summary_rows:
- label: Primary cycle
  value: 2.64870 d
- label: Secondary depth
  value: 0.040 mag g, 0.077 mag r, 0.13 mag TESS
reproduce:
  files:
  - path: findings/code/nsv-1931-chromatic-secondary/asassn-secondary.json
    label: Asassn secondary
  - path: findings/code/nsv-1931-chromatic-secondary/nsv1931-secondary.json
    label: Nsv1931 secondary
  - path: findings/code/nsv-1931-chromatic-secondary/nsv1931-timings.json
    label: Nsv1931 timings
  data_inputs: Use TESS Sectors 43, 45 and 71 and resolved ZTF g and r groups at the source. Fix the primary timing ephemeris,
    compute phase-window median secondary depths and repeat with the two usable ASAS-SN g fields. Compare the TESS eclipse
    cycles to the Gaia DR4 longer-period predictions.
credit:
  observed_by: TESS, Zwicky Transient Facility, ASAS-SN Sky Patrol V3
  measured_by: AI-assisted archival analysis
  found_by: Anonymous
data:
  survey: TESS, Zwicky Transient Facility, ASAS-SN Sky Patrol V3
  release: See the named releases and products in the evidence
  usage_rules: Includes derived measurements and citations to the original public archive data.
known_check:
  date: '2026-12-10'
  sources:
  - VSX and ATLAS variable-star tables
  - SIMBAD source bibliography
  - Gaia DR3/DR4 eclipsing binary models
  - TESS legacy and Ten Thousand binary catalogs
  - SkyDex and exact aliases
  result: The variable and approximately 2.65-day cycle are known. The reviewed records did not document the measured wavelength
    dependence across ZTF, TESS and ASAS-SN or the direct observation of every third eclipse omitted by Gaia's longer period.
reported_to: not yet
images:
  fov_arcsec: 36
  survey: auto
---

## Evidence

NSV 1931, also known as HV 6901 and TIC 412093153, has a secondary eclipse about halfway through its 2.64870-day cycle. Its median depth is about 0.040 mag in ZTF g, 0.077 mag in ZTF r, and 0.13 mag in TESS. Two independently acquired ASAS-SN g fields reproduce the shallow blue depth. TESS also observes the primary eclipse that the Gaia DR4 7.946-day fit omits every third cycle. **Rank 1, independently acquired TESS, ZTF, and ASAS-SN photometry.**

## Observations

Gaia DR3/DR4 `3394527196236105728`, ICRS 80.02595647°, +17.47983697°. Blind ZTF searches in g and r recover the known approximately 2.65-day cycle. In TESS sectors 43, 45, and 71, 25 accepted primary minima give a linear ephemeris of BJD TDB 2459532.7357837 + 2.64870083 × E, with E an integer and 22 s RMS at the 1.5-pixel aperture. The fitted period varies from 2.64870059 to 2.64870131 d across three apertures. The time residuals give little evidence for curvature over the sampled TESS baseline. ASAS-SN source `AV3_052006.23+172847.4` matches within 0.004″. The median ZTF positions are within 0.11″. [TESSCut](https://mast.stsci.edu/tesscut/) · [ZTF DR24 archive](https://irsa.ipac.caltech.edu/Missions/ztf.html) · [ASAS-SN Sky Patrol V3](https://asassn-v3.ifa.hawaii.edu/).

The secondary depths below compare the same phase window, |phase − 0.5| ≤ 0.027, with phases 0.10–0.25 away from the secondary center. Values in brackets are the middle 95% of the night- or cycle-bootstrap distribution, conditional on the adopted extraction and phase windows.

| Instrument and band | Median depth in mag | Independent nights or cycles |
| --- | ---: | ---: |
| ZTF g | 0.0400 [0.0359, 0.0454] | 22 nights |
| ZTF r | 0.0765 [0.0678, 0.0836] | 22 nights |
| ASAS-SN g, field F0512+18_0401 | 0.0426 [0.0278, 0.0541] | 50 nights |
| ASAS-SN g, field F0528+18_0404 | 0.0398 [0.0324, 0.0523] | 43 nights |
| ASAS-SN V, field F0512+18_0401 | 0.0527 [0.0421, 0.0768] | 9 nights |
| TESS sector 43 | 0.1333 [0.1315, 0.1361] | 8 cycles |
| TESS sector 45 | 0.1280 [0.1217, 0.1364] | 9 cycles |
| TESS sector 71 | 0.1325 [0.1280, 0.1374] | 8 cycles |

Both ZTF detector groups show a deeper secondary in r. An independent bootstrap across the primary detector groups gives an r-minus-g depth of 0.0365 mag with a conditional 95% resampling interval of 0.0267–0.0460 mag. In the better-sampled matched detector pair during 2021–2023, g gives 0.0362 mag over seven nights and r gives 0.0786 mag over six nights. There were no selected g–r pairs within 0.015 days. The ASAS-SN V measurements predate most ZTF and TESS coverage, so their intermediate depth is supporting context. All three TESS apertures recover the dip in each sector. The nearest cataloged neighbor is 2.16″ away and contributes only 2.6% as much Gaia RP flux as the target. Cataloged neighbors within 30″ together contribute about 5.4% as much RP flux. An eclipse appearing in ZTF at the target position and recurring in three TESS sectors is consistent with occultation of a cooler, relatively redder contribution in the binary. The component masses and temperatures remain open. [Gaia archive](https://gea.esac.esa.int/archive/).

## Gaia period comparison

Gaia DR3 fits 10.889309 d. Gaia DR4 fits 7.946133 d with two approximately 2.85-mag minima. The DR4 period agrees with three times the TESS period within its formal uncertainty. When the TESS mid-times are converted to Gaia's TCB system, 17 of 25 fall near the two Gaia DR4 centers and 8 sit more than 38 published Gaussian widths from the nearest center. The missing minima recur every third cycle. ZTF independently measures 11 r-band and eight g-band deep nights outside both published DR4 windows. This identifies the long period as an alias that folds two occurrences of the optically deep primary into one model cycle and omits the third. The separately measured shallower eclipse appears near half-phase of the 2.64870-day cycle. [Gaia DR3 eclipse catalogue](https://doi.org/10.17876/gaia/dr.3/82) · [Gaia DR4 eclipse table](https://gaia.aip.de/metadata/gaiadr4/vari_eclipsing_binary/).

## Prior reports

The object and its short recurrence have prior reports. VSX lists HJD 2454571.66000 and 2.6487336 d. The 2018 ATLAS variable catalogue gives a 2.648510 d fit. SIMBAD also cites the original Harvard report and an identification catalogue. The live Villanova catalogue explicitly lacks TIC 412093153, and both queried TESS Ten Thousand tables returned no matched row while returning entries on control queries. Exact source ID, SIMBAD aliases, TIC, and public SkyDex searches on 10 December 2026 did not turn up the three-instrument comparison of secondary-eclipse depths or the missing-cycle analysis. The draft's priority claim is limited to these measurements and their interpretation. [AAVSO VSX](https://vizier.cfa.harvard.edu/viz-bin/VizieR?-source=B/vsx/vsx) · [ATLAS catalogue](https://vizier.cfa.harvard.edu/viz-bin/VizieR?-source=J/AJ/156/241) · [SIMBAD](https://simbad.idia.ac.za/simbad/sim-id?Ident=NSV+1931) · [Villanova TIC page](https://tessebs.villanova.edu/0412093153) · [TESS Ten Thousand catalogue](https://vizier.cfa.harvard.edu/viz-bin/VizieR?-source=J/ApJS/279/50).

From the , run `python replay.py`, `python nsv1931_timing.py`, `python secondary.py`, then `python asassn_check.py receipts/asassn-v3-nsv1931-pinned.csv` using NumPy and Astropy. `protocol.md` records the frozen pilot and follow-up choices. `receipts/hats-extract.json` records the official ZTF tile hash and selection query. The Gaia, ZTF, TESS, and pinned ASAS-SN release inputs are under `receipts/`. The timing, phase, and depth outputs are `result.json`, `nsv1931-timings.json`, `nsv1931-secondary.json`, and `asassn-secondary.json`. ASAS-SN Sky Patrol V3 release `85548276addd484b`, serve ID `db0f41e10a70de2f`, should be credited alongside Kochanek et al. (2017), Shappee et al. (2014), and the Sky Patrol V3 team. [ASAS-SN citation guidance](https://asassn-v3.ifa.hawaii.edu/docs/citation.html).

## Confidence and open questions

The ground bands were not sampled simultaneously in the selected eclipse windows. Color depth alone does not determine the component temperatures.

## Reproduce

Use TESS Sectors 43, 45 and 71 and resolved ZTF g and r groups at the source. Fix the primary timing ephemeris, compute phase-window median secondary depths and repeat with the two usable ASAS-SN g fields. Compare the TESS eclipse cycles to the Gaia DR4 longer-period predictions.

The attached tables record the derived measurements and comparisons.
