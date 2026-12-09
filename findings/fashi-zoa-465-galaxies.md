---
id: fashi-zoa-465-galaxies
name: 465 Galaxy Candidates behind the Milky Way
batch_count: 465
short_description: "465 hidden galaxies behind the Milky Way, matched to FAST hydrogen sources"
subtitle: "Optical/infrared counterparts for FASHI DR2 H I sources · Zone of Avoidance · 12,284 fields searched"
claim: "Candidate optical/infrared galaxy counterparts for 465 FASHI DR2 H I sources behind the northern Milky Way, each with no catalog entry on the galaxy and no publication found in the sources checked on 2026-11-08/09."
claim_type: new discovery
status: candidate
kind: galaxy-candidates
moving: false
discoverer: "Paul Barbaste (@Paulhb7)"
discovered_date: "2026-11-09"
viewer: data-plot
images:
  cutouts:
  - src: findings/assets/fashi-zoa-465-galaxies/J044333.53p435751.2.webp
    label: "FASHI J044333.53+435751.2 · rank 1 · ~260 Mly if associated · Pan-STARRS1 gri"
  - src: findings/assets/fashi-zoa-465-galaxies/J000056.18p484934.1.webp
    label: "FASHI J000056.18+484934.1 · rank 2 · ~196 Mly if associated · Pan-STARRS1 gri"
  - src: findings/assets/fashi-zoa-465-galaxies/J001159.52p483504.8.webp
    label: "FASHI J001159.52+483504.8 · rank 3 · ~251 Mly if associated · Pan-STARRS1 gri"
  - src: findings/assets/fashi-zoa-465-galaxies/J021306.80p481143.0.webp
    label: "FASHI J021306.80+481143.0 · rank 4 · ~332 Mly if associated · Pan-STARRS1 gri"
  - src: findings/assets/fashi-zoa-465-galaxies/J070224.58p021114.7.webp
    label: "FASHI J070224.58+021114.7 · rank 5 · ~260 Mly if associated · Pan-STARRS1 gri"
  - src: findings/assets/fashi-zoa-465-galaxies/J043540.24p453717.3.webp
    label: "FASHI J043540.24+453717.3 · rank 6 · ~285 Mly if associated · Pan-STARRS1 gri"
  - src: findings/assets/fashi-zoa-465-galaxies/J072249.57p173313.7.webp
    label: "FASHI J072249.57+173313.7 · rank 7 · ~241 Mly if associated · Pan-STARRS1 gri"
  - src: findings/assets/fashi-zoa-465-galaxies/J040600.36p335304.8.webp
    label: "FASHI J040600.36+335304.8 · rank 8 · ~271 Mly if associated · Pan-STARRS1 gri"
  cutout_label: "Pan-STARRS1 gri · 90\" (N up, E left)"
  fov_arcsec: 90
  scale_label: "90\" across"
coords:
  ra_deg: 70.90638
  dec_deg: 43.96206
  epoch_mjd: null
identifiers:
- "FASHI J044333.53+435751.2"
- "FASHI J000056.18+484934.1"
- "FASHI J001159.52+483504.8"
- "FASHI J021306.80+481143.0"
- "FASHI J070224.58+021114.7"
- "FASHI J043540.24+453717.3"
- "FASHI J072249.57+173313.7"
- "FASHI J040600.36+335304.8"
summary_rows:
- label: candidates
  value: "465 galaxies with no catalog entry"
  dim: "124 class A · 341 class B"
- label: searched
  value: "12,284 FASHI DR2 H I sources, |b| < 25°"
  dim: "3 independent looks per field"
- label: removed as known
  value: "874 already listed or known"
  dim: "766 listed · 108 known · 284 more to review"
- label: H I velocity
  value: "cz 618–21,218 km/s"
  dim: "distance holds only if the association holds"
- label: known check
  value: "120 VizieR tables + NED, SIMBAD, HyperLEDA, SDSS/DESI"
  dim: "2026-11-08/09, proven zeros"
