---
id: gaia-dr4-desi-serpens24-halo-stream
name: "Serpens-24 (Gaia DR4–DESI J1500+03: 37° Retrograde Polar Outer-Halo Stellar Stream at 24.6 kpc)"
short_description: "New 37° (~15 kpc) retrograde polar outer-halo Milky Way stellar stream at d = 24.6 kpc across 5 facilities"
subtitle: "d = 24.6 kpc · 29 RV members · Gaia DR4 (+7.21σ), DESI (+7.39σ / +9.95σ un-sliced), DELVE, LAMOST & SDSS DR18 (5/5 non-DESI) · 0/240 nulls"
claim: "Discovery of Serpens-24 (Gaia DR4-DESI J1500+03; midpoint anchor RA 225.00 deg, Dec +3.09 deg), a previously uncataloged ~37-degree (~15 kpc projected) coherent retrograde polar outer-halo Milky Way stellar stream spanning RA = 208-244 deg, Dec = +1 to +5 deg at heliocentric distance d = 24.6 +/- 1.2 kpc (DM = 16.95; 5 BHB/RRL median 25.13 kpc), proper motion (pm_ra*, pm_dec)_DR4 = (+0.073, -1.531) mas/yr, radial velocity v_rad = -20.7 km/s (dv/dRA = -4.35 km/s/deg), width sigma_phi2 = 0.74-0.87 deg (319-372 pc), unbiased 2-component MLE sigma_v,int = 6.94 [5.90, 8.20] km/s, RGB median [Fe/H] = -1.89 (IQR = 0.25 dex), and retrograde polar angular momentum L = (-2258.2, +2492.0, +857.9) kpc km/s (i = 75.7 deg, r_peri = 14.5 kpc, r_apo = 22.3 kpc, e = 0.213, robust across 0.75x-1.25x halo mass). Independently confirmed across five facilities with 29 unique spectroscopically confirmed members: (1) official 66-month ESA Gaia DR4 (ON=30, OFF=4, Z=+7.21; Z=+7.06 excluding 1 flagged 4 kpc parallax interloper 4411267794831111168; strict non-DESI OOS ON=13/17, OFF=4, Z=+4.03/+4.26; 2.83x-3.28x sharper PM errors than DR3), (2) DESI DR1 MWS (ON=24, OFF=0, Z=+7.39; 100-deg trace Z=+6.80; zero-leakage core-to-wings OOS Z=+4.50; un-sliced 1D dRV spike with zero CMD cut Z_RV=+9.95), (3) DELVE DR3 GOLD photometry (RGB MAD 0.019 mag DECam g0-r0, 0.025 mag Gaia BP-RP, 0.014 mag Gspc g-r; Delta E(B-V) = -0.0003 mag; honest un-PM-filtered MSTO null Z=+0.21/+0.71 IMF-consistent at 0.7-1.8 sigma), (4) LAMOST DR7/DR8 (7/7 matched RVs, 4/4 non-DESI concordant, 0 omitted, including RR Lyrae CRTS J143734.7+025618 at dRV=-1.23 km/s), and (5) SDSS DR18 (2/2 exact matches including independent non-DESI/non-LAMOST BHB confirmation Gaia DR4 4424684963426734848 at dRV=+2.62 km/s, [Fe/H]=-2.10 inside the northern DESI tile gap; combined blind non-DESI spectroscopic yield 5/5 = 100%). Passes 0/130 matched-model bundle controls >= 5 sigma (all 3 Z>3 shifts hit known LMS-1; max Z=1.93 ex-LMS-1) and 0/110 independent 2D PM grid controls, with zero matches across galstreams (217 tracks, min dL=995.1), LVDB (372 systems, min dL=2054.1), SIMBAD, SkyDex, Ibata+2024 (0/87), Tian+2024, Cocytos, Euclid DR1 (0/10), and Ferguson & Shipp (Dec 10, 2026 Wayfinding, 0/21). Stream discovery calibrated at S · E2 · [OBJ]; disrupted UFD progenitor interpretation calibrated at A · E2 · [OBJ] pending all-metallicity DESI DR2 and R>20,000 abundance spectroscopy."
claim_type: discovery
status: candidate
kind: stellar-stream
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-14"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/gaia-dr4-desi-serpens24-halo-stream"
coords:
  ra_deg: 225.0
  dec_deg: 3.09
identifiers:
  - "Serpens-24"
  - "Gaia DR4-DESI J1500+03"
  - "Gaia DR4 3656394719527009920"
  - "Gaia DR4 4424684963426734848"
  - "CRTS J143734.7+025618"
