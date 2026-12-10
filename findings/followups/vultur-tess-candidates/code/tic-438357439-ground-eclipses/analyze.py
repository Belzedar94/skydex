"""Compare archival measurements at times fixed entirely by five TESS sectors."""

from pathlib import Path
import numpy as np
import pandas as pd
from astropy.coordinates import EarthLocation, SkyCoord
from astropy.time import Time
from astropy.utils import iers

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "raw"
OUT = ROOT / "results"
OUT.mkdir(exist_ok=True)
POS = SkyCoord(195.164410, -61.758110, unit="deg")
# Cycle numbers from the TESS-only recurrence check, fixed before opening the archives.
CYCLES = np.array([0, 25, 26, 60, 62])
STARS = ("neighbor", "target", "binary")


def clock():
    t = (
        pd.read_csv(ROOT / "tess-maxima.csv")
        .query('kind=="sector max"')
        .sort_values("sector")
        .btjd.to_numpy()
    )
    period, btjd = np.polyfit(CYCLES, t, 1)
    return period, btjd + 2457000, t


def phase(bjd):
    period, epoch, _ = clock()
    age = np.asarray(bjd) - epoch
    cycle = np.rint(age / period).astype(int)
    return cycle, (age - cycle * period) * 24


def bary(mjd, site):
    t = Time(mjd, format="mjd", scale="utc", location=site)
    with iers.conf.set_temp("auto_download", False):
        return (t.tdb + t.light_travel_time(POS)).jd


def local_baseline(d, span):
    # Avoid the full eclipse night and group nights equally despite repeated exposures.
    d = d.copy()
    baseline = pd.Series(np.nan, index=d.index, dtype=float)
    for _, group in d.groupby(["field", "camera", "band", "reference_id"]):
        clean = group[group.hours.abs() > 6]
        nightly = clean.groupby("night").flux_mjy.median()
        for night, rows in group.groupby("night"):
            diff = abs(nightly.index - night)
            nearby = nightly[(diff <= span) & (diff > 0)]
            if len(nearby) >= 5:
                baseline.loc[rows.index] = nearby.median()
    d["baseline"] = baseline
    d = d[np.isfinite(d.baseline) & (d.baseline > 0)].copy()
    d["depth"] = 100 * (1 - d.flux_mjy / d.baseline)
    return d


def optical(product, name):
    d = pd.read_csv(RAW / f"asas-{name}-{product}.csv", comment="#")
    if product == "sub_ref":
        d = d[(d.native_quality == 0) & (d.good_image == 1)].copy()
    else:
        d = (
            d[d.quality == 0]
            .copy()
            .rename(columns=dict(flux="flux_mjy", flux_err="flux_err_mjy"))
        )
        d["image"] = d.camera + d.image_num.map(lambda x: f"{x:06d}")
        d["reference_id"] = "reduced"
    d = d[
        np.isfinite(d.flux_mjy) & np.isfinite(d.flux_err_mjy) & (d.flux_err_mjy > 0)
    ].copy()
    if d.image.duplicated().any():
        raise ValueError("Duplicate image in source curve")
    d["cycle"], d["hours"] = phase(d.bjd)
    d["night"] = np.floor(d.bjd).astype(int)
    return d


def paired(series):
    source = series["neighbor"]
    p = source[["image", "bjd", "hours", "cycle", "depth", "band"]].rename(
        columns={"depth": "neighbor"}
    )
    for name in ["target", "binary"]:
        p = p.merge(
            series[name][["image", "depth"]].rename(columns={"depth": name}),
            on="image",
            validate="one_to_one",
        )
    p["contrast"] = p.neighbor - p.target
    return p