viewer_data:
  export_pill: "465 galaxy candidates · FASHI DR2 × Pan-STARRS1 / unWISE"
  plot:
    mode: scatter
    title: "Where the 465 candidates sit along the Milky Way"
    x_label: "Galactic longitude l (deg)"
    y_label: "Galactic latitude b (deg)"
    y_ref: 0
    series:
    - label: "465 candidates (PASS)"
      color: "#d4a24c"
      style: points
      points: [[114.435,-13.214],[115.024,-13.357],[116.706,-8.626],[116.233,-13.773],[121.69,-17.176],[123.614,-10.631],[127.597,-3.982],[127.977,-5.425],[131.649,-16.904],[129.917,-7.451],[131.727,-12.917],[138.073,-17.858],[136.715,-12.469],[135.578,-1.935],[141.147,-4.478],[143.817,-7.267],[146.198,-10.339],[147.375,-11.434],[154.288,-16.753],[144.507,-2.008],[153.892,-14.718],[150.396,-9.903],[148.224,-3.836],[154.007,-10.263],[154.833,-10.763],[154.871,-9.897],[154.241,-8.886],[154.322,-8.725],[153.246,-6.767],[154.698,-7.858],[163.094,-17.082],[159.029,-11.922],[156.424,-7.49],[157.096,-8.034],[164.082,-15.309],[152.601,-2.889],[162.793,-13.52],[160.693,-10.371],[159.929,-9.442],[162.74,-12.327],[173.958,-22.755],[161.397,-10.686],[160.244,-9.124],[170.666,-19.179],[165.892,-14.061],[166.043,-14.148],[170.419,-15.503],[173.76,-18.175],[147.212,7.317],[171.094,-14.705],[163.163,-7.227],[184.089,-23.649],[172.075,-13.868],[168.64,-10.498],[158.412,-1.244],[154.997,2.902],[183.702,-20.449],[160.586,-1.289],[168.373,-7.09],[175.833,-12.615],[181.886,-17.116],[172.131,-9.684],[153.804,5.989],[163.692,-1.571],[165.201,-2.335],[160.025,2.844],[156.273,5.978],[183.425,-13.217],[193.53,-17.959],[148.622,13.443],[193.622,-17.167],[165.991,1.869],[191.154,-15.244],[191.572,-15.161],[190.323,-14.155],[158.2,8.012],[160.327,7.102],[196.664,-16.271],[159.509,8.255],[148.01,15.568],[195.868,-14.682],[158.88,9.908],[163.603,7.383],[174.789,0.934],[192.728,-9.838],[176.5,2.002],[205.811,-14.484],[200.191,-11.022],[199.487,-10.369],[164.155,10.451],[193.605,-6.478],[216.832,-18.052],[160.875,12.918],[180.364,2.943],[178.484,5.572],[164.079,13.925],[204.65,-7.525],[216.31,-11.809],[197.489,-1.871],[174.468,12.35],[182.877,9.32],[210.106,-3.018],[185.009,12.302],[184.4,12.844],[188.196,11.598],[184.72,13.247],[199.306,7.335],[212.238,3.443],[211.197,4.48],[200.747,9.708],[193.902,15.409],[196.847,15.627],[200.446,14.685],[213.803,8.779],[215.945,9.411],[225.667,8.581],[9.568,21.796],[13.479,23.963],[41.576,-10.722],[68.031,-9.469],[88.759,-12.531],[90.975,-10.641],[104.108,-6.391],[110.38,-12.041],[119.217,-8.636],[119.128,-11.239],[119.389,-13.315],[120.707,-8.909],[120.806,-9.53],[121.09,-12.576],[122.832,-12.641],[126.172,-2.506],[126.861,-7.375],[128.33,-19.958],[129.214,-11.219],[131.757,-13.485],[131.988,-12.422],[136.882,-16.505],[136.814,-10.57],[140.262,-18.207],[140.688,-18.116],[132.62,3.359],[141.919,-17.559],[142.149,-16.8],[141.884,-16.16],[136.179,-1.322],[137.392,-2.924],[137.628,-2.745],[144.354,-16.007],[140.373,-7.542],[146.261,-19.14],[140.269,-6.422],[147.397,-18.555],[142.588,-8.988],[148.236,-17.814],[141.02,-4.697],[147.44,-15.772],[141.501,-4.608],[136.482,4.888],[142.321,-5.681],[136.448,5.471],[144.247,-8.037],[152.648,-19.958],[151.939,-18.624],[146.153,-8.539],[152.376,-18.057],[153.261,-18.536],[152.76,-17.775],[155.48,-19.269],[155.722,-18.967],[155.75,-16.273],[140.857,4.664],[142.834,2.433],[156.685,-15.735],[160.327,-18.855],[160.449,-16.21],[154.217,-8.818],[154.568,-9.126],[161.766,-16.793],[155.205,-9.07],[162.43,-16.624],[146.59,1.806],[157.604,-10.182],[162.107,-14.65],[157.119,-8.987],[164.591,-16.987],[145.109,4.879],[163.157,-15.345],[162.364,-14.491],[162.497,-14.409],[164.617,-16.348],[159.292,-10.463],[159.152,-9.926],[158.731,-9.232],[161.493,-12.155],[156.705,-7.0],[157.045,-7.178],[160.367,-10.345],[166.682,-16.495],[165.009,-14.796],[159.902,-9.444],[152.325,-1.199],[143.39,8.472],[168.499,-17.207],[157.057,-5.263],[166.291,-14.492],[159.907,-7.97],[157.328,-5.208],[157.649,-5.306],[161.417,-8.873],[164.395,-11.656],[151.943,0.911],[161.364,-8.396],[154.404,-1.229],[152.938,0.284],[152.825,0.955],[177.994,-22.089],[161.542,-7.318],[159.749,-5.292],[179.322,-21.838],[162.494,-7.241],[161.053,-5.822],[169.454,-13.283],[163.762,-8.12],[161.335,-5.814],[159.98,-4.454],[170.695,-13.677],[169.803,-12.428],[181.396,-21.301],[163.569,-6.454],[162.114,-5.094],[181.664,-20.806],[171.901,-13.096],[159.64,-2.271],[178.016,-17.725],[183.507,-21.402],[166.191,-7.563],[156.467,1.175],[163.767,-5.285],[184.79,-21.87],[160.558,-1.947],[156.18,1.94],[164.082,-5.0],[162.639,-3.69],[175.563,-14.459],[170.135,-9.959],[161.845,-2.724],[161.009,-1.989],[182.341,-19.29],[164.161,-4.273],[162.349,-2.657],[157.531,1.555],[184.674,-20.227],[166.837,-6.373],[179.618,-15.964],[151.615,7.084],[175.001,-11.453],[156.786,3.48],[147.469,10.999],[175.587,-10.871],[163.56,-1.22],[174.757,-9.991],[169.204,-5.627],[186.437,-18.258],[180.817,-14.283],[188.513,-18.851],[189.776,-19.591],[166.622,-2.33],[181.19,-12.704],[170.653,-4.865],[152.345,9.152],[182.115,-12.952],[189.665,-17.972],[165.04,-0.036],[182.358,-12.607],[193.397,-19.511],[158.573,5.404],[165.764,0.09],[155.498,7.796],[181.035,-10.923],[169.986,-2.511],[167.287,-0.436],[181.968,-10.988],[190.467,-16.39],[182.953,-11.439],[170.326,-2.287],[148.039,13.744],[156.873,7.902],[154.163,9.858],[157.009,8.046],[190.347,-15.072],[184.941,-11.408],[171.051,-1.76],[160.016,6.225],[147.667,14.493],[180.427,-7.465],[195.815,-17.045],[187.752,-12.093],[188.768,-12.623],[155.498,10.073],[158.582,8.171],[155.836,10.047],[195.784,-16.182],[161.37,6.859],[187.106,-10.261],[195.685,-14.569],[192.182,-12.293],[189.499,-10.376],[188.613,-9.777],[159.343,9.275],[177.954,-2.817],[161.503,8.081],[191.965,-11.383],[166.987,4.754],[196.044,-13.648],[198.151,-14.645],[190.132,-9.753],[191.334,-10.25],[167.251,5.107],[164.72,6.766],[169.912,3.61],[156.87,11.705],[167.465,5.271],[197.692,-13.534],[200.297,-14.717],[169.943,3.999],[159.631,10.533],[176.071,0.784],[190.363,-7.923],[155.71,13.396],[163.594,9.073],[169.679,5.741],[157.305,13.072],[195.922,-9.756],[166.495,7.942],[172.142,4.726],[174.736,3.197],[161.41,11.061],[178.689,1.094],[163.835,9.981],[172.093,5.252],[179.93,0.681],[199.822,-10.896],[169.926,6.761],[173.876,4.492],[190.255,-5.036],[195.505,-7.868],[160.364,12.63],[182.083,0.27],[169.163,7.844],[217.19,-18.521],[193.38,-6.104],[190.379,-4.364],[167.422,9.103],[191.298,-4.475],[169.942,8.008],[151.757,17.492],[193.158,-4.88],[172.242,7.288],[165.983,10.703],[191.475,-3.668],[211.573,-14.262],[200.807,-8.681],[171.409,8.061],[180.933,3.081],[200.13,-7.68],[169.995,9.549],[200.292,-6.895],[175.064,7.212],[174.579,8.146],[201.489,-6.584],[218.112,-14.904],[169.042,11.397],[213.2,-11.73],[164.842,13.951],[206.498,-7.926],[180.836,6.023],[171.766,11.081],[182.965,5.536],[179.358,7.826],[179.519,7.759],[183.265,6.218],[204.095,-4.776],[215.155,-10.172],[172.683,11.823],[218.327,-11.496],[172.521,12.178],[211.39,-7.697],[190.323,3.43],[201.79,-2.535],[200.716,-0.905],[208.189,-4.229],[184.968,8.195],[194.78,3.219],[185.028,8.879],[182.542,10.294],[211.709,-3.371],[212.241,-3.258],[205.946,0.744],[190.251,9.052],[219.775,-5.657],[209.434,-0.385],[202.493,3.285],[196.791,6.228],[200.957,5.434],[208.044,1.942],[199.851,6.559],[199.968,6.54],[200.908,6.866],[190.932,11.824],[192.326,11.711],[187.929,14.257],[216.04,1.323],[217.401,1.516],[225.57,-2.567],[201.43,10.191],[208.294,7.523],[207.68,7.875],[210.048,6.719],[208.845,9.092],[194.931,15.581],[206.504,12.068],[213.649,8.816],[213.216,9.078],[207.768,12.864],[223.037,6.569],[215.99,10.444],[213.971,13.967],[222.504,9.82],[217.658,12.737],[231.558,6.191],[226.979,10.417],[232.529,9.638],[227.661,12.705],[9.021,22.7],[41.292,-8.62],[44.607,-7.144],[38.76,-10.793],[72.367,6.179],[45.435,-9.437],[55.584,-15.605],[73.968,-7.809],[81.43,-6.458],[87.676,-8.189],[81.636,-15.822],[88.772,-8.584],[99.519,3.589],[89.536,-9.51],[88.28,-11.944],[89.752,-10.236],[94.275,-9.509],[89.253,-16.251],[92.597,-18.697],[103.808,-5.254],[104.442,-4.349],[96.052,-19.062],[97.616,-16.511],[99.987,-14.971],[105.157,-5.742],[100.021,-17.059],[106.785,-10.082],[105.286,-17.753],[112.04,-7.157],[113.503,-5.792],[114.868,-3.414]]
