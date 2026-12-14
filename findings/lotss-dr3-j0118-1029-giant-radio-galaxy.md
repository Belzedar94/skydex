---
id: lotss-dr3-j0118-1029-giant-radio-galaxy
name: "J0118+1029 (18.80' / ~5 Mpc Episodic Giant Radio Galaxy in LoTSS DR3-Only Sky)"
short_description: "Brand-new 18.80' (~4.8-5.0 Mpc) episodic Giant Radio Galaxy in LoTSS DR3-only sky across 6 radio surveys & 3 nights"
subtitle: "PA = 67.5° · S_144 = 270 mJy · LOFAR DR3, TGSS, RACS, NVSS, FIRST & VLASS (+32.7σ AGN core) · 0 hits in Manik+26 · 0/30 nulls"
claim: "Discovery of J0118+1029 (ILTJ011835.27+102904.1; passive DEV elliptical host WISEA J011838.76+102928.6 at RA 19.661601 deg, Dec +10.491151 deg), a previously unreported 18.80 arcmin (1,128 arcsec) episodic collimated Giant Radio Galaxy strictly inside brand-new LoTSS DR3-only sky (>2 deg outside DR2), with zero matches across all 2,702 LoTSS-DR3 GRGs in Manik et al. (Nov 2026, arXiv:2611.13185), Lao et al. (2026), Andernach+25, Oei+23/24, Dabhade+20/25, SIMBAD, NED, or skydex. Explicitly masking 45 arcsec around an unrelated 13.32 mJy / 59.7 sigma mid-IR QSO (CatWISE W1-W2=+0.95) at t=-6.41 arcmin yields QSO-subtracted S_144 = 270.2 mJy, an episodic 2.6 arcmin SW gap (Z=+0.22 sigma), and 3-telescope collimation alignment (global PA 68.43 deg, inner 9-arcsec LoTSS jet 65.86 deg, FIRST SW double-hotspot 71.6 deg). Confirmed across 6 independent radio surveys / 4 telescopes (LOFAR 144 MHz, GMRT TGSS 150 MHz +21.2 sigma, ASKAP RACS 888 MHz +29.5 sigma, VLA NVSS 1.4 GHz +45.6 sigma, FIRST 1.4 GHz +62.4 sigma, VLASS 3 GHz +32.7 sigma inverted AGN core alpha=+0.64) and 3 separate-night LoTSS DR3 pointings (2019-2021; NE plume +8.4 to +15.5 sigma, SW backflow +4.3 to +12.2 sigma). Raw AllWISE FITS and SW one-sidedness (100% >=3 sigma inward vs 0% outward) kill an unrelated z>1 HzRG at the hotspot, while empirical all-sky hotspot+backflow density yields P_chance = 6.54e-6 (1.11e-3 post-LEE). Exhaustive archive check shows 0 host spec-z; photo-z catalogs span 4.79 Mpc (Zhou+21 DR9) to 5.23 Mpc (Duncan+22), with correlated DECaLS floor z=0.295+/-0.032 giving LLS = 4.96 +/- 0.37 Mpc (P>=4.5 Mpc = 88%). Exact matched-model 30-host DR3-NEW null suite yields 0/30 FP (Z_rot=+11.9 sigma, f_tot=0.8391)."
claim_type: discovery
status: candidate
kind: giant-radio-galaxy
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-14"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/lotss-dr3-j0118-1029-giant-radio-galaxy"
coords:
  ra_deg: 19.661601
  dec_deg: 10.491151
identifiers:
  - "J0118+1029"
  - "ILTJ011835.27+102904.1"
  - "WISEA J011838.76+102928.6"
  - "ILTJ011759.41+102538.4"
images:
  figure: findings/assets/lotss-dr3-j0118-1029-giant-radio-galaxy/J0118_1029_grg_hero.webp
  crosshair: false
  scale_label: "LOFAR DR3 20″ & 6″, VLA NVSS 1.4 GHz, Legacy DR10 + VLASS 3 GHz core & SW hotspot, and 0/30 matched-model null calibration"
  cutout_label: "J0118+1029 (18.80' / ~5 Mpc Episodic GRG) + 3-Night & QSO-Mask Forensic Verification"
  cutouts:
    - src: findings/assets/lotss-dr3-j0118-1029-giant-radio-galaxy/J0118_1029_grg_hero.webp
      label: "J0118+1029: LoTSS DR3 20″/6″, NVSS, DR10 host (+32.7σ VLASS core) & optically empty SW hotspot, and 0/30 matched DR3-NEW nulls"
    - src: findings/assets/lotss-dr3-j0118-1029-giant-radio-galaxy/J0118_1029_3night_qso_audit.webp
      label: "3 separate-night LoTSS pointings (2019-2021), AllWISE Host (+38.3σ) vs empty SW hotspot (+0.7σ), and QSO-masked 2.6' episodic gap"
