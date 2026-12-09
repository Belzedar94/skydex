# Verification record: J050141.87+500741.8 ("Hermes") and AT 2017fuj

Checks run on 2026-11-04 and 2026-11-05 (CET) with public, anonymous services. Python 3 with numpy, scipy, astropy, astroquery and matplotlib.

**File references.** In this record, `raw/` means `data/catalog_queries/` of this deposit. Paths starting with `strict_new/` or `B_dark_galaxies/` refer to the files of the earlier survey of 203 FASHI sources (October 2026), which are not part of this deposit, except the Gaia alert light curve (`data/transient/Gaia17bwp_lightcurve.csv`) and the image cutouts (`data/images/`). Superseded runs listed in section 1c are not included.

Positions used:
- **Galaxy centre** 05:01:44.2 +50:07:47.8 (75.434003, +50.129957). This is the visual estimate (±5″) from `strict_new/new_galaxies.csv`.
- **FASHI DR2 centroid** J050141.87+500741.8 (75.42447, +50.12829).
- **AT 2017fuj** 05:01:43.800 +50:08:00.46 (TNS).

## 1. Catalogue checks

**Verdict: no catalogue reachable today lists Hermes as a galaxy.** No galaxy-type entry, redshift or name lies within 1′ of the centre; the October listing radius was 54″. The claim stays "uncataloged as a galaxy", with the FASHI line as the first redshift.

### 1a. Per-service results

