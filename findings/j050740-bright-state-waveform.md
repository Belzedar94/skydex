---
id: j050740-bright-state-waveform
name: The orbital light curve of 2CXO J050740.7−091337 changed in its November 2026 bright state
short_description: Space and ground photometry trace a changed optical waveform during a polar’s bright state
claim: The magnetic cataclysmic variable's 140.3211-minute optical waveform changed between adjacent October and November
  2026 TESS sectors. Contemporaneous bright-state ZTF measurements independently favor the November TESS waveform.
claim_type: state-change measurement
status: candidate
kind: magnetic-cataclysmic-variable
moving: false
discoverer: Anonymous
discovered_date: '2026-12-10'
viewer: sky-cutout
coords:
  ra_deg: 76.91989134203135
  dec_deg: -9.227150350392671
  epoch_mjd: 57936.375
identifiers:
- 2CXO J050740.7−091337
- 5XMM J050740.6−091338
- ZTF19abttqmi
- Gaia DR3 3182850042290304768
summary_rows:
- label: Orbital clock
  value: 140.3211 min
- label: Harmonic phase change
  value: 0.394 ± 0.066 cycles
reproduce:
  files:
  - path: findings/code/j050740-bright-state-waveform/tess-state.json
    label: Tess state
  - path: findings/code/j050740-bright-state-waveform/ztf-free-phase.json
    label: Ztf free phase
  data_inputs: Use native TESS pixels for sectors 109 and 110 and public ZTF photometry of ZTF19abttqmi. Hold the orbital
    frequency fixed and compare normalized waveform shape, including harmonic phase. Test both TESS templates on the independent
    bright-state ZTF nights while fitting a free phase offset.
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
  - Galiullin et al. 2026 optical and X-ray characterization
  - SIMBAD and archive alias lookups
  - SkyDex public findings
  - Exact alias and waveform searches
  result: The object, orbital period, double-peaked modulation and generic high and low states were published. The specific
    October–November 2026 waveform change and agreement with contemporaneous bright-state ZTF data were not found in the records
    checked.
reported_to: not yet
images:
  fov_arcsec: 36
  survey: auto
---

## Evidence

**2CXO J050740.7−091337 · ZTF19abttqmi · 5XMM J050740.6−091338 · Gaia DR3 3182850042290304768**
ICRS target position 76.919889°, −9.227152°. Published distance 489 ± 37 pc. Evidence Rank 1 from independent TESS and ZTF optical photometry.

## Main result

The known magnetic cataclysmic variable changed the shape of its 140.3211-minute orbital modulation between adjacent October and November 2026 TESS sectors. Independent ZTF measurements during the November optical bright state favor the contemporaneous TESS waveform even when either model is allowed a global phase shift. The data support a state-associated change in the optical light curve. The accretion geometry and exact onset remain open. [Published identification and period](https://arxiv.org/html/2605.04179v1) · [ZTF light curve](https://alerce.online/object/ZTF19abttqmi)

## Measurements

- At the published frequency and its first harmonic, the relative phase `φ(2f) − 2φ(f)` changes from +0.161 ± 0.060 cycles in TESS sector 109 to −0.445 ± 0.027 cycles in sector 110. The wrapped difference is 0.394 ± 0.066 cycles with one-day uncertainty blocks. Alternate apertures give 0.393–0.447 cycles. Using blocks up to four days gives uncertainty of 0.065–0.079 cycles. Separate halves of each sector support the sector-level pattern.
- The nearest comparably bright blending concern is a star 22.56″ from the target. During sector 110, the first-harmonic amplitude in the target pixel is 0.537 ± 0.026 electrons/s, compared with 0.052 ± 0.018 electrons/s on the neighbor pixel. A target-facing aperture excludes pixels closer to the neighbor. TESS changed cameras between the sectors, so the aperture-dependent amplitude is secondary to the phase measurement and the ZTF comparison.
- In sector 110, 28 ZTF detections are within 0.354″ of the target and 27 have positive difference flux. The first is g = 18.219 on 2 November 2026. A fit to the 27 positive detections on 13 nights gives harmonic phases of −0.059 ± 0.021 and +0.460 ± 0.036 cycles, compared with −0.054 ± 0.014 and +0.448 ± 0.006 for simultaneous TESS. The earlier sector has nine difference-flux upper limits concentrated late in the observing window. ZTF alerts do not supply a complete calibrated early light curve.

With separate passband offsets, one linear trend and two fitted nonnegative harmonic amplitudes, the ZTF fit favors the contemporary TESS template. Allowing a different global phase shift for each template yields weighted χ² of 13.88 for November and 26.42 for October. Leaving one night out at a time gives aggregate prediction loss of 30.63 and 50.36, respectively. November wins on 9 of 13 held-out nights. Without fitting a global shift it wins on 10 of 13. The ordering holds for error floors of 0.10, 0.20 and 0.40 magnitude. These are conditional comparisons of two measured templates.

## Prior work and limitations

Galiullin et al. already established the magnetic CV, likely polar interpretation, double-peaked orbital modulation and generic bright states. They reported insufficient high-state ZTF sampling for a reliable period search. The November 2026 measurements postdate that study. The exact October–November waveform comparison was absent from the alias and archive checks completed on 10 December 2026. This is one observed transition. An accretion-pole switch, recurring waveform law and a second independent period remain unverified. [Galiullin et al. 2026](https://arxiv.org/html/2605.04179v1)

## Confidence and open questions

The waveform changes with state. The specific accretion geometry and pole behavior remain open.

## Reproduce

Use native TESS pixels for sectors 109 and 110 and public ZTF photometry of ZTF19abttqmi. Hold the orbital frequency fixed and compare normalized waveform shape, including harmonic phase. Test both TESS templates on the independent bright-state ZTF nights while fitting a free phase offset.

The attached tables record the derived measurements and comparisons.

[MAST TESScut](https://mast.stsci.edu/tesscut/)
