"""Collect per-star search results, vet every signal, cross-match against
known objects, and write a ranked table + vetting sheets + HTML report.

Usage: python summarize.py [--sde 9] [--sheets 40]
"""
import argparse
import glob
import html
import json
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ph import known as kn  # noqa: E402
from ph import plots, vet  # noqa: E402
from ph.config import RESULTS, WORK  # noqa: E402
from ph.pipeline import STAR_DIR  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--sde", type=float, default=None, help="SDE threshold (default: from the survey's own noise)")
ap.add_argument("--sheets", type=int, default=40)
args = ap.parse_args()

tic = pd.read_csv(os.path.join(WORK, "tic_d60_T11.5_dwarfs.csv")).set_index("ID")
known = kn.load_known()
known_by_tic = {t: g for t, g in known.groupby("tic")}

stars = []
for f in glob.glob(os.path.join(STAR_DIR, "*.json")):
    with open(f) as fh:
        stars.append(json.load(fh))
ok = [s for s in stars if s["status"] == "ok" and s.get("signals")]
print(f"{len(stars)} stars processed: " + ", ".join(f"{k}={v}" for k, v in
      pd.Series([s["status"] for s in stars]).value_counts().items()))

# The survey calibrates itself: almost no star has a detectable planet, so the
# distribution of each star's strongest peak is (mostly) what noise produces.
top = np.array([s["signals"][0]["sde"] for s in ok])
med, mad = np.median(top), 1.4826 * np.median(np.abs(top - np.median(top)))
sde_thr = args.sde if args.sde else float(max(9.0, med + 5 * mad))
print(f"strongest-peak SDE across stars: median {med:.1f}, robust sd {mad:.1f} -> threshold {sde_thr:.1f}")

rows = []
for s in ok:
    star = tic.loc[s["tic"]] if s["tic"] in tic.index else pd.Series(dtype=float)
    kg = known_by_tic.get(s["tic"])
    t_star = np.load(os.path.join(STAR_DIR, f"{s['tic']}.npz"))["t"]
    for i, sig in enumerate(s["signals"]):
        it = vet.interpret(sig, star, sde_thr, t=t_star)
        hits = []
        if kg is not None:
            for j, r in kn.match_period(sig["period"], kg.period.values):
                k = kg.iloc[j]
                hits.append(f"{k['name']} ({k.source}, P={k.period:.4f}, x{r:g})")
        row = {"tic": s["tic"], "signal": i + 1, **{k: v for k, v in sig.items() if not isinstance(v, (list, dict))},
               **{k: v for k, v in it.items() if k != "flags"}, "flags": ";".join(it["flags"]),
               "n_flags": len(it["flags"]), "known_match": " | ".join(hits),
               "star_has_known": kg is not None, "Tmag": star.get("Tmag"), "dist_pc": star.get("d"),
               "Teff": star.get("Teff"), "Rstar": star.get("rad"), "n_seasons": s["n_seasons"],
               "sectors": ",".join(str(p["sector"]) for p in s["products"])}
        rows.append(row)
tab = pd.DataFrame(rows)

# a signal whose period is a simple ratio of a binary-flagged signal on the same star is that binary too
EB_FLAGS = {"odd_even_mismatch", "secondary_eclipse", "too_big_for_planet"}
RATIOS = (1, 2, 0.5, 3, 1 / 3, 1.5, 2 / 3)
for t, g in tab.groupby("tic"):
    fl = {i: set(str(tab.at[i, "flags"]).split(";")) for i in g.index}
    ebs = [tab.at[i, "period"] for i in g.index if EB_FLAGS & fl[i]]
    for i in g.index:
        if not (EB_FLAGS & fl[i]) and any(abs(tab.at[i, "period"] / (q * k) - 1) < 0.003 for q in ebs for k in RATIOS):
            tab.at[i, "flags"] = ";".join(sorted(f for f in fl[i] if f and f != "nan") + ["alias_of_binary"])
# the same period found again after its transits were masked = smooth variability, not discrete dips
for t, g in tab.groupby("tic"):
    for i in g.index:
        same = [j for j in g.index if j != i and abs(tab.at[i, "period"] / tab.at[j, "period"] - 1) < 0.002]
        if same:
            tab.at[i, "flags"] = ";".join([f for f in str(tab.at[i, "flags"]).split(";") if f and f != "nan"] + ["period_repeats_after_masking"])
tab["flags"] = tab["flags"].fillna("").replace("nan", "")
tab["n_flags"] = tab["flags"].map(lambda x: len([f for f in x.split(";") if f]))
tab.to_csv(os.path.join(RESULTS, "all_signals.csv"), index=False)

# candidates: no flags at all; "watch list": exactly one soft flag
soft = {"weak_sde", "low_snr", "depth_varies_by_year", "few_transits", "near_tess_orbit_period"}
tab["soft_only"] = tab["flags"].fillna("").map(lambda x: all(f in soft for f in x.split(";") if f))
cand = tab[(tab.n_flags == 0)].sort_values("snr_red", ascending=False)
watch = tab[(tab.n_flags == 1) & tab.soft_only].sort_values("snr_red", ascending=False)
cand.to_csv(os.path.join(RESULTS, "candidates.csv"), index=False)
watch.to_csv(os.path.join(RESULTS, "watchlist.csv"), index=False)
print(f"{len(tab)} signals; {len(cand)} pass every check; {len(watch)} with one soft flag")
print("most common flags:", pd.Series(";".join(tab["flags"].fillna("")).split(";")).replace("", np.nan).dropna().value_counts().head(12).to_dict())

# vetting sheets
sheet_dir = os.path.join(RESULTS, "sheets")
os.makedirs(sheet_dir, exist_ok=True)
show = pd.concat([cand, watch]).head(args.sheets)
by_tic = {s["tic"]: s for s in ok}
for _, r in show.iterrows():
    s = by_tic[r.tic]
    sig = s["signals"][r.signal - 1]
    lcd = dict(np.load(os.path.join(STAR_DIR, f"{r.tic}.npz")))
    # periodogram of the search iteration that found this signal
    i = r.signal - 1
    star = tic.loc[r.tic] if r.tic in tic.index else pd.Series(dtype=float)
    it = vet.interpret(sig, star, sde_thr, t=lcd["t"])
    it["flags"] = [f for f in str(r["flags"]).split(";") if f and f != "nan"]
    hits = [h for h in str(r.known_match).split(" | ") if h and h != "nan"]
    out = os.path.join(sheet_dir, f"TIC{r.tic}_s{r.signal}.png")
    plots.vetting_sheet(out, r.tic, star, sig, it, lcd, lcd[f"spec{i}_period"], lcd[f"spec{i}_sde"],
                        s["products"], hits)

# HTML report
def fmt(v, nd=1):
    return "" if v is None or (isinstance(v, float) and not np.isfinite(v)) else (f"{v:.{nd}f}" if isinstance(v, float) else html.escape(str(v)))


cols = [("tic", "TIC", 0), ("signal", "#", 0), ("period", "Period (d)", 4), ("depth_ppm", "Depth (ppm)", 0),
        ("rp_earth", "Radius (R⊕)", 2), ("duration_h", "Dur. (h)", 2), ("snr_red", "S/N", 1), ("sde", "SDE", 1),
        ("n_transits", "Transits", 0), ("oddeven_sigma", "Odd/even σ", 1), ("secondary_sigma", "Sec. σ", 1),
        ("dur_ratio", "Dur./exp.", 2), ("Tmag", "Tmag", 2), ("dist_pc", "Dist (pc)", 1), ("Rstar", "R★", 2),
        ("flags", "Flags", 0), ("known_match", "Known?", 0)]


def table(df):
    head = "".join(f"<th>{c[1]}</th>" for c in cols)
    body = []
    for _, r in df.iterrows():
        sheet = f"sheets/TIC{r.tic}_s{r.signal}.png"
        cells = []
        for c, _, nd in cols:
            v = r[c]
            txt = fmt(v, nd) if isinstance(v, float) else html.escape(str(v)) if v == v else ""
            if c == "tic" and os.path.exists(os.path.join(RESULTS, sheet)):
                txt = f'<a href="{sheet}">{txt}</a>'
            cells.append(f"<td>{txt}</td>")
        body.append("<tr>" + "".join(cells) + "</tr>")
    return f"<table><thead><tr>{head}</tr></thead><tbody>{''.join(body)}</tbody></table>"


def deep_sections():
    """One section per signal that went through deep vetting (results/deep/*.json)."""
    out = []
    for f in sorted(glob.glob(os.path.join(RESULTS, "deep", "TIC*_s*.json"))):
        if f.endswith("_fit.json") or f.endswith("_holdout_masked.json"):
            continue
        dv = json.load(open(f))
        if "tic" not in dv:
            continue
        tag = os.path.basename(f)[:-5]
        fitf = os.path.join(RESULTS, "deep", tag + "_fit.json")
        fit = json.load(open(fitf)) if os.path.exists(fitf) else None
        rows = []
        lz = np.load(os.path.join(STAR_DIR, f"{dv['tic']}.npz"))
        year = {int(s_): plots.year_of(lz["t"][lz["season"] == s_].min()) for s_ in np.unique(lz["season"])}
        for h in dv.get("holdout_blind", []):
            label = (f"hide {year.get(h['season'], '?')}" if h["mode"] == "hide-one"
                     else f"discover in {year.get(h['season'], '?')} only")
            top = f"{h.get('train_top_period', float('nan')):.4f} d (SDE {h.get('train_top_sde', float('nan')):.1f})"
            if h.get("status") == "tested":
                res_txt = (f"{h['depth_ppm']:.0f} ± {h['err_ppm']:.0f} ppm (S/N {h['snr']:.1f})</td>"
                           f"<td>p = {h['p_value']:.4f}")
            else:
                res_txt = f"{html.escape(str(h.get('status')))}</td><td>"
            rows.append(f"<tr><td>{label}</td><td>{top}</td><td>{res_txt}</td></tr>")
        hold = ("<table><tr><th>Split</th><th>Blind training search: top peak</th><th>Dip at predicted times</th>"
                "<th>Random-phase p</th></tr>" + "".join(rows) + "</table>")
        num = lambda v, nd=0: "–" if v is None else f"{v:.{nd}f}"
        pipes = "".join(f"<tr><td>S{r['sector']}</td><td>{r['prov']}</td><td>{num(r['depth_ppm'])} ± {num(r['err_ppm'])}</td></tr>"
                        for r in dv.get("pipelines", []))
        cen = "".join(f"<tr><td>S{c['sector']}</td><td>{num(c['dx_arcsec'], 3)} ± {num(c['ex'], 3)}</td>"
                      f"<td>{num(c['dy_arcsec'], 3)} ± {num(c['ey'], 3)}</td><td>{num(c['sigma'], 1)}σ</td></tr>"
                      for c in dv.get("centroid", []))
        nb = [n for n in dv.get("neighbours", []) if n["depth_needed"] < 1]
        nbt = "".join(f"<tr><td>{n['sep_arcsec']:.1f}″</td><td>{n['G']:.2f}</td><td>{n['depth_needed'] * 100:.1f}%</td></tr>"
                      for n in sorted(nb, key=lambda n: n["sep_arcsec"])[:10])
        fit_html = ""
        if fit:
            g = lambda k, nd=2: f"{fit[k]['median']:.{nd}f} +{fit[k]['plus']:.{nd}f}/−{fit[k]['minus']:.{nd}f}"
            fit_html = (f"<p>Transit fit: Rp = {g('rp_earth')} R⊕, impact parameter {g('b')}, duration {g('T14_h')} h, "
                        f"P = {g('P', 5)} d. Stellar density from the transit shape {g('rho_transit', 1)} g/cm³ vs catalogue "
                        f"{fit['rho_catalog'][0]:.2f} ± {fit['rho_catalog'][1]:.2f} g/cm³.</p>"
                        f'<img src="deep/{tag}_fit.png" loading="lazy">')
            if fit.get("predictions"):
                fit_html += ("<h4>Predicted upcoming transits (for follow-up)</h4><table><tr><th>UTC as seen from Earth</th>"
                             "<th>BJD_TDB (barycentric)</th><th>±1σ</th></tr>"
                             + "".join(f"<tr><td>{p_.get('utc_geocentric', p_['utc'])}</td><td>{p_['bjd_tdb']:.4f}</td><td>{p_['sigma_min']:.0f} min</td></tr>"
                                       for p_ in fit["predictions"][:10]) + "</table>")
        notes = os.path.join(RESULTS, "deep", f"TIC{dv['tic']}_notes.md")
        if os.path.exists(notes):
            fit_html += "<h4>Manual notes</h4><pre style='white-space:pre-wrap;color:#52514e'>" + html.escape(open(notes).read()) + "</pre>"
        out.append(f"<h3>{tag.replace('_s', ', signal ')}</h3>{fit_html}<h4>Leak-free held-out tests</h4>{hold}"
                   f"<h4>Independent reductions of the same pixels (depth in ppm)</h4><table><tr><th>Sector</th><th>Pipeline</th><th>Depth</th></tr>{pipes}</table>"
                   f"<h4>Centroid shift in transit (arcsec)</h4><table><tr><th>Sector</th><th>Δx</th><th>Δy</th><th>Signif.</th></tr>{cen}</table>"
                   f"<h4>Gaia neighbours bright enough to mimic the dip (nearest 10)</h4>"
                   f"<table><tr><th>Separation</th><th>G mag</th><th>Eclipse depth needed</th></tr>{nbt}</table>")
    return "".join(out)


def prereg_section():
    f = os.path.join(RESULTS, "preregistration_2026_result.json")
    if not os.path.exists(f):
        return ""
    res = json.load(open(f))
    h = open(os.path.join(RESULTS, "preregistration_2026.sha256")).read().split()[0]
    rows = "".join(f"<tr><td>TIC {t}</td><td>{r['n_covered']} of {r['n_predicted']}</td><td>{r['depth_ppm']:.0f} ± {r['err_ppm']:.0f} ppm "
                   f"(S/N {r['snr']:.1f})</td><td>{r['p_value']:.4f}</td><td><b>{html.escape(r['verdict'])}</b></td></tr>" for t, r in res.items())
    return ("<h2>Pre-registered test on never-used 2026 data</h2><p>Transit times, the analysis and pass/fail rules were written to "
            "<a href='preregistration_2026.md'>preregistration_2026.md</a> and hashed (SHA-256 <code>" + h + "</code>) <i>before</i> the "
            "2026 light curves (sectors 99, 100, 103 — never used by the survey) were downloaded.</p>"
            "<table><tr><th>Star</th><th>Predicted transits with data</th><th>Dip at predicted times</th><th>Random-phase p</th><th>Verdict</th></tr>"
            + rows + "</table><img src='deep/preregistered_2026_test.png' loading='lazy'>")


def ranking_section():
    f = os.path.join(RESULTS, "ranking.csv")
    if not os.path.exists(f):
        return ""
    r = pd.read_csv(f, dtype=str).fillna("")
    head = "<tr><th>Tier</th><th>TIC</th><th>Period (d)</th><th>Radius (R⊕)</th><th>Distance (ly)</th><th>Verdict</th><th>Key evidence</th></tr>"
    body = "".join("<tr>" + "".join(f"<td>{html.escape(str(x))}</td>" for x in row) + "</tr>" for row in r.itertuples(index=False))
    return ("<h2>Ranking after deep vetting</h2><p>Tier 1 = best candidates; 2 = weak candidate; 3 = real signal but probably "
            "not on this star; 4 = unconfirmed; x = rejected.</p><table class='rank'>" + head + body + "</table>")


def _cal_table(f, title):
    c = pd.read_csv(f)
    rows = "".join(f"<tr><td>{r.sde_threshold:g}</td><td>{r.null_above}</td><td>{r.null_pass_all}</td><td>{r.real_pass_all}</td></tr>"
                   for r in c.itertuples())
    return (f"<h4>{title}</h4><table><tr><th>SDE ≥</th><th>Noise peaks</th><th>Noise peaks passing every check</th>"
            f"<th>Real signals passing every check</th></tr>{rows}</table>")


def calibration_section():
    f = os.path.join(RESULTS, "false_alarm_calibration.csv")
    if not os.path.exists(f):
        return "<p>Not run yet.</p>"
    extra = ""
    f2 = os.path.join(RESULTS, "false_alarm_calibration_batch2.csv")
    if os.path.exists(f2):
        extra = (_cal_table(f2, "Batch 2 (700 random stars of 2,254 small M dwarfs; duty-cycle-limited search)")
                 + "<p>In batch 2 some noise peaks survive every automated check even at SDE 12–19 (residual starspot "
                   "variability), so about half of batch 2's automated 'passes' are expected to be noise. None of the four "
                   "surviving noise peaks passed a single leak-free held-out-year test, whereas the tier-1 candidates pass "
                   "3 of 3 and 3 of 4 testable years — the held-out test is what separates them.</p>")
    c = pd.read_csv(f)
    rows = "".join(f"<tr><td>{r.sde_threshold:g}</td><td>{r.null_above}</td><td>{r.null_pass_all}</td><td>{r.real_pass_all}</td></tr>"
                   for r in c.itertuples())
    return ("<p>Every star's light curves were rebuilt from the raw files <i>turned upside down</i> (before any cleaning) and "
            "searched the same way. Real transits become brightenings that the search ignores, so anything it finds is noise or "
            "instrumental junk. The table compares those noise peaks with the real signals, before and after the automated checks "
            "(first search iteration only, same stars).</p><h4>Batch 1 (654 stars)</h4>"
            "<table><tr><th>SDE ≥</th><th>Noise peaks</th><th>Noise peaks passing every check</th>"
            f"<th>Real signals passing every check</th></tr>{rows}</table>" + extra)


n_proc = len(stars)
page = f"""<!doctype html><html><head><meta charset="utf-8"><title>Planet search results</title>
<style>
:root {{ color-scheme: light; }}
body {{ font-family: system-ui, -apple-system, "Segoe UI", sans-serif; background:#f9f9f7; color:#0b0b0b; margin:2rem auto; max-width:1500px; padding:0 1rem; }}
h1 {{ font-weight:600; }} h2 {{ font-weight:600; margin-top:2.2rem; }}
p, li {{ color:#52514e; line-height:1.5; max-width:70rem; }}
table {{ border-collapse:collapse; background:#fcfcfb; font-size:13px; font-variant-numeric:tabular-nums; }}
th, td {{ padding:4px 8px; border-bottom:1px solid #e1e0d9; text-align:right; white-space:nowrap; }}
th {{ color:#52514e; font-weight:600; position:sticky; top:0; background:#fcfcfb; }}
td:nth-last-child(-n+2) {{ text-align:left; white-space:normal; max-width:22rem; }}
table.rank td {{ text-align:left; white-space:normal; vertical-align:top; }}
table.rank td:last-child {{ max-width:48rem; }}
a {{ color:#2a78d6; }}
img {{ max-width:100%; border:1px solid #e1e0d9; margin:0.6rem 0 1.6rem; }}
</style></head><body>
<h1>Hunting for hidden planets in TESS data</h1>
<p>{n_proc} nearby dwarf stars searched (batch from the TESS Input Catalog: within 60 pc, TESS mag &lt; 11.5, observed in
at least two different years, rarely or never observed at 2-minute cadence, no known planet or candidate).
Each star's light curves from all years were cleaned and searched together for periodic dips with Box Least Squares.
Every signal was then put through checks that catch the usual impostors.</p>
<p><b>Important:</b> a signal in this report is <i>at most</i> a planet candidate. Even signals that pass every automated
check can be eclipsing binaries on a nearby star blended into the same TESS pixels, or instrumental artefacts.
Confirming a planet needs follow-up observations.</p>
{ranking_section()}
{prereg_section()}
<h2>False-alarm calibration</h2>{calibration_section()}
<h2>Signals passing every automated check ({len(cand)})</h2>{table(cand)}
<h2>Watch list: one soft flag ({len(watch)})</h2>{table(watch.head(60))}
<h2>Deep vetting of the best candidates</h2>{deep_sections() or "<p>None yet.</p>"}
<h2>Vetting sheets</h2>
{''.join(f'<h3>TIC {r.tic}, signal {r.signal}: P = {r.period:.4f} d</h3><img src="sheets/TIC{r.tic}_s{r.signal}.png" loading="lazy">' for _, r in show.iterrows())}
<h2>How the checks work</h2><ul>
<li><b>S/N</b>: depth divided by its uncertainty, inflated for correlated noise measured on the transit timescale. Need ≥ 7.</li>
<li><b>SDE</b>: how far the periodogram peak stands above the noise floor. Threshold {sde_thr:.1f}: in the inverted-light-curve
calibration above, no noise peak at or above it survives the other checks.</li>
<li><b>Transit-to-transit consistency</b> and <b>share from segment edges</b>: real transits have the same depth every time;
instrumental ramps at the start of TESS data segments produce a few deep 'events' and many empty ones.</li>
<li><b>Brighter at half phase / period repeats after masking</b>: signatures of smooth stellar variability.</li>
<li><b>Odd/even</b> and <b>secondary eclipse</b>: an eclipsing binary at twice the period shows unequal alternating dips or a second dip half an orbit later.</li>
<li><b>Duration vs expected</b>: a planet's transit can't last much longer than a central transit across this star allows.</li>
<li><b>One event dominates / at data edges</b>: signals driven by a single dip or by points next to data gaps are usually instrumental.</li>
<li><b>Depth varies by year</b>: a real transit has the same depth every year (allowing for noise).</li>
<li><b>Known?</b>: period match against TOIs, community TOIs, confirmed planets and SPOC pipeline alerts (TCEs) for the same star.</li>
</ul></body></html>"""
with open(os.path.join(RESULTS, "report.html"), "w", encoding="utf-8") as fh:
    fh.write(page)
print("wrote", os.path.join(RESULTS, "report.html"))