| service (date) | query | result | file |
|---|---|---|---|
| **NED** (2026-11-04) | 2′ around the galaxy; 3′ and 5′ around the HI | **2′: 102 rows, types IrS 91, UvS 8, RadioS 2, VisS 1. No galaxy, no redshift.** The rows are anonymous WISEA/2MASS/GALEX sources, NVSS J050144+500751 (5.4″), NVSS J050138+500818 (64.9″) and AT 2017fuj (VisS, 13.1″). 5′ around the HI (647 rows): the only galaxy or redshift is WISEA J050126.80+500649.0 (G, z = 0.067374, 176.8″ from Hermes). | `raw/ned_galaxy_2arcmin.csv`, `raw/ned_fashi_3arcmin.csv`, `raw/ned_fashi_5arcmin.csv`, `raw/c02_run.txt` |
| **SIMBAD** (Harvard mirror, 2026-11-04) | 2′ around the galaxy, 3′ around the HI, 4′ control | **2′: 3 rows, all stellar.** Gaia DR3 256579422121181312 (*, 4.3″), HAT-P-61 (*, 106.8″) and HAT-P-61b (Pl?, 106.8″). 3′ HI: also ZTF J050134.25+500954.4 (EB*). 4′: 6 rows, all stars. **No galaxy; AT 2017fuj is not in SIMBAD.** | `raw/simbad_galaxy_2arcmin.csv`, `raw/simbad_fashi_3arcmin.csv`, `raw/c02_run.txt` |
| **HyperLEDA** (atlas.obs-hp.fr, back up today) | `ledacat.cgi` 1′ cones at the galaxy and the HI (the `d` radius parameter is ignored; 1′ is fixed). SQL box ±30′ in Dec and ±0.0625 h in RA. | **Cones: "no record".** Box: 24 objects; the nearest to Hermes is HD 31878 (star) at 8.3′. The nearest galaxy is PGC 168590 at 23.6′. Note: the coordinate form "05 01 44.2 +50 07 48" is read as B1950 by HyperLEDA; J-names were used. 2MASX J05012690+5006467 is also absent from HyperLEDA. | `raw/leda_*.html`, `raw/leda_sql_box30arcmin.csv` |
| **VizieR, per table** (Harvard mirror, asu-tsv, 2026-11-05) | 120″ cone around the galaxy; 60′ control cone for every empty answer | See 1b. | `raw/c06_run.txt`, `raw/c06b_run.txt`, `raw/vizier_tsv_120arcsec*/` |
| **VizieR, all-catalogue** | Not possible today. CDS is unreachable. Harvard all-catalogue answers return "No free Query Handle (10 allowed)" or are silently cut after one table. NAOJ is cut after ~68 s; China-VO examines only 385 catalogues. | Substitute: every table hit by the **October CDS all-catalogue cones** (2026-10-26, 150″ around the HI, 193 tables; 2026-10-27, 60″ around the galaxy, 135 tables; prior-art inventory, 131 tables) was listed. That is 194 distinct tables, and October's review marked 190 of them as irrelevant (stellar, astrometric, survey logs). The 4 relevant ones and 34 named galaxy, HI, nebula and radio tables were queried individually today. Tables added to VizieR after 2026-10-27 are **not** covered. | `raw/tables_to_query.txt`, `raw/superseded/`, `strict_new/raw/vizier/J050141.87+500741.8.json`, `vetting/raw/t5t6/J050141.87+500741.8_vizier60_gal.json`, `strict_new/catalogue_relevance.csv` |
| **NEWS** (Khramtsov+2020, J/A+A/644/A69) | 120″ (and 180″) | **1 row, at 90.5″**: AllWISE J050149.67+500636.3 = PS1 168130754573342432, xgalProb = 0.9998, g = 22.0. This is a different, faint object, outside Hermes' 45″ half-length. Nothing on Hermes. | `raw/vizier_tsv_120arcsec/J_ApA_644_A69.tsv`, `raw/tsv_smoke/` |
| **REGALADE** (J/A+A/706/A284) | 120″ (and 180″) | **0 within 120″** (control OK). Within 180″: GSC J050128.56+500731.7 at 150.9″ (z = 0.092) and WISEA J050126.80+500649.0 at 176.8″, both other objects. | `raw/tsv_smoke/J_ApA_706_A284.tsv`, `raw/tsv_test/` |
| **GLADE+** (VII/291) | 120″ (180″) | **0 within 120″** (control OK). Within 180″: GLADE+ 274554 = 2MASX J05012690+5006467 at 176.8″. | `raw/vizier_tsv_120arcsec/VII_291.tsv`, `raw/tsv_test/VII_291.tsv` |
| **WISE-PS1-STRM** (Beck+2022, J/MNRAS/515/4711/wiseps1) | | **Not served today** on Harvard or NAOJ. II/363 is not the STRM table, and is not served either. Taken from the October CDS query (2026-10-27): 14 rows within 54″, **all class STAR**. The 4.85″ row is the G = 12.6 star. | `vetting/raw/t5_special/special_rows_Rcrit.csv`; `raw/c06b_run.txt` |
| **2MASX** (VII/233) | 120″ (180″) | **0 within 120″** (control OK). Within 180″: 2MASX J05012690+5006467 at 176.8″. | `raw/vizier_tsv_120arcsec/VII_233.tsv` |
| **2MZoA** (J/A+A/704/A252) and **2MASS ZoA / Nançay** (J/MNRAS/482/5167, J/MNRAS/481/1262) | 120″ | 0 (control OK) | `raw/c06_run.txt` |
| **PGC** (VII/237), **HECATE** (J/MNRAS/506/1896), **Gaia DR3 galcand** (I/356/galcand), **2MRS** (J/ApJS/199/26), **Planck PGCC** (J/A+A/594/A28) | 120″ | 0 (control OK). Gaia DR3 galaxy_candidates at ESA, 180″: 0. | `raw/c06_run.txt`, `raw/gaia_dr3_galcand_180arcsec.csv` |
| **UGC** (VII/26D), **PGC-old** (VII/119), **ALFAZOA** (J/AJ/158/234), 2dFGRS (VII/250), SDSS DR16Q (VII/289), LoTSS-DR2 (J/A+A/659/A1), J/A+A/678/A151 | 120″ | 0, with an empty 60′ control (no entries within 1° or outside the footprint) | `raw/c06_run.txt`, `raw/c06b_run.txt` |
| **Hi-GAL** (J/A+A/646/A74 Mège+2021; J/A+A/591/A149 Molinari+2016) | 120″ | 0, with an empty 60′ control. **Hi-GAL covers only |b| ≲ 1°; Hermes is at b = +5.0°, outside the footprint.** J/A+A/633/A132 is not served. | `raw/c06_run.txt` |
| **Galactic nebulae** (Sharpless VII/20, LBN VII/9, LDN VII/7A, WISE HII J/ApJS/212/1, PN V/84) | 120″; October 2° with extents | 0 today (empty 60′ controls). October T3: no nebula, YSO or PN within 5′. | `raw/c06_run.txt`; `vetting/vetting_19.csv` T3 |
| **NVSS** (VIII/65) | 120″ | 050144+500751 at 5.4″ (4.0 ± 0.4 mJy); 050138+500818 at 64.8″ (6.8 mJy) | `raw/vizier_tsv_120arcsec/VIII_65.tsv`, `raw/nvss_c03_120arcsec.csv` |
| **LoTSS-DR3** (J/A+A/707/A198; ASTRON TAP) | 120″ | components at 6.7″, 64.7″ and 117.1″. Main catalogue: ILTJ050144.74+500751.6 (14.26 ± 0.81 mJy, M, 18.0″ × 4.5″, PA 12°); ILTJ050138.35+500820.5 (46.9 mJy, the NVSS 64.8″ source); ILTJ050132.02+500757.1 (1.1 mJy). | `raw/vizier_tsv_120arcsec/J_ApA_707_A198.tsv`, `raw/lotss_dr3_main_120arcsec.csv` |
| FASHI DR1 table (J/other/SCPMA/67.19511/table2) | 120″ | the HI source itself at 22.7″ (self) | `raw/c06b_run.txt` |
| other hits in 120″ | | B/vsx (HAT-P-61, 106.8″), I/197A/tic, I/342/f3, I/348, I/350/comscanl. All stellar or astrometric. | `raw/c06_run.txt` |
| **Gaia DR3** (ESA TAP) | 15″ around the galaxy | 6 sources, all stellar (classprob_dsc_combmod_star ≥ 0.994 where given) | `raw/gaia_dr3_galaxy_15arcsec.csv` |
| **TNS** | 120″ cone + object page | AT 2017fuj only; no host, type, redshift, spectrum or classification | `raw/tns_*.html` |
| **Gaia Alerts** | object page | server down today (refused); the October 27 copy is used | `strict_new/vetting/raw/t4/` |
| **Literature** | web search "Gaia17bwp" / "AT 2017fuj" | nothing on this object | n/a |

