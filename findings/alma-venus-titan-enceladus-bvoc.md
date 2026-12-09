---
id: alma-venus-titan-enceladus-bvoc
name: Public ALMA Cube Upper Limits on Venus (DMS/CH₃Cl), Titan (CH₃Cl) & Enceladus (CH₃SH/H₂S/SO₂)
batch_count: 3
short_description: Matched-filter ALMA null limits on Venus DMS/CH₃Cl, Titan CH₃Cl & Enceladus + 15.65σ HCN control
subtitle: 4 public ALMA science cubes in SOURCE rest frame · Venus, Titan & Enceladus · +15.65σ Titan HCN validation
claim: Direct matched-filter reductions of 4 public ALMA science cubes in SOURCE rest frame — validated by a +15.65σ Titan
  HCN 3–2 positive control (−0.11 km/s from rest) — set empirical 3σ upper limits on Venus DMS (<8.5–59 ppm), Venus CH₃Cl
  (<14–100 ppb), Titan CH₃Cl (<0.027–0.090 Jy km/s), and Enceladus CH₃SH/CH₃OH/H₂S/SO₂, while documenting three missing archived
  cubes.
claim_type: null-result
status: candidate
kind: planetary-submm-spectroscopy-null
moving: false
discoverer: Rhys Sullivan (@RhysSullivan)
discovered_date: '2026-12-08'
viewer: data-plot
identifiers:
- ALMA 2015.1.01531.S
- ALMA 2016.1.01206.S
- ALMA 2021.1.00704.S
- ALMA 2017.1.01555.S
- ALMA 2013.1.00459.S
summary_rows:
- label: positive ctrl
  value: 'Titan HCN 3–2: +15.65σ'
  dim: 265.88634 GHz (−0.11 km/s in SOURCE frame)
- label: Venus DMS
  value: < 8.5–59 ppm (3σ)
  dim: N < 1.5–6.6×10¹⁷ cm⁻² (P ≤ 0.17–5 mbar)
- label: Venus CH₃Cl
  value: < 14–100 ppb (3σ)
  dim: N < 1.8×10¹³–1.3×10¹⁵ cm⁻² (0.5–5 MHz)
- label: Titan CH₃Cl
  value: < 0.027–0.090 Jy km/s
  dim: N < 0.99–3.3×10¹⁴ cm⁻² (J=10–9, K=0–3)
- label: archive gaps
  value: 3 missing cubes logged
  dim: Titan PH₃ spw31 · Enceladus CH₃Cl spw23 · β Pic
