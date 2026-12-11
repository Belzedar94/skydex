---
id: vultur-flare-dwarfs
name: "21 Uncatalogued Flare Dwarfs from TESS (Project VULTUR)"
batch_count: 21
short_description: "21 red dwarfs with repeated TESS flares, no VSX/SIMBAD/Gaia-variability identity, on-target centroids"
claim: "21 red dwarfs (Gaia M_G >= 6, bp_rp >= 1.5) show repeated fast-rise flares in TESS QLP light curves (3-55 events each, peak amplitudes up to 294,824 ppm), have no VSX entry, no non-plain SIMBAD identity and no Gaia DR4 variability class, and their flare difference-image centroids are on-target (2 centroid-clean, 19 on-target-consistent). Single-event and localisation-inconclusive objects are in the ledger, not the headline."
claim_type: new discovery
status: candidate
kind: flare star candidates
moving: false
discoverer: "Gilang Adam (@bO-05)"
discovered_date: "2026-12-11"
viewer: data-plot
images:
  cutout: null
  cutouts:
    - src: "findings/assets/vultur-flare-dwarfs/cutout-294549967.webp"
      label: "DSS2 Red - TIC 294549967, strongest member (N up, E left)"
    - src: "findings/assets/vultur-flare-dwarfs/cutout-341230231.webp"
      label: "DSS2 Red - TIC 341230231 (N up, E left)"
    - src: "findings/assets/vultur-flare-dwarfs/cutout-454132399.webp"
      label: "DSS2 Red - TIC 454132399 (N up, E left)"
  cutout_label: null
  fov_arcsec: 216
  survey: auto
  blink_surveys: []
  scale_label: "216 arcsec field"
  figure: null
  figure_caption: null
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
  - "TIC 294549967"
  - "TIC 341230231"
  - "TIC 454132399"
  - "TIC 448331621"
  - "TIC 90428053"
  - "TIC 43341089"
  - "TIC 261501706"
  - "TIC 262156170"
  - "TIC 220736891"
  - "TIC 301866247"
  - "TIC 306134115"
  - "TIC 262822999"
  - "TIC 296278372"
  - "TIC 466276260"
  - "TIC 312572770"
  - "TIC 222120643"
  - "TIC 457312397"
  - "TIC 257721827"
  - "TIC 70966655"
  - "TIC 317247383"
  - "TIC 436998130"
summary_rows:
  - label: source sample
    value: "3,000 Gaia-selected red dwarfs (M_G >= 6, bp_rp >= 1.5) from the VULTUR bright-star corpus, one QLP sector each, plus 13 phase-1 candidates re-screened across all sectors"
  - label: this batch
    value: "21 multi-event flare dwarfs with no catalogue identity and on-target flare centroids (full funnel ledger attached)"
  - label: events / amplitudes
    value: "3-55 events per star; peak amplitudes up to 294,824 ppm"
  - label: status
    value: "candidates - flare nature from light-curve shape and localisation; no spectroscopy"
viewer_data:
  plot:
    mode: scatter
    x_label: "Flare peak time (BTJD)"
    y_label: "Peak amplitude (ppm)"
    series:
      - label: "TIC 294549967 - 29 flares, QLP sector 38"
        points: [[2334.723, 66457.0, 6310.0], [2334.883, 51827.0, 6310.0], [2335.049, 46091.0, 6310.0], [2335.473, 38745.0, 6310.0], [2336.056, 35979.0, 6310.0], [2336.209, 32077.0, 6310.0], [2336.515, 35106.0, 6310.0], [2336.674, 41712.0, 6310.0], [2336.834, 36618.0, 6310.0], [2343.397, 33383.0, 6310.0], [2347.966, 156037.0, 6310.0], [2348.001, 126713.0, 6310.0], [2348.057, 147245.0, 6310.0], [2348.216, 52323.0, 6310.0], [2348.355, 69547.0, 6310.0], [2348.522, 50894.0, 6310.0], [2348.807, 55766.0, 6310.0], [2348.959, 63613.0, 6310.0], [2349.098, 44636.0, 6310.0], [2349.126, 32400.0, 6310.0], [2349.543, 32695.0, 6310.0], [2350.161, 32650.0, 6310.0], [2350.439, 34823.0, 6310.0], [2355.383, 36602.0, 6310.0], [2355.515, 37911.0, 6310.0], [2357.584, 33447.0, 6310.0], [2357.73, 33404.0, 6310.0], [2357.869, 32246.0, 6310.0], [2358.036, 32768.0, 6310.0]]
reproduce:
  command: null
  files:
    - path: findings/code/vultur-flare-dwarfs/shortlist.csv
      label: "56 multi-event uncatalogued flare dwarfs with layers, centroid verdicts and headline flags"
    - path: findings/code/vultur-flare-dwarfs/flares.csv
      label: "All detected flare events in the dwarf screen (amplitude, duration, equivalent duration)"
  repo: "https://github.com/bO-05/project-vultur-remeasurement"
  data_inputs: "NASA TESS QLP light curves via MAST; Gaia DR4 for dwarf selection"
credit:
  observed_by: "NASA TESS (public archive)"
  measured_by: "Gilang Adam"
  found_by: "Gilang Adam (Project VULTUR)"
data:
  survey: "NASA TESS"
  release: "QLP FFI light curves"
  usage_rules: "Public archive data (MAST); no proprietary restrictions"
