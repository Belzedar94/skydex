#!/usr/bin/env python3
"""Reproduce Gaia DR4 AstroSpectroSB1 orbit and mass-function vetting for HR 6266 (HD 152293)."""

import json
import math
import urllib.parse
import urllib.request

SOURCE_ID = 5964984862850305920
TAP_URL = "https://gea.esac.esa.int/tap-server/tap/sync"


def tap_query(adql: str) -> list[dict]:
    url = TAP_URL + "?" + urllib.parse.urlencode(
        {"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "json", "QUERY": adql}
    )
    with urllib.request.urlopen(url, timeout=30) as resp:
        payload = json.loads(resp.read().decode("utf-8"))
    cols = [c["name"] for c in payload["metadata"]]
    return [dict(zip(cols, row)) for row in payload["data"]]


def campbell_sky_orbit(
    a0_mas: float, e: float, inc_deg: float, omega_deg: float, Omega_deg: float, n_pts: int = 72
) -> list[list[float]]:
    """Compute sky-plane photocentre orbit [delta_alpha_star_mas, delta_delta_mas]."""
    inc = math.radians(inc_deg)
    w = math.radians(omega_deg)
    O = math.radians(Omega_deg)
    # Thiele-Innes constants from Campbell elements
    A = a0_mas * (math.cos(w) * math.cos(O) - math.sin(w) * math.sin(O) * math.cos(inc))
    B = a0_mas * (math.cos(w) * math.sin(O) + math.sin(w) * math.cos(O) * math.cos(inc))
    F = a0_mas * (-math.sin(w) * math.cos(O) - math.cos(w) * math.sin(O) * math.cos(inc))
    G = a0_mas * (-math.sin(w) * math.sin(O) + math.cos(w) * math.cos(O) * math.cos(inc))
    pts = []
    for k in range(n_pts + 1):
        E = 2.0 * math.pi * k / n_pts
        X = math.cos(E) - e
        Y = math.sqrt(1.0 - e * e) * math.sin(E)
        d_dec = A * X + F * Y
        d_ra = B * X + G * Y
        pts.append([round(d_ra, 4), round(d_dec, 4)])
    return pts


def main() -> None:
    orb = tap_query(
        f"SELECT * FROM gaiadr4.nss_two_body_orbit_supp WHERE source_id={SOURCE_ID}"
    )[0]
    mass = tap_query(
        f"SELECT * FROM gaiadr4.nss_masses_supp WHERE source_id={SOURCE_ID}"
    )[0]
    bh_rows = tap_query(
        f"SELECT source_id FROM gaiadr4.bh_two_body_orbit WHERE source_id={SOURCE_ID}"
    )

    P_days = orb["period"]
    e = orb["eccentricity"]
    K1_kms = orb["semi_amplitude_primary"]
    # Spectroscopic mass function f(M) in solar masses
    f_m = 1.036149e-7 * P_days * (K1_kms ** 3) * ((1.0 - e * e) ** 1.5)

    pts = campbell_sky_orbit(
        a0_mas=orb["semi_major_axis"],
        e=e,
        inc_deg=orb["inclination"],
        omega_deg=orb["arg_periastron"],
        Omega_deg=orb["pos_ascending_node"],
        n_pts=72,
    )

    summary = {
        "source_id": SOURCE_ID,
        "ra_deg": orb["ra"],
        "dec_deg": orb["dec"],
        "parallax_mas": orb["parallax"],
        "parallax_error_mas": orb["parallax_error"],
        "distance_pc": round(1000.0 / orb["parallax"], 2),
        "period_d": P_days,
        "eccentricity": e,
        "inclination_deg": orb["inclination"],
        "semi_major_axis_mas": orb["semi_major_axis"],
        "K1_kms": K1_kms,
        "f_M_msun": round(f_m, 4),
        "significance": orb["significance"],
        "gof": orb["gof"],
        "m1_msun": [mass["m1"], mass["m1_lower"], mass["m1_upper"]],
        "m2_msun": [mass["m2"], mass["m2_lower"], mass["m2_upper"]],
        "fluxratio": [mass["fluxratio"], mass["fluxratio_lower"], mass["fluxratio_upper"]],
        "in_bh_two_body_orbit": len(bh_rows) > 0,
        "orbit_points_count": len(pts),
        "periastron_mas": pts[0],
    }
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
