"""Build the self-contained write-up (HTML with embedded figures; print to PDF from a browser).

Usage: python make_writeup.py  ->  claude/writeup/writeup.html
"""
import base64
import csv
import hashlib
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ph.config import PROJECT, RESULTS  # noqa: E402

OUT = os.path.join(PROJECT, "writeup")
os.makedirs(OUT, exist_ok=True)
FU = os.path.join(PROJECT, "followup")


def img(path, caption):
    b64 = base64.b64encode(open(path, "rb").read()).decode()
    return f'<figure><img src="data:image/png;base64,{b64}"><figcaption>{caption}</figcaption></figure>'


def fit(tic):
    return json.load(open(os.path.join(RESULTS, "deep", f"TIC{tic}_s1_fit.json")))


def pm(f, k, nd):
    v = f[k]
    return f"{v['median']:.{nd}f} <sup>+{v['plus']:.{nd}f}</sup><sub>−{v['minus']:.{nd}f}</sub>"


def transits(tic, n=8):
    rows = list(csv.DictReader(open(os.path.join(FU, f"TIC{tic}_transits_to_mid2027.csv"))))
    vis = [r for r in rows if r["observable_from"]][:n]
    return "".join(f"<tr><td>{r['mid_utc']}</td><td>±{float(r['sigma_min']):.0f} min</td>"
                   f"<td>{r['ingress_utc']}–{r['egress_utc']}</td><td>{r['observable_from']}</td></tr>" for r in vis)


A, B = fit(451641911), fit(26432942)
prereg_hash = open(os.path.join(RESULTS, "preregistration_2026.sha256")).read().split()[0]
pr = json.load(open(os.path.join(RESULTS, "preregistration_2026_result.json")))

