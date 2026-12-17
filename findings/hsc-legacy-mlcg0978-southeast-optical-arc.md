---
id: hsc-legacy-mlcg0978-southeast-optical-arc
name: "MLCG 0978 Southeast Optical Ridge: 103.32-Arcsec Curved LSB Feature in HSC + DECam"
short_description: "Uncataloged 103.32 arcsec curved optical ridge southeast of MLCG 0978 in Subaru HSC + DECam Legacy (A E2)"
subtitle: "Subaru HSC-SSP PDR3 + DECam Legacy DR10 (+ PS1 & SDSS recovery) · Primary A · E2 · [OBJ] (Tidal ID B · E1)"
claim: "Maps a previously uncataloged 103.32-arcsec curved low-surface-brightness optical ridge southeast of compact galaxy group MLCG 0978 (PGC 045785, PGC 1139156, PGC 1138789 / SGA 1428122; group z = 0.0414; arc midpoint ICRS RA = 197.902074 deg, Dec = -0.632708 deg) across two independent deep surveys: Subaru HSC-SSP PDR3 (g, r, z = 28.345, 27.431, 26.777 AB mag/arcsec^2; r local sky ratio 14.24) and DECam Legacy DR10 (g, r, z = 27.962, 27.150, 26.255 AB mag/arcsec^2; r local sky ratio 7.06). Across all 11/11 usable masked sectors along the 103.32-arcsec path, both cameras show positive g and r excess with matching r crest offsets (+2.24 vs +2.19 arcsec; 0/132 displaced sky controls pass at +/-14 arcsec flanks; 11/11 sectors stay positive at +/-18 and +/-19 arcsec with 0/126 controls passing, though the nominal 28.0 mag/arcsec^2 score floor is crossed at +/-18 arcsec). Independent fixed-aperture checks also recover excess light in Pan-STARRS1 i (4.17 control SDs, 0/113) and SDSS DR17 (g+r)/2 (3.31 control SDs, 0/132). Crediting Weston et al. (2017) for the northern interacting pair (nyu78074/nyu78075) and the cropped Legacy DR5 gallery image, priority is strictly limited to this masked southeast track. Because the diffuse light has no direct spectroscopic redshift and external Legacy DR10 i gives r-i = 0.285 mag near the Roman+2019 cirrus divider (0.289 mag) alongside an empirical AllWISE W3 non-detection (-0.038 vs -0.042 DN control median), the optical ridge geometry is certified A E2 [OBJ] while tidal association with MLCG 0978 (84.24 kpc projected if at z = 0.0414) remains conditional at B E1 [OBJ]."
claim_type: new discovery
status: candidate
kind: extragalactic-tidal-features
hunt: extragalactic-tidal-features
uat:
  - "Tidal tails"
  - "Galaxy interactions"
  - "Low surface brightness galaxies"
  - "Compact galaxy groups"
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-17"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/hsc-legacy-mlcg0978-southeast-optical-arc"
coords:
  ra_deg: 197.902074
  dec_deg: -0.632708
identifiers:
  - "MLCG 0978"
  - "SDSSCGB 00543"
  - "PGC 1138789"
  - "SGA 1428122"
  - "PGC 045785"
  - "PGC 1139156"
images:
  figure: "findings/assets/hsc-legacy-mlcg0978-southeast-optical-arc/fig1_mlcg0978_optical_ridge.webp"
---

## Executive Summaries