viewer_data:
  export_pill: Titan HCN +15.65σ (−0.11 km/s) · 0 BVOC detections across 4 ALMA cubes
  plot:
    mode: spectrum
    x_label: Rest Frequency in SOURCE Frame (GHz)
    y_label: Titan spw29 Aperture Flux Density (Jy)
    x_min: 265.69
    x_max: 265.93
    y_min: -0.02
    y_max: 0.68
    y_ref: 0.0
    legend_pos: top-left
    highlight_x:
    - 265.743
    - 265.757
    highlight_label: CH₃Cl J=10–9 NULL WINDOW
    annotations:
    - x: 265.75
      y: 0.28
      text: 'CH₃Cl J=10–9: +0.55σ (<0.027 Jy km/s)'
      align: left
      color: '#d97706'
    - x: 265.886
      y: 0.635
      text: 'HCN 3–2: +15.65σ (−0.11 km/s)'
      align: right
      color: '#0f766e'
    series:
    - label: Titan On-Source Aperture (r < 0.6″, 240 ch)
      color: '#0f766e'
      style: line+points
      points:
      - - 265.69358
        - 0.0449
      - - 265.69456
        - 0.0506
      - - 265.69554
        - 0.0345
      - - 265.69651
        - 0.0434
      - - 265.69749
        - 0.0346
      - - 265.69846
        - 0.0519
      - - 265.69944
        - 0.0459
      - - 265.70042
        - 0.0407
      - - 265.70139
        - 0.0277
      - - 265.70237
        - 0.0241
      - - 265.70335
        - 0.0502
      - - 265.70432
        - 0.054
      - - 265.7053
        - 0.0546
      - - 265.70628
        - 0.0359
      - - 265.70725
        - 0.0723
      - - 265.70823
        - 0.0488
      - - 265.70921
        - 0.0138
      - - 265.71019
        - 0.022
      - - 265.71116
        - 0.0209
      - - 265.71214
        - 0.0469
      - - 265.71312
        - 0.0613
      - - 265.71409
        - 0.0374
      - - 265.71507
        - 0.0219
      - - 265.71605
        - 0.0254
      - - 265.71702
        - 0.0157
      - - 265.718
        - 0.0449
      - - 265.71898
        - 0.055
      - - 265.71995
        - 0.0597
      - - 265.72093
        - 0.0445
      - - 265.72191
        - 0.0608
      - - 265.72288
        - 0.0733
      - - 265.72386
        - 0.0584
      - - 265.72484
        - 0.0418
      - - 265.72581
        - 0.0193
      - - 265.72679
        - 0.0327
      - - 265.72777
        - 0.073
      - - 265.72874
        - 0.0724
      - - 265.72972
        - 0.0753
      - - 265.7307
        - 0.0718
      - - 265.73167
        - 0.0713
      - - 265.73265
        - 0.0582
      - - 265.73363
        - 0.0735
      - - 265.7346
        - 0.0713
      - - 265.73558
        - 0.0401
      - - 265.73656
        - 0.0345
      - - 265.73753
        - 0.0497
      - - 265.73851
        - 0.0498
      - - 265.73949
        - 0.0401
      - - 265.74046
        - 0.0306
      - - 265.74144
        - 0.0508
      - - 265.74242
        - 0.0661
      - - 265.74339
        - 0.0636
      - - 265.74437
        - 0.0606
      - - 265.74535
        - 0.0689
      - - 265.74632
        - 0.0649
      - - 265.7473
        - 0.0356
      - - 265.74828
        - 0.0381
      - - 265.74925
        - 0.0732
      - - 265.75023
        - 0.0664
      - - 265.75121
        - 0.0581
      - - 265.75218
        - 0.0931
      - - 265.75316
        - 0.078
      - - 265.75414
        - 0.0483
      - - 265.75511
        - 0.0706
      - - 265.75609
        - 0.0808
      - - 265.75707
        - 0.0732
      - - 265.75804
        - 0.0872
      - - 265.75902
        - 0.0422
      - - 265.76
        - 0.0765
      - - 265.76097
        - 0.078
      - - 265.76195
        - 0.0725
      - - 265.76293
        - 0.0744
      - - 265.7639
        - 0.0545
      - - 265.76488
        - 0.0697
      - - 265.76586
        - 0.0809
      - - 265.76683
        - 0.0533
      - - 265.76781
        - 0.0585
      - - 265.76879
        - 0.0904
      - - 265.76976
        - 0.0774
      - - 265.77074
        - 0.0811
      - - 265.77172
        - 0.1199
      - - 265.77269
        - 0.0946
      - - 265.77367
        - 0.081
      - - 265.77465
        - 0.0509
      - - 265.77562
        - 0.0642
      - - 265.7766
        - 0.0902
      - - 265.77758
        - 0.0893
      - - 265.77855
        - 0.0786
      - - 265.77953
        - 0.1169
      - - 265.78051
        - 0.1131
      - - 265.78148
        - 0.12
      - - 265.78246
        - 0.1068
      - - 265.78344
        - 0.1137
      - - 265.78442
        - 0.1055
      - - 265.78539
        - 0.0863
      - - 265.78637
        - 0.1055
      - - 265.78735
        - 0.107
      - - 265.78832
        - 0.1243
      - - 265.7893
        - 0.1189
      - - 265.79028
        - 0.0886
      - - 265.79125
        - 0.0909
      - - 265.79223
        - 0.0806
      - - 265.79321
        - 0.1061
      - - 265.79418
        - 0.11
      - - 265.79516
        - 0.1009
      - - 265.79613
        - 0.1164
      - - 265.79711
        - 0.1211
      - - 265.79809
        - 0.1094
      - - 265.79906
        - 0.1041
      - - 265.80004
        - 0.105
      - - 265.80102
        - 0.0996
      - - 265.80199
        - 0.1146
      - - 265.80297
        - 0.0881
      - - 265.80395
        - 0.1024
      - - 265.80493
        - 0.0981
      - - 265.8059
        - 0.1032
      - - 265.80688
        - 0.1115
      - - 265.80786
        - 0.1154
      - - 265.80883
        - 0.1401
      - - 265.80981
        - 0.1394
      - - 265.81079
        - 0.1447
      - - 265.81176
        - 0.117
      - - 265.81274
        - 0.1371
      - - 265.81372
        - 0.1419
      - - 265.81469
        - 0.1338
      - - 265.81567
        - 0.1381
      - - 265.81665
        - 0.1249
      - - 265.81762
        - 0.1519
      - - 265.8186
        - 0.1679
      - - 265.81958
        - 0.1467
      - - 265.82055
        - 0.1386
      - - 265.82153
        - 0.1721
      - - 265.82251
        - 0.1647
      - - 265.82348
        - 0.167
      - - 265.82446
        - 0.153
      - - 265.82544
        - 0.1241
      - - 265.82641
        - 0.1524
      - - 265.82739
        - 0.188
      - - 265.82837
        - 0.1867
      - - 265.82934
        - 0.1799
      - - 265.83032
        - 0.1436
      - - 265.8313
        - 0.1577
      - - 265.83227
        - 0.1376
      - - 265.83325
        - 0.1763
      - - 265.83423
        - 0.207
      - - 265.8352
        - 0.1704
      - - 265.83618
        - 0.1787
      - - 265.83716
        - 0.1783
      - - 265.83813
        - 0.1737
      - - 265.83911
        - 0.1879
      - - 265.84009
        - 0.2145
      - - 265.84106
        - 0.2095
      - - 265.84204
        - 0.2044
      - - 265.84302
        - 0.2056
      - - 265.84399
        - 0.2101
      - - 265.84497
        - 0.2157
      - - 265.84595
        - 0.2154
      - - 265.84692
        - 0.2103
      - - 265.8479
        - 0.2124
      - - 265.84888
        - 0.2116
      - - 265.84985
        - 0.2062
      - - 265.85083
        - 0.2066
      - - 265.85181
        - 0.2346
      - - 265.85278
        - 0.2902
      - - 265.85376
        - 0.2601
      - - 265.85474
        - 0.2517
      - - 265.85571
        - 0.2265
      - - 265.85669
        - 0.1972
      - - 265.85767
        - 0.2242
      - - 265.85864
        - 0.2419
      - - 265.85962
        - 0.2321
      - - 265.8606
        - 0.2404
      - - 265.86157
        - 0.2554
      - - 265.86255
        - 0.2446
      - - 265.86353
        - 0.254
      - - 265.8645
        - 0.2431
      - - 265.86548
        - 0.2404
      - - 265.86646
        - 0.264
      - - 265.86744
        - 0.2438
      - - 265.86841
        - 0.2694
      - - 265.86939
        - 0.2904
      - - 265.87036
        - 0.2923
      - - 265.87134
        - 0.308
      - - 265.87232
        - 0.3108
      - - 265.87329
        - 0.3165
      - - 265.87427
        - 0.3177
      - - 265.87525
        - 0.316
      - - 265.87622
        - 0.3173
      - - 265.8772
        - 0.3257
      - - 265.87818
        - 0.3544
      - - 265.87916
        - 0.3352
      - - 265.88013
        - 0.3404
      - - 265.88111
        - 0.3574
      - - 265.88209
        - 0.3617
      - - 265.88306
        - 0.3892
      - - 265.88404
        - 0.4516
      - - 265.88502
        - 0.5621
      - - 265.88599
        - 0.6167
      - - 265.88697
        - 0.5193
      - - 265.88795
        - 0.4794
      - - 265.88892
        - 0.4467
      - - 265.8899
        - 0.3283
      - - 265.89087
        - 0.3712
      - - 265.89185
        - 0.3429
      - - 265.89283
        - 0.3386
      - - 265.89381
        - 0.3373
      - - 265.89478
        - 0.3381
      - - 265.89576
        - 0.3332
      - - 265.89674
        - 0.3409
      - - 265.89771
        - 0.3219
      - - 265.89869
        - 0.3023
      - - 265.89967
        - 0.3192
      - - 265.90064
        - 0.2945
      - - 265.90162
        - 0.2775
      - - 265.9026
        - 0.292
      - - 265.90357
        - 0.2856
      - - 265.90455
        - 0.2481
      - - 265.90553
        - 0.2843
      - - 265.9065
        - 0.294
      - - 265.90748
        - 0.2782
      - - 265.90846
        - 0.2981
      - - 265.90943
        - 0.2649
      - - 265.91041
        - 0.2668
      - - 265.91139
        - 0.2365
      - - 265.91236
        - 0.2429
      - - 265.91334
        - 0.2317
      - - 265.91432
        - 0.2287
      - - 265.91529
        - 0.2342
      - - 265.91627
        - 0.2493
      - - 265.91725
        - 0.2254
      - - 265.91822
        - 0.221
      - - 265.9192
        - 0.2227
      - - 265.92018
        - 0.2356
      - - 265.92115
        - 0.2292
      - - 265.92213
        - 0.2081
      - - 265.92311
        - 0.2079
      - - 265.92408
        - 0.2201
      - - 265.92506
        - 0.1994
      - - 265.92604
        - 0.2238
      - - 265.92701
        - 0.2039
    - label: Off-Source Control Aperture (240 ch)
      color: '#94a3b8'
      style: line
      dashed: true
      points:
      - - 265.69358
        - 0.0339
      - - 265.69456
        - 0.0338
      - - 265.69554
        - 0.04
      - - 265.69651
        - 0.0385
      - - 265.69749
        - 0.0376
      - - 265.69846
        - 0.0315
      - - 265.69944
        - 0.0337
      - - 265.70042
        - 0.0436
      - - 265.70139
        - 0.0393
      - - 265.70237
        - 0.0439
      - - 265.70335
        - 0.0388
      - - 265.70432
        - 0.0395
      - - 265.7053
        - 0.0381
      - - 265.70628
        - 0.0386
      - - 265.70725
        - 0.0369
      - - 265.70823
        - 0.0331
      - - 265.70921
        - 0.0312
      - - 265.71019
        - 0.0282
      - - 265.71116
        - 0.0386
      - - 265.71214
        - 0.0392
      - - 265.71312
        - 0.0359
      - - 265.71409
        - 0.0355
      - - 265.71507
        - 0.0309
      - - 265.71605
        - 0.0321
      - - 265.71702
        - 0.0414
      - - 265.718
        - 0.0414
      - - 265.71898
        - 0.036
      - - 265.71995
        - 0.0411
      - - 265.72093
        - 0.0398
      - - 265.72191
        - 0.0366
      - - 265.72288
        - 0.0407
      - - 265.72386
        - 0.0475
      - - 265.72484
        - 0.0441
      - - 265.72581
        - 0.0364
      - - 265.72679
        - 0.0356
      - - 265.72777
        - 0.0336
      - - 265.72874
        - 0.0403
      - - 265.72972
        - 0.0395
      - - 265.7307
        - 0.0392
      - - 265.73167
        - 0.0376
      - - 265.73265
        - 0.0456
      - - 265.73363
        - 0.0422
      - - 265.7346
        - 0.0364
      - - 265.73558
        - 0.0475
      - - 265.73656
        - 0.0441
      - - 265.73753
        - 0.0438
      - - 265.73851
        - 0.0419
      - - 265.73949
        - 0.0435
      - - 265.74046
        - 0.0473
      - - 265.74144
        - 0.0493
      - - 265.74242
        - 0.0456
      - - 265.74339
        - 0.0437
      - - 265.74437
        - 0.0466
      - - 265.74535
        - 0.045
      - - 265.74632
        - 0.055
      - - 265.7473
        - 0.0533
      - - 265.74828
        - 0.0441
      - - 265.74925
        - 0.0498
      - - 265.75023
        - 0.0495
      - - 265.75121
        - 0.0491
      - - 265.75218
        - 0.0533
      - - 265.75316
        - 0.0492
      - - 265.75414
        - 0.0517
      - - 265.75511
        - 0.0507
      - - 265.75609
        - 0.0575
      - - 265.75707
        - 0.0488
      - - 265.75804
        - 0.049
      - - 265.75902
        - 0.055
      - - 265.76
        - 0.056
      - - 265.76097
        - 0.0505
      - - 265.76195
        - 0.0528
      - - 265.76293
        - 0.0591
      - - 265.7639
        - 0.0553
      - - 265.76488
        - 0.0585
      - - 265.76586
        - 0.0609
      - - 265.76683
        - 0.0529
      - - 265.76781
        - 0.0582
      - - 265.76879
        - 0.0513
      - - 265.76976
        - 0.0561
      - - 265.77074
        - 0.0593
      - - 265.77172
        - 0.0501
      - - 265.77269
        - 0.0535
      - - 265.77367
        - 0.0574
      - - 265.77465
        - 0.0622
      - - 265.77562
        - 0.0599
      - - 265.7766
        - 0.0631
      - - 265.77758
        - 0.0669
      - - 265.77855
        - 0.0653
      - - 265.77953
        - 0.0588
      - - 265.78051
        - 0.0582
      - - 265.78148
        - 0.0651
      - - 265.78246
        - 0.0613
      - - 265.78344
        - 0.066
      - - 265.78442
        - 0.0647
      - - 265.78539
        - 0.0613
      - - 265.78637
        - 0.0668
      - - 265.78735
        - 0.0633
      - - 265.78832
        - 0.063
      - - 265.7893
        - 0.0665
      - - 265.79028
        - 0.0762
      - - 265.79125
        - 0.068
      - - 265.79223
        - 0.0644
      - - 265.79321
        - 0.0718
      - - 265.79418
        - 0.0708
      - - 265.79516
        - 0.067
      - - 265.79613
        - 0.0675
      - - 265.79711
        - 0.0654
      - - 265.79809
        - 0.0769
      - - 265.79906
        - 0.074
      - - 265.80004
        - 0.0713
      - - 265.80102
        - 0.0755
      - - 265.80199
        - 0.0768
      - - 265.80297
        - 0.0718
      - - 265.80395
        - 0.0716
      - - 265.80493
        - 0.0737
      - - 265.8059
        - 0.0762
      - - 265.80688
        - 0.0753
      - - 265.80786
        - 0.0763
      - - 265.80883
        - 0.0763
      - - 265.80981
        - 0.0796
      - - 265.81079
        - 0.0765
      - - 265.81176
        - 0.0851
      - - 265.81274
        - 0.082
      - - 265.81372
        - 0.0803
      - - 265.81469
        - 0.0732
      - - 265.81567
        - 0.0711
      - - 265.81665
        - 0.074
      - - 265.81762
        - 0.0794
      - - 265.8186
        - 0.0777
      - - 265.81958
        - 0.0828
      - - 265.82055
        - 0.0814
      - - 265.82153
        - 0.083
      - - 265.82251
        - 0.0879
      - - 265.82348
        - 0.0899
      - - 265.82446
        - 0.0894
      - - 265.82544
        - 0.0893
      - - 265.82641
        - 0.0829
      - - 265.82739
        - 0.0899
      - - 265.82837
        - 0.0883
      - - 265.82934
        - 0.0926
      - - 265.83032
        - 0.0931
      - - 265.8313
        - 0.0905
      - - 265.83227
        - 0.0939
      - - 265.83325
        - 0.0976
      - - 265.83423
        - 0.0949
      - - 265.8352
        - 0.1011
      - - 265.83618
        - 0.1073
      - - 265.83716
        - 0.1007
      - - 265.83813
        - 0.104
      - - 265.83911
        - 0.1008
      - - 265.84009
        - 0.0949
      - - 265.84106
        - 0.1065
      - - 265.84204
        - 0.1104
      - - 265.84302
        - 0.1043
      - - 265.84399
        - 0.1056
      - - 265.84497
        - 0.1063
      - - 265.84595
        - 0.1056
      - - 265.84692
        - 0.1043
      - - 265.8479
        - 0.1077
      - - 265.84888
        - 0.1121
      - - 265.84985
        - 0.1141
      - - 265.85083
        - 0.1132
      - - 265.85181
        - 0.123
      - - 265.85278
        - 0.1378
      - - 265.85376
        - 0.1195
      - - 265.85474
        - 0.1193
      - - 265.85571
        - 0.1142
      - - 265.85669
        - 0.1249
      - - 265.85767
        - 0.1261
      - - 265.85864
        - 0.1233
      - - 265.85962
        - 0.1171
      - - 265.8606
        - 0.1127
      - - 265.86157
        - 0.1229
      - - 265.86255
        - 0.122
      - - 265.86353
        - 0.124
      - - 265.8645
        - 0.1254
      - - 265.86548
        - 0.1294
      - - 265.86646
        - 0.1356
      - - 265.86744
        - 0.1339
      - - 265.86841
        - 0.1313
      - - 265.86939
        - 0.1349
      - - 265.87036
        - 0.1294
      - - 265.87134
        - 0.1333
      - - 265.87232
        - 0.1394
      - - 265.87329
        - 0.1325
      - - 265.87427
        - 0.1385
      - - 265.87525
        - 0.1393
      - - 265.87622
        - 0.1467
      - - 265.8772
        - 0.1421
      - - 265.87818
        - 0.1413
      - - 265.87916
        - 0.1475
      - - 265.88013
        - 0.1523
      - - 265.88111
        - 0.1588
      - - 265.88209
        - 0.1588
      - - 265.88306
        - 0.1604
      - - 265.88404
        - 0.1663
      - - 265.88502
        - 0.1788
      - - 265.88599
        - 0.184
      - - 265.88697
        - 0.1886
      - - 265.88795
        - 0.1818
      - - 265.88892
        - 0.1834
      - - 265.8899
        - 0.1727
      - - 265.89087
        - 0.159
      - - 265.89185
        - 0.1538
      - - 265.89283
        - 0.1507
      - - 265.89381
        - 0.1556
      - - 265.89478
        - 0.1454
      - - 265.89576
        - 0.1442
      - - 265.89674
        - 0.137
      - - 265.89771
        - 0.1416
      - - 265.89869
        - 0.1415
      - - 265.89967
        - 0.1323
      - - 265.90064
        - 0.1289
      - - 265.90162
        - 0.1353
      - - 265.9026
        - 0.1333
      - - 265.90357
        - 0.139
      - - 265.90455
        - 0.141
      - - 265.90553
        - 0.1331
      - - 265.9065
        - 0.1256
      - - 265.90748
        - 0.1254
      - - 265.90846
        - 0.1258
      - - 265.90943
        - 0.122
      - - 265.91041
        - 0.1234
      - - 265.91139
        - 0.1194
      - - 265.91236
        - 0.115
      - - 265.91334
        - 0.1198
      - - 265.91432
        - 0.122
      - - 265.91529
        - 0.1271
      - - 265.91627
        - 0.1191
      - - 265.91725
        - 0.1136
      - - 265.91822
        - 0.1174
      - - 265.9192
        - 0.1162
      - - 265.92018
        - 0.1075
      - - 265.92115
        - 0.1079
      - - 265.92213
        - 0.1094
      - - 265.92311
        - 0.1208
      - - 265.92408
        - 0.1113
      - - 265.92506
        - 0.1105
      - - 265.92604
        - 0.1067
      - - 265.92701
        - 0.1024
