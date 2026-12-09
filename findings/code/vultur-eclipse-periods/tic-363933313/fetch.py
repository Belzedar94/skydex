"""Download and validate MAST TESScut products for the inspected footprint."""

from concurrent.futures import ThreadPoolExecutor
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile
from astropy.io import fits
import requests

ROOT = Path(__file__).resolve().parent
CACHE = ROOT / "cache"
RA, DEC = 251.329601, -71.051105
SECTORS = (12, 39, 66, 93, 100, 101, 102, 103)


def fetch(sector):
    path = CACHE / f"pixels-{sector}.zip"
    if path.is_file():
        return
    resp = requests.get(
        "https://mast.stsci.edu/tesscut/api/v0.1/astrocut",
        params=dict(ra=RA, dec=DEC, x=15, y=15, units="px", sector=sector),
        timeout=(12, 180),
    )
    resp.raise_for_status()
    with ZipFile(BytesIO(resp.content)) as z:
        name = next(k for k in z.namelist() if k.endswith(".fits"))
        with fits.open(BytesIO(z.read(name))) as hd:
            if hd[0].header["SECTOR"] != sector or hd[1].data["FLUX"].shape[1:] != (
                15,
                15,
            ):
                raise ValueError(f"MAST sector or footprint mismatch for {sector}")
    temp = path.with_suffix(".part")
    temp.write_bytes(resp.content)
    temp.replace(path)


if __name__ == "__main__":
    CACHE.mkdir(exist_ok=True)
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(fetch, SECTORS))