### 1b. Not checked, or partly checked, today
- **An all-catalogue VizieR search at CDS.** This is the one requested check that could not be redone. Its October CDS equivalent exists (194 tables), but tables published on VizieR after 2026-10-27 are unchecked. Re-run `scripts/c04_vizier_strict.py all ... vizier.cds.unistra.fr` (or the October s02/v05 scripts) when CDS is reachable.
- WISE-PS1-STRM today; its October CDS result is used.
- PS1-PSC (II/381) is not served. The note does not count per-detection morphology scores, as decided in October.
- ADS full-text search (needs a token).

### 1c. Superseded runs (kept for the record, do not use)
`raw/superseded/`:
- c01 and c04 (all-catalogue attempts: truncated or "No free Query Handle");
- c03 (astroquery votable per-table run: it returned **silent empty answers** under mirror overload, e.g. 0 AllWISE rows, so its zeros are invalid; only its NVSS rows, which agree with c06, are reused).

## 2. Connectivity log, 2026-11-04

| service | result |
|---|---|
| vizier.cds.unistra.fr, simbad.cds.unistra.fr, cdsarc, tapvizier | **TCP connect fails** on ports 80 and 443 (nc and curl), as in October. No CDS service could be used directly. |
| VizieR Harvard mirror (vizier.cfa.harvard.edu) | Up, but degraded. The **votable endpoint** returned 504 for nearly every table on 2026-11-05 and earlier silently empty answers under load (astroquery run c03). The **asu-tsv endpoint** works (≤ 1 s per table) and is used for all per-table results. Many large point-source tables (Gaia, PS1, AllWISE, most astrometric catalogues) are "not served" (empty RESOURCE name). All-catalogue queries fail: "No free Query Handle in meta_xxx (10 allowed)" (4 attempts over ~25 min, votable) or are silently cut after the first table (asu-tsv) (`raw/vz_all_harvard_60.xml`, `raw/vz_all_harvard_tsv_60.tsv`, `raw/superseded/c04_all_run.txt`). |
| VizieR NAOJ mirror (vizier.nao.ac.jp, http only) | asu-tsv works for 2MASS and 2MASX. votable gives 500 for everything. All-catalogue answers are cut off after ~68 s (`raw/vz_all_nao_asu-binfits.out`, 2 tables). Not usable. |
| VizieR China-VO mirror | Answers, but it is partial: an all-catalogue query examined only 385 catalogues, and Gaia DR3 and 2MASX returned nothing at known positions. Not used for absence claims. |
| VizieR IUCAA, INASAN mirrors | No connection. |
| SIMBAD Harvard mirror (simbad.harvard.edu) | Up; used. |
| NED (astroquery) | Up; used. |
| HyperLEDA (atlas.obs-hp.fr; leda.univ-lyon1.fr redirects there) | **Up today** (it was down in October); used. |
| TNS (wis-tns.org) | Up; used. |
| Gaia Alerts (gsaweb.ast.cam.ac.uk) | **Down**: TCP fails here, and ECONNREFUSED from an external fetcher too. The October 27 download (`strict_new/vetting/raw/t4/`) is used; TNS reproduces its key fields today. |
| Gaia archive (ESA TAP), MAST PS1 DR2, IRSA dust, ASTRON VO (LoTSS-DR3), arXiv API | Up; used. |

