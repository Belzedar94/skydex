---
id: asteroid-10757-1990-sf3-binary-candidate
name: "(10757) 1990 SF3: Cross-Epoch Photometric Asynchronous Binary Asteroid Candidate & April 2027 Mutual-Event Forecast"
short_description: "Cross-epoch 20.8658 h two-dimming photometric modulation (7 archival series, 3,716 obs, 2014-2026) superposed on 2.7593 h spin in main-belt asteroid (10757) 1990 SF3"
subtitle: "TESS S5 & S42 + Gaia DR4 + ZTF + ATLAS + Catalina + Pan-STARRS · 48 falsifiable April 2027 forecast windows · Cross-model certified A · E2 · [OBJ]"
claim: "Reports a cross-epoch recurring photometric candidate for an asynchronous binary companion to main-belt asteroid (10757) 1990 SF3 across 3,716 measurements (July 2014 to December 2026, ~5,205 cycles) from 7 archival series spanning 2 space missions (TESS Sectors 5 & 42, Gaia DR4) and 4 ground surveys (ZTF, ATLAS, Catalina, Pan-STARRS). Primary certified claim (A · E2 · [OBJ]): after subtracting the rapid sidereal rotation (P_spin = 2.7592595 h, consistent with LCDB/TSSYS 2.76008 h), a slow two-dimming modulation recurs at P_orb = 20.865845 h with conditional Delta-chi2 = +1466.47 (Delta-BIC = +1417.14), 7/7 positive leave-one-series-out tests, TESS+ZTF transfer +337.69, ground-only transfer +801.50, 11/11 deep Gaia DR4 dimmings, 240/240 converged joint day resamples, and 0/200 off-period and 0/200 phase-shift exceedances, yielding 48 falsifiable April 2027 mutual-event forecast windows (first 12 primary flux centroids matching JPL Horizons within 0.025 arcsec with 3.76-3.77 min conditional timing scatter). Conditional hypothesis (A · E1 · [OBJ]): physical bound satellite and orbital geometry remain explicitly conditional pending prospective April 2027 confirmation because a flexible periodic Fourier model reaches +1496.13 in sample and outperforms the spherical model on later ground measurements (+187.03 vs +173.66), and chronological space-only fits underperform spin alone in 2024. Independently certified byte-exact offline by GPT-6.3 Astra (max) Round 2 (VERDICT: ASTRA_CERTIFIED_P2_EUREKA; 599/599 manifest, 139/139 strict JSON, 0 network imports, cold replay exit 0, 0-byte stderr, 7/7 outputs + stdout SHA-256 byte-exact; 23 Zenodo deposits / 180 nested ZIP members checked with zero prior binary attribution)."
claim_type: discovery
status: candidate
kind: binary-asteroid-candidate
moving: true
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-16"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/asteroid-10757-1990-sf3-binary-candidate"
coords:
  ra_deg: 215.992132
  dec_deg: -7.571770
identifiers:
  - "(10757) 1990 SF3"
  - "10757"
  - "1990 SF3"
  - "Asteroid 10757"
images:
  figure: findings/assets/asteroid-10757-1990-sf3-binary-candidate/fig1_phase_fold.webp
  crosshair: false
  scale_label: "Multi-facility phase-folded light curves (TESS S5/S42, Gaia DR4, ZTF, ATLAS, Catalina, Pan-STARRS) and April 2027 forecast for (10757) 1990 SF3"
  cutout_label: "Phase-Folded Photometry, Period/Pole/Population Diagnostics, and Pixel Forensics & April 2027 Forecast"
  cutouts:
    - src: findings/assets/asteroid-10757-1990-sf3-binary-candidate/fig1_phase_fold.webp
      label: "All 3,716 retained observations across 7 series folded at P_orb = 20.865845 h with full-range residuals and modeled two-dimming mutual events"
    - src: findings/assets/asteroid-10757-1990-sf3-binary-candidate/fig2_period_pole_population.webp
      label: "Conditional period scan (606 rival solutions), pole ambiguity (exact south pole within 1.2-2.8 units), withheld Gaia DR4 spin test (r = 0.9128), and binary population context"
    - src: findings/assets/asteroid-10757-1990-sf3-binary-candidate/fig3_forensics_predictions.webp
      label: "MAST cutout pixel verification (6,358/6,358 words matched), SkyBoT/Gaia field vetoes, off-period/phase-shift nulls (0/200 each), and April 2027 forecast timing scatter"