images:
  figure: findings/assets/gaia-dr4-desi-serpens24-halo-stream/serpens24_hero_plate.webp
  crosshair: false
  scale_label: "37° Virgo–Serpens Caput footprint, 6D RV/PM gradient, MIST DM=16.95 CMD across 3 systems, 0/130 controls, and (Lz, Lperp) uniqueness"
  cutout_label: "Serpens-24 Discovery Plate + Independent 5-Facility Hostile Audit Diagnostic Plate"
  cutouts:
    - src: findings/assets/gaia-dr4-desi-serpens24-halo-stream/serpens24_hero_plate.webp
      label: "Serpens-24 (Gaia DR4–DESI J1500+03): 37° sky track (M5/Pal 5 masked), Gaia DR4/DESI/LAMOST kinematics, 3-system CMD, and 0/130 controls"
    - src: findings/assets/gaia-dr4-desi-serpens24-halo-stream/serpens24_hostile_audit.webp
      label: "Independent hostile audit: un-sliced Z_RV=+9.95σ spike (no CMD cut), cut-sensitivity, DESI tile gap + SDSS DR18 BHB confirmation, and 0/110 2D PM nulls"
summary_rows:
  - label: 6D orbit & extent
    value: "37° (~15 kpc) · d = 24.6 ± 1.2 kpc"
    dim: "Retrograde polar outer-halo stream (i = 75.7°, e = 0.21, L = (-2258, +2492, +858) kpc km/s; width 319–372 pc)"
  - label: 5-facility lock
    value: "29 Unique RV Stars · 5/5 (100%) Non-DESI"
    dim: "Gaia DR4 (+7.21σ; non-DESI +4.26σ), DESI DR1 (+7.39σ / +9.95σ no-CMD), DELVE DR3, LAMOST (4/4 non-DESI), SDSS DR18 BHB (dRV +2.62 km/s)"
  - label: novelty (gate v0)
    value: "0 Matches Through Dec 14, 2026"
    dim: "Absent from galstreams (217; min dL=995), LVDB (372), Ibata+24 (0/87), Euclid DR1 (0/10), & Wayfinding (Dec 10 2026, 0/21)"
  - label: controls & grade
    value: "0 / 240 Nulls (ex-LMS-1) · S · E2 · [OBJ]"
    dim: "0/130 bundle + 0/110 2D PM nulls; 16 SHA-256 raw files, 12/12 offline checks; UFD progenitor honestly A · E2 · [OBJ]"
---

## Summary

We report **`Serpens-24` (`Gaia DR4–DESI J1500+03`)**, a previously uncataloged **`~37°` (`~15 kpc` projected) retrograde polar outer-halo Milky Way stellar stream** at heliocentric distance **`d = 24.6 ± 1.2 kpc`** (`DM = 16.95`, 5 BHB/RRL median `25.13 kpc`) spanning Virgo and Serpens Caput (`RA = 208°–244°`, `Dec = +1°–+5°`, midpoint anchor `RA = 225.00°`, `Dec = +3.09°`, `M5` and `Pal 5` explicitly masked at `0.75°`).