reproduce:
  command: null
  files:
  - path: findings/code/fashi-zoa-465-galaxies/catalog.csv
    label: "The 465 PASS candidates: H I source, galaxy position, size, offset, class (subset of the Zenodo catalog)"
  - path: findings/code/fashi-zoa-465-galaxies/README.md
    label: "What the columns mean and where the full record lives"
  repo: null
  data_inputs: "Full catalog, verification records, frozen test sets and scripts: Zenodo doi:10.5281/zenodo.24031885. Inputs: FASHI DR2 (Zhang et al. 2026), Pan-STARRS1 DR2 and unWISE cutouts (Legacy Survey cutout service), UKIDSS GPS."
credit:
  observed_by: "FAST / FASHI DR2 team (H I); Pan-STARRS1, unWISE and UKIDSS GPS (images)"
  measured_by: "Paul Barbaste (H Company), with Holo 4 agents"
  found_by: "Paul Barbaste (H Company), with Holo 4 agents"
data:
  survey: "FASHI DR2 (FAST H I); Pan-STARRS1; unWISE; UKIDSS GPS"
  release: "FASHI DR2; PS1 DR2; unWISE (neo); UKIDSS GPS DR11"
  usage_rules: "Public archive data. The H I detections are the FASHI team's; this entry adds candidate optical/infrared identifications only."
