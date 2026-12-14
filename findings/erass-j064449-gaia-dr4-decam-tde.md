---
id: erass-j064449-gaia-dr4-decam-tde
name: "1eRASS J064449.4-603704 (Pre-eROSITA Optical TDE Flare)"
short_description: "Unreported +1.75 mag nuclear optical TDE flare in 1eRASS J064449.4-603704 >=558 d pre-eROSITA (Gaia DR4 + DECam)"
subtitle: "Overturns optically dark eROSITA TDE classification · Gaia DR4 Z=47.1 (0/325 nulls) · 4m DECam +115σ at 0.022″ · WISE glint refuted"
claim: "Discovery of a previously unreported +1.75 mag (M_G <= -19.21) blue nuclear optical Tidal Disruption Event flare in 1eRASS J064449.4-603704 (Gaia DR4 5479889884672158336, z = 0.12) first detected at MJD 58415.85 (2018-10-24), at least 558 days (~500 rest-frame days) before its May 2020 eROSITA eRASS1 soft X-ray TDE outburst (MJD 58974.3), overturning Grotova et al. 2025 (A&A 697, A159) which classified the system as optically undetected (ATLAS o > 19.0 limit only). Across 46 clean Gaia DR4 transits (26 flat baseline G=21.05, 20 flare/decay transits peaking G=19.29 with blue BP-RP shift +1.63 to +0.80), the flare achieves Z=47.06 under 4th-order scan-angle harmonics (LOTO=42.95, dBIC21=+37.8, Leave-Peak-Season-Out Z=33.26), and host-subtracted t^(-5/3) TDE power-law decay beats exponential SN decay by dchi2=+146.0. Same-shard brightness-matched extragalactic Gaia DR4 nulls yield 0/325 false positives (95% CL UL = 0.92%). Independently confirmed by Gaussian PSF-homogenized 4m Blanco/DECam difference imaging across g (dmag=-0.617/-0.625, +115.8 sigma/+107.7 sigma, nuclear offset 0.022 arcsec, persistent out to r=12 px), r (-0.237 mag, +55.4 sigma, 0.025 arcsec), and z (-0.073 mag, +14.2 sigma), with flat pre-flare (-0.012) and same-night (-0.001) nulls. Raw 901-exposure NEOWISE audit also refutes Grotova et al.'s claimed MJD 57499 mid-IR flare (58.3 sigma) as 3 unflagged single-frame W1-only glints. Note: a 255.1-day pre-flare Gaia gap (MJD 58160.75-58415.85) bounds t_peak <= MJD 58415.85 and Delta t >= 558 d; TESS CVZ FFIs are crowding/roll-limited."
claim_type: discovery
status: candidate
kind: tidal-disruption-event-flare
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-14"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/erass-j064449-gaia-dr4-decam-tde"
coords:
  ra_deg: 101.205218
  dec_deg: -60.617770
identifiers:
  - "1eRASS J064449.4-603704"
  - "Gaia DR4 5479889884672158336"
images:
  figure: findings/assets/erass-j064449-gaia-dr4-decam-tde/J064449_discovery_figure.webp
  crosshair: false
  scale_label: "Gaia DR4 epoch light curve, 325 same-shard extragalactic nulls, and Gaussian PSF-homogenized 4m DECam g-band difference image"
  cutout_label: "1eRASS J064449.4-603704 Gaia DR4 flare + 325 nulls + 4m DECam nuclear difference image"
  cutouts:
    - src: findings/assets/erass-j064449-gaia-dr4-decam-tde/J064449_discovery_figure.webp
      label: "Gaia DR4 +1.75 mag optical TDE flare (Z=47.1, 0/325 nulls) >=558 d pre-eROSITA, confirmed at +115.8σ (0.022″) in 4m DECam diff-img"
summary_rows:
  - label: optical flare
    value: "+1.75 mag (G 21.05 -> 19.29, M_G <= -19.21)"
    dim: "First flare transit MJD 58415.85 (>=558 d pre-eROSITA MJD 58974.3); blue BP-RP +1.63 -> +0.80"
  - label: gaia dr4 & nulls
    value: "Z = 47.06 · LOTO = 42.95 · 0 / 325 nulls (<0.92%)"
    dim: "t^(-5/3) TDE decay beats exponential SN by dchi2 = +146.0; 4th-order scan-angle & LPSO verified"
  - label: 4m decam diff
    value: "g: -0.62 mag (+115.8σ, 0.022″) · r: -0.24 (+55.4σ)"
    dim: "Gaussian PSF-matched multi-aperture (r=4..12px) + z (-0.073, +14.2σ); pre-flare & same-night nulls flat"
  - label: wise refutation
    value: "Grotova+2025 MJD 57499 WISE flare refuted"
    dim: "901-exposure raw NEOWISE audit shows 1/38 single-frame W1 glint (11.41 vs visit median 15.19, W2 flat)"
