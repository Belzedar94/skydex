"""Fetch public archived photometry for the TESS eclipse source and field controls."""

from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

import pandas as pd
import requests

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "raw"
RAW.mkdir(exist_ok=True)
ASAS = "https://asassn-v3.ifa.hawaii.edu/v3"
ESO = "https://archive.eso.org/tap_cat/sync"
SKY = "https://api.skymapper.nci.org.au/public/tap/sync"
STARS = {
    "neighbor": 128613894,  # Gaia DR3 5863505093575874560
    "target": 128613890,  # Gaia DR3 5863505024856394624
    "binary": 128613892,  # Gaia DR3 5863505059216137344
}
SKY_QUERY = """SELECT p.object_id,p.image_id,p.filter,i.date,i.exp_time,p.mag_psf,p.e_mag_psf,p.flags,p.imaflags,p.fwhm,p.img_qual,p.use_in_clipped FROM dr4.photometry AS p JOIN dr4.images AS i ON p.image_id=i.image_id WHERE p.object_id IN (336770158,336770167,336758538,336758395,336770159)"""


def get(name, url, params=None):
    dest = RAW / name
    if not dest.exists():
        r = requests.get(url, params=params, timeout=(12, 120))
        r.raise_for_status()
        if r.content.lstrip().startswith(b"<"):
            raise ValueError(r.text[:900])
        dest.write_bytes(r.content)
    return dest


def tap(name, url, query):
    return pd.read_csv(
        get(name, url, dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", QUERY=query))
    )


def asas():
    # Sky Patrol source IDs from the unique Gaia DR3 matches in these releases.
    for name, star_id in STARS.items():
        for product, release in (
            ("sub_ref", "323dcb2d955c0a18"),
            ("red", "db0f41e10a70de2f"),
        ):
            p = get(
                f"asas-{name}-{product}.csv",
                f"{ASAS}/r/{release}/stars/{star_id}/lc",
                (
                    {"format": "csv"}
                    if product == "red"
                    else {"format": "csv", "product": product}
                ),
            )
            print(p.name, p.stat().st_size, flush=True)


def vista():
    sources = tap(
        "vista-field.csv",
        ESO,
        "SELECT sourceid,ra,de,duplicate,phot_ks_mean_mag,phot_ks_n_epochs FROM safcat.VVVX_VIRAC_V2_SOURCES WHERE 1=CONTAINS(POINT('ICRS',ra,de),CIRCLE('ICRS',195.164410,-61.758110,0.015))",
    )
    print("VIRAC source count", len(sources), flush=True)
    if sources.empty:
        return
    from astropy.coordinates import SkyCoord

    coords = SkyCoord(sources.ra, sources.de, unit="deg")
    for name, (ra, dec) in {
        "neighbor": (195.164410, -61.758110),
        "target": (195.176358, -61.765750),
        "binary": (195.187162, -61.755640),
        "check": (195.175085, -61.747361),
    }.items():
        sep = coords.separation(SkyCoord(ra, dec, unit="deg")).arcsec
        i = sep.argmin()
        if sep[i] > 1.5:
            continue
        sid = int(sources.sourceid.iat[i])
        d = tap(
            f"vista-{name}.csv",
            ESO,
            f"SELECT * FROM safcat.VVVX_VIRAC_V2_LC WHERE sourceid={sid}",
        )
        print(name, sid, round(sep[i], 2), len(d), flush=True)


def vista_checks():
    from astropy.coordinates import SkyCoord
    import numpy as np

    src = pd.read_csv(RAW / "vista-field.csv")
    coords = SkyCoord(src.ra, src.de, unit="deg")
    sep = coords.separation(SkyCoord(195.164410, -61.758110, unit="deg")).arcsec
    controls = src[
        src.phot_ks_mean_mag.between(11.4, 13.4)
        & (src.duplicate == 0)
        & (src.phot_ks_n_epochs >= 50)
        & (sep >= 8)
        & (src.sourceid != 16028231001598)
    ]
    ids = ",".join(map(str, controls.sourceid))
    tap(
        "vista-comparison.csv",
        ESO,
        f"SELECT sourceid,catid,mjdobs,filter,mag,emag,phot_flag,ambiguous_match,seeing,chi,ext,cnf_ctr FROM safcat.VVVX_VIRAC_V2_LC WHERE sourceid IN ({ids}) AND filter='Ks'",
    )
    ids = ",".join(map(str, src.iloc[np.argsort(sep)[1:3]].sourceid))
    tap(
        "vista-close-stars.csv",
        ESO,
        f"SELECT sourceid,catid,mjdobs,filter,mag,emag,phot_flag,ambiguous_match,ext FROM safcat.VVVX_VIRAC_V2_LC WHERE sourceid IN ({ids}) AND filter='Ks'",
    )
    ids = ",".join(map(str, pd.read_csv(RAW / "vista-neighbor.csv").catid.unique()))
    tap(
        "vista-observations.csv",
        ESO,
        f"SELECT catid,filename,exptime,mjdobs FROM safcat.VVVX_VIRAC_V2_OBS WHERE catid IN ({ids})",
    )
    tap(
        "vista-target-rejected.csv",
        ESO,
        "SELECT sourceid,ra,de,duplicate,phot_ks_mean_mag,phot_ks_n_epochs FROM safcat.VVVX_VIRAC_V2_REJECTED_SOURCES WHERE 1=CONTAINS(POINT('ICRS',ra,de),CIRCLE('ICRS',195.176358,-61.765750,0.001))",
    )


def sky():
    d = tap("sky.csv", SKY, SKY_QUERY)
    print("SkyMapper rows", len(d), flush=True)


if __name__ == "__main__":
    with ThreadPoolExecutor(3) as pool:
        futures = [pool.submit(f) for f in (asas, vista, sky)]
        for future in futures:
            future.result()

    vista_checks()
