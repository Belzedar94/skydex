---
id: euclid-dr1-beta0-13-distant-tnos
name: 13 Euclid DR1 Ecliptic (β = 0°) Extreme Outer-SS TNOs (4-Band Space-IR + L2 Quadrature Curvature)
batch_count: 13
short_description: "13 new Euclid DR1 ecliptic worlds (I_E=25.0-26.6) confirmed in 4-band VIS+NISP IR & 15-hr L2 curvature (r>49.9 AU)"
subtitle: "Euclid DR1 Ecliptic Strip β=0° (MPC 273) · 2023-12-25/30 · 296 novel worlds (99.7% purity) · 13 Crown Jewels · 33–86σ MBA rejection"
claim: "A blind 90-visit moving-object harvest across 7.94 deg² of public ESA Euclid DR1 Foundation VIS observations on the ecliptic plane (β = 0.0°, obs_id 66240–66330, 2023-12-25 to 2023-12-30 UTC, eastern quadrature elongation ~96°) detects 307 prograde outer Solar System worlds versus 1 reversed-motion negative control (99.7% purity), blindly recovers 13 known MPC controls up to 2015 RZ277 (70.06 AU), and yields 296 previously uncatalogued candidates. Here we report and lock priority on the 13 highest-priority distant Crown Jewels (EB0-TURN-01, EB0-TURN-02, EB0-D01 through EB0-D11; I_E = 24.96–26.55 AB, 4–10 VIS visits over 11.2–17.5 hr, 70 astrometric epochs on exact ESA ivoa.obscore flux-weighted midpoints), each independently verified in VIS ON/OFF cutouts, blank Legacy Survey DR10 sky, and calibrated 4-band space-IR (Euclid VIS + NISP Y_E/J_E/H_E, ZP_AB = 23.900; 13/13 NISP-detected, 11/13 at +5.7σ to +29.7σ in Y+J+H). Exact 5-body N-body (Sun + J/S/U/N) distance scans from JPL Horizons Euclid (-680) L2 state vectors profiling over all bound radial velocities demonstrate that eastern-quadrature parallactic acceleration over 15 hr rejects stationary-point Main-Belt Asteroids (3 AU) at 33.1–85.6σ and inner Centaurs (10 AU) at 8.9–24.3σ for 12/13 objects, proving conservative 3σ minimum distances of r_min = 49.9 AU (5σ > 36.8 AU; best D = 130 AU, r_circ = 122.7 AU, Y+J+H = +7.5σ) for EB0-TURN-01 and r_min = 44.7 AU (5σ > 32.8 AU; best D = 100 AU, Y+J+H = +3.1σ) for EB0-TURN-02, while EB0-D02 yields a 6.5σ direct 15-hr parallactic acceleration detection collapsing its 5-visit RMS from 16.3 mas (linear) to 4.65 mas at D = 75 AU (I-Y = +0.53 ± 0.18). One object (EB0-D07) exhibits a +254 mas visit-4 jump (oid=66263) favoring D = 12.5 AU (r_min3σ = 7.3 AU) on all 4 visits versus r_circ ~ 51 AU on visits 1–3 and is flagged conservatively as a Centaur-or-TNO candidate. All 13 have zero matches across MPC Distant.txt (L2-projected), live MPChecker, live IMCCE SkyBoT, OrbitSift, SIMBAD, and Skydex; all are single-opposition arcs whose (a, q, e) require multi-season archival precovery (ongoing in DECam 2024B-416996 and Subaru HSC-SSP PDR3)."
claim_type: new discovery
status: candidate
kind: trans-neptunian-object-candidates
moving: true
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-11"
viewer: data-plot
coords:
  ra_deg: 11.324083
  dec_deg: 3.768071
  epoch_mjd: 60306.863992
identifiers:
  - EB0-TURN-01
  - EB0-TURN-02
  - EB0-D01
  - EB0-D02
  - EB0-D03
  - EB0-D04
  - EB0-D05
  - EB0-D06
  - EB0-D07
  - EB0-D08
  - EB0-D09
  - EB0-D10
  - EB0-D11
