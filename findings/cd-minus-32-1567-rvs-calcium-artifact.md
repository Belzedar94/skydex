---
id: cd-minus-32-1567-rvs-calcium-artifact
name: Gaia’s velocity alignment creates an apparent calcium triplet in CD−32 1567
short_description: Restacking Gaia spectra at a measured ground velocity largely removes the apparent calcium triplet
claim: Combining the 51 public Gaia epoch spectra of CD−32 1567 using their assigned transit velocities recreates three apparent
  Ca II lines in its published mean spectrum. The lines largely vanish when the same fluxes are combined at the independently
  measured ground velocity.
claim_type: data-product interpretation
status: candidate
kind: hot-subdwarf
moving: false
discoverer: Anonymous
discovered_date: '2026-12-10'
viewer: sky-cutout
coords:
  ra_deg: 60.272323362750626
  dec_deg: -32.39612878539133
  epoch_mjd: 57936.375
identifiers:
- CD−32 1567
- EC 03591−3232
- GALEX J0401−3223
- Gaia DR4 4883474679951350656
summary_rows:
- label: Gaia transits used
  value: '51'
- label: Independent velocity
  value: +55.8 km/s
reproduce:
  files:
  - path: findings/code/cd-minus-32-1567-rvs-calcium-artifact/calcium.json
    label: Calcium
  data_inputs: Retrieve Gaia DR4 RVS epoch spectra and transit parameters for 4883474679951350656, match by transit ID, and
    retain the 51 non-emission observations with numeric velocities. Compare stacks at the assigned epoch velocities and at
    +55.8 km/s from the cited independent velocity table. Repeat with alternating transit sets and shuffle flux-to-velocity
    pairings. The attached derived central-depth test includes HD 185510 as a control.
credit:
  observed_by: Gaia DR4, Published hot-subdwarf follow-up spectroscopy
  measured_by: AI-assisted archival analysis
  found_by: Anonymous
data:
  survey: Gaia DR4, Published hot-subdwarf follow-up spectroscopy
  release: See the named releases and products in the evidence
  usage_rules: Includes derived measurements and citations to the original public archive data.
known_check:
  date: '2026-12-10'
  sources:
  - Gaia DR4 RVS data paper and exact epoch and mean products
  - Dawson 500 pc hot-subdwarf catalogue
  - Geier high-resolution spectroscopy
  - Németh et al. exact object radial-velocity table and photometry
  - SIMBAD and searches by Gaia, CD, EC and GALEX identifiers
  result: Gaia documents its velocity validity flag and how transit velocities enter spectral alignment. The checked sources
    did not reproduce or resolve the apparent triplet in the released mean spectrum of this exact object.
reported_to: not yet
images:
  fov_arcsec: 36
  survey: auto
---

## Evidence

**CD−32 1567 · EC 03591−3232 · GALEX J0401−3223 · Gaia DR4 4883474679951350656**
Evidence Rank 1 from Gaia epoch spectra and independent ground-based spectroscopy for a narrowly defined processing result.

## What changes when the spectra are aligned

The hot subdwarf CD−32 1567 shows apparent absorption at the Ca II triplet in its released Gaia mean RVS spectrum. A cool secondary could give such features. Gaia used a 6,750 K velocity template for this star, whose published FEROS and other atmospheric fits give about 28,000–30,500 K. Gaia flags its released radial velocity as invalid for template mismatch. Independent ground measurements from 14 visits give an average **+55.8 km/s** and **7.6 km/s** epoch scatter. [Gaia RVS data paper](https://arxiv.org/abs/2612.05093) · [High-resolution atmospheric analysis](https://www.aanda.org/articles/aa/pdf/2013/09/aa22057-13.pdf) · [Independent velocity table](https://arxiv.org/pdf/1504.03241#page=29)

Matching the public spectra and velocity data by Gaia transit ID recovers 51 usable epochs. The assigned transit velocities span **−997 to +946 km/s**. Their standard deviation is **566 km/s**. Aligning each spectrum with its assigned Gaia velocity recreates fitted apparent calcium depths of **8.9%, 15.0% and 16.2%** near zero in that stack’s wavelength frame. The same fluxes aligned at the independently measured ground velocity lose the triplet of this strength. In the original line-profile procedure the combined index drops from 7.87 to 1.77 on the conditional noise scale, even when the latter stack is searched over ±300 km/s. The two interleaved halves give the same qualitative result.

An independent local-continuum calculation, which masks the central calcium pixels before fitting the continuum, reproduces the change in both unweighted means and medians. Its mean central depressions are **4.9%, 10.7% and 10.5%** with the Gaia alignments, and **1.3%, 0.6% and 0.2%** with the independent ground alignment. These narrower-window measurements differ in definition from the fitted line-profile depths above. None of 499 random reassignments of Gaia velocities to different flux epochs matched the observed sum of the three depressions. This permutation check tests dependence on the original flux-to-velocity pairing. The subdwarf with a known cool companion, HD 185510, retains central depressions of roughly **12%, 13% and 20%** when aligned at its ground velocity. [HD 185510 control spectroscopy](https://ntrs.nasa.gov/api/citations/19950024045/downloads/19950024045.pdf#page=43)

## Interpretation and limits

The observed association of the Gaia shifts with the same pixels used to derive them is sufficient to recreate the apparent calcium features. At the independently constrained stellar velocity the case for strong ground-frame calcium disappears. A fainter or spectroscopically hidden companion remains possible. The result concerns one exact source. Gaia had already documented the general velocity failure and the option to recombine epoch spectra. The exact-source searches on 10 December 2026 found no prior report of this apparent triplet being reproduced and removed by changing the alignment. [Gaia processing documentation](https://arxiv.org/html/2612.05093)

## Confidence and open questions

The result explains the strong apparent triplet in these spectra. A fainter or spectroscopically hidden companion remains possible.

## Reproduce

Retrieve Gaia DR4 RVS epoch spectra and transit parameters for 4883474679951350656, match by transit ID, and retain the 51 non-emission observations with numeric velocities. Compare stacks at the assigned epoch velocities and at +55.8 km/s from the cited independent velocity table. Repeat with alternating transit sets and shuffle flux-to-velocity pairings. The attached derived central-depth test includes HD 185510 as a control.

The attached tables record the derived measurements and comparisons.
