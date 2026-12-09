"""Check the reported counts, period matches, timings and sky distances offline."""

from pathlib import Path
import numpy as np
import pandas as pd


def verify_tic363(root, audit):
    tic = 363933313
    candidate = audit.loc[audit.tic == tic].iloc[0]
    assert candidate.kind == "periodic" and not candidate.exact_catalog_id
    pair = pd.read_csv(root / "gaia-pair.csv", dtype={"source_id": str})
    assert len(pair) == 2 and pair.source_id.is_unique and pair.vultur_match.sum() == 1
    brighter, fainter = pair.sort_values("phot_g_mean_mag").itertuples(index=False)
    assert fainter.vultur_match and fainter.source_id == "5807703710225879552"
    assert brighter.source_id == "5807703710225879680" and not brighter.vultur_match
    assert np.allclose(pair.pair_separation_mas, 245.329, atol=0.001)
    assert brighter.solution_type == "SB1ScanAngleK1" and pd.isna(fainter.period)
    assert abs(brighter.period - candidate.period_d) < brighter.period_error
    assert abs(brighter.period - 4.68663) < brighter.period_error
    assert round(brighter.semi_amplitude_primary, 2) == 33.75
    assert brighter.rv_n_good_obs_primary == 51

    coverage = pd.read_csv(root / "coverage.csv")
    usable = {12, 39, 66, 93, 101, 102, 103}
    assert set(coverage.loc[coverage.science_pixels, "sector"]) == usable
    assert coverage.loc[~coverage.science_pixels, "sector"].tolist() == [100]
    assert coverage.loc[coverage.sector == 100, "ccd_row"].item() > 2048
    events = pd.read_csv(root / "events.csv")
    assert not events.duplicated(["sector", "event", "cycle"]).any()
    depths = events.groupby(["event", "sector"]).depth_pct.median().unstack()
    assert set(depths.columns) == usable and depths.notna().all().all()
    assert (depths.loc["primary"] > 10).all() and (depths.loc["secondary"] > 0.6).all()
    assert (depths.loc["control"].abs() < 0.2).all()
    by_event = events.groupby("event").depth_pct
    assert by_event.size().to_dict() == {"control": 37, "primary": 33, "secondary": 40}
    assert by_event.median().round(3).to_dict() == {
        "control": -0.005,
        "primary": 11.158,
        "secondary": 0.818,
    }
    positions = pd.read_csv(root / "locations.csv").query("event == 'primary'")
    assert set(positions.sector) == usable and positions.offset_arcsec.max() < 0.65
    print(
        f"TIC {tic}: 33 primary and 40 secondary eclipses. The brighter Gaia source "
        f"{brighter.source_id} has a {brighter.period:.6f}-day cataloged orbit."
    )


def verify_tic314(root):
    star = pd.read_csv(root / "gaia.csv", dtype={"source_id": str}).iloc[0]
    assert star.source_id == "5859634022396113152"
    assert abs(star.period - 1 / star.frequency) < 1e-7
    positions = pd.read_csv(root / "positions.csv")
    assert not positions.duplicated(["sector", "phase"]).any()
    at_eclipse = positions[positions.phase == "Gaia"]
    control = positions[positions.phase == "quadrature"]
    assert set(at_eclipse.sector) == set(control.sector) == {37, 38, 64, 65, 99, 100}
    assert at_eclipse.n.sum() == 350 and control.n.sum() == 346
    assert at_eclipse.from_gaia.between(1.6, 5.5).all()
    assert at_eclipse.from_tic.between(42.3, 48.3).all()
    assert np.array_equal(
        np.round([at_eclipse.aperture_ppm.min(), at_eclipse.aperture_ppm.max()]),
        [96, 326],
    )
    assert (control.aperture_ppm < 0).all()
    windows = pd.read_csv(root / "windows.csv")
    assert set(windows.sector) == set(at_eclipse.sector) and windows.cycle.is_unique
    seed = windows[windows.cycle == 0]
    other = windows[windows.cycle != 0]
    assert seed.sector.item() == 37 and np.isclose(seed.btjd.item(), 2327.6248, rtol=0)
    assert round(seed.ppm.item()) == 7337
    assert len(other) == 297 and round(other.ppm.median()) == -8
    print(
        "TIC 314001570: 350 Gaia-timed windows localize near the known neighbor in six sectors."
    )


def verify(root):
    sample = pd.read_csv(root / "vultur-sample.csv")
    audit = pd.read_csv(root / "catalog-crossmatch.csv", dtype={"GaiaDR3": str})
    assert len(audit) == len(sample) == 24 and set(audit.tic) == set(sample.tic)
    assert (
        audit.tic.is_unique and (audit.exact_catalog_id == audit.GaiaDR3.notna()).all()
    )
    matches = audit.loc[audit.exact_catalog_id]
    assert len(matches) == 8 and (matches.score > 0).all()
    periodic = matches.loc[matches.kind == "periodic"]
    assert len(periodic) == 5 and (audit.kind == "periodic").sum() == 6
    for _, star in periodic.iterrows():
        periods = star[periodic.columns.str.startswith("Per")].dropna().astype(float)
        assert (
            min(
                abs(p / (factor * star.period_d) - 1)
                for p in periods
                if p > 0
                for factor in (1, 2)
            )
            < 0.00017
        )
    verify_tic363(root / "tic-363933313", audit)
    verify_tic314(root / "tic-314001570")
    timings = pd.read_csv(root / "timings.csv")
    positions = pd.read_csv(root / "positions.csv")
    controls = pd.read_csv(root / "phase-controls.csv")
    for tic, expected, interval in [(297958526, 7, 23.1121), (462454008, 14, 12.1977)]:
        event = timings[timings.tic == tic]
        assert (
            len(event) == expected
            and event.cycle.is_unique
            and event.sector.nunique() == 7
        )
        period, t0 = np.polyfit(event.cycle, event.t, 1)
        assert abs(period - interval) < 0.0001
        control = controls[controls.tic == tic]
        assert len(control) == 64 and control.iloc[0].phase_offset == 0
        assert (
            control.iloc[0].median_depth_ppm > control.iloc[1:].median_depth_ppm.max()
        )
        pix = positions[positions.tic == tic]
        assert len(pix) == 7

        def distances(ra, dec):
            return 3600 * np.hypot(
                (pix.wcs_ra - ra) * np.cos(np.deg2rad(dec)), pix.wcs_dec - dec
            )

        if tic == 462454008:
            assert (
                distances(151.160928, -59.512807).min() > 18
                and distances(151.15080664, -59.51272).max() < 4
            )
        else:
            assert distances(242.290866, -63.202374).max() < 2.5
        print(
            f"TIC {tic}: {len(event)} timed events, {period:.6f} d, reference BTJD {t0:.5f}."
        )
    print(
        "Verified 8/24 catalog matches, including period matches for 5/6 periodic candidates; both cases pass the phase-shift and position checks."
    )


if __name__ == "__main__":
    verify(Path(__file__).resolve().parent)