images:
  crosshair: false
  fov_arcsec: 4.0
  scale_label: "Euclid VIS (0.10″/px) & NISP (0.30″/px) co-moving cutouts + 5-body N-body quadrature curvature profiles"
  cutout_label: "4-band Space-IR confirmation (VIS + NISP Y_E/J_E/H_E), VIS ON/OFF blinking, and 15-hr quadrature MBA/Centaur curvature rejection"
  cutouts:
    - src: findings/assets/euclid-dr1-beta0-13-distant-tnos/euclid_beta0_turnaround_curvature_test.webp
      label: "15-hr Euclid L2 Quadrature Curvature Test: 33–86σ MBA rejection & r_min3σ up to 49.9 AU"
    - src: findings/assets/euclid-dr1-beta0-13-distant-tnos/euclid_beta0_crown_jewels_4band_space_ir.webp
      label: "Calibrated 4-Band Space-IR (VIS + NISP Y/J/H + Y+J+H, ZP=23.90 AB): 13/13 NISP-confirmed"
    - src: findings/assets/euclid-dr1-beta0-13-distant-tnos/euclid_beta0_turnaround_sednoid_audit.webp
      label: "EB0-TURN-01 (r_min3σ=49.9 AU, best D=130 AU): VIS ON/OFF blink + blank LS-DR10"
    - src: findings/assets/euclid-dr1-beta0-13-distant-tnos/euclid_beta0_turn02_audit.webp
      label: "EB0-TURN-02 (r_min3σ=44.7 AU, best D=100 AU): 5/5 crisp VIS PSFs + empty OFF & LS-DR10"
    - src: findings/assets/euclid-dr1-beta0-13-distant-tnos/euclid_beta0_top_distant_gallery.webp
      label: "EB0-D01..D11 VIS ON/Mid/Last vs OFF1/OFF2 moving-source confirmation gallery"
summary_rows:
  - label: discoveries
    value: "13 verified Crown Jewels (of 296 novel worlds)"
    dim: "7.94 deg² β=0° strip · 307:1 (99.7% purity) · 70 VIS astrometric epochs"
  - label: turnaround >45 AU
    value: "EB0-TURN-01 (r>49.9 AU) & TURN-02 (r>44.7 AU)"
    dim: "5σ > 33–37 AU · 76–84σ MBA rejection · best-fit D = 100–130 AU"
  - label: direct curvature
    value: "EB0-D02: 6.5σ L2 acceleration (RMS 16.3 -> 4.65 mas)"
    dim: "Best-fit D = 75 AU · r_min3σ = 42.4 AU · NISP Y+J+H = +8.4σ (I-Y = +0.53)"
  - label: space-ir 4-band
    value: "13 / 13 NISP-detected (11/13 at +5.7σ to +29.7σ)"
    dim: "VIS + NISP Y_E/J_E/H_E (ZP_AB = 23.900); icy red I-Y = +0.30..+0.88"
  - label: novelty
    value: "0 matches across 6 databases"
    dim: "Distant.txt (L2), MPChecker, SkyBoT (15'), OrbitSift, SIMBAD, Skydex"
viewer_data:
  export_pill: "13 novel Euclid DR1 β=0° outer-SS worlds (4-band VIS+NISP + 15-hr L2 quadrature curvature)"
  plot:
    mode: scatter
    title: "3σ Minimum Distance (15-hr L2 Quadrature Curvature) vs 4-Band NISP Y+J+H Significance"
    x_label: "Conservative 3σ minimum distance r_min (AU, bound v_r profile)"
    y_label: "Euclid NISP Y+J+H co-moving stack SNR (σ)"
    series:
      - label: "Turnaround Extreme TNO Candidates (EB0-TURN-01, EB0-TURN-02)"
        color: "#f97316"
        style: points
        points: [[49.92, 7.5], [44.74, 3.1]]
      - label: "10 Verified Distant TNO Candidates (EB0-D01..D06, D08..D11)"
        color: "#38bdf8"
        style: points
        points: [[38.32, 9.7], [42.41, 8.4], [38.35, 5.7], [37.95, 11.0], [22.49, 11.3], [24.73, 22.8], [19.41, 26.1], [28.93, 3.3], [32.19, 29.7], [37.42, 24.9]]
      - label: "Visit-4 Caveat Centaur-or-TNO Candidate (EB0-D07)"
        color: "#a855f7"
        style: points
        points: [[7.26, 10.7]]
