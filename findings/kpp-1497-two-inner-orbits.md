---
id: kpp-1497-two-inner-orbits
name: KPP 1497 has two inner binaries
short_description: Gaia resolves distinct inner orbits in both members of a known comoving pair
claim: Both resolved stars of the known comoving WDS 09087+4620 pair have separate inner orbits. This supports a candidate
  2+2 hierarchy with unresolved outer binding.
claim_type: link
status: candidate
kind: hierarchical-multiple-star
moving: false
discoverer: Anonymous
discovered_date: '2026-12-10'
viewer: sky-cutout
coords:
  ra_deg: 137.1678514137585
  dec_deg: 46.33965456281237
  epoch_mjd: 57936.375
identifiers:
- WDS 09087+4620
- KPP 1497
- UCAC4 682-049839
- Gaia DR4 1011371481454978688
- Gaia DR4 1011371481454978560
- 2MASS J09084032+4620235
- 2MASS J09084100+4620323
summary_rows:
- label: Reference inner periods
  value: about 2,011 d and 142.9 d
- label: Visual separation
  value: about 11 arcsec
reproduce:
  files:
  - path: findings/code/kpp-1497-two-inner-orbits/independent-astrometry-fits.csv
    label: Independent astrometry fits
  - path: findings/code/kpp-1497-two-inner-orbits/independent-ephemeris-velocity.json
    label: Independent ephemeris velocity
  data_inputs: Use public Gaia DR4 along-scan and RVS epochs for the two Gaia IDs. Refit independent astrometric periods,
    test the matching versus exchanged spectroscopic waveforms and compare the wider geometry with historical WDS and 2MASS
    positions.
credit:
  observed_by: Gaia DR4
  measured_by: AI-assisted archival analysis
  found_by: Anonymous
data:
  survey: Gaia DR4
  release: See the named releases and products in the evidence
  usage_rules: Includes derived measurements and citations to the original public archive data.
known_check:
  date: '2026-12-10'
  sources:
  - Direct WDS 06–11 h catalogue and Knapp's published KPP Gaia DR2 recovery table
  - June 2026 Multiple Star Catalog position lookup
  - SIMBAD aliases and Gaia DR3 and DR4 prior orbit records
  - Exact aliases and both source IDs in literature and SkyDex
  result: The visual common-motion pair and individual Gaia orbits are reported. The reviewed records do not assemble the
    exact two-inner-binary architecture. A complete SBX positional replay and four exact El-Badry catalog lookups returned
    no match for the pair.
reported_to: not yet
images:
  fov_arcsec: 36
  survey: auto
---

## Evidence

**Candidate 2+2 hierarchy.** Both resolved members of the known comoving WDS `09087+4620` / `KPP 1497` pair show distinct inner orbital motion. The wider pair is consistent with a physical association. Its orbital energy remains unresolved. [Washington Double Star Catalog](https://www.astro.gsu.edu/wds/Webtextfiles/wdsnewerweb2.txt).

| Component | Gaia DR4 identifier | Gaia combined period | Spectroscopic mass function |
| --- | --- | --- | --- |
| A, UCAC4 682-049839 / 2MASS J09084032+4620235 | 1011371481454978688 | 2,010.5 ± 29.7 d | 0.0360 solar masses |
| B, 2MASS J09084100+4620323 | 1011371481454978560 | 142.882 ± 0.072 d | 0.0403 solar masses |

## Separate inner orbits

Blind along-scan astrometry refits give 2,037–2,112 d and 142.861–142.930 d in three selections. Relative to constant acceleration, their BIC improvements are 536–556 and 326–346. The spread and approximately one-cycle baseline of A warrant caution about the nominal formal period precision. The B orbit is well separated in period.

The refitted astrometric ephemerides predict the phases of 19 and 22 valid unblended Gaia RVS observations. Fitting only offset and signed scale gives Δχ² of 108–111 and 126 versus a linear trend with equal parameter count. Exchanging the source templates greatly worsens both fits. Visit thinning sustains the improvement. The measured semiamplitudes are about 6.06 and 14.56 km/s. Direct wavelength-correction scales from the maximum astrometric displacement are approximately 1.71 and 0.21 km/s. Both sets of Gaia spectra carry astrometric-motion correction flags, so this check bounds one coupling mechanism. [Gaia RVS calibration](https://arxiv.org/abs/2612.05093).

Independent SDSS/APOGEE velocities for A on two adjacent nights in 2015 agree with its phase prediction within 0.45 km/s. These observations sample essentially one phase. One low-resolution LAMOST epoch is likewise consistent at its uncertainty. The main corroboration for the two full orbits is Gaia's separate astrometric and spectroscopic data.

## Wide association and prior reports

WDS identifies the exact pair through its precise coordinates and records 13 measures from 1977 to 2020, with separation changing from 10.7″ to 11.2″ and position angle from 33° to 39°. The catalog's `V` code identifies a physical proper-motion pair. The 1998 2MASS positions give 11.232″ at position angle 38.524°. Both stars agree with Gaia motion propagated to that epoch within 0.060″. Holding the sources stationary leaves about 0.9″ residuals. [Knapp's Gaia DR2 recovery of KPP 1497](https://www.webbdeepsky.com/dssc/dssc27/knapp_dssc27_page73/KPP-XX-DR2.txt).

Gaia measures a projected separation of 1,282 AU at 113.9 pc. The nominal relative speed at a common distance is 0.743 km/s. The systemic-velocity contrast is 0.645 ± 0.707 km/s using Gaia formal uncertainties. At 2.12 solar masses, the pair could bind at that nominal speed if the line-of-sight separation is under about 0.032 pc. The parallax contrast implies a nominal distance difference of 0.072 ± 0.252 pc under independent formal errors, so both compatible and incompatible depths remain plausible.

On 10 December 2026, SIMBAD and Gaia DR3/DR4 checks recovered already published individual-orbit results. The WDS and Knapp records cover the known wide pair. The June 2026 Multiple Star Catalog check found no entry within 60″ of its center. Exact searches by WDS and KPP designations, both Gaia and 2MASS IDs and the UCAC4 alias found no earlier publication or SkyDex entry that combines the two inner orbits into a 2+2 interpretation. A complete 4,080-row SBX positional replay found no entry within 60″ of the WDS pair center and recovered Capella as a control. Four successful exact El-Badry catalog lookups across both source-ID columns found neither component. [Multiple Star Catalog](https://www.ctio.noirlab.edu/~atokovin/stars/) · [SBX](https://vizier.cfa.harvard.edu/viz-bin/VizieR?-source=B%2Fsbx).

## Confidence and open questions

The inner orbits are measured in separate Gaia channels. The present data leave the wide orbital energy unresolved.

## Reproduce

Use public Gaia DR4 along-scan and RVS epochs for the two Gaia IDs. Refit independent astrometric periods, test the matching versus exchanged spectroscopic waveforms and compare the wider geometry with historical WDS and 2MASS positions.

The attached tables record the derived measurements and comparisons.
