---
id: wd-1126-222-later-brightening-source
name: Later TESS brightenings near WD 1126−222 come from its M-dwarf companion
short_description: Later brightenings near a white dwarf localize to its resolved M-dwarf companion
claim: The published 2023 and 2025 TESS aperture brightenings localize to the resolved M-dwarf companion of WD 1126−222. A
  separate ZTF event in April 2024 independently verifies brightening at the same M dwarf.
claim_type: source attribution
status: candidate
kind: white-dwarf-companion-variable
moving: false
discoverer: Anonymous
discovered_date: '2026-12-10'
viewer: sky-cutout
coords:
  ra_deg: 172.2950750348057
  dec_deg: -22.56446229449026
  epoch_mjd: 57936.375
identifiers:
- WD 1126−222
- TIC 219442838
- Gaia DR4 3541237717085787008
- TIC 219439154
- Gaia DR4 3541237717085786880
- 2MASS J11291106−2233513
- ZTF21aaaiaus
summary_rows:
- label: TESS events localized
  value: 3 in 2023 and 2025
- label: Separate resolved ZTF event
  value: 20 April 2024
reproduce:
  files:
  - path: findings/code/wd-1126-222-later-brightening-source/independent-results.json
    label: Independent results
  - path: findings/code/wd-1126-222-later-brightening-source/prf-localization-results.json
    label: Prf localization results
  data_inputs: Retrieve TESS target pixels for the cited Sectors 63 and 90 and the original ZTF science and difference stamps
    for the April 2024 event. Propagate both Gaia positions, fit the official detector response in each fixed event window,
    and compare images with source injections and bracketing ZTF photometry.
credit:
  observed_by: TESS, Zwicky Transient Facility
  measured_by: AI-assisted archival analysis
  found_by: Anonymous
data:
  survey: TESS, Zwicky Transient Facility
  release: See the named releases and products in the evidence
  usage_rules: Includes derived measurements and citations to the original public archive data.
known_check:
  date: '2026-12-10'
  sources:
  - Bognár et al. 2020 prior companion attribution
  - Raddi et al. 2025 wide-pair record
  - Bognár and Sódor 2026 event windows
  - Public ZTF alert and SkyDex exact aliases
  result: The pair and 2019 activity were known. The reviewed records did not assign the reported 2023 and 2025 events to
    the M dwarf or document the independent resolved 2024 brightening analysis.
reported_to: not yet
images:
  fov_arcsec: 36
  survey: auto
---

## Evidence

**WD 1126−222 · TIC 219442838 · Gaia DR4 3541237717085787008**
**M-dwarf companion TIC 219439154 · Gaia DR4 3541237717085786880 · 2MASS J11291106−2233513**
Evidence Rank 1 for the recurring brightening source using independent TESS and ZTF imaging. The ZTF event occurred at a separate epoch.

## Main result

Three published brightenings in the WD 1126−222 TESS aperture in 2023 and 2025 localize to the known M-dwarf companion, about 10.1″ away. An independent ZTF exposure on 20 April 2024 resolves a brightening at the same M dwarf. The later TESS events were published with their source unresolved. Earlier 2019 activity had already been attributed to the M dwarf. [Published TESS event list](https://arxiv.org/abs/2610.38798)

## TESS measurements

The event windows were fixed to the published dates. Difference images were fitted with official detector-specific TESS point response functions, with Gaia positions propagated to the exposure and a calibration from the quiescent field. For each of the three later events, all 16 equal-amplitude off-event injections recovered the correct component. Alternative timing windows, pointing corrections and two temporal halves favor the same position. The χ² values are conditional model comparisons and depend on interpixel covariance.

| TESS event peak in BTJD | Fitted offset from M dwarf | Fitted offset from white dwarf | χ² preference for M dwarf |
| --- | ---: | ---: | ---: |
| 3018.921 | 0.86″ | 9.35″ | 1,457 |
| 3028.561 | 1.52″ | 10.97″ | 42 |
| 3756.060 | 1.24″ | 9.20″ | 234 |

Across the early and late halves, the fitted sources move 0.68–2.49″, compared with 13.53″ for a published moving-asteroid control. SkyBoT recovered that control. Two later searches returned blank responses, leaving ephemeris coverage incomplete. The 2019 event with less stable localization is outside the new three-event claim.

## Independent ZTF detection

The 30-second ZTF r-band alert on 20 April 2024 lies 0.277″ from the propagated M-dwarf position and 10.293″ from the white dwarf. The original science and difference stamps contain a positive pointlike core, while a weak comparison detection shows an elongated positive–negative residual. Forced difference flux on the event is 4.31–4.45 times the values two days before and after the event. The broker flagged the automatic reference association as dubious, so the narrow conclusion rests on original stamp morphology, the difference centroid and the forced-flux comparison. The observation establishes an additional brightening at that member. Duration, color and emission mechanism remain unresolved. [ZTF alert record](https://alerce.online/object/ZTF21aaaiaus)

## Prior work

Bognár et al. attributed two 2019 brightenings to the M dwarf. Raddi et al. documented the wide pair. Bognár and Sódor reported the later brightenings and identified blending as a limitation. Exact aliases and time searches, including SkyDex, found no earlier assignment of the three 2023 and 2025 events or public analysis linking the 2024 ZTF brightening to that member as of 10 December 2026. ASAS-SN and the usable ZTF series offer no simultaneous observation of the three TESS events. [2019 event identification](https://www.aanda.org/articles/aa/pdf/2020/06/aa37470-20.pdf#page=18) · [Published wide pair](https://www.aanda.org/articles/aa/pdf/2025/03/aa52135-24.pdf#page=16) · [Later TESS study](https://arxiv.org/abs/2610.38798)

## Confidence and open questions

The 2019 M-dwarf attribution was already published. This result identifies the source of the later events and one distinct ZTF brightening.

## Reproduce

Retrieve TESS target pixels for the cited Sectors 63 and 90 and the original ZTF science and difference stamps for the April 2024 event. Propagate both Gaia positions, fit the official detector response in each fixed event window, and compare images with source injections and bracketing ZTF photometry.

The attached tables record the derived measurements and comparisons.
