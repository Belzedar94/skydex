---
id: gaia-dr4-class3-dark-companions
name: Four Gaia DR4 Class III dark companions (1.30–1.56 Msun)
batch_count: 4
short_description: Four Gaia DR4 main-sequence binaries orbiting dark 1.30–1.56 Msun compact companions
  (P = 4.45–7.60 yr)
subtitle: 4 dark compact companions · M2 ~ 1.30–1.56 Msun · P = 1626–2777 d · 7.6–27.4x CV · p = 0.0196
claim: Batch of four candidate dark compact companions (M2 ~ 1.30–1.56 Msun, neutron star to ultra-massive
  white dwarf regime; AMRF = 0.85–0.95) orbiting Gaia DR4 main-sequence stars on 1625.9–2777.3 day eccentric
  astrometric orbits (e = 0.596–0.865, a0 = 2.36–6.92 mas). All four independently pass an 8-gate falsification
  pipeline (5-fold leakage-free CV 7.6x–27.4x over 5p+scan3, p = 0.0196 over 50 permutation controls each).
claim_type: new discovery
status: candidate
kind: dark-companion
moving: false
discoverer: Nick (@NickPlaysCrypto)
discovered_date: '2026-12-10'
viewer: data-plot
coords:
  ra_deg: 185.441944
  dec_deg: 46.461572
  epoch_mjd: 57936.0
identifiers:
- Gaia DR4 1544909842430404480
- Gaia DR3 1544909842430404480
- 2MASS J12214604+4627416
- TIC 307788419
- LAMOST J122146.04+462741.7
- Gaia DR4 407317999522242944
- Gaia DR3 407317999522242944
- 2MASS J01292752+5226199
- TIC 308217374
- Gaia DR4 4786110245252437632
- Gaia DR3 4786110245252437632
- 2MASS J05014905-4717027
- TIC 161615330
- Gaia DR4 4999856267763593088
- Gaia DR3 4999856267763593088
- 2MASS J00483896-3858339
- TIC 183584342
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  blink_surveys:
  - ps1
  - legacy
  - dss2
  - unwise
  scale_label: 10" (~10,207 AU at 1,021 pc; lead target)
  figure: findings/images/gaia-dr4-dark-1544909842430404480-evidence.svg
  figure_caption: 'Lead target Gaia DR4 1544909842430404480 (1.56 Msun, i = 84.6 deg): sky-plane photocentre
    orbit, 5-fold CV RMS & 50-control null distribution. All four targets'' SVGs and code dossiers are
    bundled below.'
summary_rows:
- label: companions
  value: 4 dark · M2 ~ 1.30–1.56 Msun
  dim: 1σ-lo 1.195–1.377 Msun · AMRF = 0.85–0.95 (Class III)
- label: orbits
  value: P 1626–2777 d · e 0.596–0.865
  dim: a0 = 2.36–6.92 mas · bias-corrected f(M) = 0.57–0.60 Msun
- label: astrom CV
  value: 7.6x–27.4x CV RMS reduction
  dim: 74–126 transits · chi2/dof = 0.87–1.72 · p = 0.0196 (N=50)
- label: lead target
  value: DR4 1544909842430404480 (1.56 Msun)
  dim: RA 185.4419° · Dec +46.4616° · 1,021 pc · i = 84.6° · LAMOST G1V
