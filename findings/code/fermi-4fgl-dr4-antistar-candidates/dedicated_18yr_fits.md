# Dedicated 18-year likelihood fits of the compatible sources (2026-10-24)

The 15 sources that are compatible at catalog level (`dr4_candidates_verdicts.csv`) were refitted one by one with fermipy on 18 years of LAT data (2008 August to 2026 October). Two interstellar emission models were used. The criteria were fixed before the fits:

1. TS ≥ 36 over the full data, with the Moon and Sun removed.
2. Detected after DR4: TS_new ≥ 4 and a flux consistent with DR4 within 2σ.
3. TS above 1 GeV < 9.
4. Point-like: TS_ext < 9.
5. Steady: variability p > 0.01.
6. ΔAIC(annihilation − best other spectrum) ≤ 2 with the annihilation template of `protocol/annihilation_validated.txt` (see `protocol/TEMPLATE_AMENDMENT.md`), for both interstellar models.
7. TS changes by less than a factor of 2 with the alternative interstellar model and with the Moon/Sun cut.

**No source meets all criteria.** J1318.8+2534, J1853.4−1605 and J2312.4+8253 were not refitted.

| Source | 18-year result | Fails |
|---|---|---|
| J0532.6+3358 | TS above 1 GeV 9.1; TS_ext 45; ΔAIC +6.7 | 3, 4, 6 |
| J0540.9+5046 | TS_new 4.0 with flux ratio 0.51; TS_ext 46; ΔAIC −1.2 | 2, 4 |
| J0708.8−3121 | TS above 1 GeV 13.0; TS_ext 19; ΔAIC +13.9 | 3, 4, 6 |
| J0845.9+6822 | ΔAIC +39.9 | 6 |
| J0903.9−2735 | TS_new 1.8; ΔAIC +8.5 | 2, 6 |
| J0937.6−3358 | 18-year TS 13.2; TS_ext 14 | 1, 2, 4 |
| J1554.4−2759 | TS_new 3.4; TS_ext 25; ΔAIC +9.1 | 2, 4, 6 |
| J1710.8+1135 | see below | 1, once the nearby excess is modelled |
| J1751.1+0109 | ΔAIC +17.4 | 6 |
| J1758.0−0725 | 18-year TS 34.4; TS_new 0.1 (8.0 expected); TS_ext 17; ΔAIC +7.8 | 1, 2, 4, 6 |
| J1913.4−2652 | TS above 1 GeV 10.2 (full data) and 15.3 (new data); TS_ext 34; ΔAIC +9.4 | 3, 4, 6 |
| J2014.5−1841 | TS 57.7, falling to 34.1 with the Moon/Sun cut; TS_new 1.5 (13.3 expected) | 1, 2 |

**J1710.8+1135.**
- The 18-year fit gives TS 71 (standard interstellar model) and 62 (alternative).
- With the extension scan opened beyond 1°, an excess a few degrees wide appears. Modelled as a Gaussian, it has r68 = 4.0–4.25°, its centre is 1.5–2.1° from the source, and its log-parabola spectrum peaks at E² 0.6–0.8 GeV, as π0 emission from gas does. Annihilation is rejected for this excess by ΔAIC +78 to +88. The source lies on the Loop I shell.
- With the excess in the model, the point source keeps TS 14 (standard model) and 21 (alternative), below the threshold of criterion 1, and loses 25–35 % of its flux. Its spectrum stays compatible with annihilation (ΔAIC −2.1 to −3.8), it is steady over 218 monthly bins (slope −1.4 ± 2.3 % per year), and it is point-like.

**Context.** Acero et al. 2026 (ApJ 1006, 188; arXiv:2606.14244, Fermi-LAT collaboration) study the soft Galactic unassociated sources, the population these sources belong to. They find a diffuse origin plausible without excluding a new source class. The machine-learning table used there places 12 of the 13 sources it lists in the soft class.

**Calibration.** "Compatible at catalog level" is a weak filter: soft, faint blazars of known class also pass the catalog spectral test.

**Configuration note.** The out-of-sample fits of `out_of_sample/` left the Galactic diffuse index fixed. The dedicated fits free it, which explains small differences in TS_new (J1554.4−2759: 4.5 there, 3.4 here).
