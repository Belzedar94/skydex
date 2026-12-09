# TIC 451641911 — manual vetting notes (2026-10-09): CANDIDATE (batch 2)

Star: M dwarf, Teff 3646 K, R* 0.49 Rsun, M* 0.49 Msun, d = 41.1 pc (134 ly), Tmag 10.93; Gaia DR3 5348051255019179520.
Signal: P = 3.90973 d, box depth 643 ± 73 ppm, ~1.5 h, ≈1.37 R⊕ (box depth, undiluted); SDE 20.9, S/N 8.7;
29 transits in 2019 (S10), 2021 (S37), 2023 (S63, S64), 2025 (S90). Search run with max_duty = 0.16.

Checks:
- Not in TOI / CTOI / confirmed within 30″; no period-matching TCE on it or on any TIC star within 60″.
- Automated vetting: no flags (odd/even 1.8σ, secondary −2.6σ, transits consistent, largest single share 14%).
- Leak-free held-out tests: hide 2019 → blind search of the rest finds 3.9097 d (SDE 18.2), 2019 dip 435 ± 149 ppm, p = 0.003;
  hide 2023 → 3.9097 d (SDE 11.7), 2023 dip 655 ± 128 ppm, p = 0.0005; hide 2025 → 3.9097 d (SDE 13.6), 2025 dip 676 ± 159, p = 0.0005;
  hide 2021 → rest finds 7.8194 d = 2 × P (the same signal at every other transit; counted as inconclusive).
- Independent reductions of the same pixels: TESS-SPOC 527 ± 107 ppm, QLP 578 ± 84 ppm.
- Centroids (TESS-SPOC S10, S37): no shift (0.2σ, 1.1σ).
- Gaia RUWE 0.98 (no astrometric sign of a companion).

Caveats:
- Crowded field (636 Gaia sources within 150″); faint stars at 11–25″ (G 15.9–19.8) could mimic it as eclipsing binaries
  with 2–80% eclipses. Neighbours ≳20″ are disfavoured by the null centroid shift; closer ones are not excluded.
- S/N 8.7; not yet independently audited; batch-2 false-alarm calibration pending at time of writing.

## Independent audit (fresh agent, own code) — 2026-10-09
Real & astrophysical: probably (~85–90%); planet on this star: plausible (~60–75%), not secure. Re-derived 707 ± 77 ppm
(S/N 9.2, transit-masked detrending); blind BLS top peak 3.909731 d (SDE 21.6); flat-bottomed (V disfavoured, Δχ² = 10);
T14 1.65 h → b ≈ 0.4; survives 13 detrending variants, leave-one-sector/transit-out; aperture-size test (QLP S63–S90) flat →
no source beyond ~50″; QLP SAP_X/Y are not centroids, so S63–S90 lack centroid information. Noted: the earlier blind hold-out
p-values are only a consistency check (the star/period were selected using all years); QLP S10 shallower than SPOC (2.1σ).

## Pre-registered test on never-used 2026 data (S99, S100) — PASS
Predictions + fixed analysis + pass/fail rules written and hashed before download (results/preregistration_2026.md,
SHA-256 33baa72e267bad989f2b09de1260bd94c8ee82cd15dd0f21499507bf504898d0, 2026-10-09 19:43 UTC).
Result: 9 of 14 predicted transits covered; depth at predicted times 590 ± 77 ppm (S/N 7.6; expected ≈ 700);
random-phase p = 0.0005 (null max S/N 2.4) → PASS. This data played no part in finding or selecting the signal.

## Follow-up after Codex's review (2026-10-10)
- Codex independently reproduced the dip (672 ± 107 ppm earlier data; 683 ± 127 ppm in the 2026 data, 9 transits).
- Wording corrected: p = 0.0005 is a random-phase test (and the floor of 2000 trials), NOT the probability that the
  candidate is false; the audit's 85–90% / 60–75% figures are judgement calls, not calibrated validation probabilities.
- QLP timestamp notice (archive.stsci.edu/hlsp/qlp: barycentric-correction error from the second half of S99 to S104):
  our downloaded S99/S100 QLP times differ from TESScut times by −69 to +57 s (S100) and ~+25 s (S99), vs ~−20 s in the
  unaffected S90 → at most ~1–2 min, negligible against the 1.7 h transit; the pre-registered result is unaffected.
- Light-travel time: predicted UTC times were barycentric; geocentric UTC (what an observer sees) is ~5 min later:
  next transits 2026-10-13 08:10 UTC and 2026-10-17 06:00 UTC (±7 min), matching Codex.
- Aperture anomaly reproduced: S100 QLP depth 145 ± 98 (1×1 px) → 589 ± 98 (3×3) → 755 ± 145 ppm (5×5); S99 runs the other
  way (686 → 507 → 429); S63/S64/S90 flat. The direction in S100 is what an off-target source would produce.
- Pixel-level source test (scripts/pixel_source_test.py; TESScut cutouts with sky subtracted; per-pixel light loss in transit
  fitted with Gaussian PSFs at all Gaia DR3 positions, G < 20.5): the target is the best-matching source combined over
  sectors and specifically in S100. Every neighbour bright enough to produce the dip (G 17.8–20.4 at 11–14″; G 15.9–17.0
  at 20–25″) is disfavoured by Δχ² = 38–131. The only star not distinguishable (G 20.0 at 5″) would need a >100% eclipse.
  → The S100 aperture effect is most likely a 1×1-aperture artefact. Remaining blend space: sources within ~1–2″ of the
  target (undetected background star or bound companion) — needs high-resolution imaging.
- Other tests (2026-10-10): rotation ~9.4 d (not the transit period); on the empirical main sequence (+0.03 mag, no bright
  twin); no Gaia eclipsing binaries within 2′; transit flat-bottomed (V disfavoured, Δχ² 7.6); no second planet found.

## TRICERATOPS statistical validation (2026-10-10; v1.1.0, sandboxed env, no contrast curve available)
FPP = 0.0771 ± 0.0013, NFPP = 0.0203 (3 runs). TP 76.7%, PTP 12.2%, STP 5.8%, DTP 3.2%, nearby EBs ≲0.3% each.
→ "likely planet", not validated. Without high-resolution imaging, unresolved-companion scenarios dominate the FPP;
a speckle/AO contrast curve would be the largest single improvement.

## LEO-Vetter 1.2.0 (official PyPI wheel, sandboxed env; Claude's own light curves) — 2026-10-10
Passes all 17 flux-level checks (13 false-alarm + 4 false-positive) under four detrending choices on identical data
(biweight 0.5 / 0.75 / 1.0 d, and 0.75 d with transits masked). Control: the same setup flags three signals we had
rejected (sector-start ramps, blended binary, year-dependent depth) but passes TIC 117008676, whose problems are only
visible at the pixel/astrometry level — LEO's flux tests complement, not replace, the pixel and Gaia tests.
Codex's independent LEO run (on its own reductions) reported processing-dependent warnings; it is re-running with
matched observations.