known_check:
  date: "2026-11-09"
  sources:
  - "120 VizieR tables, each multi-target request carrying a control position with a known entry (empty counted only when the control came back)"
  - "NED and SIMBAD (CfA mirror), HyperLEDA (with a control galaxy)"
  - "SDSS DR17 and DESI DR1 redshifts (NOIRLab Astro Data Lab), WISE-PS1-STRM (MAST HLSP)"
  - "Gaia DR3 galaxy candidates, NVSS, LoTSS-DR3, Sharpless/LBN/LDN nebula catalogs"
  - "Independent second check with its own queries and a literature search"
  result: "No catalog entry on the galaxy and no publication found for these 465, under a 12″ / 0.6 × size match rule. Not queried: two 2MZoA tables without positional search, APM-North, SDSS DR7/DR16 photometric classes, BASS DR3, LS-DR10 photometric redshifts, VII/292 north, Gaia FPR lens candidates."
reported_to: "not yet (RNAAS research note submitted, pending; catalog public on Zenodo doi:10.5281/zenodo.24031885; CDS submission planned)"
---

## Evidence
These are candidates. None has been confirmed by an independent team or by follow-up spectroscopy.

**What was searched.** FASHI DR2 lists 12,284 H I sources at low Galactic latitude (|b| < 20–25°, v_LSR > 450 km/s, outside frequency ranges where artifacts cluster) with no catalogued galaxy, redshift or earlier H I detection inside the beam. For each, 3′ cutouts in Pan-STARRS1 gri and unWISE W1/W2 were graded by automated vision-language agents (Holo 4) given the source's cz, W50 and expected angular size.