---

## Summary

We recover a previously unreported **`+1.75 mag` (`M_G <= -19.21`) blue nuclear optical Tidal Disruption Event flare** in **`1eRASS J064449.4-603704`** (`Gaia DR4 5479889884672158336`, `z = 0.12`), first detected in **Gaia DR4** on `2018-10-24` (`MJD 58415.85`), **at least `558` days (`~500` rest-frame days) before** its May 2020 eROSITA `eRASS1` soft X-ray TDE outburst (`MJD 58974.3`). This overturns Grotova et al. 2025 (*A&A* 697, A159, Table 3), which classified the source as optically undetected (`ATLAS o > 19.0` upper limit only).

In addition, a raw `901`-exposure **NEOWISE** audit (2014–2024) refutes Grotova et al.'s claimed `58.3σ` `MJD 57499` mid-IR flare as **3 unflagged single-frame W1-only glints** (`MJD 57333.34`, `57337.54`, `57499.79`; `1/38` exposures `W1 = 11.409` vs visit median `15.192`, with quiescent `W2 ≈ 14.9`).

## Independent 7-Gate Offline P2 Verification (`verify_offline.py`)

1. **SHA-256 receipts:** All `15` raw archival files verified.
2. **Gaia DR4 epoch photometry (`46` clean transits):** `26` flat quiescent transits (`G = 21.05`) followed by `20` consecutive flare/decay transits (`G_peak = 19.29`, `BP-RP` shifting blue from `+1.63` to `+0.80–1.30`). Plain `Z = 45.92`, `X_24` 4th-order scan-angle harmonics **`Z = 47.06` (`LOTO = 42.95`, `dBIC21 = +37.8`)**, Leave-Peak-Season-Out **`Z = 33.26`**.
3. **TDE vs Supernova decay kill-test:** Host-subtracted `t^(-5/3)` power-law (`chi2 = 104.3`, `t_s,rest = 250.8 d`) beats exponential decay (`chi2 = 250.3`) by **`dchi2 = +146.0`**.
4. **325 matched extragalactic Gaia DR4 nulls (same shard `region=9200`):** **`0 / 325` false positives (`95% CL UL = 0.92% < 1.0%`)**, null max `Z = 10.92`.
5. **Legacy Surveys DR10 nuclear localization:** `g, r, z` offsets `0.071"–0.078"`.
6. **True Gaussian PSF-homogenized 4m Blanco/DECam difference imaging (`2016` vs `2019-02-25`):**
   - `g` pair 1: `dmag5 = -0.617` (`+115.8σ` diff, offset `0.022"`, consistent from `r = 4` to `12 px` / `6.3"` diameter: `-0.652` to `-0.478`).
   - `g` pair 2: `dmag5 = -0.625` (`+107.7σ`, `0.022"`).
   - `r`: `dmag5 = -0.237` (`+55.4σ`, `0.025"`).
   - `z` (`2018 Oct` vs `2019 Feb`): `dmag5 = -0.073` (`+14.2σ`).
   - Controls: pre-flare `r` null (`-0.012`) and same-night `g` null (`-0.001`) are flat zero.
7. **Honest caveats:** A `255.1`-day pre-flare Gaia sampling gap (`MJD 58160.75–58415.85`) bounds `t_peak <= MJD 58415.85`, `M_G <= -19.21`, and `Delta t >= 558 d`. TESS CVZ FFIs (`Sectors 1–7, 29–34, 61–64`) were audited and found sensitivity-limited (`10–180 e-/s` crowding/roll residuals vs `~2.9 e-/s` target flux).

## Reproducibility & Permanent Archive

- **GitHub Verification Repo (`v1.0.0`, 7/7 offline gates via `verify_offline.py`):** https://github.com/Belzedar94/erass-j064449-gaia-dr4-decam-tde
- **Zenodo Permanent Archive (DOI):** https://doi.org/10.5281/zenodo.25187371