reproduce:
  command: python3 findings/code/alma-venus-titan-enceladus-bvoc/wave2_alma_mine_cubes.py
  data_inputs: 'Public ALMA Science Archive DataLink products: Venus 2015.1.01531.S (48.5 MB) & 2016.1.01206.S (104 MB) ARI-L
    cubes, Titan 2021.1.00704.S spw29 (35.7 GB cube via 294 MB HTTP open-range slab reads), and Enceladus 2017.1.01555.S spw25
    (358 MB); JPL/CDMS line catalogs + DMS (Sanz-Novo et al. 2025).'
  files:
  - path: findings/code/alma-venus-titan-enceladus-bvoc/wave2_alma_mine_cubes.py
    label: Aperture extraction, JPL/CDMS matched filter, empirical sliding-bandpass noise, and column limits
  - path: findings/code/alma-venus-titan-enceladus-bvoc/wave2_alma_datalink_walk.py
    label: Recursive ALMA DataLink archive inventory walker
  - path: findings/code/alma-venus-titan-enceladus-bvoc/wave2_alma_titan_rangefetch.py
    label: HTTP open-range FITS slab fetcher for 35.7 GB Titan spw29 cube
  - path: findings/code/alma-venus-titan-enceladus-bvoc/wave2_alma_cubes.json
    label: Complete per-cluster matched-filter amplitudes, empirical sigmas, off-source controls, and limits (70 KB)
  - path: findings/code/alma-venus-titan-enceladus-bvoc/titan_spw29_spectrum.csv
    label: Extracted 240-channel Titan spw29 on-source and off-source ALMA spectrum (8.4 KB)