def analyze_optical():
    summaries = []
    for product in ["sub_ref", "red"]:
        original = {n: optical(product, n) for n in STARS}
        for span in [45, 25, 80]:
            tab = paired({n: local_baseline(d, span) for n, d in original.items()})
            core = tab[tab.hours.abs() <= 2]
            visits = (
                core.groupby("cycle")
                .agg(
                    n=("image", "count"),
                    hours=("hours", "median"),
                    bjd=("bjd", "median"),
                    neighbor=("neighbor", "median"),
                    target=("target", "median"),
                    binary=("binary", "median"),
                    contrast=("contrast", "median"),
                    band=("band", "first"),
                )
                .reset_index()
            )
            summaries.append(
                dict(
                    product=product,
                    baseline_days=span,
                    matched=len(core),
                    cycles=len(visits),
                    neighbor=visits.neighbor.median(),
                    target=visits.target.median(),
                    binary=visits.binary.median(),
                    contrast=visits.contrast.median(),
                    positive_contrasts=(visits.contrast > 0).sum(),
                )
            )
            if span == 45:
                tab.to_csv(OUT / f"matched-{product}.csv", index=False)
                visits.to_csv(OUT / f"events-{product}.csv", index=False)
                if product == "sub_ref":
                    # Move the same 4h window around the orbit in non-overlapping steps.
                    period, epoch, _ = clock()
                    off = []
                    for shift in np.arange(4, period * 24 - 3.999, 4):
                        k = np.rint((tab.bjd - epoch - shift / 24) / period)
                        h = (tab.bjd - epoch - k * period) * 24 - shift
                        take = tab[abs(h) <= 2]
                        cycle_contrasts = take.contrast.groupby(k[abs(h) <= 2]).median()
                        off.append(
                            dict(
                                offset_h=shift,
                                cycles=len(cycle_contrasts),
                                contrast=cycle_contrasts.median(),
                            )
                        )
                    pd.DataFrame(off).to_csv(OUT / "off-phase.csv", index=False)
    pd.DataFrame(summaries).to_csv(OUT / "optical-summary.csv", index=False)


def infrared():
    site = EarthLocation.from_geodetic(-70.397, -24.615, 2635)
    d = pd.read_csv(RAW / "vista-neighbor.csv")
    c = pd.read_csv(RAW / "vista-comparison.csv")

    def clean(x):
        return x[
            (x["filter"] == "Ks")
            & (x.phot_flag == 0)
            & (x.ambiguous_match == 0)
            & (x.emag > 0)
            & np.isfinite(x.mag)
        ].copy()

    d = clean(d)
    c = clean(c)
    d["bjd"] = bary(d.mjdobs, site)
    d["cycle"], d["hours"] = phase(d.bjd)
    unique = c[["catid", "mjdobs"]].drop_duplicates("catid")
    _, ch = phase(bary(unique.mjdobs, site))
    c["hours"] = c.catid.map(pd.Series(ch, index=unique.catid))

    def residuals(x):
        base = x[x.hours.abs() > 6].groupby(["sourceid", "ext"]).mag.median()
        counts = x[x.hours.abs() > 6].groupby(["sourceid", "ext"]).size()
        j = pd.MultiIndex.from_frame(x[["sourceid", "ext"]])
        x["delta_mag"] = x.mag - base.reindex(j).to_numpy()
        x["n_reference"] = counts.reindex(j).to_numpy()
        return x[x.n_reference >= 5].copy()

    c = residuals(c)
    d = residuals(d)
    group = c.groupby("catid").delta_mag
    d["comparison_n"] = d.catid.map(group.count())
    d["comparison_median"] = d.catid.map(group.median())
    d = d[d.comparison_n >= 3].copy()
    d["diff_mag"] = d.delta_mag - d.comparison_median
    d["loss_pct"] = 100 * (1 - 10 ** (-0.4 * d.diff_mag))
    d.to_csv(OUT / "vista-differential.csv", index=False)
    c[c.catid.isin(d.loc[d.hours.abs() <= 2, "catid"])].to_csv(
        OUT / "vista-event-controls.csv", index=False
    )
    # Sensitivity of the historic prediction to each TESS sector.
    _, _, t = clock()
    b = d.loc[d.hours.abs() <= 2, "bjd"].to_numpy()
    rows = []
    for i, sector in enumerate([38, 64, 65, 99, 101]):
        keep = np.arange(len(CYCLES)) != i
        p, z = np.polyfit(CYCLES[keep], t[keep], 1)
        dt = b - (2457000 + z)
        h = 24 * (dt - np.rint(dt / p) * p)
        rows.append(dict(omit_sector=sector, h_min=h.min(), h_max=h.max(), period=p))
    pd.DataFrame(rows).to_csv(OUT / "vista-timing-sensitivity.csv", index=False)


def skymapper():
    d = pd.read_csv(RAW / "sky.csv")
    t = bary(
        d.date + d.exp_time / 172800, EarthLocation.from_geodetic(149.06, -31.274, 1165)
    )
    d["cycle"], d["hours"] = phase(t)
    d.to_csv(OUT / "skymapper-coverage.csv", index=False)


if __name__ == "__main__":
    analyze_optical()
    infrared()
    skymapper()