viewer_data:
  export_pill: 4 Class III dark companions · M2 ~ 1.30–1.56 Msun · P = 1626–2777 d
  plot:
    mode: scatter
    x_label: Sky-Plane Photocentre Wobble Δα* (mas, East left)
    y_label: Sky-Plane Photocentre Wobble Δδ (mas, North up)
    equal_aspect: true
    invert_x: true
    x_ref: 0.0
    y_ref: 0.0
    legend_pos: top-right
    annotations:
    - x: 0.0
      y: 0.45
      text: Barycenter
      align: center
      color: '#64748b'
    series:
    - label: DR4 1544909842430404480 (1.56 Msun, P=1762d)
      color: '#1d4ed8'
      style: line
      points:
      - - -0.2472
        - -0.6894
      - - -0.3679
        - -0.8773
      - - -0.4503
        - -0.9733
      - - -0.4959
        - -0.9896
      - - -0.5121
        - -0.947
      - - -0.5067
        - -0.8641
      - - -0.4857
        - -0.7547
      - - -0.4537
        - -0.6279
      - - -0.4136
        - -0.49
      - - -0.3678
        - -0.3453
      - - -0.3179
        - -0.1966
      - - -0.265
        - -0.046
      - - -0.21
        - 0.1049
      - - -0.1535
        - 0.2552
      - - -0.0962
        - 0.4039
      - - -0.0383
        - 0.5506
      - - 0.0197
        - 0.6947
      - - 0.0777
        - 0.8359
      - - 0.1354
        - 0.9739
      - - 0.1926
        - 1.1084
      - - 0.2491
        - 1.2393
      - - 0.305
        - 1.3665
      - - 0.3599
        - 1.4897
      - - 0.4138
        - 1.6089
      - - 0.4667
        - 1.7239
      - - 0.5185
        - 1.8347
      - - 0.569
        - 1.9412
      - - 0.6183
        - 2.0434
      - - 0.6662
        - 2.141
      - - 0.7127
        - 2.2341
      - - 0.7577
        - 2.3225
      - - 0.8011
        - 2.4062
      - - 0.843
        - 2.4852
      - - 0.8832
        - 2.5592
      - - 0.9216
        - 2.6282
      - - 0.9583
        - 2.6922
      - - 0.9932
        - 2.751
      - - 1.0261
        - 2.8044
      - - 1.0571
        - 2.8525
      - - 1.086
        - 2.8949
      - - 1.1127
        - 2.9317
      - - 1.1372
        - 2.9627
      - - 1.1595
        - 2.9876
      - - 1.1793
        - 3.0063
      - - 1.1966
        - 3.0186
      - - 1.2113
        - 3.0243
      - - 1.2232
        - 3.0231
      - - 1.2322
        - 3.0149
      - - 1.2383
        - 2.9992
      - - 1.2411
        - 2.9758
      - - 1.2406
        - 2.9444
      - - 1.2366
        - 2.9045
      - - 1.2287
        - 2.8558
      - - 1.2168
        - 2.7977
      - - 1.2007
        - 2.7296
      - - 1.1799
        - 2.6511
      - - 1.1541
        - 2.5615
      - - 1.1229
        - 2.4598
      - - 1.0859
        - 2.3453
      - - 1.0424
        - 2.217
      - - 0.992
        - 2.0737
      - - 0.9337
        - 1.9141
      - - 0.8667
        - 1.7367
      - - 0.79
        - 1.5398
      - - 0.7024
        - 1.3218
      - - 0.6026
        - 1.0807
      - - 0.4892
        - 0.8153
      - - 0.3609
        - 0.5254
      - - 0.2178
        - 0.2139
      - - 0.0621
        - -0.1092
      - - -0.0979
        - -0.422
      - - -0.2472
        - -0.6894
    - label: DR4 407317999522242944 (1.48 Msun, P=2303d)
      color: '#dc2626'
      style: line
      points:
      - - 0.3803
        - 1.7106
      - - -0.4624
        - 1.6599
      - - -1.2556
        - 1.4191
      - - -1.9428
        - 1.053
      - - -2.513
        - 0.6207
      - - -2.9765
        - 0.1607
      - - -3.3495
        - -0.3051
      - - -3.6471
        - -0.7644
      - - -3.8818
        - -1.2109
      - - -4.0639
        - -1.6411
      - - -4.2012
        - -2.0534
      - - -4.3003
        - -2.4471
      - - -4.3663
        - -2.8221
      - - -4.4034
        - -3.1784
      - - -4.4151
        - -3.5165
      - - -4.4043
        - -3.8366
      - - -4.3735
        - -4.1393
      - - -4.3246
        - -4.425
      - - -4.2595
        - -4.694
      - - -4.1797
        - -4.9469
      - - -4.0865
        - -5.184
      - - -3.9812
        - -5.4056
      - - -3.8647
        - -5.6121
      - - -3.7379
        - -5.8038
      - - -3.6018
        - -5.9809
      - - -3.4571
        - -6.1437
      - - -3.3044
        - -6.2924
      - - -3.1444
        - -6.4272
      - - -2.9777
        - -6.5482
      - - -2.8048
        - -6.6557
      - - -2.6262
        - -6.7496
      - - -2.4424
        - -6.8302
      - - -2.2539
        - -6.8974
      - - -2.061
        - -6.9514
      - - -1.8642
        - -6.9921
      - - -1.6638
        - -7.0197
      - - -1.4604
        - -7.034
      - - -1.2542
        - -7.0351
      - - -1.0456
        - -7.0229
      - - -0.835
        - -6.9973
      - - -0.6228
        - -6.9583
      - - -0.4094
        - -6.9057
      - - -0.1952
        - -6.8394
      - - 0.0194
        - -6.7593
      - - 0.2339
        - -6.6651
      - - 0.448
        - -6.5567
      - - 0.661
        - -6.4337
      - - 0.8726
        - -6.296
      - - 1.082
        - -6.1433
      - - 1.2888
        - -5.9751
      - - 1.4921
        - -5.7911
      - - 1.6912
        - -5.5909
      - - 1.8853
        - -5.3741
      - - 2.0733
        - -5.14
      - - 2.2542
        - -4.8883
      - - 2.4266
        - -4.6182
      - - 2.589
        - -4.3291
      - - 2.7396
        - -4.0203
      - - 2.8762
        - -3.6911
      - - 2.9963
        - -3.3406
      - - 3.0964
        - -2.9681
      - - 3.1728
        - -2.5728
      - - 3.2202
        - -2.1541
      - - 3.2321
        - -1.7119
      - - 3.2
        - -1.2467
      - - 3.1127
        - -0.7602
      - - 2.9551
        - -0.2571
      - - 2.7072
        - 0.2531
      - - 2.3439
        - 0.7511
      - - 1.8381
        - 1.2012
      - - 1.1748
        - 1.5446
      - - 0.3803
        - 1.7106
    - label: DR4 4786110245252437632 (1.34 Msun, P=1626d)
      color: '#059669'
      style: line
      points:
      - - -0.5905
        - 0.3461
      - - 0.0611
        - -0.3552
      - - 0.7138
        - -0.9782
      - - 1.2761
        - -1.4727
      - - 1.7486
        - -1.8625
      - - 2.1481
        - -2.1741
      - - 2.4895
        - -2.4268
      - - 2.7837
        - -2.6333
      - - 3.039
        - -2.803
      - - 3.2613
        - -2.9423
      - - 3.4554
        - -3.0561
      - - 3.6249
        - -3.148
      - - 3.7725
        - -3.221
      - - 3.9007
        - -3.2774
      - - 4.0113
        - -3.3191
      - - 4.106
        - -3.3475
      - - 4.186
        - -3.3639
      - - 4.2525
        - -3.3695
      - - 4.3064
        - -3.3652
      - - 4.3486
        - -3.3517
      - - 4.3799
        - -3.3298
      - - 4.4008
        - -3.3
      - - 4.412
        - -3.2628
      - - 4.4139
        - -3.2189
      - - 4.4071
        - -3.1685
      - - 4.3918
        - -3.1121
      - - 4.3685
        - -3.05
      - - 4.3375
        - -2.9825
      - - 4.2991
        - -2.9099
      - - 4.2535
        - -2.8325
      - - 4.201
        - -2.7505
      - - 4.1419
        - -2.6641
      - - 4.0762
        - -2.5735
      - - 4.0043
        - -2.479
      - - 3.9263
        - -2.3807
      - - 3.8423
        - -2.2788
      - - 3.7526
        - -2.1734
      - - 3.6571
        - -2.0648
      - - 3.5561
        - -1.953
      - - 3.4497
        - -1.8382
      - - 3.338
        - -1.7206
      - - 3.221
        - -1.6004
      - - 3.099
        - -1.4776
      - - 2.9719
        - -1.3523
      - - 2.8399
        - -1.2249
      - - 2.703
        - -1.0953
      - - 2.5613
        - -0.9639
      - - 2.415
        - -0.8306
      - - 2.2641
        - -0.6958
      - - 2.1086
        - -0.5596
      - - 1.9487
        - -0.4222
      - - 1.7846
        - -0.2839
      - - 1.6162
        - -0.1449
      - - 1.4437
        - -0.0055
      - - 1.2673
        - 0.1338
      - - 1.0872
        - 0.2728
      - - 0.9036
        - 0.4108
      - - 0.7168
        - 0.5474
      - - 0.5271
        - 0.6818
      - - 0.3351
        - 0.8131
      - - 0.1414
        - 0.9402
      - - -0.0532
        - 1.0616
      - - -0.2473
        - 1.1754
      - - -0.4392
        - 1.279
      - - -0.6263
        - 1.3686
      - - -0.8044
        - 1.439
      - - -0.967
        - 1.4818
      - - -1.1029
        - 1.484
      - - -1.1914
        - 1.4231
      - - -1.1922
        - 1.2587
      - - -1.0264
        - 0.921
      - - -0.5905
        - 0.3461
    - label: DR4 4999856267763593088 (1.30 Msun, P=2777d)
      color: '#7c3aed'
      style: line
      points:
      - - 0.8721
        - -0.3103
      - - -0.4282
        - -1.5701
      - - -1.7373
        - -1.8845
      - - -2.8238
        - -1.9255
      - - -3.7537
        - -1.8547
      - - -4.5694
        - -1.7261
      - - -5.2968
        - -1.5635
      - - -5.9528
        - -1.3795
      - - -6.5491
        - -1.1816
      - - -7.0941
        - -0.9743
      - - -7.5944
        - -0.7608
      - - -8.0548
        - -0.5433
      - - -8.4793
        - -0.3233
      - - -8.8712
        - -0.1021
      - - -9.2329
        - 0.1195
      - - -9.5667
        - 0.3408
      - - -9.8746
        - 0.5611
      - - -10.1579
        - 0.7801
      - - -10.4182
        - 0.9973
      - - -10.6565
        - 1.2124
      - - -10.874
        - 1.4251
      - - -11.0714
        - 1.6352
      - - -11.2497
        - 1.8424
      - - -11.4093
        - 2.0467
      - - -11.5511
        - 2.2477
      - - -11.6755
        - 2.4453
      - - -11.783
        - 2.6394
      - - -11.874
        - 2.8298
      - - -11.9488
        - 3.0164
      - - -12.0079
        - 3.199
      - - -12.0515
        - 3.3774
      - - -12.0798
        - 3.5516
      - - -12.093
        - 3.7213
      - - -12.0913
        - 3.8865
      - - -12.0749
        - 4.0469
      - - -12.0438
        - 4.2024
      - - -11.9982
        - 4.3528
      - - -11.938
        - 4.498
      - - -11.8634
        - 4.6377
      - - -11.7744
        - 4.7718
      - - -11.6708
        - 4.8999
      - - -11.5527
        - 5.022
      - - -11.4199
        - 5.1377
      - - -11.2724
        - 5.2468
      - - -11.11
        - 5.3489
      - - -10.9325
        - 5.4438
      - - -10.7397
        - 5.531
      - - -10.5313
        - 5.6102
      - - -10.3071
        - 5.681
      - - -10.0667
        - 5.7429
      - - -9.8097
        - 5.7953
      - - -9.5357
        - 5.8376
      - - -9.2442
        - 5.8692
      - - -8.9345
        - 5.8893
      - - -8.6061
        - 5.897
      - - -8.258
        - 5.8913
      - - -7.8895
        - 5.8709
      - - -7.4996
        - 5.8346
      - - -7.087
        - 5.7807
      - - -6.6504
        - 5.7071
      - - -6.1882
        - 5.6116
      - - -5.6984
        - 5.4909
      - - -5.1787
        - 5.3415
      - - -4.6263
        - 5.1583
      - - -4.0378
        - 4.9346
      - - -3.4089
        - 4.6613
      - - -2.7342
        - 4.325
      - - -2.007
        - 3.9047
      - - -1.2195
        - 3.3643
      - - -0.3671
        - 2.6333
      - - 0.5148
        - 1.5393
      - - 0.8721
        - -0.3103
