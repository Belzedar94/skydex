---
id: gaia-dr4-three-eclipsing-nss-systems
title: "Three Uncatalogued Dynamical-Mass Eclipsing Binaries and a Coplanar Hierarchical Triple in Gaia DR4 + NASA TESS"
discoverer: Christopher Nolan
date: 2026-12-10
kind: eclipsing_binary
batch_count: 3
coords:
  ra: 350.69406
  dec: -8.88332
claim: "Three uncatalogued bright detached eclipsing Gaia DR4 NSS binaries (P=135.4d, 33.1d, and an 11.56d+5.72yr coplanar hierarchical triple), missed by Gaia vari_eclipsing_binary and VSX, verified via 3-band achromatic Gaia DR4 EpochPhotometry locked to Keplerian conjunctions and 101-169 sigma NASA TESS QLP eclipses."
short_description: "Three uncatalogued Gaia DR4 NSS eclipsing binaries (P=135.4d, 33.1d, 11.56d+5.72yr triple), TESS-confirmed."
targets:
  - name: "Gaia DR4 1942136386795126144"
    ra: 352.51942
    dec: 49.11434
    gaia_source_id: "1942136386795126144"
    g_mag: 12.44
    distance_pc: 334
  - name: "Gaia DR4 1944007480709599872"
    ra: 358.40700
    dec: 50.52915
    gaia_source_id: "1944007480709599872"
    g_mag: 11.60
    distance_pc: 748
  - name: "Gaia DR4 2438047943740137984"
    ra: 350.69406
    dec: -8.88332
    gaia_source_id: "2438047943740137984"
    g_mag: 12.52
    distance_pc: 367
---

## Summary
We report three bright ($G = 11.60$–$12.52$), isolated ($\mathrm{ipd\_frac\_multi\_peak} = 0$, zero neighbors within $5''$) detached eclipsing binary systems missed by Gaia DR4 `vari_eclipsing_binary`, AAVSO VSX (`0` hits), and arXiv (`0` hits). All three were identified by cross-matching Gaia DR4 `nss_two_body_orbit` solutions against 403 million `vari_summary` light curves and verified with 3-band ($G, BP, RP$) achromatic Gaia DR4 `EpochPhotometry` locked to their independent Keplerian conjunctions within $0.8$–$7.1$ hr, plus independent NASA TESS QLP confirmation ($101\sigma$–$169\sigma$) for two systems.

## Key Measurements
1. **Gaia DR4 1942136386795126144** ($d = 334$ pc, $G = 12.44$, $P = 135.4009$ d, $e = 0.590$, $i = 90.90^\circ$, $M_1 = 0.895\,M_\odot$, $M_2 = 0.556\,M_\odot$, optical flux ratio $0.0367$): Resolved 2-transit achromatic eclipse egress ($1.78$ hr apart) at $+1.38$ hr ($\Delta G = 0.528$, $\Delta BP = 0.558$, $\Delta RP = 0.497$, $-692\sigma$) and $+3.16$ hr ($\Delta G = 0.178$, $\Delta BP = 0.181$, $\Delta RP = 0.174$, $-272\sigma$) after inferior conjunction. TESS Sectors 17, 57, and 84 did not overlap the narrow $135.4$ d conjunction window.
2. **Gaia DR4 1944007480709599872** (TIC 431663416, $d = 748$ pc, $G = 11.60$, $P = 33.1371$ d, $e = 0.237$, $M_1 = 1.584\,M_\odot$, $M_2 = 0.968\,M_\odot$): Gaia DR4 catches both primary ($\Delta G = 0.399$ at $+7.06$ hr) and secondary ($\Delta G = 0.139$ at $-5.49$ hr) eclipses; NASA TESS Sectors 57 and 84 independently recover primary eclipses of $33.02\%$ ($125.8\sigma$) and $33.11\%$ ($123.2\sigma$) and secondary eclipses of $16.71\%$ ($63.7\sigma$) and $16.23\%$ ($60.4\sigma$) at $\phi_{\mathrm{sec}} = 0.4625$.
3. **Gaia DR4 2438047943740137984** (TIC 49621708, $d = 367$ pc, $G = 12.52$): Coplanar eclipsing hierarchical triple with an inner eclipsing binary ($P_{\mathrm{in}} = 11.5618889 \pm 0.0000059$ d refined from 9 TESS QLP eclipses across S42, S70, S92; linear $O - C < 0.13$ min, $\chi^2 = 0.4$, $\phi_{\mathrm{sec}} = 0.49575$) and an outer astrometric+spectroscopic orbit ($P_{\mathrm{out}} = 2090.59$ d $= 5.72$ yr, $e_{\mathrm{out}} = 0.340$, $i_{\mathrm{out}} = 88.95^\circ$). Gaia DR4 resolves a 2-transit achromatic ingress ($\Delta G = 0.199 \to 0.575$) ending $50$ min before inner inferior conjunction; TESS recovers $41.4\%$ primary ($169\sigma$) and $10.1\%$ secondary ($53\sigma$) eclipses.
