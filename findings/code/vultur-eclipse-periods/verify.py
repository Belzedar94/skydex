"""Check the reported counts, period matches, timings and sky distances offline."""

from pathlib import Path
import numpy as np
import pandas as pd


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