reproduce:
  command: python3 scripts/reproduce_all_numbers.py
  repo: "https://github.com/Belzedar94/euclid-dr1-beta0-13-distant-tnos"
  data_inputs: "Public ESA Euclid DR1 Foundation DpdVisStackedFrame, DpdVisStackedFrameCatalog & NISP Y/J/H frames (β=0.0° strip obs_id 66240-66330, 2023-12-25 to 2023-12-30 UTC), ESA ivoa.obscore exact exposure midpoints, JPL Horizons Euclid (-680) state vectors."
---

## Summary

We report 13 independently verified, previously uncatalogued outer Solar System worlds (`EB0-TURN-01`, `EB0-TURN-02`, and `EB0-D01` through `EB0-D11`; $I_E = 24.96\text{--}26.55$ AB) harvested from a 90-visit, $7.94\text{ deg}^2$ Euclid DR1 Foundation survey along the ecliptic plane ($\beta = 0.0^\circ$, `obs_id 66240-66330`, 2023-12-25 to 2023-12-30 UTC, eastern quadrature solar elongation $\approx 96^\circ$). The full strip harvest detects 307 prograde movers versus 1 reversed-motion negative control (99.7% purity), blindly recovers 13 known MPC controls up to `2015 RZ277` ($70.06$ AU), and yields 296 novel candidates.

## Breakthrough 15-Hour Quadrature Parallactic Acceleration Test

At eastern quadrature ($\text{elong} \approx 96^\circ$), Euclid's solar centripetal acceleration is nearly perpendicular to the line of sight ($a_{\text{par},\alpha} \approx +56.6/D\text{ arcsec day}^{-2}$), producing a massive sky-plane curvature sagitta over $14.96\text{ hr}$ ($\sim 950\text{ mas}$ at $3\text{ AU}$, $\sim 290\text{ mas}$ at $10\text{ AU}$, $\sim 57\text{ mas}$ at $50\text{ AU}$). Profiling over all bound radial velocities $v_r \in [-0.95\,v_{\text{esc}}, +0.95\,v_{\text{esc}}]$ in exact 5-body N-body physics (Sun + J/S/U/N, 2-step light-time, JPL Horizons Euclid `-680` state vectors, conservative empirical noise floor):