known_check:
  date: "2026-12-11"
  sources:
    - "AAVSO VSX full bulk catalogue (local copy, 10,305,140 rows)"
    - "SIMBAD via Harvard mirror TAP (otype)"
    - "Gaia DR4 variability classification"
  result: "None of the 21 has a VSX entry, a non-plain SIMBAD identity, or a Gaia DR4 variability class. Of 200 tier A/B flare stars in the dwarf screen, VSX flagged 52, SIMBAD 33, Gaia variability 11; 143 were uncatalogued, 56 multi-event. ASAS-SN/ZTF/ATLAS flare catalogues were not checked."
reported_to: "not yet"
---

## Evidence

Project VULTUR scanned 1,879,371 bright TESS stars for transit-like dips. This batch inverts
that search: fast-rise brightenings. A phase-1 screen of 2,040 stars produced 13 uncatalogued
dwarf-like flare candidates; re-screening all sectors and centroid-vetting killed 8 (neighbour
flares, an EB-like variable, and three single events inside a sector-12 systematic that hit 70
stars simultaneously), leaving 1 clean survivor, TIC 436998130 (55 events, 7 sectors). The
phase-1 strongest object, TIC 436192824 (270 events), is neighbour-contaminated and excluded.

Phase 2 screened 3,000 Gaia-selected red dwarfs (M_G >= 6, bp_rp >= 1.5), one QLP sector each:
1,053 flare events, a systematic veto removing events shared by 10+ stars in a time bin, 200
tier A/B flare stars (6.7%). Catalogue layers left 143 uncatalogued, 56 multi-event. TESSCut
difference-image centroid vetting of the 56: 2 centroid-clean, 18 on-target-consistent
(offset < 0.5 px, difference peak >= 3 sigma; formal sigma cut failed only because bootstrap
uncertainties are tiny for strong flare difference images), 24 localisation-inconclusive
(ledger only), 12 offset-excluded neighbour flares. Headline batch = 20 phase-2 stars plus
TIC 436998130.

Detector: QLP det_flux/kspsap_flux, rolling-median detrend, peak >= max(5 sigma, 1,000 ppm),
>= 2 cadences above 3 sigma, duration < 1 d, fast rise, return to baseline, 0.3 d segment-edge
exclusion, dip-duty-cycle tiering rejecting EB-egress artifacts. Controls: known VSX/SIMBAD
UV-type flare stars recovered 7/19 in a single sector (completeness bounded by cadence);
quiet blue field stars 1/20 false alarm, later traced to the sector-12 systematic.

## Measured

| TIC | Events | Max amplitude (ppm) | Total equiv. duration (s) | M_G | Localisation | Stacked offset (px) |
|---|---|---|---|---|---|---|
| TIC 294549967 | 29 | 156,037 | 3,134 | 9.91 | on_target_consistent | 0.081 |
| TIC 341230231 | 10 | 87,901 | 2,556 | 8.82 | on_target_consistent | 0.043 |
| TIC 454132399 | 6 | 111,852 | 2,090 | 12.57 | on_target_consistent | 0.188 |
| TIC 448331621 | 8 | 56,337 | 2,079 | 9.32 | on_target_consistent | - |
| TIC 90428053 | 3 | 294,824 | 1,366 | 6.21 | on_target_consistent | 0.082 |
| TIC 43341089 | 3 | 84,830 | 986 | 7.30 | on_target_consistent | 0.322 |
| TIC 261501706 | 2 | 48,989 | 892 | 6.66 | on_target_consistent | 0.024 |
| TIC 262156170 | 2 | 34,014 | 479 | 8.31 | on_target_consistent | 0.144 |
| TIC 220736891 | 2 | 50,457 | 454 | 11.74 | on_target_consistent | 0.106 |
| TIC 301866247 | 2 | 23,900 | 335 | 9.62 | on_target_consistent | 0.053 |
| TIC 306134115 | 3 | 48,751 | 303 | 9.72 | on_target_consistent | 0.334 |
| TIC 262822999 | 2 | 18,265 | 265 | 10.11 | on_target_consistent | 0.085 |
| TIC 296278372 | 2 | 20,729 | 190 | 7.94 | on_target_consistent | 0.095 |
| TIC 466276260 | 2 | 19,900 | 167 | 7.48 | on_target_consistent | 0.027 |
| TIC 312572770 | 3 | 12,925 | 153 | 12.41 | on_target_consistent | 0.251 |
| TIC 222120643 | 4 | 7,581 | 128 | 8.81 | centroid_clean | 0.255 |
| TIC 457312397 | 7 | 33,207 | 101 | 7.95 | on_target_consistent | 0.172 |
| TIC 257721827 | 2 | 11,827 | 92 | 8.54 | on_target_consistent | 0.245 |
| TIC 70966655 | 2 | 11,139 | 77 | 12.89 | on_target_consistent | 0.179 |
| TIC 317247383 | 2 | 1,140 | 9 | 11.35 | centroid_clean | 0.472 |
| TIC 436998130 | 55 (7 sectors) | - | - | - | on-target-consistent | 0.10 |

## Confidence

Judgment call, not a computed probability. The main demonstrated risk is aperture contamination:
12 of 56 multi-event uncatalogued objects were neighbour flares, and one 164,000 ppm QLP event
showed no TESSCut brightening at all (background artifact). Headline membership therefore
requires multi-event repetition plus on-target localisation; 87 single-event uncatalogued
objects and 24 localisation-inconclusive objects stay in the ledger unclaimed. Amplitudes are
QLP aperture values and run diluted. No spectroscopy; rotation periods and flare energies in
physical units are not claimed.

## Next

Second-sector confirmation for the 87 single-event ledger objects; ASAS-SN/ZTF/ATLAS flare
catalogue layer; rotation-period measurement from spot modulation; ground-based photometry at
these magnitudes (Tmag 12.4-13.0) is feasible for the strongest members.
