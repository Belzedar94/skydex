---
id: fermi-4fgl-dr4-antistar-candidates
name: 15 Antistar Candidates in Fermi-LAT 4FGL-DR4 (hypothesis-level)
batch_count: 15
short_description: "Hypothesis-level: 15 faint gamma-ray sources not yet ruled out as antistars, most likely ordinary"
subtitle: "Update of Dupourqué et al. 2021 on 4FGL-DR4 · none identified as an antistar · weaker evidence than a standard candidate"
claim: "Hypothesis-level candidates only: 15 unassociated 4FGL-DR4 sources pass the antistar selection of Dupourqué, Tibaldo & von Ballmoos (2021) and no catalog-level test excludes the antistar hypothesis; none is identified as an antistar, and in dedicated 18-year likelihood fits none meets all the criteria set in advance."
claim_type: "candidate list update (hypothesis-level)"
status: candidate
kind: antistar-candidates
moving: false
discoverer: "Paul Barbaste (@Paulhb7)"
discovered_date: "2026-10-20"
viewer: data-plot
identifiers:
- "4FGL J1758.0-0725"
- "4FGL J1913.4-2652"
- "4FGL J0540.9+5046"
- "4FGL J0903.9-2735"
- "4FGL J0845.9+6822"
- "4FGL J1318.8+2534"
- "4FGL J0937.6-3358"
- "4FGL J2312.4+8253"
- "4FGL J1710.8+1135"
- "4FGL J1853.4-1605"
- "4FGL J2014.5-1841"
- "4FGL J1751.1+0109"
- "4FGL J0532.6+3358"
- "4FGL J0708.8-3121"
- "4FGL J1554.4-2759"
summary_rows:
- label: evidence level
  value: "hypothesis-level, below a standard candidate"
  dim: "none identified as an antistar"
- label: selected in 4FGL-DR4
  value: "38 sources pass the 2021 selection"
  dim: "15 compatible · 19 weakened · 4 excluded"
- label: selection control
  value: "recovers exactly the 14 candidates of the 2021 paper on 4FGL-DR2"
  dim: "same cuts, gll_psc_v27"
- label: after DR4 (2022-08 to 2026-10)
  value: "8 of 15 detected again"
  dim: "about 9 expected if all 15 were real"
- label: dedicated 18-year fits
  value: "no source meets all pre-set criteria"
  dim: "12 of 15 refitted, two interstellar models"
viewer_data:
  export_pill: "15 hypothesis-level antistar candidates · Fermi-LAT 4FGL-DR4"
  plot:
    mode: scatter
    title: "The 38 4FGL-DR4 sources that pass the 2021 antistar selection, in Galactic coordinates"
    x_label: "Galactic longitude l (deg)"
    y_label: "Galactic latitude b (deg)"
    y_ref: 0
    series:
    - label: "15 compatible (no catalog-level test excludes the hypothesis)"
      color: "#d4a24c"
      style: points
      points: [[20.132,8.322],[10.674,-16.39],[160.735,10.537],[253.398,12.693],[146.349,35.52],[20.238,83.656],[263.261,13.575],[119.758,20.639],[32.229,27.528],[18.754,-7.697],[24.461,-26.446],[26.986,13.925],[174.26,0.358],[242.993,-10.351],[345.081,19.539]]
    - label: "19 weakened"
      color: "#6b7280"
      style: points
      points: [[257.385,-28.663],[137.755,-69.119],[28.933,13.441],[178.822,26.615],[333.833,-10.54],[51.529,18.614],[119.162,54.669],[330.121,-5.241],[295.017,26.671],[93.216,48.082],[25.868,11.109],[339.767,-55.033],[12.306,-33.352],[252.754,48.755],[333.956,-8.789],[164.075,11.044],[127.394,57.076],[35.838,-71.691],[337.754,-69.076]]
    - label: "4 excluded"
      color: "#9ca3af"
      style: points
      points: [[217.362,19.758],[110.915,-36.725],[7.718,-13.843],[220.57,-11.055]]
reproduce:
  command: null
  files:
  - path: findings/code/fermi-4fgl-dr4-antistar-candidates/dr4_candidates_verdicts.csv
    label: "The 38 selected DR4 sources: position, significance, flux, TS above 1 GeV, spectral fits, variability, verdict and reasons (CC BY 4.0)"
  - path: findings/code/fermi-4fgl-dr4-antistar-candidates/dedicated_18yr_fits.md
    label: "Dedicated 18-year likelihood fits of the compatible sources against pre-set criteria: none meets them all"
  repo: null
  data_inputs: "Public Fermi Science Support Center files: 4FGL DR1-DR4 (gll_psc_v22, v27, v31, v35), FL16Y (gll_psc_v41), detection-threshold maps, LAT photon and spacecraft files; CDS sensitivity map J/other/PhRvD/103.H3016."
credit:
  observed_by: "Fermi-LAT collaboration (4FGL catalogs and LAT data)"
  measured_by: "Paul Barbaste (H Company)"
  found_by: "Selection of Dupourqué, Tibaldo & von Ballmoos (2021), applied to 4FGL-DR4 by Paul Barbaste (H Company)"
data:
  survey: "Fermi-LAT"
  release: "4FGL-DR4 (gll_psc_v35); also DR1, DR2, DR3 and FL16Y"
  usage_rules: "Public Fermi-LAT data. Result files attached under CC BY 4.0."
