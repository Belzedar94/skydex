"""Find, download and read TESS light curves from NASA's MAST archive.

Three products are used. Where they overlap in time the better one wins:
  SPOC       2-min target light curves (PDCSAP flux)        -- best
  TESS-SPOC  full-frame-image light curves (PDCSAP flux)
  QLP        MIT Quick-Look full-frame-image light curves (detrended flux)
Only cadences with QUALITY == 0 are kept (this also drops scattered-light
stretches, which are the main source of fake dips).
"""
import os
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
from astropy.io import fits

from .config import CACHE

MAST_DOWNLOAD = "https://mast.stsci.edu/api/v0.1/Download/file?uri="
AWS = "https://stpubdata.s3.amazonaws.com"   # STScI's official public mirror of the archive
PRIORITY = {"SPOC": 0, "TESS-SPOC": 1, "QLP": 2}
MJD_TO_BTJD = 2400000.5 - 2457000.0


def _tic_dirs(tic):
    t16 = f"{int(tic):016d}"
    return t16, f"{t16[:4]}/{t16[4:8]}/{t16[8:12]}/{t16[12:]}"


def spoc_key(tic, sector, stamp, config):
    t16, dirs = _tic_dirs(tic)
    return f"tess/public/tid/s{sector:04d}/{dirs}/tess{stamp}-s{sector:04d}-{t16}-{config}-s_lc.fits"


def qlp_key(tic, sector):
    t16, dirs = _tic_dirs(tic)
    return f"mast/hlsp/qlp/s{sector:04d}/{dirs}/hlsp_qlp_tess_ffi_s{sector:04d}-{t16}_tess_v01_llc.fits"


def tessspoc_key(tic, sector):
    t16, dirs = _tic_dirs(tic)
    return f"mast/hlsp/tess-spoc/s{sector:04d}/target/{dirs}/hlsp_tess-spoc_tess_phot_{t16}-s{sector:04d}_tess_v1_lc.fits"


def aws_key_from_mast(uri):
    """Translate a MAST data URI into the matching key in STScI's AWS bucket."""
    if uri.startswith("mast:HLSP/"):
        return "mast/hlsp/" + uri[len("mast:HLSP/"):]
    if uri.startswith("mast:TESS/product/"):
        fname = uri.rsplit("/", 1)[1]                     # tess<stamp>-s<sec>-<tic16>-<cfg>-s_lc.fits
        sector, t16 = int(fname.split("-")[1][1:]), fname.split("-")[2]
        return f"tess/public/tid/s{sector:04d}/{t16[:4]}/{t16[4:8]}/{t16[8:12]}/{t16[12:]}/{fname}"
    return uri


def best_per_sector(av_star):
    """One product per sector: SPOC 2-min > TESS-SPOC FFI > QLP FFI."""
    av_star = av_star.assign(_p=av_star.prov.map(PRIORITY)).sort_values(["sector", "_p"])
    return av_star.drop_duplicates("sector").drop(columns="_p").reset_index(drop=True)


def _is_lc_file(prov, url):
    if prov == "SPOC":
        return url.endswith("-s_lc.fits")          # 2-min; excludes 20-s "fast" files
    if prov == "TESS-SPOC":
        return url.endswith("_lc.fits")
    return url.endswith("_llc.fits")              # QLP


def query_lightcurves(tic_ids, chunk=250):
    """One row per available light-curve file for the given TIC IDs."""
    from astroquery.mast import Observations
    Observations._portal_api_connection.TIMEOUT = 60   # default 600 s; a hung request should fail fast and retry
    ids = [str(int(t)) for t in tic_ids]
    frames = []
    for i in range(0, len(ids), chunk):
        part = ids[i:i + chunk]
        for attempt in range(5):
            try:
                obs = Observations.query_criteria(target_name=part, dataproduct_type="timeseries",
                                                  provenance_name=list(PRIORITY))
                break
            except Exception:
                if attempt == 4:
                    raise
                time.sleep(10 * (attempt + 1))
        if len(obs):
            frames.append(obs.to_pandas()[["target_name", "provenance_name", "sequence_number",
                                           "t_exptime", "t_min", "t_max", "dataURL"]])
    cols = ["tic", "prov", "sector", "exptime", "tmin", "tmax", "uri"]
    if not frames:
        return pd.DataFrame(columns=cols)
    df = pd.concat(frames, ignore_index=True)
    df["dataURL"] = df["dataURL"].astype(str)
    df = df[[_is_lc_file(p, u) for p, u in zip(df.provenance_name, df.dataURL)]]
    out = pd.DataFrame({
        "tic": df.target_name.astype(np.int64).values,
        "prov": df.provenance_name.values,
        "sector": df.sequence_number.astype(int).values,
        "exptime": df.t_exptime.astype(float).values,
        "tmin": df.t_min.astype(float).values + MJD_TO_BTJD,
        "tmax": df.t_max.astype(float).values + MJD_TO_BTJD,
        "uri": df.dataURL.values,
    })
    return out.drop_duplicates("uri").reset_index(drop=True)