html = f"""<!doctype html><html><head><meta charset="utf-8">
<title>Two small planet candidates around nearby M dwarfs in archival TESS data</title>
<style>
body {{ font-family: Georgia, 'Times New Roman', serif; max-width: 52rem; margin: 2.5rem auto; padding: 0 1.2rem; color:#111; line-height:1.5; }}
h1 {{ font-size:1.6rem; line-height:1.25; }} h2 {{ font-size:1.2rem; margin-top:2rem; border-bottom:1px solid #ccc; }}
h3 {{ font-size:1.05rem; }}
table {{ border-collapse: collapse; font-size: .9rem; margin: .6rem 0 1rem; }}
th, td {{ border-bottom: 1px solid #ddd; padding: 3px 8px; text-align:left; vertical-align:top; }}
figure {{ margin: 1rem 0; }} img {{ max-width:100%; border:1px solid #ddd; }}
figcaption {{ font-size:.85rem; color:#444; }} .abstract {{ background:#f6f6f3; padding: .8rem 1rem; }}
code {{ font-size:.85rem; }} @media print {{ body {{ max-width:none; margin: 1cm; }} figure {{ break-inside: avoid; }} }}
</style></head><body>

<h1>Two small planet candidates around nearby M dwarfs found in archival TESS full-frame-image data:
TIC 451641911 and TIC 26432942</h1>
<p><b>[Your name]</b> · independent researcher · analysis carried out with Claude Code (Anthropic), reviewed by
independent AI agents and OpenAI Codex · October 2026<br>
<i>Status: planet candidates. Not confirmed, not statistically validated.</i></p>

<div class="abstract"><b>Summary.</b> I searched TESS light curves of ~2,900 nearby (&lt; 60 pc) small dwarf stars that
were observed in at least two different years but almost only in full-frame images, so that no official pipeline had
searched all their data together. Two periodic transit-like signals survived all automated and manual vetting and are
not in the TOI, CTOI or confirmed-planet lists, nor among 312,011 SPOC threshold-crossing events:
<b>TIC 451641911</b> (P = 3.90973 d, depth ≈ 610 ppm, R<sub>p</sub> ≈ 1.33 R<sub>⊕</sub>, d = 41.1 pc) and
<b>TIC 26432942</b> (P = 10.38750 d, depth ≈ 700 ppm, R<sub>p</sub> ≈ 1.30 R<sub>⊕</sub>, d = 34.3 pc).
The TIC 451641911 signal was recovered at pre-registered times in 2026 TESS data never used by the search
(590 ± 77 ppm, S/N 7.6). Pixel-level analysis places the light loss on the target star for both. Both pass all 17
LEO-Vetter checks; TRICERATOPS gives FPP = 0.013 (TIC 26432942, with archival AO imaging) and 0.077 (TIC 451641911),
i.e. "likely planet" for both. High-resolution imaging and ground-based photometry are needed to rule out blends within
~2″.</div>

<h2>1. Motivation and sample</h2>
<p>The project was prompted by a community report (u/This_Cell_1829, r/ClaudeAI, October 2026) of an unreported planet
candidate, TIC 4206066, found by combining TESS data from several years for a star observed mostly in full-frame
images. My pipeline recovers both of that star's reported signals (3.18 d and 11.13 d) blind, which served as the
positive control.</p>
<p>Targets came from the TESS Input Catalog v8.2: dwarfs within 60 pc with T &lt; 11.5 (21,099 stars), observed in ≥ 2
calendar years, with at most one sector of 2-min cadence, no known planet/TOI/CTOI. Batch 1 (668 stars, R<sub>*</sub>
≤ 1 R<sub>☉</sub>) and batch 2 (2,254 stars, R<sub>*</sub> ≤ 0.6 R<sub>☉</sub>) were searched: 2,922 stars in total.</p>

<h2>2. Data and search</h2>
<ul>
<li>Per sector, one light curve: TESS-SPOC FFI (PDCSAP) where available, otherwise MIT QLP; QUALITY = 0 only
(this removes scattered-light stretches). Files from MAST and STScI's public AWS mirror.</li>
<li>Binned to 10 min, detrended with a 0.75-day sliding biweight, flares clipped.</li>
<li>Box Least Squares on all years jointly, 0.4–20 d, fine period grid; strongest signal recorded, masked, search
repeated (up to 3 signals). Batch 2 limited the box duration to ≤ 16% of the period.</li>
</ul>

<h2>3. Vetting</h2>
<h3>3.1 Automated checks</h3>
<p>Every signal was tested for: low SDE or S/N; fewer than 3 transits; one dominant event; odd/even depth difference;
secondary eclipse; sinusoidal variability or brightening at phase 0.5; dips at data-segment edges; depth changing
between years; inconsistent individual transit depths; duration too long for the star; radius too large; periods near
the TESS orbit; aliases of binaries; periods recurring after masking; period matches with TOIs, CTOIs, confirmed planets
and SPOC TCEs (also for stars within 60″ and duplicate catalogue entries).</p>
<h3>3.2 False-alarm calibration</h3>
<p>Each light curve was inverted <i>before</i> cleaning and searched identically; real dips become brightenings that BLS
ignores, so inverted detections sample noise and symmetric systematics. Batch 1 (654 stars): no inverted peak with
SDE ≥ 12 passed all checks (strongest 11.7). Batch 2 (700 random stars): 3 passed at SDE ≥ 12 (strongest 18.8),
traced to residual starspot modulation — so roughly half of batch 2's automated passes are expected to be noise. None of
those four noise peaks passed a leak-free held-out-year test. TIC 26432942 (SDE 15.5, batch 1) and TIC 451641911
(SDE 20.9, batch 2) are above every vetted noise peak of their batch.</p>
<h3>3.3 Second-stage tests (survivors only)</h3>
<p>Blind hold-out tests (hide one year, re-run the full blind search on the rest, predict the hidden year); TESS-SPOC vs
QLP reductions; aperture-size dependence; flux-weighted centroids; a pixel-level source test (sky-subtracted TESScut
cutouts, per-pixel light loss in transit fitted with PSFs at all Gaia DR3 positions with G &lt; 20.5); Gaia RUWE and
radial-velocity scatter; colour–magnitude position against the empirical main sequence of the 21k-star sample;
neighbour variability (Gaia DR3); rotation; limb-darkened MCMC transit fit and stellar-density comparison; LEO-Vetter
1.2.0; TRICERATOPS 1.1.0.</p>
<p>Of 13 signals examined at this stage, 2 survive, 1 is a likely blended binary (in-transit centroid shift, RUWE 16),
3 remain unconfirmed weak signals and 7 were rejected (centroid shifts toward neighbours, failed predictions, segment-edge
ramps, year-dependent depths).</p>

<h2>4. TIC 451641911</h2>
<p>2MASS J11281076-5354197 · Gaia DR3 5348051255019179520 · RA 11:28:10.8, Dec −53:54:20 · d = 41.14 ± 0.05 pc ·
T = 10.93, V = 12.82, K<sub>s</sub> = 8.75 · M dwarf, T<sub>eff</sub> 3646 ± 157 K, R<sub>*</sub> 0.494 ± 0.015
R<sub>☉</sub>, M<sub>*</sub> 0.492 ± 0.020 M<sub>☉</sub> · sectors 10, 37, 63, 64, 90 (+ 99, 100 for the blind test) ·
crowded field (TIC contamination ratio 0.46).</p>
<table><tr><th>Period</th><td>{pm(A, 'P', 6)} d</td></tr>
<tr><th>T<sub>0</sub></th><td>{A['t0_btjd']['median'] + 2457000:.5f} ± {0.5 * (A['t0_btjd']['plus'] + A['t0_btjd']['minus']):.5f} BJD<sub>TDB</sub></td></tr>
<tr><th>R<sub>p</sub>/R<sub>*</sub></th><td>{pm(A, 'k', 4)}</td></tr><tr><th>R<sub>p</sub></th><td>{pm(A, 'rp_earth', 2)} R<sub>⊕</sub> (undiluted)</td></tr>
<tr><th>T<sub>14</sub></th><td>{pm(A, 'T14_h', 2)} h</td></tr><tr><th>b</th><td>{pm(A, 'b', 2)}</td></tr>
<tr><th>ρ<sub>*</sub> from transit</th><td>{pm(A, 'rho_transit', 1)} g cm<sup>−3</sup> (catalogue {A['rho_catalog'][0]:.1f} ± {A['rho_catalog'][1]:.1f})</td></tr>
<tr><th>T<sub>eq</sub></th><td>≈ 640 K (A = 0)</td></tr></table>
<ul>
<li>29 transits, consistent depths; odd/even 1.8σ; no secondary; flat-bottomed (V shape disfavoured, Δχ² = 7.6).</li>
<li><b>Pre-registered test.</b> QLP sectors 99–100 (2026) were not on the AWS mirror the survey used and were never
downloaded. Predicted times, the fixed analysis and pass/fail rules were written and hashed (SHA-256
<code>{prereg_hash}</code>) before download. Result: {pr['451641911']['n_covered']} of {pr['451641911']['n_predicted']}
predicted transits covered, depth {pr['451641911']['depth_ppm']:.0f} ± {pr['451641911']['err_ppm']:.0f} ppm (S/N
{pr['451641911']['snr']:.1f}; expected ≈ 700), random-phase p = 0.0005 (2000 trials) → PASS. The same rules gave FAIL for
another candidate (TIC 184111668). Note: p is a random-phase statistic, not a false-positive probability; the data were
public but unused.</li>
<li>Pixel-level source test: the target is the best-matching source combined over sectors and in sector 100; every
Gaia neighbour able to produce the dip (G 15.9–20.4 at 11–25″) is disfavoured by Δχ² = 38–131. A QLP depth that grows
with aperture size in sector 100 (145 → 755 ppm) is therefore attributed to the 1×1-pixel aperture.</li>
<li>Gaia: RUWE 0.98, RV constant over 21 epochs (excludes companions ≳ 12 M<sub>J</sub> at this period); on the main
sequence (+0.03 mag); no Gaia eclipsing binaries within 2′. Rotation ≈ 9.4 d (not the transit period).</li>
<li>LEO-Vetter: passes all 17 checks for four detrending choices. TRICERATOPS (no contrast curve): FPP = 0.077 ±
0.001, NFPP = 0.020; P(planet on target) = 0.77, with 0.12/0.06/0.03 for planet scenarios on unresolved companions.</li>
<li>Independent re-analyses: a fresh agent with its own code (707 ± 77 ppm; blind BLS top peak, SDE 21.6) and Codex
(672 ± 107 ppm in earlier data, 683 ± 127 ppm in 2026).</li>
</ul>
{img(os.path.join(FU, 'TIC451641911_preregistered_2026_test.png'), 'Pre-registered test on never-used 2026 data (left) and, with the same rules, the failed prediction for TIC 184111668 (right).')}
{img(os.path.join(FU, 'TIC451641911_vetting_sheet.png'), 'TIC 451641911 vetting sheet (search data, 2019–2025).')}
{img(os.path.join(FU, 'TIC451641911_transit_fit.png'), 'TIC 451641911 limb-darkened transit fit and stellar-density posterior.')}

<h2>5. TIC 26432942</h2>
<p>2MASS J03463676+3110459 · Gaia DR3 216387191178769152 · RA 03:46:36.8, Dec +31:10:46 · d = 34.34 ± 0.08 pc ·
T = 10.95, V = 13.09, K<sub>s</sub> = 8.64 · M dwarf, T<sub>eff</sub> 3514 ± 157 K, R<sub>*</sub> 0.450 ± 0.013
R<sub>☉</sub>, M<sub>*</sub> 0.446 ± 0.020 M<sub>☉</sub> · sectors 18, 42, 43, 44, 58, 71, 86 (2-min data only in S18).</p>
<table><tr><th>Period</th><td>{pm(B, 'P', 5)} d</td></tr>
<tr><th>T<sub>0</sub></th><td>{B['t0_btjd']['median'] + 2457000:.5f} ± {0.5 * (B['t0_btjd']['plus'] + B['t0_btjd']['minus']):.5f} BJD<sub>TDB</sub></td></tr>
<tr><th>R<sub>p</sub>/R<sub>*</sub></th><td>{pm(B, 'k', 4)}</td></tr><tr><th>R<sub>p</sub></th><td>{pm(B, 'rp_earth', 2)} R<sub>⊕</sub> (undiluted)</td></tr>
<tr><th>T<sub>14</sub></th><td>{pm(B, 'T14_h', 2)} h</td></tr><tr><th>b</th><td>{pm(B, 'b', 2)}</td></tr>
<tr><th>ρ<sub>*</sub> from transit</th><td>{pm(B, 'rho_transit', 1)} g cm<sup>−3</sup> (catalogue {B['rho_catalog'][0]:.1f} ± {B['rho_catalog'][1]:.1f})</td></tr>
<tr><th>T<sub>eq</sub></th><td>≈ 400 K (A = 0)</td></tr></table>
<ul>
<li>14 transits, consistent depths (χ²/dof = 0.61); odd/even 0.1σ; no secondary; flat-bottomed (Δχ² = 11 vs V).</li>
<li>Blind hold-out: the remaining years recover the period blindly in 4 of 5 splits; the hidden year shows the dip in
3 of 4 (p = 0.015, 0.0005, 0.035; 2023 not detected with 9 in-transit points). Consistency check only: the star was
selected using all years. No unused TESS data exist for a true blind test.</li>
<li>Present in TESS-SPOC, QLP and the S18 2-min SPOC light curve (same pixels, different reductions) and in raw SAP flux;
aperture-independent depth; no centroid shift; pixel-level test favours the target over the nearest neighbour
(G 19.0, 20″) by Δχ² = 54.</li>
<li>Gaia RUWE 1.65 (possible unresolved companion) but RV constant over 20 epochs and on the main sequence (+0.00 mag),
so no bright twin; Robo-AO (Lamman et al. 2020) excludes Δm ≲ 2.6 at 0.25″ and ≲ 5 beyond 1″.</li>
<li>LEO-Vetter: passes all 17 checks for four detrending choices. TRICERATOPS with the Robo-AO curve: FPP = 0.0127 ±
0.0003, NFPP = 0.0067, P(planet on target) = 0.965.</li>
<li>Independent agent re-analysis (own code): blind top peak 10.38754 d; survives 14 detrending variants and
leave-one-sector/transit-out; verdict "probably real, not secure".</li>
</ul>
{img(os.path.join(FU, 'TIC26432942_vetting_sheet.png'), 'TIC 26432942 vetting sheet.')}
{img(os.path.join(FU, 'TIC26432942_transit_fit.png'), 'TIC 26432942 limb-darkened transit fit and stellar-density posterior.')}

<h2>6. Remaining false-positive scenarios</h2>
<p>For both, the remaining space is a blend within ~1–2″ of the target (an undetected background eclipsing binary or a
bound companion), which TESS pixels cannot resolve. For TIC 451641911 this dominates its higher FPP because no
high-resolution imaging exists. Neither meets the TRICERATOPS validation criteria (FPP &lt; 0.015 and NFPP &lt; 0.001);
the NFPP terms come from neighbours that the pixel-level test disfavours but TRICERATOPS does not consider pixel data.</p>

<h2>7. Requested follow-up and ephemerides</h2>
<p>(1) seeing-limited ground-based photometry of a transit, ideally in two bands; (2) speckle/AO imaging; (3)
reconnaissance spectroscopy. Upcoming transits observable at night (target altitude &gt; 30°, Sun &lt; −12°, transit
± 3σ ± 1 h); geocentric UTC:</p>
<h3>TIC 451641911</h3><table><tr><th>Mid-transit</th><th>1σ</th><th>Ingress–egress</th><th>Site</th></tr>{transits(451641911)}</table>
<h3>TIC 26432942</h3><table><tr><th>Mid-transit</th><th>1σ</th><th>Ingress–egress</th><th>Site</th></tr>{transits(26432942)}</table>

<h2>8. How the AI tools were used, and what went wrong</h2>
<p>Claude Code wrote and ran the pipeline (data access, search, vetting, fits, plots); I set the goals and constraints.
Independent checks came from fresh agent sessions that rebuilt key results from the raw files with their own code, and
from OpenAI Codex working separately. These caught real errors, all corrected here:</p>
<ul>
<li>The first held-out-year test leaked the full-data ephemeris into its training search and passed pure noise; it was
withdrawn and replaced by a blind version.</li>
<li>The first false-alarm test inverted already-cleaned light curves (too optimistic); it was rebuilt to invert raw data.</li>
<li>"Independent photometry" was overstated: TESS-SPOC, QLP and 2-min data share the same pixels.</li>
<li>Predicted UTC times lacked the barycentric light-travel correction (~5–8 min).</li>
<li>QLP sectors 99–104 carry a known timestamp error; in the files used it is ≲ 1–2 min.</li>
<li>Held-out p-values are consistency checks, not independent confirmation, because the stars were selected using all
years; and random-phase p-values are not false-positive probabilities.</li>
</ul>

<h2>9. Data and code</h2>
<p>All input data are public (MAST / STScI AWS mirror, ExoFOP, NASA Exoplanet Archive, ESA Gaia archive). Software:
numpy, scipy, astropy, astroquery, matplotlib, pandas; LEO-Vetter 1.2.0 and TRICERATOPS 1.1.0 for the final checks.
Pipeline code, per-signal results, the pre-registration file and its hash are available on request.</p>
<p style="font-size:.85rem;color:#555">References: Giacalone et al. 2021, AJ 161, 24 (TRICERATOPS); Kunimoto et al. 2025
(LEO-Vetter); Hippke et al. 2019, AJ 158, 143 (biweight detrending); Lamman et al. 2020, AJ 159, 139 (Robo-AO);
Gaia Collaboration 2023 (DR3); Stassun et al. 2019 (TIC).</p>
</body></html>"""
path = os.path.join(OUT, "writeup.html")
open(path, "w", encoding="utf-8").write(html)
print("wrote", path, f"({os.path.getsize(path) / 1e6:.1f} MB); sha256 {hashlib.sha256(html.encode()).hexdigest()[:16]}…")