## 3. Other checks for the note

### Hermes
| check | result | file |
|---|---|---|
| FASHI DR2 row | cz = 5923.79 ± 0.46, W50 = 382.18 ± 0.92, W20 = 397.49, S_bf = 8826.56 ± 21.89 mJy km/s, S/N = 45.44, distance = 84.0 ± 6.3 Mpc, log M_HI = 10.158 ± 0.065, z = 0.01976. Recomputing log M_HI = log(2.356e5 D² S) with D = 84.0 and S_bf gives 10.167; the note quotes the FASHI value, 10.16 ± 0.07. | `B_dark_galaxies/data/fashi_dr2/Table2_FASHI_DR2_Extragalactic_Hi_Source_Catalog.csv.gz` |
| FASHI DR1 | ID 20230031781, same name, cz = 5921.22, W50 = 377.64, S = 9096.9, S/N = 36.05. Not in DR1 table6 (optical IDs). | `B_dark_galaxies/data/fashi_dr1/table2.dat.gz`, `table6.dat.gz` |
| l, b | 157.764, +5.002 | `raw/c05_numbers.txt` |
| galaxy–HI offset | 22.8″ | `raw/c05_numbers.txt` |
| size | ≈ 1.5′ (90″), visual; N–S disc | `strict_new/new_galaxies.csv` (size_arcsec = 90), `vetting/vetting_19.csv` T1; figure |
| 1.5′ at 84 Mpc | 36.7 kpc (note: 37 kpc); 30″ = 12.2 kpc | `raw/c05_numbers.txt` |
| rotation | W50/2 = 191 km/s (note: "near 190") | `raw/c05_numbers.txt` |
| foreground star | Gaia DR3 256579422121181312: G = 12.582, BP−RP = 0.98, parallax 2.762 ± 0.011 mas (362 pc), 4.56″ from the centre at PA 179° (south), RUWE 0.97. A G = 18.33 source (256579426417159040, same parallax) lies 0.9″ from it. | `raw/gaia_dr3_galaxy_15arcsec.csv` (ESA TAP, today) |
| artefact control | Two matched stars, HAT-P-61 (G = 12.93, 1.8′ away) and Gaia DR3 256591727203174144 (G = 12.81), processed identically, show no N–S structure; the disc remains after subtracting HAT-P-61 scaled ×1.64 in PS1 i (figure b) and in g and z (October). | `vetting/vetting_19.csv` T2; `vetting/sheets/J050141.87+500741.8.png`; `scripts/f01_figure.py` (prints scale 1.644) |
| images in which the disc is seen | PS1 g, i, z, y; DSS2 B, R, IR; 2MASS Ks; UKIDSS K; AllWISE W1 (and W3), unWISE W1 | `vetting/vetting_19.csv` T1 evidence; sheet |
| E(B−V) | IRSA at the galaxy: SFD 0.7262, S&F11 0.6246 (2′ means 0.7317 and 0.6293). The October CSV value 0.757 came from a different lookup and is superseded; the note quotes 0.62 (S&F11). | `raw/irsa_dust.xml` |
| A_G | 2.740 × 0.6246 = 1.71 (Casagrande & VandenBerg 2018, R_G for the SF11 scale) | `raw/c05_numbers.txt` |
| other galaxies near the HI | NED 5′ around the HI centroid (647 rows, today): the only galaxy-type or redshift entry is WISEA J050126.80+500649.0, z = 0.067374 (v = 20,198), 154″ from the HI and 176.8″ (2.95′) from Hermes. No FASHI DR2 neighbour within 10′ and ±500 km/s (October). | `raw/ned_fashi_5arcmin.csv`; `vetting/vetting_19.csv` (dr2_neighbours) |
| NVSS | NVSS 050144+500751: S1.4 = 4.0 ± 0.4 mJy, 5.4″ from the centre (Harvard VizieR VIII/65, today). The other NVSS source in 2′, J050138+500818 (6.8 mJy, 64.9″), is a separate source. | `raw/nvss_c03_120arcsec.csv`, `raw/vizier_tsv_120arcsec/VIII_65.tsv` |
| LoTSS-DR3 | ILTJ050144.74+500751.6: total 14.26 ± 0.81 mJy, s_code M, deconvolved 18.0″ × 4.5″, PA 12.3°, 6.7″ from the centre (ASTRON TAP lotss_dr3.main_sources, today). Same flux as October's raw component (SpeakTot 14.2624 in J/A+A/707/A198). | `raw/lotss_dr3_main_120arcsec.csv` |
| spectral index | ln(4.0/14.26)/ln(1400/144) = −0.559 | `raw/c05_numbers.txt` |
| radio SFR | L1.4 = 4πD²S = 3.38e28 erg/s/Hz; × 6.35e-29 (Murphy+2011 eq. 17) = 2.1 M☉/yr ("about 2") | `raw/c05_numbers.txt` |

