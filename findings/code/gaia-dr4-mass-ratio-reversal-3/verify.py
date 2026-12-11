#!/usr/bin/env python3
"""Reproduce live ESA Gaia DR4 TAP+ vetting for UCAC2 11528655."""

import json
import urllib.parse
import urllib.request

SOURCE_IDS = [5373830443304690176, 356597326269550208, 5711064197286404992]
TAP_URL = "https://gea.esac.esa.int/tap-server/tap/sync"


def tap_query(adql: str) -> list[dict]:
    url = TAP_URL + "?" + urllib.parse.urlencode(
        {"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "json", "QUERY": adql}
    )
    with urllib.request.urlopen(url, timeout=45) as resp:
        payload = json.loads(resp.read().decode("utf-8"))
    cols = [c["name"] for c in payload["metadata"]]
    return [dict(zip(cols, row)) for row in payload["data"]]


def main() -> None:
    id_str = ",".join(str(x) for x in SOURCE_IDS)
    gs = tap_query(f"SELECT source_id, ra, dec, parallax, phot_g_mean_mag, ruwe FROM gaiadr4.gaia_source WHERE source_id IN ({id_str})")
    bh = tap_query(f"SELECT source_id FROM gaiadr4.bh_two_body_orbit WHERE source_id IN ({id_str})")
    print(json.dumps({"n_sources": len(gs), "in_bh_two_body_orbit": len(bh), "sources": gs}, indent=2))


if __name__ == "__main__":
    main()
