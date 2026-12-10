---
id: at-2020bgf-2026-optical-brightening
name: DECam corroborates AT 2020bgf’s 2026 optical brightening
short_description: Independent DECam frames and ZTF detections establish a brighter 2026 optical state in a known transient
claim: Independent DECam images of the known nuclear-transient candidate AT 2020bgf show that it was 0.34 and 0.40 magnitude
  brighter on two September 2026 nights than the brightest tested 2025 same-filter reference. ZTF detects positive difference
  flux in the same interval.
claim_type: new observed state
status: candidate
kind: nuclear-transient
moving: false
discoverer: Anonymous
discovered_date: '2026-12-10'
viewer: sky-cutout
coords:
  ra_deg: 30.006882
  dec_deg: -13.076549
identifiers:
- AT 2020bgf
- ZTF20aahijqt
- Gaia DR3 5149684685760674560
summary_rows:
- label: September 8 DECam
  value: 0.34 mag brighter
- label: September 16 DECam
  value: 0.40 mag brighter
reproduce:
  files:
  - path: findings/code/at-2020bgf-2026-optical-brightening/decam-independent-replay.json
    label: Decam independent replay
  data_inputs: Retrieve the listed DECam Community Pipeline CCD images from the NOIRLab Archive and the listed ZTF positive-difference
    detections for ZTF20aahijqt. Compare matched-filter stellar-calibrated target aperture fluxes to the 2025 reference and
    repeat at three radii. The attachment lists the exact image names, reference and observing dates, and nearest ZTF candidates.
credit:
  observed_by: DECam intermediate-band imaging survey, Zwicky Transient Facility
  measured_by: AI-assisted archival analysis
  found_by: Anonymous
data:
  survey: DECam intermediate-band imaging survey, Zwicky Transient Facility
  release: See the named releases and products in the evidence
  usage_rules: Includes derived measurements and citations to the original public archive data.
known_check:
  date: '2026-12-10'
  sources:
  - Transient Name Server discovery record
  - Gómez et al. FLEET candidate list
  - Anilkumar et al. forced-photometry archive and classifier
  - ALeRCE ZTF detections and exact alias and coordinate searches
  - NSF NOIRLab public DECam exposure index
  result: The variable or active source was known. Searches found the ZTF alert stream and light curves through 2024, without
    an earlier matched-filter 2025–2026 DECam measurement of the bright state.
reported_to: not yet
images:
  fov_arcsec: 36
  survey: auto
---

## Evidence

**AT 2020bgf · ZTF20aahijqt · Gaia DR3 5149684685760674560 · ICRS 30.006882°, −13.076549°**
Evidence Rank 1 from independent ZTF and DECam photometry. The source was already cataloged as a transient candidate.

## The 2026 bright state

Two DECam M490 images at the published position, on 2026 September 8 and 16, show **0.341 and 0.398 magnitude** brightening relative to 2025 December 13, the brightest of the tested same-filter 2025 references. The field-star residual median absolute deviations are 0.009 and 0.014 magnitude. Formal errors of the two-image target measurement are 0.012 and 0.011 magnitude. The respective contrasts range from 0.333 to 0.349 and 0.378 to 0.415 magnitude as the aperture radius varies from 1.4″ to 2.8″. Relative to the October 2025 M490 frames, both contrasts are about 0.7 magnitude. This range describes variability among the sampled reference epochs. [NOIRLab Astro Data Archive](https://astroarchive.noirlab.edu/) · [DECam filter survey](https://mwhite.berkeley.edu/Talks/archive/Edinburgh25_IfA.pdf#page=59)

An independent extraction at native seeing uses a fitted local sky plane and a different set of matched stars. At 2.45″ radius it gives brightening of **0.334 and 0.387 magnitude** in M490. A third, separate M517 exposure on 2026 October 17 is **0.781 magnitude** brighter than the matched October 21, 2025 frame in that replay. The M517 result is more sensitive to aperture size and the other reference dates in that filter are less informative about the long-term baseline.

ZTF records positive difference flux on 61 nights in the checked interval with its real-bogus score at least 0.65. On September 16, a ZTF detection **2.44 hours** after DECam measured **g = 19.773 ± 0.140 mag** in difference light. ZTF detections bracket the September 8 and October 17 image dates. DECam measures total aperture flux. The ZTF instrument independently corroborates that the source was active at that position around the DECam epochs. [ALeRCE ZTF light curve](https://api.alerce.online/ztf/v1/objects/ZTF20aahijqt/lightcurve)

## Scope and prior art

Gómez et al. included the object as a photometric tidal-disruption candidate. A published forced-photometry archive traces it through 2024 and its classification results prefer an active galactic nucleus. The checked exact-designation and position searches through 10 December 2026 found no quantitative DECam corroboration of the 2026 optical state. The independent archival measurements extend the known light history. The data acquired here leave the physical cause and any return to quiescence open. [Transient Name Server](https://www.wis-tns.org/object/2020bgf) · [Gómez et al.](https://arxiv.org/abs/2210.10810) · [Anilkumar et al.](https://academic.oup.com/mnras/advance-article/doi/10.1093/mnras/stag1973/8931754) · [Forced-photometry archive](https://zenodo.org/records/21628415)

## Confidence and open questions

The September comparisons use matched filters. The October result is aperture sensitive and uses a different band. The nature of the transient and whether the brightening repeats remain open.

## Reproduce

Retrieve the listed DECam Community Pipeline CCD images from the NOIRLab Archive and the listed ZTF positive-difference detections for ZTF20aahijqt. Compare matched-filter stellar-calibrated target aperture fluxes to the 2025 reference and repeat at three radii. The attachment lists the exact image names, reference and observing dates, and nearest ZTF candidates.

The attached tables record the derived measurements and comparisons.