### AT 2017fuj
| check | result | file |
|---|---|---|
| TNS object page (today) | AT 2017fuj at 05:01:43.800 +50:08:00.46; Type "---", no redshift, no host name; discovery 2017-07-27 04:24:57, G = 17.47 ± 0.2 (GaiaAlerts); last non-detection 2017-03-20 18:08:38, G > 21.5; AT report type PSN, internal name Gaia17bwp, remark "apparently hostless blue Galactic plane transient"; Classification Reports: no data; Spectra: no data. | `raw/tns_object_2017fuj.html` |
| TNS cone search, 120″ around the galaxy (today) | 1 result: AT 2017fuj. | `raw/tns_search_galaxy_120arcsec.html` |
| Gaia alert (October download) | Gaia17bwp, 2017-07-27 04:26:50, RA 75.43251, Dec 50.13346, AlertMag 17.47, Class "unknown", Published 2017-07-30, Comment "apparently hostless blue Galactic plane transient", TNS AT2017fuj | `strict_new/vetting/raw/t4/gaia_alerts.csv` |
| Gaia light curve (October download) | null from 2015-02-28 to 2017-03-20; 17.55, 17.52, 17.55 on 2017-07-27; null on 2017-08-16 (2 transits); 19.69, 19.67 on 2017-09-18/19; null on 20 transits from 2017-10-30 to 2019-09-19. **Detected on two dates.** "Null" entries are transits without a published magnitude, not necessarily deep limits. | `strict_new/vetting/raw/t4/Gaia17bwp_lightcurve.csv` |
| separation from the galaxy | 13.1″ at PA 345° (north, slightly west); 5.33 kpc projected | `raw/c05_numbers.txt` |
| gap before discovery | 128.4 d (both from the Gaia LC and from the TNS JDs) | `raw/c05_numbers.txt` |
| decline | 2.12–2.17 mag in 53.7 d (note: "2.2 mag in 54 days") | `raw/c05_numbers.txt` |
| M_G | μ = 34.621 (D = 84.0 Mpc). G = 17.47 → −18.86; G = 17.52–17.55 → −18.81 to −18.78. ±0.16 from the distance error alone. The note quotes G = 17.47 → −18.9 (±0.2). | `raw/c05_numbers.txt` |
| quiescent counterpart | Gaia DR3: nothing within 4.97″ (nearest is 256579490840024704, G = 18.9, BP−RP = 2.78, at 4.97″). PS1 DR2: no source with nDetections > 1 within 4.5″; only single-detection entries (spurious or disc knots). | `raw/gaia_dr3_AT2017fuj_5arcsec.csv`, `raw/ps1_dr2_AT2017fuj_5arcsec.csv` |
| literature | Web search for "Gaia17bwp" / "AT 2017fuj" finds no paper, ATel or AstroNote. ADS full text not searched (needs a token). | n/a |
| SN Ia comparison | Richardson+2014 (arXiv:1403.5755, AJ 147, 118): normal SNe Ia have mean M_B = −19.25, σ = 0.50 (bias-corrected; confirmed by web search). −18.9 in G lies within 1σ, so "close to". | Richardson+2014 |
| nova argument | A nova inside the Galaxy (m − M ≲ 16.5 for d ≲ 20 kpc), with A_G ≤ 1.7, peaking at M ≈ −5 to −10 would peak at G ≲ 13. G = 17.47 can only be a nova seen several magnitudes after maximum, which the 128-d gap allows. That is why "cannot be excluded". | reasoning; `raw/c05_numbers.txt` |