**Independent looks.** Each field got three independent looks from a first classifier; a galaxy was kept when at least two agreed within 30″. A second classifier graded the same cutouts independently. Candidates then got a multi-band check (Pan-STARRS1 colour and deep stack, unWISE, UKIDSS GPS) graded again by both classifiers.

**Tests on held-out sets.** The vote was tuned on a dev set and tested once on a blind and once on a held-out set: it recovered 81% of known galaxies hidden in the test fields and flagged a galaxy in 16% of blank fields. Part of that 16% is real background galaxies, which is why everything after the vote exists. 20 known galaxies were mixed unmarked into the multi-band runs as controls; all passed both classifiers.

**Known-object recovery.** A first catalog pass removed 2,245 already-catalogued galaxies the agents had found blind; the object-level verification then found 874 more of the remaining candidates already listed or known.

**Proven zeros.** Every catalog request carried a control position with a known entry; an empty answer counted as "no entry" only when the control rows came back. Candidates outside the WISE-PS1-STRM footprint, or without an answer from the independent check, were set to REVIEW, not PASS.

## Measured
- H I: FASHI DR2 position, cz, W50 and S/N (FASHI team values, unchanged).
- Galaxy: position (mean of the agreeing looks; refined to the nearest WISE-PS1-STRM galaxy within 20″ when available), approximate visible size, offset from the H I centroid, and multi-band grades from both classifiers.
- Cutouts: Pan-STARRS1 gri, 90″, north up, east left.

## Inferred
- Distance: cz / H0 with H0 = 70 km/s/Mpc (about 9 to 300 Mpc). Valid only if the galaxy is the H I source.
- Association: from galaxy-to-H I offsets and blank fields, a working estimate that two thirds to nine tenths of the candidates are the true H I source, depending on class. This rate was not measured on the final 465.

## Confidence
Judgment call, not a computed probability. The images show that a galaxy is present near each H I position; they do not prove it is the H I source. Some candidates will turn out to be listed in a catalog that was not queried.

## Left out
- 284 candidates marked REVIEW (an unproven query, a physical flag, a nebula or a neighbouring galaxy).
- 766 LISTED (galaxy compilation, photometric or machine-learning classification, QSO/AGN list) and 108 KNOWN (named entry, redshift or H I detection on the galaxy).
- 1,151 weakest detections (class C, first classifier only) set aside before verification.
- Hermes (FASHI J050141.87+500741.8), the edge-on spiral found by hand that started the search, is not in this batch.

## Open questions
- An optical redshift, or H I interferometry, for each candidate would confirm or refute the association.
- Catalogs not queried (listed above) could hold some of these galaxies.

## Reproduce
`findings/code/fashi-zoa-465-galaxies/catalog.csv` holds the 465 PASS rows. The full catalog (12,284 fields, every candidate with its class and catalog status), one verification record per candidate, the frozen test sets, selection rules and scripts are on Zenodo: doi:10.5281/zenodo.24031885 (version 2). Write-up: https://hcompany.ai/blog/a-thousand-pairs-of-eyes

## Corrections