known_check:
  date: "2026-10-23"
  sources:
  - "Within each 95% error ellipse: ATNF pulsar catalog 2.9.0 and the public LAT pulsar list"
  - "Radio: NVSS, SUMSS, RACS-low/mid, TGSS; X-ray: eRASS1, 2RXS, 2SXPS, 4XMM"
  - "WISE blazar candidates (WIBRaLS2, KDEBLLACS); short-period optical variables (ZTF, Gaia DR3); Gaia DR3 stars within 100 pc; SIMBAD"
  - "Literature and published radio pulsar-search target lists for the 8 sources detected after DR4"
  result: "No pulsar and no identification in the ellipses. No published DR3/DR4 update of the 2021 antistar search was found (prior-art check 2026-10-20). J0708.8-3121 was searched for pulsations by the MWA without detection."
reported_to: "not yet (research note drafted)"
---

**Read this first.** These candidates do not carry the same weight as a standard Skydex candidate. "Compatible" only means that no catalog-level test excludes the antistar hypothesis. That filter is weak: soft, faint blazars of known class also pass it. In dedicated 18-year fits, none of the 15 meets all the criteria set in advance. The project's own conclusion is that most of these faint, soft sources are probably unidentified pulsars or blazars, or structure in the interstellar emission.

## Evidence
**Selection.** Point-like, unassociated 4FGL sources (CLASS1 and CLASS2 empty), summed TS of the SED bands above 1 GeV ≤ 9, flags 1–6 clear. On 4FGL-DR2 this returns exactly the 14 candidates of Dupourqué, Tibaldo & von Ballmoos (2021, PRD 103, 083016). On 4FGL-DR4 it returns 38 sources: 15 compatible, 19 weakened, 4 excluded.

**Catalog-level vetting.** Each source's eight band fluxes were fitted with the gamma-ray spectrum of proton-antiproton annihilation at rest and with a power law, and the catalog variability index was used. Counterparts were searched inside each 95% ellipse (see `known_check`). Gaia DR3 stars within 100 pc: 49 found in the ellipses against 62 expected by chance. Every apparently steep radio index comes from sources resolved in RACS-mid and undetected by TGSS: no steep compact radio source. 115 short-period optical variables, none with an X-ray counterpart.

**Out-of-sample test.** LAT data taken after the DR4 period (2022 August 2 to 2026 October 20), criteria fixed before the analysis (TS ≥ 4 and a flux consistent with DR4 within 2σ). Eight of the 15 meet them. These criteria keep about 60% of real steady sources, so about 9 survivors are expected if all 15 were real; the summed TS (88) matches the expectation (84). J0903.9-2735, J1318.8+2534 (TS = 0) and J1758.0-0725 (TS = 0.6) are the exceptions; all three were first catalogued in DR4.

**Dedicated 18-year fits.** 12 of the 15 were refitted on 2008 August to 2026 October with two interstellar emission models, against criteria set in advance. No source meets all criteria. The closest, J1710.8+1135 (already a 2021 candidate), keeps a compatible spectrum and a steady light curve but lies on an excess about 4° wide whose spectrum peaks at 0.6–0.8 GeV, like π0 emission from gas; with that excess modelled, the point source falls to TS = 14–21, below the TS ≥ 36 threshold. Details in `dedicated_18yr_fits.md`.

## Measured
4FGL-DR4 catalog values (position, significance, energy flux 0.1–100 GeV, band fluxes, variability index) and, for 12 sources, 18-year likelihood fit results (TS, TS above 1 GeV, TS_ext, ΔAIC between the annihilation template and the best other spectrum, TS after DR4).

## Inferred
Nothing about the nature of any source is inferred. The antistar hypothesis is not excluded at catalog level; it is not supported either.

## Confidence
Judgment call, not computed, with a low prior. Most likely ordinary sources (unidentified pulsars or blazars, or interstellar-emission structure). The Fermi-LAT collaboration's study of soft Galactic unassociated sources (Acero et al. 2026, ApJ 1006, 188) finds a diffuse origin plausible without excluding a new source class. This entry records a candidate list and a bounded result, not a detection.

## Left out
- The 19 weakened and 4 excluded DR4 sources (in the attached CSV, with reasons).
- J1318.8+2534, J1853.4-1605 and J2312.4+8253 were not refitted in the dedicated 18-year analysis.
- Six sources that pass the selection for the first time in the 16-year list FL16Y are not included; they are still being examined.
- The upper limits on a primordial antistar halo population are not reported here.

## Open questions
- Is any of these sources anything other than an ordinary pulsar, blazar or diffuse-emission structure? Pulsation searches (radio or gamma-ray timing) and deeper multiwavelength counterparts are the obvious tests.
- For J1710.8+1135: does the point source survive a better model of the surrounding few-degree excess?
- The host-star test (Gaia stars able to produce the flux by accretion) is inconclusive because radial velocities are unknown; radial-velocity follow-up of the listed stars could tighten it.

## Reproduce
The attached CSV and fit summary come from the project repository "Antistar candidates in the Fermi-LAT 14-year source catalog (4FGL-DR4)", version 1.0.0 (2026-11-02). Inputs are the public Fermi-LAT catalogs and data listed in `reproduce.data_inputs`.

## Corrections
