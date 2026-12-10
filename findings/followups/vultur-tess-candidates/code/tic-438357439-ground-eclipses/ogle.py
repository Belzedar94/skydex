"""Cross-match OGLE's Galactic disk eclipsing and ellipsoidal systems by position."""

from pathlib import Path
import hashlib
import json
import requests
from astropy.coordinates import SkyCoord
import astropy.units as u
from io import BytesIO
import pandas as pd

BASE = "https://www.astrouw.edu.pl/ogle/ogle4/OCVS/gd/ecl/"
ROOT = Path(__file__).resolve().parent


def main():
    r = requests.get(BASE + "ident.dat", timeout=(15, 120))
    r.raise_for_status()
    data = r.content
    candidate_lines = [
        line
        for line in data.decode().splitlines()
        if line[24:29] in ("12:59", "13:00", "13:01")
    ]
    assert len(data) > 1_000_000 and candidate_lines
    pos = SkyCoord(195.164410, -61.758110, unit="deg")
    coords = SkyCoord(
        [s[24:35] for s in candidate_lines],
        [s[36:47] for s in candidate_lines],
        unit=(u.hourangle, u.deg),
    )
    sep = coords.separation(pos).arcsec
    nearest = sorted(range(len(sep)), key=sep.__getitem__)[:6]
    report = [
        dict(
            id=candidate_lines[i][:18].strip(),
            separation_arcsec=sep[i],
            ident=candidate_lines[i],
        )
        for i in nearest
    ]
    (ROOT / "raw/ogle-crossmatch.json").write_text(
        json.dumps(
            dict(
                url=r.url,
                rows=len(data.splitlines()),
                sha256=hashlib.sha256(data).hexdigest(),
                nearest=report,
            ),
            indent=2,
        )
    )
    print(report)
    if sep[nearest[0]] < 3:
        name = report[0]["id"]
        kind = "ell" if "-ELL-" in name else "ecl"
        cat = requests.get(BASE + kind + ".dat", timeout=(10, 120))
        cat.raise_for_status()
        row = next(x for x in cat.text.splitlines() if x.startswith(name))
        (ROOT / "raw/ogle-catalog-row.txt").write_text(row + "\n")
        print(row)
        for band in ["I", "V"]:
            url = BASE + f"phot_ogle4/{band}/{name}.dat"
            resp = requests.get(url, timeout=25)
            if resp.status_code == 404:
                continue
            resp.raise_for_status()
            tab = pd.read_csv(
                BytesIO(resp.content), sep=r"\s+", names=["hjd", "mag", "err"]
            )
            tab.to_csv(ROOT / f"raw/ogle-{band}.csv", index=False)
            print(band, len(tab))


if __name__ == "__main__":
    main()