summary_rows:
  - label: periods & signal
    value: "P_orb = 20.865845 h · P_spin = 2.7592595 h"
    dim: "7 archival series (2 space, 4 ground; 3,716 obs, 2014-2026, ~5,205 cycles); dChi2 = +1466.47, dBIC = +1417.14"
  - label: holdout & nulls
    value: "7/7 LOFO · 11/11 Gaia deep · 0/200 nulls"
    dim: "TESS+ZTF transfer +337.69; ground-only +801.50; 240/240 day resamples; flexible Fourier & 2024 stress disclosed"
  - label: april 2027 forecast
    value: "48 event windows · 3.76-3.77 min scatter"
    dim: "First primary 2027-04-14 18:31 UTC (RA 215.99, Dec -7.57, V=17.23); Horizons parity 0.025""
  - label: certification & doi
    value: "Primary A · E2 · [OBJ] | Conditional A · E1 · [OBJ]"
    dim: "GPT-6.3 Astra max R2 CERTIFIED; 599/599 manifest; 7/7 byte-exact; Zenodo 10.5281/zenodo.25265574"
---

## Summary

Main-belt asteroid **(10757) 1990 SF3** has a well-known rapid primary rotation (`P_spin = 2.7592595 h`, consistent with LCDB/TSSYS `2.76008 h`), placing it squarely in the rapid-rotator regime where asynchronous small binary satellites form via YORP spin-up. Across **3,716 archival photometric measurements spanning 12.4 years (`July 2014 – December 2026`, `~5,205` orbital cycles)** from **7 independent series** (**TESS Sectors 5 & 42**, **Gaia DR4**, **ZTF**, **ATLAS**, **Catalina**, and **Pan-STARRS**), subtracting the rapid rotation reveals a repeating two-dimming slow modulation at **`P_orb = 20.865845 h`**.

### Certified Photometric Evidence (`Primary: A · E2 · [OBJ]`)
- **Cross-Epoch Signal:** Conditional `Delta-chi2 = +1,466.47` (`Delta-BIC = +1,417.14`), positive in **`7/7`** leave-one-series-out holdouts (`TESS+ZTF` transfer `+337.69`, ground-only transfer `+801.50`), **`11/11`** deep Gaia DR4 predicted phases fainter than baseline (`r = 0.9128` on 38 withheld Gaia points), **`240/240`** converged joint day resamples, and **`0/200`** off-period and **`0/200`** phase-shift null exceedances.
- **Spacecraft Clocks, Pixel Forensics & Field Vetoes:** Separate reception/emission UTC and TDB clocks with exact TESS and Gaia DR4 light-time vectors (`67–69 s` Gaia offset corrected), `6,358/6,358` MAST FFI cutout words verified byte-for-byte, and target-recovered Gaia 9-cone & TESS-centered SkyBoT field vetoes at all deep event epochs.
- **Falsifiable April 2027 Forecast:** 48 threshold mutual-event windows starting **`2027-04-14 18:31:17 UTC`** (`RA = 215.992 deg`, `Dec = -7.572 deg`, `V = 17.23`, depth `~0.14 mag`, `~120 min` duration, `3.76–3.77 min` conditional timing scatter, matching JPL Horizons within `0.025"`) with 3 vetted local comparison stars per primary event.

### Honest Scope & Physical Challenges (`Conditional: A · E1 · [OBJ]`)
- The **physical bound-companion & orbital-geometry interpretation** remains explicitly conditional (`A · E1 · [OBJ]`): a flexible periodic Fourier model reaches `+1,496.13` in sample and outperforms the spherical mutual-event model on later 2022–2026 ground measurements (`+187.03` vs `+173.66`), all 21 chronological space-only forecasts underperform spin alone in 2024, and the exact south pole remains competitive (`1.2–2.8` score units). Targeted April 2027 photometry provides a clean prospective falsification test.

## Independent Certification & Permanent Archives
- **Cross-Model Audit (`GPT-6.3 Astra max` Round 2):** `VERDICT: ASTRA_CERTIFIED_P2_EUREKA` (`599/599` manifest verified, `139/139` strict JSON, `0` network imports, isolated input-only cold replay `exit 0`, `0`-byte `stderr`, `7/7` outputs + stdout SHA-256 byte-exact; `23` Zenodo deposits / `180` nested ZIP members verified with zero prior binary attribution).
- **Zenodo Complete 599/599 Offline Archive (Permanent DOI):** [10.5281/zenodo.25265574](https://doi.org/10.5281/zenodo.25265574)
- **GitHub Repository (`v1.0.0`):** [https://github.com/Belzedar94/asteroid-10757-1990-sf3-binary-candidate](https://github.com/Belzedar94/asteroid-10757-1990-sf3-binary-candidate) · [Release v1.0.0](https://github.com/Belzedar94/asteroid-10757-1990-sf3-binary-candidate/releases/tag/v1.0.0)
