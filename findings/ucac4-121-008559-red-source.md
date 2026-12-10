---
id: ucac4-121-008559-red-source
name: An M dwarf dominates the red source in a published double-white-dwarf pair
short_description: Optical and infrared data show M-dwarf-dominated light in a published white dwarf pair
claim: The first-listed star in the previously labeled WD+WD pair Gaia 4659809928696442368 / 4659809928696442496 has matched
  optical and near-infrared photometry consistent with an M-dwarf-dominated source. The data favor a revision of the pair
  classification while allowing unresolved multiplicity.
claim_type: classification revision
status: candidate
kind: white-dwarf-pair-classification
moving: false
discoverer: Anonymous
discovered_date: '2026-12-10'
viewer: sky-cutout
coords:
  ra_deg: 87.76790806685867
  dec_deg: -65.99393341018379
  epoch_mjd: 57936.375
identifiers:
- UCAC4 121-008559
- Gaia DR4 4659809928696442368
- Gaia DR3 4659809928696442496
- OGLE LMC563.23.007643
- 2MASS J05510432-6559361
summary_rows:
- label: Red source color
  value: Gaia and 2MASS
- label: Revised interpretation
  value: M-dwarf-dominated light
reproduce:
  files:
  - path: findings/code/ucac4-121-008559-red-source/gaia-dr4-direct.csv
    label: Gaia dr4 direct
  data_inputs: Propagate the two Gaia positions to the 2MASS epoch. Match the 2MASS point source and use the quoted positional
    ellipse, profile flag and near-infrared colors. Place the red object on an absolute-magnitude and color diagram using
    the reported Gaia parallax.
credit:
  observed_by: Gaia DR4, 2MASS
  measured_by: AI-assisted archival analysis
  found_by: Anonymous
data:
  survey: Gaia DR4, 2MASS
  release: See the named releases and products in the evidence
  usage_rules: Includes derived measurements and citations to the original public archive data.
known_check:
  date: '2026-12-10'
  sources:
  - Rebassa-Mansergas et al. 2019 Table 2 and its explicit WD+WD labeling
  - Gaia DR3 GSP-Phot atmospheric parameters and Gaia DR4 exact source rows
  - SIMBAD aliases and exact literature checks, including Bogensberger et al. eROSITA variability association
  result: Gaia DR3 already gives an M-dwarf-like effective temperature. The explicit two-instrument reassessment of the published
    WD+WD classification was not found in checked reports. The earlier eROSITA positional association is known.
reported_to: not yet
images:
  fov_arcsec: 36
  survey: auto
---

## Evidence

**Photometric classification revision.** Gaia and 2MASS photometry favor an M dwarf as the dominant optical and infrared source in UCAC4 `121-008559` (Gaia `4659809928696442368`). It is the first-listed star in a pair that Rebassa-Mansergas et al. labeled WD+WD. The blue neighbor Gaia `4659809928696442496` remains consistent with a DA white dwarf. The red source may still contain an unresolved companion. [Original pair classification, Table 2](https://academic.oup.com/mnras/article/489/3/3990/5558257).

## Identify the infrared source

The 2MASS detection `J05510432−6559361` at epoch 1998.216 is 0.147″ from the red source's propagated Gaia DR4 position and 3.37″ from the blue source's propagated Gaia DR3 position. The 2MASS positional error ellipse is 0.13″ by 0.11″. 2MASS gives a single source profile and quality AAA. These measurements associate the near-infrared light primarily with the red star.

| Measurement | Red source | Empirical M3.5 V sequence |
| --- | ---: | ---: |
| Gaia BP−RP | 2.773 mag | 2.78 mag |
| Absolute Gaia G at nominal parallax | 10.868 mag | 10.87 mag |
| 2MASS J−Ks | 0.807 ± 0.032 mag | 0.827 mag |
| Absolute 2MASS J and Ks at nominal parallax | 7.934, 7.127 mag | 7.93, 7.10 mag |

The nominal Gaia DR4 parallax is 10.951 ± 0.255 mas and the red star’s RUWE is 10.97. This high RUWE motivates broad distance sensitivity rather than treating the formal parallax error as complete. Tested DA and DB synthetic photometry misses the observed optical and infrared color–magnitude regions even with parallax from 9.5 to 12.0 mas, generous extinction shifts and expanded photometry errors. The red source is consistent with the mid-M sequence. A resolved optical spectrum would establish the subtype and test unresolved multiplicity. [Empirical dwarf colors](https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt) · [Bergeron white-dwarf models](https://www.astro.umontreal.ca/~bergeron/CoolingModels/).

## What was already reported

The 2019 paper lists the red source first, from an earlier photometric WD sample, and assigns the second source’s WD nature from its color–magnitude position. Gaia DR3 already reports about 3,367 K and log g 4.60 for the red source, compatible with the M-dwarf interpretation. The apparent new result is the explicit reassessment of the published WD+WD classification using matched Gaia and 2MASS measurements. The 10 December 2026 exact-ID and alias checks found no earlier account of that comparison. [Original published classification](https://academic.oup.com/mnras/article/489/3/3990/5558257).

The variable eROSITA source near this pair was already reported. Its positional uncertainty includes competing optical counterparts. The optical and infrared classification comparison leaves the X-ray emitter and wide binding open.

## Confidence and open questions

An unresolved white dwarf or other companion remains possible. The identity of the nearby X-ray emitter is open.

## Reproduce

Propagate the two Gaia positions to the 2MASS epoch. Match the 2MASS point source and use the quoted positional ellipse, profile flag and near-infrared colors. Place the red object on an absolute-magnitude and color diagram using the reported Gaia parallax.

The attached tables record the derived measurements and comparisons.