---

## Overview

Four Class III dark compact companion candidates (`M2 ~ 1.30–1.56 Msun`, neutron star / ultra-massive white dwarf mass regime) identified in Gaia DR4 non-single-star astrometry and independently refitted from Gaia DR4 epoch astrometry through the `astro-hunter` 8-gate falsification pipeline (`ASTRO_DISCOVERY_PROTOCOL v1.0.0`, originally submitted as PRs #158, #159, #160, and #161 and batched into a single catalog entry).

Full machine-readable summary table: [`catalog.csv`](findings/code/gaia-dr4-class3-dark-companions/catalog.csv). Per-object dossiers (`dossier.json`, `epoch_astrometry.csv`, `reproduce.py`) are preserved under [`findings/code/gaia-dr4-class3-dark-companions/`](findings/code/gaia-dr4-class3-dark-companions/).

| Gaia DR4 Source ID | RA / Dec (deg) | d (pc) | G | M1 (Msun) | M2 (1σ-lo) | P (d) | e | i (deg) | a0 (mas) | AMRF | 5-fold CV | Highlights |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `1544909842430404480` | 185.4419, +46.4616 | 1021 | 14.77 | 0.95 | 1.56 (1.377) | 1762.4 | 0.596 | 84.6 | 2.364 | 0.86 | 7.6x (126 tr) | Edge-on G1V; 2 LAMOST DR10 spectra |
| `407317999522242944` | 22.3646, +52.4389 | 574 | 14.51 | 0.91 | 1.48 (1.299) | 2303.1 | 0.609 | 148.9 | 4.915 | 0.85 | 25.0x (94 tr) | NS / ultra-massive WD regime |
| `4786110245252437632` | 75.4545, -47.2840 | 481 | 15.44 | 0.71 | 1.34 (1.239) | 1625.9 | 0.731 | 98.8 | 4.659 | 0.93 | 19.1x (74 tr) | eRASS1 L_X < 9.4e29 erg/s; GALEX clear |
| `4999856267763593088` | 12.1624, -38.9761 | 464 | 14.90 | 0.67 | 1.30 (1.195) | 2777.3 | 0.865 | 19.7 | 6.919 | 0.95 | 27.4x (97 tr) | High eccentricity (e=0.865); eRASS1 UL |

## 1. Gaia DR4 1544909842430404480 (M2 ~ 1.56 Msun, P = 1762.4 d, e = 0.596)

*Original submission: PR #158 · Evidence figure: `findings/images/gaia-dr4-dark-1544909842430404480-evidence.svg` · Code & data: `findings/code/gaia-dr4-class3-dark-companions/1544909842430404480/`*

### Evidence
Evaluated through `astro-hunter` 8-gate falsification pipeline (`ASTRO_DISCOVERY_PROTOCOL v1.0.0`, verdict=`STAGED_CANDIDATE`, tier=`CLASS_III_WD_COMPACT`, thresholds=`44aa0a5e70eb2afd`):
- **G1 (Known-Object & Novelty Gate):** `PASS` — Clear across all 7 checked novelty catalogs: Gaia DR4 bh_two_body_orbit, SIMBAD, Gaia DR3 NSS, Skydex, Zenodo, arXiv, OpenAlex
- **G2 (Spurious Scan-Angle Gate):** `PASS` — Clean astrometric flags & K35 scan-angle diagnostics (f2=81.78305, sig35=4.8321733, post-K35 log10FAP=-49.621147)
- **G3 (Crowding & Blend Gate):** `PASS` — No blended transits, multi-peak IPD, or bright close neighbors
- **G4 (Parallax Zero-Point & Physical Bounds):** `PASS` — plx/err=46.0, f(M)=0.60 Msun [WD_COMPACT_REGIME] (raw 0.73, 1sig-lo 0.48)
- **G5 (AMRF Dark-Companion Gate):** `PASS` — AMRF_corr=0.859 (raw=0.915, M1=0.95 [catalog_m1]) -> Class III dark-compact
- **G6 (Epoch CV: 5p vs 5p+scan3 vs 5p+orbit):** `PASS` — Leakage-free 5-fold CV RMS: 5p=0.723, 5p+scan3=0.718, 5p+orbit=0.095 mas (7.6x vs scan3, chi2/dof=1.72)
- **G7 (Negative Control & Split-Half Stability):** `PASS` — standardized_scan3_residual_permutation: p=0.020 (N=50), split-half RMS 0.091/0.078 mas (ratio 1.16)
- **G8 (Independent Solver & Catalog-Orbit Agreement):** `PASS` — Source-verified Powell (P=1738.83d, e=0.584, a0=2.319 mas) agrees with Nelder-Mead (dP=0.06%, da0=0.06%) and catalog NSS orbit

Sky-plane orbit plotted from measured Gaia DR4 Campbell angles (i, omega, Omega).

### Multi-Wavelength & Photometric Context
- Gaia DR4 `ap_xp` (GSP-Phot / FLAME): `Teff = 6035.1265 K`, `logg = 4.4424`, `[M/H] = -0.1491`, `A_G = 0.0367 mag`, `distance_gspphot = 1100.7 pc`, `R = 0.9878 Rsun`, `L = 1.2198936 Lsun`, `mass_flame = 1.0215367 Msun`, `age_flame = 3.358079 Gyr`.
- Gaia DR4 `ap_rvs` / `all_source_rvs`: `Teff_rvs_star = 5949.1323 K`
- Independent ground-based spectroscopy (China-VO LAMOST DR10 LRS (2 independent epochs)): 2 LAMOST DR10 spectra (`LAMOST J122146.04+462741.7`, G1V, `[Fe/H] = -0.46`): `obsid 145101160` (`2013-04-14`, `MJD 56396`, `S/N_i = 50.6`, `Teff = 5983 ± 57 K`, `logg = 4.32 ± 0.09`, `RV = -22.39 ± 5.74 km/s`) and `obsid 448501160` (`2016-03-29`, `MJD 57476`, `S/N_i = 95.2`, `Teff = 5934 ± 31 K`, `logg = 4.25 ± 0.04`, `RV = -50.26 ± 4.16 km/s`). Zero-point-free radial-velocity shift `ΔRV_obs = -27.87 ± 7.09 km/s` (`3.93σ` orbital motion) agrees with the zero-free-parameter 126-transit astrometric prediction `ΔRV_pred = -36.15 km/s` (`K1 = 19.35 km/s`, `i = 84.6°`) within `1.17σ` on the `ω = 321.4°` (`Ω = 204.1°`) branch while rejecting the opposite `ω = 141.4°` branch (`+36.15 km/s`) at `9.03σ`, and brackets Gaia DR4's 54-transit median RVS `RV = -30.70 ± 4.02 km/s` (`rv_assumed_sb2 = False`, `fraction_emission_lines = 0.0`).
- Ultraviolet (`STScI GALEX GR6/GR7`): 3 independent GALEX detections including Deep Imaging Survey (`DIS`: `NUV = 19.116 ± 0.007`, `GII`: `19.077 ± 0.017`, `AIS`: `19.056 ± 0.074`, `sep = 0.14"–0.51"`, `nuv_artifact = 0`), with `FUV` non-detection even in `DIS` — exact photospheric match for a metal-poor (`[Fe/H] = -0.46`) G1V dwarf (`NUV - G = 4.34`) and ruling out any hot young white dwarf.
- Optical multi-band surveys (SkyMapper DR4 / Pan-STARRS1 / TIC v8.2): TIC `307788419` (`Tmag = 14.3825`, `Teff = 5934.54 K`, `d = 954.126 pc`, `contratio = None`); PS1 DR2 (`g=15.067299842834473`, `r=14.746399879455566`, `i=14.659000396728516`, `z=14.672699928283691`); Gaia DR4 spatial neighbor audit: `0` neighbors within `10"`
- 2MASS (`12214604+4627416`, `ph_qual=AAA`, `cc_flg=000`): `J = 13.848`, `H = 13.603`, `Ks = 13.482` (`J - Ks = 0.366`)
- AllWISE (`J122146.04+462741.8`, `ph_qual=AAUU`, `cc_flags=0000`, `nb=1`, `na=0`): `W1 = 13.445`, `W2 = 13.463`, `W3 = 12.07` (`W1 - W2 = -0.018`, nearest-row sep=0.26", ext_flg=0)
- CatWISE2020 (`1854p469_b0-000627`, `cc_flags=0000`): `W1 = 13.427`, `W2 = 13.473` (`W1 - W2 = -0.046`)
- Quantitative SED & inner MS+MS triple falsification: At bias-corrected orbital distance `1020.7 pc` (`A_G = 0.0367 mag`, `A_Ks = 0.004 mag`): observed `M_Ks,0 = 3.433` vs single-primary model `3.4` and equal-mass inner MS+MS triple model `2.615` — observed star is `+0.82 mag` fainter than the MS+MS triple prediction (decisively ruling out a luminous main-sequence inner binary).
- X-ray coverage & upper limits: ROSAT 2RXS all-sky CLEAR (`L_X < 2.49e+31 erg/s`); 4XMM-DR14 / Chandra CSC / Swift 2SXPS CLEAR (outside eRASS1 DE_SKY).
- Radio, pulsar & variability archives: HEASARC NVSS/SUMSS, ASKAP RACS-low2/RACS-mid, ATNF Pulsars, Fermi 4FGL CLEAR; AAVSO VSX `0` match(es) within `30"`.
- Literature & preprint check: Automated Zenodo, arXiv, OpenAlex, and live macrogrants/skydex identifier/sky-cone checks (`2026-12-10`): `CLEAR`.

### Measured
- Source ID: `Gaia DR4 1544909842430404480` (`gaiadr4.nss_two_body_orbit`, solution `Orbital`)
- Coordinates (ICRS, J2017.5): RA = `185.44194352933778`, Dec = `46.46157227563062`
- Orbital period: `P = 1762.4446862590103 ± 63.402897 d`, eccentricity `e = 0.5958364388642563 ± 0.024315372`
- Photocenter semi-major axis: `a0 = 2.363906810271743 ± 0.073940456 mas`
- Parallax: `plx = 0.9196724683272003 ± 0.019988803 mas` (tentative zero-point bias `-0.06001572021068746 mas`)
- Photometry: `G = 14.771574`, `BP - RP = 0.7313528`, `Teff = 6035.1265 K`, `logg = 4.4424`, significance `31.970411`

### Inferred
- Primary mass `M1 = 0.9530658 Msun` (provenance: `catalog_m1`)
- Distance: `1087.3 pc` (raw) / `1020.7 pc` (zero-point corrected)
- Astrometric mass function: `f(M) = 0.6034 Msun` (zero-point corrected) vs `0.7294 Msun` (raw); conservative 1σ lower bound `0.481 Msun`
- Dark-companion mass (assuming zero companion flux): `M2 = 1.563 Msun` (1σ lower bound `1.377 Msun`), `AMRF = 0.8587`

### Follow-Up Ephemeris (2027 Observing Window)
- Predicted dark-companion RV semi-amplitude from astrometry: `K1 ~ 19.3 km/s` (`peak-to-peak ~ 38.7 km/s`) (astrometry-only: RV sign flips by ±180° until 2+ ground RVs break the node degeneracy)
- Next periastron passage: `2027-05-13`
- Next predicted RV extrema: `2031-01-25` (`+10.5 km/s`) and `2027-06-24` (`-28.2 km/s`)

### Confidence
Strong `CLASS_III` dark neutron-star candidate (`M2 = 1.56 Msun` at `nss_masses` `M1 = 0.953 Msun`, rising to `1.63–1.68 Msun` at FLAME/TIC `M1 = 1.02–1.08 Msun`) on a nearly edge-on (`i = 84.6°`) 1762-day orbit: independently corroborated by 126 Gaia DR4 astrometric transits (`5-fold CV = 7.6x`, `p = 0.020`, `N = 50`), 2 multi-epoch LAMOST DR10 optical spectra matching the astrometric `ΔRV` within `1.17σ` (resolving the 180° node at `9.03σ`), deep GALEX `DIS` FUV non-detection, `0` Gaia neighbors `<10"`, and 2MASS `AAA` SED ruling out an inner MS+MS triple by `+0.82 mag` in `Ks`. High-resolution ground spectroscopy across the 2027 window is still needed to measure full-phase `K1` and confirm single-lined spectra.

### Left out
Per-transit along-scan astrometry aggregated from AF1–AF9 CCDs using model-free 3.5σ MAD clipping (dropping Sky Mapper index 0 and any `blended` or `multipeak` transits; zero use of ESA `NssEpochFlags`). Exact transit counts and SHA-256 receipts are recorded in `dossier.json`.

### Open questions
1. High-resolution ground-based radial-velocity follow-up across the 2027 ephemeris window to measure spectroscopic `K1`, refine `M1`/`[Fe/H]`, and confirm single-lined (`SB1`) spectra.
2. Deep UV/X-ray/radio upper limits (GALEX/Swift/eROSITA/radio pulsar searches) to constrain compact-object cooling or magnetospheric emission.

### Reproduce
```bash
python3 findings/code/gaia-dr4-class3-dark-companions/1544909842430404480/reproduce.py
```

### Corrections
- 2026-12-10 (v2): Staged with automated 12-archive primary-observatory multi-wavelength audit (`verdict=SURVIVED_PR_READY`, `prior_art=CLEAR`, SED `ΔKs=+0.82` mag) and Zenodo/arXiv/OpenAlex novelty receipts.

## 2. Gaia DR4 407317999522242944 (M2 ~ 1.48 Msun, P = 2303.1 d, e = 0.609)

*Original submission: PR #159 · Evidence figure: `findings/images/gaia-dr4-dark-407317999522242944-evidence.svg` · Code & data: `findings/code/gaia-dr4-class3-dark-companions/407317999522242944/`*

### Evidence
Evaluated through `astro-hunter` 8-gate falsification pipeline (`ASTRO_DISCOVERY_PROTOCOL v1.0.0`, verdict=`STAGED_CANDIDATE`, tier=`CLASS_III_WD_COMPACT`, thresholds=`44aa0a5e70eb2afd`):
- **G1 (Known-Object & Novelty Gate):** `PASS` — Clear across all 7 checked novelty catalogs: Gaia DR4 bh_two_body_orbit, SIMBAD, Gaia DR3 NSS, Skydex, Zenodo, arXiv, OpenAlex
- **G2 (Spurious Scan-Angle Gate):** `PASS` — Clean astrometric flags & K35 scan-angle diagnostics (f2=130.10115, sig35=6.497045, post-K35 log10FAP=-40.723404)
- **G3 (Crowding & Blend Gate):** `PASS` — No blended transits, multi-peak IPD, or bright close neighbors
- **G4 (Parallax Zero-Point & Physical Bounds):** `PASS` — plx/err=115.8, f(M)=0.57 Msun [WD_COMPACT_REGIME] (raw 0.63, 1sig-lo 0.45)
- **G5 (AMRF Dark-Companion Gate):** `PASS` — AMRF_corr=0.854 (raw=0.885, M1=0.91 [catalog_m1]) -> Class III dark-compact
- **G6 (Epoch CV: 5p vs 5p+scan3 vs 5p+orbit):** `PASS` — Leakage-free 5-fold CV RMS: 5p=1.798, 5p+scan3=1.719, 5p+orbit=0.069 mas (25.0x vs scan3, chi2/dof=0.98)
- **G7 (Negative Control & Split-Half Stability):** `PASS` — standardized_scan3_residual_permutation: p=0.020 (N=50), split-half RMS 0.066/0.049 mas (ratio 1.34)
- **G8 (Independent Solver & Catalog-Orbit Agreement):** `PASS` — Source-verified Powell (P=2327.67d, e=0.597, a0=4.902 mas) agrees with Nelder-Mead (dP=0.00%, da0=0.00%) and catalog NSS orbit

Sky-plane orbit plotted from measured Gaia DR4 Campbell angles (i, omega, Omega).

### Multi-Wavelength & Photometric Context
- Gaia DR4 `ap_xp` (GSP-Phot / FLAME): `Teff = 5755.211 K`, `logg = 4.4399`, `[M/H] = 0.29`, `A_G = 0.628 mag`, `distance_gspphot = 754.5 pc`, `R = 1.0315 Rsun`, `L = 1.0739785 Lsun`, `mass_flame = 1.0753953 Msun`, `age_flame = 3.928544 Gyr`. **WARNING — BIASED DISTANCE:** `distance_gspphot = 754.5 pc` deviates by `31%` from the true orbital parallax distance `574.2 pc` (single-star/orbital parallax prior discrepancy (+31.4% vs orbital 574.2 pc)), inflating `R_gspphot`, `L_flame`, and `mass_flame`; use orbital distance + spectroscopic parameters below.
- Gaia DR4 `ap_rvs` / `all_source_rvs`: `Teff_calib = 6472.2603 K`, `Teff_ann = 5498.833 K`, `Teff_rvs_star = 5490.7075 K`, `logg = 4.872422`, `[M/H] = +0.18`, `[α/Fe] = -0.32`
- Ultraviolet (`STScI GALEX GR6/GR7`): `NUV_PHOTOSPHERIC` (`sep = 1.2"`, survey `AIS`, `NUV = 21.12275 ± 0.3131127`, `FUV = -999.0`)
- Optical multi-band surveys (SkyMapper DR4 / Pan-STARRS1 / TIC v8.2): TIC `308217374` (`Tmag = 14.0357`, `Teff = 5741 K`, `d = 632.583 pc`, `contratio = None`); PS1 DR2 (`g=15.212200164794922`, `r=14.593500137329102`, `i=14.34000015258789`, `z=14.228899955749512`); Gaia DR4 spatial neighbor audit: `0` neighbors within `10"`
- 2MASS (`01292752+5226199`, `ph_qual=AAA`, `cc_flg=000`): `J = 13.218`, `H = 12.861`, `Ks = 12.721` (`J - Ks = 0.497`)
- AllWISE (`J012927.50+522619.9`, `ph_qual=AAUU`, `cc_flags=0000`, `nb=1`, `na=0`): `W1 = 12.72`, `W2 = 12.757`, `W3 = 12.862` (`W1 - W2 = -0.037`, nearest-row sep=0.02", ext_flg=0)
- CatWISE2020 (`0221p530_b0-002918`, `cc_flags=0000`): `W1 = 12.693`, `W2 = 12.743` (`W1 - W2 = -0.05`)
- Quantitative SED & inner MS+MS triple falsification: At bias-corrected orbital distance `574.2 pc` (`A_G = 0.628 mag`, `A_Ks = 0.069 mag`): observed `M_Ks,0 = 3.857` vs single-primary model `3.559` and equal-mass inner MS+MS triple model `2.801` — observed star is `+1.06 mag` fainter than the MS+MS triple prediction (decisively ruling out a luminous main-sequence inner binary).
- X-ray coverage & upper limits: ROSAT 2RXS all-sky CLEAR (`L_X < 7.89e+30 erg/s`); 4XMM-DR14 / Chandra CSC / Swift 2SXPS CLEAR (outside eRASS1 DE_SKY).
- Radio, pulsar & variability archives: HEASARC NVSS/SUMSS, ASKAP RACS-low2/RACS-mid, ATNF Pulsars, Fermi 4FGL CLEAR; AAVSO VSX `0` match(es) within `30"`.
- Literature & preprint check: Automated Zenodo, arXiv, OpenAlex, and live macrogrants/skydex identifier/sky-cone checks (`2026-12-10`): `CLEAR`.

### Measured
- Source ID: `Gaia DR4 407317999522242944` (`gaiadr4.nss_two_body_orbit`, solution `Orbital`)
- Coordinates (ICRS, J2017.5): RA = `22.364586283928528`, Dec = `52.43886833408154`
- Orbital period: `P = 2303.089936506608 ± 70.17287 d`, eccentricity `e = 0.6085170256558421 ± 0.011283667`
- Photocenter semi-major axis: `a0 = 4.914733925563979 ± 0.23056683 mas`
- Parallax: `plx = 1.67929161072459 ± 0.014505473 mas` (tentative zero-point bias `-0.06213794096708176 mas`)
- Photometry: `G = 14.630538`, `BP - RP = 1.1300621`, `Teff = 5755.211 K`, `logg = 4.4399` *(GSP-Phot biased by parallax prior; see spectroscopic parameters above)*, significance `21.315876`

### Inferred
- Primary mass `M1 = 0.90858203 Msun` (provenance: `catalog_m1`)
- Distance: `595.5 pc` (raw) / `574.2 pc` (zero-point corrected)
- Astrometric mass function: `f(M) = 0.5654 Msun` (zero-point corrected) vs `0.6305 Msun` (raw); conservative 1σ lower bound `0.4496 Msun`
- Dark-companion mass (assuming zero companion flux): `M2 = 1.476 Msun` (1σ lower bound `1.299 Msun`), `AMRF = 0.8537`

### Follow-Up Ephemeris (2027 Observing Window)
- Predicted dark-companion RV semi-amplitude from astrometry: `K1 ~ 8.7 km/s` (`peak-to-peak ~ 17.5 km/s`) (astrometry-only: RV sign flips by ±180° until 2+ ground RVs break the node degeneracy)
- Next periastron passage: `2032-07-21`
- Next predicted RV extrema: `2032-05-01` (`+11.7 km/s`) and `2027-02-19` (`-5.7 km/s`)

### Confidence
Candidate status only pending independent ground-based radial-velocity spectroscopy (confirming K1 amplitude and ruling out an inner binary) and multi-band UV/optical/IR SED confirmation.

### Left out
Per-transit along-scan astrometry aggregated from AF1–AF9 CCDs using model-free 3.5σ MAD clipping (dropping Sky Mapper index 0 and any `blended` or `multipeak` transits; zero use of ESA `NssEpochFlags`). Exact transit counts and SHA-256 receipts are recorded in `dossier.json`.

### Open questions
1. High-resolution ground-based radial-velocity follow-up across the 2027 ephemeris window to measure spectroscopic `K1`, refine `M1`/`[Fe/H]`, and confirm single-lined (`SB1`) spectra.
2. Deep UV/X-ray/radio upper limits (GALEX/Swift/eROSITA/radio pulsar searches) to constrain compact-object cooling or magnetospheric emission.

### Reproduce
```bash
python3 findings/code/gaia-dr4-class3-dark-companions/407317999522242944/reproduce.py
```

### Corrections
- 2026-12-10 (v2): Staged with automated 12-archive primary-observatory multi-wavelength audit (`verdict=SURVIVED_PR_READY`, `prior_art=CLEAR`, SED `ΔKs=+1.06` mag) and Zenodo/arXiv/OpenAlex novelty receipts.

## 3. Gaia DR4 4786110245252437632 (M2 ~ 1.34 Msun, P = 1625.9 d, e = 0.731)

*Original submission: PR #161 · Evidence figure: `findings/images/gaia-dr4-dark-4786110245252437632-evidence.svg` · Code & data: `findings/code/gaia-dr4-class3-dark-companions/4786110245252437632/`*

### Evidence
Evaluated through `astro-hunter` 8-gate falsification pipeline (`ASTRO_DISCOVERY_PROTOCOL v1.0.0`, verdict=`STAGED_CANDIDATE`, tier=`CLASS_III_WD_COMPACT`, thresholds=`44aa0a5e70eb2afd`):
- **G1 (Known-Object & Novelty Gate):** `PASS` — Clear across all 7 checked novelty catalogs: Gaia DR4 bh_two_body_orbit, SIMBAD, Gaia DR3 NSS, Skydex, Zenodo, arXiv, OpenAlex
- **G2 (Spurious Scan-Angle Gate):** `PASS` — Clean astrometric flags & K35 scan-angle diagnostics (f2=81.68147, sig35=7.802271, post-K35 log10FAP=-20.270998)
- **G3 (Crowding & Blend Gate):** `PASS` — No blended transits, multi-peak IPD, or bright close neighbors
- **G4 (Parallax Zero-Point & Physical Bounds):** `PASS` — plx/err=107.6, f(M)=0.57 Msun [WD_COMPACT_REGIME] (raw 0.63, 1sig-lo 0.50)
- **G5 (AMRF Dark-Companion Gate):** `PASS` — AMRF_corr=0.928 (raw=0.958, M1=0.71 [catalog_m1]) -> Class III dark-compact
- **G6 (Epoch CV: 5p vs 5p+scan3 vs 5p+orbit):** `PASS` — Leakage-free 5-fold CV RMS: 5p=1.753, 5p+scan3=1.840, 5p+orbit=0.096 mas (19.1x vs scan3, chi2/dof=0.87)
- **G7 (Negative Control & Split-Half Stability):** `PASS` — standardized_scan3_residual_permutation: p=0.020 (N=50), split-half RMS 0.078/0.080 mas (ratio 1.02)
- **G8 (Independent Solver & Catalog-Orbit Agreement):** `PASS` — Source-verified Powell (P=1621.92d, e=0.722, a0=4.597 mas) agrees with Nelder-Mead (dP=0.01%, da0=0.02%) and catalog NSS orbit

Sky-plane orbit plotted from measured Gaia DR4 Campbell angles (i, omega, Omega).

### Multi-Wavelength & Photometric Context
- Gaia DR4 `ap_xp` (GSP-Phot / FLAME): `Teff = 4368.585 K`, `logg = 4.6126`, `[M/H] = 0.2971`, `A_G = 0.0464 mag`, `distance_gspphot = 472.3 pc`, `R = 0.6895 Rsun`, `L = 0.1510455 Lsun`, `mass_flame = 0.70605284 Msun`, `age_flame = 7.8384123 Gyr`.
- Gaia DR4 `ap_rvs` / `all_source_rvs`: `Teff_rvs_star = 4432.6 K`
- Ultraviolet (`STScI GALEX GR6/GR7`): `IN_FOOTPRINT CLEAR` (0 FUV/NUV detections within 3"; rules out hot young white dwarf / active CV).
- Optical multi-band surveys (SkyMapper DR4 / Pan-STARRS1 / TIC v8.2): TIC `161615330` (`Tmag = 14.7083`, `Teff = 4371 K`, `d = 488.597 pc`, `contratio = None`); SkyMapper DR4 (`g=16.0749`, `r=15.4292`, `i=14.9521`, `flags=3`); Gaia DR4 spatial neighbor audit: `2` neighbors within `10"`
- 2MASS (`05014905-4717027`, `ph_qual=AAA`, `cc_flg=000`): `J = 13.746`, `H = 13.086`, `Ks = 12.977` (`J - Ks = 0.769`)
- AllWISE (`J050149.05-471702.5`, `ph_qual=AACU`, `cc_flags=0000`, `nb=1`, `na=0`): `W1 = 12.819`, `W2 = 12.867`, `W3 = 12.889` (`W1 - W2 = -0.048`, nearest-row sep=0.17", ext_flg=0)
- CatWISE2020 (`0763m470_b0-000752`, `cc_flags=0000`): `W1 = 12.787`, `W2 = 12.872` (`W1 - W2 = -0.085`)
- Quantitative SED & inner MS+MS triple falsification: At bias-corrected orbital distance `481.4 pc` (`A_G = 0.0464 mag`, `A_Ks = 0.005 mag`): observed `M_Ks,0 = 4.559` vs single-primary model `4.432` and equal-mass inner MS+MS triple model `3.378` — observed star is `+1.18 mag` fainter than the MS+MS triple prediction (decisively ruling out a luminous main-sequence inner binary).
- X-ray coverage & upper limits: Direct MPE eROSITA eRASS1 DE_SKY (`field 76138`, `exp = 298.6 s`, `UL_B = 3.38e-14 erg/cm²/s`) -> `L_X < 9.38e+29 erg/s`; ROSAT 2RXS / 4XMM / CSC / Swift 2SXPS CLEAR.
- Radio, pulsar & variability archives: HEASARC NVSS/SUMSS, ASKAP RACS-low2/RACS-mid, ATNF Pulsars, Fermi 4FGL CLEAR; AAVSO VSX `0` match(es) within `30"`.
- Literature & preprint check: Automated Zenodo, arXiv, OpenAlex, and live macrogrants/skydex identifier/sky-cone checks (`2026-12-10`): `CLEAR`.

### Measured
- Source ID: `Gaia DR4 4786110245252437632` (`gaiadr4.nss_two_body_orbit`, solution `Orbital`)
- Coordinates (ICRS, J2017.5): RA = `75.45447905331814`, Dec = `-47.28403690595705`
- Orbital period: `P = 1625.8750582682767 ± 26.846977 d`, eccentricity `e = 0.7309085781123663 ± 0.018086286`
- Photocenter semi-major axis: `a0 = 4.658532667840619 ± 0.10779267 mas`
- Parallax: `plx = 2.012983563510022 ± 0.018709812 mas` (tentative zero-point bias `-0.06414500599504194 mas`)
- Photometry: `G = 15.4433`, `BP - RP = 1.4724417`, `Teff = 4368.585 K`, `logg = 4.6126`, significance `43.217525`

### Inferred
- Primary mass `M1 = 0.71167916 Msun` (provenance: `catalog_m1`)
- Distance: `496.8 pc` (raw) / `481.4 pc` (zero-point corrected)
- Astrometric mass function: `f(M) = 0.5693 Msun` (zero-point corrected) vs `0.6255 Msun` (raw); conservative 1σ lower bound `0.5 Msun`
- Dark-companion mass (assuming zero companion flux): `M2 = 1.337 Msun` (1σ lower bound `1.239 Msun`), `AMRF = 0.9283`

### Follow-Up Ephemeris (2027 Observing Window)
- Predicted dark-companion RV semi-amplitude from astrometry: `K1 ~ 22.0 km/s` (`peak-to-peak ~ 43.9 km/s`) (astrometry-only: RV sign flips by ±180° until 2+ ground RVs break the node degeneracy)
- Next periastron passage: `2031-04-13`
- Next predicted RV extrema: `2027-03-28` (`+13.7 km/s`) and `2031-03-09` (`-30.3 km/s`)

### Confidence
Candidate status only pending independent ground-based radial-velocity spectroscopy (confirming K1 amplitude and ruling out an inner binary) and multi-band UV/optical/IR SED confirmation.

### Left out
Per-transit along-scan astrometry aggregated from AF1–AF9 CCDs using model-free 3.5σ MAD clipping (dropping Sky Mapper index 0 and any `blended` or `multipeak` transits; zero use of ESA `NssEpochFlags`). Exact transit counts and SHA-256 receipts are recorded in `dossier.json`.

### Open questions
1. High-resolution ground-based radial-velocity follow-up across the 2027 ephemeris window to measure spectroscopic `K1`, refine `M1`/`[Fe/H]`, and confirm single-lined (`SB1`) spectra.
2. Deep UV/X-ray/radio upper limits (GALEX/Swift/eROSITA/radio pulsar searches) to constrain compact-object cooling or magnetospheric emission.

### Reproduce
```bash
python3 findings/code/gaia-dr4-class3-dark-companions/4786110245252437632/reproduce.py
```

### Corrections
- 2026-12-10 (v2): Staged with automated 12-archive primary-observatory multi-wavelength audit (`verdict=SURVIVED_PR_READY`, `prior_art=CLEAR`, SED `ΔKs=+1.18` mag) and Zenodo/arXiv/OpenAlex novelty receipts.

## 4. Gaia DR4 4999856267763593088 (M2 ~ 1.30 Msun, P = 2777.3 d, e = 0.865)

*Original submission: PR #160 · Evidence figure: `findings/images/gaia-dr4-dark-4999856267763593088-evidence.svg` · Code & data: `findings/code/gaia-dr4-class3-dark-companions/4999856267763593088/`*

### Evidence
Evaluated through `astro-hunter` 8-gate falsification pipeline (`ASTRO_DISCOVERY_PROTOCOL v1.0.0`, verdict=`STAGED_CANDIDATE`, tier=`CLASS_III_WD_COMPACT`, thresholds=`44aa0a5e70eb2afd`):
- **G1 (Known-Object & Novelty Gate):** `PASS` — Clear across all 7 checked novelty catalogs: Gaia DR4 bh_two_body_orbit, SIMBAD, Gaia DR3 NSS, Skydex, Zenodo, arXiv, OpenAlex
- **G2 (Spurious Scan-Angle Gate):** `PASS` — Clean astrometric flags & K35 scan-angle diagnostics (f2=178.45576, sig35=4.3089585, post-K35 log10FAP=-33.28493)
- **G3 (Crowding & Blend Gate):** `PASS` — No blended transits, multi-peak IPD, or bright close neighbors
- **G4 (Parallax Zero-Point & Physical Bounds):** `PASS` — plx/err=117.5, f(M)=0.57 Msun [WD_COMPACT_REGIME] (raw 0.63, 1sig-lo 0.49)
- **G5 (AMRF Dark-Companion Gate):** `PASS` — AMRF_corr=0.950 (raw=0.979, M1=0.67 [catalog_m1]) -> Class III dark-compact
- **G6 (Epoch CV: 5p vs 5p+scan3 vs 5p+orbit):** `PASS` — Leakage-free 5-fold CV RMS: 5p=2.734, 5p+scan3=2.547, 5p+orbit=0.093 mas (27.4x vs scan3, chi2/dof=1.29)
- **G7 (Negative Control & Split-Half Stability):** `PASS` — standardized_scan3_residual_permutation: p=0.020 (N=50), split-half RMS 0.106/0.050 mas (ratio 2.11)
- **G8 (Independent Solver & Catalog-Orbit Agreement):** `PASS` — Source-verified Powell (P=2757.64d, e=0.860, a0=6.887 mas) agrees with Nelder-Mead (dP=0.00%, da0=0.00%) and catalog NSS orbit

Sky-plane orbit plotted from measured Gaia DR4 Campbell angles (i, omega, Omega).

### Multi-Wavelength & Photometric Context
- Gaia DR4 `ap_xp` (GSP-Phot / FLAME): `Teff = 5076.267 K`, `logg = 4.5539`, `[M/H] = 0.6688`, `A_G = 0.1449 mag`, `distance_gspphot = 643.6 pc`, `R = 0.8309 Rsun`, `L = 0.40772563 Lsun`, `mass_flame = 0.90713733 Msun`, `age_flame = 5.8122063 Gyr`. **WARNING — BIASED DISTANCE:** `distance_gspphot = 643.6 pc` deviates by `39%` from the true orbital parallax distance `463.7 pc` (single-star/orbital parallax prior discrepancy (+38.8% vs orbital 463.7 pc)), inflating `R_gspphot`, `L_flame`, and `mass_flame`; use orbital distance + spectroscopic parameters below.
- Gaia DR4 `ap_rvs` / `all_source_rvs`: `Teff_calib = 4379.1616 K`, `Teff_ann = 5120.601 K`, `Teff_rvs_star = 4894.7 K`, `logg = 4.7066517`, `[M/H] = +0.76`, `[α/Fe] = -0.20`
- Ultraviolet (`STScI GALEX GR6/GR7`): `NUV_PHOTOSPHERIC` (`sep = 1.6"`, survey `AIS`, `NUV = 22.65844 ± 0.4096113`, `FUV = -999.0`)
- Optical multi-band surveys (SkyMapper DR4 / Pan-STARRS1 / TIC v8.2): TIC `183584342` (`Tmag = 14.2923`, `Teff = 4888 K`, `d = 500.827 pc`, `contratio = None`); SkyMapper DR4 (`g=15.3618`, `r=14.8448`, `i=14.566`, `flags=0`); Gaia DR4 spatial neighbor audit: `0` neighbors within `10"`
- 2MASS (`00483896-3858339`, `ph_qual=AAA`, `cc_flg=000`): `J = 13.455`, `H = 12.985`, `Ks = 12.9` (`J - Ks = 0.555`)
- AllWISE (`J004838.96-385833.9`, `ph_qual=AAUU`, `cc_flags=0000`, `nb=1`, `na=0`): `W1 = 12.815`, `W2 = 12.852`, `W3 = 11.961` (`W1 - W2 = -0.037`, nearest-row sep=0.02", ext_flg=0)
- CatWISE2020 (`0116m394_b0-000423`, `cc_flags=0000`): `W1 = 12.813`, `W2 = 12.862` (`W1 - W2 = -0.049`)
- Quantitative SED & inner MS+MS triple falsification: At bias-corrected orbital distance `463.7 pc` (`A_G = 0.1449 mag`, `A_Ks = 0.016 mag`): observed `M_Ks,0 = 4.553` vs single-primary model `4.656` and equal-mass inner MS+MS triple model `3.511` — observed star is `+1.04 mag` fainter than the MS+MS triple prediction (decisively ruling out a luminous main-sequence inner binary).
- X-ray coverage & upper limits: Direct MPE eROSITA eRASS1 DE_SKY (`field 13129`, `exp = 101.1 s`, `UL_B = 1.05e-13 erg/cm²/s`) -> `L_X < 2.70e+30 erg/s`; ROSAT 2RXS / 4XMM / CSC / Swift 2SXPS CLEAR.
- Radio, pulsar & variability archives: HEASARC NVSS/SUMSS, ASKAP RACS-low2/RACS-mid, ATNF Pulsars, Fermi 4FGL CLEAR; AAVSO VSX `0` match(es) within `30"`.
- Literature & preprint check: Automated Zenodo, arXiv, OpenAlex, and live macrogrants/skydex identifier/sky-cone checks (`2026-12-10`): `CLEAR`.

### Measured
- Source ID: `Gaia DR4 4999856267763593088` (`gaiadr4.nss_two_body_orbit`, solution `Orbital`)
- Coordinates (ICRS, J2017.5): RA = `12.162354066098091`, Dec = `-38.97608719001007`
- Orbital period: `P = 2777.3491317036514 ± 94.182556 d`, eccentricity `e = 0.8647431231306014 ± 0.009111186`
- Photocenter semi-major axis: `a0 = 6.919458827951173 ± 0.13043292 mas`
- Parallax: `plx = 2.0926783007011887 ± 0.01780436 mas` (tentative zero-point bias `-0.0638017307549959 mas`)
- Photometry: `G = 14.896618`, `BP - RP = 1.1575308`, `Teff = 5076.267 K`, `logg = 4.5539` *(GSP-Phot biased by parallax prior; see spectroscopic parameters above)*, significance `53.049942`

### Inferred
- Primary mass `M1 = 0.66674733 Msun` (provenance: `catalog_m1`)
- Distance: `477.9 pc` (raw) / `463.7 pc` (zero-point corrected)
- Astrometric mass function: `f(M) = 0.5713 Msun` (zero-point corrected) vs `0.6252 Msun` (raw); conservative 1σ lower bound `0.4925 Msun`
- Dark-companion mass (assuming zero companion flux): `M2 = 1.305 Msun` (1σ lower bound `1.195 Msun`), `AMRF = 0.9498`

### Follow-Up Ephemeris (2027 Observing Window)
- Predicted dark-companion RV semi-amplitude from astrometry: `K1 ~ 9.3 km/s` (`peak-to-peak ~ 18.7 km/s`) (astrometry-only: RV sign flips by ±180° until 2+ ground RVs break the node degeneracy)
- Next periastron passage: `2032-07-01`
- Next predicted RV extrema: `2032-07-09` (`+16.4 km/s`) and `2031-07-18` (`-2.3 km/s`)

### Confidence
Candidate status only pending independent ground-based radial-velocity spectroscopy (confirming K1 amplitude and ruling out an inner binary) and multi-band UV/optical/IR SED confirmation.

### Left out
Per-transit along-scan astrometry aggregated from AF1–AF9 CCDs using model-free 3.5σ MAD clipping (dropping Sky Mapper index 0 and any `blended` or `multipeak` transits; zero use of ESA `NssEpochFlags`). Exact transit counts and SHA-256 receipts are recorded in `dossier.json`.

### Open questions
1. High-resolution ground-based radial-velocity follow-up across the 2027 ephemeris window to measure spectroscopic `K1`, refine `M1`/`[Fe/H]`, and confirm single-lined (`SB1`) spectra.
2. Deep UV/X-ray/radio upper limits (GALEX/Swift/eROSITA/radio pulsar searches) to constrain compact-object cooling or magnetospheric emission.

### Reproduce
```bash
python3 findings/code/gaia-dr4-class3-dark-companions/4999856267763593088/reproduce.py
```

### Corrections
- 2026-12-10 (v2): Staged with automated 12-archive primary-observatory multi-wavelength audit (`verdict=SURVIVED_PR_READY`, `prior_art=CLEAR`, SED `ΔKs=+1.04` mag) and Zenodo/arXiv/OpenAlex novelty receipts.
