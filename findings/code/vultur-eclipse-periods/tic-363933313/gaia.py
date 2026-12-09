"""Follow the Gaia DR4 resolved-pair link from Project VULTUR's archived crossmatch."""

from io import BytesIO
from pathlib import Path

import pandas as pd
import requests

ROOT = Path(__file__).resolve().parent
VULTUR = (
    "https://raw.githubusercontent.com/bO-05/project-vultur-remeasurement/"
    "ffd0b9bc06e8d86eeb9c296f6af76fb7ffbe2ade/data/gaia_dr4_crossmatch.csv"
)


def query(adql):
    response = requests.get(
        "https://gea.esac.esa.int/tap-server/tap/sync",
        params={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": adql},
        timeout=120,
    )
    response.raise_for_status()
    return pd.read_csv(
        BytesIO(response.content),
        dtype={"source_id": str, "source_id_secondary": str},
    )


def measure():
    response = requests.get(VULTUR, timeout=30)
    response.raise_for_status()
    targets = pd.read_csv(BytesIO(response.content), dtype={"gaia_dr4_source_id": str})
    adopted = targets.loc[targets.tic == 363933313, "gaia_dr4_source_id"].item()
    if not adopted.isdecimal():
        raise ValueError("Missing Gaia DR4 source ID in the VULTUR row")

    pair = query(f"""
        SELECT source_id, source_id_secondary, separation
        FROM gaiadr4.nss_resolved_pair
        WHERE source_id = {adopted} OR source_id_secondary = {adopted}
    """)
    if len(pair) != 1:
        raise ValueError(f"Expected one resolved pair, received {len(pair)}")
    ids = [pair.source_id.item(), pair.source_id_secondary.item()]
    if not all(source.isdecimal() for source in ids):
        raise ValueError("Invalid resolved-pair identifier")
    members = ", ".join(ids)
    photometry = query(f"""
        SELECT source_id, phot_g_mean_mag FROM gaiadr4.all_source_photometry
        WHERE source_id IN ({members})
    """)
    orbits = query(f"""
        SELECT source_id, solution_type, period, period_error, semi_amplitude_primary,
               semi_amplitude_primary_error, rv_n_good_obs_primary, flags
        FROM gaiadr4.nss_two_body_orbit WHERE source_id IN ({members})
    """)
    photometry["vultur_match"] = photometry.source_id == adopted
    photometry["pair_separation_mas"] = pair.separation.item()
    result = photometry.merge(orbits, on="source_id", how="left", validate="one_to_one")
    return result.sort_values("phot_g_mean_mag")


if __name__ == "__main__":
    measure().to_csv(ROOT / "gaia-pair.csv", index=False)