def choose_products(prods):
    """For one star: keep the best product for each stretch of time.

    A lower-priority file is kept only if less than 90% of its time span is
    already covered by better files (QLP now ships files spanning two sectors,
    so partial overlaps happen); overlapping cadences are trimmed at load time.
    """
    prods = prods.assign(_p=prods.prov.map(PRIORITY)).sort_values(["_p", "sector"])
    kept, spans = [], []
    for _, r in prods.iterrows():
        span = r.tmax - r.tmin
        cov = sum(max(0.0, min(r.tmax, b) - max(r.tmin, a)) for a, b in spans)
        if span <= 0 or cov / span < 0.9:
            kept.append(r)
            spans.append((r.tmin, r.tmax))
    return pd.DataFrame(kept).drop(columns="_p").reset_index(drop=True)


def local_path(uri):
    return os.path.join(CACHE, uri.replace("mast:", ""))


def _download(url, path):
    tmp = f"{path}.{os.getpid()}.part"
    try:
        with urllib.request.urlopen(url, timeout=120) as r, open(tmp, "wb") as fh:
            fh.write(r.read())
        with fits.open(tmp, memmap=False) as h:
            h[1].data  # noqa: B018 -- force a read; raises if truncated/not FITS
        os.replace(tmp, path)
        return True
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)


def fetch(uri, retries=3):
    """Download one archive file into the cache (validated as FITS) and return its
    path, or None if it does not exist. `uri` is either a MAST URI ("mast:...")
    or a key in STScI's AWS bucket (e.g. "tess/public/tid/...")."""
    path = local_path(uri)
    if os.path.exists(path) and os.path.getsize(path) > 0:
        return path
    os.makedirs(os.path.dirname(path), exist_ok=True)
    url = MAST_DOWNLOAD + uri if uri.startswith("mast:") else f"{AWS}/{uri}"
    for attempt in range(retries):
        try:
            _download(url, path)
            return path
        except urllib.error.HTTPError as e:
            if e.code in (403, 404):     # not in the archive (e.g. star fell off the detector)
                return None
        except Exception:
            pass
        time.sleep(3 * (attempt + 1))
    return None


def fetch_many(uris, workers=12):
    with ThreadPoolExecutor(workers) as ex:
        return list(ex.map(fetch, uris))


def load_product(path):
    """Read one light-curve file -> dict of quality-filtered, median-normalised arrays."""
    name = os.path.basename(path)
    with fits.open(path, memmap=False) as h:
        h0, d = h[0].header, h[1].data
        names = d.columns.names
        if name.startswith("hlsp_qlp"):
            prov = "QLP"
            fcol = "DET_FLUX" if "DET_FLUX" in names else "KSPSAP_FLUX"
        else:
            prov = "TESS-SPOC" if name.startswith("hlsp_tess-spoc") else "SPOC"
            fcol = "PDCSAP_FLUX"
        t = np.asarray(d["TIME"], float)
        f = np.asarray(d[fcol], float)
        q = np.asarray(d["QUALITY"]).astype(np.int64)
        ok = np.isfinite(t) & np.isfinite(f) & (q == 0)
        out = {"prov": prov, "sector": int(h0.get("SECTOR", -1)),
               "camera": int(h0.get("CAMERA", -1)), "ccd": int(h0.get("CCD", -1)),
               "crowdsap": float(h[1].header.get("CROWDSAP", np.nan)), "file": name}
        for c in ("MOM_CENTR1", "MOM_CENTR2", "SAP_BKG"):
            if c in names:
                out[c.lower()] = np.asarray(d[c], float)[ok]
    t, f = t[ok], f[ok]
    med = np.nanmedian(f) if f.size else np.nan
    if not (f.size > 50 and med > 0):
        return None
    order = np.argsort(t)
    out.update(t=t[order], f=f[order] / med,
               cadence_min=float(np.median(np.diff(t[order]))) * 1440.0)
    for c in ("mom_centr1", "mom_centr2", "sap_bkg"):
        if c in out:
            out[c] = out[c][order]
    return out