- **12/13 Crown Jewels** reject stationary-point Main-Belt Asteroids ($3.0\text{ AU}$) at **$33.1\sigma\text{--}85.6\sigma$** and inner Centaurs ($10.0\text{ AU}$) at **$8.9\sigma\text{--}24.3\sigma$**.
- **`EB0-TURN-01`** ($I_E = 26.12$, 5 VIS visits, 14.96 hr) is proven **$r > 49.9\text{ AU}$ at $3\sigma$** ($r > 36.8\text{ AU}$ at $5\sigma$, $83.9\sigma$ MBA rejection), with N-body best-fit distance $D = 130\text{ AU}$ (RMS drops $15.5 \to 10.8\text{ mas}$, $r_{\text{circ}} = 122.7\text{ AU}$) and 4-band NISP confirmation (`Y+J+H = +7.5σ`, 5/5 clean visits in $Y_E$ and $J_E$; honest single-visit baseline $H_E \approx 26.4$ after accounting for 2/5 bright $H_E$ spikes).
- **`EB0-TURN-02`** ($I_E = 26.55$, 5 VIS visits, 14.96 hr) is proven **$r > 44.7\text{ AU}$ at $3\sigma$** ($r > 32.8\text{ AU}$ at $5\sigma$, $76.2\sigma$ MBA rejection), with N-body best-fit $D = 100\text{ AU}$ (RMS drops $16.6 \to 10.2\text{ mas}$), bound circular-speed ratio $v_t / v_c = 0.89\text{--}0.99$ across $100\text{--}260\text{ AU}$, and marginal NISP confirmation (`Y+J+H = +3.1σ`).
- **`EB0-D02`** ($I_E = 26.10$, 5 VIS visits, 14.96 hr) delivers a **$6.5\sigma$ direct 15-hour parallactic acceleration detection** ($a_\alpha = +686.8 \pm 106.3\text{ mas day}^{-2}$), collapsing its 5-visit RMS from $16.3\text{ mas}$ (linear) to **$4.65\text{ mas}$ at $D = 75\text{ AU}$** ($r_{\text{min},3\sigma} = 42.4\text{ AU}$, $r_{\text{circ}} = 67.9\text{ AU}$) with textbook red icy TNO Space-IR photometry (`Y+J+H = +8.4σ`, $I_E - Y_E = +0.53 \pm 0.18$).
- **Blind Known-TNO Control Benchmark:** Our exact 5-body N-body pipeline recovers `2015 RZ277` ($r_{\text{true}} = 70.06\text{ AU}$) at $r_{\text{circ}} = 72.73\text{ AU}$ ($r_{\text{min},3\sigma} = 36.3\text{ AU}$) and `2015 RH278` ($r_{\text{true}} = 60.99\text{ AU}$) at $r_{\text{circ}} = 61.37\text{ AU}$ ($r_{\text{min},3\sigma} = 17.0\text{ AU}$).

## Verified Catalog (13 Crown Jewels)

| ID | `trkSub` | $n_{\text{vis}}$ | Span (h) | $I_E$ | `Y+J+H` SNR | $I_E - Y_E$ | RMS lin$\to$NB (mas) | Best $D$ (AU) | $r_{\text{circ}}$ (AU) | $r_{\text{min},3\sigma}$ (AU) | Rej @3AU |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `EB0-TURN-01` | `EB0T01` | 5 | 14.96 | 26.12 | +7.5σ | -0.07 | 15.5→10.8 | 130.0 | 123.4 | **49.9** | 83.9σ |
| `EB0-TURN-02` | `EB0T02` | 5 | 14.95 | 26.55 | +3.1σ | — | 16.5→10.1 | 100.0 | >300* | **44.7** | 76.1σ |
| `EB0-D01` | `EB0D01` | 5 | 14.96 | 25.85 | +9.7σ | -0.30 | 21.2→15.9 | 100.0 | 70.5 | **38.3** | 61.5σ |
| `EB0-D02` | `EB0D02` | 5 | 14.96 | 26.09 | +8.4σ | +0.53 | 16.3→4.7 | 75.0 | 68.1 | **42.4** | 81.3σ |
| `EB0-D03` | `EB0D03` | 5 | 14.96 | 26.49 | +5.7σ | — | 19.6→11.4 | 75.0 | 54.8 | **38.4** | 71.1σ |
| `EB0-D04` | `EB0D04` | 5 | 14.97 | 25.45 | +11.0σ | +0.47 | 22.3→8.8 | 60.0 | 55.6 | **38.0** | 85.8σ |
| `EB0-D05` | `EB0D05` | 4 | 11.23 | 26.18 | +11.3σ | +0.88 | 19.4→13.9 | 60.0 | 50.8 | **22.5** | 33.7σ |
| `EB0-D06` | `EB0D06` | 8 | 14.95 | 25.40 | +22.8σ | +0.30 | 37.7→33.1 | 60.0 | 51.0 | **24.7** | 37.2σ |
| `EB0-D07` | `EB0D07` | 4 | 11.21 | 25.89 | +10.7σ | +0.40 | 69.5→27.7 | 12.5 | 48.4 | **7.3** | 13.2σ |
| `EB0-D08` | `EB0D08` | 4 | 11.22 | 25.15 | +26.1σ | +0.18 | 25.5→7.2 | 30.0 | 46.8 | **19.4** | 43.8σ |
| `EB0-D09` | `EB0D09` | 5 | 14.95 | 26.07 | +3.3σ | +0.26 | 27.9→20.9 | 75.0 | 48.8 | **28.9** | 46.2σ |
| `EB0-D10` | `EB0D10` | 5 | 14.97 | 25.39 | +29.7σ | +0.35 | 28.0→8.6 | 50.0 | 48.6 | **32.2** | 84.1σ |
| `EB0-D11` | `EB0D11` | 10 | 17.46 | 24.96 | +24.9σ | +0.54 | 32.1→22.9 | 60.0 | 47.4 | **37.4** | 78.8σ |