credit:
  observed_by: ALMA (public archive projects 2015.1.01531.S, 2016.1.01206.S, 2021.1.00704.S, 2017.1.01555.S)
  measured_by: Rhys Sullivan (with AI coding agents)
  found_by: Rhys Sullivan (@RhysSullivan)
data:
  survey: ALMA Science Archive (ARI-L & PI science cubes)
  release: Public ALMA DataLink products (queried Dec 2026)
  usage_rules: Public ALMA archival data (ESO/NAOJ/NRAO)
known_check:
  date: '2026-12-09'
  sources:
  - ALMA Science Archive DataLink (recursive audit)
  - JPL Molecular Spectroscopy Catalog & CDMS
  - Sanz-Novo et al. 2025 (DMS rotational line list)
  - JPL Horizons (ephemeris & angular diameters)
  - arXiv / Skydex
  result: Direct matched-filter BVOC upper limits across 4 public ALMA cubes in SOURCE rest frame, plus explicit audit documenting
    missing archived cubes for Titan PH₃ spw31, Enceladus CH₃Cl spw23, and β Pic Band 8.
reported_to: not yet
---
## Evidence
Direct matched-filter spectroscopy of **4 public ALMA science cubes** covering Venus, Titan, and Enceladus yields **zero biogenic volatile organic compound (BVOC) detections** (every DMS, CH₃Cl, CH₃SH, and CH₃OH amplitude sits within `±2.8σ` empirical noise, well below the `4σ` candidate threshold):
- **Positive control & velocity-frame validation:** All four cubes carry `SPECSYS = 'SOURCE'` (already shifted to each target's ephemeris rest frame, removing Horizons topocentric shifts of `+6.9` to `+34.1 km/s` and `−28.7 km/s`). In the same Titan spw29 slab used for CH₃Cl, **HCN 3–2 is cleanly recovered at `+15.65σ`** with fitted centroid `265886.34 MHz` vs rest `265886.43 MHz` (**`−0.11 km/s`**; fitted integrated flux `1.47 Jy km/s`, `3.28 Jy km/s` within `±6 MHz`), validating both the HTTP open-range slab extraction and the frequency frame.
- **Empirical sliding-bandpass noise & off-source controls:** Continuum-subtracted Venus cubes exhibit `±0.5–1%` continuum-scaled bandpass ripple (`5–300 MHz` scales), inflating empirical noise `1–10×` above formal thermal errors. Every upper limit uses `σ = max(formal, 1.4826 × MAD)` from `17–1,900` null placements of the exact cluster template slid across the band, paired with scaled off-source control apertures.
- **K-ladder false-positive rejection:** A marginal `−2.94σ` dip at the Venus CH₃Cl `K = 4` cluster (`345.373 GHz`, `2 MHz` FWHM) is killed by the stronger `K = 3` cluster (expected `1.6×` deeper at `200 K`, observed `−0.60σ`; joint fit `−1.62σ`). Venus CH₃OH (`+2.39σ`) has the wrong sign (emission rather than mesospheric absorption).
- **Archive completeness audit:** Recursive DataLink traversal confirms that three widely cited archival targets have **no imaged science cubes in the public ALMA archive**: Titan PH₃ 1–0 (`266.945 GHz`, `2021.1.00704.S` spw31 has only an MFS continuum image; cube requires re-imaging an `89 GB` ASDM), Enceladus CH₃Cl (`689.864 GHz`, `2017.1.01555.S` lacks spw23), and β Pic Band 8 (`2013.1.00459.S`, raw `2 × 21.5 GB` ASDMs only).

## Measured
All 3σ upper limits use empirical sliding-bandpass noise (`3σ + max(0, A)` in the expected absorption/emission sign; full per-cluster metrics in `wave2_alma_cubes.json`):

| Target (ALMA Project) | Molecule & Strongest Line (GHz) | FWHM | S/N (on / off) | 3σ Line Limit | Column `N` (cm⁻²) | VMR Limit |
| --- | --- | --- | --- | --- | --- | --- |
| **Venus** (`2015.1.01531.S`, 12 m) | **DMS** `144.6742` | 1 MHz (unres.) | `+0.05 / +0.01` | `< 0.12%` cont. | `< 1.5 × 10¹⁷` | `< 5.9 × 10⁻⁵` (`P ≤ 0.17 mbar`) |
| **Venus** (`2015.1.01531.S`, 12 m) | **DMS** `144.6742` | 30 MHz | `−0.34 / +0.13` | `< 0.26%` cont. | `< 6.6 × 10¹⁷` | `< 8.5 × 10⁻⁶` (`P ≤ 5 mbar`) |
| **Venus** (`2015.1.01531.S`, 12 m) | CH₃SH `145.2371` | 1 / 30 MHz | `−0.43 / −1.81` | `< 0.13% / 0.35%` | `< 6.4 × 10¹⁷ / 3.3 × 10¹⁸` | — |
| **Venus** (`2015.1.01531.S`, 12 m) | CH₃OH `145.1032` | 1 / 30 MHz | `+1.40 / +2.39` | `< 0.10% / 0.06%` | `< 5.3 × 10¹⁶ / 6.4 × 10¹⁶` | — |
| **Venus** (`2016.1.01206.S`, 7 m) | **CH₃Cl** `345.4095` | 0.5 / 2 / 5 MHz | `+1.38 / −1.62 / −0.09` | `< 0.075% / 0.19% / 0.55%` | `< 1.8×10¹³ / 1.9×10¹⁴ / 1.3×10¹⁵` | `< 14 / 36 / 100 ppb` (`P ≤ 0.08–0.83 mbar`) |
| **Venus** (`2016.1.01206.S`, 7 m) | SO₂ `345.3385` (ctrl) | 0.5 / 2 / 5 MHz | `−0.49 / +0.30 / +0.76` | `< 0.23% / 0.47% / 0.94%` | `< 1.1×10¹⁴–4.5×10¹⁵` | `< 80–350 ppb` |
| **Titan** (`2021.1.00704.S`, spw29) | **CH₃Cl** `265.7499` (J=10–9) | 1 / 2 / 4 MHz | `+0.55 / +0.56 / +0.45` | `< 0.027 / 0.043 / 0.090 Jy km/s` | `< 0.99 / 1.6 / 3.3 × 10¹⁴` | — |
| **Titan** (`2021.1.00704.S`, spw29) | **HCN** `265.8864` (ctrl) | 4 MHz | **`+15.65` / `+2.80`** | `1.47 Jy km/s` fitted | positive control | `−0.11 km/s` centroid |
| **Enceladus** (`2017.1.01555.S`, spw25) | **CH₃SH** `708.7262` | 0.5 / 1 / 2 MHz | `+0.81 / +1.38 / +1.49` | `< 0.032 / 0.056 / 0.081 Jy km/s` | `< 3.4 / 6.0 / 8.7 × 10¹⁶` | — |
| **Enceladus** (`2017.1.01555.S`, spw25) | CH₃OH / H₂S / SO₂ (`708.5–709.0`) | 0.5–2 MHz | `−1.60` to `+0.86` | `< 0.028–0.070 Jy km/s` | H₂S `< 2.0–4.3×10¹³` | — |

## Inferred
- **Column & mixing-ratio conversion:** Columns assume optically thin LTE with `T_ex = 200 K` over `T_b = 300 K` for Venus absorption, `T_ex = 160 K` over `80 K` for Titan limb-dominated emission, and `T_ex = 50 K` over `0 K` for Enceladus beam-averaged emission, scaling JPL/CDMS line intensities with rotational partition functions (`Q ∝ T^1.5` or `T`). Venus VMRs compare against the CO₂ column above `P ≤ w / (2 × 3 MHz/mbar)` (`1.556 × 10²² cm⁻²/mbar`).
- **Upper-mesosphere sensitivity boundary on Venus:** Because the ARI-L Venus cubes are continuum-subtracted (`uvcontsub`) and fitted with local quadratic baselines, **pressure-broadened lines wider than `~30 MHz` (`P ≳ 5 mbar`, lower mesosphere and cloud deck) are removed and remain unconstrained** by these products.
- **Line-confusion clearance:** No catalogued transition lies within `±5 MHz` of the Venus DMS or CH₃Cl templates; OCS 12–11 (`145.946 GHz`) falls outside the trimmed spw1 edge (`144.19–145.72 GHz`).

## Confidence
**High (4.5/5 — computed empirical noise & positive control; LTE excitation & `uvcontsub` caveats explicit).**
- **Computed:** Direct matched-filter reductions with empirical sliding-bandpass noise (`17–1,900` null placements), off-source aperture controls, K-ladder consistency veto, and a `+15.65σ` (`−0.11 km/s`) Titan HCN 3–2 positive control.
- **Caveats / judgment:** Assumed `T_ex/T_b` (shifting Venus `T_ex` from `200` to `230 K` scales columns by `1.4×`), CH₃Cl templates use ³⁵Cl only (conservative by `~32%`), Venus SO₂ `345.339 GHz` (`< 80–350 ppb`) was below typical upper-mesosphere detectability so Venus lacks an in-band positive control, and `uvcontsub` restricts Venus bounds to the upper mesosphere (`P ≤ 5 mbar`).

## Left out
- **Flagged O₃ `144.919 GHz` channels (43–52)** in the Venus `2015.1.01531.S` ARI-L cube (zero-filled by the ALMA pipeline).
- **Initial misaligned Titan range fetch (`504 MB`):** Discarded after discovering the true FITS header length was `25,920` bytes (9 blocks) rather than `11,520` bytes; re-fetched cleanly (`294 MB` used) and validated by HCN at `−0.11 km/s`.
- **Unimaged archival datasets:** Titan PH₃ spw31 (`2021.1.00704.S`), Enceladus CH₃Cl spw23 (`2017.1.01555.S`), and β Pic (`2013.1.00459.S`) have no public science cubes and were logged rather than reduced from raw multi-tens-of-GB ASDMs.

## Open questions
- Re-imaging the raw **`89 GB` ASDM of Titan `2021.1.00704.S` spw31** is required to place an archival ALMA limit on Titan PH₃ 1–0 (`266.945 GHz`).
- Re-imaging raw Venus visibilities **without `uvcontsub`** (or with wide-bandpass single-dish / ACA total-power calibration) is needed to constrain cloud-deck (`P > 5 mbar`) DMS and CH₃Cl absorption lines broader than `30 MHz`.

## Reproduce
Analysis and packaging were prepared with AI coding agents under Rhys Sullivan's direction. The complete matched-filter JSON (`wave2_alma_cubes.json`, `70 KB`), extracted 240-channel Titan spectrum (`titan_spw29_spectrum.csv`, `8.4 KB`), and archive/reduction scripts are attached under `findings/code/alma-venus-titan-enceladus-bvoc/`:
```bash
python3 findings/code/alma-venus-titan-enceladus-bvoc/wave2_alma_datalink_walk.py
python3 findings/code/alma-venus-titan-enceladus-bvoc/wave2_alma_titan_rangefetch.py
python3 findings/code/alma-venus-titan-enceladus-bvoc/wave2_alma_mine_cubes.py
```

## Corrections
- `2026-12-09`: Initial Skydex submission packaging the 4-cube ALMA BVOC matched-filter null limits, `+15.65σ` Titan HCN 3–2 positive control spectrum, and archive completeness audit.