summary_rows:
  - label: size & morphology
    value: "18.80′ (4.96 ± 0.37 Mpc photo-z)"
    dim: "Episodic collimated GRG (PA 67.5°, 2.6′ SW gap after -6.41′ QSO mask, S_144 = 270.2 mJy, P>=4.5 Mpc 88%)"
  - label: multi-telescope
    value: "6 Surveys / 4 Telescopes / 3 Nights"
    dim: "LOFAR 144 MHz (3 nights 2019-21), TGSS +21.2σ, RACS +29.5σ, NVSS +45.6σ, FIRST +62.4σ, VLASS core +32.7σ"
  - label: novelty & kills
    value: "0 hits in Manik+26 (2,702) · AllWISE SW +0.7σ"
    dim: "100% inward SW plume vs 0% outward; P_chance = 6.5e-6 (1.1e-3 post-LEE); 0 archival spec-z"
  - label: null calibration
    value: "0 / 30 DR3-NEW FP · Z_rot = +11.9σ"
    dim: "Exact QSO-masked eval_ridge f_tot=0.839 vs max null 0.310; 55 SHA-256 raw files, 8/8 offline gates"
---

## Summary

We report **`J0118+1029`** (`ILTJ011835.27+102904.1`, centered within `0.01″–0.42″` on the massive passive elliptical `WISEA J011838.76+102928.6`), a previously unrecognized **`18.80′` (`1,128″`) episodic Giant Radio Galaxy** located strictly inside brand-new LoTSS DR3-only sky (`>2°` outside LoTSS DR2), with **0 hits** in `Manik et al. (Nov 2026, arXiv:2611.13185)` (`2,702` DR3 GRGs) and 12 historical GRG catalogs.

## Multi-Survey Corroboration & Forensic Checks (`8/8 Offline Gates`)

1. **6 Independent Radio Surveys / 4 Telescopes:** Detected cleanly in **LOFAR DR3 (`144 MHz`)**, **GMRT TGSS (`150 MHz`, `+21.2σ`)**, **ASKAP RACS (`888 MHz`, `+29.5σ`)**, **VLA NVSS (`1.4 GHz`, `+45.6σ`)**, **VLA FIRST (`1.4 GHz`, `+62.4σ` doublet at `PA 71.6°`)**, and **VLA VLASS (`3 GHz`, `+32.7σ` inverted AGN core `α = +0.64` on host + `+21.0σ` SW hotspot)**.
2. **3 Independent-Night LOFAR DR3 Pointings (`2019–2021`):** `P019+09` (`2019-09-01`), `P019+11` (`2020-05-30`), and `P021+11` (`2021-12-10`) independently recover both the diffuse `+7.8′` NE plume (`+8.4σ` to `+15.5σ`) and `3.5′` SW backflow (`+4.3σ` to `+12.2σ`).
3. **`-6.41′` Background QSO Masked & SW Hotspot Audited:** Explicitly masking `45″` around an unrelated `13.32 mJy` / `59.7σ` CatWISE QSO (`W1-W2 = +0.95`) leaves `S_144 = 270.2 mJy`, an honest `2.6′` episodic gap (`Z = +0.22σ`), `f_tot = 0.8391`, `Z_rot = +11.9σ`, and `0/30` matched DR3-NEW nulls (`max null f = 0.310`). Raw AllWISE FITS shows the host (`+38.3σ`) vs an empty SW hotspot (`W1 = +0.7σ`, `100%` inward plume vs `0%` outward noise; empirical aligned hotspot+backflow `P_chance = 6.54e-6`, `1.11e-3` post-LEE).
4. **Honest Photo-z Scale & Zero Archival Spec-z:** Across DESI/SDSS/LAMOST/SIMBAD/NED/Milliquas there is no host spectrum yet; individual photo-z catalogs give `4.79 Mpc` (`Zhou+21`, `z = 0.2802 ± 0.0307`), `5.13 Mpc` (`SDSS DR18`), and `5.23 Mpc` (`Duncan+22`), with a correlated DECaLS floor (`0.295 ± 0.032`) yielding **`4.96 ± 0.37 Mpc`** (`P(>=4.5 Mpc) = 88%`, `P(>=5.0 Mpc) = 46%`). Spectroscopic follow-up of `WISEA J011838.76+102928.6` (`r = 18.72`) is warranted to confirm whether `LLS >= 5 Mpc`.

## Reproducibility & Archive

- **GitHub (`v1.0.0`, 55 SHA-256 raw files, `verify_offline.py` 8/8 PASS):** https://github.com/Belzedar94/lotss-dr3-j0118-1029-giant-radio-galaxy
- **Zenodo DOI:** https://doi.org/10.5281/zenodo.25198139