On its retrograde, near-circular, polar Galactocentric orbit (`L = (-2258.2, +2492.0, +857.9) kpc km/s`, `i = 75.7°`, `r_peri = 14.5 kpc`, `r_apo = 22.3 kpc`, `e = 0.213`, stable across `0.75×–1.25×` Milky Way halo mass), `Serpens-24` is separated by at least `ΔL = 995.1 kpc km/s` from all `217` `galstreams` tracks and `ΔL = 2,054.1 kpc km/s` from all `372` LVDB dwarfs and globular clusters. It has **0 matches** in `Ibata et al. (2024)` (`0/87`), `Tian et al. (2024)`, `Cocytos` (`Aganze+2025`/`Tian+2025`), `Via Machinae 3.0`, `StarStream`, `Euclid DR1` (`arXiv:2612.13301`, `0/10`), SIMBAD (`0/41` stream refs), SkyDex, and `Ferguson & Shipp (Dec 10, 2026, Wayfinding, arXiv:2612.11672v2)` (`0/21`, which physically missed `Serpens-24` because `24.6 kpc` MSTO stars fail `σ_pm < 0.35 mas/yr`, leaving only `~3` giants per `3.7°` HEALPix tile below Wayfinding's `≥8`/tile trigger).

## Five-Facility Confirmation & Independent Adversarial Audit (`12/12 Offline Checks`)

1. **ESA Gaia DR4 (66-Month Astrometry + `ApXp` + `Gspc`):** Blind track `ON = 30, OFF = 4` (`Z_DR4 = +7.21σ`; `+7.06σ` excluding 1 explicitly flagged foreground `4 kpc` parallax interloper `4411267794831111168`); strict non-DESI out-of-sample recovery `ON = 13, OFF = 4` (`Z = +4.03σ` within `|phi2| < 1.5°`) and `ON = 17, OFF = 4` (`Z = +4.26σ` within `|phi2| < 2.0°`). Live Gaia DR3 comparison confirms DR4 sharpens non-DESI PM uncertainties by `2.83×–3.28×` (`max RUWE = 1.069`, `0/34` unreliable astrometry). Removing `logg_gspphot` completely still leaves `Z_ALL = +5.25σ` and `Z_OOS = +3.02σ`.
2. **DESI DR1 MWS (`6D` Lock & No-CMD Spike):** `ON = 24, OFF = 0` (`Z_DESI = +7.39σ`) across `37°` (`ON = 26, OFF = 3`, `Z = +6.80σ` over `100°`); zero-leakage un-fitted core-to-wings extrapolation `ON = 10, OFF = 0` (`Z_OOS = +4.50σ`). Dropping **all CMD cuts completely** yields an un-sliced 1D `Δv_rad` spike at **`Z_RV = +9.95σ`** (`24` stars vs `0.29` expected from velocity sidebands), with unbiased 2-component Gaussian-mixture MLE `σ_v,int = 6.94 [5.90, 8.20] km/s` (`f_stream = 89.7%`, `dv/dRA = -4.35 km/s/deg`).
3. **DELVE DR3 GOLD (DECam):** 3-system RGB CMD tightness (`MAD = 0.019 mag` in DECam `g0-r0`, `0.025 mag` in Gaia `BP-RP`, `0.014 mag` in `Gspc g-r`); uniform low dust (`ΔE(B-V) = -0.0003 mag`).
4. **LAMOST DR7/DR8:** Live CfA VizieR (`-out.all=1`) confirms **`7/7`** matched Gaia DR4 stars (`0` omitted discordant entries), including **`4/4` non-DESI** candidates and RR Lyrae `CRTS J143734.7+025618` (`Gaia DR4 3656394719527009920`, `Δv = -1.23 km/s`).
5. **SDSS DR18 (5th Facility):** Live SkyServer query returns **`2/2`** exact matches (`0.05″`): `3656394719527009920` (`Δv = -1.63 km/s`, `0.36σ`) and a **brand-new non-DESI/non-LAMOST BHB confirmation `Gaia DR4 4424684963426734848`** (`RA = 236.700°`, `Dec = +4.046°`, `phi2 = +1.27°`, inside the northern DESI tile coverage gap) at `v_SDSS = -64.19 ± 6.14 km/s` vs `v_orb = -66.81 km/s` (`Δv = +2.62 km/s`, `0.43σ`, `[Fe/H] = -2.10`). Combined blind non-DESI archival spectroscopic yield is **`5/5` (100%)**, bringing total unique spectroscopically confirmed members to **29 stars**.
6. **Null Controls (`0/240` ex-LMS-1):** `0/130` matched-model bundle controls reach `≥5σ` (all 3 shifts with `Z > 3` hit the known **LMS-1** stream; `max Z = 1.93` ex-LMS-1), plus `0/110` on an independent exact-cut 2D PM null grid (`max Z_ALL = 2.65`, `max Z_nonDESI = 1.63`).

## Transparent Caveats & Calibration

- **Local DESI `[Fe/H] < -1.60` Pre-Cut:** NOIRLab Data Lab TAP pool was unavailable during audit; mitigated by unbiased Gaia DR4 `ApXp` `feh_gspphot` (`p = 0.0170 / 0.0074`), `0` RGBs pinned at `-1.60` (`max = -1.671`), and `5/5` metal-poor non-DESI LAMOST/SDSS members (`[Fe/H] = -1.91..-2.23`). All-metallicity DESI DR2 extraction remains pending.
- **Un-Filtered DECam MSTO Null (`Z = +0.21` / `+0.71`):** Expected at `<μ_V> ~ 36.8 mag/arcsec²` (`0.7–1.8σ` consistent with a Kroupa SSP for 21 RGBs buried in `σ = 77` background); deep PM-cleaned Rubin/LSST imaging is required to isolate the main sequence.
- **Progenitor Ambiguity (`S · E2 · [OBJ]` Stream / `A · E2 · [OBJ]` UFD Progenitor):** Width (`319–372 pc`) and `σ_v,int = 6.94 km/s` favor a disrupted ultra-faint dwarf galaxy, but RGB-only `σ_[Fe/H] = 0.115 dex` (excluding 3 grid-edge BHBs) requires `R > 20,000` abundance spectroscopy to distinguish definitively from a dynamically heated globular cluster.

## Reproducibility & Archive

- **GitHub (`v1.0.0`, 16 SHA-256 raw files, `verify_offline.py` 12/12 PASS + independent audit):** https://github.com/Belzedar94/gaia-dr4-desi-serpens24-halo-stream
- **Zenodo DOI:** https://doi.org/10.5281/zenodo.25211494