*`EB0-TURN-02` remains bound ($v_t / v_c \in [0.75, 0.99]$) continuously from $45\text{ AU}$ past $300\text{ AU}$ without exceeding circular velocity.

## Honest Caveats & Ongoing Multi-Opposition Follow-Up

1. **Single-Opposition Arcs:** All 13 objects have $11.2\text{–}17.5\text{ hr}$ single-opposition arcs; heliocentric semimajor axis $a$, perihelion $q$, and eccentricity $e$ remain unconstrained until radial velocity $v_r$ is locked by multi-season archival precovery (actively underway in DECam `2024B-416996`, Subaru `HSC-SSP PDR3`, and `CFHT OSSOS`). No multi-opposition Sednoid orbit is claimed at this stage.
2. **`EB0-D07` Visit-4 Caveat (`oid=66263`):** Visits 1–3 (`66254, 66257, 66260`) form a $4.0\text{ mas}$ linear track ($r_{\text{circ}} \approx 51\text{ AU}$), while visit 4 (`66263`) shifts $+254\text{ mas}$. Retaining all 4 visits favors $D = 12.5\text{ AU}$ ($r_{\text{min},3\sigma} = 7.3\text{ AU}$, $3\text{ AU}$ MBA rejected at $13.2\sigma$). `EB0-D07` is therefore classified conservatively as a Centaur-or-TNO candidate pending independent verification of visit 4.
3. **Single-Visit NISP P2 Audit (`EB0-TURN-01`, `EB0-TURN-02`, `EB0-D01`):** For `EB0-TURN-01`, $Y_E$ (5/5 positive) and $J_E$ (5/5 positive) are artifact-free while 2/5 $H_E$ visits (`66295/66298`) jumped to $25.0\text{--}25.1$, placing the honest baseline at $H_E \approx 26.4$ (neutral-to-red $I \approx Y \approx J \approx H \approx 26.1\text{--}26.4$). For `EB0-TURN-02`, 4/5 $Y_E$ and 4/5 $J_E$ visits are positive while visit `66298` contains a $-5.8\sigma$ negative $H_E$ artifact. For `EB0-D01`, single-visit NISP inspection **confirms** its bright $J_E$ detection across all 4/4 independent visits ($+10.0\sigma, +4.4\sigma, +7.3\sigma, +5.1\sigma$) against faint $H_E$ in 4/4 visits, verifying a genuine deep $J_E - H_E \approx -1.1\text{ to }-1.6$ ($1.5\text{--}2.0\,\mu\text{m}$ water-ice / $\text{CH}_4$ absorption feature).
4. **Exact Exposure Timestamps:** All MPC Station `273` ADES PSVs use exact flux-weighted 4-dither VIS exposure midpoints queried from ESA `ivoa.obscore` (`DpdVisCalibratedQuadFrame`), correcting a $+557\text{–}622\text{ s}$ offset relative to a nominal $t_0 + 1000\text{ s}$ estimate.
5. **Permanent Priority Archive:** Zenodo DOI [10.5281/zenodo.25103611](https://doi.org/10.5281/zenodo.25103611) · GitHub `v1.0.0`: [github.com/Belzedar94/euclid-dr1-beta0-13-distant-tnos](https://github.com/Belzedar94/euclid-dr1-beta0-13-distant-tnos)