**For astronomers:** Using Subaru HSC-SSP PDR3 and DECam Legacy DR10 coadds, we map a previously uncataloged `103.32"` curved low-surface-brightness optical ridge southeast of the `z = 0.0414` compact group MLCG 0978 (`r = 27.43` and `27.15 AB mag/arcsec^2`; `11/11` source-masked sectors positive in `g` and `r` in both cameras; `0/132` displaced sky controls passing; matching `r` crest offsets `+2.24"` vs `+2.19"`), corroborated by fixed-aperture recovery in Pan-STARRS1 `i` (`4.17` local control SDs, `0/113`) and SDSS DR17 (`3.31` SDs, `0/132`). Because the diffuse light lacks a direct spectroscopic redshift and foreground Galactic cirrus remains unresolved (`Legacy r-i = 0.285` vs the `0.289` Roman+2019 divider; empirical AllWISE W3 `-0.038` vs `-0.042 DN`), we certify the optical ridge measurement at `A · E2 · [OBJ]` while keeping its physical tidal-stream identification (`84.24 kpc` if at MLCG 0978's distance) conditional at `B · E1 · [OBJ]`.

**Plain-language summary:** Deep sky images from two major telescopes in Hawaii (Subaru) and Chile (DECam) independently reveal a faint, sweeping 103-arcsecond ribbon of light curving away from a tight trio of galaxies called MLCG 0978, roughly 580 million light-years away. If this previously uncataloged arc is physically attached to the group, it stretches ~275,000 light-years across space (almost three times wider than the Milky Way), making it a prime candidate for a giant stellar tidal stream awaiting a confirming spectrum.

## Introduction and Prior Art

Addressing Song Huang's `extragalactic-tidal-features` hunt, we screened compact galaxy groups with dual HSC-SSP and Legacy DR10 coverage. MLCG 0978 (`SDSSCGB 00543`, `PGC1139156_GROUP`, `z = 0.0414`) links `PGC 045785`, `PGC 1139156`, and southern member `PGC 1138789` (`SGA 1428122`, SDSS `z = 0.04128`). Weston et al. (2017, MNRAS 464, 3882) previously classified the northern pair (`nyu78074/nyu78075`) as a Type I interacting pair, and the Legacy DR5 gallery displays a cropped image of the three galaxies that cuts off the outer southeast track. Live searches across SIMBAD, NED, arXiv, Zenodo, First Light, VizieR tidal catalogs (Atkinson, Nair & Abraham, Arp, Ren, MATLAS), and all SkyDex findings and open PRs find no prior identification of this specific `103.32"` southeast optical ridge; we claim no first evidence of interaction in the group as a whole.

## Methods and Results

Starting from the southern SDSS fibre at `(197.884610, -0.620382)` deg, we sample the curved track `E = 158 - 148 cos(a)`, `S = -69 + 148 sin(a)` (`a = 30-70 deg`; midpoint `197.902074, -0.632708` deg; length `103.32"`) on resampled `0.262"/px` `grz` coadds from HSC-SSP PDR3 and Legacy DR10 after transferring HSC counts to Legacy nanomaggies via 13 field stars and masking compact sources (`19.25%` of field; sector 10 excluded at `0.25%` coverage).

| Flank Setting | Paired Positive Sectors | Lower Camera `(g+r)/2` Score (`nMgy/arcsec^2`) | Above `28.0` Floor | Passing Controls | Max Control Score |
|---|---:|---:|---|---:|---:|
| `+/-10"` | 11/11 | 0.007820 | Yes | 0/134 | 0.001117 |
| **`+/-14"` (sealed)** | **11/11** | **0.007616** | **Yes** | **0/132** | **0.001616** |
| `+/-18"` | 11/11 | 0.005638 | No | 0/126 | 0.001317 |
| `+/-19"` | 11/11 | 0.005233 | No | 0/126 | 0.001249 |

Both cameras peak at the same transverse offset (`+2.24"` HSC vs `+2.19"` Legacy, observed `r` FWHM `4.49"` vs `6.48"`), and Tractor source models contribute only `0.00019` of the `0.01411 nMgy/arcsec^2` native Legacy `r` ridge. No Gaia star brighter than `G = 17` lies within `41.9"` of the curvature center, ruling out a bright-star halo. Moving sky flanks outward to `+/-18"` preserves `11/11` positive sectors (`0/126` controls) while lowering the score below the nominal `0.006310` (`28.0 mag/arcsec^2`) floor, demonstrating that the excess is robust while the exact surface-brightness threshold depends on background choice.

## Discussion and Next Test

No spectroscopic fibre intersects the diffuse ridge (the nearest DESI `z = 1.29` object lies beyond the `70 deg` endpoint). AllWISE W3 shows no infrared excess (`-0.038 DN` vs `-0.042 DN` control median, `65/132` higher, uncalibrated empirically), while external Legacy DR10 `i` gives `r-i = 0.285` (`[0.059, 0.342]` bootstrap) right on the `0.289` Roman+2019 cirrus divider, leaving faint foreground dust unresolved. Deep optical spectroscopy targeting clean sectors along the ridge (testing stellar absorption near `z ~ 0.0414`) or high-resolution dust mapping will settle whether this `103.32"` arc is an `84.24 kpc` tidal stream of MLCG 0978. Archived in the linked GitHub `v1.0.0` release.