### Figure 1 (`hermes.pdf`, preview `hermes.png`)
- **2026-11-06: six panels.** Panels (c)–(f) add the October DSS2 red, 2MASS Ks, UKIDSS K and unWISE W1 cutouts (130″ fields, 1″/px; 2MASS and UKIDSS smoothed by σ = 1″), so the figure shows the disk in the independent surveys the text cites. The two-panel version is kept as `hermes_v1-2panels.pdf`, its script as `scripts/f01_figure_v1-2panels.py`, and the previous text as `ms_before_6panels.tex.bak`. Lang 2014 (unWISE) added to ms.bib.
- **Script and inputs.** `scripts/f01_figure.py` uses the October PS1 g/i/z FITS cutouts (`strict_new/vetting/raw/img/J050141.87+500741.8/`, and `ctrl_J0501_hatp61/` for the control star).
- **Star subtraction.** The control star is HAT-P-61 (G = 12.93), 1.8′ away, scaled ×1.644 on a 1.5–4 FWHM annulus, as in the October vetting.
- **Markers.**
  - Galaxy centre: 75.434003, +50.129957.
  - AT 2017fuj: TNS position.
  - FASHI centroid: DR2 position.
- **Scale and orientation.** The scale bar is 30″ = 12.2 kpc at 84 Mpc. North is up and east left; the x-axis is ΔRA increasing to the left, and the compass was checked.

### Bibliography
- arXiv API (today) confirms 2606.31539 (FASHI DR2: Zhang, Zhu, Jiang, Guo, Xu, Liu; doi 10.1007/s11433-026-3072-1), 2312.06097 (FASHI DR1, SCPMA 67, 219511), 2510.26979 (Schröder, 2MZoA) and 2602.15949 (Shimwell et al., LoTSS-DR3, doi 10.1051/0004-6361/202557749 = A&A 707, A198).
- NEWS title confirmed by web search: Khramtsov, Akhmetov & Fedorov 2020, A&A 644, A69.
- Richardson+2014 confirmed by web search (AJ 147, 118). Casagrande & VandenBerg 2018, Murphy+2011, Makarov+2014, Wenger+2000 and Ochsenbein+2000 are from memory and should be checked against ADS before submission.
- **Zenodo: placeholder** `10.5281/zenodo.XXXXXXX` in `ms.bib` (BarbasteZenodo).

## 4. Literature full-text search, 2026-11-07

NASA ADS full-text queries: `full:"J050141"`, `full:"050141.8"`, `full:"05 01 41.8"`, `full:"05:01:41"`, `full:"Gaia17bwp"`,
`full:"AT 2017fuj"`, `full:"AT2017fuj"`. The only record returned is the Gaia Alerts Transient Discovery Report for
2017-07-30 (Transient Name Server), which announced the transient as apparently hostless. No publication studies the
transient or identifies the galaxy.
